"""python3 do-that.py : soát sau khi thay chuyện hư cấu bằng chuyện thật. In tên cũ còn sót, chương thiếu nguồn, chuyện mở trùng nhau."""
import re,sys
from pathlib import Path
from collections import defaultdict
ten=r'Gió Lành|\bLinh\b|\bQuân\b|\bMinh\b(?! (?:Phú|Long|Khai|Tuệ|Trị|Hoà|Hòa|Thư))|\bVy\b|\bHà\b(?! (?:Nội|Nam|Tĩnh|Giang|Lan|Đông|Tiên|Đô|Phát))|Chú Bảy|chú Bảy|[Tt]hầy Đức|Phố Lớn|Anh Tâm|anh Tâm|Cầu Đất|Gò Vấp'
sot=0;mo=defaultdict(list)
for f in sorted(Path('chuong').glob('p*.md')):
    t=f.read_text(encoding='utf-8')
    x=[t[max(0,m.start()-25):m.end()+25].replace('\n',' ') for m in re.finditer(ten,t)]
    n=len(re.findall(r'^\[\^\w+\]:',t,re.M));u=len(re.findall(r'https?://',t));cf=len(re.findall('cà phê',t,re.I))
    loi=[]
    if x:loi.append(f'tên cũ {len(x)}: '+' | '.join(x[:3]))
    if n<2 and not f.name.startswith('p00'):loi.append(f'chỉ {n} chú nguồn, {u} đường dẫn')
    if cf>12:loi.append(f'"cà phê" {cf} lần')
    th=re.search(r':::scene(.*?)\n:::',t,re.S);h=t.split('\n')[0][2:]
    if '--mo' in sys.argv:print(f.stem,h,'|',(th.group(1).strip()[:110].replace('\n',' / ') if th else '(không có cảnh mở)'))
    if loi:sot+=1;print(f.stem,'·',' ; '.join(loi)[:330]) if '--mo' not in sys.argv else None
print(sot,'chương cần xem')
