# 04. Lập kế hoạch Nhu cầu và Dự báo (Demand Planning & Forecasting)

> **Mục tiêu**: Biến một con số dự báo thành một **quyết định cả công ty cùng làm theo**: làm sạch tín hiệu nhu cầu, xử lý hàng mới, khuyến mãi và hàng bán lác đác, đo xem từng bước chỉnh sửa có làm dự báo tốt lên không (FVA), và đi đến đồng thuận.

Các phương pháp chuỗi thời gian cơ bản (trung bình động, san bằng số mũ, Holt-Winters, hồi quy, chỉ số mùa vụ, MAD/MAPE, tracking signal, Delphi, ARIMA/ML) đã có ở [07-forecasting.md](../6-operations-management/07-forecasting.md) và **không lặp lại ở đây**. File này bắt đầu từ chỗ file đó dừng: khi mô hình đã chạy ra số, doanh nghiệp làm gì tiếp.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST DEMAND PLANNING TỔNG HỢP](#phụ-lục-checklist-demand-planning-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh: vì sao có mô hình tốt mà vẫn thiếu và thừa hàng?

Hãy hình dung một công ty bán đồ khô. Bộ phận kinh doanh đặt chỉ tiêu 12.000 hũ cho tháng Tết. Kế toán lập ngân sách theo 10.000 hũ. Kho đặt nguyên liệu theo "kinh nghiệm chị trưởng kho" là 14.000. Phần mềm dự báo ra 11.200. Bốn con số này đều "có lý", nhưng công ty chỉ có một nhà xưởng, một khoản vốn và một đợt Tết.

Sai số dự báo chỉ là một phần của vấn đề. Phần còn lại là **tổ chức**: dữ liệu đầu vào sai (bán hàng bị chặn bởi hết hàng), thông tin không được đưa vào (marketing sắp chạy khuyến mãi mà không báo), con số bị chỉnh theo lợi ích (bán hàng hạ dự báo để dễ vượt chỉ tiêu, hoặc nâng lên để chắc có hàng), và không ai chịu trách nhiệm về con số cuối cùng.

**Demand planning** (lập kế hoạch nhu cầu) là quy trình quản lý giải quyết phần đó: thu thập tín hiệu, tạo dự báo nền, bổ sung thông tin kinh doanh, đồng thuận, rồi theo dõi sai lệch.

### 1.2. Ba con số không được nhầm: dự báo, mục tiêu, kế hoạch

| Khái niệm | Câu hỏi nó trả lời | Ai sở hữu | Được phép "lạc quan" không? |
|---|---|---|---|
| **Dự báo (Forecast)** | Nhiều khả năng khách sẽ mua bao nhiêu? | Demand planner | Không. Phải không thiên lệch |
| **Mục tiêu (Target)** | Chúng ta muốn bán bao nhiêu? | Ban lãnh đạo, Sales | Có, mục tiêu được phép thách thức |
| **Kế hoạch cung (Supply plan)** | Sẽ mua/sản xuất bao nhiêu? | Operations | Tính từ dự báo, cộng tồn kho an toàn và ràng buộc |

Sai lầm phổ biến nhất là dùng **mục tiêu làm dự báo**. Nếu mục tiêu cao hơn khả năng thực tế 20% mà kho mua theo mục tiêu, công ty tự tạo ra tồn kho thừa. Khi mục tiêu cao hơn dự báo, khoảng chênh đó nên được ghi ra thành **kế hoạch hành động** (khuyến mãi nào, kênh mới nào, chi bao nhiêu), không âm thầm cộng vào dự báo.

### 1.3. Nhu cầu không phải doanh số

Hệ thống bán hàng ghi **lượng bán được**, còn demand planner cần **lượng khách muốn mua**. Hai số này khác nhau khi:

- **Hết hàng (stockout)**: khách muốn mua 50 nhưng kho còn 30, hệ thống ghi 30. Dữ liệu bị **cắt cụt (censored demand)**. Dùng nguyên số này để dự báo thì dự báo thấp, đặt ít, lại hết hàng: vòng xoáy tự củng cố.
- **Giao trễ, nợ đơn**: đơn tháng này giao tháng sau làm lệch mùa vụ. Nên dự báo theo **ngày khách muốn nhận**, không theo ngày xuất kho.
- **Khách mua thay thế**: hết mẫu A nên mua mẫu B, làm B được "thổi phồng".
- **Trả hàng**: cần thống nhất dự báo doanh số gộp hay ròng (đặc biệt với thương mại điện tử và bán COD).
- **Đơn một lần lớn** (dự án, đấu thầu): tách ra khỏi chuỗi thường xuyên, quản lý riêng như danh sách đơn.

### 1.4. Nguồn gốc và các cột mốc

| Mốc | Đóng góp | Ghi chú |
|---|---|---|
| Bates & Granger (1969) | Trung bình nhiều dự báo độc lập thường tốt hơn chọn một dự báo | Nền tảng của "kết hợp dự báo" |
| Bass (1969) | Mô hình khuếch tán sản phẩm mới (đổi mới + bắt chước) | Dùng cho hàng bền, công nghệ |
| Croston (1972) | Tách nhu cầu rời rạc thành "lượng mỗi lần mua" và "khoảng cách giữa các lần mua" | Có thiên lệch, sau được sửa |
| Fisher, Hammond, Obermeyer, Raman (1994) | "Accurate response": đo độ bất định, hoãn quyết định đến khi có tín hiệu sớm | Case 3.1 |
| Syntetos, Boylan và cộng sự (2005) | Sửa thiên lệch Croston (SBA) và cách phân loại ADI/CV² | Mục 2.4 |
| Fildes và cộng sự (2009) | Đo thực nghiệm tác động của việc người chỉnh dự báo | Mục 2.6 |
| Gilliland (khoảng 2010) | Phổ biến **Forecast Value Added (FVA)** | Mục 2.5 |
| Teunter, Syntetos, Babai (2011) | Phương pháp TSB cho hàng rời rạc có nguy cơ lỗi thời | Mục 2.4 |
| Oliver Wight và các nhà tư vấn (từ thập niên 1980) | S&OP, sau mở rộng thành IBP | Xem [file 12](./12-performance-measurement-and-sop.md) |

### 1.5. Bản đồ quy trình demand planning hàng tháng

```
  Dữ liệu bán + tồn + hết hàng          Thông tin phía trước (khuyến mãi, giá,
          │                              kênh mới, đơn đặt trước, sự kiện)
          ▼                                        │
  [1] Làm sạch nhu cầu ──► [2] Dự báo nền (thống kê/mô hình)
                                   │
                                   ▼
                    [3] Làm giàu dự báo (Sales, Marketing) ◄──┘
                                   │
                                   ▼
                    [4] Họp đồng thuận → MỘT con số + khoảng
                                   │
                                   ▼
                    [5] Chuyển sang kế hoạch cung / S&OP
                                   │
                                   ▼
                    [6] Đo sai số, bias, FVA ──► phản hồi về [1]-[4]
```

Điểm quan trọng nhất là mũi tên cuối: không đo thì không biết bước nào thêm giá trị.

### 1.6. Giới hạn và phê bình: điều demand planning không làm được

| Vấn đề | Nội dung | Hệ quả thực hành |
|---|---|---|
| Độ bất định không xóa được | Phần nhiễu ngẫu nhiên của nhu cầu không mô hình nào đoán ra | Đặt mục tiêu "tốt hơn naïve", không đặt "đúng 95%" |
| Thước đo có thể đánh lừa | Một mô hình thắng theo WMAPE có thể thua theo tồn kho và mức phục vụ | Đánh giá thêm kết quả vận hành |
| Quy trình thành hình thức | Họp đồng thuận đều đặn nhưng không ai đổi quyết định đặt hàng | Mỗi con số chốt phải gắn một hành động |
| Dự báo tự làm đúng mình | Dự báo thấp dẫn đến đặt ít, bán ít, rồi "xác nhận" dự báo | Ghi hết hàng và làm sạch dữ liệu |
| FVA đo trung bình | Một người có thể giỏi ở vài sản phẩm, kém ở phần còn lại | Tách FVA theo nhóm, đủ số quan sát |
| Bằng chứng tùy bối cảnh | Nghiên cứu về điều chỉnh thủ công chỉ gồm một số doanh nghiệp | Kiểm chứng trên dữ liệu của mình |

Kết luận thực dụng: đầu tư vào dự báo chỉ đáng khi nó **thay đổi một quyết định**. Với hàng lead time rất ngắn và có thể đặt bổ sung mỗi ngày, rút lead time và đặt nhỏ thường đáng giá hơn tinh chỉnh mô hình. Kết quả các cuộc thi dự báo M4, M5 đã được tóm tắt trong [07-forecasting.md](../6-operations-management/07-forecasting.md).

---

## II. Chi tiết từng thành phần

### 2.1. Làm sạch nhu cầu: khôi phục lượng bị mất do hết hàng

**Tại sao?** Nếu bỏ qua, mô hình học từ lịch sử "bị chặn trần" và dự báo thấp có hệ thống đúng ở những sản phẩm bán chạy.

**Ba cách, từ đơn giản đến kỹ hơn:**

1. Bỏ các ngày hết hàng ra khỏi tính toán (đơn giản, mất dữ liệu).
2. **Ngoại suy theo tỷ lệ thời gian**: nếu hết hàng lúc 15h và lịch sử cho thấy đến 15h thường bán được 60% doanh số cả ngày, nhu cầu ước tính = lượng bán / 0,6.
3. Dùng mô hình thống kê cho dữ liệu kiểm duyệt (Tobit hoặc tương tự), cần người có chuyên môn.

**Ví dụ (giả định minh họa)**: một quầy bánh bán 14 ngày; 5 ngày hết hàng giữa chừng.

| Ngày | 5 | 7 | 9 | 12 | 14 |
|---|---|---|---|---|---|
| Lượng bán trước khi hết | 30 | 30 | 30 | 30 | 30 |
| Tỷ lệ doanh số thường đạt tại giờ hết hàng | 62% | 70% | 55% | 75% | 60% |
| Nhu cầu ước tính | 48,4 | 42,9 | 54,5 | 40,0 | 50,0 |

9 ngày còn lại bán đúng nhu cầu: 42, 38, 40, 45, 52, 41, 39, 44, 55.

| Cách tính trung bình ngày | Kết quả |
|---|---|
| Lấy thẳng doanh số 14 ngày | **39,0** |
| Chỉ 9 ngày không hết hàng | **44,0** |
| Ngoại suy 5 ngày hết hàng rồi lấy đủ 14 ngày | **45,1** |

Ước tính nhu cầu bị mất trong 14 ngày là 85,8 đơn vị, tức 13,6% nhu cầu. Con số này giả định đường cong bán trong ngày ổn định; hãy kiểm tra giả định đó trước khi tin. Cách 1 (bỏ ngày hết hàng) cũng có thể lệch: ngày hết hàng thường chính là ngày đông khách.

### 2.2. Dự báo sản phẩm mới

Sản phẩm mới không có lịch sử, nên mọi phương pháp đều **mượn thông tin**: từ sản phẩm tương tự, từ khách hàng, hoặc từ những ngày bán đầu tiên. Fisher (1997) ghi nhận sai số dự báo tại thời điểm cam kết sản xuất của hàng "chức năng" (nhu yếu phẩm) khoảng 10%, còn của hàng "đổi mới" (thời trang, công nghệ) là 40-100%. Vì vậy với hàng mới, đừng đưa một con số, hãy đưa **khoảng** và **kế hoạch phản ứng**.

#### 2.2.1. Phương pháp tương tự (analog)

Chọn 2-4 sản phẩm cũ giống về giá, kênh, mùa, khách; lấy **hình dạng** đường bán (tỷ trọng từng tuần), rồi chỉnh **độ lớn** bằng doanh số thực 2 tuần đầu.

**Ví dụ (giả định minh họa)**, 8 tuần đầu của 3 sản phẩm tương tự:

| Sản phẩm | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | Tỷ trọng 2 tuần đầu |
|---|---|---|---|---|---|---|---|---|---|
| A | 120 | 150 | 170 | 160 | 140 | 130 | 120 | 110 | 24,5% |
| B | 200 | 260 | 300 | 290 | 250 | 230 | 210 | 200 | 23,7% |
| C | 80 | 95 | 110 | 100 | 90 | 85 | 80 | 75 | 24,5% |

Sản phẩm mới bán 90 và 130 trong 2 tuần đầu (tổng 220). Trung bình tỷ trọng tích lũy 2 tuần của 3 analog là 24,24%, nên tổng 8 tuần ước tính $= 220 / 0{,}2424 \approx 907$ đơn vị (khoảng 896-928 nếu dùng từng analog). Còn lại 687 đơn vị cho 6 tuần: xấp xỉ 140, 132, 116, 108, 100, 93.

Cảnh báo: khoảng 896-928 hẹp chỉ vì ba analog có hình dạng giống nhau, **không** phản ánh độ bất định thực. Hãy nhân thêm biên dựa trên sai số lịch sử của cách làm này.

#### 2.2.2. Mô hình khuếch tán Bass

**Tại sao?** Sản phẩm bền, mua lần đầu (thiết bị mới, ứng dụng) lan theo hai lực: người tự thử (hệ số đổi mới $p$) và người bắt chước người đã mua (hệ số bắt chước $q$). Tỷ lệ người đã mua tích lũy:

$$F(t) = \frac{1 - e^{-(p+q)t}}{1 + \dfrac{q}{p}e^{-(p+q)t}}$$

Doanh số kỳ $t$ bằng $m\,[F(t)-F(t-1)]$, với $m$ là tổng thị trường tiềm năng. Đỉnh xảy ra khi $t^* = \ln(q/p)/(p+q)$.

**Ví dụ (giả định minh họa)**: $m = 50.000$, $p = 0{,}03$, $q = 0{,}38$, đơn vị năm. Các giá trị $p, q$ này ở mức các tổng quan hay nêu cho hàng bền, chỉ dùng để minh họa.

| Năm | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Bán trong năm | 1.788 | 2.465 | 3.272 | 4.133 | 4.902 | 5.402 | 5.489 | 5.136 |
| Tích lũy | 1.788 | 4.253 | 7.525 | 11.658 | 16.560 | 21.962 | 27.450 | 32.587 |

Đỉnh lý thuyết tại $t^* \approx 6{,}19$ năm. **Giới hạn**: $m$, $p$, $q$ rất khó ước lượng trước khi có vài kỳ dữ liệu, và mô hình không xử lý mua lại, đối thủ hay thay đổi giá. Với hàng tiêu dùng mua lặp lại của SME, phương pháp analog thực dụng hơn.

#### 2.2.3. Tín hiệu sớm và đặt thử

Lấy đơn đặt trước của một nhóm khách đại diện, pre-order, lượt đăng ký, hoặc doanh số 3-14 ngày đầu rồi chia cho tỷ lệ lịch sử. Case SME thời trang ở [file dự báo vận hành](../6-operations-management/07-forecasting.md) minh họa cách này; Case 3.1 và 3.4 dưới đây dùng tiếp. Điều kiện bắt buộc: chuỗi cung ứng phải **đặt bổ sung kịp** trong khi còn bán được (xem [thiết kế chuỗi cung ứng](./01-supply-chain-design.md) về trì hoãn khác biệt hóa và đáp ứng nhanh).

### 2.3. Khuyến mãi

**Tại sao khó?** Một tuần khuyến mãi bán gấp nhiều lần không có nghĩa là thêm bấy nhiêu doanh số. Cần tách:

| Thành phần | Ý nghĩa |
|---|---|
| **Baseline** | Lượng sẽ bán nếu không khuyến mãi |
| **Uplift gộp** | Lượng bán tuần KM trừ baseline |
| **Pull-forward** (mua trước) | Sụt giảm các tuần sau vì khách đã trữ |
| **Cannibalization** | Sản phẩm khác của chính mình bị mất doanh số |
| **Halo** | Sản phẩm liên quan bán thêm (nếu đo được) |

**Ví dụ (giả định minh họa)**, đơn vị tiền: nghìn đồng.
Baseline 1.000 chai/tuần, giá 100, giá vốn 65. Tuần KM giá 80 bán 2.600 chai; hai tuần sau bán 700 và 850. Sản phẩm cùng dòng giảm từ 600 xuống 450 (lãi gộp 30/chai). Chi phí trưng bày 8.000.

- Uplift gộp $= 2.600 - 1.000 = 1.600$; mua trước $= 300 + 150 = 450$; uplift ròng của sản phẩm $= 1.150$.
- Trừ 150 chai bị ăn lẫn, sản lượng tăng thêm toàn dòng chỉ $1.000$ chai.
- Lãi gộp 3 tuần không KM: $3.000 \times 35 = 105.000$.
- Có KM: $2.600 \times 15 + 1.550 \times 35 = 93.250$.
- Trừ lãi mất do ăn lẫn (4.500) và trưng bày (8.000), **chênh lệch = -24.250** (lỗ thêm 24,25 triệu đồng).

Sản lượng tăng nhưng lợi nhuận giảm. Với giả định mua trước và ăn lẫn không đổi, tuần KM phải bán khoảng **4.217 chai** mới hòa vốn. Công ty có thể vẫn muốn chạy (giành kệ, thu khách mới), nhưng đó là quyết định đầu tư, phải nói rõ.

Fisher (1997) mô tả Campbell Soup: giảm giá sâu vào tháng Một khiến nhà bán lẻ mua trữ, có nơi đủ cả năm, làm xưởng phải tăng ca từ tháng Mười; chương trình bổ sung liên tục kèm giá ổn định giúp bốn nhà bán lẻ tham gia giảm tồn từ khoảng 4 tuần xuống 2 tuần. Đây là liên hệ trực tiếp với [hiệu ứng roi da](./09-bullwhip-effect.md).

**Quy trình khuyến mãi tối thiểu**: (1) Marketing đăng ký lịch trước ít nhất bằng lead time; (2) planner ước tính uplift từ các đợt tương tự; (3) sau đợt, ghi lại 5 thành phần ở bảng trên; (4) đánh dấu tuần KM trong dữ liệu để mô hình nền không học nhầm.

### 2.4. Hàng bán rời rạc (intermittent demand)

**Tại sao cần phương pháp riêng?** Phụ tùng, hàng đuôi dài có nhiều kỳ bằng 0. MAPE không tính được (chia cho 0). San bằng số mũ thông thường bị giật: vừa có đơn thì dự báo vọt lên, rồi tụt dần, đúng lúc đặt hàng lại sai.

#### 2.4.1. Phân loại trước khi chọn phương pháp

$$ADI = \frac{\text{số kỳ quan sát}}{\text{số kỳ có nhu cầu}}, \qquad CV^2 = \left(\frac{s}{\bar{z}}\right)^2$$

$\bar{z}, s$: trung bình và độ lệch chuẩn (mẫu) của **lượng mỗi lần có nhu cầu**. Ngưỡng thường dùng theo Syntetos-Boylan-Croston: $ADI = 1{,}32$ và $CV^2 = 0{,}49$.

```
                 CV² < 0,49            CV² ≥ 0,49
ADI < 1,32    │  SMOOTH (đều)       │  ERRATIC (biến động lượng) │
ADI ≥ 1,32    │  INTERMITTENT       │  LUMPY (vừa thưa, vừa     │
              │  (thưa, lượng ổn)   │  lượng thất thường)        │
```

| Sản phẩm (12 tháng, giả định) | ADI | CV² | Nhóm | Gợi ý |
|---|---|---|---|---|
| Gia vị A | 1,00 | 0,00 | Smooth | Mô hình chuỗi thời gian thông thường |
| Sốt B | 1,00 | 0,72 | Erratic | Tìm nguyên nhân (KM, đơn lớn), thêm đệm |
| Phụ tùng C | 3,00 | 0,03 | Intermittent | Croston/SBA |
| Hàng D | 3,00 | 1,10 | Lumpy | SBA/TSB, hoặc làm theo đơn |

#### 2.4.2. Croston, SBA và TSB

**Croston**: chỉ cập nhật khi có nhu cầu; làm trơn riêng lượng $z$ và khoảng cách $p$:

$$z_t = z_{prev} + \alpha(y_t - z_{prev}), \quad p_t = p_{prev} + \alpha(q_t - p_{prev}), \quad F = \frac{z_t}{p_t}$$

$q_t$: số kỳ kể từ lần có nhu cầu trước. **SBA** (Syntetos-Boylan Approximation) nhân thêm $(1-\alpha/2)$ để giảm thiên lệch cao của Croston.

**Ví dụ (giả định)**: 24 tháng, bán tại các tháng 3 (5), 7 (4), 9 (6), 14 (3), 17 (7), 20 (4), 24 (5), còn lại bằng 0; $\alpha = 0{,}2$.

| Tháng có nhu cầu | 3 | 7 | 9 | 14 | 17 | 20 | 24 |
|---|---|---|---|---|---|---|---|
| Lượng $y$ | 5 | 4 | 6 | 3 | 7 | 4 | 5 |
| Khoảng cách $q$ | 3 | 4 | 2 | 5 | 3 | 3 | 4 |
| $z$ | 5,000 | 4,800 | 5,040 | 4,632 | 5,106 | 4,884 | 4,908 |
| $p$ | 3,000 | 3,200 | 2,960 | 3,368 | 3,294 | 3,236 | 3,388 |
| Croston $z/p$ | 1,667 | 1,500 | 1,703 | 1,375 | 1,550 | 1,510 | 1,448 |
| SBA | 1,500 | 1,350 | 1,532 | 1,238 | 1,395 | 1,359 | 1,304 |

Trung bình thực 24 tháng là $34/24 = 1{,}42$/tháng. Dự báo Croston là **mức trung bình mỗi kỳ**, không phải "tháng nào sẽ bán". Muốn đặt tồn kho, cần thêm phân phối nhu cầu trong lead time (xem [tối ưu tồn kho](./10-inventory-optimization.md)).

**TSB** khắc phục một điểm yếu: nếu sản phẩm ngừng được mua, Croston giữ nguyên dự báo mãi (không có nhu cầu thì không cập nhật). TSB làm trơn **xác suất có nhu cầu** ở mọi kỳ, nên dự báo giảm dần. Giả sử từ tháng 25 không còn bán ($\alpha=0{,}2$, $\beta=0{,}1$ cho xác suất):

| Cuối tháng | 24 | 27 | 30 | 33 |
|---|---|---|---|---|
| Croston | 1,448 | 1,448 | 1,448 | 1,448 |
| TSB | 1,580 | 1,152 | 0,840 | 0,612 |

**So với san bằng số mũ đơn** (cùng chuỗi, $\alpha=0{,}2$, khởi tạo bằng giá trị tháng 1 bằng 0): dự báo lập ở cuối các tháng 3, 7, 14, 17, 24 là 1,00; 1,21; 1,25; 2,04; 1,76. Dự báo này cao nhất ngay sau một đơn và thấp dần cho đến đơn kế tiếp. Nếu điểm đặt hàng tính từ dự báo, hệ thống đặt nhiều đúng lúc khách vừa mua xong. Croston chỉ đổi số khi có đơn mới nên ổn định hơn.

#### 2.4.3. Mã Python (đã chạy, chỉ cần chuẩn Python)

```python
def croston(y, a=0.2):
    z = p = None; q = 1
    for v in y:
        if v > 0:
            if z is None: z, p = v, q
            else: z, p = z + a*(v - z), p + a*(q - p)
            q = 1
        else:
            q += 1
    f = z / p
    return f, (1 - a/2) * f          # Croston, SBA

def tsb(y, a=0.2, b=0.1):
    first = next(i for i, v in enumerate(y) if v > 0)
    z, pr = y[first], 1 / (first + 1)    # khởi tạo
    for v in y[first+1:]:
        if v > 0: z, pr = z + a*(v - z), pr + b*(1 - pr)
        else:     pr = pr * (1 - b)
    return z * pr

y = [0,0,5,0,0,0,4,0,6,0,0,0,0,3,0,0,7,0,0,4,0,0,0,5]
print(croston(y))            # (1.448..., 1.303...)
print(tsb(y), tsb(y + [0]*9))  # 1.580..., 0.612...
```

Cách khởi tạo ảnh hưởng kết quả trên chuỗi ngắn; phần mềm khác nhau có thể ra số hơi khác.

**Giới hạn**: bằng chứng thực nghiệm không cho thấy Croston/SBA luôn thắng; kết quả phụ thuộc dữ liệu và **thước đo** (đo bằng sai số điểm khác với đo bằng mức tồn kho/dịch vụ đạt được). Hãy so với "trung bình 12 kỳ" trên dữ liệu của chính bạn.

### 2.5. Forecast Value Added (FVA): bước nào làm dự báo tốt lên?

**Tại sao?** Một con số qua 4 lần chỉnh sửa tốn hàng chục giờ họp. FVA đặt câu hỏi: so với cách rẻ nhất (**naïve**: kỳ sau bằng kỳ trước, hoặc bằng cùng kỳ năm ngoái nếu có mùa vụ), mỗi bước giảm hay tăng sai số?

$$WMAPE = \frac{\sum |F_i - A_i|}{\sum A_i}, \qquad Bias = \frac{\sum (F_i - A_i)}{\sum A_i}, \qquad FVA = WMAPE_{\text{bước trước}} - WMAPE_{\text{bước này}}$$

(Quy ước: Bias dương = dự báo cao hơn thực tế. FVA dương = bước đó thêm giá trị.) WMAPE được dùng thay MAPE vì không bị SKU bán ít làm méo và không chia cho 0 từng dòng.

**Ví dụ (giả định minh họa)**: 8 SKU, một tháng.

| SKU | Thực tế | Naïve | Thống kê | Sales chỉnh | Đồng thuận |
|---|---|---|---|---|---|
| 1 | 520 | 480 | 505 | 590 | 540 |
| 2 | 310 | 350 | 325 | 360 | 335 |
| 3 | 180 | 150 | 170 | 210 | 185 |
| 4 | 95 | 120 | 105 | 110 | 100 |
| 5 | 760 | 700 | 735 | 850 | 780 |
| 6 | 240 | 200 | 255 | 280 | 255 |
| 7 | 130 | 160 | 140 | 150 | 135 |
| 8 | 65 | 50 | 62 | 75 | 68 |
| **Tổng** | **2.300** | 2.210 | 2.297 | 2.625 | 2.398 |

| Bước | WMAPE | Bias | FVA so với bước trước |
|---|---|---|---|
| Naïve | 12,17% | -3,91% | (mốc) |
| Thống kê | 4,48% | -0,13% | +7,70 điểm % |
| Sales chỉnh | 14,13% | +14,13% | **-9,65 điểm %** |
| Đồng thuận | 4,26% | +4,26% | +9,87 điểm % |

Diễn giải: mô hình thống kê thêm giá trị lớn. Sales luôn chỉnh **lên** (mọi SKU đều cao hơn thực tế) nên phá giá trị. Họp đồng thuận gỡ lại, chỉ tốt hơn mô hình 0,22 điểm: câu hỏi chính đáng là **cuộc họp đó có đáng số giờ bỏ ra không**, ít nhất với những SKU ổn định.

Một tháng và 8 SKU **không đủ để kết luận**. Hãy theo dõi ít nhất 6-12 kỳ, tách theo nhóm SKU và theo người chỉnh, và không dùng FVA để phạt cá nhân (người ta sẽ thôi ghi lại điều chỉnh).

### 2.6. Người chỉnh dự báo: khi nào có ích?

Fildes, Goodwin, Lawrence và Nikolopoulos (2009) phân tích hơn 60.000 dự báo và kết quả thực của bốn doanh nghiệp. Theo tóm tắt nghiên cứu: ở ba trong bốn công ty, điều chỉnh thủ công trung bình làm tăng độ chính xác; điều chỉnh **lớn** thường có ích hơn, điều chỉnh **nhỏ** thường làm hại; điều chỉnh **tăng** ít khả năng cải thiện hơn điều chỉnh giảm và dễ sai hướng, gợi ý thiên lệch lạc quan. Phạm vi là bốn công ty, không mặc nhiên đúng cho doanh nghiệp bạn: đó chính là lý do phải đo FVA.

**Quy tắc làm việc rút ra (khuyến nghị của tài liệu này)**:
1. Chỉ chỉnh khi có **thông tin mô hình không biết** (đơn lớn đã xác nhận, KM, đối thủ hết hàng, đổi giá).
2. Mỗi điều chỉnh ghi: ai, bao nhiêu, lý do, bằng chứng.
3. Không chỉnh vặt (ví dụ dưới ±10%).
4. Xem lại bias theo người và theo kênh mỗi quý.

**Thiên lệch thường gặp**: hạ dự báo để dễ đạt thưởng (sandbagging), nâng dự báo để giành hàng khi khan hiếm (order gaming, xem [bullwhip](./09-bullwhip-effect.md)), neo vào số của sếp, chỉ nhớ đơn gần nhất. Thưởng doanh số gắn với "vượt dự báo" tạo động cơ hạ dự báo; hãy thưởng doanh số theo mục tiêu riêng, và đánh giá dự báo theo bias.

**Cách triển khai FVA trong một bảng tính**: (1) mỗi bước (naïve, mô hình, sales, đồng thuận) một cột, khóa cột sau khi nộp; (2) cuối kỳ điền thực tế; (3) tính WMAPE và bias theo cột; (4) vẽ "bậc thang" FVA; (5) bỏ hoặc sửa bước có FVA âm kéo dài. Đừng bỏ bước chỉ vì một kỳ xấu.

### 2.7. Đồng thuận dự báo (consensus forecasting)

#### 2.7.1. Đồng thuận không phải "trung bình ai nói to nhất"

Hai cơ chế khác nhau:

| Cơ chế | Cách làm | Ưu | Nhược |
|---|---|---|---|
| **Dự báo độc lập rồi kết hợp** | Mỗi người ghi số riêng, lấy trung bình/trung vị | Giữ được độ phân tán để đo bất định | Cần kỷ luật |
| **Họp thảo luận đến một số** | Cùng bàn và chốt | Chia sẻ thông tin, cam kết hành động | Neo, chức vị, thỏa hiệp chính trị |

Nên kết hợp: **ghi độc lập trước, họp sau**, và chỉ bàn những SKU có chênh lệch lớn.

**Ví dụ (giả định minh họa)**: 6 người dự báo 5 mẫu (đơn vị).

| Mẫu | 6 dự báo | Trung bình | Độ lệch chuẩn | CV |
|---|---|---|---|---|
| K1 | 1000, 1100, 950, 1050, 1000, 900 | 1.000 | 70,7 | 7,1% |
| K2 | 800, 1600, 600, 1500, 700, 1400 | 1.100 | 447,2 | 40,7% |
| K3 | 500, 520, 480, 510, 500, 490 | 500 | 14,1 | 2,8% |
| K4 | 300, 700, 450, 900, 250, 600 | 533 | 248,3 | 46,6% |
| K5 | 1200, 1300, 1150, 1250, 1350, 1250 | 1.250 | 70,7 | 5,7% |

Sản xuất sớm K1, K3, K5 (ít bất đồng); K2 và K4 hoãn lại chờ tín hiệu sớm. Đây là ý tưởng của Sport Obermeyer (Case 3.1). Chú ý: cả nhóm có thể **cùng sai**; đồng ý nhiều không bảo đảm đúng.

#### 2.7.2. Từ một số sang khoảng

Lấy tỷ số thực tế/dự báo của các kỳ trước rồi nhân vào dự báo mới. Ví dụ (giả định) 12 tỷ số: 0,72; 0,80; 0,85; 0,90; 0,95; 1,00; 1,02; 1,08; 1,10; 1,15; 1,22; 1,35. Phân vị 10%, 50%, 90% xấp xỉ 0,81; 1,01; 1,21. Với dự báo 2.000: **P10 ≈ 1.610, P50 ≈ 2.020, P90 ≈ 2.426**. Kho và tài chính dùng khoảng này để chuẩn bị kịch bản.

#### 2.7.3. Chương trình họp đồng thuận (60 phút)

| Phút | Nội dung | Đầu ra |
|---|---|---|
| 0-10 | Sai số, bias, FVA kỳ trước | Biết mình đang lệch hướng nào |
| 10-20 | Sự kiện sắp tới: KM, giá, kênh, SKU mới/ngừng | Danh sách điều chỉnh có bằng chứng |
| 20-45 | Chỉ bàn SKU "ngoại lệ": giá trị lớn, chênh lệch lớn, CV cao | Con số chốt + giả định |
| 45-55 | Ràng buộc cung: công suất, nhà cung cấp, vốn | Rủi ro cần nâng lên S&OP |
| 55-60 | Phân công, hạn | Biên bản 1 trang |

Chỗ quyết định tiền và đánh đổi là **S&OP/IBP** (xem [file 12](./12-performance-measurement-and-sop.md)); hợp tác với nhà bán lẻ qua VMI/CPFR xem [file 05](./05-supplier-relationship-management.md).

### 2.8. Nên dự báo ở cấp độ nào?

Dự báo tổng (nhóm hàng, toàn quốc) luôn chính xác hơn dự báo chi tiết (SKU × cửa hàng × ngày) vì sai số bù trừ nhau. Nhưng kho phải đặt theo chi tiết.

| Cách | Làm gì | Khi dùng |
|---|---|---|
| Bottom-up | Dự báo từng SKU rồi cộng lên | SKU lớn, có đặc thù riêng |
| Top-down | Dự báo tổng rồi chia theo tỷ trọng | SKU nhỏ, thưa |
| Middle-out | Dự báo ở cấp nhóm rồi lên/xuống | Phổ biến cho SME nhiều SKU |

Chọn cấp **đúng với quyết định**: đặt nguyên liệu 3 tuần một lần thì dự báo tuần theo SKU, không cần theo giờ.

### 2.9. Những điểm sai phổ biến cần sửa

| Câu hay nghe | Đúng hơn là |
|---|---|
| "Dự báo chính xác = 100% - MAPE" | MAPE có thể trên 100% và phạt không đối xứng; dùng WMAPE kèm bias |
| "Doanh số là nhu cầu" | Sai khi có hết hàng, nợ đơn, thay thế (mục 2.1) |
| "Cần dự báo đúng 95% rồi mới tính đến tồn kho" | Đệm tồn kho và phản ứng nhanh sinh ra để sống chung với sai số |
| "Đồng thuận = trung bình ý kiến" | Cần ghi độc lập, bằng chứng, và đo FVA |
| "Bán nhiều hơn khi KM = KM thành công" | Phải trừ mua trước, ăn lẫn, chi phí (mục 2.3) |
| "Một phần mềm AI sẽ giải quyết" | Dữ liệu bẩn và động cơ lệch thì mô hình nào cũng sai (Case 3.2) |

### 2.10. Đo sai số đúng độ trễ (forecast lag)

**Tại sao?** Đặt hàng được quyết định **trước** ngày bán một khoảng bằng lead time. Dự báo sửa vào tuần cuối trông rất chính xác nhưng đã quá muộn để đổi đơn mua. Vì vậy phải **chụp lại (snapshot)** dự báo tại độ trễ ứng với lead time rồi chấm bản đó. Gọi là lag-1 nếu lập trước một kỳ, lag-3 nếu lập trước ba kỳ.

**Ví dụ (giả định minh họa)**, lead time nguyên liệu 3 tháng:

| Tháng | 1 | 2 | 3 | 4 | 5 | 6 | WMAPE | Bias |
|---|---|---|---|---|---|---|---|---|
| Thực tế | 410 | 455 | 390 | 520 | 480 | 500 | | |
| Dự báo lag-1 | 420 | 440 | 400 | 500 | 490 | 495 | 2,54% | -0,36% |
| Dự báo lag-3 | 360 | 520 | 340 | 450 | 560 | 420 | 14,34% | -3,81% |

Báo cáo cho sếp "sai số 2,5%" là đúng về số học nhưng vô nghĩa với người mua nguyên liệu: quyết định của họ dựa trên bản sai 14,3%. Cách làm: lưu mỗi lần chốt dự báo thành một bản riêng có ngày, không ghi đè.

### 2.11. Từ sai số đến tồn kho và kế hoạch

Tồn kho an toàn nên dựa trên **độ lệch của sai số dự báo trong thời gian cần bảo vệ**, không dựa trên độ dao động thô của doanh số, vì phần dao động đã dự báo được (mùa vụ, khuyến mãi có kế hoạch) không cần đệm. Trong ví dụ trên, căn của bình phương sai số trung bình là 12,6 đơn vị ở lag-1 và 67,0 ở lag-3, chênh hơn 5 lần. Công thức và các trường hợp lead time biến động xem [tối ưu tồn kho](./10-inventory-optimization.md).

Hai khái niệm hay bị trộn:
- **Demand sensing**: dùng dữ liệu rất gần (đơn hàng hằng ngày, POS) để chỉnh dự báo vài ngày đến vài tuần tới. Chỉ có ích nếu chuỗi kịp phản ứng trong khoảng đó.
- **Demand shaping**: chủ động làm thay đổi nhu cầu (giá, khuyến mãi, gợi ý hàng thay thế) để khớp với nguồn cung. Ví dụ đẩy bán mẫu còn tồn thay vì mẫu sắp hết. Quyết định này phải ghi vào dự báo, nếu không kỳ sau mô hình học nhầm.

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Sport Obermeyer - đo độ bất định bằng sự bất đồng và hoãn quyết định

#### Bối cảnh
Sport Obermeyer (Aspen, Colorado, Mỹ) thiết kế và sản xuất đồ trượt tuyết thời trang, bán qua khoảng 800 cửa hàng chuyên doanh. Theo Fisher (HBR, 1997), 95% sản phẩm mỗi năm là mẫu mới, dự báo có thể sai tới 200%, mùa bán chỉ vài tháng, và phải cam kết sản xuất từ rất sớm (chu kỳ bắt đầu gần một năm trước mùa bán).

#### Số liệu và sự kiện công khai
- Một ủy ban **6 người** mỗi người tự dự báo cho mọi sản phẩm; công ty lấy trung bình.
- Sau một năm, công ty nhận thấy khi 6 dự báo **gần nhau** thì trung bình chính xác; khi **lệch nhau** thì trung bình không chính xác.
- Mỗi tháng Hai, công ty mời **25 nhà bán lẻ lớn nhất** đến Aspen xem mẫu mới; đơn đặt sớm của nhóm này cho phép dự báo nhu cầu toàn quốc với sai số khoảng 10%.
- Công ty rút ngắn lead time và nhờ đó **một nửa** sản lượng được cam kết sau khi có đơn sớm.
- Theo bài báo, cách làm "accurate response" **giảm một nửa chi phí sản xuất thừa và thiếu**, đủ để tăng lợi nhuận 60%, và cửa hàng đạt hơn 99% sẵn hàng.

#### Phân tích từng bước
1. **Nhận diện bản chất**: hàng đổi mới, sai số không thể ép xuống bằng cách "cố dự báo kỹ hơn". Mục tiêu chuyển từ "dự báo đúng" sang "biết mình không chắc ở đâu".
2. **Đo độ bất định**: sự bất đồng giữa các người dự báo độc lập là thước đo rẻ tiền, không cần lịch sử của mẫu mới (bảng K1-K5 ở mục 2.7.1 minh họa cơ chế bằng số giả định).
3. **Phân chia thời điểm cam kết**: mẫu dễ đoán sản xuất trước, mẫu khó đoán để lại sau tín hiệu sớm. Công suất đắt giá nhất (sau tháng Hai) dành cho chỗ thông tin có giá trị nhất.
4. **Tấn công lead time**: mỗi ngày rút được đều đáng tiền. Bài báo nêu công ty ước tính mỗi ngày lead time tiết kiệm 25.000 USD vì cuối tháng Chín phải gửi hàng bằng máy bay.
5. **Kết hợp ba đòn**: giảm bất định (đơn sớm), tránh bất định (cam kết muộn), phòng hộ phần còn lại (cân chi phí thừa và thiếu).

#### Diễn giải kinh doanh
Kết quả đến từ việc **thiết kế lại quy trình quyết định**, không từ thuật toán phức tạp. Lưu ý khi đọc: tác giả bài báo gồm cả người của công ty, con số do bên trong công bố, và đây là bối cảnh hàng mùa vụ đầu thập niên 1990.

#### Bài học
1. Yêu cầu người dự báo ghi độc lập **trước** khi họp.
2. Tìm "nhóm khách đại diện" cho tín hiệu sớm.
3. Mỗi ngày rút lead time có giá trị tiền tệ: hãy tính nó ra.

### 3.2. Case study thất bại: Nike 2000-2001 - triển khai hệ thống lập kế hoạch nhu cầu mới

#### Bối cảnh
Nike triển khai dự án hệ thống khoảng 400 triệu USD, trong đó có phần mềm lập kế hoạch cung và cầu của i2 Technologies (i2 nói phần của mình khoảng 10% dự án). Theo CIO, ứng dụng dự báo nhu cầu được dùng để đặt đơn nhà máy từ khoảng giữa năm 2000.

#### Sự kiện đã công bố
- Cuối tháng 2/2001, Nike cảnh báo quý III tài chính: lợi nhuận mỗi cổ phần dự kiến 34-38 cent thay vì 50-55 cent; doanh thu đi ngang. Tổng giám đốc Phil Knight nói công ty gặp rắc rối do triển khai hệ thống lập kế hoạch cung cầu mới, gây **thiếu một số mẫu, thừa mẫu khác và giao trễ**. Nike cũng nêu doanh số giày tại Mỹ yếu (Computerworld, 5/3/2001).
- Theo CIO, doanh thu bị mất trên 100 triệu USD, hệ thống đặt thừa mẫu Air Garnett và thiếu Air Jordan, giá cổ phiếu giảm khoảng 20% và có vụ kiện tập thể.
- i2 cho rằng vấn đề nằm ở việc tùy biến và tích hợp của dự án, không phải bản thân phần mềm; hai bên có quan điểm khác nhau. Tài liệu này không phán xét ai đúng.

#### Phân tích từng bước (theo mô tả của CIO)
1. **Tích hợp**: hai phần mềm dùng quy tắc nghiệp vụ và định dạng dữ liệu khác nhau, phải tùy biến nhiều để nối với hệ cũ.
2. **Quy mô**: hàng chục triệu mã sản phẩm, hệ thống thường sập, có đơn bị bỏ sót hoặc nhân đôi.
3. **Kiểm thử và đào tạo**: Nike sau đó thừa nhận chất lượng phần mềm và đào tạo planner chưa đủ trước khi vận hành.
4. **Chữa cháy thủ công**: nhân viên nạp lại dữ liệu giữa các ứng dụng, dựng cơ sở dữ liệu phụ.
5. **Khuếch đại**: với lead time dài (CIO nêu chu kỳ khoảng 9 tháng thời đó), đơn sai không sửa kịp, chỉ phát hiện khi hàng về.

#### Diễn giải kinh doanh
Một đầu ra dự báo được chuyển **thẳng thành đơn đặt nhà máy** mà thiếu cổng kiểm tra bằng con người thì lỗi dữ liệu thành lỗi tiền thật. Theo CIO, Nike báo đã khắc phục vào cuối năm 2000, chuyển lập kế hoạch ngắn và trung hạn sang SAP, và đến 2004 cho biết tỷ lệ hàng sản xuất trước đơn giảm từ khoảng 30% xuống 3% (số do công ty công bố).

#### Bài học và hành động
1. Chạy **song song** hệ cũ và hệ mới vài chu kỳ; so sai số, FVA trước khi tắt hệ cũ.
2. Đặt **ngưỡng ngoại lệ**: đơn lệch hơn X% so với trung bình phải có người duyệt.
3. Đào tạo planner để họ hiểu và cãi lại được máy.
4. SME: đừng mua phần mềm khi dữ liệu SKU, tồn kho, lead time còn sai.

### 3.3. Case study Việt Nam công khai: bánh trung thu - hàng mùa vụ một vụ duy nhất

#### Bối cảnh
Bánh trung thu chỉ bán trong khoảng 1-2 tháng, hạn dùng khoảng 1-2 tháng từ khi sản xuất (theo VnBusiness). Sau rằm, hàng tồn gần như mất giá. Đây là bài toán **một lần đặt** kinh điển.

#### Số liệu và sự kiện công khai (báo chí)
- VnBusiness (1/10/2025): sức mua trầm lắng; khuyến mãi mua 1 tặng 2, 1 tặng 3; một người bán ở Hà Nội nhập khoảng 600 bánh, đến ngày viết bài bán gần 200. Bài báo cũng nêu Kinh Đô cam kết **thu hồi bánh tồn**.
- CafeF (19/9/2026): nhiều điểm bán tại TP.HCM giảm giá sớm hơn thường lệ khoảng nửa tháng; người bán ước tính lượng bán giảm khoảng 30-35% so với năm trước.

Đây là quan sát tại một số điểm bán, không phải thống kê toàn ngành, và không cho biết kế hoạch hay dự báo nội bộ của bất kỳ nhà sản xuất nào. Phần dưới là **phân tích minh họa**.

#### Phân tích từng bước (số giả định minh họa)
Một đại lý: giá bán 120 nghìn/bánh, giá nhập 80 nghìn, bánh tồn sau rằm thu về 20 nghìn. Nhu cầu ước tính trung bình 500, độ lệch chuẩn 150 (giả sử chuẩn).

1. Lãi mất nếu thiếu: $C_u = 120 - 80 = 40$. Lỗ nếu thừa: $C_o = 80 - 20 = 60$.
2. Tỷ số tới hạn $C_u/(C_u+C_o) = 0{,}40$, nên lượng đặt tối ưu khoảng **462 bánh**, *thấp hơn* dự báo trung bình (mô hình newsvendor: xem [quản trị tồn kho](../6-operations-management/04-inventory-management.md)).
3. Nếu nhà cung cấp mua lại bánh tồn giá 60 nghìn: $C_o = 20$, tỷ số tới hạn 0,667, lượng đặt tối ưu khoảng **565 bánh**.

| Phương án (nghìn đồng) | Lượng đặt | Lợi nhuận kỳ vọng | Bánh thừa kỳ vọng |
|---|---|---|---|
| Không mua lại, đặt theo tối ưu | 462 | 14.205 | 43 |
| Không mua lại, đặt bằng dự báo | 500 | 14.016 | 60 |
| Không mua lại, đặt "cho chắc" | 600 | 11.733 | 123 |
| Có mua lại, đặt theo tối ưu | 565 | 16.728 | 98 |

#### Diễn giải kinh doanh
- Lượng nên đặt **không bằng** lượng dự báo; nó phụ thuộc chi phí thừa và thiếu.
- Chính sách mua lại chuyển một phần rủi ro về nhà sản xuất: đại lý đặt nhiều hơn, nhà sản xuất gánh bánh hoàn (xem [hợp đồng và khuyến khích](./05-supplier-relationship-management.md)).
- Nếu nhu cầu giảm 30% mà vẫn đặt theo năm trước, tồn dư sẽ rất lớn. Năm trước là **naïve**, phải chỉnh bằng tín hiệu năm nay (đơn doanh nghiệp đặt sớm, tuần bán đầu).

#### Bài học
1. Đặt làm nhiều đợt, đợt sau dựa trên doanh số đợt đầu.
2. Bán trước cho khách doanh nghiệp để biến một phần nhu cầu thành đơn chắc.
3. Thương lượng điều khoản hoàn trả trước khi bàn giá.

### 3.4. Case study SME Việt Nam (giả định minh họa): "Bếp Cù Lao" - xưởng gia vị chuẩn bị vụ Tết

#### Bối cảnh
Xưởng gia vị và mắm đóng hũ ở miền Tây, 25 nhân viên, khoảng 36 SKU, bán qua 40 đại lý và sàn thương mại điện tử. Hàng đặc sản đóng hộp quà bán tập trung 6 tuần trước Tết. Chủ xưởng từng đặt nguyên liệu theo "năm ngoái cộng 20%". **Mọi số dưới đây do người viết tự thiết kế.**

#### Bước 1 - Phân loại 36 SKU
Theo ADI/CV² và giá trị: 14 SKU smooth (chạy mô hình chuỗi thời gian), 8 erratic (tìm nguyên nhân: đa số do KM sàn), 9 intermittent/lumpy (SBA hoặc làm theo đơn), 5 SKU quà Tết (mùa vụ một lần, xử lý riêng).

#### Bước 2 - Làm sạch dữ liệu
Đánh dấu ngày hết hàng và tuần KM. Với 2 SKU bán chạy, ngoại suy theo mục 2.1; dự báo cũ dựa trên doanh số thô thấp hơn nhu cầu.

#### Bước 3 - Tín hiệu sớm cho hộp quà Tết
Ba năm trước, đơn đại lý chốt đến 15/11 bằng khoảng 38-42% tổng nhu cầu mùa (trung bình 40%). Năm nay đến 15/11 có 5.200 hũ:

| Tỷ lệ giả định | 38% | 40% | 42% |
|---|---|---|---|
| Ước tính tổng nhu cầu | 13.684 | **13.000** | 12.381 |

#### Bước 4 - Quyết định lượng đặt
Giá bán 65 nghìn, giá thành 42 nghìn, tồn sau Tết thu về 30 nghìn. $C_u = 23$, $C_o = 12$, tỷ số tới hạn 0,657. Với nhu cầu chuẩn, trung bình 13.000, độ lệch chuẩn 1.500 (ước từ sai số ba năm), lượng tối ưu khoảng **13.607 hũ**.

| Lượng sản xuất | Lợi nhuận kỳ vọng (nghìn đồng) | Thiếu kỳ vọng (hũ) | Thừa kỳ vọng (hũ) |
|---|---|---|---|
| 13.000 | 278.056 | 598 | 598 |
| 13.607 | **279.702** | 343 | 950 |
| 15.000 | 272.774 | 64 | 2.064 |

Đỉnh lợi nhuận khá phẳng: sai vài trăm hũ không đáng kể; sai vài nghìn mới đáng lo.

#### Bước 5 - Chia đợt
Đợt 1 sản xuất 9.100 hũ (70% dự báo trung bình) trước khi chắc nhu cầu; đợt 2 khoảng 4.500 hũ sau khi có doanh số hai tuần đầu tháng Chạp, điều chỉnh theo số thực. Điều kiện: đã giữ chỗ hũ thủy tinh và nhãn (lead time dài nhất) từ đầu.

#### Bước 6 - Quản trị người chỉnh dự báo
Ba nhân viên bán hàng ghi dự báo độc lập cho 10 SKU giá trị nhất; chủ xưởng chỉ bàn SKU có CV trên 25%. Sau 3 tháng đo FVA; nếu chỉnh thủ công không thêm giá trị ở nhóm smooth thì để mô hình chạy.

#### Bước 7 - Chỉ số theo dõi
WMAPE và bias theo nhóm SKU, tỷ lệ ngày hết hàng của 10 SKU chủ lực, tồn kho sau Tết tính theo tiền.

#### Bước 8 - Hậu kiểm sau Tết (kịch bản giả định)
Sau hai tuần đầu tháng Chạp, dự báo được chỉnh xuống 12.600 với độ lệch chuẩn còn 700. Lượng tổng tối ưu mới là $12.600 + 0{,}405 \times 700 \approx 12.883$, nên đợt 2 chỉ làm 3.783 hũ. Giả sử thực bán 12.400:

| Cách làm (nghìn đồng) | Tổng sản xuất | Tồn sau Tết | Lợi nhuận |
|---|---|---|---|
| Sản xuất một đợt 13.607 | 13.607 | 1.207 | 270.716 |
| Hai đợt, chỉnh đợt 2 | 12.883 | 483 | 279.404 |

Chênh 8,7 triệu đồng và ít hơn 724 hũ tồn. Con số này chỉ đúng cho kịch bản đã giả định; nếu thực bán 14.500 thì bản một đợt lại tốt hơn. Giá trị của chia đợt là **giảm độ bất định trước khi cam kết**, không phải bảo đảm lãi hơn mọi lần. Bảng này cũng chưa tính chi phí đổi chuyền của đợt 2.

#### Ý nghĩa kinh doanh và bài học
1. Một dự báo tổng + khoảng + chia đợt tốt hơn một con số "chốt cứng".
2. SME không cần mô hình phức tạp; cần dữ liệu sạch, lịch đặt trước của đại lý và kỷ luật ghi lý do.
3. Giả định tỷ lệ 40% phải được kiểm tra mỗi năm; đại lý đổi hành vi (đặt muộn hơn) thì công thức đổi.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

| Giai đoạn | Việc làm | Đầu ra |
|---|---|---|
| Ngày 1-30 | Chuẩn hóa mã SKU, ghi ngày hết hàng, lịch KM; tách đơn một lần | Bảng dữ liệu sạch 12-24 tháng |
| Ngày 31-60 | ABC theo giá trị + ADI/CV²; dự báo naïve và một mô hình đơn giản | Bảng WMAPE, bias theo SKU |
| Ngày 61-90 | Họp đồng thuận tháng đầu tiên; đo FVA; gắn với đặt hàng | Một con số chung + biên bản |

### 4.2. Phân vai tối thiểu (công ty 10-50 người)

| Vai | Ai làm | Trách nhiệm |
|---|---|---|
| Người giữ số (demand owner) | Trưởng vận hành hoặc kế hoạch | Dữ liệu, dự báo nền, FVA |
| Người cấp thông tin | Sales, Marketing | Đơn lớn, KM, giá, kênh mới |
| Người quyết | Chủ/giám đốc | Đánh đổi vốn - mức phục vụ |
| Người kiểm tra | Kế toán | So dự báo với dòng tiền |

### 4.3. Chính sách theo nhóm SKU

```
                 Dễ dự báo (CV thấp)          Khó dự báo (CV cao)
Giá trị cao   │ Tự động + xem ngoại lệ      │ Họp đồng thuận, chia đợt đặt │
Giá trị thấp  │ Quy tắc min-max đơn giản    │ Làm theo đơn / tỉa SKU       │
```

Cắt bớt SKU thường cải thiện dự báo nhanh hơn mua phần mềm mới.

### 4.4. Đặc thù Việt Nam cần đưa vào lịch

- Lịch âm: Tết, rằm Trung thu, ngày cưới/kiêng làm lệch so sánh theo tháng dương. So sánh theo "số tuần trước Tết", không theo tháng.
- Ngày sale trùng số trên sàn thương mại điện tử (9/9, 11/11, 12/12) và livestream tạo đỉnh đột biến: ghi thành sự kiện riêng.
- Đơn COD bị hoàn: thống nhất dự báo theo đơn đặt hay đơn giao thành công (xem [giao hàng chặng cuối](./07-last-mile-delivery.md)).
- Mưa bão, nắng nóng ảnh hưởng đồ uống, thời trang, giao hàng.

**Nhịp làm việc gợi ý cho SME**:

| Nhịp | Việc | Thời lượng gợi ý |
|---|---|---|
| Hằng ngày | Ghi hết hàng, đơn lớn bất thường | 10 phút |
| Hằng tuần | Xem SKU vượt ngưỡng ngoại lệ, chỉnh đơn đặt | 30 phút |
| Hằng tháng | Sai số, bias, FVA, họp đồng thuận | 60-90 phút |
| Trước mỗi mùa lớn | Đơn đặt sớm, kịch bản P10/P50/P90, chia đợt | Nửa ngày |
| Sau mỗi mùa | Hậu kiểm: giả định nào sai, ghi lại tỷ lệ mới | Nửa ngày |

### 4.5. Lỗi thường gặp

| Lỗi | Hậu quả | Cách sửa |
|---|---|---|
| Lấy chỉ tiêu làm dự báo | Tồn thừa | Tách 3 con số (mục 1.2) |
| Không ghi hết hàng | Dự báo thấp mãi | Cột "hết hàng Y/N" mỗi ngày |
| Đo mỗi MAPE | Bỏ sót thiên lệch | Thêm bias, WMAPE |
| Họp dự báo không dữ liệu | Số của người to tiếng | Ghi độc lập trước |
| KM không báo trước | Cháy hàng | Lịch KM khóa trước lead time |
| Mua phần mềm trước khi sạch dữ liệu | Tự động hóa lỗi | Làm sạch trước |

### 4.6. Khi nào nên đầu tư thêm?

Ước tính: giá trị của cải thiện = (giảm tồn kho dư × chi phí vốn và hao hụt) + (giảm lãi mất do thiếu hàng). Chỉ mua công cụ khi giá trị này lớn hơn chi phí giấy phép **cộng** công người vận hành. Tính trên SKU thật, không tính bằng phần trăm quảng cáo. Liên quan vốn lưu động: [quản trị vốn lưu động](../3-financial-management/06-working-capital-management.md).

---

## V. Tools & Templates

### 5.1. Công cụ (giá tham khảo tra tháng 12/2026, phải xin báo giá lại)

| Công cụ | Phù hợp | Chi phí | Ghi chú |
|---|---|---|---|
| Excel / Google Sheets | Dưới vài trăm SKU | Gần như đã có | Đủ cho WMAPE, bias, FVA |
| Python: `statsforecast` (Nixtla), `statsmodels` | Có người biết lập trình | Mã nguồn mở | Có Croston, SBA, TSB trong `statsforecast` |
| StockIQ | Phân phối, bán lẻ vừa | Trang tổng hợp phần mềm ghi khoảng 750 USD/tháng | Chưa kiểm chứng tại hãng |
| Netstock | Gắn với ERP/kế toán | Theo gói/báo giá; các trang công bố mức khởi điểm khác nhau (khoảng 400-900 USD/tháng) | Chưa kiểm chứng tại hãng |
| SAP IBP, Oracle, Kinaxis, o9 | Doanh nghiệp lớn | Theo báo giá | Cần dự án triển khai |

Xem thêm [chuyển đổi số](../13-technology-and-digital-transformation/).

### 5.2. Template: bảng demand planning (mỗi dòng 1 SKU-tuần)

| SKU | Tuần | Bán thực | Hết hàng? | KM? | Nhu cầu đã sạch | Naïve | Mô hình | Điều chỉnh | Lý do | Đồng thuận | Thực tế |
|---|---|---|---|---|---|---|---|---|---|---|---|

### 5.3. Công thức Google Sheets (chưa chạy thử trong phiên này, hãy kiểm tra lại)

Giả định: thực tế ở cột A, dự báo ở cột F (dòng 2-9); chuỗi 12 kỳ của một SKU ở B2:M2.

```
WMAPE : =SUMPRODUCT(ABS(F2:F9 - A2:A9)) / SUM(A2:A9)
Bias  : =(SUM(F2:F9) - SUM(A2:A9)) / SUM(A2:A9)
ADI   : =COUNT(B2:M2) / COUNTIF(B2:M2, ">0")
CV²   : =(STDEV(FILTER(B2:M2, B2:M2>0)) / AVERAGEIF(B2:M2, ">0"))^2
```

### 5.4. Template: phiếu điều chỉnh dự báo

| Trường | Ví dụ |
|---|---|
| SKU / kỳ | Sốt B / tuần 3 tháng Chạp |
| Dự báo mô hình → đề xuất | 310 → 450 |
| Lý do và bằng chứng | Đại lý X xác nhận đơn bằng tin nhắn |
| Người đề xuất / duyệt | Sales miền Tây / Trưởng kế hoạch |
| Kết quả thực (điền sau) | ... |

### 5.5. Template: phiếu khuyến mãi

| Baseline | Giá KM | Uplift dự kiến | Mua trước dự kiến | SKU bị ăn lẫn | Chi phí | Lãi ròng dự kiến | Ngày khóa đơn |
|---|---|---|---|---|---|---|---|

---

## VI. Bài tập thực hành

### A. Bài tập tính toán

**Bài 1.** Một cửa hàng bán 24 hộp đến khi hết hàng lúc 16h; lịch sử cho thấy đến 16h thường đạt 75% doanh số ngày. Ước tính nhu cầu?

**Bài 2.** Dự báo cho 4 SKU: 100, 250, 80, 40. Thực tế: 120, 200, 80, 50. Tính WMAPE và bias.

**Bài 3.** Baseline 500/tuần, giá 50, vốn 30 (nghìn đồng). Tuần KM giá 42 bán 1.100; tuần sau bán 400. Không ăn lẫn, chi phí KM 1.000. So lãi gộp 2 tuần.

**Bài 4.** Chuỗi 10 kỳ: 0, 6, 0, 0, 3, 0, 0, 0, 4, 0. Tính ADI, CV², phân nhóm.

**Bài 5.** Giá bán 200, giá vốn 120, thanh lý 90 (nghìn). Tỷ số tới hạn? Đặt trên hay dưới trung bình nếu nhu cầu đối xứng?

#### Đáp án

1. $24/0{,}75 = 32$ hộp.
2. Sai số tuyệt đối: 20, 50, 0, 10 = 80; tổng thực 450. WMAPE = 17,8%. Tổng dự báo 470, bias = +20/450 = +4,4%.
3. Không KM: $1.000 \times 20 = 20.000$. Có KM: $1.100 \times 12 + 400 \times 20 = 21.200$; trừ 1.000 còn 20.200. Lãi thêm 200 (nghìn đồng).
4. 3 kỳ có nhu cầu: ADI = 10/3 = 3,33. Lượng 6, 3, 4: trung bình 4,33, độ lệch chuẩn mẫu 1,53, CV² ≈ 0,12. Nhóm **intermittent**.
5. $C_u = 80$, $C_o = 30$, tỷ số 0,727, lớn hơn 0,5 nên đặt **trên** trung bình.

### B. Bài tập phân tích

**Bài 6.** Công ty bạn thưởng Sales khi bán vượt dự báo do chính họ nộp. Động cơ này tạo ra gì? Đề xuất thiết kế lại.
*Gợi ý*: khuyến khích hạ dự báo (sandbagging), gây thiếu hàng. Tách chỉ tiêu thưởng khỏi dự báo; chấm người dự báo theo bias và sai số; công bố FVA theo nhóm.

**Bài 7.** Lấy 6 tháng dữ liệu của bạn, tạo naïve và phương pháp hiện hành, tính FVA.
*Gợi ý*: nếu FVA âm, dùng naïve và chuyển giờ công sang làm sạch dữ liệu.

**Bài 8.** Một mẫu mới có 3 người dự báo 200, 210, 600. Bạn làm gì?
*Gợi ý*: hỏi người cho 600 bằng chứng; CV cao thì đặt thử, chừa khả năng đặt bổ sung; đừng chỉ lấy trung bình 337 rồi quên độ phân tán.


### C. Tình huống thảo luận

**Bài 9.** Đại lý lớn đặt gấp đôi vì nghe tin sắp tăng giá. Có đưa vào dự báo nhu cầu không?
*Gợi ý*: ghi vào kế hoạch giao hàng nhưng đánh dấu là mua trước, trừ khỏi các kỳ sau. Hỏi tốc độ bán ra của đại lý nếu lấy được.

**Bài 10.** Sai số lag-1 là 3% nhưng kho vẫn thiếu nguyên liệu nhập khẩu. Kiểm tra gì?
*Gợi ý*: lead time thực của nguyên liệu; chấm lại ở đúng độ trễ (mục 2.10); tồn kho an toàn theo sai số ở độ trễ đó; thời điểm chốt đơn mua.

**Bài 11.** Một SKU không bán được 5 tháng liền nhưng phần mềm vẫn đề xuất đặt. Vì sao?
*Gợi ý*: phương pháp chỉ cập nhật khi có đơn (Croston) giữ nguyên dự báo. Dùng TSB hoặc quy tắc rà soát SKU ngủ đông trước khi đặt.

---

## PHỤ LỤC: CHECKLIST DEMAND PLANNING TỔNG HỢP

### A. Dữ liệu
□ Phân biệt được doanh số và nhu cầu (hết hàng, nợ đơn, thay thế, hoàn hàng)
□ Tuần khuyến mãi, sự kiện âm lịch, đơn một lần được đánh dấu
□ SKU mới/ngừng bán được gắn nhãn

### B. Phương pháp
□ Đã phân loại SKU theo giá trị và ADI/CV²
□ Luôn có mốc naïve để so
□ Hàng mới có khoảng dự báo, analog được ghi rõ, kế hoạch đặt bổ sung
□ Hàng rời rạc không đánh giá bằng MAPE
□ Khuyến mãi được tính lãi ròng sau mua trước và ăn lẫn

### C. Tổ chức
□ Dự báo, mục tiêu, kế hoạch cung là ba con số tách biệt
□ Mỗi điều chỉnh có lý do và người chịu trách nhiệm
□ Người dự báo ghi độc lập trước khi họp
□ Dự báo được chụp lại theo độ trễ, không ghi đè
□ Đo WMAPE, bias, FVA hằng tháng; xem lại 6-12 kỳ trước khi kết luận
□ Có ngưỡng ngoại lệ trước khi dự báo tự động thành đơn đặt
□ Biên bản đồng thuận chuyển vào S&OP

### D. Bảng công thức tổng hợp

| Chỉ số | Công thức | Ý nghĩa |
|---|---|---|
| Nhu cầu khôi phục | Bán / tỷ lệ doanh số đạt đến lúc hết hàng | Bù dữ liệu bị chặn |
| Analog | Bán n kỳ đầu / tỷ trọng tích lũy n kỳ của analog | Tổng nhu cầu vòng đời |
| Bass | $F(t) = (1-e^{-(p+q)t})/(1+(q/p)e^{-(p+q)t})$ | Khuếch tán hàng mới |
| Uplift ròng | Uplift gộp − mua trước (− ăn lẫn) | Lượng thực tăng |
| ADI, CV² | Số kỳ / số kỳ có nhu cầu; $(s/\bar z)^2$ | Phân loại hàng |
| Croston, SBA | $z/p$; $(1-\alpha/2)z/p$ | Mức nhu cầu trung bình/kỳ |
| Sai số theo lag | Chấm bản dự báo chụp tại độ trễ bằng lead time | Đúng với quyết định mua |
| WMAPE | $\sum\lvert F-A\rvert/\sum A$ | Độ lớn sai số |
| Bias | $\sum(F-A)/\sum A$ | Hướng lệch |
| FVA | WMAPE trước − WMAPE sau | Bước đó có đáng làm |
| Tỷ số tới hạn | $C_u/(C_u+C_o)$ | Mức đặt cho hàng một vụ |

### E. Liên kết chéo

- [Dự báo chuỗi thời gian](../6-operations-management/07-forecasting.md) · [Quản trị tồn kho](../6-operations-management/04-inventory-management.md) · [SCM nền tảng](../6-operations-management/03-supply-chain-management.md)
- [Thiết kế chuỗi cung ứng](./01-supply-chain-design.md) · [Quan hệ nhà cung cấp, VMI/CPFR](./05-supplier-relationship-management.md) · [Hiệu ứng roi da](./09-bullwhip-effect.md) · [Tối ưu tồn kho](./10-inventory-optimization.md) · [KPI và S&OP](./12-performance-measurement-and-sop.md)

---

*Tài liệu tham khảo: Fisher M.L., "What Is the Right Supply Chain for Your Product?", Harvard Business Review, 3-4/1997; Fisher, Hammond, Obermeyer & Raman, "Making Supply Meet Demand in an Uncertain World", HBR, 5-6/1994; Fildes, Goodwin, Lawrence & Nikolopoulos, International Journal of Forecasting 25(1), 2009; Croston J.D., Operational Research Quarterly, 1972; Syntetos & Boylan, International Journal of Forecasting 21(2), 2005; Syntetos, Boylan & Croston, Journal of the Operational Research Society 56(5), 2005; Teunter, Syntetos & Babai, European Journal of Operational Research 214(3), 2011; Bass F.M., Management Science, 1969; Bates & Granger, Operational Research Quarterly, 1969; Gilliland M., The Business Forecasting Deal, 2010; Computerworld, "Nike says profit woes IT-based", 5/3/2001 (computerworld.com/article/1357667); CIO, "Nike Rebounds: How (and Why) Nike Recovered from Its Supply Chain Disaster" (cio.com/article/2439601); VnBusiness, 1/10/2025, "Sức mua yếu, thị trường bánh trung thu rơi vào cảnh ảm đạm"; CafeF, 19/9/2026, "Bánh Trung thu đại hạ giá kiểu lạ hoắc".*
