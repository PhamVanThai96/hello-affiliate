# 01. Thiết kế Chuỗi Cung ứng (Supply Chain Design) - Chọn đúng loại chuỗi và đúng hình mạng lưới trước khi tối ưu vận hành

> **Mục tiêu**: Giúp người mới hiểu vì sao phần lớn chi phí và năng lực phản ứng của chuỗi cung ứng đã bị "khóa" từ lúc thiết kế; biết chọn chiến lược hiệu quả hay đáp ứng nhanh theo sản phẩm; quyết định số kho, vị trí kho, điểm trì hoãn (postponement) và tự làm hay thuê ngoài bằng phép tính tổng chi phí, không bằng cảm tính.

> Bộ Quản trị Chuỗi Cung ứng. Liên kết: [02-procurement-and-sourcing.md](./02-procurement-and-sourcing.md) | [03-logistics-and-distribution.md](./03-logistics-and-distribution.md) | [09-bullwhip-effect.md](./09-bullwhip-effect.md) | [10-inventory-optimization.md](./10-inventory-optimization.md) | [11-supply-chain-risk-and-resilience.md](./11-supply-chain-risk-and-resilience.md)
> Nền tảng nhập môn: [../6-operations-management/03-supply-chain-management.md](../6-operations-management/03-supply-chain-management.md). Góc độ toàn cầu: [../15-international-business/07-global-supply-chain.md](../15-international-business/07-global-supply-chain.md).

> **Quy ước**: Số liệu ghi "giả định minh họa" là do tác giả tự đặt để tính toán. Số liệu doanh nghiệp thật có nguồn kèm kỳ; nguồn thứ cấp được ghi "cần đối chiếu".

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST THIẾT KẾ CHUỖI CUNG ỨNG TỔNG HỢP](#phụ-lục-checklist-thiết-kế-chuỗi-cung-ứng-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Thiết kế chuỗi cung ứng là gì và giải quyết vấn đề gì?

**Thiết kế chuỗi cung ứng (Supply Chain Design)** là quyết định *cấu trúc* của chuỗi: làm gì và không làm gì, đặt nhà máy và kho ở đâu, phục vụ thị trường nào từ điểm nào, giữ tồn kho ở tầng nào, mua từ ai theo mô hình nào. Đây là việc khác với **vận hành** chuỗi (đặt hàng hôm nay, xếp xe chiều nay).

**Tại sao phải tách riêng?** Vì quyết định cấu trúc đắt và khó đảo ngược. Thuê kho 5 năm, mua dây chuyền, ký hợp đồng 3 năm với nhà cung cấp: những thứ này đặt ra "trần" cho mọi tối ưu về sau. Đội kho giỏi nhất cũng không cứu được một kho đặt cách khách hàng 1.500 km nếu khách cần hàng trong 24 giờ.

Chopra & Meindl (giáo trình *Supply Chain Management: Strategy, Planning, and Operation*) chia quyết định theo ba tầng:

| Tầng | Chân trời | Ví dụ | Đảo ngược |
|---|---|---|---|
| Thiết kế / chiến lược | Vài năm | Số kho, vị trí nhà máy, make-or-buy | Rất tốn kém |
| Hoạch định | Vài tháng đến 1 năm | Sản lượng theo mùa, tồn kho mục tiêu, phân bổ vùng | Vừa |
| Vận hành | Ngày, tuần | Xếp đơn, tuyến xe, đặt hàng | Dễ |

### 1.2. Ba câu hỏi nền tảng của mọi thiết kế

1. **Khách hàng trả tiền cho điều gì?** Giá rẻ, có sẵn hàng, giao nhanh, nhiều lựa chọn hay tùy biến? Không chuỗi nào tối đa được cả năm.
2. **Sản phẩm và nguồn cung bất định đến mức nào?** Quyết định bao nhiêu đệm (tồn kho, công suất, thời gian) là hợp lý.
3. **Tổng chi phí nằm ở đâu?** Vận tải, tồn kho, kho bãi, sản xuất, rủi ro, và chi phí bán không được hoặc bán đổ.

Sự ăn khớp giữa ba câu trả lời này gọi là **phù hợp chiến lược (strategic fit)**: chiến lược chuỗi cung ứng phải cùng hướng với chiến lược cạnh tranh ([../1-strategic-management/03-chien-luoc-canh-tranh.md](../1-strategic-management/03-chien-luoc-canh-tranh.md)).

### 1.3. Hiệu quả (Efficient) vs Đáp ứng (Responsive): mô hình Fisher (1997)

**Nguồn gốc**: Marshall Fisher (Wharton), bài "What Is the Right Supply Chain for Your Product?", *Harvard Business Review*, 1997. Quan sát của ông: nhiều công ty đầu tư lớn vào công nghệ và liên kết nhưng kết quả vẫn kém, vì chuỗi được xây *sai loại* cho sản phẩm.

**Logic cốt lõi**: chuỗi cung ứng làm hai chức năng.

- **Chức năng vật lý**: biến nguyên liệu thành hàng và chuyển nó đi. Chi phí: sản xuất, vận tải, lưu kho.
- **Chức năng điều phối thị trường (market mediation)**: bảo đảm đúng loại hàng đến đúng nơi khách muốn. Chi phí: mất doanh thu do thiếu hàng, giảm giá thanh lý do ế.

Với hàng **chức năng** (gạo, muối, giấy vệ sinh), nhu cầu ổn định nên chi phí điều phối nhỏ; phần lớn tiền nằm ở chi phí vật lý, vì vậy tối ưu cho rẻ. Với hàng **sáng tạo** (thời trang, đồ chơi theo trào lưu, điện thoại mới), chi phí điều phối có thể lớn hơn chi phí vật lý, vì vậy đáng trả thêm cho tốc độ và đệm.

| Tiêu chí | Chức năng | Sáng tạo |
|---|---|---|
| Vòng đời | Dài | Ngắn (vài tháng) |
| Biên đóng góp | Thấp | Cao |
| Sai số dự báo | Thấp (Fisher nêu khoảng 10%) | Cao (40-100%) |
| Giảm giá thanh lý | Ít | Nhiều |
| Chiến lược chuỗi | Hiệu quả: hệ số sử dụng công suất cao, lô lớn, tồn ít, nhà cung cấp chọn theo giá | Đáp ứng: công suất dự phòng, lô nhỏ, lead time ngắn, nhà cung cấp chọn theo tốc độ |

```
                     Chuỗi HIỆU QUẢ          Chuỗi ĐÁP ỨNG
Hàng CHỨC NĂNG      [ KHỚP ]                 Phí tiền cho tốc độ không ai cần
Hàng SÁNG TẠO       Thiếu hàng + ế cùng lúc  [ KHỚP ]
```

**Tính thử: tại sao "đúng loại" đáng tiền.** Một mùa bán áo (giả định minh họa): giá bán 300 nghìn, nhu cầu trung bình 1.000 chiếc, hàng ế thanh lý 60 nghìn. Phương án A đặt may ở nguồn xa giá 120 nghìn/chiếc, phải đặt sớm nên độ lệch chuẩn dự báo 600. Phương án B may gần giá 135 nghìn, đặt muộn hơn nên độ lệch chuẩn còn 250. Lượng đặt tối ưu theo mô hình người bán báo (newsvendor, xem [../6-operations-management/04-inventory-management.md](../6-operations-management/04-inventory-management.md)):

| Chỉ tiêu (nghìn đồng) | A: xa, rẻ | B: gần, đắt hơn |
|---|---|---|
| Lượng đặt tối ưu (chiếc) | 1.405 | 1.122 |
| Kỳ vọng mất doanh số / hàng ế (chiếc) | 89 / 494 | 50 / 173 |
| Lợi nhuận kỳ vọng | 134.240 | 143.759 |
| Lợi nhuận nếu biết trước nhu cầu | 180.000 | 165.000 |
| Chi phí điều phối thị trường | 45.760 (25,4%) | 21.241 (12,9%) |

B thắng 9.518 nghìn đồng dù giá mua cao hơn 12,5%. Bài học không phải "gần luôn tốt hơn": với hàng chức năng (giá 100, vốn 85, thanh lý 75, độ lệch chuẩn 100 trên nhu cầu 1.000), chi phí điều phối chỉ khoảng 6,4% nên trả thêm cho tốc độ khó có lãi.

### 1.4. Bằng chứng và phê bình mô hình Fisher

**Bằng chứng không đồng nhất.** Điều này phải biết trước khi coi Fisher là "định luật".

| Nghiên cứu | Bối cảnh | Kết quả chính (theo nguồn thứ cấp đã tra) |
|---|---|---|
| Selldin & Olhager (2007), *Supply Chain Management* 12(1) | Doanh nghiệp Thụy Điển | Có liên hệ giữa loại sản phẩm và loại chuỗi; khớp đi kèm hiệu quả giao hàng và chi phí tốt hơn |
| Lo & Power (2010), *Supply Chain Management* 15(2) | Doanh nghiệp Úc | Không thấy liên hệ có ý nghĩa giữa bản chất sản phẩm và chiến lược chuỗi |

Các tổng quan tài liệu mô tả kiểm định thực nghiệm mô hình này là "hỗn hợp". Nên dùng Fisher như **khung đặt câu hỏi**, không phải công thức dự đoán.

**Giới hạn thường gặp**:

- Phân loại nhị phân quá thô: nhiều SKU nằm ở giữa, và một công ty có cả hai loại.
- Chỉ xét bất định phía *cầu*. Hau Lee (2002, *California Management Review*) bổ sung bất định phía *cung* (công nghệ chưa ổn định, nhà cung cấp ít) thành bốn kiểu: hiệu quả, phòng ngừa rủi ro (risk-hedging), đáp ứng, và nhanh nhạy (agile, khi cả cung lẫn cầu đều bất định).
- Một sản phẩm đổi loại theo vòng đời: sáng tạo lúc ra mắt, chức năng khi bão hòa ([../2-marketing-management/09-product-life-cycle.md](../2-marketing-management/09-product-life-cycle.md)).
- "Đáp ứng" không đồng nghĩa "giao nhanh cho khách". Có thể giao nhanh nhờ tồn nhiều mà vẫn phản ứng chậm với thay đổi thị hiếu.

```
Ma trận bất định (theo Lee, 2002)
                        Cầu ổn định                Cầu bất định
Cung ổn định       | Hiệu quả (efficient)     | Đáp ứng (responsive)        |
Cung bất định      | Phòng rủi ro (hedging)   | Nhanh nhạy (agile)          |
```

---

## II. Chi tiết từng thành phần

### 2.1. Quy trình thiết kế: từ dữ liệu đến quyết định

```
1. Chiến lược & mức dịch vụ (khách nào, giao trong bao lâu, % có hàng)
      ↓
2. Dữ liệu gốc: nhu cầu theo SKU x vùng x tháng, chi phí, công suất, lead time
      ↓
3. Phương án (ít nhất 3, gồm "giữ nguyên")
      ↓
4. Mô hình tổng chi phí + kiểm tra mức dịch vụ
      ↓
5. Kịch bản & độ nhạy (cầu ±30%, cước tăng, mất 1 nhà cung cấp)
      ↓
6. Chọn, lộ trình chuyển đổi, chỉ số theo dõi
```

**Tại sao bắt buộc có phương án "giữ nguyên"?** Vì mọi thay đổi có chi phí chuyển đổi (dời tồn kho, tuyển người, gián đoạn). Phương án mới phải thắng đủ xa để trả chi phí đó.

**Tại sao dữ liệu gốc thường là nút thắt?** SME hay có doanh số tiền nhưng không có khối lượng, trọng lượng, địa chỉ giao. Không có "thùng/tháng theo tỉnh" thì không thiết kế được mạng lưới. Case Target Canada (mục 3.2) cho thấy dữ liệu chủ sai có thể làm sụp cả hệ thống mới.

### 2.2. Chấm sản phẩm để chọn loại chuỗi

Làm theo SKU hoặc nhóm SKU, không làm cho cả công ty. Phiếu chấm thực hành (ngưỡng là gợi ý của tài liệu này, không phải chuẩn học thuật):

| Câu hỏi | 0 điểm | 1 điểm | 2 điểm |
|---|---|---|---|
| Sai số dự báo (CV nhu cầu tháng) | < 0,25 | 0,25-0,6 | > 0,6 |
| Vòng đời | > 2 năm | 6-24 tháng | < 6 tháng |
| Tỷ lệ phải giảm giá thanh lý | < 5% | 5-20% | > 20% |
| Biên đóng góp | < 20% | 20-40% | > 40% |
| Số biến thể thay đổi mỗi năm | Ít | Vừa | Nhiều |

Tổng 0-3: nghiêng về hiệu quả. 7-10: nghiêng về đáp ứng. 4-6: tách dòng, ví dụ phần cầu nền làm theo kế hoạch, phần biến động làm theo đơn.

> **CV (coefficient of variation)** = độ lệch chuẩn chia trung bình. Dùng CV vì độ lệch 100 thùng là lớn với SKU bán 150 nhưng nhỏ với SKU bán 5.000.

### 2.3. Điểm tách đẩy-kéo (push-pull) và trì hoãn (postponement)

**Đẩy (push)**: sản xuất và phân phối theo dự báo. **Kéo (pull)**: chỉ làm khi có đơn thật. Điểm chuyển giữa hai phần là **điểm phân tách (decoupling point)**, nơi đặt tồn kho đệm.

```
NCC → Nguyên liệu → Bán thành phẩm ◆ Lắp ráp/đóng gói → Kho vùng → Khách
      |<------- ĐẨY (theo dự báo) ------>|<------ KÉO (theo đơn) ----->|
                                       ◆ = điểm phân tách
```

**Trì hoãn (postponement)**: giữ hàng ở dạng chung càng lâu càng tốt, chỉ định hình khi biết rõ hơn nhu cầu. Ý tưởng gắn với Wroe Alderson (1950) và được Louis Bucklin (1965) phát triển thành nguyên lý trì hoãn - đầu cơ.

| Loại | Trì hoãn điều gì | Ví dụ |
|---|---|---|
| Hình thức (form) | Lắp, pha, nhuộm, dán nhãn | Sơn pha màu tại cửa hàng |
| Thời gian (time) | Thời điểm chuyển hàng xuống hạ nguồn | Giữ ở kho trung tâm, giao theo đơn |
| Địa điểm (place) | Nơi đặt hàng | Gom ở một kho thay vì rải nhiều kho |

**Ví dụ được trích dẫn nhiều**: Hewlett-Packard với máy in DeskJet đầu thập niên 1990. Máy được "bản địa hóa" (nguồn điện, hướng dẫn) tại nhà máy Vancouver rồi vận chuyển mất nhiều tuần sang châu Âu, nên kho thừa bản này, thiếu bản kia. Giải pháp là chở máy chung và bản địa hóa tại trung tâm phân phối ở thị trường (Lee, Billington & Carter, 1993, *Interfaces*; cần đối chiếu bài gốc về số liệu tiết kiệm).

**Tại sao trì hoãn giảm tồn kho?** Vì sai số dự báo của *tổng* nhỏ hơn tổng sai số của *từng* biến thể: người mua nhiều biến thể này thì ít biến thể kia, bù trừ nhau (risk pooling, mục 2.6).

**Khi nào không nên**: công đoạn muộn đắt hơn nhiều (làm thủ công nhỏ lẻ), chất lượng khó kiểm soát ở kho, hoặc các biến thể cầu tương quan chặt nên gộp không bù trừ được. Phần tính cho SME ở mục 3.4.

### 2.4. Thiết kế mạng lưới: trọng tâm và vị trí kho

#### 2.4.1. Trọng tâm có trọng số (center of gravity)

**Vấn đề giải quyết**: tìm vùng đặt kho sao cho tổng "khối lượng x khoảng cách" nhỏ. Cách nhanh là lấy trung bình tọa độ có trọng số nhu cầu:

$$x^{*} = \frac{\sum_i w_i x_i}{\sum_i w_i}, \qquad y^{*} = \frac{\sum_i w_i y_i}{\sum_i w_i}$$

**Cạm bẫy phổ biến**: trọng tâm trung bình **không** phải điểm tối ưu cho tổng khoảng cách. Nó tối thiểu hóa tổng *bình phương* khoảng cách. Điểm tối thiểu tổng khoảng cách là **trung vị hình học có trọng số**, tính lặp bằng thuật toán Weiszfeld (1937).

**Ví dụ (giả định minh họa)**: nhu cầu tấn/tháng: TP.HCM 5.200, Cần Thơ 1.400, Đà Nẵng 1.600, Hà Nội 3.400, Hải Phòng 900; khoảng cách đường chim bay.

| Điểm đặt kho | Tổng tấn-km/tháng |
|---|---|
| Trọng tâm trung bình (14,88°B; 106,56°Đ) | 6.426.900 |
| Trung vị Weiszfeld (hội tụ về TP.HCM) | 6.051.719 |
| Đà Nẵng | 6.740.116 |
| Cần Thơ | 7.071.924 |
| Hà Nội | 8.709.233 |

Trọng tâm trung bình rơi vào một điểm phía tây biên giới Việt Nam (khu vực Nam Lào), ngang vĩ độ Tây Nguyên, tệ hơn đặt ngay tại TP.HCM khoảng 6%. Lý do: nhu cầu phân bố hai cực Bắc - Nam, "trung bình" nằm ở nơi ít khách. Đây cũng là gợi ý rằng bài toán thật có thể cần **hai kho**, không phải một kho "ở giữa".

**Giới hạn**: bỏ qua đường thật, cảng, cao tốc, giá đất, lao động, giờ cấm tải, rủi ro lũ. Chỉ dùng để khoanh vùng ứng viên.

#### 2.4.2. Chấm điểm vị trí theo yếu tố

Sau khi khoanh vùng, so các địa điểm cụ thể bằng điểm có trọng số (thang 1-5, giả định minh họa):

| Tiêu chí (trọng số) | A | B | C |
|---|---|---|---|
| Gần khách (30%) | 4 | 5 | 2 |
| Giá thuê (20%) | 4 | 2 | 5 |
| Lao động (20%) | 3 | 4 | 3 |
| Hạ tầng, cảng (15%) | 4 | 4 | 3 |
| Rủi ro ngập, pháp lý (15%) | 3 | 4 | 3 |
| **Điểm** | **3,65** | **3,90** | **3,10** |

**Luôn thử độ nhạy của trọng số.** Nếu đổi thành 20/35/20/10/15 (coi giá thuê quan trọng hơn), điểm thành A 3,65; B 3,50; C 3,50 và A dẫn đầu. Khi thứ hạng đảo theo trọng số, quyết định thật nằm ở việc ban lãnh đạo ưu tiên gì, không ở phép cộng.

#### 2.4.3. Mô hình chi phí cố định - vận tải (facility location)

Bài toán chuẩn: chọn tập kho mở $y_j \in \{0,1\}$ và luồng $x_{ij}$ để tối thiểu

$$\min \sum_j F_j y_j + \sum_{i}\sum_j c_{ij} x_{ij}$$

với ràng buộc mọi vùng được đáp ứng, $x_{ij} \le D_i y_j$ và giới hạn công suất. Đây là quy hoạch nguyên hỗn hợp (MILP). Với 3-10 ứng viên, SME có thể **liệt kê hết tổ hợp** bằng Excel hoặc vài dòng Python (mục 3.4 và 5.2), không cần phần mềm chuyên dụng.

**Giá tham chiếu khi lập ngân sách** (thay đổi theo vị trí và hợp đồng):

- Kho xây sẵn miền Bắc quý 3/2026: giá chào khoảng 129.900 đ/m²/tháng, lấp đầy khoảng 85% (Báo Pháp luật Việt Nam, 06/12/2026; bài không nêu hãng khảo sát).
- Miền Nam quý 2/2026 (Cushman & Wakefield): kho xây sẵn giá chào trung bình khoảng 4,6 USD/m²/tháng; nhà **xưởng** xây sẵn khoảng 4,9 USD/m²/tháng. Đừng lẫn hai loại.

Xin báo giá thực tế tại đúng khu vực; không lấy giá trung bình vùng làm số cam kết.

### 2.5. Bao nhiêu kho? Đường cong tổng chi phí và quy luật căn bậc hai

Thêm kho làm **giảm** cước giao chặng cuối và thời gian giao, nhưng **tăng** chi phí cố định, tồn kho đệm và cước trung chuyển:

```
Chi phí
  │ \                                   / Kho bãi cố định + tồn kho
  │  \                               /
  │   \ Tổng chi phí (chữ U)      /
  │    \__________________     __/
  │ Vận tải giao hàng  \____ __/_______
  └──────────────────────┴───────────────── Số kho
                      tối ưu
```

#### 2.5.1. Risk pooling và quy luật căn bậc hai

**Tại sao gộp tồn kho giúp?** Nếu nhu cầu các vùng độc lập, lúc vùng này cao thì vùng kia thấp, nên biến động của tổng nhỏ hơn tổng biến động. Eppen (1979) chứng minh cho bài toán người bán báo đa điểm; Maister (1976) nêu "quy luật căn bậc hai".

Tồn kho an toàn của $n$ kho giống nhau so với một kho tập trung, khi nhu cầu **độc lập**, cùng lead time:

$$SS_n \approx SS_1 \sqrt{n}$$

Tổng quát, với tương quan $\rho$ giữa các vùng và độ lệch chuẩn mỗi vùng $\sigma$:

$$\sigma_{gộp} = \sigma\sqrt{n + n(n-1)\rho}$$

Tỷ lệ tồn kho an toàn khi gộp thành một kho so với tổng $n$ kho:

| $\rho$ | 2 kho → 1 | 3 kho → 1 | 4 kho → 1 |
|---|---|---|---|
| 0 | 0,707 | 0,577 | 0,500 |
| 0,3 | 0,806 | 0,730 | 0,689 |
| 0,7 | 0,922 | 0,894 | 0,880 |
| 1 | 1,000 | 1,000 | 1,000 |

**Đọc bảng**: gộp 4 kho chỉ tiết kiệm được 50% tồn kho đệm khi nhu cầu hoàn toàn độc lập. Nếu cầu tương quan 0,7 (khuyến mãi toàn quốc, mùa Tết), chỉ tiết kiệm 12%. **Lỗi thường gặp**: áp $\sqrt{n}$ máy móc cho cả tồn kho chu kỳ hoặc khi cầu tương quan. Công thức cũng giả định lead time và mức phục vụ không đổi giữa các phương án. Chi tiết tồn kho an toàn, lead time biến động, fill rate ở [10-inventory-optimization.md](./10-inventory-optimization.md).

### 2.6. Đánh đổi tổng chi phí và mức dịch vụ

**Tại sao dùng tổng chi phí?** Vì tối ưu một khoản thường đẩy chi phí sang khoản khác: chở đầy container làm cước rẻ nhưng tồn kho tăng; dời sản xuất sang nơi lương thấp làm lead time và vốn đọng tăng. Khái niệm "tổng chi phí logistics" được Lewis, Culliton và Steele đề xuất trong nghiên cứu về vận tải hàng không năm 1956.

| Khoản | Gồm gì | Hay bị bỏ sót |
|---|---|---|
| Mua/sản xuất | Đơn giá, khuôn, thiết lập | Phế phẩm, kiểm hàng |
| Vận tải | Chặng chính, trung chuyển, giao cuối | Xe rỗng chiều về, phụ phí |
| Kho | Thuê, người, thiết bị, điện | Hàng hư, mất |
| Tồn kho | Lãi vốn, bảo hiểm, lỗi thời | Lãi vốn (xem [../3-financial-management/06-working-capital-management.md](../3-financial-management/06-working-capital-management.md)) |
| Điều phối thị trường | Mất đơn, giảm giá thanh lý | Gần như luôn bị bỏ |
| Rủi ro | Gián đoạn, phạt giao trễ | Xác suất thấp, hậu quả lớn |

**Ràng buộc dịch vụ đi trước chi phí**: nếu khách hệ thống bán lẻ yêu cầu giao trong 48 giờ và phạt khi trễ, phương án rẻ hơn nhưng giao 4 ngày là phương án không hợp lệ, không phải "rẻ hơn".

### 2.7. Tự làm hay thuê ngoài ở cấp mạng lưới (Make-or-Buy)

Ở đây là câu hỏi cấu trúc: công ty sở hữu khâu nào (nhà máy, kho, đội xe), khâu nào giao cho bên khác. Cách chọn nhà cung cấp cụ thể xem [02-procurement-and-sourcing.md](./02-procurement-and-sourcing.md); 3PL/4PL xem [03-logistics-and-distribution.md](./03-logistics-and-distribution.md).

**Ba lăng kính (cần đủ cả ba)**:

1. **Chi phí hòa vốn**: tự làm có chi phí cố định $F$, biến phí $v$; thuê ngoài có đơn giá $p$:

$$Q^{*} = \frac{F}{p - v}$$

2. **Chi phí giao dịch** (Ronald Coase, 1937; Oliver Williamson): tài sản càng chuyên dụng cho một khách, bất định càng cao, tần suất càng lớn thì rủi ro bị "bắt chẹt" khi thuê ngoài càng cao, nghiêng về tự làm hoặc hợp đồng dài hạn.
3. **Năng lực cốt lõi** (Prahalad & Hamel, 1990): giữ thứ tạo khác biệt và khó bắt chước, thuê thứ thị trường làm tốt hơn.

**Phê bình**: ranh giới "cốt lõi" hay bị xác định sai. Thuê ngoài dần các khâu "không quan trọng" có thể làm mất năng lực thiết kế hoặc tạo đối thủ từ chính nhà thầu. Phía kia, tự làm giữ công suất nhàn rỗi khi cầu giảm.

**Ví dụ (giả định minh họa): tự thổi chai hay mua chai?** Đầu tư dây chuyền 4,5 tỷ, khấu hao đều 5 năm = 75 triệu/tháng; biến phí 1.900 đ/chai; mua ngoài 2.600 đ/chai.

- Hòa vốn kế toán: 75.000.000 / (2.600 - 1.900) = **107.143 chai/tháng**.
- Nhưng tiền có giá thời gian. Với suất chiết khấu 12%/năm, dòng tiết kiệm đều 5 năm, hòa vốn NPV = 4,5 tỷ / (3,605 x 12 x 700) = **148.612 chai/tháng**.

| Sản lượng (chai/tháng) | 60.000 | 100.000 | 150.000 | 200.000 |
|---|---|---|---|---|
| NPV 5 năm của "tự làm" (tỷ đ) | -2,68 | -1,47 | +0,04 | +1,56 |

Điểm hòa vốn theo NPV cao hơn kế toán 39%: chỉ nhìn khấu hao sẽ quyết định đầu tư quá sớm (xem [../3-financial-management/02-capital-budgeting.md](../3-financial-management/02-capital-budgeting.md)). Tính toán chưa gồm thuế, giá trị thanh lý, rủi ro đổi mẫu chai.

### 2.8. Bất định, khả năng phục hồi và các khung mô tả quy trình

- Mạng lưới tối ưu chi phí trên giấy thường **mỏng**: một nhà máy, một nhà cung cấp. Cộng chi phí kịch bản gián đoạn vào so sánh; chi tiết TTR/TTS và đa nguồn ở [11-supply-chain-risk-and-resilience.md](./11-supply-chain-risk-and-resilience.md).
- Khuếch đại đơn hàng phụ thuộc số tầng và lead time; thiết kế ít tầng, lead time ngắn làm dịu nó ([09-bullwhip-effect.md](./09-bullwhip-effect.md)).
- **SCOR** là khung mô tả quy trình chuỗi cung ứng. Nhiều tài liệu vẫn dạy bộ Plan - Source - Make - Deliver - Return (- Enable); ASCM đã công bố **SCOR Digital Standard** (2022) với cách tổ chức mới (Orchestrate, Plan, Order, Source, Transform, Fulfill, Return). Chi tiết chỉ số ở [12-performance-measurement-and-sop.md](./12-performance-measurement-and-sop.md).

### 2.9. Những hiểu lầm cần sửa

| Hiểu lầm | Thực tế |
|---|---|
| "Chuỗi tốt là chuỗi rẻ nhất" | Rẻ nhất cho sản phẩm sáng tạo thường đắt nhất sau khi tính thiếu và ế |
| "Đặt kho ở trọng tâm bản đồ là tối ưu" | Trọng tâm trung bình không tối thiểu tổng khoảng cách (mục 2.4.1) |
| "Gộp kho luôn giảm tồn $\sqrt{n}$" | Chỉ đúng khi cầu độc lập và các giả định khác giữ nguyên |
| "Trì hoãn luôn lời" | Phải trừ chi phí công đoạn muộn (mục 3.4) |
| "Sản xuất gần khách luôn tốt hơn" | Tùy độ bất định, biên và giá thanh lý (mục 3.1) |
| "Mô hình tối ưu cho đáp án" | Đáp án chỉ tốt bằng dữ liệu và giả định đầu vào |

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Zara (Inditex) - trả thêm cho tốc độ ở đúng phần hàng

#### Bối cảnh

Inditex (Tây Ban Nha) sở hữu Zara. Mô hình được phân tích nhiều, đặc biệt trong Ferdows, Lewis & Machuca, "Rapid-Fire Fulfillment", *Harvard Business Review*, 11/2004: thiết kế và sản xuất phần hàng nhạy xu hướng gần trụ sở, trung tâm logistics tập trung, giao cửa hàng đều đặn với tần suất cao (bài mô tả hai lần mỗi tuần tại thời điểm đó), chấp nhận công suất dư.

#### Số liệu công bố

| Chỉ tiêu | Giá trị | Nguồn / ghi chú |
|---|---|---|
| Doanh thu năm tài chính 2025 (kết thúc 31/01/2026) | khoảng 39,9 tỷ EUR, tăng 3,2% | Báo cáo kết quả Inditex, qua báo chí |
| Lợi nhuận ròng 2025 | khoảng 6,22 tỷ EUR | như trên |
| Số nhà máy trong chuỗi (mọi công đoạn) | 6.684 tại 49 thị trường | Báo cáo 2025, qua Modaes |
| Nhà sản xuất thành phẩm ở gần (Tây Ban Nha, Bồ Đào Nha, Thổ Nhĩ Kỳ, Morocco...) | khoảng 50% | Trang hỏi đáp Inditex (thông tin cũ, cần đối chiếu) |

Hai điểm cần lưu ý: số "6.684 nhà máy" gồm cả kéo sợi, dệt nên không đại diện nơi may; và tỷ lệ "gần" không được xác nhận cho 2025. Phần lớn nhà máy tính mọi công đoạn nằm ở châu Á, nên Zara là **mạng lai**, không phải "sản xuất tất cả tại Tây Ban Nha".

#### Phân tích từng bước

Để hiểu *tại sao* trả thêm cho sản xuất gần, dựng một SKU **giả định minh họa** (không phải số của Inditex): giá bán 500 (đơn vị tiền), nhu cầu trung bình 10.000 chiếc; nguồn xa giá vốn 150, nguồn gần giá vốn cao hơn nhưng sai số dự báo nhỏ hơn vì đặt muộn.

**Bước 1** - Với giá thanh lý 75, độ lệch chuẩn xa 5.000, gần 2.000, giá vốn gần 180 (+20%): lợi nhuận kỳ vọng xa 2.949.316, gần 2.931.588. **Gần thua nhẹ.**

**Bước 2** - Tính giá vốn gần tối đa còn đáng trả:

| Giá thanh lý | Độ lệch chuẩn xa / gần | Giá vốn gần tối đa | Phần bù tối đa so với 150 |
|---|---|---|---|
| 75 | 5.000 / 2.000 | 178,4 | +19,0% |
| 50 | 5.000 / 2.000 | 185,6 | +23,8% |
| 50 | 6.000 / 1.500 | 205,5 | +37,0% |

**Bước 3** - Đọc kết quả: hàng càng khó dự báo, thanh lý càng rẻ, thì phần bù cho sản xuất gần càng đáng. Với hàng cơ bản, biến động thấp, phần bù gần bằng 0.

#### Diễn giải kinh doanh

Lợi thế không đến từ một công đoạn riêng lẻ mà từ **hệ nhất quán**: thiết kế nhanh, lô nhỏ, giao thường xuyên, cửa hàng phản hồi dữ liệu, chấp nhận công suất dư. Sao chép một mảnh (chẳng hạn chỉ giao hàng nhiều lần) mà vẫn đặt lô lớn từ xa thì chỉ thêm chi phí.

**Phê bình**: mô hình thời trang nhanh bị chỉ trích về môi trường và điều kiện lao động trong ngành (xem [08-sustainable-supply-chain.md](./08-sustainable-supply-chain.md)); nhiều đối thủ có chuỗi khác vẫn tăng trưởng; không thể quy toàn bộ kết quả tài chính cho chuỗi cung ứng.

#### Bài học và hành động

- Tách danh mục: phần cơ bản đặt xa và rẻ, phần thời trang đặt gần và nhỏ.
- Tính "phần bù tốc độ tối đa" trước khi đàm phán với xưởng gần.
- SME may mặc: giữ vải mộc (đẩy), cắt may theo tín hiệu bán tuần đầu (kéo).

### 3.2. Case study thất bại: Target Canada (2013-2015)

#### Bối cảnh

Target (Mỹ) mở chuỗi ở Canada từ năm 2013 với quy mô lớn ngay từ đầu. Ngày 15/01/2015 công ty công bố ngừng hoạt động và Target Canada xin bảo hộ theo luật CCAA.

#### Số liệu công bố (thông cáo Target, 15/01/2015)

| Chỉ tiêu | Giá trị |
|---|---|
| Số cửa hàng đóng | 133 |
| Số nhân viên bị ảnh hưởng | khoảng 17.600 |
| Lỗ trước thuế từ hoạt động ngừng, quý 4/2014 | khoảng 5,4 tỷ USD |
| Chi phí tiền mặt để đóng | 500-600 triệu USD |
| Thời điểm sớm nhất Target thấy có thể có lãi | 2021 |

Báo chí và các phân tích ghi nhận kệ trống, trục trặc ở trung tâm phân phối (do một nhà thầu logistics vận hành) và vấn đề dữ liệu trong hệ thống SAP mới. Con số "chỉ khoảng 30% dữ liệu sản phẩm chính xác" được dẫn lại từ bài điều tra của *Canadian Business* (nguồn thứ cấp; cần đối chiếu bài gốc). Công ty cũng nêu kết quả mùa lễ hội không đạt; nguyên nhân thất bại được tranh luận (giá, kỳ vọng khách hàng, tốc độ mở, chuỗi cung ứng), không chỉ một yếu tố.

#### Phân tích từng bước

**Bước 1 - Quy mô rủi ro.** 5,4 tỷ / 133 ≈ 40,6 triệu USD mỗi cửa hàng (tính số học đơn giản, không phải chi phí thật của từng cửa hàng); 17.600 / 133 ≈ 132 người mỗi cửa hàng.

**Bước 2 - Ba thay đổi đồng thời.** Thị trường mới, mạng kho mới, hệ thống ERP mới. Mỗi cái đã đủ rủi ro; chồng lên nhau thì khó tách lỗi.

**Bước 3 - Chuỗi nhân quả (diễn giải của người viết dựa trên báo chí).**

```
Dữ liệu chủ sai (kích thước, đơn vị, tiền tệ)
   → Hệ thống đặt hàng và xếp kho tính sai
      → Hàng ứ ở kho, kệ trống ở cửa hàng
         → Khách thất vọng → doanh số thấp → không chịu nổi chi phí cố định
```

**Bước 4 - Điều có thể làm khác (giả thuyết phản chứng, không kiểm chứng được).** Mở theo đợt nhỏ, chạy thử mạng kho với vài cửa hàng, kiểm tra dữ liệu chủ bắt buộc trước khi vận hành, có tiêu chí dừng giữa các đợt.

#### Diễn giải kinh doanh

Mạng lưới là một hệ: số cửa hàng, công suất kho, dữ liệu và con người phải lớn cùng nhịp. Tốc độ mở rộng là một quyết định thiết kế, không chỉ là quyết định bất động sản.

#### Bài học và hành động

- Trước khi mở kho hoặc chuyển hệ thống: kiểm mẫu dữ liệu chủ (kích thước, trọng lượng, quy cách, lead time) và đặt ngưỡng đạt tối thiểu.
- Mở theo đợt với tiêu chí đi/dừng (tỷ lệ có hàng, độ chính xác tồn kho).
- Không thay đổi quá nhiều biến số cùng lúc. Xem [../6-operations-management/06-project-management.md](../6-operations-management/06-project-management.md).

### 3.3. Case study Việt Nam: Bách Hóa Xanh - thiết kế lại mạng cửa hàng rồi mở lại theo mật độ

#### Bối cảnh

Bách Hóa Xanh (BHX) là chuỗi siêu thị nhỏ bán thực phẩm tươi và hàng tiêu dùng của MWG (Thế Giới Di Động). Hàng tươi đòi hỏi kho và vận tải gần cửa hàng, nên mật độ mạng lưới quyết định chi phí.

#### Số liệu công bố (báo chí dẫn công bố MWG; cần đối chiếu báo cáo gốc)

| Thời điểm | Sự kiện / chỉ tiêu |
|---|---|
| Cuối 4/2022 | khoảng 2.140 cửa hàng |
| Cuối 8/2022 | khoảng 1.726 cửa hàng; doanh thu bình quân khoảng 1,36 tỷ đ/cửa hàng/tháng (TheLEADER, 27/09/2022) |
| Năm 2025 | lãi khoảng 710 tỷ đ (24HMoney, 11/02/2026) |
| Nửa đầu 2026 | doanh thu 28.300 tỷ đ, tăng 25%; mở mới 632 cửa hàng; lãi ở cấp cửa hàng sau khi phân bổ logistics (Stockbiz, 15/07/2026) |
| Cuối 6/2026 | 3.191 cửa hàng (Tuổi Trẻ, 05/08/2026) |

Ngoài ra, theo báo chí, chuỗi mở trung tâm phân phối theo vùng cửa hàng đến đâu, và chuyển giao hàng online từ kho trung tâm sang giao từ siêu thị gần khách. Số lượng kho, bán kính phục vụ, tỷ lệ chi phí logistics theo năm: **không tìm được số công bố đáng tin**.

#### Phân tích từng bước

**Bước 1 - Thu gọn.** Từ 2.140 xuống 1.726 là giảm 414 cửa hàng (19,3%). Đồng thời đổi layout và danh mục (các bài phân tích nêu tập trung vào 2.000-3.000 SKU).

**Bước 2 - Vì sao mạng lưới liên quan đến lãi.** Cửa hàng xa kho, doanh số thấp làm xe tải giao non đầy, hàng tươi hỏng nhiều. Đóng điểm yếu làm doanh số trung bình tăng và chi phí giao mỗi đồng doanh thu giảm (đây là **giải thích cơ chế**, không phải số MWG công bố theo từng khoản).

**Bước 3 - Mở lại.** Ước tính thô: doanh thu bình quân nửa đầu 2026 ≈ 28.300 / 6 tháng / số cửa hàng trung bình (khoảng 2.875, lấy đầu kỳ 2.559 = 3.191 - 632, bỏ qua số đóng) ≈ 1,6 tỷ đ/cửa hàng/tháng. Con số này **không so trực tiếp** được với 1,36 tỷ của 2022 vì định nghĩa, mùa vụ và giá khác nhau.

#### Diễn giải kinh doanh

Trình tự đáng học: sửa đơn vị kinh tế ở cấp điểm, rồi mới nhân rộng, và nhân rộng theo cụm quanh kho. Không kết luận được chiến lược này "luôn đúng": việc mở ra vùng xa hơn (miền Trung, miền Bắc) làm doanh thu mỗi điểm và chi phí kho khác đi, là rủi ro chính cần theo dõi.

#### Bài học và hành động

- Theo dõi theo cụm: doanh thu/điểm, khoảng cách tới kho, tỷ lệ đầy xe, hao hụt hàng tươi.
- Mật độ trước, phủ rộng sau.
- Đóng điểm không đạt ngưỡng là quyết định thiết kế bình thường, cần ngưỡng đặt trước.

### 3.4. Case study SME Việt Nam (giả định minh họa): Gia vị An Phát - một, hai hay ba kho?

#### Bối cảnh

An Phát (hư cấu), xưởng nước chấm và gia vị ở Bình Dương, bán toàn quốc qua đại lý và siêu thị. Hiện chỉ có kho tại TP.HCM/Bình Dương. Đại lý miền Bắc than giao 4-5 ngày. Ban giám đốc đề xuất mở kho Đà Nẵng và Hà Nội.

#### Dữ liệu (giả định minh họa)

| Vùng | Nhu cầu (thùng/tháng) | Độ lệch chuẩn (thùng/tháng) | Tỷ trọng |
|---|---|---|---|
| Nam | 14.000 | 2.100 | 53,8% |
| Trung | 4.000 | 900 | 15,4% |
| Bắc | 8.000 | 1.600 | 30,8% |

| Kho | Trung chuyển từ xưởng (đ/thùng) | Giao Nam / Trung / Bắc (đ/thùng) | Cố định (triệu đ/tháng) | Lead time bổ sung |
|---|---|---|---|---|
| HCM | 0 | 9.000 / 24.000 / 38.000 | 180 | 0,25 tháng |
| Đà Nẵng | 11.000 | 24.000 / 9.000 / 23.000 | 110 | 0,4 tháng |
| Hà Nội | 17.000 | 38.000 / 23.000 / 9.000 | 150 | 0,5 tháng |

Giá vốn 170.000 đ/thùng; phí giữ tồn 2%/tháng; mức phục vụ chu kỳ 95% ($z = 1{,}645$); tương quan cầu giữa vùng 0,2; tồn chu kỳ = nửa một tuần nhu cầu; bốc xếp 3.500 đ/thùng.

#### Phân tích từng bước

**Bước 1 - Mỗi vùng lấy hàng từ kho rẻ nhất** (trung chuyển + giao).

**Bước 2 - Tính tổng chi phí tháng** = vận tải + cố định + bốc xếp + chi phí giữ tồn (tồn an toàn $z\sigma\sqrt{LT}$ ở mỗi kho + tồn chu kỳ). Vì bốc xếp 3.500 đ x 26.000 thùng = 91 triệu giống nhau ở mọi phương án, nó không đổi thứ hạng.

| Phương án | Vận tải | Cố định | Giữ tồn | Tổng (gồm bốc xếp) |
|---|---|---|---|---|
| Chỉ HCM | 526,0 | 180 | 20,1 | **817,1** |
| HCM + Hà Nội | 430,0 | 330 | 24,2 | 875,2 |
| HCM + Đà Nẵng | 478,0 | 290 | 23,9 | 882,9 |
| HCM + Đà Nẵng + Hà Nội | 414,0 | 440 | 26,4 | 971,4 |

(triệu đồng/tháng; phương án không có kho HCM đắt hơn hẳn: từ 1.065 đến 1.403.)

**Bước 3 - Kết luận sơ bộ.** Ba kho đắt nhất dù vận tải rẻ nhất: tiết kiệm vận tải 112 triệu không bù nổi 260 triệu chi phí cố định thêm và tồn kho tăng.

**Bước 4 - Tìm điểm hòa vốn cho kho Hà Nội.** Tăng cầu miền Bắc 1,5 lần (12.000): chỉ HCM 984,8; hai kho tự vận hành 994,9. Tăng 2 lần (16.000): 1.152,5 so với 1.114,6, kho Hà Nội thắng. Điểm hòa vốn khoảng **12.844 thùng/tháng** (bằng vận tải tiết kiệm 12.000 đ/thùng so với chi phí cố định 150 triệu cộng tồn kho thêm).

**Bước 5 - Phương án "thuê 3PL tại Hà Nội".** Báo giá giả định: 20 triệu cố định + 12.000 đ/thùng, thay cho kho riêng (150 triệu + 3.500 đ/thùng).

| Sản lượng miền Bắc | Chỉ HCM | Hai kho tự vận hành | Hai kho, Hà Nội thuê 3PL |
|---|---|---|---|
| 8.000 | 817,1 | 875,2 | **813,2** |
| 10.000 | 900,9 | 935,1 | **890,1** |
| 12.000 | 984,8 | 994,9 | **966,9** |
| 16.000 | 1.152,5 | **1.114,6** | 1.120,6 |

So với chỉ HCM, 3PL bắt đầu rẻ hơn từ khoảng 6.892 thùng/tháng. Giữa 3PL và kho riêng, điểm hòa vốn là $(150-20)$ triệu $/ (12.000 - 3.500)$ ≈ **15.294 thùng/tháng**.

**Bước 6 - Độ nhạy tương quan.** Đổi $\rho$ từ 0 đến 1, tổng chi phí của ba phương án chính (chỉ HCM; HCM+HN tự vận hành; ba kho, chưa gồm bốc xếp) chỉ đổi 724,8→729,9; 783,8→785,8; 880,4. Ở đây tồn kho chỉ chiếm vài phần trăm, nên quyết định do **cước và chi phí cố định** chi phối. Đừng mở cuộc tranh luận $\sqrt{n}$ khi nó không đổi kết quả.

**Bước 7 - Thử trì hoãn dán nhãn.** An Phát bán 5 biến thể (nhãn/quy cách) cùng thể tích, độ lệch chuẩn 900/700/500/400/300 thùng, tổng cầu 8.000. Nếu giữ chai chưa dán nhãn và dán theo đơn (lead time công đoạn 1 tháng cho phép so sánh):

| Tương quan giữa biến thể | Tồn an toàn tách riêng | Tồn gộp | Tiết kiệm phí giữ/tháng | Phí dán tối đa chịu được (đ/thùng) |
|---|---|---|---|---|
| 0 | 4.606 | 2.207 | 8,16 triệu | 1.019 |
| 0,3 | 4.606 | 3.126 | 5,03 triệu | 629 |

Nếu dán muộn tốn thêm 1.500 đ/thùng (12 triệu/tháng cho 8.000 thùng), trì hoãn **lỗ**, trừ khi giảm được thêm hàng hết hạn, hàng lỗi mốt nhãn. Chỉ trì hoãn 3 biến thể bán chậm (3.000 thùng) cũng chỉ chịu được 589-919 đ/thùng.

#### Diễn giải kinh doanh

"Mở thêm kho để giao nhanh" nghe hợp lý nhưng ở quy mô hiện tại lợi thế chi phí của phương án 3PL chỉ khoảng 3,9 triệu/tháng so với giữ một kho: **sai số dữ liệu đủ lớn để đảo kết luận**. Giá trị thật của 3PL Hà Nội là thời gian giao (giả định từ 4-5 ngày xuống 1-2 ngày) và khả năng rút lui.

#### Bài học và hành động

- Thuê 3PL Hà Nội thử 6 tháng, hợp đồng có điều khoản kết thúc, đo: thời gian giao, đơn đúng hạn, hao hụt, doanh số đại lý Bắc.
- Đặt trước ngưỡng: cầu Bắc ≥ 15.300 thùng/tháng ổn định 2 quý thì xét kho riêng; dưới 6.900 thì đóng.
- Chưa mở kho Đà Nẵng. Chưa trì hoãn nhãn nếu chưa đo được phí dán thật.

#### Giới hạn của mô hình này

Cầu trung bình tháng, không xét mùa Tết; cước đơn giá cố định theo thùng (thực tế theo tải trọng, xem [03-logistics-and-distribution.md](./03-logistics-and-distribution.md)); không tính chi phí chuyển đổi, thuế, hạn dùng, tăng doanh số nhờ giao nhanh; lead time cố định.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

| Tuần | Việc | Sản phẩm đầu ra |
|---|---|---|
| 1-2 | Xác định khách mục tiêu và mức dịch vụ (ngày giao, tỷ lệ có hàng) | Bảng mức dịch vụ theo nhóm khách |
| 3-5 | Gom dữ liệu 12 tháng: SKU x tỉnh x tháng, trọng lượng, thể tích, cước, giá thuê | Bảng dữ liệu gốc đã kiểm mẫu |
| 6 | Phân loại SKU (mục 2.2) | Nhóm hiệu quả / đáp ứng / lai |
| 7-8 | Dựng 3-4 phương án mạng, gồm "giữ nguyên" và "thuê 3PL" | Bảng tổng chi phí |
| 9 | Độ nhạy: cầu ±30%, cước +20%, mất nguồn chính | Danh sách điều kiện đảo quyết định |
| 10-13 | Thí điểm vùng nhỏ, đo, quyết định | Biên bản đi/dừng |

### 4.2. Quy tắc ngón tay cái (kiểm lại bằng số)

- Dưới khoảng vài chục tỷ doanh thu, ưu tiên thuê 3PL/kho ngắn hạn hơn đầu tư kho riêng; giữ quyền rút lui.
- Ít SKU chủ lực và cầu ổn định: tối ưu chi phí. Nhiều mẫu mới, mùa vụ: tối ưu tốc độ.
- Đừng dùng một chính sách tồn kho cho mọi SKU.
- Nhà cung cấp duy nhất cho linh kiện then chốt: tính chi phí dừng máy trước khi mừng vì giá tốt.
- Ghi mọi giả định của mô hình ở một trang để 6 tháng sau kiểm lại.

### 4.3. Sai lầm phổ biến của SME Việt Nam

| Sai lầm | Hậu quả | Cách sửa |
|---|---|---|
| Thiết kế theo đại lý lớn nhất | Đại lý đổi nguồn, mạng lưới thành gánh nặng | Tính kịch bản mất khách lớn |
| Mở kho theo cảm giác "giao nhanh" | Chi phí cố định nuốt lãi | Tính hòa vốn, thử bằng 3PL |
| Bỏ qua tồn kho và vốn lưu động | Lãi trên giấy, thiếu tiền | Tính lãi vốn cho tồn |
| Chọn xưởng rẻ cho hàng theo trào lưu | Ế đúng lúc hết trend | Tính chi phí điều phối thị trường |
| Sao chép mô hình tập đoàn | Không đủ quy mô và kỷ luật | Lấy logic, không lấy hình thức |

---

## V. Tools & Templates

### 5.1. Công cụ (giá kiểm tra ngày 12/2026, cần xác nhận lại với nhà cung cấp)

| Công cụ | Dùng để | Chi phí |
|---|---|---|
| Excel + Solver | Mô hình phương án nhỏ (bản chuẩn giới hạn 200 biến, 100 ràng buộc) | Có trong Excel |
| OpenSolver | Bài toán lớn hơn trong Excel | Mã nguồn mở, miễn phí |
| Google OR-Tools / PuLP (Python) | MILP vị trí kho, định tuyến | Miễn phí |
| QGIS | Vẽ bản đồ khách hàng, khoảng cách | Miễn phí |
| anyLogistix | Mô phỏng và tối ưu mạng lưới | Trang tổng hợp nêu khác nhau (khoảng 1.200 USD/tháng hoặc từ 21.800 USD/năm), cần hỏi hãng |
| AIMMS SC Navigator, Coupa Supply Chain Design | Cấp doanh nghiệp lớn | Theo báo giá |

Đa số SME chỉ cần Excel và dữ liệu sạch.

### 5.2. Script tối thiểu: liệt kê mọi tổ hợp kho

Đoạn dưới tính lại bảng ở mục 3.4 (dữ liệu giả định minh họa). Không cần thư viện ngoài.

```python
from itertools import combinations
from math import sqrt
from statistics import NormalDist

dem = {"Nam": 14000, "Trung": 4000, "Bac": 8000}
sd = {"Nam": 2100, "Trung": 900, "Bac": 1600}
linehaul = {"HCM": 0, "DN": 11000, "HN": 17000}
out = {"HCM": {"Nam": 9000, "Trung": 24000, "Bac": 38000},
       "DN": {"Nam": 24000, "Trung": 9000, "Bac": 23000},
       "HN": {"Nam": 38000, "Trung": 23000, "Bac": 9000}}
fixed = {"HCM": 180e6, "DN": 110e6, "HN": 150e6}
lead = {"HCM": 0.25, "DN": 0.4, "HN": 0.5}
z, rho, cogs, hold, handling = NormalDist().inv_cdf(0.95), 0.2, 170000, 0.02, 3500

def total(dcs):
    assign = {r: min(dcs, key=lambda d: linehaul[d] + out[d][r]) for r in dem}
    transport = sum(dem[r] * (linehaul[assign[r]] + out[assign[r]][r]) for r in dem)
    stock = 0.0
    for d in dcs:
        rs = [r for r in dem if assign[r] == d]
        var = sum(sd[a] * sd[b] * (1 if a == b else rho) for a in rs for b in rs)
        stock += z * sqrt(var * lead[d]) + sum(dem[r] for r in rs) * 0.25 / 2
    return (transport + sum(fixed[d] for d in dcs) + stock * cogs * hold
            + handling * sum(dem.values()))

for k in (1, 2, 3):
    for dcs in combinations(["HCM", "DN", "HN"], k):
        print(dcs, round(total(dcs) / 1e6, 1))
```

### 5.3. Template: Phiếu thiết kế một trang

```
THIẾT KẾ CHUỖI CUNG ỨNG - [Sản phẩm/nhóm SKU] - [ngày]
Khách & lời hứa dịch vụ : giao trong __ ngày; có hàng __%
Loại nhu cầu            : hiệu quả / đáp ứng / lai (điểm __/10)
Điểm phân tách          : ___
Nguồn & sản xuất        : tự làm / thuê; nguồn chính, nguồn dự phòng
Kho                     : số lượng, vị trí, ai vận hành
Tổng chi phí/tháng      : vận tải | kho | tồn | điều phối | rủi ro
Giả định then chốt      : 1) 2) 3)
Ngưỡng đổi thiết kế     : khi ___ thì ___
Người chịu trách nhiệm / ngày xem lại
```

### 5.4. Bảng so sánh phương án

| Cột | Giữ nguyên | P1 | P2 | P3 |
|---|---|---|---|---|
| Tổng chi phí/tháng | | | | |
| % đơn giao đúng hạn (ước) | | | | |
| Vốn đầu tư ban đầu | | | | |
| Chi phí chuyển đổi | | | | |
| Khả năng rút lui (1-5) | | | | |
| Kịch bản xấu nhất | | | | |

---

## VI. Bài tập thực hành

### A. Tính toán

**Bài 1.** Xưởng có 4 kho vùng, mỗi vùng độ lệch chuẩn nhu cầu 100 đơn vị, lead time như nhau. Gộp thành 1 kho: tồn an toàn còn bao nhiêu phần trăm nếu (a) $\rho = 0$, (b) $\rho = 0{,}7$?

**Bài 2.** Tự làm: chi phí cố định 75 triệu/tháng, biến phí 1.900 đ; mua 2.600 đ. Sản lượng 90.000 chai/tháng thì chọn gì theo tiêu chí kế toán?

**Bài 3.** Trong mục 3.4, miền Bắc 10.000 thùng. Phương án nào rẻ nhất và chênh bao nhiêu so với "chỉ HCM"?

### B. Phân tích

**Bài 4.** Một thương hiệu nước mắm bán ổn định quanh năm, biên 12%, muốn chuyển sang "chuỗi nhanh" với 5 kho tỉnh. Bạn hỏi gì trước?

**Bài 5.** Vì sao trọng tâm trung bình có thể đặt kho ở nơi ít khách? Khi nào nên nghĩ đến hai kho?

**Bài 6.** Nêu hai điều kiện khiến trì hoãn dán nhãn đáng làm ở An Phát.

### Đáp án

1. (a) $\sqrt{4}/4 = 50\%$. (b) $\sqrt{4 + 12\times0{,}7}/4 = \sqrt{12{,}4}/4 = 88{,}0\%$.
2. Hòa vốn 107.143 chai; ở 90.000, tự làm tốn 75 + 1.900 x 90.000 = 246 triệu, mua tốn 234 triệu: **mua**. Theo NPV (mục 2.7) càng nên mua.
3. HCM + Hà Nội thuê 3PL: 890,1 so với 900,9, rẻ hơn 10,8 triệu/tháng.
4. Khách có trả thêm cho giao nhanh không; CV nhu cầu; tỷ lệ thiếu/ế; chi phí cố định 5 kho so với tiết kiệm cước; thử bằng 3PL. Sản phẩm chức năng, biên thấp: nghiêng về hiệu quả.
5. Vì nó lấy trung bình tọa độ, với hai cụm cầu cách xa thì trung bình nằm giữa. Nghĩ đến hai kho khi cầu chia hai cực và phần cước tiết kiệm vượt chi phí cố định + tồn kho thêm.
6. Phí dán muộn thấp hơn khoảng 630 đ/thùng (với $\rho = 0{,}3$); hoặc có lợi ích thêm (giảm hàng hết hạn, nhãn lỗi mốt) bù phần chênh. Nên đo trước ở 3 biến thể bán chậm.

---

## PHỤ LỤC: CHECKLIST THIẾT KẾ CHUỖI CUNG ỨNG TỔNG HỢP

### Chiến lược và sản phẩm

□ Đã viết lời hứa dịch vụ theo nhóm khách (ngày giao, tỷ lệ có hàng)
□ Đã phân loại SKU: hiệu quả, đáp ứng, lai; đã xét bất định phía cung
□ Chiến lược chuỗi cùng hướng chiến lược cạnh tranh
□ Đã chọn điểm phân tách và lý do

### Mạng lưới

□ Dữ liệu nhu cầu theo vùng đã kiểm mẫu (không chỉ doanh số tiền)
□ Có ít nhất 3 phương án, gồm "giữ nguyên" và "thuê ngoài"
□ Tổng chi phí gồm vận tải, kho, tồn kho, bốc xếp, chuyển đổi
□ Đã kiểm tra mức dịch vụ trước khi so chi phí
□ Đã tính điểm hòa vốn và độ nhạy (cầu, cước, tương quan)
□ Đã thử trọng số chấm vị trí; biết điều kiện đảo thứ hạng
□ Giá thuê, cước lấy từ báo giá hiện hành, ghi ngày

### Make-or-buy và rủi ro

□ Đã xét cả hòa vốn (có chiết khấu), chi phí giao dịch và năng lực cốt lõi
□ Có nguồn dự phòng hoặc đệm cho điểm đơn lẻ
□ Hợp đồng thuê ngoài có điều khoản rút lui, sở hữu dữ liệu, mức dịch vụ

### Triển khai

□ Mở theo đợt, có tiêu chí đi/dừng
□ Dữ liệu chủ đã đạt ngưỡng trước khi đổi hệ thống
□ Đặt ngưỡng xem lại thiết kế (theo sản lượng, thời gian)

### Bảng công thức và khung tổng hợp

| Nội dung | Công thức / khung | Dùng khi | Giới hạn |
|---|---|---|---|
| Fisher / Lee | Loại sản phẩm x bất định cung cầu | Chọn kiểu chuỗi | Bằng chứng không đồng nhất |
| Chi phí điều phối | $LN_{biết\ trước} - LN_{kỳ\ vọng}$ | Định giá tốc độ | Cần ước lượng $\sigma$ |
| Trọng tâm | $\sum w_i x_i / \sum w_i$ | Khoanh vùng | Không tối thiểu tổng khoảng cách |
| Vị trí kho | $\min \sum F_j y_j + \sum c_{ij} x_{ij}$ | Chọn tập kho | Chỉ tốt bằng dữ liệu |
| Gộp tồn kho | $\sigma\sqrt{n + n(n-1)\rho}$ | Số kho | Giả định đồng nhất, cùng lead time |
| Hòa vốn make-or-buy | $Q^* = F/(p-v)$ | Sở hữu hay thuê | Bỏ qua giá trị thời gian của tiền |
| Tổng chi phí | Mua + vận tải + kho + tồn + điều phối + rủi ro | So phương án | Rủi ro khó định lượng |

---

*Tài liệu tham khảo: Fisher, M. L. (1997), "What Is the Right Supply Chain for Your Product?", Harvard Business Review; Lee, H. L. (2002), "Aligning Supply Chain Strategies with Product Uncertainties", California Management Review 44(3); Selldin, E. & Olhager, J. (2007), Supply Chain Management 12(1); Lo, S. M. & Power, D. (2010), Supply Chain Management 15(2); Ferdows, K., Lewis, M. & Machuca, J. (2004), "Rapid-Fire Fulfillment", HBR; Chopra, S. & Meindl, P., Supply Chain Management; Maister, D. (1976), "Centralization of Inventories and the Square Root Law"; Eppen, G. (1979), Management Science 25(5); Lee, H. L., Billington, C. & Carter, B. (1993), Interfaces 23(4); Alderson, W. (1950); Bucklin, L. (1965); Coase, R. (1937); Williamson, O. (1985); Prahalad, C. K. & Hamel, G. (1990), HBR; [Target, thông cáo ngừng hoạt động tại Canada, 15/01/2015](https://corporate.target.com/press/release/2015/01/target-corporation-announces-plans-to-discontinue-canadian-operations); [Inditex, kết quả FY2025](https://www.inditex.com/itxcomweb/api/media/1da2c9d1-dbca-49fb-9563-982a8a27fae6/INDITEXFullYear2025.pdf); [Modaes, nhà máy của Inditex](https://www.modaes.com/global/companies/more-plants-and-farther-away-where-inditexs-factories-will-be-in-2025); [Inditex FAQ](https://www.inditex.com/itxcomweb/es/en/press/frequent-questions); [TheLEADER, BHX 27/09/2022](https://theleader.vn/bach-hoa-xanh-ket-thuc-qua-trinh-tai-cau-truc-d11901.html); [Stockbiz, MWG 6 tháng 2026](https://stockbiz.vn/tin-tuc/mwg-thu-hon-95000-ty-trong-nua-nam-bach-hoa-xanh-cu-mo-cua-hang-la-co-lai/40909024); [Tuổi Trẻ 05/08/2026](https://tuoitre.vn/bach-hoa-xanh-se-xoa-sach-lo-luy-ke-khoang-7000-ti-trong-2-3-nam-toi-de-len-san-100260805164015254.htm); [24HMoney 11/02/2026](https://24hmoney.vn/news/ai-dang-giup-bach-hoa-xanh-cai-thien-bien-loi-nhuan-mang-online-co-loi-hau-chuyen-doi-mo-hinh-logistics-c2a2739011.html); [Báo Pháp luật VN, kho xưởng miền Bắc Q3/2026](https://doanhnhan.baophapluat.vn/nha-kho-xay-san-mien-bac-vuot-3-7-trieu-m2-bac-ninh-va-hai-phong-tiep-tuc-dan-dau.html); [Cushman & Wakefield, công nghiệp miền Nam](https://www.cushmanwakefield.com/vi-vn/vietnam/news/2026/08/southern-vietnam-industrial-real-estate-maintains-stable-fundamentals). Số liệu case SME và ví dụ tính toán là giả định minh họa.*
