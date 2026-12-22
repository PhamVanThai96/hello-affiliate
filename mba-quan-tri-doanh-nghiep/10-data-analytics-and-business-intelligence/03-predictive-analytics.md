# 03. Phân tích dự đoán (Predictive Analytics) - Từ "chuyện gì đã xảy ra" sang "chuyện gì có khả năng xảy ra", và quyết định gì từ đó

> **Mục tiêu**: Giúp người mới hiểu bản chất của phân tích dự đoán: định nghĩa đúng bài toán, tạo đặc trưng, chia dữ liệu theo thời gian để không tự lừa mình, dựng mô hình xác suất (logistic cho rời bỏ, chuyển đổi) và mô hình chuỗi thời gian (xu hướng, mùa vụ, Holt-Winters), đánh giá bằng đúng chỉ số, đặt khoảng bất định, chọn ngưỡng theo chi phí sai lầm, giám sát mô hình khi chạy thật, và dùng có đạo đức trên dữ liệu nhỏ của SME Việt Nam.

**Phân vai trong thư mục `10-data-analytics-and-business-intelligence`**: 01 mô tả (chuyện gì đã xảy ra) → 02 chẩn đoán (tại sao) → **03 dự đoán (file này)** → 04 đề xuất (nên làm gì, tối ưu/mô phỏng) → 05 trực quan hóa → 06 thống kê nền tảng (suy diễn, hồi quy, kiểm định) → 07 machine learning cơ bản → 08 A/B testing → 09 thiết kế dashboard KPI. File này **không chép lại**: lý thuyết dự báo nhu cầu cho vận hành (xem `../6-operations-management/07-forecasting.md`), ước lượng độ co giãn (xem `../8-ECONOMICS/02-elasticity.md`), công thức CLV (xem `../2-marketing-management/03-customer-life-time-value.md`), HR analytics (xem `../7-human-resource-management/06-hr-analytics.md`). Chi tiết hồi quy và kiểm định ở 06; thuật toán phân loại như cây quyết định, rừng ngẫu nhiên ở 07; thử nghiệm nhân quả ở 08. Ở đây tập trung vào **quy trình, đánh giá, quyết định và rủi ro** của việc dự đoán.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST PHÂN TÍCH DỰ ĐOÁN TỔNG HỢP](#phụ-lục-checklist-phân-tích-dự-đoán-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà phân tích dự đoán giải quyết

Chủ shop mẹ và bé có 3.000 khách trong hệ thống tích điểm. Mỗi tháng khoảng một phần ba trong số đó "biến mất" (không mua lại trong 60 ngày). Chủ shop có ngân sách tặng voucher 60.000 đồng/khách. Nếu tặng cho tất cả, tốn 180 triệu đồng và phần lớn voucher rơi vào người vốn sẽ quay lại. Nếu không tặng ai, mất những khách sắp đi. Câu hỏi thực sự không phải "tháng trước rời bỏ bao nhiêu người" (mô tả, file 01) hay "vì sao họ rời" (chẩn đoán, file 02), mà là:

> **Trong 3.000 người này, ai có khả năng rời bỏ cao nhất để tôi dành đúng nguồn lực cho họ trước khi sự việc xảy ra?**

Phân tích dự đoán là **dùng quy luật học từ dữ liệu quá khứ để ước tính giá trị hoặc xác suất của một điều chưa biết** (doanh số tuần sau, khách nào sẽ rời, hóa đơn nào sẽ thanh toán trễ, mặt hàng nào sẽ hết). Giá trị không nằm ở bản thân con số dự đoán, mà ở **quyết định được đổi vì con số đó**. Một mô hình đoán trúng 80% nhưng không ai dùng thì giá trị bằng 0.

### 1.2. Dự báo, dự đoán, giải thích: ba việc khác nhau

| Khái niệm | Câu hỏi | Ví dụ | Điều kiện then chốt |
|---|---|---|---|
| **Dự báo (Forecasting)** | Giá trị tương lai của một chuỗi theo thời gian là bao nhiêu? | Doanh số tuần 157-160 | Thứ tự thời gian quan trọng; không được "nhìn trộm" tương lai |
| **Dự đoán (Prediction)** | Với một đối tượng cụ thể, nhãn/giá trị chưa biết là gì? | Khách A có rời bỏ không? Lead B có mua không? | Dự đoán tại **thời điểm ra quyết định**, chỉ dùng thông tin có lúc đó |
| **Giải thích (Explanation/Causal)** | Nếu ta can thiệp, điều gì thay đổi? | Voucher có làm khách ở lại không? | Cần thiết kế thí nghiệm (file 08) hoặc suy luận nhân quả |

Sai lầm phổ biến nhất của người mới: lấy một mô hình **dự đoán** tốt rồi diễn giải như **nhân quả**. Ví dụ khách có khiếu nại thì hay rời bỏ; điều đó không có nghĩa xử lý khiếu nại nhanh hơn sẽ giữ được họ. Mô hình dự đoán chỉ nói ai có rủi ro; để biết can thiệp có hiệu quả không phải đo riêng (mục 2.10 dùng tham số hiệu quả giữ chân $s$ chính vì lý do đó).

```
 DỮ LIỆU        CÂU HỎI                      NHÓM PHÂN TÍCH
 ──────────────────────────────────────────────────────────────
 Quá khứ   →   Chuyện gì đã xảy ra?     →   01 Mô tả
 Quá khứ   →   Tại sao xảy ra?          →   02 Chẩn đoán
 Quá khứ   →   Chuyện gì SẼ xảy ra?     →   03 Dự đoán   ◄── file này
 Dự đoán   →   Nên làm gì?              →   04 Đề xuất
 Thí nghiệm →  Can thiệp có hiệu quả?   →   08 A/B testing
```

### 1.3. Nguồn gốc lý thuyết (và vì sao mỗi công cụ ra đời)

| Công cụ | Người / năm | Vấn đề gốc |
|---|---|---|
| Hồi quy (Regression) | Francis Galton (1880s), đặt tên từ hiện tượng "hồi quy về trung bình" của chiều cao | Chiều cao con cái so với cha mẹ |
| Hàm logistic | Pierre-François Verhulst (1838), mô hình tăng trưởng dân số | Tăng trưởng bị chặn trên |
| Logit và hồi quy logistic | Joseph Berkson (1944) đặt tên "logit"; D. R. Cox (1958) hệ thống hóa hồi quy cho chuỗi nhị phân | Dự đoán biến kết quả 0/1 (sống/chết, mua/không mua) |
| Làm mượt hàm mũ có xu hướng | Charles Holt (1957) | Dự báo tồn kho cho Văn phòng Nghiên cứu Hải quân Mỹ |
| Thêm mùa vụ (Holt-Winters) | Peter Winters (1960), sinh viên của Holt | Dự báo có chu kỳ mùa |
| Điểm Brier | Glenn Brier (1950), ngành khí tượng | Đánh giá lời dự báo xác suất mưa |
| Đường cong ROC / AUC | Lý thuyết phát hiện tín hiệu (radar thời Thế chiến II); Green và Swets (1966) hệ thống hóa | Phân biệt tín hiệu thật với nhiễu khi đổi ngưỡng |
| Hai văn hóa mô hình hóa | Leo Breiman (2001) | Phân biệt "mô hình để hiểu dữ liệu" và "mô hình để dự đoán chính xác" |

Cái chung của các công cụ này: chúng sinh ra từ một **quyết định cụ thể trong điều kiện bất định** (tồn kho, dự báo thời tiết, y tế), không phải từ sự yêu thích toán học. Khi áp dụng cho SME hãy luôn quay lại câu hỏi: quyết định nào sẽ khác đi?

### 1.4. Quy trình dự đoán 8 bước

```
 ┌─────────────────────────────────────────────────────────────────────┐
 │ 1. ĐỊNH NGHĨA BÀI TOÁN: ai/cái gì, dự đoán gì, lúc nào, để quyết gì │
 │ 2. THU THẬP & LÀM SẠCH: POS, hóa đơn điện tử, CRM, kế toán          │
 │ 3. TẠO ĐẶC TRƯNG: chỉ dùng thông tin có TẠI thời điểm dự đoán       │
 │ 4. CHIA DỮ LIỆU THEO THỜI GIAN: train / validation / test           │
 │ 5. DỰNG MÔ HÌNH ĐƠN GIẢN TRƯỚC (baseline → logistic/Holt-Winters)    │
 │ 6. ĐÁNH GIÁ: chỉ số đúng loại + calibration + khoảng bất định       │
 │ 7. CHỌN NGƯỠNG THEO CHI PHÍ SAI LẦM → tạo quyết định/hành động       │
 │ 8. TRIỂN KHAI & GIÁM SÁT: drift, hiệu năng, công bằng, định kỳ tái huấn luyện │
 └─────────────────────────────────────────────────────────────────────┘
        ▲                                                          │
        └─────────────── phản hồi: kết quả thật quay lại ───────────┘
```

Thứ tự quan trọng: nhiều dự án SME thất bại vì nhảy thẳng từ bước 2 sang "thử thuật toán" và bỏ bước 1 (không rõ để quyết gì) và bước 4 (đánh giá lạc quan giả tạo).

### 1.5. Phân loại bài toán dự đoán trong doanh nghiệp

| Loại | Đầu ra | Ví dụ SME | Mô hình khởi đầu | Chỉ số chính |
|---|---|---|---|---|
| Phân loại nhị phân | Xác suất 0-1 | Rời bỏ, mua lại, thanh toán trễ, lead chuyển đổi | Hồi quy logistic | AUC, precision/recall, lift, Brier |
| Hồi quy giá trị | Số liên tục | Giá trị đơn hàng, chi tiêu 90 ngày tới | Hồi quy tuyến tính | MAE, RMSE |
| Chuỗi thời gian | Giá trị theo thời gian | Doanh số tuần, lượng khách theo giờ, tồn kho | Naive mùa vụ, Holt-Winters | WAPE, MAE, MAPE |
| Xếp hạng | Thứ tự ưu tiên | Danh sách lead gọi trước | Điểm số từ logistic | Gain, lift ở top-k |
| Đếm/Thời gian sự kiện | Số lần / thời gian tới sự kiện | Số lần quay lại, thời gian tới lần mua kế tiếp | Poisson, phân tích sống còn | Tùy bài toán |

---

## II. Chi tiết từng thành phần

### 2.1. Bước 1: Định nghĩa bài toán (bước quan trọng nhất)

Một bài toán dự đoán được định nghĩa tốt trả lời đủ 6 câu:

| Câu hỏi | Ví dụ "rời bỏ" của shop mẹ và bé | Lỗi thường gặp |
|---|---|---|
| **Đơn vị phân tích** (một hàng là gì)? | Một khách hàng | Trộn khách và đơn hàng trong cùng một bảng |
| **Biến mục tiêu / nhãn**? | `1` nếu khách không mua trong 60 ngày sau ngày chốt | Định nghĩa "rời bỏ" mơ hồ, mỗi người hiểu một kiểu |
| **Thời điểm dự đoán**? | Ngày chốt 1 mỗi tháng | Dùng thông tin xảy ra sau ngày chốt |
| **Chân trời dự đoán (horizon)**? | 60 ngày tới | Horizon ngắn hơn thời gian cần để hành động (dự đoán quá muộn) |
| **Quyết định đi kèm**? | Gửi voucher/ gọi chăm sóc cho nhóm rủi ro cao | Không có hành động nào gắn vào dự đoán |
| **Chi phí hai loại sai**? | Bỏ sót khách sắp rời: mất 400.000 đồng biên lợi nhuận; mời nhầm khách: tốn 60.000 đồng | Coi mọi sai lầm là như nhau |

**Định nghĩa nhãn cho chu kỳ mua**: ngưỡng 60 ngày chỉ hợp lý khi chu kỳ mua thông thường dưới 30-40 ngày (tã sữa). Với hàng mua 6 tháng một lần, cùng ngưỡng sẽ gắn nhãn "rời bỏ" sai cho gần như tất cả. Hãy xem phân phối khoảng cách giữa hai lần mua (file 01) để chọn ngưỡng, ví dụ phân vị 90 của khoảng cách này.

### 2.2. Bước 2-3: Dữ liệu và đặc trưng (feature)

**Đặc trưng** là thông tin đầu vào được tính từ dữ liệu thô. Mô hình thường thắng hay thua ở đây hơn là ở việc chọn thuật toán.

Nhóm đặc trưng RFM mở rộng (Recency - Frequency - Monetary, xem `03-customer-life-time-value.md`):

| Nhóm | Ví dụ đặc trưng | Nguồn dữ liệu SME |
|---|---|---|
| Gần đây (Recency) | Số ngày từ đơn cuối | POS, hóa đơn điện tử |
| Tần suất (Frequency) | Số đơn 30/90 ngày; thay đổi tần suất so với kỳ trước | POS |
| Giá trị (Monetary) | Giá trị đơn trung bình; tỷ lệ giảm giá đã dùng | POS, ví điện tử |
| Gắn bó | Số tháng từ lần mua đầu (tenure); số kênh đã mua | CRM, Zalo OA |
| Tương tác | Mở tin nhắn, bấm link, trả lời | Zalo/email |
| Chăm sóc | Khiếu nại, hoàn trả, điểm hài lòng | Sổ khiếu nại, đánh giá |
| Thời gian | Tháng, tuần trong năm, dịp lễ/Tết | Lịch |

Nguyên tắc tạo đặc trưng:

1. **Cắt thời gian**: mọi đặc trưng chỉ tính từ dữ liệu có **trước hoặc đúng thời điểm dự đoán**.
2. **Xu hướng nhạy hơn mức tuyệt đối**: "số đơn 30 ngày gần nhất chia số đơn 30 ngày trước đó" thường báo hiệu rời bỏ sớm hơn "số đơn".
3. **Biến đổi**: các biến lệch phải (chi tiêu) lấy logarit; biến đếm cắt đuôi; chuẩn hóa trước khi hồi quy có phạt (chỉ dùng thống kê của tập train).
4. **Ít mà chắc**: với vài trăm khách, 5-8 đặc trưng có ý nghĩa kinh doanh hơn 80 đặc trưng tự động (xem mục 2.12).

### 2.3. Bước 4: Chia dữ liệu và rò rỉ dữ liệu (data leakage)

#### 2.3.1. Vì sao phải chia train / validation / test

Nếu bạn ôn thi bằng chính đề thi rồi tự chấm điểm, điểm cao không chứng minh bạn giỏi. Mô hình cũng vậy: đánh giá trên dữ liệu đã dùng để học cho ra điểm quá lạc quan (**overfitting**: học thuộc cả nhiễu). Cách làm chuẩn:

| Tập | Dùng để | Tỷ lệ gợi ý | Ghi chú |
|---|---|---|---|
| Train | Ước lượng tham số | 60-70% | Dữ liệu cũ nhất |
| Validation | Chọn siêu tham số (mức phạt, đặc trưng, ngưỡng) | 15-20% | Có thể xem nhiều lần |
| Test | Chấm điểm cuối, chỉ xem **một lần** | 15-20% | Dữ liệu mới nhất; nếu chỉnh mô hình sau khi xem test, test không còn "sạch" |

#### 2.3.2. Với dữ liệu có thứ tự thời gian: chia theo thời gian, không xáo trộn ngẫu nhiên

Dự đoán luôn đi từ quá khứ sang tương lai, nên tập test phải **nằm sau** tập train. Xáo ngẫu nhiên khiến mô hình "thấy" tương lai (ví dụ cùng một khách xuất hiện ở cả hai tập, hoặc khuyến mãi Tết nằm cả hai bên) và cho điểm đẹp giả. Trong ví dụ ở mục 2.6, 2.100 khách đầu làm train và 900 khách sau làm test.

#### 2.3.3. Rò rỉ dữ liệu: tại sao nguy hiểm và nhận biết thế nào

**Rò rỉ (leakage)** là khi đặc trưng chứa thông tin chỉ có sau thời điểm dự đoán, hoặc có nguồn từ chính nhãn. Mô hình "gian lận" nên điểm rất cao, nhưng ngoài thực tế thì vô dụng vì thông tin đó chưa tồn tại lúc cần dự đoán.

| Dạng rò rỉ | Ví dụ SME | Dấu hiệu |
|---|---|---|
| Đặc trưng tương lai | "Đã mở ticket hủy dịch vụ" để dự đoán rời bỏ | Một đặc trưng có sức mạnh lớn bất thường |
| Chuẩn hóa trên toàn bộ dữ liệu | Tính trung bình/độ lệch trên cả train + test | Rò rỉ nhẹ nhưng âm thầm |
| Trùng lặp giữa train và test | Cùng khách xuất hiện ở hai tập khi chia ngẫu nhiên | Điểm test cao hơn dự kiến |
| Nhãn nằm trong đặc trưng | "Số ngày từ đơn cuối" tính đến ngày sau ngày chốt | AUC gần 0.95+ ở bài toán vốn khó |

Kết quả chạy ở mục 2.6 (mã L3): thêm một đặc trưng rò rỉ làm AUC test nhảy từ 0.771 lên **0.947**. Con số "đẹp" đó là tín hiệu để nghi ngờ, không phải ăn mừng. Quy tắc kiểm tra: với mỗi đặc trưng quan trọng, hỏi "**lúc ngày chốt, thông tin này đã tồn tại chưa?**"

### 2.4. Backtesting theo thời gian (rolling-origin)

Một lần chia train/test cho một con số, dễ do may rủi. **Backtest cuốn chiếu**: chọn nhiều "gốc" thời gian; mỗi lần chỉ dùng dữ liệu trước gốc để dự báo $h$ kỳ sau, rồi so với thực tế; dời gốc về phía trước và lặp lại.

```
 Gốc 1: ████████████████ | ▒▒▒▒    (train đến t1, dự báo 4 tuần)
 Gốc 2: ████████████████████ | ▒▒▒▒
 Gốc 3: ████████████████████████ | ▒▒▒▒
         ← dữ liệu dùng để học →   ← kiểm tra →
```

Lợi ích: (1) mô phỏng đúng cách mô hình sẽ dùng thật (tái huấn luyện định kỳ); (2) cho **nhiều** sai số để xem độ ổn định và vẽ khoảng dự báo; (3) so sánh công bằng với baseline. Mã L2 (mục 2.8.4) chạy 52 gốc cho chuỗi 156 tuần.

**Baseline bắt buộc**: không có baseline thì không biết mô hình tốt hay dở.

| Baseline | Quy tắc | Khi nào là chuẩn |
|---|---|---|
| Naive | Dự báo = giá trị kỳ gần nhất | Chuỗi ổn định, không mùa vụ |
| Seasonal naive | Dự báo = cùng kỳ năm trước | Chuỗi có mùa vụ rõ |
| Trung bình trượt | Trung bình $k$ kỳ gần nhất | Chuỗi nhiều nhiễu |
| Tỷ lệ nền (bài toán phân loại) | Đoán mọi người đều có xác suất bằng tỷ lệ chung | Để so Brier/AUC |

Mô hình phức tạp chỉ đáng dùng nếu **thắng baseline một cách đáng kể và ổn định** qua các gốc.

### 2.5. Hồi quy logistic: dự đoán xác suất cho churn và chuyển đổi

#### 2.5.1. Vấn đề: vì sao không dùng hồi quy tuyến tính cho nhãn 0/1?

Hồi quy tuyến tính $\hat y = \beta_0 + \beta_1 x_1 + \dots$ có thể cho giá trị âm hoặc lớn hơn 1, không phải xác suất. Hơn nữa tác động của một đặc trưng lên xác suất không tuyến tính: thêm 1 khiếu nại với khách có xác suất 2% làm xác suất tăng ít; với khách 45% làm tăng nhiều hơn. Hồi quy logistic giải quyết bằng cách mô hình hóa **log-odds** (logit), vốn nằm trong $(-\infty, +\infty)$, rồi chuyển về xác suất qua hàm sigmoid.

#### 2.5.2. Công thức và ý nghĩa

$$\text{odds} = \frac{p}{1-p}, \qquad \text{logit}(p) = \ln\frac{p}{1-p} = \beta_0 + \beta_1 x_1 + \dots + \beta_k x_k$$

$$p = \sigma(z) = \frac{1}{1 + e^{-z}}, \qquad z = \beta_0 + \sum_j \beta_j x_j$$

| Ký hiệu | Ý nghĩa |
|---|---|
| $p$ | Xác suất sự kiện (rời bỏ, mua) |
| odds | Tỷ lệ cược; $p=0{,}25$ thì odds $=1/3$ |
| $\beta_j$ | Mức thay đổi **log-odds** khi $x_j$ tăng 1 đơn vị (các biến khác giữ nguyên) |
| $e^{\beta_j}$ | **Odds ratio**: odds nhân lên $e^{\beta_j}$ lần khi $x_j$ tăng 1 đơn vị |

**Vì sao dùng odds ratio**: dễ phát biểu cho người không chuyên: "khách có khiếu nại có odds rời bỏ gấp 1,33 lần (trên thang đã chuẩn hóa, mỗi +1 độ lệch chuẩn)". Lưu ý đây vẫn là liên hệ thống kê, chưa phải nhân quả.

Ví dụ thủ công, lead scoring: tỷ lệ chuyển đổi nền 5% (odds $0{,}0526$, logit $=-2{,}944$). Giả định hệ số "đã xem bảng giá" $=+1{,}2$ ($e^{1{,}2}=3{,}32$ lần odds) và "mở email" $=+0{,}5$. Lead có cả hai: $z=-2{,}944+1{,}2+0{,}5=-1{,}244$, nên $p=1/(1+e^{1{,}244})=22{,}4\%$. Nếu lead đó đến từ nguồn quảng cáo lạnh (hệ số giả định $-0{,}8$) thì $z=-2{,}044$, $p=11{,}5\%$.

#### 2.5.3. Ước lượng: vì sao Newton-Raphson và vì sao thêm phạt L2

Hồi quy logistic không có công thức đóng như bình phương tối thiểu; ta tối đa hóa log-likelihood, tương đương cực tiểu hóa **log-loss**:

$$\mathcal{L}(\beta) = -\sum_{i}\left[y_i \ln p_i + (1-y_i)\ln(1-p_i)\right] + \frac{\lambda}{2}\sum_{j\ge 1}\beta_j^2$$

Cập nhật Newton-Raphson (còn gọi IRLS): $\beta \leftarrow \beta - H^{-1} g$, với gradient $g = X^\top(p-y) + R\beta$ và Hessian $H = X^\top W X + R$, $W=\text{diag}(p_i(1-p_i))$, $R=\lambda I$ (không phạt hệ số chặn). Vài vòng là hội tụ. **Phạt L2 ($\lambda$)** kéo các hệ số về gần 0 để giảm overfitting khi dữ liệu ít, hoặc khi hai đặc trưng gần như trùng nhau làm hệ số "nổ" (đa cộng tuyến). Đây là cách cài đặt trong mã dưới đây, đã chạy.

### 2.6. Ví dụ đầy đủ: dự đoán rời bỏ bằng numpy (mã đã chạy)

Dữ liệu là **giả lập (giả định minh họa)**, seed 42, 3.000 khách của một shop mẹ và bé: tenure, đơn 90 ngày, số ngày từ đơn cuối, khiếu nại. Quy luật sinh dữ liệu được ghi trong mã để người đọc tái lập. Chạy bằng Python 3 với numpy 1.26 (không cần scikit-learn).

**Mã L1** (đã chạy, kết quả bên dưới là đầu ra thật):

```python
import numpy as np

# ---------- 1. Dữ liệu giả lập (giả định minh họa), seed cố định ----------
rng = np.random.default_rng(42)
n = 3000
tenure    = rng.gamma(3.0, 4.0, n).round(1)           # tháng gắn bó
orders90  = rng.poisson(6, n).astype(float)           # số đơn 90 ngày gần nhất
recency   = rng.exponential(25, n).round(0)           # ngày kể từ đơn cuối
complaint = rng.binomial(1, 0.12, n).astype(float)    # có khiếu nại trong 90 ngày
z = -0.2 - 0.05*tenure - 0.35*orders90 + 0.035*recency + 1.1*complaint + 1.0
y = rng.binomial(1, 1/(1 + np.exp(-z)))               # 1 = rời bỏ trong 60 ngày tới
X = np.column_stack([tenure, orders90, recency, complaint])

cut = 2100                        # tách THEO THỨ TỰ THỜI GIAN: 2100 khách đầu = train, 900 sau = test
Xtr, Xte, ytr, yte = X[:cut], X[cut:], y[:cut], y[cut:]
mu, sd = Xtr.mean(0), Xtr.std(0)  # chuẩn hóa CHỈ bằng thống kê của train (tránh rò rỉ)

def design(A):
    return np.column_stack([np.ones(len(A)), (A - mu) / sd])

# ---------- 2. Hồi quy logistic tự cài đặt (Newton-Raphson + L2) ----------
def fit_logit(A, t, l2=1.0, iters=25):
    D = design(A); w = np.zeros(D.shape[1])
    R = l2 * np.eye(D.shape[1]); R[0, 0] = 0          # không phạt hệ số chặn
    for _ in range(iters):
        p = 1/(1 + np.exp(-D @ w))
        g = D.T @ (p - t) + R @ w                      # gradient
        H = (D * (p*(1 - p))[:, None]).T @ D + R       # Hessian
        w -= np.linalg.solve(H, g)
    return w

def predict(w, A):
    return 1/(1 + np.exp(-design(A) @ w))

def auc(t, s):                                          # AUC qua hạng (Mann-Whitney)
    r = s.argsort().argsort() + 1
    n1 = t.sum(); n0 = len(t) - n1
    return (r[t == 1].sum() - n1*(n1 + 1)/2) / (n1*n0)

w = fit_logit(Xtr, ytr)
ptr, pte = predict(w, Xtr), predict(w, Xte)
print("Tỷ lệ rời bỏ train/test:", ytr.mean().round(3), yte.mean().round(3))
print("Hệ số (chặn, tenure, orders90, recency, complaint):", w.round(3))
print("Odds ratio mỗi +1 SD:", np.exp(w[1:]).round(2))
print("AUC train/test:", auc(ytr, ptr).round(3), auc(yte, pte).round(3))
print("Brier mô hình / baseline:", ((pte - yte)**2).mean().round(4), ((ytr.mean() - yte)**2).mean().round(4))

# ---------- 3. Precision / recall theo ngưỡng ----------
for th in (0.3, 0.5, 0.7):
    pred = pte >= th
    tp = (pred & (yte == 1)).sum(); fp = (pred & (yte == 0)).sum(); fn = (~pred & (yte == 1)).sum()
    print(f"ngưỡng {th}: gắn cờ {pred.sum()}, TP {tp}, FP {fp}, FN {fn}, "
          f"precision {tp/(tp+fp):.3f}, recall {tp/(tp+fn):.3f}")

# ---------- 4. Lift / gain theo decile ----------
o = np.argsort(-pte); ys = yte[o]; k = len(ys)//10; cum = 0
for d in range(10):
    seg = ys[d*k:(d+1)*k]; cum += seg.sum()
    print(f"decile {d+1:2d}: tỷ lệ rời {seg.mean():.3f}  lift {seg.mean()/yte.mean():.2f}  gain tích lũy {cum/yte.sum():.3f}")

# ---------- 5. Calibration (5 nhóm đều số lượng) ----------
qs = np.quantile(pte, [0, .2, .4, .6, .8, 1.0])
for i in range(5):
    m = (pte >= qs[i]) & ((pte <= qs[i+1]) if i == 4 else (pte < qs[i+1]))
    print(f"nhóm {i+1}: dự đoán TB {pte[m].mean():.3f}  thực tế {yte[m].mean():.3f}  n={m.sum()}")

# ---------- 6. Ngưỡng theo chi phí: V = 400k (biên lợi nhuận mất đi), C = 60k (voucher) ----------
V, C = 400.0, 60.0
print("Ngưỡng lý thuyết C/(s*V):", {s: round(C/(s*V), 3) for s in (1.0, 0.5, 0.3)})
cfn, cfp = V, C
for th in np.arange(0.05, 0.81, 0.05):
    pred = pte >= th
    fp = (pred & (yte == 0)).sum(); fn = (~pred & (yte == 1)).sum()
    print(f"ngưỡng {th:.2f}: chi phí sai lầm {fp*cfp + fn*cfn:8.0f} nghìn, gắn cờ {pred.sum()}")

# ---------- 7. Lợi ích kỳ vọng khi mời theo thứ tự xác suất, hiệu quả giữ chân s = 0.5 ----------
s = 0.5
exp_net = np.cumsum(pte[o]*s*V - C)       # lợi ích KỲ VỌNG theo xác suất mô hình
real_net = np.cumsum(yte[o]*s*V - C)      # lợi ích THỰC (trên nhãn test)
kbest = exp_net.argmax() + 1
print("k tối ưu theo kỳ vọng:", kbest, "| lợi ích kỳ vọng:", exp_net.max().round(0),
      "| thực tế tại k:", real_net[kbest-1].round(0), "| mời tất cả (thực tế):", real_net[-1].round(0))

# ---------- 8. Khoảng tin cậy AUC bằng bootstrap ----------
bs = []
for _ in range(500):
    i = rng.integers(0, len(yte), len(yte)); bs.append(auc(yte[i], pte[i]))
print("AUC 95% bootstrap:", np.percentile(bs, [2.5, 97.5]).round(3))
```

**Đầu ra thật của mã L1:**

```text
Tỷ lệ rời bỏ train/test: 0.306 0.353
Hệ số (chặn, tenure, orders90, recency, complaint): [-1.026 -0.335 -0.836  0.957  0.284]
Odds ratio mỗi +1 SD: [0.72 0.43 2.6  1.33]
AUC train/test: 0.792 0.771
Brier mô hình / baseline: 0.1813 0.2308
ngưỡng 0.3: gắn cờ 394, TP 223, FP 171, FN 95, precision 0.566, recall 0.701
ngưỡng 0.5: gắn cờ 183, TP 132, FP 51, FN 186, precision 0.721, recall 0.415
ngưỡng 0.7: gắn cờ 77, TP 61, FP 16, FN 257, precision 0.792, recall 0.192
decile  1: tỷ lệ rời 0.789  lift 2.23  gain tích lũy 0.223
decile  2: tỷ lệ rời 0.667  lift 1.89  gain tích lũy 0.412
decile  3: tỷ lệ rời 0.433  lift 1.23  gain tích lũy 0.535
decile  4: tỷ lệ rời 0.411  lift 1.16  gain tích lũy 0.651
decile  5: tỷ lệ rời 0.344  lift 0.97  gain tích lũy 0.748
decile  6: tỷ lệ rời 0.278  lift 0.79  gain tích lũy 0.827
decile  7: tỷ lệ rời 0.233  lift 0.66  gain tích lũy 0.893
decile  8: tỷ lệ rời 0.178  lift 0.50  gain tích lũy 0.943
decile  9: tỷ lệ rời 0.167  lift 0.47  gain tích lũy 0.991
decile 10: tỷ lệ rời 0.033  lift 0.09  gain tích lũy 1.000
nhóm 1: dự đoán TB 0.067  thực tế 0.100  n=180
nhóm 2: dự đoán TB 0.158  thực tế 0.206  n=180
nhóm 3: dự đoán TB 0.264  thực tế 0.311  n=180
nhóm 4: dự đoán TB 0.403  thực tế 0.422  n=180
nhóm 5: dự đoán TB 0.695  thực tế 0.728  n=180
Ngưỡng lý thuyết C/(s*V): {1.0: 0.15, 0.5: 0.3, 0.3: 0.5}
ngưỡng 0.05: chi phí sai lầm    32600 nghìn, gắn cờ 846
ngưỡng 0.10: chi phí sai lầm    30740 nghìn, gắn cờ 746
ngưỡng 0.15: chi phí sai lầm    34060 nghìn, gắn cờ 648
ngưỡng 0.20: chi phí sai lầm    36480 nghìn, gắn cờ 558
ngưỡng 0.25: chi phí sai lầm    43620 nghìn, gắn cờ 470
ngưỡng 0.30: chi phí sai lầm    48260 nghìn, gắn cờ 394
ngưỡng 0.35: chi phí sai lầm    58900 nghìn, gắn cờ 326
ngưỡng 0.40: chi phí sai lầm    65600 nghìn, gắn cờ 269
ngưỡng 0.45: chi phí sai lầm    70540 nghìn, gắn cờ 221
ngưỡng 0.50: chi phí sai lầm    77460 nghìn, gắn cờ 183
ngưỡng 0.55: chi phí sai lầm    84400 nghìn, gắn cờ 153
ngưỡng 0.60: chi phí sai lầm    91680 nghìn, gắn cờ 121
ngưỡng 0.65: chi phí sai lầm    98460 nghìn, gắn cờ 96
ngưỡng 0.70: chi phí sai lầm   103760 nghìn, gắn cờ 77
ngưỡng 0.75: chi phí sai lầm   107860 nghìn, gắn cờ 61
ngưỡng 0.80: chi phí sai lầm   112240 nghìn, gắn cờ 42
k tối ưu theo kỳ vọng: 394 | lợi ích kỳ vọng: 17978.0 | thực tế tại k: 20960.0 | mời tất cả (thực tế): 9600.0
AUC 95% bootstrap: [0.738 0.803]
```

Diễn giải từng khối kết quả:

1. **Hệ số và odds ratio** (mỗi +1 độ lệch chuẩn): `orders90` odds ratio 0.43 (mua nhiều thì ít rời, mạnh nhất); `recency` 2.60 (lâu chưa mua thì rời nhiều hơn, mạnh nhất chiều ngược lại); `tenure` 0.72; `complaint` 1.33. Dấu và độ lớn hợp logic kinh doanh, là bước kiểm tra "tính hợp lý" trước khi tin mô hình.
2. **AUC 0.771 trên test** (train 0.792). Chênh lệch nhỏ cho thấy chưa overfit nặng. Khoảng bootstrap 95% là [0.738; 0.803]: "0.77" thực ra là 0.74-0.80.
3. **Brier 0.1813** so với baseline đoán tỷ lệ nền 0.2308: mô hình tốt hơn baseline khoảng 21% (theo Brier).
4. **Tỷ lệ rời bỏ test (35,3%) cao hơn train (30,6%)**: quy trình sinh dữ liệu giống nhau nhưng mẫu khác; nhắc rằng tỷ lệ nền thay đổi theo thời gian, dẫn đến lệch calibration (mục 2.7.4).

### 2.7. Chỉ số cho bài toán phân loại

#### 2.7.1. Ma trận nhầm lẫn (Confusion matrix) và vì sao "độ chính xác" không đủ

|  | Thực tế rời (1) | Thực tế ở lại (0) |
|---|---|---|
| **Dự đoán rời** | TP (bắt đúng) | FP (báo động nhầm) |
| **Dự đoán ở lại** | FN (bỏ sót) | TN (đúng) |

$$\text{Precision} = \frac{TP}{TP+FP},\quad \text{Recall} = \frac{TP}{TP+FN},\quad F_1 = \frac{2TP}{2TP+FP+FN}$$

**Vì sao không dùng độ chính xác (accuracy)**: nếu chỉ 3% giao dịch là gian lận, mô hình luôn đoán "không gian lận" đạt 97% accuracy nhưng vô dụng. Precision trả lời "trong số bị gắn cờ, bao nhiêu thật sự đúng" (chi phí hành động lãng phí); recall trả lời "trong số thật sự rời, bắt được bao nhiêu" (cơ hội bị bỏ lỡ). Hai chỉ số đánh đổi nhau khi đổi ngưỡng:

| Ngưỡng | Gắn cờ | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|---|
| 0.3 | 394 | 223 | 171 | 95 | 0.566 | 0.701 |
| 0.5 | 183 | 132 | 51 | 186 | 0.721 | 0.415 |
| 0.7 | 77 | 61 | 16 | 257 | 0.792 | 0.192 |

(Từ đầu ra L1; test có $223+95=318$ khách rời trong 900.) Ở ngưỡng 0.3: $F_1 = 2\times223/(2\times223+171+95)=0{,}626$. Không có ngưỡng "đúng" tuyệt đối; ngưỡng đúng được chọn theo chi phí (mục 2.10).

#### 2.7.2. AUC: đánh giá độ phân biệt không phụ thuộc ngưỡng

**AUC (Area Under the ROC Curve)** có cách hiểu trực quan: chọn ngẫu nhiên một khách thật sự rời và một khách ở lại; AUC là xác suất mô hình chấm điểm người rời **cao hơn** người ở lại. 0.5 là đoán mò, 1.0 là hoàn hảo. Mã L1 tính AUC qua hạng (Mann-Whitney), đúng bản chất này.

| AUC | Đánh giá sơ bộ (quy ước kinh nghiệm) |
|---|---|
| 0.5-0.6 | Gần như không có tín hiệu |
| 0.6-0.7 | Yếu, chỉ hữu ích nếu chi phí hành động rất thấp |
| 0.7-0.8 | Khá, thường dùng được cho ưu tiên hóa |
| 0.8-0.9 | Tốt |
| > 0.9 | Rất đáng nghi cho dữ liệu hành vi: kiểm tra rò rỉ |

Hạn chế của AUC: không cho biết xác suất có đáng tin không (calibration), và với dữ liệu mất cân bằng nặng thì precision-recall phản ánh chi phí thực tế hơn.

#### 2.7.3. Lift và Gain: nói bằng ngôn ngữ chiến dịch

Sắp khách từ điểm cao xuống thấp, chia 10 nhóm (decile). **Lift** của một nhóm = tỷ lệ rời của nhóm / tỷ lệ rời chung. **Gain tích lũy** = tỷ lệ tổng số người rời được chứa trong $k$ nhóm đầu.

Đọc kết quả L1:
- Decile 1 có tỷ lệ rời 78,9%, lift 2.23: nhóm 10% rủi ro nhất chứa 22,3% tổng số khách rời.
- Hai decile đầu (20% khách) chứa **41,2%** khách rời: lift tích lũy $41{,}2/20=2{,}06$ lần so với chọn ngẫu nhiên.
- Decile 10 (rủi ro thấp nhất) chỉ 3,3% rời: có thể loại khỏi mọi chiến dịch giữ chân.

Với ngân sách chỉ đủ liên hệ 20% khách, ưu tiên theo mô hình bắt được khoảng 41% người sắp rời thay vì 20% nếu chọn ngẫu nhiên.

#### 2.7.4. Calibration và điểm Brier: xác suất có "đúng nghĩa" không?

**Calibration** (độ hiệu chuẩn): nếu mô hình nói "30%" cho 100 khách thì xấp xỉ 30 người thật sự rời. Cần cho mọi việc dùng xác suất để tính tiền (giá trị kỳ vọng, mục 2.10), không chỉ để xếp hạng. Cách kiểm tra: chia nhóm theo điểm, so dự đoán trung bình với tỷ lệ thật.

Trong L1 (nhóm 1 đến 5): dự đoán 0.067/0.158/0.264/0.403/0.695 so với thực tế 0.100/0.206/0.311/0.422/0.728. Mô hình **đánh giá thấp** (dự đoán thấp hơn thực tế ở mọi nhóm) vì tỷ lệ rời test cao hơn train, đúng dự kiến ở mục 2.6.

**Điểm Brier** (Brier, 1950) là sai số bình phương trung bình giữa xác suất dự đoán và nhãn 0/1; thấp hơn là tốt hơn:

$$\text{Brier} = \frac{1}{N}\sum_i (p_i - y_i)^2$$

Ví dụ nhỏ: ba dự đoán $(p,y)=(0{,}8;1),(0{,}3;0),(0{,}6;0)$ cho bình phương lỗi $0{,}04;\,0{,}09;\,0{,}36$, trung bình $0{,}163$. Brier phạt nặng khi tự tin sai (đoán 0,6 trong khi kết quả là 0). Brier kết hợp cả độ phân biệt và calibration, nên là chỉ số tốt để so với baseline "đoán tỷ lệ nền".

**Sửa lệch calibration**: nếu lệch hệ thống, hiệu chỉnh lại bằng cách tái huấn luyện trên dữ liệu gần hơn, hoặc hồi quy logistic một biến giữa điểm và nhãn (Platt scaling) trên tập validation. Với SME có ít dữ liệu, tái huấn luyện định kỳ là giải pháp thực dụng nhất.

### 2.8. Chuỗi thời gian ứng dụng: xu hướng, mùa vụ và Holt-Winters tóm tắt

> Lý thuyết dự báo nhu cầu cho vận hành (làm mượt hàm mũ, ARIMA, độ chính xác theo mặt hàng) đã có ở `../6-operations-management/07-forecasting.md`. Phần này chỉ giữ góc độ phân tích dữ liệu: tách thành phần, backtest, đo sai số, đặt khoảng bất định.

#### 2.8.1. Vấn đề và cách tách thành phần

Doanh số tuần của một quán không phải số ngẫu nhiên; nó là chồng của ba thứ: **xu hướng** (tăng dần theo mở rộng khách), **mùa vụ** (lặp theo chu kỳ: dịp Tết, hè, cuối tuần) và **nhiễu** (thời tiết, sự cố). Nếu không tách, bạn đọc nhầm một đợt cao điểm mùa vụ là "tăng trưởng thật" và nhập hàng quá tay.

$$y_t = \text{Mức}_t + \text{Xu hướng}_t + \text{Mùa vụ}_{t \bmod L} + \text{Nhiễu}_t$$

#### 2.8.2. Holt-Winters cộng tính (additive): ba phương trình

Holt-Winters cập nhật ba trạng thái mỗi kỳ dựa trên sai số dự báo một bước $e_t = y_t - \hat y_t$:

$$\hat y_t = \ell_{t-1} + b_{t-1} + s_{t-L}$$
$$\ell_t = \ell_{t-1} + b_{t-1} + \alpha e_t,\quad b_t = b_{t-1} + \alpha\beta e_t,\quad s_t = s_{t-L} + \gamma(1-\alpha)e_t$$

| Ký hiệu | Ý nghĩa | Tham số làm mượt |
|---|---|---|
| $\ell_t$ | Mức (level) | $\alpha$: phản ứng với thay đổi mức; lớn = tin dữ liệu mới |
| $b_t$ | Độ dốc xu hướng (trend) | $\beta$: độ nhạy của xu hướng |
| $s_t$ | Hệ số mùa vụ, chu kỳ $L$ | $\gamma$: độ nhạy của mùa vụ |

Dự báo $h$ kỳ: $\hat y_{t+h} = \ell_t + h\,b_t + s_{t+h-L}$. **Vì sao hoạt động**: mỗi kỳ, nếu thực tế cao hơn dự báo thì mức, xu hướng và mùa vụ cùng được kéo lên một phần tỷ lệ với sai số; càng lâu thì thông tin cũ càng bị "quên" theo hàm mũ. Dạng cộng tính phù hợp khi biên độ mùa vụ không đổi; nếu mùa vụ lớn dần theo quy mô (phổ biến khi doanh số tăng mạnh), cần dạng nhân (multiplicative) hoặc lấy logarit trước.

**Điều kiện**: cần ít nhất **hai chu kỳ mùa vụ** để khởi tạo (ở đây hai năm = 104 tuần). Với SME mới mở dưới 2 năm, dùng seasonal naive hoặc quy tắc kinh nghiệm cộng kiến thức bên ngoài (lịch Tết), đừng ép Holt-Winters.

#### 2.8.3. Chỉ số sai số dự báo

| Chỉ số | Công thức | Ưu | Nhược |
|---|---|---|---|
| MAE | $\frac{1}{N}\sum \lvert e\rvert$ | Đơn vị gốc, dễ hiểu | Không so được giữa mặt hàng khác quy mô |
| RMSE | $\sqrt{\frac{1}{N}\sum e^2}$ | Phạt nặng sai số lớn | Nhạy với ngoại lệ |
| MAPE | $\frac{100}{N}\sum \left\lvert \frac{e}{y}\right\rvert$ | Theo % | **Nổ** khi $y$ gần 0; thiên về dự báo thấp |
| WAPE | $\frac{\sum \lvert e\rvert}{\sum y}\times 100$ | Ổn định, so được giữa nhóm hàng | Mặt hàng nhỏ bị "nuốt" bởi hàng lớn |

Ví dụ nhỏ: thực tế $(100,120,80,150)$, dự báo $(110,100,90,160)$: sai số $(-10,+20,-10,-10)$, MAE $=12{,}5$; RMSE $=\sqrt{175}=13{,}23$; MAPE $=11{,}46\%$; WAPE $=50/450=11{,}11\%$.

**Vì sao WAPE được ưa dùng trong bán lẻ**: với hai mặt hàng thực tế $(2, 100)$ và dự báo $(4, 100)$, MAPE $=50\%$ (vì mặt hàng bán 2 cái sai 100%), nhưng WAPE $=2/102=1{,}96\%$. MAPE bị chi phối bởi mặt hàng nhỏ; WAPE phản ánh đúng thiệt hại tiền. Dùng MAPE chỉ khi các giá trị đều xa 0.

#### 2.8.4. Ví dụ chạy: doanh số tuần 3 năm, backtest 52 gốc (mã đã chạy)

Chuỗi **giả lập (giả định minh họa)**, seed 2026, 156 tuần, xu hướng $1000+3t$, mùa vụ biên độ $\pm25\%$ chu kỳ 52 tuần, nhiễu 5%. Tham số $(\alpha,\beta,\gamma)=(0{,}3;0{,}1;0{,}2)$ chọn thủ công cho minh họa; thực tế nên chọn bằng validation.

**Mã L2** (đã chạy):

```python
import numpy as np

# ---------- 1. Chuỗi doanh số tuần giả lập (giả định minh họa): xu hướng + mùa vụ 52 tuần + nhiễu 5% ----------
rt = np.random.default_rng(2026)
T, L = 156, 52
t = np.arange(T)
season = 1 + 0.25*np.sin(2*np.pi*(t % L)/L)
sales = ((1000 + 3.0*t) * season * (1 + rt.normal(0, 0.05, T))).round(0)

# ---------- 2. Holt-Winters cộng tính (mức + xu hướng + mùa vụ) ----------
def holt_winters(y, L, a, b, g, h):
    lvl = y[:L].mean()                                   # mức khởi tạo
    tr  = (y[L:2*L].mean() - y[:L].mean()) / L           # xu hướng khởi tạo
    s   = list(y[:L] - lvl)                              # mùa vụ khởi tạo
    for i in range(L, len(y)):
        pred = lvl + tr + s[i-L]
        e = y[i] - pred                                  # sai số dự báo một bước
        new = lvl + tr + a*e
        tr  = tr + a*b*e
        s.append(s[i-L] + g*(1 - a)*e)
        lvl = new
    n = len(y)
    return np.array([lvl + (k+1)*tr + s[n-L + (k % L)] for k in range(h)])

# ---------- 3. Chỉ số ----------
def metrics(a, f):
    e = a - f
    return dict(MAE=np.abs(e).mean(), RMSE=np.sqrt((e**2).mean()),
                MAPE=np.mean(np.abs(e/a))*100, WAPE=np.abs(e).sum()/a.sum()*100)

# ---------- 4. Backtest cuốn chiếu (rolling-origin): mỗi lần dự báo 4 tuần, lùi gốc 4 tuần ----------
A, N, S, H = [], [], [], []
for o in range(104, T-4+1, 4):
    tr_ = sales[:o]
    A.append(sales[o:o+4])
    N.append(np.repeat(tr_[-1], 4))                      # naive: lặp giá trị cuối
    S.append(tr_[o-52:o-52+4])                           # seasonal naive: cùng kỳ năm trước
    H.append(holt_winters(tr_, L, 0.3, 0.1, 0.2, 4))
A, N, S, H = map(np.concatenate, (A, N, S, H))
print("Số điểm backtest:", len(A))
for name, f in (("naive", N), ("seasonal naive", S), ("Holt-Winters", H)):
    print(name, {k: round(v, 2) for k, v in metrics(A, f).items()})

# ---------- 5. Khoảng dự báo từ phân vị sai số backtest ----------
res = A - H
lo, hi = np.percentile(res, [10, 90])
print("p10, p90 của sai số:", lo.round(1), hi.round(1),
      "| độ phủ trên chính mẫu:", ((A >= H+lo) & (A <= H+hi)).mean().round(3))
fc = holt_winters(sales, L, 0.3, 0.1, 0.2, 4)
print("Dự báo 4 tuần tới:", fc.round(0), "\n  cận dưới 80%:", (fc+lo).round(0), "\n  cận trên 80%:", (fc+hi).round(0))
```

**Đầu ra thật:**

```text
Số điểm backtest: 52
naive {'MAE': 126.62, 'RMSE': 160.81, 'MAPE': 9.39, 'WAPE': 9.12}
seasonal naive {'MAE': 176.08, 'RMSE': 200.23, 'MAPE': 12.4, 'WAPE': 12.69}
Holt-Winters {'MAE': 108.24, 'RMSE': 146.77, 'MAPE': 8.02, 'WAPE': 7.8}
p10, p90 của sai số: -169.9 154.9 | độ phủ trên chính mẫu: 0.769
Dự báo 4 tuần tới: [1193. 1238. 1155. 1306.] 
  cận dưới 80%: [1023. 1068.  985. 1136.] 
  cận trên 80%: [1348. 1393. 1310. 1461.]
```

| Mô hình | MAE | RMSE | MAPE % | WAPE % |
|---|---|---|---|---|
| Naive | 126.62 | 160.81 | 9.39 | 9.12 |
| Seasonal naive | 176.08 | 200.23 | 12.40 | 12.69 |
| **Holt-Winters** | **108.24** | **146.77** | **8.02** | **7.80** |

Diễn giải: Holt-Winters thắng cả hai baseline ở cả bốn chỉ số, WAPE thấp hơn naive $9{,}12 - 7{,}80 = 1{,}32$ điểm phần trăm. Seasonal naive **thua** naive trong ví dụ này vì chuỗi có xu hướng tăng (cùng kỳ năm ngoái luôn thấp hơn mức hiện tại) và nhiễu của hai điểm bị cộng dồn: baseline "tốt" nhất tùy dữ liệu. Nhiễu 5% nghĩa là sàn sai số không thể giảm xuống dưới khoảng 4% dù mô hình hoàn hảo (kỳ vọng $|{\rm nhiễu}|$ chuẩn hóa $\approx 0{,}8\times5\%$). Mức 7,8% còn dư địa nhưng không lớn: đừng đổ thêm tiền vào mô hình phức tạp hơn.

#### 2.8.5. Khoảng dự báo (prediction interval)

Dự báo điểm "1.193 đơn vị" nghe chắc chắn nhưng không cho biết bao nhiêu thì nhập hàng đủ. Khoảng dự báo là dải mà thực tế có khả năng rơi vào với độ tin cậy cho trước. Cách đơn giản, không cần giả định phân phối chuẩn: lấy **phân vị của sai số backtest** (mã L2): p10 $=-169{,}9$, p90 $=+154{,}9$. Khoảng 80% cho 4 tuần tới:

| Tuần | Điểm | Cận dưới 80% | Cận trên 80% |
|---|---|---|---|
| 157 | 1.193 | 1.023 | 1.348 |
| 158 | 1.238 | 1.068 | 1.393 |
| 159 | 1.155 | 985 | 1.310 |
| 160 | 1.306 | 1.136 | 1.461 |

Độ phủ thực tế trong backtest của khoảng này là 76,9%, hơi thấp hơn mục tiêu 80% (đo trên chính mẫu đã dùng để tính phân vị, vẫn lạc quan chút ít): khoảng nên rộng hơn một chút khi dùng thật. **Lưu ý**: độ rộng khoảng không đổi theo chân trời, trong khi thực tế càng xa càng bất định; với chân trời dài hãy tính phân vị sai số riêng theo từng bước. Khoảng dự báo giúp tách ba việc: lượng nhập tối thiểu (cận dưới), lượng nhập hợp lý (điểm), mức rủi ro hết hàng nếu nhập theo điểm (khoảng trên).

### 2.9. Điểm số rủi ro khách hàng và vận hành

#### 2.9.1. Rời bỏ (churn)

Mô hình L1 là ví dụ đầy đủ. Quy trình: xuất điểm xác suất mỗi khách hàng tháng → chia nhóm (đỏ/vàng/xanh) theo ngưỡng chi phí → gắn hành động khác nhau theo nhóm (gọi điện / voucher / không làm gì). Với phân khúc rủi ro **và** giá trị cao (CLV cao, xem file 03 marketing), dành nguồn lực con người.

#### 2.9.2. Thanh toán chậm (rủi ro công nợ B2B)

| Thành phần | Nội dung |
|---|---|
| Nhãn | Hóa đơn trả trễ quá 15 ngày sau hạn |
| Đặc trưng | Số lần trễ 12 tháng qua, số ngày trễ trung bình, tỷ lệ công nợ/hạn mức, tuổi quan hệ, quy mô đơn, ngành |
| Chi phí sai | Bỏ sót (FN): vốn bị chiếm dụng + rủi ro nợ xấu; báo động nhầm (FP): làm khó khách tốt, mất quan hệ |
| Hành động | Nhắc sớm, yêu cầu đặt cọc, giảm hạn mức |

**Cảnh báo**: không dùng mô hình để *từ chối* khách hoàn toàn khi dữ liệu ít; dùng để ưu tiên theo dõi. Đây là điểm nhạy cảm về công bằng (mục 2.13).

#### 2.9.3. Rủi ro tồn kho (hết hàng / tồn đọng)

Kết hợp dự báo doanh số (mục 2.8) với khoảng bất định: **xác suất hết hàng** trong lead time $\approx P(\text{nhu cầu} > \text{tồn} + \text{hàng về})$. Điểm rủi ro cho từng SKU = xác suất hết hàng × biên lợi nhuận/ngày; xếp hạng để nhập bổ sung trước. Nội dung kiểm soát tồn kho chi tiết (mức tồn an toàn, EOQ) ở `../6-operations-management/`.

#### 2.9.4. Lead scoring (chấm điểm khách tiềm năng)

**Vấn đề**: đội sales nhỏ không thể gọi hết mọi lead. **Giải pháp**: hồi quy logistic cho xác suất chuyển đổi, rồi gọi theo thứ tự điểm. Dạng "bảng điểm" dễ giải thích cho sales: quy đổi hệ số sang điểm theo $\text{điểm}=\beta\times\text{PDO}/\ln 2$, với PDO (points to double the odds) chọn 20, nghĩa là cứ +20 điểm thì odds nhân đôi.

| Tín hiệu (hệ số giả định) | $\beta$ | Odds ratio | Điểm (PDO=20) |
|---|---|---|---|
| Đã xem bảng giá | +1,2 | 3,32 | +35 |
| Mở email/Zalo | +0,5 | 1,65 | +14 |
| Ngành F&B (ICP) | +0,4 | 1,49 | +12 |
| Nguồn quảng cáo lạnh | -0,8 | 0,45 | -23 |

Cảnh báo: trong lead scoring dễ dính rò rỉ ("đã đặt lịch demo" là hệ quả gần như chắc chắn của việc sắp mua, không phải dự báo). Chỉ dùng tín hiệu có trước điểm quyết định gọi. Dữ liệu và nhãn lead của SME thường chỉ vài chục đến vài trăm, nên bảng điểm có kiểm soát bằng chuyên gia thường ổn định hơn mô hình hồi quy phức tạp.

### 2.10. Chi phí sai lầm và ngưỡng quyết định

#### 2.10.1. Vì sao ngưỡng 0.5 hầu như không bao giờ đúng

0.5 chỉ tối ưu khi hai loại sai có chi phí bằng nhau, điều gần như không bao giờ đúng. Với churn của shop mẹ và bé: gửi voucher cho khách vốn ở lại tốn **C = 60.000 đồng**; bỏ sót khách sắp rời mất **V = 400.000 đồng** biên lợi nhuận. Giả định hành động giữ chân thành công với xác suất $s$ (hiệu quả can thiệp).

**Quy tắc quyết định**: liên hệ khách khi lợi ích kỳ vọng vượt chi phí:

$$p\cdot s\cdot V > C \;\Longleftrightarrow\; p > \frac{C}{s\cdot V}$$

| Hiệu quả giữ chân $s$ | Ngưỡng $p^{*}=C/(sV)$ |
|---|---|
| 100% (lý tưởng) | $60/400=0{,}15$ |
| 50% | $60/200=0{,}30$ |
| 30% | $60/120=0{,}50$ |

**Ý nghĩa**: ngưỡng phụ thuộc vào cả chi phí lẫn hiệu quả can thiệp. Voucher giữ chân kém thì ngưỡng phải cao; hiệu quả thật chỉ đo được bằng A/B test (file 08) chứ không suy ra từ mô hình dự đoán.

#### 2.10.2. Quét ngưỡng theo chi phí trên tập test (giả định $s=1$, FN tốn 400k, FP tốn 60k)

Từ đầu ra L1: tổng chi phí sai lầm thấp nhất ở ngưỡng **0.10** (30.740 nghìn đồng, gắn cờ 746 khách), gần ngưỡng lý thuyết 0.15. So sánh:

| Chiến lược | Chi phí sai lầm (nghìn đồng) |
|---|---|
| Không làm gì (bỏ sót toàn bộ 318 người rời: $318\times400$) | 127.200 |
| Liên hệ tất cả 900 khách (582 FP $\times$ 60) | 34.920 |
| Mô hình, ngưỡng 0.10 | 30.740 |
| Mô hình, ngưỡng 0.30 | 48.260 |
| Mô hình, ngưỡng 0.50 | 77.460 |

Điểm đáng chú ý: ngưỡng 0.5 tồi hơn "liên hệ tất cả" vì bỏ sót quá nhiều ($V$ lớn gấp 6,7 lần $C$). Khi $V\gg C$, nên ưu tiên recall. Mô hình chỉ thắng "liên hệ tất cả" với biên mỏng (30.740 so với 34.920, tiết kiệm 4.180 nghìn, khoảng 12%) vì voucher rẻ so với giá trị khách. **Mô hình dự đoán chỉ hấp dẫn khi hành động tốn kém**: gọi điện 10 phút, tặng quà lớn, giảm hạn mức.

#### 2.10.3. Lợi ích kỳ vọng với $s=0{,}5$

Sắp khách theo điểm giảm dần, mời lần lượt cho tới khi lợi ích biên $p\cdot s\cdot V - C$ hết dương. Kết quả L1: $k^{*}=394$ khách (khớp ngưỡng 0.30), lợi ích kỳ vọng **17.978 nghìn**; trên nhãn thật của test lợi ích thực tại $k^{*}$ là **20.960 nghìn**, trong khi mời cả 900 khách chỉ được **9.600 nghìn**. Thực tế (20.960) cao hơn kỳ vọng (17.978) vì mô hình đánh giá thấp tỷ lệ rời của test (mục 2.7.4): calibration ảnh hưởng trực tiếp đến tiền.

### 2.11. Drift và giám sát mô hình khi chạy thật

**Vấn đề**: mô hình học từ quá khứ, nhưng thế giới đổi (khuyến mãi mới, đối thủ mở cửa, sau Tết, thay đổi giá). Hiệu năng giảm âm thầm.

| Loại drift | Nghĩa | Ví dụ |
|---|---|---|
| Drift dữ liệu đầu vào (covariate) | Phân phối đặc trưng đổi | Khách mua thưa hơn: `recency` tăng |
| Drift nhãn (prior) | Tỷ lệ sự kiện đổi | Tỷ lệ rời tăng 30% → 35% |
| Drift khái niệm (concept) | Quan hệ đặc trưng-nhãn đổi | Khiếu nại trước đây dự báo rời nhưng nay do chính sách đổi trả mới thì không |

**PSI (Population Stability Index)**: chia đặc trưng thành nhóm theo phân vị của dữ liệu huấn luyện, so tỷ trọng mỗi nhóm giữa huấn luyện ($a_i$) và hiện tại ($b_i$):

$$\text{PSI} = \sum_i (b_i - a_i)\ln\frac{b_i}{a_i}$$

Quy ước kinh nghiệm (từ thực hành tín dụng): $<0{,}1$ ổn định; $0{,}1-0{,}25$ chú ý; $>0{,}25$ thay đổi lớn (chỉ là ngưỡng thực hành, không phải định lý).

**Mã L3 (đã chạy)**, mô phỏng một tháng khách mua thưa hơn (`recency` trung bình 35 thay vì 25 ngày): PSI của `recency` giữa train và test cùng quy trình chỉ 0.021 (ổn định), còn so với tháng mới là **0.119** ("chú ý"). Điểm giáo dục: ở tháng mới, mô hình dự đoán trung bình 0.375, thực tế 0.387, AUC 0.805: **mô hình vẫn hoạt động** vì quan hệ đặc trưng-nhãn không đổi, chỉ phân phối đầu vào dịch. PSI cảnh báo, nhưng chỉ số hiệu năng thật (khi nhãn có mặt) mới quyết định tái huấn luyện. Vì nhãn rời bỏ chỉ biết sau 60 ngày, cần giám sát cả **chỉ số sớm** (PSI, tỷ lệ gắn cờ) lẫn **chỉ số muộn** (AUC, calibration khi có nhãn).

Lịch giám sát gợi ý cho SME:

| Tần suất | Việc |
|---|---|
| Hàng tuần/tháng | Tỷ lệ gắn cờ, phân phối điểm, PSI vài đặc trưng chính, tỷ lệ thiếu dữ liệu |
| Khi nhãn về | AUC, Brier, calibration theo nhóm, chi phí sai thực tế |
| Hàng quý hoặc khi PSI > 0.25 | Tái huấn luyện trên cửa sổ gần nhất, so với mô hình cũ trên cùng tập test |
| Khi thay đổi lớn (giá, kênh, chính sách) | Kiểm tra thủ công; giả định cũ có thể không còn |

### 2.12. Rủi ro mô hình: dữ liệu nhỏ của SME và overfitting

Với vài trăm đến vài nghìn dòng dữ liệu, phương sai là kẻ thù: mô hình học cả nhiễu.

**Kết quả L3** (120 khách để học, 900 để kiểm tra; 4 đặc trưng thật hoặc thêm 30 đặc trưng nhiễu ngẫu nhiên):

| Cấu hình (n=120) | AUC train | AUC test |
|---|---|---|
| 4 đặc trưng thật, L2=1 | 0.715 | 0.739 |
| 34 đặc trưng (30 nhiễu), L2 yếu (0,01) | **0.864** | **0.644** |
| 34 đặc trưng (30 nhiễu), L2 mạnh (30) | 0.851 | 0.657 |

Thêm đặc trưng vô nghĩa **tăng** điểm train 0.715 → 0.864 nhưng **giảm** điểm test 0.739 → 0.644. Điểm train tốt hơn không nói lên điều gì. Phạt mạnh giúp chút (0.657) nhưng không cứu được: giải pháp tốt nhất là **ít đặc trưng có cơ sở kinh doanh**.

Quy tắc kinh nghiệm cho dữ liệu nhỏ:

1. Ít nhất khoảng 10-20 sự kiện (người rời) cho mỗi đặc trưng đưa vào hồi quy logistic (quy ước kinh nghiệm EPV, không phải định luật).
2. Luôn báo cáo **khoảng bất định** của chỉ số (bootstrap): AUC 0.771 có khoảng [0.738; 0.803].
3. Ưu tiên mô hình đơn giản, có thể giải thích; so với baseline và quy tắc chuyên gia ("không mua 45 ngày thì gọi").
4. Không dùng mô hình phức tạp (rừng ngẫu nhiên, mạng nơ-ron; file 07) khi chưa vượt rõ logistic trên backtest.
5. Ghi lại phiên bản dữ liệu, mã, tham số, ngày huấn luyện để tái lập.
6. Mô hình dự đoán không thay cho phán đoán của người am hiểu khách hàng; dùng như danh sách ưu tiên, không như quyết định tự động.

### 2.13. Đạo đức: thiên kiến, công bằng và dữ liệu cá nhân

#### 2.13.1. Thiên kiến và công bằng

Mô hình học từ lịch sử nên lặp lại thiên kiến của lịch sử: nếu trước đây ít chăm sóc một nhóm khách, họ ít có dữ liệu tốt và mô hình đánh giá họ kém. Cần kiểm tra hiệu năng và tỷ lệ gắn cờ **theo nhóm**.

Kết quả L3 ở ngưỡng 0.3, so sánh nhóm có và không có khiếu nại:

| Nhóm | n | Tỷ lệ bị gắn cờ | Recall | Tỷ lệ báo động nhầm (FPR) |
|---|---|---|---|---|
| Không khiếu nại | 798 | 0.401 | 0.657 | 0.269 |
| Có khiếu nại | 102 | 0.725 | 0.957 | 0.527 |

Nhóm có khiếu nại bị gắn cờ nhiều gấp 1,8 lần và FPR gấp đôi: khách từng phàn nàn bị "tặng voucher dư" nhiều hơn là hệ quả vô hại. Nhưng với **thanh toán chậm** hay **tín dụng**, cùng cơ chế có thể là bất lợi thật (bị từ chối, bị siết hạn mức) cho nhóm nào đó. Hãy tự hỏi: (1) đặc trưng nào là đại diện (proxy) gián tiếp cho giới tính, độ tuổi, vùng, dân tộc, tôn giáo? (2) hậu quả của gắn cờ với từng nhóm có ngang nhau không? (3) có cơ chế khiếu nại và con người xem lại không?

#### 2.13.2. Dữ liệu cá nhân (Việt Nam)

Dự đoán hành vi khách hàng là dạng **xử lý và hồ sơ hóa dữ liệu cá nhân**. Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 và Nghị định 356/2025 (thay Nghị định 13/2023) là khung pháp lý cần đối chiếu; chi tiết xem `../9-business-law-and-ethics/07-data-privacy.md` (**cần đối chiếu văn bản hiện hành** về căn cứ pháp lý, sự đồng ý, mục đích, quyền của chủ thể, đánh giá tác động). Nguyên tắc thực hành:

| Nguyên tắc | Áp dụng |
|---|---|
| Giới hạn mục đích | Dữ liệu thu để bán hàng/CSKH, không đem dùng cho mục đích không nói rõ |
| Tối thiểu hóa | Chỉ thu và giữ đặc trưng cần cho quyết định; xóa khi hết mục đích |
| Ẩn danh/mã hóa | Tách danh tính khỏi bảng đặc trưng khi huấn luyện; dùng mã khách thay tên, số điện thoại |
| Minh bạch | Nói với khách có dùng dữ liệu mua hàng để cá nhân hóa ưu đãi |
| Dữ liệu nhạy cảm | Tránh dùng dữ liệu sức khỏe, tài chính cá nhân, con nhỏ (ví dụ shop mẹ và bé: tuổi con là dữ liệu nhạy cảm cần xin phép rõ ràng) |
| Con người trong vòng lặp | Quyết định gây bất lợi đáng kể cho người dùng không để mô hình tự quyết hoàn toàn |

#### 2.13.3. Mã kiểm tra rò rỉ, overfitting, drift, công bằng (L3, đã chạy)

Mã dùng lại dữ liệu và hàm của L1 (`exec` đọc L1 tới hết bước 2, nên cần lưu L1 thành `L1_churn.py` cùng thư mục). Kết quả ở mục 2.3.3, 2.11, 2.12 và 2.13.1 lấy từ đầu ra này.

```python
import numpy as np
exec(open('L1_churn.py').read().split("# ---------- 3.")[0])   # dùng lại dữ liệu + hàm từ L1 (tới hết bước 2)

# ---------- A. Rò rỉ dữ liệu: thêm đặc trưng "đã mở ticket hủy dịch vụ" (chỉ có SAU khi khách quyết định rời) ----------
leak = np.where(y == 1, rng.binomial(1, 0.8, n), rng.binomial(1, 0.03, n)).astype(float)
XL = np.column_stack([X, leak])
def fit_generic(A, t, l2, iters=40):
    m_, s_ = A.mean(0), A.std(0)
    D = np.column_stack([np.ones(len(A)), (A - m_)/s_]); w_ = np.zeros(D.shape[1])
    R = l2*np.eye(D.shape[1]); R[0, 0] = 0
    for _ in range(iters):
        p = 1/(1 + np.exp(-D @ w_)); g = D.T @ (p - t) + R @ w_
        H = (D*(p*(1-p))[:, None]).T @ D + R; w_ -= np.linalg.solve(H, g)
    return lambda B: 1/(1 + np.exp(-np.column_stack([np.ones(len(B)), (B - m_)/s_]) @ w_))
f_leak = fit_generic(XL[:cut], ytr, 1.0)
print("AUC test CÓ rò rỉ:", auc(yte, f_leak(XL[cut:])).round(3), "(so với 0.771 khi sạch)")

# ---------- B. Dữ liệu nhỏ + nhiều đặc trưng nhiễu -> overfitting ----------
noise = np.random.default_rng(7).normal(size=(n, 30))
XN = np.column_stack([X, noise])
for cols, l2, name in ((slice(0, 4), 1.0, "4 đặc trưng thật, L2=1"),
                       (slice(0, 34), 0.01, "34 đặc trưng, L2 yếu"),
                       (slice(0, 34), 30.0, "34 đặc trưng, L2 mạnh")):
    f = fit_generic(XN[:120, cols], y[:120], l2)          # chỉ 120 khách để học
    print(f"n=120, {name}: AUC train {auc(y[:120], f(XN[:120, cols])):.3f} | test {auc(yte, f(XN[cut:, cols])):.3f}")

# ---------- C. Drift: PSI và hiệu năng khi 'recency' dịch chuyển ----------
def psi(a, b, bins=10):
    e = np.quantile(a, np.linspace(0, 1, bins+1)); e[0], e[-1] = -np.inf, np.inf
    pa = np.clip(np.histogram(a, e)[0]/len(a), 1e-4, None)
    pb = np.clip(np.histogram(b, e)[0]/len(b), 1e-4, None)
    return ((pb - pa)*np.log(pb/pa)).sum()
r2 = np.random.default_rng(11); m = 900                      # "tháng mới": khách ít quay lại hơn
t2 = r2.gamma(3.0, 4.0, m).round(1); o2 = r2.poisson(6, m).astype(float)
rc2 = r2.exponential(35, m).round(0); c2 = r2.binomial(1, .12, m).astype(float)
z2 = -0.2 - 0.05*t2 - 0.35*o2 + 0.035*rc2 + 1.1*c2 + 1.0
y2 = r2.binomial(1, 1/(1 + np.exp(-z2))); X2 = np.column_stack([t2, o2, rc2, c2])
p2 = predict(w if 'w' in dir() else fit_logit(Xtr, ytr), X2)
print("PSI recency train vs test (cùng quy trình):", psi(Xtr[:, 2], Xte[:, 2]).round(3))
print("PSI recency train vs tháng mới:", psi(Xtr[:, 2], rc2).round(3))
print("Tháng mới: dự đoán TB", p2.mean().round(3), "thực tế", y2.mean().round(3), "AUC", auc(y2, p2).round(3))

# ---------- D. Công bằng: so nhóm có/không khiếu nại tại ngưỡng 0.3 ----------
w = fit_logit(Xtr, ytr); pte = predict(w, Xte)
for gname, gv in (("không khiếu nại", 0), ("có khiếu nại", 1)):
    mk = Xte[:, 3] == gv; pred = pte[mk] >= 0.3; tt = yte[mk]
    print(f"{gname}: n={mk.sum()}, tỷ lệ bị gắn cờ {pred.mean():.3f}, recall {(pred & (tt==1)).sum()/tt.sum():.3f}, "
          f"tỷ lệ báo động nhầm {(pred & (tt==0)).sum()/(tt==0).sum():.3f}")
```

**Đầu ra thật:**

```text
AUC test CÓ rò rỉ: 0.947 (so với 0.771 khi sạch)
n=120, 4 đặc trưng thật, L2=1: AUC train 0.715 | test 0.739
n=120, 34 đặc trưng, L2 yếu: AUC train 0.864 | test 0.644
n=120, 34 đặc trưng, L2 mạnh: AUC train 0.851 | test 0.657
PSI recency train vs test (cùng quy trình): 0.021
PSI recency train vs tháng mới: 0.119
Tháng mới: dự đoán TB 0.375 thực tế 0.387 AUC 0.805
không khiếu nại: n=798, tỷ lệ bị gắn cờ 0.401, recall 0.657, tỷ lệ báo động nhầm 0.269
có khiếu nại: n=102, tỷ lệ bị gắn cờ 0.725, recall 0.957, tỷ lệ báo động nhầm 0.527
```

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Netflix dùng mô hình dự đoán để giữ chân thuê bao (số liệu do công ty tự công bố)

#### Bối cảnh

Netflix là dịch vụ thuê bao: doanh thu đến từ việc người dùng **không hủy** mỗi tháng. Gomez-Uribe và Hunt (Netflix, bài đăng trên ACM Transactions on Management Information Systems, 2016) mô tả hệ thống gợi ý và cá nhân hóa như công cụ để người dùng tìm được nội dung muốn xem nhanh, từ đó giảm hủy thuê bao. Họ viết rằng người dùng thường mất hứng sau khoảng 60-90 giây chọn, sau khi lướt 10-20 tiêu đề.

#### Dữ liệu

| Dữ kiện | Nội dung | Mức kiểm chứng |
|---|---|---|
| Tuyên bố của bài báo | Tác động kết hợp của cá nhân hóa và gợi ý tiết kiệm cho Netflix trên 1 tỷ USD mỗi năm | **Công ty tự công bố**, không có dữ liệu gốc kiểm toán; tôi tra qua báo chí tổng hợp (Business Insider, Motley Fool, Nasdaq, 2016), chưa đọc bản gốc của bài báo |
| Hạn chế được nêu | Tỷ lệ giữ chân vốn đã cao, nên cải thiện dù 0,1 điểm phần trăm cũng là rất đáng kể | Trích lại qua báo chí |
| Nghi ngờ bên ngoài | Con số 1 tỷ USD khó kiểm tra và có thể phóng đại (Tubefilter 2016) | Ý kiến bên ngoài |

#### Phân tích từng bước (tính minh họa, không phải số liệu Netflix)

**Bước 1: Vì sao một cải thiện rất nhỏ có giá trị lớn.** Với tỷ lệ hủy hằng tháng $c$, vòng đời kỳ vọng của một thuê bao (mô hình hình học) là $1/c$ tháng. Giả định minh họa: churn tháng 2,0% → vòng đời $1/0{,}020=50{,}0$ tháng. Giảm còn 1,9% (chỉ 0,1 điểm phần trăm) → $1/0{,}019=52{,}6$ tháng, tăng $52{,}6/50{,}0-1=5{,}26\%$ vòng đời, tức khoảng 5,3% giá trị doanh thu trọn đời trên mỗi thuê bao, mà không cần thêm thuê bao nào. Giảm xuống 1,5% thì vòng đời $66{,}7$ tháng. Đây là lý do một mô hình dự đoán/gợi ý tăng nhẹ lượng giữ chân vẫn tạo giá trị lớn ở quy mô lớn.

**Bước 2: Mô hình dự đoán dùng thế nào.** Điểm cốt lõi không phải thuật toán mà **vòng lặp quyết định**: dự đoán nội dung người dùng sẽ xem → hiển thị đúng chỗ → đo hành vi → cập nhật mô hình. Netflix cũng chạy A/B test để đo hiệu quả (file 08), vì mô hình dự đoán không tự chứng minh nhân quả.

**Bước 3: Chỉ số đánh giá.** Mục tiêu kinh doanh (giữ chân) khác chỉ số mô hình (độ chính xác dự đoán xem). Phải nối chỉ số kỹ thuật với chỉ số kinh doanh bằng thí nghiệm, không giả định chúng tương quan.

#### Diễn giải kinh doanh

Giá trị của dự đoán nằm ở **thay đổi hành vi hệ thống** (người dùng thấy đúng nội dung) chứ không ở độ chính xác tuyệt đối. Con số "1 tỷ USD" là ước lượng nội bộ của công ty, nên dùng như minh chứng về **hướng và bậc độ lớn**, không như bằng chứng định lượng.

#### Bài học và hành động

1. Gắn mô hình vào **một quyết định** và **một chỉ số kinh doanh** (churn), không chỉ vào chỉ số kỹ thuật.
2. Tính giá trị của cải thiện nhỏ bằng vòng đời kỳ vọng (công thức $1/c$) trước khi chê mức cải thiện "chỉ vài phần trăm".
3. Luôn có thí nghiệm để đo tác động thật (file 08).
4. Với SME: học nguyên tắc, không học quy mô; mô hình logistic đơn giản trên dữ liệu mua hàng đã đủ cho bước đầu (mục 3.3).

### 3.2. Case study thất bại: Zillow Offers (2021) và rủi ro khi dùng dự đoán để mua với biên mỏng

#### Bối cảnh

Zillow Offers là mảng mua nhà bằng tiền mặt, sửa sang và bán lại ("iBuying"), dựa trên mô hình định giá tự động (Zestimate và các mô hình nội bộ). Ngày 2/11/2021 công ty công bố ngừng mảng này.

#### Dữ liệu công bố (SEC và thông cáo của Zillow, tra tháng 12/2026)

| Sự kiện | Số liệu | Nguồn |
|---|---|---|
| Ghi giảm giá trị hàng tồn kho Q3/2021 | 304,4 triệu USD, do mua nhà ở mức giá cao hơn ước tính giá bán tương lai sau chi phí bán | Form 8-K / 10-Q của Zillow Group, quý 3/2021 |
| Quyết định | Ngừng Zillow Offers; giảm khoảng 25% nhân sự | Thông cáo Zillow ngày 2/11/2021; NPR cùng ngày |
| Ghi giảm cả năm 2021 | 407,9 triệu USD | Form 10-K năm 2021 |
| Lý do công ty nêu | Giá nhà khó dự đoán, giới hạn năng lực vận hành; CEO nói công ty chưa dự báo giá nhà đủ chính xác để vận hành mảng này an toàn | Thông cáo và báo chí |

Nhận định "thuật toán trả giá quá cao" xuất hiện trong báo chí; đây là diễn giải của người ngoài, không phải kết luận chính thức đã kiểm chứng. Tôi cũng chưa phân tách được phần do mô hình và phần do vận hành, thị trường.

#### Phân tích từng bước (mô phỏng giả định minh họa, không phải số liệu Zillow)

Bài toán mua bán có **lựa chọn không cân xứng**: người bán chỉ chấp nhận khi giá chào cao hơn giá sàn của họ, nên các thương vụ thực sự xảy ra là những vụ mô hình **ước lượng quá cao**. Mô phỏng (mã L4, seed 99, 200.000 thương vụ): giá thật $V=100$; ước lượng của mô hình không thiên lệch, sai số chuẩn 4%; giá sàn người bán dao động 5% quanh giá thật; chi phí cải tạo, nắm giữ, bán bằng 1,5% $V$. Mua với mức mặc cả $d$ so với ước lượng.

```python
import numpy as np
# Mô phỏng "lời nguyền người thắng" (winner's curse) - GIẢ ĐỊNH MINH HỌA, không phải dữ liệu Zillow
rng = np.random.default_rng(99)
N = 200_000
V = 100.0                                   # giá trị thật (đơn vị tương đối)
model = V*(1 + rng.normal(0, 0.04, N))      # ước lượng của mô hình: sai số 4%, KHÔNG thiên lệch
seller = V*(1 + rng.normal(0, 0.05, N))     # giá sàn người bán chấp nhận: dao động 5% quanh giá thật
for disc in (0.05, 0.03, 0.00, -0.02):      # mức "mặc cả" so với ước lượng; âm = trả cao hơn ước lượng để thắng nhiều thương vụ
    offer = model*(1 - disc)
    deal = offer >= seller                  # người bán chỉ chấp nhận nếu offer >= giá sàn
    cost = 0.015*V                          # chi phí cải tạo, nắm giữ, bán (1,5% giá trị) - giả định
    profit = V - offer[deal] - cost
    print(f"mặc cả {disc:+.0%}: tỷ lệ thương vụ {deal.mean():.1%}, lãi TB/thương vụ {profit.mean():+.2f}, "
          f"tỷ lệ lỗ {np.mean(profit<0):.1%}, ước lượng TB của vụ đã mua so với giá thật {np.mean(model[deal]/V-1):+.2%}")
# giá trị kỳ vọng thời gian sống khi giảm churn tháng
for c in (0.020, 0.019, 0.015):
    print(f"churn tháng {c:.1%}: vòng đời kỳ vọng 1/c = {1/c:.1f} tháng")
print("tăng vòng đời khi 2.0% -> 1.9%:", round((1/0.019)/(1/0.02)-1, 4))
```

**Đầu ra thật:**

```text
mặc cả +5%: tỷ lệ thương vụ 21.3%, lãi TB/thương vụ +0.39, tỷ lệ lỗ 45.0%, ước lượng TB của vụ đã mua so với giá thật +3.27%
mặc cả +3%: tỷ lệ thương vụ 31.9%, lãi TB/thương vụ -1.15, tỷ lệ lỗ 63.4%, ước lượng TB của vụ đã mua so với giá thật +2.73%
mặc cả +0%: tỷ lệ thương vụ 50.1%, lãi TB/thương vụ -3.48, tỷ lệ lỗ 84.4%, ước lượng TB của vụ đã mua so với giá thật +1.98%
mặc cả -2%: tỷ lệ thương vụ 62.2%, lãi TB/thương vụ -5.07, tỷ lệ lỗ 92.4%, ước lượng TB của vụ đã mua so với giá thật +1.53%
churn tháng 2.0%: vòng đời kỳ vọng 1/c = 50.0 tháng
churn tháng 1.9%: vòng đời kỳ vọng 1/c = 52.6 tháng
churn tháng 1.5%: vòng đời kỳ vọng 1/c = 66.7 tháng
tăng vòng đời khi 2.0% -> 1.9%: 0.0526
```

| Mặc cả so với ước lượng | Tỷ lệ thương vụ thành | Lãi TB/thương vụ | Tỷ lệ lỗ | Ước lượng TB của vụ đã mua so với giá thật |
|---|---|---|---|---|
| 5% | 21,3% | +0,39 | 45,0% | +3,27% |
| 3% | 31,9% | -1,15 | 63,4% | +2,73% |
| 0% | 50,1% | -3,48 | 84,4% | +1,98% |
| -2% (trả cao hơn để thắng nhiều) | 62,2% | -5,07 | 92,4% | +1,53% |

**Diễn giải**: dù mô hình không thiên lệch trên toàn thị trường, trong nhóm vụ **đã mua được**, ước lượng cao hơn giá thật trung bình 2-3,3% (thiên lệch lựa chọn, "lời nguyền người thắng"). Trên giấy, biên mặc cả 5% trừ 1,5% chi phí còn 3,5%; nhưng giá trị ước lượng của các căn mua được bị thổi lên 3,27% (103,27 so với giá thật 100), nên lãi thực là $100 - 103{,}27\times 0{,}95 - 1{,}5 \approx +0{,}39$ (không phải 3,5 - 3,27, vì mức mặc cả 5% áp lên con số ước lượng đã bị thổi phồng). Khi ép tăng quy mô bằng cách trả cao hơn (hàng cuối), lỗ gần như chắc chắn.

#### Diễn giải kinh doanh

Sai số dự đoán vừa phải (4%) đủ để xóa biên lợi nhuận (vài phần trăm). Sai lầm không nằm ở chỗ "mô hình dở" mà ở chỗ **sai số và biên cùng bậc độ lớn**, cộng với thiên lệch lựa chọn và áp lực mở rộng quy mô.

#### Bài học và hành động

1. So sánh **sai số dự đoán điển hình** (MAE, WAPE) với **biên lợi nhuận**: nếu cùng bậc thì dự đoán đơn lẻ không đủ để đặt cược lớn.
2. Đánh giá mô hình trên **tập vụ thực sự thực hiện** (đã bị lọc), không chỉ trên tập toàn thị trường.
3. Đặt giới hạn rủi ro (số thương vụ, tổng vốn) và dừng lỗ sớm; mở rộng chỉ khi backtest theo thời gian vẫn đạt.
4. Cảnh báo sớm khi môi trường đổi (drift, mục 2.11): giá nhà thay đổi nhanh đúng lúc cần mô hình ổn định nhất.

### 3.3. Case study SME Việt Nam: shop "Tiệm Mầm Nhỏ" dự đoán khách rời bỏ để chia nguồn lực chăm sóc (giả định minh họa)

#### Bối cảnh

Tiệm Mầm Nhỏ (giả định) là shop mẹ và bé ở TP.HCM, bán tã, sữa, đồ chơi; có cửa hàng và Zalo OA. Dữ liệu từ POS và hóa đơn điện tử: 3.000 khách có thẻ tích điểm. Chủ shop và 2 nhân viên CSKH không thể gọi hết; muốn biết nên ưu tiên ai trong tháng này. Nhãn "rời bỏ": không mua trong 60 ngày sau ngày chốt (chu kỳ mua thông thường của tã sữa dưới 30 ngày). Lưu ý đây là **dữ liệu giả lập** do seed 42 sinh ra (mã L1), mọi số liệu là giả định minh họa.

#### Dữ liệu và thiết kế

| Hạng mục | Quyết định |
|---|---|
| Đơn vị | Một khách hàng tại ngày chốt |
| Đặc trưng | tenure (tháng), số đơn 90 ngày, số ngày từ đơn cuối, có khiếu nại 90 ngày |
| Chia dữ liệu | 2.100 khách đầu làm train, 900 khách sau làm test (theo thứ tự thời gian) |
| Giá trị một khách giữ được | V = 400.000 đồng biên lợi nhuận 60 ngày tới (giả định) |
| Hành động | Đỏ: nhân viên gọi (50.000 đồng/khách, giữ chân 40%); Vàng: Zalo kèm voucher (30.000 đồng, giữ chân 25%); Xanh: không làm gì (hiệu quả giữ chân là giả định, cần đo bằng A/B test, file 08) |

#### Phân tích từng bước

**Bước 1: Dựng và kiểm tra mô hình.** Chạy mã L1 (mục 2.6): hồi quy logistic có phạt L2. Kết quả: AUC test 0.771 (khoảng bootstrap 0.738-0.803), Brier 0.1813 so với 0.2308 của baseline. Hệ số hợp logic: mua nhiều thì ít rời (odds ratio 0.43 mỗi +1 SD), lâu chưa mua thì dễ rời (2.60). Không có đặc trưng nào gây nghi ngờ rò rỉ (AUC không bất thường).

**Bước 2: Chia nhóm theo ngưỡng.** Dùng ngưỡng 0.5 và 0.3 cho điểm số (mã L5, đọc lại dữ liệu và hàm của L1 như L3). Mã:

```python
exec(open('L1_churn.py').read().split("# ---------- 3.")[0])
w = fit_logit(Xtr, ytr); pte = predict(w, Xte)
groups = {"Đỏ  (p>=0.5)": pte>=0.5, "Vàng (0.3<=p<0.5)": (pte>=0.3)&(pte<0.5), "Xanh (p<0.3)": pte<0.3}
tot=0
for g,m in groups.items():
    print(f"{g}: n={m.sum()}, tỷ lệ rời thực tế {yte[m].mean():.3f}, số người rời {yte[m].sum()}")
# Kịch bản: đỏ gọi điện (chi phí 50k/khách, hiệu quả giữ chân 40%), vàng Zalo + voucher (30k, hiệu quả 25%), xanh không làm gì; V=400k
V=400
for g,cost,s in (("Đỏ  (p>=0.5)",50,0.40),("Vàng (0.3<=p<0.5)",30,0.25)):
    m=groups[g]; saved=yte[m].sum()*s; gain=saved*V-m.sum()*cost
    print(f"{g}: chi phí {m.sum()*cost:.0f}k, khách giữ được kỳ vọng {saved:.1f}, lợi ích gộp {saved*V:.0f}k, ròng {gain:.0f}k")
# so sánh: làm cùng một việc cho TẤT CẢ 900 khách
for nm,cost,s in (("Gọi điện tất cả",50,0.40),("Voucher Zalo tất cả",30,0.25)):
    saved=yte.sum()*s; print(f"{nm}: chi phí {900*cost}k, ròng {saved*V-900*cost:.0f}k")
```

Kết quả trên test 900 khách:

```text
Đỏ  (p>=0.5): n=183, tỷ lệ rời thực tế 0.721, số người rời 132
Vàng (0.3<=p<0.5): n=211, tỷ lệ rời thực tế 0.431, số người rời 91
Xanh (p<0.3): n=506, tỷ lệ rời thực tế 0.188, số người rời 95
Đỏ  (p>=0.5): chi phí 9150k, khách giữ được kỳ vọng 52.8, lợi ích gộp 21120k, ròng 11970k
Vàng (0.3<=p<0.5): chi phí 6330k, khách giữ được kỳ vọng 22.8, lợi ích gộp 9100k, ròng 2770k
Gọi điện tất cả: chi phí 45000k, ròng 5880k
Voucher Zalo tất cả: chi phí 27000k, ròng 4800k
```

| Nhóm | Số khách | Tỷ lệ rời thực tế | Số người rời |
|---|---|---|---|
| Đỏ (p ≥ 0.5) | 183 | 72,1% | 132 |
| Vàng (0.3 ≤ p < 0.5) | 211 | 43,1% | 91 |
| Xanh (p < 0.3) | 506 | 18,8% | 95 |

Phân nhóm tách được: nhóm đỏ rời gấp gần 4 lần nhóm xanh (72,1% so với 18,8%).

**Bước 3: Tính lợi ích kinh tế từng nhóm.**

- Đỏ: chi phí $183\times50=9.150$ nghìn; khách giữ được kỳ vọng $132\times0{,}40=52{,}8$; lợi ích gộp $52{,}8\times400=21.120$ nghìn; **ròng +11.970 nghìn**.
- Vàng: chi phí $211\times30=6.330$ nghìn; giữ được $91\times0{,}25=22{,}75$ khách; lợi ích gộp $9.100$ nghìn; **ròng +2.770 nghìn**.
- Xanh: không chi, bỏ qua 95 người rời (rủi ro đã chấp nhận).

So sánh với "làm một việc cho tất cả 900 khách": gọi điện tất cả tốn 45.000 nghìn, ròng $+5.880$ nghìn; voucher Zalo tất cả tốn 27.000 nghìn, ròng $+4.800$ nghìn. Chiến lược phân tầng (đỏ + vàng) cho ròng $11.970+2.770=14.740$ nghìn với chi phí chỉ $15.480$ nghìn: gấp khoảng 2,5 lần "gọi tất cả" về lợi ích ròng (14.740 so với 5.880).

**Bước 4: Kiểm tra công bằng và rò rỉ.** Nhóm có khiếu nại bị gắn cờ nhiều gấp 1,8 lần (mục 2.13.1): chấp nhận được vì hành động là chăm sóc thêm, không phải từ chối dịch vụ; vẫn ghi vào quy trình. Thử thêm đặc trưng "đã mở yêu cầu hủy thẻ tích điểm" làm AUC nhảy lên 0.947: loại khỏi mô hình (rò rỉ).

**Bước 5: Triển khai và giám sát.** Chạy lại điểm số đầu mỗi tháng; theo dõi PSI của `recency` (ngưỡng chú ý 0.1); khi nhãn 60 ngày về, tính lại AUC và calibration; tái huấn luyện theo quý.

#### Diễn giải kinh doanh

Mô hình AUC 0.77 không "dự đoán chính xác" từng khách, nhưng đủ để **chia nguồn lực**: dồn công sức đắt (gọi điện) vào nhóm xác suất cao. Lợi ích ròng nằm ở việc **không làm** với nhóm xanh và **không phí** hành động đắt cho nhóm vàng.

#### Bài học và hành động

1. Bắt đầu bằng logistic 4-6 đặc trưng, đủ dùng, dễ giải thích cho nhân viên.
2. Hành động và chi phí quyết định ngưỡng; ngưỡng 0.5 mặc định là sai ở shop này (ngưỡng tối ưu theo chi phí thấp hơn nhiều, mục 2.10).
3. **Bắt buộc đo hiệu quả giữ chân thật bằng A/B test** (giữ lại 10% nhóm đỏ không can thiệp làm đối chứng): các tỷ lệ 40% và 25% ở trên chỉ là giả định.
4. Dữ liệu thật của SME nhỏ hơn nhiều: nếu có dưới vài trăm khách và dưới ~50 sự kiện rời bỏ, dùng quy tắc (không mua trên 45 ngày thì gọi) thay mô hình (mục 2.12).
5. Chỉ dùng dữ liệu khách đã có căn cứ pháp lý và thông báo rõ mục đích (mục 2.13.2).

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 4 giai đoạn

| Giai đoạn | Việc | Công cụ | Điều kiện đủ dữ liệu |
|---|---|---|---|
| 0. Nền | Làm sạch POS/hóa đơn điện tử, thống nhất định nghĩa khách, đơn, hoàn trả | Excel/Google Sheets | 6-12 tháng dữ liệu |
| 1. Baseline và quy tắc | Naive/seasonal naive; quy tắc "không mua N ngày thì gọi"; đo WAPE | Excel (FORECAST.ETS), Sheets | Từ vài chục điểm dữ liệu |
| 2. Mô hình đơn giản | Logistic cho 1 bài toán (churn hoặc lead), Holt-Winters cho 1 nhóm hàng | Python (numpy/pandas) | ≥ 500-1.000 khách, ≥ 50 sự kiện |
| 3. Vận hành | Chấm điểm định kỳ, dashboard, A/B test, giám sát | Looker Studio/Power BI + Python | Quy trình, người chịu trách nhiệm |

**Lưu ý**: nhiều SME chỉ cần giai đoạn 0-1 mà vẫn cải thiện lớn (giảm hết hàng, giảm tồn đọng). Đừng nhảy sang giai đoạn 2-3 chỉ vì "AI đang thịnh hành".

### 4.2. Ứng dụng theo loại hình

| Loại hình | Bài toán dự đoán ưu tiên | Đặc trưng khả dụng | Hành động gắn kèm |
|---|---|---|---|
| Quán cà phê/F&B | Lượng khách theo giờ/ngày, nguyên liệu | POS theo giờ, thời tiết, lịch lễ | Định mức nguyên liệu, xếp ca |
| Cửa hàng bán lẻ/mẹ và bé | Rời bỏ khách tích điểm, nhu cầu theo SKU | POS, Zalo OA | Chăm sóc theo nhóm, nhập hàng |
| Thương mại điện tử | Tỷ lệ hoàn đơn, chuyển đổi, nhu cầu theo chiến dịch | Sàn/Haravan, quảng cáo | Cảnh báo đơn rủi ro, lên kế hoạch tồn |
| B2B/dịch vụ | Lead scoring, thanh toán chậm | CRM, công nợ | Ưu tiên gọi, nhắc nợ sớm |

### 4.3. Sai lầm thường gặp (Common mistakes)

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Không có quyết định đi kèm | Báo cáo đẹp, không dùng | Định nghĩa hành động trước (mục 2.1) |
| Chia dữ liệu ngẫu nhiên, rò rỉ tương lai | Điểm cao giả, thất bại khi chạy thật | Chia theo thời gian, kiểm tra từng đặc trưng (2.3) |
| Chỉ nhìn accuracy | Che giấu bỏ sót | Dùng precision/recall, lift, chi phí (2.7, 2.10) |
| Dùng ngưỡng 0.5 | Sai chi phí | Tính theo $C/(sV)$ |
| Không có baseline | Không biết mô hình có hơn không | So với naive/seasonal naive/tỷ lệ nền |
| Dự báo điểm không có khoảng | Nhập thiếu/thừa | Báo khoảng 80% (2.8.5) |
| Quá nhiều đặc trưng trên dữ liệu ít | Overfitting | Ít đặc trưng, phạt L2, bootstrap |
| Coi dự đoán là nhân quả | Can thiệp vô hiệu | A/B test (file 08) |
| Không giám sát | Mô hình hỏng âm thầm | Lịch giám sát (2.11) |
| Bỏ qua dữ liệu cá nhân | Rủi ro pháp lý, mất lòng tin | Mục 2.13.2, file 07-data-privacy |

---

## V. Tools & Templates

### 5.1. Công cụ (giá và giới hạn tra tháng 12/2026; có thể thay đổi, cần xem trang chính thức)

| Công cụ | Dùng cho | Giá / ghi chú | Nguồn tra |
|---|---|---|---|
| Excel / Google Sheets | Baseline, FORECAST.ETS (Excel), vẽ biểu đồ nhanh | Theo gói Microsoft 365 / Google Workspace; Google Sheets có `FORECAST` tuyến tính, không có ETS tích hợp theo hiểu biết của tôi (chưa kiểm tra lại phiên bản hiện hành) | Tham khảo, có thể thay đổi |
| Python (numpy, pandas, scipy) | Mô hình trong tài liệu này | Miễn phí | Mã L1-L5 đã chạy với numpy 1.26, pandas 2.3, scipy 1.17 |
| scikit-learn, statsmodels | Logistic, ARIMA, ETS có kiểm định | Miễn phí | **Chưa chạy thử trong phiên soạn** |
| Power BI Pro | Dashboard điểm rủi ro | 14 USD/người dùng/tháng (thanh toán năm, Mỹ), tăng từ 10 USD từ 1/4/2025; giá vùng khác có thể khác | Trang giá Microsoft Power BI, tra 12/2026; một số trang cũ còn ghi giá cũ |
| Looker Studio | Dashboard miễn phí kết nối Sheets/BigQuery | Bản miễn phí; Pro khoảng 9 USD/người dùng/dự án/tháng. Nguồn thứ cấp cho biết Google đổi tên sản phẩm trong 2026: cần kiểm tra tên và giá hiện hành | Tra qua nguồn thứ cấp, chưa xác nhận trên trang Google |
| Metabase | Dashboard tự lưu trữ | Có bản mã nguồn mở; giá bản Cloud: xem trang chính thức | Chưa tra |

### 5.2. Template Excel/Google Sheets cho baseline và đánh giá

| Ô / công thức | Việc |
|---|---|
| Cột A: kỳ, B: thực tế, C: dự báo | Bảng dự báo |
| `=B2-C2` | Sai số |
| `=ABS(D2)` | Sai số tuyệt đối |
| `=AVERAGE(E:E)` | MAE |
| `=SUM(E:E)/SUM(B:B)` | WAPE |
| `=SQRT(SUMSQ(D:D)/COUNT(D:D))` | RMSE |
| Naive: C3 `=B2` | Giá trị kỳ trước |
| Seasonal naive tuần: C54 `=B2` (cách 52 dòng) | Cùng kỳ năm trước |
| Ngưỡng chi phí: `=C/(s*V)` | Quyết định liên hệ |
| Sheet "Giám sát": ngày, tỷ lệ gắn cờ, PSI, AUC khi có nhãn | Theo dõi hàng tháng |

### 5.3. Mẫu "thẻ mô hình" (Model card) một trang

| Mục | Nội dung |
|---|---|
| Mục đích và quyết định | Dùng để làm gì, ai dùng |
| Dữ liệu | Nguồn, khoảng thời gian, số dòng, định nghĩa nhãn |
| Đặc trưng | Danh sách và thời điểm có |
| Chia dữ liệu và baseline | Cách chia, baseline và kết quả |
| Hiệu năng | AUC/WAPE kèm khoảng bất định, calibration |
| Ngưỡng | Chi phí FP, FN, $s$, ngưỡng chọn |
| Giới hạn | Không dùng cho việc gì, nhóm nào thiếu dữ liệu |
| Công bằng và dữ liệu cá nhân | Kiểm tra theo nhóm, căn cứ pháp lý |
| Giám sát | PSI, tần suất, người chịu trách nhiệm, điều kiện tái huấn luyện |

---

## VI. Bài tập thực hành

**Bài 1 (chỉ số phân loại).** Mô hình gắn cờ 100 khách rời: 40 đúng, 60 sai; bỏ sót 10 người rời; 890 người còn lại ở lại đúng như dự đoán. Tính precision, recall, F1, accuracy. Nhận xét.

**Bài 2 (Brier).** Bốn dự đoán $(p,y)$: $(0{,}9;1),(0{,}2;0),(0{,}7;0),(0{,}4;1)$. Tính điểm Brier.

**Bài 3 (ngưỡng theo chi phí).** Một cuộc gọi chăm sóc tốn 30.000 đồng, khách giữ được mang 250.000 đồng, hiệu quả giữ chân 60%. Tìm ngưỡng xác suất để gọi.

**Bài 4 (sai số dự báo).** Thực tế $(50, 80, 60)$, dự báo $(55, 70, 66)$. Tính MAE, RMSE, MAPE, WAPE.

**Bài 5 (lead scoring).** Tỷ lệ chuyển đổi nền 8%. Lead mở email (+0,5 log-odds). Tính xác suất chuyển đổi.

**Bài 6 (PSI).** Tỷ trọng ba nhóm khi huấn luyện $(0{,}5; 0{,}3; 0{,}2)$, hiện tại $(0{,}3; 0{,}3; 0{,}4)$. Tính PSI và đánh giá.

**Bài 7 (lift).** Top decile gồm 100 khách chứa 60 người rời; toàn bộ 1.000 khách có 300 người rời. Tính lift và gain của decile này.

**Bài 8 (phát hiện rò rỉ).** Mô hình dự đoán khách ký hợp đồng B2B đạt AUC 0.93, đặc trưng mạnh nhất là "đã nhận báo giá chính thức". Nhận xét.

**Bài 9 (case ngắn).** Chủ shop có 180 khách, 22 người rời tháng trước, muốn dựng mô hình 12 đặc trưng. Bạn khuyên gì?

### Đáp án

| Bài | Đáp án |
|---|---|
| 1 | Precision $=40/100=0{,}40$; Recall $=40/(40+10)=0{,}80$; $F_1=80/150=0{,}533$; Accuracy $=(40+890)/1000=0{,}93$. Accuracy 93% che giấu việc 60% số cờ là báo động nhầm; nếu báo động nhầm đắt thì mô hình kém hấp dẫn. |
| 2 | Bình phương lỗi $0{,}01;0{,}04;0{,}49;0{,}36$; Brier $=0{,}90/4=0{,}225$. Dự đoán $0{,}7$ khi kết quả 0 đóng góp nhiều nhất. |
| 3 | $p^{*}=30/(0{,}6\times250)=0{,}20$. Gọi khi $p>0{,}20$. |
| 4 | Sai số $(-5,+10,-6)$; MAE $=21/3=7{,}0$; RMSE $=\sqrt{(25+100+36)/3}=7{,}33$; MAPE $=(0{,}10+0{,}125+0{,}10)/3=10{,}83\%$; WAPE $=21/190=11{,}05\%$. |
| 5 | Logit nền $=\ln(0{,}08/0{,}92)=-2{,}442$; cộng 0,5 thành $-1{,}942$; $p=1/(1+e^{1{,}942})=12{,}5\%$. |
| 6 | PSI $=(-0{,}2)\ln0{,}6+0+0{,}2\ln2=0{,}102+0{,}139=0{,}241$: gần ngưỡng 0,25, cần điều tra nguyên nhân dịch chuyển và kiểm tra hiệu năng thật. |
| 7 | Tỷ lệ rời decile $=0{,}60$, nền $=0{,}30$ → lift $=2{,}0$; gain $=60/300=20\%$. |
| 8 | AUC cao bất thường và đặc trưng xảy ra ngay trước khi ký (gần như hệ quả của sắp ký): rò rỉ/ không có giá trị dự đoán sớm. Bỏ đặc trưng, tính lại AUC ở thời điểm trước khi gửi báo giá. |
| 9 | Chỉ 22 sự kiện: tối đa 1-2 đặc trưng cho logistic theo quy tắc EPV 10-20; ưu tiên quy tắc chuyên gia (ví dụ số ngày từ đơn cuối), thu thêm dữ liệu vài tháng, báo khoảng bất định, không triển khai quyết định tự động. |

Mọi đáp án số ở bảng đã được tính lại bằng Python (numpy) trước khi ghi.

---

## PHỤ LỤC: CHECKLIST PHÂN TÍCH DỰ ĐOÁN TỔNG HỢP

**A. Định nghĩa bài toán**
□ Đã nêu quyết định/hành động sẽ thay đổi nhờ dự đoán
□ Đơn vị phân tích, nhãn, thời điểm dự đoán, chân trời rõ ràng
□ Có chi phí FP, FN và hiệu quả can thiệp $s$ (giả định hoặc đo)

**B. Dữ liệu và đặc trưng**
□ Mọi đặc trưng tồn tại tại thời điểm dự đoán (kiểm tra rò rỉ)
□ Chuẩn hóa chỉ bằng thống kê của tập train
□ Số sự kiện đủ so với số đặc trưng (EPV khoảng 10-20)

**C. Đánh giá**
□ Chia theo thời gian; test chỉ xem một lần
□ Có baseline (naive/seasonal naive/tỷ lệ nền) và mô hình thắng ổn định
□ Backtest cuốn chiếu cho chuỗi thời gian
□ Chỉ số phù hợp: AUC, precision/recall, lift/gain, Brier, calibration; WAPE/MAE/RMSE
□ Có khoảng bất định (bootstrap, khoảng dự báo)

**D. Quyết định**
□ Ngưỡng chọn theo chi phí, không mặc định 0.5
□ Đã so với "làm cho tất cả" và "không làm gì"
□ Có đối chứng/A/B test để đo hiệu quả can thiệp

**E. Vận hành**
□ Lịch giám sát (PSI, tỷ lệ gắn cờ, AUC khi có nhãn)
□ Điều kiện tái huấn luyện và người chịu trách nhiệm
□ Thẻ mô hình một trang, lưu mã, seed, phiên bản dữ liệu

**F. Đạo đức và pháp lý**
□ Kiểm tra hiệu năng và tỷ lệ gắn cờ theo nhóm
□ Có con người xem lại quyết định bất lợi, có kênh khiếu nại
□ Căn cứ pháp lý, mục đích, tối thiểu hóa, ẩn danh dữ liệu cá nhân (đối chiếu văn bản hiện hành)

### Bảng công thức tổng hợp

| Nội dung | Công thức |
|---|---|
| Logit và xác suất | $\ln\frac{p}{1-p}=\beta_0+\sum\beta_jx_j$; $p=\frac{1}{1+e^{-z}}$ |
| Odds ratio | $e^{\beta_j}$ |
| Log-loss có phạt L2 | $-\sum[y\ln p+(1-y)\ln(1-p)]+\frac{\lambda}{2}\sum\beta_j^2$ |
| Newton-Raphson | $\beta\leftarrow\beta-H^{-1}g$; $g=X^\top(p-y)+R\beta$; $H=X^\top WX+R$ |
| Precision, Recall, F1 | $\frac{TP}{TP+FP}$; $\frac{TP}{TP+FN}$; $\frac{2TP}{2TP+FP+FN}$ |
| Brier | $\frac1N\sum(p_i-y_i)^2$ |
| Lift, Gain | tỷ lệ nhóm / tỷ lệ chung; tỷ lệ sự kiện tích lũy |
| MAE, RMSE | $\frac1N\sum\lvert e\rvert$; $\sqrt{\frac1N\sum e^2}$ |
| MAPE, WAPE | $\frac{100}{N}\sum\lvert e/y\rvert$; $\frac{\sum\lvert e\rvert}{\sum y}\times100$ |
| Holt-Winters cộng tính | $\hat y_t=\ell_{t-1}+b_{t-1}+s_{t-L}$; $\ell_t=\ell_{t-1}+b_{t-1}+\alpha e_t$; $b_t=b_{t-1}+\alpha\beta e_t$; $s_t=s_{t-L}+\gamma(1-\alpha)e_t$ |
| Ngưỡng liên hệ | $p>\frac{C}{sV}$ |
| PSI | $\sum(b_i-a_i)\ln\frac{b_i}{a_i}$ |
| Vòng đời theo churn | $1/c$ |
| Điểm lead (PDO) | $\text{điểm}=\beta\cdot\text{PDO}/\ln2$ |

---

*Tài liệu tham khảo: Berkson (1944), "Application of the Logistic Function to Bio-Assay", JASA; D. R. Cox (1958), "The Regression Analysis of Binary Sequences", JRSS B; C. Holt (1957/2004) và P. Winters (1960), Management Science; G. Brier (1950), Monthly Weather Review; Green và Swets (1966), Signal Detection Theory and Psychophysics; L. Breiman (2001), "Statistical Modeling: The Two Cultures", Statistical Science; Gomez-Uribe và Hunt (2016), ACM TMIS (số liệu 1 tỷ USD tra qua báo chí thứ cấp, chưa đọc bản gốc); Zillow Group Form 8-K, 10-Q quý 3/2021 và 10-K 2021 (SEC EDGAR); NPR (3/11/2021); trang giá Microsoft Power BI và nguồn thứ cấp về Looker Studio, tra tháng 12/2026 (giá có thể thay đổi); Luật 91/2025/QH15 và Nghị định 356/2025 (cần đối chiếu văn bản hiện hành). Mã L1-L5 chạy với Python/numpy; dữ liệu là giả lập (seed 42, 2026, 99).*
