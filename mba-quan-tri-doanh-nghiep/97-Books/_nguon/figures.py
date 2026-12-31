"""Vẽ hình từ mô tả JSON. HTML cho sơ đồ có chữ (tự xuống dòng), SVG cho biểu đồ số."""
from html import escape as E
import math,re
W=640
def num(v,d=None):
    if isinstance(v,str):return v
    if d is None:
        d=0 if abs(v-round(v))<1e-9 else (1 if abs(v*10-round(v*10))<1e-7 else 2)
    s=f'{v:,.{d}f}'.replace(',','_').replace('.',',').replace('_','.')
    return s.replace('-','−')
def I(s):
    s=E(str(s));return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
def nice(lo,hi,n=5):
    if hi==lo:hi=lo+1
    r=(hi-lo)/n;m=10**math.floor(math.log10(r))
    st=next(k*m for k in(1,2,2.5,5,10) if k*m>=r-1e-12)
    a=math.floor(lo/st+1e-9)*st;b=math.ceil(hi/st-1e-9)*st
    t=[];x=a
    while x<=b+st*1e-6:t.append(round(x,10));x+=st
    return t
def tw(s,fs=13):return len(str(s))*fs*0.56
def wrap(s,w,fs=13):
    out=[];cur=''
    for p in str(s).split():
        if cur and tw(cur+' '+p,fs)>w:out.append(cur);cur=p
        else:cur=(cur+' '+p).strip()
    return out+[cur]
def text(x,y,s,a='middle',c='',fs=None):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}"{f" class={c!r}" if c else ""}{f" font-size={str(fs)!r}" if fs else ""}>{E(str(s))}</text>'
def mtext(x,y,lines,a='middle',c='',lh=15):
    return ''.join(text(x,y+i*lh,l,a,c) for i,l in enumerate(lines))
def svg(h,body,label):
    return f'<div class="fx"><svg viewBox="0 0 {W} {h:.0f}" role="img" aria-label="{E(label)}">{body}</svg></div>'
def legend(names,kind='b'):
    if len(names)<2:return ''
    return '<div class="lg">'+''.join(f'<span><i class="k{i+1}{" ln" if kind=="l" else ""}"></i>{I(n)}</span>' for i,n in enumerate(names))+'</div>'
def f_bar(f):
    if f.get('horizontal'):return hbar(f)
    cats=f['cats'];S=f['series'];u=f.get('unit','');st=f.get('stacked')
    if len(S)>4:raise ValueError('tối đa 4 chuỗi')
    for s in S:
        if len(s['values'])!=len(cats):raise ValueError(f'chuỗi "{s["name"]}" có {len(s["values"])} giá trị, cần {len(cats)}')
    if st:hi=max(sum(s['values'][i] for s in S) for i in range(len(cats)));lo=0
    else:
        al=[v for s in S for v in s['values']];hi=max(al+[0]);lo=min(al+[0])
    T=nice(lo,hi);L=max(tw(num(t),12) for t in T)+14;top=36 if u else 26;ph=230;cw=(W-L-8)/len(cats)
    y=lambda v:top+ph-(v-T[0])/(T[-1]-T[0])*ph
    sau=15 if not st and lo<0 and y(lo)>top+ph-12 else 0
    wl=[wrap(c,cw-6,12.5) for c in cats];h=top+ph+18+sau+15*max(map(len,wl))+4
    b=''.join(f'<line class="gr" x1="{L}" x2="{W}" y1="{y(t):.1f}" y2="{y(t):.1f}"/>'+text(L-8,y(t)+4,num(t),'end','ax') for t in T)
    if u:b+=text(0,12,u,'start','ax')
    for i,c in enumerate(cats):
        x0=L+cw*i;n=1 if st else len(S);gw=min(cw*.74,64*n);bw=gw/n;base=0
        for k,s in enumerate(S):
            v=s['values'][i]
            if st:
                a,z=y(base+v),y(base);x=x0+(cw-gw)/2;w=gw;base+=v
            else:
                a,z=min(y(v),y(0)),max(y(v),y(0));x=x0+(cw-gw)/2+bw*k;w=bw-2
            hl=f.get('highlight');cl=f's{k+1}' if hl is None or len(S)>1 or i==hl else 'sm'
            hh=max(z-a-(1.5 if st else 0),.5)
            b+=f'<rect class="{cl}" x="{x:.1f}" y="{a:.1f}" width="{w:.1f}" height="{hh:.1f}" rx="2"><title>{E(c)} · {E(s["name"])}: {num(v)} {E(u)}</title></rect>'
            if st:
                if hh>17 and w>tw(num(v),11.5):b+=text(x+w/2,a+hh/2+4,num(v),c='in')
            elif tw(num(v),11.5)<bw+10:b+=text(x+w/2,(a-5) if v>=0 else (z+13),num(v),c='vl')
        if st:b+=text(x0+cw/2,y(base)-6,num(base),c='vl')
        b+=mtext(x0+cw/2,top+ph+18+sau,wl[i],c='ax')
    b+=f'<line class="bl" x1="{L}" x2="{W}" y1="{y(0):.1f}" y2="{y(0):.1f}"/>'
    return legend([s['name'] for s in S])+svg(h,b,f['title'])
def hbar(f):
    if len(f['series'])>4:raise ValueError('tối đa 4 chuỗi')
    cats=f['cats'];S=f['series'];u=f.get('unit','');L=0
    wl=[wrap(c,190,13) for c in cats];L=max(tw(l,13)+sum(3 for ch in l if ch.isupper()) for w in wl for l in w)+12
    hi=max(v for s in S for v in s['values']);lo=min([0]+[v for s in S for v in s['values']])
    if lo<0:raise ValueError('biểu đồ ngang không nhận số âm')
    if f.get('stacked'):
        hi=max(sum(s['values'][i] for s in S) for i in range(len(cats)));b='';yy=6;k0=(W-L-60)/hi
        for i,c in enumerate(cats):
            g=max(26,15*len(wl[i]))+12;x=L;b+=mtext(L-10,yy+(g-12)/2+5-(len(wl[i])-1)*7.5,wl[i],'end','lb')
            for k,s in enumerate(S):
                v=s['values'][i];w=v*k0
                if v:b+=f'<rect class="s{k+1}" x="{x:.1f}" y="{yy+(g-38)/2:.1f}" width="{max(w-1.5,.5):.1f}" height="26" rx="2"><title>{E(c)} · {E(s["name"])}: {num(v)} {E(u)}</title></rect>'+(text(x+w/2,yy+(g-38)/2+17,num(v),c='in') if w>tw(num(v),12)+4 else '')
                x+=w
            b+=text(x+6,yy+(g-38)/2+17,num(round(sum(s['values'][i] for s in S),6)),'start','vl');yy+=g
        return (f'<div class="un">Đơn vị: {I(u)}</div>' if u else '')+legend([s['name'] for s in S])+svg(yy,b,f['title'])
    n=len(S);bh=18;R=60;b='';yy=6
    for i,c in enumerate(cats):
        g=max(n*(bh+2),15*len(wl[i]))+12
        b+=mtext(L-10,yy+g/2-(len(wl[i])-1)*7.5+4-6,wl[i],'end','lb')
        y0=yy+(g-12-n*(bh+2))/2
        for k,s in enumerate(S):
            v=s['values'][i];w=(W-L-R)*v/(hi or 1);hl=f.get('highlight')
            cl=f's{k+1}' if hl is None or n>1 or i==hl else 'sm'
            b+=f'<rect class="{cl}" x="{L:.1f}" y="{y0+k*(bh+2):.1f}" width="{max(w,1):.1f}" height="{bh}" rx="2"><title>{E(c)} · {E(s["name"])}: {num(v)} {E(u)}</title></rect>'+text(L+w+6,y0+k*(bh+2)+13,num(v),'start','vl')
        yy+=g
    b+=f'<line class="bl" x1="{L:.1f}" x2="{L:.1f}" y1="2" y2="{yy-6:.0f}"/>'
    return (f'<div class="un">Đơn vị: {I(u)}</div>' if u else '')+legend([s['name'] for s in S])+svg(yy,b,f['title'])
def f_line(f):
    S=f['series'];xs=f.get('x');cat=xs is not None and any(isinstance(v,str) for v in xs)
    if len(S)>4:raise ValueError('tối đa 4 chuỗi')
    P=[]
    for s in S:
        if 'pts' in s:P.append([tuple(p) for p in s['pts']])
        else:
            if len(s['values'])!=len(xs):raise ValueError(f'chuỗi "{s["name"]}" lệch số điểm')
            P.append([(i if cat else xs[i],v) for i,v in enumerate(s['values']) if v is not None])
    pts=f.get('points',[]);allx=[p[0] for q in P for p in q]+[p['x'] for p in pts];ally=[p[1] for q in P for p in q]+[p['y'] for p in pts]+[h['y'] for h in f.get('hlines',[])]
    y0=f.get('ymin',min(0,min(ally)) if not f.get('ycut') else min(ally));T=nice(y0,f.get('ymax',max(ally)))
    hide=f.get('hideticks')
    L=(max(tw(num(t),12) for t in T)+14) if not hide else 22
    R=16;top=30;ph=250;h=top+ph+44
    if cat:x0,x1=0,len(xs)-1
    else:
        XT=nice(min(allx+[f.get('xmin',min(allx))]),max(allx),6);x0,x1=(XT[0],XT[-1])
    X=lambda v:L+(v-x0)/((x1-x0) or 1)*(W-L-R);Y=lambda v:top+ph-(v-T[0])/(T[-1]-T[0])*ph
    b=''
    for a in f.get('areas',[]):
        b+=f'<polygon class="ar{a.get("tone",1)}" points="{" ".join(f"{X(p[0]):.1f},{Y(p[1]):.1f}" for p in a["pts"])}"/>'
        if a.get('label'):
            cx=sum(p[0] for p in a['pts'])/len(a['pts']);cy=sum(p[1] for p in a['pts'])/len(a['pts'])
            wl=wrap(a['label'],150,12.5);b+=mtext(X(cx),Y(cy)+4-(len(wl)-1)*7,wl,c='an')
    yr=not cat and x0>=1800 and x1<=2100
    if not hide:b+=''.join(f'<line class="gr" x1="{L}" x2="{W-R}" y1="{Y(t):.1f}" y2="{Y(t):.1f}"/>'+text(L-8,Y(t)+4,num(t),'end','ax') for t in T)
    if cat:
        n=len(xs);step=max(1,math.ceil(n*max(tw(x,12)+8 for x in xs)/(W-L-R)))
        for i in range(0,n,step):b+=text(X(i),top+ph+18,xs[i],'start' if i==0 and tw(xs[i],12)/2>L else 'middle' if i<n-1 else 'end','ax')
    elif not hide:b+=''.join(text(X(t),top+ph+18,str(int(t)) if yr else num(t),'end' if X(t)+tw(num(t),12)/2>W else 'middle','ax') for t in XT)
    b+=f'<line class="bl" x1="{L}" x2="{W-R}" y1="{Y(max(T[0],0) if T[-1]>0 else T[0]):.1f}" y2="{Y(max(T[0],0) if T[-1]>0 else T[0]):.1f}"/>'
    if hide:b+=f'<line class="bl" x1="{L}" x2="{L}" y1="{top}" y2="{top+ph}"/>'
    if f.get('ylabel'):b+=text(0,13,f['ylabel'],'start','ax')
    if f.get('xlabel'):b+=text(W-R,h-6,f['xlabel'],'end','ax')
    for v in f.get('vlines',[]):
        vx=v['x']
        if cat and isinstance(vx,str):vx=xs.index(vx)
        b+=f'<line class="dl" x1="{X(vx):.1f}" x2="{X(vx):.1f}" y1="{top}" y2="{top+ph}"/>'
        if v.get('label'):b+=text(X(vx)+(5 if X(vx)<W*.65 else -5),top+10,v['label'],'start' if X(vx)<W*.65 else 'end','an')
    for v in f.get('hlines',[]):
        b+=f'<line class="dl" x1="{L}" x2="{W-R}" y1="{Y(v["y"]):.1f}" y2="{Y(v["y"]):.1f}"/>'
        if v.get('label'):lf=v.get('side')=='left';b+=text(L+4 if lf else W-R,Y(v['y'])-5,v['label'],'start' if lf else 'end','an')
    for k,q in enumerate(P):
        d=' '.join(f'{X(a):.1f},{Y(c):.1f}' for a,c in q)
        b+=f'<polyline class="l{k+1}{" ds" if S[k].get("dash") else ""}" points="{d}"/>'
        if len(q)<=14:
            b+=''.join(f'<circle class="s{k+1} dt" cx="{X(a):.1f}" cy="{Y(c):.1f}" r="3.5"><title>{E(S[k]["name"])}: {num(c)}</title></circle>' for a,c in q) if 'values' in S[k] else ''
    for p in pts:
        px=xs.index(p['x']) if cat and isinstance(p['x'],str) else p['x']
        b+=f'<circle class="pt" cx="{X(px):.1f}" cy="{Y(p["y"]):.1f}" r="5"/>'
        if p.get('label'):
            r=X(px)<W*.62;wl=wrap(p['label'],170,12.5);dy=p.get('dy',-9);b+=mtext(X(px)+(9 if r else -9),Y(p['y'])+dy-(len(wl)-1)*15*(1 if dy<0 else 0),wl,'start' if r else 'end','an')
    return legend([s['name'] for s in S],'l')+svg(h,b,f['title'])
def f_map(f):
    top=8;ph=360;L=30;b=''
    X=lambda v:L+v/10*(W-L-8);Y=lambda v:top+ph-v/10*ph
    b+=f'<rect class="bx" x="{L}" y="{top}" width="{W-L-8}" height="{ph}" rx="6"/><line class="gr" x1="{X(5)}" x2="{X(5)}" y1="{top}" y2="{top+ph}"/><line class="gr" x1="{L}" x2="{W-8}" y1="{Y(5)}" y2="{Y(5)}"/>'
    for q,(qx,qy) in zip(f.get('quads',[]),((2.5,9.45),(7.5,9.45),(2.5,.35),(7.5,.35))):b+=text(X(qx),Y(qy),q,c='qd')
    for it in f['items']:
        if not(0<=it['x']<=10 and 0<=it['y']<=10):raise ValueError('toạ độ map phải 0–10')
        r=it.get('size',2)*3+3;t=it.get('tone',1);b+=f'<circle class="s{t} bub" cx="{X(it["x"]):.1f}" cy="{Y(it["y"]):.1f}" r="{r}"/>'
        rt=X(it['x'])+r+tw(it['label'])<W-14;b+=text(X(it['x'])+(r+5 if rt else -r-5),Y(it['y'])+4,it['label'],'start' if rt else 'end','lb')
    b+=text((W+L)/2,top+ph+22,'← '+f['xaxis'][0]+' · '+f['xaxis'][1]+' →',c='ax')
    b+=f'<g transform="rotate(-90 14 {top+ph/2})">'+text(14,top+ph/2+4,'← '+f['yaxis'][0]+' · '+f['yaxis'][1]+' →',c='ax')+'</g>'
    return svg(top+ph+32,b,f['title'])
def f_waterfall(f):
    run=0;bars=[]
    for it in f['items']:
        n,v=it[0],it[1];tot=len(it)>2
        if tot:
            if bars and abs(run-v)>max(1e-6,abs(v)*.002) and it[2]=='total':raise ValueError(f'thác nước không khớp ở "{n}": cộng dồn {run} ≠ {v}')
            bars.append((n,0,v,v,1));run=v
        else:bars.append((n,run,run+v,v,0));run+=v
    T=nice(min(0,min(min(b[1],b[2]) for b in bars)),max(max(b[1],b[2]) for b in bars));top=36 if f.get('unit') else 26;ph=230;L=max(tw(num(t),12) for t in T)+14;cw=(W-L-4)/len(bars)
    wl=[wrap(x[0],cw-4,12) for x in bars];Y=lambda v:top+ph-(v-T[0])/(T[-1]-T[0])*ph
    b=''.join(f'<line class="gr" x1="{L}" x2="{W}" y1="{Y(t):.1f}" y2="{Y(t):.1f}"/>'+text(L-8,Y(t)+4,num(t),'end','ax') for t in T)
    if f.get('unit'):b+=text(0,12,f['unit'],'start','ax')
    for i,(n,a,z,v,t) in enumerate(bars):
        x=L+cw*i+cw*.13;w=cw*.74;hi=max(a,z);lo=min(a,z);cl='s1' if t else ('up' if v>=0 else 'dn')
        b+=f'<rect class="{cl}" x="{x:.1f}" y="{Y(hi):.1f}" width="{w:.1f}" height="{max(Y(lo)-Y(hi),1):.1f}" rx="2"><title>{E(n)}: {num(v)}</title></rect>'+text(x+w/2,Y(hi)-6,('+' if v>0 and not t else '')+num(v),c='vl')+mtext(x+w/2,top+ph+18,wl[i],c='ax')
        if i<len(bars)-1:b+=f'<line class="cn" x1="{x+w:.1f}" x2="{x+cw:.1f}" y1="{Y(z):.1f}" y2="{Y(z):.1f}"/>'
    b+=f'<line class="bl" x1="{L}" x2="{W}" y1="{Y(0):.1f}" y2="{Y(0):.1f}"/>'
    return svg(top+ph+22+15*max(map(len,wl)),b,f['title'])
def f_gantt(f):
    T=f['tasks'];end=max(t['start']+t['len'] for t in T);L=min(230,max(tw(t['t']) for t in T)+14);k=(W-L-10)/end;b='';st=max(1,round(end/12))
    for x in range(0,int(end)+1,st):b+=f'<line class="gr" x1="{L+k*x:.1f}" x2="{L+k*x:.1f}" y1="22" y2="{26+len(T)*28}"/>'+text(L+k*x,14,x,c='ax')
    for i,t in enumerate(T):
        y=28+i*28;b+=text(L-8,y+15,t['t'],'end','lb')+f'<rect class="{"s2" if t.get("crit") else "s1"}" x="{L+k*t["start"]:.1f}" y="{y}" width="{max(k*t["len"]-2,2):.1f}" height="20" rx="3"><title>{E(t["t"])}: {num(t["len"])} {E(f.get("unit",""))}</title></rect>'
    lg='<div class="lg"><span><i class="k1"></i>%s</span><span><i class="k2"></i>%s</span></div>'%tuple(E(x) for x in f.get('legend',['Có thể xê dịch','Critical path (đường găng)'])) if any(t.get('crit') for t in T) else ''
    return (f'<div class="un">Trục ngang: {I(f["unit"])}</div>' if f.get('unit') else '')+lg+svg(34+len(T)*28,b,f['title'])
def box(s,cl='',tag='div'):
    if isinstance(s,str):s={'t':s}
    return f'<{tag} class="b {cl}{" t"+str(s["tone"]) if s.get("tone") else ""}"><b>{I(s["t"])}</b>'+(f'<span>{I(s["d"])}</span>' if s.get('d') else '')+f'</{tag}>'
def f_flow(f):
    return '<ol class="flow">'+''.join(box(s,tag='li') for s in f['steps'])+'</ol>'+(f'<p class="loop">↺ {I(f["loop"])}</p>' if f.get('loop') else '')
def f_cycle(f):
    n=len(f['steps'])
    if not 3<=n<=8:raise ValueError('cycle cần 3–8 bước')
    o='<div class="cyc">'+'<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="36"/></svg>'
    for i,s in enumerate(f['steps']):
        a=-math.pi/2+2*math.pi*i/n;s={'t':s} if isinstance(s,str) else dict(s);s['t']=f'{i+1}. '+s['t'];o+=box(s).replace('<div class="b','<div style="left:%.1f%%;top:%.1f%%" class="b'%(50+36*math.cos(a),50+38*math.sin(a)),1)
    return o+(f'<div class="ctr">{I(f["center"])}</div>' if f.get('center') else '')+'</div>'
def f_matrix(f):
    c=f['cols'];r=f['rows'];o=f'<div class="tw"><table class="mx"><thead><tr><th>{I(f.get("corner",""))}</th>'+''.join(f'<th>{I(x)}</th>' for x in c)+'</tr></thead><tbody>'
    if len(f['cells'])!=len(r) or any(len(x)!=len(c) for x in f['cells']):raise ValueError('ma trận lệch số ô')
    for a,row in zip(r,f['cells']):o+=f'<tr><th>{I(a)}</th>'+''.join(box(x,tag='td') for x in row)+'</tr>'
    return o+'</tbody></table></div>'
def f_pyramid(f):
    n=len(f['levels']);return '<div class="pyr">'+''.join(box(l).replace('<div class="b','<div style="width:%d%%" class="b'%(46+54*i/max(n-1,1)),1) for i,l in enumerate(f['levels']))+'</div>'
def f_funnel(f):
    m=f['levels'][0]['v'];o='<div class="fun">';pv=None
    for l in f['levels']:
        p='' if pv is None else f' · giữ {num(round(l["v"]/pv*100,1))}%';pv=l['v'];o+=f'<div class="fr"><span>{I(l["t"])}</span><div><i style="width:{max(l["v"]/m*100,.6):.1f}%"></i></div><em>{num(l["v"])}{p}</em></div>'
    return o+'</div>'
def f_timeline(f):
    return '<ol class="tl">'+''.join(f'<li><em>{I(s["when"])}</em><b>{I(s["t"])}</b>'+(f'<span>{I(s["d"])}</span>' if s.get('d') else '')+'</li>' for s in f['items'])+'</ol>'
def f_tree(f):
    def r(n):
        n={'t':n} if isinstance(n,str) else n
        return '<li>'+box(n)+('<ul>'+''.join(map(r,n['c']))+'</ul>' if n.get('c') else '')+'</li>'
    return '<ul class="tree">'+r(f['root'])+'</ul>'
def f_compare(f):
    return '<div class="cmp">'+''.join(f'<div class="b{" t"+str(c["tone"]) if c.get("tone") else ""}"><b>{I(c["t"])}</b><ul>'+''.join(f'<li>{I(i)}</li>' for i in c['items'])+'</ul></div>' for c in f['cols'])+'</div>'
def f_hub(f):
    it=f['items'];k=(len(it)+1)//2
    return '<div class="hub"><div class="sd">'+''.join(map(box,it[:k]))+'</div>'+box(f['center'],'core')+'<div class="sd">'+''.join(map(box,it[k:]))+'</div></div>'
def f_stats(f):
    return '<div class="sts">'+''.join(f'<div><strong>{I(s["v"])}</strong><b>{I(s["t"])}</b>'+(f'<span>{I(s["d"])}</span>' if s.get('d') else '')+'</div>' for s in f['items'])+'</div>'
def render(f):
    k='f_'+f.get('type','')
    if k not in globals():raise ValueError('loại hình lạ: '+str(f.get('type')))
    if not f.get('title'):raise ValueError('hình thiếu title')
    return globals()[k](f)
