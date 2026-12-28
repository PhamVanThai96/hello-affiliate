#!/usr/bin/env python3
"""Tạo bản đăng web (claude.ai) từ file sách đã ghép: python3 web.py <file ra>
Khung claude.ai chặn in, tải file và hộp hỏi xác nhận nên bản này ẩn các nút đó. Nội dung sách giữ nguyên."""
import re,sys
from pathlib import Path
s=(Path(__file__).parent.parent/'Tu-Quan-Nho-Den-Doanh-Nghiep-Lon-Sach-MBA.html').read_text(encoding='utf-8')
h,b=s.split('</head>',1);h=h[h.index('<style>'):]
b=b[b.index('<body'):];b=b[b.index('>')+1:].rsplit('</body>',1)[0]
def doi(t,a,c):
    assert t.count(a)==1,(a,t.count(a));return t.replace(a,c)
b=doi(b,'<button id="pr" class="h" aria-label="In sách">','<button id="pr" class="h" aria-label="In sách" hidden>')
for i in('exj','imj','ext'):b=doi(b,f'id="{i}"',f'id="{i}" hidden')
for x,y in(('<h3>Sao lưu</h3><p class="hp">Ghi chú nằm trong trình duyệt này. Hãy lưu ra file để giữ lâu dài hoặc chuyển sang máy khác.</p>','<p class="hp">Ghi chú nằm trong trình duyệt này, chỉ mình bạn thấy. Đổi máy hoặc xoá dữ liệu duyệt web thì ghi chú sẽ mất.</p>'),
 ('Trình duyệt không cho lưu. Hãy dùng Lưu ra file trong mục Ghi chú để khỏi mất.','Trình duyệt không cho lưu, ghi chú sẽ mất khi đóng trang.'),
 (' Mọi thứ chạy ngay trong một file, không cần mạng.',''),
 ('nên thỉnh thoảng hãy bấm Lưu ra file để giữ một bản, nhất là trước khi đổi máy hoặc xoá dữ liệu duyệt web.','chỉ mình bạn thấy, và sẽ mất nếu bạn đổi máy hoặc xoá dữ liệu duyệt web.')):b=doi(b,x,y)
d='<title>Từ quán nhỏ đến doanh nghiệp lớn</title>\n<meta name="claude:search" content="Sách MBA tiếng Việt cho người mới, chủ quán và chủ doanh nghiệp nhỏ. 151 chương về kinh tế, chiến lược, marketing, kế toán, tài chính, vận hành, nhân sự, công nghệ, khởi nghiệp, đàm phán và pháp luật. Người đọc lật từng chương, tìm kiếm, tra thuật ngữ, đặt dấu trang và ghi chú. Giao diện sách điện tử nền tối, đổi được sang nền sáng.">\n'
Path(sys.argv[1]).write_text(d+h+'<style>#top [hidden],.ui [hidden]{display:none!important}</style>\n'+b,encoding='utf-8')
print('Đã ghi',sys.argv[1])
