# 04. Thương mại điện tử và Kinh doanh nền tảng (E-commerce & Platform Business) - Lãi từng đơn, hiểu sức mạnh của sàn, và không đặt cả cửa hàng lên một chân

> **Mục tiêu**: Hiểu các **mô hình thương mại điện tử** (B2C, B2B, C2C, D2C, social/livestream commerce) và **kinh doanh nền tảng** (platform: hiệu ứng mạng, định giá hai phía, take rate, bài toán con gà - quả trứng); tính được **unit economics của một đơn hàng** (phí sàn, thuế khấu trừ, quảng cáo, hoàn/giao thất bại) và **ROAS hòa vốn**; quyết định **sàn vs website riêng** bằng điểm hòa vốn thay vì cảm tính; quản trị **rủi ro phụ thuộc nền tảng** và nắm các điểm pháp lý Việt Nam cần đối chiếu. Dành cho chủ SME, shop online, founder; **không phải tư vấn pháp lý, thuế hay đầu tư**.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST THƯƠNG MẠI ĐIỆN TỬ VÀ NỀN TẢNG TỔNG HỢP](#phụ-lục-checklist-thương-mại-điện-tử-và-nền-tảng-tổng-hợp)

**Phạm vi và liên kết**: chiến lược chuyển đổi số ở [`01-digital-transformation-strategy.md`](01-digital-transformation-strategy.md); hạ tầng đám mây ở [`02-cloud-computing.md`](02-cloud-computing.md); AI gợi ý, chatbot ở [`03-ai-ml-for-business.md`](03-ai-ml-for-business.md); bảo mật tài khoản shop ở [`05-cybersecurity.md`](05-cybersecurity.md); tự động hóa đơn hàng ở [`08-automation-and-rpa.md`](08-automation-and-rpa.md). Kỹ thuật kéo traffic (SEO, quảng cáo, funnel) **không lặp ở đây**, xem [`2-marketing-management/05-digital-marketing-growth-hacking.md`](../2-marketing-management/05-digital-marketing-growth-hacking.md).

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà chương này giải quyết

Một chủ shop thường hỏi: "doanh số tăng mà sao tiền không tăng?". Có bốn nguyên nhân hay gặp:

| Nguyên nhân | Vì sao khó nhìn thấy |
|-------------|----------------------|
| Phí sàn, phí thanh toán, voucher, phí hạ tầng cộng dồn | Bị trừ trước khi tiền về ví, không nằm trong hóa đơn nhập hàng |
| Đơn giao thất bại, hoàn hàng | Doanh số trên màn hình đã cộng, chi phí ship và đóng gói thì mất thật |
| Quảng cáo tính trên đơn đặt, không phải đơn thành công | ROAS trên bảng quảng cáo đẹp hơn lãi thật |
| Phụ thuộc một sàn | Sàn đổi phí hoặc thuật toán là biên lợi nhuận đổi ngay |

Chương này cung cấp công cụ để **nhìn đúng từng đơn** (unit economics) rồi mới bàn chiến lược.

### 1.2. Thương mại điện tử là gì?

**Thương mại điện tử (e-commerce)** là mua bán hàng hóa/dịch vụ mà khâu giao kết (đặt hàng, thỏa thuận, thường kèm thanh toán) diễn ra qua phương tiện điện tử. Giao hàng vẫn có thể hoàn toàn vật lý, vì vậy TMĐT thực chất là **bài toán kết hợp kênh số với logistics**.

| Mô hình | Ai bán cho ai | Ví dụ | Đặc điểm kinh tế |
|---------|---------------|-------|------------------|
| B2C | Doanh nghiệp bán cho người tiêu dùng | Cửa hàng Mall trên sàn | Đơn nhỏ, nhiều, nhạy giá |
| B2B | Doanh nghiệp bán cho doanh nghiệp | Sàn nguyên liệu, đặt hàng sỉ | Đơn lớn, công nợ, mua lặp lại |
| C2C | Cá nhân bán cho cá nhân | Đồ cũ, chợ trên mạng xã hội | Vấn đề niềm tin là trung tâm |
| D2C | Thương hiệu tự bán thẳng, bỏ qua trung gian | Website thương hiệu | Giữ dữ liệu khách, gánh chi phí kéo traffic |
| Social commerce / livestream | Bán ngay trong luồng nội dung | TikTok Shop, live Facebook | Mua theo cảm hứng, tỷ lệ hoàn có thể cao |
| Cross-border | Bán qua biên giới | Amazon, Shopee quốc tế | Thuế, hải quan, ship dài, tỷ giá |

**Ba cách sở hữu hàng** (quyết định biên lợi nhuận và rủi ro tồn kho):

| Cách | Sàn/người bán làm gì | Ưu | Nhược |
|------|----------------------|----|-------|
| 1P (first-party retail) | Nền tảng mua hàng rồi bán lại | Kiểm soát chất lượng, biên bán lẻ | Ôm tồn kho, cần vốn lớn |
| Marketplace (3P) | Nền tảng kết nối người bán - người mua, thu phí | Ít vốn, mở rộng nhanh | Khó kiểm soát chất lượng |
| Dropshipping / fulfillment thuê ngoài | Người bán không giữ kho hoặc thuê sàn/đơn vị giữ | Ít vốn cố định | Biên mỏng, phụ thuộc bên thứ ba |

### 1.3. Kinh doanh nền tảng (platform business)

**Doanh nghiệp pipeline** (đường ống) tạo giá trị theo chuỗi: mua nguyên liệu → sản xuất → bán. **Doanh nghiệp nền tảng** tạo giá trị bằng cách **tổ chức tương tác giữa hai hay nhiều nhóm người** (người mua - người bán, tài xế - hành khách, nhà phát triển - người dùng) và thu tiền từ tương tác đó.

```
PIPELINE:   Nhà cung cấp --> [Doanh nghiệp] --> Khách hàng
                               (giá trị đi một chiều)

PLATFORM:       Người bán  <===============>  Người mua
                      \                        /
                       \____ [NỀN TẢNG] ______/
                        ghép cặp, niềm tin, thanh toán, luật chơi
```

**Nguồn gốc lý thuyết**:

- **Hiệu ứng mạng (network effects)**: nghiên cứu kinh tế về ngoại ứng mạng, tiêu biểu Katz & Shapiro (1985). Giá trị của dịch vụ với một người tăng khi có thêm người dùng.
- **Thị trường hai phía (two-sided markets)**: Rochet & Tirole (2003, *Journal of the European Economic Association*) chỉ ra nền tảng không chỉ chọn **mức** phí mà chọn **cơ cấu** phí giữa hai phía: có thể trợ giá một phía (người mua được miễn ship) và thu lãi ở phía kia (người bán trả phí, mua quảng cáo).
- **Sách quản trị**: Parker, Van Alstyne & Choudary, *Platform Revolution* (2016); Cusumano, Gawer & Yoffie, *The Business of Platforms* (2019).

**Phê bình cần biết**:

1. Không phải ai tự gọi là "nền tảng" cũng có hiệu ứng mạng. Một website bán hàng của riêng bạn là pipeline, không phải platform.
2. Cusumano và cộng sự khảo sát **209 nền tảng thất bại** giai đoạn 1995-2015 và nêu các lỗi lặp lại: định giá sai một phía, không xây được niềm tin, coi thường đối thủ, vào thị trường quá muộn (xem [tóm tắt của MIT Sloan](https://mitsloan.mit.edu/ideas-made-to-matter/digital-platforms-high-valuations-high-risk-failure)). Đây là phân tích hồi cứu trên mẫu được chọn, không phải luật tất định.
3. Quy luật Metcalfe (giá trị mạng tỷ lệ với $n^2$) chỉ là **giới hạn trên rất lạc quan**: không phải ai cũng giao dịch với ai.

**Ba kiểu nền tảng** (theo cách phân loại của Cusumano và cộng sự, diễn giải):

| Kiểu | Tạo giá trị bằng | Ví dụ | Câu hỏi then chốt |
|------|------------------|-------|-------------------|
| Giao dịch (transaction) | Ghép cặp và xử lý giao dịch | Sàn TMĐT, gọi xe, đặt phòng | Đủ mật độ và niềm tin chưa? |
| Đổi mới (innovation) | Cho bên thứ ba xây sản phẩm bổ sung | Hệ điều hành, kho ứng dụng | Nhà phát triển có lý do kinh tế để xây không? |
| Lai (hybrid) | Cả hai, hoặc vừa bán 1P vừa làm sàn | Sàn có nhãn riêng và gian hàng bên thứ ba | Xung đột lợi ích được quản trị thế nào? |

**Câu hỏi phân biệt nhanh**: nếu ngày mai bạn ngừng mua hàng và chỉ để người khác giao dịch với nhau trên hệ thống của bạn, họ có ở lại không? Nếu không, bạn đang là nhà bán lẻ có website, và điều đó hoàn toàn ổn.

### 1.4. Vì sao unit economics đứng trước chiến lược

**Unit economics** là lãi/lỗ tính trên **một đơn vị** (một đơn hàng hoặc một khách hàng). Logic: nếu một đơn đã lỗ, bán gấp đôi chỉ lỗ gấp đôi, trừ khi quy mô thật sự làm giảm chi phí trên đơn (mật độ giao hàng, đàm phán giá nhập). Công thức nền của chương:

$$CM = (1-r)\,\big(P - F - T - C - K\big) \; - \; r\,L \; - \; A$$

| Biến | Ý nghĩa |
|------|---------|
| $CM$ | Lợi nhuận đóng góp kỳ vọng trên một đơn **đặt** |
| $r$ | Tỷ lệ giao thất bại/hoàn |
| $P$ | Giá khách trả cho sản phẩm (sau giảm giá do shop chịu) |
| $F$ | Phí sàn/phí thanh toán trên đơn thành công (phần trăm $P$ + phí cố định) |
| $T$ | Thuế bị khấu trừ |
| $C$ | Giá vốn hàng |
| $K$ | Đóng gói và chi phí vận hành trên đơn |
| $L$ | Thiệt hại của một đơn thất bại (ship hoàn, bao bì, hàng hỏng) |
| $A$ | Chi phí quảng cáo chia cho mỗi đơn đặt |

Công thức tách hai nhánh vì đơn thất bại **không sinh doanh thu nhưng vẫn sinh chi phí**; nhân giá trị trung bình với số đơn đặt sẽ phóng đại lãi.

---

## II. Chi tiết từng thành phần

### 2.1. Doanh thu của một sàn: GMV, take rate và đòn bẩy

| Chỉ số | Định nghĩa | Lưu ý |
|--------|------------|-------|
| GMV (Gross Merchandise Value) | Tổng giá trị hàng giao dịch qua sàn | **Không phải doanh thu** của sàn; mỗi công ty định nghĩa hơi khác (có/không tính đơn hủy) |
| Take rate | Doanh thu sàn thu / GMV | Gồm hoa hồng, phí thanh toán, quảng cáo, logistics tùy cách tính |
| Doanh thu thuần | Phần sàn thực sự ghi nhận | So sánh giữa các sàn phải cùng định nghĩa |

Ví dụ giả định minh họa: GMV 20 tỷ, take rate 12% thì sàn thu 2,4 tỷ; trừ trợ giá 1,5 tỷ và vận hành biến đổi 0,6 tỷ, còn 0,3 tỷ để trang trải chi phí cố định. Vì vậy một sàn có thể GMV rất lớn mà vẫn lỗ.

**Đòn bẩy của take rate với người bán**: take rate của sàn chính là **chi phí** của người bán. Khi sàn cần có lãi, hướng dễ nhất là tăng phí và bán thêm quảng cáo. Người bán cần giả định điều này sẽ xảy ra.

### 2.2. Hiệu ứng mạng - loại nào, mạnh đến đâu

| Loại | Cơ chế | Ví dụ | Điểm yếu |
|------|--------|-------|----------|
| Trực tiếp (same-side) | Thêm người cùng phía làm dịch vụ có ích hơn | Ứng dụng nhắn tin | Đông quá có thể nhiễu, spam |
| Gián tiếp (cross-side) | Thêm người bán thu hút người mua và ngược lại | Sàn TMĐT | Cần cả hai phía cùng lúc |
| Cùng phía âm | Thêm người bán làm người bán khác khó bán | Sàn đông shop cùng một mặt hàng | Đẩy chi phí quảng cáo lên |
| Dữ liệu | Nhiều giao dịch → gợi ý, chống gian lận tốt hơn | Xếp hạng, gợi ý | Lợi ích giảm dần |

**Bốn yếu tố làm hiệu ứng mạng yếu đi** (lý do thị trường ít khi "một mình ăn cả"):

1. **Multi-homing**: người bán đăng cùng lúc trên nhiều sàn, người mua cài nhiều app.
2. **Chi phí chuyển đổi thấp**: chuyển sàn chỉ tốn một lần cài ứng dụng.
3. **Mạng mang tính địa phương**: sàn giao đồ ăn mạnh ở quận này chưa chắc mạnh ở tỉnh khác.
4. **Thị trường ngách**: một sàn chuyên biệt có thể phục vụ nhóm người dùng tốt hơn sàn tổng hợp.

Minh họa số kết nối tiềm năng $n(n-1)/2$: 100 người → 4.950; 1.000 người → 499.500; 10.000 người → 49.995.000. Số thực sự giao dịch nhỏ hơn nhiều; đừng dùng con số này để dự báo doanh thu.

### 2.3. Bài toán con gà - quả trứng (chicken-and-egg)

Sàn trống người bán thì không có người mua, và ngược lại. Cách giải phổ biến:

| Cách | Logic | Rủi ro |
|------|-------|--------|
| Trợ giá một phía | Phía nhạy giá hoặc kéo phía kia được ưu đãi | Đốt tiền, người dùng đi khi hết trợ giá |
| Tự làm nguồn cung ban đầu (seeding, 1P) | Sàn tự bán để có hàng | Xung đột lợi ích với người bán sau này |
| Công cụ đơn phía trước ("come for the tool, stay for the network") | Cho người bán công cụ quản lý hữu ích ngay | Công cụ phải thật sự tốt |
| Chọn ngách/địa bàn nhỏ | Đạt mật độ trước, mở rộng sau | Trần thị trường thấp |
| Dựa trên mạng có sẵn | Dùng cộng đồng, nhóm khách đang có | Phụ thuộc mạng của người khác |

### 2.4. Định giá hai phía và quản trị sàn

Nguyên tắc từ Rochet & Tirole, diễn giải thực hành:

- Phía **tạo ra giá trị cho phía kia nhiều hơn** hoặc **nhạy giá hơn** thường được phí thấp hơn.
- Phía **nhận lợi ích thương mại trực tiếp** (người bán) thường trả nhiều hơn.
- Phí không chỉ để thu tiền mà còn để **lọc hành vi**: phí đăng tin chống rác, phí hủy đơn chống đặt ảo.

**Quản trị sàn (platform governance)** gồm luật đăng bán, xác thực người bán, đánh giá, giải quyết khiếu nại, xếp hạng tìm kiếm. Đây là phần quyết định niềm tin, và cũng là nơi pháp luật can thiệp ngày càng nhiều (mục 2.10).

### 2.5. Unit economics một đơn: từ giá bán đến tiền lãi

```
Giá khách trả (P)
 - phí sàn (phần trăm + phí cố định/đơn)
 - thuế bị khấu trừ
 - giá vốn (C)
 - đóng gói, xử lý (K)
 = lãi gộp đơn thành công
 x (1 - r)                 <- chỉ đơn giao được mới có
 - r x thiệt hại đơn thất bại
 - quảng cáo trên mỗi đơn đặt
 = LỢI NHUẬN ĐÓNG GÓP (CM)
 - chi phí cố định (lương, kho, phần mềm)
 = LỢI NHUẬN
```

**ROAS hòa vốn**: ROAS (Return on Ad Spend) = doanh thu / chi phí quảng cáo. Ngưỡng hòa vốn là:

$$ROAS_{hv} = \frac{(1-r)\,P}{CM_{\text{trước quảng cáo}}}$$

Ý nghĩa: biên trước quảng cáo càng mỏng thì ROAS phải càng cao. Một shop ROAS 4 có thể lãi lớn, shop khác ROAS 4 có thể lỗ.

**LTV theo đơn** (dùng khi website riêng có khách mua lại): $LTV = CM_{mới} + q \times CM_{lặp}$ với $q$ là số đơn lặp kỳ vọng. Phương pháp đầy đủ ở [`2-marketing-management/03-customer-life-time-value.md`](../2-marketing-management/03-customer-life-time-value.md).

### 2.6. Sàn vs website riêng vs đa kênh

| Tiêu chí | Sàn TMĐT | Website/app riêng | Social/livestream |
|----------|----------|-------------------|-------------------|
| Traffic | Có sẵn, phải cạnh tranh hiển thị | Phải tự kéo | Theo nội dung, biến động |
| Phí | Theo % đơn, tăng theo chính sách sàn | Phần mềm cố định + phí cổng thanh toán + quảng cáo | Hoa hồng + affiliate |
| Dữ liệu khách | Bị hạn chế | Sở hữu (theo sự đồng ý và luật dữ liệu) | Một phần |
| Niềm tin ban đầu | Cao nhờ bảo vệ người mua | Phải tự xây | Dựa vào người bán/KOL |
| Kiểm soát thương hiệu | Thấp | Cao | Trung bình |
| Rủi ro chính | Khóa tài khoản, đổi phí | Không có khách | Nội dung bị giảm phân phối |

**Sơ đồ quyết định**:

```
Đã có người tìm thương hiệu/khách mua lại đáng kể?
   |-- Chưa --> Sàn/social để kiểm chứng sản phẩm, giữ số đơn lãi
   |-- Rồi  --> Đơn lặp đủ lớn để bù chi phí cố định website?
                  |-- Chưa --> Sàn là chính + trang đích/nhắn tin, gom dữ liệu hợp pháp
                  |-- Rồi  --> Website riêng là kênh giữ khách, sàn là kênh tìm khách
```

### 2.7. Social commerce và livestream

Vì sao khác sàn truyền thống: người xem **không có ý định tìm mua trước**; họ mua do nội dung, khan hiếm thời gian, và uy tín người dẫn. Hệ quả quản trị:

- Tỷ lệ hủy/hoàn có thể cao hơn (quyết định bốc đồng), phải đo riêng theo kênh.
- Chi phí gồm hoa hồng affiliate/KOL, quà tặng, người vận hành phiên live.
- Phải đo **lãi mỗi giờ live** = tổng CM của đơn từ phiên - chi phí người dẫn, nhân sự, quảng cáo, chia số giờ.
- Trách nhiệm pháp lý với thông tin quảng cáo/cam kết trong phiên (mục 2.10).

### 2.8. Logistics, COD và dòng tiền

- **COD (trả tiền khi nhận)** giảm rào cản niềm tin nhưng tăng tỷ lệ từ chối nhận. Gọi xác nhận, đặt cọc hoặc khuyến khích trả trước với đơn giá trị cao.
- **Vốn lưu động**: tiền nằm trong kho và trong khoản sàn chưa giải ngân.

$$WC \approx \text{Giá vốn mỗi ngày} \times (\text{số ngày tồn kho} + \text{số ngày chờ tiền về})$$

Với 800 đơn/tháng, giá vốn 105.000 đ/đơn thì giá vốn ngày là 2,8 triệu. Tồn 45 ngày cộng 10 ngày chờ tiền: **154 triệu** bị giữ; giảm tồn còn 30 ngày còn 112 triệu, giải phóng **42 triệu**. Xem [`6-operations-management/04-inventory-management.md`](../6-operations-management/04-inventory-management.md) và [`03-supply-chain-management.md`](../6-operations-management/03-supply-chain-management.md).

### 2.9. Rủi ro phụ thuộc nền tảng (platform risk)

| Rủi ro | Dấu hiệu | Phòng thủ |
|--------|----------|-----------|
| Tăng phí, đổi chính sách | Thông báo biểu phí mới | Mô hình giá có "đệm" 3-5 điểm % |
| Đổi thuật toán hiển thị | Traffic tự nhiên giảm | Đa kênh, thương hiệu được tìm kiếm trực tiếp |
| Khóa tài khoản/sản phẩm | Cảnh báo vi phạm | Tuân thủ, lưu chứng từ nguồn hàng, sao lưu dữ liệu |
| Sàn tự bán hàng cạnh tranh | Nhãn riêng của sàn | Khác biệt hóa sản phẩm, đăng ký nhãn hiệu ([`9-business-law-and-ethics/03-intellectual-property.md`](../9-business-law-and-ethics/03-intellectual-property.md)) |
| Mất tài khoản do tấn công | Đăng nhập lạ | Xác thực đa yếu tố, phân quyền ([`05-cybersecurity.md`](05-cybersecurity.md)) |

**Nguyên tắc 60%**: một quy tắc ngón tay cái (không phải chuẩn học thuật): nếu một kênh chiếm hơn khoảng 60% lợi nhuận, hãy lập kế hoạch cho ngày kênh đó mất 3 điểm % biên hoặc bị khóa 2 tuần.

### 2.10. Khung pháp lý Việt Nam (tra cứu 12/2026, cần đối chiếu văn bản hiện hành)

| Chủ đề | Văn bản | Điểm người bán cần để ý |
|--------|---------|--------------------------|
| TMĐT | [Luật Thương mại điện tử số 122/2025/QH15](https://thuvienphapluat.vn/van-ban/Thuong-mai/Luat-Thuong-mai-dien-tu-2025-so-122-2025-QH15-662035.aspx), hiệu lực 01/7/2026; Nghị định 248/2026/NĐ-CP quy định chi tiết | Xác thực danh tính người bán, công khai thông tin, quy định riêng cho livestream bán hàng, trách nhiệm gỡ hàng vi phạm |
| Thuế bán trên sàn | Nghị định 117/2025/NĐ-CP (hiệu lực 01/7/2025) | Sàn có chức năng đặt hàng và thanh toán khấu trừ, nộp thay GTGT/TNCN của hộ, cá nhân khi giao dịch thành công. Với hàng hóa, các bản tóm tắt ghi GTGT 1% và TNCN 0,5% (cá nhân cư trú) |
| Ngưỡng thuế hộ kinh doanh | Nghị định 68/2026/NĐ-CP, sửa bởi Nghị định 141/2026/NĐ-CP (theo nguồn thứ cấp) | Ngưỡng doanh thu năm không phải nộp GTGT, TNCN được nêu là 1 tỷ đồng từ 2026; phần sàn đã khấu trừ có thể được hoàn/bù trừ. **Hỏi kế toán trước khi áp dụng** |
| Dữ liệu cá nhân | Luật 91/2025/QH15, Nghị định 356/2025/NĐ-CP | Đồng ý, mục đích, lưu trữ dữ liệu khách; xem [`9-business-law-and-ethics/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md) |
| Người tiêu dùng | Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 | Đổi trả, thông tin trung thực, giao dịch từ xa |
| Cạnh tranh | Luật Cạnh tranh | Hành vi của nền tảng lớn; xem [`9-business-law-and-ethics/05-competition-law.md`](../9-business-law-and-ethics/05-competition-law.md) |

Thuế chi tiết: [`9-business-law-and-ethics/06-tax-law.md`](../9-business-law-and-ethics/06-tax-law.md). Bảng trên là chỉ dẫn để tra cứu, không thay cho tư vấn.

### 2.11. Bức tranh thị trường Việt Nam (số liệu bên thứ ba)

Theo dữ liệu của Metric, được [Vietstock đưa ngày 12/11/2026](https://vietstock.vn/2026/11/tiktok-shop-tang-truong-nhanh-hon-shopee-khoang-cach-thi-phan-thu-hep-768-1514231.htm) và [trang báo cáo của Metric](https://metric.vn/blog/metric-bao-cao-toan-canh-thi-truong-san-ban-le-truc-tuyen-quy-iii-2026-du-bao-quy-iv-2026), quý III/2026:

| Chỉ tiêu (4 sàn Shopee, TikTok Shop, Lazada, Tiki) | Giá trị |
|---------------------------------------------------|---------|
| Tổng doanh số | khoảng 150,4 nghìn tỷ đồng, +45% so cùng kỳ |
| Số shop có doanh số | khoảng 470 nghìn, -2,5% |
| Tăng trưởng doanh số Shopee / TikTok Shop | +26,4% / +75,9% |
| Khoảng cách thị phần Shopee - TikTok Shop | từ 14,3 xuống 1,7 điểm % |

**Cách đọc**: doanh số tăng trong khi số shop giảm gợi ý thị trường tập trung hơn (một diễn giải, chưa chứng minh nhân quả). Đây là số đo của bên thứ ba dựa trên dữ liệu công khai trên sàn, không phải số sàn công bố.

**Phí sàn thay đổi liên tục**: trong năm 2026 Shopee đổi tên "phí thanh toán" thành phí xử lý giao dịch và các nguồn đưa tin mức 6% từ tháng 5/2026, đồng thời điều chỉnh phí cố định theo ngành ([Tuổi Trẻ](https://tuoitre.vn/nld/nguoi-ban-hang-tren-shopee-vua-nhan-thong-bao-quan-trong-19626042414065608.htm)); TikTok Shop cũng tăng phí giao dịch ([VCCI](https://vcci.com.vn/en/news/tu-9-5-tiktok-shop-tiep-tuc-tang-bieu-phi-voi-nha-ban-hang)). **Mọi tỷ lệ phí trong file này là giả định tham khảo, có thể thay đổi; luôn lấy biểu phí trong Kênh Người Bán của đúng ngành hàng.**

---

### 2.12. Unit economics theo SKU: trung bình che khuất sản phẩm yếu

Một shop lãi trung bình vẫn có thể chứa SKU gần như không lãi. Lý do: **phí cố định mỗi đơn, đóng gói và thiệt hại hoàn gần như không giảm theo giá bán**, nên hàng giá thấp chịu nặng nhất. Ví dụ giả định minh họa, cùng biểu phí kênh Shopee của case 3.4:

| SKU | Giá bán | Giá vốn | CM trước quảng cáo | Quảng cáo | CM | CM/doanh thu thực |
|-----|---------|---------|--------------------|-----------|----|-------------------|
| A: phụ kiện nhỏ | 89.000 | 38.000 | 16.186 | 8.188 | 7.998 | 9,8% |
| B: dụng cụ cỡ vừa | 250.000 | 105.000 | 65.100 | 23.000 | 42.100 | 18,3% |
| C: nồi/bộ sản phẩm | 690.000 | 300.000 | 187.740 | 63.480 | 124.260 | 19,6% |
| Combo 3 món A | 249.000 | 114.000 | 56.058 | 22.908 | 33.150 | 14,5% |

Ba quan sát:

1. SKU A có tỷ lệ giá vốn tương tự B nhưng biên chỉ khoảng một nửa. Giá hòa vốn CM của A (cùng giả định) khoảng **75.600 đ**, tức chỉ cần giảm giá khoảng 15% là lỗ.
2. Gộp 3 món A thành combo nâng CM mỗi đơn từ 7.998 lên 33.150 đ, hơn mức 3 × 7.998 = 23.994 đ, dù giá combo thấp hơn mua lẻ (249.000 so với 267.000), vì chỉ trả một lần phí đơn và một lần đóng gói (giả định combo vẫn đóng 6.000 đ).
3. SKU A vẫn có thể giữ nếu đóng vai trò kéo khách hoặc mua kèm, nhưng phải là quyết định có chủ đích và đo được.

### 2.13. Giảm đơn thất bại và hoàn: đòn bẩy rẻ nhất

| Nguyên nhân | Biện pháp | Cách đo |
|-------------|-----------|---------|
| Đặt bốc đồng, đặt trùng, đặt ảo | Xác nhận đơn COD giá trị cao, ưu đãi trả trước | Tỷ lệ từ chối nhận theo phương thức thanh toán |
| Hàng khác mô tả | Ảnh/video thật, ghi rõ kích thước, chất liệu | Lý do hoàn theo SKU |
| Vỡ, hỏng khi vận chuyển | Chuẩn đóng gói theo SKU | Tỷ lệ hỏng theo đơn vị vận chuyển |
| Giao chậm | Cắt giờ xử lý đơn, theo dõi đơn treo | Giờ từ đặt đến bàn giao |

Ví dụ (giả định minh họa): kéo tỷ lệ hoàn TikTok của case 3.4 từ 12% xuống 9% làm CM/đơn tăng từ 41.760 lên khoảng 44.258 đ; với 300 đơn là thêm khoảng **750.000 đ/tháng**. Con số khiêm tốn so với tác động của phí sàn, nên đừng kỳ vọng một biện pháp đơn lẻ cứu được biên mỏng. Quy trình phân tích nguyên nhân gốc: [`6-operations-management/02-quality-management.md`](../6-operations-management/02-quality-management.md).

### 2.14. B2B và xuyên biên giới: khác ở đâu?

| Khía cạnh | B2B online | Xuyên biên giới |
|-----------|------------|------------------|
| Người quyết định | Nhiều người, có quy trình duyệt | Người tiêu dùng nước ngoài hoặc nhà phân phối |
| Giá | Theo bậc số lượng, hợp đồng | Phải cộng ship quốc tế, thuế, phí sàn, tỷ giá |
| Tiền | Công nợ, hóa đơn | Chuyển đổi ngoại tệ, thời gian giải ngân dài |
| Rủi ro | Nợ xấu, phụ thuộc khách lớn | Tiêu chuẩn sản phẩm, hàng hoàn quốc tế đắt, sở hữu trí tuệ |
| Bước thử | Cổng đặt hàng đơn giản cho 10 khách quen | Một thị trường, ít SKU, giới hạn vốn |

Với xuất khẩu, tỷ giá có thể ăn hết biên mỏng, xem [`8-ECONOMICS/08-exchange-rates.md`](../8-ECONOMICS/08-exchange-rates.md). Quy định tại nước đến phải tra riêng cho từng ngành hàng.

## III. Case Studies thực tế

### 3.1. Case study thành công: Shopee - từ đốt tiền đến có lãi ở quy mô lớn

#### Bối cảnh

Shopee là sàn TMĐT thuộc tập đoàn Sea (niêm yết tại Mỹ), hoạt động chủ yếu ở Đông Nam Á và một số thị trường khác. Đây là ví dụ điển hình cho câu hỏi: **nền tảng hai phía trợ giá nhiều năm có thể chuyển sang có lãi không?**

#### Số liệu công bố

| Năm/Quý | Chỉ tiêu | Giá trị | Nguồn |
|---------|----------|---------|-------|
| 2021 | Adjusted EBITDA mảng TMĐT | khoảng -2,6 tỷ USD | [Công bố quý IV/2022](https://www.businesswire.com/news/home/20230306005889/en) |
| 2022 | Adjusted EBITDA mảng TMĐT | khoảng -1,7 tỷ USD; quý IV/2022 chuyển dương | như trên |
| 2025 | GMV / số đơn | 127,4 tỷ USD (+26,8%) / 13,9 tỷ đơn | [Công bố cả năm 2025](https://www.businesswire.com/news/home/20260302039769/en) |
| 2025 | Adjusted EBITDA của Shopee | hơn 880 triệu USD (theo phát biểu trong buổi công bố kết quả) | như trên và bản ghi buổi công bố |
| Quý III/2026 | GMV | 39,7 tỷ USD, +23,3% | [Công bố 10/11/2026](https://www.nasdaq.com/press-release/sea-limited-reports-third-quarter-2026-results-2026-11-10) (đọc qua tóm tắt, cần đối chiếu) |

Adjusted EBITDA là chỉ số do công ty tự định nghĩa, loại một số khoản; không đồng nghĩa lợi nhuận ròng.

#### Phân tích từng bước

1. **Quy mô mỗi đơn**: 127,4 / 13,9 ≈ **9,17 USD/đơn**. Đơn rất nhỏ, nên chi phí giao hàng trên đơn là biến số sống còn.
2. **Biên trên GMV**: 0,88 / 127,4 ≈ **0,69%**. Tức mỗi 100 USD hàng giao dịch chỉ để lại khoảng 0,69 USD EBITDA điều chỉnh. Sai lệch 1 điểm % phí hay chi phí đủ đảo dấu kết quả.
3. **Đà xoay chuyển**: từ khoảng -2,6 tỷ (2021) lên dương (2025). Công ty nêu định hướng ưu tiên hiệu quả từ 2022 và cải thiện ở doanh thu sàn cốt lõi (phí giao dịch, quảng cáo) cùng chi phí vận hành.
4. **Cơ chế nền tảng** (diễn giải theo khung của chương): khi đã đủ hai phía, sàn có khả năng chuyển từ trợ giá sang thu phí và bán quảng cáo cho người bán, vì người bán khó bỏ lượng người mua.

#### Diễn giải kinh doanh

Cùng một chuyển động đó, nhìn từ phía người bán, chính là **take rate tăng dần**. "Sàn có lãi" và "phí người bán tăng" thường là hai mặt của một đồng xu. Ngoài ra, việc Shopee vẫn đầu tư giao hàng nhanh và đối mặt đối thủ mạnh (ở Việt Nam là TikTok Shop, mục 2.11) cho thấy hiệu ứng mạng **không khóa được thị trường**.

#### Bài học và hành động

- Người bán: lập mô hình giá với phí tăng thêm 3 điểm % trước khi nhập hàng.
- Founder nền tảng: trợ giá chỉ hợp lý nếu có cơ chế thu lại sau (mua lặp, quảng cáo, thanh toán) và đủ vốn đi qua thời gian đó.
- Đừng sao chép chiến lược đốt tiền của sàn lớn cho shop nhỏ: bạn không có hiệu ứng mạng để thu hồi.

### 3.2. Case study thất bại: Webvan (1996-2001) - xây hạ tầng trước khi có nhu cầu đủ dày

#### Bối cảnh

Webvan, do Louis Borders sáng lập, bán tạp hóa trực tuyến giao tận nhà ở Mỹ trong bong bóng dot-com. Công ty IPO tháng 11/1999 và đóng cửa giữa năm 2001.

#### Số liệu công bố

Theo [Wikipedia](https://en.wikipedia.org/wiki/Webvan) (tổng hợp từ báo chí; một số nguồn cho số khác, cần đối chiếu):

| Chỉ tiêu | Giá trị |
|----------|---------|
| Vốn đầu tư mạo hiểm trước IPO | hơn 396 triệu USD |
| Huy động khi IPO (11/1999) | 375 triệu USD |
| Hợp đồng xây kho tự động với Bechtel | 1 tỷ USD (theo kế hoạch) |
| Doanh thu năm 2000 | 178,5 triệu USD |
| Chi phí năm 2000 | 525,4 triệu USD |
| Kết thúc | Ngừng hoạt động giữa 2001, nộp đơn Chapter 11; khoảng 2.000 người mất việc |

#### Phân tích từng bước

1. **Khoảng cách chi phí - doanh thu 2000**: 525,4 - 178,5 = **346,9 triệu USD** lỗ hoạt động theo hai con số này; chi phí bằng **2,94 lần** doanh thu.
2. **Bản chất ngành**: tạp hóa biên gộp mỏng, hàng tươi, giao tận cửa đắt. Muốn lãi cần **mật độ đơn** (nhiều đơn trên một tuyến).
3. **Cấu trúc chi phí**: đầu tư kho tự động lớn biến chi phí thành **cố định** trước khi nhu cầu được chứng minh. Kho chỉ rẻ trên đơn khi chạy gần công suất.
4. **Thời gian**: mở rộng nhiều thành phố cùng lúc nên lỗ nhân lên; khi thị trường vốn đóng sau 2000, không còn tiền để chờ.

#### Diễn giải kinh doanh

Đây là thất bại của **unit economics và trình tự đầu tư**, không chứng minh "bán tạp hóa online không thể làm được" (các doanh nghiệp sau này có cách tiếp cận khác). Cần tránh hiểu bài học thành một nguyên nhân duy nhất: bối cảnh vốn, đối thủ và công nghệ thời đó cũng đóng vai trò.

#### Bài học và hành động

- Kiểm chứng lãi ở **một khu vực** trước khi nhân bản.
- Thuê/dùng chung hạ tầng trước, chỉ đầu tư cố định khi công suất có bằng chứng.
- Đặt "ngưỡng dừng mở rộng": CM trên đơn âm quá N tháng thì không mở thêm thị trường.

### 3.3. Case study Việt Nam công khai: Coolmate - D2C online rồi mở rộng kênh

#### Bối cảnh

Coolmate (thời trang cơ bản cho nam, sau mở rộng sang nữ) thành lập tháng 3/2019, khởi đầu bằng mô hình **D2C online**, sau đó bán thêm trên sàn, Amazon Mỹ, mở cửa hàng vật lý đầu tiên tháng 3/2026.

#### Số liệu công bố

Theo [trang giới thiệu của Coolmate](https://www.coolmate.me/lp/coolmate-101) và [CafeF ngày 14/12/2026](https://cafef.vn/ceo-pham-chi-nhu-he-lo-ke-hoach-dua-coolmate-sang-thai-lan-tham-vong-doanh-thu-quoc-te-chiem-30-50-188261214185817581.chn) (số do doanh nghiệp công bố, chưa kiểm toán độc lập mà người viết được biết):

| Năm | Doanh thu (tỷ đồng) | Tăng trưởng |
|-----|---------------------|-------------|
| 2020 | 39 | - |
| 2021 | 137 | +251% |
| 2022 | 292,8 | +114% |
| 2023 | 363 | +24% |

Ngoài ra: đạt 1 triệu USD doanh số trên Amazon Mỹ (tháng 6/2025); thử B2B tại Malaysia khoảng 5 tháng chưa đạt kỳ vọng rồi chuyển sang tự bán D2C; mục tiêu doanh thu quốc tế 30-50% vào 2030.

#### Phân tích từng bước

1. **Tăng trưởng gộp**: CAGR 2020-2023 = $(363/39)^{1/3}-1$ ≈ **110%/năm**, nhưng tốc độ từng năm giảm mạnh: 251% → 114% → 24%. Đây là mẫu hình thường gặp khi nền doanh thu lớn lên.
2. **D2C giải quyết gì**: giữ dữ liệu khách, chủ động trải nghiệm và giá. Đổi lại phải trả chi phí kéo traffic và chăm khách.
3. **Đa kênh**: khi tăng trưởng một kênh chậm lại, công ty thêm kênh (sàn, Amazon, cửa hàng). Mỗi kênh mới là một bộ unit economics mới, phải đo riêng.
4. **Thử và rút**: thử nghiệm Malaysia chưa đạt, đổi cách vào thị trường thay vì tăng chi.

#### Diễn giải kinh doanh

Không nên suy ra "D2C luôn thắng sàn": bài viết không công bố tỷ trọng từng kênh hay lợi nhuận, nên **không kết luận được** kênh nào lãi nhất. Điều rút ra chắc chắn hơn: thương hiệu có thể bắt đầu D2C rồi dùng nhiều kênh, và đổi cách tiếp cận thị trường mới khi dữ liệu không ủng hộ.

#### Bài học và hành động

- Theo dõi tăng trưởng theo năm, không chỉ CAGR (CAGR che đà chậm).
- Thử thị trường mới với ngân sách giới hạn và tiêu chí dừng đặt trước ([`11-enterpreneurship-and-innovation/07-pivot.md`](../11-enterpreneurship-and-innovation/07-pivot.md)).

### 3.4. Case study SME Việt Nam (giả định minh họa): "Bếp Nhà An" - 800 đơn mỗi tháng, lãi thật bao nhiêu?

#### Bối cảnh

Hộ kinh doanh đồ gia dụng nhà bếp ở TP.HCM, bán **500 đơn/tháng trên Shopee** và **300 đơn/tháng trên TikTok Shop**. Giá bán trung bình 250.000 đ, giá vốn 105.000 đ, đóng gói 6.000 đ. Chủ hộ thấy doanh số khoảng 200 triệu mỗi tháng nhưng không rõ lãi và đang định làm website riêng. **Toàn bộ số dưới đây là giả định minh họa**, không phải biểu phí thật của sàn nào.

#### Số liệu giả định

| Tham số | Shopee | TikTok Shop |
|---------|--------|-------------|
| Phí theo % giá (cố định ngành + giao dịch + voucher/affiliate) | 12% + 6% + 5,5% = 23,5% | 11% + 6% + 3,2% = 20,2% |
| Phí cố định mỗi đơn | 3.000 đ | 3.000 đ |
| Thuế khấu trừ (giả định 1,5%) | 1,5% | 1,5% |
| Quảng cáo (% giá, trên đơn thành công) | 10% | 12% |
| Tỷ lệ giao thất bại/hoàn $r$ | 8% | 12% |
| Thiệt hại mỗi đơn thất bại (bao bì 6.000 + ship hoàn 15.000 + hỏng 10% giá vốn) | 31.500 đ | 31.500 đ |

#### Bước 1: lãi gộp của một đơn thành công (trước quảng cáo)

- Shopee: 250.000 - (58.750 + 3.000 = 61.750) - 3.750 - 105.000 - 6.000 = **73.500 đ**
- TikTok: 250.000 - (50.500 + 3.000 = 53.500) - 3.750 - 105.000 - 6.000 = **81.750 đ**

#### Bước 2: kỳ vọng trên một đơn đặt

| | Shopee | TikTok |
|---|--------|--------|
| $(1-r)$ × lãi gộp | 67.620 | 71.940 |
| $-r$ × 31.500 | -2.520 | -3.780 |
| CM trước quảng cáo | 65.100 | 68.160 |
| Quảng cáo trên mỗi đơn đặt | -23.000 | -26.400 |
| **CM** | **42.100 đ** | **41.760 đ** |

TikTok có phí thấp hơn nhưng quảng cáo và hoàn cao hơn nên CM gần bằng Shopee. **So phí mà không so tỷ lệ hoàn là sai.**

#### Bước 3: tổng tháng

- Doanh thu thực (đơn giao được): 500 × 230.000 + 300 × 220.000 = **181 triệu đồng**/tháng (khoảng 2,17 tỷ/năm, vượt ngưỡng 1 tỷ ở mục 2.10).
- Tổng CM: 500 × 42.100 + 300 × 41.760 = **33,58 triệu**.
- Chi phí cố định (lương bán thời gian, thuê kho, phần mềm...) giả định 18 triệu.
- **Lợi nhuận: 15,58 triệu/tháng** (khoảng 187 triệu/năm), chưa tính công của chủ hộ và thuế theo phương pháp khác nếu áp dụng.

#### Bước 4: ROAS hòa vốn

- Shopee: 230.000 / 65.100 = **3,53**; ROAS đang đạt 230.000 / 23.000 = 10,0.
- TikTok: 220.000 / 68.160 = **3,23**; ROAS đang đạt 8,33.

Quảng cáo đang lãi, nhưng còn phụ thuộc giả định quảng cáo là chi phí tăng thêm thật (một phần đơn có thể vẫn đến dù không quảng cáo).

#### Bước 5: stress test - sàn tăng phí thêm 3 điểm %

CM giảm còn Shopee 35.200 và TikTok 35.160; tổng CM 28,15 triệu; lợi nhuận **10,15 triệu** (mất 5,43 triệu/tháng, tức **35%** lợi nhuận, chỉ vì 3 điểm phần trăm phí).

Muốn giữ CM như cũ: tăng giá khoảng **4,8%** (Shopee ≈ 262.100 đ) và **4,7%** (TikTok ≈ 261.800 đ), giả định không mất đơn. Phải kiểm tra độ co giãn cầu ([`8-ECONOMICS/02-elasticity.md`](../8-ECONOMICS/02-elasticity.md)) trước khi tăng.

#### Bước 6: rủi ro phụ thuộc

Shopee mang lại 21,05 triệu trong 33,58 triệu CM (63%). Nếu tài khoản Shopee bị khóa cả tháng, TikTok chỉ đem 12,53 triệu CM, trừ 18 triệu cố định → **lỗ 5,47 triệu**.

#### Bước 7: website riêng có đáng không?

Giả định: phí cổng/COD 2%, shop chịu ship 18.000 đ, thuế 1,5%, chi phí cố định thêm 12 triệu/tháng (phần mềm, nội dung, nhân sự bán thời gian); đơn khách mới tốn quảng cáo 60.000 đ, $r=10\%$; đơn khách cũ 8.000 đ, $r=4\%$.

- CM đơn khách mới: **37.875 đ**; đơn khách cũ: **98.500 đ**.

| Tỷ trọng đơn khách cũ | CM bình quân/đơn | Đơn hòa vốn chi phí website | Đơn để lãi bằng làm trên Shopee |
|-----------------------|------------------|------------------------------|---------------------------------|
| 20% | 50.000 | 240 | khoảng 1.519 |
| 40% | 62.125 | khoảng 193 | khoảng 599 |
| 60% | 74.250 | khoảng 162 | khoảng 373 |

Cột cuối: số đơn website $N$ sao cho $N \times CM_{web} - 12\text{ triệu} = N \times 42.100$, tức bằng lãi nếu cùng $N$ đơn đó bán trên Shopee. **Giả định mạnh**: đơn website là đơn chuyển từ sàn sang, không phải đơn mới.

#### Diễn giải

- Website hòa vốn từ khoảng 200 đơn, nhưng **đáng làm hơn sàn** chỉ khi đủ đơn **và** đủ khách quay lại.
- Với khách cũ 20%, website khó thắng; với 60% thì đáng thử từ khoảng 400 đơn.
- Đòn bẩy quan trọng nhất là **tỷ lệ mua lại**, không phải giao diện website.

#### Bài học và hành động (kế hoạch 90 ngày)

| Giai đoạn | Việc làm | Chỉ tiêu quyết định |
|-----------|----------|---------------------|
| Ngày 1-30 | Bảng CM theo từng SKU, từng kênh; dọn SKU lỗ | 100% SKU có CM; dừng SKU CM âm |
| Ngày 31-60 | Giảm hoàn (mô tả đúng, xác nhận đơn COD), giảm tồn từ 45 xuống 30 ngày | $r$ TikTok ≤ 9%; giải phóng ~42 triệu vốn |
| Ngày 61-90 | Đo tỷ lệ mua lại; thu dữ liệu **có đồng ý**; thử trang đặt hàng đơn giản | Khách cũ ≥ 30% thì mới đầu tư website đầy đủ |

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình bốn giai đoạn

```
GĐ 1: Kiểm chứng      GĐ 2: Có lãi từng đơn    GĐ 3: Đa kênh            GĐ 4: Sở hữu khách
1-2 sàn, ít SKU       bảng CM, bỏ SKU lỗ       thêm sàn/social          website, CRM, mua lại
100-300 đơn           ROAS > ROAS hòa vốn      không kênh nào >60% lãi  LTV theo nhóm khách
```

| Giai đoạn | Điều kiện sang giai đoạn sau |
|-----------|------------------------------|
| 1 → 2 | Có người mua lại hoặc đánh giá tốt ổn định |
| 2 → 3 | CM dương sau quảng cáo trong 3 tháng liên tiếp |
| 3 → 4 | Đủ đơn lặp để đạt ngưỡng ở bảng 3.4 bước 7 |

### 4.2. Bảng theo dõi tuần (tối thiểu)

| Chỉ số | Công thức | Ngưỡng cảnh báo (tự đặt) |
|--------|-----------|---------------------------|
| CM mỗi đơn theo kênh | mục 1.4 | Giảm 2 tuần liên tiếp |
| Tỷ lệ hoàn/giao thất bại | đơn thất bại / đơn đặt | > 10% |
| ROAS so ROAS hòa vốn | doanh thu / quảng cáo | ROAS < 1,3 × ROAS hòa vốn |
| Tỷ lệ khách mua lại | khách mua ≥2 lần / tổng khách | theo ngành |
| Ngày tồn kho | tồn kho / giá vốn ngày | > 60 ngày |
| Tỷ trọng CM kênh lớn nhất | CM kênh / tổng CM | > 60% |

### 4.3. Có nên tự làm nền tảng/sàn?

Hầu hết SME **không nên**. Câu hỏi sàng lọc (trả lời "không" cho một câu là dừng lại):

| Câu hỏi | Vì sao |
|---------|--------|
| Có hai nhóm đang khó tìm nhau và chịu trả cho việc ghép cặp? | Không có ma sát thì không có giá trị trung gian |
| Có cách tạo mật độ ở một ngách/khu vực nhỏ? | Giải bài toán con gà - quả trứng |
| Họ có lý do quay lại sàn thay vì giao dịch riêng (disintermediation)? | Người dùng "đi đường tắt" sau lần đầu là rủi ro phổ biến |
| Đủ vốn chịu lỗ 18-36 tháng? | Trợ giá và xây niềm tin tốn thời gian |
| Hiểu nghĩa vụ pháp lý của chủ quản nền tảng? | Luật TMĐT áp trách nhiệm riêng cho chủ quản |

Ý tưởng nền tảng nên đi qua thử nghiệm mô hình kinh doanh trước: [`11-enterpreneurship-and-innovation/03-business-model-innovation.md`](../11-enterpreneurship-and-innovation/03-business-model-innovation.md).

### 4.4. Lỗi thường gặp

| Lỗi | Hậu quả | Cách sửa |
|-----|---------|----------|
| Tính lãi = giá bán - giá vốn | Bỏ sót phí, hoàn, quảng cáo | Dùng công thức CM đầy đủ |
| Chạy theo doanh số "top shop" | Càng bán càng lỗ | Mục tiêu theo CM tuyệt đối |
| Coi voucher sàn tài trợ là miễn phí | Không biết phần shop chịu | Đọc chi tiết đối soát |
| Làm website khi chưa có khách quay lại | Trả chi phí cố định vô ích | Đạt ngưỡng tỷ lệ mua lại trước |
| Chụp/gom dữ liệu khách từ đơn sàn để nhắn tin quảng cáo | Vi phạm chính sách sàn và quy định dữ liệu | Chỉ dùng dữ liệu có đồng ý hợp lệ |
| Đơn ảo, đánh giá giả | Rủi ro khóa tài khoản và pháp lý | Không làm |
| Không lưu chứng từ nguồn hàng | Không chứng minh được hàng hợp pháp khi bị khiếu nại | Lưu hóa đơn, hợp đồng nhập |

### 4.5. Đối chiếu tiền về

Mỗi tháng đối chiếu ba con số: **đơn giao thành công trên sàn**, **tiền sàn chuyển về**, **thuế/phí đã khấu trừ**. Chênh lệch thường là hoàn hàng, phạt, phí dịch vụ mới. Đối chiếu này cũng là nền cho hồ sơ hoàn thuế nếu doanh thu dưới ngưỡng (hỏi kế toán).

---

## V. Tools & Templates

### 5.1. Công cụ (giá tham khảo, có thể thay đổi; tra 12/2026)

| Nhu cầu | Ví dụ công cụ | Giá công bố tham khảo |
|---------|---------------|------------------------|
| Website bán hàng trong nước | [Haravan](https://www.haravan.com/pages/pricing) | Gói website khoảng 400.000 đ/tháng (đang có ưu đãi đến 30/12/2026) |
| Website/POS đa kênh | [Sapo](https://www.sapo.vn/bang-gia.html) | Web Standard khoảng 499.000 đ/tháng |
| Website quốc tế | Shopify | Xem trang giá chính thức (tính USD/tháng) |
| Quản lý đơn đa sàn | Sapo, KiotViet, Haravan và các công cụ tương tự | Hỏi báo giá theo số đơn/số kênh |
| Phân tích thị trường sàn | Metric | Theo gói |

Danh mục phần mềm cho SME: [`cong-cu-quan-tri-doanh-nghiep-sme.md`](../cong-cu-quan-tri-doanh-nghiep-sme.md). Kiểm tra: xuất được dữ liệu của bạn không, phí theo đơn hay cố định, phân quyền nhân viên, chi phí chuyển đi.

### 5.2. Mẫu bảng tính unit economics (Google Sheets)

| Ô | Nội dung | Công thức mẫu |
|---|----------|---------------|
| B1 | Giá bán P | nhập |
| B2 | Phí % sàn | nhập |
| B3 | Phí cố định/đơn | nhập |
| B4 | Thuế % | nhập |
| B5 | Giá vốn | nhập |
| B6 | Đóng gói | nhập |
| B7 | Tỷ lệ hoàn r | nhập |
| B8 | Thiệt hại đơn thất bại | nhập |
| B9 | Quảng cáo % giá | nhập |
| B10 | Lãi gộp đơn thành công | `=B1*(1-B2-B4)-B3-B5-B6` |
| B11 | CM trước quảng cáo | `=(1-B7)*B10-B7*B8` |
| B12 | CM | `=B11-(1-B7)*B9*B1` |
| B13 | ROAS hòa vốn | `=(1-B7)*B1/B11` |

### 5.3. Đoạn Python tính nhanh

```python
def cm_per_order(P, pct_fee, fixed_fee, tax, cogs, pack, r, loss, ad_pct):
    gross = P * (1 - pct_fee - tax) - fixed_fee - cogs - pack
    pre_ad = (1 - r) * gross - r * loss
    ad = (1 - r) * ad_pct * P
    return pre_ad - ad, (1 - r) * P / pre_ad   # CM, ROAS hòa vốn

print(cm_per_order(250000, .235, 3000, .015, 105000, 6000, .08, 31500, .10))
# CM = 42100, ROAS hòa vốn ~ 3.53 (số của case 3.4, kênh Shopee)
```

### 5.4. Mẫu "Hồ sơ kênh" (mỗi kênh một trang)

| Mục | Ghi |
|-----|-----|
| Biểu phí hiện hành và ngày cập nhật | |
| CM/đơn, tỷ lệ hoàn, ROAS hòa vốn | |
| Tỷ trọng trong tổng CM | |
| Kịch bản +3 điểm % phí | |
| Kịch bản khóa 2 tuần và phương án | |
| Dữ liệu khách được phép sử dụng | |
| Người chịu trách nhiệm tài khoản, xác thực đa yếu tố | |

---

## VI. Bài tập thực hành

### 6.1. Bài 1 - CM một đơn

Giá 200.000 đ, giá vốn 80.000 đ, phí sàn 20% + 3.000 đ, đóng gói 5.000 đ, quảng cáo 25.000 đ/đơn đặt, tỷ lệ hoàn 10%, thiệt hại mỗi đơn hoàn 25.000 đ; bỏ qua thuế. Tính CM, CM trước quảng cáo và ROAS hòa vốn.

**Đáp án**: lãi gộp đơn thành công = 200.000 × 0,8 - 3.000 - 80.000 - 5.000 = 72.000. CM trước quảng cáo = 0,9 × 72.000 - 0,1 × 25.000 = **62.300**. CM = 62.300 - 25.000 = **37.300 đ**. Doanh thu kỳ vọng 0,9 × 200.000 = 180.000; ROAS hòa vốn = 180.000 / 62.300 ≈ **2,89**.

### 6.2. Bài 2 - Website hòa vốn

Website có chi phí cố định 9 triệu/tháng và CM bình quân 30.000 đ/đơn. Cần bao nhiêu đơn để hòa vốn? Nếu CM thật chỉ còn 20.000 đ?

**Đáp án**: 9.000.000 / 30.000 = **300 đơn**. Với 20.000 đ: **450 đơn**. CM giảm một phần ba thì điểm hòa vốn tăng 50%, vì chia cho số nhỏ hơn.

### 6.3. Bài 3 - Take rate và lãi sàn

GMV 20 tỷ, take rate 12%, trợ giá 1,5 tỷ, chi phí biến đổi khác 0,6 tỷ, cố định 0,5 tỷ. Sàn lãi hay lỗ?

**Đáp án**: thu 2,4 tỷ; trừ 1,5 + 0,6 + 0,5 = 2,6 tỷ → **lỗ 0,2 tỷ**. Để hòa vốn (các khoản khác không đổi) cần take rate (2,6 / 20) = **13%**, nhưng tăng phí có thể khiến người bán đi, làm GMV giảm.

### 6.4. Bài 4 - Tình huống

Một shop mỹ phẩm có 80% đơn từ một sàn, đang muốn đổ tiền làm app riêng. Nên khuyên gì?

**Gợi ý đáp án**: chưa làm app. (1) Tính CM theo SKU và tỷ lệ mua lại; (2) mở kênh thứ hai chi phí thấp (sàn khác, social); (3) thu dữ liệu khách có đồng ý, thử chăm sóc qua kênh nhắn tin; (4) chỉ đầu tư kênh riêng khi số đơn lặp đạt ngưỡng hòa vốn; app tốn chi phí cài đặt và duy trì cao hơn website đơn giản.

### 6.5. Bài 5 - Câu hỏi phản biện

Vì sao "nhiều người bán hơn" có thể làm giảm giá trị của sàn đối với từng người bán? **Đáp án**: hiệu ứng mạng cùng phía âm: hiển thị khan hiếm, cạnh tranh giá và quảng cáo tăng, trong khi người mua mới không tăng cùng tốc độ.

---

### 6.6. Bài 6 - Vốn lưu động

Shop bán 600 đơn/tháng, giá vốn 90.000 đ/đơn, tồn kho 40 ngày, tiền sàn về sau 7 ngày. Vốn bị giữ bao nhiêu? Nếu tồn kho còn 25 ngày?

**Đáp án**: giá vốn ngày = 600 × 90.000 / 30 = 1,8 triệu. WC = 1,8 × 47 = **84,6 triệu**; với 25 ngày: 1,8 × 32 = **57,6 triệu**, giải phóng 27 triệu. Lưu ý: nếu nhà cung cấp cho nợ, trừ thêm số ngày nợ khỏi chu kỳ.

### 6.7. Bài 7 - Chọn SKU

Dùng bảng mục 2.12: bạn có 1 triệu đồng quảng cáo tăng thêm, nên đẩy SKU nào? **Gợi ý đáp án**: không chọn theo CM/đơn đơn thuần mà theo CM trước quảng cáo trên mỗi đồng quảng cáo **biên** (đo bằng thử nghiệm). Tỷ lệ trung bình trong bảng: A ≈ 1,98; B ≈ 2,83; C ≈ 2,96. C hứa hẹn nhất nhưng phải kiểm tra cầu có đủ, tồn kho có đủ và đơn tăng thêm có thật không.

## PHỤ LỤC: CHECKLIST THƯƠNG MẠI ĐIỆN TỬ VÀ NỀN TẢNG TỔNG HỢP

**Trước khi bán**
- □ Đã tính CM cho từng SKU trên từng kênh, gồm hoàn và quảng cáo.
- □ Đã lấy biểu phí hiện hành từ kênh chính thức và ghi ngày.
- □ Đã hỏi kế toán về thuế khấu trừ, ngưỡng và hóa đơn.
- □ Đã đối chiếu nghĩa vụ theo Luật TMĐT, bảo vệ người tiêu dùng, dữ liệu cá nhân.

**Vận hành**
- □ Theo dõi tuần: CM, hoàn, ROAS so hòa vốn, tồn kho.
- □ Đối chiếu tiền sàn chuyển về hàng tháng.
- □ Xác thực đa yếu tố và phân quyền tài khoản shop.
- □ Lưu chứng từ nguồn hàng.

**Chiến lược**
- □ Kịch bản phí +3 điểm % và khóa kênh 2 tuần.
- □ Không kênh nào chiếm quá mức chấp nhận của lợi nhuận.
- □ Website riêng chỉ khi đạt ngưỡng đơn lặp.
- □ Nếu muốn làm nền tảng: đã trả lời 5 câu sàng lọc ở mục 4.3.

### Bảng công thức tổng hợp

| Chỉ số | Công thức |
|--------|-----------|
| CM mỗi đơn đặt | $(1-r)(P-F-T-C-K) - rL - A$ |
| ROAS hòa vốn | $(1-r)P / CM_{\text{trước quảng cáo}}$ |
| Take rate | Doanh thu sàn / GMV |
| Đơn hòa vốn | Chi phí cố định / CM bình quân |
| LTV theo đơn | $CM_{mới} + q \cdot CM_{lặp}$ |
| Vốn lưu động | Giá vốn ngày × (ngày tồn + ngày chờ tiền) |
| CAGR | $(V_{cuối}/V_{đầu})^{1/n} - 1$ |

### Khung quyết định một trang

```
CM âm?  --> sửa giá/chi phí hoặc bỏ SKU. KHÔNG tăng quảng cáo.
CM dương, một kênh >60% lãi? --> mở kênh thứ hai.
CM dương, khách quay lại cao? --> đầu tư kênh sở hữu.
Muốn làm sàn? --> qua 5 câu sàng lọc trước khi viết dòng code nào.
```

---

*Tài liệu tham khảo: Rochet, J.-C. & Tirole, J. (2003), "Platform Competition in Two-Sided Markets", JEEA 1(4) ([bản PDF](https://publications.ut-capitole.fr/id/eprint/1019/1/platform.pdf)); Katz, M. & Shapiro, C. (1985), "Network Externalities, Competition, and Compatibility"; Parker, G., Van Alstyne, M. & Choudary, S. (2016), Platform Revolution; Cusumano, M., Gawer, A. & Yoffie, D. (2019), The Business of Platforms và [tóm tắt MIT Sloan](https://mitsloan.mit.edu/ideas-made-to-matter/digital-platforms-high-valuations-high-risk-failure) (diễn giải bằng lời người viết, cần đối chiếu sách gốc); Sea Limited, công bố kết quả [2022](https://www.businesswire.com/news/home/20230306005889/en), [2025](https://www.businesswire.com/news/home/20260302039769/en), [quý III/2026](https://www.nasdaq.com/press-release/sea-limited-reports-third-quarter-2026-results-2026-11-10); [Wikipedia: Webvan](https://en.wikipedia.org/wiki/Webvan); [Coolmate 101](https://www.coolmate.me/lp/coolmate-101) và CafeF (14/12/2026); Metric, báo cáo quý III/2026 (qua metric.vn, Vietstock 12/11/2026); Tuổi Trẻ, VCCI về phí sàn 2026; Luật 122/2025/QH15, NĐ 248/2026/NĐ-CP, NĐ 117/2025/NĐ-CP, NĐ 68/2026 và 141/2026/NĐ-CP, Luật 91/2025/QH15, NĐ 356/2025/NĐ-CP, Luật 19/2023/QH15 (cần đối chiếu văn bản hiện hành). Tra cứu ngày 25/12/2026.*
