# 03. Đổi mới mô hình kinh doanh (Business Model Innovation) - Đổi *cách* tạo ra, trao và thu giữ giá trị, không chỉ đổi sản phẩm

> **Mục tiêu**: Hiểu mô hình kinh doanh là một hệ thống các lựa chọn liên kết với nhau (khách hàng - giá trị - nguồn lực/quy trình - công thức lợi nhuận), biết phân tích một mô hình bằng Business Model Canvas, Value Proposition Canvas và khung 4 yếu tố của Johnson-Christensen-Kagermann; nắm các mẫu mô hình phổ biến (freemium, thuê bao, sàn giao dịch/hiệu ứng mạng, razor-blade, long tail, trả theo lượt dùng, nhượng quyền); **tính được unit economics của từng mẫu bằng mã**; biết đánh giá, thử nghiệm mô hình mới với chi phí thấp và nhận diện các rào cản triển khai (cannibalization, năng lực/quy trình hiện hữu). Chủ SME Việt Nam áp dụng được để quyết định có nên chuyển từ "bán lẻ từng lần" sang thuê bao, mở sàn, nhượng quyền hay không, và thử trước khi cam kết.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST ĐỔI MỚI MÔ HÌNH KINH DOANH TỔNG HỢP](#phụ-lục-checklist-đổi-mới-mô-hình-kinh-doanh-tổng-hợp)

> **Phân vai trong thư mục & liên kết chéo (không chép lại)**: file này là **phân tích và đổi mới mô hình**. Cách *vẽ* Business Model Canvas cơ bản (9 khối, ví dụ quán cà phê) đã có ở [`quan-tri-doanh-nghiep-vua-va-nho.md`](../quan-tri-doanh-nghiep-vua-va-nho.md) mục 2.2 - ở đây chỉ **nâng cao** (kiểm tra tính nhất quán, đọc công thức lợi nhuận, đổi mới). Tạo thị trường mới bằng ERRC xem [`1-strategic-management/05-blue-ocean.md`](../1-strategic-management/05-blue-ocean.md); hướng tăng trưởng Ansoff xem [`04-chien-luoc-tang-truong.md`](../1-strategic-management/04-chien-luoc-tang-truong.md); định giá (nền của freemium, thuê bao, razor-blade) xem [`2-marketing-management/10-pricing-strategies.md`](../2-marketing-management/10-pricing-strategies.md); LTV/CAC chi tiết xem [`03-customer-life-time-value.md`](../2-marketing-management/03-customer-life-time-value.md); vòng đời xem [`09-product-life-cycle.md`](../2-marketing-management/09-product-life-cycle.md); NPV, cấu trúc vốn, M&A ở `3-financial-management`. Thử nghiệm giả thuyết mô hình xem [`10-data-analytics-and-business-intelligence/08-ab-testing.md`](../10-data-analytics-and-business-intelligence/08-ab-testing.md) và đo bằng [`09-kpi-dashboard-design.md`](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md). Trong thư mục này: **MVP** (file 04) là cách dựng bản thử của một mô hình; **Product-Market Fit** (05) là bằng chứng mô hình chạy được; **Pivot** (07) là khi đổi mô hình giữa chừng; **Disruptive Innovation** (10) là bên kia của đổi mới mô hình (đối thủ mới dùng mô hình rẻ hơn để lấy thị trường của bạn). Pháp lý: cổ phần/thỏa thuận cổ đông ở [`9-business-law-and-ethics/02-corporate-law.md`](../9-business-law-and-ethics/02-corporate-law.md), sở hữu trí tuệ ở `03-intellectual-property.md`, dữ liệu cá nhân ở [`07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md). Cấu trúc thị trường và lý thuyết trò chơi (cạnh tranh giữa các nền tảng) ở `8-ECONOMICS`.

> **Giới hạn**: tài liệu học thuật, không phải tư vấn pháp lý hay đầu tư. Số liệu thật chỉ nêu khi tra được nguồn (ghi nguồn và mức kiểm chứng); mọi ví dụ định lượng còn lại là **giả định minh họa** và được tính bằng mã (mục II và III). Các văn bản pháp luật Việt Nam thay đổi nhanh trong 2025-2026: **cần đối chiếu văn bản hiện hành** trước khi áp dụng.

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà "đổi mới mô hình" giải quyết

Một chủ quán cà phê có thể cải tiến theo ba hướng:

| Tầng đổi mới | Câu hỏi | Ví dụ ở quán cà phê |
|--------------|---------|---------------------|
| **Sản phẩm** (product) | Bán *cái gì* mới/tốt hơn? | Thêm món cold brew, đổi hạt rang |
| **Quy trình** (process) | Làm *thế nào* nhanh/rẻ hơn? | Máy pha tự động, đặt trước qua app giảm hàng chờ |
| **Mô hình kinh doanh** (business model) | *Ai trả tiền, trả cho cái gì, trả khi nào, và ta tổ chức việc gì để lời?* | Bán gói thuê bao "2 túi cà phê hạt mỗi tháng" thay vì bán lẻ từng túi; cho nhượng quyền thay vì tự mở quán |

Vấn đề: sản phẩm và quy trình dễ bị sao chép và dễ nhanh chóng thành "hàng hóa" (commodity); khi mọi quán đều có cold brew thì lợi thế biến mất. **Mô hình kinh doanh khó sao chép hơn** vì nó là một *hệ thống* gồm nhiều quyết định gắn với nhau (khách hàng nào, kênh nào, nguồn lực nào, cách thu tiền nào); đối thủ phải đổi cả hệ thống chứ không chỉ một tính năng. Đồng thời, mô hình sai thì sản phẩm tốt vẫn lỗ (xem Quibi, mục 3.2).

> **Ví dụ trực giác**: Một máy photocopy bán 29.500 USD khiến phần lớn văn phòng không mua nổi. Cho thuê 95 USD/tháng kèm tính tiền theo bản chụp làm cùng cỗ máy đó vào được hàng chục nghìn văn phòng (xem Case 3.1). *Sản phẩm giữ nguyên, mô hình thay đổi, thị trường thay đổi.*

### 1.2. Mô hình kinh doanh là gì? Nguồn gốc khái niệm

- **Bối cảnh lịch sử**: cụm "business model" lan rộng cuối thập niên 1990 cùng làn sóng dot-com, khi nhiều công ty internet chưa có cách thu tiền rõ ràng; thuật ngữ vì thế bị lạm dụng như lý do để biện minh cho định giá cao. Sau 2000, giới học thuật nghiêm túc hóa khái niệm.
- **Joan Magretta (HBR, 2002), "Why Business Models Matter"**: mô hình kinh doanh là "câu chuyện giải thích doanh nghiệp vận hành thế nào", trả lời hai câu hỏi cổ điển của Peter Drucker: *ai là khách hàng, họ đánh giá cao điều gì?* và *làm thế nào ta kiếm tiền từ đó với chi phí hợp lý?*
- **David Teece (Long Range Planning, 2010), "Business Models, Business Strategy and Innovation"**: mô hình kinh doanh mô tả *cách doanh nghiệp tạo, trao và thu giữ giá trị*; Teece nhấn mạnh phần **thu giữ giá trị** (capture) - công nghệ tốt vẫn có thể bị đối thủ hưởng lợi nếu mô hình không giữ được phần giá trị cho mình.
- **Alexander Osterwalder (luận án 2004, Đại học Lausanne) và Osterwalder & Pigneur (2010), *Business Model Generation***: đưa ra **Business Model Canvas (BMC)** - bảng 9 khối. Theo lời giới thiệu của sách, đây là sản phẩm đồng sáng tạo của khoảng 470 người hành nghề từ 45 quốc gia (nhà xuất bản John Wiley & Sons). BMC phổ biến vì **một trang giấy, nói chung một ngôn ngữ**, giúp cả đội nhìn cùng một bức tranh.
- **Osterwalder, Pigneur, Bernarda, Smith (2014), *Value Proposition Design***: bổ sung **Value Proposition Canvas** để đào sâu khối "Đề xuất giá trị" và "Phân khúc khách hàng" (mục 2.1).
- **Johnson, Christensen, Kagermann (HBR, 12/2008), "Reinventing Your Business Model"**: khung **4 yếu tố** (mục 2.2).
- **Henry Chesbrough (2006), *Open Business Models: How to Thrive in the New Innovation Landscape***: mô hình "mở" (mục 2.3).
- **Gassmann, Frankenberger, Csik (2013, tiếng Đức; 2014, tiếng Anh), *The Business Model Navigator***: 55 mẫu mô hình rút từ khoảng 250 mô hình thành công (mục 2.4).

### 1.3. Phân biệt các khái niệm hay bị lẫn

| Khái niệm | Trả lời câu hỏi | Ví dụ | Khác gì mô hình kinh doanh |
|-----------|-----------------|-------|----------------------------|
| **Chiến lược** (strategy) | Chơi ở đâu, thắng bằng cách nào *so với đối thủ*? | Dẫn đầu chi phí vs khác biệt hóa (Porter) | Mô hình mô tả *cách doanh nghiệp vận hành và kiếm tiền*; chiến lược là *lựa chọn mô hình nào và cạnh tranh ra sao* (Teece: mô hình là "phần cứng", chiến lược là phần chọn) |
| **Mô hình doanh thu** (revenue model) | Thu tiền bằng cách nào? | Bán một lần, thuê bao, hoa hồng, quảng cáo | Chỉ là *một phần* (khối "Dòng doanh thu") của mô hình |
| **Mô hình vận hành** (operating model) | Tổ chức hoạt động nội bộ thế nào? | Tự sản xuất vs gia công | Phần "nguồn lực, quy trình" bên trong mô hình |
| **Kế hoạch kinh doanh** (business plan) | Sẽ làm gì trong 3-5 năm, cần bao nhiêu vốn? | Tài liệu gọi vốn | Kế hoạch là tài liệu; mô hình là cấu trúc logic để lập kế hoạch |
| **Sản phẩm** | Bán cái gì? | Túi cà phê hạt | Sản phẩm chỉ là một phần của đề xuất giá trị |

### 1.4. Vòng lặp "phân tích - đổi mới - thử - đo" (ASCII)

```
   ┌──────────────────────────────────────────────────────────────────────┐
   │  1. MÔ TẢ mô hình hiện tại (BMC + công thức lợi nhuận bằng số)       │
   └──────────────┬───────────────────────────────────────────────────────┘
                  v
   2. CHẨN ĐOÁN: dấu hiệu cần đổi? (khách chưa được phục vụ, đối thủ rẻ ở
      đáy thị trường, công nghệ mới, biên lợi nhuận giảm, tăng trưởng chững)
                  v
   3. SINH Ý TƯỞNG: mẫu mô hình (Navigator/55 mẫu), phản đề ERRC, ghép mẫu
                  v
   4. NHẬP GIẢ THUYẾT: mong muốn (desirability) - khả thi (feasibility)
      - khả sinh lời (viability); xếp theo rủi ro x mức quan trọng
                  v
   5. THỬ rẻ trước (khảo sát, bán trước, thuê bao thử, MVP) ───┐
                  v                                              │ lặp
   6. ĐO unit economics + hiệu ứng cannibalization ──────────────┘
                  v
   7. QUYẾT ĐỊNH: mở rộng / chỉnh / dừng. Triển khai kèm tách hay tích hợp
      vào tổ chức cũ (mục 2.10)
```

### 1.5. Bảng thuật ngữ nền tảng

| Thuật ngữ | Nghĩa ngắn |
|-----------|-----------|
| **Đề xuất giá trị** (Value Proposition) | Lý do khách chọn bạn: việc họ cần làm xong ("job to be done") được giải quyết thế nào |
| **Công thức lợi nhuận** (Profit Formula) | Doanh thu - chi phí - biên lợi nhuận - tốc độ quay tài sản cần để sinh lời mục tiêu |
| **Biên đóng góp** (Contribution Margin) | Doanh thu mỗi đơn vị trừ chi phí biến đổi; phần góp vào chi phí cố định và lợi nhuận |
| **LTV / CAC** | Giá trị vòng đời khách hàng / chi phí có được một khách |
| **Payback** (hoàn vốn CAC) | Số tháng biên đóng góp bù được CAC |
| **Vòng quay vốn** (capital turnover) | Doanh thu / vốn đầu tư; mô hình nhẹ vốn quay nhanh hơn |
| **Hiệu ứng mạng** (network effect) | Giá trị với một người dùng tăng khi có thêm người dùng khác |
| **Cannibalization** (ăn thịt chính mình) | Sản phẩm/mô hình mới lấy khách hoặc doanh thu của sản phẩm/mô hình cũ |
| **Lô-gic thống trị** (dominant logic) | Cách nhìn đã ăn sâu trong tổ chức khiến khó thấy hoặc làm mô hình khác (Prahalad & Bettis, 1986) |
| **Mẫu mô hình** (pattern) | Cấu hình lặp lại của nhiều doanh nghiệp (freemium, thuê bao...) |

### 1.6. Phê bình và giới hạn của lý thuyết mô hình kinh doanh

Không thần thánh hóa Canvas:

1. **BMC là bản chụp tĩnh, không nói gì về cạnh tranh và động lực thị trường.** Canvas không có ô cho đối thủ, hiệu ứng mạng theo thời gian, hay phản ứng của đối thủ; phải bổ sung bằng phân tích ngành (Porter, `1-strategic-management/01`) và lý thuyết trò chơi (`8-ECONOMICS`).
2. **Vẽ đẹp không bằng chứng minh có lời.** Canvas không bắt buộc con số; nhiều đội điền đầy 9 khối mà chưa từng tính biên đóng góp. Vì vậy file này luôn ghép mô hình với **unit economics** (mục 2.6).
3. **"Mẫu mô hình" có thể gây ảo tưởng sao chép.** Danh sách 55 mẫu được rút *sau khi đã thành công* (thiên lệch người sống sót, survivorship bias): ta thấy Netflix, Spotify thuê bao; không thấy hàng loạt công ty thuê bao thất bại. Mẫu là nguồn gợi ý, không phải bảo chứng.
4. **Bằng chứng định lượng về "mô hình mới thì hiệu quả hơn" còn hỗn hợp.** Có nghiên cứu học thuật cho thấy thiết kế mô hình "mới lạ" (novelty) gắn với hiệu quả của doanh nghiệp khởi nghiệp (Zott & Amit, 2007, *Organization Science*; cần đối chiếu), nhưng nghiên cứu quan sát không chứng minh nhân quả, và nhiều mô hình mới vẫn thất bại (Quibi, mục 3.2).
5. **Đổi mô hình đắt hơn dự kiến** vì phải đổi cả tổ chức, KPI, kênh (mục 2.10).

## II. Chi tiết từng thành phần

### 2.1. Phân tích mô hình bằng Canvas ở mức nâng cao

> Cách vẽ 9 khối và ví dụ cơ bản đã có ở `quan-tri-doanh-nghiep-vua-va-nho.md` mục 2.2. Phần này chỉ trình bày **cách đọc và kiểm tra** một canvas đã vẽ.

#### 2.1.1. Chín khối thuộc ba "bên" - để thấy chỗ vỡ

```
        BÊN HIỆU QUẢ (cung)              |   BÊN GIÁ TRỊ          |   BÊN KHÁCH HÀNG (cầu)
  ---------------------------------------|------------------------|---------------------------
  Đối tác chính   Hoạt động chính         |  Đề xuất giá trị       |  Quan hệ khách hàng   Phân khúc KH
                  Nguồn lực chính         |                        |  Kênh
  ---------------------------------------|------------------------|---------------------------
  Cơ cấu chi phí                          |  Dòng doanh thu                          
```

Quy tắc đọc: nhìn **cặp khối** thay vì từng khối. Các cặp sau là nơi mô hình hay "vỡ":

| Cặp khối cần khớp | Câu hỏi kiểm tra | Dấu hiệu lệch |
|-------------------|------------------|----------------|
| Phân khúc KH ↔ Đề xuất giá trị | Phân khúc này thật sự có "việc cần làm" mà ta giải quyết? | Khách khen "hay" nhưng không trả tiền |
| Đề xuất giá trị ↔ Dòng doanh thu | Khách trả cho *giá trị nào*, đo bằng đơn vị nào (lượt, tháng, kết quả)? | Tính tiền theo cái khách không coi là giá trị (ví dụ tính theo giờ trong khi khách mua kết quả) |
| Kênh ↔ Chi phí thu hút (CAC) | Kênh có đủ rẻ để CAC < LTV? | CAC tăng mỗi quý khi mở rộng |
| Nguồn lực chính ↔ Cơ cấu chi phí | Chi phí cố định có được "trải" đủ nhiều đơn vị? | Công suất dưới điểm hòa vốn |
| Quan hệ KH ↔ Doanh thu định kỳ | Quan hệ lâu dài có chuyển thành mua lại? | Tỷ lệ rời bỏ cao |
| Đối tác chính ↔ Hoạt động chính | Phụ thuộc đối tác nào, nếu họ đổi chính sách? | Phụ thuộc một sàn/một nhà cung cấp |

#### 2.1.2. "Đọc" canvas bằng công thức, không bằng cảm giác

Tại sao cần bước này? Vì canvas là chữ, còn quyết định đầu tư là số. Quy trình 3 bước:

1. **Gắn một con số cho mỗi dòng doanh thu**: giá, số lượt/khách, tần suất.
2. **Gắn một con số cho mỗi dòng chi phí chính** và phân loại *biến đổi* hay *cố định*.
3. **Tính biên đóng góp trên một đơn vị giá trị** (một lượt, một thuê bao-tháng, một đơn) rồi mới nhân lên quy mô (xem 2.6).

#### 2.1.3. Value Proposition Canvas (VPC)

**Nguồn gốc và lý do**: nhiều canvas thất bại không ở chỗ thiếu tính năng mà ở chỗ sản phẩm không khớp "việc khách cần làm". Osterwalder và cộng sự (2014) tách khối khách hàng thành **hồ sơ khách hàng** (bên phải, hình tròn) và khối đề xuất giá trị thành **bản đồ giá trị** (bên trái, hình vuông) để kiểm tra độ khớp.

```
    BẢN ĐỒ GIÁ TRỊ (ta cung cấp)           HỒ SƠ KHÁCH HÀNG (họ cần)
  ┌─────────────────────────────┐        ┌──────────────────────────────┐
  │ Sản phẩm & dịch vụ ─────────┼───────>│ Công việc cần làm (jobs)     │
  │ Giảm đau (pain relievers) ──┼───────>│ Nỗi đau (pains)              │
  │ Tạo lợi ích (gain creators) ┼───────>│ Lợi ích mong muốn (gains)    │
  └─────────────────────────────┘        └──────────────────────────────┘
          FIT = mỗi ô trái "chạm" một ô phải quan trọng với khách
```

Ba mức "khớp" (fit) theo sách: **problem-solution fit** (giải pháp giải đúng vấn đề, trên giấy), **product-market fit** (khách thật sự mua và dùng, xem file 05), **business model fit** (có thể kiếm tiền lặp lại, mục 2.6). Thứ tự này quan trọng: đa số đội nhảy thẳng vào mô hình doanh thu mà chưa kiểm chứng ô đầu.

Ví dụ ngắn quán cà phê (giả định): *Job*: "bắt đầu buổi sáng không phải xếp hàng và uống thứ ngon ổn định". *Pain*: xếp hàng 8 phút, chất lượng không đều. *Gain*: được nhận ra, tích điểm. *Pain reliever*: đặt trước, lấy theo giờ; thuê bao ly mỗi ngày. Nếu khách thật ra sợ "ví tiền bị trừ hàng tháng khi không dùng" (nỗi đau mới do mô hình thuê bao tạo ra), phải thêm "tạm dừng một tháng bất kỳ".

### 2.2. Khung 4 yếu tố của Johnson - Christensen - Kagermann (HBR, 12/2008)

**Bối cảnh**: Mark Johnson (Innosight), Clayton Christensen (Harvard) và Henning Kagermann (SAP) quan sát rằng các công ty lớn thường đổi sản phẩm nhưng khó đổi cách kinh doanh, nên đề xuất một khung đơn giản hơn canvas, tập trung vào **bốn yếu tố liên kết** (đoạn dưới tóm tắt từ bài báo, cần đối chiếu nguyên văn):

| Yếu tố | Nghĩa | Câu hỏi |
|--------|-------|---------|
| **1. Đề xuất giá trị cho khách** (Customer Value Proposition - CVP) | Giúp khách hoàn thành một "việc" quan trọng *tốt hơn* các phương án thay thế | Việc gì? Khách hiện làm thế nào? Ta tốt hơn ở đâu? |
| **2. Công thức lợi nhuận** (Profit Formula) | Cách doanh nghiệp tạo giá trị cho chính nó: mô hình doanh thu, cơ cấu chi phí, **biên lợi nhuận mục tiêu, tốc độ quay tài sản (vòng quay)** | Cần bao nhiêu doanh thu/biên/vòng quay để đạt lợi nhuận mong muốn? |
| **3. Nguồn lực chính** (Key Resources) | Con người, công nghệ, sản phẩm, cơ sở, thiết bị, kênh, thương hiệu để *trao* giá trị | Ta cần gì để giao CVP? |
| **4. Quy trình chính** (Key Processes) | Quy trình, quy tắc, chỉ số, chuẩn mực khiến việc giao giá trị lặp lại và mở rộng được | Việc nào phải làm đều, đúng chuẩn? |

**Tại sao khung này hữu ích hơn khi đổi mới?** Vì nó chỉ ra rằng yếu tố 3-4 (nguồn lực, quy trình) là **thứ khiến doanh nghiệp cũ khó đổi**: cùng một đề xuất giá trị mới đòi hỏi quy trình, KPI và quy tắc khác (liên hệ khung "Resources-Processes-Values" của Christensen, mục 2.10). Hai điểm quan trọng trong bài:

- **Công thức lợi nhuận bắt đầu từ doanh thu mục tiêu nhưng định nghĩa bằng biên và vòng quay.** Cùng lợi nhuận mục tiêu có nhiều "con đường": biên cao + vòng quay thấp (cửa hàng đồ xa xỉ) hoặc biên thấp + vòng quay cao (siêu thị). Đây là liên hệ trực tiếp với phân rã ROE (DuPont) ở `3-financial-management/05`.
- **Khi nào mới đáng đổi mô hình**: bài báo cảnh báo rằng chỉ đáng đổi khi mô hình mới *thay đổi cục diện* thị trường hoặc phục vụ nhóm khách chưa được phục vụ; đổi mô hình chỉ để "khác" là lãng phí. Các tình huống thúc đẩy theo bài (tóm tắt): có nhóm khách lớn chưa được phục vụ; có công nghệ đột phá cần mô hình mới để thương mại hóa; có "việc cần làm" chưa ai giải; cần chặn đối thủ bám đáy thị trường (liên hệ file 10); cần phản ứng khi nền tảng cạnh tranh thay đổi.

**Bảng tự đánh giá (mẫu)**: điền mô hình cũ và mô hình mới theo 4 yếu tố rồi hỏi: yếu tố nào *khác*? yếu tố nào *khó đổi nhất*?

| Yếu tố | Mô hình hiện tại | Mô hình đề xuất | Mức khác biệt (1-5) | Khó đổi vì |
|--------|------------------|-----------------|--------------------|-------------|
| CVP | | | | |
| Công thức lợi nhuận | | | | |
| Nguồn lực chính | | | | |
| Quy trình chính | | | | |

### 2.3. Mô hình kinh doanh mở (Chesbrough)

**Bối cảnh**: Henry Chesbrough (UC Berkeley) từng đề xuất "đổi mới mở" (open innovation, 2003): ý tưởng có thể đi vào và ra khỏi doanh nghiệp. Trong *Open Business Models* (2006) ông kéo logic đó sang mô hình kinh doanh: **doanh nghiệp tìm giá trị từ ý tưởng/công nghệ của người khác và cho người khác khai thác ý tưởng của mình**.

| Hướng | Cách làm | Ví dụ |
|-------|----------|-------|
| **Từ ngoài vào** (outside-in) | Mua/cấp phép công nghệ, cộng tác với startup, nhờ cộng đồng góp ý | Doanh nghiệp F&B hợp tác nhà cung cấp phần mềm thay vì tự viết |
| **Từ trong ra** (inside-out) | Cấp phép bằng sáng chế/nhãn hiệu, tách spin-off, nhượng quyền | Thương hiệu cà phê cấp quyền cho đối tác mở điểm (mục 2.5.8) |

**Lý do cần**: khi chi phí đổi mới tăng và vòng đời sản phẩm ngắn lại, tự làm hết ngày càng đắt (đây là lập luận của Chesbrough). **Giới hạn**: mở cũng có rủi ro rò rỉ tài sản trí tuệ (xem `9-business-law-and-ethics/03-intellectual-property.md`), phụ thuộc đối tác và chia sẻ phần giá trị thu về. Chesbrough (2007, *Strategy & Leadership*) còn đề xuất thang mức độ "trưởng thành" của mô hình từ mô hình "mơ hồ" đến mô hình "đổi mới tích hợp" (cần đối chiếu chi tiết); ý chính là mô hình chín muồi đi kèm khả năng *thử nhiều mô hình* thay vì bảo vệ một mô hình. Trong bài *Business Model Innovation: Opportunities and Barriers* (*Long Range Planning*, 2010) ông lập luận rằng rào cản chính là **nhận thức** (cách nhìn quen thuộc), không phải công nghệ (mục 2.10).

### 2.4. St. Gallen Business Model Navigator và 55 mẫu

**Nguồn gốc**: nhóm Đại học St. Gallen (Thụy Sĩ) của Oliver Gassmann, Karolin Frankenberger và Michaela Csik phân tích **khoảng 250 mô hình kinh doanh thành công** trong khoảng 25 năm và rút ra **55 mẫu** (patterns) - xem sách *Geschäftsmodelle entwickeln* (2013) / *The Business Model Navigator* (2014; bản 3 do Pearson phát hành 2025).

**Phát hiện chính của họ (nhận định có lập luận)**: phần lớn mô hình "mới" thực ra là **tái tổ hợp mẫu có sẵn** từ ngành khác, ví dụ đưa mẫu "Rent Instead of Buy" từ thuê xe sang thuê dụng cụ, hoặc "Subscription" từ báo chí sang phần mềm. Nghĩa là đổi mới mô hình **không đòi hỏi thiên tài mà đòi hỏi quy trình sao chép có chọn lọc từ ngành khác**.

**Khung "tam giác kỳ diệu" (magic triangle)** - bốn câu hỏi định nghĩa mô hình:

| Chiều | Câu hỏi | Tương ứng canvas |
|-------|---------|------------------|
| **Ai** (Who) | Khách hàng mục tiêu là ai? | Phân khúc, kênh, quan hệ |
| **Cái gì** (What) | Giá trị trao cho khách? | Đề xuất giá trị |
| **Thế nào** (How) | Chuỗi giá trị tạo giá trị ra sao? | Hoạt động, nguồn lực, đối tác |
| **Tại sao có lời** (Why) | Cơ chế doanh thu/chi phí? | Doanh thu, chi phí |

Đổi mới = đổi **ít nhất hai** trong bốn chiều (theo tác giả).

**Một số mẫu thuộc 55 mẫu** (tên theo bản tiếng Anh, tôi chỉ nêu những mẫu được gọi tên trong tài liệu đã tra và thường được dẫn; **cần tra danh sách đầy đủ trong sách**): Add-On, Freemium, Subscription, Pay Per Use, Razor and Blade, Rent Instead of Buy, Two-Sided Market, Long Tail, Open Business Model, Lock-in, Flat Rate, License, Orchestrator, Peer-to-Peer, Solution Provider, Supermarket, Self-Service. Quy trình 4 pha của Navigator: **Initiation** (phân tích mô hình hiện tại) - **Ideation** (dùng thẻ mẫu để tái tổ hợp) - **Integration** (hoàn thiện, kiểm tra tính nhất quán, so với mô hình cũ) - **Implementation** (triển khai, thử nghiệm).

**Cách dùng thực tế cho SME (3 bước)**: (1) viết mô hình hiện tại bằng 4 câu hỏi; (2) lấy 3-5 mẫu *từ ngành khác* và hỏi "nếu áp mẫu này vào công việc của ta thì khách nào trả tiền, ta thu bằng cách nào?"; (3) chọn tối đa 2 phương án để thử (mục 2.8).

### 2.5. Các mẫu mô hình chính: logic kinh tế, điều kiện, rủi ro

Với mỗi mẫu: **vấn đề giải quyết** → **logic** → **điều kiện thành công** → **rủi ro/phê bình**.

#### 2.5.1. Freemium

- **Vấn đề**: chi phí thu hút khách cao, sản phẩm số có chi phí biên gần 0 nên cho dùng thử miễn phí là cách lan truyền.
- **Logic**: số nhỏ trả phí gánh chi phí cho số lớn dùng miễn phí. Cần **tỷ lệ chuyển đổi** đủ cao: biên đóng góp dương khi chuyển đổi $c > \dfrac{c_{free}}{ARPPU - c_{paid} + c_{free}}$ (suy ra từ cân bằng chi phí, mục 2.6).
- **Điều kiện**: chi phí phục vụ người dùng miễn phí rất thấp; có tính năng "trả tiền" khác biệt rõ; có hiệu ứng lan truyền.
- **Rủi ro**: người dùng miễn phí tốn chi phí hỗ trợ; "đủ dùng nên không nâng cấp"; nghiên cứu trường hợp thất bại thường do tính năng miễn phí quá hào phóng. Dropbox, Spotify là ví dụ thường dẫn; con số chuyển đổi cụ thể trong các nguồn công khai khác nhau, **không dùng làm chuẩn**.

#### 2.5.2. Thuê bao (Subscription)

- **Vấn đề**: bán lẻ từng lần buộc phải "mua lại khách" mỗi tháng; thuê bao biến doanh thu từ sự kiện thành **dòng**.
- **Logic**: $LTV = \dfrac{ARPU \times GM}{c}$ với $c$ là tỷ lệ rời bỏ hàng tháng - giảm rời bỏ 4% → 2% nhân đôi vòng đời (mục 2.6). Doanh thu dự báo được, giúp lập kế hoạch tồn kho/nhân sự.
- **Điều kiện**: nhu cầu lặp lại hoặc giá trị tăng theo thời gian; chi phí chuyển đổi/ thói quen; dễ hủy nhưng khó muốn hủy.
- **Rủi ro**: **mệt mỏi thuê bao** (subscription fatigue), khách ôm hợp đồng không dùng sinh khiếu nại; phải tôn trọng quy định bảo vệ người tiêu dùng khi gia hạn tự động (cần đối chiếu Luật Bảo vệ quyền lợi người tiêu dùng hiện hành). **Lịch sử ví dụ**: Netflix bắt đầu cho thuê DVD qua bưu điện tính theo từng đĩa, đến tháng 9/1999 giới thiệu thuê bao tháng và đến 1/2007 bổ sung phát trực tuyến cho thuê bao hiện có (theo các nguồn lịch sử công ty; ngày chính xác khác nhau giữa nguồn). Điểm đáng học: đổi cách *tính tiền* (bỏ phí trễ hạn, thu hàng tháng) đã giải quyết một nỗi đau lớn của khách (phí trễ hạn) và thay đổi toàn bộ cấu trúc doanh thu.

#### 2.5.3. Sàn giao dịch/nền tảng hai phía và hiệu ứng mạng

- **Vấn đề**: người mua và người bán khó tìm nhau, khó tin nhau. Nền tảng giảm chi phí tìm kiếm và rủi ro, thu **hoa hồng** (take rate).
- **Lý thuyết nền**: Rochet & Tirole (2003) về thị trường hai phía; Eisenmann, Parker & Van Alstyne (HBR, 2006) "Strategies for Two-Sided Markets". Điểm cốt lõi: nền tảng phải **định giá cả hai phía**, thường *trợ giá* phía nhạy cảm hơn (bên cung hoặc cầu) để thu từ phía còn lại.
- **Hiệu ứng mạng**: *cùng phía* (mạng xã hội: thêm bạn thì có lợi) và *chéo phía* (thêm người bán thì người mua có thêm lựa chọn). "Định luật Metcalfe" (giá trị ~ $n^2$) thường bị dẫn quá mức; Briscoe, Odlyzko & Tilly (2006) cho rằng giá trị tăng chậm hơn (khoảng $n\log n$). Do vậy không nên giả định lợi thế mạng *tự động* thắng.
- **Vấn đề con gà - quả trứng và "thanh khoản" (liquidity)**: nếu mỗi người mua chỉ phù hợp với 5% người bán, xác suất tìm được ít nhất một người bán phù hợp là $1-(1-0{,}05)^{S}$: 22,6% với 5 người bán, 64,2% với 20, 98,3% với 80 (khối C). Nền tảng nhỏ vì thế phải **tập trung vào một ngách địa lý/loại hàng** để đạt thanh khoản nhanh thay vì rải mỏng.
- **Rủi ro**: **đa nền tảng** (multi-homing: người bán dùng nhiều sàn nên chuyển dễ), **rò rỉ giao dịch** (hai bên đi ngoài sàn sau khi gặp nhau), chi phí trợ giá đốt tiền, và quy định pháp lý (mục 2.12).
- **Unit economics sàn**: mỗi đơn, doanh thu hoa hồng trừ phí thanh toán, trợ giá, vận hành. Hoa hồng 10,4% là điểm hòa vốn trong ví dụ giả định ở 2.6, và 18% cho LTV/CAC khoảng 3,0.

#### 2.5.4. Razor-and-Blade (bán lỗ máy, lãi vật tư)

- **Logic**: bán nền tảng rẻ để khóa khách, lấy lãi từ vật tư tiêu hao lặp lại: $LTV = -\text{lỗ bán máy} + \sum_t S_t \times (\text{biên vật tư})/(1+r)^t$ với $S_t$ là tỷ lệ khách còn giữ.
- **Phê bình lịch sử quan trọng**: câu chuyện "Gillette tặng dao cạo để bán lưỡi" là **huyền thoại phổ biến chưa kiểm chứng đầy đủ**: các nguồn lịch sử cho thấy King C. Gillette được cấp bằng sáng chế dao cạo an toàn lưỡi thay vào năm 1904 nhưng mô hình "máy rẻ - vật tư đắt" không phải do Gillette phát minh và việc Gillette *tặng* dao cạo là chưa rõ; nghiên cứu pháp lý của Randall Picker về "razors-and-blades myth(s)" (cần đối chiếu nguồn) lập luận rằng điều kiện của mẫu này hẹp hơn người ta tưởng. Bài học: **mẫu chỉ hiệu quả khi vật tư không thể dễ dàng thay bằng hàng của bên thứ ba** (khóa bằng sáng chế, chip, định dạng độc quyền); nếu không, đối thủ bán vật tư rẻ hơn và bạn chỉ còn lỗ máy.
- **Kết quả tính (khối A)**: với giả định bán lỗ 20.000 đồng/máy, lưỡi lãi 31.000 đồng, 8 gói/năm, chiết khấu 12%: LTV mỗi khách là 324.189 đồng nếu giữ chân 40%/năm và **765.322 đồng** nếu giữ chân 85%/năm (gấp 2,4 lần). Nghĩa là **cái được định giá là khả năng giữ khách (khóa), không phải chiết khấu máy**.

#### 2.5.5. Đuôi dài (Long Tail)

- **Nguồn gốc**: Chris Anderson (Wired, 2004; sách 2006). Khi chi phí lưu kho/phân phối gần 0 (sản phẩm số, kho trung tâm), tổng doanh số của vô số mặt hàng ít bán có thể ngang đầu nhóm bán chạy.
- **Phê bình**: Anita Elberse (HBR, 2008, "Should You Invest in the Long Tail?") phân tích dữ liệu nhạc/video và thấy doanh số **tập trung vào đầu bảng nhiều hơn** so với kỳ vọng; "đuôi" phần lớn là khách nặng ký chuyển sang mua đồ ít phổ biến. Với SME: chỉ nên đầu tư đuôi dài khi chi phí giữ mỗi mã hàng cận 0.

#### 2.5.6. Trả theo lượt dùng và cho thuê (Pay-per-use / Rent instead of buy)

- **Vấn đề**: giá mua ban đầu quá lớn so với ngân sách khách; khách chỉ cần *chức năng*, không cần sở hữu.
- **Logic**: chuyển chi phí vốn từ khách sang doanh nghiệp; doanh nghiệp hưởng doanh thu theo thời gian và học dữ liệu sử dụng. **Cái giá**: doanh nghiệp phải có **vốn để sở hữu tài sản cho thuê**, vòng quay vốn giảm; và phải *mở rộng thị trường* đủ lớn để bù. Case 3.1 và khối B định lượng: trong giả định minh họa, mỗi máy cho thuê có NPV 5.959 USD so với biên bán một lần 19.500 USD, tức thuê chỉ hơn bán khi nó **mở rộng số khách ít nhất 3,27 lần**.

#### 2.5.7. Nhượng quyền (Franchising)

- **Logic**: bên nhượng quyền bán *hệ thống* (thương hiệu, quy trình, đào tạo, chuỗi cung ứng) và nhận phí ban đầu cùng phí định kỳ; bên nhận bỏ vốn và vận hành. Vòng quay vốn của bên nhượng cao vì **vốn đầu tư điểm bán do người khác bỏ ra** (đổi lại bên nhượng quyền gánh rủi ro thương hiệu).
- **Tính (khối B, giả định)**: điểm bán doanh thu 450 triệu đồng/tháng, EBITDA 20%, phí 5% + marketing 2%, vốn 1,2 tỷ + phí ban đầu 150 triệu: bên nhận hoàn vốn sau **23,1 tháng** (13,3 tháng nếu không có phí); bên nhượng quyền thu khoảng **408 triệu đồng/điểm/năm** (phí ban đầu chia 5 năm). Hai bên cùng "đồng ý" chỉ khi bên nhận vẫn còn đủ biên sau phí.
- **Pháp lý Việt Nam (cần đối chiếu văn bản hiện hành)**: nhượng quyền thương mại nằm trong Luật Thương mại 2005 và được hướng dẫn bởi Nghị định 35/2006/NĐ-CP (đã được sửa đổi bởi Nghị định 120/2011/NĐ-CP và Nghị định 08/2018/NĐ-CP; thủ tục đăng ký theo Thông tư 09/2006/TT-BTM và các sửa đổi, trong đó có Thông tư 03/2024/TT-BCT theo nguồn đã tra). Theo các nguồn đã tra: bên nhượng quyền phải **đăng ký hoạt động nhượng quyền** trước khi nhượng và phải gửi bản giới thiệu cùng hợp đồng mẫu cho bên nhận **ít nhất 15 ngày làm việc trước khi ký**. Điều kiện chi tiết (như thời gian kinh doanh tối thiểu của bên nhượng) cần đối chiếu văn bản hợp nhất.

#### 2.5.8. Bảng so sánh các mẫu

| Mẫu | Ai trả, trả khi nào | Chỉ số trọng yếu | Nơi dễ vỡ | Liên kết |
|-----|---------------------|------------------|-----------|----------|
| Freemium | Thiểu số trả theo tháng | Tỷ lệ chuyển đổi, chi phí phục vụ free | Free quá hào phóng | 2-marketing/10 |
| Thuê bao | Khách trả định kỳ | Churn, LTV/CAC, payback | Rời bỏ cao, mệt mỏi | 2-marketing/03 |
| Sàn/nền tảng | Hoa hồng theo giao dịch | Take rate, thanh khoản, CM/đơn | Đa nền tảng, rò rỉ giao dịch | 8-ECONOMICS |
| Razor-blade | Máy rẻ, vật tư lặp lại | Giữ chân vật tư, biên vật tư | Vật tư bị thay thế | 9/03-IP |
| Long tail | Nhiều mặt hàng ít bán | Chi phí giữ mỗi mã | Đuôi không bù nổi chi phí | 2-marketing/09 |
| Trả theo lượt/cho thuê | Theo mức dùng | Sử dụng/máy, vòng quay vốn | Vốn lớn, dùng thấp | 3-financial/02 |
| Nhượng quyền | Phí đầu + phí định kỳ | Doanh thu điểm, biên sau phí | Kiểm soát chất lượng | 9/01-02 |

### 2.6. Unit economics theo mô hình: contribution margin, LTV/CAC, vòng quay vốn, payback

**Tại sao cần?** Canvas cho biết *bạn kiếm tiền từ đâu*, còn unit economics cho biết *mỗi đơn vị giá trị có lời không*. Nếu mỗi lượt bán lỗ thì tăng quy mô chỉ làm lỗ nhanh hơn. Đây là khâu biến "ý tưởng mô hình" thành "giả thuyết đo được".

**Công thức (giải thích từng biến)**

- **Biên đóng góp trên một đơn vị**: $CM = P - V$, với $P$ là giá/doanh thu mỗi đơn vị và $V$ là chi phí biến đổi mỗi đơn vị (giá vốn, giao hàng, phí thanh toán, trợ giá...). Phải tính **trước** chi phí cố định vì chi phí cố định không đổi theo số đơn vị.
- **LTV với tỷ lệ rời bỏ ổn định**: $LTV = \dfrac{ARPU \times GM}{c}$, trong đó $ARPU$ là doanh thu bình quân mỗi khách mỗi tháng, $GM$ là biên lợi nhuận gộp, $c$ là tỷ lệ rời bỏ hàng tháng; $1/c$ là vòng đời kỳ vọng (tháng). Công thức giả định $c$ không đổi và bỏ qua chiết khấu; chặn trên cho khách ổn định, thường *lạc quan* nếu $c$ cao ở những tháng đầu.
- **CAC**: tổng chi phí bán hàng-marketing để có khách mới / số khách mới.
- **Payback (hoàn vốn CAC)**: $\dfrac{CAC}{ARPU \times GM}$ (tháng). Đây là thước đo **thanh khoản**: dù LTV/CAC lớn, payback dài thì doanh nghiệp cần nhiều tiền mặt để tăng trưởng.
- **Vòng quay vốn** (capital turnover): $\dfrac{\text{Doanh thu}}{\text{Vốn đầu tư}}$; cùng lợi nhuận mục tiêu, mô hình vốn nhẹ cần biên thấp hơn (công thức lợi nhuận của JCK). Nhượng quyền, nền tảng thường vốn nhẹ; cho thuê tài sản vốn nặng.
- **Hòa vốn**: $Q^* = \dfrac{F}{CM}$ với $F$ là chi phí cố định.

> **Quy ước phổ biến** "LTV/CAC > 3" và "payback dưới 12 tháng" là kinh nghiệm trong cộng đồng SaaS (thường gắn với các bài viết của David Skok), **không phải định luật**; giá trị hợp lý phụ thuộc biên, vốn và độ chắc chắn của $c$. Xem thêm `2-marketing-management/03-customer-life-time-value.md`.

#### Mã Python đã chạy - khối A: bốn mẫu (giả định minh họa)

```python
# Khoi A: don vi kinh te (unit economics) cho 4 mo hinh - GIA DINH MINH HOA (don vi: dong)
# 1) Freemium: 100.000 nguoi dung; ARPPU 99k; chi phi phuc vu free 2k, paid 15k /thang
users, arppu, c_free, c_paid = 100_000, 99_000, 2_000, 15_000
for conv in [0.01, 0.02, 0.03, 0.05]:
    paid = users * conv
    cm = paid * arppu - (users - paid) * c_free - paid * c_paid
    print(f"[Freemium] conv={conv:.0%} CM/thang={cm/1e6:8.1f} trieu")
print("[Freemium] conv hoa von =", round(c_free / (arppu - c_paid + c_free), 4))

# 2) Thue bao: LTV = ARPU*GM/churn ; payback = CAC/(ARPU*GM)
arpu, gm, cac = 199_000, 0.55, 350_000
for churn in [0.04, 0.06, 0.08, 0.12]:
    ltv = arpu * gm / churn
    print(f"[Thue bao] churn={churn:.0%} LTV={ltv:,.0f} LTV/CAC={ltv/cac:.2f}")
print("[Thue bao] payback (thang) =", round(cac / (arpu * gm), 2))

# 3) San giao dich (marketplace): contribution moi don
aov, pay_fee, subsidy, ops = 180_000, 0.015, 12_000, 4_000
orders_m, cac_b, ret_m = 2.0, 60_000, 0.85
life = 1 / (1 - ret_m)
for take in [0.10, 0.12, 0.15, 0.18, 0.22]:
    cm = aov * take - aov * pay_fee - subsidy - ops
    print(f"[San] take={take:.0%} CM/don={cm:8,.0f} LTV/CAC={cm*orders_m*life/cac_b:5.2f}")
print("[San] take hoa von (CM=0) =", round((aov * pay_fee + subsidy + ops) / aov, 4))

# 4) Razor-blade: LTV chiet khau 12%/nam, 7 nam, giu chan hang nam 'ret'
razor_gap = 170_000 - 150_000     # ban lo 20k moi may
blade_cm, packs, r = 45_000 - 14_000, 8, 0.12
for ret in [0.4, 0.55, 0.7, 0.85]:
    pv, surv = -razor_gap, 1.0
    for y in range(1, 8):
        pv += surv * packs * blade_cm / (1 + r) ** y
        surv *= ret
    print(f"[Razor-blade] giu chan {ret:.0%}/nam -> LTV/khach = {pv:,.0f}")
```

Kết quả chạy:

```text
[Freemium] conv=1% CM/thang=  -114.0 trieu
[Freemium] conv=2% CM/thang=   -28.0 trieu
[Freemium] conv=3% CM/thang=    58.0 trieu
[Freemium] conv=5% CM/thang=   230.0 trieu
[Freemium] conv hoa von = 0.0233
[Thue bao] churn=4% LTV=2,736,250 LTV/CAC=7.82
[Thue bao] churn=6% LTV=1,824,167 LTV/CAC=5.21
[Thue bao] churn=8% LTV=1,368,125 LTV/CAC=3.91
[Thue bao] churn=12% LTV=912,083 LTV/CAC=2.61
[Thue bao] payback (thang) = 3.2
[San] take=10% CM/don=    -700 LTV/CAC=-0.16
[San] take=12% CM/don=   2,900 LTV/CAC= 0.64
[San] take=15% CM/don=   8,300 LTV/CAC= 1.84
[San] take=18% CM/don=  13,700 LTV/CAC= 3.04
[San] take=22% CM/don=  20,900 LTV/CAC= 4.64
[San] take hoa von (CM=0) = 0.1039
[Razor-blade] giu chan 40%/nam -> LTV/khach = 324,189
[Razor-blade] giu chan 55%/nam -> LTV/khach = 412,091
[Razor-blade] giu chan 70%/nam -> LTV/khach = 548,479
[Razor-blade] giu chan 85%/nam -> LTV/khach = 765,322
```

**Diễn giải kết quả (từng mẫu)**

1. **Freemium**: với 100.000 người dùng, chuyển đổi 2% làm biên đóng góp **âm 28 triệu/tháng**; 3% cho **+58 triệu**. Điểm hòa vốn $c^*=2.000/(99.000-15.000+2.000)=2{,}33\%$. Cùng một sản phẩm, khác biệt 1 điểm phần trăm chuyển đổi đổi dấu lợi nhuận: hãy **đo chuyển đổi trước khi mở rộng người dùng miễn phí**, vì mỗi người miễn phí có chi phí.
2. **Thuê bao**: ARPU 199.000, GM 55%, CAC 350.000: payback **3,2 tháng**; LTV/CAC đi từ 7,82 (rời bỏ 4%) xuống 2,61 (12%). Một mô hình *chấp nhận được* ở rời bỏ 6% (5,21) trở nên mong manh ở 12%. **Rời bỏ, không phải giá, là đòn bẩy lớn nhất.**
3. **Sàn**: mỗi đơn 180.000 đồng, phí thanh toán 1,5%, trợ giá 12.000, vận hành 4.000. Hoa hồng 10% làm mỗi đơn lỗ 700 đồng; 18% cho biên đóng góp 13.700 đồng và LTV/CAC 3,04. Hoa hồng hòa vốn ≈ **10,39%**. Hệ quả: phí hoa hồng và trợ giá là **hai đòn bẩy cùng chiều**; bớt trợ giá hoặc tăng phí đều cải thiện biên, nhưng tăng phí khiến người bán sang sàn khác (đa nền tảng).
4. **Razor-blade**: như mục 2.5.4: giữ chân quyết định giá trị.

#### Mã Python đã chạy - khối B: cho thuê/trả theo lượt, nhượng quyền, Quibi (giả định minh họa)

```python
# Khoi B: cho thue tra theo luot (kieu Xerox 914) / nhuong quyen / Quibi - GIA DINH MINH HOA
make_cost, sale_price = 10_000, 29_500          # USD (gia thanh gia dinh; gia ban theo nguon thu cap)
lease, free_copies, per_copy, service = 95, 2000, 0.04, 60
for use in [2000, 4000, 6000, 10000]:
    net = lease + max(0, use - free_copies) * per_copy - service
    print(f"[Thue] {use:>6} ban/thang -> dong tien rong/may/thang = {net:6.0f} USD, hoan von = {make_cost/net:6.1f} thang")
net = lease + 8000 * per_copy - service
npv = -make_cost + sum(net / 1.01 ** k for k in range(1, 61))      # 60 thang, 1%/thang
print(f"[Thue] NPV/may (60 thang, 1%/thang, 10.000 ban/thang) = {npv:,.0f} USD; bien loi nhuan ban mot lan = {sale_price-make_cost:,}")
print(f"[Thue] can mo rong thi truong toi thieu = {(sale_price-make_cost)/npv:.2f} lan de thue >= ban")

# Nhuong quyen (don vi: dong): doanh thu diem 450 trieu/thang, EBITDA 20%, phi 5% + marketing 2%
rev, ebitda_pct, royalty, mkt, capex, fee = 450e6, 0.20, 0.05, 0.02, 1.2e9, 150e6
cash = rev * (ebitda_pct - royalty - mkt)
print(f"[Nhuong quyen] ben nhan: dong tien/thang={cash/1e6:.1f} trieu, hoan von={(capex+fee)/cash:.1f} thang (truoc phi: {capex/(rev*ebitda_pct):.1f})")
print(f"[Nhuong quyen] ben nhuong/diem/nam={(fee/5+12*rev*(royalty+mkt))/1e6:.0f} trieu (phi ban dau chia 5 nam)")

# Quibi: 1,75 ty USD da huy dong; gia/thang theo bao chi (can doi chieu): 5 USD co quang cao, 8 USD khong
for subs, price in [(2e6, 5), (2e6, 8), (7.4e6, 5), (7.4e6, 8)]:
    ann = subs * price * 12
    print(f"[Quibi] {subs/1e6:.1f}M thue bao x {price} USD -> {ann/1e6:5.0f} trieu USD/nam; so nam hoan 1,75 ty (chua tinh chi phi) = {1.75e9/ann:.1f}")
print("[Quibi] dung chuyen doi thu 8%: can", int(2e6 / 0.08 / 1e6), "trieu luot dung thu de co 2 trieu tra phi")
```

Kết quả chạy:

```text
[Thue]   2000 ban/thang -> dong tien rong/may/thang =     35 USD, hoan von =  285.7 thang
[Thue]   4000 ban/thang -> dong tien rong/may/thang =    115 USD, hoan von =   87.0 thang
[Thue]   6000 ban/thang -> dong tien rong/may/thang =    195 USD, hoan von =   51.3 thang
[Thue]  10000 ban/thang -> dong tien rong/may/thang =    355 USD, hoan von =   28.2 thang
[Thue] NPV/may (60 thang, 1%/thang, 10.000 ban/thang) = 5,959 USD; bien loi nhuan ban mot lan = 19,500
[Thue] can mo rong thi truong toi thieu = 3.27 lan de thue >= ban
[Nhuong quyen] ben nhan: dong tien/thang=58.5 trieu, hoan von=23.1 thang (truoc phi: 13.3)
[Nhuong quyen] ben nhuong/diem/nam=408 trieu (phi ban dau chia 5 nam)
[Quibi] 2.0M thue bao x 5 USD ->   120 trieu USD/nam; so nam hoan 1,75 ty (chua tinh chi phi) = 14.6
[Quibi] 2.0M thue bao x 8 USD ->   192 trieu USD/nam; so nam hoan 1,75 ty (chua tinh chi phi) = 9.1
[Quibi] 7.4M thue bao x 5 USD ->   444 trieu USD/nam; so nam hoan 1,75 ty (chua tinh chi phi) = 3.9
[Quibi] 7.4M thue bao x 8 USD ->   710 trieu USD/nam; so nam hoan 1,75 ty (chua tinh chi phi) = 2.5
[Quibi] dung chuyen doi thu 8%: can 25 trieu luot dung thu de co 2 trieu tra phi
```

**Diễn giải**: (1) cho thuê chỉ hấp dẫn khi mức dùng thực tế cao (2.000 bản/tháng hoàn vốn sau 286 tháng; 10.000 bản/tháng sau 28 tháng); (2) NPV thuê = 5.959 USD nhỏ hơn biên bán một lần 19.500 USD, nên thuê chỉ thắng nếu mở rộng thị trường ≥3,27 lần; (3) nhượng quyền cho hoàn vốn 23,1 tháng với bên nhận và dòng tiền ổn định cho bên nhượng; (4) số Quibi phục vụ Case 3.2.

### 2.7. Đo vòng quay vốn và dòng tiền khi đổi mô hình

Khi chuyển từ **bán một lần** sang **thuê bao/cho thuê**, doanh thu *ghi nhận chậm lại* trong khi chi phí vẫn phát sinh ngay: lợi nhuận kế toán và dòng tiền có thể xấu đi vài kỳ trước khi tốt hơn (**đường cong chữ J**, J-curve). Hệ quả kế toán: doanh thu thuê bao ghi nhận theo thời gian cung cấp dịch vụ (xem `4-accounting`), còn tiền thu trước (thuê bao năm) tạo **vốn lưu động âm** có lợi cho tiền mặt nhưng là nghĩa vụ phải hoàn trả nếu ngừng dịch vụ. Cần lập mô hình dòng tiền theo tháng và nhu cầu vốn đỉnh (peak funding need), không chỉ NPV.

### 2.8. Đánh giá và thử nghiệm mô hình mới

#### 2.8.1. Từ ý tưởng đến giả thuyết

Bland & Osterwalder (2019, *Testing Business Ideas*) đề xuất xếp giả thuyết thành ba loại: **mong muốn** (desirability: khách có muốn?), **khả thi** (feasibility: ta làm được?), **khả sinh lời** (viability: kiếm được tiền?). Sau đó **xếp giả thuyết theo hai trục: mức quan trọng (nếu sai thì mô hình sụp?) và mức thiếu bằng chứng**; thử trước giả thuyết quan trọng nhất và ít bằng chứng nhất.

Ví dụ giả thuyết cho gói thuê bao cà phê: *Chúng tôi tin ≥2,6% khách vào trang gói thuê bao sẽ đặt mua* (mong muốn); *Chúng tôi giao đúng hạn ≥95% đơn* (khả thi); *Rời bỏ ≤6%/tháng và biên đóng góp ≥100.000 đồng/thuê bao-tháng* (khả sinh lời).

#### 2.8.2. Thang bằng chứng (từ rẻ đến đắt)

| Cấp | Cách thử | Chi phí | Bằng chứng thu được | Điểm yếu |
|-----|----------|---------|---------------------|----------|
| 1 | Phỏng vấn, khảo sát | Rất thấp | Ý định (nói) | Nói khác làm |
| 2 | Trang đích + quảng cáo (smoke test) | Thấp | Nhấp/đăng ký trước | Không phải trả tiền |
| 3 | **Bán trước/đặt cọc** | Thấp-vừa | **Hành vi trả tiền** | Nhóm khách sớm |
| 4 | "Concierge"/thủ công (làm tay, chưa tự động hóa) | Vừa | Giá trị thực khi dùng | Khó mở rộng |
| 5 | MVP thật + nhóm đối chứng | Vừa-cao | Hiệu ứng nhân quả trên số liệu | Cần cỡ mẫu |

Chi tiết dựng MVP ở file 04; ở đây tập trung đo.

#### 2.8.3. Cỡ mẫu và công suất cho thử nghiệm "có đặt mua không"

Vì sao cần tính? Với nhóm quá nhỏ, ta hoặc không thấy hiệu ứng có thật (**sai lầm loại II**) hoặc thấy "hiệu ứng" do ngẫu nhiên (xem `10-data-analytics.../08-ab-testing.md` mục 2.2 và `06-statistical-analysis.md`). Với tỷ lệ cơ sở 2% và mục tiêu 2,6% (tăng tương đối 30%), cỡ mẫu theo công thức hai tỷ lệ là $n = \dfrac{\left(z_{1-\alpha/2}\sqrt{2\bar p(1-\bar p)} + z_{1-\beta}\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_2-p_1)^2}$.

#### Mã Python đã chạy - khối C: cỡ mẫu, mô phỏng công suất, thanh khoản sàn (seed 303)

```python
# Khoi C: thu nghiem kiem dinh gia thuyet 'goi thue bao' - co mau + mo phong cong suat (seed 303)
import numpy as np
from math import sqrt, ceil
from scipy import stats
p1, p2, alpha, power = 0.020, 0.026, 0.05, 0.80
za, zb = stats.norm.ppf(1 - alpha / 2), stats.norm.ppf(power)
pb = (p1 + p2) / 2
n = ceil(((za * sqrt(2 * pb * (1 - pb)) + zb * sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2) / (p2 - p1) ** 2)
print("co mau moi nhom =", n, "| tong =", 2 * n)
rng = np.random.default_rng(303)
x1 = rng.binomial(n, p1, 10_000); x2 = rng.binomial(n, p2, 10_000)
pp = (x1 + x2) / (2 * n); z = (x2 - x1) / n / np.sqrt(2 * pp * (1 - pp) / n)
print("cong suat mo phong (10.000 lan) =", (z > za).mean())
x2a = rng.binomial(n, p1, 10_000); x1a = rng.binomial(n, p1, 10_000)   # A/A: khong co hieu ung
pa = (x1a + x2a) / (2 * n); za_ = (x2a - x1a) / n / np.sqrt(2 * pa * (1 - pa) / n)
print("duong tinh gia A/A (hai phia) =", (np.abs(za_) > za).mean())
# Neu chi co 1.500 khach/nhom: hieu ung nho nhat phat hien duoc (MDE tuyet doi, xap xi)
m = 1500
mde = (za + zb) * sqrt(2 * 0.02 * 0.98 / m)
print(f"MDE khi n={m}/nhom xap xi {mde:.4f} (tuc {mde/0.02:.0%} tuong doi)")
# Thanh khoan san (liquidity): xac suat nguoi mua tim duoc >=1 nguoi ban phu hop (moi ban phu hop voi xs 5%)
for S in [5, 10, 20, 40, 80]:
    print(f"[Hai phia] {S:>3} nguoi ban -> xs khop {1-(1-0.05)**S:.3f}")
```

Kết quả chạy:

```text
co mau moi nhom = 9798 | tong = 19596
cong suat mo phong (10.000 lan) = 0.8028
duong tinh gia A/A (hai phia) = 0.0479
MDE khi n=1500/nhom xap xi 0.0143 (tuc 72% tuong doi)
[Hai phia]   5 nguoi ban -> xs khop 0.226
[Hai phia]  10 nguoi ban -> xs khop 0.401
[Hai phia]  20 nguoi ban -> xs khop 0.642
[Hai phia]  40 nguoi ban -> xs khop 0.871
[Hai phia]  80 nguoi ban -> xs khop 0.983
```

**Diễn giải**: cần ≈ **9.798 khách mỗi nhóm** (≈19.596 tổng) để thấy khác biệt 2,0% so với 2,6% với công suất 80%; mô phỏng cho công suất 80,3% và tỷ lệ dương tính giả A/A 4,8% (kỳ vọng 5%), nên công thức đúng. Nếu chỉ có 1.500 khách mỗi nhóm thì hiệu ứng nhỏ nhất phát hiện được gần **1,43 điểm phần trăm** (72% tương đối) - quá lớn so với kỳ vọng; khi lưu lượng thấp phải đổi thiết kế (tăng hiệu ứng thử, thử theo thời gian, dùng chỉ số trung gian, hoặc chấp nhận *quyết định theo ngưỡng chi phí* thay vì "ý nghĩa thống kê"). Với SME rất nhỏ, thử nghiệm cấp 3-4 (bán trước, thủ công) thường là thực tế hơn A/B.

#### 2.8.4. Kịch bản và phân tích độ nhạy

Thay vì một con số, hãy lập **ba kịch bản** (bi quan, cơ sở, lạc quan) với các biến quyết định: tỷ lệ chuyển đổi, rời bỏ, CAC, tỷ lệ khách cũ chuyển sang mô hình mới (cannibalization), chi phí giao hàng. Dùng mô phỏng Monte Carlo khi có nhiều biến bất định (xem 3.4). Gắn **ngưỡng dừng** trước khi thử (ví dụ: nếu sau 3 tháng rời bỏ >10% hoặc CAC >300.000 thì dừng).

### 2.9. Đổi mới mô hình so với đổi mới sản phẩm/quy trình

| Tiêu chí | Sản phẩm | Quy trình | Mô hình kinh doanh |
|----------|----------|-----------|--------------------|
| Đối tượng đổi | Tính năng, chất lượng | Cách làm, chi phí | Ai trả, trả gì, ta làm gì |
| Dễ sao chép | Cao | Trung bình | **Thấp** (cần đổi hệ thống) |
| Rủi ro | Trung bình | Thấp | **Cao** (đổi tổ chức, KPI, kênh) |
| Thời gian ra kết quả | Ngắn | Ngắn-trung | Dài (J-curve) |
| Phản ứng của đối thủ | Nhanh | Trung bình | Chậm, nhưng khi họ đổi theo thì bạn khó bảo vệ |
| Ví dụ | Đổi hạt rang | Máy pha tự động | Thuê bao, nhượng quyền |

**Khi nào đổi mô hình có ý nghĩa?** Khi sản phẩm và quy trình đã tối ưu mà tăng trưởng/ biên vẫn chững; khi nhóm khách *chưa được phục vụ* vì cách tính tiền hiện tại (quá đắt, quá nặng); khi đối thủ mới tấn công từ đáy thị trường (**đổi mới phá vỡ**, xem file 10). Hai kiểu thường **đi cùng nhau**: mô hình thuê bao cần sản phẩm đủ tốt để khách ở lại; sản phẩm tốt cần mô hình để thu giữ giá trị (Teece). Liên hệ Blue Ocean (`05-blue-ocean.md`): ERRC chủ yếu đổi *đề xuất giá trị và cơ cấu chi phí*; đổi mô hình rộng hơn vì gồm cả dòng doanh thu, đối tác, tổ chức.

### 2.10. Rào cản triển khai: cannibalization, năng lực và quy trình hiện hữu

| Rào cản | Biểu hiện | Cơ chế | Cách giảm |
|---------|-----------|--------|-----------|
| **Cannibalization** | Khách cũ chuyển sang gói rẻ hơn, doanh thu giảm | Mô hình mới chia nhỏ doanh thu trên mỗi khách | Tính trước (khối D); thiết kế gói để khách chuyển có biên ≥ cũ; thử trên nhóm nhỏ |
| **Lô-gic thống trị** | "Ngành ta không làm thế" | Cách nhìn ăn sâu (Prahalad & Bettis, 1986) | Mời người từ ngành khác; cho đội nhỏ thử |
| **Quy trình & giá trị** (RPV) | KPI và quy trình cũ phạt hành vi mới | Christensen & Overdorf (HBR, 2000): năng lực nằm ở *nguồn lực - quy trình - giá trị* và quy trình/giá trị khó đổi | Tách đơn vị, KPI riêng, ngân sách riêng |
| **Xung đột kênh** | Đại lý, cửa hàng phản đối bán trực tuyến | Mô hình mới lấy khách của đối tác | Chia doanh thu, vai trò rõ |
| **Tài chính (J-curve)** | Lợi nhuận xấu đi trước | Doanh thu ghi nhận dần, chi phí ngay | Lập kế hoạch vốn, trình bày với ngân hàng/nhà đầu tư |
| **Pháp lý & tuân thủ** | Giấy phép, hợp đồng, dữ liệu | Mô hình mới chạm quy định mới | Rà soát sớm (2.12) |
| **Nhận thức của khách** | Khách chưa tin | Thói quen | Dùng thử, bảo đảm hoàn tiền |

**Mô hình tổ chức**: *tích hợp* (đội cũ làm mô hình mới) tận dụng nguồn lực nhưng bị lô-gic cũ lấn át; *tách* (đơn vị riêng, thương hiệu riêng) tự do hơn nhưng tốn nguồn lực và khó chia sẻ năng lực. SME rất nhỏ thường **thử như một "dự án nhỏ" của chính chủ**, sau đó quyết định.

### 2.11. Quy trình đổi mới mô hình 6 bước cho SME

| Bước | Hoạt động | Sản phẩm | Thời gian gợi ý |
|------|-----------|----------|------------------|
| 1 | Mô tả mô hình hiện tại: 4 yếu tố + con số unit economics | Canvas có số | 1 tuần |
| 2 | Chẩn đoán: khách bỏ đi ở đâu? chi phí nào tăng? | Danh sách vấn đề | 1 tuần |
| 3 | Ghép mẫu từ ngành khác (mục 2.4) | 3-5 phương án | 1 tuần |
| 4 | Lập giả thuyết, tính khối A/B/D bằng số giả định | Bảng giả thuyết + ngưỡng | 1 tuần |
| 5 | Thử cấp 3-4 (bán trước/thủ công) trên 20-50 khách | Số liệu thật | 4-8 tuần |
| 6 | Quyết định: mở rộng/chỉnh/dừng | Bản ghi quyết định | 1 buổi họp |

### 2.12. Mô hình ở Việt Nam: bối cảnh, ví dụ và điểm pháp lý

**Số liệu thị trường (đã tra)**: theo báo cáo e-Conomy SEA 2025 của Google, Temasek và Bain & Company (đưa tin bởi VIR/Vietstock, 11/2025), kinh tế số Việt Nam ước đạt khoảng **39 tỷ USD** GMV năm 2025 (so với 34 tỷ USD năm 2024), thương mại điện tử chiếm khoảng hai phần ba và dự báo vượt **25 tỷ USD**. Đây là số *ước tính của báo cáo*, cần đối chiếu báo cáo gốc.

| Lĩnh vực | Mô hình điển hình | Câu hỏi unit economics | Điểm pháp lý/chính sách (cần đối chiếu) |
|----------|-------------------|------------------------|------------------------------------------|
| **Thương mại điện tử** | Sàn trung gian (hoa hồng + quảng cáo + vận chuyển), bán trực tiếp, video commerce | Take rate, trợ giá, CAC người bán | **Luật Thương mại điện tử số 122/2025/QH15**, Quốc hội thông qua 10/12/2025, hiệu lực **1/7/2026** (theo thuvienphapluat/luatvietnam); phân loại trách nhiệm theo nền tảng kinh doanh trực tiếp, nền tảng trung gian, mạng xã hội có TMĐT (nguồn nêu Điều 16-18); người bán trên sàn phải xác thực danh tính; **cần đối chiếu nghị định hướng dẫn** |
| **Giao đồ ăn** | Sàn hai phía: phí quán + phí giao + trợ giá | Hoa hồng so với chi phí tài xế/khuyến mãi; thanh khoản theo khu vực | Quy định thương mại điện tử, lao động tài xế (tư cách lao động/ đối tác), thuế; thị trường tập trung ở vài nền tảng (cần đối chiếu số liệu) |
| **Ví điện tử/thanh toán** | Nền tảng thanh toán + dịch vụ tài chính (hai phía người dùng-đại lý/cửa hàng) | Phí giao dịch, chi phí khuyến mãi, chuyển đổi sang dịch vụ tài chính | **Nghị định 52/2024/NĐ-CP** về thanh toán không dùng tiền mặt (hiệu lực 1/7/2024; thay Nghị định 101/2012 và 80/2016; có thông tin về văn bản sửa đổi/bổ sung năm 2026, cần đối chiếu); giấy phép trung gian thanh toán của NHNN |
| **F&B chuỗi** | Tự vận hành chuỗi; nhượng quyền; bếp trung tâm | Doanh thu/điểm, biên sau phí, vốn/điểm | Nhượng quyền theo Luật Thương mại 2005 + NĐ 35/2006 và sửa đổi (mục 2.5.7); vệ sinh an toàn thực phẩm |
| **Giáo dục trực tuyến** | Khóa lẻ, thuê bao, cohort live, B2B2C | CAC cao, hoàn thành khóa thấp, hoàn tiền | Điều kiện kinh doanh giáo dục/dạy học trực tuyến, quảng cáo cam kết kết quả, dữ liệu học viên (cần đối chiếu) |

**Dữ liệu cá nhân trong mọi mô hình số**: thu thập hành vi để cá nhân hóa, tối ưu CAC hay A/B test đều chạm quy định bảo vệ dữ liệu cá nhân (Luật 91/2025/QH15 và Nghị định 356/2025; xem `9-business-law-and-ethics/07-data-privacy.md`; cần đối chiếu).

**Hỗ trợ khởi nghiệp và thuế**: ưu đãi cho doanh nghiệp nhỏ và vừa/khởi nghiệp sáng tạo (theo Luật Hỗ trợ doanh nghiệp nhỏ và vừa và văn bản liên quan) và nghĩa vụ thuế của người bán qua sàn thay đổi liên tục; xem `9-business-law-and-ethics/06-tax-law.md` và **tra văn bản hiện hành**, không dựa vào ví dụ trong tài liệu này.

---

## III. Case Studies thực tế

> **Quy ước**: số liệu công khai kèm nguồn và mức kiểm chứng; số "giả định minh họa" được tính bằng mã ở mục II (khối B) và mục 3.4 (khối D). Giai thoại chưa kiểm chứng được ghi rõ.

### 3.1. Case study thành công: Xerox 914 và mô hình cho thuê kèm tính tiền theo bản chụp

#### Bối cảnh
Chester Carlson phát minh kỹ thuật chụp sao khô (xerography) năm 1938; công ty Haloid (sau này là Xerox) thương mại hóa nó và giới thiệu máy **Xerox 914** vào khoảng đầu thập niên 1960 (cần đối chiếu năm chính xác). Máy dùng được cho văn phòng bình thường nhưng **giá mua khoảng 29.500 USD** theo các nguồn đã tra - rất cao với một văn phòng thời đó. Vấn đề không phải công nghệ mà là **rào cản chi phí ban đầu**.

#### Dữ liệu công khai (đã tra, các nguồn không hoàn toàn thống nhất)
- Nhiều nguồn mô tả Xerox cho thuê máy **95 USD/tháng, miễn phí 2.000 bản đầu, 4 xu cho mỗi bản tiếp theo**, mỗi máy có bộ đếm để tính cước (nguồn: Strategyzer và các bài tóm tắt thứ cấp). Wikipedia nêu điều khoản khác (25 USD/tháng + 10 xu/bản năm 1965), tức **điều khoản thay đổi theo giai đoạn/hợp đồng**; con số 95 USD/4 xu là phiên bản được dẫn nhiều nhất.
- Một bản kể phổ biến cho rằng mức dùng trung bình thực tế vượt **10.000 bản/tháng**, nhiều hơn xa 2.000 bản miễn phí dự kiến. Đây là số trong tường thuật thứ cấp, **chưa kiểm chứng bằng nguồn gốc**; ở đây dùng như *giả định mô hình hóa*, không như sự thật đã được chứng minh.

#### Phân tích từng bước (giả định minh họa; giá thành và chi phí dịch vụ là **giả định**)
Giả định: giá thành một máy 10.000 USD, chi phí dịch vụ/bảo trì 60 USD/tháng, giá bán 29.500 USD (theo nguồn), thuê 95 USD + 4 xu/bản vượt 2.000 bản.

1. **Mô hình bán**: biên một lần = 29.500 - 10.000 = **19.500 USD/máy**; doanh nghiệp thu ngay, vốn quay nhanh, nhưng thị trường chỉ gồm những khách mua nổi.
2. **Mô hình thuê (khối B)**: ở 10.000 bản/tháng, doanh thu thuê = $95 + 8.000 \times 0{,}04 = 415$ USD/tháng; trừ dịch vụ 60 → dòng tiền **355 USD/tháng**. Hoàn vốn $10.000/355 = 28{,}2$ tháng. NPV trên 60 tháng, lãi 1%/tháng = **5.959 USD/máy**.
3. **So sánh**: NPV thuê (5.959) nhỏ hơn biên bán (19.500). Vậy thuê chỉ hơn bán nếu số máy bán thêm nhờ hạ rào cản ≥ $19.500/5.959 = 3{,}27$ lần. **Đây mới là câu hỏi quyết định**: không phải "thuê rẻ hơn mua cho khách", mà "thuê có mở rộng thị trường gấp 3 lần?".
4. **Độ nhạy theo mức dùng**: ở 2.000 bản/tháng, dòng tiền chỉ 35 USD và hoàn vốn 286 tháng; ở 4.000 là 87 tháng; ở 6.000 là 51 tháng. Mô hình **sống nhờ khách dùng nhiều** vì mỗi bản chụp tăng thêm là biên rất cao so với chi phí cố định đã bỏ ra.
5. **Vốn**: thuê đòi hỏi vốn để sở hữu hàng nghìn máy (vòng quay vốn thấp); nếu không có vốn, tăng trưởng bị chặn dù nhu cầu mạnh.

#### Diễn giải kinh doanh
- **Đổi cách tính tiền đổi cả bài toán của khách**: khách không cần quyết định "có nên bỏ 29.500 USD", chỉ cần quyết định "có đáng 95 USD/tháng và 4 xu/bản". Nỗi lo rủi ro mua máy hỏng được chuyển sang bên cho thuê.
- **Tính tiền theo bản chụp gắn doanh thu với giá trị khách nhận được** (mục 2.1.1: cặp "Đề xuất giá trị ↔ Dòng doanh thu").
- Tên mẫu theo Navigator: *Rent Instead of Buy* + *Pay Per Use*.

#### Bài học và hành động cho SME
1. Hỏi: **rào cản lớn nhất để khách mua là gì: giá ban đầu, rủi ro, hay tần suất dùng?** Nếu là giá ban đầu, thử cho thuê/trả theo lượt.
2. Tính điều kiện "thuê hơn bán": hệ số mở rộng thị trường tối thiểu (ở ví dụ là 3,27 lần).
3. Chuẩn bị **vốn** và kiểm soát mức dùng tối thiểu (hợp đồng tối thiểu hoặc phí cố định) vì doanh thu phụ thuộc mức dùng.
4. **Phản biện**: câu chuyện thành công này được kể lại sau khi biết kết quả; số liệu mức dùng chưa kiểm chứng; cho thuê cũng gặp rào cản pháp lý (độc quyền, kiểm soát) trong lịch sử Xerox - không thể kết luận mô hình thuê là điều kiện *đủ*.

### 3.2. Case study thất bại: Quibi và đề xuất "video ngắn trả phí"

#### Bối cảnh
Quibi (viết tắt "quick bites") là dịch vụ phát video ngắn (tập 10 phút) dành cho điện thoại, do Jeffrey Katzenberg và Meg Whitman sáng lập; ra mắt tháng 4/2020, **ngừng hoạt động sau khoảng 6 tháng** (thông báo ngày 21/10/2020, đóng cửa khoảng tháng 12/2020 theo các báo lớn như PBS, Fortune, Axios). Theo cùng các nguồn, công ty đã **huy động khoảng 1,75 tỷ USD** trước khi ra mắt (nhà đầu tư gồm Disney, NBCUniversal, WarnerMedia, Alibaba...).

#### Dữ liệu công khai (đã tra; mức kiểm chứng ghi kèm)
- Theo The Verge được dẫn lại, chỉ khoảng **8%** người dùng thử miễn phí 90 ngày chuyển sang trả phí (mức kiểm chứng: báo chí, một nguồn).
- Mục tiêu năm đầu theo báo chí là **7,4 triệu thuê bao** nhưng thực tế khoảng **2 triệu** trong năm (báo chí).
- Công ty hoàn lại khoảng 350 triệu USD tiền mặt còn lại cho nhà đầu tư (báo chí).
- Giá thuê bao theo báo chí: 4,99 USD (có quảng cáo) và 7,99 USD (không quảng cáo) - **cần đối chiếu**; khối B dùng 5 và 8 USD làm xấp xỉ.

#### Phân tích từng bước (giả định ở mức doanh thu thuê bao thuần, chưa trừ chi phí nội dung)
1. **Đề xuất giá trị**: xem video chất lượng cao "trong những khoảnh khắc rảnh". Giả thuyết ngầm: khách sẵn sàng **trả tiền hàng tháng** cho thời gian rảnh ngắn. Đối thủ thay thế miễn phí (YouTube, TikTok) đã chiếm đúng khoảnh khắc đó.
2. **Doanh thu tối đa**: $2\text{ triệu} \times 5 \times 12 = 120$ triệu USD/năm; với 8 USD là 192 triệu USD. Đối chiếu với **1,75 tỷ USD** đã huy động: cần **9,1 đến 14,6 năm** doanh thu thuê bao *chỉ để hoàn lại số vốn huy động*, chưa tính chi phí nội dung/nhân sự (khối B). Ngay kịch bản kế hoạch (7,4 triệu thuê bao) cũng mất 2,5-3,9 năm.
3. **Phễu chuyển đổi**: để có 2 triệu người trả tiền với tỷ lệ chuyển đổi 8%, cần **25 triệu người dùng thử** ($2.000.000/0{,}08$). Chi phí marketing để có 25 triệu lượt dùng thử là rất lớn; đây là lý do mô hình khó thành công.
4. **Công thức lợi nhuận**: chi phí nội dung "đầu bảng" cao + doanh thu thuê bao thấp = biên đóng góp âm trên nhóm khách đã có. Mô hình thuê bao hoạt động tốt khi **chi phí nội dung được chia cho cơ sở khách lớn** (Netflix); Quibi chưa có lượng khách đó.
5. **Thời điểm**: ra mắt trong đại dịch COVID-19 làm mất ngữ cảnh "xem khi di chuyển" (nguồn báo chí; đây là *giải thích một phần*, không phải toàn bộ).

#### Diễn giải kinh doanh
- Vấn đề **không phải thiếu tiền**; mà **giả thuyết cốt lõi chưa được kiểm chứng trước khi chi 1,75 tỷ USD** (ai trả tiền, bao nhiêu, thay thế miễn phí thế nào). Thang bằng chứng ở mục 2.8.2: Quibi bỏ qua cấp 3-4 (bán trước/thủ công) và nhảy thẳng vào sản xuất quy mô lớn.
- **Phản biện công bằng**: một số nhà quan sát cho rằng đại dịch là yếu tố chính; nhưng nếu giả thuyết "trả tiền" đúng thì cũng sẽ có tín hiệu sớm trong thử nghiệm nhỏ.

#### Bài học và hành động cho SME
1. **Thử cấp thấp trước**: bán trước, đặt cọc, thủ công, để đo "sẵn lòng trả tiền" thật.
2. Tính **số lượt dùng thử cần có** từ tỷ lệ chuyển đổi (ngược từ mục tiêu thuê bao).
3. Đừng lấy nhiều vốn như một bằng chứng cho mô hình: vốn là *nhiên liệu*, không phải *giả thuyết đã kiểm chứng*.

### 3.3. Case study Việt Nam (công khai): MoMo và mô hình nền tảng thanh toán hai phía

#### Bối cảnh
MoMo (Công ty Cổ phần Dịch vụ Di động Trực tuyến, M_Service) là một trong những ví điện tử lớn nhất Việt Nam. Theo các báo đã tra (CafeF, Đại biểu Nhân dân, dịp kỷ niệm 15 năm hoạt động), MoMo phục vụ **hơn 30 triệu người dùng cá nhân**, kết nối **hơn 500.000 doanh nghiệp và tiểu thương** và **hơn 70 ngân hàng/tổ chức tài chính/bảo hiểm**; một nguồn của VCCI nêu MoMo đã bước sang giai đoạn kinh doanh có lãi (không có con số lợi nhuận cụ thể trong nguồn đã tra, **không dùng**).

#### Phân tích mô hình theo khung JCK (từng bước)
1. **Đề xuất giá trị (CVP)**: người dùng - thanh toán tiện (nạp điện thoại, hóa đơn, chuyển tiền, mua sắm) thay cho tiền mặt; cửa hàng - nhận thanh toán không cần máy POS, tiếp cận khách. Việc cần làm: *"trả/nhận tiền nhanh và tin cậy"*.
2. **Công thức lợi nhuận (giả thuyết, vì chưa có số công khai chính thức)**: doanh thu có thể gồm phí thanh toán từ cửa hàng/đối tác, hoa hồng dịch vụ tài chính (bảo hiểm, tín dụng thông qua đối tác), quảng cáo/khuyến mãi bên thứ ba; chi phí gồm hạ tầng, tuân thủ, khuyến mãi thu hút. *Mô hình dựa vào quy mô* (nhiều giao dịch × biên nhỏ).
3. **Nguồn lực**: cơ sở người dùng, dữ liệu giao dịch, kết nối ngân hàng/đối tác, giấy phép thanh toán, thương hiệu.
4. **Quy trình**: định danh khách hàng (eKYC), chống gian lận, xử lý giao dịch, quản trị đối tác.
5. **Kiểm tra tính hợp lý của dữ liệu thứ cấp**: một số báo quốc tế nêu khoảng 5,5 tỷ giao dịch trong quý I/2025. Chia cho 30 triệu người dùng được 183 giao dịch/người/quý, tức hơn 60 giao dịch/người/tháng: **nhiều bất thường** so với thói quen dùng thông thường, có thể phản ánh cách đếm khác (giao dịch giữa các hệ thống, nhiều người dùng không hoạt động) hoặc số sai. Kết luận: **không sử dụng con số này** khi chưa kiểm chứng; đây là ví dụ về việc luôn kiểm tra tính hợp lý trước khi dùng.
6. **Mật độ hai phía**: 30 triệu người dùng / 500.000 cửa hàng ≈ **60 người dùng cho mỗi cửa hàng** - chỉ là chỉ số thô (không phải mức hoạt động thật) để thấy nền tảng phụ thuộc cả hai phía.

#### Diễn giải kinh doanh
- Mô hình là **hai phía (hoặc nhiều phía)**: càng nhiều cửa hàng chấp nhận càng có lý do tải ví; càng nhiều người dùng thì cửa hàng càng muốn nhận. Quy mô tạo rào cản với đối thủ mới nhưng **đa nền tảng** (cửa hàng treo nhiều mã QR) vẫn xảy ra.
- **Lệ thuộc pháp lý**: Nghị định 52/2024/NĐ-CP về thanh toán không dùng tiền mặt và giấy phép của Ngân hàng Nhà nước định hình điều kiện hoạt động; thay đổi quy định có thể thay đổi công thức lợi nhuận.
- **Giới hạn của phân tích này**: thiếu số liệu doanh thu/lợi nhuận chính thức nên không thể tính unit economics thật; do đó ta chỉ **mô tả cấu trúc và nêu giả thuyết cần kiểm chứng**.

#### Bài học và hành động cho SME
1. Với sàn/nền tảng nhỏ: tập trung một ngách để đạt thanh khoản (khối C).
2. Thanh toán và dữ liệu là tài sản chiến lược nhưng đi kèm trách nhiệm pháp lý (dữ liệu cá nhân, chống rửa tiền).
3. Khi dùng số liệu thứ cấp, **kiểm tra chéo** (như phép chia ở bước 5).

### 3.4. Case study SME Việt Nam (giả định minh họa): "Rang Xay Sài Gòn" thêm gói thuê bao cà phê hạt

> **Toàn bộ số liệu dưới đây là giả định minh họa**, tính bằng mã (khối D, seed 2026). Tên doanh nghiệp là hư cấu.

#### Bối cảnh
"Rang Xay Sài Gòn" là cửa hàng rang xay nhỏ tại TP.HCM. Hiện bán cà phê hạt **gói 250 g giá 135.000 đồng, giá vốn 62.000 đồng** (biên mỗi gói 73.000 đồng). Có khoảng **900 khách mua lẻ trung thành**, mỗi người mua bình quân **1,4 gói/tháng**; khoảng **10% khách lẻ rời bỏ mỗi tháng**. Chủ cửa hàng muốn thử **gói thuê bao "Rang Tươi"**: **259.000 đồng/tháng cho 2 gói 250 g, giao tận nơi miễn phí** (giá lẻ tương đương 270.000 đồng nên giảm khoảng 4%); chi phí giao 22.000 đồng/tháng, phí thanh toán 2,5%. Chi phí khởi tạo (đóng gói, trang đăng ký, quy trình giao) **40 triệu**; vận hành thêm **6 triệu/tháng**; CAC kênh quảng cáo mạng xã hội **180.000 đồng/thuê bao mới**. Giả định thuê bao rời bỏ **6%/tháng**.

Câu hỏi: **mô hình thuê bao có đáng làm trong 12 tháng không, và rủi ro cannibalization (khách lẻ chuyển sang) lớn đến đâu?**

#### Bước 1: Unit economics từng bên
- Biên mỗi gói lẻ: $135.000 - 62.000 = 73.000$. Khách lẻ mua 1,4 gói: $1{,}4 \times 73.000 = 102.200$ đồng/tháng.
- Thuê bao: $259.000 - 2 \times 62.000 - 22.000 - 0{,}025 \times 259.000 = 106.525$ đồng/tháng.
- **Chênh lệch khi một khách lẻ chuyển sang thuê bao: +4.325 đồng/tháng.** Biên thuê bao chỉ cao hơn chút vì khách buộc mua 2 gói (nhiều hơn 1,4) bù cho giảm giá và chi phí giao.

#### Bước 2: LTV so sánh
- LTV khách lẻ: $102.200/0{,}10 = 1.022.000$ đồng.
- LTV thuê bao: $106.525/0{,}06 = 1.775.417$ đồng (+74%), chủ yếu do **rời bỏ thấp hơn**, không phải biên cao hơn.
- **Cảnh báo chọn lọc (selection bias)**: người *tự chọn* thuê bao có thể vốn đã trung thành hơn; nên "rời bỏ 6%" có thể không chuyển được sang khách khác. Cần thử bằng nhóm đối chứng hoặc bán trước theo ngẫu nhiên (mục 2.8) trước khi tin LTV này.

#### Bước 3: Chênh lệch 12 tháng theo tỷ lệ chuyển đổi và số thuê bao mới

```python
# Khoi D: Case SME 'Rang Xay Sai Gon' (GIA DINH MINH HOA) - goi thue bao ca phe hat; seed 2026
import numpy as np
base, q = 900, 1.4                       # khach le trung thanh; goi/thang
retail_price, pack_cogs = 135_000, 62_000
m_pack = retail_price - pack_cogs
retail_cm = q * m_pack
sub_price, ship = 259_000, 22_000
sub_cm = sub_price - 2 * pack_cogs - ship - 0.025 * sub_price
print(f"CM/goi le={m_pack:,} | CM khach le/thang={retail_cm:,.0f} | CM thue bao/thang={sub_cm:,.0f} | chenh moi nguoi chuyen doi={sub_cm-retail_cm:,.0f}")
print(f"LTV le (roi 10%/thang)={retail_cm/0.10:,.0f} | LTV thue bao (roi 6%/thang)={sub_cm/0.06:,.0f}")
setup, opex, H = 40e6, 6e6, 12

def run(s, n_new, churn_r=0.10, churn_s=0.06, cac=180_000):
    """Chenh lech loi nhuan dong gop 12 thang giua co chuong trinh va khong co."""
    r0 = base; cm0 = 0.0
    r1, s1, cm1 = base * (1 - s), base * s, -setup
    for _ in range(H):
        cm0 += r0 * retail_cm; r0 *= 1 - churn_r
        cm1 += r1 * retail_cm + s1 * sub_cm - opex - n_new * cac
        r1 *= 1 - churn_r; s1 = s1 * (1 - churn_s) + n_new
    return cm1 - cm0, cm0

print("Chenh lech 12 thang (trieu dong) theo ti le chuyen doi s va so thue bao moi/thang:")
for s in [0.1, 0.3, 0.5]:
    row = [run(s, n)[0] / 1e6 for n in [0, 20, 40, 80]]
    n_be = next(n for n in range(200) if run(s, n)[0] >= 0)
    print(f"  s={s:.0%}: " + "  ".join(f"{v:7.1f}" for v in row) + f"   | thue bao moi toi thieu/thang de hoa von = {n_be}")
print("Baseline (khong chuong trinh) =", f"{run(0.3, 0)[1]/1e6:.1f} trieu")

rng = np.random.default_rng(2026)
N = 20_000
S = rng.beta(3, 7, N)                          # trung binh 30%
NN = rng.poisson(rng.gamma(4, 10, N))          # trung binh 40/thang
CS = np.clip(rng.normal(0.06, 0.015, N), 0.02, 0.2)
CA = rng.lognormal(np.log(180_000), 0.25, N)
res = np.array([run(S[i], NN[i], 0.10, CS[i], CA[i])[0] for i in range(N)]) / 1e6
print(f"Monte Carlo ({N:,} lan): TB={res.mean():.1f} | P5={np.percentile(res,5):.1f} | P50={np.percentile(res,50):.1f} | P95={np.percentile(res,95):.1f} | P(<0)={(res<0).mean():.1%} (trieu dong)")
```

Kết quả chạy:

```text
CM/goi le=73,000 | CM khach le/thang=102,200 | CM thue bao/thang=106,525 | chenh moi nguoi chuyen doi=4,325
LTV le (roi 10%/thang)=1,022,000 | LTV thue bao (roi 6%/thang)=1,775,417
Chenh lech 12 thang (trieu dong) theo ti le chuyen doi s va so thue bao moi/thang:
  s=10%:   -94.3    -21.5     51.2    196.7   | thue bao moi toi thieu/thang de hoa von = 26
  s=30%:   -58.8     14.0     86.7    232.2   | thue bao moi toi thieu/thang de hoa von = 17
  s=50%:   -23.3     49.4    122.2    267.7   | thue bao moi toi thieu/thang de hoa von = 7
Baseline (khong chuong trinh) = 660.0 trieu
Monte Carlo (20,000 lan): TB=84.3 | P5=-32.1 | P50=70.0 | P95=249.2 | P(<0)=15.8% (trieu dong)
```

Nhóm đối chứng (không làm chương trình) cho biên đóng góp khách lẻ 12 tháng là **660,0 triệu** đồng (khách lẻ vẫn rời bỏ 10%/tháng, không có khách mới thay thế - giả định đơn giản).

#### Bước 4: Diễn giải
1. **Không có thuê bao mới thì lỗ**: nếu chỉ khách cũ chuyển sang (n=0), chênh lệch là âm ở mọi tỷ lệ chuyển đổi (-94,3 / -58,8 / -23,3 triệu) vì chi phí khởi tạo 40 triệu + vận hành 72 triệu/12 tháng lớn hơn phần lợi nhỏ 4.325 đồng/khách chuyển sang. **Cannibalization không tự trả được chi phí**; lợi ích thật đến từ *khách mới* và *giảm rời bỏ*.
2. **Ngưỡng hòa vốn**: cần khoảng **26 thuê bao mới/tháng** nếu chỉ 10% khách lẻ chuyển, **17** nếu 30%, **7** nếu 50%. Chuyển đổi càng cao thì ngưỡng khách mới càng thấp vì khách chuyển có biên nhỉnh hơn và giữ chân tốt hơn.
3. **Ở kịch bản cơ sở (30% chuyển, 40 thuê bao mới/tháng)**: lợi **+86,7 triệu** sau 12 tháng, nhưng **dòng tiền âm đến tháng 8** (J-curve: tháng 2-3 âm sâu nhất khoảng -60 triệu, hòa vốn lũy kế vào tháng 9). Nhu cầu vốn đỉnh khoảng 60 triệu cần dự phòng.
4. **Monte Carlo (20.000 lần)**: chênh lệch trung bình **+84,3 triệu**, trung vị 70,0, khoảng 90% từ **-32,1 đến +249,2 triệu**; xác suất lỗ **15,8%**. Rủi ro đáng kể nhưng có thể chấp nhận nếu thử theo giai đoạn.
5. **Biến quyết định nhất**: số thuê bao mới/tháng và rời bỏ thuê bao; do đó cần **đo hai biến này trước** bằng thử nghiệm nhỏ.

#### Bước 5: Kế hoạch thử (theo thang bằng chứng)
| Giai đoạn | Việc | Ngưỡng tiếp tục |
|-----------|------|-----------------|
| Tuần 1-2 | Bán trước 30 gói thuê bao cho khách lẻ (tin nhắn Zalo cá nhân) | ≥ 20% khách được mời đồng ý |
| Tuần 3-8 | Giao thủ công bằng nhân viên, đo giao đúng hạn và rời bỏ tháng đầu | Rời bỏ ≤ 10%, giao đúng ≥ 95% |
| Tháng 3-4 | Quảng cáo nhỏ, 20-40 thuê bao mới/tháng | CAC ≤ 250.000; ≥ 17 thuê bao mới/tháng |
| Quyết định | Đầu tư tự động hóa hoặc dừng | Biên thuê bao ≥ 100.000 đồng/tháng |

Lưu ý: ngưỡng ≥ 17 thuê bao mới/tháng chỉ đúng với rời bỏ 6% và CAC 180.000 đồng. Nếu rời bỏ hoặc CAC chạm mức trần trong bảng (10%, 250.000 đồng) thì cần nhiều hơn, phải tính lại trước khi quyết định.

#### Bài học và hành động
1. Tính cannibalization *trước*; **đừng kỳ vọng khách cũ chuyển** là lợi nhuận.
2. Theo dõi **ba chỉ số**: thuê bao mới/tháng, rời bỏ thuê bao, biên mỗi thuê bao-tháng.
3. Đặt **ngưỡng dừng** trước khi thử và ghi lại quyết định.
4. Hạn chế của mô hình: không có hiệu ứng mùa vụ, không có sự tăng trưởng nền tự nhiên của khách lẻ, rời bỏ thuê bao giả định không đổi theo tháng - dùng như công cụ ra quyết định thô, không phải dự báo chính xác.

---

## IV. Ứng dụng cho SME

### 4.1. Chọn mẫu mô hình theo loại hình SME

| Loại hình | Mẫu nên cân nhắc | Vì sao | Chỉ số theo dõi | Lưu ý |
|-----------|------------------|--------|------------------|-------|
| Quán cà phê/trà | Thuê bao ly/ngày, gói hạt rang, nhượng quyền (khi đã chuẩn hóa) | Nhu cầu lặp lại, dễ đo | Rời bỏ, biên/thuê bao, doanh thu/điểm | Cannibalization khách lẻ (3.4) |
| Nhà hàng | Bếp trung tâm bán qua app, combo/thuê bao bữa trưa | Giảm giờ thấp điểm | Doanh thu giờ thấp điểm, biên sau chiết khấu | Phí sàn giao đồ ăn |
| Shop online | Bán qua sàn + kênh riêng, thuê bao sản phẩm tiêu hao | Giảm phụ thuộc sàn, tăng LTV | CAC theo kênh, tỷ lệ mua lại | Luật TMĐT mới (2.12) |
| Dịch vụ/đào tạo | Gói theo kết quả, thuê bao nội dung, cohort | Giá trị gắn với kết quả | Hoàn thành khóa, hoàn tiền, NPS | Cam kết kết quả cần thận trọng pháp lý |
| Sản xuất nhỏ | Cho thuê thiết bị/trả theo lượt, vật tư lặp lại | Hạ rào cản mua | Mức dùng/máy, vòng quay vốn | Cần vốn tài sản (3.1) |
| Thương hiệu đã chuẩn hóa | Nhượng quyền | Vốn nhẹ cho bên nhượng | Biên sau phí của bên nhận | Đăng ký, hợp đồng (2.5.7) |

### 4.2. Khi nào *không* nên đổi mô hình

- Mô hình hiện tại còn tăng trưởng và có lời tốt, và vấn đề thật là **vận hành** (kiểm soát chi phí, chất lượng).
- Chưa có **bằng chứng nhu cầu** cho nhóm khách mới; chỉ "thấy xu hướng".
- Không đủ **dòng tiền chịu J-curve** (mục 2.7).
- Chưa đo được unit economics hiện tại (không biết mình đang lời ở đâu).

### 4.3. Quy trình áp dụng nhanh (2 tuần đầu)

1. Điền **bảng 4 yếu tố** (2.2) cho mô hình hiện tại và điền số vào từng yếu tố.
2. Tính **biên đóng góp mỗi đơn vị** và **LTV/CAC** hiện tại.
3. Chọn **một** mẫu từ ngành khác, ước lượng bằng khối A/B/D (thay giả định bằng số của bạn).
4. Lập **3 giả thuyết** quan trọng nhất kèm ngưỡng dừng.
5. Chọn thử nghiệm cấp 3 (bán trước) trên 20-50 khách.

### 4.4. Những sai lầm phổ biến

| Sai lầm | Hậu quả | Cách tránh |
|---------|---------|------------|
| Vẽ canvas đẹp nhưng không có số | Quyết định theo cảm tính | Gắn số cho từng khối (2.1.2) |
| Chỉ tính LTV, bỏ payback và vốn | Cháy tiền dù LTV/CAC "tốt" | Tính cả payback và nhu cầu vốn đỉnh |
| Bỏ qua cannibalization | Doanh thu cũ giảm nhanh hơn doanh thu mới | Tính chênh lệch với nhóm đối chứng (3.4) |
| Sao chép mẫu mà không kiểm tra điều kiện | Razor-blade khi vật tư bị thay thế | Kiểm tra điều kiện khóa (2.5.4) |
| Trợ giá để tăng trưởng, không có đường quay về lợi nhuận | Đốt tiền | Xác định ngày/mức mà trợ giá ngừng và biên đóng góp dương |
| Bỏ qua pháp lý | Bị phạt, phải dừng | Rà soát sớm (2.12) |
| Tin số liệu "huyền thoại" (Gillette, 90% thất bại) | Lập kế hoạch dựa trên giả tưởng | Tra nguồn gốc, ghi mức kiểm chứng |

### 4.5. Ngân sách thử nghiệm gợi ý (giả định)

Mục tiêu: chi tối đa **dưới 5% vốn lưu động** để thử một mô hình trong 8 tuần; kế hoạch cụ thể phụ thuộc quy mô. Thử cấp 3-4 gần như chỉ tốn công và vài triệu đồng quảng cáo.

---

## V. Tools & Templates

> Giá công cụ **tham khảo, có thể thay đổi**; kiểm tra trang giá chính thức trước khi mua. Mã SQL/Excel/Notion dưới đây **chưa chạy thử** (nhãn rõ ràng).

### 5.1. Công cụ

| Mục đích | Công cụ | Ghi chú |
|----------|---------|---------|
| Vẽ BMC/VPC | Strategyzer, Miro, Google Slides/Sheets, giấy A3 | Đủ dùng bản miễn phí hoặc giấy |
| Mô hình tài chính | Google Sheets / Excel | Xem `templates/financial-model-excel-guide.md` |
| Landing page + thu email | Công cụ tạo web có sẵn | Cho smoke test (2.8.2) |
| Đo thuê bao/rời bỏ | Bảng tính + CRM (xem `cong-cu-quan-tri-doanh-nghiep-sme.md`) | Chuyển sang công cụ chuyên khi >200 thuê bao |
| A/B và thống kê | Python (scipy), công cụ A/B | Xem `10-data-analytics.../08-ab-testing.md` |
| Thanh toán định kỳ | Cổng thanh toán và ví điện tử có hỗ trợ định kỳ | Kiểm tra điều kiện doanh nghiệp, phí, quy định |

### 5.2. Template Google Sheets: unit economics thuê bao (cột)

| Ô | Nhãn | Công thức (chưa chạy thử) |
|---|------|---------------------------|
| B2 | Giá thuê bao/tháng | nhập |
| B3 | Giá vốn/tháng | nhập |
| B4 | Chi phí giao + thanh toán | nhập |
| B5 | Biên đóng góp/tháng | `=B2-B3-B4` |
| B6 | Tỷ lệ rời bỏ/tháng | nhập |
| B7 | LTV | `=B5/B6` |
| B8 | CAC | nhập |
| B9 | LTV/CAC | `=B7/B8` |
| B10 | Payback (tháng) | `=B8/B5` |
| B11 | Hòa vốn số thuê bao | `=chi_phí_cố_định/B5` |

### 5.3. Template giả thuyết (Hypothesis log)

| # | Giả thuyết | Loại (D/F/V) | Quan trọng (1-5) | Bằng chứng hiện có (1-5) | Cách thử | Ngưỡng đạt | Ngưỡng dừng | Kết quả |
|---|-----------|--------------|------------------|--------------------------|----------|------------|-------------|---------|

### 5.4. Template bảng đánh giá mô hình mới

| Tiêu chí | Điểm (1-5) | Căn cứ |
|----------|------------|--------|
| Khách chưa được phục vụ rõ ràng | | |
| Biên đóng góp/đơn vị dương | | |
| Payback ≤ 12 tháng | | |
| Có lợi thế khó sao chép | | |
| Chịu được J-curve về vốn | | |
| Đáp ứng pháp lý | | |
| Cannibalization chấp nhận được | | |

### 5.5. SQL mẫu (chưa chạy thử): tính rời bỏ theo tháng

```sql
-- Bảng subscriptions(customer_id, start_date, end_date NULL nếu còn hoạt động)
SELECT
  DATE_TRUNC('month', end_date) AS month,
  COUNT(*) AS churned
FROM subscriptions
WHERE end_date IS NOT NULL
GROUP BY 1
ORDER BY 1;
```

---

## VI. Bài tập thực hành

> Đáp án số được tính bằng mã (khối E bên dưới).

**Bài 1 (Freemium).** 50.000 người dùng, chuyển đổi 2,5%, ARPPU 120.000, chi phí phục vụ miễn phí 3.000, trả phí 20.000 mỗi tháng. (a) Tính biên đóng góp hàng tháng. (b) Tỷ lệ chuyển đổi hòa vốn?

**Bài 2 (Thuê bao).** ARPU 150.000, GM 60%, rời bỏ 5%/tháng, CAC 270.000. Tính LTV, LTV/CAC, payback. Nếu rời bỏ tăng lên 10%, kết luận có đổi không?

**Bài 3 (Sàn).** Đơn trung bình 250.000, phí thanh toán 1,5%, trợ giá 8.000, vận hành 5.000. Cần hoa hồng bao nhiêu để mỗi đơn có biên đóng góp 15.000?

**Bài 4 (Thuê so với bán).** Giá thành 8 triệu, giá bán 15 triệu; cho thuê 400.000/tháng, chi phí dịch vụ 50.000/tháng, 36 tháng, chiết khấu 1%/tháng. Tính NPV thuê và hệ số mở rộng thị trường tối thiểu.

**Bài 5 (Cannibalization).** 200 khách lẻ, biên 100.000/tháng/khách. Gói thuê bao biên 90.000/tháng. 40% khách chuyển. Cần bao nhiêu thuê bao mới mỗi tháng để bù thiệt hại (bỏ qua CAC)?

**Bài 6 (Thiết kế thử).** Tỷ lệ cơ sở 3%, muốn phát hiện 4% với α = 5% hai phía, công suất 80%. Cỡ mẫu mỗi nhóm?

**Bài 7 (Lý luận).** Một sàn gia sư trực tuyến muốn chuyển từ hoa hồng 20% sang thuê bao 200.000 đồng/tháng cho gia sư. Liệt kê 3 giả thuyết quan trọng nhất và cách thử trong 4 tuần.

**Bài 8 (Phản biện).** "Gillette tặng dao cạo để bán lưỡi" - vì sao không nên dùng như bằng chứng? Cần điều kiện nào để mẫu razor-blade thành công?

#### Đáp án (số tính bằng mã)

```python
# Khoi E: dap an bai tap (don vi: dong tru khi ghi khac)
from math import sqrt, ceil
from scipy import stats
# BT1 Freemium
u, conv, arppu, cf, cp = 50_000, 0.025, 120_000, 3_000, 20_000
paid = u * conv
cm = paid * arppu - (u - paid) * cf - paid * cp
print(f"BT1 CM={cm/1e6:.2f} trieu; conv hoa von={cf/(arppu-cp+cf):.4%}")
# BT2 Thue bao
arpu, gm, churn, cac = 150_000, 0.6, 0.05, 270_000
print(f"BT2 LTV={arpu*gm/churn:,.0f}; LTV/CAC={arpu*gm/churn/cac:.2f}; payback={cac/(arpu*gm):.1f} thang")
# BT3 Take rate muc tieu
aov, pay, sub, ops, target = 250_000, 0.015, 8_000, 5_000, 15_000
print(f"BT3 take rate can = {(target+aov*pay+sub+ops)/aov:.2%}")
# BT4 Thue vs ban
cost, price, rent, svc, n, r = 8_000_000, 15_000_000, 400_000, 50_000, 36, 0.01
ann = (1 - (1 + r) ** -n) / r
npv = -cost + (rent - svc) * ann
print(f"BT4 he so annuity={ann:.4f}; NPV thue={npv:,.0f}; bien loi ban={price-cost:,}; can mo rong={ (price-cost)/npv:.2f} lan")
# BT5 Cannibalization
cust, cm_retail, cm_sub, s = 200, 100_000, 90_000, 0.4
loss = cust * s * (cm_retail - cm_sub)
print(f"BT5 thiet hai/thang={loss:,.0f}; can thue bao moi (bo qua CAC)={loss/cm_sub:.2f}")
# BT6 Co mau
p1, p2 = 0.03, 0.04
za, zb = stats.norm.ppf(0.975), stats.norm.ppf(0.8)
pb = (p1 + p2) / 2
n = ((za * sqrt(2 * pb * (1 - pb)) + zb * sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2) / (p2 - p1) ** 2
print(f"BT6 co mau/nhom={ceil(n)}")
```

Kết quả chạy:

```text
BT1 CM=-21.25 trieu; conv hoa von=2.9126%
BT2 LTV=1,800,000; LTV/CAC=6.67; payback=3.0 thang
BT3 take rate can = 12.70%
BT4 he so annuity=30.1075; NPV thue=2,537,627; bien loi ban=7,000,000; can mo rong=2.76 lan
BT5 thiet hai/thang=800,000; can thue bao moi (bo qua CAC)=8.89
BT6 co mau/nhom=5301
```

1. **Bài 1**: (a) paid = 1.250; doanh thu 150 triệu; chi phí 146,25 + 25 = 171,25 triệu; biên đóng góp **-21,25 triệu**. (b) hòa vốn $3.000/(120.000-20.000+3.000)=2{,}91\%$. Bạn cần tăng chuyển đổi hoặc giảm chi phí miễn phí.
2. **Bài 2**: LTV = 1,8 triệu, LTV/CAC = **6,67**, payback **3 tháng**. Nếu rời bỏ 10%: LTV = 900.000, LTV/CAC = 3,33 (vẫn trên 3 nhưng sát ngưỡng): kết luận chuyển từ "rất tốt" sang "chấp nhận được" - quan sát rời bỏ chặt hơn.
3. **Bài 3**: hoa hồng cần ≈ **12,7%** (= (15.000 + 3.750 + 8.000 + 5.000)/250.000).
4. **Bài 4**: hệ số annuity 30,1075; NPV thuê ≈ **2,54 triệu**; biên bán 7 triệu; cần mở rộng thị trường ≥ **2,76 lần**.
5. **Bài 5**: thiệt hại = $200 \times 0{,}4 \times 10.000 = 800.000$/tháng; thuê bao mới cần ≈ **8,89, tức cần khoảng 9 thuê bao mới đang hoạt động** (số tích lũy để bù thiệt hại hàng tháng, không phải tuyển thêm 9 người mỗi tháng) (chưa tính CAC; tính CAC thì cần nhiều hơn).
6. **Bài 6**: ≈ **5.301** khách mỗi nhóm.
7. **Bài 7 (gợi ý)**: (i) gia sư *thích* thuê bao cố định hơn hoa hồng (mong muốn) - thử bằng bán trước cho 20 gia sư; (ii) doanh thu nền tảng không giảm (khả sinh lời) - tính doanh thu thuê bao vs hoa hồng theo phân bố doanh thu gia sư (gia sư doanh thu thấp có thể rời, gia sư doanh thu cao sẽ chuyển - nền tảng mất phần lớn hoa hồng của họ); (iii) tỷ lệ **giao dịch ngoài sàn** tăng khi không còn hoa hồng theo giao dịch (rò rỉ). Thử bằng nhóm nhỏ 30 gia sư với hai kế hoạch giá ngẫu nhiên trong 4 tuần.
8. **Bài 8 (gợi ý)**: huyền thoại chưa kiểm chứng về nguồn gốc; mẫu chỉ hiệu quả khi vật tư được bảo vệ khỏi thay thế (bằng sáng chế, chip, định dạng) và khách bị khóa; giữ chân quyết định giá trị (khối A: 324.189 → 765.322 đồng).

---

## PHỤ LỤC: CHECKLIST ĐỔI MỚI MÔ HÌNH KINH DOANH TỔNG HỢP

### A. Trước khi bắt đầu
- □ Đã viết mô hình hiện tại bằng 4 yếu tố (CVP, công thức lợi nhuận, nguồn lực, quy trình) có số liệu.
- □ Đã tính biên đóng góp mỗi đơn vị, LTV/CAC, payback hiện tại.
- □ Đã xác định khách *chưa được phục vụ* hoặc vấn đề thật (không chỉ "muốn khác").
- □ Đã đọc các liên kết chéo liên quan (Blue Ocean, định giá, CLV).

### B. Thiết kế mô hình mới
- □ Chọn mẫu từ ngành khác và kiểm tra **điều kiện thành công** của mẫu.
- □ Tính unit economics của mô hình mới bằng giả định tường minh.
- □ Tính **cannibalization** (nhóm khách cũ chuyển sang).
- □ Tính nhu cầu vốn đỉnh (J-curve) và payback.
- □ Rà soát pháp lý (thương mại điện tử, thanh toán, nhượng quyền, dữ liệu cá nhân, người tiêu dùng) - **đối chiếu văn bản hiện hành**.

### C. Thử nghiệm
- □ Liệt kê giả thuyết (mong muốn/khả thi/sinh lời) và xếp thứ tự.
- □ Chọn cấp thử nghiệm rẻ nhất cho giả thuyết rủi ro nhất.
- □ Tính cỡ mẫu hoặc chấp nhận thiết kế thủ công khi lưu lượng thấp.
- □ Đặt **ngưỡng đạt** và **ngưỡng dừng** trước khi thử.
- □ Ghi quyết định và bài học.

### D. Triển khai
- □ Tách hay tích hợp vào tổ chức cũ, có KPI riêng.
- □ Cập nhật KPI, quy trình, đào tạo.
- □ Quản lý xung đột kênh và đối tác.
- □ Theo dõi: churn, CAC, CM/đơn vị, LTV/CAC, payback.

### E. Bảng công thức/chỉ số tổng hợp

| Chỉ số | Công thức | Ghi chú |
|--------|-----------|---------|
| Biên đóng góp | $CM = P - V$ | Trước chi phí cố định |
| Hòa vốn | $Q^* = F/CM$ | $F$: chi phí cố định |
| LTV (churn ổn định) | $LTV = \dfrac{ARPU \times GM}{c}$ | $c$: rời bỏ/tháng |
| Payback | $\dfrac{CAC}{ARPU \times GM}$ | Tháng |
| Chuyển đổi hòa vốn freemium | $c^*=\dfrac{c_{free}}{ARPPU-c_{paid}+c_{free}}$ | Từ cân bằng chi phí |
| Hoa hồng hòa vốn sàn | $\dfrac{V_{pay}+V_{trợ giá}+V_{ops}}{AOV}$ | CM/đơn = 0 |
| Thanh khoản | $1-(1-p)^S$ | $p$: xác suất một người bán phù hợp |
| Hệ số mở rộng thuê vs bán | $\dfrac{\text{Biên bán}}{NPV_{thuê}}$ | ≥ hệ số này thì thuê hơn |
| Cỡ mẫu (hai tỷ lệ) | $n=\dfrac{(z_{1-\alpha/2}\sqrt{2\bar p(1-\bar p)}+z_{1-\beta}\sqrt{p_1(1-p_1)+p_2(1-p_2)})^2}{(p_2-p_1)^2}$ | Mỗi nhóm |

---

*Tài liệu tham khảo: Osterwalder, Pigneur (2010), Business Model Generation, John Wiley & Sons; Osterwalder, Pigneur, Bernarda, Smith (2014), Value Proposition Design; Johnson, Christensen, Kagermann (2008), "Reinventing Your Business Model", Harvard Business Review, 12/2008; Magretta (2002), "Why Business Models Matter", HBR; Teece (2010), "Business Models, Business Strategy and Innovation", Long Range Planning 43; Chesbrough (2006), Open Business Models: How to Thrive in the New Innovation Landscape; Chesbrough (2010), "Business Model Innovation: Opportunities and Barriers", Long Range Planning 43; Gassmann, Frankenberger, Csik (2014), The Business Model Navigator (Pearson; bản tiếng Đức 2013, Geschäftsmodelle entwickeln); Rochet, Tirole (2003), "Platform Competition in Two-Sided Markets", JEEA; Eisenmann, Parker, Van Alstyne (2006), "Strategies for Two-Sided Markets", HBR; Briscoe, Odlyzko, Tilly (2006), "Metcalfe's Law is Wrong", IEEE Spectrum; Anderson (2006), The Long Tail; Elberse (2008), "Should You Invest in the Long Tail?", HBR; Prahalad, Bettis (1986), "The Dominant Logic", Strategic Management Journal; Christensen, Overdorf (2000), "Meeting the Challenge of Disruptive Change", HBR; Zott, Amit (2007), Organization Science; Bland, Osterwalder (2019), Testing Business Ideas; Picker (nghiên cứu về "razors-and-blades myth(s)", cần đối chiếu nguồn); Strategyzer, "Xerox business model" và tường thuật thứ cấp về Xerox 914 (đã tra 22/12/2026; điều khoản thay đổi giữa nguồn); PBS NewsHour, Fortune, Axios (21-22/10/2020) về Quibi; CafeF, Đại biểu Nhân dân (MoMo 15 năm); VIR, Vietstock (11/2025) về e-Conomy SEA 2025 Việt Nam; thuvienphapluat.vn, luatvietnam.vn về Luật Thương mại điện tử số 122/2025/QH15; thuvienphapluat.vn, Deloitte Việt Nam về Nghị định 52/2024/NĐ-CP; Nghị định 35/2006/NĐ-CP và Thông tư 09/2006/TT-BTM cùng các văn bản sửa đổi (đã tra 22/12/2026, cần đối chiếu văn bản hợp nhất); `quan-tri-doanh-nghiep-vua-va-nho.md`; `1-strategic-management/05-blue-ocean.md`; `2-marketing-management/10-pricing-strategies.md`; `2-marketing-management/03-customer-life-time-value.md`; `9-business-law-and-ethics/02-corporate-law.md`, `03-intellectual-property.md`, `07-data-privacy.md`; `10-data-analytics-and-business-intelligence/08-ab-testing.md`. Số liệu định lượng trong các khối A-E là giả định minh họa tính bằng numpy/scipy (seed 303 và 2026), không phải số liệu thật của doanh nghiệp.*
