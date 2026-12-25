# 04. MVP (Minimum Viable Product) - Sản phẩm khả thi tối thiểu: công cụ để học nhanh nhất với chi phí thấp nhất

> **Mục tiêu**: Hiểu MVP là **một thí nghiệm kiểm chứng giả thuyết rủi ro nhất**, không phải "bản nháp rẻ tiền" hay "sản phẩm làm dở". Biết nguồn gốc thuật ngữ (Frank Robinson 2001, Steve Blank, Eric Ries), phân biệt *minimum - viable - lovable*, chọn đúng loại MVP (landing page/smoke test, explainer video, concierge, Wizard of Oz, pre-order/crowdfunding, single-feature, piecemeal, prototype) theo rủi ro cần kiểm chứng và chi phí; **đặt giả thuyết và tiêu chí thành công TRƯỚC khi chạy**, tính cỡ mẫu và khoảng tin cậy Wilson bằng mã; ưu tiên tính năng bằng Kano/MoSCoW/RICE; biết chuyển từ MVP sang sản phẩm mà không vỡ nợ kỹ thuật (technical debt). Chủ SME Việt Nam áp dụng được để thử sản phẩm F&B, đồ gia dụng, dịch vụ và thương mại điện tử với vài triệu đồng thay vì vài trăm triệu.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST MVP TỔNG HỢP](#phụ-lục-checklist-mvp-tổng-hợp)

> **Phân vai trong thư mục**: file này là **công cụ thực thi của vòng Build-Measure-Learn**. Triết lý và khung lý thuyết của Lean Startup (validated learning, innovation accounting, pivot-or-persevere) ở [`01-lean-startup.md`](./01-lean-startup.md); đồng cảm khách hàng và tạo prototype từ góc độ thiết kế ở [`02-design-thinking.md`](./02-design-thinking.md); khi MVP cho tín hiệu "sai hướng" thì quyết định đổi hướng ở [`07-pivot.md`](./07-pivot.md); đo "đã đủ khớp thị trường chưa" ở [`05-product-market-fit.md`](./05-product-market-fit.md); thử nghiệm tăng trưởng sau khi có sản phẩm ở [`06-growth-hacking.md`](./06-growth-hacking.md). Thiết kế thí nghiệm, SRM, peeking, kiểm định hai nhóm xem [`10-data-analytics-and-business-intelligence/08-ab-testing.md`](../10-data-analytics-and-business-intelligence/08-ab-testing.md); chọn KPI và dashboard theo dõi xem [`09-kpi-dashboard-design.md`](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md). Vòng đời sản phẩm xem [`2-marketing-management/09-product-life-cycle.md`](../2-marketing-management/09-product-life-cycle.md); định giá thử xem [`10-pricing-strategies.md`](../2-marketing-management/10-pricing-strategies.md); LTV/CAC xem [`03-customer-life-time-value.md`](../2-marketing-management/03-customer-life-time-value.md); NPV và đánh giá dự án xem [`3-financial-management/02-capital-budgeting.md`](../3-financial-management/02-capital-budgeting.md). Bản quyền/thương hiệu trước khi ra MVP công khai xem [`9-business-law-and-ethics/03-intellectual-property.md`](../9-business-law-and-ethics/03-intellectual-property.md); dữ liệu cá nhân của khách thử nghiệm xem [`07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md). Roadmap SME và Business Model Canvas ở [`quan-tri-doanh-nghiep-vua-va-nho.md`](../quan-tri-doanh-nghiep-vua-va-nho.md).

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà MVP giải quyết

Một chủ quán muốn bán "bánh granola ít đường cho người ăn kiêng". Cách làm truyền thống: thuê bếp, mua máy, đặt bao bì 5.000 hộp, làm website, chạy quảng cáo rồi mới biết khách có mua không. Tổng vốn có thể vài trăm triệu đồng. Nếu giả định "có đủ người trả 189.000 đ/hộp" sai, toàn bộ tiền và 6 tháng công sức mất trắng.

Nhìn từ góc độ rủi ro, một ý tưởng kinh doanh là **chuỗi giả định chưa được kiểm chứng**: có người thật sự gặp vấn đề này không, họ có chịu trả tiền không, ta có làm ra được không, kênh nào tiếp cận được họ với chi phí chấp nhận được. MVP là cách **kiểm chứng giả định rủi ro nhất trước, bằng nguồn lực nhỏ nhất**, để nếu sai thì sai rẻ và sai nhanh.

**Bằng chứng về rủi ro "không có nhu cầu thị trường"** - Báo chí kinh doanh thường dẫn con số "**42% startup thất bại vì không có nhu cầu thị trường (no market need)**", xuất phát từ phân tích các bài "khám nghiệm tử thi" (post-mortem) do nhà sáng lập tự viết, do CB Insights tổng hợp (khoảng 2014-2021). Các bài đưa tin ghi nhận cỡ mẫu không thống nhất: Time/Fortune nêu khoảng 101 bài post-mortem ban đầu, Entrepreneur nêu bản mở rộng 242 bài. **Tôi chưa đối chiếu được báo cáo gốc của CB Insights**, và đây là mẫu tự khai của những startup đã thất bại, không phải mẫu ngẫu nhiên của mọi startup, nên **chỉ dùng như gợi ý định tính**, không phải xác suất. Nguồn tường thuật: [Fortune 2014](https://fortune.com/2014/09/25/why-startups-fail-according-to-their-founders), [Inc.](https://www.inc.com/erik-sherman/42-percent-of-startups-that-fail-trip-over-this-one-critical-avoidable-point.html), [Entrepreneur](https://www.entrepreneur.com/article/308447).

### 1.2. Nguồn gốc thuật ngữ: Robinson, Blank, Ries

| Mốc | Người | Nội dung | Ghi chú nguồn |
|-----|-------|----------|---------------|
| **2001** | **Frank Robinson** (SyncDev) | Đặt tên và định nghĩa "Minimum Viable Product" trong phương pháp **"synchronous development"** - phát triển sản phẩm và khách hàng **song song**. MVP là sản phẩm "vừa đủ" cho cả nhà cung cấp lẫn khách hàng: đủ lớn để thúc đẩy áp dụng, hài lòng và doanh số, nhưng không phình to, rủi ro | [SK Murphy tổng hợp](https://www.skmurphy.com/blog/2017/04/24/frank-robinsons-minimum-viable-product-definition/); chưa tìm được bản gốc 2001 |
| 2005 | **Steve Blank** | *The Four Steps to the Epiphany* - phương pháp **Customer Development**: ra khỏi văn phòng, kiểm chứng giả thuyết với khách thật | Nền tảng cho cách dùng MVP trong startup |
| **2011** | **Eric Ries** | *The Lean Startup* phổ biến MVP: phiên bản sản phẩm cho phép nhóm **thu được lượng validated learning lớn nhất với nỗ lực ít nhất** | Cách hiểu phổ biến nhất hiện nay |

**Điểm đáng chú ý**: định nghĩa gốc của Robinson hướng tới **một sản phẩm thật, có thể bán**, với "thị trường khả thi tối thiểu" (Minimum Viable Market) gồm các phân khúc nhu cầu vừa phải, đại diện, tiếp cận được qua kênh sẵn có - **không phải smoke test**. Ries mở rộng và "hạ chuẩn" thành **bất cứ thứ gì giúp học được**, kể cả video hay landing page. Hai cách hiểu này khác nhau và đây là nguồn gốc nhiều tranh cãi: một số người nhầm "MVP = sản phẩm bán được" với "MVP = thí nghiệm". Tài liệu này dùng nghĩa **thí nghiệm học hỏi (Ries)** và gọi bản có thể bán thật là "MVP dạng sản phẩm" (loại single-feature ở mục 2.1).

### 1.3. Ba chữ trong MVP: Minimum - Viable - Lovable

| Thành tố | Nghĩa đúng | Nghĩa sai thường gặp |
|----------|-----------|----------------------|
| **Minimum** (tối thiểu) | Ít nhất để **trả lời được câu hỏi giả thuyết** với độ tin cậy chấp nhận được | "Làm cho nhanh/rẻ, cắt hết chất lượng" |
| **Viable** (khả thi) | Đủ để khách hàng mục tiêu **thật sự hoàn thành việc họ cần** (job-to-be-done) và đưa ra tín hiệu thật (trả tiền, quay lại) | "Chạy được trên máy tôi" |
| **Product** | Thứ khách trải nghiệm - có thể là dịch vụ làm thủ công, không nhất thiết là phần mềm/hàng hóa | "Phải là sản phẩm hoàn chỉnh có logo" |

**Skateboard - Car và "Lovable"** - Henrik Kniberg (Crisp, Thụy Điển) năm 2016 trong bài [*Making sense of MVP*](https://blog.crisp.se/2016/01/25/henrikkniberg/making-sense-of-mvp) dùng hình ảnh: khách cần di chuyển, đừng giao *bánh xe* rồi *khung xe* (vô dụng đến phút cuối), mà giao **ván trượt → xe đạp → xe máy → ô tô**, mỗi bước **dùng được** và học được. Ông cũng thấy chữ "viable" dễ bị hiểu sai nên đề xuất các tên thay thế như *Earliest Testable / Usable / Lovable Product*. Khái niệm **MLP (Minimum Lovable Product)** gắn với ý này: bản đầu tiên phải đủ tốt để khách *thích* chứ không chỉ "chịu được". (Ai là người đặt tên "MLP" đầu tiên tôi **chưa kiểm chứng được**; chỉ trích Kniberg.)

**Phê bình** (cần biết để không thần thánh hóa hình ảnh này): có tác giả cho rằng ẩn dụ ván trượt - ô tô **ngầm giả định** rằng sản phẩm cuối là tiến hóa từ ván trượt, trong khi thực tế một công ty ván trượt hiếm khi thành công ty ô tô: nhu cầu "đi lại đường dài" có thể cần *kiến trúc khác hẳn*. Chính Kniberg cũng than hình minh họa bị tách khỏi ngữ cảnh. Bài học: **chọn "ván trượt" sao cho nó kiểm chứng được nhu cầu cốt lõi, và sẵn sàng bỏ nó đi nếu hướng cuối cần kiến trúc khác**.

### 1.4. MVP không phải "bản nháp rẻ"

| Tiêu chí | MVP đúng nghĩa | "Bản nháp rẻ" |
|----------|----------------|----------------|
| Mục đích | Trả lời **một câu hỏi** đã nêu từ trước | "Ra được cái gì đó" |
| Tiêu chí thành công | Ngưỡng định lượng **đặt trước** | Không có / đặt sau khi thấy số |
| Chất lượng phần cốt lõi | Cao ở phần giá trị chính, **thô ở phần phụ** | Thô cả hai |
| Người dùng | Đúng khách mục tiêu, tín hiệu thật (tiền, thời gian) | Bạn bè, người quen khen |
| Kết cục | Quyết định: tiếp tục / đổi hướng / dừng | Tiếp tục vì "đã làm rồi" |

### 1.5. Vòng Build - Measure - Learn

```
          ┌──────────────── Ý TƯỞNG ─────────────────┐
          ▼                                           │
   [Giả thuyết rủi ro nhất]                    (Pivot / Persevere
          │  (viết trước, có ngưỡng)            / Stop)  ◄─ file 07
          ▼                                           ▲
   ┌────────────┐   Sản phẩm    ┌─────────────┐   Dữ liệu   ┌───────────┐
   │   BUILD    │ ───────────►  │   MEASURE   │ ─────────►  │   LEARN   │
   │ MVP nhỏ nhất│  khách dùng  │ So với ngưỡng│            │ Kết luận   │
   └────────────┘               └─────────────┘             └───────────┘
        ▲  Lập kế hoạch ngược: Learn → Measure → Build
        └─ Bắt đầu bằng "cần biết gì?", không phải "làm gì?"
```

Ries nhấn mạnh **lập kế hoạch ngược**: bắt đầu từ điều cần học, suy ra cần đo gì, rồi mới quyết định build gì. Chi tiết xem file 01.

### 1.6. MVP so với prototype, PoC, pilot, beta

| Khái niệm | Câu hỏi trả lời | Người dùng | Có thu tiền? |
|-----------|-----------------|------------|--------------|
| **Prototype** (mô hình thử) | Thiết kế/trải nghiệm có dễ dùng không? | Vài người thử có hướng dẫn | Thường không |
| **PoC** (Proof of Concept) | **Về mặt kỹ thuật** có làm được không? | Nội bộ | Không |
| **MVP** | Có **nhu cầu và sẵn sàng trả** không? | Khách thật mục tiêu | Nên có (hoặc cam kết tương đương) |
| **Pilot** | Vận hành quy mô nhỏ, môi trường thật có ổn không? | Một nhóm/khu vực | Có |
| **Beta** | Sản phẩm gần hoàn chỉnh còn lỗi gì? | Nhiều người dùng | Tùy |

### 1.7. Phê bình và giới hạn của tư duy MVP

Không nên coi MVP là "thần dược". Các phản biện hợp lý:

1. **Tín hiệu giả (false positive)**: người ta nhấp quảng cáo hay đăng ký email dễ hơn nhiều so với trả tiền. Cam kết càng "rẻ" (nhấp, thích), tín hiệu càng yếu (xem 2.10).
2. **Chất lượng thấp giết ý tưởng tốt**: nếu bản đầu quá tệ, khách bỏ đi và ta kết luận nhầm là "không có nhu cầu" (lỗi âm tính giả). Đây là lý do khái niệm "viable/lovable" tồn tại.
3. **Không phù hợp khi rủi ro an toàn/pháp lý cao**: thuốc, thiết bị y tế, thực phẩm chức năng, xây dựng, tài chính - "tối thiểu" không bao gồm bỏ qua quy định (xem 2.9, mục IV).
4. **Hiệu ứng mạng (network effects)**: sàn hai phía cần đủ người bán *và* người mua mới thấy giá trị; MVP "quá nhỏ" có thể không tạo được trải nghiệm thật (xem Airbnb, 3.4).
5. **Văn hóa "ra nhanh"**: có thể biến thành tích lũy sản phẩm dở dang và nợ kỹ thuật (xem 2.8).
6. **Thiên lệch người sống sót**: câu chuyện Dropbox, Buffer được kể nhiều vì **thành công**; vô số MVP tương tự thất bại không được kể.

---

## II. Chi tiết từng thành phần

### 2.1. Các loại MVP

#### 2.1.1. Bảng tổng quan

| Loại MVP | Là gì | Kiểm chứng chủ yếu | Chi phí tham khảo (SME VN) | Thời gian | Tín hiệu mạnh? |
|----------|-------|--------------------|----------------------------|-----------|-----------------|
| **Landing page / Smoke test** | Trang mô tả sản phẩm (chưa có) + nút hành động (đăng ký, đặt trước) + quảng cáo kéo traffic | Mong muốn (desirability), thông điệp, kênh | 3-10 triệu đồng | 1-3 tuần | Trung bình (yếu nếu chỉ thu email) |
| **Explainer video** | Video 1-3 phút minh họa sản phẩm chưa hoàn chỉnh | Mong muốn với sản phẩm khó giải thích | 0-15 triệu đồng | 1-4 tuần | Yếu-trung bình |
| **Concierge** | Làm dịch vụ **thủ công, từng khách**, khách biết đó là người làm | Giá trị cốt lõi, quy trình, sẵn sàng trả | 2-10 triệu đồng + công | 2-6 tuần | Mạnh (khách trả tiền thật) |
| **Wizard of Oz** | Giao diện trông như sản phẩm tự động, **phía sau là người làm**, khách không biết | Hành vi sử dụng thật của giao diện | 5-30 triệu đồng | 2-8 tuần | Mạnh |
| **Pre-order / Crowdfunding** | Thu tiền (cọc/đặt trước) trước khi sản xuất | Sẵn sàng trả tiền, giá, thị trường | 5-20 triệu đồng + hàng mẫu | 3-8 tuần | Rất mạnh |
| **Single-feature** | Làm **một** tính năng cốt lõi thật sự chạy được, bán thật | Giá trị cốt lõi, giữ chân | 20-150 triệu đồng | 1-3 tháng | Rất mạnh |
| **Piecemeal** | Lắp ráp từ công cụ/dịch vụ có sẵn (Google Form, Zalo, Sapo, Zapier) thành trải nghiệm | Quy trình, vận hành | 1-10 triệu đồng | 1-3 tuần | Mạnh |
| **Prototype** | Mô hình tương tác/vật lý ở mức thử, chưa phải bản bán | Khả dụng (usability), tính khả thi | 5-60 triệu đồng | 2-8 tuần | Trung bình |

*Các mức chi phí/thời gian là khoảng tham khảo do tôi ước tính cho SME Việt Nam, không phải số liệu thị trường được kiểm chứng; thực tế phụ thuộc ngành, đơn giá quảng cáo và công làm.*

#### 2.1.2. Landing page và smoke test

**Logic**: dựng trang như thể sản phẩm đã có, kéo khách mục tiêu đến, đo xem bao nhiêu % thực hiện hành động có giá trị. "Smoke test" (kiểm tra khói) mượn từ phần cứng: bật nguồn xem có khói không trước khi thử sâu. Ưu điểm: rẻ, nhanh, thử được nhiều thông điệp/giá song song. **Nhược điểm quan trọng**: đo ý định, không đo trải nghiệm; và có vấn đề đạo đức nếu khách tưởng hàng có sẵn. Luôn minh bạch: "Mở bán đợt đầu, giao dự kiến ngày X; hoàn tiền nếu hủy".

**Hành động từ yếu đến mạnh**: nhấp → xem giá → để email → để số điện thoại/Zalo → **đặt cọc/trả tiền** → mua lại. Càng cuối bậc thang càng tin được.

#### 2.1.3. Explainer video - Dropbox và chỗ cần thận trọng

Với sản phẩm khó mô tả bằng chữ, video 2-3 phút cho thấy "ra sao" thay vì "là gì". Ví dụ nổi tiếng là Dropbox (phân tích ở mục 3.1). **Cần tỉnh táo về việc kể lại**: (1) có hai video khác thời điểm (2007 và 2008) thường bị gộp thành một; (2) con số "5.000 → 75.000 người đăng ký trong một đêm" là **lời kể của chính nhà sáng lập**, không phải dữ liệu kiểm toán; (3) người xem là khán giả Digg/Hacker News - nhóm early adopter công nghệ, không đại diện thị trường đại chúng; (4) danh sách chờ không phải doanh thu; (5) một số bài hiện đại gọi video là "demo giả (fake)" - cách nói giật gân, các nguồn mô tả đó là bản demo trình diễn chức năng chưa hoàn thiện, không phải lừa dối.

#### 2.1.4. Concierge MVP

Bạn **trực tiếp làm dịch vụ** cho vài khách đầu tiên, khách biết rõ. Mục đích là *học quy trình và giá trị*, chưa phải tự động hóa. Ví dụ SME: muốn làm ứng dụng gợi ý thực đơn ăn kiêng → thay vì lập trình, một chuyên gia dinh dưỡng nhắn tin Zalo lập thực đơn cho 10 khách trả 299.000 đ/tuần. Nếu 10 khách không ai gia hạn, đừng làm ứng dụng.

#### 2.1.5. Wizard of Oz MVP

Như Concierge nhưng **khách tưởng hệ thống tự động**. Mục đích: kiểm chứng *hành vi* của khách với giao diện mà chưa tốn công lập trình. Rủi ro đạo đức/pháp lý: nếu thu thập dữ liệu cá nhân, người thật xử lý dữ liệu phải được thông báo phù hợp (xem Luật 91/2025/QH15 ở mục IV; **cần đối chiếu văn bản hiện hành**).

#### 2.1.6. Pre-order và Crowdfunding

Thu tiền trước là **tín hiệu mạnh nhất** vì khách bỏ tiền thật. Ở Việt Nam, hình thức phổ biến là **chốt đơn đặt trước theo đợt** (Facebook, Zalo, livestream), cọc một phần. Cần cam kết giao hàng, hoàn tiền rõ ràng, và đăng ký/thông báo website thương mại điện tử khi bán trên website riêng theo quy định (cần đối chiếu Nghị định về thương mại điện tử hiện hành). Crowdfunding **dạng thưởng (reward-based)** là pre-order có thêm yếu tố quảng bá; crowdfunding **góp vốn/cổ phần** liên quan quy định về chào bán chứng khoán - cần tư vấn pháp lý, không được áp dụng máy móc từ nước ngoài.

#### 2.1.7. Single-feature MVP

Làm **một** tính năng thật sự hoạt động cho một nhóm khách rất hẹp. Ví dụ: ứng dụng đặt cơm văn phòng chỉ làm "đặt cơm trưa tòa nhà A, thanh toán chuyển khoản". Phù hợp khi rủi ro chính là **chất lượng thực thi** và **giữ chân**, mà smoke test/concierge không đo được.

#### 2.1.8. Piecemeal MVP

Ghép sẵn nhiều công cụ có sẵn thành trải nghiệm: Google Form (đặt hàng) + Zalo OA (chăm sóc) + Google Sheet (đơn) + chuyển khoản VietQR. Khách thấy một dịch vụ liền mạch; bạn chưa viết dòng mã nào. Nhược điểm: khó mở rộng, dữ liệu rải rác - chấp nhận được vì mục tiêu là học.

#### 2.1.9. Prototype

Mô hình tương tác (Figma) hoặc vật lý (in 3D, mẫu thủ công) để kiểm chứng khả dụng và tính khả thi. Nối với giai đoạn *Prototype/Test* của Design Thinking (file 02). **Lưu ý**: prototype tốt đo "dễ dùng", nhưng không chứng minh "sẽ trả tiền" - nên ghép với cam kết (cọc, hợp đồng thư ý định).

### 2.2. Chọn loại MVP theo rủi ro cần kiểm chứng và chi phí

Không có "MVP tốt nhất"; có **MVP rẻ nhất trả lời được câu hỏi rủi ro nhất**. Phân loại rủi ro (theo cách nhìn phổ biến trong thiết kế sản phẩm, gồm 4 rủi ro):

| Rủi ro | Câu hỏi | MVP phù hợp |
|--------|---------|-------------|
| **Desirability** (có ai muốn?) | Khách có vấn đề và muốn giải pháp này không? | Landing page, video, phỏng vấn + cam kết |
| **Viability** (có kiếm tiền được?) | Giá, biên lợi nhuận, CAC có khả thi? | Pre-order, concierge có thu tiền, thử giá |
| **Feasibility** (làm được không?) | Công nghệ/vận hành/pháp lý làm được không? | PoC, prototype, piecemeal |
| **Usability** (dùng có dễ không?) | Khách tự dùng được không? | Prototype, Wizard of Oz |

**Cây quyết định rút gọn**:

```
Rủi ro lớn nhất là gì?
 ├─ "Có ai muốn không?" ────► Thông điệp/giá chưa rõ? ─► Landing page + ads
 │                           Khó giải thích?         ─► Video
 ├─ "Họ có trả tiền không?"─► Pre-order / cọc / concierge có thu phí
 ├─ "Làm có được không?" ───► PoC / piecemeal / prototype vật lý
 └─ "Dùng có dễ không?" ────► Prototype / Wizard of Oz
Chi phí kiểm chứng ≤ ~5-10% ngân sách dự kiến của bản đầy đủ? Nếu không, tìm loại rẻ hơn.
```

*Ngưỡng 5-10% là quy tắc kinh nghiệm của tôi, không phải chuẩn khoa học.*

### 2.3. Đặt giả thuyết và tiêu chí thành công TRƯỚC khi chạy

#### 2.3.1. Vì sao phải viết trước?

Nếu ngưỡng thành công đặt **sau** khi thấy dữ liệu, ta sẽ vô thức "khớp" ngưỡng với kết quả (thiên lệch xác nhận): CVR 1,2% thì "cũng ổn so với ngành", 0,5% thì "do quảng cáo chưa tối ưu". Đặt trước buộc chúng ta tự hỏi: *kết quả nào sẽ làm tôi từ bỏ?* Nếu không có kết quả nào làm bạn từ bỏ, bạn không đang làm thí nghiệm mà đang tìm lý do làm tiếp.

#### 2.3.2. Mẫu thẻ giả thuyết

```
THẺ GIẢ THUYẾT MVP
1. Giả định rủi ro nhất: "..."
2. Khách mục tiêu (cụ thể): "..."
3. Thí nghiệm / loại MVP: "..."
4. Chỉ số chính + định nghĩa chính xác: "đặt cọc ≥ 50.000đ / lượt nhấp trang"
5. Ngưỡng:  GO nếu ...  |  DỪNG nếu ...  |  MỞ RỘNG THỬ nếu ở giữa
6. Cỡ mẫu / ngân sách / thời hạn tối đa: "..."
7. Guardrail (không được xấu đi): "..."
8. Quyết định gắn với kết quả: "Nếu GO thì ...; nếu DỪNG thì ..."
```

#### 2.3.3. Kịch bản ngưỡng (3 vùng)

Thay vì một ngưỡng cứng "đạt/không đạt", dùng **ba vùng** dựa trên khoảng tin cậy:

| Vùng | Điều kiện (ví dụ ngưỡng 2%) | Hành động |
|------|-----------------------------|-----------|
| **GO** | Cận **dưới** khoảng tin cậy ≥ ngưỡng (hoặc kiểm định bác bỏ H₀) | Đi tiếp bước kế (làm thật/mở rộng) |
| **DỪNG** | Cận **trên** < ngưỡng | Dừng hoặc đổi giả thuyết (pivot, file 07) |
| **KHÔNG KẾT LUẬN** | Ngưỡng nằm trong khoảng tin cậy | Mở rộng mẫu (nếu còn rẻ) hoặc đổi thiết kế |

Ưu điểm: thừa nhận **vùng xám** thay vì ép nhị phân; tránh kết luận từ vài chục lượt.

### 2.4. Cỡ mẫu tối thiểu, kiểm định tỷ lệ chuyển đổi và khoảng tin cậy Wilson

#### 2.4.1. Vì sao không dùng khoảng tin cậy "thường" (Wald)?

Với tỷ lệ nhỏ và mẫu nhỏ (rất hay gặp ở MVP: vài trăm lượt, CVR 1-5%), công thức $\hat{p} \pm z\sqrt{\hat{p}(1-\hat{p})/n}$ cho khoảng sai: khi $\hat p = 0$ độ rộng bằng 0 (nghĩa là "chắc chắn 0%" - vô lý), và độ phủ thực tế thấp hơn mức danh nghĩa. **Edwin B. Wilson** (1927) đề xuất khoảng khác, tính từ bất phương trình thay vì thay ước lượng vào căn bậc hai, cho độ phủ tốt hơn với mẫu nhỏ:

$$\text{CI}_{\text{Wilson}} = \frac{\hat{p} + \dfrac{z^2}{2n} \pm z\sqrt{\dfrac{\hat{p}(1-\hat{p})}{n} + \dfrac{z^2}{4n^2}}}{1 + \dfrac{z^2}{n}}$$

Trong đó $\hat p = x/n$ (số hành động / số lượt), $z$ = 1,96 cho mức tin cậy 95%. Khi $x = 0$ khoảng vẫn có cận trên > 0, ví dụ 0/300 → [0%; 1,26%] (tính bằng mã), đúng trực giác "không thấy ai trong 300 thì tỷ lệ thật khó trên ~1,3%".

#### 2.4.2. Kiểm định một phía và cỡ mẫu

Câu hỏi MVP thường là: *tỷ lệ chuyển đổi thật có **vượt ngưỡng tối thiểu** $p_0$ không?* Dùng kiểm định nhị thức chính xác một phía: $H_0: p \le p_0$, $H_1: p > p_0$. Số đơn tối thiểu $k$ để bác bỏ $H_0$ ở mức $\alpha$ là $k$ nhỏ nhất thỏa $P(X \ge k \mid p_0) \le \alpha$. **Độ mạnh (power)** là xác suất đạt $\ge k$ khi tỷ lệ thật là $p_1$ (kịch bản ta mong). Lý thuyết sai số loại I/II xem [`06-statistical-analysis.md`](../10-data-analytics-and-business-intelligence/06-statistical-analysis.md); thiết kế thí nghiệm hai nhóm xem file 08 của thư mục đó - ở đây chỉ làm trường hợp **một nhóm so với ngưỡng**.

**Cỡ mẫu theo độ rộng khoảng tin cậy (Wilson 95%, nửa độ rộng ≤ h)** - tính bằng mã:

| Tỷ lệ kỳ vọng $p$ | Nửa độ rộng mong muốn $h$ | Số lượt tối thiểu $n$ |
|-------------------|---------------------------|----------------------|
| 5% | ±2 điểm % | **469** |
| 5% | ±1 điểm % | **1.838** |
| 3% | ±1 điểm % | **1.143** |
| 10% | ±3 điểm % | **388** |

**Cỡ mẫu theo kiểm định ngưỡng (α = 5% một phía, power ≥ 80%)** - tính bằng mã:

| $H_0$: ngưỡng tối thiểu $p_0$ | $H_1$: kỳ vọng $p_1$ | Số lượt $n$ | Cần ≥ $k$ hành động |
|-------------------------------|----------------------|-------------|----------------------|
| 2% | 4% | **424** | 14 |
| 3% | 6% | **282** | 14 |
| 5% | 10% | **169** | 14 |
| 2% | 3% | **1.469** | 39 |

Nhận xét: **phân biệt ngưỡng sát nhau tốn mẫu rất lớn** (2% vs 3% cần ~3,5 lần mẫu so với 2% vs 4%). Nếu ngân sách không đủ cho mẫu đó, hoặc nới ngưỡng (chỉ cần biết "có ít nhất mức khá không"), hoặc chọn MVP tín hiệu mạnh hơn (pre-order) để cần ít mẫu hơn.

#### 2.4.3. Mã Python (đã chạy, numpy/scipy)

Mã sau đã chạy bằng `/stock-analysist/.venv/bin/python`; số trong tài liệu lấy từ đầu ra của nó (case 3.7 dùng $n=1714$, $x=51$):

```python
from math import sqrt
from scipy import stats

def wilson(x, n, conf=0.95):
    """Khoang tin cay Wilson cho ty le x/n."""
    z = stats.norm.ppf(1 - (1 - conf) / 2)
    p, d = x / n, 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / d
    half = z * sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / d
    return centre - half, centre + half

def critical_k(n, p0, alpha=0.05):
    """So don dat toi thieu de bac bo H0: p <= p0 (nhi thuc chinh xac, mot phia)."""
    k = 0
    while stats.binom.sf(k - 1, n, p0) > alpha:
        k += 1
    return k

def design(p0, p1, alpha=0.05, power=0.80):
    """Co mau n nho nhat sao cho P(X>=k | p1) >= power."""
    for n in range(20, 20000):
        k = critical_k(n, p0, alpha)
        if stats.binom.sf(k - 1, n, p1) >= power:
            return n, k

n, x = 1714, 51
print("Wilson 51/1714:", [round(v * 100, 2) for v in wilson(x, n)])
k = critical_k(n, 0.02)
print("k toi han:", k, "| power @3%:", round(stats.binom.sf(k - 1, n, 0.03), 3),
      "| power @4%:", round(stats.binom.sf(k - 1, n, 0.04), 3))
print("p-value (H0: 2%):", round(stats.binom.sf(x - 1, n, 0.02), 4))
print("Thiet ke 2% vs 3%:", design(0.02, 0.03))
print("Thiet ke 2% vs 4%:", design(0.02, 0.04))
```

Đầu ra thực tế:

```
Wilson 51/1714: [2.27, 3.89]
k toi han: 45 | power @3%: 0.836 | power @4%: 0.999
p-value (H0: 2%): 0.0041
Thiet ke 2% vs 3%: (1469, 39)
Thiet ke 2% vs 4%: (424, 14)
```

#### 2.4.4. Cảnh báo khi đọc kết quả

- **Không "nhìn giữa chừng rồi dừng khi đẹp"** (peeking) - làm tăng dương tính giả; cố định $n$ hoặc ngân sách trước (xem file 08, mục 2.6 của thư mục 10).
- **Traffic phải đúng khách mục tiêu**: quảng cáo nhắm sai đối tượng cho CVR thấp dù sản phẩm tốt.
- **Chọn ngưỡng từ kinh tế đơn vị, không từ "ngành thường là 2-3%"**: ngưỡng hợp lý là CVR tối thiểu để CAC nhỏ hơn đóng góp biên (xem case 3.7).

### 2.5. Ưu tiên tính năng: Kano, MoSCoW, RICE

#### 2.5.1. Vì sao cần khung ưu tiên?

MVP đòi hỏi *cắt*. Cắt theo cảm tính thường giữ lại cái "mình thích" và bỏ cái khách cần. Ba khung dưới đây bổ sung nhau: **Kano** cho biết *tính năng nào tạo cảm xúc gì*, **MoSCoW** chia *bắt buộc/nên/có thể/không*, **RICE** cho *điểm số để xếp hạng*.

#### 2.5.2. Mô hình Kano

**Noriaki Kano** (Đại học Khoa học Tokyo, 1984) đề xuất phân loại tính năng theo quan hệ giữa *mức đáp ứng* và *mức hài lòng*: không tuyến tính.

| Loại | Đặc điểm | Có thì | Không có thì | Với MVP |
|------|----------|--------|--------------|---------|
| **Must-be (bắt buộc)** | Khách coi là đương nhiên | Không khen | Rất bực | **Phải có** ở mức đủ dùng (phần "viable") |
| **One-dimensional (tuyến tính)** | Càng nhiều càng hài lòng | Hài lòng tăng dần | Bực dần | Chọn 1-2 cái cốt lõi |
| **Attractive (thú vị)** | Khách không mong, có thì "wow" | Rất thích | Không biết thiếu | 1 điểm "lovable" nhỏ |
| **Indifferent (thờ ơ)** | Không ai quan tâm | Không đổi | Không đổi | **Cắt ngay** |
| **Reverse (ngược)** | Có thì khách khó chịu | Giảm hài lòng | Tốt hơn | Tránh |

Cách thu thập: hỏi mỗi tính năng hai câu - "nếu **có** thì bạn thấy sao?" và "nếu **không có** thì bạn thấy sao?", rồi tra bảng đánh giá Kano. Lưu ý: tính năng thú vị **dần biến thành bắt buộc** theo thời gian (Wi-Fi miễn phí ở quán cà phê).

#### 2.5.3. MoSCoW

| Nhóm | Ý nghĩa | Quy tắc MVP |
|------|---------|-------------|
| **Must have** | Thiếu thì sản phẩm không dùng được/không kiểm chứng được | Chỉ những thứ trả lời câu hỏi thí nghiệm |
| **Should have** | Quan trọng nhưng có cách tạm | Hoãn sang bản 2 |
| **Could have** | Làm tốt nhưng không bắt buộc | Chỉ khi dư nguồn lực |
| **Won't have (this time)** | Nhất trí **không** làm lần này | Ghi rõ để khỏi bị đưa vào lén |

Quy tắc kinh nghiệm: nếu "Must" chiếm hơn ~60% công việc dự kiến thì có lẽ bạn đang làm sản phẩm đầy đủ, không phải MVP (ngưỡng 60% là kinh nghiệm của tôi).

#### 2.5.4. RICE

Khung chấm điểm do nhóm sản phẩm Intercom phổ biến (khoảng 2016-2018; công thức lan rộng, bạn nên coi là quy ước chứ không phải định lý):

$$\text{RICE} = \frac{R \times I \times C}{E}$$

| Biến | Ý nghĩa | Thang thường dùng |
|------|---------|-------------------|
| $R$ (Reach) | Số người bị tác động trong một kỳ | Số tuyệt đối (khách/tháng) |
| $I$ (Impact) | Mức tác động lên mục tiêu | 3 = rất lớn, 2 = lớn, 1 = vừa, 0,5 = nhỏ, 0,25 = rất nhỏ |
| $C$ (Confidence) | Mức tự tin vào ước lượng $R$, $I$ | 100% / 80% / 50% |
| $E$ (Effort) | Công sức (người-tuần) | Số người-tuần |

**Vì sao chia cho $E$ và nhân $C$?** Phần chia $E$ là logic "lợi ích trên đơn vị chi phí" (giống chỉ số PI khi xếp dự án); phần nhân $C$ phạt các ý tưởng dựa trên cảm tính - ý tưởng "hay nhưng chưa có bằng chứng" bị hạ điểm. **Giới hạn**: $I$ và $C$ vẫn do con người chấm nên dễ bị "chỉnh số"; RICE là công cụ **ép trao đổi** chứ không thay quyết định.

**Ví dụ (giả định minh họa)** - backlog cửa hàng bánh granola online, tính bằng mã:

| Tính năng | R | I | C | E | RICE |
|-----------|---|---|---|---|------|
| Đặt hàng qua Zalo/COD | 800 | 2 | 80% | 1 | **1.280** |
| Thanh toán VNPay QR | 800 | 1,5 | 50% | 3 | 200 |
| Trang đánh giá của khách | 400 | 1 | 50% | 2 | 100 |
| App di động | 800 | 2 | 50% | 12 | 66,7 |
| Gợi ý sản phẩm bằng AI | 800 | 0,5 | 30% | 6 | 20 |

Đầu ra mã khớp (1.280 → 200 → 100 → 66,7 → 20). Kết luận: MVP chỉ cần dòng 1; dòng 2-3 vào bản 2; app và AI chưa làm. Chú ý: kết quả này **nhạy với $C$** - đổi $C$ của "Thanh toán VNPay QR" lên 100% thì điểm = 400, vẫn thua dòng 1; nhưng đổi $E$ của "App" xuống 4 thì điểm = 200: nên kiểm tra độ nhạy trước khi tin.

### 2.6. Backlog tối thiểu và bản đồ câu chuyện người dùng

**Bản đồ câu chuyện (User Story Mapping)** (Jeff Patton, thập niên 2010 - tên và nội dung theo cách phổ biến, chưa đối chiếu nguồn gốc): xếp các bước của hành trình khách theo trục ngang (Khám phá → Chọn → Đặt → Nhận → Dùng → Mua lại), các tính năng chồng dọc theo mức ưu tiên; **cắt ngang một đường** để lấy "lát mỏng đi hết hành trình" làm MVP - đây chính là ý "ván trượt đi được từ A đến B".

```
Khám phá   Chọn      Đặt hàng    Nhận hàng   Dùng      Mua lại
 ─────────────────── ĐƯỜNG CẮT MVP ───────────────────────────
 Fanpage    Ảnh+giá  Zalo/COD    Ship nội    Hỏi ý     Nhắn lại
                                  quận        kiến
 ─────────────────── BẢN 2 ──────────────────────────────────
 SEO        So sánh  VNPay QR    Ship toàn   Đánh giá  Thành viên
                                  quốc
 ─────────────────── SAU NÀY ────────────────────────────────
 Influencer  AI gợi ý  App        Theo dõi    Cộng đồng  Đăng ký
```

**Backlog tối thiểu**: mỗi mục có (1) người dùng nào, (2) họ làm được gì, (3) tiêu chí chấp nhận, (4) giả thuyết nó phục vụ. Mục nào **không gắn với giả thuyết** thì không thuộc MVP.

### 2.7. Thời gian - chi phí - độ tin cậy

Mỗi MVP là sự đánh đổi ba trục: **thời gian, chi phí, độ mạnh của bằng chứng**. Bảng so sánh *chi phí cho mỗi lần kiểm chứng* (số liệu minh họa cho một sản phẩm lớn hơn case 3.7, nơi làm đầy đủ chỉ cần 120 triệu; mức chi phí là ước tính giả định):

| Phương án kiểm chứng | Chi phí (đ) | Thời gian | Bằng chứng thu được |
|----------------------|-------------|-----------|---------------------|
| Landing page + quảng cáo | 6.000.000 | 2 tuần | CVR đặt trước theo kênh |
| Concierge 10 khách | 3.000.000 + công | 3 tuần | Tỷ lệ gia hạn, phản hồi sâu |
| Prototype vật lý | 40.000.000 | 8 tuần | Khả dụng, nhưng chưa chắc trả tiền |
| Làm đầy đủ rồi bán | 250.000.000 | 16 tuần | Mọi thứ, nhưng quá muộn để sai rẻ |

Tư duy: **mỗi đồng chi cho thí nghiệm đổi lấy "thông tin giảm bất định"**. Nếu xác suất ý tưởng sai là 50% và bản đầy đủ tốn 250 triệu, thì thí nghiệm 6 triệu loại bỏ rủi ro đáng giá cỡ $0{,}5 \times 250 = 125$ triệu kỳ vọng (một ước tính thô minh họa, giả định thí nghiệm phát hiện đúng ý tưởng sai). Đây là lập luận giá trị thông tin (Value of Information) - mở rộng xem [`3-financial-management/02-capital-budgeting.md`](../3-financial-management/02-capital-budgeting.md).

### 2.8. Từ MVP sang sản phẩm và nợ kỹ thuật (technical debt)

**Ward Cunningham** (1992) ví việc viết mã nhanh-bẩn như **vay nợ**: được tốc độ hôm nay, trả **lãi** bằng chi phí sửa đổi về sau. MVP *cố ý* chấp nhận nợ để học; vấn đề là **không trả**.

Mô hình đơn giản: nếu chi phí bảo trì tăng 5%/tháng do nợ chưa trả, sau 12 tháng chi phí gấp $1{,}05^{12} \approx 1{,}80$ lần (tính bằng mã; mức 5% là giả định minh họa).

| Việc | Giữ lại từ MVP? | Ghi chú |
|------|-----------------|---------|
| Quy trình đã chứng minh (concierge) | Có | Tự động hóa dần từng bước đau nhất |
| Mã/hạ tầng làm nhanh | **Thường bỏ/viết lại** phần lõi | Lập kế hoạch "trả nợ" trước khi mở rộng |
| Dữ liệu khách và phản hồi | Có | Tuân thủ quyền dữ liệu cá nhân |
| Thương hiệu/tên miền/IP | Có | Kiểm tra đăng ký nhãn hiệu (file 03 thư mục 9) |
| Cách làm "thủ công không mở rộng" | Dần thay | Chỉ tự động hóa phần lặp lại nhiều |

**Dấu hiệu nên chuyển từ MVP sang xây thật**: (1) tín hiệu vượt ngưỡng đặt trước ở nhiều đợt, (2) giữ chân/mua lại ổn, (3) biên đóng góp dương ở quy mô nhỏ, (4) chi phí thủ công vượt chi phí tự động hóa. Sau đó, đo mức khớp thị trường bằng các chỉ số ở [`05-product-market-fit.md`](./05-product-market-fit.md).

### 2.9. MVP theo loại hình

| Loại hình | Cách làm MVP gợi ý | Điều cần cẩn trọng |
|-----------|--------------------|---------------------|
| **Phần cứng / đồ gia dụng** | Prototype vật lý, bản in 3D, pre-order/crowdfunding dạng thưởng, "bản thủ công" 20-50 chiếc | Chi phí sản xuất đồ khuôn rất cao; chứng nhận an toàn/hợp quy; **đừng over-engineer** (case Juicero 3.5) |
| **Dịch vụ** | Concierge, Wizard of Oz, thử 5-10 khách trả phí | Chất lượng phụ thuộc người; khó mở rộng |
| **B2B** | Thư ý định (LOI), thí điểm miễn/giảm phí có thời hạn, phỏng vấn mua hàng, "thiết kế cùng khách" | Chu kỳ bán dài, người ra quyết định ≠ người dùng; ít khách nên **không thể dùng thống kê mẫu lớn** - dùng bằng chứng định tính + cam kết có ký |
| **F&B** | Bán thử theo lô nhỏ, pop-up/quầy tạm, đặt trước theo đợt, menu rút gọn | **An toàn thực phẩm bắt buộc**: giấy phép/điều kiện cơ sở, nhãn mác, truy xuất nguồn gốc - không "MVP" bỏ qua (cần đối chiếu quy định hiện hành) |
| **Thương mại điện tử SME** | Dropshipping thử, đăng bán trên sàn/Facebook trước khi nhập hàng, pre-order | Chất lượng và giao hàng quyết định đánh giá; tuân thủ quy định quảng cáo, bán hàng online |
| **Phần mềm/SaaS** | Landing page + concierge + piecemeal; chỉ mã hóa khi có người trả tiền | Dữ liệu người dùng, bảo mật; nợ kỹ thuật |

### 2.10. Các sai lầm thường gặp

1. **MVP quá nhỏ không đo được**: 30 lượt truy cập, 1 đơn → không kết luận được gì. Khắc phục: tính cỡ mẫu (2.4), hoặc dùng tín hiệu mạnh hơn.
2. **MVP quá lớn**: 6 tháng làm "MVP" với 15 tính năng - đó là sản phẩm. Khắc phục: MoSCoW, "Won't have", hạn chót cứng.
3. **Nhầm sở thích với nhu cầu**: "Hay đấy!" ≠ "Tôi trả tiền". Khắc phục: yêu cầu cam kết (cọc, thanh toán, hợp đồng LOI, giới thiệu 2 người).
4. **False positive từ bạn bè/người quen**: người thân không muốn làm bạn buồn nên nói "sẽ mua". Ví dụ minh họa (giả định, mục 3.7): 14/40 người quen nói "sẽ mua" (35%, Wilson 22,1%-50,5%) nhưng người lạ chỉ chuyển đổi ~3% (Wilson 2,27%-3,89%) - chênh một bậc độ lớn. Khắc phục: kiểm chứng với **người lạ đúng chân dung**, không hỏi "bạn có thích không" mà hỏi "bạn trả bao nhiêu và khi nào".
5. **Đo vanity metrics** (lượt thích, lượt xem) thay vì hành vi có giá trị.
6. **Không đặt ngưỡng trước** (2.3).
7. **Bỏ qua kinh tế đơn vị**: CVR đẹp nhưng CAC > lợi nhuận biên (case 3.7).
8. **Thử nhiều thứ cùng lúc**: đổi giá, thông điệp, kênh một lúc → không biết nguyên nhân. Xem nguyên tắc ngẫu nhiên hóa ở file 08 (thư mục 10).
9. **Bỏ qua pháp lý/đạo đức**: thu tiền không giao hàng, thu dữ liệu không thông báo - hậu quả pháp lý và uy tín.
10. **Không quyết định**: có dữ liệu rồi mà vẫn "để xem thêm" - chi phí cơ hội. Gắn quyết định vào thẻ giả thuyết.

---

## III. Case Studies thực tế

> **Quy ước**: Case quốc tế dưới đây dựa vào nguồn công khai (đã ghi liên kết). Những chi tiết chỉ có một nguồn hoặc là lời kể của nhân vật được ghi rõ "lời kể", "chưa kiểm chứng". Case 3.6 là mô hình ẩn danh ở Việt Nam. Case 3.7 là **tình huống tự thiết kế - giả định minh họa**, toàn bộ số liệu tính bằng mã.

### 3.1. Case thành công: Dropbox - video giải thích làm "MVP" (2007-2008)

#### Bối cảnh

Drew Houston (nhà sáng lập Dropbox) nhận ra cách đồng bộ tệp giữa máy tính khó dùng. Vấn đề của sản phẩm đồng bộ tệp: **khó giải thích bằng chữ** ("mọi tệp luôn có mặt ở mọi máy") và **khó làm demo thật** vì phải xử lý nhiều hệ điều hành. Rủi ro lớn nhất không phải kỹ thuật (đã có prototype) mà là **"có đủ người quan tâm để biết có cần xây tiếp không?"**.

#### Số liệu (lời kể của nhà sáng lập, nguồn thứ cấp)

- Video demo khoảng **3 phút**, Houston tự thuyết minh khi thao tác màn hình, cài **Easter egg** cho khán giả Digg (trích: [TechCrunch 2011](https://techcrunch.com/2011/10/19/dropbox-minimal-viable-product)).
- Houston kể: danh sách chờ beta tăng **từ 5.000 lên 75.000 người "literally overnight"**; video đạt hơn **10.000 lượt Digg trong 24 giờ**; có hơn trăm nghìn lượt vào website.
- Các nguồn thứ cấp: video đầu đăng trên **Hacker News ngày 5/4/2007** khi nộp hồ sơ Y Combinator; bước nhảy 5.000 → 75.000 gắn với **video thứ hai, tháng 3/2008** lúc mở beta kín; một số nguồn nói đội kỳ vọng tối đa khoảng 15.000 (**chưa kiểm chứng**).

#### Phân tích từng bước

1. **Hệ số tăng**: $75.000 / 5.000 = 15$ lần so với danh sách trước; so với kỳ vọng 15.000 thì $75.000 / 15.000 = 5$ lần (tính bằng mã). *Chi phí đăng ký rất thấp (để email) nên đây là tín hiệu "quan tâm", không phải "trả tiền".*
2. **Chất lượng tín hiệu**: video nhắm đúng nhóm early adopter công nghệ (Digg/HN). Tín hiệu mạnh với nhóm đó, **chưa chứng minh** nhu cầu đại chúng.
3. **Có phải MVP đúng nghĩa không?** Dropbox có prototype chạy được; video chỉ là *cách trình diễn*. Khác với Wizard of Oz (không có phần mềm thật) nên gọi là "MVP dạng video" chỉ đúng một phần: nó kiểm chứng **mong muốn**, không kiểm chứng **khả năng vận hành quy mô lớn**.
4. **Phản biện**: một phần bước nhảy có thể do hiệu ứng kênh (Digg thời cao điểm) và kỹ năng kể chuyện của người sáng lập; khó tái tạo cho SME không có cộng đồng sẵn.

#### Diễn giải ý nghĩa kinh doanh

Điểm đáng giá không phải con số 75.000, mà **phương pháp**: dùng cách rẻ nhất (video tự quay) để thử *một giả định* (người dùng công nghệ muốn giải pháp này). Giá trị thực: biết có đủ cầu để dốc sức xây sản phẩm.

#### Bài học và hành động

- Với sản phẩm khó giải thích: video thật ngắn + kêu gọi hành động rõ ràng.
- **Đo thứ khó giả**: so sánh danh sách chờ → đặt cọc/dùng thử có kích hoạt (activation), đừng dừng ở email.
- Ghi chú cách kể: tránh nói "video giả làm nên Dropbox"; nói đúng "video trình diễn prototype giúp xác nhận nhu cầu ở nhóm early adopter".

### 3.2. Case thành công: Buffer - hai trang web và một bước chọn giá (2010)

#### Bối cảnh

Joel Gascoigne (nhà sáng lập Buffer, công cụ lên lịch đăng mạng xã hội) muốn biết người ta có **trả tiền** cho dịch vụ này không trước khi viết sản phẩm. Ông làm landing page chỉ gồm giải thích sản phẩm và nút đăng ký "báo tôi khi ra mắt", rồi thêm **trang giá** giữa hai bước để kiểm chứng sẵn sàng trả tiền. Nguồn: bài của chính ông ([Medium](https://medium.com/@joelgascoigne/how-to-successfully-validate-your-idea-with-a-landing-page-mvp-ef3c2d02dc51)) và bài của Buffer ([Idea to Paying Customers in 7 Weeks](https://buffer.com/resources/idea-to-paying-customers-in-7-weeks-how-we-did-it)).

#### Số liệu (theo lời kể của Gascoigne; chi tiết có thể khác nhau giữa các bài)

- Trong khoảng **7 tuần** ông nhận **khoảng 120 đăng ký**; ông kể **50** người bắt đầu dùng khi ra mắt.
- Khách trả tiền đầu tiên sau **vài ngày** ra mắt (**3 hoặc 4 ngày** tùy chỗ kể), **5 USD** qua PayPal.
- Mất khoảng **6 tháng** ông mới bỏ được công việc freelance.

#### Phân tích từng bước

1. **Chuỗi tín hiệu**: truy cập → nhấp "Plans and Pricing" → để email → *(sau ra mắt)* trả tiền. Mỗi bước là một ngưỡng cam kết cao hơn; việc **buộc chọn gói** trước khi để email là cách kiểm chứng mức sẵn sàng trả bằng "hành động chưa mất tiền".
2. **Cỡ mẫu**: 120 đăng ký, 50 dùng. Không đủ cho kết luận thống kê về CVR (xem 2.4); nhưng **giá trị là định tính**: mỗi người đăng ký được ông nhắn riêng, học hành vi, lý do dùng/bỏ.
3. **Kiểm định ý nghĩa**: $50/120 \approx 41{,}7\%$ người đăng ký có dùng; Wilson 95% của $50/120$ khoảng 33,2%-50,6% (tính theo công thức 2.4.1; **mẫu nhỏ, không đại diện**).
4. **Giới hạn**: giá 5 USD là điểm thấp; không chứng minh giá cao hơn; thời điểm 2010 mạng xã hội còn tăng nhanh nên bối cảnh có lợi (**thiên lệch người sống sót**).

#### Diễn giải ý nghĩa kinh doanh

Buffer minh họa MVP **"rẻ nhất có thể" nhưng gắn với tiền**: câu hỏi không phải "người ta có thích không" mà "ai trả, trả bao nhiêu". Kết quả quan trọng không phải 120 mà là **người trả đầu tiên 5 USD** - tín hiệu viability mà chỉ email không cho.

#### Bài học và hành động

- Thêm **bước giá** vào landing page: đo bấm gói nào, bỏ ở đâu.
- **Nói chuyện với từng người đăng ký** khi mẫu còn nhỏ.
- Giữ kỳ vọng thực tế: từ MVP đến thu nhập ổn định mất nhiều tháng.

### 3.3. Case thành công (có chỉnh): Zappos - "chụp giày ở cửa hàng" kiểm chứng nhu cầu mua giày online (1999)

#### Bối cảnh

Nick Swinmurn (nhà sáng lập Zappos) sau một lần đi mua giày không thành ở trung tâm thương mại đã nghĩ đến bán giày online. Rủi ro lớn: **người ta có chịu mua giày không thử trước?** Theo các hồ sơ báo chí (ví dụ [Fortune](https://fortune.com/2012/09/05/nick-swinmurn-zappos-silent-founder), [Entrepreneur](https://www.entrepreneur.com/article/34220)), ông vào các cửa hàng, chụp ảnh giày, đăng lên website và bán. Giới đầu tư lúc đó **hoài nghi** việc mua giày online.

#### Số liệu

Số liệu **doanh số ban đầu không được công bố đáng tin**. Điều đã biết: Zappos sau đó thành công lớn và được Amazon mua lại năm 2009 với giá được báo chí nêu khoảng **1,2 tỷ USD** (con số cần đối chiếu nguồn gốc). Chi tiết quen thuộc "khi có đơn, Swinmurn mua giày tại cửa hàng rồi gửi cho khách" là **lời kể phổ biến, tôi chưa kiểm chứng được** từ nguồn gốc.

#### Phân tích từng bước

1. **Giả thuyết**: người tiêu dùng sẵn sàng mua giày online dù không thử.
2. **MVP loại nào?** Ảnh + đặt hàng + thực hiện đơn thủ công ≈ **Wizard of Oz/concierge kiểu thương mại điện tử**: *giao diện bán hàng thật, kho hàng giả (không tồn kho riêng)*.
3. **Giá trị học**: nếu có đơn đều thì nhu cầu tồn tại; nếu không có đơn thì dừng, mất rất ít.
4. **Điểm cần phản biện**: các nguồn tôi tra **không dùng chữ "MVP"** cho Zappos; việc gắn nhãn này là cách giải thích về sau. Đồng thời, sau MVP, thành công của Zappos còn nhờ chính sách đổi trả miễn phí và dịch vụ khách hàng chứ không chỉ "kiểm chứng nhu cầu". **Bản thân MVP kiểm chứng giả thuyết 1, không giải thích toàn bộ thành công.**

#### Diễn giải ý nghĩa kinh doanh

Với thương mại điện tử, rủi ro lớn nhất thường là **cầu**, không phải kho hàng. Có thể **bán trước, sở hữu hàng sau**, chuyển rủi ro tồn kho sang khi đã có đơn.

#### Bài học và hành động

- Thử mặt hàng mới bằng ảnh + pre-order trước khi nhập hàng (xem 3.7).
- Nhưng **không bán thứ bạn không thực hiện được**: cần cam kết giao hàng, hoàn tiền, và chấp nhận chi phí xử lý đơn thủ công.
- Đừng quy cho MVP những thành công thực ra đến từ vận hành và dịch vụ sau đó.

### 3.4. Case thành công (có chỉnh): Airbnb - từ "AirBed & Breakfast" đến bài học chất lượng ảnh (2007-2009)

#### Bối cảnh

Theo lời kể phổ biến, Airbnb bắt đầu khi hai nhà sáng lập cho thuê đệm hơi và bữa sáng trong căn hộ của họ trong một hội nghị thiết kế khi khách sạn kín phòng (**lời kể phổ biến, tôi chưa đối chiếu nguồn gốc ở lần tra này**). Đây là một **MVP dạng thật nhỏ: dịch vụ thật, quy mô vài khách**.

Sau đó, sản phẩm tăng chậm. Cuộc điều tra của họ phát hiện ảnh các căn hộ **xấu**; họ thuê máy ảnh DSLR và đến từng nhà ở New York chụp ảnh ([TechCrunch 2015](https://techcrunch.com/2015/08/19/airbnb-and-the-humble-hustle), [Alexander Jarvis](https://www.alexanderjarvis.com/airbnb-doing-things-that-dont-scale)). Doanh thu từ New York **tăng gấp đôi** theo các nguồn này.

#### Số liệu và độ tin cậy

| Chi tiết | Nguồn | Độ tin cậy |
|----------|-------|-----------|
| Ảnh kém chất lượng, nhóm tự chụp DSLR | TechCrunch, Gebbia (lời kể) | Khá (nhiều nguồn) |
| Doanh thu NYC "tăng gấp đôi" sau khi cải thiện ảnh | Jarvis và các nguồn thứ cấp | Trung bình |
| **$200 → $400/tuần** | **Chỉ một nguồn** ([Vator](https://vator.tv/?p=34621)) | **Chưa kiểm chứng** |
| Bán ngũ cốc "Obama O's / Cap'n McCain's" để gây vốn khoảng 30.000 USD, giá ~40 USD/hộp | Nhiều nguồn, số tiền khác nhau | Trung bình |
| Paul Graham nhớ chiêu ngũ cốc khi phỏng vấn YC | Polsky, Blecharczyk (lời kể) | Khá |

#### Phân tích từng bước

1. **MVP gốc**: dịch vụ thật quy mô nhỏ → kiểm chứng *có người lạ trả tiền ngủ nhà người lạ*. Rủi ro là **tin tưởng**, không phải công nghệ.
2. **Phát hiện bằng đi gặp khách (không phải bằng dữ liệu web)**: ảnh xấu là nguyên nhân tăng trưởng thấp - thuộc vòng *Learn*, rồi một "thí nghiệm" thủ công (chụp ảnh) cho kết quả.
3. **Chú ý suy diễn nhân quả**: "ảnh tốt hơn → doanh thu gấp đôi" là so sánh **trước-sau, không ngẫu nhiên hóa** (xem file 08, mục 1.4 thư mục 10) nên không loại trừ mùa vụ, tăng trưởng chung. Dùng như **giả thuyết mạnh**, chưa phải bằng chứng nhân quả sạch.
4. **Hiệu ứng mạng**: sàn hai phía cần đủ nguồn cung/nhu cầu ở cùng thị trường; Airbnb tập trung từng thành phố (New York) - cách giảm "MVP quá nhỏ không tạo được trải nghiệm".

#### Diễn giải ý nghĩa kinh doanh

MVP tốt không dừng ở lần chạy đầu: nó **sinh ra vòng Học** (đi gặp khách, tìm điểm nghẽn). "Làm những việc không mở rộng được" (Paul Graham, thuật ngữ *do things that don't scale*) là chiến thuật hợp lý ở giai đoạn đầu.

#### Bài học và hành động

- Sau MVP, **trực tiếp đi gặp khách** để tìm điểm nghẽn thật.
- Ưu tiên cải thiện **yếu tố gây mất niềm tin** nếu bán trên nền tảng tin cậy (ảnh, đánh giá).
- Ghi rõ mức tin cậy khi kể lại giai thoại.

### 3.5. Case thất bại: Juicero - MVP quá lớn, quá đắt cho vấn đề quá nhỏ (2013-2017)

#### Bối cảnh

Juicero bán máy ép nước trái cây kết nối Wi-Fi dùng **túi nguyên liệu đóng sẵn** (các túi này thường gọi là "pack"). Máy ban đầu giá **699 USD**; túi 5-7 USD. Công ty được gọi bởi Bloomberg là một trong những startup phần cứng "được rót vốn dồi dào nhất ở Thung lũng Silicon". Số vốn huy động được báo chí nêu khoảng **120 triệu USD** theo [Axios](https://www.axios.com/wi-fi-juice-maker-juicero-is-shutting-down-2480399093.html) (các nguồn khác nêu "hơn 100 triệu USD"; số chính xác cần đối chiếu).

#### Số liệu

| Mốc | Sự kiện | Nguồn |
|-----|---------|-------|
| Ra mắt | Máy 699 USD (khoảng 16 tháng trước khi đóng cửa) | [Fortune 2017-09-01](https://fortune.com/2017/09/01/juicero-is-shutting-down/) |
| 4/2017 | **Bloomberg**: túi có thể **bóp bằng tay** gần như cho cùng lượng nước ép | Fortune, LA Times (qua PressReader) |
| 7/2017 | Giảm giá máy xuống **399 USD**; sa thải khoảng một phần tư nhân sự | Fortune |
| **1/9/2017** | **Tuyên bố đóng cửa**, ngừng bán, hoàn tiền trong 90 ngày, tìm người mua | Fortune, Bloomberg |

CEO Jeff Dunn phản hồi rằng công ty luôn biết điều đó và khách không có nhu cầu tự bóp (theo Fortune).

#### Phân tích từng bước

1. **Mức giảm giá**: $(699 - 399)/699 \approx 42{,}9\%$ (tính bằng mã). Giảm giá sau khi đã chế tạo phần cứng phức tạp cho thấy **định giá ban đầu quá tay so với giá trị khách cảm nhận**.
2. **Giả thuyết bị bỏ qua**: giá trị khách trả cho *máy* hay *nước ép tiện lợi*? Phát hiện của Bloomberg cho thấy phần máy có thể không cần thiết cho giá trị cốt lõi (nước ép từ túi sạch, tiện).
3. **Nếu làm MVP đúng**: bán **chỉ gói nguyên liệu + bóp tay/ép đơn giản**, hoặc **concierge** (người giao túi và ép tại chỗ) với giá túi 5-7 USD và đo **mua lại hàng tuần** - chi phí bằng một phần rất nhỏ so với phần cứng. Nếu khách không mua lại túi, máy 699 USD là vô nghĩa.
4. **Phân biệt "sản phẩm thất bại" và "MVP thất bại"**: Juicero không chạy MVP rẻ trước - nó xây thẳng bản đầy đủ. Vì vậy đây là ví dụ về **bỏ qua kiểm chứng**, không phải "MVP không hiệu quả". *Các suy đoán trên là phân tích của tôi dựa trên thông tin báo chí; tôi không có dữ liệu nội bộ của Juicero.*

#### Diễn giải ý nghĩa kinh doanh

Khi chi phí sai rất cao (khuôn, phần cứng, tồn kho), **mọi giả định phải được thử rẻ trước**. Ngược lại, thiết kế quá đẹp không bù được việc *giá trị cốt lõi có thể đạt được bằng cách đơn giản hơn*.

#### Bài học và hành động

- Trước khi làm phần cứng đắt, hỏi: **"Khách mua thứ gì thật sự - phần cứng hay kết quả?"** và thử bằng concierge/pre-order.
- **Kiểm chứng "giá trị thay thế rẻ"** (khách bóp tay thay máy) bằng phỏng vấn và quan sát.
- Giữ ngưỡng quyết định: nếu mua lại < ngưỡng thì dừng trước khi rót thêm vốn.

### 3.6. Case Việt Nam (mô hình ẩn danh): "chốt đơn theo đợt" như một pre-order tự nhiên

#### Bối cảnh

Nhiều shop thời trang, thực phẩm thủ công, đồ gia dụng nhỏ trên Facebook/Zalo/TikTok Shop ở Việt Nam bán theo **đợt đặt trước (pre-order/"chốt đơn")**: đăng mẫu, thu cọc hoặc thanh toán, đủ số lượng tối thiểu mới đặt xưởng/nhập hàng. Tôi **không nêu tên hay số liệu của shop cụ thể** vì không có nguồn kiểm chứng; đây là mô tả mô hình quan sát được, không phải thống kê.

#### Số liệu

Không có số liệu công khai tổng hợp đáng tin; **mọi con số định lượng ở case này nằm trong case 3.7 (giả định)**.

#### Phân tích từng bước

1. **Cơ chế MVP**: MOQ (số lượng tối thiểu) hoạt động như **ngưỡng thành công đặt trước** - không đủ đơn thì không sản xuất.
2. **Ưu điểm kinh tế**: rủi ro tồn kho thấp; vốn lưu động từ cọc (xem vốn lưu động ở [`3-financial-management/06-working-capital-management.md`](../3-financial-management/06-working-capital-management.md)).
3. **Rủi ro**: giao chậm/chất lượng lệch ảnh → mất niềm tin, khiếu nại, quy định bảo vệ người tiêu dùng; thu cọc không giao hàng bị coi là **gian lận** nếu cố ý.
4. **Thiên lệch**: người mua trong nhóm Facebook là người đã tin shop → CVR cao hơn khách lạ, không ngoại suy được.

#### Diễn giải

Chủ shop đang chạy MVP mà **không gọi tên**. Bước tiến là *làm có kỷ luật*: ngưỡng ghi trước, tách khách quen và khách lạ, ghi nhận lý do mua/không mua.

#### Bài học và hành động

- Ghi **MOQ/ngưỡng** và **thời hạn** trước đợt mở bán.
- Cam kết giao hàng và hoàn tiền bằng văn bản; thông báo rõ.
- Tách kênh: khách cũ so với khách mới từ quảng cáo.

### 3.7. Case SME Việt Nam (giả định minh họa): thử "bánh granola ít đường" bằng landing page + Facebook Ads

> **Toàn bộ nhân vật, đơn giá, kết quả là giả định minh họa** do tôi thiết kế để thực hành; không phải số liệu doanh nghiệp thật. Mọi phép tính dưới đây tính bằng mã (mục 2.4.3).

#### Bối cảnh

Chị Mai (Hà Nội) chủ một tiệm bánh nhỏ, muốn sản xuất **bánh granola ít đường "Hạt Nhà"** hộp 300 g cho nhóm dân văn phòng 25-40 tuổi quan tâm ăn kiêng. Bán đầy đủ cần đầu tư khoảng **120 triệu đồng** (nguyên liệu, bao bì, thiết bị, tồn kho; ước tính giả định). Rủi ro lớn nhất: **có người lạ nào chịu đặt trước 189.000 đ/hộp không?** Chị không có lịch sử bán online.

**Kinh tế đơn vị (giả định)**:

| Khoản | Giá trị (đ/hộp) |
|-------|-----------------|
| Giá bán | 189.000 |
| Giá vốn (nguyên liệu, bao bì, công làm) | 95.000 |
| Vận chuyển/đóng gói chịu | 25.000 |
| **Lợi nhuận biên đóng góp (contribution)** | **69.000** |

Phép tính: $189.000 - 95.000 - 25.000 = 69.000$.

#### Thiết kế thí nghiệm (đặt trước khi chạy)

- **Loại MVP**: landing page + quảng cáo Facebook; hành động đo = **đặt trước kèm cọc 50.000 đ** (VietQR), không phải để email.
- **Giả thuyết**: tỷ lệ đặt trước trên lượt nhấp (CVR) **≥ 2% là mức tối thiểu để đáng tiếp tục** (ngưỡng $p_0 = 2\%$).
- **Ngân sách**: 6.000.000 đ quảng cáo; giả định giá mỗi lượt nhấp **3.500 đ/click** → $6.000.000 / 3.500 = 1.714$ lượt nhấp (làm tròn xuống).
- **Cỡ mẫu**: để phân biệt 2% với 3% cần ≥ **1.469** lượt (power 80%, α 5%, cần ≥ 39 đơn) → **1.714 lượt đủ**.
- **Quy tắc ba vùng**: GO nếu cận dưới Wilson ≥ 2%; DỪNG nếu cận trên < 2%; còn lại là "không kết luận". Điều kiện thêm: **CPA so với contribution** sẽ xét sau.
- **Guardrail**: giao đúng hẹn; khiếu nại < 3%; không thu thập dữ liệu thừa (chỉ tên, SĐT, địa chỉ; xem mục IV về Luật 91/2025/QH15).
- **Thời hạn**: 2 tuần; **không nhìn giữa chừng để dừng sớm**.

#### Số liệu thu được (giả định)

Sau 2 tuần, **1.714 lượt nhấp**, **51 đơn đặt trước** có cọc.

#### Phân tích từng bước

**Bước 1 - Tỷ lệ chuyển đổi:** $51 / 1.714 = 2{,}975\%$.

**Bước 2 - Khoảng tin cậy Wilson 95%:** theo công thức 2.4.1 và mã: **[2,27%; 3,89%]**. Ngưỡng 2% **nằm ngoài** khoảng, dưới cận dưới → vùng **GO**.

**Bước 3 - Kiểm định nhị thức một phía** ($H_0: p \le 2\%$): số đơn tối hạn $k = 45$; ta có 51 ≥ 45 nên bác bỏ $H_0$; $p$-value $= 0{,}0041$. Power thiết kế: tại $p = 3\%$ là **0,836**, tại $4\%$ là **0,999**. *Hai kết luận (Wilson và nhị thức) nhất quán.*

**Bước 4 - Kinh tế đơn vị lượt đầu:**

- CPA $= 6.000.000 / 51 = 117.647$ đ/đơn.
- So với contribution 69.000: $117.647 / 69.000 = 1{,}705$ lần → **lỗ trên đơn đầu** khoảng $117.647 - 69.000 = 48.647$ đ/đơn.
- CVR hòa vốn đơn đầu: $3.500 / 69.000 = 5{,}07\%$ - cao hơn khoảng tin cậy trên (3,89%) → **kênh quảng cáo này không hòa vốn trên đơn đầu**.

**Bước 5 - Cần mua lại bao nhiêu để LTV/CAC ≥ 3?**

| Số đơn/khách (giả định) | LTV (contribution) | LTV/CAC |
|--------------------------|--------------------|---------|
| 1 | 69.000 | 0,59 |
| 2 | 138.000 | 1,17 |
| 2,5 | 172.500 | 1,47 |
| 3 | 207.000 | 1,76 |

Để LTV/CAC ≥ 3 cần $3 \times 117.647 / 69.000 \approx 5{,}1$ đơn/khách - **khó thực tế với bánh ăn kiêng ở giai đoạn đầu** (so sánh LTV/CAC, xem [`03-customer-life-time-value.md`](../2-marketing-management/03-customer-life-time-value.md)).

**Bước 6 - Chất lượng tín hiệu:** trong 51 đơn có cọc, **22 đơn thực sự thanh toán đầy đủ khi giao** (giả định) → $22/51 = 43{,}1\%$, Wilson [30,5%; 56,7%]. (Mẫu nhỏ; chỉ để minh họa rằng *cọc chưa phải doanh thu*.)

**Bước 7 - Đối chứng "bạn bè" (false positive):** chị Mai hỏi 40 người quen; 14 người nói "sẽ mua" → 35% (Wilson [22,1%; 50,5%]). So với người lạ 2,975% ([2,27%; 3,89%]) - **chênh gần 12 lần**. Kết luận: **không dùng ý kiến người quen làm bằng chứng**.

#### Diễn giải

- **Nhu cầu có thật** ở mức ≥ 2% khi người lạ trả cọc (vùng GO).
- **Nhưng kênh quảng cáo trả phí chưa hòa vốn**: giá trị đơn đầu quá thấp so với CPA. Đây chính là thứ MVP phải lộ ra - **không phải "đạt/không đạt" đơn giản**.
- Nếu chỉ nhìn CVR 2,975% > 2% chị Mai sẽ đầu tư 120 triệu và lỗ nặng. Thí nghiệm có tính kinh tế đơn vị cứu chị khỏi sai lầm.

#### Bài học và hành động

1. **Không đầu tư 120 triệu ngay**. Quyết định: **GO có điều kiện** - tiếp tục thử nhưng đổi phương trình kinh tế.
2. **Ba thí nghiệm kế tiếp** (mỗi cái có thẻ giả thuyết và ngưỡng riêng):
   - **Combo 3 hộp** giá cao hơn (nâng contribution trên một đơn) - ngưỡng: mua ≥ 2 hộp/đơn ở ≥ 30% đơn (kiểm định hai nhóm xem file 08).
   - **Đăng ký hàng tháng** (subscription) để tăng đơn/khách (xem [`10-pricing-strategies.md`](../2-marketing-management/10-pricing-strategies.md)).
   - **Kênh hữu cơ/giới thiệu** (nhóm Zalo công ty, phòng gym) để giảm CAC.
3. **Điều kiện dừng**: sau 2 vòng, nếu CAC vẫn > 1,5 × contribution đơn đầu và không có dấu hiệu mua lại, **dừng**; số tiền mất khoảng 12-18 triệu thay vì 120 triệu.
4. **Pháp lý/vận hành** (xem mục IV): giấy phép vệ sinh an toàn thực phẩm, nhãn mác, thông báo dữ liệu cá nhân, giao hàng đúng cam kết.

---

## IV. Ứng dụng cho SME

### 4.1. Quy trình 7 bước cho chủ SME

```
1. Liệt kê giả định ─► 2. Chọn giả định rủi ro nhất ─► 3. Chọn loại MVP rẻ nhất
        ▲                                                         │
        │                                                         ▼
7. Quyết định (GO / ĐỔI / DỪNG) ◄─ 6. Phân tích so với ngưỡng ◄─ 4. Viết thẻ giả thuyết + ngưỡng
                                         ▲                        │
                                         └──── 5. Chạy đúng kế hoạch ◄┘
```

### 4.2. Ngân sách tham khảo cho SME

| Giai đoạn | Mục tiêu | Ngân sách tham khảo |
|-----------|----------|---------------------|
| Phỏng vấn + phản hồi sơ bộ | Xác nhận vấn đề tồn tại | 0-2 triệu đồng |
| Smoke test / pre-order nhỏ | Xác nhận sẵn sàng trả | 5-15 triệu đồng |
| Concierge / bán thử lô nhỏ | Xác nhận trải nghiệm, giá, vận hành | 10-30 triệu đồng |
| MVP dạng sản phẩm (single-feature) | Xác nhận giữ chân, kinh tế đơn vị | 30-150 triệu đồng |

*Mức tham khảo do tôi ước tính, không phải chuẩn; thực tế tùy ngành.* Nên đặt **trần chi cho giai đoạn kiểm chứng** (ví dụ ≤ 5-10% vốn dự kiến cho bản đầy đủ), tăng dần chỉ khi tín hiệu vượt ngưỡng.

### 4.3. Một số lưu ý pháp lý và đạo đức tại Việt Nam (không phải tư vấn pháp lý - cần đối chiếu văn bản hiện hành)

| Chủ đề | Điểm cần lưu ý | Tham chiếu |
|--------|-----------------|-----------|
| **Dữ liệu cá nhân** của khách thử nghiệm | **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15** (hiệu lực 1/1/2026) và **Nghị định 356/2025/NĐ-CP** hướng dẫn (thay Nghị định 13/2023/NĐ-CP). Cần thông báo mục đích, có cơ sở xử lý (như sự đồng ý), thu thập tối thiểu. Theo VCCI, Nghị định có quy định thời gian "ân hạn" 5 năm kể từ 1/1/2026 cho một số nghĩa vụ đối với doanh nghiệp nhỏ/khởi nghiệp, còn hộ kinh doanh/doanh nghiệp siêu nhỏ có cách xử lý riêng (**chỉ một nguồn thứ cấp, cần đối chiếu Điều khoản cụ thể**). Luật cấm mua bán dữ liệu cá nhân | [`07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md); [VCCI](https://vcci.com.vn/tin-tuc/luat-bao-ve-du-lieu-ca-nhan-luu-y-ve-hanh-lang-phap-ly-moi-cho-doanh-nghiep) |
| **Hỗ trợ DNNVV và khởi nghiệp** | Luật Hỗ trợ DNNVV hiện hành là **Luật số 04/2017/QH14** (ngày 12/6/2017); dự thảo **sửa đổi** (tên dự kiến "Luật Phát triển DNNVV") theo một số nguồn dự kiến hiệu lực **1/7/2027** (**chưa chắc chắn, cần đối chiếu**). Ưu đãi thuế cho doanh nghiệp khởi nghiệp sáng tạo được nêu trong một số nguồn gắn với **Nghị quyết 198/2025/QH15** và hướng dẫn **Nghị định 20/2026/NĐ-CP** (miễn 2 năm, giảm 50% trong 4 năm tiếp theo) - **chưa kiểm chứng văn bản gốc, điều kiện áp dụng cần đối chiếu** | [`02-corporate-law.md`](../9-business-law-and-ethics/02-corporate-law.md); [`06-tax-law.md`](../9-business-law-and-ethics/06-tax-law.md) |
| **Bán trực tuyến, đặt trước, thu cọc** | Minh bạch giá, thời hạn giao, chính sách hoàn tiền; quy định về thương mại điện tử và bảo vệ người tiêu dùng (cần đối chiếu) | [`01-contract-law.md`](../9-business-law-and-ethics/01-contract-law.md) |
| **F&B/thực phẩm** | Điều kiện an toàn thực phẩm, nhãn mác, quảng cáo công dụng - không "MVP" bỏ qua | Cần đối chiếu quy định ngành |
| **Thương hiệu/tên sản phẩm** | Tra cứu nhãn hiệu trước khi quảng cáo công khai | [`03-intellectual-property.md`](../9-business-law-and-ethics/03-intellectual-property.md) |
| **Đạo đức thử nghiệm** | Không đánh lừa khách (bán hàng chưa có mà nói đã có); không thu tiền nếu không có kế hoạch giao | [`08-business-ethics.md`](../9-business-law-and-ethics/08-business-ethics.md) |

### 4.4. Sai lầm cần tránh riêng với SME Việt Nam

1. Xem **lượt "thích/chia sẻ"** hay lời khen từ nhóm Facebook thân quen là nhu cầu thật.
2. Đặt ngưỡng "đạt" sau khi thấy dữ liệu.
3. Chạy quảng cáo **không theo dõi** CPA/đơn thực (chỉ theo dõi tin nhắn).
4. Làm MVP "vỏ" rồi thất hứa giao hàng - phá uy tín sớm.
5. Bỏ qua điều kiện pháp lý ngành vì cho rằng "chỉ thử thôi".
6. Không ghi lại thí nghiệm → lặp lại sai lầm cũ.

---

## V. Tools & Templates

### 5.1. Công cụ gợi ý (giá tham khảo, có thể thay đổi - tra trang chính thức)

| Mục đích | Công cụ | Ghi chú |
|----------|---------|---------|
| Landing page | Google Sites, Carrd, Webflow, WordPress, Haravan/Sapo (trang bán) | Có gói miễn phí/rẻ; kiểm tra phí hiện hành |
| Quảng cáo | Meta Ads (Facebook/Instagram), Google Ads, TikTok Ads | Đơn giá thay đổi theo ngành và mùa |
| Thu cọc/thanh toán | VietQR/chuyển khoản, cổng thanh toán nội địa | Đối chiếu quy định thanh toán |
| Form + đơn | Google Form + Google Sheet, Zalo OA, Notion/Airtable | Piecemeal MVP |
| Video | CapCut, Canva | Giá và tính năng thay đổi |
| Prototype giao diện | Figma | Miễn phí cơ bản |
| Phân tích | Google Analytics, Meta Pixel, Hotjar | Chú ý đồng ý thu dữ liệu |
| Tự động hóa nhẹ | Zapier/Make | Chi phí theo số tác vụ |
| Thống kê | Python (scipy), Excel | Mã mục 2.4.3 |

### 5.2. Mẫu bảng theo dõi MVP (Google Sheets)

| Cột | Ví dụ |
|-----|-------|
| Ngày | 2026-12-22 |
| Chi quảng cáo (đ) | 6.000.000 |
| Lượt nhấp ($n$) | 1.714 |
| Hành động giá trị ($x$) | 51 |
| CVR | `=x/n` |
| CPA | `=Chi/x` |
| Wilson dưới/trên | Công thức bên dưới |
| So với ngưỡng | GO / DỪNG / KHÔNG KẾT LUẬN |

**Công thức Wilson trong Excel/Google Sheets** (*chưa chạy thử trong tệp bảng tính, dựa trên công thức toán; hãy so với kết quả Python trước khi dùng*), với `n` ở ô B2, `x` ở ô C2, $z = 1{,}96$:

```
Cận dưới: =((C2/B2)+1.96^2/(2*B2)-1.96*SQRT((C2/B2)*(1-C2/B2)/B2+1.96^2/(4*B2^2)))/(1+1.96^2/B2)
Cận trên: =((C2/B2)+1.96^2/(2*B2)+1.96*SQRT((C2/B2)*(1-C2/B2)/B2+1.96^2/(4*B2^2)))/(1+1.96^2/B2)
```

### 5.3. Mẫu "Nhật ký thí nghiệm" (một dòng mỗi thí nghiệm)

```
ID | Giả thuyết | Loại MVP | Chỉ số + ngưỡng GO/DỪNG | Cỡ mẫu/ngân sách | Kết quả (x/n, Wilson) | Quyết định | Học được | Ngày
```

### 5.4. Mẫu bảng quyết định "ba vùng"

| Kết quả | Cận dưới ≥ ngưỡng | Ngưỡng nằm trong khoảng | Cận trên < ngưỡng |
|---------|-------------------|--------------------------|-------------------|
| Hành động | GO | Mở rộng mẫu hoặc đổi thiết kế | DỪNG/Pivot |
| Điều kiện kèm | Kiểm tra CPA/LTV và guardrail | Không tăng ngân sách quá 2 lần | Ghi lại lý do |

---

## VI. Bài tập thực hành

### Bài 1 - Khoảng tin cậy Wilson

Bạn chạy landing page và có **12 đơn đặt trước trên 300 lượt nhấp**. (a) Tính CVR. (b) Cho khoảng Wilson 95%. (c) Nếu ngưỡng tối thiểu là 2%, nên GO, DỪNG hay chưa kết luận?

**Đáp án**: (a) $12/300 = 4{,}0\%$. (b) Wilson 95% **[2,30%; 6,86%]** (tính bằng mã). (c) Cận dưới 2,30% ≥ 2% → **GO** (theo quy tắc ba vùng). Nhưng khoảng rộng (4,56 điểm %), nên nếu ngưỡng thật là 3% thì chưa kết luận được; cần thêm mẫu.

### Bài 2 - Cỡ mẫu

Bạn mong CVR thật là 6% và muốn chắc chắn nó vượt ngưỡng tối thiểu 3% (α = 5% một phía, power 80%). Cần bao nhiêu lượt nhấp và tối thiểu bao nhiêu đơn?

**Đáp án**: **n = 282, k = 14** (kết quả `design(0.03, 0.06)` bằng mã; xem bảng 2.4.2). Nghĩa: với 282 lượt nhấp, cần ≥ 14 đơn để bác bỏ "CVR ≤ 3%".

### Bài 3 - RICE

Có ba tính năng: **A** (R = 500, I = 1, C = 80%, E = 2), **B** (R = 1.000, I = 2, C = 50%, E = 4), **C** (R = 200, I = 3, C = 100%, E = 1). Xếp hạng theo RICE và nêu một cảnh báo.

**Đáp án**: A = $500 \times 1 \times 0{,}8 / 2 = 200$; B = $1000 \times 2 \times 0{,}5 / 4 = 250$; C = $200 \times 3 \times 1 / 1 = 600$. Thứ tự **C > B > A**. Cảnh báo: C có $C = 100\%$ và $R$ nhỏ; nếu $R$ bị ước quá thấp/cao, kết quả đổi; kiểm tra độ nhạy và đừng coi điểm là chân lý.

### Bài 4 - CPA và kinh tế đơn vị

Ngân sách quảng cáo 4.000.000 đ, 2.500 đ/click, 32 đơn đặt trước, contribution/đơn 80.000 đ. (a) Số click? (b) CVR? (c) CPA? (d) CPA so với contribution? (e) Wilson 95% của CVR? (f) Có bác bỏ được "CVR ≤ 2%" không?

**Đáp án**: (a) $4.000.000/2.500 = 1.600$. (b) $32/1.600 = 2{,}0\%$. (c) $4.000.000/32 = 125.000$ đ. (d) $125.000/80.000 = 1{,}56$ lần → lỗ đơn đầu. (e) **[1,42%; 2,81%]**. (f) Với n = 1.600, số đơn tối hạn $k = 42$; 32 < 42 nên **không** bác bỏ $H_0$ (chưa đủ bằng chứng CVR > 2%). Quyết định: **không GO**; xem lại giá/kênh.

### Bài 5 - Không có đơn nào

Bạn quảng cáo 300 lượt nhấp và **không có đơn**. (a) Wilson 95%? (b) Cận trên so với ngưỡng 2%? (c) Kết luận?

**Đáp án**: (a) **[0%; 1,26%]** (tính bằng mã). (b) Cận trên 1,26% < 2% → vùng **DỪNG**. (c) Với thông điệp/đối tượng/giá này, CVR thật khó đạt 2%; nên đổi giả thuyết (thông điệp, giá, đối tượng) thay vì chạy tiếp cùng cấu hình. *Lưu ý*: đây là kết luận về **cấu hình thử**, chưa kết luận toàn bộ ý tưởng.

### Bài 6 - Chọn loại MVP (tình huống)

Một xưởng nội thất muốn bán "bàn học thông minh điều chỉnh độ cao cho trẻ em" giá 3,5 triệu. Rủi ro lớn nhất họ nên kiểm chứng trước và dùng MVP nào?

**Đáp án gợi ý**: Rủi ro lớn nhất là **desirability + viability** (phụ huynh có trả 3,5 triệu không), sau đó **feasibility** (cơ cấu điều chỉnh độ cao an toàn). MVP đầu: **landing page + hình render + pre-order cọc** với đối tượng phụ huynh; song song làm **prototype thủ công 2-3 chiếc** cho vài gia đình thử. Không đầu tư khuôn/máy móc trước khi đủ đơn cọc. An toàn trẻ em là điều kiện **không được cắt**.

### Bài 7 - Phát hiện sai lầm

"Tôi hỏi 50 người bạn trong nhóm Zalo, 38 người nói sẽ mua, nên MVP thành công." Nêu ít nhất 3 vấn đề.

**Đáp án**: (1) Mẫu thiên lệch (người quen). (2) Đo ý định nói miệng, không cam kết (không cọc). (3) Chưa có ngưỡng đặt trước. (4) Không đo CPA/kênh thật. (5) $38/50 = 76\%$ là tỷ lệ "nói", không phải CVR hành vi. Sửa: kiểm chứng với người lạ qua quảng cáo, yêu cầu cọc, đặt ngưỡng trước.

---

## PHỤ LỤC: CHECKLIST MVP TỔNG HỢP

### A. Trước khi làm MVP

- □ Liệt kê giả định chính (desirability, viability, feasibility, usability).
- □ Chọn **một** giả định rủi ro nhất cho thí nghiệm này.
- □ Chọn loại MVP **rẻ nhất** trả lời được giả định đó.
- □ Viết thẻ giả thuyết: chỉ số, ngưỡng GO / DỪNG, cỡ mẫu/ngân sách, thời hạn, guardrail, quyết định kèm theo.
- □ Tính cỡ mẫu hoặc ngân sách tối thiểu bằng mã (mục 2.4).
- □ Xác định hành động **có giá trị thật** (cọc/thanh toán/hợp đồng), không chỉ nhấp hay để email.
- □ Kiểm tra pháp lý và đạo đức: dữ liệu cá nhân, an toàn thực phẩm/sản phẩm, minh bạch với khách, nhãn hiệu.

### B. Khi chạy

- □ Nhắm **đúng khách mục tiêu**, không dùng người quen làm bằng chứng chính.
- □ Không thay đổi nhiều yếu tố cùng lúc.
- □ Không nhìn giữa chừng để dừng sớm khi "đẹp".
- □ Ghi nhận số liệu thô ($x$, $n$, chi phí), không chỉ tỷ lệ.
- □ Giữ cam kết giao hàng/hoàn tiền với khách thật.
- □ Nói chuyện với một số khách (đặc biệt khi mẫu nhỏ) để hiểu lý do.

### C. Sau khi chạy

- □ Tính Wilson 95% và so với ngưỡng đã đặt trước.
- □ Quyết định theo vùng: GO / DỪNG / KHÔNG KẾT LUẬN.
- □ Kiểm tra kinh tế đơn vị: CPA, contribution, LTV/CAC.
- □ Ghi vào nhật ký thí nghiệm: kết quả, học được, quyết định.
- □ Nếu GO: xác định bước tiếp (thí nghiệm kế hoặc xây thật), ghi nợ kỹ thuật cần trả.
- □ Nếu DỪNG: nối sang file 07 (pivot) hoặc đóng ý tưởng; **không đầu tư tiếp "vì đã làm rồi"**.

### D. Bảng công thức/chỉ số tổng hợp

| Chỉ số/Công thức | Biểu thức | Ghi chú |
|------------------|-----------|---------|
| Tỷ lệ chuyển đổi (CVR) | $\hat p = x / n$ | $x$ = hành động giá trị; $n$ = lượt |
| Wilson 95% | $\dfrac{\hat p + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + z^2/n}$ | $z = 1{,}96$ |
| Kiểm định nhị thức một phía | $P(X \ge k \mid p_0) \le \alpha$ | Tìm $k$ nhỏ nhất |
| Power | $P(X \ge k \mid p_1)$ | Mục tiêu ≥ 80% |
| CPC → số click | $n = \text{Ngân sách} / \text{CPC}$ | Làm tròn xuống |
| CPA | $\text{Chi phí} / x$ | Chi phí đơn hàng đầu |
| Contribution | $\text{Giá} - \text{Giá vốn} - \text{Vận chuyển}$ | Lợi nhuận biên trên đơn |
| CVR hòa vốn đơn đầu | $\text{CPC} / \text{Contribution}$ | Case 3.7: 5,07% |
| Số đơn cần để LTV/CAC ≥ 3 | $3 \times \text{CPA} / \text{Contribution}$ | Case 3.7: ≈ 5,1 |
| RICE | $R \times I \times C / E$ | Ưu tiên tính năng |
| Nợ kỹ thuật (mô hình đơn giản) | $(1 + g)^t$ | $g$ = tốc độ tăng chi phí bảo trì (giả định) |

### E. Các điểm chưa kiểm chứng cần ghi nhớ

- Tên tác giả/năm của khái niệm MLP; nguồn gốc bản gốc 2001 của Robinson; chi tiết lịch sử Intercom/RICE và Patton/User Story Mapping (nêu theo cách phổ biến).
- Số liệu chi tiết của Zappos (doanh số đầu, giá 1,2 tỷ USD) và Airbnb ($200 → $400/tuần; số tiền bán ngũ cốc).
- Số liệu Dropbox (5.000 → 75.000) là **lời kể của nhà sáng lập**.
- Số vốn huy động của Juicero (~120 triệu USD vs "hơn 100 triệu").
- Điều khoản ưu đãi thuế khởi nghiệp, ân hạn dữ liệu cá nhân 5 năm, ngày hiệu lực dự thảo luật DNNVV sửa đổi: **cần đối chiếu văn bản hiện hành**.
- Mọi mức chi phí SME và số liệu case 3.7 là **giả định minh họa**.

---

*Tài liệu tham khảo: Eric Ries, The Lean Startup (2011); Steve Blank, The Four Steps to the Epiphany (2005); Frank Robinson / SyncDev - định nghĩa MVP (qua SK Murphy: skmurphy.com, 2017); Henrik Kniberg, "Making sense of MVP" (Crisp, 2016); Joel Gascoigne, "How to successfully validate your idea with a Landing Page MVP" (Medium) và Buffer, "Idea to Paying Customers in 7 Weeks"; TechCrunch, "How DropBox Started As A Minimal Viable Product" (19/10/2011); Fortune (2012-09-05) và Entrepreneur về Nick Swinmurn/Zappos; TechCrunch (2015) và Alexander Jarvis về Airbnb; Fortune (2017-09-01), Axios, Bloomberg về Juicero; Fortune 2014, Inc., Entrepreneur về tổng hợp lý do startup thất bại (CB Insights, chưa đối chiếu báo cáo gốc); Edwin B. Wilson (1927) về khoảng tin cậy tỷ lệ; Noriaki Kano (1984) về mô hình Kano; Ward Cunningham (1992) về technical debt; Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP về bảo vệ dữ liệu cá nhân; Luật Hỗ trợ DNNVV 04/2017/QH14 (cần đối chiếu văn bản sửa đổi). Mã Python trong tài liệu chạy bằng numpy/scipy; các công thức bảng tính chưa chạy thử.*
