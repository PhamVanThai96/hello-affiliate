# Quy ước viết sách "Từ quán nhỏ đến doanh nghiệp lớn"

> **ĐỌC `../BOOK-RULE.md` TRƯỚC.** File ấy là bản luật đang có hiệu lực. File này giữ lại để tra chi tiết cú pháp hình; chỗ nào khác nhau thì theo BOOK-RULE.

> Từ tháng 12/2026: cách mở, cách kết và khối "Đào sâu" theo PHA-KHUON.md và DAO-SAU.md; hai file ấy thay cho quy định "chương nào cũng có scene và summary" ở mục 1.

Sách MBA tiếng Việt cho người mới: chủ quán, chủ shop, người đi làm chưa học kinh tế. Tiêu chuẩn: một người 25 tuổi chưa học quản trị đọc một lần là hiểu, làm theo được, và một giảng viên MBA đọc không bắt được lỗi kiến thức.

## 1. Cấu trúc một chương (file `chuong/pXXcYY.md`, UTF-8, xuống dòng LF)

Độ dài phần văn: 1.300 đến 2.000 từ (đếm theo dấu cách; `build.py --check` in số từ). Chương công thức nặng có thể tới 2.400. Đủ kiến thức cốt lõi của file nguồn, bỏ phần lặp, bảng mẫu dài dòng, case trùng ý.

```
# Tên chương (đúng như trong toc.py)
> Câu dẫn: một hoặc hai câu, nói người đọc sẽ làm được gì sau chương này.

:::scene Tên cảnh ngắn
Cảnh truyện 120-220 từ: Linh và người của Gió Lành vấp đúng vấn đề của chương. Có thoại, có con số, kết bằng câu hỏi bỏ ngỏ.
:::

## Mục 1 ...
```
Trong thân bài dùng `##` (4 đến 7 mục) và `###`. Không dùng `#`. Tiêu đề viết như câu thường, nói nội dung, ví dụ "Vì sao tiền hôm nay đáng giá hơn tiền ngày mai" thay vì "Khái niệm". Không ghi số thứ tự mục.

Mạch nên có: trực giác đời thường trước → khái niệm và định nghĩa → công thức kèm vì sao có dạng đó → tính thử với Gió Lành → chuyện thật ở doanh nghiệp thật → áp dụng cho doanh nghiệp nhỏ → hiểu lầm hay gặp → tóm tắt → bài tự làm có lời giải. Không ép mọi chương theo đúng một thứ tự; chọn mạch hợp với nội dung.

Mỗi chương BẮT BUỘC có: 1 `scene`, ít nhất 1 `why`, ít nhất 1 `example` (có tính toán hoặc phân tích từng bước), ít nhất 2 hình (`fig` hoặc `svg`), `warn` hoặc mục hiểu lầm, 1 `summary` (3-6 gạch đầu dòng), 1 `try` + 1 `answer`, từ 5 đến 12 thuật ngữ chú giải `{{...|...}}`, và chú thích nguồn `[^1]` khi nêu dữ kiện thật. Chương có công thức: khối `formula` cho 1-4 công thức cốt lõi. Có `case` khi có chuyện thật đáng tin.

## 2. Cú pháp

Khối, mở `:::tên Tiêu đề tùy chọn`, đóng bằng dòng `:::` riêng. KHÔNG lồng khối vào nhau (hình không đặt trong example; đặt ngay sau).
- `scene` cảnh truyện · `why` vì sao công thức/khung có dạng này · `example` tính thử · `steps` quy trình · `case` chuyện thật · `sme` áp dụng cho doanh nghiệp nhỏ · `note` ghi nhớ · `warn` dễ nhầm · `summary` tóm tắt · `try` bài tập · `answer` lời giải (tự ẩn, bấm mới mở) · `quote` trích dẫn (hạn chế) · `formula Tên công thức` (tiêu đề bắt buộc; nội dung: `$$...$$` rồi giải thích từng ký hiệu; các khối này được gom thành phụ lục nên phải đọc hiểu độc lập)
- `check`: mã Python kiểm mọi con số tính toán trong chương, KHÔNG hiện trong sách, tự chạy khi build. Có sẵn `from math import *` và `near(a,b,tol=0.006)`. Viết phép tính từ dữ liệu gốc rồi so với con số in trong bài. Không gõ `assert 5==5`. Mọi chương có số tính toán phải có `check` phủ hết số trong bài, bảng, hình và lời giải.
- Thuật ngữ lần đầu xuất hiện: `{{độ co giãn|mức phản ứng của lượng mua khi giá đổi 1%. Tiếng Anh: elasticity}}`. Chỉ chữ thường, không markdown/công thức bên trong, không dấu ngoặc nhọn hay `|`. Chú giải dưới 35 từ, có tên tiếng Anh. Không đặt trong tiêu đề, không trong JSON của hình.
- Tham chiếu chương khác: `[[p05c01]]` (tự ra "Chương 5.1 (tên chương)"). Xem mã ở toc.py. Dùng để tránh dạy lại.
- Chú thích: `...theo Tổng cục Thống kê.[^1]` và cuối file `[^1]: Tên nguồn, năm. URL nếu đã thật sự mở được.` Đặt ngoài khối `:::` (cả định nghĩa lẫn lời gọi; trong khối thì ghi nguồn bằng chữ ngay trong câu).
- Toán: `$...$` trong dòng, `$$...$$` riêng dòng. LaTeX hỗ trợ: \frac \sqrt \sum \prod \int \times \cdot \div \approx \pm \le \ge \neq \to \Rightarrow \text{} \mathbf{} \operatorname{} \left( \right) \bar \hat \overline \underbrace \binom \infty \ln \log \exp \max \min \begin{aligned|cases|pmatrix} \lceil \rceil, chữ Hy Lạp, \% \, \quad. Chữ tiếng Việt trong công thức phải bọc `\text{}`. Đừng viết tiền "$"; dùng "USD". Ký tự `$` trong văn sẽ bị hiểu là công thức.
- Số kiểu Việt: `1.250.000 đồng`, `45.000 đồng`, `12,5%`. Trong JSON của hình dùng số thường (45000, 12.5), máy tự đổi. Tiền lớn viết "2,4 tỷ đồng", "850 triệu đồng".
- Bảng markdown thường, tối đa 5 cột, ô ngắn. Trong ô bảng không dùng `|` thừa.

### Hình: khối `:::fig` chứa một JSON
Chung: `"title"` (bắt buộc, nói điều hình cho thấy), `"note"` (nguồn hoặc "Số liệu minh hoạ"). `tone` 1 xanh, 2 cam, 3 lam, 4 hồng.
- `{"type":"bar","title":"","unit":"triệu đồng","cats":["A","B"],"series":[{"name":"","values":[1,2]}],"stacked":false,"horizontal":false,"highlight":0}` (≤4 chuỗi; nhiều nhãn dài thì horizontal)
- `{"type":"line","title":"","x":[1,2,3],"series":[{"name":"","values":[..],"dash":true}],"xlabel":"","ylabel":"","points":[{"x":,"y":,"label":"","dy":-9}],"vlines":[{"x":,"label":""}],"hlines":[{"y":,"label":""}],"areas":[{"pts":[[x,y]..],"label":"","tone":1}],"hideticks":false,"ycut":false}`; đường cong lý thuyết: series dùng `"pts":[[x,y],...]` (tính bằng công thức, ≥15 điểm cho đường cong)
- `{"type":"map","title":"","xaxis":["Rẻ","Đắt"],"yaxis":["Đơn giản","Cầu kỳ"],"quads":["trên trái","trên phải","dưới trái","dưới phải"],"items":[{"label":"","x":0-10,"y":0-10,"size":1-6,"tone":1}]}` (BCG, bản đồ định vị)
- `{"type":"waterfall","title":"","unit":"","items":[["Doanh thu",100,"total"],["Giá vốn",-40],["Lãi gộp",60,"total"]]}` (máy kiểm cộng dồn)
- `{"type":"flow","title":"","steps":[{"t":"","d":"","tone":1}],"loop":"quay lại bước..."}` 3-7 bước
- `{"type":"cycle","title":"","steps":[{"t":"","d":""}],"center":""}` 3-8 bước, `d` dưới 9 từ
- `{"type":"matrix","title":"","corner":"","cols":["",""],"rows":["",""],"cells":[[{"t":"","d":"","tone":1},..],..]}` ma trận 2x2 hay 3x3
- `{"type":"pyramid","title":"","levels":[{"t":"","d":""}]}` đỉnh trước
- `{"type":"funnel","title":"","levels":[{"t":"","v":1000}]}`
- `{"type":"timeline","title":"","items":[{"when":"","t":"","d":""}]}`
- `{"type":"tree","title":"","root":{"t":"","d":"","c":[{"t":"","c":[]}]}}`
- `{"type":"compare","title":"","cols":[{"t":"","tone":1,"items":["",""]}]}` 2-4 cột
- `{"type":"hub","title":"","center":{"t":"","d":""},"items":[{"t":"","d":""}]}` (năm lực lượng, xương cá)
- `{"type":"stats","title":"","items":[{"v":"24%","t":"","d":""}]}`
- `{"type":"gantt","title":"","unit":"tuần","tasks":[{"t":"","start":0,"len":3,"crit":true}]}`
- `:::svg Tiêu đề` rồi SVG thô, chỉ khi các loại trên không diễn tả được: `<svg viewBox="0 0 640 H" role="img" aria-label="...">`, dùng class có sẵn: `s1..s4` (tô), `l1..l4` (nét), `ax`/`lb`/`an` (chữ), `gr`/`bl`/`dl` (đường), `ar1..ar4` (vùng nhạt). Không ghi mã màu cứng, chữ tối thiểu 12.5px, tính chỗ để chữ không đè nhau.

Hình phải dạy được điều gì đó. Chọn loại đúng với bản chất: số theo thời gian là line, so độ lớn là bar, luồng việc là flow. Đổi loại hình giữa các chương, đừng chương nào cũng flow.

## 3. Văn phong
- Giọng một người anh/chị đi trước kể và giảng: gần gũi, rõ, gọi người đọc là "bạn". Câu văn xuôi liền mạch là chính; gạch đầu dòng và bảng chỉ khi thật sự là danh sách. Đừng viết kiểu slide.
- Không gạch dài (— – --). Không emoji. Không "không chỉ... mà còn", "không phải X mà là Y" (nói thẳng Y; chỉ giữ khi thật sự đính chính một hiểu lầm). Không "đóng vai trò quan trọng", "hành trình", "khám phá", "toàn diện", "hệ sinh thái" (trừ thuật ngữ nền tảng), "bức tranh", "chìa khoá". Không "Tóm lại", "Nhìn chung", "Ngoài ra,", "Bên cạnh đó,". Không câu bình luận gắn đuôi rỗng.
- Thuật ngữ Việt trước, Anh trong chú giải. Từ Anh quen dùng (marketing, KPI, startup) giữ nguyên.
- In đậm rất ít: tên khái niệm khi định nghĩa lần đầu nếu không có chú giải.
- Truyện: thoại tự nhiên kiểu người Sài Gòn làm quán, có chi tiết cụ thể, không giảng đạo, không để thầy Đức nói thay cả bài giảng. Đổi người, đổi nơi chốn, đổi tình huống giữa các chương; có lúc Linh sai và trả giá.

## 4. Sự thật và số liệu
- Bạn chịu trách nhiệm mọi con số. Nguồn trong kho có thể sai: kiểm lại công thức, phép tính, năm, tên người. Thấy sai thì viết đúng trong sách và ghi vào báo cáo (đừng sửa file nguồn).
- Dữ kiện thay đổi theo thời gian (luật, thuế suất, lương tối thiểu, lãi suất, phí, giá phần mềm, số cửa hàng, thị phần): tra WebSearch/WebFetch trước khi viết, ghi mốc thời gian trong câu ("tính đến tháng 12/2026") và nguồn. Không tra được thì viết theo cách không cần con số, hoặc nói rõ là ước tính. Hôm nay là 27/12/2026.
- Doanh nghiệp thật: chỉ viết điều đã được công bố và có nguồn. Con số chỉ có trong kho mà không kiểm được thì bỏ hoặc ghi "ước tính". Không nói xấu, không suy diễn động cơ. KHÔNG dùng case hay số liệu của Enzy (tài liệu nội bộ).
- Trích dẫn sách/nghiên cứu: đúng tác giả, năm, tên. Không bịa URL. Không chép dài từ nguồn ngoài.
- Luật Việt Nam: ghi số hiệu văn bản, nhắc đọc văn bản gốc khi áp dụng.
- Truyện Gió Lành là hư cấu; số của Gió Lành phải khớp mục 5.

## 5. Hồ sơ Gió Lành (hư cấu, dùng chung cho cả sách, KHÔNG tự đổi)

> **HẾT HIỆU LỰC từ tháng 12/2026.** Cả cuốn đã bỏ chuyện hư cấu Gió Lành và kể bằng chuyện có thật. Viết hay sửa chương thì theo `CHUYEN-THAT.md`; các dòng về Linh, Quân, Gió Lành ở mục 1, 3, 4 và 5 chỉ giữ để tra lại bản cũ.

Nhân vật: **Linh** (29 tuổi lúc bắt đầu, bỏ việc nhân viên tín dụng ngân hàng, giám đốc). **Quân** (bạn học cũ, thợ pha rồi thợ rang, lo vận hành). **Hà** (kế toán, tỉ mỉ, sau thành giám đốc tài chính). **Minh** (marketing, trẻ, nhanh miệng, hay hứng). **Chú Bảy** (trồng cà phê ở Cầu Đất, Lâm Đồng, nhà cung cấp hạt). **Thầy Đức** (giảng viên về hưu, khách quen ngồi bàn góc, hay hỏi hơn trả lời). **Vy** (nhân viên pha chế giỏi, sau thành quản lý cửa hàng rồi quản lý vùng). Thêm nhân vật phụ được, đừng thêm người mới giữ chức lớn trước năm 6. Đối thủ hư cấu: chuỗi **Phố Lớn**. Giới tính: Linh, Hà, Vy là nữ; Quân, Minh, chú Bảy, thầy Đức là nam. Quán đầu ở Gò Vấp, TP.HCM.

Mốc: Năm 0 chuẩn bị · Năm 1 một quán · Năm 2 hai quán · Năm 3 bốn quán, cuối năm suýt cạn tiền dù sổ có lãi · Năm 4 tám quán, dựng xưởng rang ở Bình Dương, bán cà phê gói · Năm 5 mười hai quán (năm số liệu chuẩn) · Năm 6 app thành viên, dữ liệu, dòng cà phê ủ lạnh đóng lon, lô hàng mẫu đi Nhật · Năm 7 gọi vốn, xuất khẩu chính thức sang Nhật · Năm 8 hai mươi quán, hoàn thiện quản trị.

Quán đầu tiên: vốn 900 triệu (600 của Linh, 300 vay). Giá bán bình quân một ly 45.000 đồng, biến phí 18.000 đồng, số dư đảm phí 27.000 đồng (60%). Định phí 108 triệu/tháng, hoà vốn 4.000 ly/tháng (khoảng 133 ly/ngày, tháng 30 ngày). Năm 1 bán bình quân 4.500 ly/tháng: doanh thu 202,5 triệu/tháng, lãi trước thuế và lãi vay 13,5 triệu/tháng.
Mở thêm một quán mới: đầu tư khoảng 1 tỷ đồng.

Năm 5, triệu đồng: Doanh thu 38.000 (12 quán × 5.000 ly/tháng × 12 × 45.000đ = 32.400; cà phê gói 20.000 kg × 280.000đ = 5.600). Giá vốn 16.160 (quán 12.960; gói 160.000đ/kg = 3.200). Lãi gộp 21.840. Chi phí hoạt động 19.440 (định phí quán 12 × 112 × 12 = 16.128; văn phòng, xưởng 3.312), trong đó khấu hao 1.500. EBIT 2.400, EBITDA 3.900. Lãi vay 500 (nợ 5.000, 10%/năm). Lãi trước thuế 1.900, thuế TNDN 17% = 323 (doanh thu trên 3 đến 50 tỷ, Luật 67/2025/QH15), lãi ròng 1.577.
Bảng cân đối cuối năm 5: tiền 1.800, phải thu 700, tồn kho 1.500, tài sản ngắn hạn khác 200 (cộng 4.200); tài sản cố định thuần 9.800; tổng 14.000. Phải trả người bán 1.600, phải trả ngắn hạn khác 900, vay ngắn hạn 1.000 (cộng 3.500); vay dài hạn 4.000; vốn chủ 6.500.
Vốn: chi phí vốn chủ 20%, nợ sau thuế 8,3%, tỷ trọng mục tiêu 35% nợ/65% vốn chủ, WACC 15,9% (làm tròn 16% khi nói miệng).
Nhân sự năm 5: 140 người (120 ở quán, 8 xưởng, 12 văn phòng). Khách: chi 45.000 đ/ly.

Cần số khác (một quán, một tháng, một dự án cụ thể) thì tự đặt cho chương, miễn không mâu thuẫn số trên, và nói rõ bối cảnh. Khi so sánh trung bình ngành phải có nguồn, không thì bỏ.

## 6. Tự kiểm trước khi nộp
1. `python3 build.py --check pXX` (chạy trong thư mục `_nguon`): 0 lỗi.
2. Lệnh trên cũng in dòng `văn:` (gạch dài, sáo ngữ, thiếu khối bắt buộc). Sửa hết, trừ khi từ đó dùng đúng nghĩa đen.
3. Đọc lại từng chương như độc giả mới: có câu nào phải biết trước mới hiểu không, hình có khớp lời không, lời giải có đúng đề không.
