# Tìm đoạn dồn chữ, dồn số. python3 do-doan.py [pXX] [--ngan]
import re,glob,sys,collections
a=[x for x in sys.argv[1:] if x[0]!='-'];ngan='--ngan' in sys.argv
KH={'fig','svg','check','formula','read'}
def doan(f):
    kh='';ln=open(f).read().split('\n')
    for i,l in enumerate(ln,1):
        m=re.match(r':::\s*(\w+)',l)
        if m:kh=m[1];continue
        if l.strip()==':::':kh='';continue
        if kh in KH or not l.strip() or re.match(r'\s*(\||#|\[\^\d+\]:|\$\$|\{)',l):continue
        t=re.sub(r'\{\{([^|{}]+)\|[^{}]*\}\}',r'\1',l);t=re.sub(r'\[\[\w+\]\]|\[\^\w+\]','',t);t=re.sub(r'\$[^$]*\$','CT',t)
        yield i,kh,t
def ly(t):
    n=len(t.split());so=len(re.findall(r'(?<![\w.,])\d[\d.,]*',t));r=[]
    if len(re.findall(r'(?<!\w)\(([a-e]|[1-9])\) ',t))>=2:r.append('gộp (a)(b)')
    if len(re.findall(r'\b(?:Bước|Cách|Phương án|Kịch bản|Trường hợp|Năm|Tháng|Tuần|Ngày) (?:[1-9]|[A-D])\b[^.]{0,40}[:,]',t))>=3:r.append('gộp bước')
    if len(re.findall(r' [=≈] ',t))>=3:r.append('gộp phép tính')
    if so>=12 and n<140 or so>=9 and so/n>.16:r.append('dồn số')
    if len(re.findall(r'\(\d+%\)',t))>=3:r.append('trọng số')
    if n>105:r.append('dài')
    return r,n,so
if __name__=='__main__':
    T=collections.Counter();P=collections.Counter()
    for f in sorted(glob.glob('chuong/*.md')):
        c=f[7:13]
        if a and not c.startswith(tuple(a)):continue
        for i,kh,t in doan(f):
            r,n,so=ly(t)
            if r:
                P[c[:3]]+=1
                for x in r:T[x]+=1
                if not ngan:print(f'{c}:{i} [{kh}] {"; ".join(r)} · {n} từ {so} số · {t[:90]}')
    print(dict(P),sum(P.values()),dict(T))
