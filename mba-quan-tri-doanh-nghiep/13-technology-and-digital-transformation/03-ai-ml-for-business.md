# 03. AI/ML cho Doanh nghiệp (AI/ML for Business) - Chọn đúng bài toán, đo bằng tiền, quản được rủi ro

> **Mục tiêu**: Giúp chủ SME và quản lý quyết định **nên dùng AI vào việc gì, dùng loại nào, tốn bao nhiêu, đo ra sao, rủi ro nào phải chặn trước**. Bài này không dạy thuật toán (xem [Machine Learning cơ bản](../10-data-analytics-and-business-intelligence/07-machine-learning-basics.md)); trọng tâm là quyết định quản trị.

> ⚠️ Giá dịch vụ, tính năng và pháp luật về AI thay đổi rất nhanh. Số liệu trong bài được tra tại **tháng 12/2026**, mang tính **tham khảo, có thể thay đổi**. Phần pháp lý chỉ để định hướng, **cần đối chiếu văn bản hiện hành** và không thay thế tư vấn pháp lý.

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST AI CHO DOANH NGHIỆP TỔNG HỢP](#phụ-lục-checklist-ai-cho-doanh-nghiệp-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà AI giải quyết

Doanh nghiệp ra hàng nghìn quyết định nhỏ, lặp lại: khách nào sắp bỏ, đơn nào dễ hoàn, tin nhắn này trả lời thế nào, tháng sau nhập bao nhiêu. Người làm tốt từng quyết định nhưng **đắt, chậm và không đồng đều** khi khối lượng lớn. AI là cách làm cho **dự đoán** và **soạn nội dung** rẻ đi.

Agrawal, Gans và Goldfarb (*Prediction Machines*, 2018) diễn đạt ý này: AI là công nghệ làm giảm giá của dự đoán. Khi một đầu vào rẻ đi, những thứ **bổ sung** cho nó (phán đoán về giá trị, dữ liệu riêng, quy trình hành động) trở nên quý hơn. Hệ quả cho chủ doanh nghiệp:

- Câu hỏi không phải "dùng AI thế nào?" mà là **"dự đoán nào, nếu rẻ và đúng hơn, làm thay đổi một hành động có tiền?"**
- Dự đoán không kèm hành động thì không tạo ra đồng nào.
- Người vẫn phải quyết định **cái gì là đúng/sai đáng giá bao nhiêu**: máy không biết mất một khách quen tệ hơn mất một khách lạ bao nhiêu.

### 1.2. Bốn loại "AI" hay bị trộn lẫn

| Loại | Làm gì | Ví dụ SME | Đầu ra sai trông như thế nào |
|---|---|---|---|
| Luật cứng (rule-based) | Làm đúng điều người viết ra | "Đơn COD > 2 triệu thì gọi xác nhận" | Bỏ sót trường hợp chưa viết luật |
| ML dự đoán (predictive ML) | Học từ dữ liệu có nhãn để dự đoán | Xác suất hoàn đơn, dự báo nhu cầu | Sai xác suất; suy giảm khi dữ liệu đổi |
| GenAI / LLM | Sinh văn bản, ảnh, mã | Soạn trả lời khách, tóm tắt hợp đồng | **Bịa nghe rất thật** (hallucination) |
| AI agent | LLM tự chọn bước và gọi công cụ | Tra đơn rồi tạo phiếu đổi trả | Làm sai **hành động**, không chỉ sai chữ |

```
 Bài toán có quy tắc rõ, ổn định? ──Có──> Luật / công thức / workflow (rẻ, giải thích được)
        │ Không
        v
 Đầu ra là con số/nhãn và có lịch sử gắn nhãn? ──Có──> ML dự đoán
        │ Không
        v
 Đầu vào/ra là ngôn ngữ, tài liệu, ảnh? ──Có──> GenAI (người duyệt nếu rủi ro)
        │
        v
 Cần nhiều bước + gọi hệ thống khác? ──Có──> Agent, giới hạn quyền (xem 08-automation-and-rpa.md)
```

Nguyên tắc: **dùng công cụ đơn giản nhất đạt yêu cầu**. Mỗi bậc tăng độ linh hoạt đồng thời tăng chi phí kiểm soát.

### 1.3. Nguồn gốc ngắn gọn

| Mốc | Sự kiện | Ý nghĩa quản trị |
|---|---|---|
| 1950 | Alan Turing đặt câu hỏi máy có thể suy nghĩ không | Khởi đầu tranh luận |
| 1956 | Hội thảo Dartmouth (McCarthy và cộng sự) đặt tên "Artificial Intelligence" | AI thành một ngành; sau đó có các "mùa đông AI" khi kỳ vọng vượt khả năng |
| 1990s-2000s | ML thống kê, dữ liệu web | Chấm điểm tín dụng, lọc spam, gợi ý sản phẩm |
| 2012 | Mạng sâu thắng lớn ở nhận dạng ảnh (AlexNet) | Deep learning bùng nổ |
| 2017 | Vaswani và cộng sự công bố kiến trúc Transformer | Nền tảng của LLM |
| 2022 | ChatGPT ra công chúng | Ai cũng dùng được AI bằng ngôn ngữ thường, kéo theo "shadow AI" |

Bài học lịch sử: **công nghệ đi trước, quản trị đi sau**. Các mùa đông AI nhắc ta đừng lấy bản demo làm kế hoạch kinh doanh.

### 1.4. Bằng chứng thực nghiệm: AI giúp ai, việc gì, và khi nào làm tệ đi

| Nghiên cứu | Thiết kế | Kết quả chính | Giới hạn |
|---|---|---|---|
| Brynjolfsson, Li, Raymond (*Quarterly Journal of Economics*, 2025) | 5.172 nhân viên hỗ trợ khách hàng được triển khai trợ lý AI | Số vấn đề giải quyết mỗi giờ tăng trung bình 15%; bản NBER trước đó ghi người mới tăng khoảng 34%, người giỏi hầu như không | Một doanh nghiệp, một loại việc |
| Dell'Acqua và cộng sự (thí nghiệm với 758 tư vấn viên BCG; bản làm việc 2023, đăng *Organization Science* 2026) | Phân ngẫu nhiên dùng/không dùng GPT-4 | Việc **trong** năng lực AI: hoàn thành nhiều hơn 12,2%, nhanh hơn 25,1%, chất lượng cao hơn trên 40% (số bản làm việc). Việc **ngoài** năng lực: xác suất đúng **thấp hơn 19 điểm phần trăm** | Khó biết trước việc nào nằm ngoài "biên lởm chởm" (jagged frontier) |
| METR (07/2025) | RCT, 16 lập trình viên giàu kinh nghiệm, 246 tác vụ trên mã nguồn họ quen | Dùng AI **chậm hơn 19%**, trong khi họ tự cảm thấy nhanh hơn khoảng 20% | Mẫu nhỏ, công cụ đầu 2025 |
| METR (02/2026) | Thử nghiệm tiếp với công cụ mới | Ước tính thiên về nhanh hơn nhưng khoảng tin cậy còn chứa 0; tác giả nêu thiên lệch chọn mẫu | Chưa kết luận chắc |
| MIT NANDA, *The GenAI Divide* (2025) | Phỏng vấn, khảo sát, rà dự án công khai | Được trích rộng là khoảng 95% thử nghiệm GenAI không tạo tác động lãi lỗ đo được | Bị phê bình về cách định nghĩa "thất bại" và phương pháp; **đừng dùng như hằng số** |

Ba kết luận thực dụng:

1. Hiệu quả **phụ thuộc loại việc và người dùng**, không có "AI tăng năng suất X%" chung.
2. **Cảm giác nhanh hơn không phải bằng chứng** (METR). Phải đo bằng đối chứng.
3. Thất bại thường ở khâu ghép vào quy trình và đo lường, không chỉ ở mô hình.

### 1.5. Bảng thuật ngữ

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Use case | Một việc cụ thể, có người dùng, hành động và thước đo |
| Token | Mảnh chữ mô hình đọc/viết; đơn vị tính tiền API |
| Prompt | Chỉ dẫn và dữ liệu đưa vào mô hình |
| RAG (Retrieval-Augmented Generation) | Tìm tài liệu liên quan rồi đưa cho mô hình trả lời dựa trên đó |
| Fine-tuning | Huấn luyện thêm mô hình trên ví dụ riêng |
| Hallucination | Câu trả lời sai nhưng trôi chảy, tự tin |
| Human-in-the-loop | Người duyệt trước khi hành động được thực thi |
| Drift | Dữ liệu/thế giới đổi làm mô hình kém dần |
| Golden set | Bộ câu hỏi/đáp án chuẩn để kiểm tra lại sau mỗi thay đổi |
| Shadow AI | Nhân viên tự dùng công cụ AI ngoài kiểm soát của công ty |

---

## II. Chi tiết từng thành phần

### 2.1. Chọn use case: giá trị × khả thi × rủi ro

**Tại sao cần khung chọn?** Nếu không, dự án được chọn theo demo ấn tượng nhất, thường là việc hiếm, khó và rủi ro cao.

Phiếu một trang cho mỗi ý tưởng (thiếu một ô thì chưa làm):

```
Người dùng:        ai sẽ dùng đầu ra?
Quyết định/hành động: đầu ra làm thay đổi việc gì?
Giá trị mỗi lần đúng / chi phí mỗi lần sai: (tiền)
Khối lượng/tháng:
Dữ liệu cần - đang có ở đâu - ai là chủ:
Cách làm không AI (baseline):
Thước đo và ngưỡng dừng:
Rủi ro pháp lý / dữ liệu cá nhân:
```

Chấm 1-5, trọng số ví dụ: **Giá trị 40%, Khả thi 30%, An toàn (rủi ro càng thấp điểm càng cao) 30%**.

| Ứng viên (giả định minh họa) | Giá trị | Khả thi | An toàn | Điểm |
|---|---|---|---|---|
| Trợ lý CSKH soạn nháp, người duyệt | 4 | 5 | 4 | **4,3** |
| Dự báo đơn COD dễ hoàn | 4 | 4 | 4 | **4,0** |
| Dự báo nhu cầu tồn kho (chưa có dữ liệu sạch) | 5 | 2 | 4 | **3,8** |
| Viết mô tả sản phẩm | 2 | 5 | 5 | **3,8** |
| Chatbot tự tư vấn da liễu, không người duyệt | 3 | 4 | 1 | **2,7** |

Điểm số chỉ để thảo luận. **Quy tắc chặn** (veto) đứng trên điểm: việc nào sai gây hại sức khỏe, pháp lý hoặc tiền lớn mà không có người duyệt thì không làm, dù điểm cao.

### 2.2. GenAI/LLM: hiểu đủ để quản

#### 2.2.1. Vì sao LLM bịa?

LLM học dự đoán mảnh chữ tiếp theo có khả năng cao dựa trên ngữ cảnh. Nó tối ưu cho **câu nghe hợp lý**, không phải câu đã được kiểm chứng. Vì vậy sai lầm thường **trôi chảy** và khó phát hiện. Giảm được, không loại bỏ hết:

| Biện pháp | Giảm được gì | Không giải quyết được |
|---|---|---|
| Đưa tài liệu chính thức vào ngữ cảnh (RAG) | Bịa chính sách, giá | Tài liệu sai/lỗi thời; tìm nhầm đoạn |
| Yêu cầu nói "không biết" và chuyển người | Đoán mò | Vẫn có lúc đoán |
| Kiểm tra đầu ra bằng luật (giá, mã đơn phải khớp hệ thống) | Số liệu sai | Sai ngữ nghĩa |
| Người duyệt | Phần lớn lỗi nghiêm trọng | Người duyệt lười dần (automation bias) |

#### 2.2.2. Prompt, RAG, fine-tuning: thử theo thứ tự

```
Bậc 1: Prompt rõ + vài ví dụ          (ngày)   -> đủ cho nhiều việc soạn thảo
Bậc 2: RAG trên tài liệu công ty       (tuần)   -> khi cần kiến thức riêng, hay đổi
Bậc 3: Fine-tuning                     (tuần-tháng) -> khi cần giọng điệu/định dạng ổn định ở khối lượng lớn
Bậc 4: Tự huấn luyện mô hình           -> gần như không bao giờ đối với SME
```

Lý do: kiến thức hay đổi (giá, khuyến mãi) nên để **ngoài** mô hình, sửa một file là xong. Fine-tuning dạy "cách làm" tốt hơn dạy "sự kiện", và mỗi lần đổi mô hình gốc phải đánh giá lại.

#### 2.2.3. Bảo mật riêng của ứng dụng LLM (phòng thủ)

OWASP công bố danh sách *Top 10 for LLM Applications 2025*. Những mục SME hay gặp:

| Rủi ro | Nghĩa | Phòng thủ tối thiểu |
|---|---|---|
| Prompt injection | Nội dung từ khách/email/web mang lệnh làm mô hình đi lệch | Coi mọi nội dung ngoài là **dữ liệu**; mô hình không được tự quyền hành động nhạy cảm |
| Lộ thông tin nhạy cảm | Trả về dữ liệu người khác, khóa API | Chỉ cấp dữ liệu của đúng khách đang phục vụ; không để bí mật trong prompt |
| Excessive agency | Agent có quyền quá rộng | Quyền tối thiểu, hạn mức tiền, người duyệt |
| Improper output handling | Đầu ra mô hình được hệ thống khác chạy thẳng | Kiểm tra, lọc đầu ra như dữ liệu người dùng nhập |
| Unbounded consumption | Bị gọi dồn dập làm tăng hóa đơn | Giới hạn tần suất, ngân sách, cảnh báo |

Chi tiết phòng thủ và ứng cứu sự cố: [05-cybersecurity.md](./05-cybersecurity.md).

### 2.3. Mua, cấu hình hay tự xây?

| Phương án | Khi nào | Ưu | Nhược |
|---|---|---|---|
| Tính năng AI có sẵn trong phần mềm đang dùng | Việc phổ biến (CSKH, kế toán, quảng cáo) | Nhanh, ít tích hợp | Ít tùy biến, phụ thuộc nhà cung cấp |
| SaaS chuyên dụng | Có quy trình rõ, khối lượng vừa | Có sẵn đo lường | Phí theo người/hội thoại cộng dồn |
| Gọi API mô hình + tích hợp | Có người kỹ thuật, cần quy trình riêng | Linh hoạt, chi phí biên thấp | Phải tự làm bảo mật, giám sát, đánh giá |
| Tự huấn luyện/tự host | Dữ liệu cực nhạy hoặc khối lượng rất lớn | Kiểm soát | Cần đội ML và hạ tầng ([02-cloud-computing.md](./02-cloud-computing.md)) |

Câu hỏi bắt buộc với nhà cung cấp: dữ liệu của tôi có dùng để huấn luyện không; lưu ở đâu, bao lâu; xóa thế nào; SLA; có xuất log và dữ liệu ra được không; đổi giá/đổi mô hình báo trước bao lâu.

### 2.4. Chi phí: token chỉ là phần nổi

$$\text{Chi phí API} = \frac{T_{in}}{10^6}p_{in} + \frac{T_{out}}{10^6}p_{out}$$

với $T_{in}, T_{out}$ là số token vào/ra, $p_{in}, p_{out}$ là đơn giá mỗi 1 triệu token. Vì một hội thoại nhiều lượt phải **gửi lại lịch sử** mỗi lượt, token vào thường lớn hơn token ra rất nhiều.

**Giả định minh họa:** 5.000 hội thoại/tháng × 3 lượt, mỗi lượt 3.000 token vào và 300 token ra → 45 triệu token vào, 4,5 triệu token ra. Tỷ giá giả định 26.000 VND/USD.

| Mô hình (giá chuẩn mỗi 1M token vào/ra, tra 12/2026) | Đơn giá USD | Chi phí/tháng USD | ≈ VND |
|---|---|---|---|
| Claude Haiku 5.5 (prompt ≤100k) | 0,10 / 0,50 | 6,75 | 175.500 |
| Claude Sonnet 5.6 | 2 / 10 | 135 | 3.510.000 |
| Claude Opus 5.6 | 4 / 20 | 270 | 7.020.000 |
| OpenAI gpt-6-luna | 0,10 / 0,50 | 6,75 | 175.500 |
| OpenAI gpt-6.2-sol | 2 / 10 | 135 | 3.510.000 |
| OpenAI gpt-6.3-astra | 8 / 40 | 540 | 14.040.000 |
| Gemini 3.5 Flash-Lite | 0,30 / 2,50 | 24,75 | 643.500 |
| Gemini 3.8 Flash (đến 31/12/2026) | 0,75 / 3,75 | 50,63 | 1.316.250 |
| Gemini 3.8 Flash (từ 01/01/2027) | 1,50 / 7,50 | 101,25 | 2.632.500 |

Nguồn: trang giá chính thức của Anthropic, OpenAI, Google (tra 12/2026); **tham khảo, có thể thay đổi** (dòng Gemini Flash đã công bố giá gấp đôi từ 01/01/2027). Chưa tính giảm giá cache/batch, phí công cụ (tìm kiếm), thuế. Các mô hình khác nhau sinh số token khác nhau cho cùng văn bản, tiếng Việt thường tốn token hơn tiếng Anh: **đo trên dữ liệu thật**.

Chênh lệch giữa dòng rẻ nhất và đắt nhất ở bảng là 80 lần. Vì vậy: định tuyến (routing) việc dễ sang mô hình nhỏ, việc khó sang mô hình lớn, và đo **chi phí trên mỗi việc hoàn thành đúng**, không chỉ giá token.

**TCO 12 tháng** phải cộng cả: phí phần mềm, tích hợp, làm sạch dữ liệu, giờ người duyệt, đánh giá lại khi đổi mô hình, giám sát, đào tạo, chi phí sửa lỗi. Case 3.5 cho thấy API chỉ là một phần.

### 2.5. Đánh giá mô hình bằng tiền

#### 2.5.1. Vì sao không dùng "độ chính xác"?

Nếu 12% đơn bị hoàn thì mô hình luôn đoán "không hoàn" đúng 88% mà vô dụng. Và hai loại sai có giá khác nhau. Cần **ma trận nhầm lẫn** nhân với **tiền**:

| | Thực tế: hoàn | Thực tế: nhận |
|---|---|---|
| Mô hình gắn cờ | TP: có cơ hội cứu đơn | FP: gọi thừa, có thể làm khách khó chịu |
| Không gắn cờ | FN: mất như cũ | TN: không tốn gì |

$$\text{Giá trị ròng} = TP \cdot s \cdot C_{hoàn} - (TP+FP)\cdot c_{gọi} - FP \cdot q \cdot m$$

- $s$: tỷ lệ đơn hoàn cứu được khi gọi (giả định 35%)
- $C_{hoàn}$: tổn thất mỗi đơn hoàn (45.000đ: vận chuyển hai chiều, đóng gói)
- $c_{gọi}$: chi phí một cuộc xác nhận (3.000đ)
- $q$: tỷ lệ khách tốt hủy đơn vì bị làm phiền (2%); $m$: biên lợi nhuận một đơn (90.000đ)

#### 2.5.2. Ví dụ: chọn ngưỡng cho mô hình dự báo đơn COD hoàn (giả định minh họa)

10.000 đơn/tháng, 1.200 đơn hoàn. Mô hình cho điểm rủi ro, ta chọn ngưỡng gắn cờ.

```python
def net_value(tp, fp, s=0.35, c_hoan=45_000, c_goi=3_000, q=0.02, m=90_000):
    return tp*s*c_hoan - (tp+fp)*c_goi - fp*q*m

for name, tp, fp in [("0.20", 900, 2200), ("0.35", 660, 880), ("0.50", 420, 300), ("goi tat ca", 1200, 8800)]:
    print(name, f"precision={tp/(tp+fp):.3f}", f"recall={tp/1200:.3f}",
          f"accuracy={(tp+8800-fp)/10000:.3f}", f"net={net_value(tp, fp):,.0f}")
```

| Chính sách | TP | FP | Precision | Recall | Accuracy | Giá trị ròng/tháng |
|---|---|---|---|---|---|---|
| Không làm gì | 0 | 0 | - | 0% | 88,0% | 0 |
| Ngưỡng 0,20 | 900 | 2.200 | 29,0% | 75% | 75,0% | +915.000 |
| **Ngưỡng 0,35** | 660 | 880 | 42,9% | 55% | 85,8% | **+4.191.000** |
| Ngưỡng 0,50 | 420 | 300 | 58,3% | 35% | 89,2% | +3.915.000 |
| Gọi tất cả | 1.200 | 8.800 | 12,0% | 100% | 12,0% | **-26.940.000** |

Diễn giải:

1. Ngưỡng có **accuracy cao nhất** (0,50) không phải ngưỡng **lãi nhất** (0,35).
2. Gắn cờ một đơn chỉ đáng khi precision vượt điểm hòa vốn $p^* = \frac{c_{gọi}+qm}{sC_{hoàn}+qm} \approx 27{,}4\%$.
3. 4,19 triệu/tháng ≈ 50,3 triệu/năm: **trần** cho chi phí xây và vận hành. Một mô hình tốn 100 triệu/năm thì không đáng.
4. So với **luật cứng** (gọi mọi đơn trên 500k). Nếu luật đạt gần bằng, chọn luật.
5. $s$ là giả định quyết định: phải đo bằng A/B (gọi ngẫu nhiên một nửa số đơn bị gắn cờ), xem [A/B Testing](../10-data-analytics-and-business-intelligence/08-ab-testing.md).

#### 2.5.3. Đánh giá GenAI: golden set và độ không chắc chắn

Lập 200 câu hỏi thật (ẩn danh), đáp án chuẩn do người giỏi nhất duyệt, gồm cả câu bẫy và câu "phải chuyển người". Mô hình đạt 184/200 = 92%. Nhưng khoảng tin cậy 95% (Wilson) là **87,4% đến 95,0%**: đừng kết luận bản 93% "tốt hơn" bản 92% trên 200 câu.

Với lỗi nghiêm trọng hiếm: muốn tin tỷ lệ lỗi dưới 1% (độ tin cậy 95%) thì cần khoảng **300 mẫu không lỗi nào** (quy tắc số ba: $3/n$). Kiểm 20 câu thấy ổn không chứng minh được gì.

### 2.6. Giá trị và rủi ro: ROI, NPV, rủi ro kỳ vọng

$$NPV = -I_0 + \sum_{t=1}^{n}\frac{CF_t}{(1+r)^t}, \qquad \text{Rủi ro kỳ vọng} = \sum_i P_i \times L_i$$

Phân biệt ba loại lợi ích, vì chỉ loại đầu chắc chắn vào lãi lỗ:

| Loại | Ví dụ | Vào lãi lỗ khi |
|---|---|---|
| Tiền mặt | Không phải tuyển thêm người, giảm làm thêm giờ, giảm đơn hoàn | Chi phí thật sự giảm hoặc doanh thu tăng |
| Năng lực | Tiết kiệm 200 giờ/tháng | Chỉ khi giờ đó được dùng cho việc tạo tiền |
| Chất lượng | Trả lời nhanh, nhất quán | Gián tiếp; cần đo chuyển đổi/giữ chân |

Sai lầm phổ biến nhất: nhân "giờ tiết kiệm × lương" rồi gọi là tiết kiệm, trong khi quỹ lương không đổi.

Khung rủi ro:

| Rủi ro | Ví dụ | Kiểm soát |
|---|---|---|
| Độ chính xác | Bot bịa chính sách hoàn tiền | RAG, golden set, người duyệt, câu từ chối |
| Thiên lệch (bias) | Sàng lọc CV bất lợi cho một nhóm | Kiểm tra kết quả theo nhóm; không tự động loại người |
| Dữ liệu cá nhân | Dán danh sách khách vào công cụ miễn phí | Chính sách, tài khoản doanh nghiệp, ẩn danh |
| Phụ thuộc nhà cung cấp | Mô hình bị ngừng, tăng giá | Lớp trung gian, golden set để đổi mô hình |
| Sở hữu trí tuệ | Ảnh/nội dung sinh ra giống tác phẩm có bản quyền | Rà soát trước khi dùng thương mại |
| Uy tín | Nội dung giả người thật | Không làm; gắn nhãn AI |

Amazon là ví dụ thiên lệch được Reuters đưa tin năm 2018: công cụ tuyển dụng thử nghiệm chấm điểm CV bị phát hiện hạ điểm hồ sơ có từ "women's" và đã bị bỏ; Amazon cho biết nhà tuyển dụng không dùng nó để đánh giá ứng viên. Bài học: **dữ liệu quá khứ mang theo thói quen quá khứ**.

### 2.7. Dữ liệu: điều kiện cần

| Câu hỏi | Dấu hiệu chưa sẵn sàng |
|---|---|
| Có đủ lịch sử gắn nhãn không? | Đơn hoàn ghi tay, không có lý do |
| Một khách có một mã duy nhất không? | Trùng tên, trùng số điện thoại |
| Lúc dự đoán có sẵn đặc trưng đó không? | Dùng thông tin chỉ biết sau khi hoàn (rò rỉ dữ liệu) |
| Ai sở hữu, ai sửa khi sai? | "Không ai cả" |
| Được phép dùng cho mục đích này không? | Khách chỉ đồng ý cho giao hàng |

### 2.8. Quản trị AI (AI governance)

**NIST AI Risk Management Framework (AI RMF 1.0, 2023)** là khung tự nguyện với 4 chức năng; NIST bổ sung hồ sơ cho GenAI (**NIST AI 600-1**, 07/2024). **ISO/IEC 42001:2023** là tiêu chuẩn hệ thống quản lý AI (có thể chứng nhận). SME không cần chứng nhận để áp dụng tinh thần:

```
 GOVERN (ai chịu trách nhiệm, chính sách)
    │
    ├── MAP     : liệt kê hệ thống AI, ai bị ảnh hưởng, bối cảnh
    ├── MEASURE : golden set, tỷ lệ lỗi, chi phí, sự cố
    └── MANAGE  : giảm rủi ro, người duyệt, tắt/khôi phục
    (lặp lại khi đổi mô hình, dữ liệu hoặc quy trình)
```

**Mức tự chủ** quyết định mức kiểm soát:

| Mức | AI làm | Ví dụ | Điều kiện nâng mức |
|---|---|---|---|
| 0 | Gợi ý, người tự làm | Tóm tắt | - |
| 1 | Soạn, người duyệt 100% | Trả lời khách | Golden set đạt ngưỡng |
| 2 | Tự làm việc rủi ro thấp, người lấy mẫu | FAQ giờ mở cửa | Vài tuần lỗi nghiêm trọng dưới ngưỡng |
| 3 | Tự hành động có hạn mức | Tạo phiếu đổi trả ≤ 200k | Có log, hoàn tác, nút tắt |

**Sổ kiểm kê AI** (một dòng mỗi hệ thống): tên, chủ sở hữu, mục đích, nhà cung cấp/mô hình và phiên bản, dữ liệu dùng, mức tự chủ, phân loại rủi ro, ngày đánh giá gần nhất, cách tắt.

**Chính sách nhân viên** (chống shadow AI): công cụ nào được dùng; dữ liệu nào **cấm** đưa vào (CCCD, sức khỏe, mật khẩu, hợp đồng chưa công bố); đầu ra phải kiểm tra; cách báo sự cố không bị phạt. Cấm hoàn toàn thường chỉ đẩy việc dùng vào bóng tối; cấp công cụ chính thức an toàn hơn. Về đào tạo và kháng cự thay đổi: [Change Management](../5-organizational-behavior/07-change-management.md).

### 2.9. Pháp lý AI (định hướng, cần đối chiếu văn bản hiện hành)

#### 2.9.1. Việt Nam

| Văn bản | Nội dung cần biết |
|---|---|
| **Luật Trí tuệ nhân tạo số 134/2025/QH15** (thông qua 10/12/2025, hiệu lực 01/03/2026) | Phân loại theo rủi ro cao/trung bình/thấp (Điều 9); minh bạch, cho người dùng biết đang tương tác với AI và gắn nhãn nội dung mô phỏng người thật/sự kiện thật (Điều 11); nghĩa vụ riêng cho hệ thống rủi ro cao (Điều 14); chuyển tiếp cho hệ thống đã hoạt động trước hiệu lực: 18 tháng với y tế, giáo dục, tài chính, 12 tháng với lĩnh vực khác (Điều 35) |
| **Nghị định 142/2026/NĐ-CP** (ban hành 30/04/2026) | Quy định chi tiết, gồm phân loại rủi ro; nhà cung cấp tự phân loại trước khi đưa vào dùng |
| **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15** và **Nghị định 356/2025/NĐ-CP** (hiệu lực 01/01/2026) | Đánh giá tác động xử lý dữ liệu; chuyển dữ liệu ra nước ngoài (gọi API đặt ở nước ngoài có thể thuộc trường hợp này) có thủ tục riêng |

Mốc chuyển tiếp 12 tháng rơi vào khoảng 03/2027: nếu đã chạy chatbot từ trước 01/03/2026, hãy rà phân loại ngay. Luật có ưu đãi cho một số doanh nghiệp nhỏ trong bảo vệ dữ liệu cá nhân, nhưng **chưa kiểm chứng điều khoản trong bài này**, đừng tự giả định mình được miễn. Chi tiết: [Data Privacy](../9-business-law-and-ethics/07-data-privacy.md).

#### 2.9.2. Liên minh châu Âu (nếu bán/phục vụ khách EU)

**EU AI Act** (Quy định (EU) 2024/1689) áp dụng theo lộ trình; các hành vi bị cấm và yêu cầu hiểu biết về AI (AI literacy) áp dụng từ 02/2025, nghĩa vụ minh bạch chủ yếu từ 08/2026. Gói sửa đổi **Digital Omnibus** (Quy định (EU) 2026/1744, hiệu lực 07/2026) **lùi** nghĩa vụ hệ thống rủi ro cao: nhóm Phụ lục III sang 02/12/2027, nhóm gắn trong sản phẩm (Phụ lục I) sang 02/08/2028. Lùi ngày không phải bỏ nghĩa vụ.

### 2.10. Vận hành: giám sát, drift, nút tắt

| Theo dõi | Ngưỡng ví dụ (đặt trước) | Hành động |
|---|---|---|
| Lỗi nghiêm trọng (lấy mẫu) | > 0,5%/tuần | Hạ mức tự chủ |
| Tỷ lệ chuyển người | Tăng > 30% so nền | Kiểm tra tài liệu RAG |
| Chi phí/việc hoàn thành | Tăng > 20% | Kiểm tra độ dài ngữ cảnh, định tuyến |
| Phân phối đầu vào | Đổi rõ (mùa sale, sản phẩm mới) | Đánh giá lại golden set |
| Khiếu nại | Bất kỳ sự cố dữ liệu | Tắt, ứng cứu sự cố |

Phải có **đường lui**: tắt AI là nhân viên vẫn làm được việc bằng quy trình cũ.

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Netflix - hệ gợi ý gắn thẳng vào hành vi người dùng

#### Bối cảnh

Netflix bán thuê bao. Kho phim lớn khiến người xem khó chọn; nếu không tìm được thứ muốn xem, họ dễ hủy. Vấn đề dự đoán: "người này muốn xem gì tiếp?" và hành động: xếp thứ tự màn hình.

#### Số liệu công bố

Bài báo của Gomez-Uribe và Hunt (đều làm tại Netflix), *ACM Transactions on Management Information Systems* (công bố 12/2015): hệ gợi ý ảnh hưởng đến khoảng **80% số giờ xem**, phần còn lại đến từ tìm kiếm; công ty ước tính cá nhân hóa và gợi ý giúp tiết kiệm **hơn 1 tỷ USD mỗi năm** nhờ giảm hủy. Đây là số **do chính công ty ước tính**, không được kiểm toán độc lập.

#### Phân tích từng bước

1. **Hành động gắn liền dự đoán**: đầu ra chính là giao diện, không cần người duyệt. Sai một gợi ý gần như không tốn gì → tự chủ cao là hợp lý.
2. **Phản hồi nhanh và dày**: mỗi phiên xem là một nhãn mới.
3. **Thước đo đúng tầng**: giữ chân, không chỉ độ chính xác dự đoán. Bài báo nói thẳng rằng thử nghiệm offline không dự báo kết quả A/B tốt như họ mong, nên quyết định cuối dựa trên A/B.
4. **Vì sao một điểm churn đáng tiền** (giả định minh họa, không phải số Netflix): ARPU 200.000đ/tháng, biên đóng góp 60%, giá trị khách đơn giản $LTV = \frac{ARPU \times m}{churn}$. Churn 5% → 2.400.000đ; churn 4,5% → 2.666.667đ, tức **+11,1%** giá trị mỗi khách.

#### Diễn giải

AI tạo giá trị lớn khi: khối lượng rất lớn, sai từng lần rẻ, phản hồi nhanh, và đầu ra đi thẳng vào sản phẩm. SME hiếm khi có đủ cả bốn, nhưng có thể mượn tư duy: chọn việc có nhiều lặp lại và sai thì rẻ.

#### Bài học & hành động

- Đo bằng chỉ số kinh doanh qua A/B, không bằng điểm mô hình.
- Đừng chép quy mô của họ; dùng gợi ý "mua kèm" có sẵn trong sàn/phần mềm trước khi tự xây.

### 3.2. Case study thất bại: Zillow Offers (2018-2021) - mua nhà dựa trên dự báo giá

#### Bối cảnh

Zillow, công ty nổi tiếng với công cụ ước giá nhà, mở mảng Zillow Offers: mua nhà trực tiếp, sửa rồi bán lại. Dự báo giá trở thành **quyết định bỏ tiền thật, tồn kho thật**.

#### Số liệu công bố (hồ sơ SEC, quý 3/2021)

- Ghi giảm giá trị tồn kho **304,4 triệu USD** do mua cao hơn giá bán ước tính mới.
- Dự kiến lỗ thêm **240-265 triệu USD** trong quý 4 (tổng hai khoản khoảng 544-569 triệu).
- Zillow Offers doanh thu khoảng 1,17 tỷ USD; phân khúc Homes lỗ trước thuế 422 triệu USD.
- Ngày 02/11/2021 quyết định đóng mảng, giảm khoảng **25% lao động**. CEO cho biết mức khó đoán của giá nhà vượt xa dự tính và mở rộng tiếp sẽ làm lợi nhuận, bảng cân đối biến động quá lớn.

#### Phân tích từng bước (diễn giải của bài này, không phải kết luận của công ty)

1. **Sai số đối xứng, hậu quả không đối xứng.** Ước giá thiên cao hay thấp 5% nghe như nhau, nhưng người bán **chỉ chấp nhận** khi giá mua hời cho họ.
2. **Lựa chọn ngược (adverse selection / winner's curse).** Mô phỏng giả định minh họa: giá trị thật 100; giá chào = ước lượng (sai số chuẩn 6) trừ đệm 1; người bán chỉ nhận khi giá chào ≥ giá họ chấp nhận.

```python
import random
random.seed(1)
acc, all_ = [], []
for _ in range(200_000):
    value = 100.0
    offer = value + random.gauss(0, 6) - 1.0
    seller = value + random.gauss(-2, 4)
    all_.append(offer - value)
    if offer >= seller:
        acc.append(offer - value)
print(len(acc)/200_000, sum(all_)/len(all_), sum(acc)/len(acc))
```

Kết quả: trên **mọi** lời chào, giá chào thấp hơn giá trị 1,0 (tưởng là an toàn); trên các căn **thực sự mua được** (khoảng 55,5%), trả cao hơn giá trị **2,56**. Đánh giá mô hình trên mẫu ngẫu nhiên không nhìn thấy điều này.

3. **Thị trường đổi (drift)**: mô hình học từ quá khứ, giá và chi phí sửa chữa 2021 biến động bất thường.
4. **Quy mô khuếch đại sai số**: mua nhanh, nhiều, trước khi có phản hồi bán lại.

#### Diễn giải

Đây không chỉ là "thuật toán kém". Đó là việc biến dự đoán có sai số lớn thành cam kết vốn lớn, khó đảo ngược, với người đối diện biết nhiều hơn về món hàng.

#### Bài học & hành động

- Khi đầu ra AI **tự tiêu tiền**: đặt hạn mức vốn, biên an toàn theo độ không chắc chắn, dừng khi sai số thực tế vượt ngưỡng.
- Đánh giá trên **quyết định được thực thi**, không chỉ trên tập kiểm tra.
- Với SME: áp dụng cho tự động nhập hàng theo dự báo (xem [Forecasting](../6-operations-management/07-forecasting.md)) - cần trần đơn hàng và người duyệt.

### 3.3. Case study thất bại: chatbot Air Canada (Moffatt v. Air Canada, 2024 BCCRT 149)

#### Bối cảnh

Sau khi có người thân mất, hành khách hỏi chatbot trên website Air Canada. Chatbot nói có thể xin giá vé tang chế **sau** chuyến đi, trong khi trang chính sách (được chatbot dẫn link) nói không áp dụng hồi tố. Tòa trọng tài dân sự British Columbia ra quyết định ngày 14/02/2024.

#### Số liệu và phán quyết

Hãng bị buộc bồi thường; báo chí nêu tổng khoảng **812 CAD** (trong đó chênh lệch giá vé khoảng 651 CAD theo một nguồn; phần còn lại là lãi, phí). Hãng lập luận chatbot như một thực thể tự chịu trách nhiệm; cơ quan xét xử bác bỏ và cho rằng hãng không cẩn trọng hợp lý để bảo đảm chatbot chính xác.

#### Phân tích từng bước

1. **Lỗi**: câu trả lời mâu thuẫn nguồn chính sách của chính công ty.
2. **Trách nhiệm**: kênh của công ty nói thì công ty chịu; khách không có nghĩa vụ tự đối chiếu.
3. **Chi phí thật** lớn hơn tiền bồi thường: thời gian xử lý, truyền thông toàn cầu.
4. **Tính rủi ro kỳ vọng** (giả định minh họa cho một shop): 1.000 câu trả lời tự động/tháng, tỷ lệ sai chính sách 1%, mỗi lần khiếu nại được chấp nhận tốn 300.000đ, 30% khách sai thông tin khiếu nại → $1000\times1\%\times30\%\times300{,}000 = 900{,}000$đ/tháng, **chưa kể uy tín**.

#### Diễn giải

Số tiền nhỏ, tiền lệ lớn: "AI nói sai" không phải là lời bào chữa.

#### Bài học & hành động

- Bot chỉ trả lời chính sách từ **một nguồn duy nhất**; câu về tiền/hoàn/bảo hành thì trích nguyên văn hoặc chuyển người.
- Đưa câu kiểu này vào golden set; lưu log để giải quyết khiếu nại.

### 3.4. Case study Việt Nam: Home Credit Việt Nam và tổng đài ảo FPT.AI (công bố của nhà cung cấp)

#### Bối cảnh

Home Credit Việt Nam (tài chính tiêu dùng) có hàng triệu khách, lượng cuộc gọi lớn và tăng vào cao điểm; giãn cách 2020 làm vận hành tổng đài khó hơn. FPT.AI triển khai tổng đài viên ảo cho hai kịch bản rõ: **gọi nhắc trước hạn** và **gọi chào mừng**.

#### Số liệu công bố (FPT.AI, nguồn tự công bố, chưa kiểm toán độc lập)

- Khoảng **2 triệu cuộc gọi/tháng**, mỗi cuộc 1-2 phút.
- Tỷ lệ cuộc gọi thành công **98%** (trang không định nghĩa "thành công").
- Bài blog của FPT.AI: chi phí vận hành giảm 50%, điểm hài lòng 4,5/5, đo sau khoảng 6 tháng.

#### Phân tích từng bước

1. **Chọn use case đúng**: khối lượng cực lớn, kịch bản hẹp, kết quả đo được, sai thì chuyển người được.
2. **Quy mô tương đương** (phép tính minh họa của bài này, lấy 1,5 phút/cuộc): 2.000.000 × 1,5 = 3.000.000 phút = 50.000 giờ/tháng; với 160 giờ/người và 70% thời gian thực gọi → khoảng **446 người toàn thời gian**. Đây là **cận trên**: nhiều cuộc này trước đó có thể không bao giờ được gọi.
3. **Đọc số của nhà cung cấp**: "98% thành công" là kết nối, hoàn tất kịch bản hay thu được tiền? "Giảm 50%" so với nền nào?
4. **Chỉ số nên đòi**: tỷ lệ trả đúng hạn (A/B với người gọi), khiếu nại/1.000 cuộc, tỷ lệ chuyển người, chi phí/khoản thu đúng hạn.
5. **Rủi ro**: nhắc nợ nhạy cảm về pháp lý và trải nghiệm; cần giới hạn giờ, tần suất, ngôn từ và cho khách biết đang nói với máy.

#### Diễn giải

Đây là mẫu "tự động hóa việc hẹp, lặp lại" hơn là "AI thông minh toàn năng". Voicebot ở Việt Nam còn phải xử lý phương ngữ và tiếng ồn, vì vậy kiểm thử trên cuộc gọi thật là bắt buộc.

#### Bài học & hành động

- Bắt đầu 1-2 kịch bản, không "bot làm mọi thứ".
- Hợp đồng ghi rõ định nghĩa chỉ số, cách đo, quyền lấy log.

### 3.5. Case study SME Việt Nam: shop mỹ phẩm online "Mầm Xanh" (giả định minh họa)

#### Bối cảnh

Shop mỹ phẩm bán qua Facebook, sàn và website: 5.000 hội thoại/tháng, 4 nhân viên CSKH, lương đầy đủ 10,5 triệu/người/tháng (≈ 59.659đ/giờ với 176 giờ). Tối và đợt sale trả lời chậm, chủ shop định tuyển thêm 1 người.

#### Số liệu nền

Thời gian xử lý trung bình 6 phút/hội thoại → 5.000 × 6 / 60 = **500 giờ/tháng**. Công suất hợp lý của 4 người (80% của 704 giờ) ≈ 563 giờ: sát trần.

#### Phương án và chi phí

- AI soạn nháp (nhân viên duyệt), tự trả lời 25% câu FAQ rủi ro thấp; thời gian phần còn lại giảm còn 4,6 phút.
- Đầu tư ban đầu 80 triệu (tích hợp, làm sạch kho câu trả lời, golden set 200 câu, đào tạo).
- Hàng tháng: phần mềm 3 triệu; API 3,51 triệu (mức Sonnet/sol ở bảng 2.4); 20 giờ kiểm mẫu ≈ 1,19 triệu; bảo trì 2 triệu; lỗi: 1% câu tự trả lời sai nghiêm trọng × 150.000đ ≈ 1,875 triệu.
- Lợi ích tiền mặt khi đạt đủ: **không tuyển thêm** (10,5 triệu) + giảm làm thêm (3 triệu) + 30 đơn thêm nhờ trả lời nhanh × biên 90.000đ (2,7 triệu) = **16,2 triệu**.

#### Phân tích từng bước

**Bước 1 - giờ giải phóng:** $500 - 5000\times(1-25\%)\times4{,}6/60 = 500 - 287{,}5 = 212{,}5$ giờ/tháng.

**Bước 2 - giờ không phải tiền.** 212,5 giờ × 59.659đ ≈ 12,7 triệu, nhưng quỹ lương 4 người không đổi. Chỉ "không tuyển người thứ 5" và "giảm OT" mới là tiền.

**Bước 3 - dòng tiền ròng ổn định:** 16,2 - 11,578 = **4,62 triệu/tháng**.

**Bước 4 - NPV 24 tháng**, chiết khấu 1,2%/tháng, lợi ích đạt 30% / 60% / 85% ở tháng 1-3 rồi 100%.

```python
FX = 26_000
API = (45*2 + 4.5*10) * FX            # USD -> VND, 45M token vao, 4.5M token ra
def evaluate(auto=0.25, aht=4.6, fte=1.0, orders=30, err=0.01, api=API):
    cash = fte*10_500_000 + 3_000_000 + orders*90_000
    opex = 3_000_000 + api + 20*(10_500_000/176) + 2_000_000 + 5000*auto*err*150_000
    ramp = [0.3, 0.6, 0.85] + [1.0]*21
    flows = [cash*k - opex for k in ramp]
    npv = -80e6 + sum(f/1.012**(t+1) for t, f in enumerate(flows))
    hours = 500 - 5000*(1-auto)*aht/60
    return round(hours, 1), round(cash - opex), round(npv)

print(evaluate())                                              # co so
print(evaluate(auto=0.10, aht=5.4, fte=0, orders=0, err=0.02)) # xau
print(evaluate(auto=0.35, aht=4.0, orders=60))                 # tot
print(evaluate(api=(45*0.10 + 4.5*0.50)*FX))                   # mo hinh nho
print(evaluate(err=0.05))                                      # loi 5%
```

| Kịch bản | Giờ giải phóng | Ròng/tháng ổn định | NPV 24 tháng | Hoàn vốn |
|---|---|---|---|---|
| Cơ sở | 212,5 | +4,62 triệu | **-3,99 triệu** | ~21,7 tháng |
| Tốt (tự động 35%, AHT 4,0, +60 đơn) | 283,3 | +6,57 triệu | +33,1 triệu | ~15,8 tháng |
| Xấu (tự động 10%, không tránh được tuyển) | 95 | -8,20 triệu | -253,9 triệu | không |
| Cơ sở nhưng mô hình nhỏ (định tuyến) | 212,5 | +7,96 triệu | **+65,2 triệu** | ~12,6 tháng |
| Cơ sở nhưng lỗi nghiêm trọng 5% | 212,5 | -2,88 triệu | -159,6 triệu | không |
| Không tránh được việc tuyển người (chỉ giảm OT) | 212,5 | -8,58 triệu | -261,6 triệu | không |

**Bước 5 - điểm hòa vốn:** NPV cơ sở bằng 0 khi tỷ lệ lỗi nghiêm trọng khoảng **0,9%**. Chất lượng trả lời quyết định dự án hơn cả giá token.

#### Diễn giải

Dự án "có vẻ hời" (212 giờ tiết kiệm) lại gần hòa vốn. Ba biến quyết định: (1) giờ giải phóng có thành tiền không, (2) tỷ lệ lỗi, (3) chọn mô hình đúng cỡ. Mô hình nhỏ chỉ được dùng nếu **vẫn đạt golden set**; nếu nó làm lỗi tăng thì lợi thế mất ngay.

#### Bài học & hành động

1. Thí điểm 4 tuần, chia ngẫu nhiên hội thoại có/không có AI; đo AHT, tỷ lệ chốt, lỗi.
2. Tiêu chí đi tiếp đặt trước: AHT giảm ≥ 20%, lỗi nghiêm trọng ≤ 0,5%, golden set ≥ 92% với mô hình định dùng.
3. Chủ shop quyết định trước giờ giải phóng dùng để làm gì (tư vấn bán thêm, gọi khách cũ).
4. Câu về dị ứng, thai kỳ, da đang điều trị: **luôn chuyển người**.
5. Báo cho khách biết đang chat với AI và rà dữ liệu cá nhân theo mục 2.9.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

| Giai đoạn | Việc làm | Đầu ra | Cổng quyết định |
|---|---|---|---|
| Ngày 1-15 | Kiểm kê việc lặp lại và AI đang dùng lén; ban hành chính sách 1 trang | Danh sách 10 use case, sổ AI | Chọn 1-2 việc |
| Ngày 16-30 | Đo baseline; chuẩn bị tài liệu, golden set | Số nền, bộ kiểm | Có chủ sở hữu và thước đo |
| Ngày 31-60 | Thí điểm mức 1 (người duyệt), A/B | Dữ liệu thật về thời gian, lỗi, chi phí | So với ngưỡng đặt trước |
| Ngày 61-90 | Mở rộng, giảm tự chủ hoặc dừng | Báo cáo tiền-rủi ro | Đi tiếp / sửa / dừng |

Dừng một thí điểm đúng lúc là thành công.

### 4.2. Gợi ý theo quy mô

| Quy mô | Bắt đầu với | Chưa nên |
|---|---|---|
| Hộ kinh doanh, < 5 người | Công cụ chat AI bản trả phí để soạn bài, trả lời, tổng hợp | Tự xây chatbot, fine-tune |
| 5-50 người | AI trong phần mềm CSKH/kế toán/quảng cáo đang dùng; RAG đơn giản cho tài liệu nội bộ | Agent tự hành động với tiền |
| 50-200 người | API + tích hợp, ML dự đoán cho nhu cầu/đơn hoàn, người phụ trách AI | Đội nghiên cứu mô hình riêng |

Công cụ quản trị SME chung: [cong-cu-quan-tri-doanh-nghiep-sme.md](../cong-cu-quan-tri-doanh-nghiep-sme.md). Chọn chiến lược số tổng thể: [01-digital-transformation-strategy.md](./01-digital-transformation-strategy.md).

### 4.3. Sai lầm điển hình

| Sai lầm | Vì sao xảy ra | Cách tránh |
|---|---|---|
| Bắt đầu từ công cụ | Bị demo cuốn | Viết phiếu use case trước |
| Đo bằng cảm giác | "Thấy nhanh hơn" | A/B hoặc ít nhất trước-sau với số nền |
| Tính giờ thành tiền | Quỹ lương không đổi | Chỉ tính tiền mặt thực |
| Không golden set | "Test vài câu ổn" | Bộ 200 câu, chạy lại mỗi lần đổi |
| Dán dữ liệu khách vào công cụ miễn phí | Tiện tay | Tài khoản doanh nghiệp, ẩn danh, chính sách |
| Bỏ người quá sớm | Kỳ vọng tiết kiệm | Nâng mức tự chủ theo bằng chứng |
| Phó mặc nhà cung cấp | Thiếu người hiểu | Giữ quyền với dữ liệu, log, golden set |

Klarna là một lời nhắc công khai: công ty từng công bố trợ lý AI làm khối lượng tương đương 700 nhân viên, đến 2025 CEO cho biết tuyển lại người để khách luôn có thể gặp con người và thừa nhận chú trọng chi phí đã ảnh hưởng chất lượng (theo báo chí).

---

## V. Tools & Templates

### 5.1. Nhóm công cụ (kiểm tra giá tại thời điểm mua)

| Nhu cầu | Ví dụ | Lưu ý |
|---|---|---|
| Trợ lý đa năng | ChatGPT, Claude, Gemini, Microsoft Copilot | Dùng gói doanh nghiệp nếu có dữ liệu nội bộ; đọc điều khoản huấn luyện |
| Gọi API | Anthropic, OpenAI, Google; hoặc qua AWS/Azure/GCP | Đặt hạn mức chi và cảnh báo |
| Chatbot/callbot tiếng Việt | FPT.AI, Viettel AI và các nền tảng CSKH | Đòi thử trên dữ liệu của bạn |
| ML không code/ít code | BigQuery ML, Excel/Sheets + Python | Đủ cho dự báo đơn giản |
| Tự động hóa | Xem [08-automation-and-rpa.md](./08-automation-and-rpa.md) | Ưu tiên luật/workflow trước |

### 5.2. Mẫu sổ kiểm kê AI

```
| Hệ thống | Chủ sở hữu | Mục đích | Nhà cung cấp/mô hình | Dữ liệu | Mức tự chủ | Rủi ro | Đánh giá gần nhất | Cách tắt |
|----------|------------|----------|----------------------|---------|------------|--------|-------------------|----------|
```

### 5.3. Mẫu chính sách dùng AI cho nhân viên (một trang)

```
1. Được dùng: <danh sách công cụ, tài khoản công ty>
2. Cấm đưa vào: CCCD, dữ liệu sức khỏe/tài chính khách, mật khẩu, khóa, tài liệu mật
3. Bắt buộc: kiểm tra số liệu, giá, điều khoản trước khi gửi khách; không giả mạo người thật
4. Công khai: báo khách khi họ đang nói chuyện với AI
5. Sự cố: báo <người phụ trách> trong 24 giờ, không bị phạt vì tự báo
6. Rà lại: mỗi 6 tháng hoặc khi luật/công cụ đổi
```

### 5.4. Bảng tính Excel/Google Sheets gợi ý

| Sheet | Cột chính | Công thức |
|---|---|---|
| Token | Số hội thoại, lượt, token vào/ra, đơn giá, tỷ giá | `=(Tin*Pin+Tout*Pout)/1e6*FX` |
| Ngưỡng | Ngưỡng, TP, FP, s, C_hoàn, c_gọi, q, m | `=TP*s*C - (TP+FP)*c - FP*q*m` |
| NPV | Tháng, lợi ích, chi phí, ròng | `=-I0 + NPV(1.2%, B2:B25)` (NPV của Excel chiết khấu từ kỳ 1) |

---

## VI. Bài tập thực hành

### Bài 1. Phân loại công cụ
Chọn luật, ML, GenAI hay agent: (a) tính phí ship theo quận; (b) dự đoán khách sắp ngừng mua; (c) tóm tắt 300 đánh giá; (d) tự tạo đơn đổi hàng sau khi đọc tin nhắn.

### Bài 2. Ngưỡng
Với công thức mục 2.5 và $s=25\%$ (thay vì 35%), tính giá trị ròng ở ngưỡng 0,35 (TP=660, FP=880) và ngưỡng 0,50 (TP=420, FP=300). Chọn ngưỡng nào?

### Bài 3. Chi phí token
Shop có 2.000 hội thoại/tháng, 4 lượt, 2.500 token vào và 200 token ra mỗi lượt, dùng mô hình giá 2/10 USD, tỷ giá 26.000. Chi phí tháng?

### Bài 4. Golden set
Bản A đạt 90/100, bản B đạt 93/100. Kết luận B tốt hơn được chưa?

### Bài 5. Tình huống
Chủ quán muốn chatbot tự trả lời câu "món này có đậu phộng không?". Bạn thiết kế kiểm soát thế nào?

### Đáp án

**Bài 1.** (a) Luật/bảng giá. (b) ML dự đoán, nếu có lịch sử mua đủ. (c) GenAI, người kiểm mẫu. (d) Agent + giới hạn quyền, mức 3 chỉ sau khi chạy mức 1 ổn định.

**Bài 2.** Ngưỡng 0,35: $660\times0{,}25\times45.000 = 7.425.000$; trừ gọi $1.540\times3.000 = 4.620.000$; trừ mất khách $880\times0{,}02\times90.000 = 1.584.000$ → **1.221.000đ**. Ngưỡng 0,50: $420\times0{,}25\times45.000 = 4.725.000 - 2.160.000 - 540.000$ = **2.025.000đ**. Chọn 0,50: khi can thiệp kém hiệu quả hơn, chỉ nên can thiệp vào đơn chắc hơn.

**Bài 3.** Token vào $2.000\times4\times2.500 = 20$ triệu; ra $2.000\times4\times200 = 1{,}6$ triệu. $20\times2 + 1{,}6\times10 = 56$ USD ≈ **1.456.000đ/tháng**.

**Bài 4.** Chưa. Khoảng tin cậy 95% của 90/100 xấp xỉ 82,6%-94,5%, chồng lấn nhiều với 93/100 (khoảng 86,3%-96,6%). Cần nhiều câu hơn hoặc so sánh cặp trên cùng câu hỏi.

**Bài 5.** Không để mô hình suy đoán: trả lời từ bảng thành phần đã xác minh theo từng món; dị ứng luôn kèm khuyến cáo xác nhận với nhân viên/bếp (nguy cơ nhiễm chéo); không có dữ liệu thì chuyển người; lưu log; golden set có đủ câu dị ứng; chủ bảng thành phần cập nhật khi đổi công thức.

---

## PHỤ LỤC: CHECKLIST AI CHO DOANH NGHIỆP TỔNG HỢP

### Trước khi làm
□ Có phiếu use case: người dùng, hành động, giá trị đúng, chi phí sai
□ Đã thử phương án không dùng AI (luật, mẫu câu, workflow)
□ Có số baseline và ngưỡng đi tiếp/dừng viết trước
□ Dữ liệu có chủ sở hữu, đủ sạch, được phép dùng cho mục đích này

### Xây và thử
□ Golden set (gồm câu bẫy và câu phải chuyển người)
□ Thử nghiệm có đối chứng; đo tiền, lỗi, không chỉ cảm nhận
□ Chi phí tính đủ TCO (không chỉ token)
□ Chặn prompt injection, quyền tối thiểu, giới hạn chi tiêu
□ Đã hỏi nhà cung cấp về huấn luyện trên dữ liệu, nơi lưu, xóa, xuất

### Vận hành
□ Sổ kiểm kê AI, chủ sở hữu, mức tự chủ, nút tắt, đường lui
□ Theo dõi drift, lỗi, chi phí; lịch đánh giá lại
□ Chính sách nhân viên đã ký; kênh báo sự cố

### Pháp lý (cần đối chiếu văn bản hiện hành)
□ Phân loại rủi ro theo Luật 134/2025/QH15 và Nghị định 142/2026/NĐ-CP
□ Thông báo tương tác với AI, gắn nhãn nội dung khi cần
□ Rà Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP, gồm chuyển dữ liệu ra nước ngoài
□ Mốc chuyển tiếp cho hệ thống đã chạy trước 01/03/2026
□ EU AI Act nếu phục vụ thị trường EU

### Bảng công thức/khung tổng hợp

| Tên | Công thức/khung |
|---|---|
| Chi phí API | $(T_{in}p_{in}+T_{out}p_{out})/10^6$ |
| Giá trị ròng theo ngưỡng | $TP\cdot sC - (TP+FP)c - FP\cdot qm$ |
| Precision hòa vốn | $(c+qm)/(sC+qm)$ |
| Precision / Recall | $TP/(TP+FP)$ ; $TP/(TP+FN)$ |
| Quy tắc số ba | 0 lỗi trong $n$ mẫu → tỷ lệ lỗi $\lesssim 3/n$ (95%) |
| NPV | $-I_0+\sum CF_t/(1+r)^t$ |
| Rủi ro kỳ vọng | $\sum P_iL_i$ |
| LTV đơn giản | $ARPU\times m / churn$ |
| Khung quản trị | NIST AI RMF: Govern, Map, Measure, Manage |

---

*Tài liệu tham khảo: Agrawal, Gans & Goldfarb, "Prediction Machines" (2018); Brynjolfsson, Li & Raymond, "Generative AI at Work", Quarterly Journal of Economics (2025) và NBER w31161; Dell'Acqua và cộng sự, "Navigating the Jagged Technological Frontier" (SSRN 4573321, 2023; Organization Science, 2026); METR, nghiên cứu năng suất lập trình viên (07/2025, cập nhật 02/2026) - metr.org; MIT NANDA, "The GenAI Divide" (2025) và các bài phê bình; Gomez-Uribe & Hunt, "The Netflix Recommender System" (ACM TMIS, 2015); Zillow Group, hồ sơ SEC quý 3/2021; Moffatt v. Air Canada, 2024 BCCRT 149 (qua tin CBC, ABA Business Law Today); FPT.AI, case study và blog về Home Credit Việt Nam; Reuters (2018, qua báo dẫn lại) về công cụ tuyển dụng của Amazon; Fortune (2024-2025) về Klarna; NIST AI RMF 1.0 và NIST AI 600-1; ISO/IEC 42001:2023; OWASP Top 10 for LLM Applications 2025; Luật 134/2025/QH15, Nghị định 142/2026/NĐ-CP, Luật 91/2025/QH15, Nghị định 356/2025/NĐ-CP; Quy định (EU) 2024/1689 và (EU) 2026/1744; trang giá Anthropic, OpenAI, Google Gemini API (tra 12/2026).*
