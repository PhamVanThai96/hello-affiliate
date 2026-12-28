"""Đo khuôn lặp: python3 do-khuon.py [thư mục chương]. In kiểu mở, kiểu kết, cảnh kết bằng dấu hỏi, cử chỉ sáo."""
import re,glob,sys,collections as C
D=sys.argv[1] if len(sys.argv)>1 else 'chuong';F=[f for f in sorted(glob.glob(D+'/p*.md')) if '/p00' not in f]
op=C.Counter();ed=C.Counter();q=0;g=C.Counter();W=0
for f in F:
    s=open(f).read();W+=len(s.split());b=re.sub(r'(?s)^:::check.*?^:::$','',s,flags=re.M)
    top=b.split('\n## ')[0];m=re.search(r'(?m)^:::\s*(\w+)',top);op[m[1] if m else 'văn xuôi/bảng']+=1
    k=[x for x in re.findall(r'(?m)^:::\s*(\w+)',b) if x not in('read','fig','svg')];ed[' > '.join(k[-2:])]+=1
    t=re.search(r'(?ms)^:::\s*scene.*?\n(.*?)\n:::',b);q+=bool(t and t[1].rstrip(' "*').endswith('?'))
    for p in('Sau chương này','im lặng','im một lúc','ông ai trả lời','khựng','gãi đầu','ngẩng lên','thở dài','gật gù','nhún vai','rót trà'):g[p]+=len(re.findall(p,b))
print(len(F),'chương,',W,'từ thô');print('Mở :',dict(op.most_common()));print('Kết:',dict(ed.most_common(12)));print('Cảnh kết bằng dấu hỏi:',q);print('Sáo:',dict(g))
