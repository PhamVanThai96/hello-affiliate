"""Bộ chuyển LaTeX (tập con) -> MathML. Lệnh lạ sẽ báo lỗi thay vì in ra chữ hỏng."""
import re
from html import escape
SYM_I={k:v for k,v in dict(alpha='α',beta='β',gamma='γ',delta='δ',epsilon='ϵ',varepsilon='ε',eta='η',theta='θ',lambda_='λ',mu='μ',nu='ν',pi='π',rho='ρ',sigma='σ',tau='τ',phi='ϕ',varphi='φ',chi='χ',psi='ψ',omega='ω',Gamma='Γ',Delta='Δ',Theta='Θ',Lambda='Λ',Pi='Π',Sigma='Σ',Phi='Φ',Psi='Ψ',Omega='Ω',ell='ℓ',infty='∞',top='⊤',partial='∂').items()}
SYM_I['lambda']=SYM_I.pop('lambda_')
SYM_O=dict(times='×',cdot='·',approx='≈',pm='±',le='≤',leq='≤',ge='≥',geq='≥',ne='≠',neq='≠',to='→',rightarrow='→',leftarrow='←',Rightarrow='⇒',Longleftrightarrow='⟺',Leftrightarrow='⇔',uparrow='↑',downarrow='↓',sim='∼',propto='∝',mid='|',div='÷',equiv='≡',cap='∩',cup='∪',dots='…',ldots='…',cdots='⋯',lvert='|',rvert='|',lceil='⌈',rceil='⌉',lfloor='⌊',rfloor='⌋',circ='∘',prime='′',ll='≪',gg='≫',forall='∀',star='⋆',notin='∉')
SYM_O['in']='∈'
FUNC={'ln','log','exp','max','min','sin','cos','Pr','det','arg'}
BIG={'sum':'∑','prod':'∏','int':'∫'}
SPACE={'quad':'1em','qquad':'2em',',':'0.17em',';':'0.28em',' ':'0.33em','!':'0em',':':'0.22em'}
TOK=re.compile(r'\\[a-zA-Z]+|\\.|\d+(?:[.,]\d+)*|\s+|[^\\]',re.S)
class MathErr(Exception):pass
class P:
    def __init__(s,src,disp):
        s.src=src;s.t=TOK.findall(src);s.i=0;s.disp=disp
    def peek(s):
        while s.i<len(s.t) and s.t[s.i].isspace():s.i+=1
        return s.t[s.i] if s.i<len(s.t) else None
    def nxt(s):
        x=s.peek()
        if x is None:raise MathErr('hết công thức đột ngột: '+s.src)
        s.i+=1;return x
    def raw(s):
        if s.nxt()!='{':raise MathErr('thiếu { sau lệnh chữ: '+s.src)
        d=1;o=''
        while s.i<len(s.t):
            x=s.t[s.i];s.i+=1
            if x=='{':d+=1
            elif x=='}':
                d-=1
                if d==0:return o
            o+={'\\%':'%','\\$':'$','\\_':'_','\\&':'&','\\ ':' ','\\,':' '}.get(x,x)
        raise MathErr('thiếu }: '+s.src)
    def arg(s):
        if s.peek()=='{':
            s.nxt();r=s.row(('}',));s.nxt();return r
        return s.atom()
    def row(s,stop=()):
        out=[]
        while True:
            x=s.peek()
            if x is None:
                if stop:raise MathErr('thiếu dấu đóng %s: %s'%(stop,s.src))
                break
            if x in stop:break
            out.append(s.item())
        return '<mrow>'+''.join(out)+'</mrow>'
    def item(s):
        limits=False
        x=s.peek()
        if x and x[0]=='\\' and (x[1:] in ('sum','prod','max','min','underbrace','overbrace')):limits=True
        ub=x in('\\underbrace','\\overbrace')
        b=s.atom();sub=sup=None
        while s.peek() in('_','^',"'"):
            k=s.nxt()
            if k=='_':sub=s.arg()
            elif k=='^':sup=s.arg()
            else:sup='<mo>′</mo>'
        lim=limits and (s.disp or ub)
        if sub and sup:return ('<munderover>%s%s%s</munderover>' if lim else '<msubsup>%s%s%s</msubsup>')%(b,sub,sup)
        if sub:return ('<munder>%s%s</munder>' if lim else '<msub>%s%s</msub>')%(b,sub)
        if sup:return ('<mover>%s%s</mover>' if lim else '<msup>%s%s</msup>')%(b,sup)
        return b
    def delim(s):
        x=s.nxt()
        if x=='.':return ''
        if x[0]=='\\':
            n=x[1:]
            if n in '{}':return n
            if n=='|':return '‖'
            if n in SYM_O:return SYM_O[n]
            raise MathErr('dấu ngoặc lạ '+x)
        return x
    def atom(s):
        x=s.nxt()
        if x=='{':
            r=s.row(('}',));s.nxt();return r
        if x in('_','^'):raise MathErr('chỉ số không có gốc: '+s.src)
        if x=='}':raise MathErr('thừa }: '+s.src)
        if x[0].isdigit():return '<mn>%s</mn>'%x
        if x=='-':return '<mo>−</mo>'
        if x=='&':raise MathErr('& ngoài môi trường aligned: '+s.src)
        if x[0]!='\\':
            if x.isalpha():return '<mi>%s</mi>'%escape(x)
            if x in '()[]|':return '<mo stretchy="false">%s</mo>'%x
            if x=='%':return '<mo form="postfix" lspace="0" rspace="0.1em">%</mo>'
            return '<mo>%s</mo>'%escape(x)
        n=x[1:]
        if n in('text','mathrm','textrm','operatorname','mbox'):
            t=s.raw();return '<mtext>%s</mtext>'%escape(t).replace(' ','\u00a0')
        if n in('textbf','mathbf','boldsymbol'):
            if n=='textbf':return '<mtext mathvariant="bold" style="font-weight:700">%s</mtext>'%escape(s.raw())
            return '<mrow style="font-weight:700">%s</mrow>'%s.arg()
        if n in('frac','dfrac','tfrac'):
            a=s.arg();b=s.arg();return '<mfrac>%s%s</mfrac>'%(a,b)
        if n=='sqrt':
            if s.peek()=='[':
                s.nxt();k=s.row((']',));s.nxt();a=s.arg();return '<mroot>%s%s</mroot>'%(a,k)
            return '<msqrt>%s</msqrt>'%s.arg()
        if n=='binom':
            a=s.arg();b=s.arg();return '<mrow><mo>(</mo><mfrac linethickness="0">%s%s</mfrac><mo>)</mo></mrow>'%(a,b)
        if n in('bar','hat','overline','tilde','vec'):
            return '<mover accent="true">%s<mo stretchy="%s">%s</mo></mover>'%(s.arg(),'true' if n=='overline' else 'false',{'bar':'‾','overline':'‾','hat':'^','tilde':'~','vec':'→'}[n])
        if n=='underbrace':return '<munder>%s<mo stretchy="true">⏟</mo></munder>'%s.arg()
        if n=='overbrace':return '<mover>%s<mo stretchy="true">⏞</mo></mover>'%s.arg()
        if n=='boxed':return '<mrow style="border:1px solid;padding:.25em .4em">%s</mrow>'%s.arg()
        if n=='left':
            l=s.delim();r=s.row(('\\right',));s.nxt();e=s.delim()
            f=lambda c:'<mo stretchy="true">%s</mo>'%escape(c) if c else ''
            return '<mrow>%s%s%s</mrow>'%(f(l),r,f(e))
        if n in('big','bigl','bigr','Big','Bigl','Bigr','bigg'):return '<mo minsize="1.3em">%s</mo>'%escape(s.delim())
        if n=='begin':
            env=s.raw();rows=[[]]
            while True:
                rows[-1].append(s.row(('&','\\\\','\\end')))
                k=s.nxt()
                if k=='\\\\':rows.append([])
                if k=='\\end':
                    if s.raw()!=env:raise MathErr('begin/end lệch: '+s.src)
                    break
            if env not in('aligned','cases','pmatrix','bmatrix','matrix'):raise MathErr('môi trường lạ '+env)
            rows=[r for r in rows if any(c!='<mrow></mrow>' for c in r)]
            al={'aligned':lambda j:'right' if j%2==0 else 'left','cases':lambda j:'left'}.get(env,lambda j:'center')
            tb='<mtable%s>%s</mtable>'%(' displaystyle="true"' if env=='aligned' else '',''.join('<mtr>%s</mtr>'%''.join('<mtd style="text-align:%s;%s">%s</mtd>'%(al(j),'padding-left:0;padding-right:0' if env=='aligned' else '',c) for j,c in enumerate(r)) for r in rows))
            L,R={'cases':('{',''),'pmatrix':('(',')'),'bmatrix':('[',']')}.get(env,('',''))
            f=lambda c:'<mo stretchy="true">%s</mo>'%c if c else ''
            return '<mrow>%s%s%s</mrow>'%(f(L),tb,f(R))
        if n in SPACE:return '<mspace width="%s"/>'%SPACE[n]
        if n in FUNC:return '<mi>%s</mi><mspace width="0.1em"/>'%n if n not in('max','min') else '<mi>%s</mi>'%n
        if n in BIG:return '<mo largeop="true">%s</mo>'%BIG[n]
        if n in SYM_I:return '<mi>%s</mi>'%SYM_I[n]
        if n in SYM_O:
            return '<mo stretchy="false">%s</mo>'%SYM_O[n]
        if n=='%':return '<mo form="postfix" lspace="0" rspace="0.1em">%</mo>'
        if n in '${}_&#':return '<mo stretchy="false">%s</mo>'%escape(n)
        if n=='|':return '<mo>‖</mo>'
        raise MathErr('lệnh LaTeX không hỗ trợ: %s trong %s'%(x,s.src))
def tomml(src,disp=False):
    src=src.replace('{,}',',')
    p=P(src.strip(),disp);r=p.row()
    return '<math%s>%s</math>'%(' display="block"' if disp else '',r)
