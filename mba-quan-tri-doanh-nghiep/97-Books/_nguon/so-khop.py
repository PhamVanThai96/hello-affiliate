# So số liệu, link, chú thích trước và sau khi chia đoạn. python3 so-khop.py <thư mục bản cũ> [pXX]
import re,glob,sys,os,collections as C
cu=sys.argv[1];p=sys.argv[2:] or ['p'];loi=0
def g(t):
    t=re.sub(r'(?m)^(\s*)\d+\. ',r'\1',t)
    return C.Counter(x.strip('.,') for x in re.findall(r'\d[\d.,]*',t)),C.Counter(re.findall(r'\[\[\w+\]\]|\[\^\w+\]|\{\{[^|]+\|',t)),len(re.sub(r'[|\-*#:]+',' ',t).split())
for f in sorted(glob.glob('chuong/*.md')):
    c=os.path.basename(f)
    if not c.startswith(tuple(p)):continue
    a,b=open(f'{cu}/{c}').read(),open(f).read()
    if a==b:continue
    (n1,l1,w1),(n2,l2,w2)=g(a),g(b);m,th=n1-n2,n2-n1
    if m or th or l1!=l2 or abs(w1-w2)>w1*.03:
        loi+=1;print(c[:6],'mất',dict(m),'thêm',dict(th),'link',dict((l1-l2)+(l2-l1)),'từ',w1,'→',w2)
print('chương lệch:',loi)
