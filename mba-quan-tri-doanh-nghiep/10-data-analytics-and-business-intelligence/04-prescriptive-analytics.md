# 04. Phân tích đề xuất (Prescriptive Analytics) - Từ dự đoán đến quyết định: tối ưu, mô phỏng và ra quyết định dưới bất định

> **Mục tiêu**: Hiểu cách biến kết quả phân tích và dự báo thành **hành động cụ thể** ("nên làm gì?"): dựng cây quyết định và tính giá trị kỳ vọng, giải bài toán tối ưu có ràng buộc (quy hoạch tuyến tính) bằng Python, mô phỏng Monte Carlo để thấy rủi ro, chạy phân tích kịch bản/độ nhạy, tối ưu giá và ngân sách quảng cáo, hiểu bandit ở mức khái niệm, biết khi nào để máy tự quyết và khi nào cần con người, và tránh các sai lầm kinh điển (tối ưu trên mô hình sai, bỏ qua ràng buộc thực).

*Phạm vi và phân vai*: đây là file thứ 4 của thư mục `10-data-analytics-and-business-intelligence`. Mô tả: [01](./01-descriptive-analytics.md); chẩn đoán: [02](./02-diagnostic-analytics.md); dự đoán: [03](./03-predictive-analytics.md); trực quan hóa: [05](./05-data-visualization.md); thống kê nền tảng: [06](./06-statistical-analysis.md); machine learning: [07](./07-machine-learning-basics.md); A/B testing: [08](./08-ab-testing.md); dashboard KPI: [09](./09-kpi-dashboard-design.md). (Một số file anh em có thể đang được soạn song song; tên file là quy ước đặt tên dự kiến, cần kiểm tra lại liên kết.) File này **không** dạy lại: dự báo nhu cầu ([6-operations-management/07-forecasting.md](../6-operations-management/07-forecasting.md)), cách ước lượng độ co giãn ([8-ECONOMICS/02-elasticity.md](../8-ECONOMICS/02-elasticity.md)), chiến lược giá ([2-marketing-management/10-pricing-strategies.md](../2-marketing-management/10-pricing-strategies.md)), NPV/rủi ro tài chính ([3-financial-management](../3-financial-management/)). Ở đây chỉ **dùng** các kết quả đó làm đầu vào cho quyết định.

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

### 1.1. Vấn đề kinh doanh mà phân tích đề xuất giải quyết

Chủ tiệm bánh có trong tay: báo cáo doanh thu (mô tả), lý do tuần trước doanh thu giảm (chẩn đoán), dự báo tuần sau bán 120 ổ bánh mì (dự đoán). Nhưng sáng mai chị vẫn phải trả lời những câu **không có trong báo cáo nào**:

- Nướng bao nhiêu ổ, vì nướng thiếu thì mất khách, nướng thừa thì bỏ?
- Bột chỉ còn 100 kg và thợ chỉ làm được 40 giờ: làm bánh nào, mỗi loại bao nhiêu?
- Có 60 triệu quảng cáo: chia cho Facebook, Google, TikTok thế nào?
- Có nên mở chi nhánh khi chưa biết cầu thật?

Đó là lớp **phân tích đề xuất** (Prescriptive Analytics): không dừng ở "sẽ xảy ra gì" mà trả lời "**nên chọn phương án nào** để đạt mục tiêu, trong giới hạn nguồn lực, khi tương lai chưa chắc chắn".

```
THANG BẬC TRƯỞNG THÀNH CỦA PHÂN TÍCH (Gartner, ~2012)

 Giá trị / Độ khó
   ^                                          ┌──────────────────────┐
   |                                          │ 4. ĐỀ XUẤT           │ Nên làm gì?
   |                                          │    (file này)        │ tối ưu, mô phỏng,
   |                              ┌───────────┴──────────────────────┘ quy tắc quyết định
   |                              │ 3. DỰ ĐOÁN       Điều gì sẽ xảy ra?  (file 03)
   |                ┌─────────────┴─────────────┐
   |                │ 2. CHẨN ĐOÁN    Vì sao?   │ (file 02)
   |  ┌─────────────┴─────────────┐             
   |  │ 1. MÔ TẢ   Đã xảy ra gì?  │ (file 01)
   +--┴───────────────────────────┴──────────────────────────────> Mức độ trưởng thành
```

### 1.2. Định nghĩa và nguồn gốc

**Phân tích đề xuất** là tập hợp phương pháp dùng dữ liệu + mô hình để **đề xuất quyết định tốt nhất** (hoặc xếp hạng các lựa chọn) dưới mục tiêu và ràng buộc đã nêu. Nó là phần "hiện đại hóa" của hai ngành lâu đời:

| Gốc | Người/giai đoạn | Đóng góp |
|---|---|---|
| **Vận trù học (Operations Research, OR)** | Thế chiến II, nhóm khoa học gia Anh và Mỹ | Tối ưu hóa phân bổ nguồn lực khan hiếm (radar, hộ tống tàu, hậu cần) |
| **Quy hoạch tuyến tính** | George Dantzig, 1947 (thuật toán simplex) | Giải bài toán tối đa/tối thiểu một hàm tuyến tính với ràng buộc tuyến tính |
| **Lý thuyết quyết định** | von Neumann & Morgenstern (1944); Howard Raiffa (1960s) | Giá trị kỳ vọng, hữu dụng, giá trị của thông tin |
| **Mô phỏng Monte Carlo** | Stanislaw Ulam, John von Neumann, Nicholas Metropolis (Los Alamos, 1940s) | Dùng số ngẫu nhiên để ước lượng kết quả khi không giải được bằng công thức |
| **Bandit đa cánh** | William R. Thompson (1933); Herbert Robbins (1952) | Cân bằng thử nghiệm và khai thác khi chưa biết phương án nào tốt nhất |

Điểm chung: chúng tồn tại **trước** "big data". Giá trị thật của phân tích đề xuất đến từ cách **đặt bài toán** (mục tiêu, biến quyết định, ràng buộc), không phải từ lượng dữ liệu hay độ phức tạp của thuật toán.

### 1.3. Ba thành phần của mọi bài toán quyết định

Mọi bài toán phân tích đề xuất đều có đúng ba thứ. Nếu thiếu một, bạn đang "tính toán" chứ chưa phải "ra quyết định":

| Thành phần | Câu hỏi | Ví dụ tiệm bánh |
|---|---|---|
| **Biến quyết định** (decision variables) | Tôi được phép chọn cái gì? | Số ổ bánh mì $x_1$, bánh ngọt $x_2$, bánh kem $x_3$ nướng mỗi ngày |
| **Hàm mục tiêu** (objective) | Thế nào là "tốt"? | Tối đa hóa lợi nhuận gộp $12x_1 + 18x_2 + 25x_3$ (nghìn đồng) |
| **Ràng buộc** (constraints) | Giới hạn nào không được vi phạm? | Giờ lao động $\le$ 40; kg bột $\le$ 100; cầu tối đa mỗi loại |

Ngoài ra, **dữ liệu và dự báo** (từ file 03 và Forecasting) cung cấp các tham số: lợi nhuận mỗi đơn vị, cầu tối đa, giá nguyên liệu. Mô hình tối ưu chỉ tốt bằng các tham số này (xem mục 2.10: sai lầm "tối ưu trên mô hình sai").

### 1.4. Hai họ phương pháp: "tối ưu" và "ra quyết định dưới bất định"

```
                    PHÂN TÍCH ĐỀ XUẤT
                          │
       ┌──────────────────┴───────────────────┐
       │                                      │
  TỐI ƯU HÓA (chắc chắn)            QUYẾT ĐỊNH DƯỚI BẤT ĐỊNH
  "Tham số đã biết, hãy               "Tham số ngẫu nhiên,
   chọn tốt nhất"                      hãy chọn khôn ngoan"
       │                                      │
  - Quy hoạch tuyến tính (LP)         - Cây quyết định, EV, EVPI
  - Quy hoạch nguyên (MILP)           - Mô phỏng Monte Carlo
  - Phân bổ biên (marginal ROI)       - Kịch bản, độ nhạy, tornado
  - Tối ưu giá theo co giãn           - Newsvendor (tồn kho)
                                      - Bandit (học trong khi làm)
```

Thực tế hai họ gặp nhau: bạn thường tối ưu trên giá trị kỳ vọng, rồi dùng mô phỏng/độ nhạy để kiểm tra phương án có "bền" khi tham số sai không.

### 1.5. Khi nào KHÔNG nên dùng phân tích đề xuất

| Tình huống | Lý do | Làm gì thay thế |
|---|---|---|
| Chưa có số liệu đủ tin cậy về chi phí/cầu | Tối ưu khuếch đại sai số đầu vào | Thu thập dữ liệu, chạy thử nhỏ (file 08), dùng khoảng thay vì số điểm |
| Quyết định lặp lại ít, quy mô nhỏ, hậu quả nhỏ | Chi phí xây mô hình > lợi ích | Quy tắc kinh nghiệm + checklist |
| Mục tiêu chưa thống nhất (lợi nhuận hay thị phần hay thương hiệu?) | Mô hình sẽ tối ưu cái bạn viết, không phải cái bạn muốn | Chốt mục tiêu trước, hoặc dùng nhiều mục tiêu có trọng số |
| Yếu tố chính là con người/đạo đức/pháp lý | Không đưa hết vào ràng buộc được | Dùng mô hình làm tham khảo, con người quyết (mục 2.9) |

---

## II. Chi tiết từng thành phần

### 2.1. Cây quyết định, giá trị kỳ vọng (EV) và giá trị thông tin hoàn hảo (EVPI)

#### 2.1.1. Vấn đề và logic

Khi tương lai có nhiều trạng thái (cầu mạnh/vừa/yếu) với xác suất, ta không thể "chọn phương án tốt nhất" mà chỉ chọn phương án tốt nhất **về mặt kỳ vọng**, đồng thời ý thức về rủi ro. Logic: nếu lặp lại quyết định giống nhau nhiều lần, trung bình dài hạn sẽ tiến về **giá trị kỳ vọng** (EV, luật số lớn).

$$EV(a) = \sum_{s} P(s)\cdot \text{Payoff}(a, s)$$

Trong đó $a$ là phương án, $s$ là trạng thái, $P(s)$ là xác suất (tổng bằng 1), Payoff thường là NPV hoặc lợi nhuận.

#### 2.1.2. EVPI: tối đa bạn nên trả để biết trước tương lai

Nếu có "thầy bói hoàn hảo" nói trước trạng thái, bạn chọn phương án tốt nhất cho từng trạng thái. Chênh lệch so với phương án tốt nhất khi không biết chính là **giá trị thông tin hoàn hảo** (Expected Value of Perfect Information):

$$EVPI = \underbrace{\sum_s P(s)\,\max_a \text{Payoff}(a,s)}_{\text{EV khi biết trước}} - \underbrace{\max_a EV(a)}_{\text{EV tốt nhất hiện tại}}$$

EVPI là **trần** của mọi khoản chi cho nghiên cứu/khảo sát/dữ liệu: không có khảo sát thực tế nào đắt hơn EVPI mà vẫn đáng làm. Giá trị thông tin **không hoàn hảo** (EVSI, Expected Value of Sample Information) luôn nhỏ hơn EVPI, tính bằng định lý Bayes.

#### 2.1.3. Ví dụ tính từng bước: chi nhánh ở khu đô thị mới (giả định minh họa)

Chuỗi cà phê "Hạt Nắng" cân nhắc chi nhánh ở khu đô thị mới (chưa có dữ liệu cầu). Payoff là NPV 5 năm (triệu đồng); xác suất do ban lãnh đạo đánh giá (giả định minh họa):

| Phương án | Cầu mạnh (30%) | Cầu vừa (50%) | Cầu yếu (20%) | EV |
|---|---|---|---|---|
| A. Mở quán đầy đủ | +900 | +250 | -450 | **305** |
| B. Mở kiosk thử nghiệm | +300 | +120 | -60 | 138 |
| C. Không làm gì | 0 | 0 | 0 | 0 |

Bước 1, tính EV mở quán: $0{,}3\times900 + 0{,}5\times250 + 0{,}2\times(-450) = 270+125-90 = 305$.
Bước 2, EV kiosk: $0{,}3\times300+0{,}5\times120+0{,}2\times(-60)=90+60-12=138$.
Bước 3, EV khi biết trước: cầu mạnh chọn A (900), vừa chọn A (250), yếu chọn C (0): $0{,}3\times900+0{,}5\times250+0{,}2\times0=395$.
Bước 4: $EVPI = 395-305 = 90$ triệu.

Diễn giải: không khảo sát nào đáng trả hơn 90 triệu. Nếu một công ty nghiên cứu thị trường chào 150 triệu thì loại ngay, bất kể chất lượng.

Bước 5, **EVSI**: giả sử thử nghiệm/khảo sát đoán đúng trạng thái 80% (sai thì chia đều 10%/10%). Dùng Bayes tính xác suất hậu nghiệm cho từng tín hiệu rồi chọn phương án tốt nhất theo tín hiệu (xem mã ở 2.1.4): EV khi có khảo sát = 342,9; $EVSI = 342{,}9-305 = 37{,}9$ triệu. Ngưỡng ra quyết định: khảo sát chi phí dưới ~38 triệu mới đáng làm.

#### 2.1.4. Mã Python (đã chạy)

```python
import numpy as np
p   = np.array([.3, .5, .2])                       # xác suất 3 trạng thái cầu
pay = np.array([[900, 250, -450],                  # A mở quán
                [300, 120,  -60],                  # B kiosk
                [  0,   0,    0]])                 # C không làm
ev       = pay @ p                                 # [305, 138, 0]
perfect  = (p * pay.max(axis=0)).sum()             # 395
print("EV:", ev, "EVPI:", perfect - ev.max())      # EVPI = 90

L = np.full((3, 3), .1); np.fill_diagonal(L, .8)   # P(tín hiệu j | trạng thái i)
ev_info = 0
for j in range(3):
    joint = p * L[:, j]; ps = joint.sum(); post = joint / ps
    ev_info += ps * (pay @ post).max()             # chọn phương án tốt nhất theo tín hiệu
print("EV có khảo sát:", round(ev_info, 1), "EVSI:", round(ev_info - ev.max(), 1))  # 342.9 ; 37.9
```

#### 2.1.5. Giới hạn của EV: rủi ro và thái độ với rủi ro

EV coi lỗ 450 và lãi 450 "đối xứng". Với SME vốn mỏng, thua lỗ 450 triệu có thể là **phá sản**, còn lãi 900 không bù được. Ba cách hiệu chỉnh:

| Cách | Nội dung |
|---|---|
| Thêm ngưỡng chịu đựng | Loại phương án nếu lỗ tối đa vượt khả năng tài chính (ví dụ không quá 30% vốn chủ) |
| Hàm hữu dụng (utility) | Gán trọng số lớn hơn cho thua lỗ (risk-averse) |
| Phương án theo giai đoạn (real option) | Kiosk thử trước, nếu tốt mới mở lớn: giá trị của "học trước khi cam kết" |

### 2.2. Tối ưu hóa: quy hoạch tuyến tính (Linear Programming, LP)

#### 2.2.1. Vấn đề và logic

Nhiều SME ra quyết định bằng trực giác: "bánh kem lãi nhiều nhất nên làm nhiều bánh kem". Nhưng lãi trên mỗi đơn vị **không** nói lên lãi trên mỗi đơn vị **nguồn lực khan hiếm**. Bánh kem lãi 25 nghìn nhưng ăn nhiều bột và nhiều giờ thợ, thì mỗi kg bột có thể sinh ít lãi hơn bánh mì. LP trả lời đúng câu hỏi: *với nguồn lực giới hạn, phối hợp sản phẩm nào cho tổng lợi nhuận lớn nhất?*

Dạng chuẩn:

$$\max\; \mathbf{c}^{\top}\mathbf{x} \quad \text{với} \quad A\mathbf{x}\le \mathbf{b},\; \mathbf{x}\ge 0$$

$\mathbf{x}$: biến quyết định; $\mathbf{c}$: lợi nhuận mỗi đơn vị; $A$: mức tiêu hao nguồn lực của mỗi đơn vị; $\mathbf{b}$: lượng nguồn lực sẵn có.

Vì sao LP giải được nhanh và chắc chắn? Tập phương án khả thi là một **đa diện lồi**; hàm mục tiêu tuyến tính nên giá trị tối ưu luôn nằm ở một **đỉnh** của đa diện. Simplex (Dantzig, 1947) đi từ đỉnh này sang đỉnh kề tốt hơn đến khi không cải thiện được nữa.

```
Hai biến x1, x2 (minh họa hình học)

 x2 ^
    |\
    | \  ràng buộc 1
    |  *---*  <-- các đỉnh của miền khả thi
    |  |    \  ràng buộc 2
    |  |  miền \
    |  | khả thi*
    +--*---------*-----> x1
     Tối ưu nằm ở MỘT TRONG CÁC ĐỈNH (đường đồng mức lợi nhuận trượt đến đỉnh cuối cùng)
```

#### 2.2.2. Ví dụ A: phối hợp sản phẩm của tiệm bánh (giả định minh họa)

| Sản phẩm | Lợi nhuận gộp (nghìn đồng/cái) | Giờ thợ/cái | Giờ lò/cái | Bột (kg/cái) |
|---|---|---|---|---|
| Bánh mì ($x_1$) | 12 | 0,10 | 0,05 | 0,30 |
| Bánh ngọt ($x_2$) | 18 | 0,20 | 0,10 | 0,25 |
| Bánh kem ($x_3$) | 25 | 0,40 | 0,30 | 0,50 |
| **Giới hạn/ngày** | | 40 giờ | 24 giờ | 100 kg |

Cầu tối đa: bánh mì $\le 300$, bánh kem $\le 60$.

Mô hình:

$$\max\; 12x_1+18x_2+25x_3$$
$$0{,}10x_1+0{,}20x_2+0{,}40x_3\le 40 \quad (\text{lao động})$$
$$0{,}05x_1+0{,}10x_2+0{,}30x_3\le 24 \quad (\text{lò})$$
$$0{,}30x_1+0{,}25x_2+0{,}50x_3\le 100 \quad (\text{bột})$$
$$x_1\le 300,\; x_3\le 60,\; x_i\ge 0$$

```python
import numpy as np
from scipy.optimize import linprog
c = [-12, -18, -25]                      # linprog tối thiểu hóa -> đổi dấu để tối đa
A = [[.10, .20, .40],                    # giờ thợ
     [.05, .10, .30],                    # giờ lò
     [.30, .25, .50],                    # kg bột
     [1, 0, 0],                          # cầu tối đa bánh mì
     [0, 0, 1]]                          # cầu tối đa bánh kem
b = [40, 24, 100, 300, 60]
res = linprog(c, A_ub=A, b_ub=b, bounds=[(0, None)]*3, method="highs")
print(res.x, -res.fun)                   # [285.714 57.143 0.] ; 4457.14
print(res.ineqlin.marginals)             # [-68.571 -0. -17.143 -0. -0.]  (shadow price, dấu âm vì ta đổi dấu c)
print(res.ineqlin.residual)              # phần dư: [0. 4. 0. 14.29 60.]
```

Kết quả (đã chạy bằng `scipy 1.17`, `numpy 1.26`):

| Mục | Giá trị |
|---|---|
| Bánh mì $x_1$ | 285,71 cái (làm tròn: 285) |
| Bánh ngọt $x_2$ | 57,14 cái (làm tròn: 57) |
| Bánh kem $x_3$ | **0** |
| Lợi nhuận tối đa | 4.457,14 nghìn đồng/ngày (khoảng 4,46 triệu) |
| Ràng buộc chặt (binding) | Lao động (đủ 40 giờ), bột (đủ 100 kg) |
| Ràng buộc còn dư (slack) | Lò dư 4 giờ; cầu bánh mì còn 14,29; cầu bánh kem còn 60 |

Kiểm tra bằng tay: giờ thợ $0{,}1\times285{,}71+0{,}2\times57{,}14=28{,}57+11{,}43=40$; bột $0{,}3\times285{,}71+0{,}25\times57{,}14=85{,}71+14{,}29=100$. Hai ràng buộc chặt, đúng với đỉnh hai phương trình hai ẩn.

**Bất ngờ có giá trị**: trực giác "làm bánh kem vì lãi 25 nghìn/cái" sai. Lợi nhuận **trên một giờ thợ**: bánh mì 12/0,10 = 120; bánh ngọt 18/0,20 = 90; bánh kem 25/0,40 = 62,5 (nghìn đồng/giờ). Trên mỗi kg bột: 40; 72; 50. Bánh kem thua ở cả hai nguồn lực khan hiếm. Xem phân tích trọn vẹn ở case 3.3.

#### 2.2.3. Giá bóng (shadow price) và vì sao nó là "kho báu" của LP

**Giá bóng** của một ràng buộc là mức tăng của hàm mục tiêu khi nới ràng buộc thêm **1 đơn vị**. Nó trả lời: "tôi nên trả tối đa bao nhiêu để có thêm 1 đơn vị nguồn lực này?".

| Ràng buộc | Giá bóng (nghìn đồng/đơn vị) | Ý nghĩa |
|---|---|---|
| Giờ thợ | 68,57 | Thuê thêm 1 giờ thợ nếu chi phí < 68,57 nghìn/giờ thì có lãi |
| Giờ lò | 0 | Lò dư 4 giờ: thêm lò vô ích |
| Bột | 17,14 | Mua thêm 1 kg bột "giá gấp" nếu < 17,14 nghìn/kg so với giá thường vẫn lãi |
| Cầu bánh mì, bánh kem | 0 | Chưa là điểm nghẽn |

Xác nhận bằng cách giải lại với nguồn lực +1: giờ thợ 41 giờ tăng lợi nhuận đúng +68,57; bột 101 kg tăng +17,14; giờ lò 25 giờ tăng 0.

Hai lưu ý quan trọng:
1. Giá bóng chỉ đúng **trong một khoảng** (ranging): nếu thêm quá nhiều, ràng buộc khác sẽ trở thành điểm nghẽn (ví dụ thêm 30 giờ thợ có thể làm lò hoặc bột chạm trần).
2. Giá bóng bằng 0 không nghĩa là nguồn lực "vô dụng" mà là "đang dư, chưa phải điểm nghẽn".

#### 2.2.4. Phân tích độ nhạy của hệ số mục tiêu

Nếu lợi nhuận bánh kem thay đổi, khi nào tối ưu "đổi đỉnh"? Giải lại với lợi nhuận bánh kem 15, 20, 25, 30, 40 nghìn đồng/cái (đã chạy): từ 15 đến 30 nghìn, kế hoạch vẫn là (285,7 ; 57,1 ; 0) với lợi nhuận 4.457,1; tại **40 nghìn**, kế hoạch đổi thành (285,7 ; 0 ; 28,6) với 4.571,4. Nghĩa là bánh kem chỉ vào kế hoạch khi biên lợi nhuận đủ cao (ngưỡng nằm giữa 30 và 40; dùng `linprog` quét mịn hơn để tìm). Đây là cách trả lời "có nên làm bánh kem nếu tăng giá bán 20%?" mà không cần đoán.

#### 2.2.5. Ví dụ B: phân bổ ngân sách marketing bằng LP (giả định minh họa)

Ngân sách 60 triệu. Doanh thu ước tính trên mỗi triệu chi (từ dữ liệu quá khứ, file 02 và 03): Facebook 3,2; Google 2,6; TikTok 3,8; Zalo 2,0. Ràng buộc: Facebook 10 đến 30; Google 5 đến 20; TikTok 0 đến 25; Zalo 8 đến 15 (hợp đồng/duy trì kênh); TikTok không quá 40% ngân sách (rủi ro tập trung).

```python
roi = np.array([3.2, 2.6, 3.8, 2.0])
r = linprog(-roi, A_ub=[[1,1,1,1],[0,0,1,0]], b_ub=[60, 0.4*60],
            bounds=[(10,30),(5,20),(0,25),(8,15)], method="highs")
print(r.x, -r.fun)           # [23. 5. 24. 8.] ; 193.8
print(r.ineqlin.marginals)   # [-3.2 -0.6]
print(r.lower.marginals)     # [0. 0.6 0. 1.2]
```

| Kênh | Phân bổ (triệu) | Lý do |
|---|---|---|
| TikTok | 24 | Dừng ở trần tập trung 40% (24), dù ROI cao nhất |
| Facebook | 23 | Phần ngân sách còn lại, ROI cao thứ hai |
| Google | 5 | Chạm **sàn** (ROI thấp nên chỉ giữ tối thiểu) |
| Zalo | 8 | Chạm sàn |
| **Doanh thu kỳ vọng** | **193,8 triệu** | $3{,}2\times23+2{,}6\times5+3{,}8\times24+2{,}0\times8$ |

Giá bóng: +1 triệu ngân sách tăng 3,2 triệu doanh thu (biên là Facebook); nới trần TikTok thêm 1 triệu (từ 24 lên 25) tăng 0,6 triệu doanh thu (vì chuyển từ Facebook sang TikTok: 3,8 - 3,2); **ép** giữ sàn Zalo 8 triệu "tốn" 1,2 triệu doanh thu cơ hội (3,2 - 2,0). Cảnh báo: mô hình này giả định ROI **không đổi** theo mức chi. Thực tế ROI giảm dần, xem 2.7 (marginal ROI).

#### 2.2.6. Ví dụ C: xếp ca làm việc (quy hoạch nguyên, MILP)

Quán cần nhân viên tối thiểu mỗi ngày (T2 đến CN): 4, 3, 3, 4, 6, 8, 7 người. Mỗi nhân viên làm **5 ngày liên tiếp** rồi nghỉ 2 ngày. Tối thiểu hóa số nhân viên. Biến $x_s$ là số người bắt đầu ca ở ngày $s$; vì số người phải nguyên, ta dùng **quy hoạch nguyên hỗn hợp** (MILP).

```python
from scipy.optimize import milp, LinearConstraint, Bounds
dem = np.array([4,3,3,4,6,8,7])
S = np.zeros((7,7), int)
for s in range(7):
    for k in range(5): S[(s+k)%7, s] = 1          # người bắt đầu ngày s làm 5 ngày liên tiếp
res = milp(np.ones(7), constraints=LinearConstraint(S, lb=dem),
           integrality=np.ones(7), bounds=Bounds(0, np.inf))
print(res.x, res.fun, S @ res.x)   # [0 0 4 0 2 2 0] ; 8 ; phủ [4 4 6 4 6 8 8]
```

Kết quả: cần **8 người**; 4 người bắt đầu từ thứ Tư, 2 người từ thứ Sáu, 2 người từ thứ Bảy. Số người phủ từng ngày: 4, 4, 6, 4, 6, 8, 8 (đều đạt hoặc vượt nhu cầu). Lưu ý: nghiệm tối ưu có thể không duy nhất; luật lao động (giờ làm, nghỉ tuần) là ràng buộc cứng phải đưa vào (xem [9-business-law-and-ethics/04-employment-law.md](../9-business-law-and-ethics/04-employment-law.md) cho khung pháp lý; cần đối chiếu văn bản hiện hành).

### 2.3. Mô phỏng Monte Carlo

#### 2.3.1. Vấn đề và logic

Báo cáo tài chính thường chỉ có **một con số**: "NPV = 1.160 triệu". Nhưng doanh thu, biên lợi nhuận, tăng trưởng đều không chắc chắn. Mô phỏng Monte Carlo (đặt tên theo sòng bạc Monte Carlo, Ulam và Metropolis, Los Alamos, những năm 1940) làm như sau:

```
1. Chọn phân phối cho từng đầu vào bất định (tam giác, chuẩn, đều...)
2. Rút ngẫu nhiên một bộ giá trị đầu vào
3. Tính kết quả (NPV, lợi nhuận, dòng tiền) cho bộ đó
4. Lặp 10.000 - 100.000 lần
5. Đọc phân phối kết quả: trung bình, độ lệch chuẩn, xác suất lỗ, phân vị 5% (VaR)
```

Vì sao hiệu quả? Luật số lớn: trung bình mẫu hội tụ về kỳ vọng thật. Khi công thức kết hợp nhiều biến ngẫu nhiên không giải được thành công thức đóng, ta "thử vô số tương lai" thay vì giải phương trình.

#### 2.3.2. Ví dụ: rủi ro dự án mở quán (giả định minh họa; seed = 42)

Dự án quán cà phê, vốn đầu tư 1.200 triệu, 5 năm, chiết khấu 12%, thuế 20%, **không tính giá trị thanh lý**. Đầu vào bất định:

| Biến | Phân phối | Ghi chú |
|---|---|---|
| Doanh thu tháng năm 1 (triệu) | Tam giác (180; 260; 340) | thấp nhất / phổ biến nhất / cao nhất |
| Biên EBITDA | Chuẩn (24%; 5%) | |
| Tăng trưởng doanh thu hằng năm | Đều (0%; 10%) | |

```python
import numpy as np
rng = np.random.default_rng(42); N = 100_000
rev    = rng.triangular(180, 260, 340, N)
margin = rng.normal(0.24, 0.05, N)
g      = rng.uniform(0, 0.10, N)
def npv_f(rev, margin, g, von=1200, r=.12):
    return -von + sum(rev*12*margin*(1+g)**(t-1)*0.8/(1+r)**t for t in range(1, 6))
npv = npv_f(rev, margin, g)
print(npv_f(260, .24, .05))                          # kịch bản "một con số": 1160.2
print(npv.mean(), npv.std(), (npv < 0).mean())        # 1165.1 ; 590.8 ; 0.0144
print(np.percentile(npv, [5, 50, 95]))               # [254.4 1130.4 2191.4]
```

Kết quả đã chạy:

| Chỉ số | Giá trị |
|---|---|
| NPV "một con số" (giá trị điểm giữa) | 1.160,2 triệu |
| NPV trung bình mô phỏng | 1.165,1 triệu |
| Độ lệch chuẩn | 590,8 triệu |
| Xác suất NPV < 0 | **1,44%** |
| Phân vị 5% / 50% / 95% | 254,4 / 1.130,4 / 2.191,4 triệu |

Diễn giải: dự án khá an toàn trong mô hình này (xác suất lỗ ~1,4%), và 5% trường hợp xấu nhất vẫn dương. Nhưng đây là **an toàn trên giả định các biến độc lập**. Khi doanh thu và biên cùng tệ (ví dụ vị trí xấu làm cả doanh thu thấp, chi phí cố định tính trên mỗi đơn vị cao), rủi ro tăng. Cho tương quan 0,6 giữa doanh thu và biên (qua copula chuẩn đơn giản), xác suất lỗ tăng lên **3,3%** và phân vị 5% giảm còn khoảng 101 triệu. Bài học: **bỏ qua tương quan làm đánh giá rủi ro lạc quan**.

#### 2.3.3. Mô phỏng tồn kho: bài toán người bán báo (Newsvendor)

Tiệm bánh mì nướng trước mỗi sáng, cầu ngẫu nhiên chuẩn trung bình 120, độ lệch 25. Giá bán 25 nghìn, giá vốn 12 nghìn, bánh thừa bỏ (giá trị thu hồi 0).

- Chi phí thiếu 1 cái (mất lãi): $C_u = 25-12 = 13$ (nghìn).
- Chi phí thừa 1 cái (mất vốn): $C_o = 12$.

**Tỷ lệ tới hạn** (critical ratio, Edgeworth 1888, Arrow-Harris-Marschak 1951): nướng thêm cái thứ $Q$ chỉ đáng khi xác suất bán được nó $\ge C_o/(C_u+C_o)$, tức:

$$P(D\le Q^*) = \frac{C_u}{C_u+C_o} = \frac{13}{25}=0{,}52 \quad\Rightarrow\quad Q^*=\mu+z\sigma = 120+0{,}05\times25\approx 121{,}25$$

Mô phỏng 100.000 ngày (seed = 7) xác nhận: lợi nhuận kỳ vọng/ngày (nghìn đồng) là 1.224,9 (Q=100); 1.286,3 (110); **1.310,9 (120)**; 1.308,3 (125); 1.295,9 (130); 1.244,6 (140). Đỉnh quanh 120 đến 125. Điểm quan trọng: dự báo (file 03 và Forecasting) cho $\mu$ và $\sigma$; **quyết định** (nướng bao nhiêu) phụ thuộc vào kinh tế của thiếu/thừa, không đơn giản là "nướng đúng bằng dự báo". Khi $C_u > C_o$ (đồ uống, biên cao, ít hỏng), nên nướng/để **cao hơn** dự báo; ngược lại, thấp hơn.

### 2.4. Phân tích kịch bản và độ nhạy (tornado)

#### 2.4.1. Ba lớp "what-if"

| Kỹ thuật | Câu hỏi | Ưu/nhược |
|---|---|---|
| **Kịch bản** (scenario): lạc quan / cơ sở / bi quan | Nếu cả bộ giả định thay đổi cùng nhau thì sao? | Dễ truyền đạt; nhưng chỉ vài điểm rời rạc |
| **Độ nhạy một biến** (sensitivity, tornado) | Biến nào quyết định kết quả nhiều nhất? | Chỉ rõ nên đầu tư thu thập dữ liệu ở đâu; không bắt tương tác giữa biến |
| **Mô phỏng** (Monte Carlo) | Toàn bộ phân phối kết quả? | Đầy đủ nhất; cần giả định phân phối |

#### 2.4.2. Biểu đồ tornado từ ví dụ dự án mở quán

Dùng mô hình `npv_f` ở 2.3.2; mỗi lần đổi **một** biến từ thấp đến cao, giữ các biến khác ở giá trị cơ sở (doanh thu 260, biên 24%, tăng trưởng 5%, vốn 1.200, chiết khấu 12%). NPV cơ sở = 1.160 triệu:

| Biến (thấp đến cao) | NPV tại giá trị thấp | NPV tại giá trị cao | Biên độ |
|---|---|---|---|
| Biên EBITDA (18% đến 30%) | 570 | 1.750 | **1.180** |
| Doanh thu tháng (200 đến 320) | 616 | 1.705 | **1.089** |
| Tăng trưởng (0% đến 10%) | 959 | 1.380 | 421 |
| Lãi chiết khấu (10% đến 16%) | 1.286 | 937 | 350 |
| Vốn đầu tư (1.100 đến 1.400) | 1.260 | 960 | 300 |

```
TORNADO (NPV triệu đồng, trục giữa = 1.160)

Biên EBITDA      570 ████████████|█████████████████ 1.750
Doanh thu tháng  616 ████████████|████████████████ 1.705
Tăng trưởng      959       ██████|██████ 1.380
Chiết khấu (↑)  937      ███████|██████ 1.286   (ngược chiều)
Vốn đầu tư (↑)  960      ██████|█████ 1.260     (ngược chiều)
```

Kết luận hành động: **biên lợi nhuận và doanh thu** là hai biến cần kiểm soát; tranh luận về lãi chiết khấu 10% hay 16% ít quan trọng hơn. Biên EBITDA hòa vốn NPV = 0 là **12,2%** (tìm bằng `scipy.optimize.brentq`, các biến khác ở giá trị cơ sở): dưới ngưỡng này dự án lỗ. Con số này dễ trao đổi với chủ quán hơn "NPV".

### 2.5. Tối ưu giá và khuyến mãi dựa trên độ co giãn

*Liên kết*: cách **ước lượng** co giãn xem [8-ECONOMICS/02-elasticity.md](../8-ECONOMICS/02-elasticity.md); các chiến lược/tâm lý giá xem [2-marketing-management/10-pricing-strategies.md](../2-marketing-management/10-pricing-strategies.md). Phần này chỉ cho thấy **cách biến một độ co giãn đã ước lượng thành giá khuyến nghị**, kèm kiểm tra độ bền khi co giãn không chắc chắn.

#### 2.5.1. Giá tối ưu (quy tắc markup)

Với cầu co giãn không đổi $q=q_0(p/p_0)^{e}$ ($e<-1$) và chi phí biên $c$, lợi nhuận $(p-c)q$ đạt cực đại tại:

$$p^* = c\cdot\frac{e}{1+e}$$

Hệ số $e/(1+e)$ là markup: $e=-1{,}8$ cho $2{,}25\times$; $e=-2{,}5$ cho $1{,}67\times$; $e=-1{,}2$ cho $6\times$ (rất nhạy; xem bẫy bên dưới).

Ví dụ ly trà sữa: giá hiện tại 30.000 đồng, chi phí biên 12.000, lượng 1.000 ly/tuần ($e=-1{,}8$):

| Giá | Lợi nhuận/tuần (đồng) |
|---|---|
| 28.000 (gần giá tối ưu) | 18.115.644 |
| **27.000 (tối ưu)** | **18.132.377** |
| 30.000 (hiện tại) | 18.000.000 |
| 33.000 | 17.689.374 |
| 36.000 | 17.285.621 |

Phát hiện: tối ưu **thấp hơn** giá hiện tại (27.000 vs 30.000), nhưng chênh lệch lợi nhuận chỉ **+0,7%** (132 nghìn/tuần): đường lợi nhuận quanh đỉnh rất **phẳng**. Bài học: đừng đốt công sức tìm giá "chính xác đến nghìn đồng" khi lợi ích nhỏ; hãy để dành cho việc đo co giãn đúng.

#### 2.5.2. Độ nhạy theo co giãn và bẫy ngoại suy

| Co giãn giả định | Giá tối ưu | Lợi nhuận/tuần (tại tối ưu) | Lợi nhuận tại 30.000 |
|---|---|---|---|
| -1,2 | 72.000 (!) | 20.984.458 | 18.000.000 |
| -1,8 | 27.000 | 18.132.377 | 18.000.000 |
| -2,5 | 20.000 | 22.045.408 | 18.000.000 |

Với $e=-1{,}2$ công thức đề xuất giá gấp 2,4 lần hiện tại, vượt xa khoảng dữ liệu bạn từng quan sát (bạn chỉ biết co giãn trong dải 25.000 đến 35.000). Ngoại suy ra ngoài dải là **bẫy**: co giãn thay đổi theo mức giá (người mua đổi sang đối thủ). Quy tắc: giới hạn giá đề xuất trong dải đã thử (ví dụ $\pm10$ đến 15% giá hiện tại), và kiểm chứng bằng thử nghiệm A/B (file 08).

Khi co giãn bất định: lấy $e\sim N(-1{,}8;0{,}5)$ (cắt ở -1,05, 10.000 lần rút), tính lợi nhuận kỳ vọng và phân vị 10% theo giá. Kết quả: 28.000 → 18,14 triệu (P10: 17,34); **30.000 → 18,00 (P10: 18,00)**; 32.000 → 17,80 (17,09); 34.000 → 17,56 (16,22); 36.000 → 17,31 (15,39). Giá đơn giản "giữ 30.000" có P10 cao nhất vì nó là điểm gốc đã biết; tăng giá trong điều kiện không chắc chắn làm đuôi xấu dài ra. Đây là ví dụ cho nguyên tắc "bền vững (robust) hơn tối ưu".

#### 2.5.3. Khuyến mãi: cần lượng tăng bao nhiêu để hòa vốn?

Khuyến mãi giảm giá $d$ chỉ có lãi nếu lượng tăng đủ bù biên bị cắt. Với giá 30.000, chi phí 12.000, nền 1.000 ly/tuần (lợi nhuận gốc 18 triệu), mô hình co giãn:

| Giảm giá | Co giãn -1,8: lượng mới → Δ lợi nhuận | Co giãn -3,0: lượng mới → Δ lợi nhuận |
|---|---|---|
| 10% | 1.209 ly → **+132.377** | 1.372 ly → +2.576.132 |
| 20% | 1.494 ly → -68.391 | 1.953 ly → +5.437.500 |
| 30% | 1.900 ly → -897.246 | 2.915 ly → +8.239.067 |

Cùng mức giảm 20% nhưng kết luận **đảo dấu** tùy co giãn: với -1,8 là lỗ, với -3,0 là lãi lớn. Lưu ý: mô hình này bỏ qua **kéo cầu từ tương lai** (pull-forward), **ăn mòn thương hiệu** (J.C. Penney, xem [8-ECONOMICS/02-elasticity.md](../8-ECONOMICS/02-elasticity.md)), và **cannibalization** giữa sản phẩm: khi khuyến mãi tạo "khách đợi giảm giá", co giãn thật cao hơn nhưng giá trị khách thấp hơn. Với CLV, xem [2-marketing-management/03-customer-life-time-value.md](../2-marketing-management/03-customer-life-time-value.md).

### 2.6. Phân bổ ngân sách quảng cáo theo lợi suất biên (marginal ROI)

#### 2.6.1. Vấn đề và logic

Chia đều ngân sách cho các kênh là "công bằng" nhưng không tối ưu. Nguyên lý kinh tế (cân bằng biên, equimarginal principle): **phân bổ đúng khi doanh thu tăng thêm từ đồng cuối cùng bằng nhau giữa các kênh**. Nếu kênh A cho 4,5 đồng/đồng cuối còn kênh B cho 3,9 đồng/đồng cuối, chuyển tiền từ B sang A làm tổng doanh thu tăng cho đến khi hai lợi suất biên bằng nhau.

Đường phản hồi bão hòa (diminishing returns), mô hình thường dùng trong marketing mix model:

$$R_i(x_i) = a_i\left(1-e^{-x_i/k_i}\right),\qquad \frac{dR_i}{dx_i}=\frac{a_i}{k_i}e^{-x_i/k_i}$$

$a_i$: doanh thu tối đa khi chi vô hạn (trần bão hòa); $k_i$: tốc độ bão hòa (càng lớn càng chậm bão hòa).

#### 2.6.2. Ví dụ tính (giả định minh họa; mã đã chạy)

Ba kênh: Facebook ($a=300,k=40$), Google ($a=220,k=25$), TikTok ($a=260,k=30$), ngân sách 60 triệu. Thuật toán tham lam: lặp chia ngân sách thành bước 0,1 triệu, mỗi bước cấp cho kênh có lợi suất biên cao nhất (đúng với hàm lõm).

```python
a = np.array([300, 220, 260]); k = np.array([40, 25, 30])
x = np.zeros(3)
for _ in range(600):                                 # 600 bước × 0,1 triệu = 60 triệu
    x[np.argmax(a/k*np.exp(-x/k))] += 0.1
print(x, a/k*np.exp(-x/k), (a*(1-np.exp(-x/k))).sum())
eq = np.array([20, 20, 20]); print((a*(1-np.exp(-eq/k))).sum(), a/k*np.exp(-eq/k))
```

| Phương án | Facebook | Google | TikTok | Tổng doanh thu |
|---|---|---|---|---|
| Chia đều 20/20/20 | 20 | 20 | 20 | 365,70 |
| Tối ưu biên | 21,7 | 17,6 | 20,7 | **366,39** |

Lợi suất biên khi chia đều: 4,55 / 3,95 / 4,45; sau tối ưu: 4,36 / 4,35 / 4,35 (gần bằng nhau, đúng nguyên lý). Mức cải thiện chỉ **+0,19%**. Bài học thẳng thắn: với tham số gần nhau, chia đều gần như đã tốt; tối ưu có giá trị lớn khi các kênh **khác nhau nhiều** về trần/tốc độ bão hòa hoặc khi phát hiện một kênh đã bão hòa. Đừng tiêu 2 tuần dựng mô hình để thu 0,2%, trừ khi ngân sách rất lớn.

### 2.7. Bandit đa cánh và thử nghiệm thích nghi (mức khái niệm)

#### 2.7.1. Vấn đề: học trong khi làm

A/B test cổ điển (file 08) chia lưu lượng cố định (ví dụ 50/50) đến hết thời gian rồi mới chọn thắng. Trong thời gian đó, một nửa khách phải xem phương án kém. Bài toán **bandit đa cánh** (tên từ "máy đánh bạc một tay", Robbins 1952; thuật toán lấy mẫu Thompson 1933) hỏi: *làm sao vừa học vừa kiếm*, tức cân bằng **khám phá** (thử phương án chưa rõ) và **khai thác** (dùng phương án đang tốt nhất)?

**Thompson sampling** (ý tưởng trực quan): với mỗi phương án giữ một niềm tin về tỷ lệ chuyển đổi dạng Beta($1+\text{thành công}$, $1+\text{thất bại}$). Mỗi khách đến, rút một giá trị ngẫu nhiên từ niềm tin của từng phương án, chọn phương án có giá trị rút lớn nhất. Phương án tốt dần được chọn nhiều hơn, nhưng phương án chưa chắc chắn vẫn có cơ hội được thử.

#### 2.7.2. Mô phỏng so sánh (mã đã chạy)

Ba phiên bản trang đặt hàng, tỷ lệ chuyển đổi thật (ẩn với người chạy) 4,0%, 4,6%, 5,2%; 20.000 lượt truy cập; 20 lần chạy với seed 0 đến 19.

```python
tr = np.array([.040, .046, .052]); T = 20000
def run(strategy, seed):
    g = np.random.default_rng(seed); s = np.ones(3); f = np.ones(3); tot = 0; n = np.zeros(3)
    for t in range(T):
        a_ = t % 3 if strategy == 'AB' else np.argmax(g.beta(s, f))
        y = g.random() < tr[a_]; s[a_] += y; f[a_] += 1 - y; tot += y; n[a_] += 1
    return tot, n
```

| Chiến lược | Số chuyển đổi trung bình | Lượt phân bổ cho 3 phương án |
|---|---|---|
| Chia đều cố định (A/B/C) | 918,2 | 6.667 / 6.667 / 6.666 |
| Thompson sampling | **995,6** | 1.459 / 4.374 / 14.167 |
| Lý tưởng (biết trước phương án tốt nhất) | 1.040 | 0 / 0 / 20.000 |

Bandit thu thêm ~77 chuyển đổi (+8,4%) vì dồn lưu lượng về phương án tốt. Đánh đổi: bandit **khó suy luận thống kê** (khoảng tin cậy, p-value) vì dữ liệu không còn cân bằng ngẫu nhiên đều; không phù hợp khi bạn cần kết luận nhân quả chặt chẽ hoặc đo nhiều chỉ số cùng lúc. Chọn bandit cho tối ưu **tác vụ ngắn hạn, chi phí chọn sai cao, lặp nhiều** (tiêu đề quảng cáo, banner khuyến mãi theo mùa); chọn A/B cổ điển cho thay đổi lớn cần học để dùng lâu dài (file 08).

### 2.8. Giá trị của phân tích: đo "chất lượng quyết định"

Một mô hình đề xuất chỉ có giá trị khi **thay đổi quyết định** theo hướng tốt hơn. Đo bằng:

| Thước đo | Cách đo | Ghi chú |
|---|---|---|
| Giá trị tăng thêm so với quy tắc cũ (baseline) | Lợi nhuận mô hình khuyến nghị - lợi nhuận quy tắc hiện tại, trên cùng dữ liệu thử | Phải có baseline đơn giản (ví dụ "nướng bằng dự báo", "chia đều") |
| Tỷ lệ tuân thủ khuyến nghị | % khuyến nghị được người dùng áp dụng | Tuân thủ thấp = mô hình vô ích dù đúng |
| Chất lượng quyết định (decision quality, Howard) | Tách "kết quả tốt" khỏi "quyết định tốt": quyết định tốt dựa trên thông tin lúc đó, có thể ra kết quả xấu do may rủi | Đừng rút kinh nghiệm chỉ từ kết quả |
| Chi phí/lợi ích của thông tin | So EVPI/EVSI với chi phí dữ liệu | Mục 2.1 |
| Thử nghiệm đối chứng | Chạy mô hình ở một phần cửa hàng/khách, phần còn lại làm đối chứng | File 08 |

### 2.9. Quy tắc quyết định tự động và có con người trong vòng lặp (human-in-the-loop)

| Mức tự động | Mô tả | Ví dụ SME | Khi nào dùng |
|---|---|---|---|
| 0. Chỉ báo cáo | Mô hình hiển thị, người quyết | Dashboard tồn kho (file 09) | Giai đoạn đầu |
| 1. Đề xuất, người duyệt | Mô hình đề xuất, người đồng ý/sửa | Gợi ý số lượng nhập hàng mỗi sáng | Quyết định tốn kém vừa phải |
| 2. Tự động trong giới hạn, người xử lý ngoại lệ | Tự chạy nếu trong ngưỡng, vượt ngưỡng thì báo | Tự đặt hàng nếu < 5 triệu và lệch dự báo < 20% | Quyết định lặp nhiều, rủi ro nhỏ mỗi lần |
| 3. Hoàn toàn tự động | Không người can thiệp | Chỉnh giá động trên sàn thương mại điện tử theo luật | Hậu quả nhỏ, dễ đảo ngược, giám sát chặt |

Nguyên tắc thiết kế quy tắc tự động: (1) **ngưỡng an toàn** (giá không đổi quá ±10% mỗi ngày, đơn đặt hàng không quá X); (2) **kill switch** để dừng tức thì; (3) **ghi log** mọi quyết định và lý do để kiểm toán; (4) **giám sát độ lệch** (mô hình dự báo sai dần khi thị trường đổi, "model drift"); (5) với quyết định ảnh hưởng đến con người (tuyển, sa thải, tín dụng, giá cá nhân hóa), cần xem xét công bằng, minh bạch và pháp lý (xem [9-business-law-and-ethics/07-data-privacy.md](../9-business-law-and-ethics/07-data-privacy.md) và [08-business-ethics.md](../9-business-law-and-ethics/08-business-ethics.md)); khi phân tích dữ liệu khách hàng, luật bảo vệ dữ liệu cá nhân Việt Nam (Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP, thay thế NĐ 13/2023; cần đối chiếu văn bản hiện hành) yêu cầu mục đích xử lý rõ ràng và căn cứ pháp lý.

### 2.10. Những sai lầm kinh điển

| Sai lầm | Biểu hiện | Hậu quả | Cách tránh |
|---|---|---|---|
| **Tối ưu trên mô hình sai** | Tham số (cầu, chi phí, co giãn) ước lượng sai hoặc đã lỗi thời | "Tối ưu" chính xác một thực tại không tồn tại; lời nguyền người thắng (winner's curse) | Độ nhạy, mô phỏng, dải tin cậy, kiểm chứng ngoài mẫu |
| **Bỏ qua ràng buộc thực** | Quên năng lực kho, luật lao động, thời hạn thanh toán, tâm lý khách | Kế hoạch đẹp trên giấy không thực hiện được | Phỏng vấn người làm tuyến đầu; thêm ràng buộc dần |
| Tối ưu mục tiêu sai | Tối đa doanh thu thay vì lợi nhuận/dòng tiền | Doanh thu tăng, tiền mặt cạn | Đưa chi phí và vốn lưu động vào mô hình |
| Tin vào điểm thay vì khoảng | "NPV = 1.160" | Bất ngờ khi thực tế dao động | Báo cáo khoảng (P5-P95), xác suất lỗ |
| Bỏ qua tương quan | Mô phỏng các biến độc lập | Đánh giá rủi ro lạc quan (3,3% so 1,4%, mục 2.3.2) | Mô hình hóa quan hệ giữa biến |
| Ngoại suy ngoài dải dữ liệu | Giá đề xuất 72.000 khi dữ liệu 25.000-35.000 | Sai nghiêm trọng | Giới hạn trong dải đã quan sát + thử nghiệm |
| Điểm tối ưu mong manh | Nghiệm nằm sát đỉnh ràng buộc | Sai số nhỏ làm kế hoạch vô hiệu | Kiểm tra độ nhạy, giữ "đệm an toàn" |
| Quá phức tạp so với giá trị | Dựng mô hình 3 tuần cho cải thiện 0,2% (mục 2.6) | Lãng phí | So chi phí mô hình với EVPI/giá trị kỳ vọng |
| Đánh giá quyết định bằng kết quả | "Lỗ nên quyết định sai" | Học sai bài học | Tách chất lượng quyết định và may rủi (mục 2.8) |
| Tự động hóa không giám sát | Mô hình chạy một mình khi thị trường đổi | Thua lỗ lan nhanh (case 3.2) | Mục 2.9 |

---

## III. Case Studies thực tế

### 3.1. Case study thành công: UPS ORION - tối ưu tuyến giao hàng ở quy mô lớn

#### Bối cảnh

UPS là hãng vận chuyển bưu kiện toàn cầu. Mỗi tài xế mỗi ngày giao hàng ở hàng chục đến hàng trăm điểm; chọn **thứ tự ghé** ảnh hưởng trực tiếp đến số dặm, nhiên liệu, giờ làm. Hệ thống **ORION** (On-Road Integrated Optimization and Navigation) do UPS phát triển nhiều năm và triển khai rộng khoảng giữa thập niên 2010; theo trang INFORMS, công trình thuộc nhóm giải thưởng Franz Edelman (cần đối chiếu năm và hạng mục trên trang INFORMS).

#### Số liệu công khai (là ước tính của chính UPS, chưa kiểm toán độc lập)

| Chỉ số | Giá trị UPS công bố | Ghi chú |
|---|---|---|
| Quãng đường tiết kiệm | ~100 triệu dặm/năm | Ước tính công ty, khoảng 2016 |
| Nhiên liệu tiết kiệm | ~10 triệu gallon/năm | Nguồn thứ cấp có số khác nhau (8,5 đến 10,5) |
| Quy tắc "1 dặm" | Giảm 1 dặm/ngày/tài xế ≈ 50 triệu USD/năm | Phát biểu của UPS, mang tính minh họa quy mô |

Nguồn: [INFORMS - UPS](https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/UPS), [UPS Newsroom](https://about.ups.com/gb/en/newsroom/press-releases/innovation-driven/ups-to-enhance-orion-with-continuous-delivery-route-optimization.html), tổng hợp tra cứu 12/2026. Số liệu từ truyền thông/công ty; **không** nên dùng làm chuẩn so sánh cho SME.

#### Phân tích từng bước: vì sao cần thuật toán, thử trên bài toán thu nhỏ (giả định minh họa; seed = 11)

Số thứ tự ghé khả dĩ của $n$ điểm là $n!$: 8 điểm có 40.320; 10 điểm có 3.628.800; 25 điểm có ~$1{,}55\times10^{25}$. Vét cạn chỉ dùng được cho bài toán nhỏ; với số điểm lớn phải dùng **thuật toán gần tối ưu** (heuristic).

```python
import numpy as np, itertools
rng = np.random.default_rng(11)
pts = np.vstack([[5,5], rng.uniform(0,10,(8,2))])         # 0 = kho; 8 điểm giao trong ô 10x10 km
D = np.linalg.norm(pts[:,None]-pts[None], axis=2)
length = lambda o: sum(D[a,b] for a,b in zip([0,*o],[*o,0]))
print(length(range(1,9)))                                  # theo thứ tự nhận đơn: 60.18 km
cur, left, nn = 0, set(range(1,9)), []
while left:                                                # láng giềng gần nhất
    j = min(left, key=lambda k: D[cur,k]); nn.append(j); left.remove(j); cur = j
print(length(nn))                                          # 33.12 km
print(min(length(p) for p in itertools.permutations(range(1,9))))   # tối ưu vét cạn: 31.15 km
```

| Cách xếp tuyến | Quãng đường (km) | So với thứ tự đơn |
|---|---|---|
| Theo thứ tự nhận đơn | 60,18 | 0% |
| Láng giềng gần nhất (heuristic đơn giản) | 33,12 | -45,0% |
| Tối ưu (vét cạn 40.320 khả năng) | 31,15 | **-48,2%** |

(Cải tiến 2-opt từ nghiệm láng giềng gần nhất cũng cho đúng 31,15 km, bằng nghiệm tối ưu trong ví dụ này.)

#### Diễn giải kinh doanh

- Phần lớn lợi ích đến từ **không giao hàng theo thứ tự nhận đơn**; heuristic đơn giản đã lấy ~93% lợi ích tối đa (45,0/48,2). Quy tắc 80/20 của tối ưu hóa: bước đầu rẻ, bước cuối đắt.
- UPS thật phức tạp hơn nhiều: khung giờ giao, ràng buộc giao nhận, giao hàng ưu tiên, giao thông và chọn bên đường (tài liệu công khai nhắc đến), nên cần quy mô kỹ thuật lớn; đó là lý do thuật toán chỉ là một phần, phần còn lại là dữ liệu bản đồ và quản trị thay đổi.
- Bài học "con người trong vòng lặp": tài liệu công khai về ORION cho biết tài xế có thể thấy tuyến đề xuất phản trực giác nên cần giải thích và đào tạo (cần đối chiếu khi trích dẫn cụ thể, xem mục 2.9, mức tự động 1).

#### Bài học và hành động

1. Với SME giao hàng 8 đến 15 điểm/ngày, một bảng tính hoặc ứng dụng tối ưu tuyến miễn phí thường đủ; không cần hệ thống cỡ UPS.
2. Đo **trước/sau** trên cùng tuyến (dặm, giờ, nhiên liệu), như mục 2.8.
3. Đừng bỏ qua ràng buộc thực (khung giờ khách, tải trọng, cấm tải).

### 3.2. Case study thất bại: Zillow Offers (2021) - tự động hóa quyết định mua nhà dựa trên mô hình định giá

#### Bối cảnh

Zillow, nền tảng bất động sản Mỹ, vận hành mảng **Zillow Offers**: dùng mô hình định giá nhà tự động để đưa giá mua cho chủ nhà, sửa sơ rồi bán lại, kiếm chênh lệch. Tháng 11/2021, công ty thông báo **ngừng** mua nhà và thu hẹp mảng này, cắt khoảng 25% lực lượng lao động (khoảng hơn 6.400 người theo NPR), lý do công bố là khả năng dự đoán giá nhà khó hơn nhiều so với kỳ vọng.

#### Số liệu công khai

| Mục | Giá trị | Nguồn |
|---|---|---|
| Ghi giảm giá trị hàng tồn kho Q3/2021 | ~304,4 triệu USD | Zillow, báo cáo Q3/2021 qua truyền thông và hồ sơ SEC |
| Ghi giảm cả năm 2021 | 407,9 triệu USD (theo tóm tắt từ 10-K; báo chí nêu tổng cao hơn 540 triệu) | Hồ sơ SEC 10-K FY2021; cần đối chiếu |
| Cắt giảm nhân sự | ~25% | [NPR, 3/11/2021](https://www.npr.org/2021/11/03/1051941654/zillow-will-stop-buying-and-renovating-homes-and-cut-25-of-its-workforce) |
| Ngừng mua nhà | Từ 31/1/2022 không mua thêm | 10-Q FY2022 |

Hồ sơ gốc: [Zillow 10-K FY2021](https://www.sec.gov/Archives/edgar/data/1617640/000161764022000013/z-20211231.htm). Không có phát biểu công ty rằng một mô hình cụ thể "gây ra" thất bại; phân tích dưới đây là **mô hình khái quát** về một cơ chế lỗi, không phải kết luận về nội bộ Zillow.

#### Phân tích từng bước: lời nguyền người thắng (winner's curse) trên mô hình thu nhỏ (giả định minh họa; seed = 2021)

Giả sử giá trị thật của căn nhà $V=350$ nghìn USD. Thuật toán ước lượng $E=V(1+\varepsilon)$, $\varepsilon\sim N(0;5\%)$, chào giá $0{,}97E$ (biên an toàn 3%), bán lại được $0{,}97V$ (sau chi phí). Chủ nhà có thông tin tốt hơn: giá sàn $R=V(1+\eta)$, $\eta\sim N(0;5\%)$; họ chỉ bán nếu chào giá $\ge R$.

```python
rng = np.random.default_rng(2021); N = 200_000; V = 350.0
E = V*(1+rng.normal(0,.05,N)); R = V*(1+rng.normal(0,.05,N))
offer = E*.97; deal = offer >= R; profit = V*.97 - offer
print(deal.mean())              # 0.334
print(profit.mean())            # -0.09 (nếu mọi chào giá đều được chấp nhận: gần 0)
print(profit[deal].mean())      # -12.98 nghìn USD/căn (-3.7% giá trị)
print((profit[deal] < 0).mean())# 0.829
```

| Chỉ số | Kết quả |
|---|---|
| Tỷ lệ chào giá được chấp nhận | 33,4% |
| Lợi nhuận kỳ vọng nếu **mọi** chào giá thành | -0,09 nghìn USD/căn (≈ 0) |
| Lợi nhuận kỳ vọng trên **giao dịch thực sự xảy ra** | **-12,98 nghìn USD/căn (-3,7%)** |
| Tỷ lệ giao dịch lỗ | 82,9% |

Cơ chế: thuật toán không sai một cách có hệ thống (sai số trung bình 0). Nhưng giao dịch chỉ xảy ra khi thuật toán **định giá cao hơn** giá sàn chủ nhà, tức khi nó **đang lạc quan quá mức**. Dữ liệu bị **chọn lọc** (selection bias). Mô hình đánh giá trên "mọi căn" cho kết quả ~0, nhưng danh mục thực chỉ gồm các căn bị mua giá cao.

#### Diễn giải kinh doanh

- **Tối ưu trên mô hình sai** không nhất thiết là mô hình sai trung bình; nó có thể sai **theo điều kiện** (khi giao dịch xảy ra).
- Biên lợi nhuận mỏng (vài %) nhân với quy mô lớn làm sai số nhỏ thành thua lỗ lớn; thị trường thay đổi nhanh (2021) làm mô hình huấn luyện trên quá khứ lệch.
- Tự động hóa ở **quy mô lớn** mà thiếu giới hạn lỗ/giám sát phân phối ngưỡng chấp nhận làm thua lỗ lan nhanh (mục 2.9, mức 3).

#### Bài học và hành động

1. Đánh giá mô hình trên **đúng tập quyết định bị chọn** (những giao dịch thực sự thực hiện), không chỉ trên toàn bộ dữ liệu.
2. Đặt **hạn mức** (số lượng, giá trị) và **kill switch**; tăng quy mô từ từ.
3. Kiểm tra độ bền với dịch chuyển phân phối (thị trường đổi).

### 3.3. Case study SME Việt Nam: Tiệm bánh "An Nhiên" - phối hợp sản phẩm bằng LP và quyết định thuê thêm giờ thợ (giả định minh họa)

#### Bối cảnh

Tiệm bánh An Nhiên (TP.HCM, giả định minh họa) bán bánh mì, bánh ngọt và bánh kem. Chủ tiệm chị Lan có quy tắc: "ưu tiên món lãi/cái cao nhất". Chị thấy bánh kem lãi 25 nghìn, nên làm đủ 60 cái bánh kem mỗi ngày (đúng cầu tối đa), rồi bánh ngọt, bánh mì làm phần còn lại. Dù vậy, cuối ngày bột còn dư mà lò đã kín, và chị luôn thấy thiếu thợ.

Dữ liệu: bảng trong mục 2.2.2 (giờ thợ 40, giờ lò 24, bột 100 kg; cầu bánh mì ≤ 300, bánh kem ≤ 60).

#### Dữ liệu và kế hoạch hiện tại

Kế hoạch của chị Lan: bánh kem 60, bánh ngọt 60, bánh mì 0. Kiểm tra: giờ thợ $0{,}2\times60+0{,}4\times60=36$; giờ lò $0{,}1\times60+0{,}3\times60=24$ (đã kín); bột $0{,}25\times60+0{,}5\times60=45$ kg. Lợi nhuận $18\times60+25\times60=2.580$ nghìn đồng/ngày.

#### Phân tích từng bước

**Bước 1. Giải LP** (mã mục 2.2.2): kế hoạch tối ưu bánh mì 285,71; bánh ngọt 57,14; bánh kem 0; lợi nhuận **4.457,14** nghìn/ngày. Với số nguyên (dùng `milp`): bánh mì 284, bánh ngọt 58, lợi nhuận 4.452. Kế hoạch làm tròn xuống (285 và 57) cho 4.446 và dùng 39,9 giờ thợ, 99,75 kg bột (khả thi).

**Bước 2. So sánh:** 4.457 so với 2.580 là **+72,8%** (+1.877 nghìn/ngày, khoảng 56 triệu/tháng nếu chạy 30 ngày). Nguyên nhân: kế hoạch cũ làm **lò** thành nút thắt (bánh kem chiếm 0,3 giờ lò/cái), để thợ và bột dư, nên không làm được bánh mì (rẻ lò nhất).

**Bước 3. Lợi nhuận trên nguồn lực khan hiếm**: trên giờ thợ 120 (bánh mì), 90 (bánh ngọt), 62,5 (bánh kem); trên kg bột 40; 72; 50. Bánh kem thua ở cả hai nguồn lực chặt nên LP loại nó.

**Bước 4. Giá bóng:** giờ thợ 68,57 nghìn/giờ; bột 17,14 nghìn/kg; lò 0 (dư 4 giờ). Câu hỏi: thuê thêm thợ bán thời gian 35.000 đ/giờ (giả định, gồm cả phụ cấp)? Mỗi giờ thêm lời $68{,}57-35=33{,}57$ nghìn. Kiểm tra giới hạn hiệu lực bằng cách giải lại: thêm 2, 4, 6, 8 giờ thợ tăng lợi nhuận 137,1 / 274,3 / 411,4 / 548,6 nghìn (tuyến tính đúng 68,57/giờ). **Từ 8 giờ trở đi (48 giờ)** lò thành nút thắt (giá bóng lò = 137,14), thêm giờ thợ không tăng thêm. Vậy thuê tối đa **8 giờ thợ/ngày**: lợi ích ròng $548{,}57-8\times35=268{,}57$ nghìn/ngày.

**Bước 5. Bột:** giá bóng 17,14 nghìn/kg chỉ đúng đến khoảng 102,5 kg (khi bánh mì chạm cầu tối đa 300); mua gấp 2,5 kg bột thêm lời tối đa 42,86 nghìn; tăng nữa vô ích. Không nên đàm phán giao bột nhiều hơn.

**Bước 6. Độ nhạy lợi nhuận bánh kem:** bánh kem chưa vào kế hoạch ở mức 15 đến 30 nghìn/cái (ngưỡng nằm giữa 30 và 40); tại 40 nghìn thì kế hoạch là 285,7 bánh mì + 28,6 bánh kem (4.571,4 nghìn). Đây là mức giá sàn cho bánh kem đặt riêng (cần đo thêm).

#### Diễn giải kinh doanh

Câu trả lời cho "có nên bỏ bánh kem": không, nhưng **không nên bán bánh kem ở giá/biên hiện tại như món chủ lực**; hoặc tăng giá/biên (đặt hàng trước, trang trí), hoặc tìm cách giảm 0,3 giờ lò/cái. Mô hình cũng chỉ ra **điểm nghẽn thật là giờ thợ rồi giờ lò**, nên đầu tư theo thứ tự: thêm 8 giờ thợ/ngày, sau đó mới tính lò thứ hai.

#### Bài học và hành động

1. Mỗi sáng nhập 3 con số (thợ, lò, bột) vào bảng tính Solver, nhận kế hoạch trong vài giây.
2. Cầu tối đa (300, 60) là **dự báo**, không phải sự thật: dùng dự báo cùng khoảng sai số (file 03, Forecasting) và newsvendor (mục 2.3.3) cho món hạn sử dụng ngắn.
3. Nghiệm LP là khuyến nghị; chị Lan vẫn cần giữ đa dạng menu (khách mong đủ món), nên thêm ràng buộc "mỗi loại ít nhất N cái" và chạy lại (mục 2.10: ràng buộc thực).

### 3.4. Case study SME Việt Nam: Chuỗi cà phê "Hạt Nắng" - chọn giữa mở quán, kiosk thử và thương lượng điều khoản (giả định minh họa)

#### Bối cảnh

Hạt Nắng (giả định) có vốn chủ khả dụng 400 triệu cho dự án mới, chủ muốn đặt cọc mặt bằng ở khu đô thị mới. Đây là bài toán ở mục 2.1.3 (dữ liệu: ba trạng thái cầu 30/50/20%; payoff NPV phương án A, B, C). Chủ đặt ngưỡng "không chấp nhận lỗ quá **150 triệu**" (khoảng 37,5% vốn chủ khả dụng).

#### Phân tích từng bước

| Phương án | EV (triệu) | Lỗ tối đa (triệu) | Qua ngưỡng 150? |
|---|---|---|---|
| A. Mở quán | 305 | -450 | Không |
| B. Kiosk | 138 | -60 | Có |
| C. Không làm | 0 | 0 | Có |
| D. Thử kiosk (khảo sát 80% chính xác), rồi quyết | 213,35 | -445 | Không |

Cách tính D (pilot 40 triệu, mở quán đầy đủ sau tín hiệu mạnh với 10% chi phí trễ; giữ kiosk khi tín hiệu vừa; đóng khi tín hiệu yếu): theo từng trạng thái thật là 638,0 / 78,5 / -86,5 (triệu); EV $=0{,}3\times638+0{,}5\times78{,}5+0{,}2\times(-86{,}5)=213{,}35$. Trường hợp xấu nhất xảy ra khi tín hiệu báo "mạnh" nhưng thực tế cầu yếu: $0{,}9\times(-450)-40=-445$. Mã: chạy mục 2.1.4 mở rộng (đã chạy; seed không cần).

Hai kết luận trái trực giác:
1. **D tệ hơn A về EV** (213 so 305): EVSI chỉ 37,9 triệu < chi phí pilot 40 triệu, nên mua thông tin này không đáng (khớp mục 2.1.3).
2. **A hợp lý nếu chủ trung lập rủi ro**, nhưng vi phạm ngưỡng 150 triệu. Chọn B (EV 138) là phương án bảo thủ duy nhất đạt ngưỡng.

#### Cải tiến: thay đổi cấu trúc quyết định thay vì chỉ chọn

Thương lượng hợp đồng thuê có **điều khoản thoát** (exit clause, hoàn cọc một phần nếu doanh thu sau 6 tháng dưới ngưỡng) làm lỗ tối đa của A giảm từ -450 xuống -250 (giả định). EV mới: $0{,}3\times900+0{,}5\times250+0{,}2\times(-250)=345$; vẫn vượt ngưỡng 150 (lỗ -250) nên cần siết thêm: khoảng lỗ tối đa -150 cần điều khoản thoát hoặc mở theo giai đoạn (nửa diện tích trước). Điều khoản hợp đồng chi tiết xem [9-business-law-and-ethics/01-contract-law.md](../9-business-law-and-ethics/01-contract-law.md).

#### Bài học và hành động

1. Dựa vào EV **và** ngưỡng chịu đựng, không chỉ EV.
2. Tính EVSI **trước** khi thuê khảo sát; chỉ làm khi EVSI > chi phí.
3. Quyết định tốt đôi khi là **thiết kế lại điều khoản** để giảm đuôi xấu (real option).

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình triển khai theo giai đoạn

| Giai đoạn | Việc làm | Công cụ | Thời gian |
|---|---|---|---|
| 1. Chọn 1 quyết định lặp lại, giá trị lớn | Nhập hàng hằng ngày, xếp ca, chia ngân sách quảng cáo | Giấy + Excel | 1 tuần |
| 2. Thu thập tham số | Lợi nhuận biên, hao hụt, năng suất từ POS/hóa đơn điện tử | Excel/Sheets, báo cáo POS | 2-3 tuần |
| 3. Dựng mô hình đơn giản | Solver, newsvendor, EV | Excel Solver, Python | 1-2 tuần |
| 4. Chạy song song và đo | So sánh kế hoạch mô hình với kế hoạch truyền thống | Bảng đối chiếu (mục 2.8) | 4-8 tuần |
| 5. Tự động hóa có giới hạn | Gợi ý tự động + duyệt | Dashboard file 09 | Khi đã ổn định |

### 4.2. Bảng "bài toán SME nào dùng kỹ thuật nào"

| Bài toán | Kỹ thuật | Dữ liệu cần | Mục |
|---|---|---|---|
| Nhập/nướng bao nhiêu (hao hụt nhanh) | Newsvendor + dự báo | Lịch sử bán theo ngày/giờ | 2.3.3 |
| Làm món nào khi thiếu thợ/lò/nguyên liệu | LP | Công thức, thời gian, biên lợi nhuận | 2.2 |
| Có mở thêm quán/ký hợp đồng | Cây quyết định, Monte Carlo, EVPI | NPV, xác suất ước lượng | 2.1, 2.3 |
| Chia ngân sách quảng cáo | LP đơn giản/biên | Kết quả theo kênh | 2.2.5, 2.6 |
| Xếp ca nhân viên | MILP | Nhu cầu theo ngày/giờ, luật lao động | 2.2.6 |
| Đặt giá/khuyến mãi | Giá theo co giãn + A/B | Lịch sử giá/lượng | 2.5, file 08 |
| Chọn tiêu đề/banner | Bandit | Click/chuyển đổi | 2.7 |

### 4.3. Dữ liệu khách hàng và pháp lý

Khi tham số mô hình lấy từ dữ liệu khách hàng (lịch sử mua, số điện thoại), cần tuân thủ luật bảo vệ dữ liệu cá nhân (Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP; cần đối chiếu văn bản hiện hành, xem [07-data-privacy.md](../9-business-law-and-ethics/07-data-privacy.md)). Với tối ưu, thường chỉ cần **dữ liệu tổng hợp** (doanh số theo ngày/món), nên ưu tiên ẩn danh/tổng hợp để giảm rủi ro.

### 4.4. Sai lầm thường gặp của SME (và cách tránh)

| Sai lầm | Cách tránh |
|---|---|
| Dựng mô hình quá lớn so với quy mô | Bắt đầu với 1 quyết định; so chi phí với lợi ích kỳ vọng |
| Tin con số điểm | Luôn xem khoảng và độ nhạy |
| Không có baseline | Ghi quy tắc hiện tại trước khi thay |
| Bỏ qua phản ứng của người làm | Đào tạo, giải thích lý do khuyến nghị, cho phép ghi đè có log |

---

## V. Tools & Templates

### 5.1. Công cụ

| Công cụ | Dùng cho | Giá/giới hạn (tra 12/2026; có thể thay đổi, cần kiểm tra trang chính thức) |
|---|---|---|
| Excel Solver (add-in có sẵn) | LP, MILP cỡ nhỏ | Kèm bản Excel desktop; giới hạn số biến theo phiên bản (cần kiểm tra) |
| Google Sheets (Solver add-on) | LP trên bảng tính | Add-on miễn phí (cần kiểm tra điều kiện hiện hành) |
| Python (numpy, pandas, scipy) | LP (`linprog`), MILP (`milp`), mô phỏng | Miễn phí; đã dùng trong file này (scipy 1.17, numpy 1.26) |
| Power BI Pro | Dashboard khuyến nghị (file 09) | ~14 USD/người/tháng (tổng hợp từ các trang so sánh giá 2026; ví dụ [costbench](https://www.costbench.com/compare/power-bi-vs-tableau/)) |
| Tableau | Trực quan hóa | Creator ~75 USD/người/tháng (gói Standard, tổng hợp 2026; cần kiểm tra) |
| Metabase | Dashboard tự lưu trữ/cloud | Gói Starter ~100 USD/tháng gồm 5 người (tổng hợp 2026; cần kiểm tra) |
| Looker Studio | Dashboard miễn phí | Có gói miễn phí; một nguồn cho biết đổi tên sản phẩm tháng 4/2026, **chưa kiểm chứng** |

### 5.2. Template: phiếu quyết định (1 trang)

```
PHIẾU QUYẾT ĐỊNH
1. Quyết định cần chọn: ...................   Hạn chót: ......
2. Mục tiêu (1 con số): ..................   Đơn vị: ......
3. Phương án (A, B, C...): ...................
4. Ràng buộc cứng: ....................  (tài chính, pháp lý, năng lực)
5. Bất định chính (xác suất): ...............
6. EV từng phương án / lỗ tối đa: ........
7. EVPI / EVSI so với chi phí thu thập thêm: ........
8. Độ nhạy: biến nào đổi thì quyết định đổi? ........
9. Quyết định + người chịu trách nhiệm + ngày xem lại: ........
```

### 5.3. Template Excel Solver cho phối hợp sản phẩm

| Ô | Nội dung |
|---|---|
| B2:B4 | Biến quyết định (số lượng mỗi sản phẩm) |
| C2:C4 | Lợi nhuận/đơn vị |
| B6 | `=SUMPRODUCT(B2:B4, C2:C4)` mục tiêu cần Max |
| Bảng tiêu hao | Mỗi hàng một nguồn lực (thợ, lò, bột) |
| Cột "Đã dùng" | `=SUMPRODUCT(B2:B4, tiêu hao)` so với giới hạn (≤) |
| Solver | Set Objective B6 = Max; Simplex LP; bỏ chọn "Make Unconstrained Variables Non-Negative" nếu cần; sau khi giải chọn "Sensitivity Report" để lấy giá bóng |

(Thao tác Excel mô tả theo hiểu biết chung, chưa chạy thử trong phiên soạn, cần kiểm tra khi dùng.)

### 5.4. Ghi chú về mã không chạy thử

Mọi mã Python trong file (numpy/pandas/scipy) đã chạy với `numpy 1.26`, `scipy 1.17`. Không dùng scikit-learn hay statsmodels. Mã DAX/SQL/Power Query cho dashboard khuyến nghị thuộc file 09 và chưa chạy thử trong phiên soạn.

---

## VI. Bài tập thực hành

### Bài 1. EV và EVPI

Phương án A có payoff (200; 50; -100) và B (100; 60; 0) cho ba trạng thái xác suất (0,4; 0,4; 0,2). a) Tính EV hai phương án; b) tính EVPI.

**Đáp án:** a) EV(A) $=0{,}4\times200+0{,}4\times50+0{,}2\times(-100)=80$; EV(B) $=40+24+0=64$ → chọn A. b) Biết trước: trạng thái 1 chọn A (200), 2 chọn B (60), 3 chọn B (0): $0{,}4\times200+0{,}4\times60+0=104$. EVPI $=104-80=24$.

### Bài 2. LP và giá bóng

Tối đa $3x+2y$ với $x+y\le4$, $x+3y\le9$, $x\le3$, $x,y\ge0$. a) Tìm nghiệm; b) cho biết ràng buộc nào chặt và giá bóng.

**Đáp án:** a) $(x,y)=(3,1)$, giá trị 11 (kiểm tra: $3+1=4$, $3+3=6\le9$). b) Chặt: $x+y\le4$ (giá bóng 2) và $x\le3$ (giá bóng 1); $x+3y\le9$ còn dư 3 (giá bóng 0). Giải bằng `linprog` cho đúng các giá trị này.

### Bài 3. Newsvendor

Bán 25 nghìn, vốn 10 nghìn, bánh thừa bỏ; cầu chuẩn trung bình 100, độ lệch 20. a) Tỷ lệ tới hạn; b) số bánh nên làm.

**Đáp án:** $C_u=15$, $C_o=10$; tỷ lệ tới hạn $=15/25=0{,}6$; $z=0{,}2533$; $Q^*=100+0{,}2533\times20\approx105{,}07$, làm 105 cái.

### Bài 4. Lợi suất biên

Kênh có $R(x)=200(1-e^{-x/50})$. Tính lợi suất biên tại $x=50$ và $x=100$ (triệu).

**Đáp án:** $R'(x)=(200/50)e^{-x/50}=4e^{-x/50}$; tại 50: $4e^{-1}\approx1{,}4715$; tại 100: $4e^{-2}\approx0{,}5413$. Chuyển ngân sách từ kênh có lợi suất biên thấp sang cao đến khi bằng nhau.

### Bài 5. Giá tối ưu

Chi phí biên 20.000 đ, co giãn -2,5. Giá tối ưu? Vì sao không nên áp dụng nếu bạn chỉ bán ở 38.000 đến 42.000?

**Đáp án:** $p^*=20.000\times(-2{,}5)/(1-2{,}5)=33.333$ đ, thấp hơn dải đã quan sát; ngoại suy ra ngoài dải nên thử bằng A/B (file 08) và giới hạn thay đổi trong ±10-15% mỗi lần.

### Bài 6. Mini case (tự luận)

Công ty giao hàng có mô hình tối ưu tuyến nhưng tài xế phản đối tuyến đề xuất. Nêu 3 hành động theo mục 2.9 và 3.1.

**Đáp án gợi ý:** (1) giải thích lý do từng tuyến, cho phép ghi đè có log; (2) chạy thử trước/sau trên nhóm nhỏ, đo dặm/giờ; (3) thu thập ràng buộc thực mà mô hình bỏ sót (khung giờ khách, đường cấm) rồi cập nhật mô hình.

---

## PHỤ LỤC: CHECKLIST PHÂN TÍCH ĐỀ XUẤT TỔNG HỢP

### Checklist trước khi dựng mô hình

- □ Đã nêu rõ quyết định cần chọn, hạn chót, người chịu trách nhiệm
- □ Đã chốt **một** mục tiêu đo được (lợi nhuận, dòng tiền...)
- □ Đã liệt kê biến quyết định và ràng buộc cứng (tài chính, pháp lý, năng lực)
- □ Có baseline (quy tắc hiện tại) để so sánh
- □ Tham số lấy từ dữ liệu đáng tin; biết khoảng sai số

### Checklist khi giải và đánh giá

- □ Giải LP/MILP; kiểm tra nghiệm bằng tay (ràng buộc chặt, đơn vị)
- □ Xem giá bóng và khoảng hiệu lực
- □ Chạy độ nhạy/tornado, tìm biến quyết định nhất
- □ Mô phỏng Monte Carlo với tương quan hợp lý khi đánh giá rủi ro
- □ Tính EV, lỗ tối đa, EVPI/EVSI trước khi mua thông tin
- □ Không ngoại suy ngoài dải dữ liệu; giữ đệm an toàn

### Checklist khi vận hành

- □ Mức tự động phù hợp (0-3); có ngưỡng an toàn, kill switch, log
- □ Giám sát độ lệch mô hình và đánh giá trên tập quyết định thực thi (tránh winner's curse)
- □ Đo giá trị tăng thêm vs baseline và tỷ lệ tuân thủ
- □ Dữ liệu cá nhân xử lý theo luật hiện hành (cần đối chiếu)

### Bảng công thức tổng hợp

| Nội dung | Công thức | Ghi chú |
|---|---|---|
| Giá trị kỳ vọng | $EV(a)=\sum_s P(s)\,\text{Payoff}(a,s)$ | Tổng xác suất = 1 |
| EVPI | $\sum_s P(s)\max_a \text{Payoff}(a,s)-\max_a EV(a)$ | Trần chi phí thông tin |
| LP chuẩn | $\max\ \mathbf{c}^{\top}\mathbf{x}$, $A\mathbf{x}\le\mathbf{b}$, $\mathbf{x}\ge0$ | Giá bóng = $\partial$ mục tiêu/$\partial b$ |
| Newsvendor | $P(D\le Q^*)=\dfrac{C_u}{C_u+C_o}$ | $C_u$: mất khi thiếu; $C_o$: mất khi thừa |
| Giá tối ưu (co giãn không đổi) | $p^*=c\,\dfrac{e}{1+e}$ | $e<-1$ |
| Đường phản hồi bão hòa | $R(x)=a\,(1-e^{-x/k})$; $R'(x)=\dfrac{a}{k}e^{-x/k}$ | Cân bằng biên |
| Hòa vốn khuyến mãi | Lợi nhuận mới $=(p(1-d)-c)\,q_{mới}$ so với $(p-c)\,q$ | Cần co giãn đủ lớn |
| Thompson sampling | Chọn $\arg\max_i\ \theta_i$, $\theta_i\sim\text{Beta}(1+s_i,1+f_i)$ | Bandit |
| Xác suất lỗ | $P(NPV<0)\approx \frac{\#\{NPV<0\}}{N}$ | Monte Carlo |

---

*Tài liệu tham khảo: Dantzig (1947) về simplex; Raiffa & Schlaifer, Applied Statistical Decision Theory (1961); Howard, "Decision Analysis: Practice and Promise" (1988); Metropolis & Ulam (1949), The Monte Carlo Method; Thompson (1933) và Robbins (1952) về bandit; Arrow, Harris & Marschak (1951) về tồn kho; INFORMS, UPS ORION (informs.org); NPR (3/11/2021) và Zillow Group Form 10-K FY2021 (sec.gov) về Zillow Offers; Chopra & Meindl, Supply Chain Management; scipy.optimize (linprog, milp) documentation; bảng giá công cụ tổng hợp 12/2026 (costbench.com) - cần kiểm tra trang chính thức.*
