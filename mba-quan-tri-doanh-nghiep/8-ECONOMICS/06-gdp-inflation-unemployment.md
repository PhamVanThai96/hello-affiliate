# 06. GDP, Lạm phát và Thất nghiệp (GDP, Inflation, Unemployment) - Đọc số liệu vĩ mô để quyết định giá, lương và tồn kho

> **Mục tiêu**: Hiểu bản chất ba chỉ số vĩ mô quan trọng nhất (chúng đo cái gì, tính thế nào, tại sao lại tính như vậy, và chỗ nào dễ bị đọc sai), nắm quan hệ giữa chúng (Fisher, đường Phillips, quy luật Okun), rồi chuyển số liệu công bố thành quyết định cụ thể của SME: tăng giá bao nhiêu, tăng lương bao nhiêu, trữ hàng hay không, vay hay chờ.

*Số liệu vĩ mô trong bài được tra cứu ngày 11/12/2026. Số liệu thống kê có thể được đánh giá lại; số liệu pháp lý và thuế cần đối chiếu văn bản hiện hành trước khi áp dụng.*

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST VĨ MÔ TỔNG HỢP](#phụ-lục-checklist-gdp-lạm-phát-thất-nghiệp-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà ba chỉ số này giải quyết

Một chủ xưởng thực phẩm nhìn sổ và thấy doanh thu năm nay tăng 9%. Câu hỏi thật sự là:

- Mình bán được **nhiều hàng hơn**, hay chỉ **bán đắt hơn**? (cần chỉ số giá)
- Thị trường chung tăng bao nhiêu, mình đang **thắng hay mất thị phần**? (cần GDP)
- Năm tới tuyển người dễ hay khó, phải trả lương tăng bao nhiêu để giữ được thợ? (cần thị trường lao động)
- Vay 10%/năm là đắt hay rẻ? (cần lãi suất thực, tức lãi suất trừ lạm phát)

| Chỉ số | Câu hỏi nó trả lời | Quyết định SME liên quan |
|---|---|---|
| GDP thực và tốc độ tăng | Miếng bánh chung to lên bao nhiêu? | Mục tiêu doanh số, đầu tư mở rộng |
| CPI, lạm phát cơ bản | Giá cả tăng nhanh thế nào? | Định giá, hợp đồng, điều chỉnh lương |
| Thất nghiệp, thu nhập lao động | Thị trường lao động căng hay lỏng? | Tuyển dụng, lương, tự động hóa |
| Lãi suất thực | Vốn thực sự đắt bao nhiêu? | Vay, trữ hàng, trả chậm |

### 1.2. GDP là gì và tại sao phải định nghĩa chặt như vậy

**GDP (Gross Domestic Product, tổng sản phẩm trong nước)** là giá trị thị trường của toàn bộ hàng hóa và dịch vụ **cuối cùng** được sản xuất **trong lãnh thổ** một quốc gia, trong **một thời kỳ**.

Mỗi cụm từ in đậm đều chặn một lỗi đo lường:

| Cụm từ | Tại sao cần | Ví dụ |
|---|---|---|
| Giá trị thị trường | Phở, xi măng, giờ cắt tóc không cộng được bằng đơn vị vật lý, phải quy ra tiền | 1 tô phở 45.000đ + 1 bao xi măng 90.000đ |
| Cuối cùng | Tránh đếm hai lần: bột mì đã nằm trong giá bánh | Bột mì bán cho lò bánh không cộng riêng |
| Sản xuất | Mua bán đồ cũ, cổ phiếu, đất không tạo thêm sản phẩm | Bán xe cũ: chỉ phí môi giới được tính |
| Trong lãnh thổ | Đo hoạt động diễn ra ở đâu, không phải của ai | Nhà máy FDI tại Bắc Ninh được tính vào GDP Việt Nam |
| Trong một thời kỳ | Là dòng chảy (flow), không phải khối tài sản (stock) | GDP quý III khác tổng tài sản quốc gia |

**Nguồn gốc**: sau Đại suy thoái 1929, chính phủ Mỹ không có số liệu tổng hợp để biết kinh tế đã giảm bao nhiêu. Simon Kuznets trình Quốc hội Mỹ báo cáo thu nhập quốc dân năm 1934. Trong Thế chiến II, nhu cầu lập kế hoạch ngân sách thúc đẩy hệ thống tài khoản quốc gia, và Richard Stone (Nobel 1984) đặt nền cho chuẩn quốc tế SNA (System of National Accounts, bản đầu năm 1953). Chính Kuznets đã cảnh báo GDP không đo phúc lợi.

### 1.3. Lạm phát là gì

**Lạm phát (inflation)** là sự tăng **liên tục của mức giá chung**. Hai điều kiện:

1. **Mức giá chung**, không phải một mặt hàng. Giá thịt heo tăng vì dịch bệnh trong khi thứ khác giảm thì chưa chắc là lạm phát.
2. **Liên tục**, không phải một cú nhảy một lần (ví dụ thay đổi thuế VAT chỉ làm giá đổi một bậc).

| Thuật ngữ | Nghĩa | Hệ quả cho SME |
|---|---|---|
| Lạm phát (inflation) | Mức giá tăng | Cần điều chỉnh giá định kỳ |
| Giảm lạm phát (disinflation) | Giá vẫn tăng nhưng chậm lại | Đừng hiểu là giá giảm |
| Giảm phát (deflation) | Mức giá giảm kéo dài | Khách hoãn mua, tồn kho mất giá, nợ nặng thêm |
| Đình lạm (stagflation) | Lạm phát cao kèm tăng trưởng yếu, thất nghiệp cao | Chi phí tăng nhưng không đẩy được giá |

### 1.4. Thất nghiệp là gì

Theo chuẩn của Tổ chức Lao động Quốc tế (ILO), một người **thất nghiệp** khi đồng thời: không có việc làm, sẵn sàng làm việc, và đang tích cực tìm việc. Người không tìm việc (sinh viên toàn thời gian, nội trợ, người đã nản) nằm **ngoài lực lượng lao động**, không bị tính là thất nghiệp. Định nghĩa này giúp so sánh được giữa các nước, nhưng cũng khiến tỷ lệ thất nghiệp không phản ánh hết tình trạng thiếu việc.

### 1.5. Bức tranh Việt Nam tại thời điểm viết (số công bố)

| Chỉ số | Kỳ dữ liệu | Giá trị | Nguồn |
|---|---|---|---|
| GDP thực, cả năm | 2025 (ước tính) | +8,02% | Cục Thống kê |
| GDP giá hiện hành | 2025 | 12.847,6 nghìn tỷ đồng (khoảng 514 tỷ USD) | Cục Thống kê |
| GDP bình quân đầu người | 2025 | 125,5 triệu đồng (5.026 USD) | Cục Thống kê |
| GNI bình quân đầu người (phương pháp Atlas) | 2025 | 4.970 USD | World Bank, qua VietnamPlus |
| GDP thực | Quý I, II, III/2026 | +8,15%; +8,81%; +9,95% | Cục Thống kê |
| GDP thực | 9 tháng 2026 | +9,01% | Cục Thống kê |
| CPI so cùng kỳ | Tháng 11/2026 | +3,14% (so tháng trước: -1,41%) | Cục Thống kê |
| CPI bình quân | 11 tháng 2026 | +4,44% | Cục Thống kê |
| Lạm phát cơ bản | Tháng 11/2026 so cùng kỳ; bình quân 11 tháng | +3,68%; +4,19% | Cục Thống kê, qua báo chí |
| Thất nghiệp trong độ tuổi lao động | Quý III/2026 | 2,22% (thành thị 2,72%) | Cục Thống kê |
| Thu nhập bình quân người lao động | Quý III/2026 | 9,2 triệu đồng/tháng (+9,9%) | Cục Thống kê |
| Lãi suất tái cấp vốn / tái chiết khấu | Cập nhật tháng 10/2026 | 4,5% / 3,0% | Ngân hàng Nhà nước, qua báo chí |
| Lãi suất cho vay bình quân | Tháng 9/2026 | 8,4 - 10,9%/năm | Ngân hàng Nhà nước, qua VietnamNet |
| Tỷ giá trung tâm | 8/12/2026 | khoảng 25.695 đồng/USD | Ngân hàng Nhà nước, qua báo chí |
| Xuất khẩu / nhập khẩu hàng hóa | 11 tháng 2026 | 564,68 / 572,49 tỷ USD (nhập siêu 7,81 tỷ) | Cục Thống kê, qua báo chí |

Mục tiêu năm 2027 theo Nghị quyết của Quốc hội (thông qua ngày 7/11/2026): GDP tăng từ 10% trở lên, CPI bình quân khoảng 4,5%, GDP bình quân đầu người khoảng 6.100 USD. Đây là **mục tiêu**, không phải dự báo.

Về dự báo, các nguồn không thống nhất: đoàn Điều IV của IMF (11/2026) được báo VIR trích là 9,2% cho 2026 và 8,9% cho 2027, lạm phát vượt mục tiêu cả hai năm; còn World Economic Outlook tháng 10/2026 được nguồn thứ cấp trích là 8,4% và CPI 4,7% cho 2026. Khi lập kế hoạch, nên dùng **một khoảng kịch bản**, không dùng một con số.

---

## II. Chi tiết từng thành phần

### 2.1. Ba phương pháp tính GDP

#### 2.1.1. Tại sao ba cách phải ra cùng một số

Mỗi đồng chi mua sản phẩm cuối cùng là doanh thu của người bán; doanh thu đó được chia hết cho nguyên liệu mua ngoài và phần còn lại (lương, lãi vay, thuê, lợi nhuận, khấu hao, thuế). Vì thế **chi tiêu = giá trị sản xuất = thu nhập**. Ba cách đo cùng một dòng tiền ở ba điểm khác nhau; chênh lệch trong thực tế là sai số thu thập số liệu.

```
 Hộ gia đình ──── chi tiêu (C) ────▶ Doanh nghiệp
     ▲                                    │
     │                                    │ sản xuất (giá trị gia tăng)
     └──── thu nhập (lương, lãi, ◀────────┘
            thuê, lợi nhuận)
```

#### 2.1.2. Ví dụ một nền kinh tế 3 đơn vị (giả định minh họa, đơn vị: triệu đồng)

Nông dân bán lúa mì cho nhà xay 100; nhà xay bán bột cho lò bánh 160; lò bánh bán bánh cho hộ gia đình 300. Giả sử nông dân không mua đầu vào.

**Phương pháp sản xuất (cộng giá trị gia tăng - value added)**

| Đơn vị | Doanh thu | Mua đầu vào | Giá trị gia tăng |
|---|---|---|---|
| Nông dân | 100 | 0 | 100 |
| Nhà xay | 160 | 100 | 60 |
| Lò bánh | 300 | 160 | 140 |
| **Tổng** | 560 | 260 | **300** |

Nếu cộng doanh thu sẽ ra 560, thổi phồng vì lúa bị đếm ba lần. Đây là lý do phải dùng giá trị gia tăng (cũng là nền tảng của thuế VAT).

**Phương pháp chi tiêu**

$$GDP = C + I + G + (X - M)$$

| Ký hiệu | Ý nghĩa | Lưu ý |
|---|---|---|
| C | Tiêu dùng hộ gia đình | Bao gồm dịch vụ |
| I | Đầu tư (tài sản cố định, thay đổi tồn kho, nhà ở mới) | Không phải mua cổ phiếu |
| G | Chi mua hàng hóa, dịch vụ của chính phủ | Không gồm trợ cấp chuyển giao |
| X - M | Xuất khẩu trừ nhập khẩu | Trừ M vì C, I, G đã gồm cả hàng nhập |

Trong ví dụ: chỉ có bánh bán cho hộ, nên C = 300, I = G = X = M = 0, GDP = 300.

**Chú ý về tồn kho**: nếu lò bánh làm ra bánh nhưng chưa bán, phần đó được ghi vào I (tồn kho tăng). Vì vậy GDP tăng nhờ tồn kho phình to **không** phải tín hiệu tốt: quý sau doanh nghiệp sẽ cắt sản xuất.

**Phương pháp thu nhập** (phân bổ 300 giá trị gia tăng)

| Khoản | Giá trị |
|---|---|
| Tiền lương, bảo hiểm | 150 |
| Lãi vay, tiền thuê | 30 |
| Lợi nhuận | 80 |
| Khấu hao | 20 |
| Thuế gián thu trừ trợ cấp | 20 |
| **Tổng** | **300** |

#### 2.1.3. Cách Việt Nam công bố

Cục Thống kê công bố chủ yếu theo **phía sản xuất** (ba khu vực cộng thuế sản phẩm trừ trợ cấp) và thêm tăng trưởng các cấu phần phía **chi tiêu**.

| Khu vực | Tỷ trọng 2025 | Tăng trưởng 2025 | Tăng trưởng 9T/2026 | Đóng góp vào mức tăng 9T/2026 |
|---|---|---|---|---|
| Nông, lâm, thủy sản | 11,64% | 3,78% | 4,02% | 5,35% |
| Công nghiệp, xây dựng | 37,65% | 8,95% | 11,21% | 49,62% |
| Dịch vụ | 42,75% | 8,62% | 8,69% | 45,03% |
| Thuế sản phẩm trừ trợ cấp | 7,96% | - | - | - |

Phía chi tiêu, 9 tháng 2026 (tăng thực): tiêu dùng cuối cùng +8,51%; tích lũy tài sản +17,88%; xuất khẩu hàng hóa và dịch vụ +21,29%; nhập khẩu +27,19%.

**Đọc cho SME**: GDP tăng 9,01% không có nghĩa khách hàng của bạn tăng chi 9%. Tiêu dùng cuối cùng tăng 8,51%, còn đầu tư và xuất nhập khẩu tăng nhanh hơn nhiều. Một quán ăn nên bám tiêu dùng và thu nhập địa phương; xưởng phụ trợ cơ khí nên bám công nghiệp chế biến và xuất khẩu.

### 2.2. GDP danh nghĩa, GDP thực và chỉ số giảm phát (deflator)

#### 2.2.1. Vấn đề

GDP danh nghĩa (nominal) tính theo giá của chính năm đó, nên tăng cả khi chỉ có giá tăng. GDP thực (real) tính theo giá của một năm gốc, nên chỉ phản ánh **sản lượng**.

#### 2.2.2. Ví dụ từng bước (giả định minh họa, đơn vị giá: nghìn đồng)

| Sản phẩm | Lượng năm 1 | Giá năm 1 | Lượng năm 2 | Giá năm 2 |
|---|---|---|---|---|
| Phở (tô) | 1.000 | 40 | 1.100 | 44 |
| Cà phê (ly) | 2.000 | 25 | 2.100 | 26 |

- Danh nghĩa năm 1 = 1.000×40 + 2.000×25 = 90.000 nghìn = **90 triệu**
- Danh nghĩa năm 2 = 1.100×44 + 2.100×26 = **103 triệu**
- Thực năm 2 (giá năm 1) = 1.100×40 + 2.100×25 = **96,5 triệu**

Tăng trưởng danh nghĩa = 103/90 - 1 = **14,44%**. Tăng trưởng thực = 96,5/90 - 1 = **7,22%**.

$$\text{GDP deflator} = \frac{\text{GDP danh nghĩa}}{\text{GDP thực}} \times 100 = \frac{103}{96,5} \times 100 \approx 106,74$$

Giá chung tăng khoảng 6,74%. Kiểm tra: 1,0722 × 1,0674 ≈ 1,1444.

**Áp vào Việt Nam 2025** (tính từ số công bố; có thể khác chỉ số chính thức do GDP 2024 được đánh giá lại): GDP danh nghĩa tăng từ 11.511,9 lên 12.847,6 nghìn tỷ, tức +11,60%; GDP thực +8,02%; deflator ngầm định ≈ 1,1160/1,0802 - 1 = **3,32%**.

#### 2.2.3. Công thức cho doanh nghiệp: tách tăng trưởng doanh thu

$$g_{thực} = \frac{1 + g_{danh\ nghĩa}}{1 + \pi_{giá\ bán}} - 1$$

Phép chia (không phải phép trừ) vì doanh thu = giá × lượng, hai thành phần **nhân** với nhau. Lưu ý dùng chỉ số giá **bán của chính bạn**, không phải CPI.

#### 2.2.4. Deflator và CPI khác nhau thế nào

| Tiêu chí | GDP deflator | CPI |
|---|---|---|
| Rổ hàng | Mọi thứ sản xuất trong nước | Hàng hóa hộ gia đình tiêu dùng |
| Hàng nhập khẩu | Không tính | Có tính |
| Hàng đầu tư, hàng xuất khẩu | Có | Không |
| Quyền số | Thay đổi theo sản lượng hiện tại (kiểu Paasche) | Cố định theo năm gốc (kiểu Laspeyres) |
| Tần suất | Quý, năm | Tháng |
| Dùng để | Tính GDP thực | Đời sống, lương, hợp đồng |

### 2.3. GNI và GDP bình quân đầu người

#### 2.3.1. GNI (Gross National Income)

$$GNI = GDP + \text{thu nhập ròng từ nước ngoài (NFIA)}$$

GDP hỏi "sản xuất **ở đâu**", GNI hỏi "thu nhập thuộc về **ai**". Lợi nhuận nhà máy FDI chuyển về công ty mẹ nằm trong GDP Việt Nam nhưng không nằm trong GNI; kiều hối cá nhân là chuyển giao, được tính ở thu nhập quốc gia khả dụng chứ không phải GNI. Nước thu hút FDI lớn thường có GNI thấp hơn GDP.

Với số 2025: GNI bình quân đầu người 4.970 USD (Atlas) so với GDP bình quân 5.026 USD, chênh khoảng 1,1%. **Cẩn thận**: Atlas dùng tỷ giá bình quân nhiều năm đã điều chỉnh lạm phát, còn GDP đầu người dùng tỷ giá trong năm, nên **không được** coi phần chênh này là toàn bộ thu nhập ròng chuyển ra. Theo cập nhật ngày 1/7/2026, World Bank xếp Việt Nam vào nhóm thu nhập trung bình cao (ngưỡng 4.636 USD).

#### 2.3.2. GDP bình quân đầu người

$$\text{GDP đầu người} = \frac{GDP}{\text{Dân số}}$$

Số 2025: 12.847,6 nghìn tỷ / 125,5 triệu ≈ 102,4 triệu người.

| Dùng được | Không dùng được |
|---|---|
| So sánh quy mô sức mua giữa các thị trường | Suy ra thu nhập của khách hàng mục tiêu (trung bình bị kéo bởi nhóm giàu) |
| Theo dõi xu hướng chuyển sang tiêu dùng không thiết yếu | So sánh mức sống mà không điều chỉnh sức mua tương đương (PPP) |
| Lập luận quy mô thị trường (TAM) ở bước đầu | Thay cho khảo sát thu nhập theo địa bàn |

### 2.4. Chỉ số giá tiêu dùng (CPI)

#### 2.4.1. Logic của công thức Laspeyres

Để đo giá thay đổi, phải **giữ lượng cố định**; nếu cả giá lẫn lượng đổi thì không tách được. Étienne Laspeyres (1871) đề xuất giữ lượng của năm gốc:

$$CPI_t = \frac{\sum p_t \times q_0}{\sum p_0 \times q_0} \times 100 = \sum w_i \times \frac{p_{i,t}}{p_{i,0}} \times 100$$

trong đó $w_i$ là **quyền số**: tỷ trọng chi tiêu cho nhóm $i$ trong năm gốc.

Với ví dụ phở và cà phê: (1.000×44 + 2.000×26) / 90.000 × 100 = 96/90 × 100 = **106,67**. So với deflator (106,74) chênh nhỏ vì quyền số khác nhau.

**Nhược điểm**: giữ rổ cố định nên bỏ qua việc người mua chuyển sang hàng rẻ hơn (thiên lệch thay thế) và cải thiện chất lượng. Vì thế quyền số được cập nhật định kỳ; Việt Nam chuyển sang năm gốc 2024 cho giai đoạn 2025-2030 với danh mục 775 mặt hàng.

#### 2.4.2. Đọc quyền số từ đóng góp (số tháng 11/2026)

$$\text{Đóng góp của nhóm} \approx w_i \times \%\Delta p_i$$

| Nhóm | Giá thay đổi so tháng trước | Đóng góp vào CPI | Quyền số ngầm định (đóng góp / thay đổi giá) |
|---|---|---|---|
| Giao thông | -10,51% (xăng -21,5%) | -1,05 điểm % | ≈ 10,0% |
| Hàng ăn và dịch vụ ăn uống | -0,78% | -0,28 điểm % | ≈ 36% (sai số lớn do làm tròn) |

Cột cuối là suy ra từ số làm tròn, **không phải quyền số chính thức**. Ý nghĩa thực tế: một cú giảm giá xăng đủ kéo CPI cả tháng xuống 1,41%, trong khi giá thuê mặt bằng hay nguyên liệu của bạn có thể không giảm đồng nào.

#### 2.4.3. Bốn cách phát biểu CPI - chỗ hay nhầm nhất

| Cách tính | Công thức | Tháng 11/2026 | Dùng khi |
|---|---|---|---|
| So tháng trước (MoM) | $P_t/P_{t-1}-1$ | -1,41% | Bắt tín hiệu ngắn hạn |
| So cùng kỳ (YoY) | $P_t/P_{t-12}-1$ | +3,14% | Đàm phán giá, hợp đồng |
| So tháng 12 năm trước (YTD) | $P_t/P_{\text{T12}}-1$ | +2,94% | Lạm phát tích lũy trong năm |
| Bình quân từ đầu năm | trung bình các tháng so trung bình cùng kỳ | +4,44% | Mục tiêu chính sách, kế hoạch năm |

Cùng một tháng, bốn con số khác nhau từ -1,41% đến +4,44%. Khi ai đó nói "lạm phát X%", phải hỏi "so với lúc nào?".

**Hiệu ứng nền (base effect)**: YoY thay đổi một phần vì tháng so sánh năm ngoái. CPI YoY tháng 9/2026 là 5,08%, đến tháng 11 còn 3,14%, phần lớn do giá xăng dầu hạ.

#### 2.4.4. Lạm phát cơ bản (core inflation)

Là CPI sau khi loại các nhóm biến động mạnh hoặc do Nhà nước quản lý: lương thực, thực phẩm tươi sống, năng lượng, và các mặt hàng Nhà nước định giá như dịch vụ y tế, giáo dục.

**Tại sao cần**: giá xăng, rau có thể nhảy vì thời tiết hay chiến sự rồi đảo chiều. Ngân hàng trung ương và người lập kế hoạch cần **xu hướng nền**.

| Tình huống | Cách đọc | Hành động gợi ý |
|---|---|---|
| CPI cao, cơ bản thấp | Cú sốc xăng, thực phẩm | Phụ phí tạm thời, chưa đổi bảng giá |
| CPI thấp, cơ bản cao | Giá nền vẫn leo, đang được che | Đừng chủ quan: chi phí dịch vụ, lương vẫn tăng |
| Cả hai cùng cao, kéo dài | Lạm phát lan rộng | Điều chỉnh giá định kỳ, lãi suất có thể tăng |

Tháng 11/2026: CPI YoY 3,14% thấp hơn cơ bản 3,68%. Đây chính là dòng thứ hai: giá xăng giảm đang che áp lực nền.

### 2.5. Nguyên nhân lạm phát

#### 2.5.1. Mô hình tổng cung - tổng cầu (AD-AS)

```
CẦU KÉO: AD dịch phải (AD1 -> AD2): giá TĂNG, sản lượng TĂNG

 P │  AD1  AD2          AS
   │    \    \         /
   │     \    \       /
   │      \    \     /
   │       \    \   /
   │        \    \ /
   │         \    E2
   │          \  / \
   │           E1   \
   │          /  \   \
   └──────────────────────── Y

CHI PHÍ ĐẨY: AS dịch trái (AS1 -> AS2): giá TĂNG, sản lượng GIẢM

 P │    AD    AS2   AS1
   │     \    /     /
   │      \  /     /
   │       E2     /
   │      /  \   /
   │     /    \ /
   │    /      E1
   │   /      / \
   │         /   \
   └──────────────────────── Y
```

#### 2.5.2. Bốn nguồn gốc

| Loại | Cơ chế | Dấu hiệu | SME nên làm |
|---|---|---|---|
| Cầu kéo (demand-pull) | Chi tiêu, tín dụng, đầu tư công tăng nhanh hơn năng lực sản xuất | Đơn hàng đầy, giao chậm, khó tuyển | Tăng giá từng bước, tăng công suất thận trọng |
| Chi phí đẩy (cost-push) | Giá dầu, nguyên liệu, lương, thuế tăng | Biên lãi co lại dù doanh số đi ngang | Tìm nguồn thay thế, thiết kế lại sản phẩm |
| Tiền tệ | Cung tiền tăng nhanh hơn sản lượng | Tín dụng tăng cao, giá tài sản nóng | Cảnh giác chu kỳ siết tiền, giữ thanh khoản |
| Kỳ vọng | Mọi người tin giá sẽ tăng nên tăng giá, đòi lương trước | Báo giá hiệu lực ngắn, găm hàng | Điều khoản chỉ số giá, không đầu cơ quá mức |

**Nhập khẩu lạm phát**: khi đồng nội tệ mất giá, nguyên liệu nhập đắt lên. Mức truyền = tỷ trọng hàng nhập trong giá vốn × mức mất giá × phần nhà cung cấp đẩy sang. Ví dụ giả định: nhập khẩu 30% giá vốn, USD tăng 3%, truyền hết thì giá vốn tăng 0,9%.

#### 2.5.3. Phương trình số lượng tiền tệ

$$M \times V = P \times Y$$

M là cung tiền, V là vòng quay tiền, P là mức giá, Y là sản lượng thực. Irving Fisher hệ thống hóa trong *The Purchasing Power of Money* (1911). Đây là một đẳng thức kế toán; nó trở thành **lý thuyết** khi giả định V ổn định và Y do năng lực sản xuất quyết định, khi đó M tăng nhanh sẽ chuyển thành P. Dạng tốc độ: %M + %V ≈ %P + %Y. Trong ngắn hạn V không ổn định nên không dùng để dự báo CPI từng tháng.

### 2.6. Chi phí của lạm phát đối với doanh nghiệp

| Chi phí | Bản chất | Ví dụ ở SME |
|---|---|---|
| Chi phí thực đơn (menu cost) | Tốn công đổi bảng giá, in lại, giải thích | Quán ăn in lại menu 3 lần/năm |
| Chi phí giày da (shoe-leather) | Tốn công tránh giữ tiền mặt | Chạy đảo vốn, gửi qua đêm |
| Nhiễu tín hiệu giá | Không biết giá nguyên liệu tăng do khan hiếm hay do lạm phát chung | Đặt hàng sai |
| Phân phối lại | Người vay lãi cố định lợi, người cho vay và bán chịu thiệt | Công nợ 90 ngày mất giá |
| Lãi ảo trên tồn kho | Giá vốn ghi sổ thấp hơn giá mua bổ sung | Xem ví dụ dưới |
| Khó lập kế hoạch | Dự toán, báo giá dài hạn rủi ro | Hợp đồng xây dựng trọn gói bị lỗ |

**Lãi ảo (giả định minh họa)**: cửa hàng mua 100 sản phẩm giá 100 nghìn, bán giá 130 nghìn; lúc bán, giá nhập lại đã là 110 nghìn.

- Lãi kế toán (FIFO) = 100 × (130 - 100) = **3 triệu**
- Lãi kinh tế (sau khi mua bù đủ hàng) = 100 × (130 - 110) = **2 triệu**

Nếu chủ cửa hàng rút cả 3 triệu ra tiêu, quầy hàng sẽ chỉ còn mua lại được ít hơn. Thuế thu nhập cũng tính trên 3 triệu. **Quy tắc**: đặt giá theo **chi phí thay thế**, không theo giá đã mua.

### 2.7. Lãi suất thực và phương trình Fisher

#### 2.7.1. Tại sao

Cho vay 100 triệu lãi 10%, một năm sau nhận 110 triệu. Nếu giá đã tăng 4,5%, số tiền đó chỉ mua được 110/1,045 = 105,26 triệu hàng hóa theo giá hôm cho vay. Phần "giàu thêm" thật chỉ là 5,26%. Irving Fisher trình bày quan hệ này trong *The Theory of Interest* (1930).

$$1 + i = (1 + r)(1 + \pi) \quad \Rightarrow \quad r = \frac{1+i}{1+\pi} - 1 \approx i - \pi$$

- $i$: lãi suất danh nghĩa (ghi trên hợp đồng)
- $r$: lãi suất thực
- $\pi$: lạm phát (quyết định vay dùng lạm phát **kỳ vọng**, đánh giá sau dùng lạm phát **thực tế**)

#### 2.7.2. Áp dụng với số công bố

| Khoản | Lãi danh nghĩa | Lạm phát dùng | Lãi thực |
|---|---|---|---|
| Gửi 6-12 tháng, đầu dưới (T9/2026) | 6,6% | 4,44% (bình quân 11T) | 2,07% |
| Gửi 6-12 tháng, đầu trên | 8,1% | 4,44% | 3,50% |
| Vay bình quân, đầu dưới (T9/2026) | 8,4% | 4,44% | 3,79% |
| Vay bình quân, đầu trên | 10,9% | 4,44% | 6,19% |
| Vay 10%, kế hoạch 2027 | 10% | 4,5% (mục tiêu 2027) | 5,26% |

Nếu thay 4,44% bằng CPI YoY tháng 11 (3,14%), lãi thực của tiền gửi thành 3,35% - 4,81%. Chọn thước đo lạm phát làm thay đổi kết luận, nên phải nhất quán. Mức lãi suất là bình quân đã công bố cho giai đoạn trước; lãi suất thực tế của từng khoản vay phụ thuộc hồ sơ.

**Quy tắc quyết định**: vay đầu tư khi lợi suất **thực** kỳ vọng của dự án lớn hơn lãi vay thực cộng phần bù rủi ro; hoặc cả hai cùng danh nghĩa. Không bao giờ trộn lợi suất thực với lãi danh nghĩa. Lãi thực thấp không cứu được dòng tiền: khoản trả lãi tính bằng tiền danh nghĩa ngay từ tháng đầu.

### 2.8. Đo lường thị trường lao động

#### 2.8.1. Ba tỷ lệ cơ bản

$$u = \frac{U}{LF} \qquad LFPR = \frac{LF}{POP_{15+}} \qquad EPR = \frac{E}{POP_{15+}}$$

LF (lực lượng lao động) = E (có việc) + U (thất nghiệp).

**Số quý III/2026**: LF ≈ 54,1 triệu; tỷ lệ tham gia 68,5% nên dân số 15 tuổi trở lên ≈ 54,1/0,685 ≈ 79,0 triệu; có việc ≈ 53,0 triệu. Suy ra (LF - E)/LF = 1,1/54,1 ≈ 2,0%, hơi khác 2,22% vì tỷ lệ công bố tính riêng cho **người trong độ tuổi lao động**, và số đã làm tròn. Luôn đọc phạm vi của tỷ lệ.

**Tại sao cần LFPR**: thất nghiệp có thể giảm vì người ta **bỏ tìm việc**. Nếu u giảm mà LFPR cũng giảm, đó không phải tin tốt.

#### 2.8.2. Vì sao thất nghiệp Việt Nam thấp: đọc kèm chỉ số phụ

| Chỉ số quý III/2026 | Giá trị | Ý nghĩa |
|---|---|---|
| Thất nghiệp trong độ tuổi | 2,22% | Gần như không đổi so quý trước và cùng kỳ |
| Thiếu việc làm trong độ tuổi | 1,31% (617,3 nghìn người) | Có việc nhưng muốn làm thêm |
| Lao động phi chính thức | 60,6% | Phần lớn không có bảo hiểm, hợp đồng ổn định |
| Thất nghiệp thanh niên 15-24 | 9,07% (thành thị 12,49%; nông thôn 7,12%) | Người mới vào nghề khó tìm việc hơn nhiều |

Khi trợ cấp hạn chế, người mất việc nhanh chóng làm việc phi chính thức (bán hàng, chạy xe) nên không được tính là thất nghiệp. Với SME: 2,22% không có nghĩa tuyển ai cũng khó như nhau; thợ lành nghề có thể rất khan trong khi lao động trẻ chưa có kỹ năng còn nhiều.

#### 2.8.3. Các loại thất nghiệp

| Loại | Nguyên nhân | Ví dụ | Chính sách / hành động SME |
|---|---|---|---|
| Cọ xát (frictional) | Thời gian tìm việc phù hợp | Nghỉ việc để tìm chỗ tốt hơn | Tuyển nhanh, mô tả việc rõ |
| Cơ cấu (structural) | Kỹ năng, địa điểm lệch nhu cầu | Thợ may thủ công khi xưởng tự động hóa | Đào tạo lại, liên kết trường nghề |
| Chu kỳ (cyclical) | Tổng cầu suy giảm | Cắt giảm đơn hàng xuất khẩu | Giờ làm linh hoạt, giữ người chủ chốt |
| Thời vụ (seasonal) | Theo mùa | Du lịch, nông nghiệp, sau Tết | Hợp đồng thời vụ đúng luật |

**Tỷ lệ thất nghiệp tự nhiên** (natural rate, Milton Friedman và Edmund Phelps, cuối thập niên 1960) = cọ xát + cơ cấu. Nó **không bằng 0**: luôn có người đang chuyển việc. **NAIRU** là mức thất nghiệp mà tại đó lạm phát không tăng tốc. Cả hai không quan sát được trực tiếp, chỉ ước lượng.

### 2.9. Đường Phillips

#### 2.9.1. Nguồn gốc và logic

A. W. Phillips (1958) khảo sát số liệu Anh 1861-1957 và thấy thất nghiệp thấp đi cùng lương danh nghĩa tăng nhanh. Paul Samuelson và Robert Solow (1960) chuyển sang quan hệ với lạm phát, gợi ý có thể "mua" việc làm bằng lạm phát. Logic: thị trường lao động càng căng, người lao động càng đòi được lương, doanh nghiệp đẩy vào giá.

Thập niên 1970 lạm phát và thất nghiệp cùng cao, phá vỡ gợi ý đó. Friedman và Phelps giải thích: người ta điều chỉnh **kỳ vọng**.

$$\pi = \pi^e - \beta (u - u^*) + \nu$$

$\pi^e$: lạm phát kỳ vọng; $u^*$: thất nghiệp tự nhiên; $\beta$: độ nhạy; $\nu$: cú sốc cung (dầu, dịch bệnh).

```
 Lạm phát
   │              Dài hạn: đường thẳng đứng tại u*
   │  *                  |
   │   *  o              |
   │    *   o            |
   │     *     o         |
   │       *      o      |
   │          *      o   |
   │              *     o|          * ngắn hạn, kỳ vọng THẤP
   │                   * |  o       o ngắn hạn, kỳ vọng CAO
   │                     |     *  o
   └─────────────────────┼──────────────────── Thất nghiệp
                         u*
```

**Ví dụ (giả định minh họa)**: $\pi^e$ = 4%, $u^*$ = 3%, $\beta$ = 0,5, không có cú sốc.

- u = 2%: π = 4 - 0,5×(2-3) = **4,5%**
- u = 4%: π = 4 - 0,5×(4-3) = **3,5%**
- Nếu kỳ vọng lên 7% và u = 3%: π = **7%**, thất nghiệp không giảm chút nào.

#### 2.9.2. Số liệu Việt Nam: đừng kỳ vọng đường cong đẹp

| Năm | GDP thực | CPI bình quân | Thất nghiệp trong độ tuổi |
|---|---|---|---|
| 2021 | 2,58% | 1,84% | khoảng 3,2% |
| 2022 | 8,02% | 3,15% | 2,32% |
| 2023 | 5,05% | 3,25% | 2,28% |
| 2024 | 7,09% | 3,63% | 2,24% |
| 2025 | 8,02% | 3,31% | 2,22% |

*Số công bố từng năm của Cục Thống kê; số được đánh giá lại về sau có thể khác.* Từ 2021 đến 2022 thất nghiệp giảm mạnh, lạm phát tăng (đúng chiều Phillips). Từ 2022 đến 2025 thất nghiệp gần như đứng yên trong khi CPI dao động 3,15 - 3,63%. Lý do khả dĩ: khu vực phi chính thức lớn, giá hành chính và xăng dầu chi phối, mẫu quá ngắn. **Kết luận**: dùng Phillips để suy nghĩ về cơ chế, không dùng để dự báo CPI Việt Nam.

#### 2.9.3. Bài học 2008 và 2011 tại Việt Nam

Lạm phát tháng 12 so tháng 12 lên 19,89% năm 2008 và 18,13% năm 2011 (một số nguồn nêu số khác do dùng thước đo khác, ví dụ bình quân năm). Chính phủ và Ngân hàng Nhà nước đều siết tiền tệ; năm 2011 có Nghị quyết 11/NQ-CP, tăng trưởng tín dụng giảm từ khoảng 32% (2010) xuống khoảng 14%. Với doanh nghiệp, thứ nguy hiểm nhất không chỉ là giá tăng mà là **đợt siết tín dụng đi sau**: vốn lưu động đắt và khó vay đúng lúc tồn kho giá cao.

### 2.10. Quy luật Okun

#### 2.10.1. Nguồn gốc và logic

Arthur Okun (1962), cố vấn kinh tế của Tổng thống Mỹ, cần trả lời: giảm 1 điểm thất nghiệp thì được thêm bao nhiêu sản lượng? Ước lượng ban đầu khoảng 3% GDP; các ước lượng sau thường quanh 2%.

$$\frac{Y - Y^*}{Y^*} \approx -c \, (u - u^*) \qquad \Delta u \approx -\frac{1}{c}\,(g - g^*)$$

$Y^*$: sản lượng tiềm năng; $g^*$: tốc độ tăng tiềm năng; $c$: hệ số Okun.

Tại sao hệ số lớn hơn 1: khi cầu giảm, doanh nghiệp không sa thải ngay mà cắt giờ làm, giữ người (labor hoarding), năng suất giảm; một số người lại rời lực lượng lao động. Nên 1 điểm thất nghiệp đi kèm hơn 1% sản lượng mất đi.

#### 2.10.2. Ví dụ (giả định minh họa)

Hệ số c = 2, tiềm năng g* = 3%/năm. Kinh tế tăng 1%: Δu ≈ -(1/2)×(1-3) = **+1 điểm phần trăm**.

Việt Nam: GDP 2022 tăng thêm hơn 5 điểm so 2021 mà thất nghiệp chỉ giảm khoảng 0,9 điểm; 2023 tăng trưởng giảm 3 điểm mà thất nghiệp không tăng. Điều chỉnh diễn ra qua giờ làm, thu nhập và việc làm phi chính thức. **Với SME**: khi suy giảm, thị trường lao động Việt Nam cho tín hiệu qua đơn hàng, giờ tăng ca và thu nhập sớm hơn qua tỷ lệ thất nghiệp.

### 2.11. Chu kỳ kinh doanh và vị trí của doanh nghiệp

```
 GDP thực                                          . xu hướng tiềm năng
   │                 Đỉnh                     . '
   │                 _..._               . '      _
   │               /       \        . '         /
   │   Mở rộng   /     . '  \  . '            /   Phục hồi
   │           /  . '        \  Thu hẹp     /
   │         /'               \           /
   │       /                    \ _..._ /
   │     /                        Đáy
   └───────────────────────────────────────────────── Thời gian
```

| Giai đoạn | Tín hiệu | Giá | Nhân sự | Tồn kho | Vốn |
|---|---|---|---|---|---|
| Mở rộng | Đơn hàng tăng, tuyển khó | Tăng dần | Tuyển, đào tạo | Tăng theo doanh số | Vay đầu tư có kỷ luật |
| Đỉnh | Lạm phát, lãi suất tăng | Rà biên lãi | Tránh tăng định phí | Không đầu cơ | Khóa lãi, kéo dài kỳ hạn |
| Thu hẹp | Đơn hàng giảm, khách trả chậm | Gói giá, giữ khách | Giảm giờ trước khi giảm người | Xả hàng chậm | Giữ tiền mặt |
| Đáy, phục hồi | Hỏi hàng tăng lại | Giữ ổn định | Tuyển sớm người giỏi | Tích trữ chọn lọc | Mua tài sản rẻ nếu đủ vốn |

---

## III. Case Studies thực tế

### 3.1. Case quốc tế thành công: Paul Volcker hạ lạm phát Mỹ (1979-1983)

#### Bối cảnh

Cuối thập niên 1970 Mỹ chịu hai cú sốc dầu và kỳ vọng lạm phát neo cao. Theo St. Louis Fed, lạm phát năm 1980 là 13,5%. Paul Volcker nhậm chức Chủ tịch Fed năm 1979 và siết tiền tệ mạnh; lãi suất quỹ liên bang tiến gần 20% cuối 1980 - đầu 1981.

#### Số liệu chính

| Chỉ tiêu | Giá trị | Nguồn |
|---|---|---|
| Lạm phát 1980 | 13,5% | St. Louis Fed |
| Lạm phát cuối 1983 | khoảng 4% | Goodfriend & King |
| Thất nghiệp đỉnh (cuối 1982) | 10,8% | FRASER |
| Lãi suất quỹ liên bang đỉnh | gần 20% | Federal Reserve History |

#### Bước 1 - Lãi suất thực khi siết

Giả định minh họa: doanh nghiệp vay 19% khi kỳ vọng lạm phát 10%. Lãi thực = 1,19/1,10 - 1 = **8,18%**. Rất ít dự án có lợi suất thực cao như vậy, nên đầu tư và mua trả góp sụt, tổng cầu giảm.

#### Bước 2 - Ước lượng cái giá phải trả bằng Okun

**Tỷ lệ hy sinh (sacrifice ratio)** = % sản lượng mất đi để giảm 1 điểm lạm phát. Giả định minh họa: thất nghiệp tự nhiên 6%; thất nghiệp bình quân năm 1980-1985 lấy xấp xỉ 7,1; 7,6; 9,7; 9,6; 7,5; 7,2 (%).

| Năm | Thất nghiệp | Vượt mức tự nhiên (điểm) |
|---|---|---|
| 1980 | 7,1 | 1,1 |
| 1981 | 7,6 | 1,6 |
| 1982 | 9,7 | 3,7 |
| 1983 | 9,6 | 3,6 |
| 1984 | 7,5 | 1,5 |
| 1985 | 7,2 | 1,2 |
| **Tổng** | | **12,7 điểm-năm** |

- Sản lượng mất (hệ số Okun 2) = 12,7 × 2 = **25,4% GDP một năm**
- Giảm lạm phát = 13,5 - 4,0 = **9,5 điểm**
- Tỷ lệ hy sinh = 25,4 / 9,5 ≈ **2,7**

Kết quả phụ thuộc mạnh vào giả định $u^*$ và hệ số Okun, chỉ dùng để hiểu độ lớn.

#### Diễn giải

Thành công vì Fed giữ lập trường đủ lâu để **kỳ vọng** đổi: khi người ta tin lạm phát sẽ thấp, đường Phillips ngắn hạn dịch xuống và thất nghiệp quay về. Cái giá là suy thoái sâu, rất nhiều doanh nghiệp vay lãi thả nổi và ngành nhạy lãi suất (xây dựng, ô tô) chịu đòn nặng.

#### Bài học và hành động cho SME

1. Khi ngân hàng trung ương quyết tâm chống lạm phát, **đừng đặt cược lãi suất sẽ sớm hạ**.
2. Stress test dòng tiền với lãi vay cao hơn hiện tại 3-5 điểm.
3. Nợ thả nổi ngắn hạn tài trợ tài sản dài hạn là tổ hợp nguy hiểm nhất.

### 3.2. Case thất bại: Target và tồn kho phình to giữa lạm phát (2022)

#### Bối cảnh

Sau giai đoạn người Mỹ mua mạnh hàng gia dụng, điện tử trong đại dịch, đến 2022 lạm phát tăng cao (CPI chung của Mỹ đạt đỉnh khoảng 9,1% YoY tháng 6/2022; số theo BLS, cần đối chiếu), người tiêu dùng chuyển sang hàng thiết yếu và dịch vụ. Target đã đặt hàng nhiều cho các nhóm đang mất cầu.

#### Số liệu công bố (triệu USD, thông cáo quý II/2022 của Target)

| Chỉ tiêu | Q2/2021 | Q2/2022 | Thay đổi |
|---|---|---|---|
| Tổng doanh thu | 25.160 | 26.037 | +3,5% |
| Biên lãi gộp | 30,4% | 21,5% | -8,9 điểm |
| Lợi nhuận hoạt động | 2.467 | 321 | -87,0% |
| Biên hoạt động | 9,8% | 1,2% | -8,6 điểm |
| Tồn kho cuối quý | 11.259 | 15.320 | +36,1% |

#### Bước 1 - Doanh thu thực

Dùng CPI chung của Mỹ bình quân quý II/2022 khoảng 8,6% (theo BLS, cần đối chiếu) làm thước đo xấp xỉ (không phải chỉ số giá riêng của Target):

$$g_{thực} \approx \frac{1,035}{1,086} - 1 \approx -4,7\%$$

Doanh thu "tăng" thực ra là **giảm lượng** (ước tính).

#### Bước 2 - Tồn kho so với bán ra

Ước tính giá vốn = doanh thu × (1 - biên gộp); số ngày tồn kho (DIO) = tồn kho / giá vốn quý × 91. Đây là xấp xỉ vì tổng doanh thu gồm cả thu nhập khác.

| | Q2/2021 | Q2/2022 |
|---|---|---|
| Giá vốn ước tính | 17.511 | 20.439 |
| DIO | ≈ 58,5 ngày | ≈ 68,2 ngày |

#### Bước 3 - Lợi nhuận mất đi đâu

| Yếu tố | Triệu USD |
|---|---|
| Lợi nhuận hoạt động Q2/2021 | 2.467 |
| (+) Doanh thu tăng 877 × biên gộp cũ 30,4% | +267 |
| (-) Biên gộp giảm 8,9 điểm × 26.037 | -2.317 |
| (-) Chênh lệch chi phí và khoản khác | -96 |
| Lợi nhuận hoạt động Q2/2022 | 321 |

Gần như toàn bộ cú sụt đến từ **biên gộp**: giảm giá để xả hàng, cùng chi phí vận chuyển cao hơn. Công ty cũng cho biết đã hủy hơn 1,5 tỷ USD đơn đặt hàng trong quý (theo Retail TouchPoints).

#### Diễn giải

Lạm phát không nâng mọi mặt hàng như nhau. Nó **bóp thu nhập thực**, người mua dồn tiền vào thực phẩm, nhiên liệu và cắt đồ không thiết yếu. Dự báo cầu dựa trên doanh số danh nghĩa quá khứ là sai.

#### Bài học và hành động

1. Dự báo theo **số lượng** từng nhóm hàng, không theo doanh thu.
2. Xả hàng sớm: lỗ nhỏ hôm nay rẻ hơn kho đầy và dòng tiền kẹt.
3. Khi lạm phát cao, theo dõi tỷ trọng thiết yếu và không thiết yếu trong giỏ hàng của khách.
4. Đặt giới hạn tồn kho theo ngày (DIO), vượt ngưỡng thì ngừng đặt.

### 3.3. Case SME Việt Nam: Xưởng bánh kẹo Mộc Lan lập kế hoạch giá 2027 (giả định minh họa)

*Doanh nghiệp, tên và toàn bộ số nội bộ là giả định minh họa; chỉ số vĩ mô và lương tối thiểu là số công bố.*

#### Bối cảnh

Mộc Lan đặt tại vùng I, 40 lao động, bán bánh kẹo cho đại lý. Doanh thu 2025 là 33 tỷ, 2026 ước 36 tỷ; giá bán bình quân 2026 cao hơn 2025 khoảng 6%. Dư nợ vốn lưu động 9 tỷ, lãi 10%/năm. Các biến cố đầu 2027:

- Nghị định 399/2026/NĐ-CP (ký 2/11/2026) tăng lương tối thiểu vùng từ 1/1/2027: vùng I từ 5,31 lên 5,70 triệu đồng/tháng (+7,34%).
- Giảm VAT từ 10% xuống 8% theo Nghị quyết 204/2025/QH15 hết hiệu lực sau 31/12/2026; đến ngày tra cứu **chưa thấy văn bản gia hạn** (cần đối chiếu).
- Mục tiêu CPI 2027 khoảng 4,5%.

#### Bước 1 - Năm 2026 thực sự tăng bao nhiêu

- Tăng danh nghĩa = 36/33 - 1 = **9,09%**
- Tăng thực = 1,0909/1,06 - 1 = **2,92%**

Trong khi GDP thực 9 tháng 2026 tăng 9,01%: xưởng tăng chậm hơn nền kinh tế đáng kể, dù con số trên sổ trông "ngang bằng".

#### Bước 2 - Cơ cấu chi phí và "chỉ số lạm phát riêng"

Giả định mức tăng giá đầu vào 2027: nguyên liệu +5%, lương và bảo hiểm +7,8% (bằng mức bình quân điều chỉnh lương tối thiểu, giả định quỹ lương tăng theo), điện - vận chuyển - bao bì +4,5%, thuê và quản lý +4%, lãi vay lên 11%.

| Khoản | 2026 (tỷ) | Tăng giá | 2027 cùng sản lượng (tỷ) | Phần tăng (tỷ) |
|---|---|---|---|---|
| Nguyên liệu | 19,80 | 5,0% | 20,790 | 0,990 |
| Lương, bảo hiểm | 7,20 | 7,8% | 7,762 | 0,562 |
| Điện, vận chuyển, bao bì | 3,60 | 4,5% | 3,762 | 0,162 |
| Thuê, khấu hao, quản lý | 2,52 | 4,0% | 2,621 | 0,101 |
| Lãi vay | 0,90 | 10% -> 11% | 0,990 | 0,090 |
| **Tổng** | **34,02** | **5,60%** | **35,924** | **1,904** |

Lợi nhuận trước thuế 2026 = 36 - 34,02 = **1,98 tỷ** (biên 5,5%).

Chỉ số chi phí riêng của Mộc Lan là **5,60%**, cao hơn mục tiêu CPI 4,5%. Nếu tăng giá "theo CPI", biên lãi vẫn bị ăn mòn.

#### Bước 3 - Bốn phương án giá

Giả định độ co giãn cầu theo giá của sản phẩm là -1,2 (xem bài 02 về cách ước lượng). Sản lượng: $q = 1 + (-1,2) \times \Delta P$. Chi phí nguyên liệu và biến phí đổi theo q; lương coi là cố định trong ngắn hạn.

| Phương án | Tăng giá | Sản lượng | Doanh thu | Lợi nhuận trước thuế |
|---|---|---|---|---|
| A: giữ giá | 0% | 100% | 36,000 | **0,076** |
| B | 3% | 96,4% | 35,745 | 0,705 |
| C | 5% | 94,0% | 35,532 | 1,081 |
| D | 8% | 90,4% | 35,148 | 1,580 |

Kiểm tra phương án C: doanh thu = 36 × 1,05 × 0,94 = 35,532; chi phí = 19,543 + 7,762 + 3,536 + 2,621 + 0,990 = 34,451; lãi = 1,081.

Giữ giá thì lợi nhuận gần như biến mất (1,98 -> 0,08). Muốn giữ nguyên 1,98 tỷ chỉ bằng giá thì phải tăng khoảng 10,9%, rất rủi ro vì độ co giãn có thể không còn -1,2 ở mức tăng lớn.

#### Bước 4 - Gói giải pháp kết hợp

Tăng giá 5% + tiết kiệm 4% chi phí lao động (sắp ca, giảm tăng ca) + giảm 2% hao hụt nguyên liệu:

| Khoản | Tỷ |
|---|---|
| Doanh thu | 35,532 |
| Nguyên liệu | 19,152 |
| Lương | 7,451 |
| Điện, vận chuyển, bao bì | 3,536 |
| Thuê, quản lý | 2,621 |
| Lãi vay | 0,990 |
| **Lợi nhuận trước thuế** | **1,782** |

Đạt khoảng 90% mức 2026.

#### Bước 5 - Cú VAT quay về 10%

Giá bán lẻ cuối gồm VAT. Nếu VAT trở lại 10% và giữ nguyên giá **chưa** thuế, người mua trả thêm 1,10/1,08 - 1 = **1,85%**. Cộng với tăng giá 5%: 1,05 × 1,10/1,08 - 1 = **6,94%**.

Giả định đại lý chuyển hết sang người mua và độ co giãn vẫn -1,2: sản lượng = 1 - 1,2 × 6,94% = 91,7%.

| Kịch bản | Sản lượng | Lợi nhuận (tỷ) |
|---|---|---|
| Tăng giá 5%, không tiết kiệm, có VAT 10% | 91,7% | 0,772 |
| Gói kết hợp, có VAT 10% | 91,7% | 1,463 |
| Giữ giá chưa thuế, không tiết kiệm, có VAT 10% | 97,8% | -0,179 |

Phương án thay thế "giữ nguyên giá bán lẻ gồm thuế" đồng nghĩa giá chưa thuế phải giảm 1,82% (1,08/1,10 - 1), lỗ nặng hơn.

#### Bước 6 - Stress test và tồn kho nguyên liệu

Nếu nguyên liệu tăng 8% (thay vì 5%), bao bì - vận chuyển 6%, lãi vay 12,5%:

- Giữ giá: lợi nhuận **-0,707 tỷ**
- Tăng giá 5%: lợi nhuận **0,337 tỷ** (chưa tính VAT)

Có nên mua trữ nguyên liệu trước 3 tháng? Giả định chi phí giữ hàng = lãi vốn 10% + kho, hao hụt 8% = 18%/năm, tức 3 tháng ≈ **4,5%** cho lô hàng dùng sau 3 tháng. Mức giá nguyên liệu kỳ vọng tăng trong 3 tháng (từ 5%/năm) chỉ ≈ **1,23%**. Chi phí giữ lớn hơn lợi ích: **không đầu cơ**, trừ mặt hàng có nguy cơ khan hiếm hoặc báo giá tăng đột biến.

#### Quyết định và kế hoạch hành động

| Việc | Thời điểm | Ngưỡng kích hoạt |
|---|---|---|
| Tăng giá 5% chia hai đợt (3% tháng 1, khoảng 1,9% tháng 4) | Q1/2027 | Sản lượng giảm quá 8% thì hoãn đợt 2 |
| Làm gói quy cách nhỏ giữ mức giá dễ mua | Q1 | - |
| Sắp lại ca, đo hao hụt từng công đoạn | Q1-Q2 | Hao hụt chưa giảm sau 8 tuần thì xem lại quy trình |
| Đàm phán giá nguyên liệu 6 tháng, có trần điều chỉnh | Tháng 12/2026 | - |
| Xin hạn mức vay khi còn có lãi tốt trên sổ | Tháng 12/2026 | - |
| Theo dõi văn bản VAT 2027 | Hàng tuần đến khi rõ | Có gia hạn 8% thì dùng lại kịch bản không VAT |

*Giá chia đợt: 1,03 × 1,019 ≈ 1,050. Bảng trên tính cho giá 5% cả năm nên chia đợt sẽ cho lợi nhuận thấp hơn trong quý I.*

#### Bài học

1. Mỗi doanh nghiệp có **lạm phát riêng**; tính nó trước khi đàm phán giá.
2. Giá không phải đòn bẩy duy nhất: năng suất và hao hụt đóng góp khoảng 0,7 tỷ trong gói kết hợp.
3. Thay đổi thuế gián thu tác động tới **cầu**, không chỉ tới kế toán.

---

## IV. Ứng dụng cho SME

### 4.1. Lịch đọc số liệu

| Số liệu | Tần suất, thời điểm | Nơi xem | Đọc cái gì |
|---|---|---|---|
| CPI, lạm phát cơ bản | Hàng tháng (số tháng 11/2026 công bố ngày 3/12) | nso.gov.vn | MoM, YoY, bình quân; nhóm liên quan đến đầu vào của bạn |
| GDP, lao động | Hàng quý (quý III công bố đầu tháng 10) | nso.gov.vn | Ngành của bạn, thu nhập bình quân |
| Lãi suất | Theo công bố của NHNN và ngân hàng | sbv.gov.vn | Lãi vay phát sinh mới, kỳ hạn của bạn |
| Tỷ giá | Hàng ngày | NHNN, ngân hàng giao dịch | Tỷ giá bán ra nếu nhập khẩu, mua vào nếu xuất khẩu |
| Xuất nhập khẩu | Hàng tháng | Cục Thống kê, Hải quan | Mặt hàng, thị trường liên quan |
| Lương tối thiểu, thuế | Khi có văn bản | Công báo, cơ quan thuế | Ngày hiệu lực |

### 4.2. Quyết định giá: quy trình 5 bước

```
 (1) Tính chỉ số chi phí riêng  ->  (2) So với CPI và giá đối thủ
          │                                   │
          ▼                                   ▼
 (3) Ước lượng co giãn cầu      ->  (4) Mô phỏng 3-4 mức giá
                                              │
                                              ▼
                                   (5) Tăng theo đợt, đo sản lượng
```

$$\pi_{riêng} = \sum_i s_i \times \pi_i$$

với $s_i$ là tỷ trọng khoản chi phí i, $\pi_i$ là mức tăng giá của khoản đó. Đây chính là CPI Laspeyres cho một doanh nghiệp.

**Điều khoản trượt giá trong hợp đồng** (mẫu minh họa, cần luật sư rà soát):

$$P_{mới} = P_{gốc} \times \left(a + b \frac{NL_{mới}}{NL_{gốc}} + c \frac{CPI_{mới}}{CPI_{gốc}}\right), \quad a+b+c = 1$$

Ví dụ giả định: a = 0,2; b = 0,5; c = 0,3; nguyên liệu +8%, CPI +4%: hệ số = 0,2 + 0,5×1,08 + 0,3×1,04 = **1,052**, giá tăng 5,2%. Nên thỏa thuận ngưỡng kích hoạt (ví dụ chỉ điều chỉnh khi lệch quá 3%) và trần.

### 4.3. Quyết định lương

**Lương thực** là thứ người lao động cảm nhận:

$$w_{thực} = \frac{1 + \%\ \text{tăng lương}}{1 + \pi} - 1$$

| Trường hợp | Tính | Ý nghĩa |
|---|---|---|
| Thị trường, quý III/2026: thu nhập +9,9% YoY, CPI bình quân quý III +4,80% | 1,099/1,048 - 1 = 4,87% | Chuẩn so sánh: thu nhập thực toàn thị trường tăng gần 5% |
| Tăng 7,8% khi CPI 4,5% | 1,078/1,045 - 1 = 3,16% | Có tăng thực nhưng dưới mức thị trường quý III |
| Tăng 3% khi CPI 4,5% | 1,03/1,045 - 1 = -1,44% | Thực chất là giảm lương, dễ nghỉ việc |

**Lương tối thiểu vùng** (đồng/tháng; cần đối chiếu địa bàn trong phụ lục nghị định):

| Vùng | 2026 (NĐ 293/2025) | Từ 1/1/2027 (NĐ 399/2026) | Tăng |
|---|---|---|---|
| I | 5.310.000 | 5.700.000 | 7,34% |
| II | 4.730.000 | 5.080.000 | 7,40% |
| III | 4.140.000 | 4.450.000 | 7,49% |
| IV | 3.700.000 | 4.040.000 | 9,19% |

Kiểm tra cả **hiệu ứng dây chuyền**: nâng bậc thấp nhất mà giữ bậc trên sẽ làm thợ lâu năm bất mãn. Tăng lương phải đi cùng chỉ tiêu năng suất; nếu lương tăng 7,8% mà năng suất không đổi, chi phí lao động trên một sản phẩm tăng 7,8%.

### 4.4. Quyết định tồn kho

Quy tắc so sánh: trữ trước chỉ đáng khi

$$\text{Mức giá kỳ vọng tăng trong thời gian giữ} > \text{Chi phí giữ hàng trong thời gian đó} + \text{phần bù rủi ro}$$

Chi phí giữ gồm lãi vốn, kho, bảo hiểm, hao hụt, lỗi thời.

| Bối cảnh | Nguyên liệu bền, ổn định | Hàng dễ hỏng, thời trang |
|---|---|---|
| Lạm phát thấp, ổn định | Đặt theo EOQ (xem module Vận hành) | Đặt nhỏ, bổ sung thường xuyên |
| Giá đầu vào tăng nhanh, chắc chắn | Cân nhắc trữ thêm 1-2 chu kỳ, kiểm tra dòng tiền | Không trữ, khóa giá bằng hợp đồng |
| Cầu suy yếu | Giảm điểm đặt hàng | Xả hàng sớm |

### 4.5. Quyết định vay vốn, tỷ giá, xuất nhập khẩu

| Tín hiệu | Rủi ro | Hành động |
|---|---|---|
| Lạm phát vượt mục tiêu, tín dụng nóng | Lãi suất có thể tăng | Ưu tiên cố định lãi, kéo dài kỳ hạn |
| Lạm phát hạ, lãi suất giảm | Bỏ lỡ cơ hội tái cấu trúc | Đàm phán lại khoản vay |
| Tỷ giá biến động, bạn nhập khẩu | Giá vốn tăng | Hợp đồng kỳ hạn, đa dạng nguồn, điều khoản tỷ giá |
| Bạn xuất khẩu, nội tệ lên giá | Doanh thu quy VND giảm | Báo giá có biên an toàn, phòng hộ |
| Nhập khẩu tăng nhanh hơn xuất khẩu | Áp lực tỷ giá, cạnh tranh hàng nhập | Rà soát đầu vào nhập |

Bối cảnh: 11 tháng 2026 Việt Nam nhập siêu 7,81 tỷ USD dù ba tháng gần nhất xuất siêu; một số tổng hợp ngân hàng đầu tháng 12 cho thấy tỷ giá bán tại Vietcombank quanh 26.230 đồng/USD (7/12). Không dùng một điểm dữ liệu để đoán xu hướng.

### 4.6. Sai lầm thường gặp

| Sai lầm | Vì sao sai | Làm đúng |
|---|---|---|
| Coi doanh thu tăng là tăng trưởng | Lẫn giá với lượng | Tách bằng công thức 2.2.3 |
| Thấy CPI MoM âm liền giảm giá | Cú sốc xăng một tháng | Nhìn lạm phát cơ bản và chi phí riêng |
| Lãi thực = lãi - CPI của một tháng bất kỳ | MoM, YoY, bình quân khác nhau | Chọn thước đo theo kỳ hạn khoản vay |
| Lấy GDP quốc gia làm dự báo doanh số | Ngành và địa phương khác nhau | Dùng số ngành, địa bàn, dữ liệu bán của mình |
| Coi mục tiêu của Quốc hội là dự báo | Mục tiêu có thể không đạt | Lập 3 kịch bản |
| Thất nghiệp thấp nghĩa là không tuyển được ai | Khác nhau theo kỹ năng, độ tuổi | Khảo sát lương địa bàn |
| Trữ hàng vì "kiểu gì giá cũng tăng" | Bỏ qua chi phí vốn | Tính bất đẳng thức ở 4.4 |

---

## V. Tools & Templates

### 5.1. Bảng theo dõi vĩ mô một trang (Google Sheets / Excel)

| Chỉ số | Kỳ | Giá trị | Kỳ trước | Mũi tên | Tác động với tôi | Người phụ trách |
|---|---|---|---|---|---|---|
| CPI YoY | T11/2026 | 3,14% | 5,08% (T9) | xuống | Chưa giảm giá: cơ bản vẫn 3,68% | Chủ DN |
| Lãi vay của tôi | | | | | | Kế toán |
| Tỷ giá bán | | | | | | Thu mua |
| Giá nguyên liệu chính | | | | | | Thu mua |
| Tỷ lệ nghỉ việc nội bộ | | | | | | Nhân sự |

### 5.2. Công thức bảng tính

Giả sử: B2 = tăng trưởng danh nghĩa, B3 = tăng giá bán, B4 = lãi danh nghĩa, B5 = lạm phát kỳ vọng, B6 = % tăng giá dự kiến, B7 = độ co giãn (số âm).

| Việc | Công thức |
|---|---|
| Tăng trưởng thực | `=(1+B2)/(1+B3)-1` |
| Lãi suất thực | `=(1+B4)/(1+B5)-1` |
| Chỉ số chi phí riêng | `=SUMPRODUCT(C10:C14, D10:D14)/SUM(C10:C14)` (C: chi phí, D: mức tăng) |
| Sản lượng sau tăng giá | `=1+B7*B6` |
| Doanh thu sau tăng giá | `=DoanhThu*(1+B6)*(1+B7*B6)` |
| CPI kiểu Laspeyres | `=SUMPRODUCT(GiaMoi, LuongGoc)/SUMPRODUCT(GiaGoc, LuongGoc)*100` |
| Giá theo điều khoản trượt giá | `=GiaGoc*(a + b*NL_moi/NL_goc + c*CPI_moi/CPI_goc)` |

Dùng Data Table (What-If Analysis) để chạy lợi nhuận theo hai biến: mức tăng giá và độ co giãn.

### 5.3. Mẫu ba kịch bản 2027 (điền theo doanh nghiệp)

| Biến | Thuận lợi | Cơ sở | Bất lợi |
|---|---|---|---|
| CPI bình quân | 3,5% | 4,5% | 6% |
| Lãi vay | 9,5% | 11% | 13% |
| Nguyên liệu | +2% | +5% | +9% |
| Cầu (lượng) | +5% | 0% | -8% |
| Hành động | Mở rộng có điều kiện | Kế hoạch chuẩn | Cắt định phí, giữ tiền |

*Các con số kịch bản là giả định minh họa, không phải dự báo.*

### 5.4. Công cụ và nguồn

| Nguồn / công cụ | Dùng để | Chi phí |
|---|---|---|
| Cục Thống kê (nso.gov.vn) | CPI, GDP, lao động | Miễn phí |
| Ngân hàng Nhà nước (sbv.gov.vn) | Lãi suất điều hành, tỷ giá trung tâm | Miễn phí |
| IMF DataMapper, World Bank Open Data | So sánh quốc tế, chuỗi dài | Miễn phí |
| Google Sheets / Excel | Bảng theo dõi, mô phỏng | Miễn phí / theo gói đang dùng |
| Phần mềm kế toán, bán hàng đang dùng (MISA, KiotViet, Sapo...) | Giá vốn, sản lượng, vòng quay tồn | Xem file công cụ SME ở thư mục gốc |

---

## VI. Bài tập thực hành

### Bài 1 - Danh nghĩa và thực

Cửa hàng có doanh thu 2025 là 8 tỷ, 2026 là 8,8 tỷ; giá bán bình quân tăng 7%. Tăng trưởng thực?

**Đáp án**: danh nghĩa 10%; thực = 1,10/1,07 - 1 = **2,80%**.

### Bài 2 - GDP ba phương pháp

Người trồng cà phê bán hạt cho xưởng rang 200; xưởng rang bán cho quán 320; quán bán cho khách 600 (triệu). Tính GDP.

**Đáp án**: giá trị gia tăng = 200 + 120 + 280 = **600**, bằng chi tiêu cuối cùng 600. Tổng doanh thu 1.120 là sai.

### Bài 3 - CPI Laspeyres

Rổ gốc: gạo 10 kg giá 20 nghìn, điện 100 kWh giá 2 nghìn. Năm sau gạo 22 nghìn, điện 2,2 nghìn. CPI?

**Đáp án**: gốc = 200 + 200 = 400; mới = 220 + 220 = 440; CPI = **110**.

### Bài 4 - Lãi suất thực

Vay 12%, lạm phát kỳ vọng 5%. Dự án lợi suất thực 6%. Có nên vay?

**Đáp án**: lãi thực = 1,12/1,05 - 1 = **6,67%** > 6%. Không: ngay cả khi chưa cộng phần bù rủi ro, chênh lệch đã âm. (Nếu lãi vay được khấu trừ thuế, tính lại cả hai vế sau thuế.)

### Bài 5 - Thị trường lao động

Dân số 15+ là 1.000; có việc 640; thất nghiệp 20; còn lại không tìm việc. Tính LFPR, u. Nếu 10 người thất nghiệp bỏ tìm việc?

**Đáp án**: LF = 660; LFPR = 66%; u = 20/660 = **3,03%**. Sau đó LF = 650, u = 10/650 = **1,54%**, LFPR = 65%. Thất nghiệp "giảm" nhưng không ai có thêm việc.

### Bài 6 - Okun và Phillips (giả định minh họa)

g* = 6%, hệ số c = 2, kinh tế tăng 3%. $\pi^e$ = 4%, $\beta$ = 0,5, $u^*$ = 2,5%, u đầu kỳ 2,5%. Dự báo u và π.

**Đáp án**: Δu = -(1/2)(3 - 6) = +1,5 điểm, u = 4%. π = 4 - 0,5×(4 - 2,5) = **3,25%**. Nhắc lại: ở Việt Nam hai quan hệ này yếu, chỉ là bài tập cơ chế.

### Bài 7 - Tình huống tổng hợp

Quán cơm văn phòng bán 200 suất/ngày giá 45 nghìn, biến phí 25 nghìn/suất. Nguyên liệu (chiếm toàn bộ biến phí) tăng 8%. Độ co giãn -1,0. So sánh giữ giá và tăng giá 5% theo lãi góp mỗi ngày.

**Đáp án**:
- Trước: 200 × (45 - 25) = 4.000 nghìn = 4,0 triệu đồng/ngày.
- Biến phí mới = 25 × 1,08 = 27 nghìn.
- Giữ giá: 200 × (45 - 27) = 3.600 nghìn = **3,6 triệu**.
- Tăng 5%: giá 47,25 nghìn, lượng 200 × 0,95 = 190; lãi góp = 190 × 20,25 = 3.847,5 nghìn ≈ **3,848 triệu**.
- Tăng giá tốt hơn, nhưng vẫn chưa bù đủ; cần xem thêm khẩu phần, nhà cung cấp, món biên cao.

---

## PHỤ LỤC: CHECKLIST GDP, LẠM PHÁT, THẤT NGHIỆP TỔNG HỢP

### A. Khi đọc một con số vĩ mô

□ Đây là số danh nghĩa hay thực?
□ So với kỳ nào (tháng trước, cùng kỳ, đầu năm, bình quân)?
□ Là số ước tính, số chính thức, mục tiêu hay dự báo?
□ Phạm vi: toàn quốc, địa phương, ngành, độ tuổi nào?
□ Nguồn và ngày công bố đã ghi lại chưa?
□ Có hiệu ứng nền hoặc cú sốc một lần không?

### B. Trước khi đổi giá

□ Đã tính chỉ số chi phí riêng
□ Đã tách tăng trưởng thực của doanh thu
□ Đã ước lượng độ co giãn (hoặc thử giá nhỏ)
□ Đã mô phỏng ít nhất 3 mức giá
□ Đã kiểm tra tác động VAT và thuế khác theo văn bản hiện hành
□ Có ngưỡng để dừng hoặc đảo quyết định

### C. Trước khi tăng lương

□ Đối chiếu lương tối thiểu vùng đúng địa bàn
□ Tính lương thực theo lạm phát kỳ vọng
□ Xem hiệu ứng dây chuyền giữa các bậc
□ Gắn với chỉ tiêu năng suất, tỷ lệ nghỉ việc

### D. Trước khi trữ hàng hoặc vay

□ So mức tăng giá kỳ vọng với chi phí giữ hàng
□ Tính lãi suất thực, không trộn thực với danh nghĩa
□ Stress test lãi vay +3 điểm và doanh số -10%
□ Kiểm tra rủi ro tỷ giá nếu có xuất nhập khẩu
□ Giữ đủ tiền mặt cho ít nhất vài tháng định phí

### E. Bảng công thức tổng hợp

| Nội dung | Công thức |
|---|---|
| GDP chi tiêu | $GDP = C + I + G + (X - M)$ |
| Giá trị gia tăng | VA = doanh thu - đầu vào mua ngoài |
| Deflator | $\text{Danh nghĩa} / \text{Thực} \times 100$ |
| GNI | $GDP + NFIA$ |
| Tăng trưởng thực | $(1+g_{dn})/(1+\pi) - 1$ |
| CPI Laspeyres | $\sum p_t q_0 / \sum p_0 q_0 \times 100$ |
| Đóng góp nhóm hàng | $w_i \times \%\Delta p_i$ |
| Phương trình số lượng | $MV = PY$ |
| Fisher | $r = (1+i)/(1+\pi) - 1$ |
| Thất nghiệp | $u = U/LF$ |
| Tham gia lực lượng lao động | $LF / POP_{15+}$ |
| Phillips | $\pi = \pi^e - \beta(u-u^*) + \nu$ |
| Okun | $(Y-Y^*)/Y^* \approx -c(u-u^*)$ |
| Tỷ lệ hy sinh | % sản lượng mất / số điểm lạm phát giảm |
| Chi phí riêng | $\sum s_i \pi_i$ |
| Trượt giá | $P_0 (a + b \cdot NL_1/NL_0 + c \cdot CPI_1/CPI_0)$ |

---

*Tài liệu tham khảo: Mankiw, Macroeconomics; Blanchard, Macroeconomics; Phillips (1958), Economica; Okun (1962), "Potential GNP: Its Measurement and Significance"; Friedman (1968), American Economic Review; Fisher (1911, 1930). Số liệu: Cục Thống kê - [báo cáo quý III/2026](https://www.nso.gov.vn/bai-top/2026/10/bao-cao-tinh-hinh-kinh-te-xa-hoi-quy-iii-va-9-thang-nam-2026/), [lao động quý III/2026](https://www.nso.gov.vn/tin-tuc-thong-ke/2026/10/thong-cao-bao-chi-ve-tinh-hinh-lao-dong-viec-lam-quy-iii-va-9-thang-nam-2026/), [CPI tháng 11/2026](https://www.nso.gov.vn/en/data-and-statistics/2026/12/consumer-price-index-cpi-gold-price-index-and-us-dollar-price-index-in-november-and-in-eleven-months-of-2026/), [năm 2025](https://www.nso.gov.vn/bai-top/2026/01/thong-cao-bao-chi-tinh-hinh-kinh-te-xa-hoi-quy-iv-va-nam-2025/), [GDP 2024](https://www.nso.gov.vn/du-lieu-va-so-lieu-thong-ke/2025/01/bao-cao-tinh-hinh-kinh-te-xa-hoi-quy-iv-va-nam-2024/); [CPI nhóm hàng và lạm phát cơ bản](https://baotintuc.vn/cpi-thang-11-giam-141-post1407920.html), [đóng góp của giao thông](https://daibieunhandan.vn/gia-xang-dau-giam-manh-keo-cpi-thang-11-giam-1-41-10445994.html); [GNI 2025 - VietnamPlus](https://en.vietnamplus.vn/vietnams-economic-momentum-reflected-in-new-income-status-post347795.vnp); [lãi suất tháng 9/2026 - VietnamNet](https://vietnamnet.vn/lai-suat-huy-dong-len-toi-8-2-nam-cho-vay-binh-quan-gan-11-2567847.html); [Nghị định 399/2026/NĐ-CP - Nhân Dân](https://nhandan.vn/tang-muc-luong-toi-thieu-vung-tu-ngay-112027-post999945.html); [Nghị quyết 204/2025/QH15](https://thuvienphapluat.vn/van-ban/Thue-Phi-Le-Phi/Resolution-204-2025-QH15-reduction-in-value-added-tax-663154.aspx); [mục tiêu 2027](https://tapchikinhtetaichinh.vn/quoc-hoi-quyet-nghi-nam-2027-tang-truong-tu-10-tro-len-cpi-khoang-4-5-171817.html); [xuất nhập khẩu 11 tháng 2026](https://thoibaotaichinhvietnam.vn/xuat-nhap-khau-11-thang-vuot-moc-1-137-ty-usd-207905.html); [IMF - VIR](https://vir.com.vn/imf-supports-vietnams-growth-outlook-after-review-165228.html); [tỷ giá 8/12/2026](https://vietbao.vn/index%2ephp/print-618344.html); [St. Louis Fed - Great Inflation](https://www.stlouisfed.org/publications/page-one-economics/2012/10/01/the-great-inflation-a-historical-overview-and-lessons-learned); [FRASER](https://fraser.stlouisfed.org/blog/?p=2106); Goodfriend & King, [NBER w11562](https://nber.org/system/files/working_papers/w11562/w11562.pdf); [lạm phát 2008, 2011 - Vietstock](https://vietstock.vn/2011/03/tin-hieu-vi-mo-2008-va-2011-tuong-dong-va-khac-biet-582-183037.htm); [CPI năm gốc 2024](https://www.nso.gov.vn/wp-content/uploads/2026/01/DVG_Infographics-CPI-1.pdf); [Retail TouchPoints](https://www.retailtouchpoints.com/news/target-net-earnings-drop-90-in-q2-2022-while-walmart-sees-grocery-growth/115106/); [Target Q2/2022](https://corporate.target.com/press/releases/2022/08/Target-Corporation-Reports-Second-Quarter-Earnings); [Federal Reserve History - suy thoái 1981-82](https://www.federalreservehistory.org/essays/recession-of-1981-82).*
