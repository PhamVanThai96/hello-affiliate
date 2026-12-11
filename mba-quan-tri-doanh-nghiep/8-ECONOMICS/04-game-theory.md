# 04. Lý thuyết trò chơi (Game Theory)

> **Mục tiêu**: Giúp chủ SME suy nghĩ có hệ thống về những quyết định mà kết quả **phụ thuộc vào phản ứng của người khác** (đối thủ, nhà cung cấp, khách hàng, chủ đầu tư mời thầu): đặt giá, chọn sản lượng, tham gia thị trường, đấu thầu, đàm phán, và biết ranh giới pháp lý giữa "cạnh tranh thông minh" với "thông đồng".

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist và công thức tổng hợp

---

## I. Khái niệm & Lý thuyết

### 1.1. Lý thuyết trò chơi giải quyết vấn đề gì?

Kinh tế học cơ bản thường giả định doanh nghiệp tối ưu trước một "thị trường" vô danh: biết đường cầu, chọn giá để lãi cao nhất. Thực tế của SME khác hẳn: khi quán bạn giảm giá, quán bên cạnh **cũng phản ứng**. Lợi nhuận của bạn phụ thuộc đồng thời vào quyết định của bạn **và** của họ. Tình huống đó gọi là **phụ thuộc chiến lược (strategic interdependence)**.

Lý thuyết trò chơi trả lời ba câu hỏi:

1. Nếu đối phương cũng thông minh và vì lợi ích của họ, họ sẽ làm gì?
2. Biết vậy, tôi nên làm gì?
3. Nếu kết cục tự nhiên là xấu cho cả hai, có cách **hợp pháp** nào để đổi luật chơi không?

Câu hỏi 3 là phần giá trị nhất: người giỏi không chỉ chơi trong trò chơi sẵn có mà còn **thiết kế lại** nó (khác biệt hóa sản phẩm, cam kết trước, đổi thứ tự ra quyết định, đổi hợp đồng).

### 1.2. Nguồn gốc và các mốc phát triển

| Năm | Người | Đóng góp | Ý nghĩa cho kinh doanh |
|---|---|---|---|
| 1838 | Cournot | Cạnh tranh sản lượng giữa hai nhà sản xuất | Tiền thân của cân bằng Nash |
| 1883 | Bertrand | Cạnh tranh giá | Vì sao cuộc chiến giá có thể xóa sạch lãi |
| 1934 | Stackelberg | Người đi trước - người theo sau | Lợi thế (và rủi ro) của người ra tay trước |
| 1944 | von Neumann & Morgenstern | *Theory of Games and Economic Behavior* | Đặt nền móng ngành |
| 1950-1951 | John Nash | Cân bằng Nash; nghiệm mặc cả Nash | Công cụ trung tâm của cả bài này |
| 1950 | Flood, Dresher (RAND); Tucker đặt tên | Tình thế tù nhân | Giải thích vì sao hợp tác khó giữ |
| 1960 | Thomas Schelling | *The Strategy of Conflict* | Cam kết, đe dọa đáng tin, điểm hội tụ (focal point) |
| 1961 | William Vickrey | Lý thuyết đấu giá | Đấu giá giá thứ hai |
| 1965 | Reinhard Selten | Cân bằng hoàn hảo trong trò chơi con | Loại bỏ lời đe dọa suông |
| khoảng 1980 | Robert Axelrod | Giải đấu trò chơi lặp, tit-for-tat | Hợp tác có thể tự nảy sinh |
| 1982 | Ariel Rubinstein | Mặc cả luân phiên | Kiên nhẫn là sức mạnh đàm phán |

Các giải Nobel Kinh tế liên quan: 1994 (Nash, Harsanyi, Selten), 2005 (Aumann, Schelling), 2020 (Milgrom, Wilson - lý thuyết đấu giá).

### 1.3. Các yếu tố của một trò chơi

| Yếu tố | Câu hỏi | Ví dụ quán trà sữa |
|---|---|---|
| Người chơi (Players) | Ai ra quyết định ảnh hưởng đến tôi? | Quán mình, quán đối diện |
| Chiến lược (Strategies) | Mỗi bên có những lựa chọn nào? | Giữ giá / Giảm giá |
| Lợi ích (Payoffs) | Mỗi tổ hợp lựa chọn đem lại gì? | Lợi nhuận tháng |
| Thông tin (Information) | Ai biết gì, vào lúc nào? | Có thấy bảng giá của nhau không |
| Thứ tự (Timing) | Đồng thời hay tuần tự? | Cùng in menu đầu tháng hay ai ra trước |
| Số lần chơi | Một lần hay lặp lại? | Gặp nhau mỗi ngày trên cùng con phố |

| Phân loại | Loại 1 | Loại 2 |
|---|---|---|
| Theo thời gian | Đồng thời (ma trận) | Tuần tự (cây trò chơi) |
| Theo lặp lại | Một lần | Lặp lại |
| Theo tổng lợi ích | Tổng bằng không (thắng - thua) | Tổng khác không (cùng thắng hoặc cùng thua) |
| Theo thông tin | Đầy đủ | Không đầy đủ (không biết chi phí đối thủ) |
| Theo hợp đồng | Không hợp tác | Hợp tác (thỏa thuận ràng buộc được) |

Phần lớn cạnh tranh kinh doanh là **tổng khác không**: cuộc chiến giá làm cả hai nghèo đi, hợp tác đúng luật có thể làm cả hai giàu lên.

### 1.4. Giả định và giới hạn (đọc trước khi dùng)

- Mô hình giả định người chơi **hợp lý** và biết đối phương hợp lý. Chủ quán đang giận hoặc sắp cạn tiền có thể hành động khác.
- Payoff phải là cái người chơi **thực sự quan tâm** (có thể là thị phần, dòng tiền, danh tiếng), không chỉ lãi kế toán.
- Số liệu payoff thường là ước tính; luôn làm phân tích độ nhạy.
- Trò chơi thật có nhiều người chơi hơn; bắt đầu từ mô hình 2 người để hiểu cơ chế, rồi mới mở rộng.

---

## II. Chi tiết từng thành phần

### 2.1. Ma trận lợi ích (Payoff Matrix)

#### 2.1.1. Cách đọc

Mỗi ô ghi (lợi ích người chơi hàng, lợi ích người chơi cột). Ví dụ hai quán cà phê A và B, lợi nhuận triệu VNĐ/tháng (giả định minh họa):

```
                         Quán B
                   Giữ giá         Giảm giá
            +-----------------+-----------------+
  Giữ giá   |   (100, 100)    |    (40, 130)    |
Quán A      +-----------------+-----------------+
  Giảm giá  |   (130, 40)     |    (60, 60)     |
            +-----------------+-----------------+
```

#### 2.1.2. Tại sao phải lập ma trận thay vì chỉ dự báo doanh thu của mình?

Dự báo "nếu tôi giảm giá, doanh thu tăng 30%" ngầm giả định đối thủ **đứng yên**. Ma trận buộc bạn điền cả cột "đối thủ phản ứng" nên giả định ngầm đó lộ ra.

#### 2.1.3. Cách tạo payoff từ số liệu thật của SME

$$\pi = (P - c) \times Q - F$$

Trong đó $P$ là giá bán, $c$ chi phí biến đổi mỗi đơn vị, $Q$ sản lượng, $F$ chi phí cố định trong kỳ.

| Bước | Việc làm | Nguồn dữ liệu |
|---|---|---|
| 1 | Chốt $c$, $F$ của mình | Sổ chi phí, phiếu nhập |
| 2 | Ước $Q$ của mỗi tổ hợp chiến lược | Thử giá ở 1 chi nhánh, lịch sử khuyến mãi, hỏi khách |
| 3 | Ước chi phí của đối thủ | Giá nguyên liệu chung, tiền thuê, số nhân viên quan sát được |
| 4 | Tính $\pi$ từng ô | Bảng tính |
| 5 | Đổi $Q$ ±20%, xem kết luận có đổi không | Phân tích độ nhạy |

### 2.2. Chiến lược trội và chiến lược bị trội

**Chiến lược trội (dominant strategy)**: tốt hơn mọi lựa chọn khác **bất kể** đối phương làm gì. **Chiến lược bị trội (dominated strategy)**: luôn kém hơn một lựa chọn khác nào đó.

**Tại sao quan trọng?** Nếu bạn có chiến lược trội, không cần đoán đối thủ. Nếu đối thủ có, bạn gần như biết chắc họ làm gì.

Ở ma trận 2.1.1, xét quán A: nếu B giữ giá, A được 130 (giảm) so với 100 (giữ); nếu B giảm giá, A được 60 so với 40. Giảm giá **luôn** tốt hơn nên là chiến lược trội. B cũng vậy.

#### 2.2.1. Loại dần chiến lược bị trội (iterated elimination)

Khi không có chiến lược trội, vẫn có thể gạch dần lựa chọn "không ai khôn ngoan chọn". Ví dụ: Công ty X (hàng) chọn Mở rộng/Giữ nguyên; công ty Y (cột) chọn Cao cấp/Đại trà/Giá rẻ.

| X \ Y | Cao cấp | Đại trà | Giá rẻ |
|---|---|---|---|
| **Mở rộng** | (1, 0) | (1, 2) | (0, 1) |
| **Giữ nguyên** | (0, 3) | (0, 1) | (2, 0) |

- Bước 1: Với Y, "Giá rẻ" bị "Đại trà" trội (2 > 1 và 1 > 0). Gạch "Giá rẻ".
- Bước 2: Sau khi mất cột đó, với X "Giữ nguyên" bị "Mở rộng" trội (1 > 0 ở cả hai cột còn lại). Gạch "Giữ nguyên".
- Bước 3: Với Y, giữa Cao cấp (0) và Đại trà (2) chọn Đại trà.
- Kết quả: (Mở rộng, Đại trà) với lợi ích (1, 2).

### 2.3. Cân bằng Nash (Nash Equilibrium)

#### 2.3.1. Định nghĩa và logic

Một tổ hợp chiến lược là cân bằng Nash khi **không ai có lợi nếu đơn phương đổi**, với điều kiện người khác giữ nguyên:

$$u_i(s_i^*, s_{-i}^*) \geq u_i(s_i, s_{-i}^*) \quad \forall s_i, \forall i$$

($u_i$: lợi ích người chơi $i$; $s_i$: một chiến lược của $i$; $s_{-i}$: chiến lược của những người còn lại.)

**Tại sao dùng khái niệm này?** Mọi dự đoán không phải cân bằng đều tự mâu thuẫn: sẽ có ít nhất một người muốn làm khác. Nash chứng minh (1950) rằng mọi trò chơi hữu hạn đều có ít nhất một cân bằng, nếu cho phép chiến lược hỗn hợp (mục 2.6).

#### 2.3.2. Phương pháp tìm: gạch dưới phản ứng tốt nhất

1. Với mỗi cột, đánh dấu lợi ích cao nhất của người chơi hàng.
2. Với mỗi hàng, đánh dấu lợi ích cao nhất của người chơi cột.
3. Ô có cả hai dấu là cân bằng Nash.

Ở ví dụ 2.1.1, ô (Giảm, Giảm) = (60, 60) là cân bằng duy nhất.

**Lưu ý**: cân bằng Nash là điểm **ổn định**, không phải điểm **tốt**. (60, 60) kém (100, 100) cho cả hai.

#### 2.3.3. Nhiều cân bằng và bài toán phối hợp

Hai nhà phân phối nhỏ cùng bán cho một chuỗi siêu thị, muốn dùng chung một chuẩn pallet (triệu VNĐ lợi ích/năm, giả định):

| | Chuẩn 1 | Chuẩn 2 |
|---|---|---|
| **Chuẩn 1** | (50, 40) | (0, 0) |
| **Chuẩn 2** | (0, 0) | (40, 50) |

Có hai cân bằng thuần: cùng chuẩn 1 hoặc cùng chuẩn 2. Toán học không nói cái nào xảy ra. Schelling gợi ý **điểm hội tụ (focal point)**: tiêu chuẩn ngành, thói quen, người đi trước, công bố công khai. Phối hợp về tiêu chuẩn kỹ thuật khác với phối hợp về giá: xem mục 2.12.

### 2.4. Tình thế tù nhân và cuộc chiến giá

#### 2.4.1. Câu chuyện gốc

Hai nghi phạm bị giam riêng. Nếu cả hai im lặng, mỗi người bị án nhẹ; nếu một người khai, người khai được tha, người kia bị nặng; nếu cả hai khai, cả hai bị nặng vừa. Khai là chiến lược trội, dù cùng im lặng tốt hơn cho cả hai.

#### 2.4.2. Cấu trúc chuẩn

| Ký hiệu | Nghĩa | Trong cuộc chiến giá | Ví dụ 2.1.1 |
|---|---|---|---|
| T (Temptation) | Phá vỡ khi đối phương hợp tác | Mình giảm, họ giữ | 130 |
| R (Reward) | Cùng hợp tác | Cùng giữ giá | 100 |
| P (Punishment) | Cùng phá vỡ | Cùng giảm | 60 |
| S (Sucker) | Bị lợi dụng | Mình giữ, họ giảm | 40 |

Điều kiện: $T > R > P > S$.

#### 2.4.3. Tại sao SME hay rơi vào bẫy này?

- Sản phẩm giống nhau, khách đổi chỗ dễ: giảm giá lấy được khách ngay (T lớn).
- Không ai muốn là người "bị lợi dụng" (S nhỏ).
- Chỉ nhìn doanh số tuần này, không tính phản ứng tuần sau.

**Ba đường thoát hợp pháp**: (a) làm cho trò chơi lặp lại và nhìn xa (2.5); (b) giảm T bằng khác biệt hóa, khách trung thành (case 3.4); (c) đổi thứ tự bằng cam kết công khai đơn phương (2.8).

### 2.5. Trò chơi lặp lại và tit-for-tat

#### 2.5.1. Vì sao lặp lại thay đổi kết quả?

Khi gặp nhau nhiều lần, lợi ích phá vỡ hôm nay phải trả giá bằng việc đối phương trả đũa ngày mai. "Bóng của tương lai" (cách nói của Axelrod) đủ dài thì hợp tác trở thành lựa chọn ích kỷ khôn ngoan, **không cần thỏa thuận nào**.

#### 2.5.2. Hệ số chiết khấu δ

$$\delta = \frac{p}{1+r}$$

$p$: xác suất trò chơi còn tiếp diễn đến kỳ sau (cả hai còn kinh doanh); $r$: lãi suất/chi phí vốn mỗi kỳ. $\delta$ gần 1 nghĩa là tương lai rất đáng giá. Doanh nghiệp đang khát tiền mặt, vay lãi cao hoặc sắp đóng cửa có $\delta$ thấp, nên **dễ phá giá** nhất.

#### 2.5.3. Chiến lược "trừng phạt mãi mãi" (grim trigger)

Hợp tác cho đến khi đối phương phá, rồi phá mãi.

- Giá trị hợp tác mãi: $R/(1-\delta)$.
- Giá trị phá một lần rồi bị trừng phạt: $T + \delta P/(1-\delta)$.

Hợp tác bền khi vế đầu không nhỏ hơn vế sau:

$$\frac{R}{1-\delta} \geq T + \frac{\delta P}{1-\delta} \;\Rightarrow\; \delta \geq \frac{T-R}{T-P}$$

Ý nghĩa: tử số $T-R$ là **cám dỗ**, mẫu số $T-P$ là phạm vi mất mát khi bị trả đũa. Cám dỗ càng nhỏ, hình phạt càng nặng thì càng dễ hợp tác.

Với $T=130, R=100, P=60$: $\delta \geq 30/70 \approx 0.43$.

#### 2.5.4. Tit-for-tat (ăn miếng trả miếng)

Axelrod mời các nhà nghiên cứu gửi chiến lược thi đấu trò chơi tù nhân lặp; chiến lược do Anatol Rapoport gửi, đơn giản nhất, đã thắng: **kỳ đầu hợp tác, sau đó làm đúng như đối phương vừa làm**.

| Tính chất | Nghĩa | Bài học kinh doanh |
|---|---|---|
| Tử tế (nice) | Không phá trước | Đừng khơi mào cuộc chiến giá |
| Đáp trả (retaliatory) | Bị phá là đáp ngay | Đối thủ biết bạn không dễ bị lấn |
| Tha thứ (forgiving) | Đối phương quay lại thì mình quay lại | Dừng khuyến mãi khi họ dừng |
| Rõ ràng (clear) | Dễ hiểu | Đối thủ đoán được hệ quả |

Để tit-for-tat chặn được cả hai kiểu phá (phá mãi; hoặc luân phiên phá - hợp tác) cần:

$$\delta \geq \max\left(\frac{T-R}{T-P},\; \frac{T-R}{R-S}\right)$$

Điều kiện thứ hai đến từ chuỗi luân phiên: kẻ phá được $T, S, T, S, \dots$ có giá trị $(T+\delta S)/(1-\delta^2)$; so với $R/(1-\delta)$ cho ra $\delta \geq (T-R)/(R-S)$. Với ví dụ trên: $\max(0.43;\ 30/60 = 0.50) = 0.50$.

**Điểm yếu**: khi quan sát có nhiễu (tưởng đối thủ giảm giá nhưng họ chỉ xả hàng cận hạn), tit-for-tat dễ rơi vào vòng trả đũa vô tận. Biến thể "tha thứ hơn" (chỉ đáp trả sau khi đã kiểm chứng, hoặc thỉnh thoảng bỏ qua) hữu ích.

#### 2.5.5. Phản ứng chậm làm hợp tác khó hơn

Nếu đối thủ chỉ phát hiện và đáp trả sau $k$ kỳ, kẻ phá được hưởng $T$ trong $k$ kỳ rồi mới nhận $P$. Điều kiện của grim trigger thành:

$$\delta^k \geq \frac{T-R}{T-P}$$

Giá công khai, phản ứng nhanh ($k$ nhỏ) giúp giá ổn định; hợp đồng ngầm, chiết khấu kín ($k$ lớn) làm giá dễ bị phá.

#### 2.5.6. Khi trò chơi có ngày kết thúc

Nếu cả hai biết chắc kỳ cuối (ví dụ hội chợ 3 ngày), ngày cuối không còn gì để trả đũa nên cả hai phá; biết vậy, ngày áp chót cũng phá... Suy ngược về, hợp tác sụp từ đầu. Vì thế quan hệ **không rõ điểm kết thúc** dễ hợp tác hơn.

### 2.6. Chiến lược hỗn hợp (Mixed Strategies)

#### 2.6.1. Vấn đề cần giải quyết

Có trò chơi không có cân bằng thuần: nếu bạn kiểm hàng thì nhà cung cấp giao đúng; nếu họ giao đúng thì bạn khỏi kiểm; bạn không kiểm thì họ có động cơ giao kém. Lời giải: **ngẫu nhiên hóa** để đối phương không đoán được.

#### 2.6.2. Nguyên lý bàng quan (indifference)

Mỗi người chọn xác suất sao cho **đối phương** được lợi ích bằng nhau giữa các lựa chọn. Tại sao? Nếu đối phương thích một lựa chọn hơn, họ sẽ chọn nó chắc chắn, và bạn lại muốn đổi, tức chưa cân bằng.

#### 2.6.3. Ví dụ từng bước: kiểm hàng nhập

Một cửa hàng thực phẩm và nhà cung cấp, lợi ích triệu VNĐ/đợt hàng (giả định minh họa; ghi (cửa hàng, nhà cung cấp)):

| Cửa hàng \ Nhà cung cấp | Giao đúng | Giao kém |
|---|---|---|
| **Kiểm tra** | (28, 10) | (22, -20) |
| **Không kiểm** | (30, 10) | (5, 18) |

**Bước 1** - gọi $q$ là xác suất giao kém. Cửa hàng bàng quan khi:

$$28(1-q) + 22q = 30(1-q) + 5q \;\Rightarrow\; 28 - 6q = 30 - 25q \;\Rightarrow\; q = \frac{2}{19} \approx 10.5\%$$

**Bước 2** - gọi $p$ là xác suất cửa hàng kiểm tra. Nhà cung cấp bàng quan khi:

$$10 = -20p + 18(1-p) \;\Rightarrow\; 38p = 8 \;\Rightarrow\; p = \frac{4}{19} \approx 21\%$$

**Diễn giải**: kiểm ngẫu nhiên khoảng 1 trong 5 đợt là đủ cân bằng; không báo trước đợt nào.

**Bước 3** - hai phép thử "đổi luật":

| Thay đổi | Xác suất giao kém $q$ | Xác suất cần kiểm $p$ |
|---|---|---|
| Ban đầu | 10.5% | 21% |
| Tăng phạt (-20 thành -40) | 10.5% (không đổi) | $8/58 \approx 14\%$ |
| Giảm chi phí kiểm một nửa (ô kiểm thành 29 và 23) | $1/19 \approx 5.3\%$ | 21% (không đổi) |

Kết quả ngược trực giác: **tăng tiền phạt giúp bạn đỡ phải kiểm**, còn **làm việc kiểm tra rẻ hơn mới giảm tỷ lệ giao kém** trong mô hình này. Lý do: mỗi xác suất cân bằng được quyết định bởi lợi ích của **phía bên kia**.

### 2.7. Trò chơi tuần tự và quy nạp ngược

#### 2.7.1. Cây trò chơi

Khi một bên đi trước và bên sau **nhìn thấy**, dùng cây trò chơi. Ví dụ: một tiệm giặt mới (E) cân nhắc mở cạnh tiệm cũ (I). Lợi ích (E, I), triệu VNĐ/tháng (giả định minh họa):

```
                 E
         Không vào / \ Vào
                  /   \
           (0, 200)    I
               Đánh giá / \ Chung sống
                       /   \
                 (-40, 50)  (60, 90)
```

#### 2.7.2. Quy nạp ngược (backward induction)

**Tại sao đi từ cuối lên?** Người đi trước chỉ dự đoán đúng nếu biết người đi sau sẽ làm gì khi **đã đến lượt**, tức khi các lời nói trước đó không còn ràng buộc họ.

1. Tại nút của I: Chung sống được 90 > Đánh giá được 50. I sẽ chung sống.
2. Tại nút của E: vào được 60 > 0. E vào.
3. Kết quả: (60, 90).

Lời đe dọa "mày mở thì tao phá giá" **không đáng tin**, vì khi E đã mở, phá giá làm I thiệt. Cân bằng loại được đe dọa suông gọi là **cân bằng hoàn hảo trong trò chơi con (subgame perfect equilibrium, Selten 1965)**.

### 2.8. Cam kết đáng tin (Credible Commitment)

#### 2.8.1. Nghịch lý của Schelling

Tự **hạn chế lựa chọn của mình** có thể làm mình mạnh hơn, vì nó đổi kỳ vọng của đối phương.

#### 2.8.2. Ví dụ từng bước

Tiệm cũ I đầu tư trước máy giặt công suất lớn (chi phí quy đổi 30 triệu/tháng). Khi đó (giả định): không ai vào, I còn 170; chung sống, I còn 60; đánh giá, I được 70 (công suất thừa làm chi phí phục vụ thêm khách rất thấp).

```
                 E
         Không vào / \ Vào
                  /   \
           (0, 170)    I
               Đánh giá / \ Chung sống
                       /   \
                 (-40, 70)  (60, 60)
```

Giờ tại nút của I: 70 > 60 nên đánh giá là **hợp lý**, lời đe dọa đáng tin. E so -40 với 0 và không vào. I được 170 thay vì 90: khoản cam kết sinh lợi **chính vì E nhìn thấy nó**.

#### 2.8.3. Điều kiện để cam kết có hiệu lực

| Điều kiện | Ví dụ SME hợp pháp | Hỏng khi |
|---|---|---|
| Đối phương quan sát được | Công bố, khai trương công suất | Đầu tư âm thầm |
| Khó đảo ngược | Hợp đồng dài, tài sản chuyên dụng | Hủy được không mất gì |
| Hợp lý khi đến lúc thực hiện | Chi phí biên thấp sau đầu tư | Làm là lỗ nặng |
| Có danh tiếng | Đã từng giữ lời | Hay đổi chính sách |

**Cảnh báo**: Luật Cạnh tranh 2018 coi việc bán dưới giá thành toàn bộ dẫn đến hoặc có khả năng dẫn đến loại bỏ doanh nghiệp cùng kinh doanh là hành vi cạnh tranh không lành mạnh (Điều 45). "Đánh giá" để đuổi người mới phải dừng ở **trên giá thành**; đối chiếu văn bản hiện hành.

### 2.9. Cournot, Bertrand và Stackelberg

Cùng một thị trường, giả định: giá $P = 100 - Q$ (nghìn VNĐ/sản phẩm; $Q$ tính bằng nghìn sản phẩm/tháng), chi phí biến đổi $c = 40$, bỏ qua chi phí cố định. Lợi nhuận tính bằng triệu VNĐ/tháng. Tổng quát $P = a - bQ$ với $a=100$, $b=1$.

#### 2.9.1. Mốc so sánh: một người bán (độc quyền)

$$Q_M = \frac{a-c}{2b} = 30,\quad P_M = 70,\quad \pi_M = 30 \times 30 = 900$$

#### 2.9.2. Cournot: cạnh tranh bằng sản lượng

**Khi nào hợp**: phải quyết công suất/lượng sản xuất trước, giá do thị trường định (nông sản, gạch, nước đá).

Hãng 1 tối đa $\pi_1 = (a - bq_1 - bq_2 - c)q_1$. Lấy đạo hàm theo $q_1$ và cho bằng 0:

$$q_1 = \frac{a-c}{2b} - \frac{q_2}{2}$$

Đây là **hàm phản ứng**: đối thủ làm thêm 1 đơn vị, mình nên bớt 0.5. Giải đối xứng $q_1 = q_2$:

$$q^* = \frac{a-c}{3b} = 20,\quad P = 60,\quad \pi = 20 \times 20 = 400$$

#### 2.9.3. Bertrand: cạnh tranh bằng giá

Sản phẩm giống hệt, khách mua chỗ rẻ hơn. Ai đặt giá trên $c$ sẽ bị đối thủ hạ thấp hơn một chút để lấy trọn khách. Cân bằng duy nhất: $P = c = 40$, lãi 0. Gọi là **nghịch lý Bertrand**: chỉ 2 đối thủ đã đủ xóa lãi.

**Lối thoát: khác biệt hóa.** Giả sử cầu của hãng 1 là $q_1 = 100 - 2p_1 + p_2$ (tương tự cho hãng 2), $c = 20$. Điều kiện tối ưu $100 - 4p_1 + p_2 + 40 = 0$. Đối xứng:

$$p^* = \frac{140}{3} \approx 46.67,\quad q \approx 53.33,\quad \pi \approx 1{,}422$$

Giá cao hơn hẳn chi phí 20. (Nếu cả hai hành động như một hãng, giá sẽ là 60, lãi mỗi bên 1,600, nhưng đạt được bằng thỏa thuận là **phạm pháp**.)

#### 2.9.4. Stackelberg: người đi trước

Hãng 1 chọn sản lượng trước, hãng 2 thấy rồi mới chọn. Dùng quy nạp ngược: thay hàm phản ứng của hãng 2 vào lợi nhuận hãng 1:

$$q_1 = \frac{a-c}{2b} = 30,\quad q_2 = \frac{a-c}{4b} = 15,\quad P = 55,\quad \pi_1 = 450,\ \pi_2 = 225$$

Người đi trước lợi hơn **nhờ cam kết** sản lượng không rút lại được. Nếu có thể âm thầm cắt giảm sau đó, lợi thế mất.

#### 2.9.5. Bảng so sánh

| Mô hình | Tổng Q | Giá | Lãi hãng 1 | Lãi hãng 2 | Tổng lãi |
|---|---|---|---|---|---|
| Độc quyền (mốc) | 30 | 70 | 900 | - | 900 |
| Hai bên chia đôi sản lượng độc quyền | 30 | 70 | 450 | 450 | 900 |
| Cournot | 40 | 60 | 400 | 400 | 800 |
| Stackelberg | 45 | 55 | 450 | 225 | 675 |
| Bertrand (giống hệt) | 60 | 40 | 0 | 0 | 0 |

#### 2.9.6. Vì sao cartel tự tan?

Nếu hai bên (trái luật) giữ mỗi bên 15, một bên lén tăng lên 22.5 (phản ứng tốt nhất với 15): giá còn 62.5, lãi 506.25 > 450; bên giữ lời còn 337.5. Đó chính là $T=506.25 > R=450 > P=400 > S=337.5$: **tình thế tù nhân**.

### 2.10. Đấu giá và đấu thầu

#### 2.10.1. Các hình thức

| Hình thức | Luật | Chiến lược chính |
|---|---|---|
| Đấu giá kiểu Anh (tăng dần) | Giá tăng đến khi còn 1 người | Theo đến mức giá trị của mình, dừng |
| Đấu giá kiểu Hà Lan (giảm dần) | Giá giảm, ai bấm trước thắng | Giống giá kín thứ nhất |
| Giá kín, trả giá thứ nhất | Cao nhất thắng, trả giá mình | Đặt **thấp hơn** giá trị thật |
| Giá kín, trả giá thứ hai (Vickrey) | Cao nhất thắng, trả giá nhì | Đặt đúng giá trị thật |
| Đấu thầu mua sắm (đấu giá ngược) | Thấp nhất (hoặc điểm tốt nhất) thắng | Chào **cao hơn** chi phí |

**Tại sao đặt đúng giá trị là tối ưu trong Vickrey?** Giá bạn chào chỉ quyết định thắng hay thua, không quyết định số tiền phải trả. Chào cao hơn giá trị có thể thắng ở mức giá làm lỗ; chào thấp hơn có thể mất một thương vụ có lãi.

#### 2.10.2. Chào bao nhiêu trong giá kín giá thứ nhất?

Nếu $n$ người, giá trị riêng phân bố đều từ 0 và trung lập rủi ro:

$$b(v) = \frac{n-1}{n}\,v$$

2 người chào $v/2$; 5 người chào $0.8v$: càng đông đối thủ càng phải chào sát giá trị.

Đấu thầu ngược, chi phí phân bố đều đến mức trần $\bar{c}$:

$$b(c) = c + \frac{\bar{c} - c}{n}$$

Ví dụ: chi phí 800 triệu, trần 1,000 triệu, 5 nhà thầu: chào $800 + 200/5 = 840$ triệu.

#### 2.10.3. Lời nguyền người thắng (winner's curse)

Khi món hàng có **giá trị chung** chưa biết chắc (lô đất, kho hàng thanh lý, hợp đồng khai thác), người thắng thường là người **ước lượng lạc quan nhất**. Ví dụ: giá trị thật 1,000 triệu; 5 người ước lượng ngẫu nhiên đều trong 800 - 1,200. Kỳ vọng của ước lượng cao nhất là $800 + 400 \times 5/6 \approx 1{,}133$ triệu. Ai chào đúng bằng ước lượng của mình thì người thắng lỗ trung bình khoảng 133 triệu. Quy tắc: **trừ hao**, trừ nhiều hơn khi đối thủ đông và thông tin mù mờ.

#### 2.10.4. Quy tắc thực hành đấu thầu cho SME

$$E[\pi(b)] = \Pr(\text{thắng} \mid b) \times (b - C) - K$$

$b$: giá chào; $C$: chi phí thực hiện; $K$: chi phí làm hồ sơ. Tính cho vài mức giá, chọn mức cho kỳ vọng cao nhất (xem case 3.4, phần C). Luật Đấu thầu 22/2023/QH15 (sửa đổi bởi Luật 90/2025/QH15) cấm thông thầu tại Điều 16; thỏa thuận giữa các nhà thầu "ai trúng gói này, ai trúng gói sau" là vi phạm.

### 2.11. Đàm phán

#### 2.11.1. BATNA và vùng thỏa thuận

**BATNA** (Best Alternative To a Negotiated Agreement, Fisher & Ury 1981): lựa chọn tốt nhất nếu đàm phán đổ vỡ. Vùng thỏa thuận (ZOPA) nằm giữa mức tối đa người mua chịu trả và tối thiểu người bán chấp nhận.

#### 2.11.2. Nghiệm mặc cả Nash

Chia **phần thặng dư** vượt trên BATNA theo sức mạnh $\alpha$:

$$\text{Giá} = c_{bán} + \alpha \times (v_{mua} - c_{bán})$$

($\alpha$: tỷ phần của người bán.) Ví dụ: người mua trả tối đa 120, người bán tối thiểu 90, sức ngang nhau ($\alpha = 0.5$): giá 105. Hàm ý: muốn giá tốt hơn, hãy **cải thiện BATNA của mình** (tìm nhà cung cấp thứ hai) chứ không chỉ nói cứng.

#### 2.11.3. Mặc cả luân phiên Rubinstein (1982)

Hai bên lần lượt đề nghị, mỗi vòng chậm trễ làm giảm giá trị. Phần của người đề nghị trước:

$$x_1 = \frac{1-\delta_2}{1-\delta_1 \delta_2}$$

Với người bán đề nghị trước, kiên nhẫn $\delta_1 = 0.95$; người mua đang cần gấp $\delta_2 = 0.80$: $x_1 = 0.2/0.24 \approx 83\%$, giá $\approx 90 + 0.83 \times 30 = 115$. **Ai vội hơn sẽ trả giá.** Đừng để hết hàng, hết tiền rồi mới đàm phán.

### 2.12. Cảnh báo pháp lý: thông đồng giá

> Lý thuyết trò chơi giải thích vì sao các bên **muốn** thỏa thuận. Pháp luật cạnh tranh **cấm** làm điều đó. Mọi nội dung dưới đây cần đối chiếu văn bản hiện hành và hỏi luật sư trước khi áp dụng.

| Nội dung | Quy định |
|---|---|
| Hành vi | Điều 11 Luật Cạnh tranh 23/2018/QH14: ấn định giá trực tiếp/gián tiếp; chia khách hàng, thị trường; hạn chế sản lượng; thông đồng thắng thầu, v.v. |
| Cấm đương nhiên | Điều 12: giữa đối thủ cùng thị trường, thỏa thuận ấn định giá, chia thị trường, hạn chế sản lượng bị cấm không cần chứng minh tác động; thông đồng thắng thầu cũng bị cấm. **Không có ngoại lệ chỉ vì doanh nghiệp nhỏ** |
| Phạt tiền | Điều 111: tối đa 10% tổng doanh thu trên thị trường liên quan của năm tài chính liền kề trước; khung chi tiết tại Nghị định 75/2019/NĐ-CP, được sửa đổi bởi Nghị định 102/2026/NĐ-CP (hiệu lực 20/5/2026) |
| Khoan hồng | Điều 112: tối đa 3 doanh nghiệp tự nguyện khai báo đầu tiên được xem xét; miễn 100%, giảm 60%, giảm 40% tiền phạt nếu đủ điều kiện |
| Hình sự | Điều 217 Bộ luật Hình sự 2015 (sửa đổi 2017): một số thỏa thuận với thu lợi bất chính từ 500 triệu hoặc gây thiệt hại từ 1 tỷ đồng trở lên có thể bị truy cứu cả cá nhân và pháp nhân thương mại; có điều kiện thị phần kết hợp 30% với một số hành vi |

Chính sách khoan hồng chính là **một trò chơi tù nhân do nhà làm luật thiết kế**: thành viên cartel nào cũng sợ người khác khai trước.

Ví dụ quốc tế: năm 1996, Bộ Tư pháp Mỹ công bố Archer Daniels Midland nhận tội và nộp phạt 100 triệu USD vì thông đồng giá lysine và axit citric; một số lãnh đạo sau đó chịu án tù.

| Được làm (nói chung) | Không được làm |
|---|---|
| Tự quan sát giá công khai và tự quyết giá | Nhắn tin, họp, nhậu để thống nhất giá |
| Công bố chính sách giá của riêng mình cho khách | Gửi bảng giá dự kiến cho đối thủ |
| Khác biệt hóa sản phẩm, dịch vụ | "Anh khu này, tôi khu kia" |
| Hợp tác hợp pháp có tư vấn (liên danh dự thầu công khai) | Chào thầu "quân xanh", thay phiên trúng |
| Rời phòng và ghi nhận phản đối khi hội nhóm bàn giá | Im lặng ngồi nghe rồi làm theo |

---

## III. Case Studies thực tế

### 1. Case study thành công: Đấu giá băng tần - từ FCC đến Việt Nam 2024

#### Bối cảnh

Tần số vô tuyến là tài nguyên khan hiếm. Nhà nước không biết doanh nghiệp nào định giá cao nhất; xét duyệt hồ sơ dễ chủ quan. Năm 1994, Ủy ban Truyền thông Liên bang Mỹ (FCC) bắt đầu dùng đấu giá nhiều vòng đồng thời, thiết kế dựa trên đề xuất của Paul Milgrom, Robert Wilson và Preston McAfee. Phiên đầu (băng hẹp, tháng 7/1994) theo trang kết quả của FCC thu khoảng 617 triệu USD giá ròng cho 10 giấy phép sau 47 vòng. Milgrom và Wilson nhận Nobel Kinh tế 2020.

Việt Nam đấu giá băng tần 5G tháng 3/2024.

#### Số liệu

| Khối băng tần | Giá khởi điểm | Giá trúng | Doanh nghiệp |
|---|---|---|---|
| B1 (2500-2600 MHz) | khoảng 3,983 tỷ VNĐ | 7,533.2575 tỷ (sau 24 vòng, 8/3/2024) | Viettel |
| C2 (3700-3800 MHz) | khoảng 1,956 tỷ | 2,581.8925 tỷ | VNPT |
| C3 (3800-3900 MHz) | - | Chưa tổ chức được trong đợt này do chỉ 1 doanh nghiệp nộp tiền đặt trước | - |

(Giá khởi điểm các nguồn báo chí làm tròn hơi khác nhau.)

#### Từng bước phân tích

1. **Mức tăng B1**: $7{,}533.26 / 3{,}983 \approx 1.89$ lần.
2. **Mức tăng C2**: $2{,}581.89 / 1{,}956 \approx 1.32$ lần.
3. **Đọc vị**: đấu giá tăng dần để các bên tự bộc lộ giá trị; người thắng trả gần mức mà người thua cuối cùng chịu theo, chứ không phải mức tối đa của chính họ.
4. **C3**: quy chế yêu cầu tối thiểu 2 người tham gia vì một người thì không có cạnh tranh, giá không được "khám phá".

#### Diễn giải kinh doanh

- Chênh lệch giữa hai khối cho thấy giá trị phụ thuộc **đặc tính tài sản** (băng tần thấp phủ sóng xa hơn nên ít trạm hơn).
- Luật chơi quyết định kết quả: cùng người chơi, đổi quy chế thì doanh thu và người thắng có thể đổi.

#### Bài học và hành động cho SME

| Bài học | Hành động |
|---|---|
| Biết giá trị riêng trước khi vào phòng đấu | Viết "giá trần" tính từ dòng tiền (NPV), không sửa trong phiên |
| Cẩn thận lời nguyền người thắng | Trừ hao khi giá trị chung mù mờ |
| Số người tham gia quyết định giá | Khi **bán** (thanh lý tài sản), mời càng nhiều người mua độc lập càng tốt |
| Đọc kỹ quy chế | Tiền đặt trước, bước giá, điều kiện hủy phiên |

### 2. Case study thất bại: Thỏa thuận phí bảo hiểm xe của 19 doanh nghiệp (2008-2010)

#### Bối cảnh

Thị trường bảo hiểm xe cơ giới Việt Nam cạnh tranh phí gay gắt; các hãng lo phí giảm làm suy yếu dự phòng bồi thường. Theo báo Vietnam Investment Review (8/2010), 15 doanh nghiệp bảo hiểm phi nhân thọ ký thỏa thuận, thêm 4 doanh nghiệp tham gia sau đó, nâng phí tối thiểu bảo hiểm vật chất xe lên 1.56% (so với khoảng 1.3% trước đó). Hội đồng Cạnh tranh xác định vi phạm và phạt cả 19.

#### Số liệu

- Mức phạt: 0.025% doanh thu năm 2008 của mỗi doanh nghiệp.
- Phạt cao nhất: Bảo Việt, 553 triệu VNĐ (theo cùng nguồn).

#### Từng bước phân tích

1. **Tác động lên khách** (ví dụ minh họa, xe trị giá 600 triệu): phí cũ $600 \times 1.3\% = 7.8$ triệu; phí mới $600 \times 1.56\% = 9.36$ triệu; tăng 1.56 triệu, tương đương 20%.
2. **Doanh thu tính phạt của Bảo Việt** (suy ra, không phải số công bố): $553 / 0.025\% \approx 2{,}212$ tỷ VNĐ.
3. **Cấu trúc trò chơi**: nâng phí chung giống R; lén giảm phí hoặc tăng hoa hồng để giành khách giống T. Vì vậy loại thỏa thuận này cần cơ chế giám sát, mà bằng chứng giám sát (văn bản ký kết) lại chính là bằng chứng vi phạm.
4. **Phạt khi đó so với hiện nay**: mức 0.025% rất thấp. Nếu một khoản phạt thấp hơn lợi ích thu thêm thì vi phạm vẫn "có lãi"; khung hiện hành cho phép tới 10% doanh thu trên thị trường liên quan, và còn khoan hồng, hình sự. Không được lấy mức phạt năm 2010 làm "giá của rủi ro".

#### Diễn giải kinh doanh

Thất bại ở ba tầng: bị xử phạt và mang tiếng; thỏa thuận bị hủy bỏ giá trị; vấn đề gốc (sản phẩm giống nhau, cạnh tranh chỉ bằng phí) không được giải quyết.

#### Bài học và hành động

1. Thỏa thuận qua **hiệp hội ngành** vẫn là thỏa thuận giữa đối thủ; "để lành mạnh thị trường" không phải lý do miễn trừ tự động.
2. Muốn thoát cạnh tranh phí: khác biệt bằng tốc độ bồi thường, mạng gara, dịch vụ.
3. Trong nhóm chat ngành, hễ có ai đề nghị "giá sàn chung": phản đối bằng văn bản và rời nhóm trao đổi đó.

### 3. Case study cuộc chiến giá: Thế Giới Di Động 2023 - "Giá rẻ quá"

#### Bối cảnh

Từ cuối 2022 sức mua điện thoại, điện máy giảm. Khoảng cuối quý I/2023, Thế Giới Di Động (MWG) phát động chiến dịch "Giá rẻ quá"; FPT Shop đáp lại bằng thông điệp "Rẻ hơn cả rẻ quá", CellphoneS và các chuỗi khác cùng hạ giá.

#### Số liệu (theo báo chí dẫn báo cáo doanh nghiệp)

| Chỉ tiêu | Số liệu |
|---|---|
| Biên lãi gộp MWG quý I/2023 | 19.2% (cùng kỳ 22.3%) |
| Biên lãi gộp MWG quý II/2023 | 18.5% (cùng kỳ 21.4% hoặc 22.4% tùy nguồn) |
| Doanh thu thuần MWG 2023 | 118,280 tỷ VNĐ (giảm 11.3%) |
| Lãi sau thuế MWG 2023 | 168 tỷ VNĐ (giảm 96%) |
| FPT Retail 2023 | Lỗ trước thuế khoảng 294 tỷ VNĐ (2022 lãi gần 490 tỷ) |
| Lãi sau thuế MWG 2025 | hơn 7,000 tỷ VNĐ |

#### Từng bước phân tích

1. **Ma trận**: mỗi chuỗi sợ mất khách nếu đứng yên ($S$ thấp), nên hạ giá là lựa chọn hấp dẫn; cả hai cùng hạ thì rơi vào $P$.
2. **Bài toán sản lượng hòa vốn lãi gộp** (minh họa): biên lãi gộp trên một đồng doanh thu cũ giảm từ 22 xuống khoảng 17 thì lượng bán phải tăng $22/17 \approx 1.29$ lần (tăng 29%) mới giữ nguyên lãi gộp. Khi sức mua đang giảm, mức tăng này rất khó.
3. **Chi phí cố định** (cửa hàng, nhân sự) không giảm theo giá, nên lãi ròng rơi mạnh hơn nhiều so với biên gộp.
4. **Phần được**: báo chí dẫn doanh nghiệp cho biết tồn kho giảm, thị phần tăng (riêng iPhone trên 50% theo phát biểu của lãnh đạo MWG).

#### Diễn giải kinh doanh

- Không thể quy toàn bộ mức giảm lãi cho chiến dịch: nhu cầu yếu là nguyên nhân song song.
- Cuộc chiến giá có thể là **lựa chọn có chủ đích** của người có chi phí thấp và nhiều tiền mặt ($\delta$ cao, chịu được lâu): MWG đã phục hồi mạnh trong 2025, nhưng phục hồi còn do tái cấu trúc và chuỗi khác, nên **không** chứng minh cuộc chiến giá là đúng.
- Với SME không có túi tiền đó, bắt chước là rủi ro sống còn.

#### Bài học và hành động

| Câu hỏi trước khi phát động giảm giá | Ngưỡng cảnh báo |
|---|---|
| Chi phí biên có thấp hơn đối thủ không? | Không thì đừng khơi mào |
| Tiền mặt chịu được bao nhiêu tháng lãi âm? | Dưới 6 tháng |
| Lượng bán cần tăng bao nhiêu % để giữ lãi gộp? | Trên 20-30% khi cầu đang giảm |
| Đối thủ phản ứng trong bao lâu? | Vài ngày: lợi thế gần như bằng 0 |
| Điều kiện dừng là gì? | Phải viết trước |

### 4. Case study SME Việt Nam: Nước đóng bình An Phát tại Biên Hòa (giả định minh họa)

#### Bối cảnh

An Phát (tên giả định) và đối thủ Suối Mát cùng giao bình nước 19 lít cho hộ dân và văn phòng một phường. Thị trường 20,000 bình/tháng, mỗi bên một nửa. Giá hiện hành 22,000 VNĐ/bình; chi phí biến đổi 9,000; chi phí cố định 60 triệu/tháng mỗi bên (giả định giống nhau); công suất đủ phục vụ 16,000 bình. Chủ An Phát nghe đồn Suối Mát sắp giảm còn 18,000 và định giảm trước.

#### Phần A - Ma trận giá ban đầu

Lãi tháng (triệu) $= \text{lãi biến đổi/bình} \times \text{sản lượng} - 60$. Giữ giá: lãi biến đổi 13,000; giảm: 9,000. Giả định: một bên giảm một mình thì chiếm 16,000 bình, bên kia còn 4,000; cả hai giảm thì thị trường tăng lên 21,000, chia đôi.

| Tình huống | Tính | Lãi |
|---|---|---|
| Cùng giữ ($R$) | $13 \times 10 - 60$ (nghìn đ × nghìn bình = triệu) | 70 |
| Giảm một mình ($T$) | $9 \times 16 - 60$ | 84 |
| Cùng giảm ($P$) | $9 \times 10.5 - 60$ | 34.5 |
| Giữ khi họ giảm ($S$) | $13 \times 4 - 60$ | -8 |

$T=84 > R=70 > P=34.5 > S=-8$: tình thế tù nhân. Một lần chơi thì cả hai giảm, mỗi bên mất $70 - 34.5 = 35.5$ triệu/tháng.

**Sản lượng cần để giảm giá không lỗ hơn hiện tại**: $13 \times 10{,}000 / 9 \approx 14{,}445$ bình, tức tăng 44% lượng bán.

#### Phần B - Trò chơi lặp

- Phản ứng trong 1 tháng: $\delta \geq (84-70)/(84-34.5) = 14/49.5 \approx 0.28$.
- Điều kiện thứ hai của tit-for-tat: $14/(70-(-8)) \approx 0.18$. Vậy cần $\delta \geq 0.28$.
- Nếu 6 tháng mới phản ứng được: $\delta \geq 0.283^{1/6} \approx 0.81$; 3 tháng: $\approx 0.66$.

**Kết luận**: theo dõi giá hằng tuần (khách, tờ rơi, bảng giá công khai) và đáp trả nhanh làm việc giảm giá trở nên không đáng cho cả hai. Không cần, và không được, trao đổi gì với Suối Mát.

#### Phần C - Đổi trò chơi bằng khác biệt hóa

An Phát chi 5 triệu/tháng cho giao trong 2 giờ, đặt qua Zalo, vệ sinh bình có dán ngày. Giả định khảo sát cho thấy nếu Suối Mát giảm giá, An Phát vẫn giữ được 8,000 bình (thay vì 4,000), tức người giảm chỉ lấy được 12,000.

| An Phát \ Suối Mát | Giữ 22,000 | Giảm 18,000 |
|---|---|---|
| **Giữ** (có dịch vụ) | (65, 70) | (39, 48) |
| **Giảm** | (79, -8) | (29.5, 34.5) |

Cách tính: (giữ, giảm) = $(13 \times 8 - 65;\ 9 \times 12 - 60) = (39;\ 48)$; (giảm, giữ) giả định khách Suối Mát vẫn chuyển 16,000 sang An Phát: $(9 \times 16 - 65;\ 13 \times 4 - 60) = (79;\ -8)$.

**Tìm cân bằng (đồng thời)**:
- Suối Mát: nếu An Phát giữ, họ giữ (70 > 48); nếu An Phát giảm, họ giảm (34.5 > -8).
- An Phát: nếu họ giữ, giảm (79 > 65); nếu họ giảm, giữ (39 > 29.5).
- Không ô nào ổn định, nên **không có cân bằng thuần**.

**Cân bằng hỗn hợp**: gọi $q$ = xác suất Suối Mát giữ: $65q + 39(1-q) = 79q + 29.5(1-q) \Rightarrow q = 9.5/23.5 \approx 0.40$. Gọi $p$ = xác suất An Phát giữ: $70p - 8(1-p) = 48p + 34.5(1-p) \Rightarrow p \approx 0.66$. Kỳ vọng: An Phát khoảng 49.5, Suối Mát khoảng 43.4 triệu: bất ổn và kém cả hai.

**Đi trước bằng cam kết công khai**: An Phát công bố giữ 22,000 trong 12 tháng kèm cam kết giao 2 giờ (in trên hợp đồng khách văn phòng). Quy nạp ngược: Suối Mát thấy An Phát giữ, so 70 với 48 và giữ. Kết quả (65, 70).

Lưu ý: cam kết này chỉ đáng tin khi có ràng buộc (hợp đồng với khách), vì một khi Suối Mát giữ giá, An Phát vẫn bị cám dỗ lấy 79. Trong quan hệ lặp, điều kiện không phá là $\delta \geq (79-65)/(79-29.5) \approx 0.28$.

**Có đáng chi 5 triệu không?** Nếu không đầu tư, kỳ vọng lãi là $70 - \pi_w \times 35.5$ với $\pi_w$ là xác suất nổ cuộc chiến giá; đầu tư và giữ được hòa bình thì 65. Đầu tư có lợi khi $\pi_w > 5/35.5 \approx 14\%$.

**Độ nhạy** (số bình An Phát giữ được khi đối thủ giảm):

| Giữ được | Suối Mát giảm được lãi | An Phát giữ giá được lãi | Kết luận |
|---|---|---|---|
| 8,000 | 48 (< 70) | 39 (> 29.5) | Đối thủ không muốn giảm; mình không cần theo |
| 6,000 | 66 (< 70) | 13 (< 29.5) | Đối thủ vẫn không muốn giảm; nhưng nếu họ giảm, mình sẽ phải theo |
| 4,000 | 84 (> 70) | -13 (< 29.5) | Khác biệt hóa thất bại, quay lại tình thế tù nhân |

Ngưỡng: Suối Mát hết muốn giảm khi An Phát giữ được từ khoảng 5,556 bình; việc "giữ giá" tốt hơn "theo" khi giữ được từ khoảng 7,270 bình. Phải **đo** con số này bằng khảo sát và theo dõi khách rời đi.

#### Phần D - Đấu thầu cung cấp cho một khu công nghiệp

Gói 24,000 bình/năm, chào giá kín, giá thấp nhất thắng. Chi phí mỗi bình gồm 9,000 biến đổi + 3,000 giao xa = 12,000; hồ sơ 3 triệu. Xác suất thắng ước từ các gói cũ (giả định):

| Giá chào | Lãi nếu thắng (triệu) | Xác suất thắng | Lãi kỳ vọng $= p \times \text{lãi} - 3$ |
|---|---|---|---|
| 15,000 | 72 | 0.85 | 58.2 |
| **16,000** | **96** | **0.65** | **59.4** |
| 17,000 | 120 | 0.45 | 51.0 |
| 18,000 | 144 | 0.25 | 33.0 |

Chọn 16,000. Mức 15,000 gần tương đương nhưng chắc thắng hơn: nếu đang cần dòng tiền ổn định, chọn 15,000 vẫn hợp lý. An Phát chào độc lập, không trao đổi với Suối Mát.

#### Phần E - Đàm phán mua vỏ bình

Nhà cung cấp hiện tại có chi phí khoảng 34,000/vỏ (ước tính); An Phát có báo giá khác 42,000 (BATNA). Thặng dư 8,000; chia đều: 38,000. Với 2,000 vỏ/năm, tiết kiệm $(42{,}000 - 38{,}000) \times 2{,}000 = 8$ triệu so với phương án thay thế.

#### Kết quả và bài học

| Quyết định | Lựa chọn | Lý do |
|---|---|---|
| Giá bán lẻ | Giữ 22,000 | Giảm trước rơi vào $P$ = 34.5 |
| Khác biệt hóa | Chi 5 triệu/tháng, đo tỷ lệ giữ khách | Đổi payoff của đối thủ |
| Cam kết | Hợp đồng 12 tháng với khách văn phòng | Biến lời hứa thành đáng tin |
| Giám sát | Xem giá đối thủ hằng tuần | Rút ngắn $k$ |
| Thầu | 16,000 | Lãi kỳ vọng cao nhất |
| Vỏ bình | Đàm phán quanh 38,000, giữ báo giá thay thế | BATNA |

1. Đừng phản ứng với tin đồn bằng giảm giá trước; lập ma trận.
2. Lối thoát bền vững là **đổi payoff**, không phải thỏa thuận với đối thủ.
3. Mọi con số khách giữ lại là giả định; đo lại sau 3 tháng và tính lại ma trận.

---

## IV. Ứng dụng cho SME

### 4.1. Quy trình 6 bước

```
1. Xác định người chơi và quyết định đang cân nhắc
        |
2. Liệt kê 2-3 chiến lược thực tế của mỗi bên (kể cả "không làm gì")
        |
3. Vẽ ma trận (đồng thời) hoặc cây (tuần tự); điền payoff bằng số
        |
4. Tìm chiến lược trội, cân bằng Nash, quy nạp ngược
        |
5. Hỏi: đổi được luật chơi không? (khác biệt, cam kết, hợp đồng, thứ tự)
        |
6. Kiểm tra pháp lý + độ nhạy -> quyết định, đặt điều kiện xem lại
```

### 4.2. Bản đồ tình huống - công cụ

| Tình huống SME | Mô hình | Câu hỏi then chốt |
|---|---|---|
| Đối thủ sắp giảm giá | Tù nhân, trò chơi lặp | Tôi đáp trả nhanh đến đâu? Khách trung thành cỡ nào? |
| Quyết định mở rộng công suất | Cournot/Stackelberg | Đối thủ có kịp thấy và co lại không, hay cùng dư công suất? |
| Mở chi nhánh cạnh đối thủ | Trò chơi tuần tự | Phản ứng nào của họ là hợp lý sau khi tôi mở? |
| Chặn người mới | Cam kết đáng tin | Đầu tư nào họ nhìn thấy và tôi không rút được? |
| Đấu thầu, mua thanh lý | Lý thuyết đấu giá | Giá trần/sàn; có lời nguyền người thắng không? |
| Mua hàng, thuê mặt bằng | Mặc cả Nash/Rubinstein | BATNA là gì? Ai vội hơn? |
| Kiểm soát chất lượng, thu nợ | Chiến lược hỗn hợp | Kiểm ngẫu nhiên với tần suất nào? |
| Chọn chuẩn, nền tảng chung | Trò chơi phối hợp | Điểm hội tụ ở đâu? |

### 4.3. Liên hệ với vay vốn, tồn kho, tỷ giá

| Quyết định | Góc nhìn trò chơi | Hành động |
|---|---|---|
| Vay vốn để mở rộng | Cả ngành cùng vay mở rộng thì giá giảm (Cournot) mà nợ vẫn còn | Thử kịch bản giá giảm 10% trước khi vay |
| Tồn kho trước mùa Tết | Ai cũng tích hàng sẽ cùng xả hàng | Ước lượng hàng đối thủ, đặt điểm dừng nhập |
| Đàm phán ngân hàng | BATNA là đề nghị của ngân hàng thứ hai | Lấy ít nhất 2 đề nghị lãi suất |
| Xuất khẩu, báo giá ngoại tệ | Đối thủ nước khác cũng định giá theo tỷ giá | Ghi điều khoản điều chỉnh giá, tính cả phản ứng của người mua |
| Nhập khẩu | Nhà cung cấp biết bạn không có nguồn khác sẽ ép giá | Phát triển nguồn dự phòng trước khi cần |

### 4.4. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Giả định đối thủ đứng yên | Dự báo lãi ảo | Luôn có ít nhất 2 kịch bản phản ứng |
| Tưởng đối thủ nghĩ giống mình | Payoff của họ sai | Ước chi phí, tiền mặt, mục tiêu của họ |
| Đe dọa suông | Mất uy tín | Chỉ nói điều sẽ làm được và đáng làm |
| Khơi mào chiến giá khi không có lợi thế chi phí | Cùng lỗ | Tính sản lượng hòa vốn lãi gộp |
| Thắng thầu bằng mọi giá | Lời nguyền người thắng | Viết giá sàn trước |
| "Anh em thống nhất giá cho dễ thở" | Phạt, hình sự | Không bàn giá với đối thủ |
| Coi ma trận là sự thật | Tự tin sai | Phân tích độ nhạy, cập nhật định kỳ |

---

## V. Tools & Templates

### 5.1. Mẫu phiếu phân tích trò chơi (một trang)

```
Quyết định: ______________________   Hạn: ________
Người chơi: Tôi / ______________
Chiến lược của tôi: (1) ______ (2) ______
Chiến lược của họ:  (1) ______ (2) ______

               Họ (1)        Họ (2)
Tôi (1)     ( __ , __ )   ( __ , __ )
Tôi (2)     ( __ , __ )   ( __ , __ )

Chiến lược trội?  ____   Cân bằng Nash: ____
Lặp lại?  Phản ứng sau ____ tuần.  delta ước tính ____
Cách đổi luật chơi: ______________
Rủi ro pháp lý: ______   Điều kiện xem lại: ______
```

### 5.2. Công thức Google Sheets / Excel

Giả sử lợi ích của tôi ở B2:C3, của đối thủ ở E2:F3 (hàng = chiến lược của tôi).

| Mục đích | Công thức |
|---|---|
| Phản ứng tốt nhất của tôi (ô B2) | `=B2=MAX(B$2:B$3)` |
| Phản ứng tốt nhất của đối thủ (ô E2) | `=E2=MAX($E2:$F2)` |
| Ô (1,1) là cân bằng Nash | `=AND(B2=MAX(B$2:B$3), E2=MAX($E2:$F2))` |
| Ngưỡng $\delta$ (T, R, P ở H1:H3) | `=(H1-H2)/(H1-H3)` |
| Lãi kỳ vọng khi đấu thầu (giá B6, chi phí $B$1, xác suất C6, lượng $B$2, hồ sơ $B$3) | `=C6*(B6-$B$1)*$B$2-$B$3` |

### 5.3. Đoạn Python tìm cân bằng thuần (không cần thư viện)

```python
def nash(payoff, rows, cols):
    """payoff[(r, c)] = (loi ich nguoi hang, loi ich nguoi cot)"""
    out = []
    for r in rows:
        for c in cols:
            best_r = payoff[r, c][0] == max(payoff[x, c][0] for x in rows)
            best_c = payoff[r, c][1] == max(payoff[r, y][1] for y in cols)
            if best_r and best_c:
                out.append((r, c))
    return out

game = {("giu", "giu"): (70, 70), ("giu", "giam"): (-8, 84),
        ("giam", "giu"): (84, -8), ("giam", "giam"): (34.5, 34.5)}
print(nash(game, ["giu", "giam"], ["giu", "giam"]))  # [('giam', 'giam')]
```

### 5.4. Công cụ gợi ý

| Công cụ | Dùng để | Chi phí |
|---|---|---|
| Google Sheets | Ma trận, độ nhạy | Miễn phí (bản cá nhân) |
| Gambit (phần mềm mã nguồn mở) | Giải ma trận và cây lớn | Miễn phí |
| Nashpy (thư viện Python) | Cân bằng hỗn hợp 2 người | Miễn phí |
| Phần mềm bán hàng đang dùng (KiotViet, Sapo...) | Đo lượng bán trước/sau đổi giá, tỷ lệ khách quay lại | Theo gói của nhà cung cấp |

### 5.5. Nhật ký giá đối thủ (chỉ từ nguồn công khai)

| Ngày | Đối thủ | Sản phẩm | Giá công khai | Nguồn | Khuyến mãi tạm hay lâu dài? | Phản ứng của mình |
|---|---|---|---|---|---|---|
| | | | | Bảng giá, website, tờ rơi, khách kể | | |

Ghi rõ **nguồn công khai** cũng là bằng chứng rằng quyết định giá được đưa ra độc lập.

---

## VI. Bài tập thực hành

### 6.1. Đề bài

**Bài 1.** Hai tiệm bánh cân nhắc chạy quảng cáo (lãi triệu/tháng): không ai quảng cáo (50, 50); chỉ A quảng cáo (70, 30); chỉ B (30, 70); cả hai (40, 40). Tìm chiến lược trội, cân bằng Nash. Đây có phải tình thế tù nhân?

**Bài 2.** Với số liệu bài 1, tính ngưỡng $\delta$ để "không quảng cáo" bền theo grim trigger. Tit-for-tat có đủ không?

**Bài 3.** Ở ví dụ kiểm hàng (2.6.3), nếu hợp đồng nâng phạt khiến ô (kiểm, giao kém) của nhà cung cấp là -40, hãy tính lại $p$ và $q$.

**Bài 4.** Quán X định mở cạnh quán Y. X không mở: (0, 100). X mở, Y giảm giá sâu: (-20, 30). X mở, Y giữ giá: (35, 60). Điều gì xảy ra? Lời đe dọa "giảm giá" có đáng tin không?

**Bài 5.** Thị trường $P = 120 - Q$, $c = 30$. Tính giá, sản lượng, lãi trong: độc quyền, Cournot, Stackelberg.

**Bài 6.** Đấu thầu ngược: 4 nhà thầu, chi phí phân bố đều với trần 700 triệu; chi phí của bạn 500 triệu. Theo mô hình, nên chào bao nhiêu? Lãi nếu thắng?

**Bài 7.** Trong bữa ăn hiệp hội, một đối thủ đề nghị "từ tháng sau không ai bán dưới 25,000". Bạn làm gì?

### 6.2. Đáp án

**Bài 1.** A: nếu B không quảng cáo, 70 > 50; nếu B quảng cáo, 40 > 30. Quảng cáo là chiến lược trội; B tương tự. Cân bằng (40, 40). $T=70 > R=50 > P=40 > S=30$: đúng là tình thế tù nhân.

**Bài 2.** Grim: $(70-50)/(70-40) = 20/30 \approx 0.67$. Điều kiện luân phiên: $(70-50)/(50-30) = 1.0$. Vì $\delta < 1$, tit-for-tat **không** ngăn được kiểu luân phiên một cách chặt chẽ (tại $\delta$ gần 1 chỉ hòa); cần hình phạt nặng hơn như grim trigger. Lưu ý: cùng thỏa thuận ngưng quảng cáo với nhau cũng có thể bị xem là hạn chế cạnh tranh, nên mỗi bên phải tự quyết.

**Bài 3.** $q$ không đổi $= 2/19 \approx 10.5\%$ (lợi ích cửa hàng không đổi). $p$: $10 = -40p + 18(1-p) \Rightarrow p = 8/58 \approx 13.8\%$.

**Bài 4.** Quy nạp ngược: khi X đã mở, Y so 60 (giữ) với 30 (giảm) và giữ giá. X so 35 với 0 và mở. Kết quả (35, 60). Đe dọa không đáng tin; Y cần khác biệt hóa hoặc một cam kết thật.

**Bài 5.** Độc quyền: $Q=45$, $P=75$, $\pi = 45 \times 45 = 2{,}025$. Cournot: mỗi bên $q=30$, $Q=60$, $P=60$, $\pi = 900$. Stackelberg: $q_1=45$, $q_2=22.5$, $P=52.5$, $\pi_1 = 1{,}012.5$, $\pi_2 = 506.25$.

**Bài 6.** $b = 500 + (700-500)/4 = 550$ triệu; lãi nếu thắng 50 triệu. Thực tế còn phải xét chi phí hồ sơ, rủi ro và việc đối thủ có thể không phân bố đều.

**Bài 7.** Phản đối rõ ràng ngay tại chỗ, rời cuộc trao đổi, ghi lại sự việc, không làm theo, hỏi luật sư; nếu đã lỡ tham gia, tìm hiểu ngay chính sách khoan hồng (Điều 112) vì thứ tự nộp đơn có ý nghĩa.

---

## PHỤ LỤC: CHECKLIST LÝ THUYẾT TRÒ CHƠI TỔNG HỢP

### A. Trước khi ra quyết định

□ Đã ghi rõ ai là người chơi, ai có thể trở thành người chơi mới
□ Mỗi bên có ít nhất 2 chiến lược, gồm cả "giữ nguyên"
□ Payoff tính bằng số, có nguồn hoặc ghi rõ là giả định
□ Đã ước chi phí, tiền mặt và mục tiêu của đối phương
□ Đã xác định trò chơi đồng thời hay tuần tự, một lần hay lặp

### B. Phân tích

□ Kiểm tra chiến lược trội và bị trội
□ Tìm mọi cân bằng Nash thuần; nếu không có, xét hỗn hợp
□ Với trò chơi tuần tự, đã quy nạp ngược
□ Mọi lời đe dọa/hứa hẹn đã qua phép thử "đến lúc đó có đáng làm không?"
□ Với trò chơi lặp, đã ước $\delta$ và thời gian phát hiện $k$
□ Đã làm phân tích độ nhạy ±20%

### C. Giá, thầu, đàm phán

□ Biết sản lượng cần tăng bao nhiêu nếu giảm giá
□ Có điều kiện dừng cho mọi chương trình khuyến mãi
□ Có giá trần (mua) hoặc giá sàn (bán) viết sẵn
□ Đã trừ hao lời nguyền người thắng
□ Biết BATNA của mình và ước BATNA của họ

### D. Pháp lý

□ Không trao đổi giá, sản lượng, khách hàng, khu vực, giá thầu với đối thủ
□ Giá không dưới giá thành toàn bộ với mục đích loại đối thủ
□ Nhân viên bán hàng được dặn không "bắt tay" với bên khác
□ Có quy trình rời cuộc họp khi bị đề nghị thỏa thuận
□ Đã đối chiếu văn bản hiện hành

### E. Công thức tổng hợp

| Công thức | Dùng khi |
|---|---|
| $\pi = (P-c)Q - F$ | Lập payoff |
| $u_i(s_i^*, s_{-i}^*) \geq u_i(s_i, s_{-i}^*)$ | Điều kiện cân bằng Nash |
| $\delta = p/(1+r)$ | Giá trị của tương lai |
| $\delta \geq (T-R)/(T-P)$ | Hợp tác bền (grim trigger) |
| $\delta \geq (T-R)/(R-S)$ | Điều kiện thêm cho tit-for-tat |
| $\delta^k \geq (T-R)/(T-P)$ | Phản ứng chậm $k$ kỳ |
| Bàng quan: $E[u(A)] = E[u(B)]$ | Chiến lược hỗn hợp |
| $q^* = (a-c)/3b$ | Cournot 2 hãng |
| $q_1 = (a-c)/2b,\ q_2 = (a-c)/4b$ | Stackelberg |
| $P = c$ | Bertrand, hàng giống hệt |
| $b = \frac{n-1}{n}v$ | Đấu giá kín giá thứ nhất |
| $b = c + (\bar{c}-c)/n$ | Đấu thầu ngược |
| $E[\pi(b)] = \Pr(\text{thắng}) (b-C) - K$ | Chọn giá thầu |
| Giá $= c_{bán} + \alpha(v_{mua}-c_{bán})$ | Mặc cả Nash |
| $x_1 = (1-\delta_2)/(1-\delta_1\delta_2)$ | Mặc cả Rubinstein |

### F. Nguồn số liệu thực trong bài

| Nội dung | Nguồn | Kỳ |
|---|---|---|
| Đấu giá 5G Việt Nam | [Báo Nhân Dân](https://nhandan.vn/viettel-dau-gia-thanh-cong-quyen-su-dung-bang-tan-5g-trong-15-nam-post799285.html), [VietTimes](https://viettimes.vn/viettel-va-vnpt-chi-hon-10000-ty-de-trung-dau-gia-bang-tan-5g-post174177.html), [Báo Đầu tư](https://baodautu.vn/dau-gia-khoi-bang-tan-c3-gia-khoi-diem-hon-2581-ty-dong-d212573.html) | 3/2024 |
| Đấu giá FCC | [FCC Auction 1](https://www.fcc.gov/tags/auction-1), [NobelPrize.org 2020](https://www.nobelprize.org/prizes/economic-sciences/2020/press-release/) | 1994, 2020 |
| Thỏa thuận phí bảo hiểm | [Vietnam Investment Review](https://vir.com.vn/errant-insurers-get-rapped-on-knuckles-43.html), [DTiNews](https://dtinews.dantri.com.vn/print/20100730143851000.htm) | 2008-2010 |
| MWG, FPT Retail | [Tin nhanh chứng khoán](https://www.tinnhanhchungkhoan.vn/6-thang-dau-nam-2023-loi-nhuan-the-gioi-di-dong-ma-mwg-giam-985-xuong-387-ty-dong-post326872.html), [VietTimes](https://viettimes.vn/mua-dong-cua-nganh-ban-le-fpt-retail-bao-lo-ky-luc-loi-nhuan-the-gioi-di-dong-giam-sau-post168812.html), [CafeF](https://cafef.vn/ai-ren-xiet-chua-biet-nhung-chien-luoc-gia-re-qua-cua-the-gioi-di-dong-da-hai-trai-ngot-thi-phan-tang-it-nhat-5-rieng-iphone-tang-gan-gap-doi-188230814105832076.chn) | 2023-2025 |
| Pháp luật cạnh tranh | [Luật 23/2018/QH14](https://caselaw.vn/van-ban-phap-luat/325623-luat-canh-tranh-so-23-2018-qh14-ngay-12-06-2018-cua-quoc-hoi), [Nghị định 102/2026/NĐ-CP](https://vanban.chinhphu.vn/?pageid=27160&docid=217417), [Điều 217 BLHS](https://luatduonggia.vn/phap-luat/hinh-su/toi-vi-pham-quy-dinh-ve-canh-tranh/) | Tra cứu 12/2026 |
| Vụ ADM | [US DOJ 1996](https://www.justice.gov/archive/opa/pr/1996/Oct96/508at.htm) | 1996 |

---

*Tài liệu tham khảo: Dixit, A. & Nalebuff, B., "The Art of Strategy" (2008); Gibbons, R., "Game Theory for Applied Economists" (1992); Axelrod, R., "The Evolution of Cooperation" (1984); Schelling, T., "The Strategy of Conflict" (1960); Fisher, R. & Ury, W., "Getting to Yes" (1981); Klemperer, P., "Auctions: Theory and Practice" (2004); Nash, J. (1950, 1951); Rubinstein, A. (1982); Luật Cạnh tranh 23/2018/QH14.*
