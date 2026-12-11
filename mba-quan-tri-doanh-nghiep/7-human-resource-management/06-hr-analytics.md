# 06. Phân tích Nhân sự bằng Dữ liệu (HR Analytics / People Analytics)

> **Mục tiêu**: Giúp người học (kể cả người mới) hiểu *bản chất* của phân tích nhân sự - dùng dữ liệu để trả lời các câu hỏi kinh doanh về con người (vì sao nhân viên nghỉ việc? tuyển dụng có hiệu quả không? chương trình giữ chân có đáng tiền không?) - và biết tính toán, trực quan hóa, đọc kết quả đúng cách, tuân thủ đạo đức và pháp luật dữ liệu cá nhân, áp dụng cho doanh nghiệp vừa và nhỏ (SME) tại Việt Nam.
>
> **Cập nhật pháp lý (tra cứu 12/2026)**: bảo vệ dữ liệu cá nhân nay theo Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 và Nghị định 356/2025/NĐ-CP (hiệu lực 1/1/2026), thay Nghị định 13/2023/NĐ-CP. Yêu cầu cụ thể (đồng ý, đánh giá tác động, thời hạn thông báo, miễn trừ cho doanh nghiệp nhỏ) cần đối chiếu văn bản gốc.

> File thuộc bộ kiến thức Quản trị Nguồn nhân lực (Human Resource Management) - MBA Knowledge Base
> Liên kết: các file khác trong thư mục `7-human-resource-management/` (tuyển dụng, đào tạo, đãi ngộ, hiệu suất...) và [04-inventory-management.md](../6-operations-management/04-inventory-management.md) (cùng phong cách trình bày)

> **Quy ước số liệu**: Các con số ghi "giả định minh họa" là số tự thiết kế để làm rõ cách tính, KHÔNG phải số liệu thật của doanh nghiệp nào. Dữ kiện về doanh nghiệp quốc tế (Google, Amazon...) chỉ ở mức khái quát theo thông tin công khai/báo chí đưa tin, cần kiểm chứng nguồn gốc trước khi trích dẫn chính thức; chi tiết định lượng ghi rõ "ước tính/minh họa". Mọi con số pháp lý và chi phí phần mềm có thể thay đổi - **cần đối chiếu văn bản hiện hành/báo giá mới nhất**; tài liệu này không phải tư vấn pháp lý chính thức.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST HR ANALYTICS TỔNG HỢP](#phụ-lục-checklist-hr-analytics-tổng-hợp)
- [TÀI LIỆU THAM KHẢO](#tài-liệu-tham-khảo)

---

## I. Khái niệm & Lý thuyết

### 1.1. Định nghĩa và vấn đề kinh doanh mà HR Analytics giải quyết

**Phân tích nhân sự (HR Analytics, còn gọi People Analytics hoặc Workforce Analytics)** là việc thu thập, làm sạch, phân tích dữ liệu về con người trong tổ chức (tuyển dụng, hiệu suất, lương thưởng, nghỉ việc, gắn kết...) để đưa ra quyết định nhân sự dựa trên bằng chứng (evidence-based HR) thay vì dựa trên cảm tính hoặc "kinh nghiệm của sếp".

**Vấn đề thực tế nó giải quyết**: Chi phí nhân sự thường là khoản chi lớn nhất của doanh nghiệp dịch vụ/bán lẻ/F&B (thường chiếm khoảng 20-50% doanh thu tùy ngành - ước tính tham khảo), nhưng phần lớn quyết định về nó lại được ra bằng trực giác. Ba tình huống điển hình:

| Tình huống quen thuộc ở SME | Quyết định theo cảm tính | Quyết định theo dữ liệu |
|---|---|---|
| Nhân viên bán hàng nghỉ liên tục | "Giới trẻ bây giờ không chịu khó" | Đo turnover theo nhóm, thâm niên, quản lý trực tiếp -> tìm nhóm/lý do cụ thể |
| Tăng lương cho tất cả để giữ người | Tốn tiền đại trà, không rõ hiệu quả | Tính chi phí nghỉ việc, xác định nhóm rủi ro cao -> can thiệp có mục tiêu |
| Tuyển thêm 10 người vì "đang thiếu người" | Phình chi phí | Dự báo cung-cầu nhân lực (Markov, forecasting) -> chỉ tuyển phần thiếu thật sự |

### 1.2. Nguồn gốc và lịch sử ngắn gọn

- **Đầu thế kỷ 20**: Frederick Taylor (Scientific Management) và các nghiên cứu Hawthorne (Elton Mayo, thập niên 1920-1930) mở đầu việc dùng quan sát/số liệu để nghiên cứu năng suất lao động.
- **Thập niên 1970-1990**: Khái niệm "hạch toán nguồn nhân lực" (human resource accounting) và các chỉ số HR định lượng; Jac Fitz-enz (thường được coi là một trong những người đặt nền móng cho "HR metrics/benchmarking") xuất bản các công trình về đo lường hiệu quả nhân sự, trong đó có **Human Capital ROI** (khoảng thập niên 1980-1990s; năm chính xác cần kiểm chứng).
- **Thập niên 2000-2010**: Dữ liệu lớn, phần mềm HRIS/ATS phổ biến; Google công bố công khai việc dùng dữ liệu để nghiên cứu quản lý và đội nhóm (Project Oxygen, Project Aristotle - xem mục III); thuật ngữ "People Analytics" thành xu hướng quản trị.
- **Thập niên 2020**: AI/ML được đưa vào HR (dự đoán nghỉ việc, sàng lọc CV), kéo theo tranh luận về thiên kiến thuật toán (algorithmic bias) và quyền riêng tư; Việt Nam ban hành Luật BVDLCN 91/2025/QH15 và NĐ 356/2025/NĐ-CP về bảo vệ dữ liệu cá nhân (hiệu lực từ 01/07/2023 - cần đối chiếu văn bản hiện hành, kể cả luật chuyên ngành về bảo vệ dữ liệu cá nhân ban hành sau đó).

### 1.3. Bốn cấp độ phân tích (Analytics Maturity Model)

**Tại sao cần phân cấp?** Nhiều doanh nghiệp nhảy ngay vào "AI dự đoán nghỉ việc" khi dữ liệu còn nằm rải rác trong 5 file Excel với 5 định nghĩa "nghỉ việc" khác nhau. Mô hình trưởng thành giúp biết mình đang ở đâu và bước tiếp theo hợp lý là gì. Khung này tương ứng với phân loại 4 cấp của phân tích dữ liệu nói chung (mô tả - chẩn đoán - dự báo - khuyến nghị) mà nhiều tài liệu phân tích kinh doanh và người làm nghiên cứu như Gartner phổ biến.

```
  GIÁ TRỊ KINH DOANH ↑                                  ┌──────────────────┐
                                                        │ 4. PRESCRIPTIVE  │
                                                        │ "Nên làm gì?"    │
                                          ┌─────────────┴──────────────────┤
                                          │ 3. PREDICTIVE                  │
                                          │ "Điều gì sẽ xảy ra?"           │
                            ┌─────────────┴────────────────────────────────┤
                            │ 2. DIAGNOSTIC                                │
                            │ "Vì sao xảy ra?"                             │
              ┌─────────────┴──────────────────────────────────────────────┤
              │ 1. DESCRIPTIVE                                             │
              │ "Chuyện gì đã xảy ra?"                                     │
              └────────────────────────────────────────────────────────────┘
  ĐỘ KHÓ / YÊU CẦU DỮ LIỆU →
```

| Cấp | Câu hỏi | Kỹ thuật điển hình | Ví dụ HR | Yêu cầu dữ liệu |
|---|---|---|---|---|
| 1. Mô tả (Descriptive) | Chuyện gì đã xảy ra? | Đếm, tỷ lệ, trung bình, dashboard | Turnover năm ngoái 23,8% | 1 kỳ dữ liệu sạch |
| 2. Chẩn đoán (Diagnostic) | Vì sao? Nhóm nào? | Phân tách (drill-down), tương quan, so sánh nhóm | Nghỉ việc tập trung ở nhóm Sales thâm niên <1 năm | Thêm biến mô tả (phòng ban, quản lý, thâm niên) |
| 3. Dự báo (Predictive) | Ai/khi nào sẽ nghỉ? Cần bao nhiêu người? | Hồi quy logistic, cây quyết định, survival, Markov | Xác suất nghỉ việc 12 tháng tới của từng nhóm | Nhiều kỳ, lịch sử đủ dài, nhãn "đã nghỉ/chưa nghỉ" |
| 4. Khuyến nghị (Prescriptive) | Nên làm gì? Đáng tiền không? | Mô phỏng kịch bản, tối ưu, A/B test, ROI | Chương trình giữ chân đầu tư 240 triệu đáng hay không | Chi phí can thiệp + kết quả đã đo |

> **Nguyên tắc cho SME**: 80% giá trị nằm ở cấp 1-2 với dữ liệu sạch. Chỉ lên cấp 3-4 khi cấp 1-2 đã vững. Một bảng Excel đúng thường tốt hơn một mô hình "AI" sai.

### 1.4. Mô hình dữ liệu nhân sự và chất lượng dữ liệu

**Tại sao phải bàn chuyện dữ liệu trước?** Quy tắc "Garbage In, Garbage Out": nếu phòng Kế toán tính "nhân viên" gồm cả cộng tác viên còn phòng Nhân sự thì không, hai báo cáo sẽ cho hai tỷ lệ nghỉ việc khác nhau, và cuộc họp biến thành tranh cãi con số thay vì bàn giải pháp. Giải pháp là **một nguồn dữ liệu duy nhất (Single Source of Truth - SSOT)** và **từ điển chỉ số thống nhất (metric dictionary)**.

#### 1.4.1. Các bảng dữ liệu cốt lõi (HR data model)

```
 ┌───────────────┐ 1   n ┌────────────────┐ n   1 ┌───────────────┐
 │  EMPLOYEE     │───────│  EMPLOYMENT    │───────│  ORG_UNIT     │
 │ (hồ sơ gốc)   │       │ (hợp đồng,     │       │ (phòng ban,   │
 │ emp_id (khóa) │       │  chức danh,    │       │  chi nhánh)   │
 └──────┬────────┘       │  ngày vào/ra)  │       └───────────────┘
        │ 1              └───────┬────────┘
        │ n                      │ 1
 ┌──────┴────────┐        ┌──────┴────────┐
 │  EVENT_LOG    │        │  COMPENSATION │
 │ (thăng chức,  │        │ (lương, thưởng│
 │  chuyển bộ    │        │  theo kỳ)     │
 │  phận, nghỉ)  │        └───────────────┘
 └──────┬────────┘
        │ n
 ┌──────┴────────┐  ┌──────────────┐  ┌──────────────┐
 │ PERFORMANCE   │  │ ATTENDANCE   │  │ SURVEY/eNPS  │
 │ (đánh giá kỳ) │  │ (chấm công,  │  │ (khảo sát,   │
 │               │  │  nghỉ phép)  │  │  ẩn danh)    │
 └───────────────┘  └──────────────┘  └──────────────┘
 Khóa chung: emp_id (mã không chứa thông tin cá nhân như CCCD)
```

#### 1.4.2. Chất lượng dữ liệu - 6 tiêu chí kiểm tra

| Tiêu chí | Câu hỏi kiểm tra | Lỗi thường gặp ở SME | Cách xử lý |
|---|---|---|---|
| Đầy đủ (Completeness) | Có thiếu ngày vào/ra, phòng ban? | Ngày nghỉ việc để trống | Bắt buộc nhập khi làm thủ tục thôi việc |
| Chính xác (Accuracy) | Dữ liệu có đúng thực tế? | Lương trong file khác lương thực trả | Đối chiếu bảng lương hàng tháng |
| Nhất quán (Consistency) | Cùng 1 khái niệm, 1 cách ghi? | "Sales"/"Kinh doanh"/"KD" | Danh mục chuẩn (drop-down) |
| Kịp thời (Timeliness) | Cập nhật khi nào? | Cuối năm mới nhập 1 lần | Cập nhật theo tháng |
| Duy nhất (Uniqueness) | 1 người có 1 mã? | Nhân viên cũ quay lại bị tạo mã mới | Quy tắc mã nhân viên trọn đời |
| Hợp lệ (Validity) | Giá trị trong khoảng hợp lý? | Ngày ra < ngày vào | Quy tắc kiểm tra tự động |

#### 1.4.3. Từ điển chỉ số thống nhất (mẫu rút gọn)

| Chỉ số | Định nghĩa chuẩn của công ty | Phạm vi | Nguồn |
|---|---|---|---|
| Headcount | Số người có hợp đồng lao động (HĐLĐ) hiệu lực cuối kỳ, không gồm CTV/thực tập chưa HĐ | Toàn công ty, theo phòng | HRIS |
| Nghỉ việc (Separation) | Ngày hiệu lực chấm dứt HĐLĐ; gồm tự nguyện + không tự nguyện | Trong kỳ báo cáo | HRIS |
| Nghỉ tự nguyện | Nhân viên chủ động xin nghỉ (kể cả nghỉ không báo trước) | | Đơn xin nghỉ/biên bản |
| Nghỉ không tự nguyện | Công ty chấm dứt (kỷ luật, cắt giảm, hết hạn HĐ không tái ký) | | Quyết định |

> **Mẹo cho người mới**: Viết định nghĩa ra giấy TRƯỚC KHI làm báo cáo. Một định nghĩa lệch có thể làm turnover đổi từ 18% sang 24% mà không có gì thực sự thay đổi.

### 1.5. Tương quan không phải nhân quả (Correlation vs Causation)

**Vấn đề**: Phần lớn phân tích nhân sự phát hiện *mối liên hệ* (A đi cùng B). Người mới rất dễ kết luận "A gây ra B". Ví dụ: dữ liệu cho thấy nhân viên đi làm xa nghỉ nhiều hơn. Có thể do (a) khoảng cách xa thực sự gây mệt mỏi; hoặc (b) người ở xa thường là người mới vào, chưa gắn bó, còn nhóm người cũ ở gần; hoặc (c) chi nhánh xa có quản lý kém. Cùng một dữ liệu, ba cách giải thích khác nhau - và ba hành động khác nhau.

| Cấp bằng chứng | Phương pháp | Mức tin cậy về nhân quả |
|---|---|---|
| Thấp | Quan sát tương quan đơn giản | Gợi ý giả thuyết, KHÔNG kết luận |
| Trung bình | Hồi quy có kiểm soát biến nhiễu (confounder) | Mạnh hơn nhưng vẫn có thể thiếu biến |
| Cao | Thí nghiệm có nhóm đối chứng (A/B test, pilot) | Gần nhất với nhân quả |

> **Khuyến nghị**: Với SME, làm **thí điểm (pilot)**: áp dụng chương trình ở 1 chi nhánh/nhóm, giữ nhóm tương đương làm đối chứng, so sánh sau 3-6 tháng (xem case SME mục 3.3).

---

## II. Chi tiết từng thành phần

### 2.1. Nhóm chỉ số quy mô & cơ cấu: Headcount, FTE, Span of Control

#### 2.1.1. Headcount và FTE

**Tại sao có FTE?** Đếm "đầu người" (headcount) cho kết quả sai khi có người làm bán thời gian. 10 nhân viên làm 4 giờ/ngày chỉ tương đương 5 người làm toàn thời gian. FTE (Full-Time Equivalent) quy đổi mọi người về "người toàn thời gian tương đương" để so sánh năng suất và chi phí công bằng.

$$FTE = \frac{\text{Tổng giờ làm việc thực tế của mọi nhân viên trong kỳ}}{\text{Giờ chuẩn của 1 nhân viên toàn thời gian trong kỳ}}$$

- **Ví dụ**: Quán có 6 nhân viên toàn thời gian (48 giờ/tuần theo chuẩn công ty) và 8 nhân viên part-time mỗi người 24 giờ/tuần. Tổng giờ = 6x48 + 8x24 = 288 + 192 = 480 giờ. FTE = 480/48 = 10,0. Headcount = 14 nhưng FTE chỉ 10.

#### 2.1.2. Phạm vi quản lý (Span of Control)

$$\text{Span of Control} = \frac{\text{Số nhân viên cấp dưới trực tiếp}}{\text{Số quản lý}}$$

**Tại sao quan trọng?** Quản lý quá ít người (span 2-3) -> tốn chi phí tầng lớp trung gian; quá nhiều (span >15) -> không đủ thời gian huấn luyện từng người, ảnh hưởng gắn bó. Mức hợp lý phụ thuộc loại công việc (công việc lặp lại có thể span lớn hơn, công việc sáng tạo/phức tạp span nhỏ hơn). Ví dụ (giả định minh họa): công ty 150 người có 13 người giữ vai trò quản lý (1 giám đốc + 12 quản lý cửa hàng/bộ phận) thì cấp dưới của các quản lý là 150 - 13 = 137 người, span = 137/13 = 10,5. Cách đếm khác (150/13 = 11,5) cho kết quả khác nên phải chốt định nghĩa trong từ điển chỉ số.

### 2.2. Nhóm chỉ số nghỉ việc và giữ chân: Turnover, Retention

#### 2.2.1. Tỷ lệ nghỉ việc (Turnover Rate)

**Bối cảnh & tại sao dùng bình quân?** Nghỉ việc là chỉ số "sức khỏe nhân sự" quan trọng nhất. Mẫu số phải là **headcount bình quân** vì quy mô đổi trong kỳ: công ty đầu năm 100 người, cuối năm 200 người, nếu chia cho 200 sẽ đánh giá thấp turnover.

$$\text{Turnover} = \frac{L}{\overline{H}} \times 100\%, \qquad \overline{H} = \frac{H_{đầu} + H_{cuối}}{2}$$

Trong đó $L$ là số người nghỉ trong kỳ; $\overline{H}$ là headcount bình quân; $H_{đầu}$, $H_{cuối}$ là headcount đầu và cuối kỳ. (Cách chính xác hơn là bình quân 12 con số cuối tháng.)

**Phân tách bắt buộc - vì sao?** Tỷ lệ gộp che giấu bản chất. Nghỉ *tự nguyện* (voluntary) phản ánh mức hấp dẫn của nơi làm việc và là thứ doanh nghiệp có thể tác động; nghỉ *không tự nguyện* (involuntary) phản ánh chất lượng tuyển dụng/kỷ luật/chiến lược cắt giảm. Mỗi loại cần hành động khác nhau.

| Loại | Công thức | Ý nghĩa | Hành động liên quan |
|---|---|---|---|
| Tổng | $L/\overline{H}$ | Sức khỏe tổng thể | Theo dõi xu hướng |
| Tự nguyện | $L_{tn}/\overline{H}$ | Mức hấp dẫn, quản lý, đãi ngộ | Giữ chân |
| Không tự nguyện | $L_{ktn}/\overline{H}$ | Chất lượng tuyển & kỷ luật | Cải thiện tuyển chọn |
| Turnover sớm (90 ngày) | $\dfrac{\text{Số người nghỉ trong 90 ngày đầu}}{\text{Số người vào trong kỳ}}$ | Chất lượng tuyển dụng & onboarding | Sửa JD, quy trình hội nhập |
| Nghỉ nhóm hiệu suất cao | $\dfrac{\text{Người giỏi nghỉ}}{\text{Tổng người giỏi}}$ | "Mất người quan trọng" | Ưu tiên giữ chân |

- **Ví dụ từng bước** (số liệu giả định minh họa, công ty 150 người): $H_{đầu}=150$, $H_{cuối}=152$ nên $\overline{H}=151$. Nghỉ 36 người (27 tự nguyện, 9 không tự nguyện). Turnover = 36/151 = **23,8%**; tự nguyện = 27/151 = **17,9%**; không tự nguyện = 9/151 = **6,0%**. Tuyển 38 người trong năm, 12 người nghỉ trong 90 ngày đầu -> turnover sớm = 12/38 = **31,6%** (đây là tín hiệu đỏ: gần 1/3 người mới bỏ đi sớm).

> **Lưu ý**: Không phải turnover nào cũng xấu. Mức hợp lý phụ thuộc ngành (F&B, bán lẻ, call center thường cao hơn nhiều so với hành chính văn phòng - mức ngành cần tham khảo khảo sát lương/nhân sự uy tín tại thời điểm hiện hành). Turnover thấp bất thường kèm hiệu suất thấp cũng là vấn đề ("người kém không đi, người giỏi đi hết").

#### 2.2.2. Tỷ lệ giữ chân (Retention Rate)

$$\text{Retention} = \left(1 - \frac{L_{nhóm\_gốc}}{H_{đầu}}\right) \times 100\%$$

Retention thường tính cho **nhóm gốc** (cohort): những người có mặt đầu kỳ, bao nhiêu % vẫn còn cuối kỳ. Khác turnover ở chỗ không tính người mới vào rồi nghỉ trong cùng kỳ. Ví dụ đơn giản (xấp xỉ): 1 - 36/151 = 76,2%; lưu ý đây là xấp xỉ do tử số gồm cả người vào rồi ra trong năm.

### 2.3. Nhóm chỉ số nghỉ làm và hiện diện: Absenteeism, Bradford Factor

**Tại sao đo vắng mặt?** Vắng mặt không lên kế hoạch gây chi phí trực tiếp (trả thay, tăng ca) và gián tiếp (giảm chất lượng, ảnh hưởng đồng đội). Nó cũng là tín hiệu sớm của kiệt sức (burnout) hoặc bất mãn.

$$\text{Tỷ lệ vắng mặt} = \frac{\text{Số ngày công vắng không kế hoạch}}{\text{Số ngày công theo kế hoạch}} \times 100\%$$

**Bradford Factor** (xuất hiện từ nghiên cứu tại Trường Quản trị Bradford, Anh, thập niên 1980; thường dùng ở Anh) nhấn mạnh rằng nhiều đợt nghỉ ngắn gây xáo trộn hơn một đợt nghỉ dài:

$$B = S^2 \times D$$

Trong đó $S$ là số **đợt** nghỉ (spells) trong 52 tuần; $D$ là tổng số **ngày** nghỉ.

- **Vì sao bình phương $S$?** Nghỉ ngắn lẻ tẻ khó lên kế hoạch hơn nghỉ liền mạch; bình phương làm điểm tăng rất nhanh theo số đợt.
- **Ví dụ**: Nhân viên A nghỉ 9 ngày trong 3 đợt: $B = 3^2 \times 9 = 81$. Nhân viên B nghỉ 9 ngày liền 1 đợt (ví dụ nằm viện): $B = 1^2 \times 9 = 9$. Cùng 9 ngày, điểm khác 9 lần.
- **Cảnh báo**: Dùng Bradford máy móc để kỷ luật có thể bất công với người ốm thật hoặc nghỉ theo quyền hợp pháp (nghỉ ốm hưởng BHXH, nghỉ thai sản...). Chỉ dùng làm tín hiệu để **trò chuyện hỗ trợ**, không dùng làm căn cứ xử lý kỷ luật tự động. Quyền nghỉ ốm/thai sản theo Bộ luật Lao động 2019 và Luật BHXH 2024 (cần đối chiếu văn bản hiện hành).

### 2.4. Nhóm chỉ số tuyển dụng: Time-to-Fill, Cost-per-Hire, Offer Acceptance

| Chỉ số | Công thức | Tại sao quan trọng | Ví dụ (giả định minh họa) |
|---|---|---|---|
| Time-to-Fill | Số ngày từ lúc mở vị trí đến khi ứng viên nhận việc/nhập môn | Mỗi ngày trống vị trí = mất doanh thu/quá tải đồng đội | 38 ngày với vị trí Sales |
| Time-to-Hire | Từ lúc ứng viên nộp hồ sơ đến khi chấp nhận offer | Đo tốc độ quy trình, ứng viên giỏi không chờ lâu | 14 ngày |
| Cost-per-Hire | $\dfrac{\text{Chi phí tuyển nội bộ + bên ngoài}}{\text{Số người tuyển được}}$ | Đánh giá hiệu quả ngân sách tuyển | (180+60+90)tr / 38 = 8,68tr |
| Offer Acceptance Rate | $\dfrac{\text{Số offer được chấp nhận}}{\text{Số offer đã gửi}}$ | Thấp -> lương/thương hiệu tuyển dụng kém sức hấp dẫn | 38/50 = 76% |
| Quality of Hire | Điểm hiệu suất sau 6-12 tháng + giữ chân sau 12 tháng | Tuyển nhanh rẻ nhưng người nghỉ sớm là lãng phí | Trung bình điểm KPI người mới |

- **Cost-per-Hire - ví dụ chi tiết**: Chi phí đăng tin/headhunt/phí web việc làm 180 triệu, thời gian phỏng vấn của quản lý và HR quy tiền 60 triệu, chi phí kiểm tra, giới thiệu nhân viên 90 triệu -> tổng 330 triệu; 38 người tuyển -> $330/38 = 8{,}68$ triệu/người.
- **Cảnh báo**: Cost-per-hire thấp chưa chắc tốt nếu Quality of Hire thấp. Luôn đọc hai chỉ số cùng nhau.

### 2.5. Nhóm chỉ số hiệu quả tài chính của nhân sự

#### 2.5.1. Doanh thu trên mỗi nhân viên và Hệ số chi phí nhân sự

$$\text{Revenue per Employee (RPE)} = \frac{\text{Doanh thu}}{\overline{H}}$$

$$\text{HR Cost Factor (HCF)} = \frac{\text{Tổng chi phí nhân sự (lương + thưởng + BHXH + phúc lợi...)}}{\text{Doanh thu}}$$

**Tại sao dùng?** Cho biết "mỗi đồng lương trả ra tạo bao nhiêu đồng doanh thu", dùng so sánh theo thời gian và với đối thủ cùng ngành. RPE tăng nhưng chất lượng dịch vụ giảm có thể là dấu hiệu quá tải.

- **Ví dụ** (giả định minh họa): doanh thu 60.000 triệu, bình quân 151 người -> RPE = 60.000/151 = **397,4 triệu/người/năm**. Chi phí nhân sự 9.000 triệu -> HCF = 9.000/60.000 = **15%**.

#### 2.5.2. Human Capital ROI (Fitz-enz)

**Tại sao có chỉ số này?** CEO thường hỏi: "Đầu tư vào con người đem lại bao nhiêu?" Jac Fitz-enz đề xuất tính phần lợi nhuận tạo ra *sau khi loại trừ các chi phí không phải nhân sự* so với tổng chi phí nhân sự. Ý tưởng: lấy doanh thu trừ đi mọi chi phí khác (không phải lương, thưởng, phúc lợi), phần còn lại là "giá trị do con người tạo ra", chia cho chi phí bỏ ra cho con người.

$$HCROI = \frac{Rev - (Exp - (Pay + Ben))}{Pay + Ben}$$

Trong đó $Rev$ là doanh thu; $Exp$ là tổng chi phí hoạt động (gồm cả lương thưởng); $Pay + Ben$ là tổng lương thưởng và phúc lợi. Phần $Exp - (Pay+Ben)$ là chi phí phi nhân sự.

- **Ví dụ từng bước** (giả định minh họa): $Rev = 60.000$; $Exp = 52.000$; $Pay+Ben = 9.000$ (triệu đồng). Chi phí phi nhân sự = 52.000 - 9.000 = 43.000. Giá trị do con người tạo = 60.000 - 43.000 = 17.000. $HCROI = 17.000/9.000 = 1{,}89$. Diễn giải: mỗi 1 đồng chi cho nhân sự tạo ra 1,89 đồng lợi nhuận trước chi phí nhân sự. Nếu HCROI < 1 nghĩa là chi phí nhân sự lớn hơn giá trị tạo ra (sau chi phí khác) - cần xem lại.

### 2.6. Nhóm chỉ số phát triển & gắn kết: Training, Engagement, eNPS

| Chỉ số | Công thức/Cách đo | Tại sao | Lưu ý |
|---|---|---|---|
| Giờ đào tạo/nhân viên | $\dfrac{\text{Tổng giờ đào tạo}}{\overline{H}}$ | Đầu tư phát triển năng lực | Giờ nhiều không có nghĩa hiệu quả; gắn với kết quả |
| Chi phí đào tạo/nhân viên | $\dfrac{\text{Tổng chi phí đào tạo}}{\overline{H}}$ | So với ngân sách/ngành | |
| Điểm gắn kết (Engagement) | Điểm trung bình khảo sát 5 bậc | Dự báo sớm nghỉ việc, năng suất | Khảo sát ẩn danh |
| **eNPS** | % Promoter (9-10) - % Detractor (0-6) | Chỉ số đơn giản đo sự sẵn sàng giới thiệu nơi làm việc | Từ NPS của Fred Reichheld (2003) |

**eNPS - giải thích**: Câu hỏi: "Trên thang 0-10, bạn có sẵn sàng giới thiệu công ty này là nơi làm việc tốt cho bạn bè?" Người chấm 9-10 là Promoter, 7-8 là Passive (trung lập), 0-6 là Detractor.

$$eNPS = \%\text{Promoter} - \%\text{Detractor}$$

Giá trị từ -100 đến +100. Ví dụ (giả định minh họa): 150 người trả lời, 48 Promoter, 62 Passive, 40 Detractor: %P = 32,0%, %D = 26,7%, eNPS = 32,0 - 26,7 = **+5,3**. Mức gần 0 nghĩa là công ty "bình thường", chưa tạo được sự ủng hộ; nhìn kèm theo nhóm (phòng ban, thâm niên) mới có ý nghĩa.

### 2.7. Chi phí nghỉ việc (Cost of Turnover)

**Tại sao phải quy ra tiền?** Giám đốc thường xem nghỉ việc là chuyện "bình thường" vì không thấy khoản chi nào ghi là "chi phí nghỉ việc" trên sổ sách. Thực tế chi phí này nằm rải rác ở nhiều mục (đăng tuyển, thời gian phỏng vấn, đào tạo, giảm năng suất) nên bị đánh giá thấp. Khi quy thành tiền, bài toán giữ chân thành bài toán ROI mà CEO/CFO hiểu ngay.

$$C_{leaver} = C_{tuyển} + C_{phỏng\_vấn} + C_{onboarding} + C_{ramp} + C_{vacancy} + C_{hành\_chính}$$

| Thành phần | Nội dung | Cách ước tính |
|---|---|---|
| $C_{tuyển}$ | Đăng tin, phí web việc làm, headhunt, giới thiệu | Chi phí thực tế/số người tuyển |
| $C_{phỏng\_vấn}$ | Thời gian của HR và quản lý | Giờ x lương giờ |
| $C_{onboarding}$ | Đào tạo hội nhập, thiết bị, đồng phục | Chi phí thực tế |
| $C_{ramp}$ | Năng suất thấp khi người mới chưa quen việc | Lương x số tháng làm quen x % năng suất thiếu |
| $C_{vacancy}$ | Mất doanh thu/tăng ca khi vị trí trống | Lương x thời gian trống x hệ số |
| $C_{hành\_chính}$ | Phỏng vấn nghỉ việc, chốt công, quyết toán | Thời gian HR/kế toán |

Một nguyên tắc thường được dùng để tham khảo: chi phí thay thế một nhân viên có thể bằng khoảng nửa đến vài lần (thậm chí hơn với vị trí quản lý/chuyên môn cao) lương năm - **ước tính tham khảo, khác nhau theo vị trí, cần kiểm chứng với dữ liệu của chính doanh nghiệp**.

- **Ví dụ từng bước** (giả định minh họa, vị trí nhân viên bán hàng lương 15 triệu/tháng):
  - $C_{tuyển} = 6$ triệu; $C_{phỏng\_vấn} = 3$ triệu; $C_{onboarding} = 8$ triệu.
  - $C_{ramp}$: 3 tháng làm quen với năng suất thấp hơn 50% -> $15 \times 3 \times 0{,}5 = 22{,}5$ triệu.
  - $C_{vacancy}$: trống 1 tháng, thiệt hại 60% lương -> $15 \times 1 \times 0{,}6 = 9$ triệu.
  - $C_{hành\_chính} = 2$ triệu.
  - Tổng: $6 + 3 + 8 + 22{,}5 + 9 + 2 = 50{,}5$ triệu/người, tương đương **3,37 tháng lương** ($50{,}5/15$). Với 36 người nghỉ: $36 \times 50{,}5 = 1.818$ triệu/năm.

### 2.8. Phân tích dự báo nghỉ việc (Predictive Attrition)

**Vấn đề**: Biết "đã nghỉ bao nhiêu" (mô tả) chưa đủ; ta muốn biết *ai/nhóm nào có nguy cơ nghỉ tới* để can thiệp trước. Ba nhóm phương pháp phổ biến:

| Phương pháp | Ý tưởng cho người mới | Ưu | Nhược |
|---|---|---|---|
| Hồi quy logistic (Logistic regression) | Tính xác suất nghỉ (0-100%) từ các yếu tố | Dễ giải thích, ra được "yếu tố nào tăng nguy cơ bao nhiêu" | Giả định quan hệ tuyến tính trong log-odds |
| Cây quyết định (Decision tree) / Random forest | Chia nhóm theo chuỗi câu hỏi "có/không" | Trực quan, bắt được tương tác | Cây sâu dễ học vẹt (overfit); rừng khó giải thích |
| Phân tích sống còn (Survival analysis, Kaplan-Meier, Cox) | Nghiên cứu "sau bao lâu thì xảy ra sự kiện nghỉ việc" | Xử lý người chưa nghỉ (dữ liệu bị kiểm duyệt - censored) | Cần dữ liệu có thời điểm |

#### 2.8.1. Hồi quy logistic - giải thích và ví dụ tính tay

**Tại sao không dùng hồi quy tuyến tính thông thường?** Kết quả cần là *xác suất* nằm trong [0,1]; đường thẳng có thể cho giá trị âm hoặc >1. Hàm logistic (sigmoid) "ép" mọi giá trị về [0,1] theo hình chữ S.

$$P(\text{nghỉ}) = \frac{1}{1 + e^{-z}}, \qquad z = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots$$

Trong đó $P$ là xác suất nghỉ việc; $z$ là "điểm rủi ro" (log-odds); $\beta_0$ là hệ số chặn (rủi ro nền); $\beta_i$ là hệ số của biến $x_i$ (dương = tăng nguy cơ); $e^{\beta_i}$ là **tỷ số chênh (Odds Ratio)**: khi $x_i$ tăng 1 đơn vị, odds nghỉ nhân với $e^{\beta_i}$.

**Ví dụ từng bước** (hệ số giả định minh họa, thường được ước lượng từ dữ liệu bằng phần mềm):

- $z = -2{,}2 + 0{,}9 \cdot x_1 + 1{,}1 \cdot x_2 + 0{,}5 \cdot x_3$, trong đó $x_1 = 1$ nếu điểm hài lòng thấp; $x_2 = 1$ nếu 2 năm chưa thăng tiến/tăng lương; $x_3 = 1$ nếu đi làm >20 km.
- Odds Ratio: $e^{0{,}9} = 2{,}46$; $e^{1{,}1} = 3{,}00$; $e^{0{,}5} = 1{,}65$.

| Hồ sơ nhân viên | $z$ | $P = 1/(1+e^{-z})$ |
|---|---|---|
| Không yếu tố nào (nền) | -2,2 | **10,0%** |
| Hài lòng thấp | -1,3 | **21,4%** |
| Hài lòng thấp + 2 năm chưa thăng tiến | -0,2 | **45,0%** |
| Cả ba yếu tố | +0,3 | **57,4%** |

Cách tính một dòng: hồ sơ "hài lòng thấp + chưa thăng tiến": $z = -2{,}2 + 0{,}9 + 1{,}1 = -0{,}2$; $e^{0{,}2} = 1{,}2214$; $P = 1/(1 + 1{,}2214) = 0{,}450$.

**Ví dụ tỷ số chênh từ bảng 2x2** (giả định minh họa, 150 người): nhóm hài lòng thấp: 18 nghỉ, 37 ở lại (tỷ lệ nghỉ 32,7%); nhóm hài lòng cao: 18 nghỉ, 77 ở lại (18,9%). Odds nhóm thấp = 18/37 = 0,486; odds nhóm cao = 18/77 = 0,234; $OR = 0{,}486/0{,}234 = 2{,}08$. Hiểu: nhóm hài lòng thấp có odds nghỉ gấp khoảng 2,1 lần.

**Đánh giá mô hình**: không chỉ nhìn "độ chính xác" (accuracy). Khi chỉ ~20% người nghỉ, mô hình luôn đoán "ở lại" đã đúng 80%! Dùng **Precision/Recall/AUC**, và kiểm tra trên dữ liệu chưa dùng để huấn luyện (train/test split).

#### 2.8.2. Cây quyết định và Survival analysis (khái niệm)

```
              Toàn bộ nhân viên (tỷ lệ nghỉ 24%)
                           │
              Thâm niên < 12 tháng?
               ┌───────────┴───────────┐
              Có (tỷ lệ nghỉ 38%)    Không (tỷ lệ nghỉ 17%)
               │                        │
     Lương < trung vị nhóm?       Quản lý trực tiếp
        ┌──────┴──────┐           điểm gắn kết < 3,0?
       Có 52%       Không 28%      ┌──────┴──────┐
                                  Có 30%       Không 10%
  (Số liệu minh họa để hiểu cấu trúc cây)
```

**Survival analysis** trả lời "xác suất còn làm việc sau t tháng". Đường **Kaplan-Meier** vẽ tỷ lệ còn lại theo thời gian; **Cox proportional hazards** đo yếu tố làm tăng "tốc độ nghỉ". Ưu điểm lớn: người *vẫn đang làm việc* hôm nay không bị coi là "không nghỉ" mà được tính là "chưa nghỉ tới thời điểm hiện tại" (censored).

### 2.9. Dự báo nhu cầu - nguồn cung nhân lực và Chuỗi Markov

#### 2.9.1. Workforce Planning: cung - cầu

**Vấn đề**: Tuyển bao nhiêu người vào năm tới? Bằng **Cung - Cầu**:

$$\text{Nhu cầu tuyển mới} = \text{Nhu cầu nhân lực dự kiến} - \text{Nguồn cung nội bộ còn lại}$$

- **Dự báo cầu**: từ kế hoạch doanh thu/số chi nhánh/tỷ lệ người trên doanh thu (ví dụ cần 1 nhân viên/ 400 triệu doanh thu).
- **Dự báo cung nội bộ**: lực lượng hiện tại trừ nghỉ việc, hưu trí, chuyển bộ phận, cộng thăng chức - dùng Markov.

#### 2.9.2. Chuỗi Markov chuyển trạng thái nhân sự

**Nguồn gốc & ý tưởng**: Andrey Markov (nhà toán học Nga, đầu thế kỷ 20) nghiên cứu chuỗi trạng thái mà *trạng thái ngày mai chỉ phụ thuộc trạng thái hôm nay*. Trong HR, ta chia nhân viên thành các "trạng thái" (ví dụ nhóm thâm niên hoặc cấp bậc) và ước lượng xác suất chuyển giữa các trạng thái mỗi kỳ. Ma trận xác suất chuyển $P$ cho phép dự báo headcount nhiều kỳ phía trước chỉ bằng phép nhân ma trận.

$$\mathbf{s}_{t+1} = \mathbf{s}_t \cdot P + \mathbf{h}_{t+1}$$

Trong đó $\mathbf{s}_t$ là vector số người ở mỗi trạng thái tại kỳ $t$; $P$ là ma trận chuyển (mỗi hàng cộng bằng 1, hàng = trạng thái hiện tại, cột = trạng thái kỳ sau); $\mathbf{h}_{t+1}$ là vector số người tuyển mới (vào trạng thái đầu tiên).

**Cách ước lượng $P$**: $P_{ij} = \dfrac{\text{Số người chuyển từ } i \text{ sang } j}{\text{Số người ở } i \text{ đầu kỳ}}$, lấy từ dữ liệu lịch sử các kỳ trước.

**Ví dụ nhỏ tính tay 1 tháng** (ma trận giả định minh họa; xem ví dụ đầy đủ 12 tháng ở mục 3.3): Trạng thái A (<12 tháng) = 30 người, B (12-36 tháng) = 70, C (>36 tháng) = 50; tuyển 3,2 người/tháng vào A. Xác suất tháng: A: ở lại 0,88, lên B 0,08, nghỉ 0,04; B: ở lại 0,955, lên C 0,025, nghỉ 0,02; C: ở lại 0,99, nghỉ 0,01.

- A mới = 30x0,88 + 3,2 = 26,4 + 3,2 = **29,6**.
- B mới = 30x0,08 + 70x0,955 = 2,4 + 66,85 = **69,25**.
- C mới = 70x0,025 + 50x0,99 = 1,75 + 49,5 = **51,25**.
- Số nghỉ = 30x0,04 + 70x0,02 + 50x0,01 = 1,2 + 1,4 + 0,5 = **3,1**. Tổng người = 29,6 + 69,25 + 51,25 = 150,1.

**Giới hạn**: giả định xác suất không đổi theo thời gian (thực tế đổi theo mùa vụ, kinh tế) và "không nhớ" lịch sử; chỉ dùng như công cụ ước lượng, cập nhật $P$ thường xuyên.

### 2.10. Phân tích công bằng lương (Pay Equity)

**Vấn đề**: Chênh lệch lương giữa nhóm (ví dụ nam - nữ, giữa các chi nhánh) có thể là chính đáng (khác chức danh, thâm niên) hoặc không. Hai cách đo:

| Chỉ số | Công thức | Ý nghĩa |
|---|---|---|
| Pay gap thô (raw/unadjusted) | $\dfrac{\bar{W}_{A} - \bar{W}_{B}}{\bar{W}_{A}} \times 100\%$ | Chênh lệch trung bình tổng thể; chưa phân biệt vị trí |
| Pay gap hiệu chỉnh (adjusted) | Hệ số nhóm trong hồi quy $\ln(\text{lương}) = \alpha + \beta_1\,\text{nhóm} + \beta_2\,\text{cấp bậc} + \beta_3\,\text{thâm niên} + \beta_4\,\text{hiệu suất}$ | Chênh lệch còn lại *sau khi* kiểm soát các yếu tố chính đáng |
| Compa-ratio | $\dfrac{\text{Lương thực}}{\text{Trung điểm khung lương}}$ | <0,9 hoặc >1,1 cần xem xét |

**Tại sao dùng $\ln$(lương)?** Lương lệch phải (một số ít người lương rất cao); lấy logarit làm phân phối cân hơn và hệ số $\beta_1$ đọc được gần như *phần trăm chênh lệch*.

- **Ví dụ pay gap thô** (giả định minh họa, 4 người mỗi nhóm cùng vị trí ví dụ, triệu đồng/tháng): nam 22, 25, 28, 30 (TB 26,25); nữ 20, 22, 26, 28 (TB 24,0). Gap thô = (26,25 - 24,0)/26,25 = **8,57%**. Sau đó phải kiểm tra: chênh do thâm niên/chức danh hay không? Nếu sau khi kiểm soát vẫn còn khoảng cách, cần xem lại chính sách (Bộ luật Lao động 2019 quy định nguyên tắc bình đẳng, không phân biệt đối xử - cần đối chiếu văn bản hiện hành).

### 2.11. Phân tích mạng lưới tổ chức (Organizational Network Analysis - ONA)

**Khái niệm**: Sơ đồ tổ chức chỉ cho thấy *ai báo cáo cho ai* (mạng hình thức). ONA vẽ ra *ai thực sự trao đổi thông tin với ai* (mạng phi hình thức) dựa trên khảo sát ("bạn hỏi ý kiến ai khi gặp vấn đề?") hoặc siêu dữ liệu giao tiếp (cần cực kỳ thận trọng về quyền riêng tư).

| Khái niệm | Ý nghĩa | Ứng dụng |
|---|---|---|
| Degree centrality | Số kết nối trực tiếp | Tìm "người kết nối" |
| Betweenness | Nằm trên nhiều đường đi giữa các nhóm | Phát hiện điểm nghẽn/cầu nối - nếu họ nghỉ, 2 nhóm bị tách |
| Silo | Nhóm ít liên kết ra ngoài | Cải thiện phối hợp liên phòng |

Đối với SME: khảo sát ẩn danh ngắn 3 câu là đủ, không cần giám sát email/chat (rủi ro pháp lý và niềm tin).

### 2.12. Đạo đức, pháp lý dữ liệu và thiên kiến thuật toán

**Tại sao bắt buộc?** Dữ liệu nhân sự là dữ liệu về *con người cụ thể* (lương, sức khỏe, kỷ luật, đánh giá). Dùng sai có thể gây tổn hại thật (mất việc, bị phân biệt) và vi phạm pháp luật.

| Nguyên tắc | Nội dung thực hành | Cơ sở tham khảo (cần đối chiếu văn bản hiện hành) |
|---|---|---|
| Minh bạch & mục đích | Nói rõ thu thập dữ liệu gì, để làm gì; không dùng ngoài mục đích | Luật BVDLCN 91/2025/QH15 và NĐ 356/2025/NĐ-CP |
| Đồng ý | Xin sự đồng ý rõ ràng, có thể rút lại, nhất là với dữ liệu nhạy cảm | Luật BVDLCN 91/2025/QH15 và NĐ 356/2025/NĐ-CP |
| Tối thiểu hóa dữ liệu | Chỉ thu thập thứ thật sự cần | Nguyên tắc bảo vệ dữ liệu |
| Ẩn danh/gộp nhóm | Báo cáo theo nhóm tối thiểu (ví dụ ≥ 5 người) để không lộ cá nhân | Thực hành tốt |
| Bảo mật & phân quyền | Chỉ HR/quản lý liên quan được xem; ghi nhật ký truy cập | |
| Có con người quyết định | Mô hình chỉ hỗ trợ; quyết định bất lợi (sa thải, không tuyển) phải do người xem xét | Thực hành tốt |
| Công bằng thuật toán | Kiểm tra kết quả theo giới tính, tuổi, vùng miền... | Bộ luật Lao động 2019 - không phân biệt đối xử |

**Thiên kiến thuật toán (Algorithmic bias)** xảy ra khi mô hình học từ dữ liệu quá khứ vốn đã thiên lệch (ví dụ lịch sử tuyển dụng ưu tiên nam giới) và "học" luôn thiên lệch đó. Xem case 3.2.

> **Lưu ý pháp lý**: Dữ liệu sức khỏe, thông tin về nghỉ ốm/thai sản, quan điểm... có thể được coi là dữ liệu cá nhân nhạy cảm theo quy định về bảo vệ dữ liệu cá nhân; việc xử lý có thể cần đánh giá tác động và đăng ký/thông báo theo quy định. Tài liệu này không phải tư vấn pháp lý - hãy tham vấn luật sư/chuyên gia pháp chế.

### 2.13. Dashboard và kể chuyện bằng dữ liệu (Data Storytelling)

**Tại sao?** Phân tích đúng nhưng không thuyết phục được lãnh đạo thì không tạo hành động. Công thức kể chuyện: **Bối cảnh -> Phát hiện -> Hệ quả bằng tiền -> Đề xuất hành động -> Cần quyết định gì**.

| Nguyên tắc dashboard | Ví dụ áp dụng |
|---|---|
| Ít chỉ số, đúng người xem | Giám đốc xem 6-8 chỉ số; trưởng bộ phận xem chi tiết nhóm mình |
| So sánh có ngữ cảnh | Mỗi con số kèm kỳ trước, mục tiêu, màu xanh/vàng/đỏ |
| Từ tổng quan xuống chi tiết | Công ty -> phòng -> nhóm -> cá nhân (cá nhân chỉ HR) |
| Dùng biểu đồ phù hợp | Xu hướng = đường; so sánh nhóm = cột; cơ cấu = cột chồng |
| Mỗi biểu đồ có tiêu đề "kết luận" | "Sales nghỉ gấp 1,4 lần mức trung bình" thay vì "Turnover theo phòng" |

```
┌──────────────────────── HR DASHBOARD (mẫu có thể copy) ───────────────────────┐
│ KPI:  Headcount 152 │ Turnover 23,8% ▲ │ Early-90d 31,6% ▲ │ eNPS +5,3 │ │
├────────────────────────────────┬──────────────────────────────────────────────┤
│ Turnover theo phòng (cột)      │ Xu hướng nghỉ việc 12 tháng (đường)          │
│ Sales      ████████ 32,7%      │   ╱╲   ╱╲                                    │
│ Ops        █████ 20,0%         │ ─╱  ╲_╱  ╲___                                │
│ Support    █████ 20,0%         │                                              │
│ Back-off   ███ 13,3%           │                                              │
├────────────────────────────────┼──────────────────────────────────────────────┤
│ Chi phí nghỉ việc lũy kế (tr)  │ Cảnh báo/Hành động ưu tiên                   │
│ 1.818 / năm                    │ 1. Rà soát onboarding 90 ngày (Sales)        │
│                                │ 2. Pilot chương trình giữ chân Sales         │
└────────────────────────────────┴──────────────────────────────────────────────┘
```

---
## III. Case Studies thực tế

### 3.1. Case Study Thành công: Google - Project Oxygen và Project Aristotle (dữ liệu để hiểu "quản lý giỏi" và "đội nhóm giỏi")

> **Ghi chú nguồn**: Nội dung dựa trên thông tin Google đã công bố công khai qua các bài viết, phỏng vấn, tài liệu re:Work. Các chi tiết định lượng cụ thể dưới đây là **ước tính/minh họa** để làm rõ cách phân tích; cần kiểm chứng với nguồn gốc trước khi trích dẫn chính thức.

#### Bối cảnh

Cuối thập niên 2000, Google là công ty công nghệ có văn hóa "kỹ sư là trung tâm" và không ít người trong công ty tin rằng quản lý cấp trung không quan trọng ("kỹ sư giỏi tự làm được"). Bộ phận People Operations đặt câu hỏi khoa học: **Quản lý có thực sự tạo khác biệt không? Và nếu có, một quản lý giỏi làm những gì?**

#### Phương pháp (Project Oxygen - khởi động khoảng 2008)

| Bước | Việc làm | Giải thích "tại sao" |
|---|---|---|
| 1. Định nghĩa kết quả | Gộp khảo sát nhân viên về quản lý, đánh giá hiệu suất, tỷ lệ giữ chân, chia nhóm quản lý "tốt nhất" và "kém nhất" (nhóm tứ phân vị trên/dưới) | Cần thước đo khách quan thay vì cảm tính |
| 2. So sánh đối chiếu | So sánh hai nhóm quản lý về mức gắn kết, nghỉ việc | Kiểm chứng: có khác biệt thật hay không |
| 3. Phân tích định tính | Phỏng vấn nhân viên của quản lý tốt và kém, mã hóa nội dung ghi chú đánh giá | Tìm hành vi cụ thể tạo ra khác biệt |
| 4. Rút ra hành vi | Tổng hợp thành danh sách hành vi (ban đầu 8, sau mở rộng 10) | Biến phát hiện thành nội dung đào tạo |
| 5. Can thiệp và đo lại | Đào tạo/phản hồi cho quản lý, theo dõi điểm cải thiện | Đóng vòng lặp bằng dữ liệu |

Theo thông tin công khai, kết quả cho thấy chất lượng quản lý có liên hệ đáng kể với gắn kết và giữ chân; hành vi nổi bật là "là người huấn luyện tốt", trao quyền không quản vi mô, quan tâm sức khỏe và thành công của nhân viên, có tầm nhìn rõ ràng - nghĩa là **kỹ năng mềm của quản lý có thể đo, huấn luyện được**, chứ không chỉ là "tài năng bẩm sinh".

#### Project Aristotle (khoảng 2012-2015)

Câu hỏi: "Điều gì làm nên đội nhóm hiệu quả?" Google phân tích hàng trăm đội nhóm, thử các giả thuyết "hiển nhiên" (đội toàn người giỏi, đội đồng quê, đội có thâm niên giống nhau...) và **không tìm thấy mối liên hệ rõ rệt** giữa thành phần thành viên và hiệu quả. Điều tạo khác biệt là **cách đội nhóm vận hành**, trong đó **an toàn tâm lý (psychological safety)** - khái niệm của Amy Edmondson (Harvard) - nổi lên là yếu tố quan trọng nhất, theo công bố của Google.

#### Phân tích ý nghĩa kinh doanh (ví dụ minh họa số học)

Giả sử một công ty có 1.000 nhân viên, chi phí thay thế bình quân 1 người là 100 triệu (giả định minh họa). Nếu nâng được điểm gắn kết ở nhóm của quản lý yếu và giảm turnover của nhóm này từ 20% xuống 14%:

- Số nhân viên nhóm này: 200 người. Nghỉ trước: 200 x 20% = 40 người; sau: 200 x 14% = 28 người; giảm 12 người.
- Tiết kiệm = 12 x 100 triệu = **1.200 triệu/năm** (minh họa), chưa tính giá trị năng suất/đổi mới.

#### Bài học

1. **Bắt đầu bằng câu hỏi kinh doanh**, không bắt đầu bằng công cụ.
2. **Kết hợp định lượng + định tính**: số liệu cho biết *có khác biệt*, phỏng vấn cho biết *khác ở đâu*.
3. **Đóng vòng lặp**: phát hiện phải biến thành hành động (đào tạo, tiêu chí đánh giá quản lý) và đo lại.
4. **Kiểm chứng giả định phổ biến**: nhiều niềm tin "hiển nhiên" trong tổ chức cần được kiểm tra bằng dữ liệu.
5. **Áp dụng cho SME**: không cần dữ liệu khổng lồ - một khảo sát 8-10 câu về quản lý trực tiếp mỗi quý + so sánh turnover theo quản lý đã là phiên bản thu nhỏ của Project Oxygen.

### 3.2. Case Study Thất bại: Công cụ tuyển dụng thiên kiến của Amazon (báo chí đưa tin năm 2018 - cần kiểm chứng)

> **Ghi chú nguồn**: Thông tin dựa trên các bài báo công bố năm 2018 (đáng chú ý là Reuters) về một công cụ AI chấm điểm hồ sơ ứng viên mà Amazon phát triển nội bộ rồi ngừng sử dụng. Các chi tiết có thể không đầy đủ hoặc được đưa tin theo nguồn ẩn danh; **cần kiểm chứng trước khi trích dẫn chính thức**. Phần phân tích định lượng dưới đây là **số liệu giả định minh họa**, không phải số liệu của Amazon.

#### Bối cảnh

Theo báo chí, từ khoảng 2014 một nhóm kỹ sư xây dựng mô hình học máy để chấm hồ sơ ứng viên (1-5 sao) nhằm tự động hóa sàng lọc CV. Mô hình được huấn luyện bằng các hồ sơ nộp vào công ty trong khoảng 10 năm trước đó - tức là phản ánh **ai đã được tuyển trong quá khứ**.

#### Điều gì đã xảy ra (theo báo chí)

Vì ngành công nghệ lịch sử có đa số ứng viên và nhân sự nam, mô hình được cho là học được rằng đặc điểm gắn với nam giới là "tốt": hồ sơ có từ như "women's" (ví dụ "câu lạc bộ cờ vua nữ") bị hạ điểm; hồ sơ tốt nghiệp từ một số trường nữ sinh cũng bị trừ điểm. Nhóm kỹ sư sửa các từ khóa cụ thể nhưng không thể bảo đảm mô hình không tìm ra cách phân biệt khác; công cụ cuối cùng bị ngừng sử dụng cho quyết định tuyển dụng.

#### Phân tích "tại sao thất bại" bằng ví dụ số học minh họa

Giả định lịch sử tuyển của một công ty (số giả định):

| Nhóm | Số hồ sơ lịch sử | Được tuyển | Tỷ lệ được tuyển |
|---|---|---|---|
| Nam | 8.000 | 800 | 10,0% |
| Nữ | 2.000 | 100 | 5,0% |

Mô hình học từ nhãn "đã được tuyển". Vì tỷ lệ được tuyển của nữ chỉ bằng 5,0/10,0 = **0,50** tỷ lệ của nam (rule of thumb "80%" trong tuyển dụng ở Mỹ coi dưới 0,8 là dấu hiệu tác động bất lợi - chỉ là tham chiếu quốc tế, không phải quy định VN), mô hình sẽ học lại sự chênh lệch này như một "quy luật". Mô hình *không hề cố ý* phân biệt - nó tối ưu hóa việc "bắt chước quá khứ".

Nếu dùng mô hình này lọc 5.000 hồ sơ mới (50% nam, 50% nữ) theo cùng xu hướng: kỳ vọng chọn nam = 2.500 x 10% = 250; nữ = 2.500 x 5% = 125. Quá khứ thiên lệch được **nhân rộng tự động** và "nhìn như khách quan" vì do máy quyết định.

#### Bài học

| Bài học | Hành động cụ thể |
|---|---|
| Dữ liệu quá khứ mang theo thiên kiến quá khứ | Kiểm tra dữ liệu huấn luyện theo giới/độ tuổi/vùng miền trước khi xây mô hình |
| Xóa biến "giới tính" chưa đủ | Biến thay thế (proxy): tên trường, từ khóa, sở thích có thể "rò rỉ" thông tin giới |
| Phải kiểm tra kết quả theo nhóm (fairness audit) | Báo cáo tỷ lệ được chọn theo nhóm; đặt ngưỡng cảnh báo |
| Có con người trong vòng lặp | Mô hình chỉ gợi ý; con người quyết định cuối cùng và giải thích được |
| Minh bạch với ứng viên và nhân viên | Thông báo rõ dữ liệu nào được dùng cho mục đích gì (Luật BVDLCN 91/2025/QH15 và NĐ 356/2025/NĐ-CP - cần đối chiếu) |
| Biết khi nào dừng | Dám loại bỏ công cụ khi không bảo đảm công bằng |

**Khuyến nghị cho SME Việt Nam**: SME hiếm khi tự xây AI tuyển dụng, nhưng thường mua phần mềm có tính năng "chấm điểm CV tự động". Hãy hỏi nhà cung cấp: mô hình huấn luyện bằng dữ liệu nào? Có báo cáo kiểm tra thiên kiến không? Ai chịu trách nhiệm khi quyết định sai? Nếu không trả lời được, chỉ dùng như công cụ sắp xếp, không dùng để loại tự động.

### 3.3. Case Study SME Việt Nam: Công ty "An Phát Retail" (150 nhân sự) - phân tích nghỉ việc, chi phí, dự báo Markov và ROI giữ chân (giả định minh họa)

> **Toàn bộ số liệu trong case này là giả định minh họa, tự thiết kế.** "An Phát Retail" là doanh nghiệp giả định, không đại diện cho doanh nghiệp thật nào. Mọi phép tính đã được kiểm tra bằng Python trước khi ghi vào tài liệu.

#### Bối cảnh

An Phát Retail là chuỗi bán lẻ đồ gia dụng và điện máy nhỏ tại TP.HCM với 8 cửa hàng, quy mô 150 nhân sự đầu năm, 152 người cuối năm. Doanh thu năm vừa qua 60.000 triệu đồng; tổng chi phí hoạt động 52.000 triệu; chi phí nhân sự (lương, thưởng, BHXH, phúc lợi) 9.000 triệu. Giám đốc điều hành (CEO) thấy "nhân viên đi ra đi vào liên tục" nhưng chưa có số liệu. Bà trưởng phòng Nhân sự được giao phân tích dữ liệu năm vừa qua và đề xuất giải pháp. Bốn nhóm nhân sự: Sales (55 người), Vận hành kho/giao hàng - Ops (50), Chăm sóc khách hàng - Support (30), Văn phòng - Back-office (15).

#### Bước 1 - Làm sạch dữ liệu và thống nhất định nghĩa

Phát hiện: file Excel của HR và file của Kế toán lệch nhau 4 người vì Kế toán tính cả 4 cộng tác viên thời vụ. Hai bên thống nhất từ điển: Headcount = người có HĐLĐ hiệu lực (không tính CTV); "nghỉ việc" = ngày chấm dứt HĐLĐ. Sau làm sạch: 36 người nghỉ trong năm (27 tự nguyện, 9 không tự nguyện); 38 người được tuyển, trong đó 12 người nghỉ trong 90 ngày đầu.

#### Bước 2 - Tính các chỉ số mô tả (cấp 1)

- Headcount bình quân: $\overline{H} = (150 + 152)/2 = 151$.
- Turnover tổng: $36/151 = 23{,}8\%$; tự nguyện: $27/151 = 17{,}9\%$; không tự nguyện: $9/151 = 6{,}0\%$.
- Turnover sớm 90 ngày: $12/38 = 31{,}6\%$.
- Revenue per Employee: $60.000/151 = 397{,}4$ triệu/người. HR Cost Factor: $9.000/60.000 = 15{,}0\%$.
- Human Capital ROI: $[60.000 - (52.000 - 9.000)]/9.000 = 17.000/9.000 = 1{,}89$.
- eNPS (khảo sát 150 người): 48 Promoter, 62 Passive, 40 Detractor -> $32{,}0\% - 26{,}7\% = +5{,}3$.

**Diễn giải**: Turnover 23,8% là cao nhưng chưa nói lên "ở đâu" - chuyển sang cấp chẩn đoán. Con số đáng lo nhất là turnover sớm 31,6%: gần 1/3 người mới bỏ đi trước khi kịp tạo giá trị, chứng tỏ có vấn đề về tuyển chọn hoặc hội nhập.

#### Bước 3 - Chẩn đoán theo nhóm (cấp 2)

| Nhóm | Người (bình quân) | Người nghỉ | Turnover | Chi phí nghỉ việc (tr) | Tỷ trọng số nghỉ |
|---|---|---|---|---|---|
| Sales | 55 | 18 | 32,7% | 909,0 | 50,0% |
| Ops | 50 | 10 | 20,0% | 505,0 | 27,8% |
| Support | 30 | 6 | 20,0% | 303,0 | 16,7% |
| Back-office | 15 | 2 | 13,3% | 101,0 | 5,6% |
| **Tổng** | **150** | **36** | **24,0%** | **1.818,0** | **100%** |

*(Ghi chú: bảng dùng headcount đầu kỳ 150 làm mẫu số theo nhóm nên tổng 24,0% khác 23,8% khi dùng bình quân 151; cần nói rõ khi báo cáo - chọn một cách và dùng nhất quán.)*

Sales chỉ chiếm 55/150 = 36,7% nhân sự nhưng chiếm 50,0% số người nghỉ. Turnover của Sales (32,7%) cao gấp 32,7/24,0 = 1,36 lần trung bình công ty. Phỏng vấn nghỉ việc (exit interview) ở Sales cho thấy ba lý do hàng đầu: thu nhập không ổn định do doanh số, ít được huấn luyện 3 tháng đầu, quản lý cửa hàng gây áp lực.

#### Bước 4 - Chi phí nghỉ việc (xem công thức mục 2.7)

Lương trung bình vị trí điển hình 15 triệu/tháng:

| Thành phần | Công thức | Triệu đồng |
|---|---|---|
| Tuyển dụng | Chi phí đăng tin/phí web việc làm/giới thiệu | 6,0 |
| Phỏng vấn | Thời gian HR + quản lý | 3,0 |
| Hội nhập (onboarding) | Đào tạo, đồng phục, thiết bị | 8,0 |
| Giảm năng suất | $15 \times 3 \times 0{,}5$ | 22,5 |
| Vị trí trống | $15 \times 1 \times 0{,}6$ | 9,0 |
| Hành chính | Chốt công, quyết toán, exit interview | 2,0 |
| **Tổng / người** | | **50,5** (= 3,37 tháng lương) |

Chi phí tổng: $36 \times 50{,}5 = 1.818$ triệu/năm, bằng $1.818/60.000 = 3{,}0\%$ doanh thu, và bằng $1.818/9.000 = 20{,}2\%$ tổng chi phí nhân sự. **Ý nghĩa**: mỗi năm công ty "mất" khoảng 1,8 tỷ đồng vì nghỉ việc nhưng khoản này không nằm trên dòng nào trong báo cáo kết quả kinh doanh. Riêng 12 người nghỉ trong 90 ngày đầu: $12 \times 50{,}5 = 606$ triệu - gần 1/3 tổng chi phí, hoàn toàn có thể ngăn ngừa bằng tuyển chọn và hội nhập tốt hơn. *(Lưu ý: ước tính này dùng chi phí bình quân; thực tế vị trí quản lý đắt hơn nhiều. Đây là cách đánh giá cấp độ lớn, không phải kế toán chính xác.)*

#### Bước 5 - Dự báo Markov 12 tháng (cấp 3)

**Ba trạng thái** theo thâm niên: A (<12 tháng), B (12-36 tháng), C (>36 tháng), cộng trạng thái hấp thụ "Nghỉ". Ma trận xác suất chuyển hàng tháng (ước lượng từ dữ liệu 24 tháng - giả định minh họa):

| Từ \ Sang | A | B | C | Nghỉ | Tổng |
|---|---|---|---|---|---|
| A (<12 tháng) | 0,880 | 0,080 | 0,000 | 0,040 | 1,000 |
| B (12-36 tháng) | 0,000 | 0,955 | 0,025 | 0,020 | 1,000 |
| C (>36 tháng) | 0,000 | 0,000 | 0,990 | 0,010 | 1,000 |

Vector đầu kỳ: A = 30, B = 70, C = 50 (tổng 150). Tuyển 3,2 người/tháng (≈38 người/năm, khớp với số tuyển thực tế) vào A.

**Tính tay tháng 1**: A = 30x0,88 + 3,2 = 29,6; B = 30x0,08 + 70x0,955 = 69,25; C = 70x0,025 + 50x0,99 = 51,25; nghỉ = 30x0,04 + 70x0,02 + 50x0,01 = 3,1. Tổng = 150,1.

**Kết quả 12 tháng** (chạy bằng Python, làm tròn 1 chữ số):

| Tháng | Nghỉ trong tháng | A | B | C | Tổng |
|---|---|---|---|---|---|
| 1 | 3,10 | 29,6 | 69,2 | 51,2 | 150,1 |
| 3 | 3,06 | 28,9 | 67,8 | 53,7 | 150,4 |
| 6 | 3,02 | 28,2 | 65,6 | 57,0 | 150,8 |
| 9 | 2,99 | 27,7 | 63,6 | 60,2 | 151,4 |
| 12 | 2,97 | 27,4 | 61,7 | 63,0 | 152,1 |

Tổng nghỉ cả 12 tháng ≈ **36,3 người** (khớp thực tế 36 -> mô hình hiệu chỉnh hợp lý). Headcount cuối năm ≈ 152,1.

**Dự báo nhu cầu năm sau**: kế hoạch tăng doanh thu 8%: $60.000 \times 1{,}08 = 64.800$ triệu. Giữ năng suất 397,4 triệu/người -> cần $64.800/397{,}35 = 163{,}1$ người. Cung nội bộ cuối năm nếu tuyển như hiện nay là 152,1. Muốn đạt 163 cần tăng tuyển từ 3,2 lên khoảng 4,3 người/tháng (mô phỏng cho headcount cuối năm 163,0 và số nghỉ 38,6): tuyển khoảng **52 người/năm** thay vì 38. **Ý nghĩa**: phần lớn nhu cầu tuyển không phải để tăng quy mô (chỉ +11 người ròng) mà để *bù người nghỉ* (≈38). Nếu giảm nghỉ việc, cần tuyển ít hơn đáng kể - nối vào bước tiếp theo.

Nhận xét cấu trúc: nhóm A (<12 tháng) co lại từ 30 xuống 27,4 trong khi C tăng từ 50 lên 63,0. Nhóm thâm niên >3 năm ổn định (nghỉ 1%/tháng) còn rủi ro dồn ở nhóm A (4%/tháng, gấp 4 lần nhóm C) - nhất quán với con số turnover sớm cao ở Bước 2.

#### Bước 6 - Xếp hạng nhóm rủi ro (cấp 3-4)

Chấm điểm đơn giản kết hợp 3 yếu tố (trọng số giả định): turnover của nhóm (50%), tỷ lệ turnover sớm (30%), điểm eNPS nhóm (20%, đảo chiều):

| Hạng | Nhóm | Turnover | Chi phí nghỉ việc (tr) | Ưu tiên |
|---|---|---|---|---|
| 1 | Sales (ưu tiên người thâm niên <12 tháng) | cao nhất (32,7%) | 909,0 | Rất cao - can thiệp ngay |
| 2 | Ops | 20,0% | 505,0 | Cao - rà soát ca làm/tăng ca |
| 3 | Support | 20,0% | 303,0 | Trung bình |
| 4 | Back-office | 13,3% | 101,0 | Theo dõi |

Phân bổ nguồn lực theo nguyên tắc Pareto (xem phân loại ABC ở file Tồn kho): Sales + Ops = 77,8% số nghỉ và 77,8% chi phí (= (909 + 505)/1.818 = 0,778), nên dồn đầu tư vào hai nhóm này.

**Mô hình logistic minh họa** áp dụng cho nhân viên Sales: biến "hài lòng thấp", "2 năm không thăng tiến", "đi làm >20 km" (hệ số ở mục 2.8.1) -> nhân viên Sales hài lòng thấp và 2 năm không được thăng tiến có xác suất nghỉ ≈ 45,0%, cao gấp 4,5 lần nền 10,0%. HR lập danh sách 10 người thuộc nhóm này để quản lý trực tiếp trò chuyện (giữ chân chủ động, không dùng để kỷ luật).

#### Bước 7 - Chương trình giữ chân và ROI (cấp 4)

**Chương trình đề xuất (3 hạng mục tập trung Sales, Ops, Support)**:

| Hạng mục | Nội dung | Chi phí (tr/năm) |
|---|---|---|
| Điều chỉnh thu nhập Sales | Thưởng giữ chân/đảm bảo thu nhập tối thiểu: 55 người x 1,2 tr | 66,0 |
| Mentor và "buddy" 90 ngày | Phụ cấp mentor + thời gian | 60,0 |
| Khảo sát gắn kết quý + phân tích | Công cụ khảo sát, thời gian HR | 24,0 |
| Đào tạo quản lý cửa hàng | Khóa huấn luyện 8 quản lý (kiểu Project Oxygen) | 90,0 |
| **Tổng** | | **240,0** |

**Mục tiêu (giả định)**: giảm số người nghỉ Sales 18 -> 12 (-6), Ops 10 -> 8 (-2), Support 6 -> 5 (-1) = giảm 9 người; nghỉ còn 27, turnover = 27/151 = 17,9%.

- **Lợi ích** = 9 x 50,5 = **454,5 triệu**.
- **Lợi ích ròng** = 454,5 - 240 = **214,5 triệu**.
- **ROI** = 214,5/240 = **89,4%**.
- **Thời gian hoàn vốn** = 240/(454,5/12) = **6,3 tháng**.

**Phân tích độ nhạy**: điểm hòa vốn khi chương trình giữ được $240/50{,}5 = 4{,}75$ người, tức cần giữ ít nhất **5 người** là không lỗ. Nếu chỉ giữ được 6 người: lợi ích 303 triệu, ROI = (303 - 240)/240 = 26,3%. Nếu giữ được 9: ROI 89,4%. Rủi ro không cao vì ngưỡng hòa vốn thấp hơn mục tiêu gần một nửa.

**Thiết kế đánh giá nhân quả (tránh nhầm lẫn tương quan)**: Không áp dụng đồng loạt. Chia các cửa hàng Sales thành nhóm thử nghiệm (4 cửa hàng) và nhóm đối chiếu (4 cửa hàng tương đương về doanh số/khu vực) trong 6 tháng, rồi so turnover. Nếu thử nghiệm giảm rõ hơn đối chiếu thì mới nhân rộng; nếu nghỉ việc giảm cả ở nhóm đối chiếu, nguyên nhân có thể do thị trường chứ không do chương trình.

#### Bước 8 - Kết luận và khuyến nghị hành động

1. **Ngay**: thống nhất từ điển chỉ số; tạo bảng "Employee master" một nguồn duy nhất; cập nhật hàng tháng.
2. **30 ngày**: sửa quy trình 90 ngày đầu (buddy, kiểm tra tuần 2, 4, 8, 12) - nhắm giảm turnover sớm từ 31,6% xuống dưới 20% (tức < 8 người trong 38 người tuyển).
3. **Quý tới**: pilot chương trình giữ chân ở 4 cửa hàng, đo trước-sau và so với đối chiếu.
4. **Quản trị dữ liệu**: lập quy chế dữ liệu nhân sự, thông báo mục đích thu thập cho nhân viên, báo cáo theo nhóm tối thiểu 5 người (Luật BVDLCN 91/2025/QH15 và NĐ 356/2025/NĐ-CP - cần đối chiếu).
5. **Báo cáo cho CEO** theo cấu trúc: Bối cảnh -> Phát hiện (Sales nghỉ gấp 1,36 lần) -> Hệ quả (1,8 tỷ/năm) -> Đề xuất (240 triệu, hoàn vốn 6,3 tháng) -> Cần quyết định (phê duyệt pilot).

**Bài học tổng kết case**: (a) làm sạch định nghĩa trước; (b) quy ra tiền để thuyết phục; (c) tập trung nhóm tạo phần lớn chi phí; (d) thiết kế đánh giá để không tự lừa mình; (e) đạo đức dữ liệu không phải việc "làm sau".

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình triển khai HR Analytics theo quy mô

| Quy mô | Việc nên làm | Công cụ | Việc KHÔNG nên làm |
|---|---|---|---|
| <30 người | Bảng nhân sự Excel chuẩn; đếm headcount, nghỉ việc, lý do nghỉ; trò chuyện 1-1 | Google Sheets | Xây mô hình dự đoán (quá ít dữ liệu) |
| 30-100 người | Dashboard 6-8 chỉ số hàng tháng; phân tích nghỉ việc theo phòng/quản lý; khảo sát eNPS 2 lần/năm | Sheets/Excel + Looker Studio; phần mềm HRM cơ bản | Dùng chỉ số đơn lẻ không so sánh |
| 100-300 người | HRIS tập trung; chi phí nghỉ việc; pilot giữ chân; Markov dự báo; kiểm tra công bằng lương | HRIS + Power BI; Python/Excel nâng cao | Giám sát cá nhân chi tiết |
| >300 người | Mô hình dự báo, ONA, thử nghiệm A/B thường xuyên; chuyên viên dữ liệu | Hệ thống BI, Python/R | Giao hoàn toàn cho thuật toán |

### 4.2. 8 chỉ số tối thiểu cho Giám đốc SME

| # | Chỉ số | Tần suất | Ngưỡng cảnh báo (giả định tham khảo, tùy ngành) |
|---|---|---|---|
| 1 | Headcount & FTE theo phòng | Tháng | Lệch kế hoạch >5% |
| 2 | Turnover tự nguyện (12 tháng cuốn chiếu) | Tháng | Tăng 2 quý liên tiếp |
| 3 | Turnover 90 ngày đầu | Tháng | >20% |
| 4 | Nghỉ nhóm hiệu suất cao | Quý | Bất kỳ ai |
| 5 | Time-to-Fill vị trí then chốt | Tháng | > mục tiêu 45 ngày |
| 6 | Revenue per Employee & HR Cost Factor | Quý | HCF tăng nhanh hơn doanh thu |
| 7 | eNPS | 2 lần/năm | < 0 |
| 8 | Chi phí nghỉ việc ước tính | Quý | >2% doanh thu |

### 4.3. Những sai lầm thường gặp (Common mistakes)

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Định nghĩa chỉ số không thống nhất | Tranh cãi số liệu giữa các phòng | Từ điển chỉ số 1 trang |
| Chỉ báo cáo tỷ lệ gộp | Che giấu nhóm có vấn đề | Luôn phân tách theo nhóm |
| Nhầm tương quan thành nhân quả | Đầu tư sai chương trình | Pilot có nhóm đối chiếu |
| Chạy mô hình khi dữ liệu ít/bẩn | Kết quả vô nghĩa | Làm sạch trước, mô tả trước |
| Dùng điểm nguy cơ để "xử lý" nhân viên | Mất niềm tin, rủi ro pháp lý | Dùng để hỗ trợ, có người quyết định |
| Thu thập quá nhiều dữ liệu cá nhân | Rủi ro vi phạm bảo vệ dữ liệu | Tối thiểu hóa, đồng ý rõ ràng |
| Dashboard quá nhiều số | Không ai đọc | 6-8 chỉ số + hành động |
| Bỏ qua chi phí cơ hội/chi phí nghỉ việc | Xem nghỉ việc là "bình thường" | Quy ra tiền |
| Báo cáo số nhỏ (nhóm <5 người) | Lộ danh tính | Gộp nhóm |

### 4.4. Nguyên tắc ứng dụng theo bối cảnh pháp lý Việt Nam

- **Bộ luật Lao động 2019**: bảo đảm không phân biệt đối xử trong tuyển dụng, tiền lương, điều kiện lao động; quy định về chấm dứt hợp đồng lao động. Khi dùng dữ liệu để quyết định nghỉ việc/kỷ luật, cần bảo đảm đúng căn cứ pháp lý (cần đối chiếu văn bản hiện hành, tham vấn luật sư).
- **Luật Bảo hiểm xã hội 2024**: ảnh hưởng đến tính chi phí nhân sự và dữ liệu nghỉ ốm/thai sản; cần cập nhật tỷ lệ đóng và điều kiện theo văn bản hiện hành (hiệu lực và chi tiết cần đối chiếu).
- **Luật BVDLCN 91/2025/QH15 và NĐ 356/2025/NĐ-CP** (hiệu lực từ 01/07/2023, cần đối chiếu văn bản hiện hành): yêu cầu về đồng ý của chủ thể dữ liệu, thông báo mục đích xử lý, xử lý dữ liệu nhạy cảm, đánh giá tác động. Với HR analytics: (1) có thông báo/đồng ý khi thu thập; (2) mục đích rõ (không dùng dữ liệu y tế để loại nhân viên); (3) ẩn danh/gộp nhóm khi báo cáo; (4) phân quyền truy cập; (5) lưu trữ có thời hạn; (6) có quy trình đáp ứng yêu cầu của nhân viên (xem, sửa, xóa).

---

## V. Tools & Templates

### 5.1. Phần mềm HR/HRIS tham khảo tại Việt Nam

> **Giá chỉ mang tính tham khảo, có thể thay đổi theo thời điểm, số lượng người dùng và gói dịch vụ; cần liên hệ nhà cung cấp để có báo giá hiện hành.**

| Công cụ | Phù hợp | Chức năng liên quan analytics | Chi phí tham khảo |
|---|---|---|---|
| Google Sheets / Excel | <50 người | Bảng nhân sự, công thức, biểu đồ | Miễn phí / gói Microsoft 365 |
| Looker Studio | Mọi quy mô | Dashboard miễn phí từ Sheets | Miễn phí |
| Power BI (Desktop/Pro) | 50-500 người | Mô hình dữ liệu, dashboard tương tác | Desktop miễn phí; Pro tính theo user/tháng |
| Base HRM (Base.vn) | 30-500 | Hồ sơ, chấm công, tuyển dụng, đánh giá | Liên hệ báo giá |
| MISA AMIS Nhân sự | 20-1.000+ | Hồ sơ, chấm công, tiền lương, báo cáo | Liên hệ báo giá |
| 1Office / Fast HRM / các HRM nội địa khác | Tùy | Quản trị nhân sự tổng hợp | Liên hệ báo giá |
| Python (pandas, scikit-learn, lifelines) | Có người biết lập trình | Làm sạch, hồi quy, survival | Miễn phí (nhân sự kỹ thuật) |
| Công cụ khảo sát (Google Forms, Typeform) | Mọi quy mô | eNPS, khảo sát gắn kết | Miễn phí/gói trả phí |

### 5.2. Template Excel/Google Sheets: Bảng nhân sự chuẩn và công thức

**Sheet `Employee`** (cột): `emp_id | họ tên (chỉ HR thấy) | phòng | chức danh | quản lý | ngày vào | ngày ra | loại nghỉ (TN/KTN/Còn làm) | lý do nghỉ | lương | điểm hiệu suất`

| Chỉ số | Công thức Excel mẫu |
|---|---|
| Headcount cuối kỳ | `=COUNTIFS(Employee!G:G,"",Employee!F:F,"<="&B1)` (B1 = ngày cuối kỳ, ngày ra để trống) |
| Số người nghỉ trong kỳ | `=COUNTIFS(Employee!G:G,">="&B2,Employee!G:G,"<="&B1)` (B2 = ngày đầu kỳ) |
| Turnover | `=NghiTrongKy/AVERAGE(HeadcountDau,HeadcountCuoi)` |
| Thâm niên (tháng) | `=DATEDIF(F2,IF(G2="",TODAY(),G2),"m")` |
| Nghỉ trong 90 ngày đầu | `=COUNTIFS(Employee!G:G,"<>",Employee!I:I,"<=90")` với cột I = ngày ra - ngày vào |
| Chi phí nghỉ việc | `=NghiTrongKy*ChiPhiTrenNguoi` |
| Odds Ratio bảng 2x2 | `=(A/B)/(C/D)` |
| Bradford Factor | `=SoDot^2*TongNgay` |

### 5.3. Template Python (pandas): turnover theo nhóm và Markov 12 tháng

```python
import pandas as pd, numpy as np

# 1) Turnover theo nhóm
df = pd.read_csv("employee.csv", parse_dates=["start_date", "end_date"])
start, end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")
left = df[(df.end_date >= start) & (df.end_date <= end)]
hc_begin = df[(df.start_date < start) & (df.end_date.isna() | (df.end_date >= start))]
hc_end = df[(df.start_date <= end) & (df.end_date.isna() | (df.end_date > end))]
rate = left.groupby("dept").size() / ((hc_begin.groupby("dept").size() + hc_end.groupby("dept").size()) / 2)
print((rate * 100).round(1))

# 2) Markov: A(<12m), B(12-36m), C(>36m); cột cuối là "Nghỉ"
P = np.array([[0.88, 0.08, 0.00, 0.04],
              [0.00, 0.955, 0.025, 0.02],
              [0.00, 0.00, 0.99, 0.01]])
s, hire = np.array([30., 70., 50.]), 3.2
total_left = 0
for m in range(12):
    total_left += (s * P[:, 3]).sum()
    s = s @ P[:, :3] + np.array([hire, 0, 0])
print(s.round(1), s.sum().round(1), round(total_left, 1))  # ~152.1 người, ~36,3 người nghỉ

# 3) Logistic regression nghỉ việc (mẫu)
from sklearn.linear_model import LogisticRegression
X = df[["low_satisfaction", "no_promo_2y", "commute_gt20"]]
y = df["left_in_12m"]
m = LogisticRegression().fit(X, y)
print(np.exp(m.coef_))  # odds ratio
```

### 5.4. Template Dashboard (Looker Studio / Power BI)

| Trang | Biểu đồ | Câu hỏi trả lời |
|---|---|---|
| 1. Tổng quan | Thẻ KPI: Headcount, Turnover, Early-90d, eNPS, HCF | Sức khỏe nhân sự tổng thể? |
| 2. Nghỉ việc | Cột turnover theo phòng; đường xu hướng 12 tháng; lý do nghỉ (cột ngang) | Ai nghỉ, vì sao? |
| 3. Tuyển dụng | Phễu tuyển (ứng viên -> phỏng vấn -> offer -> nhận việc); Time-to-Fill; Cost-per-Hire | Quy trình tuyển hiệu quả? |
| 4. Chi phí | Chi phí nghỉ việc lũy kế; Revenue per Employee; HCF | Nhân sự tốn bao nhiêu/tạo bao nhiêu? |
| 5. Công bằng & Gắn kết | Pay gap theo nhóm; eNPS theo phòng (chỉ nhóm ≥5 người) | Có chênh lệch bất công? |

### 5.5. Mẫu báo cáo 1 trang cho CEO

```
TIÊU ĐỀ: Nghỉ việc ở Sales đang tốn ~909 triệu/năm - đề xuất pilot giữ chân 240 triệu
1. Bối cảnh:   Turnover công ty 23,8% (kỳ trước: __%), Early-90d 31,6%.
2. Phát hiện:  Sales = 36,7% nhân sự nhưng 50% số người nghỉ.
3. Hệ quả:     Chi phí nghỉ việc ước tính 1.818 tr/năm (3,0% doanh thu).
4. Đề xuất:    Pilot 6 tháng tại 4 cửa hàng (chi 240 tr/năm quy mô đầy đủ).
5. Kỳ vọng:    Giữ ≥5 người để hòa vốn; mục tiêu 9 người (ROI 89%).
6. Rủi ro:     Có thể do thị trường -> dùng nhóm đối chiếu.
7. Cần quyết:  Phê duyệt ngân sách pilot và thời hạn đánh giá.
```

---

## VI. Bài tập thực hành

### Bài 1 - Tính turnover (cơ bản)

Một quán cà phê đầu năm 40 người, cuối năm 44 người. Trong năm 18 người nghỉ (13 tự nguyện), tuyển 22 người, trong đó 7 người nghỉ trong 90 ngày đầu. Tính: (a) headcount bình quân; (b) turnover tổng, tự nguyện, không tự nguyện; (c) turnover sớm; (d) nhận xét.

*Gợi ý đáp án*: (a) 42; (b) 18/42 = 42,9%; 13/42 = 31,0%; 5/42 = 11,9%; (c) 7/22 = 31,8%; (d) mức cao, cần xem tuyển chọn/onboarding.

### Bài 2 - Chi phí nghỉ việc

Nhân viên lương 12 triệu/tháng; chi phí tuyển 4 tr, phỏng vấn 2 tr, onboarding 5 tr; 2 tháng làm quen năng suất thấp hơn 40%; vị trí trống 1 tháng thiệt hại 50% lương; hành chính 1 tr. Tính chi phí/người và tổng cho 18 người nghỉ.

*Gợi ý*: ramp = 12x2x0,4 = 9,6; vacancy = 12x1x0,5 = 6; tổng = 4+2+5+9,6+6+1 = 27,6 tr (2,3 tháng lương); 18 người = 496,8 tr.

### Bài 3 - Bradford Factor

Nhân viên X nghỉ 12 ngày trong 4 đợt; nhân viên Y nghỉ 12 ngày trong 1 đợt. Tính B và bàn luận cách dùng.

*Gợi ý*: X = 4²x12 = 192; Y = 1²x12 = 12. Dùng làm tín hiệu trò chuyện, không kỷ luật tự động.

### Bài 4 - Hồi quy logistic

Cho $z = -2{,}0 + 1{,}0 x_1 + 0{,}8 x_2$ ($x_1$: quản lý trực tiếp bị đánh giá thấp; $x_2$: không tăng lương 2 năm). Tính xác suất nghỉ cho: (a) cả hai bằng 0; (b) $x_1 = 1$, $x_2 = 0$; (c) cả hai bằng 1. Tính Odds Ratio.

*Gợi ý*: (a) 1/(1+e^2) = 11,9%; (b) z = -1, P = 26,9%; (c) z = -0,2, P = 45,0%; OR = e^1 = 2,72 và e^0,8 = 2,23.

### Bài 5 - Markov

Hai trạng thái: Nhân viên mới (N) và Nhân viên cũ (C). Xác suất tháng: N: ở lại 0,90, thành C 0,06, nghỉ 0,04; C: ở lại 0,99, nghỉ 0,01. Đầu kỳ N = 20, C = 80, tuyển 2 người/tháng vào N. Tính N, C và số nghỉ sau 1 tháng và sau 2 tháng.

*Gợi ý*: T1: N = 20x0,9+2 = 20,0; C = 20x0,06+80x0,99 = 80,4; nghỉ = 0,8+0,8 = 1,6. T2: N = 20x0,9+2 = 20,0; C = 1,2+79,596 = 80,796; nghỉ = 0,8+0,804 = 1,604.

### Bài 6 - ROI chương trình giữ chân

Chi phí chương trình 150 triệu; chi phí nghỉ việc 40 triệu/người. Hỏi cần giữ được ít nhất bao nhiêu người để hòa vốn? Nếu giữ 6 người thì ROI bao nhiêu?

*Gợi ý*: 150/40 = 3,75 => ≥4 người. 6 người: lợi ích 240; ROI = (240-150)/150 = 60%.

### Bài 7 - Pay gap

Nhóm nam: 18, 20, 22 triệu; nhóm nữ: 17, 19, 21 triệu (cùng chức danh). Tính pay gap thô và bàn luận bước tiếp theo.

*Gợi ý*: TB nam 20, nữ 19; gap = 1/20 = 5,0%; cần kiểm soát thâm niên/hiệu suất bằng hồi quy.

### Bài 8 - Tình huống đạo đức

Công ty muốn dùng dữ liệu chấm công và tin nhắn nội bộ để dự đoán ai sắp nghỉ và tự động loại họ khỏi dự án quan trọng. Phân tích rủi ro đạo đức/pháp lý và đề xuất cách làm khác.

*Gợi ý*: rủi ro về đồng ý, mục đích, minh bạch (Luật BVDLCN 91/2025/QH15 và NĐ 356/2025/NĐ-CP); tự thực hiện hóa lời tiên tri; thiên kiến; đề xuất khảo sát ẩn danh, báo cáo theo nhóm, có người quyết định.

### Bài 9 - Mini case tổng hợp

Công ty 80 người có turnover 30%, doanh thu 24.000 triệu, chi phí nghỉ việc/người 30 triệu. (a) Chi phí nghỉ việc hàng năm? (b) Tỷ lệ so với doanh thu? (c) Nếu giảm turnover còn 22%, tiết kiệm bao nhiêu?

*Gợi ý*: nghỉ = 80x30% = 24 người; (a) 720 tr; (b) 3,0%; (c) nghỉ 17,6 người, tiết kiệm (24-17,6)x30 = 192 tr.

---

## PHỤ LỤC: CHECKLIST HR ANALYTICS TỔNG HỢP

### A. Checklist dữ liệu & quản trị

- □ Có một bảng nhân sự gốc (single source of truth) với mã nhân viên duy nhất
- □ Từ điển chỉ số 1 trang đã được HR, Kế toán, Giám đốc đồng ý
- □ Kiểm tra 6 tiêu chí chất lượng dữ liệu (đầy đủ, chính xác, nhất quán, kịp thời, duy nhất, hợp lệ)
- □ Dữ liệu cập nhật theo tháng; có người chịu trách nhiệm
- □ Phân quyền truy cập; báo cáo cá nhân chỉ HR xem

### B. Checklist phân tích

- □ Bắt đầu từ câu hỏi kinh doanh, không từ công cụ
- □ Luôn tách turnover tự nguyện/không tự nguyện và theo nhóm
- □ Đo turnover 90 ngày đầu và nghỉ nhóm hiệu suất cao
- □ Quy chi phí nghỉ việc ra tiền
- □ Phân biệt tương quan với nhân quả; thử nghiệm có nhóm đối chiếu khi có thể
- □ Mô hình dự báo được kiểm tra trên dữ liệu chưa dùng huấn luyện; xem Precision/Recall, không chỉ Accuracy
- □ Dự báo cung-cầu nhân lực (Markov/kế hoạch doanh thu) trước khi quyết định tuyển

### C. Checklist đạo đức & pháp lý

- □ Thông báo mục đích thu thập dữ liệu cho nhân viên; có sự đồng ý khi cần (Luật BVDLCN 91/2025/QH15 và NĐ 356/2025/NĐ-CP - đối chiếu văn bản hiện hành)
- □ Chỉ thu thập dữ liệu thật sự cần
- □ Báo cáo theo nhóm tối thiểu 5 người
- □ Kiểm tra thiên kiến kết quả theo giới, tuổi, vùng
- □ Quyết định bất lợi luôn có người xem xét; không tự động hóa hoàn toàn
- □ Tham vấn pháp chế/luật sư khi dùng dữ liệu nhạy cảm

### D. Checklist dashboard & truyền thông

- □ 6-8 chỉ số, mỗi chỉ số có kỳ trước/mục tiêu/màu cảnh báo
- □ Tiêu đề biểu đồ nêu kết luận
- □ Báo cáo 1 trang theo cấu trúc Bối cảnh -> Phát hiện -> Hệ quả -> Đề xuất -> Quyết định

### E. Bảng công thức tổng hợp

| Chỉ số | Công thức | Ghi chú |
|---|---|---|
| FTE | $\dfrac{\text{Tổng giờ làm}}{\text{Giờ chuẩn 1 người}}$ | Quy đổi part-time |
| Headcount bình quân | $\overline{H} = \dfrac{H_{đầu} + H_{cuối}}{2}$ | Mẫu số turnover |
| Turnover | $\dfrac{L}{\overline{H}} \times 100\%$ | Tách tự nguyện/không tự nguyện |
| Turnover sớm 90 ngày | $\dfrac{\text{Nghỉ trong 90 ngày}}{\text{Số người vào}}$ | Chất lượng tuyển/onboarding |
| Retention | $1 - \dfrac{L_{nhóm\_gốc}}{H_{đầu}}$ | Nhóm gốc đầu kỳ |
| Bradford Factor | $B = S^2 \times D$ | Tín hiệu, không kỷ luật |
| Cost-per-Hire | $\dfrac{\text{Tổng chi phí tuyển}}{\text{Số người tuyển}}$ | Đọc kèm Quality of Hire |
| Offer Acceptance | $\dfrac{\text{Offer chấp nhận}}{\text{Offer gửi}}$ | |
| Revenue per Employee | $\dfrac{\text{Doanh thu}}{\overline{H}}$ | |
| HR Cost Factor | $\dfrac{\text{Chi phí nhân sự}}{\text{Doanh thu}}$ | |
| Human Capital ROI | $\dfrac{Rev - (Exp - (Pay+Ben))}{Pay+Ben}$ | Fitz-enz |
| eNPS | $\%\text{Promoter} - \%\text{Detractor}$ | -100 đến +100 |
| Span of Control | $\dfrac{\text{Cấp dưới trực tiếp}}{\text{Số quản lý}}$ | Ghi định nghĩa |
| Chi phí nghỉ việc/người | $C_{tuyển}+C_{phỏng\_vấn}+C_{onboarding}+C_{ramp}+C_{vacancy}+C_{hành\_chính}$ | Quy ra tiền |
| Logistic | $P = \dfrac{1}{1+e^{-z}}$ | OR = $e^{\beta}$ |
| Markov | $\mathbf{s}_{t+1} = \mathbf{s}_t P + \mathbf{h}_{t+1}$ | Dự báo cung nhân lực |
| Pay gap thô | $\dfrac{\bar W_A - \bar W_B}{\bar W_A}$ | Cần hồi quy hiệu chỉnh |
| ROI giữ chân | $\dfrac{\text{Lợi ích} - \text{Chi phí}}{\text{Chi phí}}$ | Hòa vốn = Chi phí/Chi phí mỗi người nghỉ |

---

## TÀI LIỆU THAM KHẢO

- Fitz-enz, J. - *The ROI of Human Capital* (các ấn bản; năm xuất bản cần kiểm chứng).
- Bock, L. - *Work Rules!* (Google People Operations; Project Oxygen/Aristotle).
- Edmondson, A. - *The Fearless Organization* (an toàn tâm lý).
- Boudreau, J., Ramstad, P. - *Beyond HR* (phân tích nhân sự ở góc độ chiến lược).
- Reuters (2018) - bài đưa tin về công cụ tuyển dụng AI của Amazon (cần kiểm chứng nguồn).
- Reichheld, F. - nguồn gốc NPS (Harvard Business Review, 2003).
- Bộ luật Lao động 2019; Luật Bảo hiểm xã hội 2024; Luật BVDLCN 91/2025/QH15 và NĐ 356/2025/NĐ-CP (cần đối chiếu văn bản hiện hành).

*Tài liệu tham khảo: Fitz-enz (Human Capital ROI), Bock (Work Rules!), Edmondson (psychological safety), Reichheld (eNPS), Bộ luật Lao động 2019, Luật BHXH 2024, Luật BVDLCN 91/2025/QH15 và NĐ 356/2025/NĐ-CP; số liệu case gắn nhãn "giả định/ước tính minh họa".*
