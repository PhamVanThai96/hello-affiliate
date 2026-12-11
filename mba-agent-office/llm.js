import { CONFIG } from './config.js';
import { cliComplete } from './cli.js';
import { record } from './usage.js';

// Giao diện chung cho Claude / GPT / Gemini: gửi system + user, hỗ trợ vòng lặp gọi công cụ.
// tools: [{ name, description, parameters (JSON Schema) }]; handlers: { [name]: async (args) => kết quả }
const MAX_STEPS = 10;   // agent tra cứu nhiều (Investor/Kế toán: công cụ chứng khoán + web + skill) cần hơn 6 lượt; lượt cuối luôn buộc trả lời bằng văn bản
const LIMIT_MSG = 'Không hoàn tất được sau nhiều bước.';
export const TRUNC_MARK = '⚠️ [KẾT QUẢ BỊ CẮT DỞ do giới hạn độ dài]';
const FINAL_NOTE = '[Hệ thống] Đây là lượt cuối được gọi công cụ. Sau lượt này hãy trả lời NGAY bằng thông tin đã thu thập, nêu rõ phần nào chưa xác thực.';
const track = (ai, u) => record({ provider: ai.provider, model: ai.model, via: 'api', agent: ai.agentId, ...u });

async function post(url, headers, body, provider) {
  const res = await fetch(url, { method: 'POST', headers: { 'content-type': 'application/json', ...headers }, body: JSON.stringify(body) });
  if (!res.ok) throw new Error(`${provider} API ${res.status}: ${(await res.text()).slice(0, 200)}`);
  return res.json();
}

async function claude({ system, user, tools, handlers, max, ai }) {
  const messages = [{ role: 'user', content: user }];
  const defs = tools.map((t) => ({ name: t.name, description: t.description, input_schema: t.parameters }));
  for (let i = 0; i < MAX_STEPS; i++) {
    const data = await post('https://api.anthropic.com/v1/messages',
      { 'x-api-key': ai.apiKey, 'anthropic-version': '2023-06-01' },
      { model: ai.model, max_tokens: max, system, messages, ...(defs.length ? { tools: defs } : {}) }, ai.provider);
    const us = data.usage || {};
    track(ai, { input: (us.input_tokens || 0) + (us.cache_creation_input_tokens || 0) + (us.cache_read_input_tokens || 0), cached: us.cache_read_input_tokens, output: us.output_tokens });
    if (data.stop_reason !== 'tool_use') return data.content?.map((c) => c.text || '').join('') || '';
    messages.push({ role: 'assistant', content: data.content });
    const results = [];
    for (const b of data.content.filter((c) => c.type === 'tool_use')) {
      results.push({ type: 'tool_result', tool_use_id: b.id, content: JSON.stringify(await handlers[b.name](b.input)) });
    }
    if (i === MAX_STEPS - 2) results.push({ type: 'text', text: FINAL_NOTE });
    messages.push({ role: 'user', content: results });
  }
  return LIMIT_MSG;
}

async function gpt({ system, user, tools, handlers, max, ai }) {
  const messages = [{ role: 'system', content: system }, { role: 'user', content: user }];
  const defs = tools.map((t) => ({ type: 'function', function: { name: t.name, description: t.description, parameters: t.parameters } }));
  for (let i = 0; i < MAX_STEPS; i++) {
    const data = await post('https://api.openai.com/v1/chat/completions',
      { authorization: `Bearer ${ai.apiKey}` },
      { model: ai.model, max_completion_tokens: max, messages, ...(defs.length ? { tools: defs } : {}) }, ai.provider);
    track(ai, { input: data.usage?.prompt_tokens, cached: data.usage?.prompt_tokens_details?.cached_tokens, output: data.usage?.completion_tokens });
    const msg = data.choices?.[0]?.message;
    if (!msg) return '';
    if (!msg.tool_calls?.length) return msg.content || '';
    messages.push(msg);
    for (const c of msg.tool_calls) {
      let args = {};
      try { args = JSON.parse(c.function.arguments || '{}'); } catch { /* tham số lỗi, để trống */ }
      messages.push({ role: 'tool', tool_call_id: c.id, content: JSON.stringify(await handlers[c.function.name](args)) });
    }
    if (i === MAX_STEPS - 2) messages.push({ role: 'user', content: FINAL_NOTE });
  }
  return LIMIT_MSG;
}

// Một số model (Gemini flash) thỉnh thoảng viết lệnh gọi công cụ thành VĂN BẢN (<invoke ...> {"tool":"x","args":{...}}) thay vì functionCall thật:
// nếu không xử lý, văn bản đó thành "kết quả" của agent (báo cáo STB 12/11/2026: cả 4 agent chỉ trả lệnh gọi công cụ). Nhận ra và thực thi như lệnh thật.
export function pseudoCalls(text, handlers) {
  const t = String(text || ''), out = [];
  let rest = t;
  for (let i = t.indexOf('{'); i >= 0; i = t.indexOf('{', i + 1)) {
    let depth = 0, j = i, inStr = false, esc = false;
    for (; j < t.length; j++) {
      const c = t[j];
      if (inStr) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === '"') inStr = false; }
      else if (c === '"') inStr = true; else if (c === '{') depth++; else if (c === '}' && --depth === 0) break;
    }
    if (depth !== 0) break;
    try {
      const o = JSON.parse(t.slice(i, j + 1)), name = o.tool || o.name;
      if (typeof name === 'string' && handlers[name]) { out.push({ name, args: o.args || o.arguments || o.parameters || {} }); rest = rest.replace(t.slice(i, j + 1), ''); i = j; }
    } catch { /* không phải JSON lệnh */ }
  }
  return rest.replace(/<\/?invoke[^>]*>/g, '').trim().length < 300 ? out : [];   // còn nhiều văn bản khác = đó là câu trả lời thật
}

const upperTypes = (s) => {
  if (Array.isArray(s)) return s.map(upperTypes);
  if (s && typeof s === 'object') return Object.fromEntries(Object.entries(s).map(([k, v]) => [k, k === 'type' && typeof v === 'string' ? v.toUpperCase() : upperTypes(v)]));
  return s;
};

async function gemini({ system, user, tools, handlers, max, ai }) {
  const contents = [{ role: 'user', parts: [{ text: user }] }];
  const decl = tools.map((t) => ({ name: t.name, description: t.description, parameters: upperTypes(t.parameters) }));
  for (let i = 0; i < MAX_STEPS; i++) {
    const data = await post(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(ai.model)}:generateContent`,
      { 'x-goog-api-key': ai.apiKey },
      {
        systemInstruction: { parts: [{ text: system }] }, contents,
        // Model có "thinking" tính cả token suy nghĩ vào giới hạn, nên để dư.
        generationConfig: { maxOutputTokens: Math.max(max * 4, 1024) },
        ...(decl.length && i < MAX_STEPS - 1 ? { tools: [{ functionDeclarations: decl }] } : {}),   // lượt cuối không cấp công cụ: buộc trả lời bằng văn bản
      }, ai.provider);
    const gu = data.usageMetadata || {};
    track(ai, { input: gu.promptTokenCount, cached: gu.cachedContentTokenCount, output: (gu.candidatesTokenCount || 0) + (gu.thoughtsTokenCount || 0) });
    const content = data.candidates?.[0]?.content;
    const parts = content?.parts || [];
    const calls = parts.filter((p) => p.functionCall);
    if (!calls.length) {
      let text = parts.filter((p) => p.text && !p.thought).map((p) => p.text).join(''), pushed = false;
      // Bị cắt vì hết giới hạn đầu ra: xin viết tiếp (tối đa 4 lần) rồi nối lại, thay vì trả bản cụt.
      let cut = data.candidates?.[0]?.finishReason === 'MAX_TOKENS';
      for (let k = 0; cut && k < 4; k++) {
        pushed = true;
        contents.push(content, { role: 'user', parts: [{ text: 'Câu trả lời bị cắt dở. Hãy viết tiếp NGAY từ chỗ bị cắt, không lặp lại phần đã viết, không gọi công cụ.' }] });
        const more = await post(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(ai.model)}:generateContent`, { 'x-goog-api-key': ai.apiKey },
          { systemInstruction: { parts: [{ text: system }] }, contents, generationConfig: { maxOutputTokens: Math.max(max * 4, 1024) } }, ai.provider);
        const mc = more.candidates?.[0]?.content;
        text += (mc?.parts || []).filter((p) => p.text && !p.thought).map((p) => p.text).join('');
        contents.push(mc || { role: 'model', parts: [{ text: '' }] });
        cut = more.candidates?.[0]?.finishReason === 'MAX_TOKENS';
        track(ai, { input: more.usageMetadata?.promptTokenCount, output: (more.usageMetadata?.candidatesTokenCount || 0) + (more.usageMetadata?.thoughtsTokenCount || 0) });
      }
      if (cut) text += `\n\n${TRUNC_MARK}`;   // vẫn cụt sau các lần viết tiếp: đánh dấu để điều phối không coi là hoàn tất
      const fake = i < MAX_STEPS - 1 ? pseudoCalls(text, handlers) : [];
      if (!fake.length) return pseudoCalls(text, handlers).length ? text.replace(/<\/?invoke[^>]*>/g, '').replace(/\{\s*"tool"[\s\S]*$/, '').trim() || LIMIT_MSG : text;
      if (!pushed) contents.push(content);
      const out = [];
      for (const c of fake) out.push({ tool: c.name, result: await handlers[c.name](c.args) });
      contents.push({ role: 'user', parts: [{ text: `Kết quả công cụ (đã chạy): ${JSON.stringify(out)}\nHãy dùng kết quả này để tiếp tục, gọi tiếp công cụ nếu cần, rồi trả lời cuối cùng bằng văn bản (không viết lệnh gọi công cụ thành văn bản).` }] });
      continue;
    }
    contents.push(content);
    const replies = [];
    for (const { functionCall: f } of calls) {
      replies.push({ functionResponse: { name: f.name, response: { result: await handlers[f.name](f.args || {}) } } });
    }
    if (i === MAX_STEPS - 2) replies.push({ text: FINAL_NOTE });
    contents.push({ role: 'user', parts: replies });
  }
  return LIMIT_MSG;
}

const PROVIDERS = { claude, gpt, gemini };

// Provider/model của agent (nếu có) ghi đè mặc định; provider đó chưa dùng được (thiếu key, hoặc thiếu CLI) thì dùng AI mặc định.
export function resolveAI(agent = {}) {
  const cli = CONFIG.connection === 'CLI';
  const asked = String(agent.provider || '').toLowerCase();
  const want = CONFIG.aliases[asked] || asked;
  const usable = (p) => CONFIG.providers.includes(p) && (cli ? CONFIG.cliOk[p] : CONFIG.keys[p]);
  const own = usable(want);
  const provider = own ? want : CONFIG.provider;
  const fallback = own ? (cli ? CONFIG.cliModels[provider] : CONFIG.models[provider]) : CONFIG.model;
  const model = own || !asked ? agent.model || fallback : fallback;
  return cli
    ? { via: 'cli', provider, model, cmd: CONFIG.cliCmd[provider] }
    : { via: 'api', provider, model, apiKey: CONFIG.keys[provider] };
}

export function complete({ agent, system, user, tools = [], handlers = {}, max = 400 }) {
  const ai = { ...resolveAI(agent), agentId: agent?.id };
  const active = tools.filter((t) => handlers[t.name]);
  // AO_DRYRUN=1: không gọi AI, chỉ ghi lại kích thước prompt/công cụ (globalThis.__ao) để đo token từng agent mà không tốn token.
  if (process.env.AO_DRYRUN) { (globalThis.__ao ||= []).push({ agent: agent?.id, system, user, tools: active }); return Promise.resolve('ok'); }
  if (ai.via === 'cli') return cliComplete({ system, user, tools: active, handlers, ai });
  return PROVIDERS[ai.provider]({ system, user, tools: active, handlers, max, ai });
}
