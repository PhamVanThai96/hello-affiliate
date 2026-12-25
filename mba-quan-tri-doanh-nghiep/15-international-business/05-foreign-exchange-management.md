# 05. Quản trị ngoại hối doanh nghiệp (Foreign Exchange Management) - Từ đo phơi nhiễm đến chính sách phòng ngừa và ngân quỹ

> **Mục tiêu**: Giúp chủ SME, kế toán trưởng và người học MBA xây một hệ thống quản trị ngoại hối vận hành được: biết doanh nghiệp đang phơi nhiễm ở đâu và bao nhiêu, quyết định phòng ngừa phần nào bằng công cụ nào, tổ chức ngân quỹ và kiểm soát nội bộ sao cho công cụ phòng ngừa không biến thành đầu cơ.

*Số liệu thị trường cập nhật đến 25/12/2026. Tỷ giá, lãi suất và quy định ngoại hối thay đổi thường xuyên; trước khi quyết định phải lấy số mới và đối chiếu văn bản hiện hành. Bài này không phải tư vấn pháp lý, thuế hay đầu tư.*

Phần lý thuyết tỷ giá (cách niêm yết, ngang giá sức mua, ngang giá lãi suất, chế độ tỷ giá của Việt Nam, công thức kỳ hạn và thị trường tiền) đã có ở [08. Tỷ giá hối đoái](../8-ECONOMICS/08-exchange-rates.md). Bài này trả lời câu hỏi tiếp theo: **doanh nghiệp tổ chức việc quản trị ngoại hối như thế nào.**

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist và khung tổng hợp

## I. Khái niệm & Lý thuyết

### 1.1. Quản trị ngoại hối giải quyết vấn đề gì?

Doanh nghiệp kiếm lời từ việc làm tốt một thứ: chế biến hạt điều, may áo, lắp thiết bị. Tỷ giá là biến số nằm ngoài năng lực đó nhưng có thể quyết định lãi hay lỗ. **Quản trị ngoại hối (foreign exchange management)** là tập hợp quy trình để:

1. **Nhìn thấy** phơi nhiễm (exposure): khoản tiền nào, đồng nào, ngày nào, chắc chắn đến đâu.
2. **Đo** tác động: tỷ giá đi 1%, 5% thì lợi nhuận và tiền mặt đổi bao nhiêu.
3. **Quyết định** giữ lại rủi ro nào và chuyển đi rủi ro nào.
4. **Thực hiện và kiểm soát**: đúng người, đúng hạn mức, đúng chứng từ.

Mục tiêu không phải "thắng thị trường". Mục tiêu là **dòng tiền đủ ổn định để doanh nghiệp làm được kế hoạch của mình**: trả lương, trả nợ đúng hạn, mua nguyên liệu đúng mùa, đầu tư đúng tiến độ.

### 1.2. Phơi nhiễm là gì?

Adler và Dumas (1984) đề xuất cách hiểu được dùng rộng rãi: phơi nhiễm là **độ nhạy của giá trị doanh nghiệp (hoặc dòng tiền) đối với thay đổi của tỷ giá**. Cách hiểu này quan trọng vì nó khác với "có bao nhiêu ngoại tệ". Một công ty không có đồng USD nào vẫn phơi nhiễm nếu đối thủ nhập khẩu rẻ đi khi VND lên giá.

Rủi ro (risk) là tỷ giá **biến động**; phơi nhiễm (exposure) là **mức độ bạn bị ảnh hưởng** khi nó biến động. Doanh nghiệp không điều khiển được rủi ro, nhưng điều khiển được phơi nhiễm.

```
Thiệt hại có thể xảy ra ≈  Phơi nhiễm (bao nhiêu tiền)  x  Biến động (tỷ giá đi bao xa)
                           [doanh nghiệp chỉnh được]        [doanh nghiệp không chỉnh được]
```

### 1.3. Ba loại phơi nhiễm

| Loại | Câu hỏi | Ai quan tâm nhất | Chân trời | Công cụ điển hình |
|---|---|---|---|---|
| Giao dịch (transaction) | Khoản đã cam kết sẽ đổi ra bao nhiêu đồng? | Giám đốc tài chính | Vài tuần đến 1 năm | Netting, kỳ hạn, hoán đổi |
| Chuyển đổi (translation) | Hợp nhất báo cáo lệch bao nhiêu? | Cổ đông, ngân hàng | Ngày lập báo cáo | Cân đối tài sản và nợ cùng đồng tiền |
| Kinh tế (economic/operating) | Lợi thế cạnh tranh và dòng tiền tương lai đổi ra sao? | Chủ doanh nghiệp | Nhiều năm | Nguồn cung, thị trường, sản xuất, định giá |

Có thể nhớ theo thời gian: **chuyển đổi nhìn quá khứ** (sổ sách), **giao dịch nhìn hợp đồng đang chạy**, **kinh tế nhìn tương lai**. Khái niệm phơi nhiễm kinh tế được phát triển từ các nghiên cứu như Shapiro (1975), cho thấy tỷ giá thực làm thay đổi chi phí, giá bán và thị phần ngay cả khi không có hợp đồng ngoại tệ.

### 1.4. Vì sao phải phòng ngừa? (và vì sao có người nói không cần)

Đây là chỗ người mới hay bỏ qua: **về lý thuyết thuần túy, phòng ngừa có thể không tạo ra giá trị.** Theo định lý Modigliani-Miller, nếu thị trường hoàn hảo thì cổ đông tự đa dạng hóa được rủi ro tỷ giá, và doanh nghiệp trả phí phòng ngừa chỉ để làm việc cổ đông tự làm được. Phòng ngừa tạo giá trị khi thị trường **không** hoàn hảo:

| Lý do | Logic | Nguồn lý thuyết |
|---|---|---|
| Chi phí kiệt quệ tài chính | Một cú sốc tỷ giá có thể làm vỡ cam kết nợ; phá sản và đàm phán lại rất tốn kém | Smith & Stulz (1985) |
| Thuế lũy tiến hoặc lỗ không được bù | Lợi nhuận dao động mạnh làm tổng thuế cao hơn lợi nhuận đều | Smith & Stulz (1985) |
| Đủ tiền cho cơ hội đầu tư | Năm lỗ tỷ giá thường là năm phải cắt đầu tư tốt vì vốn ngoài đắt | Froot, Scharfstein & Stein (1993) |
| Đánh giá người quản lý | Lợi nhuận nhiễu vì tỷ giá làm khó tách năng lực thật | Lập luận quản trị |

Với SME Việt Nam, hai dòng đầu và dòng thứ ba là mạnh nhất: vốn tự có mỏng, vay ngân hàng là chủ yếu, cổ đông (thường là gia đình) **không đa dạng hóa được** vì toàn bộ tài sản nằm trong một doanh nghiệp.

#### Bằng chứng thực nghiệm: không thần thánh hóa

- Allayannis và Weston (2001) thấy các công ty Mỹ dùng công cụ phái sinh ngoại tệ có giá trị thị trường cao hơn (mức ước tính được trích dẫn khoảng 4% trở lên).
- Jin và Jorion (2006), nghiên cứu 119 công ty dầu khí Mỹ, thấy phòng ngừa làm giá cổ phiếu ít nhạy với giá dầu khí hơn nhưng **không** làm tăng giá trị thị trường.
- Các nghiên cứu sau cho kết quả lẫn lộn; khó tách nhân quả vì công ty quản trị tốt cũng có xu hướng phòng ngừa.

Kết luận thận trọng: phòng ngừa **giảm biến động** khá chắc chắn; **tăng giá trị** thì tùy hoàn cảnh.

#### Dự báo tỷ giá không thay được phòng ngừa

Meese và Rogoff (1983) cho thấy các mô hình cấu trúc khó dự báo tỷ giá ngắn hạn tốt hơn bước đi ngẫu nhiên (random walk). Kết quả này đã được tranh luận nhiều thập kỷ, nhưng bài học thực hành vẫn đúng: đừng xây chính sách trên niềm tin "tôi biết tỷ giá sẽ đi đâu". Ngoài ra Jorion (1990) và nhiều nghiên cứu sau cho thấy phơi nhiễm đo qua giá cổ phiếu thường yếu hơn kỳ vọng ("câu đố phơi nhiễm"); Bartram, Brown và Minton (2010) giải thích một phần bằng việc doanh nghiệp đã chuyển giá, phòng ngừa tự nhiên và dùng công cụ tài chính.

### 1.5. Năm hiểu lầm phổ biến

| Hiểu lầm | Đúng là |
|---|---|
| "Phòng ngừa để kiếm lời" | Phòng ngừa để giảm bất định; khi tỷ giá đi có lợi, bạn sẽ "mất cơ hội", đó là giá của sự chắc chắn |
| "Tỷ giá kỳ hạn là dự báo của ngân hàng" | Kỳ hạn chủ yếu là phép tính từ chênh lệch lãi suất (và ở Việt Nam còn bị trần) |
| "Doanh nghiệp mua quyền chọn USD/VND được như nước ngoài" | Theo định nghĩa tại Thông tư 02/2021/TT-NHNN (bản hợp nhất [108/2026](https://lawplayer.com/vn/act/vn-congbao-470602)), quyền chọn là giữa **một ngoại tệ với ngoại tệ khác**; đừng lập kế hoạch dựa vào quyền chọn USD/VND, hỏi ngân hàng và đối chiếu văn bản |
| "Vay USD lãi thấp là phòng ngừa" | Chỉ khi có **doanh thu USD** đủ để trả; nếu không, đó là tạo phơi nhiễm mới |
| "Phòng 100% là an toàn nhất" | Nếu đơn hàng hủy, hợp đồng kỳ hạn vẫn phải thực hiện và trở thành đầu cơ |

## II. Chi tiết từng thành phần

### 2.1. Đo phơi nhiễm giao dịch

#### 2.1.1. Bảng vị thế theo đồng tiền và thời điểm

Nguyên tắc: **một đồng tiền một dòng, một kỳ một cột**, tách mức chắc chắn.

$$\text{Phơi nhiễm ròng}_{c,t} = \text{Thu}_{c,t} - \text{Chi}_{c,t}$$

Trong đó $c$ là đồng tiền, $t$ là kỳ (tuần hoặc tháng). Chỉ bù trừ các khoản **cùng đồng tiền và gần cùng thời điểm**; thu tháng 6 không che được chi tháng 3 nếu không có hạn mức vay hoặc hoán đổi.

| Mức chắc chắn | Ví dụ | Cách tính vào bảng |
|---|---|---|
| A: đã có hóa đơn | Đã giao hàng, chờ thanh toán | 100% |
| B: đã ký hợp đồng | Chưa giao | 100%, gắn cờ rủi ro hoãn/hủy |
| C: dự báo | Khách quen, chưa ký | Ghi riêng, có hệ số xác suất |

#### 2.1.2. Độ nhạy và điểm hòa vốn tỷ giá

Với tỷ giá cùng đổi một tỷ lệ $\delta$ cho cả giá mua và giá bán:

$$\Delta LN = \delta \times (\text{Thu ngoại tệ} \times S_{mua} - \text{Chi ngoại tệ} \times S_{bán})$$

$$\delta^* = \frac{LN_0}{\text{Thu ngoại tệ} \times S_{mua} - \text{Chi ngoại tệ} \times S_{bán}}$$

$\delta^*$ là mức VND lên giá làm lợi nhuận về 0 (với doanh nghiệp xuất ròng). Với doanh nghiệp nhập ròng, dấu đảo ngược: nguy cơ là VND **mất giá**.

#### 2.1.3. Value at Risk và Cash-Flow-at-Risk

Bảng độ nhạy trả lời "nếu tỷ giá đi 5%". Nó không nói **5% có khả năng xảy ra thế nào**. **Value at Risk (VaR)**, được phổ biến trong ngành tài chính đầu thập niên 1990 (tài liệu RiskMetrics của J.P. Morgan là mốc hay được nhắc), gán thêm xác suất:

$$VaR = V \times \sigma \times \sqrt{t} \times z$$

- $V$: giá trị phơi nhiễm quy đổi ra đồng.
- $\sigma$: độ biến động năm của tỷ giá.
- $t$: thời gian đến khi thanh toán, tính bằng năm (căn bậc hai vì giả định biến động các kỳ độc lập).
- $z$: hệ số tin cậy, 1,645 cho 95% một phía.

Ví dụ giả định minh họa: phơi nhiễm 500.000 USD, giá 25.770, sáu tháng, $\sigma = 3\%$: $V = 12{,}885$ tỷ, $VaR = 12{,}885 \times 0{,}03 \times \sqrt{0{,}5} \times 1{,}645 \approx 0{,}450$ tỷ.

**Giới hạn phải nhớ**:

- Giả định phân phối chuẩn, trong khi tỷ giá được quản lý thường đứng yên lâu rồi **nhảy một bậc** (phá giá, nới biên độ). VaR tính từ giai đoạn yên ả sẽ đánh giá thấp rủi ro.
- VaR không cho biết lỗ bao nhiêu **khi** vượt ngưỡng 5%.
- Vì vậy luôn kèm **kịch bản căng thẳng (stress test)**: ví dụ nhảy 9% như đợt điều chỉnh tháng 2/2011. Xem thêm [kế hoạch kịch bản](../1-strategic-management/07-scenario-planning.md).

**Cash-Flow-at-Risk (CFaR)** áp cùng logic cho dòng tiền dự báo cả kỳ kế hoạch: "với xác suất 95%, lợi nhuận tiền mặt không thấp hơn X".

### 2.2. Đo phơi nhiễm chuyển đổi

Phát sinh khi hợp nhất công ty con ở nước ngoài hoặc đánh giá lại khoản mục tiền tệ gốc ngoại tệ.

$$\text{Phơi nhiễm chuyển đổi} = \text{Tài sản bằng ngoại tệ} - \text{Nợ bằng ngoại tệ}$$

Có nên phòng ngừa? Đa số SME **không** nên chi tiền để phòng ngừa một khoản chỉ trên sổ, trừ khi nó làm vỡ điều kiện vay (covenant) hoặc ảnh hưởng quyết định bán công ty. Cách rẻ nhất: vay bằng đồng của công ty con để tài sản và nợ cùng đồng tiền. Lưu ý kế toán: từ năm tài chính 2026, chế độ kế toán doanh nghiệp theo Thông tư 99/2025/TT-BTC; xử lý chênh lệch tỷ giá cho kế toán và cho thuế có thể khác nhau (cần đối chiếu văn bản hiện hành, hỏi kế toán trưởng).

### 2.3. Đo phơi nhiễm kinh tế

Khó đo vì phải hỏi "tỷ giá thay đổi thì **khách hàng và đối thủ** làm gì". Cách làm thực dụng cho SME là bảng câu hỏi:

| Câu hỏi | Nếu trả lời "có" |
|---|---|
| Đối thủ chính đến từ nước có đồng tiền đang yếu đi? | Giá của họ rẻ hơn tương đối |
| Nguyên liệu nội địa được định giá theo giá thế giới bằng USD? | Chi phí "VND" thực ra phơi nhiễm USD |
| Khách có thể chuyển nguồn hàng nhanh? | Không chuyển được giá, phải chịu biên |
| Hơn một nửa doanh thu từ một thị trường, một đồng tiền? | Tập trung rủi ro |

Định lượng sơ bộ: hồi quy lợi nhuận gộp hằng quý theo thay đổi tỷ giá thực (nếu có từ 12 quý dữ liệu trở lên), nhưng mẫu nhỏ rất nhiễu, nên coi là gợi ý, không phải kết luận.

**Phòng ngừa kinh tế là quyết định chiến lược**, không phải giao dịch ngân hàng: đa dạng nguồn cung ([chuỗi cung ứng toàn cầu](./07-global-supply-chain.md)), đa dạng thị trường ([chiến lược quốc tế](./09-international-strategy.md)), khác biệt hóa để có quyền định giá.

### 2.4. Chính sách phòng ngừa

#### 2.4.1. Bốn quyết định phải viết ra giấy

1. **Mục tiêu**: bảo vệ biên lợi nhuận ngân sách, hay tiền mặt trả nợ, hay điều kiện vay?
2. **Phạm vi**: đồng tiền nào, loại phơi nhiễm nào, chân trời bao xa.
3. **Tỷ lệ phòng ngừa (hedge ratio)** theo mức chắc chắn.
4. **Công cụ được phép và quyền phê duyệt**: kèm danh sách **cấm**.

#### 2.4.2. Tỷ lệ phòng ngừa

$$h = \frac{\text{Giá trị đã phòng ngừa}}{\text{Phơi nhiễm ròng}}$$

| Kiểu chính sách | Cách làm | Ưu | Nhược |
|---|---|---|---|
| Không phòng | $h = 0$ | Không phí | Đặt cược toàn bộ |
| Cố định | ví dụ $h = 75\%$ mọi lúc | Đơn giản, chống cảm tính | Không theo độ chắc chắn |
| Phân tầng (layered) | khóa dần: xa ít, gần nhiều | Bình quân hóa giá | Cần kỷ luật lịch |
| Theo quan điểm (selective) | đổi $h$ theo dự báo | Linh hoạt | Dễ trượt thành đầu cơ |

Vì sao không phải lúc nào cũng $h = 100\%$? Khi **số lượng** ngoại tệ cũng bất định (đơn có thể hủy), phần phòng ngừa thừa tạo phơi nhiễm ngược. Công thức tỷ lệ tối thiểu hóa phương sai cho ý tưởng này:

$$h^* = \frac{\text{Cov}(\Delta CF, \Delta S)}{\text{Var}(\Delta S)}$$

$\Delta CF$ là thay đổi dòng tiền đồng, $\Delta S$ là thay đổi giá trị của một đơn vị công cụ phòng ngừa. Công thức cho ra $h^*$ tính bằng **số đơn vị ngoại tệ** cần phòng; chia cho phơi nhiễm kỳ vọng mới ra tỷ lệ phần trăm. Nếu lượng ngoại tệ thu được đi ngược chiều tỷ giá (ví dụ VND mất giá thì khách ép giảm số lượng đặt), $h^*$ thấp hơn 100%.

#### 2.4.3. Chọn công cụ

| Công cụ | Bảo vệ kiểu gì | Chi phí | Hợp khi | Cảnh báo |
|---|---|---|---|---|
| Netting / phòng ngừa tự nhiên | Triệt tiêu phơi nhiễm | Gần như không | Vừa thu vừa chi một đồng | Lệch thời điểm |
| Điều khoản giá trong hợp đồng | Chuyển rủi ro cho đối tác | Đàm phán | B2B, hợp đồng dài | Khách có thể từ chối |
| Kỳ hạn (forward) | Khóa cứng | Điểm kỳ hạn, hạn mức | Khoản chắc chắn | Mất phần lợi khi tỷ giá đi thuận |
| Hoán đổi (swap) | Dời thời điểm | Chênh lệch hoán đổi | Thu và chi lệch ngày | Không tự loại phơi nhiễm ròng |
| Quyền chọn (option) | Sàn/trần, giữ phần lợi | Phí trả trước | Khoản chưa chắc, cặp ngoại tệ có thị trường | Phí cao khi biến động lớn |
| Collar (mua put, bán call) | Khoảng giá | Có thể gần 0 phí | Muốn bỏ phí, chấp nhận trần | Bán quyền chọn tạo nghĩa vụ |
| Thị trường tiền | Khóa qua vay/gửi | Chênh lệch lãi | Được vay ngoại tệ | Điều kiện vay |

Công thức tổng giá trị thu được sau một đợt đáo hạn (khoản thu ngoại tệ $Q$, tỷ giá lúc đó $S_1$):

| Công cụ | Giá trị nhận được |
|---|---|
| Không phòng | $Q \times S_1$ |
| Kỳ hạn $F$ | $Q \times F$ |
| Mua put giá thực hiện $K$, phí $P$ | $Q \times \max(S_1, K) - P$ |
| Collar sàn $K_1$, trần $K_2$, phí 0 | $Q \times \min(\max(S_1, K_1), K_2)$ |

Công thức định giá quyền chọn ngoại tệ (Garman và Kohlhagen, 1983, mở rộng Black-Scholes) cho biết phí tăng theo biến động, thời hạn và phụ thuộc chênh lệch lãi suất hai đồng tiền. SME không cần tự định giá, nhưng nên hỏi ít nhất hai ngân hàng và so phí theo phần trăm danh nghĩa.

#### 2.4.4. Công cụ cần đặc biệt tránh: sản phẩm có đòn bẩy và lãi bị chặn

Các dạng như **accumulator** hoặc **target redemption forward (TARF/TRF)** cho giá tốt hơn kỳ hạn thường, đổi lại: khi tỷ giá thuận lợi thì hợp đồng **tự kết thúc** sau khi bạn lãi đủ một mức; khi bất lợi bạn **buộc mua gấp nhiều lần** và kéo dài. Quy tắc cho SME: *nếu không tự vẽ được bảng lãi/lỗ ở 5 mức tỷ giá và không chịu được mức xấu nhất, không ký.*

### 2.5. Netting: giảm số tiền phải đổi

#### 2.5.1. Bù trừ song phương và đa phương

- **Bù trừ song phương**: hai bên nợ nhau, chỉ trả phần chênh.
- **Bù trừ đa phương (multilateral netting)**: nhiều công ty trong tập đoàn gửi hóa đơn về một trung tâm; mỗi công ty chỉ trả hoặc nhận một khoản ròng.

Ví dụ giả định minh họa (nghìn USD): công ty mẹ Việt Nam (VN), công ty con Thái Lan (TH), Singapore (SG).

| Bên trả \ Bên nhận | VN | TH | SG |
|---|---|---|---|
| VN | - | 400 | 250 |
| TH | 300 | - | 200 |
| SG | 500 | 150 | - |

```
Trước netting: 6 lệnh chuyển, tổng 1.800 nghìn USD
      VN <--------> TH
        \          /
         \        /
          v      v
             SG

Vị thế ròng = tổng nhận - tổng trả
  VN: 800 - 650 = +150   (nhận)
  TH: 550 - 500 =  +50   (nhận)
  SG: 450 - 650 = -200   (trả)

Sau netting: SG trả VN 150, SG trả TH 50  =>  tổng 200 nghìn USD
```

Số tiền phải chuyển giảm $1 - 200/1.800 = 88{,}9\%$. Với chi phí chuyển đổi và phí giả định 0,5% giá trị, chi phí giảm từ 9.000 USD xuống 1.000 USD mỗi kỳ.

**Lưu ý pháp lý Việt Nam**: bù trừ công nợ với bên nước ngoài liên quan quy định thanh toán, chứng từ, kế toán và thuế; không phải mọi hình thức bù trừ xuyên biên giới đều được phép. Cần hỏi ngân hàng và luật sư trước khi thiết kế (đối chiếu văn bản hiện hành).

#### 2.5.2. Các kỹ thuật nội bộ khác

| Kỹ thuật | Cơ chế | Rủi ro/giới hạn |
|---|---|---|
| Khớp đồng tiền (matching) | Chọn đồng hóa đơn để thu và chi trùng nhau | Đối tác phải đồng ý |
| Dẫn trước, trì hoãn (leading/lagging) | Trả sớm đồng sắp lên giá, thu muộn đồng sắp yếu | Là đặt cược; ảnh hưởng uy tín và vốn lưu động |
| Trung tâm lập hóa đơn lại (reinvoicing center) | Một đơn vị mua của công ty sản xuất và bán cho công ty phân phối, gom rủi ro | Chịu quy định chuyển giá và thuế; xem [11](./11-international-tax-legal-and-compliance.md) |
| Đa dạng đồng tiền doanh thu | Nhiều đồng không biến động cùng chiều | Tăng độ phức tạp |

### 2.6. Ngân quỹ (treasury) và kiểm soát nội bộ

#### 2.6.1. Tập trung hay phân tán?

| Mô hình | Đặc điểm | Hợp với |
|---|---|---|
| Phân tán | Mỗi đơn vị tự mua bán ngoại tệ | Đơn vị độc lập, ít giao dịch chung |
| Tập trung | Trung tâm ngân quỹ netting, phòng ngừa, đàm phán giá | Tập đoàn có nhiều thu chi chéo |
| Lai | Đơn vị ghi nhận phơi nhiễm, trung tâm thực hiện | Phần lớn doanh nghiệp đang lớn |

Gom tiền (cash pooling) xuyên biên giới có giá trị ở tập đoàn đa quốc gia, nhưng Việt Nam quản lý chặt dòng vốn và ngoại tệ, nên đừng sao chép mô hình nước ngoài mà không kiểm tra pháp lý.

#### 2.6.2. Tách ba vai trò

```
  Front office              Middle office                Back office
  (giao dịch)               (kiểm soát rủi ro)           (xác nhận, kế toán)
  - Đặt lệnh  ----------->  - So với hạn mức  -------->  - Đối chiếu xác nhận ngân hàng
  - Chọn giá                - Định giá lại (MTM)         - Thanh toán, hạch toán
         \________________ Người đặt lệnh KHÔNG tự xác nhận và thanh toán ________________/
```

**Vì sao tách?** Phần lớn thảm họa phái sinh không đến từ công cụ mà từ một người hoặc nhóm vừa quyết định vừa tự kiểm tra, nên lỗ được giấu hoặc nhận ra muộn. SME không đủ người thì tối thiểu: kế toán trưởng đặt lệnh, **giám đốc duyệt**, ngân hàng gửi xác nhận thẳng cho một người thứ ba.

**Mark-to-market (MTM)**: định giá lại hợp đồng chưa đáo hạn theo giá thị trường, hằng tuần hoặc hằng tháng. Nhìn MTM của công cụ **cùng với** khoản được phòng ngừa; lỗ kỳ hạn thường đi kèm lãi ở khoản gốc.

#### 2.6.3. Kế toán phòng ngừa

IFRS 9 cho phép **kế toán phòng ngừa (hedge accounting)** để lãi lỗ của công cụ và khoản được phòng ngừa vào cùng kỳ, đổi lại phải lập hồ sơ phòng ngừa và chứng minh quan hệ kinh tế. Việt Nam đang theo lộ trình áp dụng IFRS (Đề án theo Quyết định 345/QĐ-BTC năm 2020); phần lớn SME hạch toán theo chế độ kế toán Việt Nam, nên cần hỏi kế toán trưởng và kiểm toán viên trước khi ký công cụ có giá trị lớn.

### 2.7. Đồng tiền lập hóa đơn và định giá

Chọn đồng hóa đơn là quyết định phòng ngừa rẻ nhất, thường bị bỏ quên.

| Ai chịu rủi ro | Hóa đơn bằng | Khi nào hợp lý |
|---|---|---|
| Người mua | Đồng của người bán | Người bán có sức mặc cả |
| Người bán | Đồng của người mua | Cần thắng đơn hàng |
| Chia sẻ | Điều khoản dải tỷ giá (currency band/sharing clause) | Quan hệ dài hạn |

Lưu ý: giao dịch trong lãnh thổ Việt Nam nói chung không được niêm yết hay thanh toán bằng ngoại tệ trừ trường hợp được phép; điều khoản điều chỉnh giá phải được luật sư rà. Điều kiện giao hàng và phương thức thanh toán quyết định **khi nào** phơi nhiễm bắt đầu và kết thúc: xem [10. Incoterms, thanh toán và FTA](./10-incoterms-payment-and-fta.md). Phơi nhiễm còn liên quan [rủi ro quốc gia](./06-country-risk-analysis.md) (khả năng chuyển đổi, kiểm soát vốn) mà hợp đồng kỳ hạn không che được.

## III. Case Studies thực tế

> Độ tin cậy: sự kiện của Merck, CITIC Pacific và Vietnam Airlines lấy từ nguồn công bố hoặc báo chí có dẫn link; phần tính bổ sung gắn nhãn "giả định minh họa" hoặc "tính của người viết". Case 3.4 và 3.5 là tình huống tự thiết kế. Các case Porsche và Nhiệt điện Phả Lại đã phân tích ở [bài 08](../8-ECONOMICS/08-exchange-rates.md) nên không lặp lại.

### 3.1. Case thành công: Merck xây chính sách phòng ngừa từ chiến lược, không từ dự báo

#### Bối cảnh

Cuối thập niên 1980, hãng dược Mỹ Merck có doanh thu lớn ở nước ngoài trong khi chi phí nghiên cứu phát triển (R&D) chủ yếu bằng USD. Phó chủ tịch kiêm thủ quỹ Judy Lewent và John Kearney mô tả cách làm của hãng trong bài "Identifying, Measuring, and Hedging Currency Risk at Merck" trên *Journal of Applied Corporate Finance* (1990, tập 2, trang 19-28) ([Wiley](https://onlinelibrary.wiley.com/doi/10.1111/j.1745-6622.1990.tb00184.x)).

#### Số liệu và lập luận đã công bố

- Theo một bản tóm tắt bài giảng thứ cấp: khoảng 38% doanh thu ở nước ngoài, khoảng 40 đồng tiền (chưa đối chiếu với bản gốc).
- Theo [Damodaran](https://pages.stern.nyu.edu/~adamodar/pdfiles/valrisk/ch10.pdf), lập luận cốt lõi: lợi nhuận dao động vì tỷ giá có thể ảnh hưởng khả năng trả cổ tức và **tiếp tục đầu tư R&D**, vì thị trường khó phân biệt sụt lãi do tỷ giá hay do quản lý.
- Các bản tóm tắt mô tả quy trình năm bước và quyền chọn là công cụ được ưa dùng.

#### Phân tích từng bước

| Bước (diễn giải lại) | Câu hỏi | Bài học thiết kế |
|---|---|---|
| 1. Dự báo biến động tỷ giá | Đồng USD có thể mạnh lên đến đâu? | Dùng dải kịch bản, không một con số |
| 2. Tác động lên kế hoạch chiến lược nhiều năm | R&D và đầu tư có bị đe dọa? | Gắn phơi nhiễm với kế hoạch, không với quý |
| 3. Có phòng ngừa không | Lợi ích so với phí | Lý do kiểu Froot-Scharfstein-Stein |
| 4. Chọn công cụ | Kỳ hạn hay quyền chọn | Quyền chọn giữ lại phần lợi khi USD yếu |
| 5. Lập chương trình | Kỳ hạn, giá thực hiện, lượng | Triển khai dần |

#### Minh họa định lượng (giả định minh họa, không phải số của Merck)

Doanh thu nước ngoài 1.000 triệu USD (theo tỷ giá hiện tại). Mua quyền chọn bảo vệ tại mức hiện tại, phí 3% (30 triệu). USD mạnh lên $a$ làm doanh thu quy đổi còn $1.000/(1+a)$.

| USD thay đổi | Không phòng ngừa | Có quyền chọn |
|---|---|---|
| Yếu 10% | 1.111 | 1.081 |
| Không đổi | 1.000 | 970 |
| Mạnh 10% | 909 | 970 |
| Mạnh 20% | 833 | 970 |

Ở mức mạnh 20%, chênh lệch 137 triệu chính là phần ngân sách R&D được giữ lại. Giá phải trả là 30 triệu trong các năm thuận lợi.

#### Diễn giải kinh doanh

Điểm đáng học không phải "quyền chọn tốt" mà là **trình tự suy nghĩ**: xác định điều gì trong chiến lược bị đe dọa, rồi mới chọn công cụ. Đánh giá thành công ở đây là về quy trình được công bố và được giới học thuật dùng làm ví dụ; bài này **không** khẳng định chương trình đem lại lãi ròng bao nhiêu vì không có số kiểm chứng.

#### Bài học

1. Viết ra "khoản chi nào không được phép cắt vì tỷ giá" (lương, trả nợ, mở dây chuyền).
2. Phòng ngừa theo mục tiêu đó, chấp nhận phí như phí bảo hiểm.
3. Công cụ Merck dùng chưa chắc có cho USD/VND; SME Việt Nam áp dụng **quy trình**, thay công cụ.

### 3.2. Case thất bại: CITIC Pacific và hợp đồng target redemption forward (2008)

#### Bối cảnh

CITIC Pacific (Hồng Kông) đầu tư dự án quặng sắt Sino Iron tại Australia, cần đô la Australia (AUD). Theo [tóm lược của Davis Polk](https://www.davispolk.com/sites/default/files/2017-04-10_hong_kong_market_misconduct_tribunal_rejects_hong_kong_sfc_case_in_citic_pacific.pdf) về phán quyết của Tòa xử hành vi sai phạm thị trường (Market Misconduct Tribunal - MMT), tháng 7/2008 công ty quyết định phòng ngừa nhu cầu **500 triệu AUD** của dự án, và trong tháng 7-8/2008 ký nhiều hợp đồng target redemption forward. (Davis Polk ghi rõ đã đại diện một cựu lãnh đạo của công ty trong vụ việc.)

#### Số liệu công bố

- Tỷ giá AUD giảm mạnh từ tháng 7 đến tháng 9/2008.
- Ngày 20/10/2008, công ty phát cảnh báo lợi nhuận; lỗ định giá theo thị trường của hợp đồng còn hiệu lực hơn **14,7 tỷ HKD** tại thời điểm đó.
- Một [tài liệu giảng dạy](https://fatih.ai/teaching/derivatives-case-studies/citic-pacific-accumulators/) và báo cáo MMT (qua trích dẫn) nêu quy mô nghĩa vụ tối đa khoảng 9,4 tỷ AUD; tài liệu giảng dạy so với nhu cầu vốn còn lại của dự án khoảng 1,6 tỷ AUD.

#### Phân tích từng bước

**Bước 1 - Tỷ lệ phòng ngừa thật**

- So với nhu cầu 500 triệu AUD nêu trong quyết định: $9{,}4/0{,}5 = 18{,}8$ lần.
- So với 1,6 tỷ AUD: $9{,}4/1{,}6 \approx 5{,}9$ lần.

Cả hai cách đo đều cho thấy nghĩa vụ tối đa vượt xa nhu cầu. Đó không còn là phòng ngừa.

**Bước 2 - Cấu trúc bất đối xứng (giả định minh họa, không phải điều khoản thật)**

Giả sử mỗi kỳ: nếu AUD trên giá thực hiện 0,89 USD thì mua 100 triệu AUD; nếu dưới thì phải mua 250 triệu AUD.

| AUD/USD | Lãi (+) / lỗ (-) một kỳ, triệu USD |
|---|---|
| 0,95 | +6,0 |
| 0,89 | 0 |
| 0,80 | -22,5 |
| 0,70 | -47,5 |
| 0,60 | -72,5 |

Lãi nhỏ và bị chặn (trong TARF thật còn có ngưỡng tự kết thúc), lỗ gấp nhiều lần và tích lũy.

**Bước 3 - Sai ở đâu**

| Chốt kiểm soát | Cần có |
|---|---|
| Tỷ lệ phòng ngừa tối đa so với phơi nhiễm | Không quá 100% nhu cầu đã xác định |
| Stress test trước khi ký | Lỗ ở mức AUD giảm 30% |
| MTM và báo cáo định kỳ | Cấp quản lý thấy sớm |
| Sản phẩm đòn bẩy | Cấm, hoặc duyệt ở hội đồng quản trị |

#### Kết cục pháp lý (chỉ nêu điều đã công bố)

Cơ quan quản lý chứng khoán Hồng Kông đã khởi kiện về công bố thông tin. Ngày 10/4/2017 MMT kết luận **không có giám đốc điều hành nào tại thời điểm đó có hành vi sai phạm thị trường**. Vụ kiện dân sự đòi bồi thường cho nhà đầu tư: người viết chưa kiểm chứng được kết quả. Phán quyết về công bố thông tin không phải là đánh giá về chất lượng quản trị rủi ro.

#### Bài học

1. Sản phẩm "giá đẹp hơn kỳ hạn" là vì bạn đang **bán** rủi ro đuôi cho ngân hàng.
2. Hỏi "nghĩa vụ tối đa là bao nhiêu?" chứ không chỉ "lãi kỳ vọng bao nhiêu?".
3. Phòng ngừa vượt phơi nhiễm là đầu cơ, dù tên gọi là gì.

### 3.3. Case Việt Nam: Vietnam Airlines - phơi nhiễm ròng của hãng bay

#### Bối cảnh

Hãng hàng không thu nhiều bằng đồng và ngoại tệ, còn thuê tàu bay, động cơ, thiết bị kỹ thuật phần lớn trả bằng ngoại tệ. Tại đại hội cổ đông ngày 28/6/2026, Kế toán trưởng cho biết hơn 60% tổng chi phí phải thanh toán bằng ngoại tệ và chi ngoại tệ vẫn lớn hơn thu ngoại tệ ([VietTimes](https://viettimes.vn/khi-nao-vietnam-airlines-het-lo-luy-ke-post201978.html)).

#### Số liệu công bố (qua báo chí, chưa đối chiếu thuyết minh BCTC)

| Chỉ tiêu | Giá trị |
|---|---|
| Độ nhạy | 1% biến động USD/VND làm chi phí (và chênh lệch thu chi ngoại tệ) đổi hơn/khoảng 300 tỷ đồng |
| Lỗ ròng chênh lệch tỷ giá 2024 | 1.487 tỷ đồng ([DNSE](https://www.dnse.com.vn/senses/tin-tuc/vietnam-airlines-giam-gan-7000-ty-no-vay-trong-mot-nam-34093270)) |
| Ảnh hưởng tỷ giá 2025 | khoảng 500 tỷ đồng (lãnh đạo nêu tại đại hội) |
| 5 tháng đầu 2026 | khoảng 260 tỷ đồng, USD tăng khoảng 2,5%, hãng có dùng hoán đổi ngoại tệ |
| Dự báo 2026 | khoảng 500 tỷ đồng |

Hai con số "2024" và "giảm 35% so với 2024" trong bài báo không khớp nhau hoàn toàn (1.487 so với khoảng 770 nếu suy ngược từ 500), có thể do khác định nghĩa "lỗ ròng chênh lệch tỷ giá" và "mức ảnh hưởng". Người đọc cần tra thuyết minh BCTC trước khi dùng.

#### Phân tích từng bước (tính của người viết)

1. Suy ngược vị thế: nếu 1% ≈ 300 tỷ thì quy mô phơi nhiễm ròng hằng năm tương đương khoảng $300 / 1\% = 30.000$ tỷ đồng, xấp xỉ 1,1 tỷ USD ở giá 26.150. Đây là ước lượng thô, giả định quan hệ tuyến tính và mọi đồng tiền đi cùng USD.
2. Tỷ giá tăng 2,5% theo độ nhạy thô: $2{,}5 \times 300 = 750$ tỷ cho cả năm. Lỗ được báo cáo 5 tháng là khoảng 260 tỷ.
3. Chênh lệch giữa hai con số **không** thể quy hết cho phòng ngừa: kỳ khác nhau (5 tháng so với 12 tháng), thời điểm thanh toán, đồng tiền khác (EUR, GBP, AUD, JPY) và cách ghi nhận kế toán.

#### Diễn giải kinh doanh

- Đây là **lệch đồng tiền mang tính cấu trúc**: thay đổi được bằng doanh thu quốc tế (tăng phần thu ngoại tệ), đàm phán đồng tiền hợp đồng và phòng ngừa một phần, chứ không xóa được.
- Hãng bay còn chịu giá nhiên liệu tính bằng USD, nên hai rủi ro cộng hưởng khi USD mạnh và dầu đắt cùng lúc.
- Doanh thu quốc tế (các đường bay đến châu Âu, Australia) là phòng ngừa tự nhiên một phần, nhưng đồng thu (EUR, GBP, AUD) không trùng đồng chi (USD) nên còn rủi ro tỷ giá chéo.

#### Bài học cho SME

1. Công bố một con số "1% tỷ giá = X đồng" cho ban lãnh đạo là cách đơn giản và hiệu quả để mọi người hiểu rủi ro.
2. Tách **lỗ đã thực hiện** (mất tiền) và **đánh giá lại** (trên sổ).
3. Công cụ tài chính chỉ làm mềm; muốn đổi phơi nhiễm phải đổi cơ cấu thu chi.

### 3.4. Case SME Việt Nam: Công ty chế biến điều "Phú Lộc" (giả định minh họa)

#### Bối cảnh

Doanh nghiệp ở Đông Nam Bộ: nhập điều thô bằng USD, xuất nhân điều sang Mỹ (USD) và EU (EUR), chi phí trong nước bằng đồng 9 tỷ/tháng. Kế hoạch 6 tháng (nghìn đơn vị):

| Tháng | 1 | 2 | 3 | 4 | 5 | 6 | Tổng |
|---|---|---|---|---|---|---|---|
| Thu USD | 900 | 850 | 1.000 | 950 | 800 | 900 | 5.400 |
| Chi USD (điều thô) | 600 | 700 | 500 | 650 | 700 | 450 | 3.600 |
| Thu EUR | 100 | 0 | 150 | 100 | 0 | 150 | 500 |
| Ròng USD | 300 | 150 | 500 | 300 | 100 | 450 | 1.800 |
| Mức chắc chắn | A | A | B | B | C | C | |

Tỷ giá dùng để tính: USD mua chuyển khoản 25.770, bán 26.150 (Vietcombank đầu phiên 25/12/2026, [nguồn](https://doanhnghiepkinhtexanh.vn/ty-gia-usd-hom-nay-25122026-vietcombank-ban-ra-26150-dong-a58099.html)); EUR/VND 27.600 (giả định minh họa).

#### Bước 1 - Lợi nhuận kế hoạch nếu đổi hết qua ngân hàng

- Thu: $5.400 \times 25.770 + 500 \times 27.600$ (nghìn × đồng) $= 152{,}958$ tỷ.
- Chi điều thô: $3.600 \times 26.150 = 94{,}140$ tỷ.
- Chi đồng: $6 \times 9 = 54$ tỷ.
- Lợi nhuận: **4,818 tỷ**.

#### Bước 2 - Netting trong tháng

Mỗi tháng giữ USD thu được để trả nhà cung cấp (giả định cùng tháng, được phép giữ trên tài khoản ngoại tệ). Lượng được bù: 3.600 nghìn USD.

- Tiết kiệm spread: $3.600 \times (26.150 - 25.770) = 1{,}368$ tỷ.
- Lợi nhuận sau netting: **6,186 tỷ**.

Chỉ riêng việc **không đổi đi đổi lại** đã tăng lợi nhuận 28%.

#### Bước 3 - Độ nhạy và VaR

- Tỷ giá mọi đồng cùng đổi 1% làm lợi nhuận đổi khoảng 602 triệu (9,7% lợi nhuận).
- Hòa vốn khi VND lên giá khoảng 10,3%.
- VaR 95% theo tháng (giả định $\sigma$ USD/VND 3%, EUR/VND 8%, thời gian bằng số tháng/12, cộng dồn các tháng nên **bảo thủ**, vì bỏ qua đa dạng hóa): khoảng **2,185 tỷ**. Nghĩa là lợi nhuận xấu (95%) khoảng $6{,}186 - 2{,}185 = 4{,}0$ tỷ.

#### Bước 4 - Chính sách phân tầng và bán kỳ hạn

Phòng 90% phần A, 70% phần B, 30% phần C của ròng USD:

| Tháng | 1 | 2 | 3 | 4 | 5 | 6 | Tổng |
|---|---|---|---|---|---|---|---|
| Phòng (nghìn USD) | 270 | 135 | 350 | 210 | 30 | 135 | 1.130 |
| Kỳ hạn giả định (đồng) | 25.780 | 25.790 | 25.800 | 25.810 | 25.820 | 25.830 | |

Tỷ lệ tổng: $1.130/1.800 = 62{,}8\%$. Mức kỳ hạn đặt sát giao ngay vì tỷ giá kỳ hạn USD/VND bị trần theo chênh lệch lãi suất tái cấp vốn (4,5%) và lãi Fed (mức thấp của dải 4,00-4,25% sau ngày 9/12/2026, [Fed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm)) nên chỉ cao hơn giao ngay rất ít; giá thật do ngân hàng báo, cần đối chiếu.

| USD/VND mua lúc đáo hạn | Không phòng | Chính sách phân tầng | Phòng 100% USD ròng |
|---|---|---|---|
| 24.482 (-5%) | 3,177 | 4,667 | 5,561 |
| 24.997 (-3%) | 4,380 | 5,288 | 5,837 |
| 25.770 (0%) | 6,186 | 6,220 | 6,251 |
| 26.543 (+3%) | 7,992 | 7,152 | 6,665 |
| 27.058 (+5%) | 9,195 | 7,773 | 6,941 |

(Lợi nhuận, tỷ đồng; EUR đổi cùng tỷ lệ và **chưa** phòng ngừa nên cột "100%" vẫn dao động.)

Phân tầng thu hẹp khoảng dao động từ 3,18-9,20 còn 4,67-7,77.

#### Bước 5 - Phòng phần EUR bằng quyền chọn cặp EUR/USD

Quyền chọn EUR/VND không có, nhưng EUR/USD là cặp hai ngoại tệ, đúng định nghĩa quyền chọn (hỏi ngân hàng có chào không). Giả định: tổng 500 nghìn EUR, EUR/USD hiện 1,07, kỳ hạn 1,08, put giá thực hiện 1,06 phí 1,8% (9,63 nghìn USD), collar sàn 1,04 trần 1,11 phí 0.

| EUR/USD đáo hạn | Không phòng | Kỳ hạn 1,08 | Mua put 1,06 | Collar 1,04-1,11 |
|---|---|---|---|---|
| 0,98 | 490 | 540 | 520,4 | 520 |
| 1,07 | 535 | 540 | 525,4 | 535 |
| 1,16 | 580 | 540 | 570,4 | 555 |

(Nghìn USD nhận được. Số USD này sau đó còn phơi nhiễm USD/VND.)

Vì đơn EUR tháng 3-6 chưa chắc hẳn, chủ doanh nghiệp chọn collar cho phần đã ký và để phần dự báo tự do.

#### Bước 6 - Kiểm tra rủi ro phòng ngừa thừa

Nếu đơn USD tháng 6 (900 nghìn) bị hủy hoàn toàn trong khi vẫn phải giao 135 nghìn USD kỳ hạn: phải mua USD để giao. Nếu giá bán lúc đó cao hơn 3% (26.935), lỗ khoảng $135.000 \times (26.935 - 25.830) \approx 149$ triệu. Đó là lý do phần C chỉ phòng 30%.

#### Bài học

1. Thứ tự: netting trước, điều khoản hợp đồng tiếp, công cụ phái sinh sau cùng.
2. Phòng theo mức chắc chắn, không theo cảm giác về tỷ giá.
3. Đo cả hai phía: khoảng lợi nhuận hẹp đi, và khoản lỗ khi đơn hủy.

### 3.5. Case SME thất bại: Nội thất "Gia Khang" vay USD để lấy lãi thấp (giả định minh họa)

#### Bối cảnh

Doanh nghiệp nội thất chỉ bán trong nước, muốn mở xưởng cần 6 tỷ đồng. Chủ doanh nghiệp thấy lãi vay USD thấp hơn lãi VND nên đề nghị vay USD (bỏ qua điều kiện pháp lý: vay ngoại tệ ngắn hạn thường đòi hỏi có nguồn thu ngoại tệ, nên đề nghị này đa phần **không được duyệt**; ví dụ dùng để thấy rủi ro kinh tế của ý tưởng, cần đối chiếu văn bản hiện hành).

#### Phân tích từng bước

Giả định: vay 1 năm; lãi VND 11%, lãi USD 5,4%; tỷ giá lúc vay 25.770.

| Phương án | Lãi phải trả sau 1 năm (quy đồng) |
|---|---|
| Vay VND | $6.000 \times 11\% = 660$ triệu |
| Vay USD, tỷ giá không đổi | $6.000 \times 5{,}4\% = 324$ triệu |
| Vay USD, VND mất giá 5% | $6.000 \times (1{,}054 \times 1{,}05 - 1) = 640$ triệu |
| Vay USD, VND mất giá 8% | $6.000 \times (1{,}054 \times 1{,}08 - 1) = 829{,}9$ triệu |

Điểm hòa vốn: VND mất giá $1{,}11/1{,}054 - 1 \approx 5{,}31\%$. Lợi tiết kiệm tối đa khi tỷ giá đứng yên là 336 triệu, nhưng tổn thất không giới hạn: chỉ một lần điều chỉnh như tháng 2/2011 (khoảng 9%) là vượt xa phần tiết kiệm.

#### Bài học

1. Lãi suất thấp của đồng ngoại tệ không phải "tiền miễn phí"; đó là phần bù rủi ro tỷ giá (xem ngang giá lãi suất ở bài 08).
2. So sánh **tổng chi phí = lãi + thay đổi gốc quy đổi**, ở nhiều kịch bản.
3. Vay đồng tiền bạn kiếm được.

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

```
Ngày 1-15          Ngày 16-30            Ngày 31-60                 Ngày 61-90
Kiểm kê            Đo độ nhạy,           Viết chính sách 1 trang,   Chạy giao dịch đầu tiên,
phơi nhiễm         điểm hòa vốn          mở hạn mức ngân hàng,      MTM hằng tháng,
(hợp đồng, nợ,     và netting            điều khoản giá             họp đánh giá
báo giá)           khả thi               trong hợp đồng mới
```

| Giai đoạn | Việc làm | Người phụ trách | Sản phẩm |
|---|---|---|---|
| 1 | Gom mọi hợp đồng, PO, khoản vay có ngoại tệ | Kế toán trưởng | Bảng vị thế |
| 2 | Tính $\Delta LN$ 1%, 5% và $\delta^*$ | Kế toán trưởng | Một trang cho giám đốc |
| 3 | Đàm phán đồng hóa đơn, điều khoản giá | Kinh doanh, mua hàng | Mẫu hợp đồng mới |
| 4 | Xin hạn mức kỳ hạn, hỏi phí | Tài chính | Bảng so sánh 2 ngân hàng |
| 5 | Duyệt chính sách, phân quyền | Giám đốc/chủ | Văn bản ký |
| 6 | Theo dõi, đánh giá | Cả nhóm | Báo cáo tháng |

### 4.2. Mức độ trưởng thành

| Cấp | Dấu hiệu | Bước tiếp theo |
|---|---|---|
| 0 | Đổi ngoại tệ khi cần tiền | Lập bảng vị thế |
| 1 | Có bảng vị thế, chưa có chính sách | Netting, điều khoản giá |
| 2 | Có chính sách, phòng theo phần chắc chắn | MTM, phân tầng |
| 3 | Đo CFaR, gắn với ngân sách và covenant | Quản trị rủi ro kinh tế chiến lược |

Phần lớn SME chỉ cần đạt cấp 2; cấp 3 dành cho quy mô ngoại tệ đáng kể.

### 4.3. Gắn với vốn lưu động

Phơi nhiễm ngoại tệ kéo dài theo **chu kỳ tiền mặt**: tồn kho nhập khẩu càng lâu, phải thu xuất khẩu càng dài thì thời gian phơi nhiễm càng lớn. Rút ngắn chu kỳ là một cách giảm rủi ro tỷ giá; xem [quản trị vốn lưu động](../3-financial-management/06-working-capital-management.md). Ký quỹ hoặc hạn mức cho kỳ hạn cũng chiếm vốn, phải tính vào kế hoạch tiền mặt.

### 4.4. Sai lầm thường gặp

| Sai lầm | Hệ quả | Sửa |
|---|---|---|
| Đánh giá phòng ngừa theo "lỗ so với không phòng" | Bỏ chính sách đúng sau một lần tỷ giá thuận | Đánh giá theo mục tiêu ngân sách |
| Chờ tỷ giá "đẹp" mới khóa | Thành đầu cơ | Lịch phân tầng cố định |
| Phòng 100% đơn chưa chắc | Phòng ngừa thừa | Tỷ lệ theo mức chắc chắn |
| Chỉ nhìn USD | Bỏ sót EUR, CNY, JPY | Bảng vị thế đa đồng |
| Quên spread và phí chuyển khoản | Đánh giá sai lợi nhuận | Netting, thỏa thuận giá |
| Một người vừa giao dịch vừa kiểm tra | Rủi ro gian lận, che lỗ | Tách vai trò |
| Ký sản phẩm "lãi cao, phòng ngừa miễn phí" | Lỗ đuôi lớn | Danh sách cấm |

### 4.5. Câu hỏi nên hỏi ngân hàng

1. Kỳ hạn tối đa, hạn mức và yêu cầu ký quỹ/tài sản bảo đảm là gì?
2. Giá kỳ hạn hôm nay cho từng kỳ; có ràng buộc trần làm không chào được lượng tôi cần?
3. Chứng từ nào phải xuất trình khi mua ngoại tệ kỳ hạn?
4. Nếu đơn hàng trễ hoặc hủy, phí đóng hoặc gia hạn hợp đồng bao nhiêu?
5. Có chào quyền chọn cặp ngoại tệ nào, phí tính thế nào?
6. Giá mua/bán cho doanh số của tôi có thể tốt hơn bảng niêm yết bao nhiêu?

## V. Tools & Templates

### 5.1. Mẫu bảng vị thế (Google Sheets/Excel)

| Ngày đáo hạn | Đồng tiền | Loại (thu/chi) | Số tiền | Mức chắc chắn | Đã phòng | Còn hở | Ghi chú |
|---|---|---|---|---|---|---|---|
| 15/02 | USD | Thu | 300.000 | A | 270.000 | 30.000 | Kỳ hạn NH A |
| 20/02 | USD | Chi | 120.000 | B | 0 | -120.000 | Netting với dòng thu |

Công thức gợi ý: phơi nhiễm ròng theo tháng dùng `SUMIFS` theo đồng tiền và kỳ; chênh lệch tỷ giá kịch bản dùng `=Còn_hở*S_mua*delta`.

### 5.2. Mẫu chính sách phòng ngừa một trang

```
CHÍNH SÁCH RỦI RO NGOẠI HỐI - Công ty ___   Ngày duyệt: ___  Người duyệt: ___
1. Mục tiêu: bảo vệ biên lợi nhuận ngân sách ở tỷ giá ___ đồng/USD
2. Phạm vi: USD, EUR; chân trời 12 tháng; phơi nhiễm giao dịch
3. Tỷ lệ phòng: A ___%  B ___%  C ___%   (không quá 100% phơi nhiễm ròng)
4. Công cụ được dùng: netting, điều khoản giá, kỳ hạn, hoán đổi
5. Cấm: sản phẩm đòn bẩy, lãi bị chặn/lỗ không giới hạn, mở vị thế không có giao dịch gốc
6. Quyền: kế toán trưởng đề xuất, giám đốc duyệt; vượt ___ USD cần chủ sở hữu
7. Báo cáo: MTM và vị thế hằng tháng; cảnh báo khi tỷ giá đi bất lợi ___%
8. Rà soát chính sách: hằng năm
```

### 5.3. Bảng điều khiển hằng tháng

| Chỉ số | Công thức | Ngưỡng gợi ý (giả định minh họa) |
|---|---|---|
| Tỷ lệ phòng ngừa thực tế | Đã phòng / phơi nhiễm ròng | Trong khoảng chính sách |
| Lợi nhuận ở tỷ giá xấu | LN với $\delta$ = -5% | Lớn hơn 0 |
| Tỷ giá hiệu quả | Tổng đồng nhận / tổng ngoại tệ | So với tỷ giá ngân sách |
| MTM công cụ | Định giá lại | Báo cáo kèm khoản gốc |
| Chi phí phòng ngừa | Phí + điểm kỳ hạn | So với giảm biến động |

### 5.4. Công cụ hỗ trợ và nguồn dữ liệu

| Nhu cầu | Công cụ/nguồn | Ghi chú |
|---|---|---|
| Tỷ giá, lãi suất | Website NHNN, ngân hàng giao dịch | Lấy đúng ngày và loại giá |
| Lịch và tin Fed | [federalreserve.gov](https://www.federalreserve.gov) | Ảnh hưởng chênh lãi suất |
| Kế toán ngoại tệ | Phần mềm kế toán có đa tiền tệ (ví dụ MISA, FAST) | Phí và tính năng tùy gói, hỏi nhà cung cấp |
| Bảng vị thế | Google Sheets/Excel | Đủ cho đa số SME |
| Hệ thống ngân quỹ (TMS) | Dùng ở doanh nghiệp lớn | Chỉ cần khi nhiều đơn vị, nhiều đồng |

## VI. Bài tập thực hành

**Bài 1.** Xác định loại phơi nhiễm: (a) đã xuất hàng, chờ khách trả EUR; (b) công ty con ở Campuchia lập báo cáo bằng USD; (c) đối thủ Thái Lan rẻ hơn khi baht yếu.

**Bài 2.** Doanh nghiệp nhập 200.000 USD và xuất 320.000 USD trong cùng tháng. Giá mua 25.770, bán 26.150. Netting tiết kiệm bao nhiêu?

**Bài 3.** Phải thu 500.000 USD sau 6 tháng, giá mua 25.770, $\sigma = 3\%$, độ tin cậy 95%. Tính VaR.

**Bài 4.** Ba công ty nợ nhau (nghìn USD): X trả Y 200, Y trả Z 260, Z trả X 150. Sau netting đa phương ai trả ai?

**Bài 5.** Phải trả 100.000 USD sau 3 tháng. Kỳ hạn mua 26.200; không phòng. Tính chi phí ở giá 25.900 và 26.900.

**Bài 6.** Doanh nghiệp có ba đơn hàng USD: chắc chắn 100.000 (giao rồi), đã ký 200.000, dự báo 300.000. Chính sách 90/70/30%. Cần bán kỳ hạn bao nhiêu? Tỷ lệ tổng?

**Bài 7.** Ngân hàng chào "kỳ hạn tăng cường": giá tốt hơn kỳ hạn 100 đồng, nhưng nếu USD vượt 27.000 bạn phải bán gấp đôi. Nêu ba câu hỏi phải hỏi.

### Đáp án

1. (a) Giao dịch; (b) chuyển đổi; (c) kinh tế.
2. Lượng bù trừ là 200.000 USD: $200.000 \times (26.150 - 25.770) = 76$ triệu đồng.
3. $500.000 \times 25.770 = 12{,}885$ tỷ; $12{,}885 \times 0{,}03 \times \sqrt{0{,}5} \times 1{,}645 \approx 0{,}450$ tỷ.
4. Vị thế ròng: X: nhận 150, trả 200 = -50; Y: nhận 200, trả 260 = -60; Z: nhận 260, trả 150 = +110. Kết quả: X trả Z 50, Y trả Z 60.
5. Kỳ hạn: $100.000 \times 26.200 = 2{,}62$ tỷ ở mọi kịch bản. Không phòng: 2,59 tỷ (giá 25.900, rẻ hơn 30 triệu) và 2,69 tỷ (giá 26.900, đắt hơn 70 triệu).
6. $90 + 140 + 90 = 320$ nghìn USD; tỷ lệ $320/600 = 53{,}3\%$.
7. (i) Lỗ tối đa và nghĩa vụ tối đa là bao nhiêu? (ii) Nếu USD vượt 27.000 nhưng tôi không có đủ ngoại tệ để bán gấp đôi thì sao? (iii) Phí đóng sớm, và so với kỳ hạn thường thì tôi "bán" rủi ro gì? Gợi ý: có khả năng đây là sản phẩm vượt chính sách, nên từ chối.

## PHỤ LỤC: CHECKLIST QUẢN TRỊ NGOẠI HỐI TỔNG HỢP

### Đo phơi nhiễm
□ Có bảng vị thế theo đồng tiền, kỳ và mức chắc chắn
□ Biết "1% tỷ giá = bao nhiêu đồng lợi nhuận" và điểm hòa vốn tỷ giá
□ Đã stress test một cú điều chỉnh mạnh (không chỉ VaR)
□ Đã xét phơi nhiễm kinh tế (đối thủ, nguyên liệu, thị trường)

### Giảm phơi nhiễm trước khi mua công cụ
□ Netting trong tháng khi được phép
□ Đồng hóa đơn và điều khoản điều chỉnh giá đã đàm phán
□ Thời hạn báo giá ngắn, chu kỳ tiền mặt được rút ngắn
□ Vay bằng đồng tiền có doanh thu

### Phòng ngừa
□ Chính sách một trang đã ký, có tỷ lệ theo mức chắc chắn
□ Không phòng vượt phơi nhiễm ròng
□ Không ký sản phẩm đòn bẩy hoặc lãi bị chặn mà lỗ không giới hạn
□ Vẽ được bảng lãi/lỗ ở 5 mức tỷ giá trước khi ký
□ Đã hỏi phí hủy, gia hạn khi đơn hàng thay đổi

### Kiểm soát và tuân thủ
□ Tách người giao dịch, người duyệt, người đối chiếu
□ MTM định kỳ, báo cáo kèm khoản được phòng ngừa
□ Đã đối chiếu quy định ngoại hối hiện hành (chứng từ, kỳ hạn tối đa 365 ngày cho VND-ngoại tệ, điều kiện vay ngoại tệ)
□ Đã hỏi kế toán/kiểm toán về ghi nhận và thuế của chênh lệch tỷ giá

### Công thức và khung tổng hợp

| Nội dung | Công thức |
|---|---|
| Phơi nhiễm ròng | $\text{Thu}_{c,t} - \text{Chi}_{c,t}$ |
| Độ nhạy | $\Delta LN = \delta (\text{Thu} \times S_{mua} - \text{Chi} \times S_{bán})$ |
| Hòa vốn tỷ giá | $\delta^* = LN_0 / (\text{Thu} \times S_{mua} - \text{Chi} \times S_{bán})$ |
| VaR | $V \sigma \sqrt{t}\, z$ |
| Tỷ lệ phòng ngừa | $h = $ đã phòng / phơi nhiễm ròng |
| Phương sai tối thiểu | $h^* = \text{Cov}(\Delta CF, \Delta S) / \text{Var}(\Delta S)$ |
| Put | $Q \max(S_1, K) - P$ |
| Collar | $Q \min(\max(S_1, K_1), K_2)$ |
| Hòa vốn vay ngoại tệ | mất giá $= (1+r_{VND})/(1+r_{USD}) - 1$ |
| Thứ tự hành động | Đo → Netting → Hợp đồng → Công cụ → Kiểm soát |

---

*Tài liệu tham khảo: Adler & Dumas (1984), Exposure to Currency Risk, Financial Management; Smith & Stulz (1985), JFQA; Froot, Scharfstein & Stein (1993), Journal of Finance; Meese & Rogoff (1983), Journal of International Economics; Jorion (1990), Journal of Business; Allayannis & Weston (2001), Review of Financial Studies; Jin & Jorion (2006), Journal of Finance; Bartram, Brown & Minton (2010), Journal of Financial Economics; Garman & Kohlhagen (1983); Shapiro (1975); Lewent & Kearney (1990), Journal of Applied Corporate Finance; Damodaran, chương quản trị rủi ro; Davis Polk (10/4/2017) về CITIC Pacific; VietTimes (28/6/2026) và DNSE về Vietnam Airlines; Thông tư 02/2021/TT-NHNN (VBHN 108/2026), Thông tư 99/2025/TT-BTC, Quyết định 345/QĐ-BTC; Federal Reserve (9/12/2026). Số liệu truy cập tháng 12/2026.*
