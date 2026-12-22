# 01. Phân tích mô tả (Descriptive Analytics) - "Chuyện gì đã xảy ra?" và làm sao để con số không nói dối

> **Mục tiêu**: Giúp chủ SME và người mới học MBA biến dữ liệu thô (POS, hóa đơn, CRM, quảng cáo) thành bức tranh trung thực về quá khứ: làm sạch dữ liệu, tóm tắt bằng thống kê mô tả, so sánh giữa các kỳ, phân nhóm khách hàng/sản phẩm (RFM, ABC, Pareto), đọc cohort, nhận diện xu hướng - mùa vụ, và tránh các bẫy khiến "số đúng nhưng kết luận sai".

> **Vị trí trong thư mục**: 01 (mô tả) → 02 chẩn đoán → 03 dự đoán → 04 đề xuất → 05 trực quan hóa → 06 thống kê nền tảng → 07 machine learning cơ bản → 08 A/B testing → 09 dashboard KPI. File này chỉ trả lời "chuyện gì đã xảy ra"; câu hỏi "vì sao" (02), suy diễn/kiểm định (06) và dự báo (03; dự báo nhu cầu vận hành xem `6-operations-management/07-forecasting.md`) được liên kết chéo, không chép lại. Ước lượng độ co giãn xem `8-ECONOMICS/02-elasticity.md`; CLV xem `2-marketing-management/03-customer-life-time-value.md`; phân tích nhân sự xem `7-human-resource-management/06-hr-analytics.md`.

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần (2.1 Vòng đời & chất lượng dữ liệu · 2.2 Thống kê mô tả · 2.3 Tổng hợp & pivot · 2.4 So sánh kỳ · 2.5 RFM/ABC/Pareto · 2.6 Cohort & retention · 2.7 Xu hướng & mùa vụ · 2.8 Báo cáo mô tả · 2.9 Nguồn dữ liệu SME · 2.10 Excel/SQL/pandas · 2.11 Sai lầm kinh điển)
- III. Case Studies thực tế (Wald - sống sót; Berkeley 1973 - gộp số liệu; SME cà phê Việt Nam)
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: CHECKLIST PHÂN TÍCH MÔ TẢ TỔNG HỢP

**Quy ước dữ liệu giả lập**: mọi số liệu "Cà phê Nhà Mình" trong file này là **giả định minh họa**, sinh bằng `numpy` với seed cố định (mã ở mục 2.10.1) để người đọc tái lập đúng từng con số. Không phải số liệu của doanh nghiệp thật.

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà phân tích mô tả giải quyết

Chủ quán nào cũng có trực giác: "tháng này ế", "khách Grab chi nhiều hơn", "khách quen đang bỏ đi". Trực giác thường đúng một nửa và sai một nửa. Phân tích mô tả thay trực giác bằng **con số có kiểm chứng** về những gì đã xảy ra. Nó trả lời năm câu hỏi nền tảng:

1. **Bao nhiêu?** (tổng doanh thu, số đơn, số khách)
2. **Điển hình là gì và phân tán ra sao?** (trung bình, trung vị, độ lệch chuẩn)
3. **So với kỳ trước/cùng kỳ năm ngoái thế nào?** (MoM, YoY, CAGR)
4. **Ai/cái gì đóng góp nhiều nhất?** (tỷ trọng, Pareto, RFM)
5. **Khách có quay lại không?** (cohort, retention)

Phân tích mô tả là **tầng đầu** của bốn tầng phân tích (Gartner phổ biến hóa cách chia này; cần đối chiếu nguồn gốc cụ thể nếu trích dẫn học thuật):

```
Độ khó & giá trị tăng dần
   ^
   |  PRESCRIPTIVE  (Nên làm gì?)          -> file 04
   |  PREDICTIVE    (Chuyện gì sẽ xảy ra?) -> file 03
   |  DIAGNOSTIC    (Tại sao xảy ra?)      -> file 02
   |  DESCRIPTIVE   (Chuyện gì đã xảy ra?) -> FILE NÀY
   +------------------------------------------------>
```

**Tại sao không bỏ qua tầng mô tả để nhảy vào AI/dự báo?** Vì "rác vào, rác ra" (Garbage In, Garbage Out). Mô hình dự báo xây trên dữ liệu trùng lặp, thiếu, nhập sai sẽ cho kết quả sai một cách rất tự tin. Phần lớn thời gian của một dự án phân tích thực tế nằm ở chuẩn bị dữ liệu (nhiều tài liệu nghề nghiệp thường nêu con số khoảng 60-80%; đây là ước lượng phổ biến, không phải số đo chính thức, nên chỉ dùng để hình dung).

### 1.2. Nguồn gốc & các nhân vật

| Khái niệm | Người/thời điểm | Bối cảnh |
|---|---|---|
| Trung vị, tứ phân vị, biểu đồ hộp | John Tukey, *Exploratory Data Analysis* (1977) | Khuyến khích "nhìn dữ liệu trước khi mô hình hóa"; quy tắc rào IQR $1{,}5\times$ |
| Độ lệch (skewness), độ nhọn (kurtosis), hệ số biến thiên | Karl Pearson, cuối thế kỷ 19 - đầu thế kỷ 20 | Mô tả hình dạng phân phối |
| Quy tắc Pareto 80/20 | Vilfredo Pareto (1896, phân bố đất đai ở Ý); Joseph Juran phổ biến hóa trong quản lý chất lượng | Ít nguyên nhân tạo phần lớn kết quả |
| Phân tích ABC | Gắn với H. Ford Dickie (General Electric, thập niên 1950) trong quản lý tồn kho (cần đối chiếu) | Chia hàng hóa theo mức đóng góp |
| RFM | Xuất phát từ ngành direct mail/catalog; thường gắn với Arthur Hughes (1994) (cần đối chiếu) | Chấm điểm khách bằng 3 hành vi |
| Cohort analysis | Dịch tễ học/nhân khẩu học, sau đó vào marketing/sản phẩm | Theo dõi nhóm cùng thời điểm bắt đầu |
| Nghịch lý Simpson | Edward Simpson (1951); tên "Simpson's paradox" do Colin Blyth (1972) | Xu hướng đảo chiều khi gộp nhóm |
| Bộ tứ Anscombe | Francis Anscombe (1973) | 4 bộ dữ liệu cùng thống kê nhưng hình khác hẳn |

### 1.3. Vòng đời dữ liệu - từ sự kiện kinh doanh đến quyết định

```
 SỰ KIỆN          THU THẬP        LƯU TRỮ         LÀM SẠCH        PHÂN TÍCH       TRÌNH BÀY       QUYẾT ĐỊNH
 (khách mua) --> (POS, hóa đơn, --> (Sheets/DB/ --> (trùng, thiếu, --> (tổng hợp, --> (báo cáo, --> (đổi giá,
                  CRM, Ads, GA)      kho dữ liệu)    sai, ngoại lai)   so sánh, RFM)    dashboard)      nhập hàng...)
      ^                                                                                                      |
      +---------------------------------- phản hồi: kết quả quyết định tạo ra dữ liệu mới -------------------+
```

Bốn điểm hay bị bỏ quên của SME: (1) **định nghĩa** ("doanh thu" là trước hay sau thuế, có tính hoàn không?); (2) **người chịu trách nhiệm** từng nguồn; (3) **tần suất cập nhật**; (4) **lưu trữ lịch sử** (POS cho phép xóa/sửa đơn mà không để lại dấu vết thì phân tích kỳ trước mất nền).

---

## II. Chi tiết từng thành phần

### 2.1. Chất lượng dữ liệu & làm sạch

#### 2.1.1. Sáu chiều chất lượng dữ liệu

| Chiều | Câu hỏi kiểm tra | Ví dụ lỗi ở quán cà phê |
|---|---|---|
| Đầy đủ (Completeness) | Có ô trống không? | Đơn không có số tiền do lỗi đồng bộ |
| Duy nhất (Uniqueness) | Một sự kiện có bị ghi hai lần? | Máy POS gửi lại đơn khi mất mạng |
| Hợp lệ (Validity) | Giá trị nằm trong miền cho phép? | Số tiền âm, ngày ở tương lai |
| Chính xác (Accuracy) | Có khớp thực tế? | Gõ 58.000.000 thay vì 58.000 |
| Nhất quán (Consistency) | Cùng khái niệm, cùng định dạng? | "Q1", "quan 1", "Quận 1" là 3 nhãn |
| Kịp thời (Timeliness) | Dữ liệu đã đủ kỳ chưa? | Tuần hiện tại mới có 2 ngày |

#### 2.1.2. Bốn thao tác làm sạch cốt lõi và **tại sao**

**(a) Trùng lặp (duplicates).** Vì tổng doanh thu bị đếm đôi, mọi chỉ số trung bình/tỷ trọng lệch theo. Xóa theo **khóa nghiệp vụ** (mã đơn), không xóa theo "hai dòng giống nhau" vì hai khách khác nhau có thể mua cùng món, cùng giờ, cùng giá.

**(b) Giá trị thiếu (missing).** Cách xử lý phụ thuộc cơ chế thiếu (Rubin, 1976):

| Cơ chế | Nghĩa | Ví dụ | Hệ quả |
|---|---|---|---|
| MCAR (thiếu hoàn toàn ngẫu nhiên) | Thiếu không liên quan gì | Lỗi mạng ngẫu nhiên | Bỏ dòng thường ít thiên lệch |
| MAR (thiếu ngẫu nhiên có điều kiện) | Thiếu phụ thuộc biến khác đã quan sát | Đơn Grab hay thiếu hơn đơn tại quán | Cần xử lý theo nhóm |
| MNAR (thiếu không ngẫu nhiên) | Thiếu phụ thuộc chính giá trị bị thiếu | Khách thu nhập cao không khai thu nhập | Bỏ hoặc điền đều thiên lệch; cần ghi rõ giả định |

Quy tắc thực dụng: tỷ lệ thiếu nhỏ (dưới vài %) và gần ngẫu nhiên thì loại khỏi phép tính tiền, **nhưng vẫn đếm và báo cáo** số dòng bị loại. Điền trung vị theo nhóm là phương án tạm; điền trung bình toàn bộ thì làm "co" phân tán.

**(c) Ngoại lai (outliers).** Hai quy tắc hay dùng:

$$\text{Rào Tukey: } [\,Q_1 - 1{,}5\cdot IQR,\; Q_3 + 1{,}5\cdot IQR\,],\qquad IQR = Q_3 - Q_1$$

$$\text{Điểm z: } z_i = \frac{x_i - \bar{x}}{s}\quad(\text{thường nghi ngờ khi } |z|>3)$$

*Tại sao Tukey bền hơn z?* Trung bình $\bar x$ và độ lệch chuẩn $s$ bản thân bị ngoại lai kéo lệch (một đơn 58 triệu làm $s$ phình ra, khiến chính nó khó bị bắt). Tứ phân vị không bị ảnh hưởng nhiều. Quan trọng hơn: **ngoại lai chưa chắc là lỗi**. Đơn 234.000đ có thể là bàn 6 người thật. Phải phân loại: (1) lỗi nhập → sửa/loại; (2) hiếm nhưng thật → giữ, báo cáo riêng; (3) khác bản chất (tiệc công ty) → tách nhóm.

**(d) Chuẩn hóa & nhất quán.** Gộp nhãn, đồng nhất múi giờ/định dạng ngày, tách đơn hoàn (số âm) khỏi đơn bán nếu muốn xem doanh thu ròng riêng.

#### 2.1.3. Nguyên tắc vàng: không sửa dữ liệu gốc

Giữ bảng thô (`raw`) nguyên vẹn; tạo bảng sạch (`clean`) bằng các bước có thể chạy lại, ghi log "loại bao nhiêu dòng, vì lý do gì". Đây chính là điều ví dụ ở mục 3.3 làm.

### 2.2. Thống kê mô tả

#### 2.2.1. Vấn đề: một con số đại diện cho cả tập hợp

Ta không thể đọc 22.000 đơn hàng. Cần vài con số **đại diện** (xu hướng trung tâm) và vài con số cho biết **độ tin cậy của đại diện** (độ phân tán, hình dạng).

#### 2.2.2. Ba thước đo trung tâm

| Thước đo | Định nghĩa | Khi nào dùng | Điểm yếu |
|---|---|---|---|
| Trung bình (Mean) $\bar x = \frac{1}{n}\sum x_i$ | Tổng chia số lượng | Dữ liệu đối xứng; cần nhân với số lượng để ra tổng | Bị ngoại lai/đuôi dài kéo lệch |
| Trung vị (Median) | Giá trị ở giữa khi sắp xếp | Dữ liệu lệch phải (thu nhập, giá trị đơn, số lần mua) | Không cộng gộp được |
| Mốt (Mode) | Giá trị xuất hiện nhiều nhất | Dữ liệu rời rạc/danh mục (món bán chạy, size phổ biến) | Có thể nhiều mốt hoặc không có |

*Quy tắc đọc nhanh*: nếu trung bình > trung vị rõ rệt → phân phối lệch phải (đuôi dài về giá trị lớn), nên báo cáo **cả hai**.

#### 2.2.3. Phân vị & độ phân tán

- **Phân vị (percentile) $P_k$**: giá trị mà $k\%$ quan sát nhỏ hơn hoặc bằng. $Q_1=P_{25}$, trung vị $=P_{50}$, $Q_3=P_{75}$.
- **Khoảng biến thiên**: $\max-\min$ (rất nhạy ngoại lai).
- **Độ lệch chuẩn mẫu**: $s=\sqrt{\dfrac{\sum (x_i-\bar x)^2}{n-1}}$. *Tại sao chia $n-1$?* Vì $\bar x$ được tính từ chính mẫu nên các độ lệch bị "ép" gần nhau hơn so với lệch so với trung bình thật; chia $n-1$ (hiệu chỉnh Bessel) bù lại để không ước lượng thấp phương sai.
- **Hệ số biến thiên (CV)**:

$$CV = \frac{s}{\bar x}\times 100\%$$

*Tại sao cần CV?* Độ lệch chuẩn mang đơn vị (đồng), nên không so sánh được "độ dao động đơn hàng" (SD 22.513đ) với "dao động doanh thu tháng" (SD hàng chục triệu). CV chia cho trung bình để thành số thuần, so sánh được giữa các chỉ số khác đơn vị. Quy ước thực dụng (không phải chuẩn khoa học): CV dưới ~15-20% là ổn định; trên ~50% là rất phân tán.

#### 2.2.4. Hình dạng: độ lệch & độ nhọn

$$g_1=\frac{\frac1n\sum (x_i-\bar x)^3}{s^3}\ (\text{độ lệch}),\qquad g_2=\frac{\frac1n\sum (x_i-\bar x)^4}{s^4}-3\ (\text{độ nhọn dư})$$

- $g_1>0$: đuôi dài bên phải (thường gặp với tiền); $g_1<0$: đuôi dài trái.
- $g_2>0$: đuôi dày hơn phân phối chuẩn (nhiều giá trị cực đoan hơn dự kiến).
- `pandas` dùng công thức có hiệu chỉnh mẫu nên số lệch rất ít so với công thức trên khi $n$ nhỏ.
- Lấy logarit của dữ liệu tiền thường kéo độ lệch về gần 0 (ở dữ liệu giả lập mục 3.3: độ lệch của $\ln$(số tiền) $\approx -0{,}01$), dấu hiệu dữ liệu xấp xỉ **log-chuẩn**.

#### 2.2.5. Đọc phân phối bằng biểu đồ (ASCII minh họa)

```
Phân phối giá trị đơn (lệch phải, dữ liệu giả lập mục 3.3):
 tần suất
  |     ####
  |    ######
  |   ########
  |  ###########
  | ###############___
  |#######################_______________
  +--+----+----+----+----+----+----+----+--> giá trị đơn (nghìn đ)
    30   44   57   72  102  131
   P5   Q1  Med  Q3   P95  P99      Mean(60,4) > Median(57): lệch phải
```

Chi tiết cách vẽ histogram/boxplot đẹp: `05-data-visualization.md`.

#### 2.2.6. Bộ tứ Anscombe: vì sao phải nhìn biểu đồ

Anscombe (1973) dựng 4 bộ dữ liệu có cùng trung bình $x$ (9,0), cùng trung bình $y$ (7,5), cùng phương sai $y$ (≈4,12), cùng hệ số tương quan (≈0,816) và cùng đường hồi quy $y\approx3+0{,}5x$, nhưng đồ thị là: quan hệ tuyến tính bình thường; đường cong; một ngoại lai kéo lệch đường thẳng; và một điểm đòn bẩy duy nhất. Mã ở mục 2.10.1 (khối F) tự tính lại các con số này. **Bài học**: thống kê tóm tắt là *nén mất thông tin*; luôn vẽ trước khi tin.

### 2.3. Tổng hợp & bảng pivot

#### 2.3.1. Logic nền: chiều (dimension) và số đo (measure)

Mọi báo cáo mô tả là **nhóm theo chiều → tính số đo**:

| Thành phần | Ví dụ | Hàm tổng hợp |
|---|---|---|
| Số đo (measure) | Doanh thu, số đơn, số khách | SUM, COUNT, COUNT DISTINCT, AVG, MEDIAN |
| Chiều (dimension) | Chi nhánh, kênh, tháng, nhóm khách | GROUP BY / hàng - cột của Pivot |

**Bẫy khi tổng hợp**: (1) **COUNT vs COUNT DISTINCT** (số đơn khác số khách); (2) trung bình của trung bình (không được: phải tính lại từ tổng/tổng, vì mỗi nhóm có quy mô khác nhau); (3) cộng các tỷ lệ (cộng tỷ lệ chuyển đổi các kênh là vô nghĩa).

*Ví dụ trung bình có trọng số*: giá trị đơn trung bình toàn chuỗi $=\dfrac{\sum \text{doanh thu}}{\sum \text{số đơn}}$, không phải trung bình ba mức trung bình của ba kênh.

#### 2.3.2. Pivot

Pivot Table (Excel/Sheets) là giao diện kéo-thả của "GROUP BY hai chiều". Bảng chéo chi nhánh × kênh (doanh thu, triệu đồng, dữ liệu giả lập mục 3.3) giúp thấy cơ cấu ngay:

| Chi nhánh | Grab | Mang về | Tại quán | Tổng |
|---|---:|---:|---:|---:|
| Q1 | 141,1 | 157,9 | 309,5 | 608,5 |
| Q7 | 104,3 | 111,3 | 227,3 | 442,9 |
| Thủ Đức | 66,7 | 76,2 | 147,2 | 290,1 |

### 2.4. So sánh kỳ: YoY, MoM, WoW, CAGR, tỷ trọng, lũy kế, trung bình trượt

#### 2.4.1. Vấn đề: con số tuyệt đối không có nghĩa nếu không có mốc so sánh

"Doanh thu tháng 11 là 56,5 triệu" tốt hay xấu? Phải so với một **mốc**: tháng trước (MoM), cùng kỳ năm trước (YoY), tuần trước (WoW), mục tiêu. Mỗi mốc trả lời một câu hỏi khác nhau.

| Chỉ số | Công thức | Trả lời | Hạn chế |
|---|---|---|---|
| MoM (tháng so tháng) | $\dfrac{X_t}{X_{t-1}}-1$ | Đà ngắn hạn | Dính mùa vụ, số ngày khác nhau |
| WoW | $\dfrac{X_w}{X_{w-1}}-1$ | Nhịp tuần (loại hiệu ứng thứ trong tuần) | Tuần chưa trọn vẹn gây báo động giả |
| YoY (cùng kỳ năm trước) | $\dfrac{X_t}{X_{t-12}}-1$ | Tăng trưởng đã loại mùa vụ | Cần ≥ 13 tháng dữ liệu; kỳ gốc bất thường làm sai |
| CAGR | $\left(\dfrac{X_{\text{cuối}}}{X_{\text{đầu}}}\right)^{1/n}-1$ | Tốc độ tăng trưởng kép bình quân/năm | Che dao động giữa kỳ |
| Tỷ trọng | $\dfrac{x_i}{\sum x}$ | Cơ cấu | Tỷ trọng tăng chưa chắc giá trị tăng |
| Lũy kế (YTD, running total) | $\sum_{j\le t} x_j$ | Tiến độ so với mục tiêu năm | Che chuyển biến gần đây |
| Trung bình trượt $k$ kỳ | $\dfrac1k\sum_{j=t-k+1}^{t}x_j$ | Lọc nhiễu, thấy xu hướng | Luôn **trễ** so với thực tế |

**Tại sao YoY được ưa chuộng với ngành có mùa vụ?** Cùng tháng của hai năm có cùng điều kiện mùa (Tết, mưa, nghỉ hè), nên phép chia loại gần hết hiệu ứng mùa. MoM không làm được điều này.

#### 2.4.2. Tại sao CAGR chứ không phải trung bình cộng tốc độ tăng

Tăng 50% năm 1 rồi giảm $33{,}3\%$ năm 2: trung bình cộng $=(50\%-33{,}3\%)/2\approx +8{,}3\%$, nhưng $100\to150\to100$: không tăng gì. CAGR $=\sqrt{1{,}5\times(1-\tfrac13)}-1=0\%$. Tốc độ tăng liên tiếp **nhân** với nhau (lãi kép), nên phải dùng trung bình nhân. (Đã kiểm bằng mã: kết quả 8,33% so với 0%.)

Ví dụ CAGR: doanh thu một chi nhánh 300 triệu (2022) lên 456 triệu (2026), $n=4$ năm:

$$CAGR=\left(\frac{456}{300}\right)^{1/4}-1\approx 11{,}04\%/\text{năm}$$

#### 2.4.3. Hai lưu ý đo lường

- **So sánh kỳ chưa đủ ngày**: Tháng 12/2026 trong dữ liệu mới có đến 15/12, nên 28,3 triệu không thể so với 45,6 triệu của cả tháng 12/2025. Luôn so kỳ **cùng độ dài** (MTD với MTD) hoặc loại kỳ chưa trọn.
- **Tỷ lệ tăng trưởng trên gốc nhỏ** gây ảo giác (tăng 300% từ 1 triệu lên 4 triệu). Ghi kèm số tuyệt đối.

### 2.5. Phân nhóm: Pareto, ABC, RFM

#### 2.5.1. Pareto & ABC: tìm "ít mà quan trọng"

**Vấn đề**: nguồn lực (tiền, thời gian) hữu hạn; không thể chăm 800 khách hay 60 món như nhau. **Logic**: nhiều phân phối thực tế lệch mạnh nên một nhóm nhỏ đóng góp phần lớn. Các bước:

1. Sắp xếp mục theo doanh thu giảm dần.
2. Tính tỷ trọng lũy kế.
3. Cắt hạng: A (đến ~70-80% lũy kế), B (đến ~90-95%), C (phần còn lại). Ngưỡng là **quy ước**, chọn rõ và giữ nhất quán.

```
Tỷ trọng
lũy kế
 100% |                ______________
  90% |            ___/        <- C: đuôi dài, nhiều mục, ít giá trị
  70% |        __/
      |     _/      <- B
      |   _/
      |  /   <- A: ít mục, nhiều giá trị
      +--+---------+-------------+--> % số mục
```

*Cảnh báo*: "80/20" là hình mẫu, không phải quy luật tự nhiên. Ở dữ liệu giả lập mục 3.3, 20% khách đầu chỉ đóng góp 62,5% doanh thu, và cần 37,6% khách mới đủ 80%. Phải **tính**, đừng giả định.

Độ bất bình đẳng có thể tóm bằng hệ số Gini $G=\dfrac{\sum_{i=1}^{n}(2i-n-1)x_{(i)}}{n\sum x_i}$ (với $x_{(i)}$ sắp tăng dần; 0 là đều tuyệt đối, gần 1 là dồn vào một người). Dữ liệu giả lập: $G\approx0{,}58$.

#### 2.5.2. RFM: chấm điểm khách bằng ba hành vi

**Vấn đề**: nhìn tổng chi tiêu không phân biệt "khách chi nhiều nhưng 8 tháng chưa quay lại" với "khách mới mua đều". RFM tách ba chiều:

| Chữ | Câu hỏi | Đo bằng | Ý nghĩa |
|---|---|---|---|
| R (Recency) | Lần mua gần nhất cách đây bao lâu? | Số ngày từ lần mua cuối đến ngày tham chiếu | Dự báo khả năng còn "sống" |
| F (Frequency) | Mua bao nhiêu lần? | Số đơn trong kỳ | Mức gắn bó |
| M (Monetary) | Chi bao nhiêu? | Tổng tiền | Giá trị |

**Cách chấm**: chia mỗi chiều thành 5 nhóm theo ngũ phân vị (R: ít ngày = điểm cao; F, M: nhiều = điểm cao). Dùng `rank(method="first")` trước khi chia để tránh lỗi khi nhiều giá trị trùng (rất hay gặp ở F). Sau đó gộp tổ hợp điểm thành phân khúc hành động:

| Phân khúc | Quy tắc (R, F điểm) | Hành động gợi ý |
|---|---|---|
| Champions | R≥4 và F≥4 | Ưu đãi sớm, nhờ giới thiệu, đừng giảm giá thừa |
| Loyal | R≥3 và F≥3 (còn lại) | Chương trình tích điểm, upsell |
| New/Promising | R≥4 và F≤2 | Chăm lần 2: voucher quay lại trong 14 ngày |
| At risk | R≤2 và F≥4 | Chiến dịch "nhớ bạn", gọi/nhắn cá nhân |
| Lost | R≤2 và F≤2 | Thử một lần giành lại; rồi ngừng chi phí |
| Need attention | Còn lại | Theo dõi, kích hoạt nhẹ |

Quy tắc trên do tài liệu này **tự thiết kế để minh họa**; mỗi doanh nghiệp cần chỉnh theo chu kỳ mua của mình (quán cà phê mua vài ngày/lần khác với đồ nội thất mua vài năm/lần). Dùng dữ liệu cá nhân để chấm điểm khách là xử lý dữ liệu cá nhân: xem mục 4.3.

### 2.6. Cohort & retention

#### 2.6.1. Vấn đề: tổng số khách hoạt động che giấu việc khách cũ đang rời đi

Nếu mỗi tháng thu hút nhiều khách mới, tổng khách hoạt động vẫn tăng dù khách cũ bỏ đi hết (xô thủng nước đang được rót thêm). **Cohort** nhóm khách theo thời điểm bắt đầu (tháng mua đầu tiên), rồi theo dõi từng nhóm qua các tháng kế tiếp.

```
Bảng cohort (retention % = tỷ lệ khách của nhóm có mua trong tháng thứ k)
              Tháng 0   +1    +2    +3    +4
Cohort 2025Q1  100%    45%   35%   25%   17%
Cohort 2025Q2  100%    39%   36%   26%   22%
...              ^       ^
              luôn 100% hàng ngang = vòng đời một nhóm; cột dọc = so sánh các nhóm cùng độ tuổi
```

Đọc theo **hàng** để thấy đường cong bỏ đi của một nhóm; theo **cột** để so các nhóm cùng "tuổi" (cohort mới có tốt hơn cohort cũ sau khi bạn đổi sản phẩm/giá không?).

#### 2.6.2. Hai định nghĩa retention cần phân biệt

| Loại | Định nghĩa | Khi dùng |
|---|---|---|
| Retention theo kỳ (period/"bracket") | Có mua **trong** tháng $k$ | Nhịp mua thường xuyên (cà phê) - dùng trong file này |
| Retention "không giới hạn" (rolling) | Có mua **từ** tháng $k$ trở đi | Mua thưa (nội thất, bảo hiểm) |

Tỷ lệ này khác "tỷ lệ rời bỏ" (churn). Dự đoán rời bỏ bằng mô hình thuộc `03`; CLV theo `2-marketing-management/03-customer-life-time-value.md`.

### 2.7. Mô tả xu hướng & mùa vụ

#### 2.7.1. Phân rã một chuỗi thời gian

Một chuỗi doanh thu có thể xem là tổng hợp của: **xu hướng** (dài hạn tăng/giảm), **mùa vụ** (lặp theo tuần/tháng/năm), **phần dư** (ngẫu nhiên). Dạng nhân: $X_t = T_t\times S_t\times R_t$. Mô tả chứ chưa dự báo: ta chỉ **tách** để nhìn.

**Chỉ số mùa vụ bằng tỷ số với trung bình trượt trung tâm** (Ratio-to-Moving-Average):

$$S_t \approx \frac{X_t}{\text{TBT}_{2\times12}(t)}$$

*Tại sao dùng trung bình trượt 12 tháng để ước lượng xu hướng?* Trung bình của đúng một chu kỳ mùa (12 tháng) triệt tiêu hiệu ứng mùa, chỉ còn xu hướng; lấy $X_t$ chia cho nó thì còn mùa vụ. Với dữ liệu giả lập có hiệu ứng mùa cài đặt sẵn, chỉ số mùa tính được như sau (chỉ có một quan sát cho mỗi tháng nên chỉ minh họa):

| Tháng | 7/25 | 8/25 | 9/25 | 10/25 | 11/25 | 12/25 | 1/26 | 2/26 | 3/26 | 4/26 | 5/26 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $X_t$ / TBT | 1,19 | 1,10 | 0,97 | 0,96 | 0,81 | 0,81 | 0,89 | 0,87 | 0,99 | 1,09 | 1,15 |

Đọc: tháng 7/2025 cao hơn xu hướng ~19%, tháng 11-12/2025 thấp hơn ~19%. Cần ít nhất 2-3 chu kỳ để chỉ số đáng tin. Phần dự báo có mùa vụ: `6-operations-management/07-forecasting.md` và `03`.

#### 2.7.2. Mùa vụ theo tuần

Dữ liệu giả lập: số đơn/ngày trung bình T2-T6 khoảng 29; T7 36,2; CN 36,6; chỉ số so với trung bình tuần khoảng 0,93 (T2-T6), 1,16 (T7), 1,18 (CN). Hệ quả: so tuần (WoW) vẫn cùng cấu trúc thứ nên công bằng; so một **thứ Hai với một thứ Bảy** thì không.

### 2.8. Báo cáo mô tả: kể một câu chuyện có thể kiểm chứng

#### 2.8.1. Cấu trúc báo cáo một trang

```
+---------------------------------------------------------------+
| TIÊU ĐỀ KẾT LUẬN (câu trả lời, không phải tên báo cáo)        |
| "Doanh thu 11 tháng 2026 tăng 25,0% YoY nhưng đà đang chậm"   |
+------------------+------------------+-------------------------+
| 3-4 KPI chính    | Biểu đồ xu hướng | Bảng so sánh/Phân nhóm  |
| (số + so kỳ)     | (đường + TBT3)   | (kênh, chi nhánh, RFM)  |
+------------------+------------------+-------------------------+
| ĐỊNH NGHĨA & PHẠM VI: kỳ, nguồn, dòng bị loại, giả định       |
| HÀNH ĐỘNG ĐỀ XUẤT (nhắc sang 02: cần chẩn đoán gì tiếp?)      |
+---------------------------------------------------------------+
```

#### 2.8.2. Quy tắc viết

1. Đầu báo cáo là **kết luận**, sau đó mới là bằng chứng.
2. Mỗi con số đi kèm **mốc so sánh** và **định nghĩa**.
3. Ghi phạm vi: kỳ, dòng loại bỏ, phiên bản dữ liệu.
4. Phân biệt **mô tả** ("doanh thu giảm 8% MoM") với **nguyên nhân** ("do mưa"): nguyên nhân cần chẩn đoán (`02`) và kiểm định (`06`), đừng viết như đã chứng minh.
5. Dashboard KPI: nguyên tắc thiết kế ở `09`; trực quan hóa ở `05`.

### 2.9. Nguồn dữ liệu của SME Việt Nam

| Nguồn | Chứa gì | Cảnh báo chất lượng | Khóa nối thường dùng |
|---|---|---|---|
| POS (KiotViet, Sapo, iPOS, ...) | Đơn, món, giờ, nhân viên, thanh toán | Sửa/xóa đơn, đơn hoàn, đồng bộ lỗi sinh trùng; khách vãng lai không có ID | Mã đơn, số điện thoại |
| Hóa đơn điện tử | Doanh thu khai thuế, người mua | Chỉ phản ánh đơn có xuất hóa đơn; có thể khác POS | Mã hóa đơn, mã đơn |
| CRM / Zalo OA / sổ khách | Hồ sơ, lịch sử chăm sóc | Trùng người, số điện thoại sai định dạng | SĐT chuẩn hóa |
| Facebook/Meta Ads | Chi phí, hiển thị, click, kết quả | Quy đổi do nền tảng tự báo (attribution) khác POS; múi giờ tài khoản | UTM, chiến dịch |
| Google Analytics (GA4) | Phiên, sự kiện web | Chặn cookie/đồng ý làm thiếu dữ liệu; mẫu hóa ở báo cáo lớn | client_id/UTM |
| Sàn TMĐT/giao đồ ăn (Grab, Shopee) | Đơn, phí sàn | Số liệu đối soát khác kỳ; thiếu thông tin khách | Mã đơn sàn |

**Hóa đơn điện tử/POS làm nguồn dữ liệu**: theo thông tin từ các bài viết pháp lý/phần mềm hóa đơn (tra ngày 22/12/2026), Nghị định 70/2025/NĐ-CP (sửa đổi Nghị định 123/2020/NĐ-CP) yêu cầu hộ, cá nhân kinh doanh doanh thu từ 1 tỷ đồng/năm trở lên dùng hóa đơn điện tử từ máy tính tiền từ 1/6/2025; Nghị định 68/2026/NĐ-CP (hiệu lực 5/3/2026) đề cập quản lý thuế hộ kinh doanh. Các nguồn thứ cấp nêu ngày ban hành khác nhau và chưa đọc văn bản gốc, nên **cần đối chiếu văn bản hiện hành**. Hệ quả cho phân tích: dữ liệu POS-hóa đơn ngày càng đầy đủ, nhưng cũng nên thiết kế quy trình **đối soát POS ↔ hóa đơn** hằng tháng.

### 2.10. Excel, SQL, pandas cơ bản

#### 2.10.1. Mã Python đã chạy (numpy 1.26, pandas 2.3, scipy 1.17)

Các khối A-F dưới đây chạy tuần tự trong cùng một phiên (biến dùng chung). Toàn bộ kết quả trong file này lấy từ các khối này.

**Khối A - Sinh dữ liệu POS giả lập (seed 2026).** Giữ nguyên thứ tự lệnh để tái lập:

```python
import numpy as np, pandas as pd
rng = np.random.default_rng(2026)
n_cust = 600
cust = pd.DataFrame({"customer_id": np.arange(1, n_cust+1),
    "signup": pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 700, n_cust), unit="D")})
rows = []
days = pd.date_range("2025-01-01", "2026-12-15")
for d in days:
    m = d.month
    season = 1 + 0.18*np.sin((m-3)/12*2*np.pi)
    growth = 1 + 0.0009*(d - days[0]).days
    lam = 22*season*growth*(1.25 if d.dayofweek>=5 else 1.0)
    for _ in range(rng.poisson(lam)):
        rows.append(d)
tx = pd.DataFrame({"date": rows})
N = len(tx)
tx["branch"] = rng.choice(["Q1","Q7","ThuDuc"], N, p=[.45,.33,.22])
tx["customer_id"] = np.where(rng.random(N)<0.62, rng.integers(1, n_cust+1, N), 0)  # 0 = khach vang lai
tx["channel"] = rng.choice(["tai_quan","mang_ve","grab"], N, p=[.5,.3,.2])
base = {"tai_quan":58000,"mang_ve":49000,"grab":66000}
tx["amount"] = (tx["channel"].map(base) * rng.lognormal(0, .35, N)).round(-3)
tx["order_id"] = np.arange(1, N+1)
# Lỗi dữ liệu cố ý: 40 đơn trùng, 55 thiếu tiền, 6 gõ nhầm 58 triệu, 9 đơn hoàn (âm)
dup = tx.sample(40, random_state=1); tx = pd.concat([tx, dup]).reset_index(drop=True)
tx.loc[tx.sample(55, random_state=2).index, "amount"] = np.nan
tx.loc[tx.sample(6, random_state=3).index, "amount"] = 58_000_000
tx.loc[tx.sample(9, random_state=4).index, "amount"] *= -1
print(N, len(tx))            # 22292 22332
```

**Khối B - Làm sạch & thống kê mô tả:**

```python
print("trùng theo order_id:", tx.duplicated("order_id").sum())
t = tx.drop_duplicates("order_id")                   # bỏ trùng theo KHÓA NGHIỆP VỤ
print("thiếu tiền:", t.amount.isna().sum(), "| âm hoặc >10tr:", ((t.amount<=0)|(t.amount>=1e7)).sum())
print("TRƯỚC làm sạch: mean", round(t.amount.mean()), "median", t.amount.median())
c = t[(t.amount>0) & (t.amount<1e7)].copy()          # NaN tự bị loại vì so sánh NaN = False
a = c.amount
iqr = a.quantile(.75) - a.quantile(.25)
fence = a.quantile(.75) + 1.5*iqr
print("SAU: n", len(c), "mean", round(a.mean()), "median", a.median(), "mode", a.mode().iloc[0],
      "std", round(a.std()), "CV%", round(a.std()/a.mean()*100,1))
print("P5,Q1,P50,Q3,P95,P99:", a.quantile([.05,.25,.5,.75,.95,.99]).tolist())
print("skew", round(a.skew(),2), "excess kurt", round(a.kurt(),2), "log-skew", round(np.log(a).skew(),2))
print("rào Tukey", fence, "| ngoại lai theo Tukey:", (a>fence).sum(), "| |z|>3:", (((a-a.mean())/a.std()).abs()>3).sum())
print(c.groupby("channel").amount.agg(["count","mean","median","sum"]).round(0))
print((c.pivot_table(index="branch", columns="channel", values="amount", aggfunc="sum")/1e6).round(1))
```

**Khối C - So sánh kỳ, trung bình trượt, lũy kế, mùa vụ, tuần:**

```python
c["ym"] = c.date.dt.to_period("M")
m = c.groupby("ym").amount.sum()/1e6                     # triệu đồng
d = pd.DataFrame({"rev": m})
d["mom%"] = d.rev.pct_change()*100
d["ma3"]  = d.rev.rolling(3).mean()
d["cum"]  = d.rev.cumsum()
print(d.loc["2026-01":"2026-11"].round(1))
y25, y26 = d.rev["2025-01":"2025-11"].sum(), d.rev["2026-01":"2026-11"].sum()
print("YoY Jan-Nov %:", round((y26/y25-1)*100,1))
print((d.rev["2026-01":"2026-11"].values/d.rev["2025-01":"2025-11"].values-1).round(3)*100)
mm = d.rev["2025-01":"2026-11"]
cma = mm.rolling(12).mean().rolling(2).mean().shift(-6)    # TBT 2x12 trung tâm
print((mm/cma).dropna().round(2))
wk = c.set_index("date").amount.resample("W-SUN").sum()/1e6
print(wk.tail(3).round(1), wk.pct_change().tail(1).mul(100).round(1))   # tuần cuối chưa trọn
print("CAGR:", round(((456/300)**(1/4)-1)*100,2))
```

**Khối D - Pareto, ABC, RFM trên dữ liệu CRM giả lập (seed 7):**

```python
rng2 = np.random.default_rng(7)
end = pd.Timestamp("2026-12-15"); n = 800
signup = pd.Timestamp("2025-01-01") + pd.to_timedelta(rng2.integers(0, 700, n), unit="D")
rate  = rng2.gamma(shape=0.8, scale=0.05, size=n)     # đơn/ngày khi còn hoạt động
life  = rng2.exponential(110, n)                      # số ngày hoạt động trước khi rời đi
spend = rng2.lognormal(np.log(55000), 0.25, n)        # giá trị đơn trung bình mỗi khách
rows = []
for i in range(n):
    horizon = min(life[i], (end - signup[i]).days)
    k = rng2.poisson(rate[i]*horizon) + 1             # luôn có đơn đầu tiên
    offs = np.sort(np.r_[0, rng2.uniform(0, horizon, k-1)])
    for o_ in offs:
        rows.append((i+1, signup[i] + pd.Timedelta(days=float(o_)).floor("D"), round(spend[i]*rng2.lognormal(0,.2), -3)))
o = pd.DataFrame(rows, columns=["customer_id","date","amount"]); o = o[o.date <= end]
print(len(o), o.customer_id.nunique())               # 3689 800

ref = pd.Timestamp("2026-12-15")
r = o.groupby("customer_id").agg(last=("date","max"), F=("date","count"), M=("amount","sum"))
r["R"] = (ref - r["last"]).dt.days
print("M mean/median:", round(r.M.mean()), r.M.median(), "| F mean/median:", round(r.F.mean(),2), r.F.median())
r["Rs"] = pd.qcut(r.R.rank(method="first"), 5, labels=[5,4,3,2,1]).astype(int)
r["Fs"] = pd.qcut(r.F.rank(method="first"), 5, labels=[1,2,3,4,5]).astype(int)
def seg(x):
    if x.Rs>=4 and x.Fs>=4: return "Champions"
    if x.Rs>=3 and x.Fs>=3: return "Loyal"
    if x.Rs>=4 and x.Fs<=2: return "New/Promising"
    if x.Rs<=2 and x.Fs>=4: return "At risk"
    if x.Rs<=2 and x.Fs<=2: return "Lost"
    return "Need attention"
r["seg"] = r.apply(seg, axis=1)
g = r.groupby("seg").agg(n=("M","size"), rev=("M","sum"), R=("R","mean"), F=("F","mean"))
g["%rev"] = g.rev/g.rev.sum()*100; g["%n"] = g.n/g.n.sum()*100
print(g.sort_values("rev", ascending=False).round(1))
s = r.M.sort_values(ascending=False); cs = s.cumsum()/s.sum(); nn = len(s)
print({p: round(cs.iloc[int(nn*p)-1],3) for p in (.1,.2,.5)}, "KH để đạt 80%:", (cs<0.8).sum()+1)
print("ABC:", (cs<=0.7).sum(), ((cs>0.7)&(cs<=0.9)).sum(), nn-(cs<=0.9).sum())
x = np.sort(r.M.values); print("Gini", round((2*np.arange(1,nn+1)-nn-1).dot(x)/(nn*x.sum()),3))
```

**Khối E - Cohort theo quý:**

```python
o["ym"] = o.date.dt.to_period("M")
first = o.groupby("customer_id").ym.min().rename("coh"); o = o.join(first, on="customer_id")
o["idx"] = (o.ym - o.coh).apply(lambda v: v.n)
q = o.assign(cq=o.coh.astype(str).str[:4] + "Q" + ((o.coh.dt.month-1)//3+1).astype(str))
cq = q.groupby(["cq","idx"]).customer_id.nunique().unstack()
print((cq.div(cq[0], axis=0)*100).round(0).iloc[:6, :7]); print(cq[0])
```

**Khối F - Trung bình lừa dối, Simpson, Anscombe, Wald, cherry-picking:**

```python
sal = np.array([10]*9 + [100]); print("lương:", sal.mean(), np.median(sal))        # 19.0 10.0
X = np.array([[40,400],[180,600]]); Y = np.array([[90,800],[66,200]])
print("X:", X[:,0]/X[:,1], X[:,0].sum()/X[:,1].sum(), "| Y:", Y[:,0]/Y[:,1], Y[:,0].sum()/Y[:,1].sum())
x1 = np.array([10,8,13,9,11,14,6,4,12,7,5.])
ys = [[8.04,6.95,7.58,8.81,8.33,9.96,7.24,4.26,10.84,4.82,5.68],
      [9.14,8.14,8.74,8.77,9.26,8.10,6.13,3.10,9.13,7.26,4.74],
      [7.46,6.77,12.74,7.11,7.81,8.84,6.08,5.39,8.15,6.42,5.73]]
x4 = np.array([8.]*10 + [19.]); y4 = [6.58,5.76,7.71,8.84,8.47,7.04,5.25,5.56,7.91,6.89,12.50]
for xx, yy in [(x1,ys[0]), (x1,ys[1]), (x1,ys[2]), (x4,y4)]:
    yy = np.array(yy)
    print(round(xx.mean(),2), round(yy.mean(),2), round(yy.var(ddof=1),2), round(np.corrcoef(xx,yy)[0,1],3), np.round(np.polyfit(xx,yy,1),2))
rw = np.random.default_rng(1943)                                     # mô phỏng "sống sót" (giả định minh họa)
p_lost = np.array([0.50, 0.15, 0.05, 0.10])                          # xác suất mất máy bay nếu trúng vùng: động cơ, thân, cánh, đuôi
hit = rw.integers(0, 4, 3000); survive = rw.random(3000) >= p_lost[hit]
obs = np.bincount(hit[survive], minlength=4)
print(np.bincount(hit, minlength=4), obs, (obs/obs.sum()*100).round(1))
print("cherry:", round((m["2026-07"]/m["2026-01"]-1)*100,1), round((m["2026-11"]/m["2026-07"]-1)*100,1), round((m["2026-11"]/m["2026-01"]-1)*100,1))
```

Kết quả chạy (rút gọn) được dùng xuyên suốt tài liệu: dữ liệu POS sau làm sạch có $n=22.224$, trung bình 60.359đ, trung vị 57.000đ; CRM giả lập 800 khách/3.689 đơn.

#### 2.10.2. SQL cơ bản (chạy thử bằng SQLite sau khi nạp bảng `orders(order_id, date, branch, channel, customer_id, amount)` đã làm sạch)

```sql
-- Doanh thu theo tháng + MoM (cửa sổ LAG)
WITH m AS (
  SELECT substr(date,1,7) AS ym, SUM(amount) AS rev
  FROM orders GROUP BY 1)
SELECT ym, rev, ROUND(100.0*(rev - LAG(rev) OVER (ORDER BY ym)) / LAG(rev) OVER (ORDER BY ym), 1) AS mom_pct,
       SUM(rev) OVER (ORDER BY ym) AS running_total
FROM m ORDER BY ym;

-- Giá trị đơn trung bình theo kênh, loại dòng lỗi (WHERE)
SELECT channel, COUNT(*) AS n_orders, ROUND(AVG(amount)) AS avg_amount, SUM(amount) AS rev
FROM orders WHERE amount > 0 AND amount < 10000000 GROUP BY channel;

-- Pareto: tỷ trọng lũy kế theo khách
WITH c AS (SELECT customer_id, SUM(amount) AS m FROM orders WHERE customer_id <> 0 GROUP BY 1)
SELECT customer_id, m, ROUND(1.0*SUM(m) OVER (ORDER BY m DESC) / SUM(m) OVER (), 3) AS cum_share
FROM c ORDER BY m DESC;
```

Cú pháp cửa sổ (`LAG`, `SUM() OVER`) chạy được trong SQLite ≥ 3.25 và các CSDL chính (PostgreSQL, MySQL 8, SQL Server, BigQuery). Câu lệnh chạy thử trên SQLite trong phiên soạn; khi dùng với CSDL khác cần kiểm tra hàm ngày/chuỗi.

#### 2.10.3. Excel/Google Sheets (chưa chạy thử trong phiên soạn, cần kiểm tra khi dùng)

| Việc | Công thức | Ghi chú |
|---|---|---|
| Tổng theo điều kiện | `=SUMIFS(D:D, B:B, "Q1", C:C, "grab")` | Cột D = tiền |
| Trung bình/Trung vị | `=AVERAGE(D:D)`, `=MEDIAN(D:D)` | Báo cáo cả hai |
| Độ lệch chuẩn mẫu | `=STDEV.S(D:D)` | Sheets: `STDEV` |
| Tứ phân vị | `=QUARTILE.INC(D:D, 1)` | Q3 tương tự với 3 |
| Phân vị | `=PERCENTILE.INC(D:D, 0.95)` | |
| CV | `=STDEV.S(D:D)/AVERAGE(D:D)` | |
| MoM | `=C3/C2-1` | Định dạng % |
| CAGR | `=(B5/B2)^(1/3)-1` | 3 năm giữa B2 và B5 |
| Lũy kế | `=SUM($C$2:C2)` | Kéo xuống |
| Loại trùng | Data → Remove Duplicates (chọn cột Mã đơn) | Giữ bản gốc ở sheet khác |
| Pivot | Insert → PivotTable; kéo chiều vào Rows/Columns, số đo vào Values | |

### 2.11. Những sai lầm kinh điển (và cách phòng)

#### 2.11.1. Trung bình lừa dối

Chủ quán trả lương 9 nhân viên 10 triệu và bản thân nhận 100 triệu: lương "trung bình" 19 triệu, trung vị 10 triệu. Không ai trong số 10 người nhận 19 triệu. Với dữ liệu giả lập: số lần mua trung bình 4,61 nhưng trung vị 2; chi tiêu trung bình 270.500đ nhưng trung vị 128.000đ. **Phòng**: luôn xem trung vị, phân vị và biểu đồ phân phối; báo cáo "trung bình" kèm cỡ mẫu.

#### 2.11.2. Nghịch lý Simpson

Xu hướng ở từng nhóm đảo chiều khi gộp nhóm, do **tỷ lệ phân bổ** giữa các nhóm khác nhau (biến gây nhiễu). Ví dụ tự thiết kế (giả định minh họa): hai mẫu quảng cáo X, Y; chuyển đổi từ lượt truy cập thành đơn:

| Nhóm khách | X: mua/truy cập | X (%) | Y: mua/truy cập | Y (%) |
|---|---|---:|---|---:|
| Khách mới | 40/400 | 10,0 | 90/800 | 11,25 |
| Khách cũ | 180/600 | 30,0 | 66/200 | 33,0 |
| **Gộp** | **220/1000** | **22,0** | **156/1000** | **15,6** |

Y thắng ở **cả hai** nhóm nhưng X thắng khi gộp, vì X được hiển thị cho nhiều khách cũ (vốn dễ mua). Kết luận nên theo **phân tầng** (nếu biết biến nhiễu) và cần thiết kế thí nghiệm ngẫu nhiên (`08`), diễn giải nhân quả ở `02`/`06`.

#### 2.11.3. Thiên lệch sống sót (survivorship bias)

Chỉ phân tích những gì còn lại (khách còn mua, cửa hàng còn mở) khiến bỏ qua nguyên nhân khiến phần còn lại biến mất. Xem mục 3.1. **Phòng**: luôn hỏi "ai/cái gì đã biến mất khỏi tập dữ liệu?".

#### 2.11.4. Cherry-picking (chọn kỳ có lợi)

Với dữ liệu giả lập: từ tháng 1 đến tháng 7/2026 doanh thu tăng 50,5%; từ tháng 7 đến tháng 11 giảm 26,7%; cả giai đoạn tháng 1-11 chỉ tăng 10,3%. Ai chọn mốc nào sẽ kể được câu chuyện mình muốn. **Phòng**: nêu quy tắc chọn kỳ **trước** khi xem số; báo cáo cả YoY (loại mùa vụ) lẫn xu hướng dài.

#### 2.11.5. Bốn bẫy phụ

| Bẫy | Biểu hiện | Phòng |
|---|---|---|
| Kỳ chưa trọn | WoW -66,9% do tuần cuối chỉ có 2 ngày | Loại kỳ chưa đủ/so MTD với MTD |
| Tương quan ≠ nhân quả | "Chạy Ads nhiều → doanh thu tăng" (cùng do mùa cao điểm) | Sang `02`, `06`, `08` |
| Mẫu nhỏ | Cohort 12 khách retention 50% | Ghi cỡ mẫu; đừng đọc % trên n nhỏ |
| Đổi định nghĩa giữa chừng | "Khách active" từ 30 ngày thành 60 ngày | Ghi phiên bản định nghĩa |

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Abraham Wald và "những chiếc máy bay trở về" (Thế chiến II)

#### Bối cảnh
Trong Thế chiến II, quân đội Mỹ muốn gia cố giáp cho máy bay ném bom nhưng giáp thêm làm tăng trọng lượng, nên chỉ gia cố được vài vùng. Một nhóm phân tích thống kê ở Đại học Columbia (Statistical Research Group) đã làm việc với dữ liệu vết đạn trên các máy bay trở về căn cứ; nhà thống kê Abraham Wald được ghi nhận là người đưa ra lập luận then chốt. Chi tiết lịch sử (số liệu cụ thể, thứ tự sự kiện) cần đối chiếu nguồn học thuật (thường được dẫn qua Mangel & Samaniego, 1984); phần dưới đây dùng **mô phỏng giả định minh họa** để tái hiện logic chứ không phải số liệu lịch sử.

#### Dữ liệu (mô phỏng, seed 1943)
Giả định 3.000 phát đạn trúng ngẫu nhiên đều 4 vùng (mỗi vùng khoảng 25%). Xác suất máy bay **không về được** nếu trúng: động cơ 50%, thân 15%, cánh 5%, đuôi 10%.

#### Từng bước phân tích
1. **Quan sát tưởng như hiển nhiên**: nhìn máy bay về căn cứ → vết đạn nhiều ở thân/cánh/đuôi, ít ở động cơ.
2. **Hỏi ngược**: dữ liệu này đến từ đâu? Chỉ từ máy bay **sống sót**.
3. **Đối chiếu mô phỏng**: tổng số phát trúng thực tế [718 | 742 | 813 | 727] (động cơ | thân | cánh | đuôi); số còn lại ở máy bay về [359 | 628 | 756 | 648]; tỷ trọng quan sát **15,0% | 26,3% | 31,6% | 27,1%** dù thật ra bốn vùng bị bắn gần như đều nhau.
4. **Kết luận**: vùng *ít vết đạn* ở máy bay trở về chính là vùng **chí tử**: máy bay trúng ở đó không về được nên không có mặt trong dữ liệu.

#### Diễn giải kinh doanh
Wald khuyến nghị gia cố vùng **ít** vết đạn trên máy bay về. Tương tự, nếu một quán chỉ phân tích khảo sát của khách **còn ghé quán**, họ sẽ không nghe được lý do khách **đã bỏ đi**: những lý do chí tử nhất.

#### Bài học / hành động
- Trong phân tích khách hàng: luôn kèm nhóm đã rời (Lost/At risk) trong tập dữ liệu, khảo sát "vì sao ngừng mua".
- Nhà đầu tư nhìn "công ty thành công" bỏ qua thất bại tương tự; nhân viên chỉ phỏng vấn người còn ở lại.

### 3.2. Case study thất bại: Đại học California, Berkeley 1973 - số gộp gợi ý phân biệt đối xử

#### Bối cảnh
Năm 1973, trường tuyển sinh sau đại học nhận khoảng 12.763 hồ sơ (8.442 nam, 4.321 nữ). Tỷ lệ nhận: nam khoảng 44% (3.738 người), nữ khoảng 35% (1.494 người), và con số gộp này gợi ý thiên lệch chống nữ. Bickel, Hammel và O'Connell phân tích lại theo từng khoa, công bố trên tạp chí *Science* (1975, tập 187, tr. 398-404). Số liệu trên lấy từ kết quả tra cứu ngày 22/12/2026 (thứ cấp); cần đối chiếu bài gốc.

#### Dữ liệu và phát hiện
Khi tách theo khoa, **phần lớn khoa có tỷ lệ nhận nữ không thấp hơn, thậm chí cao hơn nam**. Chênh lệch gộp xuất hiện vì nữ nộp nhiều hơn vào các khoa cạnh tranh gay gắt (tỷ lệ nhận thấp), còn nam nộp nhiều hơn vào khoa dễ vào hơn. Phân tích điều chỉnh cho thấy thiên lệch nhỏ nhưng có ý nghĩa thống kê **nghiêng về phía nữ**.

#### Từng bước (tái hiện bằng số tự thiết kế, mục 2.11.2)
1. Gộp: X 22,0% > Y 15,6% → "X tốt hơn".
2. Phân tầng: Y > X ở cả khách mới (11,25% vs 10,0%) lẫn khách cũ (33,0% vs 30,0%).
3. Cơ chế: tỷ lệ nhóm trong mẫu khác nhau (X: 60% khách cũ; Y: 20% khách cũ).
4. Kết luận đúng: so sánh phải **cùng cơ cấu**.

#### Diễn giải & bài học
Điều "thất bại" ở đây là cách đọc số gộp: số đúng, kết luận sai. Trong kinh doanh, so sánh **chi nhánh** (khác cơ cấu khách), **kênh bán** (Grab khác tại quán), **nhân viên** (ca đông/ca vắng) mà không phân tầng sẽ đổ lỗi hoặc khen thưởng sai người. Hành động: trước khi kết luận "A tốt hơn B", hỏi "A và B có cùng cơ cấu khách/mặt hàng/thời điểm không?". Nguyên nhân sâu hơn thuộc `02-diagnostic-analytics.md`.

### 3.3. Case study SME Việt Nam (giả định minh họa): "Cà phê Nhà Mình" - 3 quầy cà phê mang đi tại TP.HCM

#### Bối cảnh
Chuỗi 3 quầy nhỏ (Q1, Q7, Thủ Đức) hoạt động từ tháng 1/2025, bán tại quán, mang về và qua Grab. Chủ quán, anh Nam (tên giả định), có hai bảng xuất từ POS: giao dịch 2 năm và danh sách 800 khách có số điện thoại. Câu hỏi: **(1)** số liệu có đáng tin không; **(2)** doanh thu thực sự tăng bao nhiêu; **(3)** kênh/chi nhánh nào quan trọng; **(4)** khách quen đang ra sao. Dữ liệu sinh ở khối A (seed 2026) và D (seed 7).

#### Bước 1 - Kiểm tra và làm sạch dữ liệu

| Kiểm tra | Kết quả | Xử lý |
|---|---|---|
| Số dòng thô | 22.332 | |
| Trùng theo mã đơn | 40 | Loại → 22.292 |
| Thiếu tiền (sau khi loại trùng) | 53 | Loại khỏi phép tính tiền |
| Số tiền âm hoặc ≥ 10 triệu (hoàn/gõ nhầm) | 15 | Loại; đơn hoàn xử lý ở báo cáo riêng |
| Còn lại để phân tích | **22.224** | |

Tác động của làm sạch lên giá trị đơn trung bình: **trước 75.943đ → sau 60.359đ** (chênh +15.584đ chỉ do 6 đơn gõ nhầm 58 triệu). Trung vị gần như không đổi (57.000đ), bằng chứng trung vị bền hơn trung bình. Nếu dùng số thô, anh Nam sẽ tin giá trị đơn cao hơn thực tế 26%.

#### Bước 2 - Thống kê mô tả giá trị đơn (sau làm sạch)

| Chỉ số | Giá trị | Diễn giải |
|---|---:|---|
| Trung bình | 60.359đ | |
| Trung vị | 57.000đ | Nửa số đơn dưới 57.000đ |
| Mốt | 48.000đ | Mức giá hay gặp nhất (làm tròn nghìn đồng) |
| Độ lệch chuẩn | 22.513đ | |
| CV | $22.513/60.359=37{,}3\%$ | Phân tán trung bình-cao |
| Q1 / Q3 / IQR | 44.000 / 72.000 / 28.000đ | |
| P5 / P95 / P99 | 31.000 / 102.000 / 131.000đ | |
| Độ lệch / độ nhọn dư | 1,13 / 2,24 | Lệch phải, đuôi dày |
| Rào Tukey trên | $72.000+1{,}5\times28.000=114.000$đ | 591 đơn (2,7%) vượt rào |
| $|z|>3$ | 272 đơn | Ít hơn Tukey vì $s$ bị đuôi phải kéo lớn |

Diễn giải: trung bình (60,4k) > trung vị (57k), đuôi phải dài; 591 đơn "ngoại lai" theo Tukey không phải lỗi mà là đơn nhóm/bàn đông (giữ lại, theo dõi riêng). Đáng chú ý độ lệch của $\ln$(số tiền) gần 0, nên nếu cần mô hình hóa, dùng thang log.

Theo kênh:

| Kênh | Số đơn | Trung bình | Trung vị | Doanh thu (triệu đ) | Tỷ trọng |
|---|---:|---:|---:|---:|---:|
| Tại quán | 11.129 | 61.464 | 58.000 | 684,0 | 51,0% |
| Mang về | 6.663 | 51.833 | 49.000 | 345,4 | 25,7% |
| Grab | 4.432 | 70.405 | 67.000 | 312,0 | 23,3% |

Tổng $=1.341{,}4$ triệu đồng. Grab có giá trị đơn **cao nhất** nhưng chưa tính phí sàn (nằm ngoài dữ liệu này): đây là câu hỏi cho chẩn đoán lợi nhuận ở `02`/`04`. Doanh thu theo chi nhánh: Q1 45,4%, Q7 33,0%, Thủ Đức 21,6%.

#### Bước 3 - So sánh kỳ

Doanh thu tháng (triệu đồng), 2026:

| Tháng | Doanh thu | MoM % | TBT 3 tháng | Lũy kế 2026 |
|---|---:|---:|---:|---:|
| 1 | 51,2 | 12,1 | 47,3 | 51,2 |
| 2 | 51,5 | 0,7 | 49,5 | 102,7 |
| 3 | 59,4 | 15,1 | 54,0 | 162,1 |
| 4 | 66,5 | 12,0 | 59,1 | 228,6 |
| 5 | 71,5 | 7,5 | 65,8 | 300,1 |
| 6 | 72,5 | 1,4 | 70,2 | 372,5 |
| 7 | 77,0 | 6,2 | 73,7 | 449,5 |
| 8 | 71,9 | -6,7 | 73,8 | 521,4 |
| 9 | 64,9 | -9,8 | 71,2 | 586,3 |
| 10 | 61,3 | -5,5 | 66,0 | 647,6 |
| 11 | 56,5 | -7,9 | 60,9 | 704,1 |

(Lũy kế = tổng từ tháng 1/2026; khác cột `cum` của khối C vốn cộng từ 1/2025.)

- **YoY (tháng 1-11)**: 563,4 → 704,1 triệu: $\dfrac{704{,}1}{563{,}4}-1=+25{,}0\%$. YoY từng tháng dao động từ 14,2% (tháng 5) đến 42,9% (tháng 2); tháng 10 là 16,4%, tháng 11 là 25,2%.
- **MoM** bốn tháng liên tiếp âm (8-11/2026), nhưng đây là hiệu ứng **mùa vụ** (tháng 11 thấp so xu hướng, hệ số mùa ≈ 0,81 ở năm trước), nên chưa thể kết luận kinh doanh xấu đi: YoY vẫn +25,2% tháng 11.
- **Bẫy kỳ chưa trọn**: tuần kết thúc 20/12 chỉ có hai ngày dữ liệu (4,4 triệu), WoW $-66{,}9\%$ là báo động giả; tháng 12/2026 (28,3 triệu đến 15/12) cũng chưa so được với cả tháng 12/2025.
- **Hiệu ứng thứ trong tuần**: T7-CN có số đơn/ngày cao hơn ~25% so ngày thường (36,2-36,6 vs ~29).

**Cherry-picking**: chủ quán muốn kể "tăng 50%" thì chọn tháng 1→7; muốn xin giảm tiền thuê thì chọn tháng 7→11 ("giảm 26,7%"). Báo cáo trung thực nêu YoY +25,0% và cả đà giảm theo mùa.

#### Bước 4 - Khách hàng: Pareto, RFM, cohort (800 khách, 3.689 đơn)

*Trung bình lừa dối*: số lần mua trung bình 4,61 nhưng trung vị 2; chi tiêu trung bình 270.500đ, trung vị 128.000đ. Một khách "điển hình" mua 2 lần, không phải 4-5 lần.

*Pareto*: top 10% khách đóng góp 43,8% doanh thu, top 20% đóng góp 62,5%, top 50% đóng góp 87,3%; cần 301/800 khách (37,6%) để đạt 80% doanh thu; Gini 0,58. Phân hạng ABC theo ngưỡng 70%/90%: A 208 khách, B 243, C 349. Kết luận: **không đúng "80/20"**; tập trung ở mức 20/62 vừa phải, nên chương trình VIP nên dành cho khoảng 200 khách hạng A chứ không phải vài chục.

*RFM* (ngày tham chiếu 15/12/2026):

| Phân khúc | Số khách | % khách | Doanh thu (triệu) | % doanh thu | R TB (ngày) | F TB |
|---|---:|---:|---:|---:|---:|---:|
| Champions | 143 | 17,9 | 84,3 | 38,9 | 71,9 | 9,9 |
| Loyal | 161 | 20,1 | 52,1 | 24,1 | 196,6 | 5,6 |
| At risk | 110 | 13,8 | 50,4 | 23,3 | 481,8 | 7,9 |
| Need attention | 133 | 16,6 | 13,3 | 6,2 | 387,1 | 1,7 |
| Lost | 144 | 18,0 | 9,2 | 4,2 | 532,6 | 1,1 |
| New/Promising | 109 | 13,6 | 7,0 | 3,3 | 96,5 | 1,1 |

Diễn giải: Champions (18% khách) mang gần 39% doanh thu. **At risk** là nhóm đáng lo nhất: từng mua nhiều (F TB 7,9) nhưng đã ~482 ngày không quay lại, nhưng vẫn chiếm 23,3% doanh thu lịch sử. Lưu ý R trung bình lớn do dữ liệu giả lập có khách rời đi từ rất sớm; ngưỡng "nguy cơ" nên chọn theo chu kỳ mua thật của quán.

*Cohort* (retention theo tháng, theo quý bắt đầu):

| Cohort | Quy mô | +1 | +2 | +3 | +4 | +5 | +6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025Q1 | 92 | 45% | 35% | 25% | 17% | 11% | 12% |
| 2025Q2 | 114 | 39% | 36% | 26% | 22% | 15% | 15% |
| 2025Q3 | 99 | 41% | 27% | 17% | 11% | 9% | 7% |
| 2025Q4 | 96 | 35% | 35% | 27% | 20% | 17% | 9% |
| 2026Q1 | 95 | 42% | 31% | 23% | 18% | 15% | 14% |
| 2026Q2 | 108 | 42% | 28% | 16% | 16% | 7% | 8% |

Đọc theo hàng: khoảng 35-45% khách quay lại trong tháng kế tiếp, giảm còn khoảng 10-15% sau 5-6 tháng. Đọc theo cột: cohort 2025Q3 và 2026Q2 có đường cong thấp hơn một chút ở tháng +3 (17%, 16% so với 25-27%), nhưng mỗi nhóm chỉ ~100 khách nên chênh vài điểm % có thể chỉ là nhiễu (chưa kiểm định; xem `06`). Mô tả chưa đủ để nói nhóm nào "tệ thật".

#### Bước 5 - Diễn giải kinh doanh và hành động

1. **Doanh thu**: tăng ~25% YoY (tháng 1-11), mức giảm MoM cuối năm chủ yếu do mùa vụ; không cần hoảng, nhưng cần xác minh bằng chẩn đoán (`02`).
2. **Kênh**: Tại quán chiếm hơn nửa doanh thu; Grab đơn lớn nhưng cần tính phí sàn trước khi kết luận lợi nhuận.
3. **Khách**: 110 khách "At risk" đã đóng góp 50,4 triệu: ưu tiên chiến dịch kéo lại; New/Promising (109) cần voucher lần 2.
4. **Dữ liệu**: đặt quy trình tự động loại trùng/chặn nhập số tiền >5 triệu; báo cáo luôn ghi số dòng loại.
5. **Chuyển giao**: câu hỏi "vì sao At risk bỏ đi?" → `02`; "ai sẽ rời trong 30 ngày tới?" → `03`.

#### Bài học
Phân tích mô tả đúng cách tốn ít công cụ nhưng đòi hỏi kỷ luật: **làm sạch trước, nhìn trung vị cùng trung bình, so cùng kỳ cùng độ dài, phân tầng trước khi kết luận**. Mọi con số trong case này tái lập được bằng khối mã A-E.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình triển khai 4 giai đoạn

| Giai đoạn | Việc làm | Công cụ | Thời gian |
|---|---|---|---|
| 1. Nền tảng (tuần 1-2) | Định nghĩa 5-7 chỉ số (doanh thu ròng, số đơn, giá trị đơn, khách mới/quay lại, tỷ lệ hoàn); xuất POS về Sheets | POS + Google Sheets | 1-2 tuần |
| 2. Sạch & ổn định (tháng 1) | Quy trình làm sạch (trùng, thiếu, nhãn), bảng log | Sheets/Excel, Python (tùy chọn) | 2-4 tuần |
| 3. Báo cáo định kỳ (tháng 2-3) | Báo cáo tuần/tháng một trang, YoY/MoM, Pareto, RFM | Pivot, Looker Studio/Power BI | 4-8 tuần |
| 4. Chuyên sâu (quý 2) | Cohort, mùa vụ, tự động hóa | SQL/Python/BI | liên tục |

### 4.2. Các sai lầm thường gặp của SME

1. Bỏ qua định nghĩa: mỗi người hiểu "doanh thu" một kiểu (gộp VAT, hoàn).
2. Chỉ nhìn tổng, không nhìn phân phối.
3. So sánh mốc tùy ý (cherry-picking), nhất là khi xin vốn hoặc đàm phán thuê mặt bằng.
4. Làm báo cáo quá nhiều chỉ số: nhìn không ra quyết định (xem `09`).
5. Không lưu lịch sử: xóa đơn cũ làm hỏng YoY.
6. Dựa hoàn toàn số báo cáo của Meta Ads/Grab mà không đối soát với POS.

### 4.3. Dữ liệu cá nhân khi phân tích khách hàng

RFM, cohort và CRM xử lý họ tên, số điện thoại, lịch sử mua - là dữ liệu cá nhân. Theo thông tin dự án (xem `9-business-law-and-ethics/07-data-privacy.md`), khung pháp lý hiện hành gồm Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP thay thế Nghị định 13/2023/NĐ-CP; **cần đối chiếu văn bản hiện hành** trước khi áp dụng. Thực hành an toàn cho SME: (1) chỉ thu thập dữ liệu cần thiết và nêu mục đích; (2) có căn cứ pháp lý phù hợp (đồng ý hoặc cơ sở khác theo luật); (3) tách/giả danh hóa mã khách khi phân tích, dùng mã nội bộ thay vì SĐT trong báo cáo chung; (4) phân quyền tệp Sheets; (5) xóa hoặc ẩn danh khi hết mục đích; (6) khi dùng công cụ nước ngoài (Meta, Google), kiểm tra điều khoản xử lý dữ liệu. Dữ liệu giả lập trong tài liệu này không chứa dữ liệu cá nhân thật.

### 4.4. Bộ chỉ số mô tả tối thiểu cho SME F&B

| Nhóm | Chỉ số | Công thức | Tần suất |
|---|---|---|---|
| Doanh thu | Doanh thu ròng; YoY | Bán - hoàn - giảm giá | Ngày/tháng |
| Đơn | Số đơn; giá trị đơn (TB & trung vị) | | Ngày |
| Cơ cấu | % theo kênh/chi nhánh/nhóm món | | Tuần |
| Khách | Khách mới, khách quay lại, retention tháng 1 | | Tháng |
| Chất lượng dữ liệu | % đơn trùng, % thiếu tiền, số dòng loại | | Tháng |

---

## V. Tools & Templates

### 5.1. Công cụ và chi phí (tra ngày 22/12/2026; giá có thể thay đổi, kiểm tra trang chính thức)

| Công cụ | Dùng cho | Giá tham khảo | Nguồn / ghi chú |
|---|---|---|---|
| Google Sheets / Excel | Tổng hợp, pivot, làm sạch nhỏ | Sheets có bản miễn phí; Excel nằm trong gói Microsoft 365 | Giá Microsoft 365 chưa tra, tham khảo, có thể thay đổi |
| Looker Studio | Báo cáo/dashboard kéo-thả từ Sheets, GA4, Ads | Bản chuẩn miễn phí (chưa tra lại); Pro khoảng 9 USD/người/tháng (theo các nguồn thứ cấp, tính theo dự án Google Cloud) | Cần đối chiếu trang Google Cloud |
| Power BI | BI, mô hình dữ liệu, DAX | Pro 14 USD/người/tháng (thanh toán năm; tăng từ 10 USD từ 1/4/2025); Premium Per User 24 USD | Trang giá Microsoft Power BI (tra 22/12/2026); Power BI Desktop để tạo báo cáo là bản miễn phí (theo trang sản phẩm; cần đối chiếu) |
| Tableau Cloud | BI chuyên sâu | Gói Standard khoảng: Creator 75, Explorer 42, Viewer 15 USD/người/tháng (thanh toán năm); Enterprise: 115/70/35 USD | Trang giá Tableau; mỗi triển khai cần ít nhất 1 Creator; giá vùng có thể khác |
| Metabase Cloud (Starter) | BI tự phục vụ trên CSDL/SQL | 100 USD/tháng cho 5 người dùng, thêm 6 USD/người/tháng | Trang giá Metabase; bản mã nguồn mở tự lưu trữ có chi phí hạ tầng riêng |
| Python (pandas, numpy) | Làm sạch, tự động hóa, mô phỏng | Miễn phí | Mã trong file này |
| SQL (SQLite/PostgreSQL/BigQuery) | Truy vấn dữ liệu lớn | SQLite miễn phí | Mã mục 2.10.2 |

Chi phí tham khảo cho SME 5 người dùng: Looker Studio miễn phí; Metabase Starter khoảng 100 USD/tháng; Power BI Pro khoảng 70 USD/tháng (5 × 14 USD); Tableau Standard tối thiểu 1 Creator + 4 Viewer khoảng 135 USD/tháng (75 + 4×15) theo bảng giá niêm yết. Bài toán tiền tệ/thuế VAT tại VN chưa được tính; tỷ giá theo thời điểm.

### 5.2. Template làm sạch & nhật ký dữ liệu

| Ngày | Nguồn | Dòng thô | Trùng loại | Thiếu loại | Ngoài ngưỡng loại | Dòng còn | Người phụ trách |
|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-15 | POS | 22.332 | 40 | 53 | 15 | 22.224 | |

### 5.3. Template báo cáo mô tả một trang

1. Tiêu đề kết luận (một câu).
2. 4 KPI: giá trị, so MoM, so YoY.
3. Biểu đồ xu hướng + TBT3.
4. Bảng cơ cấu theo kênh/chi nhánh.
5. Phân khúc khách RFM và hành động.
6. Ghi chú dữ liệu: kỳ, phạm vi, dòng loại, định nghĩa.

### 5.4. Bảng quyết định chọn thước đo

| Dữ liệu | Báo cáo trung tâm | Báo cáo phân tán |
|---|---|---|
| Đối xứng, không ngoại lai | Trung bình | SD, CV |
| Lệch phải (tiền, số lần mua) | Trung vị + trung bình | IQR, phân vị |
| Danh mục (món, kênh) | Mốt, tỷ trọng | Pareto |
| Chuỗi thời gian có mùa | YoY, TBT | Chỉ số mùa |

---

## VI. Bài tập thực hành

### Bài 1 - Thống kê mô tả
Doanh thu ngày (triệu đồng) của một quầy trong 8 ngày: 20, 22, 25, 25, 28, 30, 35, 120. Tính trung bình, trung vị, SD mẫu, CV, Q1, Q3, rào Tukey; ngày nào là ngoại lai? Bỏ ngày 120 thì kết quả đổi thế nào? Ngày 120 có nên bị loại không?

**Đáp án (đã tính bằng mã)**: Trung bình 38,1; trung vị 26,5; SD 33,4; CV 87,6%; Q1 = 24,25; Q3 = 31,25; IQR = 7; rào trên $31{,}25+1{,}5\times7=41{,}75$ → ngày 120 là ngoại lai. Bỏ 120: trung bình 26,4; trung vị 25; SD 5,06; CV 19,2%. Không nên tự động loại: kiểm tra xem 120 là lỗi nhập, ngày lễ/đặt tiệc thật, hay đơn bất thường; nếu thật thì báo cáo riêng.

### Bài 2 - So sánh kỳ
Doanh thu tháng 11/2025 là 45,101 triệu; tháng 10/2026 là 61,319 triệu; tháng 11/2026 là 56,454 triệu. Tính YoY tháng 11/2026 và MoM tháng 11/2026. Nhận xét.

**Đáp án**: YoY $=56{,}454/45{,}101-1=+25{,}2\%$; MoM $=56{,}454/61{,}319-1=-7{,}9\%$. Giảm so với tháng trước nhưng vẫn tăng mạnh so cùng kỳ: giảm do mùa vụ chứ không hẳn suy yếu.

### Bài 3 - CAGR
Doanh thu chi nhánh tăng từ 300 triệu (2022) lên 456 triệu (2026). Tính CAGR; nếu giữ tốc độ đó, ước tính doanh thu 2028.

**Đáp án**: CAGR $=(456/300)^{1/4}-1=11{,}04\%$; 2028: $456\times1{,}1104^2\approx562{,}2$ triệu (chỉ là phép ngoại suy, chưa phải dự báo; xem `03`). Giải thích thêm vì sao 50% rồi -33,3% cho CAGR 0%.

### Bài 4 - ABC
5 sản phẩm có doanh thu (triệu): 500, 250, 120, 80, 50. Tính tỷ trọng lũy kế; phân hạng với ngưỡng A đến 70%, B đến 90%, C còn lại (đưa vào hạng khi lũy kế đạt/vượt ngưỡng).

**Đáp án**: lũy kế 50%, 75%, 87%, 95%, 100%. SP1 và SP2: hạng A (đạt/vượt 70% ở SP2), SP3: hạng B (87% ≤ 90%), SP4 và SP5: hạng C. Lưu ý: với số mục nhỏ, ranh giới ABC nhạy với quy ước.

### Bài 5 - Nghịch lý Simpson
Mẫu X: khách mới 40/400, khách cũ 180/600. Mẫu Y: khách mới 90/800, khách cũ 66/200. Mẫu nào tốt hơn? Quyết định chọn mẫu nào để chạy tiếp?

**Đáp án**: Y thắng ở cả hai nhóm (11,25% > 10%; 33% > 30%) nhưng X thắng gộp (22% vs 15,6%) vì X phục vụ nhiều khách cũ hơn. Nên so theo nhóm (hoặc chạy A/B ngẫu nhiên, `08`); chọn Y nếu mục tiêu là kéo khách ở mọi phân khúc, đồng thời kiểm tra cỡ mẫu/ý nghĩa thống kê (`06`).

### Bài 6 - Cohort
Cohort tháng 1 có 120 khách; tháng +1 có 30 khách mua lại, tháng +2 có 21 khách. Tính retention từng tháng. Nếu nhóm 2025Q3 ở bảng 3.3 retention +3 là 17% so với 25% của 2025Q1, có kết luận "chất lượng khách giảm" không?

**Đáp án**: $30/120=25\%$; $21/120=17{,}5\%$. Chưa kết luận: mỗi nhóm khoảng 100 khách nên 8 điểm % có thể do nhiễu; cần kiểm định (`06`) hoặc theo dõi thêm vài cohort, và tìm nguyên nhân (`02`).

### Bài 7 - Thiên lệch sống sót
Một chủ quán chỉ khảo sát khách đang ở quán và thấy 92% hài lòng, nên kết luận "dịch vụ tốt". Chỉ ra sai sót và đề xuất cải thiện.

**Đáp án**: mẫu chỉ gồm người đang ở quán; thiếu khách đã bỏ đi (nhóm Lost/At risk). Cải thiện: khảo sát/phỏng vấn nhóm At risk/Lost (với sự đồng ý, theo luật dữ liệu cá nhân), so sánh mức hài lòng giữa các nhóm RFM.

---

## PHỤ LỤC: CHECKLIST PHÂN TÍCH MÔ TẢ TỔNG HỢP

**Trước khi phân tích**
- □ Đã định nghĩa rõ từng chỉ số (doanh thu ròng/gộp, đơn hoàn, thuế)?
- □ Đã giữ bảng thô và ghi log làm sạch (dòng thô → dòng sạch)?
- □ Dữ liệu có đủ kỳ không (loại tuần/tháng chưa trọn)?

**Làm sạch**
- □ Loại trùng theo khóa nghiệp vụ (mã đơn)?
- □ Báo cáo số/tỷ lệ dòng thiếu; chọn cách xử lý có lý do?
- □ Ngoại lai: phân loại lỗi / hiếm nhưng thật / khác bản chất?
- □ Nhãn và định dạng nhất quán?

**Mô tả**
- □ Báo cáo cả trung bình và trung vị; xem phân phối bằng biểu đồ?
- □ Có SD/CV/IQR và cỡ mẫu?
- □ Tổng hợp đúng (không trung bình của trung bình, không cộng tỷ lệ)?
- □ So sánh cùng kỳ cùng độ dài (YoY, MTD); ghi mốc so sánh?
- □ Có CAGR (không dùng trung bình cộng tốc độ tăng)?

**Phân nhóm & khách hàng**
- □ Pareto/ABC tính thật, không giả định 80/20?
- □ RFM với ngưỡng phù hợp chu kỳ mua; mỗi phân khúc có hành động?
- □ Cohort và retention theo hàng/cột; ghi cỡ mẫu?
- □ Dữ liệu cá nhân: có căn cứ, giả danh hóa, phân quyền (đối chiếu luật hiện hành)?

**Tránh bẫy**
- □ Simpson: đã phân tầng theo biến gây nhiễu?
- □ Survivorship: đã xét nhóm đã rời đi?
- □ Cherry-picking: quy tắc chọn kỳ đặt trước?
- □ Phân biệt mô tả với nguyên nhân (chuyển sang `02`)?

**Bảng công thức tổng hợp**

| Chỉ số | Công thức |
|---|---|
| Trung bình | $\bar x=\frac1n\sum x_i$ |
| Độ lệch chuẩn mẫu | $s=\sqrt{\frac{\sum (x_i-\bar x)^2}{n-1}}$ |
| Hệ số biến thiên | $CV=s/\bar x$ |
| IQR & rào Tukey | $IQR=Q_3-Q_1;\ [Q_1-1{,}5IQR,\ Q_3+1{,}5IQR]$ |
| Điểm z | $z=(x-\bar x)/s$ |
| Độ lệch | $g_1=\frac{\frac1n\sum(x_i-\bar x)^3}{s^3}$ |
| Độ nhọn dư | $g_2=\frac{\frac1n\sum(x_i-\bar x)^4}{s^4}-3$ |
| MoM / YoY | $X_t/X_{t-1}-1$ ; $X_t/X_{t-12}-1$ |
| CAGR | $(X_{cuoi}/X_{dau})^{1/n}-1$ |
| Trung bình trượt $k$ | $\frac1k\sum_{j=t-k+1}^{t}X_j$ |
| Chỉ số mùa | $S_t\approx X_t/TBT_{2\times12}$ |
| Tỷ trọng lũy kế (Pareto) | $\sum_{j\le i}x_{(j)}/\sum x$ (sắp giảm dần) |
| Gini | $\frac{\sum(2i-n-1)x_{(i)}}{n\sum x}$ (sắp tăng dần) |
| Retention tháng $k$ | $\frac{\text{khách của cohort có mua tháng }k}{\text{quy mô cohort}}$ |

---

*Tài liệu tham khảo: Tukey, J. (1977), Exploratory Data Analysis; Anscombe, F. (1973), "Graphs in Statistical Analysis", The American Statistician; Simpson, E. H. (1951) và Blyth, C. R. (1972) về nghịch lý Simpson; Bickel, P., Hammel, E., O'Connell, J. (1975), "Sex Bias in Graduate Admissions", Science 187, 398-404 (số liệu thứ cấp, cần đối chiếu); Rubin, D. (1976) về cơ chế dữ liệu thiếu; Mangel, M., Samaniego, F. (1984), về công trình của Abraham Wald (cần đối chiếu); trang giá Microsoft Power BI, Tableau, Metabase, Google Looker Studio (tra 22/12/2026); Nghị định 70/2025/NĐ-CP, Nghị định 68/2026/NĐ-CP (qua nguồn thứ cấp, cần đối chiếu văn bản gốc); nội dung liên kết: 9-business-law-and-ethics/07-data-privacy.md.*
