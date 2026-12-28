# Giao việc cho người viết một phần

Bạn là tác giả của MỘT phần trong sách. Thư mục làm việc: /Users/phamvannam/Documents/GitHub/hello-affiliate/mba-quan-tri-doanh-nghiep/97-Books/_nguon (gọi là NGUON). Kho kiến thức ở thư mục cha của 97-Books.

Trình tự:
1. Đọc hết NGUON/QUY-UOC.md (bắt buộc theo từng dòng), NGUON/toc.py (đề cương, nguồn của từng chương), NGUON/chuong/p00c02.md và p00c03.md (mẫu văn phong, cú pháp).
2. Với mỗi chương: xem mục lục file nguồn (`grep -n '^#'`), đọc kỹ phần lý thuyết và chi tiết, đọc lướt case và phần SME, chọn ý. Trong toc.py nguồn ghi tắt, ví dụ `8-ECONOMICS/01` là file bắt đầu bằng `01-` trong thư mục đó. File lớn thì đọc theo đoạn. Thư mục `*-agent-skill/` cùng chỗ (05-glossary.yaml, 06-formulas-index.yaml) là bản chưng cất, tiện dò xem có sót khái niệm không.
3. Viết lại bằng lời của bạn thành một chương sách. Đừng sao chép, đừng đổi bảng thành bảng. Khái niệm nào trong nguồn thuộc kiến thức chuẩn MBA thì phải có mặt trong chương.
4. Thiếu kiến thức chuẩn mà nguồn không có: bổ sung. Dữ kiện dễ cũ: tra WebSearch (dùng ToolSearch "select:WebSearch,WebFetch" nếu chưa có) rồi ghi mốc và nguồn.
5. Viết xong mỗi chương chạy ngay `python3 build.py --check pXXcYY` trong NGUON, sửa đến 0 lỗi và không còn dòng `văn:`.
6. Xong cả phần: đọc lại từ đầu đến cuối như độc giả mới, sửa chỗ khó hiểu, lặp giữa các chương, tình huống truyện giống nhau. Chạy lại `--check pXX`.

Giới hạn: chỉ tạo/sửa file `chuong/pXX*.md` thuộc phần của bạn. Không sửa build.py, figures.py, mathml.py, khung.html, toc.py, QUY-UOC.md hay file nguồn; công cụ có lỗi hay thiếu thì báo lại và tìm cách viết khác. Không commit git. Không tự giao tiếp cho agent khác. File tạm để trong scratchpad.

Báo cáo cuối (dưới 350 từ, tiếng Việt): trạng thái check; lỗi kiến thức/số liệu phát hiện trong file nguồn (file, chỗ, đúng là gì); các dữ kiện đã tra web kèm mốc; điều chưa chắc hoặc chưa kiểm được; gợi ý cho người biên tập.
