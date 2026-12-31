#!/usr/bin/env python3
"""Ghép sách.  python3 build.py            -> tạo ../MBA-Gio-Lanh.html
              python3 build.py --check p05  -> chỉ kiểm tra một phần (hoặc p05c03)"""
import re,sys,json,os,subprocess,textwrap,html,unicodedata,base64
from pathlib import Path
import markdown
sys.path.insert(0,str(Path(__file__).parent))
from toc import PARTS
from mathml import tomml,MathErr
import figures
R=Path(__file__).parent;OUT=R.parent/'Tu-Quan-Nho-Den-Doanh-Nghiep-Lon-Sach-MBA.html'
IDS={};
for p,name,sub,cs in PARTS:
    for i,(t,_) in enumerate(cs,1):IDS[f'{p}c{i:02d}']=(p,i,t)
VUNG={'latin-ext': 'U+D,U+20,U+A0,U+100-107,U+10A-113,U+116-11B,U+11E-121,U+126-12B,U+12E-130,U+139-13A,U+13D-13E,U+141-144,U+147-148,U+14C-14D,U+150-151,U+154-155,U+158-15B,U+15E-16B,U+16E-17E,U+1A0-1A1,U+1AF-1B0,U+1E6-1E7,U+2C7,U+300-301,U+303-304,U+308-309,U+323,U+1E20-1E21,U+1E80-1E85,U+1E9E,U+1EF2-1EF9,U+2020,U+20AB', 'vietnamese': 'U+D,U+20,U+A0,U+102-103,U+110-111,U+128-129,U+168-169,U+1A0-1A1,U+1AF-1B0,U+300-301,U+303-304,U+306,U+308-309,U+31B,U+323,U+1EA0-1EF9,U+20AB', 'latin': 'U+D,U+20-7E,U+A0-FF,U+131,U+152-153,U+2C6,U+2DA,U+2DC,U+300-304,U+308-309,U+323,U+1EA0-1EA1,U+1EA4-1EAD,U+1EB8-1EB9,U+1EBE-1EC7,U+1ECC-1ECD,U+1ED0-1ED9,U+2013-2014,U+2018-201A,U+201C-201E,U+2022,U+2026,U+2039-203A,U+2044,U+20AC,U+2122,U+2212,U+2215'}
def label(c):
    p,i,t=IDS[c];n=int(p[1:]);return (f'Mở đầu {i}' if n==0 else f'Chương {n}.{i}')
GLO={};FORM=[];NAMES={'scene':'','why':'Vì sao lại thế','example':'Tính thử','case':'Chuyện thật','note':'Ghi nhớ','warn':'Dễ nhầm','try':'Tự làm thử','answer':'Xem gợi ý trả lời','summary':'Tổng kết chương','learn':'Đúc rút','theory':'Lý thuyết','sme':'Áp dụng cho doanh nghiệp nhỏ','steps':'Từng bước','quote':'','formula':'Công thức','doc':'','guess':'Đoán trước đã','after':'','task':'Việc cho tuần này','card':'Tờ giấy mang theo','ask':'Tự hỏi mình','deep':'Đào sâu','read':'Đọc tiếp'}
BAD=[r'[—–]|(?<=\w) -- ',r'không chỉ[^.\n]{1,80}mà còn',r'đóng vai trò (quan trọng|then chốt)',r'hành trình',r'khám phá',r'bức tranh (toàn cảnh|tổng thể)',r'chìa kho[áa]',r'^(Tóm lại|Nhìn chung|Ngoài ra|Bên cạnh đó|Hơn nữa)\b',r'nhiều chuyên gia',r'minh chứng',r'bước ngoặt',r'[\U0001F300-\U0001FAFF✅❌⚠]',r'trong bối cảnh .{0,20} ngày càng',r'không thể phủ nhận']
# Chương theo khung sáu mục (có dòng "## I. ..."): tiêu đề đánh số I, 1.1, bước; hộp ví dụ và bài tập tự đánh số
SAU={'I':('ly','Lý thuyết'),'II':('ly','Lý thuyết'),'III':('ca','Case study'),'IV':('ap','Ứng dụng'),'V':('ap','Công cụ'),'VI':('bt','Bài tập')}
TEN6={'theory':'Định nghĩa','why':'Tại sao','example':'Ví dụ %d','try':'Bài tập %d','answer':'Lời giải bài tập %d','steps':'Quy trình'}
class Ch:
    def __init__(s,cid,src):
        s.id=cid;s.src=src;s.err=[];s.st=[];s.figs=0;s.checks=0;s.math=0;s.heads=[];s.muc=[];s.vd=s.bt=0;s.six=bool(re.search(r'(?m)^## I\. ',src))
    def e(s,m):s.err.append(m)
    def stash(s,h,block=False):
        k=f'\ue000{len(s.st)}\ue001';s.st.append(h);return f'\n\n{k}\n\n' if block else k
    def inline(s,t):
        def mm(m,d):
            s.math+=1
            try:
                ps=re.split(r'\s*\\q?quad\s*',m.strip()) if d and '\\begin' not in m else [m]
                if len(ps)>1 and all(p.strip() and p.count('{')==p.count('}') and p.count('\\left')==p.count('\\right') for p in ps):h=''.join(tomml(re.sub(r'[,;]$','',p.strip()),True) for p in ps)
                else:h=tomml(m,d)
            except MathErr as x:s.e('CÔNG THỨC: '+str(x));h='<code>'+html.escape(m)+'</code>'
            return s.stash(f'<div class="eq">{h}</div>' if d else h,d)
        t=re.sub(r'(`+)(.+?)\1',lambda m:s.stash('<code>'+html.escape(m[2])+'</code>'),t)
        t=re.sub(r'\$\$(.+?)\$\$',lambda m:mm(m[1],True),t,flags=re.S)
        t=re.sub(r'(?<!\\)\$([^$\n]+?)(?<!\\)\$',lambda m:mm(m[1],False),t).replace('\\$','$')
        def term(m):
            a,b=m[1].strip(),m[2].strip()
            e=re.search(r'\s*Tiếng Anh:\s*(.+?)\.?\s*$',b)
            if e and e[1].lower() in a.lower():b=b[:e.start()].rstrip()
            GLO.setdefault(unicodedata.normalize('NFC',a).lower(),(a,b,s.id))
            return s.stash(f'<span class="term" role="button" tabindex="0" data-d="{html.escape(b,True)}">{html.escape(a)}</span>')
        t=re.sub(r'\{\{([^|{}]+)\|([^{}]+)\}\}',term,t)
        def ref(m):
            c=m[1]
            if c not in IDS:s.e('tham chiếu lạ '+c);return c
            return s.stash(f'<a class="xr" href="#{c}">{label(c)} ({re.sub(r" [(][^()]*[)]","",IDS[c][2])})</a>')
        return re.sub(r'\[\[(\w+)\]\]',ref,t)
    def md(s,t,foot=False):
        t=re.sub(r'(?m)^(?![ \t]|[-*] |\d+\. |\||:::|#|$)(.+)\n(?=(?:[-*]|\d+\.) |\|.*\|\s*$)',r'\1\n\n',t)
        h=markdown.markdown(re.sub(r'(?<![("=<])https?://[^\s<>\x02]+',lambda m:re.sub(r'([_*])',r'\\\1',m[0]),s.inline(t)),extensions=['tables','sane_lists']+(['footnotes'] if foot else []),extension_configs={'footnotes':{'UNIQUE_IDS':False,'BACKLINK_TEXT':'↩'}} if foot else {})
        return h
    def blocks(s,t):
        out=[];buf=[];lines=t.split('\n');i=0
        def flush():
            if buf:out.append('\n'.join(buf));buf.clear()
        while i<len(lines):
            m=re.match(r'^:::\s*([a-z]+)\s*(.*)$',lines[i])
            if not m:
                if lines[i].strip().startswith(':::'):s.e(f'dòng ::: thừa (dòng {i+1})')
                buf.append(lines[i]);i+=1;continue
            k,ti=m[1],m[2].strip();j=i+1;body=[]
            while j<len(lines) and lines[j].strip()!=':::':
                if re.match(r'^:::\s*[a-z]',lines[j]):s.e(f'khối {k} (dòng {i+1}) lồng hoặc chưa đóng');break
                body.append(lines[j]);j+=1
            else:
                if j>=len(lines):s.e(f'khối {k} (dòng {i+1}) chưa đóng')
            b='\n'.join(body);i=j+1
            if k=='check':
                s.checks+=1;r=subprocess.run([sys.executable,'-I','-c','from math import *\ndef near(a,b,tol=0.006):\n  assert abs(a-b)<=tol*max(abs(b),1e-9),f"{a} != {b}"\n'+textwrap.dedent(b)],capture_output=True,text=True,timeout=60)
                if r.returncode:s.e('PHÉP TÍNH SAI: '+r.stderr.strip()[-260:])
                continue
            flush()
            if k=='fig':
                try:
                    f=json.loads(b);s.figs+=1;g=figures.render(f)
                    out.append(s.stash(f'<figure class="fig f-{f["type"]}"><figcaption><b>Hình {s.lb()}-{s.figs}.</b> {figures.I(f["title"])}</figcaption>{g}'+(f'<p class="fn">{figures.I(f["note"])}</p>' if f.get('note') else '')+'</figure>',True))
                except Exception as x:s.e(f'HÌNH (dòng nguồn {i-len(body)}): {type(x).__name__}: {x}')
            elif k=='svg':
                s.figs+=1
                if '<svg' not in b or 'viewBox' not in b:s.e('khối svg thiếu <svg viewBox>')
                out.append(s.stash(f'<figure class="fig"><figcaption><b>Hình {s.lb()}-{s.figs}.</b> {figures.I(ti)}</figcaption><div class="fx art">{b}</div></figure>',True))
            elif k in NAMES:
                h=s.md(re.sub(r'\[\^(\w+)\]','\ue002\\1\ue003',b));tt=html.escape(ti)
                if k=='formula':
                    FORM.append([s.id,ti,h])
                    if not ti:s.e('khối formula thiếu tên')
                if k=='answer':h=f'<details class="ans"><summary>{(s.ten(k)+(": "+tt if tt else "")) if s.six else (tt or NAMES[k])}</summary>{h}</details>'
                elif k=='deep':h=f'<details class="deep"><summary><b>Đào sâu</b> {tt}</summary>{h}</details>'
                elif k=='quote':h=f'<blockquote class="q">{h}</blockquote>'
                else:
                    lab=s.ten(k);h=f'<section class="bx-{k}">'+(f'<p class="kk">{lab}</p>' if lab else '')+(f'<h4>{tt}</h4>' if tt else '')+h+'</section>'
                out.append(s.stash(h,True))
            else:s.e('khối lạ :::'+k)
        flush();return '\n\n'.join(out)
    def ten(s,k):
        if not s.six or k not in TEN6:return NAMES[k]
        if k=='example':s.vd+=1;return TEN6[k]%s.vd
        if k=='try':s.bt+=1
        return TEN6[k]%s.bt if '%d' in TEN6[k] else TEN6[k]
    def lb(s):p,i,_=IDS[s.id];return f'{int(p[1:])}.{i}'
    def render(s):
        t=unicodedata.normalize('NFC',s.src.replace('\r',''))
        for m in re.finditer(r'[\x00-\x08\x0b-\x1f]|\t',t):s.e(f'ký tự điều khiển {m[0]!r} ở vị trí {m.start()}');break
        m=re.match(r'\s*#\s+(.+?)\n+>\s*(.+?)\n\s*\n',t,re.S)
        if not m:s.e('thiếu "# Tiêu đề" và dòng "> câu dẫn" ở đầu');return ''
        s.lede=re.sub(r'\s*\n>\s*',' ',m[2]);t=t[m.end():]
        if re.search(r'^# ',re.sub(r'(?s)^:::check.*?^:::$','',t,flags=re.M),re.M):s.e('không dùng # trong thân bài')
        h=s.md(s.blocks(t),True)
        for _ in range(4):
            h=re.sub(r'<p>\s*\ue000(\d+)\ue001\s*</p>',lambda m:s.st[int(m[1])] if s.st[int(m[1])].startswith(('<div','<fig','<sec','<det','<blo')) else m[0].replace(f'\ue000{m[1]}\ue001',s.st[int(m[1])]),h)
            h=re.sub(r'\ue000(\d+)\ue001',lambda m:s.st[int(m[1])],h)
        def full(x):
            for _ in range(4):x=re.sub(r'(?:<p>\s*)?\ue000(\d+)\ue001(?:\s*</p>)?',lambda m:s.st[int(m[1])] if s.st[int(m[1])].startswith('<div') else m[0].replace(f'\ue000{m[1]}\ue001',s.st[int(m[1])]),x)
            return x
        for f in FORM:
            if f[0]==s.id:f[2]=full(f[2])
        h=h.replace('<table>','<div class="tw"><table>').replace('</table>','</table></div>').replace('<div class="tw"><div class="tw">','<div class="tw">')
        n=[0]
        def hd(m):
            n[0]+=1;s.heads.append(re.sub('<[^>]+>','',m[1]));
            q=re.match(r'(VI|IV|V|I{1,3})\. (.+)',m[1]) if s.six else None
            if s.six:s.muc.append((1,f'{s.id}-{n[0]}',s.heads[-1]))
            if q:return f'<h2 id="{s.id}-{n[0]}" class="l1 k-{SAU[q[1]][0]}"><em>{q[1]}.</em> <span>{q[2]}</span> <small>{SAU[q[1]][1]}</small></h2>'
            if s.six:return f'<h2 id="{s.id}-{n[0]}" class="l1 k-pl"><span>{m[1]}</span> <small>Tra cứu</small></h2>'
            return f'<h2 id="{s.id}-{n[0]}">{m[1]}</h2>'
        def hd3(m):
            if m[0].startswith('<h2'):return hd(re.match(r'<h2>(.+?)</h2>',m[0]))
            i=f'{s.id}-{m[2].replace(".","_")}';s.muc.append((2,i,m[2]+'. '+re.sub('<[^>]+>','',m[3])))
            return f'<h3 id="{i}" class="l2"><em>{m[2]}.</em> {m[3]}</h3>'
        h=re.sub(r'<h2>(.+?)</h2>',hd,h) if not s.six else re.sub(r'<h2>(.+?)</h2>|<h3>(\d+\.\d+)\. (.+?)</h3>',hd3,h)
        tc=re.findall(r'<li id="fn:(\w+)"',h);co=set(re.findall(r'id="fnref:(\w+)"',h))
        def ct(m):
            k=m[1]
            if k not in tc:s.e(f'chú thích [^{k}] không có nguồn');return ''
            i='' if k in co else f' id="fnref:{k}"';co.add(k)
            return f'<sup{i}><a class="footnote-ref" href="#fn:{k}">{tc.index(k)+1}</a></sup>'
        h=re.sub('\ue002(\\w+)\ue003',ct,h)
        h=re.sub(r'(id|href)="(#?)(fn|fnref)(\d?):',lambda m:f'{m[1]}="{m[2]}{s.id}-{m[3]}{m[4]}-',h)
        h=h.replace('<div class="footnote">','<div class="footnote"><h3>Nguồn và chú thích</h3>')
        pl=re.sub(r'<(math|code|svg|style)\b.*?</\1>','',h,flags=re.S);pl=re.sub('<[^>]+>','',pl)
        for bad in ('**','$','{{','}}','[[',':::','](','\ue000','\ue002','[^','```'):
            if bad in pl:
                k=pl.index(bad);s.e(f'còn sót "{bad!r}": …{pl[max(0,k-40):k+40]!r}')
        s.words=len(pl.split());s.warn=[]
        prose=re.sub(r'(?s)^:::(check|svg).*?^:::$','',t,flags=re.M);prose=re.sub(r'(?m)^\[\^.*$','',prose)
        for pat in BAD:
            for m in re.finditer(pat,prose,re.I|re.M):s.warn.append(f'"{m[0]}" …{prose[max(0,m.start()-30):m.end()+30]!r}')
        ks=re.findall(r'(?m)^:::\s*([a-z]+)',t);pos=lambda k:ks.index(k) if k in ks else -1
        for k,n in(('summary','tổng kết'),('learn','đúc rút')):
            if ks.count(k)!=1:s.warn.append(f'cần đúng một khối {k} ({n}), đang có {ks.count(k)}')
        if 'summary' in ks and 'learn' in ks:
            sau=[k for k in ks[pos('summary'):] if k not in('check','read')]
            if sau!=['summary','learn']:s.warn.append('cuối chương phải là summary, learn, rồi mới tới read: '+' '.join(sau))
        if not s.id.startswith('p00'):
            if 'theory' not in ks:s.warn.append('thiếu khối theory')
            elif 'example' in ks and pos('example')<pos('theory'):s.warn.append('example đứng trước khối theory đầu tiên')
            for k in('why','example','try','answer'):
                if not re.search(r'(?m)^:::\s*'+k+r'\b',t):s.warn.append('thiếu khối '+k)
            if s.figs<2:s.warn.append('dưới 2 hình')
            if t.count('{{')<5:s.warn.append('dưới 5 thuật ngữ')
            if s.words<1300:s.warn.append(f'mới {s.words} từ')
        return f'<div class="six">{h}</div>' if s.six else h
def load(only=None):
    res=[]
    for c in IDS:
        if only and not c.startswith(only):continue
        f=R/'chuong'/f'{c}.md'
        if not f.exists():res.append((c,None));continue
        x=Ch(c,f.read_text(encoding='utf-8'));x.html=x.render();res.append((c,x))
    return res
def norm(s):return unicodedata.normalize('NFD',s.lower().replace('đ','d'))
if __name__=='__main__':
    if '--check' not in sys.argv and sys.argv[1:]!=['--ghep']:sys.exit('Dùng: build.py --check pXX (chỉ kiểm) hoặc build.py --ghep (ghi đè file sách)')
    only=sys.argv[2] if '--check' in sys.argv else None
    res=load(only);bad=0;tot=0
    for c,x in res:
        if x is None:print(c,'CHƯA CÓ FILE');bad+=1;continue
        w=getattr(x,'words',0);tot+=w
        if only or x.err:print(f'{c}: {w} từ, {x.figs} hình, {x.math} công thức, {x.checks} khối check, {len(x.heads)} mục'+('' if not x.err else ' — LỖI:'))
        for e in x.err:print('   ✗',e);bad+=1
        if only:
            for e in getattr(x,'warn',[]):print('   văn:',e)
    print(f'Tổng {tot} từ, {len(res)} chương, {bad} lỗi')
    if only:sys.exit(bad>0)
    T=(R/'khung.html').read_text(encoding='utf-8')
    data=[];store=['<script type="text/plain" id="art-bia">'+(R/'minhhoa/bia.svg').read_text()+'</script>']
    d=dict(res)
    for p,name,sub,cs in PARTS:
        art=R/'minhhoa'/f'{p}.svg'
        data.append(dict(id=p,n=int(p[1:]),t=name,s=sub,c=[[f'{p}c{i:02d}',t,(getattr(d.get(f'{p}c{i:02d}'),'words',0) or 0)] for i,(t,_) in enumerate(cs,1)]))
        store.append(f'<script type="text/plain" id="art-{p}">{art.read_text() if art.exists() else ""}</script>')
        for i,(t,_) in enumerate(cs,1):
            c=f'{p}c{i:02d}';x=d.get(c)
            if not x:continue
            assert '</script' not in x.html
            toc='<nav class="in"><b>Trong chương này</b><ol>'+''.join(f'<li><a href="#{c}-{k}">{html.escape(html.unescape(q))}</a></li>' for k,q in enumerate(x.heads,1))+'</ol></nav>' if len(x.heads)>2 else ''
            if x.six:
                toc='<nav class="in"><b>Trong chương này</b><ul class="m6">'
                for j,(l,i,q) in enumerate(x.muc):
                    if l==1:toc+=('</ul></li>' if j else '')+f'<li><a href="#{i}">{html.escape(html.unescape(q))}</a><ul>'
                    else:toc+=f'<li><a href="#{i}">{html.escape(html.unescape(q))}</a></li>'
                toc+='</ul></li></ul></nav>'
            store.append(f'<script type="text/plain" id="t-{c}"><header class="ch"><p class="kk">{label(c)} · {html.escape(name)}</p><h1>{html.escape(t)}</h1><p class="lede">{x.md(x.lede)[3:-4]}</p></header>{toc}{x.html}</script>')
    g=sorted(GLO.values(),key=lambda v:(norm(v[0])))
    gh='<header class="ch"><p class="kk">Phụ lục A</p><h1>Bảng thuật ngữ</h1><p class="lede">%d thuật ngữ đã được chú giải trong sách, xếp theo bảng chữ cái. Bấm số chương để về nơi thuật ngữ xuất hiện lần đầu.</p></header><dl class="glo">'%len(g)+''.join(f'<div><dt>{html.escape(a)} <a href="#{c}">{label(c).replace("Chương ","")}</a></dt><dd>{html.escape(b)}</dd></div>' for a,b,c in g)+'</dl>'
    fh='<header class="ch"><p class="kk">Phụ lục B</p><h1>Sổ tay công thức</h1><p class="lede">%d công thức quan trọng nhất, gom theo từng phần. Muốn hiểu vì sao công thức có dạng như vậy, hãy quay lại chương gốc.</p></header>'%len(FORM);cur=''
    for c,t,h in FORM:
        if c[:3]!=cur:cur=c[:3];fh+=f'<h2>{html.escape(next(n for p,n,_,_ in PARTS if p==cur))}</h2>'
        fh+=f'<section class="bx-formula"><p class="kk"><a href="#{c}">{label(c)}</a></p><h4>{html.escape(t)}</h4>{h}</section>'
    store+=[f'<script type="text/plain" id="t-glo">{gh}</script>',f'<script type="text/plain" id="t-form">{fh}</script>']
    st=dict(ch=sum(1 for c,x in res if x),w=tot,f=sum(x.figs for _,x in res if x),g=len(g),m=len(FORM))
    assert '\ue000' not in ''.join(store),'còn chỗ chưa thay'
    store=[re.sub(r'(</mtext>)<mo[^>]*>([×−+÷])</mo>(?=<mtext>)',r'\1<mspace width="0.25em"/><mo stretchy="false" lspace="0" rspace="0">\2</mo><mspace width="0.25em"/>',x) for x in store]
    # font chữ: Be Vietnam Pro (giấy phép OFL, xem font/), nhúng thẳng để đọc được khi không có mạng
    b64=lambda p:__import__('base64').b64encode(p.read_bytes()).decode()
    chu=''.join(f'@font-face{{font-family:"Be Vietnam Pro";font-style:{s};font-weight:{w};font-display:block;src:url(data:font/woff2;base64,{b64(R/"font"/f"be-vietnam-pro-{u}-{w}-{s}.woff2")}) format("woff2");unicode-range:{r}}}' for w,s in ((400,'normal'),(400,'italic'),(600,'normal'),(700,'normal')) for u,r in VUNG.items())
    o=T.replace('/*FONTCHU*/',chu).replace('/*FONTTOAN*/',__import__('base64').b64encode((R/'toan.woff2').read_bytes()).decode()).replace('/*TOC*/',json.dumps(data,ensure_ascii=False)).replace('/*STAT*/',json.dumps(st)).replace('<!--STORE-->','\n'.join(store))
    OUT.write_text(o,encoding='utf-8');print('Đã ghi',OUT.name,round(OUT.stat().st_size/1e6,2),'MB',st)
