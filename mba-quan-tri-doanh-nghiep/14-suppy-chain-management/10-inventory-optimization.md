# 10. Tối ưu Tồn kho (Inventory Optimization)

> **Mục tiêu**: Đi tiếp từ EOQ/ROP cơ bản sang bài toán thực tế: hàng nghìn mã, cầu và thời gian giao hàng cùng biến động, nhiều cấp kho, hàng bán chậm. Sau bài này bạn biết phân nhóm ABC-XYZ, tính tồn kho an toàn đúng đơn vị, phân biệt *cycle service level* với *fill rate*, chọn chính sách đặt hàng, và ra quyết định trên từng nhóm hàng cho SME Việt Nam.

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist và bảng công thức tổng hợp

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề mà "tối ưu tồn kho" giải quyết

Bài [04. Quản trị Tồn kho](../6-operations-management/04-inventory-management.md) đã trình bày chi phí tồn kho, EOQ, điểm đặt hàng lại (ROP), tồn kho an toàn dạng cơ bản, ABC, JIT và mô hình người bán báo. Bài này **không lặp lại**, mà trả lời các câu hỏi phát sinh khi áp dụng vào thực tế:

| Câu hỏi thực tế | Công cụ trong bài |
|---|---|
| Có 3.000 mã hàng, mỗi mã nên quản khác nhau thế nào? | ABC-XYZ, phân loại cầu rời rạc (2.1, 2.6) |
| Nhà cung cấp giao lúc 7 ngày, lúc 15 ngày, cần giữ bao nhiêu? | Tồn kho an toàn khi cầu và lead time cùng biến động (2.2) |
| "Mức phục vụ 95%" nghĩa là 95% cái gì? | Cycle service level vs fill rate (2.3) |
| Đặt lô cố định hay đặt bù đến mức trần? Xem hàng ngày hay hàng tuần? | (s,Q), (s,S), (R,S), (R,s,S) (2.4) |
| Nên để hàng ở kho tổng hay ở cửa hàng? | Tồn kho nhiều tầng, MEIO (2.5) |
| Hàng ba tháng mới bán một cái thì dự báo kiểu gì? | Croston/SBA, Poisson, chính sách (S-1,S) (2.6) |

**Tại sao đáng làm?** Tồn kho là tiền mặt đang nằm trên kệ. Giảm tồn kho giải phóng tiền **một lần**, còn lợi ích **hằng năm** là phần chi phí giữ hàng tiết kiệm được (vốn, mặt bằng, bảo hiểm, hư hỏng, lỗi thời). Phân biệt hai con số này để tránh báo cáo phóng đại. Liên hệ với vốn lưu động và chu kỳ tiền mặt: [06. Working Capital](../3-financial-management/06-working-capital-management.md).

### 1.2. Bốn loại tồn kho theo chức năng

Muốn giảm tồn kho, trước hết phải biết nó tồn tại **vì lý do gì**, vì mỗi loại có đòn bẩy giảm khác nhau.

```
Tổng tồn kho ≈ Tồn chu kỳ + Tồn an toàn + Tồn trên đường + Tồn đón trước (+ Hàng chết)
                (do đặt      (do bất      (do thời gian      (do mùa vụ,        (do sai
                 theo lô)     định)        vận chuyển)        khuyến mãi)        lầm cũ)
```

| Loại | Công thức gần đúng | Đòn bẩy giảm |
|---|---|---|
| Chu kỳ (cycle stock) | $Q/2$ | Giảm chi phí đặt hàng, gom đơn thông minh, đặt nhiều lần hơn |
| An toàn (safety stock) | $k\,\sigma_{L}$ | Dự báo tốt hơn, lead time ngắn và ổn định, gộp kho |
| Trên đường (pipeline) | $d \times L$ | Rút ngắn vận chuyển (chỉ tính nếu doanh nghiệp đã sở hữu hàng trên đường) |
| Đón trước (anticipation) | Theo kế hoạch mùa vụ | S&OP, đàm phán giao hàng theo đợt |
| Hàng chậm / chết | Không có công thức | Xử lý dứt điểm, ngăn phát sinh (2.6) |

### 1.3. Dòng lịch sử ngắn

| Năm | Ai | Đóng góp |
|---|---|---|
| 1913 | Ford W. Harris | EOQ (xem bài 04) |
| 1951 | Arrow, Harris, Marschak | Phân tích chính sách tồn kho khi cầu ngẫu nhiên |
| 1960 | Herbert Scarf | Chứng minh chính sách $(s,S)$ tối ưu trong các giả định nhất định |
| 1960 | Andrew Clark và Herbert Scarf (*Management Science*) | Nền tảng tồn kho nhiều tầng (khái niệm echelon stock) |
| 1972 | J. D. Croston | Dự báo cầu rời rạc: tách "khi nào có đơn" và "đơn lớn bao nhiêu" |
| 2000 | Graves và Willems (*M&SOM*) | Mô hình "guaranteed service" để đặt tồn kho an toàn chiến lược trên mạng nhiều cấp |
| 2005 | Syntetos, Boylan, Croston (*JORS*) | Ma trận phân loại cầu theo ADI và CV² |

**Bài học lịch sử**: phần lớn công thức ra đời cho các giả định khá "sạch" (cầu độc lập, ổn định, phân phối biết trước). Giá trị của người quản lý là biết **khi nào giả định vỡ**.

### 1.4. Những hiểu lầm phổ biến (đọc trước)

| Hiểu lầm | Thực tế |
|---|---|
| "Mức phục vụ 95% = 95% nhu cầu được đáp ứng" | 95% *cycle service* là xác suất **không hết hàng trong một chu kỳ đặt hàng**; fill rate thường cao hơn nhiều (2.3) |
| "Lấy độ lệch chuẩn doanh số làm σ" | Đúng hơn là độ lệch **sai số dự báo**; hàng có mùa vụ mà dự báo đúng mùa thì σ sai số nhỏ hơn σ doanh số (2.2.4) |
| "σ ngày nhân với L" | Phải nhân $\sqrt{L}$, và đơn vị thời gian của $d, \sigma_d, L, \sigma_L$ phải giống nhau |
| "Kiểm tra định kỳ vẫn dùng L" | Thời gian cần bảo vệ là $R + L$ |
| "Áp cùng một Z cho mọi mã" | Mức phục vụ nên theo lợi nhuận, khả năng thay thế, chi phí thiếu |
| "Hàng bán chậm cũng dùng phân phối chuẩn" | Cầu rời rạc thì phân phối chuẩn sai nhiều (2.6) |
| "Tồn kho ít là tốt" | Tối ưu là đánh đổi; giảm quá mức làm mất doanh thu và khách |

### 1.5. Thuật ngữ cần nhớ

- **Vị thế tồn kho (inventory position)** = tồn thực tế + hàng đã đặt chưa về − hàng khách đặt đang nợ. **Quyết định đặt hàng phải dựa trên vị thế**, không phải tồn trên kệ, nếu không sẽ đặt trùng (một nguồn gây [hiệu ứng roi da](09-bullwhip-effect.md)).
- **Lead time** = từ lúc quyết định đặt đến lúc hàng **bán được** (gồm duyệt đơn, sản xuất, vận chuyển, nhận, kiểm, cất).
- **Cycle service level (CSL, loại 1)** và **fill rate (β, loại 2)**: xem 2.3.

---

## II. Chi tiết từng thành phần

### 2.1. Phân nhóm ABC-XYZ: mỗi nhóm một chính sách

#### 2.1.1. Tại sao ABC chưa đủ?

ABC (bài 04, mục 1.5) xếp theo **giá trị tiêu thụ**: nói cho biết mã nào đáng chú ý, nhưng không nói mã đó **dễ đoán hay khó đoán**. Hai mã cùng nhóm A, một bán đều 400 cái/tuần, một lúc 650 lúc 1.500, cần chính sách khác nhau.

XYZ xếp theo **độ biến động** bằng hệ số biến thiên:

$$CV = \frac{\sigma}{\bar d}$$

Ngưỡng thường dùng (quy ước, **không phải chuẩn khoa học**, hãy tự hiệu chỉnh): X: $CV \le 0{,}5$; Y: $0{,}5 < CV \le 1{,}0$; Z: $CV > 1{,}0$. Một số doanh nghiệp đặt X ≤ 0,25 nếu dữ liệu rất ổn.

**Lưu ý kỹ thuật**: hàng mùa vụ (bánh trung thu, quạt mùa hè) sẽ có CV cao chỉ vì mùa vụ, không phải vì khó đoán. Nên tính CV của **sai số dự báo** sau khi loại mùa vụ.

#### 2.1.2. Ví dụ tính bằng Python (giả định minh họa)

Một nhà phân phối thiết bị điện có doanh số 12 tháng của 6 mã (đơn vị: cái/tháng):

| Mã | Giá vốn (đ) | Doanh số TB/tháng | Giá trị năm (triệu) | % | Lũy kế | ABC | CV | XYZ |
|---|---|---|---|---|---|---|---|---|
| SP2 đèn LED 9W | 38.000 | 1.000 | 456,0 | 46,3 | 46,3 | A | 0,27 | X |
| SP1 dây điện | 52.000 | 409,2 | 255,3 | 25,9 | 72,2 | A | 0,03 | X |
| SP3 ổ cắm đôi | 45.000 | 260 | 140,4 | 14,3 | 86,5 | B | 0,05 | X |
| SP4 quạt hút | 320.000 | 27 | 103,7 | 10,5 | 97,0 | C | 0,86 | Y |
| SP5 băng keo | 6.000 | 304,2 | 21,9 | 2,2 | 99,2 | C | 0,03 | X |
| SP6 CB 3 pha đặc chủng | 850.000 | 0,8 | 7,7 | 0,8 | 100,0 | C | 2,14 | Z |

(Ngưỡng ABC: A đến 80% giá trị lũy kế, B đến 95%, C còn lại. Với danh mục chỉ 6 mã, tỷ lệ nhảy bậc lớn nên chỉ mang tính minh họa.)

#### 2.1.3. Ma trận chính sách 3×3

| | X (ổn định) | Y (dao động) | Z (thất thường) |
|---|---|---|---|
| **A** | (s,Q) theo dõi liên tục, CSL cao, giao nhiều lần | Dự báo có người duyệt, tính SS theo sai số, rà soát tuần | Xem từng đơn; đặt theo đơn khách, đặt cọc, thỏa thuận tồn tại nhà cung cấp |
| **B** | Tự động đặt, rà soát 2 tuần | (R,S) định kỳ, SS vừa | Giữ ít, ưu tiên gộp kho |
| **C** | Đặt lô lớn, rà soát tháng, dùng hai thùng (two-bin) | Định kỳ, SS thô | Cân nhắc **không tồn** (đặt theo đơn); riêng hàng tới hạn dừng máy thì giữ (S-1,S) |

**Điều chỉnh bắt buộc**: thêm cờ "tới hạn" (thiếu là dừng dây chuyền hoặc mất khách lớn), "dễ hỏng/hết hạn", "không có nguồn thay thế". Cờ này thắng vị trí ABC-XYZ. Ví dụ SP6 nằm ô CZ nhưng nếu là phụ tùng khiến khách công nghiệp ngừng máy thì vẫn giữ 1-2 cái.

### 2.2. Tồn kho an toàn khi cả cầu và lead time biến động

#### 2.2.1. Logic công thức (không học thuộc)

Cầu trong thời gian chờ $X = d_1 + d_2 + \dots + d_L$, trong đó **số ngày $L$ cũng ngẫu nhiên**. Phương sai của tổng ngẫu nhiên tách thành hai nguồn (khi cầu các ngày độc lập và độc lập với L):

$$\sigma_{L}^{2} = \underbrace{\bar L\,\sigma_d^{2}}_{\text{cầu dao động trong thời gian chờ}} + \underbrace{\bar d^{2}\,\sigma_L^{2}}_{\text{thời gian chờ dao động}}$$

Ý nghĩa: số thứ nhất là "mỗi ngày bán lệch bao nhiêu, cộng dồn qua L ngày"; số thứ hai là "nếu hàng về trễ 1 ngày thì mất đúng 1 ngày bán trung bình". Khi đó:

$$SS = k\,\sigma_{L}, \qquad ROP = \bar d\,\bar L + SS$$

#### 2.2.2. Ví dụ từng bước (giả định minh họa, đã chạy Python)

Đèn LED: $\bar d = 40$ cái/ngày, $\sigma_d = 12$, $\bar L = 10$ ngày, $\sigma_L = 3$ ngày.

1. Thành phần cầu: $10 \times 12^2 = 1.440$.
2. Thành phần lead time: $40^2 \times 3^2 = 14.400$.
3. $\sigma_L = \sqrt{15.840} \approx 125{,}9$.
4. CSL 95% ($k = 1{,}645$): $SS \approx 207$; $ROP = 400 + 207 = 607$. CSL 98% ($k=2{,}054$): $SS \approx 258$.

Nếu chỉ tính biến động cầu, $SS$ chỉ còn khoảng 62, tức thiếu hơn 2/3 mức cần thiết. Thành phần lead time chiếm 91% phương sai.

#### 2.2.3. Đòn bẩy nào giảm SS mạnh nhất?

| Kịch bản (CSL 95%) | $\sigma_{L}$ | SS |
|---|---|---|
| Hiện tại ($\sigma_d=12, L=10, \sigma_L=3$) | 125,9 | 207 |
| Dự báo tốt hơn: $\sigma_d$ giảm nửa | 121,5 | 200 |
| Lead time trung bình giảm 10 → 5 | 123,0 | 202 |
| Nhà cung cấp giao đúng hẹn: $\sigma_L$ 3 → 1 | 55,1 | **91** |

**Diễn giải**: trong trường hợp này đầu tư vào dự báo gần như vô ích, còn đàm phán **độ tin cậy giao hàng** (xem [05. SRM](05-supplier-relationship-management.md)) giảm SS hơn một nửa. Ở mã khác, nơi $\sigma_L$ nhỏ, thứ tự có thể đảo ngược. **Hãy tính trước khi chọn việc cải tiến.**

#### 2.2.4. Bốn chỗ công thức hay sai

**(a) σ phải là sai số dự báo.** Nếu dự báo đã nắm được xu hướng và mùa vụ, phần "bất ngờ" mới cần đệm. Dùng $RMSE$ của sai số (forecast − thực tế) theo cùng đơn vị thời gian. Quy trình dự báo: [04. Demand Planning](04-demand-planning-and-forecasting.md).

**(b) Cầu tự tương quan.** Nếu hôm nay bán nhiều thì mai cũng dễ bán nhiều, phương sai cộng dồn lớn hơn $L\sigma_d^2$. Ví dụ với hệ số tự tương quan AR(1) $\rho = 0{,}3$, phần phương sai do cầu lớn gấp 1,73 lần. Với riêng biến động cầu, SS tăng từ 62 lên 82; khi cộng cả lead time, SS từ 207 lên 214.

**(c) Lead time hai đỉnh.** Giả sử 5/6 số đơn về sau 8 ngày, 1/6 về sau 20 ngày (trễ tàu). Trung bình vẫn 10 ngày, nhưng phân phối không còn hình chuông. Mô phỏng 400.000 lần cho thấy:

| Cách đặt ROP | ROP | Xác suất đủ hàng thực tế |
|---|---|---|
| Công thức chuẩn, mục tiêu 95% | 701 | khoảng 83,8% |
| Phân vị 95% từ mô phỏng | 828 | 95% |

**Công thức chuẩn hứa 95% nhưng chỉ đạt khoảng 84%.** Khi dữ liệu lead time lệch hoặc hai đỉnh, dùng **phân vị thực nghiệm / mô phỏng** (bootstrapping từ lịch sử), hoặc xử lý nguyên nhân trễ.

**(d) Tương quan giữa cầu và lead time.** Cao điểm Tết vừa làm cầu tăng vừa làm giao hàng chậm. Công thức độc lập sẽ đánh giá thấp rủi ro; nên tính riêng tham số cho mùa cao điểm.

#### 2.2.5. Mã mô phỏng (chạy được)

```python
import numpy as np
rng = np.random.default_rng(1); N = 400_000
L = rng.choice([8, 20], N, p=[5/6, 1/6])          # lead time hai đỉnh (ngày)
X = rng.normal(40 * L, 12 * np.sqrt(L))            # cầu trong lead time
rop_cthuc = X.mean() + 1.645 * X.std()
print(rop_cthuc, (X <= rop_cthuc).mean())          # ~701, ~0.84
print(np.quantile(X, 0.95))                        # ~828
```

### 2.3. Cycle service level và fill rate

#### 2.3.1. Hai câu hỏi khác nhau

- **CSL**: "Bao nhiêu phần trăm số **chu kỳ** đặt hàng không bị hết hàng?" Không quan tâm thiếu 1 cái hay 1.000 cái.
- **Fill rate (β)**: "Bao nhiêu phần trăm **số lượng khách cần** được giao ngay từ tồn kho?" Đây là thứ khách hàng cảm nhận.

Số lượng thiếu kỳ vọng mỗi chu kỳ (với cầu trong lead time xấp xỉ chuẩn):

$$ESC = \sigma_{L}\,G(k), \qquad G(k) = \phi(k) - k\,[1-\Phi(k)]$$

$$\beta \approx 1 - \frac{ESC}{Q}$$

$G(k)$ là "hàm mất mát chuẩn". $\phi$ là mật độ, $\Phi$ là hàm phân phối tích lũy chuẩn. Công thức $\beta$ này giả định thiếu hàng được **nợ lại** (backorder) và thiếu nhỏ so với $Q$. Nếu mất đơn (lost sales), dùng gần đúng $\beta \approx Q/(Q+ESC)$.

| $k$ | 0 | 0,5 | 1,0 | 1,28 | 1,645 | 2,0 | 2,33 |
|---|---|---|---|---|---|---|---|
| $G(k)$ | 0,3989 | 0,1978 | 0,0833 | 0,0475 | 0,0209 | 0,0085 | 0,0034 |

#### 2.3.2. Cùng CSL, fill rate phụ thuộc cỡ lô

Với $\sigma_{L} = 150$ và CSL 95% ($k=1{,}645$, $SS \approx 247$):

| Cỡ lô Q | Fill rate khi CSL 95% | SS cần để đạt fill rate 99% | CSL tương ứng khi đó |
|---|---|---|---|
| 200 | 98,4% | 274 | 96,6% |
| 500 | 99,4% | 216 | 92,5% |
| 1.000 | 99,7% | 167 | 86,7% |
| 3.000 | 99,9% | 74 | 68,9% |

**Vì sao?** Lô lớn nghĩa là ít chu kỳ đặt hàng mỗi năm, ít "cơ hội hết hàng" và lượng thiếu chia cho một lô to. Cho nên **đặt mục tiêu CSL đồng loạt 95% cho mọi mã** dẫn đến thừa hàng ở mã lô lớn và thiếu ở mã lô nhỏ. Nếu mục tiêu kinh doanh là "khách mua được hàng", đặt mục tiêu theo **fill rate**.

#### 2.3.3. Chọn mức phục vụ theo tiền, không theo cảm giác

Khi thiếu hàng có chi phí phạt $B$ mỗi đơn vị (mất lãi, phạt hợp đồng, mất khách) và khách chờ (backorder), một gần đúng quen dùng với lô cố định $Q$:

$$CSL^* \approx 1 - \frac{H\,Q}{B\,D}$$

với $H$ là chi phí giữ một đơn vị một năm, $D$ là cầu năm. Ví dụ $H=25.000$đ, $Q=600$, $B=30.000$đ, $D=14.600$: $CSL^* \approx 96{,}6\%$ ($k \approx 1{,}82$). Nếu $B$ khó ước, hãy chạy vài kịch bản $B$ và xem mức phục vụ đổi bao nhiêu. Với hàng một lần đặt (mùa vụ), dùng tỷ số tới hạn của newsvendor ở bài 04.

#### 2.3.4. Lỗi hay gặp khi đo

- Đo fill rate theo **số dòng đơn** hay theo **số lượng** hay theo **đơn hàng trọn vẹn** cho ra ba con số khác nhau. Ghi rõ định nghĩa; KPI chuỗi như OTIF, perfect order: [12. Đo lường hiệu quả và S&OP](12-performance-measurement-and-sop.md).
- Cửa hàng bán lẻ không ghi nhận "khách hỏi mà không có" sẽ thấy fill rate đẹp giả. Ghi lại **cầu bị mất**, nếu không lịch sử doanh số (đã bị chặn bởi hết hàng) sẽ kéo dự báo xuống theo.

### 2.4. Chính sách đặt hàng: (s,Q), (R,Q), (s,S), (R,S), (R,s,S)

Ký hiệu: $s$ = điểm đặt hàng, $S$ = mức trần, $Q$ = lô cố định, $R$ = chu kỳ rà soát.

| Chính sách | Khi nào đặt | Đặt bao nhiêu | Hợp với |
|---|---|---|---|
| (s,Q) | Ngay khi vị thế ≤ s | Bội số của Q | Hàng bán đều, nhà cung cấp bán theo thùng/pallet |
| (s,S) | Ngay khi vị thế ≤ s | Bù đến S | Đơn hàng lẻ lớn làm tồn tụt sâu dưới s ("undershoot") |
| (R,Q) | Mỗi R kỳ, nếu ≤ s | Bội số Q | Nhà cung cấp giao theo lịch cố định |
| (R,S) | Mỗi R kỳ | Bù đến S | Nhiều mã chung một nhà cung cấp, gom chuyến |
| (R,s,S) | Mỗi R kỳ, nếu ≤ s | Bù đến S | Linh hoạt nhất, khó tính tham số hơn |

**Tại sao có (s,S)?** Scarf (1960) chứng minh rằng khi có chi phí đặt hàng cố định, chính sách dạng $(s,S)$ tối ưu trong các điều kiện nhất định (nhiều kỳ, chi phí lồi, thiếu hàng được nợ). Trực giác: chỉ đáng trả chi phí đặt khi tồn đã thấp hơn $s$, và khi đã trả thì bù đến $S$. Thực tế, tính $s,S$ tối ưu phức tạp, nên doanh nghiệp thường lấy $s = ROP$, $S = s + Q_{EOQ}$.

**Công thức cho (R,S)**: thời gian bảo vệ là $R + L$:

$$S = \bar d\,(R+L) + k\,\sigma_d\sqrt{R+L} \quad (\text{khi } \sigma_L \approx 0)$$

#### 2.4.1. Mô phỏng so sánh (giả định minh họa)

Cầu rời: 30% ngày có đơn lớn (Poisson 20), còn lại Poisson 3; trung bình 8,1/ngày; $L=4$ ngày; 200.000 ngày mô phỏng, thiếu hàng được nợ lại:

| Chính sách | Tồn TB (cái) | Fill rate | Số lần đặt/năm |
|---|---|---|---|
| (s=50, Q=80) rà soát hàng ngày | 58 | 98,4% | 37 |
| (s=50, S=130) rà soát hàng ngày | 62 | 98,5% | 34 |
| (s=50, Q=80) rà soát **mỗi 7 ngày** | 37 | **82,4%** | 36 |
| (s=90, S=170) rà soát mỗi 7 ngày | 87 | 98,1% | 26 |

**Bài học**: (1) Chuyển sang rà soát tuần mà **giữ nguyên điểm đặt hàng** làm fill rate sụp từ 98% xuống 82%. (2) Muốn giữ 98% với rà soát tuần phải tăng tồn TB khoảng 50%. (3) (s,S) đặt ít lần hơn (s,Q) một chút, đổi lại tồn cao hơn một chút. Rà soát thường xuyên có chi phí (công, hệ thống), hãy đem so với chi phí giữ hàng tăng thêm.

#### 2.4.2. Gom đơn nhiều mã

Khi một chuyến xe chở nhiều mã, đặt riêng từng mã làm tốn cước. Cách đơn giản: chung lịch (R,S) cho cả nhà cung cấp, rồi kiểm tra đủ tải/đủ MOQ; nếu thiếu, ưu tiên bù thêm mã có **số ngày tồn thấp nhất**. Cước và tải trọng: [03. Logistics](03-logistics-and-distribution.md).

### 2.5. Tồn kho nhiều tầng (Multi-Echelon Inventory Optimization)

#### 2.5.1. Vấn đề

Nhiều doanh nghiệp tính SS **độc lập** cho từng cửa hàng, rồi kho tổng cũng tự tính SS của mình. Kết quả: đệm chồng đệm cho cùng một rủi ro, còn chỗ cần thì thiếu. Tối ưu nhiều tầng hỏi: **đặt đệm ở đâu trong mạng** để đạt mức phục vụ với tổng chi phí thấp nhất?

Hai khái niệm:

- **Echelon stock** (Clark-Scarf): tồn của một cấp = tồn tại đó + tất cả hàng phía hạ nguồn chưa bán. Kho tổng nên ra quyết định dựa trên echelon stock thay vì chỉ kho mình.
- **Guaranteed service** (Graves-Willems): mỗi cấp cam kết "thời gian phục vụ" cho cấp dưới. Cấp nào cam kết giao ngay (thời gian phục vụ 0) thì phải giữ đệm; cấp nào cam kết giao sau $T$ ngày thì không cần giữ đệm cho $T$ ngày đó.

```
Nhà cung cấp --(10 ngày)--> Kho tổng (DC) --(2 ngày)--> 4 cửa hàng --> Khách
                               ▲ có đệm hay không?          ▲ có đệm
```

#### 2.5.2. Ví dụ 2 phương án (giả định minh họa, đã chạy Python)

4 cửa hàng, mỗi cửa hàng cầu 20 cái/ngày, $\sigma_d = 8$, độc lập; CSL 95%; giá vốn 150.000đ; chi phí giữ 25%/năm.

- **Phương án A** (DC chỉ chuyển tiếp, không đệm): mỗi cửa hàng phải bảo vệ $10+2 = 12$ ngày: $SS = 4 \times 1{,}645 \times 8 \times \sqrt{12} \approx 182$ cái, chi phí giữ ≈ 6,84 triệu/năm.
- **Phương án B** (DC giữ đệm, cam kết giao ngay): DC bảo vệ 10 ngày cho cầu gộp: $1{,}645 \times 8 \times \sqrt{4 \times 10} \approx 83$; mỗi cửa hàng chỉ bảo vệ 2 ngày: tổng $4 \times 1{,}645 \times 8 \times \sqrt{2} \approx 74$. Tổng ≈ 158 cái, ≈ 5,91 triệu/năm.

B tiết kiệm khoảng 13,5% tồn kho đệm. **Nguồn lợi là gộp rủi ro** ở DC (biến động 4 cửa hàng bù trừ nhau), xem bài 04 mục 2.7. Nếu cầu các cửa hàng **tương quan cao** (cùng tăng dịp lễ) thì lợi ích giảm mạnh; nếu DC quản lý kém, giao trễ, thì B còn tệ hơn A.

#### 2.5.3. Khi nào cần phần mềm MEIO?

- Ít nhất 2 cấp, nhiều mã, nhiều điểm, và dữ liệu lead time tin cậy.
- SME nhỏ: thay vì mua phần mềm, hãy chọn nguyên tắc đơn giản, ví dụ "A-X: đệm ở cửa hàng; A-Z và C: đệm ở DC, chuyển khi cần".
- Phê bình: mô hình guaranteed service giả định cầu trong khung thời gian bị chặn trên và có "biện pháp bất thường" khi vượt chặn; thực tế cần kiểm tra bằng mô phỏng. Công cụ "hộp đen" mà planner không hiểu thì dễ bị ghi đè hoặc bỏ xó.

### 2.6. Hàng chậm, cầu rời rạc và hàng tồn đọng

#### 2.6.1. Phân loại cầu theo ADI và CV²

- $ADI$ (khoảng cách trung bình giữa các kỳ có cầu) = số kỳ / số kỳ có cầu.
- $CV^2$ = bình phương hệ số biến thiên **của cỡ đơn khác 0**.

| | CV² < 0,49 | CV² ≥ 0,49 |
|---|---|---|
| **ADI < 1,32** | Smooth (đều) | Erratic (cỡ dao động) |
| **ADI ≥ 1,32** | Intermittent (ngắt quãng) | Lumpy (ngắt quãng và cỡ dao động) |

Ngưỡng 1,32 và 0,49 từ Syntetos-Boylan-Croston (2005), được kiểm chứng trên khoảng 3.000 chuỗi dữ liệu ngành ô tô; là quy ước hữu ích, không phải định luật.

#### 2.6.2. Croston và hiệu chỉnh SBA

Trung bình trượt hay làm trơn mũ thông thường bị kéo xuống sau nhiều tháng số 0 rồi vọt lên sau một đơn. Croston (1972) làm trơn **riêng** cỡ đơn $z$ và khoảng cách $p$, dự báo mỗi kỳ $= z/p$. Ước lượng này có **thiên lệch dương**; hiệu chỉnh Syntetos-Boylan (SBA):

$$\hat y_{SBA} = \left(1 - \frac{\alpha}{2}\right)\frac{\hat z}{\hat p}$$

Ví dụ 24 tháng, có cầu ở 5 tháng (3, 5, 1, 4, 2), $\alpha = 0{,}1$: Croston ≈ 0,87 cái/tháng, SBA ≈ 0,82, trung bình thực 0,63. Con số Croston cao hơn trung bình là do khởi tạo từ khoảng cách đầu ngắn, không cập nhật trong đoạn số 0 ở cuối chuỗi, và do thiên lệch; **luôn backtest** so với cách đơn giản (trung bình) trước khi tin. Lịch sử quá ngắn thì không mô hình nào cứu được.

#### 2.6.3. Chính sách (S-1,S) cho phụ tùng chậm

Với cầu ít và lẻ, dùng Poisson: xuất 1 thì đặt bù 1. Cầu trong lead time có trung bình $\lambda$; fill rate = $P(\text{cầu trong LT} \le S-1)$.

Phụ tùng trên, $\lambda = 0{,}625 \times 3 = 1{,}875$ (lead time 3 tháng):

| S (tồn + đang đặt) | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Fill rate | 15% | 44% | 71% | 88% | 96% | 99% |

Muốn phục vụ khoảng 95% cần $S = 5$, so với trung bình cầu 1,9. Chính vì thế hàng chậm "đắt" để giữ. Nếu giá cao, hãy xét phương án: đặt theo đơn, thỏa thuận hàng ký gửi, gộp một kho cho nhiều chi nhánh.

#### 2.6.4. Hàng tồn đọng (excess & obsolete)

Quy trình hằng tháng:

1. Gắn tuổi tồn (0-90, 91-180, 181-365, >365 ngày) và **số ngày tồn kho** = tồn / cầu bình quân ngày.
2. Gắn cờ: hết mốt, sắp hết hạn, có bản thay thế.
3. Quyết định **bán ngay** hay **giữ**: so sánh $R_{now}$ với $PV = (R_{future} - C_{hold})/(1+r)$. **Giá vốn đã bỏ ra là chi phí chìm**, không đưa vào so sánh (trừ ảnh hưởng thuế, hợp đồng).
4. Cắt nguyên nhân: đặt lô tối thiểu quá lớn, mở mã không có quy trình ngừng, khuyến mãi dự báo quá đà.

Về kế toán: dự phòng giảm giá hàng tồn kho phải theo chế độ kế toán và quy định thuế hiện hành. Từ năm tài chính 2026, Thông tư 99/2025/TT-BTC thay thế Thông tư 200/2014/TT-BTC; điều kiện trích lập và khấu trừ thuế (trước đây gắn với Thông tư 48/2019/TT-BTC) **cần đối chiếu văn bản hiện hành** và hỏi kế toán. Đây không phải tư vấn thuế.

### 2.7. Gắn tồn kho với tài chính

- **Vòng quay** = Giá vốn / Tồn bình quân; **DIO** = 365 / vòng quay.
- **GMROI** = Lãi gộp / Giá vốn tồn bình quân: mỗi đồng vốn trong kho sinh bao nhiêu đồng lãi gộp. Hai mã cùng vòng quay nhưng biên khác nhau thì GMROI khác.
- **Chi phí giữ hàng** gồm vốn + mặt bằng + bảo hiểm + hao hụt + lỗi thời. Phần vốn nên lấy theo chi phí vốn thật; tham chiếu báo Nhân Dân: cuối tháng 10/2026 lãi suất cho vay ngắn hạn phổ biến quanh 8-9%/năm (khác nhau theo ngân hàng và khách hàng). Cộng các khoản còn lại, tổng 18-30%/năm là **giả định minh họa** thường dùng, không phải số đo của doanh nghiệp bạn.

### 2.8. Chất lượng dữ liệu: nền móng

Mọi công thức trên dựa vào ba dữ liệu: tồn hiện có, lead time, cầu. Sai một trong ba thì kết quả tính đẹp vẫn vô dụng.

| Dữ liệu | Lỗi điển hình | Kiểm soát |
|---|---|---|
| Tồn hệ thống | "Tồn ma": máy báo còn, kệ trống | Đếm chu kỳ (bài 04, 2.4), đối soát xuất-nhập; xem [06. Kho](06-warehouse-management.md) |
| Lead time | Lấy lời hứa của nhà cung cấp | Đo từ ngày đặt đến ngày cất hàng, lưu từng đơn |
| Cầu | Doanh số bị chặn bởi hết hàng; khuyến mãi lẫn vào | Đánh dấu ngày hết hàng, ngày khuyến mãi |
| Đơn vị tính | Lẫn thùng và cái | Một đơn vị cơ sở, bảng quy đổi |

### 2.9. Phê bình và giới hạn

- **Phân phối chuẩn** không đúng cho cầu rời, lệch, hoặc hai đỉnh.
- **Tham số tĩnh**: xu hướng, mùa vụ, thay đổi nhà cung cấp làm $k\sigma$ lỗi thời; tính lại định kỳ.
- **Phản hồi**: chính doanh nghiệp đổi chính sách đặt hàng làm thay đổi tín hiệu cầu ở thượng nguồn (xem [09. Bullwhip](09-bullwhip-effect.md)).
- **Bằng chứng**: nhiều con số tiết kiệm do chính doanh nghiệp hoặc nhà cung cấp phần mềm công bố, hiếm khi có nhóm đối chứng. Đọc như bằng chứng tham khảo, không phải cam kết cho bạn.
- **Cú sốc hệ thống** (dịch bệnh, đứt tuyến) không nằm trong $\sigma$ lịch sử; cần dự phòng theo kịch bản: [11. Rủi ro và phục hồi](11-supply-chain-risk-and-resilience.md).

---

## III. Case Studies thực tế

### 3.1. Case thành công: Procter & Gamble - đưa tối ưu tồn kho vào công việc hằng ngày của planner

#### Bối cảnh

Nhóm tác giả gồm người của P&G và học giả (Farasyn và cộng sự) công bố bài "Inventory Optimization at Procter & Gamble: Achieving Real Benefits Through User Adoption of Inventory Tools" trên tạp chí *Interfaces* (2011, tập 41, số 1, trang 66-78), tóm lược chương trình kéo dài khoảng 10 năm.

#### Số liệu đã công bố

- Năm 2009, một nỗ lực phối hợp do planner dẫn dắt, có công cụ hỗ trợ, tạo ra **1,5 tỷ USD tiết kiệm tiền mặt**.
- Tại thời điểm công bố, hơn 90% đơn vị kinh doanh (khoảng 70 tỷ USD doanh thu) dùng công cụ quản lý tồn kho: khoảng 70% công cụ một tầng, 30% công cụ nhiều tầng.
- Kế hoạch mở rộng công cụ nhiều tầng lên 65% chuỗi cung ứng trong ba năm.

#### Phân tích từng bước

1. **Làm một tầng trước**: mô hình bảng tính tối ưu cục bộ từng công đoạn. Rẻ, dễ hiểu, tạo tiết kiệm sớm và xây thói quen dữ liệu.
2. **Chỉ dùng nhiều tầng cho chuỗi phức tạp**: chọn công cụ theo độ phức tạp qua cây quyết định, không áp một công cụ cho tất cả.
3. **Planner là người dùng**: công cụ chỉ có giá trị khi người lập kế hoạch tin và dùng nó (tên bài nhấn vào "user adoption").
4. **Đọc con số 1,5 tỷ**: đây là **tiền mặt giải phóng**, không phải lãi. Nếu giả định chi phí giữ hàng 20%/năm thì lợi ích hằng năm tương ứng khoảng 300 triệu USD (**giả định minh họa** của người viết, không phải số P&G công bố).

#### Diễn giải

Trình tự "đơn giản trước, phức tạp sau" giảm rủi ro mua phần mềm đắt rồi không ai dùng. Lưu ý giới hạn: số liệu do tác giả liên quan công bố, không phải thí nghiệm đối chứng; một phần kết quả năm 2009 có thể gắn với bối cảnh khủng hoảng khi nhiều công ty siết tiền mặt.

#### Bài học hành động cho SME

- Bắt đầu bằng bảng tính trên 20% mã chiếm phần lớn giá trị.
- Giao một người chịu trách nhiệm tham số tồn kho, có lịch rà soát.
- Đo cả tiền giải phóng lẫn fill rate để tránh "giảm tồn kho bằng cách thiếu hàng".

Nguồn: [tóm tắt trên IDEAS/RePEc](https://ideas.repec.org/a/inm/orinte/v41y2011i1p66-78.html).

### 3.2. Case thất bại: Target Canada (2013-2015) - kệ trống trong khi kho đầy

#### Bối cảnh

Target (Mỹ) mở rộng sang Canada từ 2013 với tốc độ rất nhanh. Ngày 15/01/2015, công ty công bố rút lui: đóng **133 cửa hàng** (khoảng 17.600 nhân viên), dự kiến ghi **khoảng 5,4 tỷ USD lỗ trước thuế** từ hoạt động ngưng trong quý 4/2014, chủ yếu do ghi giảm khoản đầu tư vào Target Canada ([thông cáo của Target](https://corporate.target.com/press/release/2015/01/target-corporation-announces-plans-to-discontinue-canadian-operations)).

#### Diễn biến vận hành (theo báo chí)

- Bài điều tra của Canadian Business ("The Last Days of Target", Joe Castaldo; đăng lại trên Maclean's) và các nguồn tổng hợp mô tả **kệ trống trong khi kho phân phối đầy hàng**.
- Dữ liệu sản phẩm trong hệ thống SAP sai nhiều; một số nguồn thứ cấp nêu chỉ khoảng 30% chính xác (chưa đối chiếu được với bản gốc nên coi là **ước tính**).
- Theo bài điều tra, một số chuyên viên tắt chức năng tự bổ sung hàng cho mã họ phụ trách; theo các tóm tắt thứ cấp, họ bị đánh giá theo tỷ lệ còn hàng.

Người viết chưa đọc được toàn văn bài gốc (trang chặn truy cập tự động); các chi tiết trên là qua trích dẫn lại.

#### Phân tích từng bước bằng khung của bài

**Bước 1 - Lỗi dữ liệu làm chính sách đặt hàng vô hiệu** (**giả định minh họa**). Mã X có $ROP = 30$. Hệ thống ghi tồn 40, thực tế kệ và kho đều 0 (do nhập sai quy đổi thùng/cái). Vì 40 > 30, hệ thống **không bao giờ đặt hàng**. Doanh số bằng 0, dự báo tiếp theo cũng bằng 0, và vòng lặp tự củng cố.

**Bước 2 - Cầu bị chặn làm mô hình học sai**. Không có hàng thì không có doanh số; doanh số thấp bị coi là "cầu thấp".

**Bước 3 - Cửa hàng mới, không có lịch sử**. Dự báo cho thị trường mới phải dựa trên giả định, sai số lớn, nên cần đệm và rà soát thủ công dày hơn, không phải ít hơn.

**Bước 4 - KPI đo sai thứ cần đo**. Nếu tỷ lệ còn hàng được tính theo cách có thể "lách" bằng việc tắt bổ sung, KPI thưởng cho hành vi làm hỏng hệ thống.

#### Diễn giải

Không nên quy toàn bộ việc rút lui cho tồn kho: giá cả, vị trí cửa hàng, tốc độ mở rộng và kỳ vọng khách hàng cũng được nêu trong các phân tích. Tồn kho là một mắt xích rõ ràng: **thuật toán đúng chạy trên dữ liệu sai vẫn cho quyết định sai**.

#### Bài học hành động

- Kiểm tra dữ liệu chủ (đơn vị, kích thước, lead time, MOQ) **trước** khi bật tự động đặt hàng.
- Thí điểm ít cửa hàng, đo độ chính xác tồn, rồi mới nhân rộng.
- Mọi thao tác ghi đè/tắt tự động phải có lý do và được ghi log.
- KPI đối trọng: còn hàng **kiểm thực tế tại kệ**, không chỉ theo hệ thống.

### 3.3. Case Việt Nam công khai: MWG giảm tồn kho năm 2023

#### Bối cảnh

Công ty Cổ phần Đầu tư Thế Giới Di Động (MWG) bán lẻ điện thoại, điện máy, bách hóa. Năm 2022-2023 sức mua điện tử suy yếu; doanh thu thuần 2023 giảm khoảng 11%. Công ty công bố đã đưa hàng tồn kho về ngưỡng an toàn.

#### Số liệu (từ báo chí và trang tổng hợp dữ liệu; nên đối chiếu báo cáo kiểm toán)

| Chỉ tiêu (tỷ đồng) | 2022 | 2023 |
|---|---|---|
| Tồn kho đầu năm | 29.180 | 25.696 |
| Tồn kho cuối năm | 25.696 | 21.824 |
| Giá vốn hàng bán (làm tròn) | 102.543 | 95.759 |
| Doanh thu thuần | 133.405 | 118.280 |

#### Phân tích từng bước (người viết tính, đã chạy Python)

1. Tồn bình quân: 2022 = 27.438; 2023 = 23.760 tỷ.
2. Vòng quay: 3,74 → 4,03 lần.
3. DIO: 97,7 → 90,6 ngày.
4. Số dư cuối năm giảm 3.872 tỷ (−15%).
5. Nếu giữ DIO 2022 với giá vốn 2023, tồn bình quân phải cao hơn khoảng **1.863 tỷ**. Đây là phần cải thiện **thật** sau khi loại ảnh hưởng quy mô bán giảm.

#### Diễn giải

Trong mức giảm 3.872 tỷ ở số dư cuối năm, một phần đến từ **bán ít hơn** (cần ít hàng hơn), một phần từ **quản lý chặt hơn**. Muốn biết công lao thật, hãy so DIO chứ không chỉ số tuyệt đối. Cũng lưu ý: giá vốn năm 2023 bao gồm tác động của việc hạ giá bán, biên gộp thu hẹp, nên DIO đẹp hơn không đồng nghĩa lợi nhuận tốt hơn (lãi sau thuế 2023 của MWG giảm rất mạnh). Tồn kho có thể giảm một phần bằng cách xả hàng chấp nhận biên thấp.

#### Bài học

- Luôn báo cáo DIO cùng biên gộp, không chỉ "tồn kho giảm".
- Khi cầu giảm, tham số đặt hàng phải cập nhật nhanh; nếu dự báo còn theo năm cũ, hàng sẽ ứ.
- Nguồn: [Stockbiz](https://stockbiz.vn/tin-tuc/mwg-the-gioi-di-dong-tu-tin-dat-muc-tieu-lai-rong-nam-2024-cao-gap-14-lan/23237642), [Báo cáo thường niên 2023](https://static2.vietstock.vn/data/HOSE/2023/BCTN/VN/MWG_Baocaothuongnien_2023.pdf), [số tồn 2021](https://doanhnhan.baophapluat.vn/the-gioi-di-dong-mwg-lai-tang-66-tang-manh-no-vay-va-hang-ton-kho-45615.html).

### 3.4. Case SME Việt Nam tự thiết kế: Công ty phân phối thiết bị điện "An Phát" (Bình Dương) - *giả định minh họa*

#### Bối cảnh

An Phát (**công ty hư cấu**) phân phối đèn và thiết bị điện cho hơn 200 đại lý, khoảng 900 mã, 1 kho. Chủ doanh nghiệp đặt đệm theo kinh nghiệm: "luôn có sẵn 15 ngày hàng". Vấn đề: vừa thiếu hàng đại lý hỏi, vừa kẹt vốn.

Mã đại diện (đèn LED 9W): $\bar d = 40$/ngày, $\sigma_d = 12$, $\bar L = 10$, $\sigma_L = 3$, giá vốn 38.000đ, lô đặt $Q = 1.200$, chi phí giữ 24%/năm; đệm hiện tại $15 \times 40 = 600$ cái.

#### Bước 1 - Đo lại rủi ro

$\sigma_{L} \approx 125{,}9$, tức 600 cái tương đương $k \approx 4{,}8$: quá thừa **đối với mã này**.

#### Bước 2 - So các phương án

| Phương án | SS | ROP | Tồn TB (Q/2+SS) | Vốn (triệu) | Chi phí giữ/năm (triệu) | Fill rate |
|---|---|---|---|---|---|---|
| Hiện tại | 600 | 1.000 | 1.200 | 45,6 | 10,94 | ~100% |
| CSL 95% | 207 | 607 | 807 | 30,7 | 7,36 | 99,8% |
| Fill rate 99% | 117 | 517 | 717 | 27,2 | 6,54 | 99,0% |
| CSL 95% + $\sigma_L$ còn 1 | 91 | 491 | 691 | 26,2 | 6,30 | 99,9% |

Fill rate 99% chỉ cần đệm 117 cái (CSL khoảng 82%) vì lô 1.200 lớn so với độ lệch. An Phát chọn **CSL 95%** làm mức khởi đầu thận trọng: dữ liệu lead time mới đo được vài đơn.

#### Bước 3 - Nhà cung cấp đề nghị "trả thêm 1% để giao đúng hẹn"

- Chi phí thêm: $14.600 \times 38.000 \times 1\% \approx 5{,}55$ triệu/năm.
- Lợi ích tồn kho: giảm SS từ 207 xuống 91 tiết kiệm khoảng 1,06 triệu/năm.
- **Kết luận**: không đáng trả nếu chỉ tính tồn kho. Chỉ đáng khi giao đúng hẹn còn giảm mất đơn, giảm cước gấp. Thay vào đó, đàm phán điều khoản giao hàng đúng hẹn không kèm phụ phí (xem [12. Negotiation](../12-negotiation-and-communication/)).

#### Bước 4 - Mở rộng ra 40 mã nhóm A (giả định có hồ sơ tương tự)

- Đệm thừa lý thuyết: $(600 - 207) \times 38.000 \times 40 \approx 597$ triệu.
- Thực tế chỉ đạt khoảng 70% (vì MOQ, mã tới hạn, dữ liệu xấu): **418 triệu** tiền mặt giải phóng (một lần), giảm chi phí giữ khoảng **100 triệu/năm**.

#### Bước 5 - Chi phí và hoàn vốn

| Khoản | Số tiền |
|---|---|
| Làm sạch dữ liệu, đếm toàn kho (một lần) | 45 triệu |
| Phần mềm (490.000đ/tháng) | 5,9 triệu/năm |
| Một người theo dõi tham số (phụ cấp 4 triệu/tháng) | 48 triệu/năm |
| Lợi ích giữ hàng | 100 triệu/năm |
| Lợi ích ròng hằng năm | khoảng 46 triệu |
| Hoàn vốn chi phí một lần | khoảng 12 tháng |

Con số này **không** gồm lợi ích giảm mất đơn (chưa đo được), cũng không gồm rủi ro nếu đệm mới quá thấp.

#### Bước 6 - Xử lý 180 triệu hàng chết

- Bán ngay: thu 55% giá vốn = **99 triệu**.
- Giữ 12 tháng: kỳ vọng thu 76,5 triệu (nửa bán được 60%, nửa còn lại 25% giá vốn), trừ chi phí giữ 28,8 triệu (vốn 10% và kho 6%), chiết khấu 12%: khoảng **42,6 triệu** giá trị hiện tại.
- Bán ngay tốt hơn rõ rệt. Khoản lỗ kế toán đã phát sinh từ lúc mua, không phải lúc bán; điều khoản thuế cần kế toán xác nhận.

#### Bài học và kế hoạch 90 ngày

1. Tuần 1-3: đếm kho, chuẩn hóa đơn vị, ghi lead time thực từng đơn.
2. Tuần 4-6: áp ROP mới cho 10 mã trước, theo dõi fill rate hằng tuần.
3. Tuần 7-12: mở rộng 40 mã; giảm đệm **từng bước** (600 → 400 → 250 → 207), dừng nếu fill rate < 98%.
4. Xả hàng chết theo đợt, không để làm hỏng giá đại lý.

### 3.5. Bảng tổng hợp bài học

| Case | Điều làm đúng / sai | Nguyên lý |
|---|---|---|
| P&G | Một tầng trước, người dùng làm chủ công cụ | Áp dụng được mới tạo giá trị |
| Target Canada | Dữ liệu sai, bổ sung bị tắt | Rác vào, rác ra; KPI có thể bị lách |
| MWG | Giảm tồn khi cầu yếu | Đọc DIO cùng biên gộp |
| An Phát | Đệm "15 ngày" đồng loạt | Đệm theo rủi ro từng mã, giảm có kiểm soát |

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 6 bước

```
[1] Làm sạch dữ liệu (tồn, đơn vị, lead time)
        ↓
[2] ABC-XYZ + cờ tới hạn/hết hạn
        ↓
[3] Đặt mục tiêu phục vụ theo nhóm (fill rate hoặc CSL)
        ↓
[4] Tính SS, ROP, Q cho nhóm A trước
        ↓
[5] Chạy thử 8-12 tuần, đo, chỉnh
        ↓
[6] Họp tồn kho hằng tháng: hàng chậm, tham số, nhà cung cấp
```

| Giai đoạn | Thời gian gợi ý | Việc làm | Đầu ra |
|---|---|---|---|
| 0-2 tuần | Dữ liệu | Đếm A, chuẩn hóa mã | Độ chính xác tồn đo được |
| 3-4 tuần | Phân nhóm | ABC-XYZ bằng Excel | Ma trận 3×3 |
| 5-8 tuần | Tham số | ROP, SS cho A | File tham số |
| 9-16 tuần | Vận hành | Theo dõi, giảm đệm từng bước | Báo cáo fill rate, DIO |
| Hằng quý | Rà soát | Cập nhật σ, L; xử lý hàng chậm | Biên bản họp |

### 4.2. Mục tiêu phục vụ gợi ý (khởi điểm, tự hiệu chỉnh)

| Nhóm | Fill rate mục tiêu gợi ý | Ghi chú |
|---|---|---|
| A, tới hạn | 98-99% | Thiếu là mất khách lớn |
| A thường, B | 96-98% | Theo biên gộp |
| C | 90-95% hoặc đặt theo đơn | Ít tốn công quản |

### 4.3. Quy mô nào làm gì?

| Quy mô | Cách làm | Công cụ |
|---|---|---|
| Hộ kinh doanh, < 200 mã | Hai thùng, ROP thủ công | Sổ hoặc POS, Excel |
| SME, 200-3.000 mã | ABC-XYZ, ROP/SS tự tính | POS/quản lý kho + Excel/Google Sheets |
| Nhiều kho, > 3.000 mã | (R,S) tự động, xét MEIO | ERP/WMS, công cụ tối ưu |

### 4.4. Sai lầm thường gặp

1. Đặt mức phục vụ cao đồng loạt "cho chắc".
2. Nhìn tồn thay vì vị thế tồn kho nên đặt trùng.
3. Tính SS một lần rồi để nhiều năm.
4. Giảm tồn kho theo chỉ tiêu cuối quý (đẩy đơn sang quý sau, rối nhà cung cấp).
5. Mua phần mềm trước khi làm sạch dữ liệu.
6. Giữ hàng chết vì "tiếc giá vốn".
7. Không ghi nhận cầu bị mất khi hết hàng.

### 4.5. Chọn nhà cung cấp cũng là chọn tồn kho

MOQ lớn làm tăng tồn chu kỳ; lead time dài và thất thường làm tăng đệm. Khi so giá, tính cả chi phí tồn kho kéo theo (tổng chi phí sở hữu: [02. Procurement](02-procurement-and-sourcing.md)). Nhà cung cấp rẻ hơn 2% nhưng giao thất thường có thể đắt hơn.

---

## V. Tools & Templates

### 5.1. Công thức Excel / Google Sheets

Giả sử: B2 = cầu TB/ngày, B3 = σ cầu (sai số dự báo), B4 = lead time TB (ngày), B5 = σ lead time, B6 = CSL, B7 = Q.

| Kết quả | Ô | Công thức |
|---|---|---|
| σ cầu trong LT | B9 | `=SQRT(B4*B3^2+B2^2*B5^2)` |
| k | B10 | `=NORM.S.INV(B6)` |
| SS | B11 | `=B10*B9` |
| ROP | B12 | `=B2*B4+B11` |
| G(k) | B13 | `=NORM.S.DIST(B10,FALSE)-B10*(1-NORM.S.DIST(B10,TRUE))` |
| Fill rate xấp xỉ | B14 | `=1-B9*B13/B7` |

Tìm $k$ cho fill rate mục tiêu (ô B15): dùng **Goal Seek**, đặt B14 bằng mục tiêu, thay đổi B10 (sau khi thay B10 bằng một số).

### 5.2. Bảng ABC-XYZ (cấu trúc)

| Mã | Cầu T1..T12 | Giá vốn | Giá trị năm | % lũy kế | ABC | TB | σ | CV | XYZ | ADI | CV² | Cờ tới hạn | Chính sách |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

### 5.3. Công cụ phần mềm (giá đọc ngày 25/12/2026, kiểm lại trước khi mua)

| Công cụ | Giá công bố | Ghi chú |
|---|---|---|
| [KiotViet](https://www.kiotviet.vn/phi-dich-vu/) (bán lẻ) | Hỗ trợ 270.000đ; Chuyên nghiệp 330.000đ; Cao cấp 490.000đ | Trang không ghi rõ kỳ tính cho mức này; có phí chi nhánh theo tháng |
| [Sapo](https://www.sapo.vn/bang-gia-sapo-pos.html) (POS/quản lý bán hàng) | Startup 170.000đ; Pro 249.000đ; Omni 449.000đ; Advanced 600.000đ mỗi tháng | Điều kiện số cửa hàng, cam kết theo gói |
| Excel / Google Sheets | Đã có sẵn hoặc miễn phí bản cơ bản | Đủ cho ABC-XYZ, ROP, SS |
| Python (numpy, pandas) | Miễn phí | Mô phỏng, phân vị thực nghiệm |
| ERP/WMS, công cụ MEIO | Báo giá theo dự án | Chỉ khi dữ liệu và quy trình đã ổn |

Phần mềm POS giúp **ghi dữ liệu tồn và cảnh báo**; phần lớn SME vẫn cần bảng tính riêng để tính SS có biến động lead time và fill rate. Hãy hỏi nhà cung cấp phần mềm xem họ tính điểm đặt hàng theo công thức nào.

### 5.4. Script Python: tính tham số cho nhiều mã

```python
import pandas as pd
from statistics import NormalDist
N = NormalDist()

def params(r):
    sig = (r.L * r.sd_d**2 + r.d**2 * r.sd_L**2) ** 0.5
    k = N.inv_cdf(r.csl)
    g = N.pdf(k) - k * (1 - N.cdf(k))
    return pd.Series({"SS": k*sig, "ROP": r.d*r.L + k*sig,
                      "fill": 1 - sig*g/r.Q})

df = pd.DataFrame([dict(sku="LED9W", d=40, sd_d=12, L=10, sd_L=3,
                        csl=0.95, Q=1200)])
print(df.join(df.apply(params, axis=1)))   # SS~207, ROP~607, fill~0.998
```

### 5.5. Mẫu báo cáo tồn kho hằng tháng (một trang)

| KPI | Định nghĩa | Tháng này | Tháng trước | Hành động |
|---|---|---|---|---|
| Fill rate (theo số lượng) | SL giao ngay / SL đặt | | | |
| DIO | Tồn TB / giá vốn ngày | | | |
| Tỷ lệ hàng > 180 ngày | Giá trị tuổi tồn >180 / tổng | | | |
| Độ chính xác tồn | Mã đếm khớp / mã đã đếm | | | |
| Đúng hẹn của nhà cung cấp | Đơn đúng hạn / tổng đơn | | | |

---

## VI. Bài tập thực hành

### A. Tính toán

**Bài 1.** $\bar d = 25$/ngày, $\sigma_d = 10$, $\bar L = 8$ ngày, $\sigma_L = 2$. CSL 95%. Tính SS, ROP.

**Đáp án:** $\sigma_{L} = \sqrt{8 \times 100 + 625 \times 4} = \sqrt{3.300} \approx 57{,}4$; $SS \approx 94{,}5$; $ROP = 200 + 94{,}5 \approx 294{,}5$.

**Bài 2.** $\sigma_{L} = 80$, $k = 1{,}2$, $Q = 400$. Tính ESC, fill rate, CSL.

**Đáp án:** $G(1{,}2) \approx 0{,}0561$; $ESC \approx 4{,}49$; fill rate ≈ 98,9%; CSL ≈ 88,5%.

**Bài 3.** Với cùng số liệu bài 2, cần fill rate 98%. Tìm $k$, SS.

**Đáp án:** $G(k) = 0{,}02 \times 400 / 80 = 0{,}1$ → $k \approx 0{,}90$; $SS \approx 72$.

**Bài 4.** Chuỗi 10 kỳ: 0, 4, 0, 0, 6, 0, 2, 0, 0, 8. Phân loại theo ADI/CV²; tính Croston và SBA với $\alpha = 0{,}1$.

**Đáp án:** ADI = 10/4 = 2,5; cỡ đơn trung bình 5, $CV^2 \approx 0{,}27$ → intermittent. Khởi tạo bằng đơn đầu (z=4, p=2, vì đơn đầu ở kỳ 2), cập nhật: $\hat z \approx 4{,}38$, $\hat p \approx 2{,}18$, Croston ≈ 2,01/kỳ, SBA ≈ 1,91.

**Bài 5.** Chính sách (R,S): $\bar d = 20$, $\sigma_d = 6$, $R = 7$, $L = 4$, CSL 95%, $\sigma_L = 0$. Tính $S$. So với (s,Q) rà soát liên tục.

**Đáp án:** $\sigma_{R+L} = 6\sqrt{11} \approx 19{,}9$; $S = 220 + 1{,}645 \times 19{,}9 \approx 252{,}7$. Với rà soát liên tục: $ROP = 80 + 1{,}645 \times 12 \approx 99{,}7$, SS chỉ khoảng 20 so với khoảng 33 ở (R,S).

### B. Phân tích (hướng dẫn giải)

**Bài 6.** Một chuỗi mỹ phẩm muốn đạt fill rate 99% cho mọi mã. Nêu 3 lý do đây có thể là quyết định tồi.
*Gợi ý:* mã biên thấp/hàng sắp hết hạn; mã có thể thay thế cho nhau (khách mua mã khác); chi phí đệm tăng phi tuyến khi tiến gần 100%.

**Bài 7.** Tỷ lệ còn hàng trên hệ thống 98% nhưng đại lý vẫn kêu thiếu. Kiểm tra gì?
*Gợi ý:* tồn ma, định nghĩa KPI (mã hay số lượng), đơn bị từ chối không ghi nhận, lệch đơn vị, hàng đang giữ chỗ cho đơn khác.

**Bài 8.** DC giữ đệm hay đẩy hết về cửa hàng cho mặt hàng cồng kềnh, giá rẻ, bán đều?
*Gợi ý:* hàng đều (CV thấp) lợi ích gộp rủi ro nhỏ; cồng kềnh làm chi phí kho cửa hàng cao; so chi phí mặt bằng, cước chuyển kho, lead time DC → cửa hàng.

**Bài 9 (dự án).** Lấy 12 tháng dữ liệu của 20 mã thật hoặc giả định, làm ABC-XYZ, tính ROP, mô phỏng 1 năm bằng Python để kiểm tra fill rate. So kết quả mô phỏng với công thức và giải thích chênh lệch.

---

## PHỤ LỤC: CHECKLIST TỐI ƯU TỒN KHO TỔNG HỢP

### A. Dữ liệu

□ Một đơn vị cơ sở cho mỗi mã, có bảng quy đổi thùng/cái
□ Lead time đo thực (đặt → cất hàng), lưu từng đơn
□ Ngày hết hàng và ngày khuyến mãi được đánh dấu
□ Đếm chu kỳ nhóm A theo lịch

### B. Phân nhóm và mục tiêu

□ ABC theo giá trị, XYZ theo CV (đã loại mùa vụ), ADI/CV² cho hàng rời rạc
□ Cờ tới hạn, dễ hết hạn, không thay thế được
□ Mục tiêu phục vụ ghi rõ: CSL hay fill rate, đo theo mã/số lượng/đơn

### C. Tham số

□ $d, \sigma_d, L, \sigma_L$ cùng đơn vị thời gian
□ σ là sai số dự báo, không phải độ lệch doanh số thô
□ Kiểm tra phân phối lead time; lệch/hai đỉnh thì dùng phân vị
□ Rà soát định kỳ dùng $R+L$
□ Quyết định đặt hàng dựa trên vị thế tồn kho

### D. Vận hành

□ Giảm đệm từng bước, có ngưỡng dừng
□ Mọi ghi đè tham số có lý do
□ Họp hằng tháng: hàng >180 ngày, hàng thiếu, nhà cung cấp trễ
□ Quyết định hàng chậm so giá trị hiện tại, không theo giá vốn đã bỏ

### E. Bảng công thức tổng hợp

| Nội dung | Công thức |
|---|---|
| Hệ số biến thiên | $CV = \sigma/\bar d$ |
| σ cầu trong lead time | $\sigma_{L} = \sqrt{\bar L\sigma_d^2 + \bar d^2\sigma_L^2}$ |
| Tồn kho an toàn | $SS = k\,\sigma_{L}$ |
| Điểm đặt hàng | $ROP = \bar d\,\bar L + SS$ |
| Hàm mất mát chuẩn | $G(k) = \phi(k) - k[1-\Phi(k)]$ |
| Thiếu kỳ vọng mỗi chu kỳ | $ESC = \sigma_{L}G(k)$ |
| Fill rate (backorder) | $\beta \approx 1 - ESC/Q$ |
| CSL theo chi phí thiếu | $CSL^* \approx 1 - HQ/(BD)$ |
| Mức trần (R,S), $\sigma_L \approx 0$ | $S = \bar d(R+L) + k\,\sigma_d\sqrt{R+L}$ |
| SBA | $(1-\alpha/2)\,\hat z/\hat p$ |
| DIO | $365 \times$ Tồn bình quân / Giá vốn |
| GMROI | Lãi gộp / Giá vốn tồn bình quân |

### F. Cây quyết định nhanh

```
Cầu có đều (ADI<1,32)? ── Có ──► CV thấp? ── Có ──► (s,Q) hoặc (R,S), SS theo công thức
        │                           └── Không ──► SS theo sai số dự báo / phân vị
        └── Không ──► Giá trị/ tới hạn cao? ── Có ──► (S-1,S), Poisson hoặc Croston/SBA
                                             └── Không ──► Đặt theo đơn, không tồn
```

---

*Tài liệu tham khảo: Silver, Pyke, Thomas, "Inventory and Production Management in Supply Chains"; Scarf (1960); Clark và Scarf (1960), Management Science; Croston (1972); Syntetos, Boylan, Croston (2005), Journal of the Operational Research Society; Graves và Willems (2000), Manufacturing & Service Operations Management; Farasyn và cộng sự (2011), Interfaces; thông cáo Target Corporation (15/01/2015); Canadian Business/Maclean's về Target Canada; báo cáo và tin công bố về MWG; trang giá KiotViet, Sapo (đọc 25/12/2026); Thông tư 99/2025/TT-BTC (cần đối chiếu văn bản hiện hành).*
