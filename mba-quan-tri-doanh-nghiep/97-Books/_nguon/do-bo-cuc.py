import re,subprocess,sys,html
W=int(sys.argv[1]) if len(sys.argv)>1 else 1000
s=open('../Tu-Quan-Nho-Den-Doanh-Nghiep-Lon-Sach-MBA.html').read()
css=s[s.index('<style>'):s.index('</style>')+8]
ch=re.findall(r'<script type="text/plain" id="(t-p\w+)">(.*?)</script>',s,re.S)
js='''<script>addEventListener('load',()=>{const o=[];document.querySelectorAll('article').forEach(a=>{const id=a.dataset.i;
a.querySelectorAll('.eq,.tw,.fx').forEach(e=>{if(e.scrollWidth>e.clientWidth+2){const w=e.scrollWidth-e.clientWidth;const m=e.closest('figure')?.querySelector('figcaption')?.textContent||e.textContent;if(innerWidth>700||e.className=='x')o.push(id+' TRAN '+e.className+' +'+w+' '+m.trim().slice(0,70))}});
a.querySelectorAll('.cmp .b,.hub .b,.pyr .b,.tree .b,.cyc .b,.hub').forEach(e=>{if(e.scrollWidth>e.clientWidth+2)o.push(id+' HOP '+e.className+' '+e.textContent.slice(0,60))});
a.querySelectorAll('.cyc').forEach(c=>{const b=[...c.querySelectorAll('.b')].map(x=>x.getBoundingClientRect());for(let i=0;i<b.length;i++)for(let j=i+1;j<b.length;j++)if(b[i].left<b[j].right-1&&b[j].left<b[i].right-1&&b[i].top<b[j].bottom-1&&b[j].top<b[i].bottom-1&&innerWidth>700)o.push(id+' VONG de '+c.closest('figure').querySelector('figcaption').textContent.slice(0,70))});
a.querySelectorAll('svg[role=img]').forEach(v=>{const cap=(v.closest('figure')?.querySelector('figcaption')?.textContent||'').slice(0,70),vb=v.viewBox.baseVal,T=[...v.querySelectorAll('text')].map(t=>{const r=t.getBoundingClientRect();return[r,t.textContent]}),V=v.getBoundingClientRect();
for(const[r,t]of T)if(r.left<V.left-2||r.right>V.right+2||r.top<V.top-2||r.bottom>V.bottom+3)o.push(id+' CHU RA NGOAI "'+t+'" '+cap);
for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i][0],b=T[j][0],w=Math.min(a.right,b.right)-Math.max(a.left,b.left),h=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);if(w>2&&h>4.5)o.push(id+' CHU DE "'+T[i][1]+'" x "'+T[j][1]+'" '+cap)}})});
document.body.innerHTML='<pre>'+o.join('\\n').replace(/</g,'&lt;')+'\\nHET</pre>'})</script>'''
import tempfile,os
from concurrent.futures import ThreadPoolExecutor
def do(k):
    d=tempfile.mkdtemp();p=d+'/a.html'
    b=''.join(f'<article data-i="{i[2:]}">{h}</article>' for i,h in ch[k::4]).replace('<details','<details open')
    open(p,'w').write('<!doctype html><html lang=vi data-theme=light><meta charset=utf-8>'+css+'<body><main id=main style="margin:0">'+b+'</main>'+js)
    r=subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--user-data-dir='+d+'/u','--virtual-time-budget=20000',f'--window-size={W},900','--dump-dom','file://'+p],capture_output=True,text=True,timeout=120)
    m=re.search(r'<pre>(.*?)</pre>',r.stdout,re.S);return html.unescape(m[1]) if m else 'khong co ket qua '+r.stderr[-300:]
with ThreadPoolExecutor(4) as x:print('\n'.join(x.map(do,range(4))))
