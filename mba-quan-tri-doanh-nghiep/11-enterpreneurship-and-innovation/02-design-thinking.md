# 02. Tư duy thiết kế (Design Thinking) - Từ thấu hiểu con người đến nguyên mẫu được kiểm chứng

> **Mục tiêu**: Hiểu bản chất của Tư duy thiết kế (Design Thinking) - một cách tổ chức công việc đổi mới xoay quanh **con người dùng sản phẩm/dịch vụ** thay vì xoay quanh ý tưởng của người làm ra nó. Nắm được nguồn gốc (Herbert Simon 1969, Stanford, IDEO), 5 chế độ của Stanford d.school (Empathize, Define, Ideate, Prototype, Test), mô hình Double Diamond của Design Council và HCD của IDEO; dùng được các công cụ cụ thể (phỏng vấn, quan sát, empathy map, persona, journey map, POV, "How might we", brainstorming/SCAMPER, dot-voting, ma trận impact/effort, prototype độ trung thực thấp-cao, Wizard of Oz, kiểm thử với người dùng); tính được vì sao "5 người" là con số hợp lý **và** khi nào nó sai; nối với Jobs-to-be-Done; biết các phê bình nghiêm túc (Natasha Jen, Lee Vinsel, "design thinking theater"); và triển khai được workshop 1 ngày hoặc Design Sprint 5 ngày cho SME Việt Nam.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST DESIGN THINKING TỔNG HỢP](#phụ-lục-checklist-design-thinking-tổng-hợp)

> **Phân vai trong thư mục**: file này là **khám phá và định nghĩa đúng vấn đề, rồi tạo - thử nhanh giải pháp** (tính *khả dụng/mong muốn* - desirability). Vòng lặp Xây-Đo-Học bằng chỉ số định lượng và "chấp nhận" giả thuyết kinh doanh nằm ở [`01-lean-startup.md`](./01-lean-startup.md); cách chọn và xây sản phẩm tối thiểu ở [`04-mvp-minimum-viable-product.md`](./04-mvp-minimum-viable-product.md); đo độ phù hợp sản phẩm-thị trường ở [`05-product-market-fit.md`](./05-product-market-fit.md); khi dữ liệu bảo phải đổi hướng ở [`07-pivot.md`](./07-pivot.md); đổi mô hình kinh doanh ở [`03-business-model-innovation.md`](./03-business-model-innovation.md). Nghiên cứu thị trường định lượng xem [`2-marketing-management/07-marketing-research.md`](../2-marketing-management/07-marketing-research.md); thí nghiệm A/B có kiểm soát xem [`10-data-analytics-and-business-intelligence/08-ab-testing.md`](../10-data-analytics-and-business-intelligence/08-ab-testing.md); định vị khách hàng mục tiêu xem [`2-marketing-management/01-stp-segmentation-targeting-positioning.md`](../2-marketing-management/01-stp-segmentation-targeting-positioning.md); Business Model Canvas ở [`quan-tri-doanh-nghiep-vua-va-nho.md`](../quan-tri-doanh-nghiep-vua-va-nho.md). Các tên file anh em trong thư mục này cần đối chiếu nếu đổi tên. Ở đây chỉ dùng lại và trỏ sang, **không chép lại**.

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà Design Thinking giải quyết

Một chủ quán mua máy làm sinh tố 120 triệu đồng vì "ai cũng thích sinh tố". Một startup bỏ ba tháng làm ứng dụng giao hàng với đầy đủ tính năng. Một phòng ban nội bộ thiết kế lại quy trình duyệt hợp đồng theo sơ đồ đẹp, rồi nhân viên vẫn gửi file qua Zalo như cũ. Ba trường hợp có chung một cấu trúc sai: **giải pháp được chọn trước khi vấn đề của người dùng được hiểu**.

Design Thinking sinh ra để chữa đúng căn bệnh này. Nó đặt ra ba câu hỏi theo thứ tự cố định:

1. **Có ai thực sự gặp vấn đề này không, và vấn đề trông như thế nào từ phía họ?** (Empathize, Define)
2. **Có những cách giải quyết nào ngoài cách đầu tiên ta nghĩ ra?** (Ideate)
3. **Cách nào đủ tốt để đáng đầu tư, và ta biết điều đó bằng cách nào trước khi bỏ nhiều tiền?** (Prototype, Test)

Điểm đáng giá nhất không nằm ở tên gọi 5 bước mà ở **hai kỷ luật**: (a) *gặp người thật trước khi quyết định*, và (b) *làm ra thứ rẻ, thô, để bị người thật chê, rồi mới làm thứ đắt*. Phần lớn lợi ích của phương pháp đến từ hai kỷ luật này; phần "sticky notes, workshop" chỉ là công cụ.

### 1.2. Nguồn gốc và bối cảnh lịch sử

| Mốc | Nội dung | Mức chắc chắn |
|-----|----------|---------------|
| **1969** | **Herbert A. Simon**, *The Sciences of the Artificial*: thiết kế là hoạt động "biến tình trạng hiện có thành tình trạng mong muốn hơn" - định nghĩa rộng nhất, áp dụng cả cho kỹ sư, bác sĩ, nhà quản lý. Hầu hết tài liệu lịch sử đều truy nguồn khái niệm "design as thinking" về đây (một số học giả truy xa hơn, vd John E. Arnold ở Stanford) | Cao |
| **1980s** | **Rolf Faste** (giảng viên Stanford, ngành thiết kế sản phẩm) thường được nhắc là người đưa "thiết kế như một phương pháp sáng tạo có thể dạy" ở Stanford, gắn với từ "design thinking" trong môi trường đại học | Trung bình, **cần đối chiếu** |
| **1991** | **IDEO** hình thành (hợp nhất các hãng thiết kế, trong đó có hãng của **David Kelley**); từ thập niên 1990 IDEO đưa cách làm này ra thế giới doanh nghiệp. IDEO tự nói họ *không phát minh ra* design thinking mà giúp nó "dễ tiếp cận hơn" | Trung bình, **cần đối chiếu** năm |
| **~2004-2005** | **Stanford d.school** (Hasso Plattner Institute of Design, đồng sáng lập với sự tham gia của David Kelley) hệ thống hóa thành các "chế độ" Empathize - Define - Ideate - Prototype - Test; một số nguồn dẫn mốc 2005 | Trung bình, **cần đối chiếu** |
| **2005** | **Design Council (Anh)** công bố/phổ biến mô hình **Double Diamond** (Discover - Define - Develop - Deliver), được mô tả là phát triển từ mô hình phân kỳ-hội tụ của Béla H. Banathy (1996). Năm 2019 được làm mới thành "Framework for Innovation" | Cao (theo trang lịch sử của Design Council) |
| **2008-2009** | **Tim Brown** (CEO IDEO) viết "Design Thinking" trên *Harvard Business Review* (2008, **cần đối chiếu số báo**); IDEO.org phát hành bộ công cụ HCD (Human-Centered Design) cho khu vực phi lợi nhuận | Trung bình |
| **2016** | **Jake Knapp** (Google, sau đó Google Ventures) cùng John Zeratsky, Braden Kowitz xuất bản *Sprint* - nén quy trình thành 5 ngày. Knapp kể đã chạy sprint tại Google từ khoảng 2010 | Cao (theo trang GV và nhà xuất bản) |
| **2017-2018** | Làn sóng phê bình: Natasha Jen (Pentagram) tại 99U 2017; Lee Vinsel (*Chronicle of Higher Education*, 5/2018) | Cao |

**Vì sao nó nổi lên vào thời điểm đó?** Hai lực đẩy. (1) Sản phẩm số làm chi phí *làm thử* giảm mạnh: mockup, prototype click được, trang đích mất vài giờ thay vì vài tháng. (2) Cạnh tranh chuyển từ "ai sản xuất rẻ hơn" sang "ai hiểu khách hơn", nên các công ty tìm một quy trình có thể *lặp lại* để hiểu khách, thay vì chờ thiên tài thiết kế.

### 1.3. Năm chế độ của Stanford d.school

Stanford d.school gọi chúng là "chế độ" (modes) chứ không phải "bước": chúng không tuyến tính mà **lặp và nhảy qua lại**. Sơ đồ:

```
        THẤU HIỂU            ĐỊNH NGHĨA            Ý TƯỞNG
       (Empathize)    ───►     (Define)     ───►    (Ideate)
           ▲                       ▲                    │
           │                       │                    ▼
           │                       │             NGUYÊN MẪU (Prototype)
           │                       │                    │
           │                       │                    ▼
           └───────────────────────┴────────────────  THỬ (Test)
                 mỗi kết quả Test có thể quay về BẤT KỲ chế độ nào
```

| Chế độ | Câu hỏi trung tâm | Đầu ra điển hình | Sai lầm hay gặp |
|--------|-------------------|-------------------|------------------|
| **Empathize** (Thấu hiểu) | Người dùng *thực sự* làm gì, nghĩ gì, cảm thấy gì? | Ghi chú phỏng vấn, quan sát, trích dẫn nguyên văn | Hỏi câu dẫn dắt; chỉ phỏng vấn bạn bè; nhảy vào giải pháp |
| **Define** (Định nghĩa) | Vấn đề đúng cần giải quyết là gì? | Tuyên bố góc nhìn (POV), câu "How might we" | POV quá rộng ("làm khách hài lòng") hoặc đã ngầm chứa giải pháp |
| **Ideate** (Tạo ý tưởng) | Có bao nhiêu cách khác nhau để giải quyết? | Danh sách 20-100 ý tưởng, vài ý tưởng được chọn | Dừng ở ý tưởng đầu tiên; bỏ phiếu theo chức vụ |
| **Prototype** (Nguyên mẫu) | Làm cách nào để *chạm vào* ý tưởng với chi phí tối thiểu? | Mô hình giấy, kịch bản dịch vụ, trang đích thô | Làm quá đẹp, quá lâu, rồi "yêu" nó |
| **Test** (Kiểm thử) | Người dùng phản ứng ra sao? Ta sai ở đâu? | Danh sách vấn đề phát hiện + quyết định lặp/dừng/đổi hướng | Hỏi "bạn có thích không?" thay vì quan sát hành vi |

### 1.4. Double Diamond và HCD của IDEO: cùng một ý, hình thức khác

**Double Diamond** (Design Council, 2005) vẽ quy trình bằng hai viên kim cương, mỗi viên có một pha **mở rộng** (phân kỳ) rồi một pha **thu hẹp** (hội tụ):

```
  Kim cương 1: ĐÚNG VẤN ĐỀ             Kim cương 2: ĐÚNG GIẢI PHÁP
   ╱╲                                    ╱╲
  ╱  ╲  Discover   Define               ╱  ╲  Develop   Deliver
 ╱    ╲  (mở rộng) (thu hẹp)           ╱    ╲  (mở rộng) (thu hẹp)
 ╲    ╱                                 ╲    ╱
  ╲  ╱                                   ╲  ╱
   ╲╱ ───► Bản tóm tắt vấn đề ───►         ╲╱ ───► Giải pháp đã chuyển giao
```

**HCD của IDEO** thường được trình bày thành 3 pha (Hear - Create - Deliver trong bộ công cụ HCD của IDEO.org; Inspiration - Ideation - Implementation trong cách trình bày của Tim Brown) và đặt giải pháp ở **giao điểm của ba ràng buộc**: *Desirability* (người dùng muốn), *Feasibility* (làm được về công nghệ/vận hành), *Viability* (kinh doanh bền vững). Đây là điểm nối quan trọng với Lean Startup: Design Thinking mạnh nhất ở trục *desirability*; trục *viability* cần các chỉ số và thử nghiệm của file 01, 05.

| Tiêu chí | d.school 5 chế độ | Double Diamond | IDEO HCD / Brown |
|----------|-------------------|----------------|-------------------|
| Số giai đoạn | 5 | 4 (2 kim cương) | 3 pha |
| Nhấn mạnh | Thấu hiểu + làm nhanh + thử | Tách rõ "đúng vấn đề" vs "đúng giải pháp"; phân kỳ - hội tụ | Giao điểm desirability / feasibility / viability |
| Dễ dạy cho người mới | Rất dễ (tên từng bước rõ) | Dễ, hợp quản lý dự án | Dễ cho tổ chức phi lợi nhuận, dịch vụ công |
| Điểm yếu | Dễ bị hiểu thành 5 bước thẳng | Ít chỉ dẫn chi tiết công cụ | Ít chi tiết kiểm thử định lượng |
| Dùng khi | Workshop, đào tạo, sản phẩm mới | Dự án dịch vụ/công, có nhiều bên liên quan | Giải pháp xã hội, khi cần cân bằng khả thi - kinh doanh |

**Điểm chung quan trọng**: (a) phân kỳ trước, hội tụ sau; (b) lặp, không thẳng; (c) bằng chứng từ người thật trước ý kiến chuyên gia. Tên gọi chỉ là nhãn.

### 1.5. Design Thinking, Lean Startup và nghiên cứu định lượng: ba công cụ, ba câu hỏi

| | Design Thinking | Lean Startup | Nghiên cứu / A-B định lượng |
|---|-----------------|--------------|------------------------------|
| Câu hỏi | *Vấn đề của họ là gì, giải pháp nào hấp dẫn?* | *Mô hình kinh doanh có chạy được không?* | *Bao nhiêu người, hiệu ứng lớn cỡ nào?* |
| Dữ liệu | Định tính, ít người, sâu | Hỗn hợp, theo chỉ số chấp nhận | Định lượng, nhiều người |
| Thời điểm mạnh nhất | Rất sớm, chưa biết vấn đề | Sau khi có giả thuyết | Khi đã có sản phẩm, tối ưu |
| Rủi ro nếu dùng một mình | "Khách nói thích" ≠ "khách trả tiền" | Tối ưu cục bộ cho vấn đề sai | Không biết *tại sao* |

Kết luận thực dụng: **dùng Design Thinking để tìm đúng vấn đề và ứng viên giải pháp, dùng Lean/A-B để kiểm chứng giá trị kinh doanh**. Mục 1.8 và phần phê bình ở 2.14 sẽ đào sâu giới hạn của việc chỉ dùng một công cụ.

### 1.6. Công thức nền: xác suất phát hiện vấn đề với n người

Nhiều phần của quy trình dùng chung một logic xác suất đơn giản. Bài toán: nếu mỗi người dùng gặp một vấn đề cụ thể với xác suất $p$ (độc lập giữa người với người), thì với $n$ người, xác suất phát hiện vấn đề đó ít nhất một lần là gì?

**Lý luận**: phát hiện *ít nhất một lần* = phần bù của việc *không ai* gặp. Một người không gặp vấn đề với xác suất $1-p$; $n$ người độc lập đều không gặp là $(1-p)^n$. Vậy:

$$P(\text{phát hiện}) = 1-(1-p)^n$$

Thay thế $p$ bằng tỷ lệ vấn đề trung bình phát hiện được bởi một người, ta có mô hình của **Jakob Nielsen và Thomas Landauer (1993, INTERCHI '93)**, rút từ 11 nghiên cứu: tỷ lệ vấn đề tìm thấy với $n$ người là $1-(1-L)^n$, với $L$ trung bình khoảng **31%** (theo bài của NN/g). Ở $n=5$ và $L=0{,}31$: $1-0{,}69^5 \approx 0{,}844$, tức khoảng 85% - nguồn gốc câu "chỉ cần 5 người". Bài "Why You Only Need to Test with 5 Users" của Nielsen (2000) đề xuất thêm: *ba vòng thử với 5 người tốt hơn một vòng 15 người*, vì sau mỗi vòng ta sửa lại thiết kế rồi thử tiếp. Bảng tính ở mục 2.7.1, mã Python đã chạy ở mục 2.10. **Giới hạn của "5 người" được nêu ở 2.7.2** - đừng dùng con số này như quy luật tự nhiên.

### 1.7. Jobs-to-be-Done: nối với Design Thinking

Empathize hỏi "người dùng là ai, họ muốn gì". **Jobs-to-be-Done (JTBD)** đổi lại khung hỏi: *người ta "thuê" sản phẩm này để làm "công việc" gì trong cuộc sống của họ?* Clayton Christensen kể ví dụ ly sinh tố (milkshake) bán ở chuỗi thức ăn nhanh: nhiều khách mua buổi sáng để *giữ cho chặng lái xe dài bớt chán và no đến trưa*, nên đối thủ của ly sinh tố không phải ly sinh tố khác mà là chuối, bánh vòng, thậm chí tai nghe (trình bày trong teaching note "Integrating Around the Job to Be Done" và sách *Competing Against Luck*, Christensen cùng cộng sự; **cần đối chiếu năm** từng ấn bản). **Tony Ulwick** phát triển song song Outcome-Driven Innovation (HBR 2002), tập trung đo "kết quả mong muốn" của khách. Hai trường phái bất đồng về cách phân khúc (Ulwick cho rằng khách sáng và khách chiều là hai "job" khác nhau - theo một blog thứ cấp, **cần đối chiếu**). Số liệu "ODI thành công 86% so với 17%" là tuyên bố tiếp thị của chính Strategyn, **chưa kiểm chứng độc lập**; không nên trích như bằng chứng.

Cách dùng JTBD ở mức nối kết trong Empathize: thay vì hỏi "bạn thích gì ở quán?", hỏi "lần gần nhất bạn chọn quán X, tình huống lúc đó là gì, bạn đang cố hoàn thành việc gì, bạn đã cân nhắc những lựa chọn nào khác?". Mẫu câu "job story": *Khi [tình huống], tôi muốn [động lực], để [kết quả mong muốn]*. Ví dụ: "Khi tôi cần làm việc 3 giờ chiều nhưng không muốn mất 30 phút đi tìm chỗ, tôi muốn biết chắc có bàn yên tĩnh, để tôi không lãng phí buổi chiều." Câu này sẽ xuất hiện lại trong Case 3.4.

### 1.8. Giới hạn của lý thuyết (đọc trước khi tin)

- **Bằng chứng về hiệu quả chủ yếu là tương quan hoặc từ người ủng hộ.** Ví dụ chỉ số *McKinsey Design Index* (2018, khoảng 300 công ty): nhóm điểm thiết kế cao nhất tăng trưởng doanh thu và lợi nhuận cổ đông vượt trội (số liệu được tóm tắt thứ cấp: vượt 32 điểm % doanh thu và 56 điểm % TRS trong giai đoạn nghiên cứu - **cần đối chiếu báo cáo gốc**). Chính báo cáo là *tương quan*: công ty giỏi vận hành có thể vừa đầu tư thiết kế vừa tăng trưởng.
- **Liedtka** (Darden) viết nhiều về cơ chế vì sao DT hiệu quả (giảm thiên kiến nhận thức, tăng khám phá khách hàng - bài *HBR* 2018 "Why Design Thinking Works"); nhưng đó chủ yếu là lập luận và nghiên cứu trường hợp, không phải thử nghiệm đối chứng quy mô lớn trên kết quả tài chính. **Cần đối chiếu** từng nghiên cứu cụ thể trước khi trích số.
- Quy trình tốt không thay thế **hiểu biết chuyên môn** và **cạnh tranh nghiêm khắc về kinh tế đơn vị**: nhiều sản phẩm "được thiết kế rất đẹp" vẫn chết vì công thức tài chính (xem Case 3.2 Juicero và file 08 của thư mục này).

---

## II. Chi tiết từng thành phần

### 2.1. Empathize: thấu hiểu người dùng

#### 2.1.1. Vì sao "thấu hiểu" không phải là hỏi khảo sát

Con người **kém trong việc dự đoán và giải thích hành vi của chính mình**: khi hỏi "bạn có dùng ứng dụng này không?" câu trả lời thường là phiên bản lý tưởng. Do đó thấu hiểu dựa trên ba loại bằng chứng, xếp theo độ đáng tin tăng dần: *điều họ nói* (said) < *điều họ làm* (did) < *điều họ làm khi phải trả giá* (committed). Phỏng vấn tốt cố kéo câu chuyện từ "nói" về "đã làm".

#### 2.1.2. Phỏng vấn người dùng

Quy tắc dựa trên tinh thần cuốn *The Mom Test* (Rob Fitzpatrick, 2013) và thông lệ nghiên cứu người dùng:

| Nên | Không nên |
|-----|-----------|
| Hỏi về **lần gần nhất** bạn làm việc đó ("kể cho tôi nghe lần gần nhất bạn đi làm việc ở quán cà phê") | Hỏi tương lai giả định ("bạn có dùng không nếu có?") |
| Hỏi **tại sao** liên tiếp 3-5 lần (5 Whys) đến khi chạm động lực | Hỏi dẫn dắt ("bạn có thấy chỗ ngồi chật không?") |
| Lắng nghe, im lặng chờ họ nói thêm | Giới thiệu ý tưởng của mình trong 10 phút đầu |
| Ghi **trích dẫn nguyên văn** và hành vi (cầm điện thoại làm gì, dừng ở đâu) | Ghi bản diễn giải của mình |
| Phỏng vấn **người ở cực biên** (khách rất trung thành, người đã bỏ đi, người mới) | Chỉ phỏng vấn bạn bè/người dễ tính |
| Hai người: một hỏi, một ghi | Một người vừa hỏi vừa ghi |

Kịch bản 45 phút: 5' mở đầu và xin phép ghi âm → 10' bối cảnh ("kể về một ngày của bạn") → 20' câu chuyện lần gần nhất, đào sâu → 5' hỏi "điều gì khiến bạn bực nhất?" → 5' kết thúc, hỏi "còn ai tôi nên nói chuyện?". **Dữ liệu cá nhân**: ghi âm/ghi hình/ảnh khách hàng cần xin đồng ý rõ ràng, nêu mục đích, thời gian lưu và cho phép rút lại; xem [`9-business-law-and-ethics/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md) (Luật 91/2025/QH15 và Nghị định 356/2025 - **cần đối chiếu văn bản hiện hành**; đây không phải tư vấn pháp lý).

#### 2.1.3. Quan sát và "ở trong giày người dùng"

Quan sát bắt được **hành vi khách không kể** vì đã quen: đi vòng tránh quầy, đứng nhìn menu rồi bỏ đi, dùng nắp ly kê điện thoại. Hai biến thể: *quan sát thụ động* (ngồi xem, ghi giờ - hành động) và *đi theo người dùng* (shadowing, ở cùng một ngày). Với doanh nghiệp F&B: ngồi một khung giờ vắng và một khung giờ đông, ghi lại 20 sự kiện lạ.

#### 2.1.4. Bao nhiêu cuộc phỏng vấn là đủ?

Không có số cố định; mục tiêu là *bão hòa chủ đề* (không còn nghe điều mới). Công thức ở 1.6 cho cảm nhận: một nhu cầu có $q=20\%$ trong nhóm khách mục tiêu sẽ được nghe ít nhất một lần với xác suất 67% sau 5 cuộc, 93% sau 12 cuộc; nhu cầu $q=10\%$ cần khoảng 22 cuộc để đạt 90% (xem mục 2.10.3 - mã đã chạy). **Hai lưu ý**: (1) phỏng vấn định tính dùng để *khám phá* chứ không *ước lượng tỷ lệ*: khi 8/12 người nhắc một nỗi đau, khoảng tin cậy Wilson 95% là 39%-86%, rất rộng, cần khảo sát định lượng nếu phải đo mức phổ biến; (2) mẫu thiên lệch (chọn người dễ gặp) làm mọi con số trên vô nghĩa.

### 2.2. Công cụ tổng hợp: Empathy map, Persona, Journey map

**Empathy map** (khung do Dave Gray/XPLANE phổ biến, khoảng đầu thập niên 2010 - **cần đối chiếu**) chia dữ liệu thành bốn ô quanh người dùng:

```
                  ┌──────────────────────────────┐
                  │   NGƯỜI DÙNG (tên + bối cảnh) │
        ┌─────────┴───────┬──────────────────┬───┴─────────┐
        │  NÓI (Says)     │  NGHĨ (Thinks)   │  LÀM (Does) │  CẢM (Feels)
        │  trích dẫn      │  điều họ tin     │  hành vi    │  cảm xúc
        └─────────────────┴──────────────────┴─────────────┘
          ► NỖI ĐAU (Pains): sợ gì, cản trở gì
          ► LỢI ÍCH (Gains): muốn gì, thế nào là thành công
```

Giá trị nằm ở **mâu thuẫn giữa các ô** (ví dụ *nói* "giá ổn" nhưng *làm* là mua một ly rồi ngồi 4 giờ và ngại gọi thêm). Mâu thuẫn là nơi ẩn nhu cầu chưa được phục vụ.

**Persona** (Alan Cooper phổ biến trong *The Inmates Are Running the Asylum*, 1998 - **cần đối chiếu**): hồ sơ nhân vật tổng hợp từ dữ liệu thật, gồm bối cảnh, mục tiêu, nỗi đau, hành vi. Lỗi thường gặp: persona "bịa" từ phỏng đoán nhân khẩu học ("Linh, 25 tuổi, thích du lịch") - không giúp ra quyết định. Persona tốt gắn với **job** và **tình huống**, không chỉ tuổi/thu nhập.

**Journey map**: các giai đoạn trải nghiệm theo thời gian (nhận biết → đến → dùng → thanh toán → quay lại), ở mỗi giai đoạn ghi hành động, cảm xúc (đường cong), điểm chạm và **cơ hội**. Ưu điểm: nhìn toàn cảnh, thấy điểm "tụt cảm xúc" thấp nhất để ưu tiên. Mẫu rút gọn:

| Giai đoạn | Tìm quán | Đến quán | Chọn bàn | Gọi món | Làm việc | Thanh toán | Quay lại |
|-----------|----------|----------|----------|---------|----------|------------|----------|
| Hành động | Xem Google Maps | Đi 25 phút | Nhìn quanh | Xếp hàng | Cắm laptop | Quét QR | Nhớ quán? |
| Cảm xúc (1-5) | 3 | 3 | **1** (hết chỗ) | 3 | 4 | 4 | 2 |
| Cơ hội | Hiện tình trạng bàn | Báo trước | **Đặt bàn khung giờ** | Gọi qua QR | Ổ cắm | - | Gói ưu đãi |

### 2.3. Define: tuyên bố góc nhìn (POV) và "How might we"

#### 2.3.1. POV statement

Công thức của d.school: **[Người dùng cụ thể] cần [nhu cầu] bởi vì [insight bất ngờ]**. Chữ quan trọng là *insight*: một sự thật *không hiển nhiên*, thường nảy ra từ mâu thuẫn trong empathy map.

| Mức | Ví dụ | Đánh giá |
|-----|-------|----------|
| Tệ | "Khách cần quán rộng hơn" | Chứa giải pháp, không có insight |
| Trung bình | "Freelancer cần chỗ ngồi làm việc" | Nhu cầu hiển nhiên |
| Tốt | "Freelancer đi làm tại quán buổi chiều cần *chắc chắn có bàn yên tĩnh trước khi rời nhà*, bởi vì mỗi lần đến mà hết chỗ họ mất 30 phút cộng cả cảm giác mất kiểm soát buổi chiều" | Cụ thể, có insight, mở nhiều giải pháp |

#### 2.3.2. How Might We (HMW)

"Làm thế nào để ta có thể..." biến POV thành câu hỏi mở cho Ideate. Ba chữ có ý nghĩa: *How* (có cách), *Might* (chưa chắc, được phép sai), *We* (cùng nhau). Nguồn gốc thường được dẫn về P&G thập niên 1970 và Min Basadur, rồi IDEO phổ biến (**cần đối chiếu**). Độ rộng hợp lý: không quá hẹp ("làm thế nào thêm nút đặt bàn vào web?") cũng không quá rộng ("làm thế nào để khách vui?"). Ví dụ vừa: "Làm thế nào để freelancer biết chắc có bàn yên tĩnh trước khi rời nhà?". Từ một POV nên sinh 5-10 HMW rồi chọn 1-2.

### 2.4. Ideate: sinh ý tưởng

#### 2.4.1. Brainstorming và bằng chứng về nó

**Alex Osborn** (*Applied Imagination*, 1953) đưa ra brainstorming với quy tắc: hoãn phán xét, khuyến khích ý tưởng điên rồ, xây trên ý tưởng người khác, nhắm vào số lượng. IDEO bổ sung: một cuộc hội thoại một lúc, trực quan hóa (vẽ), bám chủ đề. Nhưng **nghiên cứu thực nghiệm** (Diehl & Stroebe 1987; tổng hợp của Mullen, Johnson & Salas 1991 - **cần đối chiếu**) cho thấy nhóm brainstorm *nói miệng* thường sinh ít ý tưởng hơn cùng số người làm *riêng rẽ rồi gộp* (nhóm danh nghĩa), do ngại bị đánh giá, chờ lượt, và "ý đầu tiên neo cả nhóm". Hệ quả thực hành: dùng **brainwriting** - mỗi người viết 5 ý tưởng trong 5 phút *im lặng*, rồi mới chia sẻ.

#### 2.4.2. SCAMPER

Bob Eberle (1971) đặt tên từ danh sách câu hỏi của Osborn. Bảy phép biến đổi lên một sản phẩm/dịch vụ có sẵn:

| Chữ | Phép | Ví dụ cho quán cà phê làm việc |
|-----|------|-------------------------------|
| **S** | Substitute (thay thế) | Thay menu giấy bằng QR |
| **C** | Combine (kết hợp) | Gộp chỗ ngồi + gói đồ uống theo giờ |
| **A** | Adapt (thích nghi) | Mượn mô hình đặt phòng họp cho bàn |
| **M** | Modify/Magnify (sửa/phóng đại) | Tăng ổ cắm lên 1 ổ/bàn |
| **P** | Put to other use (dùng khác đi) | Buổi sáng làm khu học nhóm |
| **E** | Eliminate (loại bỏ) | Bỏ giới hạn thời gian ngồi nhưng có gói |
| **R** | Reverse/Rearrange (đảo/sắp xếp) | Khu yên tĩnh ở tầng trên, ồn ở dưới |

SCAMPER hữu ích khi nhóm bí; không đảm bảo ý tưởng *tốt*, chỉ giúp *khác*.

#### 2.4.3. Chọn ý tưởng: dot-voting và ma trận Impact/Effort

**Dot-voting**: mỗi người có $k$ chấm (thường 3), dán vào ý tưởng mình thích; **bỏ phiếu độc lập, đồng thời** để tránh người nói trước kéo cả nhóm. Rủi ro: thiên về ý tưởng "dễ hiểu" hơn ý tưởng hay; phiếu *không* thay thế đánh giá bằng bằng chứng.

**Ma trận Impact/Effort** (2×2): trục dọc *tác động* (1-5), trục ngang *công sức* (1-5). Điểm ưu tiên đơn giản: $\text{Điểm} = \dfrac{\text{Impact}}{\text{Effort}}$. Bốn ô: *Quick wins* (tác động cao, công sức thấp: làm ngay), *Major projects* (cao, cao: lập kế hoạch/thử nghiệm nhỏ trước), *Fill-ins* (thấp, thấp: làm nếu rảnh), *Thankless* (thấp, cao: bỏ). Khi chấm điểm, **ghi lý do và bằng chứng**; điểm tay là phán đoán, không phải dữ liệu. Ví dụ tính ở Case 3.4.

### 2.5. Prototype: nguyên mẫu độ trung thực thấp đến cao

#### 2.5.1. Vì sao làm nguyên mẫu thô

Lý do kinh tế: *chi phí sửa lỗi tăng theo giai đoạn* (nguyên tắc nổi tiếng trong kỹ nghệ phần mềm, thường kèm đường cong của Boehm; ở đây chỉ dùng như trực giác, **không trích hệ số cụ thể**). Lý do tâm lý: người thấy bản nháp giấy dám chê thẳng; thấy bản đã làm đẹp thì khách sáo ("đẹp rồi anh"). Câu thần chú: **làm thứ rẻ nhất có thể trả lời câu hỏi lớn nhất**.

#### 2.5.2. Bậc thang độ trung thực (fidelity)

| Mức | Hình thức | Chi phí/thời gian điển hình | Trả lời được câu hỏi | Ví dụ F&B / dịch vụ |
|-----|-----------|----------------------------|-----------------------|---------------------|
| Rất thấp | Phác họa giấy, storyboard, kịch bản đóng vai | Vài giờ, ~0 đồng | Ý tưởng có hấp dẫn? Luồng hợp lý? | Vẽ 6 khung hình hành trình đặt bàn |
| Thấp | Mô hình giấy/bìa, "bàn đặt trước" bằng thẻ giấy | 1 ngày, vài trăm nghìn | Người dùng hiểu cách dùng? | Thẻ "đã đặt" đặt lên bàn |
| Trung bình | Prototype click được (Figma), trang đích giả | 1-3 ngày, 0-vài triệu | Luồng có rõ? Họ có "bấm" không? | Trang đặt bàn giả không lưu dữ liệu |
| Cao | Bản chạy được, hạn chế tính năng | Tuần, hàng chục triệu | Hiệu năng thực, hành vi lâu dài | Ứng dụng đặt bàn thật |

Nguyên tắc: **nâng độ trung thực chỉ khi câu hỏi còn lại không trả lời được ở mức thấp hơn.** Nối với MVP ở [`04-mvp-minimum-viable-product.md`](./04-mvp-minimum-viable-product.md): prototype nhằm *học nhanh cách người dùng phản ứng*; MVP nhằm *đo hành vi thật với giá trị thật*.

#### 2.5.3. Wizard of Oz và Concierge

**Wizard of Oz**: người dùng tưởng đang dùng hệ thống tự động nhưng "phù thủy" phía sau làm thủ công (thuật ngữ gắn với J.F. Kelley, nghiên cứu giao diện ngôn ngữ tự nhiên đầu thập niên 1980 - **cần đối chiếu**). Ví dụ: "ứng dụng đặt bàn" thực chất là chủ quán trả lời Zalo OA và ghi vào bảng. Chi phí gần 0, học được: khách có đặt không, đặt giờ nào, hỏi gì. **Concierge** là biến thể mà khách *biết* đây là dịch vụ thủ công (phục vụ cá nhân từng người). Cả hai vắt kiệt giá trị trước khi tự động hóa; xem Case 3.4 nơi tính được ứng dụng 85 triệu hoàn vốn quá chậm.

**Đạo đức**: Wizard of Oz không nên lừa dối khách về điều quan trọng (vd dữ liệu cá nhân được xử lý bởi người); nếu nhập dữ liệu nhạy cảm cần thông báo.

### 2.6. Test: kiểm thử với người dùng

#### 2.6.1. Nguyên tắc

- **Quan sát, đừng giải thích.** Khi người dùng lúng túng, ghi lại thay vì cứu họ. Mỗi lần bạn "chỉ" là một vấn đề bị che.
- **Nhiệm vụ cụ thể, không hỏi cảm nghĩ**: "Bạn thử đặt một bàn cho ngày mai 15h", thay vì "bạn thấy trang này thế nào?". Hỏi *thích không* cho kết quả thiên về lịch sự.
- **Think-aloud**: yêu cầu nói to suy nghĩ khi làm.
- **Đo**: tỷ lệ hoàn thành nhiệm vụ, thời gian, lỗi, và *mức nghiêm trọng* (1-4). Ghi mỗi vấn đề kèm số người gặp.
- **Sau mỗi vòng**: sửa, rồi thử vòng mới với **người mới**.

#### 2.6.2. Ba kết quả của một vòng test

| Quan sát | Hàm ý | Hành động |
|----------|-------|-----------|
| Người dùng hoàn thành, ít lỗi, và *tự nguyện quay lại/trả tiền* | Ý tưởng có hứa hẹn | Lên bước MVP/đo định lượng |
| Hoàn thành nhưng thờ ơ | Vấn đề không đủ đau | Quay về Empathize/Define |
| Không hoàn thành do giao diện | Giải pháp đúng, thiết kế sai | Lặp Prototype |

### 2.7. Năm người của Nielsen-Landauer và giới hạn

#### 2.7.1. Mô hình

Theo 1.6, $P_n = 1-(1-p)^n$. Với trung bình $p=0{,}31$ (số của Nielsen-Landauer), bảng dưới (**đã tính bằng mã**) cho thấy lợi ích giảm dần:

| $p$ | n=1 | n=3 | n=5 | n=8 | n=10 | n=15 | n để 85% | n để 95% |
|-----|-----|-----|-----|-----|------|------|----------|----------|
| 0,10 | 0,100 | 0,271 | 0,410 | 0,570 | 0,651 | 0,794 | 19 | 29 |
| 0,20 | 0,200 | 0,488 | 0,672 | 0,832 | 0,893 | 0,965 | 9 | 14 |
| 0,31 | 0,310 | 0,671 | **0,844** | 0,949 | 0,976 | 0,996 | 6 | 9 |

Cách đọc: với $p=0{,}31$, 5 người tìm ra ~84% vấn đề; thêm 5 người nữa chỉ lên ~97,6%, tức *mỗi người thêm đóng góp ít dần*. Đó là lý do kinh tế cho lời khuyên "nhiều vòng nhỏ": sau vòng 1 ta sửa các vấn đề đã thấy và lộ ra các vấn đề khác.

#### 2.7.2. Giới hạn (quan trọng)

1. **$p$ không phải hằng số.** Nó thay đổi theo sản phẩm, nhiệm vụ và nhóm người. Spool và Schroeder (nghiên cứu về nhiệm vụ hướng mục tiêu, được dẫn lại trong Frick và cộng sự 2003) báo cáo xác suất phát hiện thấp hơn 31% nhiều; Hwang và Salvendy (2010) đề xuất quy tắc "10±2" - đều là nguồn thứ cấp trong tài liệu này, **cần đối chiếu**.
2. **Các vấn đề không đồng nhất.** Có vấn đề hầu ai cũng gặp ($p$ cao), có vấn đề hiếm ($p$ thấp). Công thức coi mọi vấn đề cùng $p$ và **lạc quan** với vấn đề hiếm. Mô phỏng ở 2.10.2 (seed 2026) cho thấy khi $p$ khác nhau giữa các vấn đề (trung bình ~0,32) thì kỳ vọng 5 người chỉ tìm khoảng **73%** (thay vì 85%).
3. **Phương sai lớn.** Faulkner (2003, *Behavior Research Methods*) lấy mẫu lặp 5 người từ 60 người: *trung bình* 85% nhưng từng mẫu dao động khoảng **55% đến gần 100%**. Hãy nhớ: "trung bình 85%" nghĩa là một mẫu 5 người cụ thể có thể bỏ sót gần nửa vấn đề.
4. **Phạm vi**: 5 người áp dụng cho kiểm thử *định tính* một nhóm người dùng đồng nhất; NN/g nói rõ không dùng để đo định lượng, và nếu có nhiều nhóm người dùng khác nhau cần mỗi nhóm khoảng 3-4 người.
5. **Độc lập**: người được chọn qua cùng một kênh/người quen thường gặp cùng vấn đề, nên "độc lập" bị vi phạm.

#### 2.7.3. Quy tắc thực hành

Chọn số người theo rủi ro: sản phẩm quan trọng/đắt (tiền, sức khỏe) cần nhiều hơn (8-15); chạy **nhiều vòng nhỏ**; kết hợp với dữ liệu hành vi/định lượng khi đã có sản phẩm chạy; không kết luận về *tỷ lệ* từ 5 người.

### 2.8. Design Sprint 5 ngày (Google Ventures)

Jake Knapp phát triển Design Sprint tại Google (từ ~2010) và Google Ventures, tổng kết trong sách *Sprint* (với John Zeratsky, Braden Kowitz; Simon & Schuster, 2016). Tư tưởng: gom nhóm nhỏ (khoảng 5-7 người), loại bỏ họp tạp, đi từ **vấn đề thứ Hai đến nguyên mẫu đã thử với khách thứ Sáu**.

| Ngày | Mục tiêu | Hoạt động chính | Đầu ra |
|------|----------|------------------|--------|
| **Thứ Hai: Map** | Chọn mục tiêu & câu hỏi chính, vẽ bản đồ hành trình | Mục tiêu dài hạn, "How might we", sơ đồ khách → kết quả, hỏi chuyên gia, chọn một đích tập trung | Bản đồ + mục tiêu sprint |
| **Thứ Ba: Sketch** | Mỗi người tự phác ý tưởng | Lightning demos (xem giải pháp có sẵn), phác riêng biệt | Nhiều bản phác độc lập |
| **Thứ Tư: Decide** | Chọn giải pháp tốt nhất | Trưng bày, bỏ phiếu im lặng (dot), "Decider" quyết, vẽ storyboard | Storyboard |
| **Thứ Năm: Prototype** | Dựng ảo ảnh "giống thật" | Phân vai (Maker, Writer, Asset...), dựng prototype 1 ngày | Prototype dùng thử |
| **Thứ Sáu: Test** | Thử với 5 khách | Phỏng vấn 1-1, cả đội quan sát, ghi mẫu hình | Kết luận: tiếp tục / sửa / bỏ |

Lưu ý nguồn: các trang tóm tắt tôi tra được xác nhận cấu trúc tổng thể (Thứ Hai đặt mục tiêu/câu hỏi, Thứ Ba tạo ý tưởng, Thứ Tư chọn, kết thúc bằng thử với khách thứ Sáu); **phần chi tiết hoạt động từng ngày ở bảng trên theo trí nhớ về cuốn sách, cần đối chiếu sách gốc/trang gv.com/sprint** trước khi dùng làm tài liệu đào tạo chính thức. Ưu điểm lớn nhất: *ép quyết định trong một tuần* thay vì họp kéo dài nhiều tháng. Giới hạn: tốn 5 ngày của cả đội; không phù hợp khi vấn đề chưa rõ ai là khách; chỉ test 5 người nên cần nối tiếp bằng kiểm chứng định lượng.

### 2.9. Template workshop 1 ngày (SME)

Phù hợp chủ SME muốn thử Design Thinking mà không rảnh 5 ngày. **Điều kiện tiên quyết**: *trước* workshop phải có ít nhất 6-8 cuộc phỏng vấn/quan sát thật (nếu không, workshop thành sân khấu - xem 2.14).

| Thời gian | Hoạt động | Cách làm | Đầu ra |
|-----------|-----------|----------|--------|
| 08:30-09:00 | Mở đầu | Quy tắc: không ý tưởng trước khi hiểu vấn đề | Đồng thuận |
| 09:00-10:00 | Chia sẻ phát hiện (Empathize) | Mỗi người trình bày 2 trích dẫn + 1 quan sát; dán lên tường | Dữ liệu thô |
| 10:00-11:00 | Tổng hợp | Empathy map, nhóm theo chủ đề (affinity) | 3-5 chủ đề |
| 11:00-11:45 | Define | Viết POV, sinh 5-10 HMW, chọn 2 | POV + HMW |
| 11:45-12:30 | Ăn trưa | Không bàn công việc | |
| 12:30-13:30 | Ideate | Brainwriting 5 phút × 3 vòng, SCAMPER, ≥ 30 ý tưởng | Danh sách ý tưởng |
| 13:30-14:15 | Chọn | Dot-voting + ma trận impact/effort | 1-2 ý tưởng |
| 14:15-16:15 | Prototype | Giấy/Zalo/mock-up, phân vai | Nguyên mẫu |
| 16:15-17:15 | Test sơ bộ | 3 người dùng thật hoặc nhân viên không tham gia | Danh sách vấn đề |
| 17:15-17:45 | Quyết định | Tiếp tục / sửa / bỏ, người chịu trách nhiệm, hạn | Kế hoạch 2 tuần |

Quy tắc vàng: **thử với người dùng thật trong 2 tuần sau workshop**, nếu không, giá trị trôi mất.

### 2.10. Kiểm chứng bằng mã: xác suất phát hiện, số cuộc phỏng vấn và giá trị thông tin

#### 2.10.1. Công thức và bảng (đã chạy)

Mã dưới dùng `numpy` (không cần thư viện khác), seed cố định **2026** cho phần mô phỏng; đã chạy trong môi trường có numpy/scipy và đối chiếu với bảng ở 2.7.1.

```python
import math
import numpy as np

def found(p, n):
    """Ty le loi (hoac nhu cau) phat hien it nhat 1 lan khi co n nguoi, moi nguoi gap voi xac suat p."""
    return 1 - (1 - p) ** n

def users_needed(p, target):
    return math.ceil(math.log(1 - target) / math.log(1 - p))

for p in (0.10, 0.20, 0.31):
    row = [round(found(p, n), 3) for n in (1, 3, 5, 8, 10, 15)]
    print(f"p={p:.2f}", row, "n cho 85%:", users_needed(p, .85), "n cho 95%:", users_needed(p, .95))
```

Kết quả đã chạy:

```
p=0.10 [0.1, 0.271, 0.41, 0.57, 0.651, 0.794] n cho 85%: 19 n cho 95%: 29
p=0.20 [0.2, 0.488, 0.672, 0.832, 0.893, 0.965] n cho 85%: 9 n cho 95%: 14
p=0.31 [0.31, 0.671, 0.844, 0.949, 0.976, 0.996] n cho 85%: 6 n cho 95%: 9
```

#### 2.10.2. Mô phỏng khi các vấn đề khác nhau về độ "dễ thấy"

```python
# Mo phong di bien: 40 loi, moi loi co xac suat p_i ~ Beta (trung binh ~0,31), 60 nguoi, seed 2026
rng = np.random.default_rng(2026)
a = 0.8; b = a * (1 - 0.31) / 0.31
P = rng.beta(a, b, size=40)
M = rng.random((60, 40)) < P              # M[nguoi, loi] = True neu nguoi do gap loi
tot = M.any(axis=0).sum()                 # so loi duoc it nhat 1 trong 60 nguoi phat hien
print("p trung binh", round(P.mean(), 3), "| loi phat hien boi 60 nguoi:", tot)
for n in (5, 10, 15):
    r = np.array([M[rng.choice(60, n, replace=False)].any(axis=0).sum() / tot for _ in range(2000)])
    print(n, "nguoi: TB", r.mean().round(3), "P5-P95", np.percentile(r, [5, 95]).round(3), "min", r.min().round(3))
print("dong nhat p=TB, n=5:", round(found(P.mean(), 5), 3), "| di bien ky vong:", round(np.mean(found(P, 5)), 3))
```

Kết quả đã chạy (dữ liệu **giả lập minh họa**, không phải bằng chứng thực nghiệm):

```
p trung binh 0.318 | loi phat hien boi 60 nguoi: 39
5 nguoi: TB 0.754 P5-P95 [0.667 0.846] min 0.564
10 nguoi: TB 0.89 P5-P95 [0.821 0.949] min 0.744
15 nguoi: TB 0.938 P5-P95 [0.872 1.   ] min 0.821
dong nhat p=TB, n=5: 0.852 | di bien ky vong: 0.73
```

**Diễn giải**: (1) Mẫu 5 người trong mô phỏng tìm khoảng 75% số lỗi *đã tìm được bởi cả 60 người* (không phải 85%), vì giả định "mọi lỗi cùng $p$" bị phá. (2) Khoảng P5-P95 từ 67% đến 85%; mẫu tệ nhất chỉ tìm 56%, trùng nhận định của Faulkner (2003) rằng phương sai là vấn đề. (3) Từ 5 lên 10 người tăng mạnh (≈ +14 điểm %), lên 15 tăng ít hơn (≈ +5 điểm %), nhưng khoảng dao động hẹp lại. (4) Mô hình đồng nhất ($p=0{,}318$, $n=5$) cho 0,852, cao hơn kỳ vọng thực 0,730 - bất đẳng thức Jensen: $E[1-(1-p)^n] \le 1-(1-E[p])^n$ vì $1-(1-p)^n$ là hàm *lõm* theo $p$.

#### 2.10.3. Phỏng vấn: bao nhiêu cuộc để nghe một nhu cầu hiếm, và độ rộng của "8/12"

```python
from scipy import stats
for q in (0.10, 0.20, 0.30):
    print("q", q, {n: round(1 - (1 - q) ** n, 3) for n in (5, 8, 12, 20)})
lo, hi = stats.binomtest(8, 12).proportion_ci(confidence_level=0.95, method="wilson")
print("8/12 =", round(8/12, 3), "Wilson 95%:", round(lo, 3), round(hi, 3))
```

```
q 0.1 {5: 0.41, 8: 0.57, 12: 0.718, 20: 0.878}
q 0.2 {5: 0.672, 8: 0.832, 12: 0.931, 20: 0.988}
q 0.3 {5: 0.832, 8: 0.942, 12: 0.986, 20: 0.999}
8/12 = 0.667 Wilson 95%: 0.391 0.862
```

Diễn giải: nhu cầu của 1 trong 10 khách cần 20 cuộc mới có ~88% cơ hội nghe thấy; còn "8/12" chỉ cho biết nỗi đau *phổ biến đáng kể*, không cho phép nói "67% khách".

#### 2.10.4. Giá trị của thông tin: vì sao thử nghiệm nhỏ có thể đáng giá hơn đầu tư lớn

Giả sử quyết định đầu tư $I=600$ triệu đồng, nếu ý tưởng thành công tạo giá trị $V=1.500$ triệu, xác suất tiên nghiệm thành công 35% (**giả định minh họa**). Một thử nghiệm giá $3{,}2$ triệu có độ nhạy 80% (nếu ý tưởng tốt, kết quả dương tính 80%) và độ đặc hiệu 80%.

```python
prior, sens, spec = 0.35, 0.8, 0.8
I, V, pilot = 600, 1500, 3.2   # trieu VND
ev_now = prior * V - I
pp = prior * sens + (1 - prior) * (1 - spec)
post_pos = prior * sens / pp
post_neg = prior * (1 - sens) / (1 - pp)
ev_test = pp * max(post_pos * V - I, 0) + (1 - pp) * max(post_neg * V - I, 0) - pilot
print("EV dau tu ngay:", round(ev_now, 1), "| P(duong tinh)", round(pp, 2),
      "| hau nghiem duong", round(post_pos, 3), "am", round(post_neg, 3))
print("EV thu nghiem roi quyet dinh:", round(ev_test, 1), "| gia tri cua thong tin:", round(ev_test - max(ev_now, 0), 1))
```

```
EV dau tu ngay: -75.0 | P(duong tinh) 0.41 | hau nghiem duong 0.683 am 0.119
EV thu nghiem roi quyet dinh: 170.8 | gia tri cua thong tin: 170.8
```

Cách tính từng bước: $P(\text{dương}) = 0{,}35\times0{,}8+0{,}65\times0{,}2=0{,}41$; hậu nghiệm (Bayes) $P(\text{tốt}|\text{dương})=0{,}28/0{,}41=0{,}683$; $P(\text{tốt}|\text{âm})=0{,}07/0{,}59=0{,}119$. Nếu kết quả dương: đầu tư, EV $=0{,}683\times1500-600=424{,}4$; nếu âm: không đầu tư (EV âm nên $\max(\cdot,0)=0$). EV trước chi phí thử $=0{,}41\times424{,}4=174{,}0$; trừ 3,2 triệu còn $170{,}8$. **Ý nghĩa**: không thử thì kỳ vọng âm 75 triệu nên không đầu tư (và bỏ lỡ cơ hội nếu ý tưởng thật tốt); thử 3,2 triệu thì "mở khóa" quyết định đúng. Tất nhiên số liệu giả định; điểm cốt lõi là *độ nhạy/đặc hiệu của thử nghiệm quyết định giá trị thông tin* - thử nghiệm tồi (sens/spec gần 50%) không đáng tiền.

### 2.11. Lặp: khi nào quay lại, khi nào dừng

Design Thinking không có "điểm kết thúc" tự nhiên; cần **tiêu chí dừng** định sẵn: (1) đạt ngưỡng hoàn thành nhiệm vụ (vd ≥ 4/5 người hoàn thành không cần trợ giúp); (2) không còn vấn đề *nghiêm trọng* trong vòng test mới; (3) hết ngân sách thời gian. Nếu sau 2-3 vòng người dùng vẫn thờ ơ ở mức giá thật, quay về Define - dấu hiệu cần cân nhắc [`07-pivot.md`](./07-pivot.md).

### 2.12. Đo lường hiệu quả của chính quy trình

| Chỉ số | Cách đo | Ghi chú |
|--------|---------|---------|
| Số phỏng vấn/quan sát thực hiện trước ý tưởng | Đếm | Cho thấy có thực hành Empathize thật hay không |
| Tỷ lệ ý tưởng chết trước khi tốn tiền lớn | Ý tưởng bị loại ở prototype/ tổng ý tưởng được thử | Cao là *tốt* (tiết kiệm) |
| Chi phí mỗi vòng học | Tổng tiền + giờ công / số vòng | Giảm dần là tốt |
| Chu kỳ từ insight đến test | Số ngày | Mục tiêu ≤ 2 tuần |
| Kết quả kinh doanh (đo ở file 01/05) | Chuyển đổi, giữ chân, doanh thu | Chỉ số thật cuối cùng |

### 2.13. Đạo đức và pháp lý khi làm nghiên cứu người dùng

- Xin đồng ý **rõ ràng bằng văn bản/ghi âm** trước khi ghi âm, ghi hình, chụp ảnh; nói rõ mục đích, nơi lưu, thời hạn, quyền rút lại.
- Tối thiểu hóa dữ liệu: không thu số CCCD, số tài khoản nếu không cần. Với người dưới 16 tuổi cần cơ chế đồng ý của người giám hộ - **cần đối chiếu** quy định hiện hành.
- Trả công hợp lý (voucher, tiền) và minh bạch; không dùng quan hệ quyền lực (nhân viên, đối tác) ép tham gia.
- Hình ảnh/tác phẩm do người dùng tạo trong workshop: thỏa thuận quyền sử dụng; xem [`9-business-law-and-ethics/03-intellectual-property.md`](../9-business-law-and-ethics/03-intellectual-property.md).
- Không thiết kế "dark patterns" (thao túng) dù bằng phương pháp hiểu người dùng.

### 2.14. Phê bình Design Thinking và những giới hạn nên nói thẳng

#### 2.14.1. Natasha Jen: "Design Thinking is bullshit" (99U, 2017)

**Natasha Jen**, đối tác tại Pentagram (thiết kế đồ họa), phát biểu tại hội nghị 99U của Adobe (New York, giữa 2017). Lập luận chính: Design Thinking, như thường được dạy trong các khóa 5 bước, **thiếu "critique"** (phê bình trên sản phẩm); nó dựa vào sticky notes, đóng gói thành quy trình tuyến tính, làm người ta tưởng nghề thiết kế là kết quả của "sơ đồ" thay vì nghề thủ công cần nhiều vòng sửa nghiêm khắc, và phần tiếp thị của nó "quá lời". Sau này bà nói rõ hơn rằng không phải mọi thứ là vô nghĩa, mà *việc tiếp thị* design thinking mới là vấn đề (theo Design Observer; **cần đối chiếu nội dung nguyên bản**). Bà đề nghị đặt câu hỏi: đâu là *bằng chứng* và đâu là *sản phẩm*? Đây là phản biện đáng đọc vì nó nhắm vào **thực hành hình thức**, không phải vào ý tưởng thấu hiểu người dùng.

#### 2.14.2. Lee Vinsel: "Design Thinking Is a Boondoggle" (2018)

**Lee Vinsel** (nhà sử học công nghệ) viết trên *The Chronicle of Higher Education* (21/5/2018) rằng phong trào "design thinking" - nhất là việc đề nghị dùng nó để cải tổ giáo dục đại học - dựa trên tuyên bố lớn mà **thiếu bằng chứng**, và là một dạng "tư vấn" được đóng gói. Một số độc giả phản hồi rằng giọng văn gay gắt át đi phân tích tinh tế hơn. Lập luận hữu ích: *cần dữ liệu về kết quả*, không chỉ chuyện thành công được kể lại.

#### 2.14.3. Thiếu bằng chứng nhân quả về hiệu quả

Như mục 1.8: bằng chứng chủ yếu là tương quan (McKinsey Design Index) hoặc lập luận cơ chế/nghiên cứu trường hợp (Liedtka). Câu hỏi nhân quả ("nếu tổ chức này áp dụng DT thì doanh thu tăng bao nhiêu so với tình huống không áp dụng?") rất khó trả lời vì không có thí nghiệm đối chứng; *sống sót thiên lệch* (ta nghe câu chuyện thành công như Airbnb, ít nghe hàng nghìn nhóm dùng DT mà thất bại).

#### 2.14.4. "Design thinking theater" (sân khấu design thinking)

Cách gọi (được dùng rộng rãi trong giới thực hành; tương tự "innovation theater") chỉ tình huống tổ chức *làm đủ nghi thức*: workshop, tường sticky notes, ảnh chụp nhóm, nhưng **không** gặp người dùng, không thử prototype, không ai chịu trách nhiệm hay có ngân sách theo đuổi kết quả. Dấu hiệu: (1) không có bản ghi phỏng vấn; (2) ý tưởng "thắng" là ý tưởng của sếp; (3) prototype chỉ là slide; (4) workshop kết thúc không có bước tiếp theo có hạn chót. Case 3.3 minh họa kèm phép tính chi phí cơ hội.

#### 2.14.5. Những giới hạn khác

| Giới hạn | Mô tả | Cách giảm thiểu |
|----------|-------|------------------|
| Không thay thế nghiên cứu định lượng | Mẫu nhỏ, định tính; không đo quy mô thị trường | Kết hợp khảo sát, A/B ([`08-ab-testing.md`](../10-data-analytics-and-business-intelligence/08-ab-testing.md)), TAM/SAM/SOM |
| Thiên về cải tiến tăng dần | Hỏi người dùng hiện tại thì ra cải tiến hiện tại; đổi mới đột phá có thể cần nhìn xa hơn (xem [`10-disruptive-innovation.md`](./10-disruptive-innovation.md)) | Phỏng vấn cả người *không* dùng, cực biên |
| "Khách nói thích" ≠ trả tiền | Thiên lệch lịch sự | Kiểm tra cam kết thật (đặt cọc, trả trước) |
| Kinh tế đơn vị bị bỏ qua | Thiết kế đẹp mà lỗ | Tính unit economics sớm (xem file 05, 08 thư mục này) |
| Quy trình hóa quá mức | Biến sáng tạo thành thủ tục | Chọn công cụ theo câu hỏi, không theo nghi thức |
| Tốn thời gian người tham gia | Workshop dài | Dùng template 1 ngày, giới hạn thời gian |

Kết luận cân bằng: giá trị cốt lõi của DT (**gặp người thật, làm thô, thử sớm**) có lập luận mạnh và khó phản đối; còn các tuyên bố lớn về "chuyển đổi tổ chức" và "tăng X% doanh thu" cần thận trọng.

### 2.15. Các sai lầm điển hình

1. Bỏ qua Empathize, chỉ làm workshop từ ý kiến của nhóm.
2. Chỉ phỏng vấn người quen/dễ tính, hỏi câu dẫn dắt.
3. POV chứa sẵn giải pháp ("cần ứng dụng X").
4. Dừng ở ý tưởng đầu tiên; bỏ phiếu theo chức vụ.
5. Prototype quá kỹ trước khi biết câu hỏi lớn nhất.
6. Hỏi "bạn có thích không?" thay vì quan sát nhiệm vụ.
7. Kết luận tỷ lệ phần trăm từ 5-12 người.
8. Không đặt tiêu chí dừng và người chịu trách nhiệm.
9. Coi Design Thinking là quy trình thẳng tuyến.
10. Bỏ qua tính kinh tế (desirability mà thiếu viability).

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Airbnb và chuyến đi chụp ảnh căn hộ (2009)

#### Bối cảnh

Airbnb (khi đó là "AirBed & Breakfast") thành lập 2008 bởi Brian Chesky, Joe Gebbia và Nathan Blecharczyk. Đầu 2009 công ty vào Y Combinator (một số nguồn nói lớp mùa đông, một số nói mùa xuân; bài của Paul Graham đặt kết quả ban đầu vào cuối tháng 1/2009, gợi ý lớp đông - **cần đối chiếu**). Doanh thu chững lại ở khoảng **200 USD mỗi tuần** theo lời kể của các nhà sáng lập (số liệu do chính họ kể lại, không phải số liệu kiểm toán).

#### Phân tích từng bước (theo khung d.school)

| Bước | Hành động | Học được |
|------|-----------|----------|
| **Empathize** | Chesky và Gebbia đến tận New York gặp chủ nhà (host), xem trang đăng tin cùng họ | Nhiều tin đăng có **ảnh xấu** (chụp bằng điện thoại, tối). Khách không dám đặt vì không thấy rõ chỗ ở |
| **Define** | Vấn đề: "Chủ nhà không biết trình bày căn hộ, khách không tin để trả tiền" | Chủ nhà *không phải* khách chính cần giáo dục, họ cần được giúp |
| **Ideate** | Thuê thợ ảnh chuyên nghiệp? Hướng dẫn chụp? Tự chụp? | Chọn cách **rẻ và không scale được**: tự thuê máy ảnh DSLR đi chụp |
| **Prototype/Test** | Chụp ảnh nhà của một số host ở Manhattan/Brooklyn, đăng lên | Theo lời kể: doanh thu tuần **gấp đôi, từ 200 lên 400 USD** sau một tuần (theo First Round Review; cần đối chiếu) |

Phép tính phần trăm: $(400-200)/200=100\%$, tức tăng 100%; tính trung bình theo tuần chỉ cho ta *chênh lệch giữa hai tuần*, chưa tách được nhiễu ngẫu nhiên hay tác động của tuần lễ (không có nhóm đối chứng). Nghiên cứu sau này (Carnegie Mellon, 2016, được một số bài tổng hợp trích: ảnh chuyên nghiệp tăng doanh thu hàng năm trung bình 2.455 USD mỗi listing) hỗ trợ hướng đi nhưng **cần đối chiếu nguồn gốc**.

#### Diễn giải

Điều đáng học **không phải** "chụp ảnh đẹp" mà là *quy trình*: (1) đi đến người dùng thay vì nhìn bảng số liệu, (2) thấy mâu thuẫn giữa *tin đăng* và *niềm tin của khách*, (3) thử cách thủ công, không scale, cực rẻ, (4) có kết quả đo được trong một tuần. Đây là Wizard of Oz/Concierge điển hình, sau đó mới "tự động hóa" thành chương trình chụp ảnh chuyên nghiệp.

#### Lưu ý khi dùng

Nguồn chính là lời kể của các nhà sáng lập và bài viết có tính truyền cảm hứng (First Round Review), nên có **thiên lệch người sống sót và thiên lệch kể lại**. Thực tế còn có yếu tố khác (YC, tăng trưởng thị trường, đợt PR). Không nên suy ra "chụp ảnh đẹp là chìa khóa cho mọi thị trường".

#### Bài học hành động

- Một cuộc *đến tận nơi* có thể rẻ hơn mười buổi họp; ghi lại "mâu thuẫn" giữa hành vi và niềm tin.
- Thử cách rẻ nhất, không scale được, trước khi xây hệ thống.
- Tránh kết luận nhân quả từ một tuần không đối chứng.

### 3.2. Case study thất bại: Juicero (2013-2017)

#### Bối cảnh

Juicero là startup Mỹ bán máy ép nước trái cây nối Internet, dùng túi nguyên liệu đóng sẵn ("Produce Pack"). Theo các báo (Axios, Fortune, CBS): công ty huy động khoảng **120 triệu USD** (Bloomberg nói "hơn 100 triệu"), giá máy ban đầu **699 USD** rồi hạ xuống khoảng **399-400 USD**, túi 5-7 USD. Tháng 4/2017 **Bloomberg** làm thử và cho thấy có thể **bóp tay túi nguyên liệu** thu lượng nước gần tương đương và nhanh tương đương. Ngày **1/9/2017** Juicero dừng bán, hoàn tiền trong 90 ngày và tìm người mua lại công ty.

#### Phân tích từng bước

**Bước 1. Vấn đề hay giải pháp là điểm xuất phát?** Ý tưởng khởi nguồn từ một giải pháp (máy ép áp lực cao, đồ họa hiện đại) cho vấn đề được giả định ("người ta muốn nước ép tươi tiện lợi tại nhà"). Điều chưa thấy được công khai là bằng chứng thấu hiểu rằng khách chấp nhận *trả 400 USD cho máy và ràng buộc mua túi đúng hãng*.

**Bước 2. Desirability - Feasibility - Viability.** Dùng khung IDEO:

| Trục | Câu hỏi | Quan sát công khai | Đánh giá |
|------|---------|---------------------|----------|
| Desirability | Khách có muốn? | Thương hiệu tạo hứng thú ban đầu; sau tin Bloomberg bị chế giễu | Yếu khi giá trị cảm nhận lộ ra |
| Feasibility | Làm được? | Máy có áp lực lớn, thiết kế công nghiệp cao | Làm được, nhưng *phức tạp hơn mức cần thiết* |
| Viability | Kinh tế đơn vị? | Máy đắt, túi 5-7 USD, rào cản mua túi | Rất yếu |

**Bước 3. Giá trị của thông tin tính theo 2.10.4.** Với đầu tư cỡ chục triệu USD vào phần cứng (ví dụ giả định minh họa $I=10$ triệu USD, $V=20$ triệu USD nếu thành công, prior 30%), EV không thử $=0{,}3\times20-10=-4$ triệu USD; một thử nghiệm giá vài chục nghìn USD (hỏi 15-20 khách thật rằng họ có trả 400 USD cùng cam kết đặt cọc) có thể loại bỏ nhiều khả năng đầu tư sai. Đây là phép minh họa, **không phải số liệu của Juicero**.

#### Diễn giải (cẩn trọng)

Nên tránh kết luận "Design Thinking làm Juicero chết" hoặc ngược lại. Điều có thể nói với bằng chứng công khai: một sản phẩm **được thiết kế công phu nhưng bị bóc trần khi người dùng quan sát cách thực sự dùng nó** (hóa ra bóp tay là đủ), và *kinh tế đơn vị* không biện minh cho giá. Điều này gợi ý thiếu một vòng **Test với người dùng thật về giá trị cảm nhận** ở mức rẻ trước khi đúc khuôn phần cứng; nhưng việc công ty có thực hiện hay không không đủ thông tin công khai - **không suy diễn quá mức**.

#### Bài học hành động

- Đo "mức trả tiền" bằng cam kết (đặt cọc, đăng ký trước), không bằng "bạn có thích không".
- Kiểm tra liệu vấn đề có thể giải quyết bằng cách *đơn giản hơn nhiều* (túi bóp tay!).
- Chạy kinh tế đơn vị cùng lúc với thiết kế, không để cuối.

### 3.3. Case study Việt Nam (ẩn danh, tình huống tổng hợp): "workshop sân khấu" ở một công ty vừa

> **Tình huống ẩn danh, tổng hợp từ mô thức thường gặp - giả định minh họa**, không phải doanh nghiệp cụ thể.

#### Bối cảnh

Một công ty thương mại vừa ở TP.HCM (khoảng 120 nhân viên) quyết định "đổi mới trải nghiệm đại lý" sau khi doanh số đại lý cấp 2 giảm. Ban giám đốc thuê một đơn vị tư vấn tổ chức workshop Design Thinking **2 ngày** cho 18 quản lý. Kết quả: tường dán khoảng 140 sticky notes, 6 "ý tưởng thắng" (trong đó ý tưởng của Giám đốc kinh doanh có nhiều chấm nhất), một slide "prototype" ứng dụng đặt hàng. Không một đại lý nào được phỏng vấn trước hoặc sau.

#### Số liệu và phép tính chi phí cơ hội (giả định)

| Hạng mục | Công thức | Chi phí (triệu VND) |
|----------|-----------|---------------------|
| Chi phí thời gian 18 quản lý × 2 ngày × 1,5 triệu/người/ngày (giả định) | $18\times2\times1{,}5$ | 54,0 |
| Phí tư vấn/facilitator | giả định | 40,0 |
| **Tổng workshop** | | **94,0** |
| Nghiên cứu người dùng thay thế: 12 phỏng vấn đại lý (voucher 0,2 triệu) | $12\times0{,}2$ | 2,4 |
| 3 nhân sự × 4 ngày × 1,5 triệu | $3\times4\times1{,}5$ | 18,0 |
| **Tổng nghiên cứu** | | **20,4** |

Chênh lệch: $94{,}0-20{,}4=73{,}6$ triệu; workshop đắt gấp $94{,}0/20{,}4\approx4{,}6$ lần mà **không tạo bằng chứng mới nào**.

Lưu ý: 20,4 triệu chỉ là phần nghiên cứu. Kế hoạch sửa sai bên dưới còn có workshop 1 ngày; nếu cộng thêm $18\times1\times1{,}5=27$ triệu thì tổng là 47,4 triệu, khi đó cách cũ đắt khoảng 2 lần chứ không phải 4,6 lần.

#### Phân tích: vì sao là "sân khấu"?

Đối chiếu dấu hiệu ở 2.14.4:

| Dấu hiệu | Có? | Hệ quả |
|----------|-----|--------|
| Có bản ghi phỏng vấn người dùng | Không | Mọi "insight" là ý kiến quản lý |
| Ý tưởng thắng theo chức vụ | Có (ý tưởng GĐ kinh doanh) | HiPPO thắng dữ liệu |
| Prototype được thử với người dùng | Không (chỉ slide) | Không biết đại lý có dùng không |
| Có bước tiếp theo có hạn chót, người chịu trách nhiệm | Không | Sau 3 tuần không ai nhắc lại |

Điểm "nhầm nghi thức với bản chất": 140 sticky notes là *thước đo hoạt động*, không phải *thước đo học được*. Thước đo đúng: số giả thuyết được thử với người thật và số ý tưởng bị loại.

#### Hành động sửa sai (kế hoạch 3 tuần, chi phí tương ứng)

1. Tuần 1: phỏng vấn 12 đại lý (đa dạng: đại lý lớn, nhỏ, đã bỏ đi) theo 2.1.2; ghi âm có xin đồng ý.
2. Tuần 2: workshop 1 ngày với dữ liệu thật (mẫu 2.9); chọn 1-2 giả thuyết.
3. Tuần 3: Wizard of Oz - nhận đơn đặt hàng qua Zalo nhóm bằng người thật, đo số đơn, thời gian xử lý; quyết định xây ứng dụng chỉ khi đạt ngưỡng định sẵn (xem [`04-mvp-minimum-viable-product.md`](./04-mvp-minimum-viable-product.md)).

#### Bài học

Design Thinking "sân khấu" tốn gấp nhiều lần mà không đổi quyết định nào. Thước đo thành công của một workshop là **số quyết định thay đổi vì bằng chứng người dùng**, không phải số sticky notes.

### 3.4. Case study SME Việt Nam tự thiết kế: quán cà phê "Góc Nhỏ" (Cầu Giấy, Hà Nội) - giả định minh họa

> **Giả định minh họa**: tên quán, địa điểm và số liệu là tự thiết kế để minh họa quy trình; dữ liệu giả lập dùng seed 7; mọi phép tính được kiểm chứng bằng mã (mục 3.4.7). Đây không phải số liệu của quán có thật.

#### 3.4.1. Bối cảnh

Quán cà phê 60 m², 12 bàn 2 chỗ, nằm gần khu văn phòng và nhiều sinh viên. Khung **14:00-17:00** ("chiều vắng") chỉ lấp đầy khoảng **27%** (trung bình 14 ngày đo; mục 3.4.5), trong khi buổi sáng và giờ ăn trưa thường kín. Chủ quán nghĩ ngay đến giải pháp: **làm ứng dụng đặt bàn, giá 85 triệu đồng**, hoặc giảm giá chiều. Thay vì vậy, chủ quán dành 2 tuần chạy quy trình d.school.

#### 3.4.2. Empathize: 12 phỏng vấn + 3 buổi quan sát

12 phỏng vấn (khách làm việc buổi chiều + người từng đến rồi bỏ đi, voucher 200 nghìn/người = 2,4 triệu) và 3 buổi quan sát 14-17h. Mã hóa nỗi đau theo số người nhắc:

| Nỗi đau (mã hóa) | Số người (/12) | Tỷ lệ |
|------------------|----------------|--------|
| Không chắc còn bàn (đi đến là hết chỗ) | 8 | 66,7% |
| Giá cà phê cao so với ngồi 3-4 giờ | 7 | 58,3% |
| Ổ cắm/wifi không ổn định | 6 | 50,0% |
| Ngại làm phiền khi ngồi lâu | 6 | 50,0% |
| Ồn vào giờ cao điểm | 5 | 41,7% |
| Menu khó chọn, chờ lâu | 4 | 33,3% |

Cách đọc đúng: tỷ lệ chỉ để **xếp thứ tự**, không phải ước lượng toàn khách; khoảng tin cậy Wilson 95% của "8/12" là **39%-86%** (mục 2.10.3). Mâu thuẫn nổi bật từ quan sát: nhiều người *nói* "quán đông là tốt" nhưng *hành vi* là rời đi sau khi nhìn một vòng không thấy bàn, mất khoảng 25-30 phút đi lại (lời kể trong phỏng vấn; chưa đo độc lập).

Câu chuyện JTBD (mục 1.7): *Khi tôi cần làm việc tập trung 3 tiếng buổi chiều, tôi muốn chắc có bàn yên tĩnh trước khi rời nhà, để không lãng phí buổi chiều.* Chi tiết quan trọng: *vấn đề không phải thiếu bàn* (chiều chỉ lấp 27%) mà là **thông tin về bàn trống không đến được người cần**.

#### 3.4.3. Define: POV và HMW

- **POV**: *Freelancer và sinh viên làm việc buổi chiều cần chắc chắn có một bàn yên tĩnh trước khi rời nhà, bởi vì mỗi lần đến mà hết chỗ họ mất cả 30 phút lẫn cảm giác mất kiểm soát buổi chiều.*
- **HMW** (chọn 1 trong 7): *Làm thế nào để khách biết chắc có bàn yên tĩnh trước khi rời nhà mà quán không phải làm thêm nhiều việc?*

#### 3.4.4. Ideate và chọn ý tưởng: dot-voting và Impact/Effort

Brainwriting 5 phút × 3 vòng cho 24 ý tưởng; gộp lại còn 8 ứng viên. 6 người (chủ quán, 3 nhân viên, 2 khách quen) mỗi người 3 chấm = **18 chấm**.

| Mã | Ý tưởng | Chấm | Impact (1-5) | Effort (1-5) | Điểm = I/E |
|----|---------|------|--------------|--------------|-----------|
| A | Đặt bàn theo khung giờ qua Zalo | 6 | 5 | 2 | 2,50 |
| B | Gói "3 giờ làm việc" 69.000đ (1 đồ uống + 1 lần refill) | 4 | 4 | 1 | **4,00** |
| C | Khu yên tĩnh có nội quy | 3 | 3 | 2 | 1,50 |
| D | Đổi menu giấy sang QR | 1 | 2 | 3 | 0,67 |
| E | Ổ cắm mới cho mỗi bàn | 2 | 3 | 1 | 3,00 |
| F | Tích điểm | 0 | 2 | 3 | 0,67 |
| G | Bản đồ "bàn trống" trên màn hình | 2 | 3 | 4 | 0,75 |
| H | Ly mang đi | 0 | 1 | 2 | 0,50 |

Kiểm tra số học: $6+4+3+1+2+0+2+0=18$ chấm. Chọn **B + A** (cùng trả lời HMW: gói giá rõ ràng + đặt chỗ) và **E** (quick win). Lưu ý điểm I/E là phán đoán của nhóm - ghi lại để xem lại sau test.

#### 3.4.5. Prototype (Wizard of Oz) và đo thử 14 ngày

**Nguyên mẫu**: không làm ứng dụng. Chủ quán mở **Zalo OA**, đăng nội dung gói 3 giờ; khách nhắn giờ muốn đến; chủ quán trả lời thủ công, ghi vào bảng giấy, đặt thẻ "ĐÃ ĐẶT" lên bàn. Chi phí thử khoảng **3,2 triệu** (thẻ, bảng, in ấn, thời gian chủ quán, ổ cắm một khu; giả định).

**Đo**: so sánh tỷ lệ lấp đầy khung 14-17h trong 14 ngày trước (cơ sở) và 14 ngày thử (dữ liệu giả lập seed 7). 12 bàn × 3 giờ = **36 bàn-giờ/ngày**.

| | 14 ngày trước | 14 ngày thử |
|---|---------------|-------------|
| Tỷ lệ lấp đầy TB | 27,3% | 36,5% |
| Chênh | | **+9,2 điểm %** (CI 95%: +5,6 đến +12,9) |

Welch t-test: $t=5{,}25$, $p<0{,}001$ (xem 3.4.7). Quy đổi giá trị:

- Bàn-giờ tăng thêm/ngày: $0{,}092\times36\approx3{,}32$.
- Doanh thu thêm/tháng (26 ngày): $3{,}32\times23.000\times26\approx1{,}99$ triệu (23.000đ/bàn-giờ = gói 69.000đ/3 giờ, 1 người/bàn).
- Lãi gộp (biên 58%, giả định): $\approx1{,}15$ triệu/tháng (khoảng $0{,}70$ đến $1{,}61$ theo CI).
- **Hoàn vốn thử nghiệm**: $3{,}2/1{,}15\approx2{,}8$ tháng (chưa tính 2,4 triệu voucher phỏng vấn; nếu tính thì $5{,}6/1{,}15\approx4{,}9$ tháng).
- **Hoàn vốn ứng dụng 85 triệu**: $85/1{,}15\approx73{,}8$ tháng, tức gần **6 năm** → **không xây**.

#### 3.4.6. Test với 5 người và đọc kết quả

Thử prototype Zalo với 5 khách mới (nhiệm vụ: "đặt một bàn cho ngày mai 15h"). Danh sách vấn đề và số người gặp:

| # | Vấn đề | Số người gặp (/5) |
|---|--------|---------------------|
| 1 | Không rõ gói gồm những gì | 5 |
| 2 | Zalo trả lời chậm hơn 10 phút | 4 |
| 3 | Không biết giữ bàn tối đa bao lâu | 3 |
| 4 | Không có cách hủy | 2 |
| 5 | Ổ cắm xa bàn | 2 |
| 6 | Nhầm khung giờ | 1 |
| 7 | Không rõ phụ thu đồ uống thêm | 1 |

Tổng lượt gặp $=5+4+3+2+2+1+1=18$; 7 vấn đề khác nhau; **2 vấn đề chỉ gặp 1 lần** (singleton) và 2 vấn đề gặp đúng 2 lần. Ước lượng mức "đã thấy" (Good-Turing): $1-2/18\approx0{,}889$, nghĩa là khoảng 11% "khối lượng" vấn đề chưa thấy; ước lượng Chao1 số vấn đề thực $=7+\dfrac{f_1^2}{2f_2}=7+\dfrac{2^2}{2\cdot2}=8$, tức có thể còn **~1 vấn đề** chưa thấy. Hành động: sửa #1, #2, #3 ngay (làm rõ nội dung gói, cam kết trả lời trong 5 phút giờ cao điểm, ghi giữ bàn 15 phút), cập nhật #4, rồi **test vòng 2 với 5 khách mới**.

#### 3.4.7. Kiểm chứng bằng mã (đã chạy)

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(7)                      # seed 7
base = np.clip(rng.normal(0.28, 0.05, 14), 0, 1)    # lap day 14-17h, 14 ngay truoc
pil  = np.clip(rng.normal(0.41, 0.06, 14), 0, 1)    # 14 ngay thu nghiem
slots = 12 * 3                                      # 36 ban-gio / ngay
d = pil.mean() - base.mean()
v1, v0 = pil.var(ddof=1) / 14, base.var(ddof=1) / 14
se = np.sqrt(v1 + v0); dfw = (v1 + v0) ** 2 / (v1**2 / 13 + v0**2 / 13)
ci = (d - stats.t.ppf(.975, dfw) * se, d + stats.t.ppf(.975, dfw) * se)
print("lap day TB truoc", base.mean().round(3), "sau", pil.mean().round(3), "chenh", round(d, 3), "CI95", np.round(ci, 3))
rev_per_slot, cm, days = 23_000, 0.58, 26
for name, x in (("diem", d), ("can duoi", ci[0]), ("can tren", ci[1])):
    rev = x * slots * rev_per_slot * days
    print(name, "doanh thu them/thang (trieu)", round(rev / 1e6, 2), "lai gop", round(rev * cm / 1e6, 2))
gp = d * slots * rev_per_slot * days * cm
print("hoan von pilot 3,2tr:", round(3.2e6 / gp, 1), "thang | app 85tr:", round(85e6 / gp, 1), "thang")
cnt = np.array([5, 4, 3, 2, 2, 1, 1]); f1, f2 = (cnt == 1).sum(), (cnt == 2).sum()
print("Good-Turing coverage", round(1 - f1 / cnt.sum(), 3), "| Chao1", len(cnt) + f1**2 / (2 * f2))
```

```
lap day TB truoc 0.273 sau 0.365 chenh 0.092 CI95 [0.056 0.129]
diem doanh thu them/thang (trieu) 1.99 lai gop 1.15
can duoi doanh thu them/thang (trieu) 1.2 lai gop 0.7
can tren doanh thu them/thang (trieu) 2.77 lai gop 1.61
hoan von pilot 3,2tr: 2.8 thang | app 85tr: 73.8 thang
Good-Turing coverage 0.889 | Chao1 8.0
```

#### 3.4.8. Diễn giải và các lưu ý

1. **Thiết kế trước-sau không phải thí nghiệm ngẫu nhiên**: tăng 9,2 điểm % có thể một phần do mùa (kỳ thi, thời tiết). Vòng sau nên **luân phiên ngày** có/không có gói (ngày chẵn/ngày lẻ, xem 2.10 của file A/B [`08-ab-testing.md`](../10-data-analytics-and-business-intelligence/08-ab-testing.md)) để có đối chứng đồng thời.
2. **Lấn át doanh thu cũ (cannibalization)**: một phần khách cũ có thể chuyển sang gói 69.000đ rẻ hơn; chưa đo. Nếu 30% bàn-giờ tăng thêm là chuyển từ khách giá cao hơn, lợi ích ròng giảm.
3. **Giả định giá và biên**: 23.000đ/bàn-giờ và biên 58% là giả định; cần đo thật qua POS.
4. **Quyết định**: giữ quy trình Zalo thủ công (chi phí gần 0), **không** xây ứng dụng 85 triệu; làm tiếp các sửa lỗi #1-#4; chạy thêm vòng test; xét xây công cụ khi lượng đặt bàn vượt ngưỡng định trước (ví dụ > 40 lượt/ngày làm chủ quán không xử lý nổi) - hoàn toàn trùng tinh thần "xây khi bằng chứng đòi hỏi" của [`01-lean-startup.md`](./01-lean-startup.md).
5. **Điểm quan trọng**: kết quả quan trọng nhất không phải một ý tưởng mới mà là *đổi vấn đề từ "thiếu khách" sang "khách không biết chắc có chỗ"*, và tiết kiệm 79,4 triệu ($85-3{,}2-2{,}4$) cho dự án ứng dụng chưa chứng minh được.

#### 3.4.9. Bài học hành động

- Mỗi giả thuyết đắt cần một bước thử rẻ có tiêu chí dừng định trước.
- Đo cả *điểm* và *khoảng tin cậy*; hoàn vốn tính cả cận dưới.
- Dùng 5 người để tìm vấn đề, đừng dùng để ước lượng tỷ lệ.

---

## IV. Ứng dụng cho SME

### 4.1. Bốn lĩnh vực áp dụng

| Lĩnh vực | Câu hỏi thấu hiểu hay | Prototype rẻ | Chỉ số kiểm thử |
|----------|------------------------|---------------|-----------------|
| **Sản phẩm** (đồ gia dụng, hàng thủ công) | Khách dùng sản phẩm trong bối cảnh nào, "hack" nó ra sao? | Mẫu giấy/in 3D/mẫu thử 10 cái | Dùng thử đến lần thứ mấy, có mua thêm |
| **Dịch vụ** (spa, giáo dục, sửa chữa) | Khách bối rối ở bước nào, ai phải gọi lại? | Kịch bản đóng vai, storyboard | Tỷ lệ hoàn thành, số lần phải gọi lại |
| **F&B** | Họ đến để làm gì (job): họp, làm việc, hẹn hò, ăn nhanh? | Menu thử 1 tuần, bảng đặt chỗ giấy | Số bàn-giờ, giá trị hóa đơn, thời gian chờ |
| **Trải nghiệm khách hàng (CX)** | Hành trình nào gây "tụt cảm xúc" nhất? | Journey map + thử "sửa" 1 điểm chạm | NPS/CSAT, tỷ lệ quay lại (xem [`2-marketing-management/03-customer-life-time-value.md`](../2-marketing-management/03-customer-life-time-value.md)) |

### 4.2. Quy trình tinh gọn 2 tuần cho SME

| Tuần | Ngày | Việc | Người làm | Chi phí tham khảo |
|------|------|------|-----------|--------------------|
| 1 | 1-2 | Chọn câu hỏi lớn, tuyển 10-12 người phỏng vấn (khách hiện tại, đã bỏ đi, chưa từng) | Chủ + 1 nhân viên | Voucher 0,1-0,3 triệu/người |
| 1 | 3-5 | Phỏng vấn + quan sát 2 buổi | 2 người | Giờ công |
| 2 | 6-7 | Tổng hợp: empathy map, POV, HMW | Cả nhóm 3-5 người | |
| 2 | 8 | Workshop ý tưởng + chọn (mẫu 2.9, rút gọn nửa ngày) | | |
| 2 | 9-10 | Prototype thô + thử 5 người, quyết định | | 1-5 triệu |

### 4.3. Khi nào KHÔNG nên dùng Design Thinking

- Vấn đề đã rõ, cần tối ưu chi phí/lợi nhuận (dùng phân tích dữ liệu, xem file 10).
- Khách hàng quá ít để phỏng vấn nhưng đòi hỏi tiêu chuẩn kỹ thuật cứng (B2B kỹ thuật cao): cần nghiên cứu kỹ thuật là chính.
- Không có nguồn lực làm 2 việc: gặp người dùng và thử prototype. Khi đó thà làm một việc đúng (phỏng vấn 8 người) hơn cả quy trình hình thức.

### 4.4. Kết hợp với các khung khác

- **Lean Startup** ([`01`](./01-lean-startup.md)): giả thuyết từ DT thành giả thuyết kiểm chứng định lượng, vòng Xây-Đo-Học.
- **MVP** ([`04`](./04-mvp-minimum-viable-product.md)), **PMF** ([`05`](./05-product-market-fit.md)), **Pivot** ([`07`](./07-pivot.md)): DT cho "đúng vấn đề và đúng cảm giác", file 05 cho "đúng thị trường".
- **Định vị/STP** và **Blue Ocean** ([`1-strategic-management/05-blue-ocean.md`](../1-strategic-management/05-blue-ocean.md)): empathy map nuôi Strategy Canvas bằng điểm đau thực của khách.

### 4.5. Lỗi thường gặp ở SME Việt Nam

1. Chủ quán là "người dùng đại diện": tin "tôi cũng là khách" → thiên lệch mạnh.
2. Phỏng vấn khách quen/nhân viên, bỏ qua người đã bỏ đi.
3. Dùng khảo sát Google Form với câu hỏi giả định thay vì phỏng vấn.
4. Làm prototype bằng cách thuê agency vài chục triệu trước khi hỏi khách.
5. Không lưu bằng chứng (ghi chú, ghi âm đã xin phép), khó lặp lại.
6. Không tính chi phí cơ hội và kinh tế đơn vị trước khi xây.

---

## V. Tools & Templates

### 5.1. Công cụ (giá tham khảo, có thể thay đổi; kiểm tra trang chính thức)

| Nhóm | Công cụ | Dùng để | Ghi chú giá |
|------|---------|---------|-------------|
| Ghi chú/tổng hợp | Google Sheets, Notion, Miro, FigJam | Empathy map, affinity, dot-voting | Có gói miễn phí giới hạn |
| Phỏng vấn/ghi âm | Google Meet/Zoom, điện thoại | Ghi âm có xin phép | Miễn phí/giá thấp |
| Prototype giao diện | Figma, Canva, Pencil + giấy | Mockup click được | Có gói miễn phí giới hạn |
| Prototype dịch vụ | Zalo OA, Google Forms, bảng giấy | Wizard of Oz | Gần 0 |
| Khảo sát | Google Forms, Typeform | Xác nhận định lượng sau phỏng vấn | Miễn phí/trả phí |
| Quản lý sprint | Trello, Notion | Theo dõi hành động | Miễn phí/giá thấp |

*Nhãn*: các quy trình công cụ trên ("Zalo OA thủ công", "Figma click-through") **chưa chạy thử** trong tài liệu này; mã Python đã chạy ở 2.10 và 3.4.7.

### 5.2. Template phiếu ghi phỏng vấn

```
Ngày/giờ: ____  Người phỏng vấn: ____  Người ghi: ____
Người được phỏng vấn (mã P01..): ____  Nhóm: [đang dùng | đã bỏ | chưa dùng]
Đã xin đồng ý ghi âm: [ ] có  [ ] không   Thời hạn lưu: ____
Tình huống lần gần nhất:      ________________________
Họ đã làm gì (hành vi):       ________________________
Trích dẫn nguyên văn nổi bật: "________________"
Mâu thuẫn nói vs làm:         ________________________
Nỗi đau (mã hóa)  | Lợi ích mong muốn (mã hóa)
Điều bất ngờ:                 ________________________
```

### 5.3. Template POV + HMW + chấm ý tưởng

```
POV: [người dùng cụ thể] cần [nhu cầu] bởi vì [insight bất ngờ]
HMW (5-10 câu): Làm thế nào để ...?
Ý tưởng | Chấm (dot) | Impact(1-5) | Effort(1-5) | I/E | Bằng chứng ủng hộ | Quyết định
```

### 5.4. Template kế hoạch kiểm thử prototype

| Mục | Nội dung |
|-----|----------|
| Câu hỏi lớn nhất cần trả lời | |
| Nhiệm vụ cho người dùng (2-3) | |
| Số người, nhóm (mỗi nhóm 3-5) | |
| Thước đo (hoàn thành, thời gian, lỗi, mức nghiêm trọng) | |
| Tiêu chí đạt/không đạt (đặt trước) | |
| Quyết định theo từng kết quả | Tiếp / sửa / quay lại Define / bỏ |

### 5.5. Template Design Sprint 5 ngày

Sử dụng bảng ở 2.8; mỗi ngày bắt đầu 10:00, kết thúc 17:00, có nghỉ; trước sprint: chọn nhóm 5-7 người, người ra quyết định (Decider), người điều phối (Facilitator), lên lịch 5 khách cho thứ Sáu, chuẩn bị phòng có tường trắng/bảng. Tài liệu chính thức: trang gv.com/sprint và sách *Sprint* (2016) - **cần đối chiếu**.

---

## VI. Bài tập thực hành

### Bài 1. Xác suất phát hiện vấn đề

Một ứng dụng đặt hàng có vấn đề A mà mỗi người dùng gặp với xác suất $p=0{,}20$. (a) Với $n=5$, xác suất vấn đề A được phát hiện ít nhất một lần? (b) Cần bao nhiêu người để đạt ≥ 90%?

**Đáp án.** (a) $1-(0{,}8)^5=1-0{,}32768=0{,}672$. (b) $0{,}8^n\le0{,}1\Rightarrow n\ge\ln0{,}1/\ln0{,}8=10{,}32$, nên $n=11$ ($1-0{,}8^{11}=0{,}914$). (Với 85% là $n=9$, đối chiếu bảng 2.7.1.)

### Bài 2. Phát hiện vs độ phổ biến

Trong 12 cuộc phỏng vấn, 4 người nhắc một nỗi đau. (a) Tỷ lệ mẫu? (b) Vì sao không kết luận "33% khách có nỗi đau này"?

**Đáp án.** (a) $4/12=33{,}3\%$. (b) Mẫu nhỏ, chọn không ngẫu nhiên; khoảng tin cậy rất rộng (Wilson 95% xấp xỉ 14%-61%, tính cùng cách như 2.10.3; có thể kiểm bằng `stats.binomtest(4,12).proportion_ci(method="wilson")`); chỉ dùng để xếp hạng chủ đề, không ước lượng tỷ lệ quần thể.

### Bài 3. Viết lại POV

Sửa POV "Khách cần menu đẹp hơn" thành POV tốt (người dùng + nhu cầu + insight).

**Đáp án mẫu.** "Nhân viên văn phòng gọi món trong giờ nghỉ 45 phút cần *chọn xong trong dưới 1 phút*, bởi vì họ đã bỏ đi nhiều lần khi thấy menu quá dài và hàng chờ không tiến." (Có người cụ thể, nhu cầu đo được, insight hành vi; không chứa giải pháp "menu đẹp".)

### Bài 4. Chấm ý tưởng

Ba ý tưởng: X (Impact 4, Effort 2), Y (Impact 5, Effort 5), Z (Impact 2, Effort 1). Tính điểm I/E và xếp hạng. Có nên chỉ nghe điểm?

**Đáp án.** X $=2{,}0$; Y $=1{,}0$; Z $=2{,}0$. X và Z cùng điểm: chọn X vì tác động tuyệt đối cao hơn. Y có tác động lớn nhất nhưng điểm thấp: không loại bỏ, có thể chia thành thử nghiệm nhỏ ("major project" kiểm tra bằng prototype rẻ trước). Không chỉ nghe điểm: I/E là phán đoán, cần ghi bằng chứng và xem lại sau test.

### Bài 5. Giá trị thông tin

Quyết định đầu tư $I=400$ triệu; nếu thành công $V=1.000$ triệu; prior 30%. Thử nghiệm giá 2 triệu có độ nhạy 80% và độ đặc hiệu 80%. (a) EV nếu đầu tư ngay? (b) EV nếu thử trước rồi quyết định?

**Đáp án.** (a) $0{,}3\times1000-400=-100$ → không đầu tư. (b) $P(\text{dương})=0{,}3\times0{,}8+0{,}7\times0{,}2=0{,}38$; hậu nghiệm $=0{,}24/0{,}38=0{,}6316$; EV dương $=0{,}6316\times1000-400=231{,}6$; kết quả âm: không đầu tư (0). EV $=0{,}38\times231{,}6-2=86{,}0$ triệu. Giá trị thông tin $\approx 86$ triệu (tính tay; kiểm bằng mã mục 2.10.4 thay số).

### Bài 6. Phân tích tình huống: workshop "sân khấu"

Công ty bạn tổ chức workshop 1 ngày với 12 người, chi phí giờ công $12\times1{,}5=18$ triệu, không phỏng vấn khách trước. Liệt kê 3 điểm cần sửa và kế hoạch 2 tuần thay thế.

**Đáp án mẫu.** (1) Thiếu bằng chứng người dùng → phỏng vấn 8-12 người trước. (2) Chọn ý tưởng theo chức vụ → bỏ phiếu im lặng + ghi lý do. (3) Không có bước tiếp theo → prototype thử 5 người trong 2 tuần, người chịu trách nhiệm, tiêu chí dừng. Kế hoạch: tuần 1 phỏng vấn/quan sát; tuần 2 workshop nửa ngày + prototype + test.

### Bài 7. Thiết kế thử nghiệm cho shop online

Shop bán đồ gia dụng nhận thấy giỏ hàng bị bỏ dở. Đề xuất 3 hoạt động Empathize, 1 prototype Wizard of Oz và tiêu chí đạt.

**Đáp án mẫu.** Empathize: gọi 8 khách bỏ giỏ (có xin đồng ý, xem 2.13), xem 5 phiên quay màn hình đã đồng ý (hoặc quan sát trực tiếp 5 người đặt thử), đọc 30 tin nhắn hỏi trước khi mua. Prototype: trả lời tin nhắn của người bỏ giỏ trong 10 phút bằng người thật kèm báo phí ship chính xác. Tiêu chí: tỷ lệ hoàn tất đơn trong nhóm được liên hệ so với nhóm không liên hệ (so sánh đồng thời, xem file A/B). Nếu cải thiện ≥ ngưỡng đặt trước và biên đủ trang trải công liên hệ, mới tự động hóa.

### Bài 8. Phê bình có căn cứ

Một đồng nghiệp nói "Design Thinking chứng minh làm tăng doanh thu 32%". Nêu ba câu hỏi để kiểm tra khẳng định.

**Đáp án mẫu.** (1) Nguồn là gì (McKinsey Design Index 2018 là *tương quan* trên ~300 công ty)? (2) Có nhóm đối chứng và kiểm soát yếu tố gây nhiễu (công ty giỏi thường đầu tư nhiều thứ)? (3) "Design Thinking" được đo thế nào - nhóm điểm thiết kế (design capabilities) khác với "đã làm workshop 5 bước". Kết luận: không dùng như bằng chứng nhân quả.

---

## PHỤ LỤC: CHECKLIST DESIGN THINKING TỔNG HỢP

### A. Checklist trước khi bắt đầu

- □ Câu hỏi/mục tiêu rõ ràng, đo được (ví dụ: "tăng lấp đầy khung 14-17h")
- □ Đã chọn đúng loại bài toán (vấn đề chưa rõ → DT; vấn đề đã rõ → tối ưu bằng dữ liệu)
- □ Có người chịu trách nhiệm và ngân sách thử nghiệm
- □ Kế hoạch tuyển 10-12 người (đa dạng, gồm người đã bỏ đi)
- □ Đã chuẩn bị mẫu đồng ý ghi âm; đối chiếu Luật 91/2025/QH15 và NĐ 356/2025 (**cần đối chiếu**)

### B. Empathize / Define

- □ Phỏng vấn về *lần gần nhất*, không hỏi giả định; có người ghi
- □ Có quan sát hành vi thật (≥ 2 buổi)
- □ Có trích dẫn nguyên văn, empathy map, tìm mâu thuẫn nói vs làm
- □ POV có người cụ thể + nhu cầu + insight; không chứa giải pháp
- □ HMW vừa độ rộng

### C. Ideate / Prototype / Test

- □ Brainwriting trước khi nói miệng; ≥ 20-30 ý tưởng
- □ Dot-voting độc lập; Impact/Effort kèm lý do
- □ Prototype ở mức rẻ nhất trả lời được câu hỏi lớn nhất
- □ Nhiệm vụ cụ thể, quan sát, think-aloud; không giải thích
- □ Ghi mỗi vấn đề kèm số người gặp và mức nghiêm trọng
- □ Chạy ≥ 2 vòng nhỏ; mỗi vòng người mới; có tiêu chí dừng đặt trước
- □ Không suy ra tỷ lệ phần trăm từ 5-12 người

### D. Kinh tế và kỷ luật

- □ Tính kinh tế đơn vị/hoàn vốn trước khi xây (ví dụ hoàn vốn app 85 triệu)
- □ Đo cả điểm và khoảng tin cậy; xét cận dưới
- □ Có bước tiếp theo, người chịu trách nhiệm, hạn chót sau workshop
- □ Kết nối đo định lượng ở file 01, 04, 05 (không dừng ở "khách nói thích")

### E. Đạo đức/pháp lý

- □ Thông tin rõ cho người tham gia; tối thiểu hóa dữ liệu; quyền rút lại
- □ Thỏa thuận quyền sử dụng sản phẩm sáng tạo của người tham gia (xem IP)
- □ Không dark patterns; không lừa dối quan trọng trong Wizard of Oz

### F. Bảng công thức/chỉ số tổng hợp

| Chỉ số | Công thức | Ý nghĩa |
|--------|-----------|----------|
| Xác suất phát hiện vấn đề với n người | $P=1-(1-p)^n$ | Mô hình Nielsen-Landauer 1993; $p$ thường lấy ≈ 0,31 nhưng phải kiểm chứng |
| Số người cần cho mức tin cậy $T$ | $n=\left\lceil \dfrac{\ln(1-T)}{\ln(1-p)}\right\rceil$ | $p=0{,}31$: 6 (85%), 9 (95%); $p=0{,}10$: 19 và 29 |
| Điểm ưu tiên ý tưởng | $\text{Điểm}=\dfrac{\text{Impact}}{\text{Effort}}$ | Phán đoán nhóm, ghi lý do |
| Wilson 95% cho tỷ lệ $k/n$ | công thức Wilson | Đo độ rộng của "8/12" |
| Giá trị thông tin của thử nghiệm | $EV_{test}-\max(EV_{now},0)$ với $EV_{test}=P(+)\max(V\cdot P(tốt|+)-I,0)+P(-)\max(V\cdot P(tốt|-)-I,0)-\text{chi phí thử}$ | Giá trị của việc thử trước khi đầu tư |
| Hoàn vốn thử nghiệm (tháng) | $\dfrac{\text{Chi phí thử}}{\text{Lãi gộp tăng thêm/tháng}}$ | Ví dụ Case 3.4: 2,8 tháng |
| Lãi gộp tăng thêm | $\Delta\text{lấp đầy}\times\text{bàn-giờ}\times\text{giá/bàn-giờ}\times\text{ngày}\times\text{biên}$ | Ví dụ: $0{,}092\times36\times23.000\times26\times0{,}58$ |
| Good-Turing coverage | $1-f_1/N$ | Mức "đã thấy" của vấn đề |
| Chao1 | $S_{obs}+f_1^2/(2f_2)$ | Ước lượng số vấn đề thực |

*Tài liệu tham khảo: Herbert A. Simon, The Sciences of the Artificial (1969); Stanford d.school (Hasso Plattner Institute of Design), mô hình 5 chế độ và Bootcamp Bootleg (cần đối chiếu ấn bản); Design Council, "The history of the Double Diamond" và "Framework for Innovation" (designcouncil.org.uk); Tim Brown, "Design Thinking", Harvard Business Review (2008) và IDEO.org HCD toolkit (cần đối chiếu); Jakob Nielsen & Thomas K. Landauer, "A Mathematical Model of the Finding of Usability Problems", INTERCHI '93; Jakob Nielsen, "Why You Only Need to Test with 5 Users", NN/g (2000) - nngroup.com/articles/why-you-only-need-to-test-with-5-users; Laura Faulkner, "Beyond the five-user assumption", Behavior Research Methods, Instruments, & Computers (2003); Jeff Sauro/James Lewis và Hwang & Salvendy (2010) về cỡ mẫu usability (thứ cấp, cần đối chiếu); Jake Knapp, John Zeratsky, Braden Kowitz, Sprint (Simon & Schuster, 2016) và gv.com/sprint; Natasha Jen, "Design Thinking is Bullshit", 99U (2017) và Design Observer; Lee Vinsel, "Design Thinking Is a Boondoggle", The Chronicle of Higher Education (21/5/2018); Jeanne Liedtka, "Why Design Thinking Works", HBR (2018); McKinsey, The Business Value of Design (2018); Clayton Christensen và cộng sự, Competing Against Luck; Anthony Ulwick, Outcome-Driven Innovation (HBR 2002) và Jobs to be Done: From Theory to Practice (2016); Rob Fitzpatrick, The Mom Test (2013); Alex Osborn, Applied Imagination (1953); Diehl & Stroebe (1987); Mullen, Johnson & Salas (1991); First Round Review, "How design thinking transformed Airbnb" và Paul Graham, "The Airbnbs" (paulgraham.com/airbnbs.html); Fortune, Axios, CBS News (1/9/2017) và Bloomberg (4/2017) về Juicero; Luật 91/2025/QH15 và NĐ 356/2025 về dữ liệu cá nhân (cần đối chiếu văn bản hiện hành). Tra cứu web ngày 22/12/2026; các số liệu và mốc ghi "cần đối chiếu" chưa được kiểm chứng ở nguồn gốc. Mọi ví dụ định lượng ở 2.10, 3.3, 3.4 là giả định minh họa, đã chạy bằng Python (numpy, scipy).*
