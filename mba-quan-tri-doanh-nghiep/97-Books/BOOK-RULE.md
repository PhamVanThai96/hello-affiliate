# BOOK-RULE: luật viết tiếp sách "Từ quán nhỏ đến doanh nghiệp lớn"

> Dành cho AI (và người) viết thêm chương, sửa chương hay soát sách. Đọc hết file này trước khi gõ chữ đầu tiên.
> Cập nhật 31/12/2026, sau khi viết lại cả sách theo khung sáu phần. Gom từ mọi góp ý của chủ sách và mọi lỗi đã sửa tới ngày đó.

**Thứ tự ưu tiên.** Yêu cầu mới nhất của chủ sách > file này > các file quy ước cũ trong `_nguon/`. File cũ chỉ để tra lịch sử và có chỗ đã hết hiệu lực (xem mục 14).

**Chương mẫu để bắt chước:** `_nguon/chuong/p01c02.md` (Elasticity). Chủ sách đã duyệt ngày 30/12/2026 và yêu cầu sửa cả sách theo chương này. Chương thiên về con người, ít công thức thì xem thêm `p08c10.md`.

---

## 0. Mười hai luật không được phạm

1. **Giảng lý thuyết trước, ví dụ sau.** Người đọc phải biết PESTEL là gì trước khi thấy PESTEL của một công ty.
2. **Ví dụ là chuyện thật**, của Việt Nam và quốc tế, có nguồn. Không dựng nhân vật có tên hay công ty hư cấu. Ví dụ tính toán và case cửa hàng nhỏ được dùng số giả định nếu ghi rõ (luật 4).
3. **Không bịa.** Số, năm, tên người, câu nói, đường dẫn: tra được mới viết, không tra được thì bỏ.
4. **Số giả định phải ghi là giả định** và không bao giờ gắn vào tên một công ty thật.
5. **Thuật ngữ để nguyên gốc, tiếng Việt trong ngoặc:** `Porter's Five Forces (Năm lực lượng)`.
6. **Nói rõ vì sao.** Mỗi công thức, khung, chỉ số phải có lý do vì sao nó có dạng ấy.
7. **Mỗi đoạn một ý.** Nhiều số cùng tiêu chí thì thành bảng, nhiều bước tính thì mỗi bước một dòng.
8. **Cuối mỗi chương có Tổng kết rồi Đúc rút**, đúng thứ tự, mỗi thứ đúng một khối.
9. **Mọi phép tính được máy kiểm** bằng khối `check`.
10. **Không gạch dài, không sáo ngữ, không khuôn lặp** (mục 6 và 7).
11. **Không dùng tài liệu nội bộ**, không nhắc Enzy, không đưa thông tin cá nhân của chủ sách vào sách hay vào câu tìm kiếm.
12. **Không khuyên mua, bán, giữ cổ phiếu.** Không commit git khi chủ sách chưa bảo.

---

## 1. Người đọc và tiêu chuẩn

- Người đọc: chủ quán, chủ shop, chủ xưởng, người đi làm chưa học kinh tế.
- Đạt khi: một người 25 tuổi chưa học quản trị đọc một lần là hiểu và làm theo được, còn một giảng viên MBA đọc không bắt được lỗi kiến thức.
- Giọng: người đi trước giảng lại cho người đi sau. Gọi người đọc là "bạn". Sách tự gọi mình là "sách này" hoặc không nhắc. Không xưng "tôi", trừ lời trích.

---

## 2. Cấu trúc một chương

Mỗi chương là một file `_nguon/chuong/pXXcYY.md` (UTF-8, xuống dòng LF).

~~~~markdown
# English term (Tên tiếng Việt)
> Một hoặc hai câu dẫn: một nghịch lý, một con số, một lời hứa cụ thể.

(mở chương: chuyện thật, bảng số lạ, câu đoán, văn bản thật hoặc vào thẳng vấn đề)

## Tiêu đề nói nội dung
:::theory Tên khái niệm là gì
...
:::

(hình, why, formula, example, case...)

:::try
...
:::
:::answer
...
:::

:::summary
...
:::

:::learn
...
:::

:::read
...
:::

[^1]: Nguồn.
~~~~

### Bắt buộc có

| Thành phần | Yêu cầu |
|---|---|
| `theory` | 1 tới 3 khối, mỗi khối khoảng 250 đến 400 từ, đứng trước mọi `example`, bảng, hình minh hoạ nó |
| `why` | Ít nhất 1 |
| `example` | Ít nhất 1, tính hoặc phân tích từng bước |
| `fig` hoặc `svg` | Ít nhất 2 |
| `try` + `answer` | Ít nhất 1 cặp, `try` ngay trước `answer` |
| `deep` | 1 khối, 300 đến 550 từ |
| `summary`, `learn`, `read` | Mỗi thứ đúng 1, theo đúng thứ tự này ở cuối |
| `check` | Phủ hết số tính toán trong chương |
| Thuật ngữ chú giải `{{...}}` | Từ 5 trở lên |
| Nguồn `[^n]` | Tối thiểu 2, thường từ 5 đến 10 |

Nên có thêm: `formula` khi chương có công thức, `warn` cho chỗ hay hiểu lầm, `sme` cho phần áp dụng vào cửa hàng nhỏ, `case` cho chuyện thật thứ hai.

**Độ dài.** Phần lớn chương hiện có từ 3.800 đến 4.900 từ (không kể nguồn, hình), 5 đến 8 mục `##`. Chương mới nên nằm trong khoảng ấy. Dài hơn thì phải có lý do.

**Độ dài của chương sáu phần** (khung bên dưới) được tới khoảng 8.000 từ, vì có đủ lý thuyết, case và bài tập. Mức 3.800 đến 4.900 từ ở trên chỉ còn áp dụng cho chương dạng cũ. Vượt 8.500 từ thì cắt chỗ lặp trước, đừng cắt lời giải thích.

### Khung sáu phần (chủ sách đã duyệt ngày 30/12/2026, bắt buộc cho mọi chương)

Chủ sách góp ý sau khi đọc: *"chưa phân mục heading 1,2,3 rõ ràng khiến người đọc không biết kiến thức đang nằm trong phân mục nào"* và *"yêu cầu bám sát nội dung kiến thức đã soạn sẵn"*. Chương nào có dòng `## I. ` thì `build.py` tự dùng cách trình bày mới. Khi luật ở mục khác của file này trái với khung sáu phần thì theo khung sáu phần. Ngoại lệ: phần Mở đầu (`p00`) và các chương ghép (`p16`), xem cuối mục này.

| Phần | Đánh số mục con | Nội dung |
|---|---|---|
| `## I. Khái niệm và lý thuyết` | `### 1.1.` | Vấn đề cần giải quyết, định nghĩa, công thức gốc, ngưỡng, giới hạn |
| `## II. Chi tiết từng thành phần` | `### 2.1.` | Từng thành phần, theo cùng một thứ tự trình bày |
| `## III. Case study thực tế` | `### 3.1.`, bên trong dùng `####` | Bối cảnh, số liệu, phân tích từng bước, bài học |
| `## IV. Ứng dụng cho doanh nghiệp nhỏ` | `### 4.1.` | Quy trình, bảng quyết định, sai lầm thường gặp |
| `## V. Công cụ và biểu mẫu` | `### 5.1.` | Công thức Excel, mẫu ghi chép |
| `## VI. Bài tập thực hành` | `### 6.1.` | Bài cơ bản, bài ra quyết định, bài tổng hợp |
| `## Phụ lục: ...` | Không | Checklist, bảng công thức |

**Luật nội dung đi kèm:**

1. **Bám file kiến thức .md của chủ đề.** Đọc hết file nguồn trước khi viết, giữ khung khái niệm và thứ tự của nó. Bỏ hoặc rút gọn phần nào thì báo chủ sách.
2. **Trình bày theo lối diễn dịch.** Định nghĩa, cách tính, ngưỡng, rồi mới tới ví dụ. Không mở mục bằng một câu chuyện chưa rõ dùng để làm gì.
3. **Không con số nào tự nhiên xuất hiện.** Mỗi số phải có nguồn, có trong dữ kiện, hoặc có phép tính ngay tại chỗ. Lỗi cũ: "cầu phải có elasticity khoảng 1,6" mà không nói 1,6 tính từ đâu.
4. **Sau mỗi biểu đồ có đoạn "Cách đọc hình":** trục là gì, nhìn vào đâu, kết luận gì.
5. **Một quy ước tính cho cả chương.** Có nhiều cách tính phần trăm thì nói rõ đang dùng cách nào, và không so hai số tính theo hai cách. Lỗi cũ: so elasticity theo trung điểm với ngưỡng tính theo mức ban đầu.
6. **Bài tập giải bằng đúng công thức đã giảng,** ghi đủ công thức, số thay vào, kết quả, và kiểm lại bằng cách thứ hai khi làm được.
7. **Câu nói thẳng.** Không ẩn ý, không câu văn bỏ lửng để tạo hứng thú.
8. **Phải sâu.** Chủ sách góp ý bản đầu của chương 8.10: *"nội dung hiện tại chưa đủ sâu sắc... đào sâu hơn về quy trình hỏi để hiểu người, hay quy trình đọc người các bước từ cơ bản tới nâng cao"*. Liệt kê đặc điểm trong bảng chưa phải là giảng. Với mỗi khái niệm lõi phải nói được cơ chế (vì sao nó xảy ra), cách làm từng bước, và chỗ dễ làm sai. Mỗi chương có ít nhất một quy trình đi từ cơ bản tới nâng cao, kèm một ví dụ chạy trọn quy trình ấy.
9. **Case thật và case giả định.** Phần III có ít nhất một case Việt Nam và một case quốc tế có nguồn, cộng một case cửa hàng hay doanh nghiệp nhỏ giả định, ghi rõ "tình huống giả định", không đặt tên riêng.

**Mở chương.** Câu dẫn `>` nói thẳng chương trả lời câu hỏi gì. Sau đó một đoạn ngắn nêu thứ tự các phần, rồi vào `## I.` ngay. Không mở bằng cảnh truyện, `scene` hay `guess`. Chuyện thật hay của bản cũ chuyển vào phần III.

**Khối `theory`** trong khung này gọn: định nghĩa chính xác và cách đọc. Phần giảng dài nằm ở thân bài dưới tiêu đề `###` để người đọc tra được.

**Chương ghép `p16c03` tới `p16c09`:** mục đích là phân tích một công ty bằng nhiều môn, nên các phần là `## I. Bối cảnh và câu hỏi`, `## II. Khung phân tích`, `## III. Phân tích từng bước`, `## IV. Bài học cho doanh nghiệp nhỏ`, `## V. Công cụ và biểu mẫu`, `## VI. Bài tập thực hành`, `## Phụ lục: ...`. `p00` giữ dạng ngắn, không dùng khung sáu phần.

**Một chuyện chỉ kể đầy đủ ở một chương.** Các chương khác nhắc một, hai câu rồi dẫn `[[pXXcYY]]`. Lỗi cũ: vụ Target Canada được kể trọn ba lần trong phần 7. Cùng một công ty xuất hiện ở nhiều chương thì số liệu phải khớp; lệch vì nguồn hay cách làm tròn thì ghi rõ lý do tại chỗ.

**Người trong tình huống giả định gọi theo vai:** "chủ xưởng", "người cố vấn", không đặt tên "chị Mai", "anh Hùng".

**Đổi khung thì sửa cả phần Mở đầu.** `p00c01` mô tả cách trình bày và tên các khung cho người đọc, nên phải đổi theo.

**Tiêu đề của khung cũ** viết như câu thường và nói luôn nội dung, không đánh số.

---

## 3. Khối `theory`: giảng cho tới nơi

Chủ sách từng góp ý: *"PESTEL, 5 Force Porter là gì?"* Lỗi cũ là nhắc tên khái niệm rồi nhảy thẳng vào ví dụ.

Mỗi khối trả lời đủ các ý sau, xếp theo mạch hợp với khái niệm, đừng dùng y một bộ nhãn cho mọi chương:

- **Là gì.** Định nghĩa đủ và chính xác, nói bằng lời trước, ký hiệu sau.
- **Từ đâu ra.** Ai, năm nào, để giải bài toán gì. Có nguồn.
- **Gồm những gì.** Giảng từng thành phần, không chỉ liệt kê tên. Hai thứ hay lẫn thì phân biệt.
- **Vì sao đúng.** Cơ chế dẫn từ đâu tới đâu, giả định nào đứng sau.
- **Dùng khi nào, dùng thế nào.**
- **Giới hạn.** Chỗ mô hình sai hoặc im lặng.
- **Quan hệ** với khái niệm gần nó, kèm `[[pXXcYY]]`.

Trong khối này không kể chuyện công ty, không tính số. Giảng xong thì bỏ định nghĩa lặp lại ở thân bài.

### Khối `why`
Nói vấn đề kinh doanh nào cần tới công thức, và vì sao nó được dựng như vậy. Ví dụ: vì sao BCG so với đối thủ *lớn nhất* mà không so với trung bình ngành.

### Khối `deep`
Gập lại được, bỏ qua vẫn hiểu trọn chương. Chọn một hướng, chương liền nhau chọn hướng khác nhau:
giả định bị gãy · dựng công thức từng bước · bằng chứng thực nghiệm · tranh luận hai phía · phiên bản nâng cao · đánh đổi khi làm thật.
Phải có ít nhất một thứ mới: phép tính mới, kết quả nghiên cứu cụ thể, phản ví dụ hoặc suy luận nhiều bước. Nghiên cứu từng lặp lại thất bại thì phải nói ra.

### Khối `summary` và `learn`

| | `summary` (Tổng kết chương) | `learn` (Đúc rút) |
|---|---|---|
| Nói gì | Kiến thức: khái niệm, nghĩa, công thức, giới hạn | Bài học để ra quyết định |
| Số dòng | 4 đến 6 | 3 đến 5 |
| Mở mỗi dòng | `**English term (tiếng Việt):**` | Một câu ngắn in đậm nêu thẳng bài học |
| Theo sau | Giải thích đủ để nhớ lại bài | Một, hai câu nối với chuyện thật hoặc con số trong chương |
| Tránh | Bỏ sót khái niệm lõi | Lặp định nghĩa; khẩu hiệu kiểu "hãy luôn lắng nghe khách hàng" |

Mẫu một dòng `learn`:
> **Mảng to nhất có thể là mảng nên buông.** Phân phối, bán lẻ góp 62% doanh thu mà chỉ 26% lãi của FPT năm 2016. Xếp các mảng theo tiền lãi rồi mới nhìn doanh thu.

---

## 4. Ví dụ, case và sự thật

### Chọn chuyện
- Phần III có **một công ty chính** được phân tích kỹ, cộng **ít nhất một công ty ở phía còn lại** (chính là quốc tế thì thứ hai là Việt Nam, và ngược lại).
- Công ty chính của chương khác thì chỉ nhắc một câu kèm `[[pXXcYY]]`. Danh sách công ty đã dùng nằm ở mục 6 của `_nguon/CHUYEN-THAT.md`: xem trước để khỏi trùng.
- Có cả thắng, thua và chưa ngã ngũ. Một câu chuyện minh hoạ chứ không chứng minh.
- Cà phê không phải ví dụ mặc định. Phần áp dụng đổi ngành luân phiên: tạp hoá, may, cơ khí, nha khoa, vận tải, nông sản, phần mềm, tiệm tóc.

### Kể cho hấp dẫn mà vẫn thật
- Kể bằng ngày, nơi, con số, quyết định, hậu quả và một chi tiết lạ có thật. Vào giữa tình huống.
- **Cấm bịa** lời thoại, suy nghĩ, cảm xúc, cảnh vật của người thật. Trong ngoặc kép phải là lời đã công bố, có nguồn; bản dịch thì ghi là dịch.
- Vụ án, bê bối: chỉ viết điều đã có bản án, kết luận của cơ quan, hoặc công ty thừa nhận. Không suy diễn động cơ.

### Phân tích, không tóm tắt
Case phải đi đủ: bối cảnh → số liệu → từng bước tính → con số ấy nghĩa là gì → làm gì với nó. Một bảng số kèm hai câu kết luận là chưa đạt.

### Số liệu
- Ghi kỳ và đơn vị. Làm tròn thì nói.
- Thứ đổi theo thời gian (luật, thuế, lãi suất, phí, số cửa hàng, giá phần mềm) phải ghi mốc trong câu, ví dụ "tính đến tháng 12/2026".
- Luật Việt Nam: ghi số hiệu văn bản, nhắc người đọc xem bản gốc.
- Số giả định: ghi "Số giả định" hoặc "Giả sử", đặt vào "một xưởng", "một cửa hàng". Hình thì ghi trong `note`. Ví dụ nhỏ dạy công thức ở phần I, II và bài tập được dùng số giả định; phần III phải có case thật.
- Ô bảng không có dữ liệu thì ghi "không nêu", đừng để trống. Riêng dòng tổng được để trống ô không cộng được.
- Kho kiến thức gốc có thể sai. Thấy sai thì viết đúng trong sách và báo lại, không sửa file gốc.

### Tra nguồn
1. Ưu tiên nguồn gốc: bài báo, sách gốc, báo cáo công ty, cơ quan thống kê, văn bản luật. Wikipedia chỉ để tìm đường tới nguồn gốc.
2. Chỉ ghi đường dẫn đã mở được hoặc đã thấy trong kết quả tìm kiếm. Không chép từ trí nhớ.
3. Có tranh cãi ai là người đầu tiên thì viết đúng mức: "thường được gắn với".
4. Không tìm được nguồn thì nói nhẹ đi hoặc bỏ chi tiết.
5. Sửa một dữ kiện thì sửa cả chỗ lặp lại ở tổng kết, đúc rút, hình, chú giải, `check`.

Lỗi lịch sử tri thức đã từng mắc, để cảnh giác:

| Hay viết sai | Đúng |
|---|---|
| Kahneman đặt tên Hệ 1, Hệ 2 | Stanovich và West đặt năm 2000, Kahneman mượn lại |
| Hãng bay Mỹ khởi xướng quản trị doanh thu cuối thập niên 1970 | Quy tắc đầu tiên ở hãng bay Anh BOAC, 1972 |
| Janis đặt ra chữ groupthink | William Whyte dùng chữ này trên Fortune năm 1952; Janis phát triển thành lý thuyết năm 1972 |
| Lewis chắc chắn là tác giả AIDA | Chỉ "thường được gán"; nghiên cứu năm 2024 nghiêng về Sheldon |
| Jehn chia ba loại xung đột năm 1995 | Hai loại năm 1995, loại thứ ba năm 1997 |

---

## 5. Thuật ngữ

Chủ sách yêu cầu giữ nguyên bản để tiện tra cứu.

| Loại | Cách viết |
|---|---|
| Tên mô hình, khung, phương pháp, chỉ số, định luật | `English (tiếng Việt)` ở lần đầu, sau đó dùng tên gốc hoặc viết tắt suốt chương |
| Thành phần của mô hình | `English (tiếng Việt)` ở lần đầu: Star (ngôi sao), Cash cow (bò sữa) |
| Khái niệm đời thường (cung, cầu, doanh thu, lãi suất, tồn kho) | Lần đầu và trong tổng kết ghi `English (tiếng Việt)`; câu văn sau đó dùng tiếng Việt |
| Thuật ngữ của luật Việt Nam | Ngược lại: `tiếng Việt (English)` |
| Khái niệm gốc Nhật | Giữ tên Nhật: gemba, nemawashi, kaizen |

- Áp dụng cho cả tiêu đề chương, tiêu đề khối, hình, bảng, câu hỏi, đáp án.
- Đừng biến câu văn thành nửa Anh nửa Việt. Trong câu, thuật ngữ viết thường, tên riêng viết hoa.
- Tên gốc phải là tên giới chuyên môn thật sự dùng. Không tự dịch ngược.
- Không để hai cặp ngoặc liền nhau hay lặp nghĩa hai lần: `X (Y) (diversification)` là sai.

Cú pháp chú giải, dùng ở lần đầu xuất hiện, dưới 35 từ:

~~~~markdown
{{Vertical integration (tích hợp dọc)|tự làm luôn khâu phía trước hoặc phía sau của mình trong chuỗi cung ứng. Tiếng Anh: vertical integration}}
~~~~

Bên trong không dùng markdown, công thức, ngoặc nhọn hay `|`. Không đặt trong tiêu đề hay trong JSON của hình.

---

## 6. Văn phong

### Viết thế nào
- Câu có dữ kiện: tên, số, ngày, hành động. Câu rỗng thì xoá, đừng thay từ.
- Nói thẳng điều đúng. Xen câu ngắn với câu dài.
- Lập luận và chuyện kể là văn xuôi liền mạch. Đừng viết kiểu slide.
- In đậm ít: tên khái niệm khi định nghĩa, câu đầu dòng trong danh sách, dòng tổng của bảng.

### Cấm (máy bắt được phần lớn, in ra dòng `văn:`)

| Cấm | Thay bằng |
|---|---|
| Gạch dài `—`, `–`, `--` | Phẩy, hai chấm, chấm, ngoặc đơn |
| "không chỉ... mà còn" | Nói cả hai vế thành câu thường |
| "không phải X mà là Y" | Nói thẳng Y. Chỉ giữ khi thật sự đính chính một hiểu lầm |
| "đóng vai trò quan trọng", "minh chứng", "bước ngoặt", "chìa khoá", "bức tranh toàn cảnh" | Nói nó làm gì, đổi được bao nhiêu |
| "hành trình", "khám phá", "toàn diện", "hệ sinh thái" | Từ cụ thể. "Hệ sinh thái" chỉ dùng cho nền tảng số |
| "Tóm lại", "Nhìn chung", "Ngoài ra", "Bên cạnh đó", "Hơn nữa" ở đầu câu | Vào thẳng ý |
| "nhiều chuyên gia cho rằng" | Tên người, tên nghiên cứu, năm |
| Đuôi câu bình luận rỗng (", góp phần...", ", qua đó...") | Bỏ |
| Emoji | Không dùng |

---

## 7. Đừng để lộ khuôn

Đợt chấm đầu tiên sách bị trừ điểm vì chương nào cũng mở bằng cảnh truyện, kết cảnh bằng dấu hỏi, chốt đoạn bằng châm ngôn.

- **Đổi kiểu mở chương** (chỉ còn áp dụng cho `p00`; chương sáu phần mở theo mục 2). Có sẵn: chuyện thật (`scene`), bảng số lạ, câu đoán (`guess`), văn bản có thật (`doc`), vào thẳng vấn đề. Trong một phần, không quá nửa số chương mở cùng một kiểu. Không mở hai chương liền bằng "Năm XXXX, ...".
- `guess` thì trong thân bài phải quay lại chấm câu đoán.
- "Sau chương này" ở câu dẫn: tối đa một chương mỗi phần.
- Câu chốt kiểu châm ngôn: tối đa 2 câu mỗi chương.
- Cử chỉ sáo (im lặng, gật gù, thở dài, nhún vai...): tránh. Người thật thì càng không được bịa cử chỉ.
- Khối `deep` đừng theo mãi nhịp "nghiên cứu, thử số, giới hạn, lời khuyên".
- Đổi loại hình giữa các chương. Đừng thay khuôn cũ bằng khuôn mới.

---

## 8. Trình bày và xuống dòng

Chủ sách từng góp ý một đoạn chấm điểm viết liền 12 con số *"đọc rất là rối mắt"*.

### Chọn kiểu theo nội dung

| Nội dung | Trình bày |
|---|---|
| Nhiều đối tượng cùng bộ tiêu chí (trọng số, điểm, giá, phần trăm) | Bảng, mỗi tiêu chí một dòng, **dòng tổng in đậm** |
| Các bước tính nối nhau | Danh sách, mỗi bước một phép tính |
| Hai, ba phương án | Bảng, hoặc mỗi phương án một gạch đầu dòng mở bằng tên in đậm |
| Đề bài có từ 5 con số | Gạch đầu dòng dữ kiện, rồi mới tới câu hỏi |
| Câu hỏi (a) (b) (c) và đáp án | Mỗi câu một dòng; đáp án nhiều bước thì gạch đầu dòng lồng |
| Đoạn trên khoảng 90 từ | Tách ở chỗ đổi ý. Trung bình sách hiện khoảng 35 đến 40 từ một đoạn |
| Kết luận sau phép tính | Đoạn riêng |
| Kể chuyện, lập luận | Giữ văn xuôi, đừng băm thành gạch đầu dòng |

### Trước và sau

Trước:
> Industry attractiveness: quy mô (20%) 4 điểm, tăng trưởng (30%) 3, biên lãi (25%) 1, mức dễ thở về cạnh tranh (25%) 1. Tổng 0,8 + 0,9 + 0,25 + 0,25 = 2,2.

Sau:

| Tiêu chí | Trọng số | Điểm | Trọng số × điểm |
|---|---|---|---|
| Quy mô | 20% | 4 | 0,8 |
| Tăng trưởng | 30% | 3 | 0,9 |
| Biên lãi | 25% | 1 | 0,25 |
| Mức dễ thở về cạnh tranh | 25% | 1 | 0,25 |
| **Tổng** | | | **2,2** |

### Luật kỹ thuật
- **Dòng trống trước mọi bảng và danh sách.** Thiếu thì danh sách dính vào câu văn khi lên trang.
- Gạch đầu dòng lồng trong danh sách số: thụt 4 dấu cách, và có dòng trống trước mục số kế tiếp.
- Bảng tối đa 5 cột, chữ trong ô ngắn, để đọc được trên điện thoại. Chỉ vượt khi các cột toàn số ngắn (hiện có hai bảng: p05c09, p06c05).
- Hai bảng liền nhau phải có câu dẫn ở giữa.
- Trình bày lại thì không đổi số, không bớt ý. So với bản cũ bằng `so-khop.py`.

---

## 9. Số, tiền, công thức

- Số kiểu Việt: `1.250.000 đồng`, `12,5%`, `2,4 tỷ đồng`. Trong JSON của hình và trong `check` dùng số máy: `1250000`, `12.5`.
- Không viết ký hiệu `$` cho tiền, dùng "USD". Dấu `$` bị hiểu là công thức.
- Công thức: `$...$` trong dòng, `$$...$$` riêng dòng. Chữ tiếng Việt trong công thức bọc `\text{}`.
- `:::formula Tên` bắt buộc có tên, giải thích từng ký hiệu và đọc hiểu độc lập, vì khối này được gom vào phụ lục Sổ tay công thức.
- Dấu trừ trong văn và bảng dùng `−`, không dùng gạch dài.

**Công thức dài phải ngắt dòng.** Công thức có nhiều chữ tiếng Việt dễ tràn khung ở máy tính. Dùng `\begin{aligned} A &= ... \\ &\quad + ... \end{aligned}` trong `$$...$$`, ngắt trước dấu cộng, trừ, nhân. `do-bo-cuc.py` báo dòng `TRAN eq`.

### Khối `check`

~~~~markdown
:::check
near(0.2*4+0.3*3+0.25*1+0.25*1, 2.2)
near(826/28586, .029, .02)
:::
~~~~

- Python, không hiện trong sách, tự chạy khi kiểm và khi ghép. Có sẵn `math` và `near(a, b, tol=0.006)` (sai số tương đối).
- Tính từ dữ liệu gốc rồi so với số in trong bài. Viết `assert 5==5` là gian lận.
- Phủ cả bảng, hình, lời giải. Số tự nhất quán: bảng cân đối phải cân, thác nước phải cộng đúng.

---

## 10. Cú pháp khối

Mở `:::tên Tiêu đề`, đóng bằng dòng `:::` riêng. **Không lồng khối.** Hình đặt ngay sau khối, không đặt bên trong.

| Khối | Dùng cho |
|---|---|
| `theory` | Giảng khái niệm |
| `scene` | Kể chuyện thật mở chương |
| `doc` | Văn bản có thật, trích ngắn |
| `guess` | Bắt người đọc đoán trước |
| `why` | Vì sao công thức, khung có dạng này |
| `formula` | Công thức cốt lõi |
| `example` | Tính thử |
| `steps` | Quy trình |
| `case` | Chuyện thật |
| `sme` | Áp dụng cho doanh nghiệp nhỏ |
| `warn`, `note` | Dễ nhầm, ghi nhớ |
| `deep` | Đào sâu |
| `try`, `answer` | Bài tập, lời giải tự ẩn |
| `after`, `card`, `task`, `ask` | Tuỳ chọn, đứng trước `summary`: chuyện ngã ngũ ra sao, tờ giấy mang theo, việc trong tuần, câu tự hỏi |
| `summary`, `learn`, `read` | Cuối chương |
| `check`, `fig`, `svg` | Kiểm số, hình |

- Dẫn chương khác: `[[p05c01]]`, tự ra "Chương 5.1 (tên)".
- Chú thích: `[^1]` đặt ngay sau dấu chấm; dòng `[^1]: Tác giả, "Tên", nơi đăng, năm. https://... .` ở cuối file, có dấu cách giữa đường dẫn và dấu chấm. Khối `deep` ghi nguồn bằng chữ ngay trong câu.
- `read`: 2 đến 3 tài liệu có thật, mỗi dòng nói nó giúp gì.

---

## 11. Hình

Hình phải dạy được một điều, và **tiêu đề nói luôn điều đó**: "Đáy của đường tổng chi phí rất phẳng", đừng viết "Biểu đồ chi phí". `note` ghi nguồn hoặc "Số liệu minh hoạ".

Mỗi khối `:::fig` chứa một JSON. Mọi loại đều cần `"title"`. `tone`: 1 xanh, 2 cam, 3 lam, 4 hồng.

| Loại | Dùng khi | Trường chính |
|---|---|---|
| `line` | Theo thời gian, đường cong | `x`, `series:[{name,values}]` hoặc `pts`, `xlabel`, `ylabel`, `points`, `vlines`, `hlines`, `areas` |
| `bar` | So độ lớn | `unit`, `cats`, `series`, `stacked`, `horizontal`, `highlight` |
| `waterfall` | Cộng trừ dồn | `unit`, `items:[["Doanh thu",100,"total"],["Giá vốn",-40]]` |
| `map` | Hai trục, định vị | `xaxis`, `yaxis`, `quads`, `items:[{label,x,y,size,tone}]`, toạ độ 0 đến 10 |
| `matrix` | Ma trận 2×2, 3×3 | `corner`, `cols`, `rows`, `cells:[[{t,d,tone}]]` |
| `compare` | So 2 đến 4 cột chữ | `cols:[{t,tone,items}]` |
| `flow`, `cycle` | Luồng việc, vòng lặp | `steps:[{t,d}]`, `loop` hoặc `center` |
| `timeline`, `gantt` | Mốc, tiến độ | `items:[{when,t,d}]`; `unit`, `tasks:[{t,start,len,crit}]` |
| `tree`, `hub` | Phân nhánh, toả tia | `root:{t,d,c}`; `center`, `items` |
| `pyramid`, `funnel`, `stats` | Tầng, phễu, số lớn | `levels`; `levels:[{t,v}]`; `items:[{v,t,d}]` |

- Trong hình `line`, nhãn của `hlines` mặc định nằm bên phải. Đường vẽ đi ngang qua đó thì thêm `"side":"left"`. Nhãn của `points` để ngắn, chỉnh cao thấp bằng `dy`.
- Tối đa 4 chuỗi mỗi hình. Nhãn ngắn. Nhiều nhãn dài thì dùng `horizontal`.
- Không có loại phù hợp mới dùng `:::svg`, với màu theo class có sẵn (`s1..s4`, `l1..l4`, `ax`, `an`, `gr`), không ghi mã màu cứng.
- Không nhãn nào được đè nhau hay tràn khung. Máy kiểm bằng `do-bo-cuc.py`.

---

## 12. Giao diện và font

Phần này nằm trong `_nguon/khung.html`, người viết chương không cần đụng. Ai sửa giao diện thì giữ:

- **Một font cho cả sách: Be Vietnam Pro**, nhúng sẵn trong file từ `_nguon/font/` (giấy phép OFL). Lý do: dấu tiếng Việt rõ, chữ số cao đều. Georgia bị bỏ vì chữ số nhấp nhô và lệch kiểu với bảng, hình. Công thức dùng font toán riêng.
- Cỡ chữ 17,5px trên máy tính, 16,5px trên điện thoại, giãn dòng 1,75.
- Mặc định nền tối, có nút đổi nền sáng. Phải đọc được ở cả hai.
- Giữ các chức năng: dấu trang, đánh dấu chương đã đọc, ghi chú và tô chữ, tìm kiếm, chú giải khi bấm thuật ngữ.
- Sách là **một file HTML duy nhất**, đọc được khi không có mạng. Không tải gì từ bên ngoài.
- Đổi font hay cỡ chữ thì phải chạy lại `do-bo-cuc.py`: lần đổi gần nhất làm 7 hình bị tràn nhãn.

---

## 13. Quy trình

Mọi lệnh chạy trong `_nguon/`.

### Viết chương mới
1. Đọc file này, `p01c02.md`, file kiến thức .md của chủ đề và các chương cùng phần.
2. Thêm tên chương vào `toc.py`. Dòng `# ` đầu file phải trùng khít tên trong `toc.py`. Chèn chương vào giữa phần làm mã các chương sau đổi theo, hỏng mọi link `[[pXXcYY]]`: thêm vào cuối phần.
3. Chọn công ty chính và công ty thứ hai, tra nguồn, rồi mới viết.
4. Viết xong thì chạy `--check`, đọc lại từ đầu tới cuối như người mới.

### Kiểm

```bash
python3 build.py --check p02c04
```
Phải ra 0 lỗi và không có dòng `văn:`. Dùng `p02` để kiểm cả phần.

```bash
python3 do-doan.py p02
```
Tìm đoạn dồn chữ, dồn số. Máy chỉ gợi ý: một phép tính liền mạch thì để yên.

```bash
python3 do-khuon.py
```
Đếm kiểu mở, kiểu kết, cử chỉ sáo.

```bash
python3 do-that.py
```
Tìm tên nhân vật hư cấu cũ còn sót, chương thiếu nguồn. Có báo nhầm với người thật trùng tên.

```bash
python3 so-khop.py <thư-mục-bản-cũ> p02
```
So số, link, chú thích trước và sau khi trình bày lại. Nhớ sao chép `chuong/` ra chỗ khác trước khi sửa hàng loạt.

### Ghép sách

```bash
python3 build.py --ghep
```
Sau đó chạy `python3 do-bo-cuc.py 1000` và `python3 do-bo-cuc.py 500`. Chỉ in các dòng `HET` là sạch. Rồi mở sách trên trình duyệt, xem ở cỡ máy tính và cỡ điện thoại.

### Kiểm đường dẫn nguồn
Chạy thử các đường dẫn mới bằng `curl` trước khi ghép, chạy song song và đặt thời gian chờ ngắn.
- **404:** tìm địa chỉ mới, không có thì bỏ đường dẫn và giữ tên tài liệu, tác giả, năm.
- **403, 429, hết giờ:** thường do trang chặn máy, chưa chắc đã hỏng. Giữ lại, ghi vào danh sách cần mở tay.
- Đường dẫn chỉ lấy từ trang đã thấy trong kết quả tìm kiếm, không viết theo trí nhớ.

### Luật, thuế, chính sách
- Tra lại hiệu lực ngay lúc viết, ghi số văn bản và ngày hiệu lực.
- Chỉ có báo chí thì viết "theo báo chí". Chưa đối chiếu được văn bản gốc thì nói thẳng tại chỗ, đừng để câu "cần kiểm tra lại" trống không.
- Trước khi xuất bản phải có luật sư và người làm thuế đọc phần 15, và tra lại mức thuế của Mỹ với hàng Việt Nam.

### Đăng bản web
Chỉ đăng khi chủ sách bảo. Chạy `python3 web.py <file ra>` để tạo bản cho claude.ai: bản này ẩn nút In và nút lưu ra file vì khung claude.ai chặn. Đăng đè lên link cũ để người đã có link không phải đổi, rồi mở thử khi chưa đăng nhập.

### Khi chia việc cho nhiều agent
- Sao lưu `chuong/` trước, và sau đó so số, chú thích, link để chắc không mất gì.
- Mỗi agent một nhóm chương riêng, không đụng chương của nhau.
- Chỉ người điều phối được sửa công cụ, `toc.py` và chạy `--ghep`.
- Sửa văn bằng tay từng chỗ. Không dùng script thay hàng loạt cho văn xuôi.
- Báo cáo của agent chưa phải bằng chứng: người điều phối tự chạy lại phép kiểm và đọc mẫu.
- Người soát phải là agent chưa viết chương đó.

---

## 14. Những quy ước cũ đã hết hiệu lực

| Quy ước cũ | Nay |
|---|---|
| Nhân vật Linh, chuỗi Gió Lành, hồ sơ số liệu hư cấu (QUY-UOC.md mục 1, 3, 4, 5) | Bỏ hẳn. Chuyện thật |
| Thuật ngữ Việt trước, Anh trong chú giải (QUY-UOC.md mục 3) | Tên gốc trước, tiếng Việt trong ngoặc |
| Chương 1.300 đến 2.000 từ (QUY-UOC.md mục 1) | Tới khoảng 8.000 từ theo khung sáu phần |
| Mỗi chương mở một kiểu, có `scene`, `guess` | Vào thẳng phần I, chuyện thật nằm ở phần III |
| Chú thích `[^n]` không đặt trong khối (QUY-UOC.md mục 2) | Đặt được trong `theory`, `case`, `example`, `warn`, `after` |
| Có chương bỏ `summary` theo kiểu K1 đến K4 (PHA-KHUON.md mục B) | Chương nào cũng có `summary` và `learn` |
| Bảng phân kiểu từng chương (PHA-KHUON.md mục E) | Chỉ để tham khảo |

---

## 15. Các lỗi đã từng mắc

| Lỗi | Dấu hiệu | Cách tránh |
|---|---|---|
| Ví dụ đứng trước lý thuyết | Nhắc tên mô hình rồi áp dụng ngay | `theory` trước mọi minh hoạ |
| Chuyện hư cấu kém thuyết phục | Nhân vật lặp ở mọi chương | Công ty thật, có nguồn |
| Việt hoá thuật ngữ | "Năm lực lượng" đứng một mình | Tên gốc trước |
| Đoạn dồn số | Trên 9 con số trong một đoạn | Bảng hoặc danh sách |
| Danh sách dính vào câu văn | Dấu gạch hiện giữa đoạn | Dòng trống phía trước |
| Khuôn lặp | Đọc liền ba chương thấy giống nhau | Mục 7 |
| Câu nhắc tới thứ đã xoá | "Như ở đầu chương" mà đầu chương không còn | Đọc lại trọn chương sau khi sửa |
| Sửa một chỗ, sót chỗ lặp | Thân bài khác tổng kết | Tìm mọi nơi nhắc dữ kiện đó |
| Số đúng, đơn vị sai | Triệu lẫn tỷ, tháng lẫn năm | Ghi đơn vị ở đầu cột, `check` |
| Suy diễn động cơ | "Vì thấy rằng..., họ..." mà không có nguồn | Chỉ viết việc đã làm |
| Chuyện kể trùng ở nhiều chương | Cùng công ty, cùng số liệu, cùng bài học | Kể đủ một nơi, nơi khác dẫn link |
| Công thức tràn khung | `TRAN eq` khi đo bố cục | Ngắt dòng bằng `aligned` |
| Đường dẫn chết | 404 | Thử trước khi ghép |
| Dùng nghị định đã bị thay | Số văn bản cũ, "khung cũ" | Tra hiệu lực lúc viết |
| Đặt tên người trong ví dụ giả định | "Chị Mai", "anh Hùng" | Gọi theo vai |
| Phần Mở đầu tả cách trình bày cũ | Nhắc khung không còn dùng | Sửa `p00c01` cùng lúc |
| Ô bảng trống | Người đọc tưởng thiếu số | Ghi "không nêu" |
| Nhãn hình tràn, đè nhau | Hình đẹp ở máy tính, hỏng ở điện thoại | `do-bo-cuc.py` ở hai bề rộng |
| Đường dẫn có dấu `_` bị vỡ | Chữ nghiêng lạ trong nguồn | `build.py` đã tự xử lý, đừng thêm dấu `\` |

---

## 16. Danh sách kiểm trước khi nộp một chương

□ Người chưa học gì đọc `theory` là hiểu khái niệm, chưa cần tới ví dụ
□ Có câu trả lời "vì sao" cho mỗi công thức, khung
□ Có một chuyện Việt Nam và một chuyện quốc tế, đều có nguồn mở được
□ Không số giả định nào gắn với tên công ty thật
□ Thuật ngữ đúng dạng `English (tiếng Việt)` ở tiêu đề, lần đầu và tổng kết
□ Không đoạn nào bắt người đọc dừng lại dò số
□ Có dòng trống trước mọi bảng và danh sách
□ Cuối chương: `summary`, `learn`, `read`, rồi nguồn
□ Đủ sáu phần I đến VI và phụ lục, đánh số đúng
□ Có quy trình từ cơ bản tới nâng cao, kèm một ví dụ chạy trọn
□ Có đoạn "Cách đọc hình" sau mỗi biểu đồ
□ Mỗi bài tập giải bằng công thức đã giảng và có kiểm lại
□ Không kể lại đầy đủ chuyện đã có ở chương khác
□ `build.py --check` 0 lỗi, không có dòng `văn:`
□ Đã đọc lại trọn chương một lượt, thành tiếng hoặc bằng mắt người mới

---

## 17. Câu lệnh mẫu để giao việc

> Viết chương `pXXcYY` về [chủ đề] cho sách trong `97-Books/`. Đọc `BOOK-RULE.md` trước và làm đúng từng mục. Công ty chính: [tên], công ty thứ hai: [tên]; tra nguồn trước khi viết. Xong thì chạy `python3 build.py --check pXXcYY` tới khi 0 lỗi, không còn dòng `văn:`. Báo lại: các nguồn đã dùng, chỗ chưa chắc, số nào là giả định. Không ghép sách, không commit.
