# 11. Quản trị Rủi ro và Khả năng phục hồi Chuỗi cung ứng (Supply Chain Risk & Resilience)

> **Mục tiêu**: Biết cách tìm ra mắt xích có thể làm doanh nghiệp "đứt", đo được chịu nổi bao lâu (TTS) và cần bao lâu để phục hồi (TTR), rồi chọn biện pháp bảo vệ có chi phí hợp lý, kể cả khi không ai biết xác suất sự cố là bao nhiêu.

*Thông tin thời sự, tiêu chuẩn và sự kiện cập nhật đến tháng 12/2026. Quy định pháp lý cần đối chiếu văn bản hiện hành; tài liệu không phải tư vấn pháp lý, bảo hiểm hay đầu tư.*

## MỤC LỤC

1. [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
2. [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
3. [III. Case Studies thực tế](#iii-case-studies-thực-tế)
4. [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
5. [V. Tools & Templates](#v-tools--templates)
6. [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
7. [PHỤ LỤC: Checklist](#phụ-lục-checklist-rủi-ro-và-phục-hồi-chuỗi-cung-ứng-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề cần giải quyết

Một chuỗi cung ứng được tối ưu cho ngày bình thường thường mỏng: tồn kho ít, mỗi linh kiện một nhà cung cấp tốt nhất, một kho lớn thay vì ba kho nhỏ. Mỗi quyết định đó đều hợp lý khi nhìn riêng và đều làm giảm chi phí. Cộng lại, chúng tạo ra những điểm mà chỉ một sự cố là cả dòng hàng dừng.

Khó ở chỗ phần tiết kiệm hiện ra hàng tháng trên báo cáo, còn rủi ro thì không hiện ra cho đến ngày nó xảy ra. Quản trị rủi ro chuỗi cung ứng (Supply Chain Risk Management - SCRM) là cách đưa phần vô hình đó lên bàn để so với phần tiết kiệm.

Nghiên cứu của Hendricks và Singhal trên hơn 800 thông báo gián đoạn (1989-2000) cho thấy nhóm doanh nghiệp này có lợi suất cổ phiếu bất thường thấp hơn chuẩn so sánh khoảng 33-40% trong giai đoạn ba năm quanh sự kiện ([bản thảo nghiên cứu](https://questrompublish.bu.edu/ren/Seminar/Vinod%20Singhal/hendricks-singhal%20glitches%20long-term%20stock1.pdf)). Đây là tương quan trên doanh nghiệp niêm yết Mỹ, không phải con số áp thẳng cho SME Việt Nam. Khảo sát của McKinsey (2020) nêu doanh nghiệp ước tính cứ khoảng 3,7 năm lại gặp một gián đoạn kéo dài từ một tháng trở lên ([McKinsey](https://www.mckinsey.com/capabilities/operations/our-insights/risk-resilience-and-rebalancing-in-global-value-chains)); đó là cảm nhận của người trả lời khảo sát, không phải tần suất đo được.

### 1.2. Bốn khái niệm dễ lẫn

| Khái niệm | Câu hỏi nó trả lời | Ví dụ |
|---|---|---|
| Rủi ro (Risk) | Điều gì có thể xảy ra, khả năng và hậu quả? | Cháy kho nguyên liệu |
| Dễ tổn thương (Vulnerability) | Cấu trúc nào khiến hậu quả lớn? | Chỉ một kho, một khuôn |
| Vững chắc (Robustness) | Chịu cú sốc mà vẫn chạy được không? | Tồn kho đủ bù thời gian đứt nguồn |
| Phục hồi (Resilience) | Sau khi gãy, trở lại nhanh đến đâu, có thích nghi không? | Chuyển sang xưởng thay thế trong 3 tuần |

Christopher và Peck (2004) định nghĩa khả năng phục hồi theo hướng này: năng lực trở lại trạng thái ban đầu hoặc chuyển sang trạng thái mới tốt hơn sau khi bị xáo trộn.

**Rủi ro và bất định**: Frank Knight (1921) phân biệt *rủi ro* (ước lượng được xác suất) với *bất định* (không ước lượng được). Hỏng xe giao hàng là rủi ro, có thống kê. Đóng cửa eo biển do xung đột gần với bất định. Hai loại cần công cụ khác nhau: loại đầu dùng giá trị kỳ vọng, loại sau dùng kịch bản và thời gian chịu đựng (mục 2.3).

### 1.3. Nguồn gốc các khung chính

| Năm | Tác giả | Đóng góp | Giới hạn |
|---|---|---|---|
| 2003 | Bruneau và cộng sự | "Tam giác phục hồi" (ban đầu cho kỹ thuật động đất) | Cần đo được mức hiệu năng theo thời gian |
| 2004 | Chopra, Sodhi | Phân loại rủi ro chuỗi cung ứng; giảm rủi ro này có thể làm tăng rủi ro khác | Định tính |
| 2005 | Sheffi, Rice | Dự phòng (redundancy) đối lập với linh hoạt (flexibility) | Dựa nhiều vào case |
| 2006 | Tang | Tổng quan các mô hình định lượng SCRM | Mô hình thường giả định biết xác suất |
| 2014 | Simchi-Levi, Schmidt, Wei | TTR, Risk Exposure Index: đo tác động trước, hỏi xác suất sau | Cần dữ liệu TTR đáng tin từ nhà cung cấp |
| 2014 | Ivanov, Sokolov, Dolgui | "Hiệu ứng gợn sóng" (ripple effect): gián đoạn lan qua nhiều tầng | Mô hình phức tạp, khó cho SME |

### 1.4. Bằng chứng và phê bình

- Đầu tư cho phục hồi được nhiều nghiên cứu khảo sát gắn với hiệu quả tốt hơn, nhưng phần lớn dùng câu trả lời tự đánh giá và dữ liệu một thời điểm, nên khó kết luận nhân quả. Khi soạn bài này chưa tìm được nghiên cứu tái lập có hệ thống; hãy coi mọi con số "resilience làm tăng X% lợi nhuận" là chưa chắc chắn.
- "Đầu tư phòng ngừa" khó được ghi công: sự cố không xảy ra thì không ai thấy lợi ích. Vì vậy cần quyết định bằng tiêu chí đặt trước, không chờ cảm giác sau khủng hoảng (cảm giác này thường dẫn đến tích trữ quá mức và góp phần vào [hiệu ứng bullwhip](./09-bullwhip-effect.md)).
- Tinh gọn (lean) không tự động gây mong manh. Vấn đề là tinh gọn đồng loạt, không phân biệt mắt xích nào phục hồi nhanh và mắt xích nào phục hồi chậm.

### 1.5. Bảy hiểu lầm cần sửa

| Hiểu lầm | Thực tế |
|---|---|
| "Tồn kho an toàn bảo vệ khỏi đứt gãy" | Tồn kho an toàn tính cho biến động thường ngày của cầu và lead time (xem [bài 10](./10-inventory-optimization.md)), không cho việc mất nguồn 10 tuần |
| "Có hai nhà cung cấp là an toàn" | Hai nhà cung cấp cùng vùng, cùng nguyên liệu gốc có thể dừng cùng lúc (mục 2.4.3) |
| "Ma trận 5×5 cho biết ưu tiên" | Ma trận có thể xếp ngược thứ tự (mục 2.2.2) |
| "Chi nhiều tiền với NCC nào thì NCC đó rủi ro nhất" | Một chi tiết rẻ nhưng không thay được có thể dừng cả dòng sản phẩm |
| "Bảo hiểm gián đoạn kinh doanh sẽ trả" | Thường cần thiệt hại vật chất được bảo hiểm, có thời gian chờ, có mức khấu trừ; đọc kỹ đơn |
| "Đã viết BCP là xong" | Kế hoạch chưa diễn tập thì chưa biết nó có chạy không |
| "Doanh nghiệp đã hoạt động lại = đã phục hồi" | Mở cửa lại khác với đạt lại công suất (xem case bão Yagi) |

---

## II. Chi tiết từng thành phần

### 2.1. Vòng quản trị rủi ro

```
  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
  │ 1. Vẽ bản│───►│ 2. Nhận  │───►│ 3. Đo tác│───►│ 4. Chọn  │
  │ đồ chuỗi │    │ diện     │    │ động     │    │ biện pháp│
  └──────────┘    └──────────┘    │ TTR/TTS  │    └────┬─────┘
       ▲                          └──────────┘         │
       │          ┌──────────┐    ┌──────────┐         ▼
       └──────────│ 7. Rà    │◄───│ 6. Ứng   │◄───┌──────────┐
                  │ soát, học│    │ phó      │    │ 5. BCP,  │
                  └──────────┘    └──────────┘    │ diễn tập │
                                                  └──────────┘
```

Khung quản trị rủi ro tổng quát là **ISO 31000:2018** (ủy ban kỹ thuật ISO đang rà soát, bản sau dự kiến khoảng 2027). Quản lý liên tục kinh doanh theo **ISO 22301:2019** và bản sửa đổi 1:2024; bản ISO 22301 mới đang trong quá trình soạn thảo, hãy kiểm tra trạng thái trước khi xin chứng nhận ([ISO/TC 292](https://www.iso.org/committee/629121.html)). SME không cần chứng nhận để dùng logic của hai tiêu chuẩn này.

### 2.2. Nhận diện và chấm điểm rủi ro

#### 2.2.1. Bản đồ chuỗi và sáu nhóm rủi ro

Bắt đầu từ sản phẩm mang lại nhiều lãi gộp nhất, truy ngược: thành phẩm → linh kiện → nhà cung cấp cấp 1 → nguyên liệu gốc (cấp 2, 3) → tuyến vận chuyển → hệ thống thông tin. Ở mỗi nút hỏi: "nếu mất nút này ngày mai thì sao?".

| Nhóm | Ví dụ | Dấu hiệu sớm |
|---|---|---|
| Nguồn cung | NCC phá sản, cháy, hết nguyên liệu gốc | Giao trễ tăng, đòi tạm ứng |
| Vận hành nội bộ | Hỏng máy chính, mất điện, thiếu người then chốt | Bảo trì bị hoãn |
| Logistics | Cảng tắc, điểm nghẽn hàng hải, đổi đối tác kho vận | Cước giao ngay tăng nhanh |
| Cầu | Đột biến, mất khách lớn | Một khách chiếm trên 30% doanh thu |
| Môi trường, chính sách | Bão lũ, thuế quan, cấm xuất khẩu nguyên liệu | Cảnh báo mùa vụ, dự thảo văn bản |
| Số và tài chính | Mã độc, mất dữ liệu, đứt dòng tiền của mình hoặc đối tác | Không thử khôi phục bản sao lưu |

Với rủi ro địa chính trị, tỷ giá, quốc gia, xem [chuỗi cung ứng toàn cầu](../15-international-business/07-global-supply-chain.md) và [phân tích rủi ro quốc gia](../15-international-business/06-country-risk-analysis.md). Ví dụ đang diễn ra cuối 2026: giao thông qua eo Hormuz vẫn thấp hơn nhiều so với trước xung đột và các hãng tàu còn thận trọng với Biển Đỏ ([Seatrade](https://www.seatrade-maritime.com/regulations/geopolitics-shipping-and-trade-2026-in-review)); tình hình đổi theo tuần.

#### 2.2.2. Ma trận xác suất × tác động: hữu ích và nguy hiểm

Ma trận $R = P \times I$ (thang 1-5) đã giới thiệu ở [bài SCM nền tảng](../6-operations-management/03-supply-chain-management.md). Nó tốt để mở đầu thảo luận. Tony Cox (*Risk Analysis*, 2008) chỉ ra hai nhược điểm: độ phân giải kém (rủi ro rất khác nhau rơi vào cùng một ô) và đôi khi xếp rủi ro nhỏ hơn cao hơn rủi ro lớn hơn ([tóm tắt bài báo](https://econpapers.repec.org/RePEc:wly:riskan:v:28:y:2008:i:2:p:497-512)).

Ví dụ (giả định minh họa). Thang P: 1 là dưới 5%/năm, 5 là trên 50%. Thang I: 2 là 50-500 triệu, 5 là trên 10 tỷ.

| Rủi ro | p/năm | Thiệt hại | Điểm ma trận | Tổn thất kỳ vọng $p \times L$ |
|---|---|---|---|---|
| X: cháy kho duy nhất | 2% | 20 tỷ | 1 × 5 = **5** | **400 triệu** |
| Y: xe giao hàng trễ | 60% | 50 triệu | 5 × 2 = **10** | **30 triệu** |

Ma trận bảo ưu tiên Y, trong khi X lớn hơn hơn 13 lần về kỳ vọng và có thể làm công ty phá sản. Lý do: điểm 1-5 chỉ là thứ bậc (ordinal), nhân hai thứ bậc không cho ra một đại lượng có nghĩa. Cùng logic này, FMEA đã chuyển từ chỉ số RPN sang bảng "mức ưu tiên hành động" trong sổ tay AIAG-VDA 2019.

**Quy tắc thực hành**:
1. Ghi tác động bằng tiền hoặc bằng tuần dừng, không chỉ bằng điểm.
2. Xét riêng mọi rủi ro có thiệt hại vượt khả năng chịu đựng tiền mặt, dù xác suất thấp.
3. Ghi xác suất dạng khoảng (ví dụ 2-8%) và thử quyết định ở cả hai đầu.

### 2.3. TTR, TTS và chỉ số phơi nhiễm

#### 2.3.1. Vì sao đổi câu hỏi

Với sự kiện hiếm, không ai có đủ dữ liệu để ước lượng xác suất. Nhưng gần như mọi doanh nghiệp đều ước lượng được: *nếu* nút này mất, bao lâu mới phục hồi, và trong lúc đó ta trụ được bao lâu. Nguyên nhân (cháy, lũ, phá sản) ít quan trọng hơn hậu quả, vì biện pháp ứng phó thường giống nhau.

- **TTR (Time To Recover)**: thời gian để nút bị hỏng trở lại đủ công suất, hoặc để nguồn thay thế đạt đủ công suất.
- **TTS (Time To Survive)**: thời gian chuỗi vẫn đáp ứng được cầu khi nút đó mất.
- **PI (Performance Impact)**: thiệt hại (lãi góp mất và phạt) trong khoảng hở.
- **REI (Risk Exposure Index)**: PI của một nút chia cho PI lớn nhất, giá trị từ 0 đến 1.

$$\text{Gap} = \max(0,\ TTR - TTS)$$

$$PI = m \times s \times \text{Gap} + C_{phạt}, \qquad REI_i = \frac{PI_i}{\max_j PI_j}$$

($m$: lãi góp mỗi tuần; $s$: tỷ lệ doanh thu phụ thuộc vào nút; $C_{phạt}$: chi phí một lần khi thiếu hàng.)

Công thức trên là bản đơn giản cho một sản phẩm. Bản gốc giải bài toán tối ưu phân bổ năng lực và tồn kho còn lại cho nhiều sản phẩm.

#### 2.3.2. TTS tính thế nào

$$TTS = \frac{I}{d \times (1 - a)}$$

$I$: tồn kho dùng được ở mọi vị trí (thô, dở dang, thành phẩm, đang đi đường mà không bị ảnh hưởng); $d$: cầu mỗi tuần; $a$: tỷ lệ cầu được nguồn khác đáp ứng ngay (nếu $a \ge 1$ thì không bị đứt).

Ví dụ: $I = 400$ đơn vị, $d = 100$/tuần, nguồn phụ gánh ngay 30% thì $TTS = 400 / (100 \times 0,7) \approx 5,7$ tuần, thay vì 4 tuần nếu không có nguồn phụ.

**Lưu ý**: TTR do nhà cung cấp tự khai thường lạc quan. Hỏi theo kịch bản cụ thể ("khuôn bị cháy thì làm khuôn mới mất bao lâu, ai làm?") và đối chiếu lịch sử.

#### 2.3.3. Phân biệt với thuật ngữ BCP

| Thuật ngữ | Ý nghĩa |
|---|---|
| BIA (Business Impact Analysis) | Phân tích hoạt động nào dừng bao lâu thì gây hại bao nhiêu |
| MTPD (Maximum Tolerable Period of Disruption) | Dừng tối đa bao lâu trước khi thiệt hại không chấp nhận được |
| RTO (Recovery Time Objective) | Mục tiêu thời gian khôi phục do ta đặt, phải ngắn hơn MTPD |
| RPO (Recovery Point Objective) | Chấp nhận mất dữ liệu tối đa bao lâu |
| TTR | Thời gian khôi phục thực tế ước lượng được, có thể dài hơn RTO |

Nếu TTR ước lượng dài hơn RTO thì RTO mới chỉ là mong muốn.

### 2.4. Các đòn bẩy phục hồi

#### 2.4.1. Dự phòng và linh hoạt

| Đòn bẩy | Cách làm | Tăng TTS hay giảm TTR | Chi phí chính | Bẫy |
|---|---|---|---|---|
| Tồn kho đệm chiến lược | Trữ riêng linh kiện khó thay | Tăng TTS | Vốn, kho, hao hụt | Dùng lẫn vào tồn thường rồi hết lúc cần |
| Công suất dự phòng | Ca thêm, thỏa thuận gia công | Cả hai | Phí giữ chỗ | Đối tác bán chỗ cho người khác khi khủng hoảng toàn ngành |
| Đa nguồn | Duyệt trước NCC thứ hai, đặt đều một phần | Giảm TTR | Khuôn, đánh giá, mất chiết khấu | NCC thứ hai "trên giấy" |
| Thiết kế linh hoạt | Linh kiện tiêu chuẩn, công thức thay thế | Giảm TTR | Thiết kế lại, kiểm nghiệm | Khách không chấp nhận |
| Tầm nhìn (visibility) | Bản đồ cấp 2-3, cảnh báo sớm | Kéo dài thời gian phản ứng | Công thu thập | Dữ liệu cũ |
| Tài chính | Quỹ tiền mặt, hạn mức tín dụng, bảo hiểm | Chịu được thiệt hại | Phí, chi phí cơ hội | Hạn mức bị cắt khi cần |

Sheffi và Rice (2005) cho rằng linh hoạt thường là cách tăng phục hồi hiệu quả hơn, vì dự phòng chỉ tốn tiền cho đến khi có sự cố, còn linh hoạt còn giúp xử lý biến động hàng ngày.

#### 2.4.2. Đơn nguồn hay đa nguồn

Cách chọn chiến lược nguồn theo ma trận Kraljic và TCO nằm ở [bài 02](./02-procurement-and-sourcing.md) và [bài 05](./05-supplier-relationship-management.md). Góc nhìn rủi ro bổ sung ba câu hỏi:

1. Nếu NCC này mất, TTR là bao nhiêu? Ngắn hơn TTS thì đơn nguồn có thể chấp nhận.
2. Nguồn thứ hai có chung nguyên nhân hỏng không (cùng khu công nghiệp, cùng nhà máy nguyên liệu, cùng cảng)?
3. Khi khủng hoảng, NCC sẽ ưu tiên ai? Quan hệ sâu với một nguồn đôi khi đáng giá hơn hợp đồng mỏng với hai nguồn.

#### 2.4.3. Rủi ro tương quan: hai nguồn chưa chắc là hai lớp bảo vệ

Nếu mỗi NCC có xác suất gián đoạn $p$ và hai bên độc lập, xác suất cả hai cùng mất là $p^2$. Thực tế có phần nguyên nhân chung $\beta$ (mô hình beta-factor, mượn từ kỹ thuật độ tin cậy):

$$P(\text{cả hai mất}) \approx p\beta + \big(p(1-\beta)\big)^2$$

Với $p = 10\%$ (giả định minh họa):

| $\beta$ (phần nguyên nhân chung) | P(cả hai mất) | Tốt hơn đơn nguồn bao nhiêu lần |
|---|---|---|
| 0 (hoàn toàn độc lập) | 1,00% | 10,0 |
| 0,1 | 1,81% | 5,5 |
| 0,3 | 3,49% | 2,9 |
| 0,7 (cùng khu công nghiệp ngập) | 7,09% | 1,4 |

Trả phí cho nguồn thứ hai mà $\beta$ cao thì gần như không mua được gì. Phải đa dạng theo *nguyên nhân hỏng*, không chỉ theo tên pháp nhân.

### 2.5. Tam giác phục hồi

Bruneau và cộng sự đo "độ mất phục hồi" bằng diện tích giữa mức hiệu năng bình thường (100%) và mức thực tế theo thời gian.

```
Hiệu năng (%)
100 ─────┐                         ┌────────
         │                     ╱
         │                 ╱       diện tích trống = tổn thất
 40      └────────────╱
         │◄ đáy ►│◄── phục hồi ──►│
      sự cố                           thời gian
```

Hai phương án (giả định minh họa), tính trên nền 12 tuần:

| Phương án | Mức sụt | Đáy kéo dài | Phục hồi tuyến tính | Diện tích (điểm % × tuần) | Sản lượng mất trên 12 tuần |
|---|---|---|---|---|---|
| A: không chuẩn bị | 60 điểm | 2 tuần | 8 tuần | 60×2 + 60×8/2 = **360** | 30% |
| B: có đệm và BCP | 30 điểm | 4 tuần | 4 tuần | 30×4 + 30×4/2 = **180** | 15% |

Ba cách thu nhỏ diện tích: giảm độ sâu (đệm), rút ngắn đáy (phản ứng nhanh), dốc đường phục hồi (nguồn thay thế đã duyệt). Sheffi mô tả thêm giai đoạn trước sự cố (cảnh báo) và tác động dài hạn (mất khách không quay lại), là phần tam giác đơn giản bỏ sót.

### 2.6. Quyết định chi tiền: kỳ vọng, rồi đến sống còn

Một biện pháp đáng làm theo giá trị kỳ vọng khi:

$$C < p \times (L_0 - L_1) \quad \Longleftrightarrow \quad p > p^* = \frac{C}{L_0 - L_1}$$

$C$: chi phí hằng năm của biện pháp; $L_0, L_1$: thiệt hại mỗi lần sự cố trước và sau; $p^*$: **xác suất hòa vốn**.

Lợi ích của $p^*$: không cần biết chính xác $p$, chỉ cần trả lời "tôi tin xác suất cao hơn hay thấp hơn $p^*$?".

Nhưng giá trị kỳ vọng giả định doanh nghiệp chơi trò này nhiều lần. SME chỉ cần thua một lần lớn là dừng cuộc chơi. Vì vậy thêm **ràng buộc sống còn**:

$$P(\text{thiệt hại năm} > \text{vốn chịu lỗ}) \le \alpha$$

$\alpha$ do chủ doanh nghiệp đặt (ví dụ 1%/năm). "Vốn chịu lỗ" là tiền mặt cộng hạn mức chắc chắn rút được, trừ chi phí cố định phải trả trong thời gian đứt. Case SME ở mục III cho thấy hai tiêu chí có thể chọn khác nhau.

### 2.7. Kế hoạch liên tục kinh doanh (BCP)

BCP (Business Continuity Plan) trả lời: ai làm gì trong giờ đầu, ngày đầu, tuần đầu. Cấu trúc tối thiểu 2-4 trang cho mỗi kịch bản hậu quả:

| Phần | Nội dung |
|---|---|
| Điều kiện kích hoạt | Ngưỡng cụ thể: "NCC chai báo ngừng trên 5 ngày" |
| Người chỉ huy và người thay | Tên, số điện thoại, quyền chi tối đa |
| 24 giờ đầu | An toàn con người, kiểm tồn, đóng băng phân bổ hàng |
| 7 ngày đầu | Kích hoạt nguồn phụ, thông báo khách, xếp hạng đơn |
| Quy tắc phân bổ hàng khan | Theo lãi góp, hợp đồng, quan hệ; quyết trước để khỏi tranh cãi |
| Truyền thông | Mẫu thư khách, NCC, nhân viên |
| Điều kiện kết thúc | Khi nào trở về vận hành thường |

Nên viết theo **hậu quả** (mất xưởng, mất nguồn chính, mất hệ thống, mất người) thay vì theo nguyên nhân, vì nguyên nhân là vô hạn còn hậu quả chỉ có vài loại.

**Diễn tập**: tối thiểu mỗi năm một lần diễn tập bàn (tabletop) 90 phút: đưa tình huống, để nhóm trả lời, ghi lại điểm không ai biết làm. Thử khôi phục dữ liệu từ bản sao lưu ít nhất mỗi quý (xem [an ninh mạng](../13-technology-and-digital-transformation/05-cybersecurity.md)).

### 2.8. Kịch bản

Phương pháp xây kịch bản đầy đủ ở [Scenario Planning](../1-strategic-management/07-scenario-planning.md). Áp dụng cho chuỗi cung ứng: chọn 3-4 kịch bản theo hậu quả và chạy cùng một bảng số qua từng kịch bản.

| Kịch bản (giả định) | Thời gian | Cầu | Nguồn chính | Cước | Câu hỏi quyết định |
|---|---|---|---|---|---|
| Cơ sở | 52 tuần | 100% | 100% | 1,0× | Kế hoạch năm |
| Đứt nguồn ngắn | 3 tuần | 100% | 0% | 1,0× | Đệm có đủ không? |
| Đứt nguồn dài | 12 tuần | 100% | 0% | 1,5× | Nguồn phụ lên công suất kịp không? |
| Sốc kép | 12 tuần | 70% | 50% | 2,0× | Tiền mặt còn mấy tuần? |

Kịch bản không dự báo. Nó dùng để tìm quyết định vẫn ổn ở nhiều tương lai.

### 2.9. Hợp đồng và bảo hiểm

- **Bất khả kháng**: Bộ luật Dân sự 2015 định nghĩa sự kiện bất khả kháng ở khoản 1 Điều 156 (khách quan, không lường trước được, không khắc phục được dù đã áp dụng mọi biện pháp cần thiết và khả năng cho phép). Luật Thương mại 2005 quy định miễn trách nhiệm (Điều 294) và nghĩa vụ thông báo (Điều 295). *Cần đối chiếu văn bản hiện hành*. Mất nhà cung cấp của mình chưa chắc được coi là bất khả kháng; hợp đồng nên liệt kê rõ. Xem [luật hợp đồng](../9-business-law-and-ethics/01-contract-law.md).
- **Điều khoản nên có với NCC trọng yếu**: thông báo sự cố trong 24-48 giờ; công bố địa điểm sản xuất và NCC cấp 2 trọng yếu; quyền giữ/chuyển khuôn; phân bổ công bằng khi thiếu; kế hoạch liên tục được kiểm tra.
- **Bảo hiểm gián đoạn kinh doanh** (BI) và **gián đoạn phụ thuộc** (Contingent BI, khi NCC hoặc khách bị thiệt hại): hỏi môi giới về điều kiện kích hoạt, thời gian chờ, giới hạn, loại trừ (lũ, mạng, dịch bệnh). Bảo hiểm trả tiền, không trả lại khách hàng đã mất.

---

## III. Case Studies thực tế

### 1. Case Study Thành công (phương pháp): Ford và chỉ số phơi nhiễm rủi ro

#### Bối cảnh

Ford có mạng cung ứng rất rộng: bài báo mô tả khoảng 1.400 công ty cung cấp cấp 1 với khoảng 4.400 địa điểm sản xuất. Đánh giá rủi ro kiểu truyền thống cho từng địa điểm được ước tính mất hai đến ba năm, và vẫn phải đoán xác suất của những sự kiện gần như không đoán được.

#### Sự kiện đã công bố

- Simchi-Levi (MIT) và cộng sự, trong đó có người của Ford, công bố "Identifying Risks and Mitigating Disruptions in the Automotive Supply Chain" trên *Interfaces* 45(5), 2015, dựa trên dự án hợp tác ba năm ([DSpace MIT](https://dspace.mit.edu/handle/1721.1/101782), [INFORMS](https://doi.org/10.1287/inte.2015.0804)).
- Mô hình dùng TTR của từng nút, tính tác động và REI; hoãn câu hỏi xác suất cho đến khi biết hậu quả.
- Bài này chỉ dựa trên tóm lược; con số chi tiết về kết quả của Ford (số NCC ưu tiên, mức tiết kiệm) không được nêu lại vì chưa đọc toàn văn.

#### Phân tích từng bước (số liệu giả định minh họa, không phải của Ford)

Một hãng lắp ráp có lãi góp 100 tỷ đồng/tuần, ba nút:

| Nút | Chi mua/năm | Tỷ lệ doanh thu phụ thuộc $s$ | TTR | TTS | Gap | PI (tỷ) | REI |
|---|---|---|---|---|---|---|---|
| Thân ghế (NCC lớn, nhiều khuôn) | 800 tỷ | 0,4 | 6 | 3 | 3 | 100×0,4×3 = **120** | 0,19 |
| Đầu nối nhựa đặc chủng | 4 tỷ | 0,8 | 10 | 2 | 8 | 100×0,8×8 = **640** | 1,00 |
| Thép tấm (nhiều nguồn) | 1.500 tỷ | 1,0 | 3 | 4 | 0 | **0** | 0 |

Bước 1: nếu xếp theo chi mua, thép và ghế đứng đầu. Bước 2: xếp theo PI, đầu nối 4 tỷ/năm đứng đầu. Bước 3: tiền phòng ngừa nên đổ vào đầu nối (trữ thêm vài tuần, duyệt khuôn thứ hai); với chi mua 4 tỷ, trữ thêm 8 tuần chỉ tốn khoảng 615 triệu vốn (4 tỷ × 8/52).

#### Diễn giải

Phân tích theo chi tiêu (spend analysis) và phân tích theo phơi nhiễm trả lời hai câu hỏi khác nhau. Đội mua hàng quen tối ưu nơi nhiều tiền, nên nút rẻ nhưng khó thay hay bị bỏ quên. "Thành công" ở đây là một phương pháp được một doanh nghiệp lớn dùng và được bình duyệt; nó không chứng minh đã tránh được một sự cố cụ thể nào.

#### Bài học và hành động

1. Lập danh sách linh kiện chỉ có một nguồn, bất kể giá trị mua.
2. Hỏi TTR từng nguồn theo kịch bản cụ thể.
3. Tính lại khi đổi sản phẩm, đổi NCC, ít nhất mỗi năm.

### 2. Case Study Thất bại: Western Digital và lũ Thái Lan 2011

#### Bối cảnh

Western Digital (WD), nhà sản xuất ổ cứng, tập trung nhiều sản xuất tại Thái Lan, gồm cả nhà máy đầu đọc (slider) cung cấp phần lớn đáng kể nhu cầu đầu từ của hãng. Tháng 10/2011, lũ lớn làm ngập các khu công nghiệp quanh Bangkok, nơi có cả WD lẫn nhiều nhà cung cấp linh kiện.

#### Sự kiện đã công bố

- WD dừng toàn bộ sản xuất tại Thái Lan trong tuần bắt đầu 10/10/2011; thiếu cả slider nội bộ lẫn linh kiện từ NCC trong các khu công nghiệp bị ngập hoặc phải đóng phòng ngừa ([10-Q](https://www.sec.gov/Archives/edgar/data/106040/000119312512220791/d326803d10q.htm)).
- Quý kết thúc 30/12/2011: giao 28,5 triệu ổ (cùng kỳ năm trước 52,2 triệu), doanh thu 1.995 triệu USD (cùng kỳ 2.475 triệu), chi phí liên quan lũ 199 triệu USD gồm 109 triệu giảm giá trị tài sản, 39 triệu phục hồi, 28 triệu hàng tồn hỏng, 23 triệu lương duy trì ([10-Q](https://www.sec.gov/Archives/edgar/data/0000106040/000119312512026854/d275388d10q.htm)).
- Giá bán bình quân 69 USD/ổ (cùng kỳ 47 USD), biên lãi gộp 32,5% (cùng kỳ 19,2%), do giá toàn ngành tăng.
- Một tòa nhà ở Bang Pa-In chạy lại ngày 30/11/2011 sau thời gian dài ngập ([StorageReview](https://www.storagereview.com/news/western-digital-offers-update-on-thailand-factory-recovery-efforts-and-market-effects)). WD sau đó mở rộng năng lực slider sang Malaysia.
- WD có bảo hiểm tài sản và gián đoạn kinh doanh; đến quý tháng 3/2012 mới ghi nhận 21 triệu USD thu hồi và bồi hoàn.

#### Phân tích từng bước

**Bước 1 - Quy mô**: lượng giao giảm $(52{,}2 - 28{,}5)/52{,}2 = 45\%$; doanh thu chỉ giảm $(2475 - 1995)/2475 = 19\%$.

**Bước 2 - Vì sao chênh**: giá bán tăng $69/47 - 1 = 47\%$. Khi cả ngành thiếu, giá tăng bù một phần. Đây là may mắn của sốc toàn ngành; nếu chỉ mình WD bị, khách chuyển sang đối thủ và giá không tăng.

**Bước 3 - Cấu trúc**: nhà máy của mình và nhà cung cấp cùng một vùng ngập, tức $\beta$ cao (mục 2.4.3). Tích hợp dọc (tự làm slider) không tự giảm rủi ro nếu đặt cùng địa bàn.

**Bước 4 - Bảo hiểm**: tiền bảo hiểm đến sau nhiều quý; dòng tiền giai đoạn đầu phải tự chịu.

#### Diễn giải

WD có quy mô tài chính để vượt qua. Một SME mất 45% sản lượng trong một quý, chi thêm khoản lớn cho phục hồi và chờ bảo hiểm có thể không còn tồn tại đến khi nhận tiền.

#### Bài học và hành động

- Đánh giá rủi ro theo **cụm địa lý**, gồm cả NCC cấp 2.
- Khi chọn địa điểm, hỏi bản đồ ngập và lịch sử ngập, không chỉ giá thuê đất.
- Lập kế hoạch dòng tiền với giả định bảo hiểm trả muộn.

### 3. Case Study Thất bại: Maersk và mã độc NotPetya (2017)

#### Bối cảnh

Maersk là tập đoàn vận tải biển và cảng lớn. Tháng 6/2017, mã độc NotPetya lan nhanh qua nhiều công ty trên thế giới, trong đó có Maersk, làm gián đoạn đặt chỗ và vận hành nhiều cảng.

#### Sự kiện đã công bố

- Maersk ước tính thiệt hại 200-300 triệu USD ([The Register, 08/2017](https://www.theregister.co.uk/2017/08/16/notpetya_ransomware_attack_cost_us_300m_says_shipping_giant_maersk)).
- Chủ tịch Maersk cho biết đã cài lại khoảng 4.000 máy chủ, 45.000 máy tính và 2.500 ứng dụng trong khoảng mười ngày ([The Register, 01/2018](https://www.theregister.com/2018/01/25/after_notpetya_maersk_replaced_everything)).
- Lãnh đạo an ninh thông tin sau này nói cả hệ thống Active Directory chính và dự phòng đều bị hạ ([Dark Reading](https://www.darkreading.com/cyber-risk/maersk-ciso-says-notpeyta-devastated-several-unnamed-us-firms)).
- Giai thoại phổ biến (phóng sự của Andy Greenberg trên Wired, 2018; chưa tự kiểm chứng trong lần soạn này): một máy chủ miền ở Ghana đang mất điện nên còn nguyên và trở thành nguồn khôi phục.

#### Phân tích từng bước

**Bước 1 - TTR**: khoảng mười ngày dựng lại hạ tầng lõi, tức trung bình khoảng 4.500 máy tính mỗi ngày. Đây là tốc độ phi thường và nhiều doanh nghiệp không có nguồn lực tương tự.

**Bước 2 - TTS**: với đặt chỗ, điều độ cảng và chứng từ số, TTS tính bằng giờ. Quy trình thủ công chỉ gánh được một phần.

**Bước 3 - Cấu trúc lỗi**: bản chính và dự phòng cùng nối một mạng nên cùng chết. Đó là $\beta$ gần 1: dự phòng chống hỏng phần cứng nhưng không chống mã độc lan truyền.

**Bước 4 - Chi phí**: 250 triệu USD (giữa khoảng công bố) chia 10 ngày là khoảng 25 triệu USD/ngày. Con số này gồm nhiều khoản và kéo dài hơn 10 ngày, nên chỉ để cảm nhận cỡ độ lớn.

#### Diễn giải

Hệ thống thông tin là một "nhà cung cấp" đơn nguồn của mọi dòng hàng. Nhiều sổ rủi ro chuỗi cung ứng bỏ qua nó vì coi là việc của phòng IT.

#### Bài học và hành động

1. Giữ ít nhất một bản sao lưu **ngoại tuyến hoặc bất biến** (immutable) và thử khôi phục định kỳ.
2. Có quy trình giấy/Excel cho ba việc: nhận đơn, xuất kho, giao hàng.
3. In sẵn danh bạ khách, NCC, tài xế.

### 4. Case Study Việt Nam: Thiếu điện miền Bắc tháng 5-6/2023

#### Bối cảnh

Hạn hán làm thủy điện giảm mạnh đúng lúc nắng nóng đẩy nhu cầu lên cao. Nhiều khu công nghiệp miền Bắc bị cắt điện luân phiên từ giữa tháng 5 đến giữa tháng 6/2023.

#### Sự kiện đã công bố

- Ngân hàng Thế giới ước tính sơ bộ thiệt hại kinh tế khoảng **1,4 tỷ USD**, khoảng 0,3% GDP, với lượng điện không được đáp ứng khoảng 900 GWh trong hai tháng (năm 2022: 36 GWh) ([VnExpress International](https://e.vnexpress.net/news/economy/power-outages-cost-vietnam-1-4b-world-bank-4640388.html), [VietnamNet](https://vietnamnet.vn/en/may-june-power-shortages-cost-vietnam-us-1-4-billion-world-bank-2177190.html)).
- Khảo sát doanh nghiệp công nghiệp miền Bắc ghi nhận mất doanh thu tới 10%; một số nhà máy mất điện nhiều giờ, nhiều lần trong tuần.

#### Phân tích từng bước

**Bước 1 - Giá trị của một kWh bị cắt** (phép chia thô của bài này từ hai con số trên): $1{,}4 \times 10^9 / 900 \times 10^6 \approx 1{,}56$ USD/kWh, cao hơn nhiều lần giá mua điện. Vì vậy máy phát đắt tiền nhiên liệu vẫn có thể đáng.

**Bước 2 - Áp cho một xưởng** (giả định minh họa): mỗi giờ dừng mất 15 triệu lãi góp; thuê máy phát cả mùa khô 250 triệu cố định, nhiên liệu và vận hành thêm 4 triệu/giờ.

| Số giờ cắt trong mùa | Không làm gì (triệu) | Thuê máy phát (triệu) |
|---|---|---|
| 0 | 0 | 250 |
| 20 | 300 | 330 |
| 60 | 900 | 490 |
| 120 | 1.800 | 730 |

**Bước 3 - Hòa vốn**: $250/(15-4) \approx 22{,}7$ giờ. Nếu tin mùa này bị cắt trên 23 giờ thì nên thuê.

**Bước 4 - Rủi ro tương quan**: khi cả vùng thiếu điện, máy phát cho thuê khan và giá tăng; NCC cùng vùng cũng dừng. Đặt chỗ trước mùa khô và hỏi NCC trọng yếu phương án điện của họ.

#### Diễn giải

Hạ tầng là một nút không ai mua hàng từ đó trong hệ thống ERP nên dễ bị bỏ khỏi bản đồ rủi ro. Cần thêm điện, nước, đường vào xưởng và internet vào sổ rủi ro.

#### Bài học và hành động

- Trước mùa khô: lịch sản xuất linh hoạt (chuyển ca đêm), tồn thành phẩm cho đơn trọng yếu, thỏa thuận thuê máy phát.
- Hợp đồng khách: xem việc cắt điện theo điều độ có nằm trong điều khoản miễn trách không (cần luật sư).

### 5. Case Study Việt Nam: Bão Yagi và khu công nghiệp Hải Phòng (tháng 9/2024)

#### Bối cảnh

Bão Yagi đổ bộ miền Bắc đầu tháng 9/2024, gây tốc mái, sập tường, ngập và mất điện ở nhiều khu công nghiệp.

#### Sự kiện đã công bố

- Theo Reuters được RFA đăng lại, giám đốc khu DEEP C cho biết ít nhất 80% nhà máy trong khu bị hư hại ([RFA](https://rfa.org/vietnamese/news/vietnamnews/typhoon-yagi-wreak-havoc-on-infrastructure-factories-in-vn-09092024084856.html)).
- LG Electronics Hải Phòng ghi nhận hư hại nhà xưởng, không có thương vong theo công ty ([Người Quan Sát](https://nguoiquansat.vn/hau-bao-yagi-nhieu-doanh-nghiep-tai-cac-khu-cong-nghiep-o-hai-phong-thiet-hai-nang-156604.html)).
- Ban Quản lý Khu kinh tế cho biết khoảng 95% doanh nghiệp trong khu công nghiệp đã cơ bản trở lại sản xuất ngày 10/9 ([VCCI](https://vcci.com.vn/en/news/hai-phong-95-doanh-nghiep-trong-cac-khu-cong-nghiep-da-hoat-dong-tro-lai-trong-ngay-10-9)).

#### Phân tích từng bước

**Bước 1 - Đọc hai con số cùng nhau**: "80% bị hư hại" và "95% đã sản xuất lại" không nhất thiết mâu thuẫn: một bên đo hư hại (ở một khu), bên kia đo việc hoạt động trở lại (nhiều khu, ở mức cơ bản).

**Bước 2 - TTR theo công suất**: một nhà máy chạy lại với 50% công suất vẫn được đếm là "đã hoạt động". Hỏi NCC: "bao giờ đạt 100% sản lượng đặt?", không hỏi "bao giờ mở cửa?".

**Bước 3 - Diện tích tổn thất** (giả định minh họa): NCC mở cửa sau 3 ngày ở 50% công suất, tăng tuyến tính lên 100% trong 4 tuần. Diện tích mất ≈ 3 ngày × 100% + 28 ngày × 50%/2 = 3 + 7 = **10 ngày sản lượng**, hơn ba lần con số "đóng 3 ngày".

**Bước 4 - Trước mùa bão**: bão là rủi ro lặp lại theo mùa, nên có thể lập lịch: gia cố mái, kê cao hàng, giao sớm đơn quan trọng, kiểm tra thoát nước.

#### Diễn giải

Với rủi ro theo mùa, câu hỏi không phải "có xảy ra không" mà "năm nay chuẩn bị tới đâu". Đây là nhóm rủi ro có chi phí phòng ngừa rẻ nhất so với thiệt hại.

#### Bài học và hành động

- Đo TTR bằng phần trăm công suất theo tuần.
- Thêm "kịch bản bão" vào BCP với ngưỡng kích hoạt theo dự báo (ví dụ trước 72 giờ).

### 6. Case Study SME Việt Nam: Công ty gia vị Bếp Nhà và chai thủy tinh khuôn riêng *(giả định minh họa)*

#### Bối cảnh

Bếp Nhà (tên và số liệu hư cấu) ở Bình Dương làm nước chấm đóng chai, doanh thu 60 tỷ đồng/năm, lãi góp 35%, tức khoảng 404 triệu/tuần. Dòng chủ lực (70% doanh thu) dùng chai thủy tinh khuôn riêng từ một nhà máy. Tiền mặt và hạn mức chịu lỗ được: 1,5 tỷ.

Khối lượng: khoảng 2 triệu chai/năm toàn công ty; chai khuôn riêng 26.900 chai/tuần, giá 4.000 đồng, tiền mua khoảng 5,6 tỷ/năm (9% doanh thu), giá trị một tuần tồn 108 triệu.

#### Bước 1 - Sổ phơi nhiễm

Chi phí một lần $C_{phạt}$ giả định: chai 0,5; xưởng 0,8; ERP 0,3; nắp 0,05; ớt 0,1 tỷ. Ở sổ này, $C_{phạt}$ được tính khi Gap > 0; khi so phương án cho nút chai (bước 3), siêu thị chỉ phạt 500 triệu nếu Gap > 2 tuần.

| Nút | $s$ | TTR | TTS | Gap | PI (tỷ) | REI | p/năm giả định | $p \times PI$ (triệu) |
|---|---|---|---|---|---|---|---|---|
| Chai khuôn riêng | 0,7 | 14 | 4 | 10 | 3,33 | 1,00 | 5% | 166 |
| Xưởng chính (cháy, ngập) | 1,0 | 8 | 3 | 5 | 2,82 | 0,85 | 2% | 56 |
| ERP/dữ liệu | 1,0 | 3 | 0,5 | 2,5 | 1,31 | 0,39 | 8% | 105 |
| Nắp nhựa (2 NCC) | 1,0 | 6 | 5 | 1 | 0,45 | 0,14 | 8% | 36 |
| Ớt tươi vùng nguyên liệu | 0,4 | 10 | 8 | 2 | 0,42 | 0,13 | 15% | 63 |
| Vận tải thuê ngoài | 1,0 | 1 | 1,5 | 0 | 0 | 0 | 30% | 0 |

**Đọc bảng**: chai chỉ chiếm 9% doanh thu về tiền mua nhưng đứng đầu REI. ERP đứng thứ ba theo PI nhưng thứ hai theo $p \times PI$: hai cách xếp hạng khác nhau, nên cần xem cả hai. Ba việc rẻ làm ngay: sao lưu ngoại tuyến cho ERP, kế hoạch mùa mưa cho xưởng, thêm vài tuần ớt cấp đông.

#### Bước 2 - Phương án cho nút chai

| # | Phương án | Giả định | TTR | TTS | Chi phí/năm (triệu) |
|---|---|---|---|---|---|
| 0 | Không làm gì | | 14 | 4 | 0 |
| 1 | Trữ thêm 3 tuần | 3 × 108 triệu × 22% phí giữ kho | 14 | 7 | 71 |
| 2 | Trữ thêm 6 tuần | như trên | 14 | 10 | 142 |
| 3 | Nguồn thứ hai (30% khối lượng) | khuôn 450 triệu/5 năm = 90; giá cao hơn 6% = 101 | 5 | 4 | 191 |
| 4 | Nguồn 2 + trữ 2 tuần | cộng 47 | 5 | 6 | 238 |
| 5 | Đổi sang chai tiêu chuẩn, nhiều NCC | đổi thiết kế 600 triệu/5 năm = 120; mất 0,3% doanh thu ≈ 63 lãi góp | 3 | 4 | 183 |

(Phân bổ đều 5 năm, chưa tính giá trị thời gian của tiền; xem [TVM](../3-financial-management/01-time-value-of-money.md) nếu cần chính xác hơn.)

#### Bước 3 - Quyết định theo giá trị kỳ vọng (p = 5%)

| # | Gap | Thiệt hại/lần (tỷ) | $p \times L$ (triệu) | Tổng chi phí kỳ vọng (triệu) | $p^*$ hòa vốn so với #0 |
|---|---|---|---|---|---|
| 0 | 10 | 3,33 | 166 | **166** | |
| 1 | 7 | 2,48 | 124 | 195 | 8,4% |
| 2 | 4 | 1,63 | 82 | 224 | 8,4% |
| 3 | 1 | 0,28 | 14 | 205 | 6,3% |
| 4 | 0 | 0 | 0 | 238 | 7,2% |
| 5 | 0 | 0 | 0 | 183 | 5,5% |

Theo kỳ vọng thuần túy, **không làm gì rẻ nhất** (166 triệu). Đây là lý do nhiều doanh nghiệp "tính rồi vẫn không làm".

#### Bước 4 - Thêm độ bất định của TTR và ràng buộc sống còn

TTR không phải một con số. Mô phỏng 200.000 lần với TTR phân phối lognormal (trung vị như bảng, $\sigma = 0{,}4$), mã ở mục 5.3:

| # | Thiệt hại TB/lần (tỷ) | P95 (tỷ) | P(vượt 1,5 tỷ khi sự cố) | P(vượt 1,5 tỷ mỗi năm) | Tổng kỳ vọng (triệu) |
|---|---|---|---|---|---|
| 0 | 3,64 | 7,01 | 93,9% | **4,69%** | 182 |
| 1 | 2,75 | 6,16 | 76,0% | 3,80% | 208 |
| 2 | 1,89 | 5,31 | 53,2% | 2,66% | 236 |
| 3 | 0,63 | 2,10 | 15,2% | 0,76% | 222 |
| 4 | 0,24 | 1,53 | 5,3% | 0,27% | 250 |
| 5 | 0,10 | 0,51 | 1,0% | **0,05%** | 188 |

Hai điều lộ ra:
1. Thiệt hại trung bình của #0 (3,64 tỷ) cao hơn tính bằng TTR điểm (3,33 tỷ). Phân phối TTR lệch phải nên trung bình (khoảng 15,2 tuần) lớn hơn trung vị (14 tuần); thêm nữa, thiệt hại không bao giờ âm khi TTR ngắn hơn TTS (hàm lồi). Vì vậy dùng một con số TTR "thường gặp" dễ **đánh giá thấp** rủi ro.
2. Với ngưỡng sống còn $\alpha = 1\%$/năm, #0, #1, #2 bị loại. Trong các phương án còn lại (#3, #4, #5), #5 rẻ nhất.

#### Bước 5 - Độ nhạy theo xác suất

| p/năm | #0 | #1 | #2 | #3 | #4 | #5 |
|---|---|---|---|---|---|---|
| 2% | 67 | 121 | 175 | 196 | 238 | 183 |
| 5% | 166 | 195 | 224 | 205 | 238 | 183 |
| 8% | 266 | 269 | 273 | 213 | 238 | 183 |
| 12% | 399 | 369 | 338 | 225 | 238 | 183 |

(Triệu đồng, TTR điểm.) Từ khoảng 5,5% trở lên, #5 tốt nhất cả về kỳ vọng.

#### Bước 6 - Quyết định và triển khai

Chọn **#5** với điều kiện kiểm chứng giả định then chốt (khách vẫn mua khi đổi chai):
- Tháng 1-2: thử chai tiêu chuẩn ở hai chuỗi siêu thị, đo doanh số so đối chứng.
- Trong lúc thử: trữ thêm 3 tuần chai cũ (#1) làm cầu nối.
- Ngưỡng đổi ý rất thấp: mỗi 1% doanh thu mất đi là 1% × 60 tỷ × 35% = 210 triệu lãi góp, nên #5 chỉ còn rẻ hơn #3 (205 triệu) khi doanh thu mất dưới khoảng **0,4%** $((205-120)/210)$. Thử nghiệm ngắn khó đo chính xác mức này; nếu kết quả mập mờ thì chọn #3, phương án cũng đạt ngưỡng sống còn.
- Xác nhận TTR 3 tuần bằng việc đặt thử đơn ở hai NCC chai tiêu chuẩn.

#### Diễn giải

Khoản chênh 17 triệu/năm giữa #5 và "không làm gì" (183 so với 166) là giá để hạ xác suất vượt ngưỡng sống còn từ khoảng 4,7% xuống dưới 0,1% mỗi năm. Kết luận phụ thuộc các giả định, đặc biệt p, TTR và phản ứng khách hàng; hãy ghi rõ chúng để rà lại.

#### Bài học và hành động

- Tính $p^*$ thay vì tranh luận về $p$.
- Kiểm tra cả kỳ vọng lẫn khả năng sống sót.
- Linh hoạt trong thiết kế sản phẩm có thể rẻ hơn tồn kho và nguồn thứ hai, nhưng rủi ro chuyển sang phía thị trường.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

| Tuần | Việc | Đầu ra |
|---|---|---|
| 1-2 | Chọn 3-5 SKU chiếm phần lớn lãi gộp; vẽ bản đồ đến NCC cấp 2 trọng yếu | Bản đồ 1 trang |
| 3-4 | Liệt kê nút đơn nguồn (gồm điện, IT, người, kho) | Danh sách |
| 5-6 | Phỏng vấn NCC về TTR; đếm tồn để tính TTS | Bảng TTR/TTS |
| 7-8 | Tính PI, REI, $p \times PI$; đặt ngưỡng sống còn | 5 rủi ro ưu tiên |
| 9-10 | So phương án, tính $p^*$ | Quyết định và ngân sách |
| 11-12 | Viết BCP 2-4 trang, diễn tập bàn | Danh sách việc hổng |

Sau đó: rà hàng quý, đưa vào họp [S&OP](./12-performance-measurement-and-sop.md) một mục "rủi ro và ngoại lệ" 10 phút.

### 4.2. Việc làm ngay, gần như không tốn tiền

1. Danh bạ khẩn (NCC, khách, vận tải, điện lực, bảo hiểm) in ra giấy.
2. Người thay cho mỗi vị trí then chốt, có quy trình viết.
3. Thử khôi phục một file từ bản sao lưu ngay tuần này.
4. Hỏi ba NCC lớn nhất: "Xưởng của anh/chị ở đâu, bị ngập lần nào chưa, nếu dừng thì bao lâu?".
5. Tính số tuần tiền mặt đủ trả chi phí cố định khi không có doanh thu (xem [vốn lưu động](../3-financial-management/06-working-capital-management.md)).

### 4.3. Ưu tiên theo quy mô

| Doanh thu (gợi ý) | Trọng tâm | Công cụ |
|---|---|---|
| Dưới 20 tỷ | Tiền mặt, danh bạ, sao lưu, biết nút đơn nguồn | Một bảng tính |
| 20-200 tỷ | TTR/TTS cho SKU chính, BCP, diễn tập năm, bảo hiểm | Bảng tính + mô phỏng đơn giản |
| Trên 200 tỷ | Bản đồ nhiều tầng, cảnh báo sớm, chức danh chịu trách nhiệm | Phần mềm SCRM nếu dữ liệu đủ |

### 4.4. Chỉ số cảnh báo sớm (Early Warning Indicators)

| Chỉ số | Ngưỡng gợi ý (tự hiệu chỉnh) | Hành động |
|---|---|---|
| Giao đúng hạn đầy đủ (OTIF) của NCC trọng yếu | Giảm 10 điểm so 3 tháng trước | Gọi, đến thăm |
| Lead time cam kết | Tăng trên 20% | Đặt sớm, hỏi nguyên nhân |
| NCC đòi đổi điều khoản thanh toán | Bất kỳ | Kiểm tra tài chính NCC |
| Số tuần tồn linh kiện đơn nguồn | Dưới TTS mục tiêu | Đặt bù |
| Cảnh báo bão, lũ, thiếu điện | Vào vùng NCC | Kích hoạt BCP mức 1 |

Định nghĩa OTIF và dashboard: [bài 12](./12-performance-measurement-and-sop.md).

### 4.5. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách sửa |
|---|---|---|
| Lập sổ rủi ro 80 dòng rồi để đó | Không ai hành động | Giữ 5-10 rủi ro, mỗi cái một người chủ và một hạn |
| Chỉ xét sự kiện đã từng gặp | Mù trước cái mới | Phân tích theo hậu quả (mất nút) |
| Tích trữ toàn bộ sau khủng hoảng | Đọng vốn, hàng lỗi thời | Đệm theo REI, có hạn xem lại |
| Tin lời hứa của nguồn dự phòng chưa đặt hàng bao giờ | Lúc cần không có | Đặt đều một phần nhỏ, ít nhất mỗi năm |
| Quên khách hàng | Phục hồi sản xuất nhưng mất đơn | Kế hoạch thông báo và phân bổ |
| Nguồn dự phòng kém chuẩn lao động, môi trường | Sự cố mới về pháp lý và uy tín | Thẩm định trước ([bài 08](./08-sustainable-supply-chain.md)) |

---

## V. Tools & Templates

### 5.1. Công cụ

| Nhu cầu | Công cụ | Ghi chú |
|---|---|---|
| Bản đồ và sổ rủi ro | Excel/Google Sheets | Đủ cho đa số SME |
| Mô phỏng | Python + numpy | Mã ở mục 5.3 |
| Theo dõi thời tiết, bão | Trung tâm Dự báo Khí tượng Thủy văn Quốc gia (nchmf.gov.vn) | Nguồn chính thức |
| Theo dõi an ninh hàng hải | UKMTO, JMIC | Khi có hàng qua vùng xung đột |
| Phần mềm SCRM thương mại | Ví dụ Resilinc, Everstream, Interos | Giá theo báo giá; thường vượt nhu cầu SME |

Phát hiện sớm bằng cảm biến và theo dõi lô hàng: [IoT](../13-technology-and-digital-transformation/07-iot-internet-of-things.md). Công cụ số không thay việc hỏi NCC.

### 5.2. Template: Sổ phơi nhiễm

| Cột | Nội dung |
|---|---|
| Nút | Tên NCC, địa điểm, linh kiện |
| $s$ | % doanh thu phụ thuộc |
| TTR (thấp / giữa / cao) | Tuần |
| TTS | Tuần, ngày đo |
| Gap, PI, REI | Công thức |
| p (khoảng) | Ví dụ 2-8% |
| Biện pháp, chi phí, $p^*$ | |
| Người chủ, hạn | Bắt buộc |
| Dấu hiệu sớm | Ngưỡng cụ thể |

### 5.3. Template: Mã Python tính phương án và mô phỏng *(chạy được, số của case Bếp Nhà)*

```python
import numpy as np

m = 60 * 0.35 / 52                      # lai gop moi tuan (ty)
s, p, cash = 0.7, 0.05, 1.5             # ty le phu thuoc, xac suat/nam, von chiu lo (ty)
wval = 2e6 * s / 52 * 4000 / 1e9        # gia tri 1 tuan chai (ty)
premium = 0.06 * 0.3 * 2e6 * s * 4000 / 1e9

def loss(gap):
    gap = np.asarray(gap, float)
    return m * s * gap + np.where(gap > 2, 0.5, 0.0)

# (TTR, TTS, chi phi/nam - ty)
options = {
    "0 khong lam gi":   (14, 4, 0.0),
    "1 tru 3 tuan":     (14, 7, 3 * wval * 0.22),
    "2 tru 6 tuan":     (14, 10, 6 * wval * 0.22),
    "3 nguon thu hai":  (5, 4, 0.45 / 5 + premium),
    "4 nguon 2 + tru":  (5, 6, 0.45 / 5 + premium + 2 * wval * 0.22),
    "5 chai tieu chuan": (3, 4, 0.6 / 5 + 60 * 0.003 * 0.35),
}

z = np.random.default_rng(11).standard_normal(200_000)
L0 = float(loss(10))
for name, (ttr, tts, c) in options.items():
    L = float(loss(max(0, ttr - tts)))
    sim = loss(np.maximum(0, ttr * np.exp(0.4 * z) - tts))
    breakeven = c / (L0 - L) if c else 0
    over = (sim > cash).mean()
    print(f"{name:18s} cost={c*1000:5.0f} EV={(c+p*L)*1000:5.0f} p*={breakeven:5.1%} "
          f"mean={sim.mean():.2f} P95={np.quantile(sim, .95):.2f} "
          f"over|event={over:5.1%} over/year={over*p:5.2%}")
```

Giới hạn: một nút, một sự cố mỗi năm, không xét mất khách dài hạn, không chiết khấu dòng tiền, phạt là bậc thang đơn giản. Thay tham số bằng số của bạn và giữ lại phần độ nhạy.

### 5.4. Template: Thẻ BCP một trang

```
KỊCH BẢN: Mất nguồn chai > 5 ngày
Kích hoạt: NCC thông báo, hoặc 2 lần giao trượt liên tiếp
Chỉ huy: ......... (thay thế: .........)   Quyền chi: ....... triệu
Giờ 0-24 : kiểm tồn; dừng khuyến mãi SKU liên quan; gọi NCC dự phòng
Ngày 2-7 : đặt đơn khẩn; báo khách lớn; phân bổ theo lãi góp và hợp đồng
Tuần 2+  : rà dòng tiền hàng tuần; báo cáo chủ doanh nghiệp thứ Hai
Kết thúc : nguồn đạt 100% đơn trong 2 tuần liên tiếp
Sau đó   : họp rút kinh nghiệm không đổ lỗi trong 14 ngày
```

### 5.5. Cây quyết định nhanh cho một nút

```
Mất nút này có làm mất doanh thu không?
 ├─ Không ──► chấp nhận, rà hàng năm
 └─ Có ──► TTS >= TTR?
            ├─ Có ──► giám sát TTS không bị tụt
            └─ Không ──► thiệt hại > vốn chịu lỗ?
                        ├─ Có ──► bắt buộc xử lý (đệm, nguồn 2, thiết kế lại, bảo hiểm)
                        └─ Không ──► tính p*, làm nếu tin p > p*
```

---

## VI. Bài tập thực hành

### A. Bài tính toán

**Bài 1**. Một linh kiện: tồn dùng được 900 đơn vị, cầu 150/tuần, nguồn khác gánh ngay được 40%. NCC chính bị cháy, TTR 12 tuần. Lãi góp mỗi đơn vị sản phẩm 2 triệu (mỗi linh kiện một sản phẩm). Tính TTS, Gap và thiệt hại.

**Bài 2**. Phương án trữ thêm tốn 180 triệu/năm, giảm thiệt hại mỗi lần từ 4 tỷ xuống 1 tỷ. Xác suất hòa vốn là bao nhiêu?

**Bài 3**. Hai NCC, mỗi bên $p = 8\%$, $\beta = 0{,}25$. Xác suất cả hai cùng mất?

**Bài 4**. Sau sự cố, hiệu năng rơi còn 50%, giữ 3 tuần, phục hồi tuyến tính trong 6 tuần. Mất bao nhiêu tuần sản lượng?

### B. Bài phân tích

**Bài 5**. Quán phở chuỗi 6 cửa hàng có một bếp trung tâm nấu nước dùng. Liệt kê 4 nút rủi ro, ước lượng TTR/TTS và đề xuất một biện pháp linh hoạt rẻ.

**Bài 6**. Giám đốc nói: "Ta có hai nhà cung cấp bao bì nên yên tâm." Đặt 4 câu hỏi để kiểm tra.

### Đáp án

**Bài 1**: phần thiếu mỗi tuần = 150 × (1 − 0,4) = 90; TTS = 900/90 = **10 tuần**; Gap = 2 tuần; thiệt hại = 2 × 90 × 2 triệu = **360 triệu**. (Giả định nguồn phụ vẫn gánh đúng 40% trong suốt thời gian đó.)

**Bài 2**: $p^* = 180 / (4000 - 1000) = $ **6%/năm**.

**Bài 3**: $0{,}08 \times 0{,}25 + (0{,}08 \times 0{,}75)^2 = 0{,}02 + 0{,}0036 = $ **2,36%**, cao hơn gần 4 lần so với giả định độc lập (0,64%).

**Bài 4**: diện tích = 50 × 3 + 50 × 6/2 = 300 điểm % × tuần = **3 tuần sản lượng**.

**Bài 5** (gợi ý): bếp trung tâm (hỏng, mất nước hoặc điện; TTS vài giờ vì nước dùng không trữ lâu), nguồn xương/thịt (dịch bệnh), xe giao bếp-cửa hàng, bếp trưởng nắm công thức. Linh hoạt rẻ: viết công thức chuẩn để hai cửa hàng tự nấu được khi bếp trung tâm dừng; diễn tập mỗi quý.

**Bài 6** (gợi ý): Hai xưởng ở đâu, cùng khu công nghiệp hay vùng ngập không? Cùng mua giấy/hạt nhựa từ một nguồn không? Nguồn thứ hai đang nhận bao nhiêu % đơn, lần đặt gần nhất khi nào? Nếu nguồn chính dừng, nguồn hai tăng lên 100% trong bao lâu?

---

## PHỤ LỤC: CHECKLIST RỦI RO VÀ PHỤC HỒI CHUỖI CUNG ỨNG TỔNG HỢP

### Nhận diện
□ Có bản đồ chuỗi cho các SKU tạo phần lớn lãi gộp, đến NCC cấp 2 trọng yếu
□ Có danh sách nút đơn nguồn, gồm điện, IT, người, kho, tuyến vận chuyển
□ Đã kiểm tra nguồn dự phòng có chung nguyên nhân hỏng với nguồn chính không

### Đo lường
□ Có TTR (khoảng) và TTS cho từng nút trọng yếu, có ngày cập nhật
□ Tác động ghi bằng tiền hoặc tuần, không chỉ điểm 1-5
□ Đã đặt ngưỡng sống còn (vốn chịu lỗ và α)
□ TTR đo theo công suất, không theo ngày mở cửa

### Giảm thiểu và ứng phó
□ Mỗi rủi ro ưu tiên có người chủ, hạn, chi phí và $p^*$
□ Tồn kho đệm chiến lược được tách khỏi tồn thường
□ Nguồn dự phòng đã đặt hàng thật trong 12 tháng qua
□ Có BCP theo hậu quả, đã diễn tập trong 12 tháng qua
□ Bản sao lưu ngoại tuyến/bất biến đã thử khôi phục
□ Đã đọc điều khoản bất khả kháng và đơn bảo hiểm (cùng chuyên gia)

### Rà soát
□ Có chỉ số cảnh báo sớm và ngưỡng
□ Rà hàng quý; sau mỗi sự cố họp rút kinh nghiệm không đổ lỗi

### Bảng công thức và khung tổng hợp

| Khái niệm | Công thức / quy tắc |
|---|---|
| Khoảng hở | $\max(0, TTR - TTS)$ |
| Thời gian chịu đựng | $TTS = I / [d(1-a)]$ |
| Tác động | $PI = m \times s \times \text{Gap} + C_{phạt}$ |
| Phơi nhiễm | $REI_i = PI_i / \max PI$ |
| Tổn thất kỳ vọng | $p \times L$ |
| Xác suất hòa vốn | $p^* = C / (L_0 - L_1)$ |
| Sống còn | $P(\text{thiệt hại} > \text{vốn chịu lỗ}) \le \alpha$ |
| Nguyên nhân chung | $P \approx p\beta + [p(1-\beta)]^2$ |
| Tổn thất phục hồi | Diện tích giữa 100% và đường hiệu năng |
| Vòng quản trị | Vẽ → Nhận diện → Đo → Chọn → BCP → Ứng phó → Học |

---

*Tài liệu tham khảo: Sheffi, Y. (2005). The Resilient Enterprise. MIT Press; Sheffi, Y. & Rice, J. (2005). "A Supply Chain View of the Resilient Enterprise", MIT Sloan Management Review 47(1); Chopra, S. & Sodhi, M. (2004). "Managing Risk to Avoid Supply-Chain Breakdown", MIT SMR; Christopher, M. & Peck, H. (2004). "Building the Resilient Supply Chain", IJLM 15(2); Tang, C. (2006). "Perspectives in supply chain risk management", IJPE 103; Simchi-Levi, D., Schmidt, W. & Wei, Y. (2014). "From Superstorms to Factory Fires", Harvard Business Review; Simchi-Levi, D. và cộng sự (2015), Interfaces 45(5); Cox, L. A. (2008). "What's Wrong with Risk Matrices?", Risk Analysis 28(2); Bruneau, M. và cộng sự (2003), Earthquake Spectra 19(4); Hendricks, K. & Singhal, V. (2005), Production and Operations Management 14(1); ISO 31000:2018; ISO 22301:2019 và Amd 1:2024; hồ sơ SEC của Western Digital; các nguồn báo chí và cơ quan dẫn trong bài (truy cập 12/2026).*
