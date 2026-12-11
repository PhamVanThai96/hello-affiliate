import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

// Định tuyến công việc theo loại yêu cầu (workflows.json): chọn đúng agent cần thiết, không tốn token cho agent thừa.
const FILE = path.join(path.dirname(fileURLToPath(import.meta.url)), 'workflows.json');

const plain = (s) => String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd');
const has = (text, kw) => new RegExp(`(^|[^a-z0-9])${plain(kw).trim().replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}($|[^a-z0-9])`).test(text);

export function loadWorkflows() {
  try {
    const list = JSON.parse(fs.readFileSync(FILE, 'utf8')).workflows;
    return Array.isArray(list) ? list : [];
  } catch (e) {
    if (e.code !== 'ENOENT') console.warn(`[workflows] ${e.message}`);
    return [];
  }
}

const STRONG = 6;
const kwOf = (k) => { const strong = k.startsWith('!'); const t = strong ? k.slice(1) : k; return { t, strong, w: strong ? STRONG : Math.min(3, t.trim().split(/\s+/).length) }; };
// Chấm điểm từng quy trình theo từ khoá (mạnh 6 điểm, yếu 1-3 điểm); điểm cao nhất thắng thay vì khớp đầu tiên theo thứ tự file
// (trước đây "ngân sách" trong yêu cầu viết content bị khớp sang Kế toán). ambiguous = có quy trình khác cũng trúng từ khoá mạnh với điểm gần bằng.
export function classifyDetail(command) {
  const text = plain(command);
  const scored = loadWorkflows().map((w, order) => {
    if ((w.unless || []).some((k) => has(text, k))) return { w, score: 0, strongHits: 0, order };
    let score = 0, strongHits = 0;
    for (const raw of w.keywords || []) { const k = kwOf(raw); if (has(text, k.t)) { score += k.w; if (k.strong) strongHits++; } }
    return { w, score, strongHits, order };
  }).filter((x) => x.score > 0).sort((a, b) => b.score - a.score || a.order - b.order);
  if (!scored.length) return { best: null, ambiguous: false, scored };
  const [top, second] = scored;
  const ambiguous = Boolean(second && second.strongHits > 0 && top.strongHits > 0 && second.score >= 0.7 * top.score);
  return { best: top.w, ambiguous, scored };
}
export const classify = (command) => classifyDetail(command).best;

const TITLES = {
  strategist: 'Tư vấn chiến lược / ghi nhận yêu cầu: {c}',
  rag: 'Tra cứu và xếp hạng nguồn cho: {c}',
  ops_expert: 'Nhân sự/tổ chức/vận hành: {c}',
  designer: 'Thiết kế hình ảnh/giao diện: {c}',
  marketing_expert: 'Tư vấn marketing / viết content: {c}',
  investor: 'Phân tích chứng khoán: {c}',
  accountant: 'Kế toán: {c}',
};
const short = (s, n) => (s.length > n ? s.slice(0, n - 1) + '…' : s);

// Dựng danh sách task cho một quy trình; bỏ agent không tồn tại, bước tuỳ chọn không khớp từ khoá, mỗi bước phụ thuộc bước trước.
export function planFor(workflow, command, ids) {
  const text = plain(command), c = short(command, 60);
  const tasks = [];
  let prev = [];
  for (const raw of workflow.steps || []) {
    const group = (Array.isArray(raw) ? raw : [raw]).map((s) => (typeof s === 'string' ? { agent: s } : s))
      .filter((s) => ids.includes(s.agent) && s.agent !== 'manager' && (!s.when || s.when.some((k) => has(text, k))) && !(s.unless || []).some((k) => has(text, k)));
    const cur = group.map((s, i) => ({
      id: `t${tasks.length + i + 1}`,
      title: (s.title || workflow.titles?.[s.agent] || TITLES[s.agent] || `Thực hiện phần việc của #${s.agent}: {c}`).replace('{c}', c),
      assignee: s.agent, dependsOn: s.after ? tasks.filter((x) => s.after.includes(x.assignee)).map((x) => x.id) || prev : prev,   // after: [agent] = phụ thuộc mọi task trước của các agent đó (vd Rà soát cần cả kỹ thuật lẫn định giá)
    }));
    if (cur.length) { tasks.push(...cur); prev = cur.map((t) => t.id); }
  }
  return tasks;
}

// Tóm tắt các quy trình để đưa vào prompt khi Quản Lí phải tự lập kế hoạch.
const stepName = (s) => (typeof s === 'string' ? s : `${s.agent}?`);
export function routeGuide() {
  return loadWorkflows().map((w) => `- ${w.name} (${w.when}): ${w.steps.map((s) => (Array.isArray(s) ? s.map(stepName).join('+') : stepName(s))).join(' → ')}`).join('\n');
}

// Mẫu câu lệnh nhanh cho giao diện (nút chọn quy trình).
export const templates = () => loadWorkflows().filter((w) => w.template).map((w) => ({ id: w.id, name: w.name, text: w.template }));
