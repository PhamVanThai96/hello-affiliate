# 09. Hiệu ứng Roi da (Bullwhip Effect) - Vì sao khách mua đều mà đơn hàng thượng nguồn lại giật cục

> **Mục tiêu**: Giúp người mới hiểu *bản chất* của hiệu ứng roi da: nó sinh ra từ đâu, đo bằng cách nào cho đúng, công thức kinh điển nói gì và không nói gì, bằng chứng thực nghiệm mạnh yếu ra sao, và một doanh nghiệp vừa và nhỏ (SME) làm được gì trong 90 ngày để giảm nó.

> File thuộc bộ Quản trị Chuỗi Cung ứng. Phần nhập môn đã có ở [03-supply-chain-management.md](../6-operations-management/03-supply-chain-management.md) (mục 1.4); file này đi sâu vào đo lường, mô hình, mô phỏng và hành động.
> Liên quan: [02-procurement-and-sourcing.md](./02-procurement-and-sourcing.md) | [04-demand-planning-and-forecasting.md](./04-demand-planning-and-forecasting.md) | [05-supplier-relationship-management.md](./05-supplier-relationship-management.md) | [10-inventory-optimization.md](./10-inventory-optimization.md) | [11-supply-chain-risk-and-resilience.md](./11-supply-chain-risk-and-resilience.md) | [12-performance-measurement-and-sop.md](./12-performance-measurement-and-sop.md)

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần (4 nguyên nhân, hành vi, đo lường, công thức, beer game, mô phỏng, cách giảm)
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành (kèm đáp án)
- PHỤ LỤC: Checklist và bảng công thức

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh

Một quán cà phê bán đều mỗi tuần. Đại lý cấp hàng cho quán lại đặt xưởng rang lúc 0 kg, lúc 1.400 kg. Xưởng rang phải tăng ca tuần này, ngồi chơi tuần sau, và mua nhân xanh thừa "phòng xa". Không ai bán thêm được ly cà phê nào, nhưng cả ba cùng tốn thêm tiền.

**Hiệu ứng roi da** là hiện tượng *biến động của đơn đặt hàng lớn hơn biến động của nhu cầu, và thường lớn dần khi đi ngược lên thượng nguồn*. Tên gọi mượn hình ảnh cây roi: cổ tay lắc nhẹ, đầu roi vung rất mạnh.

```
   NGƯỜI TIÊU DÙNG       BÁN LẺ            ĐẠI LÝ             NHÀ MÁY
   ~~~~~~~~~~~~~         ~^~v~^~v~         /\  /\  /\         /\      /\
   dao động nhỏ          lớn hơn          /  \/  \/  \       /  \____/  \___/\
   ------------------ dòng HÀNG đi xuôi --------------------->
   <----------------- dòng ĐƠN HÀNG đi ngược -----------------
```

Hai điểm người mới hay nhầm:

1. **Roi da không phải là "nhu cầu biến động".** Nhu cầu khách mua kem tăng mùa hè là thị trường. Roi da là phần dao động do *chính chuỗi tạo thêm* khi biến nhu cầu thành đơn hàng.
2. **Người trong chuỗi có thể hành động hợp lý mà chuỗi vẫn rối.** Đặt theo lô để tiết kiệm cước, mua nhiều khi giảm giá, đặt dư khi sợ thiếu hàng đều có lý ở phạm vi một công ty. Cái giá đổ lên người khác.

### 1.2. Vì sao nó tốn tiền

| Nơi chịu chi phí | Biểu hiện | Vì sao biến động làm tốn |
|---|---|---|
| Tồn kho | Tồn đệm lớn, hàng cận hạn | Tồn kho an toàn tỷ lệ với độ lệch chuẩn của cầu trong thời gian chờ |
| Công suất | Tăng ca, thuê ngoài, rồi dây chuyền để trống | Công suất phải thiết kế cho đỉnh |
| Vận tải | Xe gấp, xe chạy nửa tải | Đơn dồn cục không khớp tải trọng |
| Dịch vụ | Vừa thừa hàng này vừa thiếu hàng kia | Sản xuất chạy theo tín hiệu sai |
| Vốn | Tiền nằm trong kho | Xem [06-working-capital-management.md](../3-financial-management/06-working-capital-management.md) |

Lee, Padmanabhan và Whang cũng nhấn mạnh các hệ quả này: tồn kho thừa, dự báo sai, công suất lúc thiếu lúc thừa, phục vụ khách kém.

### 1.3. Nguồn gốc lịch sử

| Năm | Ai | Đóng góp |
|---|---|---|
| 1961 | Jay Forrester (MIT), *Industrial Dynamics* | Mô phỏng cho thấy độ trễ và phản hồi trong chuỗi khuếch đại dao động; hiện tượng từng được gọi là "Forrester effect" |
| 1989 | John Sterman, *Management Science* | Thí nghiệm "beer game": người chơi ra quyết định kém có hệ thống do bỏ qua hàng đang trên đường |
| 1997 | Hau Lee, V. Padmanabhan, Seungjin Whang | Hai bài (*Management Science* 43(4); *Sloan Management Review*, xuân 1997) chỉ ra 4 nguyên nhân có thể xảy ra **ngay cả khi mọi người đều hành xử hợp lý** |
| 2000 | F. Chen, Z. Drezner, J. Ryan, D. Simchi-Levi, *Management Science* 46(3) | Định lượng độ khuếch đại theo lead time và cách dự báo |
| 2006 | R. Croson, K. Donohue, *Management Science* | Roi da vẫn xảy ra trong thí nghiệm dù cầu ổn định và đã biết trước phân phối |
| 2007 | G. Cachon, T. Randall, G. Schmidt, *M&SOM* 9(4) | Kiểm định trên dữ liệu ngành ở Mỹ: hiệu ứng **không phổ biến** như sách giáo khoa gợi ý |
| 2012 | R. Bray, H. Mendelson, *Management Science* 58(5) | Dữ liệu 4.689 công ty niêm yết Mỹ: hiệu ứng có thật ở cấp công ty, độ lớn trung bình vừa phải |

### 1.4. Bằng chứng thực nghiệm: mạnh đến đâu?

| Nghiên cứu | Dữ liệu | Phát hiện chính | Hàm ý cho người quản lý |
|---|---|---|---|
| Cachon, Randall & Schmidt (2007) | Chuỗi số liệu ngành Mỹ, 1992-2006 | Ngành bán buôn có khuếch đại; bán lẻ và phần lớn ngành sản xuất thì không. Mùa vụ giải thích nhiều: ngành mùa vụ mạnh có xu hướng *làm phẳng* sản xuất | Đừng mặc định mình bị roi da. **Đo trước** |
| Bray & Mendelson (2012) | 4.689 công ty, 1974-2008 | Roi da trung bình bằng 15,8% tổng biến động cầu (trung vị 6,7%); giảm khoảng một phần ba giữa 1974-1994 và 1995-2008 | Có thật, nhưng thường không phải "gấp hàng chục lần" |
| Sterman (1989) và các thí nghiệm sau | Beer game | Người chơi khuếch đại mạnh, chi phí cao hơn nhiều lần mức tốt nhất | Hành vi là nguyên nhân độc lập với cấu trúc |

**Tại sao kết quả có vẻ mâu thuẫn?** (a) Số liệu gộp theo ngành che mất dao động của từng công ty, điều chính Cachon và cộng sự cũng thừa nhận là có thể; (b) doanh nghiệp có chi phí đổi công suất cao thường *chủ động làm mượt* sản xuất, bù lại phần khuếch đại; (c) định nghĩa đo khác nhau (mục 2.6).

Kết luận thực dụng: roi da là **một rủi ro phải kiểm tra bằng số liệu của chính bạn**, không phải định luật luôn đúng.

---

## II. Chi tiết từng thành phần

Bốn mục đầu là bốn nguyên nhân "hợp lý" theo Lee-Padmanabhan-Whang (LPW). Các con số minh họa đều tính bằng mô phỏng với dữ liệu giả lập, không phải số liệu doanh nghiệp thật.

### 2.1. Nguyên nhân 1: Xử lý tín hiệu nhu cầu (demand signal processing)

**Vấn đề**: thượng nguồn không thấy khách mua gì, chỉ thấy *đơn* của tầng dưới, rồi dự báo trên đơn đó.

**Logic khuếch đại**: khi tuần này bán tăng, người đặt hàng không chỉ bù phần đã bán mà còn **nâng dự báo**, và nâng mức tồn mục tiêu cho *toàn bộ lead time*.

Ví dụ: cầu bình thường 100/tuần, lead time tính theo dự báo là 4 tuần. Tuần này bán 120, người đặt nâng dự báo lên 105. Đơn đặt = 120 (bù đã bán) + 4 × 5 (nâng mức tồn mục tiêu) = **140**. Cầu tăng 20%, đơn tăng 40%. Tuần sau cầu về 100, đơn sẽ tụt xuống dưới 100 để xả phần dư.

Tầng trên lại nhìn đơn 140, nâng dự báo của họ, và nhân tiếp.

### 2.2. Nguyên nhân 2: Đặt hàng theo lô (order batching)

**Vấn đề**: đặt hàng có chi phí cố định (cước xe, thời gian làm đơn, số lượng tối thiểu - MOQ), nên người ta gom đơn. Gom đơn là hợp lý (đó chính là logic EOQ ở [04-inventory-management.md](../6-operations-management/04-inventory-management.md)), nhưng biến cầu đều thành đơn "0, 0, 0, rất nhiều".

Mô phỏng một người bán, cầu trung bình 100/tuần, độ lệch chuẩn 30:

| Quy tắc đặt | Tỷ số phương sai đơn/cầu |
|---|---|
| Đặt mỗi tuần đúng bằng lượng đã bán | 1,00 |
| Đặt 2 tuần một lần | 11,95 |
| Đặt 4 tuần một lần | 33,99 |
| Đặt theo lô 25 | 1,12 |
| Đặt theo lô 100 | 2,60 |
| Đặt theo lô 200 | 11,09 |
| Đặt theo lô 400 | 33,16 |

**Điểm quan trọng thường bị bỏ sót**: cái hại nhất là *nhiều khách gom đơn cùng thời điểm*. Mô phỏng 8 khách, mỗi khách đặt 4 tuần một lần:

| Lịch đặt của 8 khách | Tỷ số phương sai nhà cung cấp nhận / phương sai tổng cầu |
|---|---|
| Cả 8 cùng đặt một tuần (ví dụ cuối tháng chốt doanh số) | 271,65 |
| Chia đều 4 tuần, mỗi tuần 2 khách | 1,01 |

Vì vậy nhà cung cấp thường không cần bắt khách đặt nhỏ hơn: chỉ cần **xếp lịch đặt lệch nhau**.

### 2.3. Nguyên nhân 3: Biến động giá và khuyến mãi (price fluctuation)

**Vấn đề**: giảm giá tạm thời khiến người mua **mua trước cho tương lai** (forward buying). Kỳ khuyến mãi đơn vọt lên, các kỳ sau đơn gần bằng 0 dù khách cuối vẫn mua như cũ.

Mô phỏng: cứ 4 tuần có một tuần khuyến mãi, người mua lấy thêm hàng cho k tuần sau:

| Mua trước | Tỷ số phương sai đơn/cầu |
|---|---|
| 1 tuần | 6,48 |
| 2 tuần | 17,43 |
| 3 tuần | 33,96 |

**Tại sao doanh nghiệp vẫn làm?** Vì KPI doanh số theo tháng hoặc quý. "Chạy số cuối kỳ" là một dạng khuyến mãi tự gây roi da. Muốn sửa giá thì phải sửa cả cách giao chỉ tiêu cho đội bán hàng.

### 2.4. Nguyên nhân 4: Trò chơi phân bổ khi thiếu hàng (rationing and shortage gaming)

**Vấn đề**: khi cung không đủ, nhà cung cấp chia hàng *theo tỷ lệ số đặt*. Khách biết vậy nên đặt khống.

Một đại lý thật sự cần 1.000 thùng:

| Tỷ lệ được giao dự đoán | Số phải đặt để nhận 1.000 |
|---|---|
| 100% | 1.000 |
| 80% | 1.250 |
| 60% | 1.667 |

Nhà sản xuất thấy đơn tăng 67%, tưởng cầu bùng nổ, mở thêm công suất. Khi hàng về đủ, khách **hủy đơn**. Đơn ảo biến mất cùng lúc với công suất vừa đầu tư.

Ví dụ đời thường: giấy vệ sinh ở Mỹ tháng 3/2020. Theo số liệu của hãng phân tích NCSolutions được AP đưa lại, doanh số trong hai ngày 11-12/3 tăng vọt 845%, sau đó giảm mạnh so với giai đoạn mua gom. Đây là *mua gom của người tiêu dùng* (cùng logic với đặt khống: sợ thiếu nên mua trước), không phải bằng chứng đo lường về roi da trong toàn chuỗi.

### 2.5. Nguyên nhân hành vi (ngoài khung LPW)

LPW giả định người ra quyết định hợp lý. Thực tế còn lệch hệ thống:

| Lệch hành vi | Mô tả | Nguồn |
|---|---|---|
| Bỏ qua hàng đang trên đường (supply line underweighting) | Thấy kho vơi thì đặt nữa, quên rằng đã đặt mấy tuần trước | Sterman (1989); Croson & Donohue (2006) vẫn thấy khi cầu ổn định, đã biết |
| Phản ứng quá mức với tin gần nhất | Một tuần bán tốt được coi là xu hướng | Quan sát phổ biến trong thí nghiệm |
| Không tin đối tác sẽ đặt hợp lý | Giữ thêm tồn phòng người khác đặt loạn | Croson, Donohue, Katok & Sterman (nghiên cứu về "rủi ro phối hợp") |

Hệ quả: **chỉ sửa hệ thống thông tin là chưa đủ**, còn phải sửa quy tắc đặt hàng và cách đào tạo người đặt.

### 2.6. Đo hiệu ứng roi da

#### 2.6.1. Tại sao đo bằng phương sai, và khi nào dùng CV

"Giật cục" nghĩa là các giá trị tản xa trung bình; phương sai đo đúng điều đó.

$$BW = \frac{\operatorname{Var}(\text{đơn hàng đặt đi})}{\operatorname{Var}(\text{nhu cầu nhận vào})}$$

- $BW > 1$: khuếch đại. $BW = 1$: truyền nguyên. $BW < 1$: làm mượt.
- Khi hai đại lượng khác quy mô hoặc đơn vị (tiền và kg, giai đoạn tăng trưởng), dùng tỷ số hệ số biến thiên $CV = \sigma/\bar{x}$: $BW_{CV} = CV_{\text{đơn}} / CV_{\text{cầu}}$. Lưu ý $BW_{CV}$ là tỷ số độ lệch chuẩn chuẩn hóa, **nhỏ hơn nhiều** so với tỷ số phương sai; khi trung bình bằng nhau thì $BW_{CV} = \sqrt{BW}$. Đừng so con số của người này với người kia nếu không biết họ dùng loại nào.

#### 2.6.2. Quy trình đo 6 bước

1. Chọn 3-10 SKU quan trọng (đừng gộp toàn bộ danh mục: SKU này tăng bù SKU kia giảm, che mất dao động).
2. Lấy *nhu cầu* (bán ra cho khách) và *đơn đặt đi*, cùng đơn vị, ít nhất 26 kỳ (tốt hơn 52).
3. Ghi riêng các tuần **hết hàng**: số bán khi đó thấp hơn nhu cầu thật (dữ liệu bị cắt cụt).
4. Tính BW theo tuần **và** theo 4 tuần.
5. Tách mùa vụ, Tết, khuyến mãi. Dao động biết trước và lên kế hoạch được không giống dao động do phản ứng.
6. Đo ở từng tầng để biết tầng nào khuếch đại: $BW_{\text{chuỗi}} = BW_1 \times BW_2 \times \dots$ (nếu đơn của tầng dưới chính là cầu của tầng trên).

#### 2.6.3. Các bẫy đo lường

| Bẫy | Hậu quả | Cách tránh |
|---|---|---|
| Dùng hàng giao thay cho đơn đặt | Giao hàng bị giới hạn bởi tồn kho, che mất đơn khống | Đo cả đơn đặt gốc |
| Gộp theo tháng/quý | BW giảm mạnh (ở case 3.4: theo tuần 104,9, theo 4 tuần 8,91) | Đo đúng chu kỳ ra quyết định |
| Chuỗi ngắn | Phương sai nhảy lung tung | Ít nhất 26 kỳ, ghi khoảng không chắc chắn |
| Số liệu kế toán đổi giá | Lạm phát tạo dao động giả | Đo theo số lượng |

### 2.7. Công thức Chen và cộng sự (2000)

#### 2.7.1. Giả định và kết quả

**Câu hỏi**: chỉ riêng việc *dự báo rồi đặt hàng* đã khuếch đại bao nhiêu, khi chưa có lô, giá hay thiếu hàng?

Giả định: một nhà bán lẻ; cầu ngẫu nhiên dạng ổn định; dự báo bằng trung bình động $p$ kỳ; chính sách đặt đến mức mục tiêu (order-up-to); $L$ là số kỳ từ lúc đặt đến lúc dùng được hàng theo quy ước của mô hình ($L = 1$ là hàng về kịp đầu kỳ sau).

$$\frac{\operatorname{Var}(q)}{\operatorname{Var}(D)} \ge 1 + \frac{2L}{p} + \frac{2L^2}{p^2}$$

#### 2.7.2. Vì sao ra công thức đó (bản giản lược)

Với cầu độc lập và không đổi tồn kho an toàn: mức mục tiêu $S_t = L \cdot \hat{D}_t$, trong đó $\hat{D}_t$ là trung bình $p$ kỳ gần nhất. Đơn đặt bằng phần đã bán cộng phần thay đổi của mức mục tiêu:

$$q_t = D_{t-1} + (S_t - S_{t-1}) = \left(1 + \frac{L}{p}\right) D_{t-1} - \frac{L}{p} D_{t-p-1}$$

Hai số hạng độc lập nên phương sai cộng lại:

$$\operatorname{Var}(q) = \left[\left(1+\tfrac{L}{p}\right)^2 + \left(\tfrac{L}{p}\right)^2\right]\operatorname{Var}(D) = \left(1 + \tfrac{2L}{p} + \tfrac{2L^2}{p^2}\right)\operatorname{Var}(D)$$

Dấu "≥" trong bài gốc đến từ việc thực tế còn phải ước lượng tồn kho an toàn từ dữ liệu, làm đơn dao động thêm.

#### 2.7.3. Bảng tra

| $L$ \ $p$ | 4 | 8 | 13 | 26 |
|---|---|---|---|---|
| 1 | 1,62 | 1,28 | 1,17 | 1,08 |
| 2 | 2,50 | 1,62 | 1,36 | 1,17 |
| 4 | 5,00 | 2,50 | 1,80 | 1,36 |

Đọc bảng: **lead time dài thì khuếch đại mạnh** (có số hạng bình phương); **cửa sổ dự báo dài thì êm hơn**. Nhưng $p$ dài cũng làm dự báo *chậm* phát hiện thay đổi thật. Đó là đánh đổi, không có $p$ tốt nhất cho mọi mặt hàng (xem [07-forecasting.md](../6-operations-management/07-forecasting.md)).

#### 2.7.4. Làm mượt hàm mũ

Nếu dự báo bằng làm mượt hàm mũ hệ số $\alpha$, cầu độc lập:

$$\frac{\operatorname{Var}(q)}{\operatorname{Var}(D)} = 1 + 2L\alpha + \frac{2L^2\alpha^2}{2-\alpha}$$

| $L$ \ $\alpha$ | 0,1 | 0,2 | 0,4 |
|---|---|---|---|
| 1 | 1,21 | 1,44 | 2,00 |
| 2 | 1,44 | 1,98 | 3,40 |
| 4 | 1,97 | 3,31 | 7,40 |

$\alpha$ lớn (chạy theo tin mới) thì roi da lớn.

#### 2.7.5. Cầu có tự tương quan: không phải lúc nào cũng khuếch đại

LPW xét cầu tự hồi quy bậc 1, hệ số $\rho$ (tuần này liên quan tuần trước), dự báo tối ưu, đặt đến mức mục tiêu. Theo quy ước lead time của họ:

$$\frac{\operatorname{Var}(q)}{\operatorname{Var}(D)} = 1 + \frac{2\rho(1-\rho^{L+1})(1-\rho^{L+2})}{1-\rho}$$

| $\rho$ | $L = 1$ | $L = 4$ |
|---|---|---|
| -0,3 | 0,57 | 0,54 |
| 0 | 1,00 | 1,00 |
| 0,3 | 1,76 | 1,85 |
| 0,6 | 2,51 | 3,64 |

Khi $\rho > 0$ (bán tốt tuần này báo hiệu tuần sau tốt) thì khuếch đại; khi $\rho < 0$ thì ngược lại. Đây là lý do nữa để đo thay vì giả định.

#### 2.7.6. Chuỗi nhiều tầng

Với $k$ tầng, lead time $L_i$, cùng dùng trung bình động $p$:

| Trường hợp | Cận dưới khuếch đại ở tầng $k$ |
|---|---|
| Mỗi tầng chỉ thấy đơn của tầng dưới | $\prod_{i=1}^{k}\left(1+\frac{2L_i}{p}+\frac{2L_i^2}{p^2}\right)$ |
| Mọi tầng thấy cầu cuối (tập trung thông tin) | $1+\frac{2\sum L_i}{p}+\frac{2(\sum L_i)^2}{p^2}$ |

Ba tầng, mỗi tầng $L=2$, $p=8$: phân tán **4,29** so với chia sẻ thông tin **3,62**. Chia sẻ dữ liệu làm giảm khuếch đại nhưng **không xóa được**, vì lead time vẫn còn đó.

#### 2.7.7. Công thức này KHÔNG làm được gì

- Không đo roi da thực tế của công ty bạn. Nó là cận dưới lý thuyết trong một thế giới đơn giản.
- Không gồm lô, khuyến mãi, thiếu hàng, hành vi.
- Giả định đơn có thể âm (trả hàng tự do); thực tế không.

### 2.8. Làm mượt đơn hàng: chính sách đặt một phần khoảng thiếu

Dejonckheere, Disney, Lambrecht và Towill (2003) cho thấy chính sách order-up-to thuần **luôn** tạo roi da trong mô hình của họ, và đề xuất làm mượt: mỗi kỳ chỉ sửa một phần $\beta$ của khoảng thiếu.

$$q_t = \hat{D}_t + \beta \,(S_t - IP_t)$$

$IP_t$ (inventory position) = tồn trong kho + hàng đang trên đường - đơn nợ. $S_t$ ở đây là mức mục tiêu cho riêng thời gian vận chuyển ($\hat{D}_t \times$ số kỳ vận chuyển + tồn an toàn); phần của kỳ xem xét đã nằm trong số hạng $\hat{D}_t$. Cách viết ở mục 4.3 tương đương với công thức này.

Mô phỏng cầu trung bình 100, độ lệch chuẩn 10, trung bình động 8 kỳ, hàng về sau 2 kỳ vận chuyển (tương đương $L = 3$ theo quy ước Chen):

| $\beta$ | Tỷ số phương sai | Độ lệch chuẩn tồn kho cuối kỳ |
|---|---|---|
| 1,00 (sửa hết) | 2,03 | 17,6 |
| 0,50 | 0,83 | 18,2 |
| 0,25 | 0,48 | 19,3 |
| 0,10 | 0,28 | 20,0 |

**Đánh đổi**: đơn hàng êm hơn thì tồn kho phải hấp thụ dao động (độ lệch chuẩn tăng), nên cần thêm chút tồn an toàn. Chọn $\beta$ theo chi phí bên nào đắt hơn: đổi công suất hay giữ hàng.

### 2.9. Beer game

#### 2.9.1. Luật chơi

```
 Khách ──> [Bán lẻ] ──đơn──> [Bán buôn] ──đơn──> [Phân phối] ──đơn──> [Nhà máy]
           <──hàng──         <──hàng──          <──hàng──   (đơn và hàng đều có độ trễ)
```

Bốn vai, mỗi vai chỉ thấy đơn của người ngay dưới mình, không được bàn bạc. Theo trang của Sterman tại MIT: tồn đầu 12 thùng; cầu 4 thùng/tuần rồi tăng một lần lên 8 từ tuần 5 và giữ nguyên; chi phí giữ hàng 0,5 USD/thùng/tuần, chi phí nợ đơn 1 USD/thùng/tuần; chơi 36 tuần. Chi phí đội thường khoảng 2.000 USD trong khi mức tối ưu khoảng 200 USD. Người chơi thường đổ lỗi cho khách "thất thường", dù cầu chỉ đổi đúng một lần.

#### 2.9.2. Mô phỏng người chơi bằng quy tắc Sterman

Sterman mô tả người chơi bằng quy tắc "neo và điều chỉnh":

$$O_t = \max\left(0,\; \hat{L}_t + \alpha_S\,(S' - S_t - \beta \cdot SL_t)\right), \qquad \hat{L}_t = \theta L_{t-1} + (1-\theta)\hat{L}_{t-1}$$

$\hat{L}$: dự báo đơn đến; $S$: tồn trừ nợ; $SL$: hàng đang trên đường; $\beta$: mức độ **nhớ** hàng đang trên đường (1 = nhớ đủ). Mã dưới đây dùng $\theta = 0{,}36$, $\alpha_S = 0{,}26$, $\beta = 0{,}34$, $S' = 17$: các giá trị **chọn cho mô phỏng**, xấp xỉ mức trung bình thường được trích từ bài Sterman (cần đối chiếu bài gốc). Cấu trúc độ trễ cũng được giản lược, nên chi phí không trùng khớp thí nghiệm thật.

```python
import numpy as np

def game(beta=0.34, aS=0.26, th=0.36, Sp=17, share=False, T=36, delay_ship=2, delay_info=2):
    inv=[12.]*4; bl=[0.]*4; Lh=[4.]*4
    ship=[[4.]*delay_ship for _ in range(4)]
    orderq=[[4.]*delay_info for _ in range(4)]
    orderq[3]=[4.]                       # lenh san xuat tre 1 tuan
    onorder=[4.*(delay_info+delay_ship)]*3+[4.*(1+delay_ship)]
    orders=[[] for _ in range(4)]; cost=0
    for t in range(1,T+1):
        d=4 if t<5 else 8
        arr=[ship[i].pop(0) for i in range(4)]
        for i in range(4): inv[i]+=arr[i]; onorder[i]-=arr[i]
        inc=[d]+[orderq[i].pop(0) for i in range(3)]
        prod=orderq[3].pop(0)
        for i in range(4):
            need=inc[i]+bl[i]; s=min(inv[i],need); inv[i]-=s; bl[i]=need-s
            if i>0: ship[i-1].append(s)
        ship[3].append(prod)
        for i in range(4):
            Lh[i]=th*(d if share else inc[i])+(1-th)*Lh[i]
            o=max(0,round(Lh[i]+aS*(Sp-(inv[i]-bl[i])-beta*onorder[i])))
            orders[i].append(o); onorder[i]+=o; orderq[i].append(o)
            cost+=0.5*inv[i]+1.0*bl[i]
    dem=np.array([4 if t<5 else 8 for t in range(1,T+1)])
    return cost,[round(float(np.var(o)/dem.var()),1) for o in orders],[int(max(o)) for o in orders]

for kw in [{}, dict(beta=1.0), dict(share=True), dict(delay_ship=1, delay_info=1)]:
    print(kw, game(**kw))
```

| Kịch bản | Chi phí đội (USD) | BW bán lẻ / bán buôn / phân phối / nhà máy | Đơn đỉnh 4 tầng |
|---|---|---|---|
| Người chơi điển hình ($\beta = 0{,}34$) | 2.698 | 5,5 / 25,8 / 55,9 / 82,6 | 11 / 17 / 27 / 33 |
| Nhớ đủ hàng đang đi ($\beta = 1$) | 2.077 | 1,9 / 3,7 / 5,9 / 7,9 | 9 / 10 / 11 / 12 |
| Mọi tầng thấy cầu khách | 983 | 2,3 / 4,9 / 7,8 / 6,7 | 11 / 12 / 13 / 13 |
| Độ trễ giảm một nửa | 894,5 | 0,9 / 1,2 / 2,0 / 3,4 | 9 / 11 / 12 / 14 |

Tỷ số ở đây rất lớn vì cầu gần như không đổi (mẫu số nhỏ); hãy đọc **thứ tự và xu hướng**, đừng mang con số sang doanh nghiệp. Bài học: nhớ hàng đang trên đường, chia sẻ cầu cuối và rút ngắn độ trễ đều giảm mạnh chi phí.

#### 2.9.3. Tự kiểm chứng công thức Chen

```python
import numpy as np
d = np.random.default_rng(42).normal(100, 10, 400_000)
for L, p in [(2, 4), (4, 8)]:
    c = np.cumsum(np.r_[0, d]); m = (c[p:] - c[:-p]) / p   # trung binh dong p ky
    q = L * np.diff(m) + d[p:]                             # don = da ban + thay doi muc muc tieu
    print(L, p, round(q.var() / d.var(), 3), 1 + 2*L/p + 2*L*L/p/p)
# Ket qua: 2 4 -> 2.503 (ly thuyet 2.5); 4 8 -> 2.502 (ly thuyet 2.5)
```

### 2.10. Cách giảm roi da

#### 2.10.1. Bản đồ đối ứng nguyên nhân - giải pháp

| Nguyên nhân | Giải pháp | Vì sao có tác dụng | Cái giá phải trả |
|---|---|---|---|
| Xử lý tín hiệu | Chia sẻ dữ liệu bán ra (sell-out/POS); VMI; CPFR; một dự báo chung | Bỏ việc đoán trên đơn đã méo | Cần niềm tin, chuẩn dữ liệu |
| Lead time dài | Giảm thời gian xử lý đơn, chọn nguồn gần, giữ tồn bán thành phẩm (postponement) | $L$ vào công thức theo bình phương | Có thể tăng giá mua/cước |
| Đặt theo lô | Đơn điện tử, giao ghép, milk run, giảm MOQ, xếp lịch đặt lệch nhau | Giảm chi phí cố định mỗi đơn | Nhiều chuyến hơn |
| Giá biến động | Giá ổn định (EDLP - Every Day Low Price); thưởng theo lượng mua cả kỳ thay vì theo một lần đặt | Bỏ động cơ mua trước | Có thể mất doanh số ngắn hạn |
| Gaming khi thiếu | Phân bổ theo lịch sử bán ra; công bố tình hình cung; điều kiện hủy đơn | Đặt khống không còn lợi | Khách mới bị thiệt |
| Hành vi | Bảng "hàng đang trên đường" bắt buộc xem trước khi đặt; quy tắc đặt viết sẵn; chơi beer game | Sửa lỗi bỏ qua supply line | Thời gian đào tạo |

#### 2.10.2. VMI và CPFR

- **VMI (Vendor Managed Inventory)**: nhà cung cấp xem tồn và bán ra của khách, tự quyết lượng bổ sung trong khoảng tối thiểu - tối đa đã thỏa thuận. Hợp khi nhà cung cấp có năng lực hoạch định và hai bên chịu chia dữ liệu.
- **CPFR (Collaborative Planning, Forecasting and Replenishment)**: hai bên cùng lập kế hoạch kinh doanh, dự báo, xử lý ngoại lệ (xem case 3.1).
- Chi tiết hợp đồng và khuyến khích: [05-supplier-relationship-management.md](./05-supplier-relationship-management.md). Đàm phán chia lợi ích: [01-principled-negotiation.md](../12-negotiation-and-communication/01-principled-negotiation.md).

#### 2.10.3. Điều cần tránh

- "Mua phần mềm là hết roi da": nếu KPI vẫn thưởng chạy số cuối tháng, phần mềm chỉ ghi lại roi da nhanh hơn.
- "Giảm tồn kho là giảm roi da": cắt tồn đột ngột chính là một cú giật đơn gửi lên thượng nguồn.
- "BW càng gần 0 càng tốt": làm mượt quá mức đẩy dao động vào tồn kho và giảm phục vụ khách.

---

## III. Case Studies thực tế

### 3.1. Case thành công: Walmart và Warner-Lambert thử nghiệm CPFR cho Listerine

#### Bối cảnh

Giữa thập niên 1990, Walmart và hãng dược - tiêu dùng Warner-Lambert thử nghiệm quy trình cộng tác dự báo cho dòng nước súc miệng Listerine, một trong những thí điểm CPFR đầu tiên. Vấn đề điển hình: mỗi bên tự dự báo, nhà sản xuất có lead time dài hơn thời gian phản ứng của nhà bán lẻ.

#### Số liệu công bố

Theo *Supermarket News* (16/06/1997), trong thí điểm 5 tháng bắt đầu từ tháng 4/1996:

| Chỉ số | Trước | Sau |
|---|---|---|
| Tỷ lệ có hàng (in-stock) dòng Listerine tại Walmart | 87% | 98% |
| Tồn kho 12 sản phẩm Listerine | mức gốc | giảm khoảng 20% |

Doanh số được nhà cung cấp cho là tăng thêm "hàng triệu USD". Các nguồn khác ghi thời điểm khởi động là 1995.

#### Phân tích từng bước

1. **Hai chỉ số cùng tốt lên**. Bình thường muốn có hàng nhiều hơn phải giữ tồn nhiều hơn. Tỷ lệ hết hàng từ 13% xuống 2% (giảm khoảng 85%) mà tồn giảm 20% nghĩa là tồn kho cũ *đặt sai chỗ, sai mã, sai lúc*.
2. **Cơ chế**: hai bên trao đổi dự báo, soi các điểm chênh (ngoại lệ), và thống nhất trước khi đặt. Tín hiệu thượng nguồn nhận gần với bán ra hơn (nguyên nhân 1), khuyến mãi được báo trước (nguyên nhân 3).
3. **Quy đổi cho dễ hình dung** (giả định minh họa): cửa hàng bán 100 chai/tuần, tăng in-stock 87% lên 98% thì, nếu giả định khách gặp kệ trống bỏ đi hoàn toàn, lượng bán tăng từ 87 lên 98, tức khoảng 12,6%. Thực tế khách có thể mua mã thay thế nên mức tăng thấp hơn.

#### Giới hạn của bằng chứng

Không có nhóm đối chứng; chỉ một dòng sản phẩm; thời gian ngắn; hai công ty lớn dồn nguồn lực cho thí điểm. Nguồn khác nêu con số khác và không kiểm chứng được. Việc nhân rộng CPFR về sau trong ngành chậm hơn kỳ vọng vì tốn công và cần tin nhau.

#### Bài học / hành động

- Bắt đầu bằng **một nhà cung cấp, vài SKU**, đo in-stock và số ngày tồn trước khi làm.
- Chỉ bàn về *ngoại lệ* (chênh lệch dự báo quá ngưỡng) để tiết kiệm thời gian.
- Trường hợp kinh điển liên quan: **Barilla** (mì Ý), case giảng dạy của Harvard Business School về đề xuất "Just-in-Time Distribution": nhà sản xuất dựa trên dữ liệu xuất kho của nhà phân phối để quyết định lượng giao. Điểm đáng nhớ là sự **phản đối** từ nhà phân phối và chính đội bán hàng. Các số kết quả lan truyền trên mạng chủ yếu từ tài liệu thứ cấp, chưa kiểm chứng, nên file này không trích.

### 3.2. Case thất bại: Cisco Systems, năm tài chính 2001

#### Bối cảnh

Trong năm 2000, nhu cầu thiết bị mạng tăng rất nóng. Theo thông cáo của Cisco ngày 16/04/2001, giám đốc tài chính cho biết cầu vượt kỳ vọng suốt phần lớn năm 2000, công ty tiếp tục tăng tồn kho và công suất, rồi cầu **giảm đột ngột và ngoài dự kiến**.

#### Số liệu (hồ sơ công bố trên SEC và thông cáo công ty)

| Chỉ tiêu | Giá trị |
|---|---|
| Doanh thu thuần quý 2 FY2001 | khoảng 6,7 tỷ USD |
| Doanh thu thuần quý 3 FY2001 | 4,73 tỷ USD |
| Khoản trích tồn kho dư thừa, quý 3 | 2,249 tỷ USD |
| Tồn kho thuần 29/07/2000 | 1,232 tỷ USD |
| Tồn kho thuần 28/04/2001 (sau trích) | 1,913 tỷ USD |
| Cắt giảm nhân sự công bố | khoảng 8.500 người, gồm khoảng 2.500 tạm thời và hợp đồng |

#### Phân tích từng bước

1. **Cú rơi doanh thu**: $(4{,}73 - 6{,}7)/6{,}7 \approx -29{,}4\%$ chỉ trong một quý.
2. **Quy mô khoản trích**: $2{,}249 / 4{,}73 \approx 47{,}5\%$ doanh thu cả quý.
3. **Tồn kho vẫn tăng** $(1{,}913 - 1{,}232)/1{,}232 \approx 55\%$ so với đầu năm tài chính, *dù đã* trích lập.
4. **Vì sao thượng nguồn đi quá xa**: (a) lead time linh kiện dài, phải đặt trước theo dự báo; (b) khi hàng khan, khách có động cơ đặt ở nhiều nơi rồi hủy phần trùng (nguyên nhân 4); (c) dự báo nối dài đà tăng.
5. **Về đơn trùng**: Armony và Plambeck (*Management Science*, 2005), lấy cảm hứng từ vụ Cisco, chứng minh bằng mô hình rằng nhà sản xuất không tính đến đơn trùng sẽ ước lượng cao cả cầu lẫn tỷ lệ hủy, có thể đầu tư công suất sai. Tuy vậy **tỷ trọng** khoản trích do đơn trùng so với do cầu sụp (bong bóng công nghệ vỡ) không được công bố và không tách được từ dữ liệu công khai.

#### Ý nghĩa và giới hạn

Đây không phải "roi da thuần túy": có cú sốc cầu thật. Roi da làm cú sốc **đắt hơn** vì đơn hàng phóng đại đã khóa vốn và công suất ở mức cao ngay trước khi cầu đổi chiều.

#### Bài học / hành động

- Khi hàng khan: đòi đặt cọc hoặc đơn không hủy, phân bổ theo lịch sử mua, hỏi khách đang đặt ở đâu khác.
- Theo dõi **bán ra của khách** (không chỉ đơn đặt với mình).
- Đặt ngưỡng cảnh báo: đơn tăng nhanh hơn bán ra cuối quá X% trong Y tuần thì dừng mở công suất và kiểm tra.

### 3.3. Case Việt Nam: Thế Giới Di Động (MWG) điều chỉnh tồn kho 2022-2023

#### Bối cảnh

Từ quý 4/2022, sức mua điện thoại và điện máy suy yếu. MWG công bố ưu tiên kiểm soát tồn kho để bảo vệ dòng tiền, và trong năm 2023 cạnh tranh giá mạnh. Đây là sự kiện đã công bố; file này **không** kết luận công ty "mắc lỗi roi da" hay đánh giá quyết định của ban điều hành.

#### Số liệu (tỷ đồng; theo BCTC được các công ty chứng khoán và cơ sở dữ liệu tổng hợp lại, cần đối chiếu bản kiểm toán)

| Chỉ tiêu | 2022 | 2023 |
|---|---|---|
| Doanh thu thuần | khoảng 133.400 | 118.280 |
| Giá vốn hàng bán | khoảng 102.500 | 95.759 |
| Hàng tồn kho cuối năm | 25.696 | 21.824 |
| Lợi nhuận sau thuế | | 168 (giảm khoảng 96%) |

#### Phân tích từng bước

1. **Lượng nhập hàng ước tính** = giá vốn + tồn cuối - tồn đầu: $95.759 + 21.824 - 25.696 = 91.887$ tỷ.
2. So với giá vốn 2023: $91.887 / 95.759 \approx 96\%$. Tức là trong năm, công ty mua vào **ít hơn** bán ra khoảng 3.872 tỷ, lấy từ kho.
3. **Số ngày tồn kho theo tồn cuối năm**: 2022: $25.696/102.542 \times 365 \approx 91{,}5$ ngày; 2023: $21.824/95.759 \times 365 \approx 83{,}2$ ngày.
4. **Theo quý thì mạnh hơn nhiều**: một số báo cáo phân tích ghi tồn kho cuối quý 1/2023 khoảng 20,5-21 nghìn tỷ (hai nguồn lệch nhau), tức giảm khoảng 18-20% chỉ sau một quý. Cuối quý 2/2023 tồn khoảng 22 nghìn tỷ.
5. **Góc nhìn của nhà cung cấp**: trong quý đầu 2023, đơn từ một nhà bán lẻ lớn có thể giảm **sâu hơn** mức bán ra giảm, vì một phần bán ra được lấy từ kho. Đó chính là kênh truyền của roi da.

#### Diễn giải

Số liệu năm làm hiệu ứng trông nhẹ (nhập bằng 96% giá vốn), còn nhìn theo quý thấy cú điều chỉnh lớn hơn. Đây là bài học đo lường ở mục 2.6.3: **chu kỳ gộp càng dài càng che dao động**. Với dữ liệu công khai, không tính được tỷ số BW thật vì thiếu đơn đặt hàng theo tuần và SKU.

#### Bài học / hành động

- Nhà cung cấp/đại lý: phân biệt "khách mua ít đi" với "khách đang xả tồn"; hỏi số ngày tồn và bán ra, không chỉ nhìn đơn.
- Nhà bán lẻ: báo sớm cho nhà cung cấp chính mức tồn mục tiêu và lộ trình giảm, giảm dần thay vì dừng đặt.

### 3.4. Case SME Việt Nam: Xưởng rang cà phê Lâm Phong *(giả định minh họa - tên và toàn bộ số liệu tự thiết kế)*

#### Bối cảnh

Xưởng rang Lâm Phong (Đắk Lắk) bán cà phê rang cho một đại lý tại TP.HCM, đại lý giao cho chuỗi quán nhỏ. Triệu chứng: xưởng tăng ca liên tục rồi lại nghỉ; đại lý than hàng tồn nhiều; chủ xưởng nghĩ "thị trường cà phê thất thường".

Thông số giả định:

| Thông số | Giá trị |
|---|---|
| Quán mua (bán ra) | trung bình khoảng 400 kg/tuần, độ lệch chuẩn khoảng 40 |
| Cách đại lý đặt | hàng tuần, trung bình động 4 tuần, lô 200 kg, thêm 1,5 tuần hàng vào tuần khuyến mãi "mua 50 tặng 5" mỗi 4 tuần |
| Cách xưởng làm | dự báo trên đơn đại lý (trung bình động 4 tuần), mẻ 500 kg, lead time nhân xanh 2 tuần |
| Công suất thường | 520 kg/tuần; phần vượt tốn thêm 15.000 đồng/kg |
| Giá vốn cà phê rang | 220.000 đồng/kg; chi phí giữ hàng 25%/năm |
| Chuyến giao cho đại lý | 600.000 đồng/chuyến |
| Giá bán / lãi gộp mỗi kg | 280.000 / 60.000 đồng |

#### Bước 1 - Dữ liệu (12 tuần đầu sau giai đoạn khởi động, kg)

| Tuần | Quán mua | Đại lý đặt xưởng | Xưởng đưa vào rang |
|---|---|---|---|
| 1 | 384 | 0 | 0 |
| 2 | 422 | 400 | 500 |
| 3 | 395 | 800 | 500 |
| 4 | 345 | 0 | 0 |
| 5 | 381 | 200 | 500 |
| 6 | 426 | 400 | 0 |
| 7 | 391 | 1.000 | 1.500 |
| 8 | 394 | 0 | 0 |
| 9 | 426 | 200 | 0 |
| 10 | 473 | 600 | 1.000 |
| 11 | 371 | 1.200 | 1.000 |
| 12 | 454 | 0 | 0 |

#### Bước 2 - Đo (52 tuần)

| Chỉ số | Quán mua | Đơn đại lý | Lệnh rang |
|---|---|---|---|
| CV | 0,103 | 1,079 | 1,374 |
| BW theo tuần so với quán mua | 1 | 104,9 | 173,7 |
| BW theo khối 4 tuần | 1 | 8,91 | 43,79 |

Khách mua rất đều (CV 10%) mà lệnh rang có CV 137%: dao động do chuỗi tự tạo. Tầng đại lý khuếch đại nhiều nhất; tầng xưởng nhân thêm khoảng $173{,}7/104{,}9 \approx 1{,}7$ lần.

#### Bước 3 - Bóc tách nguyên nhân bằng cách bật tắt từng thay đổi

| Kịch bản (cộng dồn) | BW đơn đại lý | BW lệnh rang | Tồn TB đại lý (kg) | Tồn TB xưởng (kg) | Sản lượng vượt công suất/năm (kg) |
|---|---|---|---|---|---|
| 0. Hiện trạng | 104,93 | 173,65 | 884 | 902 | 9.740 |
| 1. Bỏ khuyến mãi dồn đợt | 6,90 | 48,99 | 634 | 825 | 2.400 |
| 2. + Lô nhỏ (đại lý 25 kg, rang 100 kg) | 2,54 | 10,46 | 538 | 654 | 840 |
| 3. + Trung bình động 8 tuần, làm mượt β = 0,5 | 0,85 | 2,16 | 558 | 707 | 80 |
| 4. + Xưởng dùng dữ liệu quán mua | 0,85 | 1,82 | 558 | 707 | 80 |

Khuyến mãi là thủ phạm lớn nhất, sau đó là cỡ lô. Chia sẻ dữ liệu đem thêm ít *trong mô hình này* vì sau các bước trước đơn đại lý đã gần bằng bán ra. Thứ tự bật tắt ảnh hưởng đến phần đóng góp của từng bước, nên đừng đọc các số chênh lệch như đóng góp tuyệt đối.

#### Bước 4 - Chi phí một năm (triệu đồng)

| Khoản | Trước | Sau |
|---|---|---|
| Giữ hàng (25% × giá vốn × tồn TB hai tầng) | 98,2 | 69,6 |
| Phụ trội vượt công suất | 146,1 | 1,2 |
| Vận chuyển (32 chuyến so với 52 chuyến) | 19,2 | 31,2 |
| Hàng tặng khuyến mãi (780 kg × 220.000) | 171,6 | 0 |
| Chiết khấu ổn định 1% thay khuyến mãi (400 × 52 × 280.000 × 1%) | 0 | 58,2 |
| Công nhập và xem dữ liệu (4 giờ/tuần × 100.000) | 0 | 20,8 |
| Phần mềm bán hàng cho đại lý (249.000/tháng) | 0 | 3,0 |
| Đào tạo, thiết lập một lần | 0 | 25,0 |
| **Tổng** | **435,1** | **209,0** |

Chênh lệch: khoảng **226,1 triệu đồng/năm**. Ngoài ra tồn kho bình quân giảm giải phóng khoảng 114,5 triệu đồng vốn một lần.

#### Bước 5 - Thử độ bền của kết luận

- **Nếu bỏ khuyến mãi làm mất sản lượng**: lãi gộp cả năm khoảng $400 \times 52 \times 60.000 = 1.248$ triệu. Phương án còn lãi hơn hiện trạng nếu sản lượng mất dưới khoảng $226{,}1/1.248 \approx 18\%$.
- **Nếu xưởng dư công suất** (không tốn phụ trội): lợi ích còn khoảng 81,2 triệu. Lợi ích phụ thuộc mạnh vào giả định này.
- **Ngẫu nhiên của dữ liệu**: chạy 200 bộ cầu giả lập khác nhau (chỉ các khoản giữ hàng, phụ trội, chuyến xe), trung vị BW tầng đại lý hiện trạng khoảng 129, sau cải tiến khoảng 0,7; xưởng từ khoảng 162 xuống 1,5. Con số 104,9 của bộ dữ liệu trên nằm ở phía thấp, nên kết luận định tính bền, con số cụ thể thì không.
- **Tăng chuyến xe** là cái giá thật (thêm 12 triệu). Nếu cước cao hơn nhiều, thử giao 2 tuần/lần nhưng lịch cố định.

#### Mã mô phỏng (đã chạy)

```python
import numpy as np, math
W, B = 52, 16                       # 52 tuan do, 16 tuan khoi dong
sell = np.round(np.random.default_rng(2026).normal(400, 40, W+B))
up = lambda x, m: math.ceil(max(0, x)/m - 1e-9) * m

def node(incoming, signal, batch, p, beta, L, ss, promo=False, init=0):
    inv, bl, pipe = init, 0, [incoming[:4].mean()]*L
    O, H = np.zeros(len(incoming)), np.zeros(len(incoming))
    for t in range(len(incoming)):
        inv += pipe.pop(0)
        need = incoming[t] + bl; s = min(inv, need); inv -= s; bl = need - s
        F = signal[max(0, t-p+1):t+1].mean()
        IP = inv + sum(pipe) - bl
        o = up(F + beta*(F*(L+1) + ss - IP - F), batch)
        if promo and t % 4 == 2: o += up(1.5*F, batch)
        pipe.append(o); O[t], H[t] = o, inv
    return O, H

for name, qd, qf, p, beta, promo, share in [
        ("truoc", 200, 500, 4, 1.0, True,  False),
        ("sau",    25, 100, 8, 0.5, False, True)]:
    od, hd = node(sell, sell, qd, p, beta, 1, 120, promo, 900 if promo else 600)
    of, hf = node(od, sell if share else od, qf, p, beta, 2, 200, False, 1500 if promo else 900)
    v = sell[B:].var()
    print(name, round(od[B:].var()/v, 2), round(of[B:].var()/v, 2),
          round(hd[B:].mean()), round(hf[B:].mean()),
          int(np.maximum(0, of[B:]-520).sum()), int((od[B:] > 0).sum()))
# truoc 104.93 173.65 884 902 9740 32
# sau   0.85 1.82 558 707 80 52
```

#### Bài học / hành động

1. Chủ xưởng đã đổ lỗi cho thị trường; số liệu chỉ về chính sách bán hàng của mình.
2. Đổi khuyến mãi từng đợt sang chiết khấu ổn định, thử trước với một đại lý và đo sản lượng 8 tuần.
3. Thương lượng lịch đặt tuần, lô nhỏ, đổi lại xưởng cam kết giao đúng hạn.
4. Họp 30 phút mỗi tuần: bán ra, tồn đại lý, đơn đang đi (xem [12-performance-measurement-and-sop.md](./12-performance-measurement-and-sop.md)).

---

## IV. Ứng dụng cho SME

### 4.1. Bạn đang đứng ở đâu trong chuỗi?

| Vị trí | Bạn chịu gì | Bạn kiểm soát được gì |
|---|---|---|
| Bán lẻ / quán | Ít bị hại nhất nhưng là nguồn phát tín hiệu | Lịch đặt đều, không đặt khống, chia sẻ bán ra |
| Đại lý / nhà phân phối | Tồn kho và vốn | Cỡ lô, khuyến mãi cho cấp dưới, cách dự báo |
| Xưởng sản xuất nhỏ | Công suất giật cục | Điều kiện đơn hàng, giá ổn định, lịch nhận đơn |
| Gia công cho khách lớn | Gần như không kiểm soát | Xin dự báo lăn, điều khoản khối lượng tối thiểu/hủy đơn, không đầu tư công suất theo một đợt đơn |

### 4.2. Lộ trình 90 ngày

| Tuần | Việc | Sản phẩm đầu ra | Chi phí chính |
|---|---|---|---|
| 1-2 | Chọn 5 SKU, lấy 26-52 tuần bán ra và đơn đặt | Bảng BW theo tuần và 4 tuần | Thời gian |
| 3 | Vẽ dòng thông tin: ai đặt, khi nào, dựa vào gì, lead time từng bước | Sơ đồ 1 trang | Thời gian |
| 4 | Chấm 4 nguyên nhân (mẫu 5.3) | 1-2 nguyên nhân chính | Thời gian |
| 5-8 | Thử 1-2 thay đổi với một đối tác: lịch cố định, giá ổn định, lô nhỏ | Số liệu trước - sau | Chuyến xe tăng, chiết khấu |
| 9-12 | Họp tuần, chia sẻ bán ra, quy tắc đặt có "hàng đang đi" | Quy trình viết sẵn | Công người |
| Sau 90 ngày | Mở rộng, cân nhắc VMI | Thỏa thuận bằng văn bản | Phần mềm |

### 4.3. Quy tắc đặt hàng đơn giản nên dùng

```
Lượng đặt = dự báo 1 kỳ + β × (mức mục tiêu - tồn kho - hàng đang đi + đơn nợ - dự báo 1 kỳ)
Mức mục tiêu = dự báo × (lead time + 1 kỳ xem xét) + tồn an toàn
β = 0,3 - 0,7 (thử trên dữ liệu cũ trước); làm tròn theo lô; không âm
```

Cách tính tồn an toàn khi cả cầu và lead time biến động: [10-inventory-optimization.md](./10-inventory-optimization.md).

### 4.4. Sai lầm thường gặp

1. Đo trên doanh thu thay vì số lượng.
2. Coi tuần hết hàng là tuần "cầu thấp".
3. Đặt thêm vì "thấy kho trống" mà không xem đơn đang về.
4. Vừa chạy khuyến mãi vừa đổ lỗi cho khách thất thường.
5. Đòi đại lý chia dữ liệu mà không cho họ lợi ích gì.
6. Cắt tồn đột ngột cuối năm để làm đẹp báo cáo.
7. Với hàng nhập khẩu lead time dài: quên rằng mỗi tuần lead time thêm đều khuếch đại (xem [07-global-supply-chain.md](../15-international-business/07-global-supply-chain.md)).

### 4.5. Dịp Tết và mùa cao điểm

Tăng đơn trước Tết là nhu cầu thật có mùa vụ, không phải lỗi. Tách nó ra: lập kế hoạch Tết riêng, chốt sớm với nhà cung cấp kèm điều kiện điều chỉnh theo mốc, và đừng đưa các tuần Tết vào trung bình động dùng cho ngày thường.

---

## V. Tools & Templates

### 5.1. Công cụ

| Công cụ | Dùng để | Chi phí tham khảo (tra tháng 12/2026) |
|---|---|---|
| Google Sheets / Excel | Đo BW, quy tắc đặt, bảng hàng đang đi | Sheets có bản miễn phí |
| Python (numpy) | Mô phỏng chính sách đặt | Miễn phí |
| Sapo | Ghi bán ra, tồn kho | Gói bán lẻ công bố trên [sapo.vn/bang-gia](https://sapo.vn/bang-gia.html): 170.000 - 999.000 đồng/tháng tùy gói; điều kiện thời hạn và phí khởi tạo cần xem báo giá |
| KiotViet | Tương tự | Bên thứ ba (Quasa) ghi 270.000 - 490.000 đồng/tháng; cần xác nhận với nhà cung cấp |
| Phần mềm hoạch định chuyên dụng (APS/IBP) | Dự báo, S&OP nhiều tầng | Báo giá riêng; thường chưa cần với SME |

Công nghệ theo dõi tồn tự động: [07-iot-internet-of-things.md](../13-technology-and-digital-transformation/07-iot-internet-of-things.md).

### 5.2. Mẫu bảng đo (Google Sheets)

| Cột A | B | C | D | E |
|---|---|---|---|---|
| Tuần | Bán ra | Đơn đặt đi | Tồn cuối tuần | Hàng đang đi |

```
BW theo tuần:  =VARP(C2:C53)/VARP(B2:B53)
CV bán ra:     =STDEVP(B2:B53)/AVERAGE(B2:B53)
CV đơn đặt:    =STDEVP(C2:C53)/AVERAGE(C2:C53)
Gộp 4 tuần:    tạo sheet phụ, =SUM() theo từng khối 4 dòng, rồi tính lại BW
```

### 5.3. Mẫu chẩn đoán 4 nguyên nhân (chấm 0 = không, 1 = đôi khi, 2 = thường xuyên)

| Câu hỏi | Nguyên nhân | Điểm |
|---|---|---|
| Người đặt có dự báo từ đơn của tầng dưới thay vì bán ra cuối? | Tín hiệu | |
| Lead time có dài hơn 2 chu kỳ đặt hàng? | Tín hiệu / lead time | |
| Có MOQ, chốt đơn cuối tháng, gom cho đầy xe? | Lô | |
| Có khuyến mãi theo đợt hoặc thưởng doanh số cuối kỳ? | Giá | |
| Từng chia hàng theo số đặt khi thiếu? Khách được hủy tự do? | Gaming | |
| Người đặt có xem hàng đang đi trước khi đặt? (không = 2) | Hành vi | |

Điểm 2 ở dòng nào thì xử lý dòng đó trước.

### 5.4. Mẫu thỏa thuận chia sẻ dữ liệu (một trang)

```
1. Dữ liệu chia sẻ: bán ra, tồn cuối tuần theo SKU; gửi trước 10h thứ Hai.
2. Mục đích: chỉ để bổ sung hàng; không dùng để ép giá, không chuyển cho bên thứ ba.
3. Cam kết của bên cung: thời gian giao, tỷ lệ giao đủ, lịch giao cố định.
4. Quy tắc bổ sung: mức tối thiểu - tối đa; ai quyết lượng; ngưỡng cần duyệt.
5. Khuyến mãi: báo trước tối thiểu ... tuần.
6. Rà soát sau 3 tháng; hai bên được dừng với thông báo ... ngày.
```

Điều khoản bảo mật và cạnh tranh cần người có chuyên môn pháp lý rà soát theo văn bản hiện hành.

---

## VI. Bài tập thực hành

### A. Câu hỏi

1. Cầu nhận vào 8 tuần: 100, 110, 90, 105, 95, 100, 110, 90. Đơn đặt đi: 100, 140, 40, 130, 80, 110, 140, 60. Tính BW theo phương sai và theo CV.
2. $L = 3$, $p = 6$. Cận dưới Chen là bao nhiêu? Giảm $L$ còn 1 thì sao?
3. Hai tầng, $L_1 = L_2 = 2$, $p = 4$. So sánh cận dưới khi phân tán và khi chia sẻ thông tin.
4. Đại lý cần 600 thùng, đoán nhà máy chỉ giao 75% số đặt. Họ sẽ đặt bao nhiêu? Đề xuất một quy tắc phân bổ triệt động cơ này.
5. Cầu trung bình 50/tuần, lead time 2 tuần, xem xét hàng tuần, tồn an toàn 30. Tồn kho 40, đang đi 90, không nợ, β = 0,5. Đặt bao nhiêu? Nếu người đặt quên hàng đang đi thì đặt bao nhiêu (β = 1)?
6. Tình huống: xưởng bánh kẹo thấy đơn đại lý tăng 60% trong 3 tuần, chủ muốn mua thêm máy. Bạn hỏi gì trước?

### B. Đáp án

1. Trung bình cầu 100, phương sai tổng thể 56,25; trung bình đơn 100, phương sai 1.225. $BW = 1.225/56{,}25 \approx 21{,}78$. Trung bình bằng nhau nên $BW_{CV} = \sqrt{21{,}78} \approx 4{,}67$.
2. $1 + 2 \cdot 3/6 + 2 \cdot 9/36 = 2{,}5$. Với $L = 1$: $1 + 1/3 + 1/18 \approx 1{,}39$.
3. Mỗi tầng: $1 + 1 + 0{,}5 = 2{,}5$; phân tán $2{,}5^2 = 6{,}25$. Chia sẻ: $\sum L = 4$: $1 + 2 + 2 = 5{,}0$.
4. $600/0{,}75 = 800$. Phân bổ theo tỷ trọng **bán ra** các tháng trước (không theo số đặt), kèm công bố lượng cung và hạn chế hủy đơn.
5. Mức mục tiêu $= 50 \times 3 + 30 = 180$. Vị thế tồn $= 40 + 90 = 130$. Đơn $= 50 + 0{,}5 \times (180 - 130 - 50) = 50$. Quên hàng đang đi (vị thế 40) và β = 1: $50 + (180 - 40 - 50) = 140$, gần gấp ba.
6. Bán ra cuối có tăng không? Đại lý đang tồn bao nhiêu? Có khuyến mãi, sợ thiếu hàng, hay đổi giá sắp tới? Đơn có được hủy không? Trong khi chờ: tăng ca hoặc thuê ngoài (đảo ngược được) trước khi mua máy (khó đảo ngược).

### C. Thực hành với mã

- Ở mục 2.9.2, đổi $\beta$ từ 0 đến 1 (bước 0,2) và vẽ chi phí đội. Chỗ nào chi phí giảm nhanh nhất?
- Ở case 3.4, chỉ đổi một thông số mỗi lần (p, β, cỡ lô) và ghi BW, tồn kho, số chuyến. Phương án nào bạn chọn nếu cước tăng gấp đôi?

---

## PHỤ LỤC: CHECKLIST HIỆU ỨNG ROI DA TỔNG HỢP

### P.1. Đo lường

□ Đã chọn SKU chính, đo theo số lượng
□ Có cả bán ra cuối và đơn đặt gốc, ít nhất 26 kỳ
□ Đã đánh dấu tuần hết hàng, khuyến mãi, Tết
□ Tính BW theo tuần và theo 4 tuần; ghi rõ dùng phương sai hay CV
□ Đo từng tầng để biết nơi khuếch đại

### P.2. Chẩn đoán và hành động

□ Người đặt xem được hàng đang đi và đơn nợ
□ Lead time từng bước đã được ghi và có mục tiêu rút ngắn
□ Lịch đặt cố định, lệch nhau giữa các khách; MOQ đã rà soát
□ Khuyến mãi và KPI bán hàng không khuyến khích dồn đơn cuối kỳ
□ Quy tắc phân bổ khi thiếu dựa trên bán ra, công bố trước
□ Có dữ liệu bán ra chia sẻ với ít nhất một đối tác chính
□ Quy tắc đặt hàng viết sẵn, đã thử trên dữ liệu cũ
□ Đã đánh giá cái giá: chuyến xe, chiết khấu, công người

### P.3. Trước khi đầu tư công suất vì đơn tăng

□ Bán ra cuối tăng tương ứng
□ Không có đơn trùng hoặc đặt khống rõ rệt
□ Đã thử phương án đảo ngược được (tăng ca, thuê ngoài)

### P.4. Bảng công thức và khung tổng hợp

| Nội dung | Công thức | Ghi nhớ |
|---|---|---|
| Tỷ số roi da | $BW = \operatorname{Var}(q)/\operatorname{Var}(D)$ | >1 khuếch đại |
| Theo CV | $CV_q/CV_D$ | Không trộn với tỷ số phương sai |
| Chen, trung bình động | $\ge 1 + 2L/p + 2L^2/p^2$ | Cận dưới, mô hình đơn giản |
| Chen, làm mượt mũ | $1 + 2L\alpha + 2L^2\alpha^2/(2-\alpha)$ | α lớn thì giật |
| LPW, AR(1) | $1 + 2\rho(1-\rho^{L+1})(1-\rho^{L+2})/(1-\rho)$ | ρ<0 thì làm mượt |
| Nhiều tầng, phân tán | $\prod(1 + 2L_i/p + 2L_i^2/p^2)$ | Nhân dồn |
| Nhiều tầng, chia sẻ | $1 + 2\sum L_i/p + 2(\sum L_i)^2/p^2$ | Giảm, không hết |
| Đặt hàng làm mượt | $q = \hat{D} + \beta(S - IP)$ | Đơn êm, tồn dao động hơn |
| Lượng nhập ước tính | Giá vốn + tồn cuối - tồn đầu | Đọc từ BCTC |

| 4 nguyên nhân (LPW) | Từ khóa giải pháp |
|---|---|
| Xử lý tín hiệu | Chia sẻ bán ra, rút lead time |
| Đặt theo lô | Lô nhỏ, lịch lệch nhau |
| Giá biến động | Giá ổn định |
| Gaming khi thiếu | Phân bổ theo bán ra |

---

*Tài liệu tham khảo: J. Forrester, Industrial Dynamics (1961); H. Lee, V. Padmanabhan, S. Whang, "Information Distortion in a Supply Chain: The Bullwhip Effect", Management Science 43(4), 1997, và "The Bullwhip Effect in Supply Chains", Sloan Management Review, xuân 1997; J. Sterman, "Modeling Managerial Behavior", Management Science 35(3), 1989, và [trang Beer Game tại MIT](https://web.mit.edu/jsterman/www/SDG/beergame.html); F. Chen, Z. Drezner, J. Ryan, D. Simchi-Levi, "Quantifying the Bullwhip Effect in a Simple Supply Chain", Management Science 46(3), 2000; J. Dejonckheere, S. Disney, M. Lambrecht, D. Towill, European Journal of Operational Research 147(3), 2003; M. Armony, E. Plambeck, Management Science 51(10), 2005; R. Croson, K. Donohue, Management Science 52(3), 2006; G. Cachon, T. Randall, G. Schmidt, "In Search of the Bullwhip Effect", M&SOM 9(4), 2007; R. Bray, H. Mendelson, "Information Transmission and the Bullwhip Effect", Management Science 58(5), 2012; Supermarket News, "Wal-Mart CPFR pilot charts course for in-stock growth" (16/06/1997); Cisco Systems, thông cáo 16/04/2001 và hồ sơ SEC quý 3 FY2001; Associated Press qua Washington Times (09/04/2020); báo cáo phân tích về MWG năm 2023 (BSC, ABS, Shinhan) và cơ sở dữ liệu ebroker; bảng giá Sapo (tra tháng 12/2026).*
