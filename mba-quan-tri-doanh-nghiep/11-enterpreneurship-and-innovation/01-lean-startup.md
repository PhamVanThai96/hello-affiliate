# 01. Khởi nghiệp tinh gọn (Lean Startup) - Biến việc xây dựng doanh nghiệp thành một chuỗi thực nghiệm có kỷ luật

> **Mục tiêu**: Hiểu bản chất của Lean Startup (Eric Ries, 2011) như một **phương pháp quản trị dưới bất định cực đoan**: coi mô hình kinh doanh là tập hợp **giả thuyết cần kiểm chứng**, không phải kế hoạch cần thực thi. Nắm nguồn gốc (Toyota Production System, Customer Development của Steve Blank, kinh nghiệm IMVU), vòng **Build - Measure - Learn**, giả thuyết giá trị/tăng trưởng, **validated learning**, **innovation accounting** (chỉ số hành động so với chỉ số hư danh, cohort, mốc), **lô nhỏ**, ba **động cơ tăng trưởng**, quyết định **pivot hay persevere**, Lean Canvas so với Business Model Canvas. Biết đặt **ngưỡng thành công trước khi chạy thử nghiệm**, tính cỡ mẫu, và nhìn thẳng vào **giới hạn - phê bình** (bằng chứng thực nghiệm còn mỏng, học sai khi mẫu nhỏ, không hợp mọi ngành). Áp dụng được cho chủ SME Việt Nam khi thử một sản phẩm, kênh hay mô hình mới mà chưa dám đổ vốn lớn.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST LEAN STARTUP TỔNG HỢP](#phụ-lục-checklist-lean-startup-tổng-hợp)

> **Phân vai trong thư mục** (không chép lại, chỉ liên kết): file này là **phương pháp luận nền** (khung "đặt giả thuyết - thử - học"). Cách dựng sản phẩm thử nhỏ nhất xem [`04-mvp-minimum-viable-product.md`](./04-mvp-minimum-viable-product.md); cách biết đã "khớp thị trường" chưa xem [`05-product-market-fit.md`](./05-product-market-fit.md); thực nghiệm tăng trưởng xem [`06-growth-hacking.md`](./06-growth-hacking.md); các kiểu và quy trình chuyển hướng xem [`07-pivot.md`](./07-pivot.md); thấu cảm người dùng ở giai đoạn đầu xem [`02-design-thinking.md`](./02-design-thinking.md); thiết kế lại mô hình kinh doanh xem [`03-business-model-innovation.md`](./03-business-model-innovation.md); gọi vốn xem [`08-startup-funding.md`](./08-startup-funding.md); một cách tiếp cận *khác* về ra quyết định khi bất định (nhà sáng lập hành động từ nguồn lực sẵn có) xem [`09-effectuation-theory.md`](./09-effectuation-theory.md). Thí nghiệm A/B chi tiết xem [`10-data-analytics-and-business-intelligence/08-ab-testing.md`](../10-data-analytics-and-business-intelligence/08-ab-testing.md); dashboard chỉ số xem [`09-kpi-dashboard-design.md`](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md); Ansoff và Blue Ocean xem [`1-strategic-management/04-chien-luoc-tang-truong.md`](../1-strategic-management/04-chien-luoc-tang-truong.md), [`05-blue-ocean.md`](../1-strategic-management/05-blue-ocean.md); CLV xem [`2-marketing-management/03-customer-life-time-value.md`](../2-marketing-management/03-customer-life-time-value.md); lộ trình SME và Business Model Canvas xem [`quan-tri-doanh-nghiep-vua-va-nho.md`](../quan-tri-doanh-nghiep-vua-va-nho.md). (Tên các file anh em trong thư mục này có thể được đặt khác khi hoàn thiện; cần đối chiếu liên kết.)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà Lean Startup giải quyết

**Bối cảnh**: một người mở quán, một nhóm làm ứng dụng, một chủ xưởng thử dòng sản phẩm mới đều có chung một tình huống: **không biết khách có cần thứ mình định làm hay không, và nếu cần thì cần đến mức nào, trả bao nhiêu**. Cách làm truyền thống: viết kế hoạch kinh doanh dày, dự báo tài chính 3-5 năm, gọi vốn, xây trọn bộ sản phẩm trong nhiều tháng, rồi mới ra mắt. Nếu ra mắt mà khách không đến, toàn bộ vốn và thời gian đã đốt xong - đây là loại **lãng phí lớn nhất** theo cách nhìn lean: **làm rất tốt một thứ không ai cần**.

**Vấn đề cốt lõi**: kế hoạch truyền thống giả định ta *biết* khách hàng, sản phẩm và kênh bán; dự báo chỉ đáng tin khi có lịch sử vận hành, mà startup thì **không có lịch sử**. Steve Blank có câu hay được trích: *"Một startup là tổ chức tạm thời đi tìm một mô hình kinh doanh có thể lặp lại và mở rộng được"* (diễn đạt lại; cần đối chiếu nguyên văn trong *The Startup Owner's Manual*, 2012). Hệ quả: việc đầu tiên của startup không phải *thực thi* mà là **tìm kiếm** - và tìm kiếm cần **phương pháp**, không cần dự báo.

**Con số hay được trích về lý do thất bại** (đã tra): CB Insights (9/2014) phân tích **101 "thư tử vong" (post-mortem)** do chính các nhà sáng lập tự viết, thấy **42%** nêu lý do "không có nhu cầu thị trường" (*no market need*), đứng đầu; tiếp theo "hết tiền" 29%, "không đúng đội ngũ" 23%, "đối thủ vượt trội" 19%, "thiếu mô hình kinh doanh" 17% (một công ty có thể nêu nhiều lý do nên tổng > 100%). Nguồn: Fortune/Inc. (2014) và bản gốc CB Insights. **Giới hạn khi dùng số này**: mẫu nhỏ (101), tự báo cáo (nhà sáng lập có xu hướng đổ lỗi cho thị trường hơn là cho sai sót của mình), thiên lệch về startup công nghệ Mỹ được đăng "thư tử vong", và bản cập nhật sau (242 thư) có tỷ lệ khác - **đừng đọc 42% như xác suất thất bại chung của mọi doanh nghiệp**. Nó chỉ là *dấu hiệu* rằng "xây sai thứ" là một nguyên nhân thường được nhắc.

Lean Startup đề xuất: **giảm chi phí và thời gian của mỗi lần học** để có thể sai nhiều lần *rẻ*, thay vì sai một lần *đắt*.

### 1.2. Nguồn gốc: ba dòng chảy gặp nhau

| Năm | Sự kiện / người | Đóng góp cho Lean Startup |
|-----|-----------------|---------------------------|
| 1950s-1970s | **Taiichi Ohno** và Toyota Production System (TPS) | Loại bỏ lãng phí (*muda*), sản xuất đúng lúc (*just-in-time*), lô nhỏ, cải tiến liên tục (*kaizen*), dừng dây chuyền khi có lỗi (*andon*), "5 lần hỏi tại sao" |
| 1990 | Womack, Jones, Roos, *The Machine That Changed the World* | Đặt tên **"lean"** (tinh gọn) cho tư duy sản xuất kiểu Toyota |
| Thập niên 1950-80 | W. Edwards Deming, Walter Shewhart | Vòng PDCA (Plan - Do - Check - Act): nền của tư duy "thử - đo - chỉnh" |
| 2005 | **Steve Blank**, *The Four Steps to the Epiphany* | **Customer Development**: "ra khỏi tòa nhà" kiểm chứng giả thuyết với khách hàng trước khi mở rộng |
| 2004-2008 | **Eric Ries** làm CTO/đồng sáng lập IMVU (thế giới ảo 3D, avatar) | Rút ra bài học từ việc xây sản phẩm nhiều tháng rồi thấy khách ít quan tâm; sau đó thử nghiệm liên tục (Ries kể trong sách) |
| 2008 | Ries mở blog *Startup Lessons Learned* | Đặt tên "Lean Startup" cho cách làm |
| 2010-2012 | **Ash Maurya**, Lean Canvas, *Running Lean* (2012) | Biến Business Model Canvas thành công cụ riêng cho startup đầu giai đoạn |
| 9/2011 | Ries, *The Lean Startup* (Crown Business) | Hệ thống hóa: Build-Measure-Learn, validated learning, innovation accounting, pivot |
| 2011 trở đi | Chương trình đào tạo thương mại hóa nghiên cứu (như I-Corps của NSF Mỹ) dựa trên giáo trình của Blank (cần đối chiếu năm) | Đưa phương pháp vào đại học và doanh nghiệp lớn |
| 2013 | Blank, "Why the Lean Start-Up Changes Everything", *Harvard Business Review* 91(5) | Phổ biến trong giới quản trị |

**Vì sao Toyota liên quan đến startup?** Ohno phát hiện: sản xuất hàng loạt lô lớn giấu lỗi (lỗi ở khâu 1 chỉ lộ ra khi cả lô đã đi qua khâu 5) và dồn tồn kho vô ích. Giải pháp: lô nhỏ, đưa phản hồi về sớm. Ries chuyển ý tưởng sang đổi mới: **"lô" của startup là một sản phẩm đã xây trọn; "lỗi" là giả thuyết sai về khách hàng**; càng xây lớn trước khi nghe khách, càng tốn kém khi phát hiện sai. Đây là **phép loại suy (analogy)** chứ không phải chứng minh: dây chuyền sản xuất lặp đi lặp lại và ít bất định hơn nhiều so với tìm thị trường - nên phép loại suy có giới hạn (xem 2.8).

### 1.3. Định nghĩa và năm nguyên lý của Ries

Ries định nghĩa startup là *"một tổ chức con người được thiết kế để tạo ra sản phẩm hoặc dịch vụ mới trong điều kiện bất định cực đoan"*; (diễn đạt lại). Quan trọng: **không phụ thuộc quy mô, ngành hay công nghệ**; một bộ phận trong tập đoàn, hay một quán ăn thử mô hình mới cũng có thể là "startup" theo nghĩa này nếu bất định cao.

Năm nguyên lý (theo sách):

1. **Doanh nhân có ở khắp nơi** - không chỉ trong garage công nghệ.
2. **Khởi nghiệp là quản trị** - cần kỷ luật quản lý *phù hợp bất định*, không phải hỗn loạn "cứ làm đi".
3. **Học có xác thực (validated learning)** - tiến bộ đo bằng thứ *học được về khách hàng* qua thực nghiệm, không phải khối lượng việc làm.
4. **Xây dựng - Đo lường - Học hỏi (Build - Measure - Learn)** - vòng phản hồi cốt lõi, nhanh nhất có thể.
5. **Kế toán đổi mới (innovation accounting)** - đo tiến bộ và đặt trách nhiệm cho đội dù chưa có doanh thu đáng kể.

### 1.4. Vòng Build - Measure - Learn: đọc ngược để lập kế hoạch

```
        ┌──────────────── Ý TƯỞNG (idea) ─────────────────┐
        │                                                  │
        ▼                                                  │
   ┌─────────┐   sản phẩm thử   ┌───────────┐   dữ liệu   ┌─────────┐
   │  BUILD  │ ───────────────► │  MEASURE  │ ──────────► │  LEARN  │
   │  (Xây)  │                  │   (Đo)    │             │  (Học)  │
   └─────────┘                  └───────────┘             └────┬────┘
        ▲                                                       │
        │          PIVOT hay PERSEVERE (xem 2.7, file 07)       │
        └───────────────────────────────────────────────────────┘

   LẬP KẾ HOẠCH theo chiều NGƯỢC: LEARN (cần biết gì?) → MEASURE
   (đo gì, ngưỡng nào?) → BUILD (sản phẩm nhỏ nhất để đo được điều đó)
```

**Điểm dễ nhầm số 1**: người mới tưởng vòng lặp bắt đầu bằng "Build". Ries nhấn mạnh **bắt đầu từ Learn**: đội phải nêu *câu hỏi cần trả lời* và *kết quả nào sẽ khiến ta đổi hướng* **trước khi** xây. Nếu không, mọi kết quả đều có thể diễn giải thành "tốt" sau khi đã biết đáp án (thiên lệch xác nhận).

**Điểm đo thời gian**: thứ cần tối thiểu hóa là **tổng thời gian đi hết một vòng** (cycle time), không phải chỉ thời gian xây.

### 1.5. Giả thuyết niềm tin (leap-of-faith assumptions)

Mỗi mô hình kinh doanh dựa trên nhiều giả định; Ries chỉ ra hai giả định **sống còn** cần kiểm chứng sớm nhất:

| Loại | Câu hỏi | Ví dụ (quán cơm văn phòng) |
|------|---------|----------------------------|
| **Giả thuyết giá trị** (value hypothesis) | Sản phẩm có mang lại giá trị thật cho người dùng *khi họ dùng* không (và họ trả tiền không)? | "Nhân viên văn phòng sẵn sàng trả 55.000đ/suất, ≥ 3 ngày/tuần, và còn dùng sau 8 tuần" |
| **Giả thuyết tăng trưởng** (growth hypothesis) | Khách mới sẽ tìm thấy sản phẩm bằng cách nào, với chi phí/tốc độ bao nhiêu? | "Mỗi khách hiện hữu giới thiệu 0,3 khách mới" hoặc "CAC ≤ 450.000đ qua Zalo/Facebook" |

**Vì sao chỉ hai?** Vì nếu giá trị sai thì tăng trưởng vô nghĩa; nếu giá trị đúng mà không có đường tăng trưởng rẻ thì doanh nghiệp không thể mở rộng. Các giả thuyết khác (nhà cung cấp, pháp lý, tuyển dụng) quan trọng nhưng thường **sửa được** sau khi hai giả thuyết này đứng vững.

**Cách viết giả thuyết kiểm chứng được** (khuôn gợi ý):

> *Chúng tôi tin rằng* **[nhóm khách cụ thể]** *có vấn đề* **[vấn đề]** *đủ đau để* **[hành vi đo được: trả tiền/đặt cọc/quay lại]**. *Chúng tôi sẽ coi giả thuyết là đúng nếu ít nhất* **[ngưỡng]** *trong* **[n]** *người* **[hành vi]** *trong* **[thời hạn]**. *Nếu dưới* **[ngưỡng bỏ]** *chúng tôi sẽ* **[đổi hướng]**.

Chú ý **hành vi thay cho lời nói**: "9/20 người nói sẽ dùng" rẻ; "9/20 người đặt cọc 100.000đ" đắt và đáng tin hơn (xem 2.3).

### 1.6. Học có xác thực (validated learning)

**Định nghĩa**: tri thức thu được bằng một **thực nghiệm có thể thất bại**, với **chỉ số đo được và ngưỡng đặt trước**, về một giả thuyết cụ thể, và **thay đổi quyết định tiếp theo**. Khác với:

- "Học" qua đọc báo cáo thị trường (thông tin, chưa kiểm chứng trên hành vi của *khách của mình*).
- "Học" bằng cách diễn giải sau khi xong (có thể là hợp lý hóa).
- "Học" từ ý kiến người nhà/bạn bè (thiên lệch xã giao - xem 2.3 về *The Mom Test*).

**Tiêu chí "đạt chuẩn validated learning"**: (1) có giả thuyết viết ra; (2) có chỉ số và ngưỡng *trước khi thấy dữ liệu*; (3) mẫu đủ để phân biệt tín hiệu với nhiễu (2.3); (4) kết quả dẫn tới hành động (tiếp tục / chỉnh / đổi hướng).

### 1.7. So sánh Lean Startup, kế hoạch truyền thống và Agile

| Tiêu chí | Kế hoạch kinh doanh truyền thống | **Lean Startup** | Agile (phát triển phần mềm) |
|----------|----------------------------------|------------------|------------------------------|
| Giả định nền | Biết thị trường, dự báo được | Không biết; cần học | Biết *vấn đề*, yêu cầu thay đổi |
| Đơn vị tiến bộ | Hoàn thành kế hoạch, mốc xây dựng | **Giả thuyết được xác nhận/bác bỏ** | Tính năng chạy được (sprint) |
| Phản hồi | Sau khi ra mắt | **Liên tục, ngay từ trước khi xây xong** | Mỗi vòng lặp sản phẩm |
| Trọng tâm | Tài liệu, dự báo tài chính | Khách hàng thật, hành vi thật | Mã nguồn tốt, đội tự quản |
| Rủi ro chính | Xây sai thứ, dự báo hão | Học sai từ mẫu nhỏ; "thử mãi" không cam kết | Làm đúng việc nhưng *sai việc* |
| Quan hệ | - | **Agile là cách *xây*; Lean Startup là cách quyết định *xây gì*** | |

### 1.8. Bảng thuật ngữ nền tảng

| Thuật ngữ | Giải thích ngắn |
|-----------|-----------------|
| MVP | Phiên bản nhỏ nhất cho phép hoàn tất một vòng Build-Measure-Learn với nỗ lực/thời gian ít nhất (chi tiết file 04) |
| Chỉ số hành động (actionable metric) | Chỉ số gắn nguyên nhân - kết quả rõ để ra quyết định |
| Chỉ số hư danh (vanity metric) | Số tăng đều nhưng không cho biết nên làm gì (tổng lượt đăng ký luỹ kế, lượt xem) |
| Cohort | Nhóm khách cùng thời điểm bắt đầu, theo dõi riêng |
| Động cơ tăng trưởng (engine of growth) | Cơ chế lặp lại giúp doanh nghiệp tăng trưởng bền: lan truyền, bám dính, trả phí |
| Pivot | Thay đổi có cấu trúc một hoặc vài phần của chiến lược để thử giả thuyết mới (file 07) |
| Persevere | Tiếp tục hướng hiện tại vì bằng chứng đủ tốt |
| Innovation accounting | Hệ đo tiến bộ gồm baseline - tinh chỉnh - quyết định |
| Customer Development | Quy trình 4 bước của Blank: Discovery - Validation - Creation - Company Building |
| Smoke test / concierge / Wizard of Oz | Cách kiểm giá trị mà chưa xây hoặc xây giả (2.3) |

---

## II. Chi tiết từng thành phần

### 2.1. Customer Development của Steve Blank

**Vấn đề nó giải quyết**: mô hình "phát triển sản phẩm" cũ (ý tưởng → xây → thử → ra mắt) bỏ qua bước tìm khách. Blank (2005) đề xuất **song song**: vòng *phát triển sản phẩm* và vòng *phát triển khách hàng*, với bốn giai đoạn của vòng thứ hai:

```
  1. KHÁM PHÁ KHÁCH HÀNG        2. XÁC THỰC KHÁCH HÀNG
  (Customer Discovery)          (Customer Validation)
  Có vấn đề thật? Ai đau?       Có bán được, lặp lại được?
  Phỏng vấn, "ra khỏi tòa nhà"  Mô hình bán + giá + kênh
        │                              │
        └──────► (lặp / pivot) ◄───────┘
                      │
                      ▼
  3. TẠO LẬP KHÁCH HÀNG         4. XÂY DỰNG DOANH NGHIỆP
  (Customer Creation)           (Company Building)
  Khuếch trương nhu cầu,        Chuyển từ "tìm kiếm" sang
  đổ vốn marketing/bán hàng     "thực thi": phòng ban, quy trình
```

| Giai đoạn | Câu hỏi then chốt | "Cổng" qua giai đoạn |
|-----------|-------------------|----------------------|
| Discovery | Vấn đề có thật? Khách là ai? Họ làm gì hiện nay? | Tài liệu giả thuyết đã kiểm; xác định khách "đầu tiên" |
| Validation | Có khách trả tiền thật? Quy trình bán lặp lại được? | Đơn hàng thật, mô hình bán lặp lại |
| Creation | Cách đẩy nhu cầu quy mô lớn? | Chi phí thu hút khách nằm trong ngưỡng |
| Company Building | Cơ cấu tổ chức nào để thực thi? | Chuyển từ "đội tìm kiếm" sang "tổ chức thực thi" |

**Phê bình nhỏ**: Blank xây khung này từ kinh nghiệm công nghệ B2B ở Thung lũng Silicon (xem 2.8 về hạn chế B2B/B2C/phần cứng).

### 2.2. Lean Canvas so với Business Model Canvas

**Business Model Canvas (BMC)**: Alexander Osterwalder (luận án 2004; sách *Business Model Generation*, 2010): 9 ô mô tả doanh nghiệp *đang vận hành*. **Lean Canvas**: Ash Maurya (khoảng 2010) sửa BMC cho **startup đầu giai đoạn**, thay 4 ô (Key Partners, Key Activities, Key Resources, Customer Relationships) bằng 4 ô: **Problem, Solution, Key Metrics, Unfair Advantage**.

| BMC (Osterwalder) | Lean Canvas (Maurya) | Lý do thay đổi |
|-------------------|----------------------|----------------|
| Key Partners | **Problem** (3 vấn đề hàng đầu + giải pháp hiện tại) | Startup chưa có đối tác; điều chưa biết là *vấn đề có đáng giải không* |
| Key Activities | **Solution** (3 tính năng) | Hoạt động nên suy ra từ giải pháp đã kiểm |
| Key Resources | **Key Metrics** | Điều cần theo dõi để biết giả thuyết đúng hay sai |
| Customer Relationships | **Unfair Advantage** | Thứ không sao chép/mua được dễ dàng (rào cản thật) |
| Value Propositions | **Unique Value Proposition** | Giữ, nhấn "độc nhất" |
| Customer Segments | **Customer Segments** (+ nhóm khách đầu tiên - early adopter) | Giữ |
| Channels / Revenue / Cost | Channels / Revenue / Cost | Giữ |

**Thứ tự điền Lean Canvas khuyến nghị**: Customer Segments → Problem → UVP → Solution → Channels → Revenue → Cost → Key Metrics → Unfair Advantage. **Nguyên tắc**: điền trong ~20 phút, ghi *giả thuyết*, dùng chì (sửa nhiều lần); tô màu ô **rủi ro nhất** để kiểm trước. **Mối liên hệ**: đổi mô hình kinh doanh (BMC) là chủ đề file 03; lean canvas chỉ là "bản nháp thực nghiệm" cho giai đoạn đầu.

### 2.3. Thiết kế thực nghiệm kiểm giá trị (rẻ nhất có thể)

Cầu thang **chi phí tăng dần - độ tin cậy tăng dần** (chi tiết kỹ thuật dựng MVP ở file 04):

| Bậc | Kỹ thuật | Bạn đo gì | Độ tin cậy về *hành vi trả tiền* |
|-----|----------|-----------|----------------------------------|
| 1 | **Phỏng vấn vấn đề** (problem interview), theo tinh thần *The Mom Test* (Rob Fitzpatrick, 2013) | Vấn đề có thật, họ đang xử lý ra sao, có tiêu tiền/thời gian không | Thấp (lời nói) - nhưng rẻ nhất |
| 2 | **Smoke test** (trang đích/bài đăng + nút đăng ký, quảng cáo nhỏ) | Tỷ lệ chuyển đổi sang hành động (để lại SĐT/email) | Thấp - trung bình |
| 3 | **Tiền đặt cọc/đặt trước** (pre-sale) | Sẵn lòng trả tiền *trước* | Cao |
| 4 | **Concierge MVP**: làm tay cho vài khách đầu, thủ công | Giá trị có thật khi dùng thật, giữ chân | Cao |
| 5 | **Wizard of Oz**: giao diện giả, sau lưng người làm tay | Hành vi dùng sản phẩm "tự động" | Cao |
| 6 | MVP thật (xây một lõi nhỏ) | Dùng thật ở quy mô lớn hơn | Rất cao, tốn nhất |

**Nguyên tắc**: đi bậc thấp nhất đủ để *bác bỏ* giả thuyết rủi ro nhất. Nếu giả thuyết sai thì nhận ra ở bậc 1-2 với chi phí gần như bằng 0.

#### 2.3.1. Cỡ mẫu phỏng vấn: bao nhiêu cuộc là đủ?

**Vấn đề**: nhiều đội dừng sau 3-5 cuộc phỏng vấn "thấy ổn". Logic xác suất: nếu một vấn đề thật sự có **tỷ lệ $p$** trong nhóm khách mục tiêu, xác suất **bỏ sót** nó sau $n$ cuộc (ngẫu nhiên, độc lập) là $(1-p)^n$. Xác suất thấy ít nhất một lần:

$$P(\text{thấy}) = 1-(1-p)^n \quad\Rightarrow\quad n \ge \frac{\ln(0{,}05)}{\ln(1-p)} \text{ để đạt 95\%}$$

Mã dưới đã chạy bằng Python (numpy/scipy), seed 20260101:

```python
import numpy as np
from math import ceil, log
from scipy import stats

# (1) Phong van: xac suat bo sot mot van de co ty le p trong n cuoc phong van
for p in (0.10, 0.20, 0.30):
    row = {n: round(1 - (1 - p) ** n, 3) for n in (5, 10, 15, 20, 30)}
    print(f"p={p:.0%}", row, "n de >=95%:", ceil(log(0.05) / log(1 - p)))

# (2) Khoang tin cay Wilson cho ty le tu mau nho
def wilson(x, n, z=1.96):
    ph = x / n; d = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / d
    h = z * np.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / d
    return round(c - h, 3), round(c + h, 3)
for x, n in ((7, 20), (14, 30), (28, 60)):
    print(f"{x}/{n} = {x/n:.0%}  Wilson 95%:", wilson(x, n))

# (3) Smoke test: nguong dat truoc 5% dang ky; n=200 va n=400
def pass_cutoff(N, p0=0.05, alpha=0.05):
    return min(x for x in range(N + 1)
               if stats.binomtest(x, N, p0, alternative="greater").pvalue < alpha)
rng = np.random.default_rng(20260101)   # seed
for ptrue, N in ((0.08, 200), (0.08, 400), (0.05, 200)):
    k = pass_cutoff(N)
    xs = rng.binomial(N, ptrue, 20000)
    print(f"ty le that {ptrue:.0%}, N={N}: dat nguong khi x>={k} -> xac suat 'dat' = {(xs >= k).mean():.3f}")
```

Kết quả (đã chạy):

| Tỷ lệ vấn đề trong khách mục tiêu $p$ | Sau 5 cuộc | 10 | 15 | 20 | 30 | Cần $n$ để ≥ 95% |
|---------------------------------------|-----------|----|----|----|----|-------------------|
| 10% | 41,0% | 65,1% | 79,4% | 87,8% | 95,8% | **29** |
| 20% | 67,2% | 89,3% | 96,5% | 98,8% | 99,9% | **14** |
| 30% | 83,2% | 97,2% | 99,5% | 99,9% | 100% | **9** |

**Diễn giải**: 5 cuộc phỏng vấn mới cho xác suất thấy vấn đề phổ biến cỡ 40% là $1-0{,}6^5 \approx 92\%$; vấn đề của 10% khách sẽ bị bỏ sót đến 59% (1 - 0,41) số lần. Điều này giải thích vì sao quy tắc dân gian "phỏng vấn 15-20 người mỗi phân khúc" hợp lý để phát hiện vấn đề ≥ 20%. **Khi ước lượng *tỷ lệ* (không chỉ "có/không")**, mẫu nhỏ cho khoảng tin cậy rất rộng: 7/20 = 35% có khoảng Wilson 95% là **[18,1%; 56,7%]**; 14/30 (47%) là [30,2%; 63,9%]; 28/60 (47%) là [34,6%; 59,1%]. **Hàm ý**: đừng nói "35% khách cần" mà nên nói "từ khoảng 18% đến 57%" - rất khác khi định kích cỡ thị trường.

#### 2.3.2. Ngưỡng thành công đặt trước và sức mạnh kiểm định

**Vì sao đặt ngưỡng trước?** Nếu bạn thấy kết quả rồi mới quyết "thế nào là tốt", mọi số đều có thể được diễn giải thành thành công (thiên lệch xác nhận, "HARKing" - đặt giả thuyết sau khi biết kết quả). Ngưỡng cần dựa trên **kinh tế đơn vị** (mức chuyển đổi tối thiểu để CAC chấp nhận được), không lấy ngẫu nhiên.

**Ví dụ smoke test** (giả định minh họa): ngưỡng đặt trước **5%** khách ghé trang để lại thông tin; kiểm định một phía bằng kiểm định nhị thức. Kết quả mã trên (seed 20260101, 20.000 lần mô phỏng):

| Tỷ lệ chuyển đổi thật | $N$ khách ghé trang | Ngưỡng "đạt" ($x \ge$) | Xác suất tuyên bố "đạt" |
|----------------------|---------------------|------------------------|-------------------------|
| 8% | 200 | 16 | **53,6%** (chỉ hơn tung đồng xu!) |
| 8% | 400 | 28 | **79,4%** |
| 5% (đúng bằng ngưỡng) | 200 | 16 | 4,4% (dương tính giả ≈ $\alpha$) |

**Diễn giải**: với 200 khách, ngay cả khi sản phẩm *thật sự tốt hơn ngưỡng* (8% so với 5%), thí nghiệm chỉ phát hiện được 54% số lần; nghĩa là **kết quả "không đạt" không có nghĩa là giả thuyết sai** mà có thể chỉ là *mẫu nhỏ*. Nếu cần $\approx 80\%$ sức mạnh (power) để phát hiện 8% so với 5%, cần $\approx 380$ khách (công thức xấp xỉ một phía: $n = \left(\dfrac{z_{1-\alpha}\sqrt{p_0(1-p_0)}+z_{1-\beta}\sqrt{p_1(1-p_1)}}{p_1-p_0}\right)^2$; $z_{0{,}95}=1{,}645$, $z_{0{,}80}=0{,}842$; tính được 383). Quy tắc thực hành: **trước khi chạy, tính cỡ mẫu cần**; nếu không đủ khách thì giảm mức chính xác cần, kéo dài thời gian hoặc dùng quyết định khác (đặt cọc 10 khách còn tốt hơn 200 lượt xem). Chi tiết lý thuyết kiểm định xem [`06-statistical-analysis.md`](../10-data-analytics-and-business-intelligence/06-statistical-analysis.md) và A/B ở [`08-ab-testing.md`](../10-data-analytics-and-business-intelligence/08-ab-testing.md).

**Bảng mẫu "Thẻ thử nghiệm" (Experiment Card)**:

| Trường | Nội dung ví dụ |
|--------|----------------|
| Giả thuyết | Nhân viên văn phòng 25-40 tuổi ở Hải Châu sẵn sàng đặt trước gói 5 ngày |
| Rủi ro nếu sai | Mở bếp 22 triệu/tháng vô ích |
| Hành vi đo | Đặt cọc 100.000đ qua chuyển khoản |
| Mẫu & thời hạn | Ít nhất 60 người tiếp cận, 2 tuần |
| Ngưỡng "đạt" / "bỏ" | ≥ 6 người cọc → tiếp tục; ≤ 2 → đổi hướng; 3-5 → thử lại biến thể |
| Chi phí thử | ≤ 1,5 triệu đồng |
| Quyết định | Ghi vào cuối thử nghiệm |

### 2.4. Kế toán đổi mới (innovation accounting)

**Vấn đề**: startup chưa có doanh thu/lợi nhuận đáng kể để đánh giá bằng báo cáo tài chính thường, nên dễ rơi vào hai cực: (a) "chưa lãi nên chưa đo", hoặc (b) khoe chỉ số đẹp mà chẳng liên quan sống còn. Ries đề xuất **ba bước**:

```
 1. THIẾT LẬP BASELINE  →  2. TINH CHỈNH ĐỘNG CƠ  →  3. PIVOT HAY PERSEVERE
 (đo MVP: chuyển đổi,      (thử nghiệm làm các chỉ    (nếu chỉ số không tiến
  giữ chân, doanh thu       số tiến dần tới mô hình    gần "mô hình mục tiêu"
  hiện tại)                 mục tiêu)                  sau nhiều vòng → chuyển)
```

**Ba tiêu chí chỉ số tốt** (Ries gọi là "3 A"): **Actionable** (hành động được), **Accessible** (dễ hiểu cho cả đội), **Auditable** (kiểm chứng được từ dữ liệu gốc).

**Chỉ số hư danh so với chỉ số hành động**:

| Hư danh (vanity) | Vì sao đánh lừa | Hành động (actionable) tương ứng |
|------------------|-----------------|----------------------------------|
| Tổng người dùng đăng ký luỹ kế | Chỉ tăng; che việc khách bỏ đi | Retention theo cohort; số khách **hoạt động** |
| Lượt xem trang | Không cho biết ý định | Tỷ lệ chuyển đổi sang hành động trả tiền |
| Doanh thu tăng nhờ giảm giá/khuyến mãi | Mua khách chưa chắc có giá trị | Biên đóng góp/khách; LTV so với CAC |
| Lượt thích | Không liên quan đến tiền | Tỷ lệ khách quay lại / giới thiệu |

**Cohort (nhóm theo thời điểm bắt đầu)** là công cụ trung tâm vì nó **tách hiệu ứng của thay đổi khỏi hiệu ứng của "khách cũ nhiều dần"**. Ví dụ giả lập dưới (seed 2011), cùng dữ liệu nhìn hai cách:

```python
import numpy as np, pandas as pd

# (1) Cohort retention theo thang, du lieu gia lap seed 2011
rng = np.random.default_rng(2011)
base = np.array([1, .45, .30, .24, .21, .20])      # retention nen (gia dinh)
spec = [(100, 1.0), (130, 1.0), (160, 1.15), (200, 1.3)]   # (quy mo, he so cai thien)
rows = []
for i, (size, mult) in enumerate(spec):
    r = [1.0] + [rng.binomial(size, min(1, base[t] * mult)) / size for t in range(1, 6)]
    rows.append([f"T{i+1}", size] + [round(v, 2) for v in r])
df = pd.DataFrame(rows, columns=["cohort", "size"] + [f"m{t}" for t in range(6)])
print(df.to_string(index=False))
cum = np.cumsum([s for s, _ in spec])
print("dang ky luy ke (vanity):", cum.tolist())
# nguoi dung con hoat dong o cuoi thang T4: cohort i da o tuoi (3-i) thang
active = sum(round(s * df.loc[i, f"m{3-i}"]) for i, (s, _) in enumerate(spec))
print("con hoat dong cuoi T4 (uoc):", active, "/", int(cum[-1]), "=", round(active / cum[-1], 3))
```

Kết quả (đã chạy; $m_t$ = tỷ lệ cohort còn hoạt động sau $t$ tháng; bảng đủ 6 tháng cho **mọi** cohort chỉ để minh họa):

| Cohort | Quy mô | m0 | m1 | m2 | m3 | m4 | m5 |
|--------|--------|----|----|----|----|----|----|
| T1 | 100 | 1,00 | 0,49 | 0,32 | 0,21 | 0,23 | 0,19 |
| T2 | 130 | 1,00 | 0,42 | 0,32 | 0,23 | 0,26 | 0,24 |
| T3 | 160 | 1,00 | 0,51 | 0,39 | 0,26 | 0,25 | 0,28 |
| T4 | 200 | 1,00 | 0,56 | 0,46 | 0,32 | 0,28 | 0,25 |

**Cách đọc**: (a) **Chỉ số hư danh**: tổng đăng ký luỹ kế 100 → 230 → 390 → **590**: "tăng 490%!" (b) **Chỉ số hành động**: retention sau 3 tháng của các cohort T1 → T4 là **21% → 23% → 26% → 32%**, tức sản phẩm *thực sự* giữ chân tốt hơn sau mỗi vòng cải tiến - đây là bằng chứng *học được*. (c) Trong 590 người đã đăng ký, chỉ khoảng **345 (58,5%)** còn hoạt động ở cuối tháng T4 theo ước tính trên. (d) Retention giữa các cohort dao động do mẫu nhỏ (nhiễu nhị thức: cohort 100 người có sai số chuẩn $\approx 4{,}1$ điểm % khi $p = 0{,}21$), nên chênh 21% → 23% **chưa chắc** là cải thiện - nhưng xu hướng đồng hướng qua 4 cohort đáng tin hơn. **Hạn chế cần nhớ**: đội thường đồng thời đổi nhiều thứ nên khó quy cho nguyên nhân nào; muốn kết luận *nhân quả* phải dùng thí nghiệm A/B ([`08-ab-testing.md`](../10-data-analytics-and-business-intelligence/08-ab-testing.md)).

### 2.5. Lô nhỏ (small batches) và vì sao "nhỏ" nhanh hơn

**Ví dụ kinh điển của Ries** (trong sách): gấp 100 thư, nhét phong bì, dán, dán tem. Cách 1: làm từng *bước* cho cả 100 (lô lớn). Cách 2: hoàn thành từng *phong bì* (lô nhỏ, luồng một sản phẩm). Mô hình đơn giản (mỗi thao tác 10 giây, 4 bước, 100 phong bì; giả định minh họa, đã tính bằng mã):

```python
t, n, s = 10, 100, 4
print("lo lon: phong dau hoan chinh sau", (s - 1) * n * t + t, "giay; lo nho:", s * t, "giay; tong thoi gian:", n * s * t)
```

Kết quả: lô lớn - phong bì **đầu tiên** hoàn chỉnh sau **3.010 giây**; lô nhỏ - sau **40 giây**; tổng thời gian *như nhau* (4.000 giây). Nhưng giá trị nằm ở **phản hồi**: nếu thư không vừa phong bì (lỗi phát hiện ở bước 2), lô lớn phải **làm lại 100 thư**, lô nhỏ chỉ **1**. Ries lập luận lô nhỏ còn nhanh hơn thực tế nhờ giảm tồn đọng và chi phí chuyển việc; mô hình trên **chỉ nói về tốc độ nhận phản hồi**, không phải toàn bộ.

**Áp dụng cho startup**: phát hành tính năng nhỏ, thử một đoạn thực đơn mới tại một quầy, bán gói thử cho 10 khách, thay vì "ra mắt lớn". **Hạn chế**: có chi phí cố định cho mỗi lô (thiết lập, tuyển khách thử); lô quá nhỏ cho mẫu không đủ kết luận (2.3).

**Công cụ Toyota được Ries nhắc**: **5 lần hỏi tại sao** (truy nguyên nhân gốc của lỗi, đừng sửa triệu chứng), **andon** (dừng lại ngay khi có lỗi chứ không đẩy tiếp), **kaizen** (cải tiến liên tục).

### 2.6. Ba động cơ tăng trưởng (engines of growth)

**Vấn đề**: nhiều startup có "sản phẩm tốt" nhưng không biết **cơ chế** nào kéo khách mới. Ries phân ba động cơ; mỗi động cơ có **một chỉ số cốt lõi** cần theo dõi (không nên theo cả ba cùng lúc ở giai đoạn đầu). Chi tiết chiến thuật tăng trưởng xem file 06 và [`2-marketing-management/05-digital-marketing-growth-hacking.md`](../2-marketing-management/05-digital-marketing-growth-hacking.md).

| Động cơ | Cơ chế | Chỉ số cốt lõi | Công thức |
|---------|--------|----------------|-----------|
| **Lan truyền (viral)** | Khách hiện hữu kéo khách mới như hệ quả của việc dùng | **Hệ số lan truyền $K$** | $K = i \times c$ ($i$ = số lời mời mỗi khách gửi, $c$ = tỷ lệ chuyển đổi lời mời); nếu $K<1$: tổng khách $= \dfrac{\text{hạt giống}}{1-K}$ |
| **Bám dính (sticky)** | Giữ khách lâu, tăng trưởng nhờ thu hút > rời bỏ | **Tỷ lệ thu hút - tỷ lệ rời bỏ** | Tăng trưởng ròng $= a - r$ (theo kỳ) |
| **Trả phí (paid)** | Mua khách bằng quảng cáo/bán hàng; lãi nhờ LTV > CAC | **LTV/CAC, thời gian hoàn vốn CAC** | $\text{LTV}=\dfrac{\text{ARPU}\times \text{GM}}{\text{churn}}$ |

Mã tính (đã chạy):

```python
print("--- viral: K = i*c, khuech dai = 1/(1-K) neu K<1")
for i, c in ((5, .10), (3, .20), (2, .45), (4, .30)):
    K = i * c
    print(i, c, round(K, 2), round(1 / (1 - K), 2) if K < 1 else "vuot 1")
print("--- sticky: tang rong = ty le thu hut - ty le roi bo")
for acq, ch in ((.12, .08), (.08, .10), (.15, .15)):
    print(acq, ch, round(acq - ch, 3))
arpu, gm, churn, cac = 120_000, 0.55, 0.08, 350_000
ltv = arpu * gm / churn
print("LTV", ltv, "LTV/CAC", round(ltv / cac, 2), "hoan von (thang)", round(cac / (arpu * gm), 2))
```

| Kịch bản (giả định minh họa) | Kết quả | Diễn giải |
|------------------------------|---------|-----------|
| Viral: $i=5, c=10\%$ | $K=0{,}5$; hệ số khuếch đại **2,0** | Mỗi 100 hạt giống → 200 khách; không tự chạy được |
| Viral: $i=3, c=20\%$ | $K=0{,}6$; **2,5** | Lan truyền là *bộ khuếch đại*, không thay kênh chính |
| Viral: $i=2, c=45\%$ | $K=0{,}9$; **10,0** | Rất nhạy: $K$ từ 0,5 lên 0,9 làm khuếch đại gấp 5 lần; $K\ge1$ mới tự tăng bền (hiếm thực tế) |
| Sticky: thu hút 12%/tháng, rời 8% | Tăng ròng **+4%** | Tăng trưởng nhờ giữ chân; nếu rời > thu hút (8% so với 10%) → **-2%**: "xô thủng" |
| Paid: ARPU 120.000đ, biên gộp 55%, churn 8%, CAC 350.000đ | LTV **825.000đ**; LTV/CAC **2,36**; hoàn vốn **5,3 tháng** | Dưới ngưỡng "3" thường dùng, cần kéo CAC xuống hoặc giữ chân tốt hơn (xem CLV ở [`03-customer-life-time-value.md`](../2-marketing-management/03-customer-life-time-value.md)) |

**Lưu ý**: ngưỡng "LTV/CAC ≥ 3" là **kinh nghiệm phổ biến, không phải định luật**; phụ thuộc vốn, tốc độ tăng, biên và độ chắc của ước tính churn (xem 3.4: churn ước tính từ mẫu nhỏ làm LTV dao động rất rộng).

### 2.7. Pivot hay Persevere: quyết định có cấu trúc

**Vấn đề**: nếu kết quả không đạt ngưỡng thì ta *đổi hướng* hay *kiên trì thêm*? Hai sai lầm: chuyển hướng quá sớm (bỏ lỡ chiến thắng chậm), kiên trì quá lâu (rơi vào **"vùng người sống dở chết dở"** - *land of the living dead*: có doanh thu nhỏ nhưng không tăng, đốt vốn từ từ). Danh mục 10 kiểu pivot và quy trình chi tiết ở file [`07-pivot.md`](./07-pivot.md); ở đây chỉ nêu **khung ra quyết định**:

| Dấu hiệu | Gợi ý | Điều kiện kiểm |
|----------|-------|----------------|
| Chỉ số chính tiến gần ngưỡng sau mỗi vòng, các cohort mới tốt hơn | **Persevere** + tiếp tục tinh chỉnh | Xu hướng xác nhận qua ≥ 3 cohort, không chỉ 1 điểm |
| Nhiều vòng cải tiến mà chỉ số "kẹt" ở ngưỡng thấp | **Cân nhắc pivot** | Đã thử các biến thể *khác nhau về bản chất*, không chỉ chỉnh màu/nút |
| Học được khách *khác* hoặc vấn đề *khác* với giả định | **Pivot** (đổi phân khúc/vấn đề) | Có dữ liệu cho hướng mới, không chỉ "cảm giác" |
| Giá trị có, nhưng CAC vượt xa LTV và không giảm được | Pivot kênh/mô hình thu | Đã thử ≥ 2 kênh |

**Nhịp họp**: nhiều đội dùng họp pivot-persevere định kỳ (vd mỗi 4-8 tuần) với **ba câu hỏi**: giả thuyết nào đã được xác nhận/bác bỏ? Chỉ số nào đã di chuyển so với baseline? Nếu cứ tiếp tục như hiện tại, ta kỳ vọng gì ở kỳ sau? **Cam kết trước**: "nếu đến ngày X, chỉ số Y chưa vượt Z thì chúng ta chuyển hướng" - ghi lại để giảm thiên lệch chi phí chìm.

### 2.8. Phê bình và giới hạn của Lean Startup (đọc kỹ: không thần thánh hóa)

Lean Startup rất phổ biến, nhưng **bằng chứng nghiên cứu về hiệu quả còn hạn chế** và nhiều điều kiện áp dụng. Bảng bằng chứng ủng hộ/phản biện:

| Chủ đề | Ủng hộ | Phản biện / giới hạn |
|--------|--------|----------------------|
| **Bằng chứng thực nghiệm** | Camuffo, Cordova, Gambardella, Spina (*Management Science*, 2020): thử nghiệm ngẫu nhiên có đối chứng trên khoảng 116 startup Ý (Milan), nhóm được huấn luyện "tiếp cận khoa học" (giả thuyết - thực nghiệm) có kết quả doanh thu tốt hơn và **bỏ ý tưởng không khả thi sớm hơn / chuyển hướng nhiều hơn**; nghiên cứu mở rộng (SMJ, 2024) | Mẫu nhỏ, một quốc gia, đối tượng là startup tự nguyện tham gia khóa; chương trình là "tiếp cận khoa học" gần Lean nhưng **không đồng nhất** với toàn bộ sách của Ries; hiệu ứng khác nhau theo nhóm; **cần đối chiếu số liệu chi tiết với bài gốc** (tôi chưa đọc toàn văn bài đăng) |
| **Giả thuyết lý thuyết** | Hợp với lập luận kiểm chứng bằng bằng chứng | Một số học giả (vd Felin, Gambardella, Stern, Zenger, "Lean startup and the business model: experimentation revisited", *Long Range Planning*, 2020 - cần đối chiếu) cho rằng thực nghiệm *không thay* lý thuyết: không có giả thuyết giá trị tốt (một "lý thuyết" về thị trường) thì thử nghiệm ngẫu nhiên A/B chỉ tối ưu cục bộ |
| **Rủi ro học sai (mẫu nhỏ)** | Giúp đưa quyết định về bằng chứng | Mẫu 10-30 khách cho CI rất rộng (2.3, 3.4); kết luận "học được" có thể là **nhiễu**; thiên lệch người đáp (khách thân quen, người dễ tính) |
| **MVP và thương hiệu** | Rẻ, nhanh | "Sản phẩm xấu" có thể làm hỏng uy tín với khách khó tính; nhiều thị trường (ẩm thực, hàng tiêu dùng, tài chính) coi trọng chất lượng ngay từ đầu |
| **Ngành chi phí sai lầm cao** | - | **Y tế/thiết bị y tế, dược, hàng không, tài chính, B2B ít khách (vài chục khách toàn thị trường), phần cứng sản xuất hàng loạt (tooling lớn)** không thể "ra mắt rồi sửa"; thử nghiệm phải theo luật an toàn/chứng nhận |
| **Hiệu ứng mạng** | Có thể thử nhỏ | Khi giá trị phụ thuộc quy mô người dùng (mạng xã hội, sàn), MVP nhỏ có thể *không thấy* giá trị thật vì chưa đủ "khối lượng tới hạn" |
| **Mô hình hóa tổ chức lớn** | Cố vấn Ries tham gia các chương trình lean trong tổ chức lớn (vd GE FastWorks - cần đối chiếu) | Dễ thành "kịch lean" (*lean theater*): dùng từ ngữ lean nhưng vẫn kế hoạch cứng và KPI cũ; xung đột với quy trình duyệt ngân sách |
| **Thiên lệch người sống sót** | Câu chuyện Dropbox, Zappos kể lại rất thuyết phục | Số startup dùng lean mà thất bại ít được kể; câu chuyện thường được *dựng lại sau khi thành công* |
| **Tầm nhìn dài hạn** | - | Tối ưu theo phản hồi khách có thể bỏ lỡ đột phá cần "tầm nhìn" (khách chưa biết mình muốn gì); xem [`10-disruptive-innovation.md`](./10-disruptive-innovation.md) và Blue Ocean ở 1-strategic |

**Kết luận thực tế**: coi Lean Startup là **bộ công cụ ra quyết định dưới bất định khi chi phí thử nhỏ**, không phải công thức chắc chắn thành công. Dùng khi *rủi ro chính là thị trường* (khách có cần không), không dùng khi *rủi ro chính là kỹ thuật/an toàn/pháp lý*.

### 2.9. Các sai lầm điển hình

| Sai lầm | Biểu hiện | Cách tránh |
|---------|-----------|------------|
| Hiểu "MVP = sản phẩm kém chất lượng" | Ra mắt thứ chưa đủ cho khách trải nghiệm giá trị | MVP phải **đủ để đo giả thuyết**, không phải bản nháp cẩu thả (file 04) |
| Hỏi ý kiến người quen | Khen cho dễ chịu | Hỏi hành vi quá khứ; tìm người *chưa quen* |
| Đo lời nói thay hành vi | "Em thích lắm" | Đặt cọc, bán trước, thấy họ dùng thật |
| Không đặt ngưỡng trước | Diễn giải kết quả theo ý | Thẻ thử nghiệm, ghi ngưỡng trước khi chạy |
| Mẫu quá nhỏ rồi kết luận mạnh | "Có 3/5 người thích → 60%" | Dùng khoảng tin cậy, cỡ mẫu (2.3) |
| Theo chỉ số hư danh | Khoe tổng đăng ký | Cohort, retention, LTV/CAC |
| Pivot theo cảm xúc | Đổi hướng sau 1 tuần buồn | Quy tắc cam kết trước, họp định kỳ |
| "Thử mãi" không cam kết | Vòng lặp vô tận | Hạn chót, ngân sách tối đa cho mỗi hướng |
| Bỏ qua pháp lý, dữ liệu cá nhân | Thu SĐT/ảnh không xin phép | 2.10 |

### 2.10. Pháp lý và dữ liệu khi thử nghiệm tại Việt Nam (không phải tư vấn pháp lý; cần đối chiếu văn bản hiện hành)

- **Dữ liệu cá nhân của khách trong phỏng vấn/trang đích/smoke test**: thu thập SĐT, email, ghi âm phỏng vấn cần có **mục đích rõ và sự đồng ý** theo quy định hiện hành về bảo vệ dữ liệu cá nhân (Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP theo tài liệu của thư mục này; xem [`9-business-law-and-ethics/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md); **cần đối chiếu văn bản hiện hành**).
- **Đặt cọc/bán trước**: nếu thu tiền trước mà chưa giao được, cần có chính sách hoàn tiền rõ, mô tả trung thực sản phẩm (quy định về quảng cáo và bảo vệ quyền lợi người tiêu dùng; **cần đối chiếu**). "Smoke test" quảng cáo sản phẩm chưa tồn tại cần ghi rõ là "đăng ký quan tâm/đặt trước", tránh gây hiểu nhầm.
- **Hình thức pháp lý để thử nghiệm**: có thể thử qua hộ kinh doanh/cá nhân ở quy mô nhỏ hoặc thành lập doanh nghiệp tùy thuộc doanh thu, thuế, loại hình (xem [`9-business-law-and-ethics/02-corporate-law.md`](../9-business-law-and-ethics/02-corporate-law.md) và [`quan-tri-doanh-nghiep-vua-va-nho.md`](../quan-tri-doanh-nghiep-vua-va-nho.md)).
- **Hỗ trợ doanh nghiệp khởi nghiệp sáng tạo**: Luật Hỗ trợ doanh nghiệp nhỏ và vừa 04/2017/QH14 (hiệu lực 01/01/2018) có khái niệm "doanh nghiệp nhỏ và vừa khởi nghiệp sáng tạo" và Nghị định 80/2021/NĐ-CP hướng dẫn; **đã có dự thảo luật sửa đổi** (các nguồn báo chí/tờ trình ghi hiệu lực dự kiến **1/7/2027**, tên gọi và số hiệu cuối cùng **có thể khác**). Nội dung và mức ưu đãi cụ thể **chưa được kiểm chứng ở đây - cần đối chiếu văn bản hiện hành** trước khi hưởng ưu đãi hay gọi vốn dựa vào chúng (chi tiết file [`08-startup-funding.md`](./08-startup-funding.md)).

---

## III. Case Studies thực tế

> **Quy ước**: số liệu công khai kèm nguồn và mức kiểm chứng; ví dụ "giả định minh họa" là số tự thiết kế, tái lập được bằng mã ở mục II và 3.4. Mọi diễn giải "lean" về các công ty thật là **cách đọc của tài liệu này**, không phải tuyên bố của chính các công ty.

### 3.1. Case study thành công (có phản biện): Dropbox và video demo (2007-2008)

#### Bối cảnh
**Drew Houston** (đồng sáng lập, cùng Arash Ferdowsi) làm Dropbox từ 2007: dịch vụ đồng bộ tệp giữa các máy. Rủi ro lớn: sản phẩm cần tích hợp sâu vào hệ điều hành và nền tảng tệp - **xây tốn kém, nhưng khách có thật sự muốn không?** Houston kể (bài báo TechCrunch 19/10/2011 và các bài phỏng vấn về giai đoạn đầu) rằng thay vì chờ sản phẩm hoàn chỉnh, nhóm làm **một video demo ngắn** minh họa cách dùng; video được đăng lên **Digg vào khoảng 3/2008**, trong giai đoạn beta riêng tư, với một số "Easter egg" dành cho người dùng Digg.

#### Dữ liệu công khai (đã tra; nguồn là lời kể của người sáng lập và báo chí, không phải dữ liệu kiểm toán)
- Danh sách chờ beta tăng **từ khoảng 5.000 lên khoảng 75.000 chỉ trong một đêm** (nhiều nguồn: TechCrunch 2011; các bài kể lại - **một số bài làm tròn "trong khoảng một ngày"**).
- Houston kỳ vọng tối đa khoảng 15.000 đăng ký (theo lời kể được nhắc lại trong các bài).
- Một số bài viết sau này gọi đây là "demo giả" (*fake*); **tài liệu này không dùng cách gọi đó** vì nguồn gốc nói là demo của sản phẩm còn sơ khai, nhưng vẫn là *một sản phẩm thử, chưa phải trải nghiệm đầy đủ*.

#### Phân tích từng bước
1. **Giả thuyết rủi ro nhất**: "người dùng quan tâm đến việc đồng bộ tệp liền mạch đủ để đăng ký chờ dùng thử". Chỉ số: **số đăng ký danh sách chờ** (hành vi rất rẻ, thuộc *smoke test* ở bậc 2 của 2.3).
2. **Tăng trưởng đo được**: $75.000/5.000 = 15$ lần (tăng 1.400%); so với kỳ vọng $15.000/5.000 = 3$ lần: **thực tế gấp 5 lần kỳ vọng** ($75.000/15.000$). Đây là **tín hiệu cầu**, chưa phải tín hiệu *doanh thu*.
3. **Chi phí học rất thấp**: video + một bài đăng thay vì xây trọn hệ thống đồng bộ; **vòng Build-Measure-Learn** gói gọn trong ngày. Tính "lô nhỏ": nếu giả thuyết sai, chi phí mất chỉ là vài tuần công.
4. **Điều không được chứng minh** (nghĩa là phản biện):
   - Người đăng ký là **cộng đồng Digg (kỹ thuật, thích dùng thử)**, không đại diện cho "khách trả tiền đại trà": đây là nhóm *early adopter*, có thể chưa nói được gì về nhu cầu của số đông.
   - **Ngưỡng không được đặt trước công khai**; việc "gấp 5 lần kỳ vọng" là diễn giải sau khi biết kết quả (dù kỳ vọng được kể là có trước).
   - Từ **đăng ký chờ** đến **trả tiền và giữ chân** còn nhiều bước (kích hoạt, giữ chân, chuyển đổi sang gói trả phí - xem [`05-product-market-fit.md`](./05-product-market-fit.md)); câu chuyện thường được kể mà bỏ qua **kỹ thuật khó** và **tăng trưởng nhờ giới thiệu** (chương trình tặng dung lượng) sau này.
   - **Thiên lệch người sống sót**: nhiều video demo khác không đạt kết quả như vậy và không được kể.
5. **Tín hiệu có thể tái lập** (cho SME): một clip/demo/ảnh mockup kèm *một hành động đo được* (đăng ký, đặt cọc) là cách kiểm cầu **không cần sản phẩm**.

#### Diễn giải kinh doanh
Dropbox dùng **video như một MVP** để *kiểm cầu trước khi xây*, giảm rủi ro cho phần đắt nhất (kỹ thuật). Giá trị nằm ở việc **học nhanh và rẻ**, không phải ở chuyện "75.000 người" tự nó là doanh thu.

#### Bài học và hành động
1. Với sản phẩm khó/đắt xây, **trình diễn trước để đo cầu**.
2. Luôn tách **tín hiệu quan tâm** (đăng ký) khỏi **tín hiệu giá trị** (giữ chân, trả tiền).
3. Đặt ngưỡng *trước* khi đăng bài; ghi rõ nhóm khán giả là ai.

### 3.2. Case study thất bại: Juicero (2013-2017) - xây lớn, thử muộn

#### Bối cảnh
**Juicero** (San Francisco) bán **máy ép nước trái cây kết nối Internet** dùng "gói rau củ" (produce pack) đặt riêng; ra thị trường **3/2016** với giá **699 USD**, sau đó hạ xuống **400 USD** (1/2017). Công ty huy động khoảng **120 triệu USD** từ các quỹ lớn (theo Axios và báo chí). **Tháng 4/2017**, Bloomberg thử nghiệm và báo cáo rằng **bóp tay** gói cho lượng nước **gần như bằng** dùng máy; công ty gây tranh cãi, tuyên bố ngừng hoạt động **đầu 9/2017** (Fortune 1/9/2017), hoàn tiền trong 90 ngày. Công ty cho biết đã bán hơn **1 triệu** gói.

#### Dữ liệu công khai (đã tra)
| Mục | Giá trị / nguồn |
|-----|-----------------|
| Vốn huy động | ~120 triệu USD (Axios 2017) |
| Giá máy | 699 USD (2016) → 400 USD (1/2017) |
| Sự kiện then chốt | Bloomberg thử bóp tay gói (4/2017); ngừng hoạt động đầu 9/2017 |
| Gói đã bán (công ty nêu) | > 1 triệu |
| Lưu ý | Chi tiết doanh thu, số máy bán, chi phí sản xuất **không được công bố đầy đủ** - không suy diễn |

#### Phân tích từng bước (dưới góc độ Lean Startup; đây là diễn giải, thông tin nội bộ không công khai)
1. **Giả thuyết giá trị gốc**: "một nhóm khách giàu và bận sẵn sàng trả 400-700 USD cho máy + mua gói đều đặn vì máy ép tạo trải nghiệm vượt trội". Giả thuyết **phần cứng** *quan trọng nhất* (máy có đáng giá không so với bóp tay) có thể được **kiểm bằng thủ công** (một người ép gói trước mặt khách, so với nước ép gói bóp tay) với chi phí rất nhỏ - **cấu trúc điển hình của concierge test**.
2. **Mối quan hệ thử - xây**: Juicero **đầu tư lớn vào kỹ thuật và công nghiệp thiết kế** (máy ép cơ khí phức tạp) *trước* khi kiểm giả thuyết "máy có thực sự cần thiết". Đây là **"lô lớn" đúng nghĩa** (2.5): sai sót lộ ra sau khi đã đúc khuôn, sản xuất, huy động vốn.
3. **Phép tính cơ hội (giả định minh họa)**: nếu mỗi thực nghiệm concierge/smoke test tốn khoảng 20.000 USD, thì $120.000.000/20.000 = 6.000$ thực nghiệm - nghĩa là, nếu giả thuyết có sai, có thể bác bỏ nó **hàng nghìn lần rẻ hơn** so với xây thật. (Chỉ để thấy bất đối xứng chi phí, **không phải** ước lượng chi phí thật của Juicero.)
4. **Phản biện công bằng**: (a) nhiều sản phẩm phần cứng *không thể* thử thủ công như phần mềm (2.8); (b) việc Bloomberg bóp tay gói là *một* thử nghiệm không có kiểm soát (một đội báo chí, không đại diện kết quả mọi gói), dù thông điệp truyền thông gây thiệt hại lớn; (c) cái chết của công ty còn do giá cao, mô hình gói, cạnh tranh, và quyết định vốn - **không quy cho một nguyên nhân duy nhất**.
5. **Nhìn như "pivot không đúng nghĩa"**: giảm giá từ 699 xuống 400 USD là thay đổi **giá** chứ không thay đổi **giả thuyết giá trị**; nếu giả thuyết giá trị yếu, chỉnh giá chỉ kéo dài thời gian.

#### Diễn giải kinh doanh
Bài học Lean phổ biến: **kiểm giả thuyết rủi ro nhất trước khi đầu tư vào phần tốn kém nhất.** Ở Juicero, phần tốn kém (máy) lại *không phải* phần tạo giá trị khác biệt theo cảm nhận của công chúng; "khách cần nước ép tiện lợi" khác "khách cần máy tinh vi".

#### Bài học và hành động
1. Liệt kê giả thuyết, xếp **rủi ro cao nhất + chi phí kiểm thấp nhất** đứng đầu.
2. Với phần cứng, dùng *mock-up, bản in 3D, bán trước* thay vì xây dây chuyền.
3. Đừng sửa giá khi vấn đề là giá trị.
4. Thận trọng khi "nội dung sau khi thất bại" kể dễ dàng; ở thời điểm quyết định, nhiều đội không biết giả thuyết nào sẽ sai.

### 3.3. Case study Việt Nam công khai: Tiki - bắt đầu từ ngách sách tiếng Anh (2010) (diễn giải, không phải tuyên bố của Tiki)

#### Bối cảnh (nguồn báo chí; cần đối chiếu)
**Trần Ngọc Thái Sơn** thành lập công ty và website Tiki.vn vào **3/2010** (Tuổi Trẻ, CafeF, Báo Đầu Tư), với vốn ban đầu khoảng **5.000 USD** tiết kiệm, kho đặt tại nhà để xe của gia đình, bán **sách tiếng Anh** trực tuyến - một ngách mà nhiều nhà sách online khi ấy hoạt động cầm chừng. Giai đoạn 2011-2012 mở rộng sang nhiều ngành hàng; theo một số nguồn, đến **4/2017** chuyển sang mô hình sàn (marketplace). Nhà đầu tư về sau gồm các quỹ Nhật Bản và VNG (theo báo chí). **Lưu ý**: số liệu doanh thu, tỷ lệ lặp lại, CAC thời kỳ đầu **không công khai**; phần dưới là **khung phân tích lean**, không phải dữ liệu của Tiki.

#### Dữ liệu công khai (đã tra) và giới hạn
| Mục | Giá trị | Mức kiểm chứng |
|-----|---------|----------------|
| Năm thành lập | 3/2010 | Nhiều báo; cần đối chiếu hồ sơ |
| Vốn ban đầu | ~5.000 USD | Phỏng vấn/báo chí; chưa phải hồ sơ pháp lý |
| Sản phẩm đầu | Sách tiếng Anh | Nhiều nguồn nhất quán |
| Mở rộng danh mục | 2011-2012 | Báo chí |
| Chuyển sang marketplace | 4/2017 | Một nguồn thương mại; cần đối chiếu |

#### Phân tích từng bước (khung lean áp dụng được - các số trong bảng dưới là giả định minh họa)
1. **Giả thuyết giá trị**: "một nhóm người Việt (sinh viên, nhân viên văn phòng đọc tiếng Anh) sẵn sàng đặt mua sách trên mạng và chờ giao, với tin cậy vào dịch vụ".
2. **Giả thuyết tăng trưởng**: "người đã mua sẽ mua lại và giới thiệu".
3. **Ngách hẹp là một dạng "lô nhỏ"**: chỉ vài trăm đầu sách, nguồn nhập và vận hành tự quản, vòng phản hồi về tồn kho, giao hàng, trả hàng nhanh. Lợi thế: **sửa quy trình khi quy mô còn nhỏ**.
4. **Kiểm ở mỗi bước**: (giả định minh họa) có thể đặt ngưỡng: tỷ lệ khách mua lại trong 90 ngày ≥ 25%; tỷ lệ giao thành công ≥ 95%; chi phí thu khách ≤ 30% biên đóng góp trong lần mua đầu. Nếu đạt, **mở rộng ngành hàng kế cận**; nếu không, sửa vận hành trước khi mở rộng.
5. **Giới hạn của việc đọc lean**: sự phát triển của Tiki còn nhờ **vốn đầu tư lớn**, thị trường thương mại điện tử Việt Nam tăng nhanh, đối thủ như Lazada, Shopee, và quyết định chiến lược lớn (logistics, TikiNOW). Việc quy kết thành công cho "lean" sẽ **quá giản lược**.

#### Diễn giải kinh doanh
Điều *đáng học* từ ngách sách: **đi hẹp trước, học điều kiện vận hành (giao hàng, thanh toán, uy tín) ở quy mô nhỏ, rồi mở rộng** - tương thích với Customer Development (Validation trước Creation). Nhưng **sau khi vượt qua giai đoạn tìm kiếm, doanh nghiệp chuyển sang tăng trưởng quy mô lớn**, nơi các công cụ khác (vốn, vận hành, M&A) quan trọng hơn Lean Startup (xem [`08-startup-funding.md`](./08-startup-funding.md)).

#### Bài học và hành động
1. Chọn một ngách đủ hẹp để *kiểm soát được toàn bộ trải nghiệm*.
2. Đo hành vi lặp lại, không chỉ đơn đầu tiên.
3. Phân biệt giai đoạn "tìm kiếm" và "mở rộng".

### 3.4. Case study SME/startup Việt Nam tự thiết kế: "Cơm Trưa Hải Châu" - kiểm thử mô hình cơm văn phòng đăng ký tuần (giả định minh họa)

> **Giả định minh họa**: tên, địa điểm, số liệu do tài liệu tự thiết kế để minh họa phương pháp; tất cả phép tính chạy bằng mã Python (seed không dùng - dữ liệu cố định ghi trong mã). **Không phải dữ liệu của doanh nghiệp thật; không phải tư vấn đầu tư.**

#### Bối cảnh
Chị Lan (chủ một bếp ăn nhỏ ở Hải Châu, Đà Nẵng) muốn mở **gói cơm trưa văn phòng đăng ký theo tuần** (giá 55.000đ/suất). Chi phí bếp cố định (thuê mặt bằng, 2 nhân sự, điện nước) khoảng **22 triệu đồng/tháng**. Chị chưa dám ký hợp đồng thuê bếp mới.

#### Bước 1 - Viết giả thuyết và ngưỡng (trước khi thử)
| Giả thuyết | Thực nghiệm | Chỉ số | Ngưỡng đặt trước |
|------------|-------------|--------|-------------------|
| H1 (vấn đề): nhân viên văn phòng chán đồ ăn trưa hiện tại, muốn bữa ổn định | Phỏng vấn 20 văn phòng/người đại diện | Số người *đang trả tiền* cho giải pháp thay thế và bất mãn | ≥ 8/20 (40%) |
| H2 (giá trị): họ chịu trả 55.000đ và quay lại | Pilot "concierge": nấu thủ công, giao tận nơi 8 tuần cho khách thử | Giữ chân 8 tuần (còn đặt ≥ 2 ngày/tuần) | ≥ 50% |
| H3 (kinh tế): mỗi khách có lãi | Tính biên đóng góp, churn, CAC | LTV/CAC | ≥ 3 (cận dưới còn ≥ 2) |
| H4 (tăng trưởng): đủ khách mới mỗi tháng để hòa vốn | Kênh Zalo + giới thiệu | CAC kênh trả phí; khách mới/tháng | CAC ≤ 450.000đ; 20 khách mới/tháng |

#### Bước 2 - Phỏng vấn (giả định kết quả: 9/20 đáp ứng ngưỡng H1)
Với $x=9, n=20$: tỷ lệ 45%, nhưng khoảng Wilson 95% rộng (khoảng [25,8%; 65,8%], tính tương tự mã 2.3.1). Chị Lan nhận **"qua vòng 1, nhưng chưa đủ"** vì đây là *lời nói* (bậc 1). Điều chỉnh: chuyển sang đo **hành vi trả tiền**.

#### Bước 3 - Pilot concierge: 24 khách, 6 văn phòng, 8 tuần (giả định)
Số khách còn hoạt động mỗi tuần: **24, 21, 19, 18, 17, 16, 15, 15, 14**. Chi phí pilot: tặng **2 suất miễn phí/khách** ($24\times2\times36.000 = 1.728.000$đ) + quảng cáo Zalo **1,2 triệu đồng**.

```python
import numpy as np
from math import ceil
from scipy import stats

def wilson(x, n, z=1.96):
    ph = x / n; d = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / d
    h = z * np.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / d
    return c - h, c + h

# Pilot 8 tuan: so khach con dat >=2 ngay/tuan (gia dinh minh hoa)
active = [24, 21, 19, 18, 17, 16, 15, 15, 14]
print("retention theo tuan:", [round(a / 24, 3) for a in active])
lo, hi = wilson(14, 24)
print("tuan 8: 14/24 =", round(14 / 24, 3), "Wilson95%", round(lo, 3), round(hi, 3),
      "| p(>50%) =", round(stats.binomtest(14, 24, 0.5, alternative="greater").pvalue, 3))

# Roi bo hang thang uoc tinh tu tuan 4 -> tuan 8 (17 -> 14)
lo2, hi2 = wilson(14, 17)
churn, c_lo, c_hi = 1 - 14 / 17, 1 - hi2, 1 - lo2
print("churn thang:", round(churn, 3), "CI", round(c_lo, 3), round(c_hi, 3))

# Unit economics moi suat an
price = 55_000
cogs = 22_000 + 3_000 + 6_000 + 5_000       # nguyen lieu, bao bi, nhan cong bep bien doi, giao
cm = price - cogs; cm_month = cm * 12        # gia dinh 12 suat/khach/thang
print("CM/suat", cm, f"({cm/price:.1%})", "CM/khach/thang", cm_month)

cac_pilot = (24 * 2 * cogs + 1_200_000) / 24           # 2 suat mien phi + 1,2 trieu quang cao
cac_owner = (24 * 2 * cogs + 1_200_000 + 40 * 60_000) / 24   # cong them 40 gio cong chu
print("CAC pilot", cac_pilot, "| co cong chu", cac_owner)
for name, c in (("tot (CI)", c_lo), ("diem", churn), ("xau (CI)", c_hi)):
    L = cm_month / c
    print(f"churn {c:.3f} [{name}]  LTV={L:,.0f}  LTV/CAC pilot={L/cac_pilot:.1f}  cong chu={L/cac_owner:.1f}  CAC 450k={L/450_000:.2f}")
print("churn toi da de LTV/CAC>=3 voi CAC 450k:", round(cm_month / (3 * 450_000), 4))

# Hoa von va mo phong dong khach (sticky)
F = 22_000_000
need = ceil(F / cm_month)
N, m = 0.0, 0
while N < need and m < 60:
    N = N * (1 - churn) + 20; m += 1             # 20 khach moi/thang (gia dinh)
print("khach hoa von:", need, "| dat sau", m, "thang (N=%.1f)" % N, "| tiem can on dinh", round(20 / churn, 1))
```

**Kết quả đã chạy và cách đọc từng bước**:

| Bước | Phép tính | Kết quả |
|------|-----------|---------|
| Retention tuần 8 | $14/24$ | **58,3%**; khoảng Wilson 95%: **[38,8%; 75,5%]**; $p$ kiểm định "> 50%" = **0,271** |
| Churn tháng (từ tuần 4 → 8) | $1 - 14/17$ | **17,6%**; khoảng tin cậy ≈ **[6,2%; 41,0%]** |
| Biên đóng góp mỗi suất | $55.000 - (22.000 + 3.000 + 6.000 + 5.000)$ | **19.000đ (34,5%)** |
| Biên đóng góp/khách/tháng (12 suất, giả định) | $19.000 \times 12$ | **228.000đ** |
| CAC pilot | $(48\times 36.000 + 1.200.000)/24$ | **122.000đ**; nếu tính 40 giờ công chủ (60.000đ/giờ): **222.000đ** |
| LTV (churn điểm) | $228.000 / 0{,}176$ | **1.292.000đ** |
| LTV/CAC | | pilot: **10,6**; có công chủ: **5,8**; **CAC kênh trả phí giả định 450.000đ: 2,87** |
| Cận biên churn để đạt LTV/CAC ≥ 3 ở CAC 450.000đ | $228.000/(3\times450.000)$ | **16,9%** (mà churn điểm 17,6% **vượt**) |
| Hòa vốn | $22.000.000/228.000$ | **≈ 97 khách** (96,5 làm tròn lên) |
| Mô phỏng khách (20 mới/tháng, churn 17,6%) | | **Đạt 97 khách sau tháng 10**; tiệm cận ổn định ≈ 113 khách |

**Chú thích tính toán**: $\text{LTV}=\dfrac{\text{biên đóng góp/tháng}}{\text{churn tháng}}$ (vòng đời kỳ vọng $1/\text{churn}$ tháng); mô phỏng $N_{t+1}=N_t(1-\text{churn})+20$. Giả định "12 suất/khách/tháng" và "20 khách mới/tháng" **chưa được pilot kiểm chứng đầy đủ**.

#### Bước 4 - Diễn giải kinh doanh
1. **Giữ chân đạt ngưỡng điểm nhưng không "chắc"**: 58,3% > 50%, nhưng khoảng tin cậy chạm 38,8% và $p = 0{,}27$ → **chưa đủ bằng chứng thống kê** rằng giữ chân thật sự trên 50%. Với 24 khách đó là điều bình thường; đừng ăn mừng (2.3).
2. **LTV/CAC phụ thuộc rất mạnh vào cách tính CAC và churn**: với CAC pilot (khách do chủ trực tiếp mời, tặng thử) là 10,6; nhưng khi phải mua khách bằng quảng cáo (450.000đ), tỷ lệ rơi xuống **2,87 (dưới ngưỡng 3)**. Hơn nữa, churn thật có thể từ 6% đến 41% (khoảng tin cậy rộng vì chỉ 17 khách làm gốc); ở cận xấu, LTV/CAC chỉ còn **1,23**. **Kết luận phải dùng khoảng, không dùng điểm.**
3. **Hòa vốn trong 10 tháng** chỉ khi có 20 khách mới mỗi tháng - giả thuyết tăng trưởng (H4) *chưa được kiểm*.
4. **Quyết định theo ngưỡng đặt trước**: H1 đạt (lời nói), H2 đạt điểm nhưng chưa đủ mạnh, H3 *không đạt ở kênh trả phí*, H4 chưa kiểm. → **Persevere có điều kiện**: *chưa* ký thuê bếp mới, chạy thêm **2 tháng "tinh chỉnh động cơ"** (tăng thêm khách thử lên ≥ 60, thử kênh giới thiệu, giảm churn bằng thực đơn xoay vòng/giảm tối thiểu số ngày).

#### Bước 5 - Quy tắc pivot cam kết trước (liên kết file 07)
- Nếu sau 2 tháng churn tháng **> 30%** hoặc CAC kênh trả phí **> 646.000đ** (khi churn giữ ở 17,6% thì LTV/CAC xuống dưới 2): **pivot** sang hướng B2B (cung cấp suất ăn theo hợp đồng cho công ty, ít khách nhưng giữ chân cao) hoặc phục vụ *sự kiện/họp* theo đơn đặt trước.
- Nếu churn ≤ 16,9% **và** CAC ≤ 450.000đ: ký thuê bếp mới theo lộ trình.

#### Bài học và hành động
1. **Đặt ngưỡng trước, báo cáo theo khoảng tin cậy.**
2. **Tách CAC "pilot" và CAC "kênh thật"** (đừng lấy khách quen làm đại diện).
3. **Ra quyết định theo tầng**: chưa ký cam kết lớn khi chưa vượt cả hai giả thuyết giá trị và tăng trưởng.
4. Không đưa kết quả pilot 24 khách như thể "thị trường đã xác nhận".

---

## IV. Ứng dụng cho SME

### 4.1. Khi nào Lean Startup hợp với SME truyền thống?

| Tình huống | Có hợp không? | Ghi chú |
|-----------|---------------|---------|
| Thêm sản phẩm/dòng món mới | **Rất hợp** | Thử 1-2 tuần ở một điểm bán |
| Mở kênh online (Zalo, TikTok Shop, Shopee) | **Hợp** | Thử ngân sách nhỏ, đo CAC/LTV |
| Mở chi nhánh thứ hai | **Hợp một phần** | Thử bằng quầy/pop-up trước khi ký thuê dài hạn |
| Thay đổi giá | **Hợp** (nên dùng A/B/ theo cửa hàng, file 08 A/B) | Cần đủ mẫu |
| Sản phẩm an toàn thực phẩm/y tế/dược | **Hạn chế** | Phải theo quy định an toàn, chứng nhận trước khi bán |
| Đầu tư sản xuất lớn (máy móc, khuôn) | **Không thay thế phân tích đầu tư** | Dùng NPV/IRR ([`3-financial-management`](../3-financial-management/)) |
| Doanh nghiệp đã ổn, đổi mới nhỏ | Hợp ở cấp dự án, đừng "lean hóa" toàn bộ | Tránh "kịch lean" |

### 4.2. Quy trình 6 bước cho chủ SME

```
 1. Liệt kê giả thuyết (Lean Canvas, 20 phút)
 2. Xếp hạng: rủi ro cao × chi phí kiểm thấp
 3. Viết Thẻ thử nghiệm (hành vi, ngưỡng trước, cỡ mẫu, hạn chót, ngân sách)
 4. Chạy bậc thấp nhất đủ để bác bỏ (phỏng vấn → smoke → đặt cọc → concierge)
 5. Ghi kết quả (cohort/khoảng tin cậy), họp pivot-persevere
 6. Quyết định: tiếp tục / chỉnh / đổi hướng (file 07); ghi bài học
```

### 4.3. Ví dụ ứng dụng nhanh cho SME Việt Nam (giả định minh họa)

| Ý tưởng | Giả thuyết rủi ro nhất | Thử nhỏ nhất | Ngưỡng ví dụ | Ngân sách ví dụ |
|---------|------------------------|--------------|--------------|-----------------|
| Quán cà phê bán thêm gói đồ uống đăng ký tháng | Khách trả trước 199.000đ/tháng | Bảng QR trên bàn + đặt cọc 50.000đ | ≥ 20 người/30 ngày | < 500.000đ |
| Shop online ra dòng sản phẩm mới | Khách chịu giá cao hơn 20% | Ảnh mẫu + bài quảng cáo, đo đặt trước | ≥ 3% nhấp-đặt | 1-2 triệu đồng |
| Xưởng may nhận đơn đồng phục theo mẫu mới | Công ty chịu đặt tối thiểu 50 bộ | Gửi mẫu + báo giá cho 15 công ty | ≥ 3 phản hồi tích cực + 1 đơn | Chi phí mẫu < 2 triệu |
| Quán phở bán gói giao hàng đông lạnh | Khách mua ăn ở nhà | Bán thử cuối tuần cho 30 người quen *và* 30 người lạ | Lặp mua ≥ 25% | < 3 triệu đồng |

### 4.4. Mối liên hệ với các chủ đề khác

- **Thấu cảm trước khi giả thuyết**: nếu chưa hiểu người dùng, dùng Design Thinking ([`02-design-thinking.md`](./02-design-thinking.md)) để định khung vấn đề, rồi Lean để *kiểm chứng*.
- **MVP nhỏ nhất**: [`04-mvp-minimum-viable-product.md`](./04-mvp-minimum-viable-product.md).
- **Khi nào "đã khớp thị trường"**: [`05-product-market-fit.md`](./05-product-market-fit.md) (ngưỡng như tỷ lệ "rất thất vọng nếu mất sản phẩm", retention phẳng).
- **Gọi vốn**: sau khi có bằng chứng validated learning; xem [`08-startup-funding.md`](./08-startup-funding.md).
- **Khác biệt với Effectuation**: Lean đi từ *giả thuyết về thị trường*; Effectuation đi từ *những gì mình có* và đối tác tự chọn ([`09-effectuation-theory.md`](./09-effectuation-theory.md)).

### 4.5. Common mistakes dành riêng cho SME

1. **Thử xong rồi không ghi chép** → lặp lỗi cũ; dùng bảng Thẻ thử nghiệm.
2. **Chủ làm mọi thứ, quên đo thời gian của mình** → CAC thật bị đánh giá thấp (xem 3.4: 122.000đ so với 222.000đ).
3. **Dùng khách thân làm mẫu** → thiên lệch.
4. **Khuyến mãi mạnh để "đạt ngưỡng"** → ngưỡng giả; hãy thử ở giá thật.
5. **Bỏ qua pháp lý/thuế khi thu tiền thử** → xem 2.10 và file 9-business-law-and-ethics.

---

## V. Tools & Templates

> Giá và tính năng **tham khảo, có thể thay đổi** - kiểm tra trang chính thức khi dùng; không có công cụ nào là bắt buộc.

| Mục đích | Công cụ | Ghi chú |
|----------|---------|---------|
| Lean Canvas | Giấy A3 + bút chì; **Canvanizer**, Miro, FigJam, Notion (mẫu) | Bản giấy đủ dùng |
| Phỏng vấn | Google Meet/Zalo + ghi âm (xin phép), bảng tính | Lưu trữ an toàn, xóa sau mục đích (2.10) |
| Landing page / smoke test | Google Forms, Carrd, Webflow, **trang bán hàng có sẵn trên Haravan/Sapo/KiotViet Online** | Ghi "đặt trước/đăng ký quan tâm" |
| Quảng cáo thử | Facebook/TikTok/Google Ads với ngân sách trần | Đặt trần ngân sách từ đầu |
| Phân tích cohort | Google Sheets/Excel; Metabase, PostHog, Mixpanel, GA4 | GA4 miễn phí; kiểm giới hạn hiện hành |
| A/B và dashboard | xem file 08 và 09 trong thư mục 10 | |
| Thanh toán đặt cọc | Chuyển khoản/QR (VietQR), ví điện tử | Cần hóa đơn/chứng từ đúng quy định |
| Quản lý thử nghiệm | Notion, Trello, Airtable | Thẻ thử nghiệm mẫu ở 2.3.2 |

**Template 1 - Thẻ thử nghiệm**: xem bảng ở 2.3.2.

**Template 2 - Bảng quyết định pivot/persevere**:

| Ngày | Giả thuyết | Chỉ số | Ngưỡng đặt trước | Kết quả (CI) | Quyết định | Hành động tiếp theo |
|------|-----------|--------|------------------|--------------|-----------|---------------------|
| | | | | | Persevere / Chỉnh / Pivot | |

**Template 3 - Bảng cohort (Google Sheets)** (công thức *chưa chạy thử trong tài liệu này*; kiểm tra khi dùng): hàng = tháng bắt đầu; cột = tháng tuổi; ô = số khách còn hoạt động / quy mô cohort (`=COUNTIFS(...) / quy_mô`).

**Template 4 - Kinh tế đơn vị sơ bộ**:

| Chỉ tiêu | Công thức | Ví dụ |
|----------|-----------|-------|
| Biên đóng góp/suất | giá - chi phí biến đổi | 19.000đ |
| LTV | biên/tháng ÷ churn | 1.292.000đ |
| CAC | tổng chi phí thu khách ÷ số khách mới | 122.000-450.000đ |
| LTV/CAC | | 2,87 - 10,6 |
| Hoàn vốn CAC (tháng) | CAC ÷ biên/tháng | 0,5 - 2,0 |
| Hòa vốn (số khách) | chi phí cố định ÷ biên/khách/tháng | 97 |

---

## VI. Bài tập thực hành

**Bài 1.** Một vấn đề được cho là gặp ở khoảng 15% khách mục tiêu. Bạn cần ít nhất bao nhiêu cuộc phỏng vấn độc lập để xác suất nghe thấy vấn đề ít nhất một lần đạt ≥ 95%? Với 5 cuộc, xác suất là bao nhiêu?

**Bài 2.** Smoke test đặt ngưỡng 5% đăng ký. Kết quả: 9/150 khách ghé trang để lại thông tin. Tỷ lệ quan sát là bao nhiêu? Kết luận gì? Thí nghiệm có đủ mạnh để phân biệt 5% và 8% không?

**Bài 3.** Tỷ lệ thu hút 10%/tháng, rời bỏ 6%/tháng. Tăng trưởng ròng bao nhiêu? Mất bao lâu để quy mô gấp đôi (giả định tỷ lệ cố định)? Quy mô 1.000 sau 12 tháng?

**Bài 4.** Dịch vụ đăng ký: ARPU 300.000đ/tháng, biên gộp 60%, churn 5%/tháng, CAC 2,5 triệu. Tính LTV, LTV/CAC và thời gian hoàn vốn CAC. Nên làm gì?

**Bài 5.** Mỗi người dùng gửi lời mời cho 4 người, 20% lời mời được chấp nhận. Tính $K$ và hệ số khuếch đại; với 1.000 hạt giống thì tổng khách là bao nhiêu? Có nên coi đây là động cơ tăng trưởng chính không?

**Bài 6 (tư duy).** Hãy chỉ ra **3 lý do** Lean Startup không phù hợp để một công ty phát triển thiết bị y tế dùng làm khung quyết định duy nhất, và đề xuất cách kết hợp với phương pháp khác.

**Bài 7 (tình huống).** Chủ một tiệm bánh thử gói đăng ký tuần cho 30 khách: sau 6 tuần còn 12 khách. Bạn nên báo cáo kết quả giữ chân như thế nào (điểm + khoảng)? Có kết luận được "trên 40%" không?

### Đáp án gợi ý

**Bài 1.** $n \ge \ln 0{,}05/\ln 0{,}85 = 18{,}43$ → **19 cuộc**. Với 5 cuộc: $1-0{,}85^5 = $ **55,6%**.

**Bài 2.** Tỷ lệ = $9/150 = $ **6,0%**; kiểm định nhị thức một phía so với 5%: $p \approx $ **0,336** → **chưa đủ bằng chứng** rằng trên 5%. Khoảng Wilson 95% = **[3,2%; 11,0%]**, trùm cả 5% và 8% → **không đủ mạnh** (150 < ~383 cần để phát hiện 8% với power 80%). Hành động: tăng mẫu hoặc dùng bậc thử cao hơn (đặt cọc).

**Bài 3.** Tăng ròng = $10\%-6\% = $ **4%/tháng**; thời gian gấp đôi $= \ln 2/\ln 1{,}04 \approx $ **17,7 tháng**; $1.000 \times 1{,}04^{12} \approx $ **1.601**.

**Bài 4.** LTV $= 300.000\times0{,}6/0{,}05 = $ **3.600.000đ**; LTV/CAC $= $ **1,44** (< 3); hoàn vốn $= 2.500.000/(300.000\times0{,}6) \approx $ **13,9 tháng**. Nên giảm CAC (kênh rẻ hơn/giới thiệu), tăng giữ chân hoặc tăng giá trước khi tăng chi quảng cáo.

**Bài 5.** $K = 4\times0{,}2 = $ **0,8**; khuếch đại $1/(1-0{,}8) = $ **5,0**; tổng $\approx 5.000$ khách. $K<1$ nên **không tự duy trì**: là bộ khuếch đại, không phải động cơ tăng trưởng duy nhất.

**Bài 6.** Gợi ý: (1) không thể "ra mắt rồi sửa" vì an toàn bệnh nhân; (2) yêu cầu chứng nhận/quy định, thử nghiệm lâm sàng đạo đức; (3) vòng lặp dài, chi phí sản xuất khuôn/tooling lớn, ít khách (bệnh viện) mẫu nhỏ. Kết hợp: dùng Lean cho **thử nghiệm giá trị với bác sĩ/bệnh viện (phỏng vấn, mô phỏng)**, và dùng quy trình **kiểm soát thiết kế/quản lý rủi ro** theo chuẩn ngành cho phần kỹ thuật và an toàn.

**Bài 7.** Điểm: $12/30 = $ **40%**; khoảng Wilson 95% $\approx$ [24,6%; 57,7%] (tính tương tự mã ở 2.3.1) → **không kết luận được** "trên 40%" (điểm chính bằng 40%). Báo cáo: "40% (khoảng 25-58%, mẫu 30)"; cần thêm khách hoặc thêm vòng cohort.

---

## PHỤ LỤC: CHECKLIST LEAN STARTUP TỔNG HỢP

### A. Trước khi thử

- □ Viết Lean Canvas, gạch chân ô rủi ro nhất
- □ Chọn **giả thuyết giá trị** và **giả thuyết tăng trưởng** để kiểm trước
- □ Viết giả thuyết dạng kiểm chứng được (nhóm khách, hành vi, ngưỡng, thời hạn)
- □ Chọn bậc thử rẻ nhất đủ để bác bỏ
- □ Đặt **ngưỡng thành công/bỏ** *trước* khi thấy dữ liệu
- □ Tính **cỡ mẫu**; nếu không đủ khách, đổi cách đo hoặc kéo dài
- □ Đặt trần ngân sách và hạn chót

### B. Trong khi thử

- □ Đo **hành vi** (đặt cọc, quay lại), không chỉ lời nói
- □ Ghi cohort theo thời điểm bắt đầu; tránh chỉ số hư danh
- □ Không đổi quá nhiều thứ cùng lúc nếu cần kết luận nhân quả
- □ Tuân thủ dữ liệu cá nhân, đặt cọc, quảng cáo trung thực (cần đối chiếu văn bản hiện hành)

### C. Sau khi thử

- □ Báo cáo **khoảng tin cậy**, không chỉ giá trị điểm
- □ Họp pivot-persevere theo lịch; ghi quyết định và lý do
- □ Tách CAC "pilot" và CAC "kênh thật"; tính cả thời gian của chủ
- □ Chưa ký cam kết lớn (thuê dài hạn, nhập hàng lớn) khi giả thuyết chưa vượt ngưỡng
- □ Ghi bài học để dùng lại

### D. Kiểm tra giới hạn phương pháp

- □ Rủi ro chính là thị trường hay kỹ thuật/an toàn/pháp lý?
- □ Có hiệu ứng mạng khiến MVP nhỏ không đại diện?
- □ Có đang chạy theo "kịch lean" thay vì quyết định thật?
- □ Có bằng chứng ngoài các câu chuyện thành công được kể lại?

### Bảng công thức và chỉ số tổng hợp

| Nội dung | Công thức | Ghi chú |
|----------|-----------|---------|
| Xác suất thấy ≥ 1 lần | $P = 1-(1-p)^n$ | $p$ = tỷ lệ vấn đề trong khách; $n$ = số cuộc |
| Số cuộc để đạt 95% | $n \ge \dfrac{\ln 0{,}05}{\ln(1-p)}$ | $p=10\%$: 29; $20\%$: 14; $30\%$: 9 |
| Khoảng Wilson | $\dfrac{\hat p + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat p(1-\hat p)}{n}+\frac{z^2}{4n^2}}}{1+\frac{z^2}{n}}$ | $z=1{,}96$ cho 95% |
| Cỡ mẫu so với ngưỡng (một phía) | $n=\left(\dfrac{z_{1-\alpha}\sqrt{p_0(1-p_0)}+z_{1-\beta}\sqrt{p_1(1-p_1)}}{p_1-p_0}\right)^2$ | 5% → 8%: ≈ 383 |
| Retention cohort | $m_t = \dfrac{\text{người còn hoạt động sau } t}{\text{quy mô cohort}}$ | Theo dõi riêng từng cohort |
| Hệ số lan truyền | $K=i\times c$; khuếch đại $\dfrac{1}{1-K}$ | Chỉ khi $K<1$ |
| Tăng ròng (sticky) | $a-r$ | Thu hút trừ rời bỏ |
| LTV | $\dfrac{\text{ARPU}\times\text{GM}}{\text{churn}}$ | Ước tính churn kèm CI |
| LTV/CAC | $\text{LTV}/\text{CAC}$ | Ngưỡng 3 là kinh nghiệm, không phải định luật |
| Hoàn vốn CAC | $\dfrac{\text{CAC}}{\text{ARPU}\times\text{GM}}$ | Tính bằng tháng |
| Hòa vốn (khách) | $\lceil F/\text{biên đóng góp/khách/tháng}\rceil$ | $F$ = chi phí cố định/tháng |
| Mô phỏng quy mô | $N_{t+1}=N_t(1-\text{churn})+a$ | Tiệm cận $a/\text{churn}$ |

---

*Tài liệu tham khảo: Ries, E. (2011), *The Lean Startup*, Crown Business; Blank, S. (2005), *The Four Steps to the Epiphany*; Blank, S., Dorf, B. (2012), *The Startup Owner's Manual*; Blank, S. (2013), "Why the Lean Start-Up Changes Everything", *Harvard Business Review* 91(5); Maurya, A. (2012), *Running Lean*, O'Reilly; Osterwalder, A., Pigneur, Y. (2010), *Business Model Generation*; Fitzpatrick, R. (2013), *The Mom Test*; Ohno, T. (1988), *Toyota Production System*; Womack, Jones, Roos (1990), *The Machine That Changed the World*; Camuffo, Cordova, Gambardella, Spina (2020), "A Scientific Approach to Entrepreneurial Decision Making: Evidence from a Randomized Control Trial", *Management Science* (số liệu chi tiết cần đối chiếu bản gốc) và nghiên cứu mở rộng đăng *Strategic Management Journal* (2024; cần đối chiếu); Felin, Gambardella, Stern, Zenger (2020), *Long Range Planning* (cần đối chiếu); CB Insights (9/2014), "The Top 20 Reasons Startups Fail" - phân tích 101 post-mortem, nguồn trích qua Fortune (25/9/2014) và Inc.; TechCrunch (19/10/2011), "How Dropbox Started As A Minimal Viable Product"; Fortune (1/9/2017), "Juicero is shutting down"; Axios (2017); Bloomberg (4/2017); Tuổi Trẻ, CafeF, Báo Đầu Tư (Tiki, thông tin khởi đầu; cần đối chiếu); Luật Hỗ trợ doanh nghiệp nhỏ và vừa 04/2017/QH14, Nghị định 80/2021/NĐ-CP và dự thảo luật sửa đổi (cần đối chiếu văn bản hiện hành); Luật 91/2025/QH15, Nghị định 356/2025/NĐ-CP (xem `9-business-law-and-ethics/07-data-privacy.md`, cần đối chiếu); các file `10-data-analytics-and-business-intelligence/06-statistical-analysis.md`, `08-ab-testing.md`, `09-kpi-dashboard-design.md`; `2-marketing-management/03-customer-life-time-value.md`, `05-digital-marketing-growth-hacking.md`; `9-business-law-and-ethics/02-corporate-law.md`. Dữ liệu minh họa (3.4, 2.3-2.6, bài tập) là số tự thiết kế hoặc giả lập bằng numpy với seed ghi rõ (20260101, 2011), không phải số liệu thật của doanh nghiệp; không phải tư vấn pháp lý hay đầu tư.*
