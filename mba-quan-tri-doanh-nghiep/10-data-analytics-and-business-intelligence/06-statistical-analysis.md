# 06. Phân tích thống kê (Statistical Analysis) - Phân biệt tín hiệu với nhiễu: ước lượng, kiểm định và hồi quy cho quyết định kinh doanh

> **Mục tiêu**: Giúp người mới hiểu bản chất của thống kê suy diễn trong kinh doanh: vì sao một con số từ mẫu luôn kèm bất định, cách đo bất định đó (sai số chuẩn, khoảng tin cậy), cách kiểm định một giả thuyết mà không tự lừa mình (p-value, sai lầm loại I/II, power, effect size), chọn đúng phép kiểm cho đúng loại dữ liệu, xử lý so sánh nhiều lần, dựng và đọc hồi quy tuyến tính bằng tay (numpy), hiểu hồi quy logistic ở mức khái niệm, dùng bootstrap, và tránh các sai lầm điển hình (diễn giải p-value, p-hacking, tương quan ≠ nhân quả, mẫu nhỏ).

**Phân vai trong thư mục `10-data-analytics-and-business-intelligence`**: 01 mô tả (chuyện gì đã xảy ra, xem `01-descriptive-analytics.md`) → 02 chẩn đoán (tại sao, xem [02-diagnostic-analytics.md](02-diagnostic-analytics.md)) → 03 dự đoán (xem [03-predictive-analytics.md](03-predictive-analytics.md)) → 04 đề xuất → 05 trực quan hóa → **06 thống kê nền tảng (file này)** → 07 machine learning cơ bản → 08 A/B testing → 09 thiết kế dashboard KPI. File này cung cấp **bộ công cụ suy diễn** mà các file khác dùng: 02 dùng kiểm định và hồi quy để chẩn đoán, 03 cài đặt chi tiết hồi quy logistic và đánh giá dự đoán (ở đây chỉ nêu khái niệm, **không lặp**), 08 dùng cùng logic kiểm định nhưng tập trung vào **thiết kế thí nghiệm** (chia ngẫu nhiên, cỡ mẫu, dừng sớm, SRM; xem [08-ab-testing.md](08-ab-testing.md)), nên file này không nhắc lại phần thiết kế. Dự báo nhu cầu xem `../6-operations-management/07-forecasting.md`, ước lượng co giãn xem `../8-ECONOMICS/02-elasticity.md`.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST PHÂN TÍCH THỐNG KÊ TỔNG HỢP](#phụ-lục-checklist-phân-tích-thống-kê-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà thống kê suy diễn giải quyết

Chủ quán thấy tuần này doanh thu chi nhánh B cao hơn chi nhánh A 21 nghìn đồng mỗi đơn. Ba câu hỏi nảy ra ngay:

1. Đây là **khác biệt thật** giữa hai chi nhánh, hay chỉ là **may rủi** của những đơn hàng ta tình cờ đo được?
2. Nếu thật, khác biệt là **bao nhiêu** (chứ không chỉ "có hay không")?
3. Khác biệt đó có **đủ lớn** để đáng đổi cách làm không?

Đếm và so sánh trung bình (thống kê mô tả, file 01) không trả lời được ba câu này, vì ta **không bao giờ thấy toàn bộ** khách hàng của quá khứ lẫn tương lai, mà chỉ thấy một **mẫu**. Cùng một quy trình kinh doanh, mỗi tuần cho ra một mẫu khác nhau, con số dao động. Thống kê suy diễn (inferential statistics) là bộ phương pháp để:

- **Định lượng bất định** của một con số tính từ mẫu (sai số chuẩn, khoảng tin cậy).
- **Quyết định có kiểm soát rủi ro** khi bằng chứng chưa chắc chắn (kiểm định giả thuyết).
- **Tách đóng góp** của nhiều yếu tố cùng lúc (hồi quy).

### 1.2. Tổng thể, mẫu, tham số, thống kê

```
   TỔNG THỂ (population)                         MẪU (sample)
   mọi đơn hàng có thể xảy ra          chọn      200 đơn ta quan sát được
   tham số (parameter): μ, σ, p   ───────────►   thống kê (statistic): x̄, s, p̂
   (cố định, KHÔNG biết)            ◄───────────  (ngẫu nhiên, thay đổi theo mẫu)
                                     SUY DIỄN
```

| Khái niệm | Ký hiệu | Đặc điểm |
|---|---|---|
| Tham số tổng thể | $\mu$, $\sigma$, $p$, $\beta$ | Là một con số cố định nhưng ta không biết |
| Thống kê mẫu | $\bar{x}$, $s$, $\hat{p}$, $\hat{\beta}$ | Tính được, **thay đổi** khi lấy mẫu khác |
| Phân phối mẫu (sampling distribution) | | Phân phối của thống kê qua nhiều mẫu giả định; nền tảng của mọi suy diễn |
| Sai số chuẩn (standard error, SE) | $SE$ | Độ lệch chuẩn của **thống kê** (không phải của dữ liệu) |

> **Lưu ý quan trọng với SME**: "tổng thể" không nhất thiết là mọi khách hàng đang có. Nếu ta dùng 100% đơn hàng tháng trước để dự đoán tháng sau, tổng thể thực chất là *quá trình tạo ra đơn hàng*, và mẫu tháng trước chỉ là một lần thực hiện của quá trình đó. Vì vậy ngay cả khi có "toàn bộ dữ liệu", vẫn cần suy diễn.

### 1.3. Nguồn gốc các công cụ (và vì sao mỗi công cụ ra đời)

| Công cụ | Người / năm | Bối cảnh ra đời |
|---|---|---|
| Phân phối chuẩn, định lý giới hạn trung tâm | de Moivre (1733), Laplace (1810), Gauss | Tính xác suất của sai số đo lường và của tổng nhiều yếu tố nhỏ |
| Bình phương tối thiểu (OLS) | Legendre (1805), Gauss | Thiên văn: khớp quỹ đạo từ các phép đo có sai số |
| "Hồi quy" (regression) | Francis Galton (1880s) | Quan sát chiều cao con cái "hồi quy về" mức trung bình |
| Kiểm định chi-bình phương | Karl Pearson (1900) | Kiểm tra dữ liệu đếm có khớp mô hình không |
| Kiểm định t | W. S. Gosset, bút danh "Student" (1908) | Nhà máy bia Guinness cần suy diễn từ mẫu rất nhỏ (xem case 3.1) |
| p-value, ANOVA, "ý nghĩa thống kê" | R. A. Fisher (thập niên 1920) | Thí nghiệm nông nghiệp ở Rothamsted: nhiều nhóm, mẫu nhỏ |
| Sai lầm loại I/II, power | J. Neyman và E. Pearson (1933) | Quy tắc quyết định có kiểm soát tỷ lệ sai lầm lâu dài |
| Mann-Whitney / Wilcoxon (hạng) | Wilcoxon (1945), Mann và Whitney (1947) | Khi không thể giả định phân phối chuẩn |
| Hiệu chỉnh nhiều phép kiểm | Bonferroni (1936), Holm (1979), Benjamini và Hochberg (1995) | Bộ gen học: hàng nghìn phép kiểm cùng lúc, cần kiểm soát tỷ lệ phát hiện sai (FDR) |
| Bootstrap | Bradley Efron (1979) | Có máy tính: ước lượng độ bất định bằng cách "lấy mẫu lại" thay vì dùng công thức |

Điểm chung: mỗi công cụ ra đời để trả lời một câu hỏi thực tế mà công cụ trước đó không xử lý được. Hiểu **câu hỏi gốc** giúp nhớ vì sao công thức có hình dạng như vậy.

### 1.4. Quy trình suy diễn 7 bước

```
1. Câu hỏi kinh doanh  ──►  2. Biến kết quả & so sánh gì?  ──►  3. Chọn phương pháp
   ("A có hơn B không?")       (trung bình? tỷ lệ? quan hệ?)        (theo bảng 2.6)
        │                                                                │
        ▼                                                                ▼
7. Quyết định + theo dõi  ◄── 6. Diễn giải: độ lớn + CI + ý nghĩa KD ◄── 4. Kiểm tra giả định
                                                                          5. Tính (mã đã chạy)
```

Hai nguyên tắc dẫn đường: (a) **báo cáo độ lớn và khoảng tin cậy, không chỉ p-value**; (b) **quyết định kinh doanh dựa trên chi phí–lợi ích của hành động**, không dựa vào "p < 0,05 hay không".

### 1.5. Thống kê suy diễn không tự chứng minh nhân quả

Một phép kiểm cho biết dữ liệu **khó xảy ra** nếu không có khác biệt, không cho biết **vì sao**. Nhân quả đến từ thiết kế (chia ngẫu nhiên, file 08) hoặc kiểm soát nhiễu (file 02, mục 1.5 và 2.5); xem mục 2.12 và case 3.3.

---

## II. Chi tiết từng thành phần

### 2.1. Xác suất cơ bản: ngôn ngữ của bất định

| Khái niệm | Công thức | Ví dụ kinh doanh |
|---|---|---|
| Xác suất | $0 \le P(A) \le 1$ | $P$(đơn bị hủy) = 0,05 |
| Phần bù | $P(\bar{A}) = 1 - P(A)$ | $P$(đơn không hủy) = 0,95 |
| Hợp (hoặc) | $P(A \cup B) = P(A)+P(B)-P(A \cap B)$ | Khách mua bánh *hoặc* nước |
| Độc lập | $P(A \cap B) = P(A)P(B)$ | Chỉ khi hai sự kiện thật sự độc lập |
| Có điều kiện | $P(A\mid B) = P(A \cap B)/P(B)$ | $P$(quay lại $\mid$ nhận voucher) |
| Bayes | $P(A\mid B) = \dfrac{P(B\mid A)P(A)}{P(B)}$ | Xem ví dụ dưới |

**Vì sao Bayes quan trọng với người kinh doanh**: con người hay nhầm $P(A\mid B)$ với $P(B\mid A)$. Ví dụ hệ thống chống gian lận thanh toán: 2% đơn là gian lận; hệ thống bắt đúng 90% đơn gian lận (độ nhạy), nhưng báo nhầm 5% đơn sạch. Khi một đơn bị báo, xác suất nó thật sự gian lận là:

$$P(\text{gian lận}\mid\text{báo}) = \frac{0{,}90 \times 0{,}02}{0{,}90 \times 0{,}02 + 0{,}05 \times 0{,}98} = \frac{0{,}018}{0{,}067} \approx 0{,}269$$

Chỉ khoảng **27%** đơn bị báo là gian lận thật, vì đơn sạch rất đông nên 5% báo nhầm của chúng lấn át. Cùng logic này giải thích vì sao p-value **không** phải xác suất giả thuyết đúng (mục 2.5 và 2.12), và vì sao tỷ lệ sự kiện hiếm quyết định giá trị của một phép kiểm.

### 2.2. Ba phân phối hay gặp và khi nào dùng

**Vấn đề**: để nói "7 đơn chốt trong 40 là bình thường hay bất thường", ta cần một **mô hình xác suất** cho số đơn chốt. Mỗi loại dữ liệu kinh doanh có một mô hình tự nhiên.

| Phân phối | Mô tả tình huống | Tham số | Trung bình, phương sai | Ví dụ |
|---|---|---|---|---|
| **Nhị thức (Binomial)** | Đếm số "thành công" trong $n$ lần thử độc lập, cùng xác suất $p$ | $n, p$ | $np$; $np(1-p)$ | Trong 40 đơn, bao nhiêu đơn chốt (p = 12%)? |
| **Poisson** | Đếm số sự kiện xảy ra rải ngẫu nhiên trong một khoảng thời gian/không gian | $\lambda$ | $\lambda$; $\lambda$ | Số khách bước vào mỗi giờ ($\lambda = 6$) |
| **Chuẩn (Normal)** | Đại lượng liên tục là tổng của nhiều yếu tố nhỏ độc lập | $\mu, \sigma$ | $\mu$; $\sigma^2$ | Doanh thu ngày ~ N(12; 2²) triệu đồng |

$$P(X=k)_{\text{Binom}} = \binom{n}{k}p^k(1-p)^{n-k} \qquad P(X=k)_{\text{Poisson}} = \frac{\lambda^k e^{-\lambda}}{k!}$$

Quy tắc 68–95–99,7: với phân phối chuẩn, khoảng $\mu \pm 1\sigma$, $\pm2\sigma$, $\pm3\sigma$ chứa khoảng 68,27%, 95,45%, 99,73% xác suất. Số 1,96 xuất hiện khắp nơi vì $P(|Z|<1{,}96)=0{,}95$.

**Phân phối t (Student)**: giống chuẩn nhưng đuôi dày hơn, dùng khi phải **ước lượng $\sigma$ bằng $s$** từ mẫu nhỏ; dày bao nhiêu phụ thuộc bậc tự do (degrees of freedom, df). Khi df lớn, t tiến về chuẩn (xem case 3.1).

Các xác suất cụ thể ở trên được tính trong mã L1 (mục 2.4).

### 2.3. Định lý giới hạn trung tâm (CLT) và sai số chuẩn

**Vấn đề**: giá trị đơn hàng rất lệch phải (nhiều đơn nhỏ, vài đơn rất lớn), không hề chuẩn. Vậy dựa vào đâu để dùng công thức chuẩn/t cho **trung bình** của chúng?

**Định lý (CLT)**: lấy trung bình $n$ quan sát độc lập từ một phân phối có trung bình $\mu$ và độ lệch chuẩn $\sigma$ hữu hạn; khi $n$ đủ lớn, phân phối của $\bar{x}$ xấp xỉ chuẩn, bất kể dữ liệu gốc hình dạng gì:

$$\bar{x} \;\approx\; N\!\left(\mu,\ \frac{\sigma^2}{n}\right), \qquad SE(\bar{x}) = \frac{\sigma}{\sqrt{n}} \ \ (\text{thực tế: } \frac{s}{\sqrt{n}})$$

**Hệ quả quan trọng**: (1) trung bình của mẫu lớn "ít bất định hơn" dữ liệu gốc theo tỷ lệ $1/\sqrt{n}$, nên muốn giảm một nửa sai số phải **gấp 4 lần** cỡ mẫu; (2) CLT là lý do kiểm định t, z, hồi quy vẫn dùng được khi dữ liệu không chuẩn, miễn mẫu không quá nhỏ và không có ngoại lệ cực đoan.

CLT nói "đủ lớn", mà "đủ lớn" tùy mức lệch. Mô phỏng ở L1: tổng thể lệch rất mạnh (skew = 4,68), trung bình mẫu với $n=5$ vẫn lệch (skew = 2,89), $n=30$ còn 0,78, $n=200$ còn 0,32 và tỷ lệ trung bình mẫu nằm trong ±1,96 SE về gần 95% (0,9488).

### 2.4. Ước lượng và khoảng tin cậy (Confidence Interval)

**Vấn đề**: báo cáo "giá trị đơn trung bình là 110,7 nghìn" cho cảm giác chính xác giả tạo. Cách trung thực là cho **khoảng** các giá trị tham số có thể xảy ra.

$$\text{CI}_{95\%}(\mu) = \bar{x} \pm t^{*}_{n-1}\cdot \frac{s}{\sqrt{n}} \qquad\qquad \text{CI}(p) \approx \hat{p} \pm 1{,}96\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$$

**Diễn giải đúng**: "nếu lặp lại việc lấy mẫu và dựng khoảng theo cùng quy trình nhiều lần, khoảng 95% các khoảng như vậy chứa tham số thật." Đây là tính chất của **quy trình**, không phải "tham số có 95% xác suất nằm trong khoảng này" cho một khoảng đã tính (với cách hiểu cổ điển). Trong thực hành kinh doanh, đọc là "các giá trị nằm trong khoảng này đều tương thích với dữ liệu; các giá trị ngoài khoảng thì khó tương thích".

**Ba điều cần nhớ**: (i) khoảng **rộng** nghĩa là chưa biết chắc, bất kể p-value; (ii) khoảng cho cả **độ lớn** lẫn **hướng**, nên thông tin giàu hơn p-value; (iii) với tổng thể lệch và $n$ nhỏ, độ phủ thực tế thấp hơn danh nghĩa (mô phỏng L1: $n=10$ chỉ phủ ≈ 87%, $n=60$ ≈ 92%, đều dưới 95%), nên với dữ liệu lệch, kết hợp bootstrap (mục 2.11).

**Khoảng cho tỷ lệ**: công thức Wald ở trên kém khi $n$ nhỏ hoặc $p$ gần 0 hoặc 1 (có thể vượt ra ngoài [0, 1]). Dùng **Wilson** (E. B. Wilson, 1927):

$$\text{Wilson} = \frac{\hat{p} + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat{p}(1-\hat{p})}{n} + \frac{z^2}{4n^2}}}{1+\frac{z^2}{n}}$$

**Cỡ mẫu cho sai số biên $E$** (tỷ lệ): $n = z^2 p(1-p)/E^2$; nếu chưa biết $p$, lấy $p=0{,}5$ (xấu nhất). Muốn sai số ±3 điểm % cần ≈ 1.067 quan sát.

**Mã L1** (đã chạy, numpy/scipy, seed 42):

```python
import numpy as np
from scipy import stats
# ---------- 1. Ba phân phối hay gặp ----------
n, p = 40, 0.12                                   # 40 đơn/ngày, xác suất chốt 12%
print(f"Nhị thức(40, 0.12): TB={n*p:.2f}, SD={np.sqrt(n*p*(1-p)):.3f}, P(X>=8)={stats.binom.sf(7, n, p):.4f}, P(X=0)={stats.binom.pmf(0, n, p):.4f}")
lam = 6                                           # 6 khách/giờ
print(f"Poisson(6): P(X>=10)={stats.poisson.sf(9, lam):.4f}, P(X=0)={stats.poisson.pmf(0, lam):.4f}, P(X<=3)={stats.poisson.cdf(3, lam):.4f}")
mu, sd = 12, 2                                    # doanh thu ngày ~ N(12, 2^2) triệu đồng
print(f"Chuẩn(12, 2): P(>15)={stats.norm.sf(15, mu, sd):.4f}, P(<8)={stats.norm.cdf(8, mu, sd):.4f}, phân vị 95%={stats.norm.ppf(.95, mu, sd):.2f}")
print("Quy tắc 68-95-99.7:", [round(stats.norm.cdf(k)-stats.norm.cdf(-k), 4) for k in (1, 2, 3)])
# ---------- 1b. Bayes: tỷ lệ gian lận 2%, hệ thống bắt đúng 90%, báo nhầm 5% ----------
pf, tp, fp = 0.02, 0.90, 0.05
print(f"Bayes: P(gian lận | bị báo) = {tp*pf/(tp*pf+fp*(1-pf)):.4f}")
# ---------- 2. Định lý giới hạn trung tâm: tổng thể lệch phải mạnh ----------
rng = np.random.default_rng(42)
pop = rng.lognormal(mean=np.log(80), sigma=0.8, size=200_000)   # giá trị đơn (nghìn đồng), giả định minh họa
print(f"\nTổng thể: TB={pop.mean():.2f}, SD={pop.std():.2f}, độ lệch (skew)={stats.skew(pop):.2f}")
for n in (5, 30, 200):
    m = rng.choice(pop, size=(10000, n)).mean(1); z = (m-pop.mean())/(pop.std()/np.sqrt(n))
    print(f"n={n:>3}: skew của TB mẫu={stats.skew(m):.3f}, SD thực={m.std():.2f}, SE lý thuyết={pop.std()/np.sqrt(n):.2f}, tỷ lệ |z|<1.96={(abs(z)<1.96).mean():.4f}")
# ---------- 3. Khoảng tin cậy 95% cho trung bình, và độ phủ thực tế ----------
s = rng.choice(pop, size=60); xb, sdv = s.mean(), s.std(ddof=1); se = sdv/np.sqrt(60); t = stats.t.ppf(.975, 59)
print(f"\nMột mẫu n=60: TB={xb:.2f}, SD={sdv:.2f}, SE={se:.2f}, t*={t:.3f}, CI95=[{xb-t*se:.2f}, {xb+t*se:.2f}] (TB thật {pop.mean():.2f})")
for n in (10, 60):
    tt = stats.t.ppf(.975, n-1); c = 0
    for _ in range(5000):
        s = rng.choice(pop, size=n); se = s.std(ddof=1)/np.sqrt(n); c += (s.mean()-tt*se <= pop.mean() <= s.mean()+tt*se)
    print(f"Độ phủ thực tế của CI95 (tổng thể lệch phải), n={n}: {c/5000:.4f}")
# ---------- 4. Tỷ lệ: Wald và Wilson, cỡ mẫu cần cho sai số 3 điểm % ----------
x, N = 18, 150; ph = x/N; se = np.sqrt(ph*(1-ph)/N); z = 1.96
c = (ph+z*z/(2*N))/(1+z*z/N); h = z*np.sqrt(ph*(1-ph)/N+z*z/(4*N*N))/(1+z*z/N)
print(f"\n18/150 khách quay lại: p={ph:.3f}; Wald [{ph-z*se:.4f}, {ph+z*se:.4f}]; Wilson [{c-h:.4f}, {c+h:.4f}]")
print(f"Cỡ mẫu cho sai số ±3 điểm % (p=0.5): {1.96**2*.25/.03**2:.0f}")
```

Kết quả chạy:

```
Nhị thức(40, 0.12): TB=4.80, SD=2.055, P(X>=8)=0.0996, P(X=0)=0.0060
Poisson(6): P(X>=10)=0.0839, P(X=0)=0.0025, P(X<=3)=0.1512
Chuẩn(12, 2): P(>15)=0.0668, P(<8)=0.0228, phân vị 95%=15.29
Quy tắc 68-95-99.7: [0.6827, 0.9545, 0.9973]
Bayes: P(gian lận | bị báo) = 0.2687

Tổng thể: TB=110.45, SD=107.06, độ lệch (skew)=4.68
n=  5: skew của TB mẫu=2.894, SD thực=49.20, SE lý thuyết=47.88, tỷ lệ |z|<1.96=0.9579
n= 30: skew của TB mẫu=0.784, SD thực=19.60, SE lý thuyết=19.55, tỷ lệ |z|<1.96=0.9560
n=200: skew của TB mẫu=0.316, SD thực=7.56, SE lý thuyết=7.57, tỷ lệ |z|<1.96=0.9488

Một mẫu n=60: TB=110.67, SD=102.55, SE=13.24, t*=2.001, CI95=[84.18, 137.16] (TB thật 110.45)
Độ phủ thực tế của CI95 (tổng thể lệch phải), n=10: 0.8738
Độ phủ thực tế của CI95 (tổng thể lệch phải), n=60: 0.9186

18/150 khách quay lại: p=0.120; Wald [0.0680, 0.1720]; Wilson [0.0773, 0.1817]
Cỡ mẫu cho sai số ±3 điểm % (p=0.5): 1067
```

**Đọc kết quả**: (a) Nhị thức: kỳ vọng 4,8 đơn chốt/ngày, quan sát ≥ 8 đơn chỉ xảy ra khoảng 10% số ngày, nên một ngày 8 đơn **chưa đủ** để kết luận "chiến dịch hiệu quả". (b) Poisson: ngày có ≥ 10 khách trong một giờ xảy ra ≈ 8,4% số giờ, tức *bình thường*, không nên vội tăng ca. (c) CI cho 18/150: Wilson [7,7%; 18,2%] hơi lệch phải và tránh sai số của Wald [6,8%; 17,2%]. (d) CI trung bình giá trị đơn từ 60 đơn rộng [84,2; 137,2], tức ±24%: mẫu 60 đơn lệch phải **chưa cho ước lượng chắc**.

### 2.5. Kiểm định giả thuyết: logic, p-value, sai lầm, power, effect size

#### 2.5.1. Vì sao có "giả thuyết không" (H0)

**Vấn đề**: không thể chứng minh trực tiếp "chương trình khuyến mãi có hiệu quả" vì mọi con số đều dao động. Ta làm ngược, theo logic phản chứng có xác suất: giả sử **không có hiệu quả** (giả thuyết không, $H_0$), rồi hỏi "nếu thật sự không có gì, dữ liệu **mạnh như thế này hoặc hơn** xảy ra với khả năng bao nhiêu?" Khả năng đó là **p-value**. Khả năng quá nhỏ thì ta nghi ngờ $H_0$.

| Thành phần | Ý nghĩa | Ví dụ |
|---|---|---|
| $H_0$ (giả thuyết không) | "Không khác biệt / không ảnh hưởng" | $\mu_B = \mu_A$ |
| $H_1$ (đối thuyết) | Điều ta nghi ngờ | $\mu_B \ne \mu_A$ (hai phía) hoặc $\mu_B > \mu_A$ (một phía) |
| Thống kê kiểm định | Đo "dữ liệu lệch khỏi $H_0$ bao nhiêu SE" | $t = (\bar{x}_B-\bar{x}_A)/SE$ |
| **p-value** | $P(\text{dữ liệu cực đoan như quan sát hoặc hơn} \mid H_0 \text{ đúng})$ | $p=0{,}0007$ |
| Mức ý nghĩa $\alpha$ | Ngưỡng ta chấp nhận sai lầm loại I, đặt **trước** khi xem dữ liệu | thường 0,05 |

#### 2.5.2. Hai loại sai lầm và power (Neyman–Pearson)

```
                       Thực tế: H0 đúng            Thực tế: H1 đúng
                       (không có hiệu quả)         (có hiệu quả thật)
 Bác bỏ H0        │  SAI LẦM LOẠI I (α)         │  Quyết định đúng
 ("có hiệu quả")  │  dương tính giả             │  xác suất = POWER = 1 - β
 ─────────────────┼─────────────────────────────┼──────────────────────────
 Không bác bỏ H0  │  Quyết định đúng            │  SAI LẦM LOẠI II (β)
 ("chưa đủ bằng   │                             │  âm tính giả (bỏ lỡ cơ hội)
  chứng")
```

- **Loại I (α)**: khuyến mãi vô dụng nhưng ta kết luận là hiệu quả, rồi chi tiền mở rộng. Ta chủ động đặt α (thường 5%).
- **Loại II (β)** và **power = 1 − β**: khuyến mãi có hiệu quả nhưng mẫu quá nhỏ nên không phát hiện. Power phụ thuộc: (1) độ lớn hiệu ứng thật, (2) cỡ mẫu, (3) độ nhiễu, (4) α. Quy ước 80% là mức tối thiểu thường dùng.
- Hai sai lầm **đánh đổi nhau**: hạ α thì β tăng nếu giữ nguyên mẫu.
- "Không bác bỏ $H_0$" **không** có nghĩa "không có hiệu quả": có thể chỉ là power thấp. Với $d=0{,}3$ và 48 người mỗi nhóm, power chỉ ≈ 31% (kết quả L2), tức 7 lần trong 10 ta bỏ lỡ hiệu ứng thật.

#### 2.5.3. Effect size: "có ý nghĩa thống kê" khác "có ý nghĩa kinh doanh"

Với mẫu đủ lớn, mọi chênh lệch nhỏ đến đâu cũng có p nhỏ. Vì vậy phải đi kèm **độ lớn hiệu ứng (effect size)**:

| Chỉ số | Công thức | Dùng khi | Quy ước tham khảo (Cohen) |
|---|---|---|---|
| Chênh lệch tuyệt đối + CI | $\bar{x}_B-\bar{x}_A$ | Luôn nên báo (đơn vị kinh doanh: nghìn đồng, điểm %) | Không có ngưỡng chung, tùy ngữ cảnh |
| Cohen's $d$ | $d=\dfrac{\bar{x}_1-\bar{x}_2}{s_p}$, $s_p$ = độ lệch chuẩn gộp | So 2 trung bình | 0,2 nhỏ, 0,5 vừa, 0,8 lớn |
| Cohen's $h$ | $h = 2\arcsin\sqrt{p_1}-2\arcsin\sqrt{p_2}$ | So 2 tỷ lệ | giống $d$ |
| $\eta^2$ | $SS_{\text{giữa nhóm}}/SS_{\text{tổng}}$ | ANOVA | 0,01 nhỏ; 0,06 vừa; 0,14 lớn |
| Cramér's $V$ | $\sqrt{\chi^2/(N\cdot\min(r-1,c-1))}$ | Chi-bình phương | tùy bậc tự do |
| $R^2$ | Mục 2.9 | Hồi quy | Không có ngưỡng "tốt" chung |

Ngưỡng của Cohen chỉ là điểm tham chiếu khi chưa có gì khác. Ở kinh doanh, hãy quy ra **tiền**: chênh 21,3 nghìn đồng/đơn × số đơn/tháng = bao nhiêu triệu? Đáng làm không so với chi phí?

#### 2.5.4. Quan hệ giữa khoảng tin cậy và kiểm định

Kiểm định hai phía mức 5% bác bỏ $H_0:\ \theta=\theta_0$ **khi và chỉ khi** $\theta_0$ nằm ngoài CI 95%. Vì thế CI cho **mọi** thông tin của p-value cộng thêm độ lớn và độ chính xác. Khi báo cáo, ưu tiên: "chênh lệch 21,3 nghìn/đơn, CI 95% [9,3; 33,2], p < 0,001" hơn là chỉ viết "p < 0,05".

### 2.6. Các kiểm định thường dùng và cách chọn

#### 2.6.1. Bảng chọn phép kiểm

| Câu hỏi | Dữ liệu | Phép kiểm tham số | Phương án phi tham số/ khi không đủ giả định |
|---|---|---|---|
| 1 trung bình so với giá trị cho trước | liên tục | t một mẫu | Wilcoxon một mẫu (dấu hạng) |
| 2 trung bình, **hai nhóm độc lập** | liên tục | **Welch t** (mặc định), Student t (nếu phương sai bằng nhau) | Mann–Whitney U |
| 2 trung bình, **cùng đối tượng đo hai lần** | liên tục, cặp | t ghép cặp | Wilcoxon dấu hạng cặp |
| 2 tỷ lệ độc lập | nhị phân | z hai tỷ lệ | Fisher exact (ô nhỏ) |
| Quan hệ giữa hai biến phân loại | đếm | chi-bình phương độc lập | Fisher exact |
| ≥ 3 trung bình | liên tục | ANOVA một yếu tố + kiểm định sau (Tukey) | Kruskal–Wallis |
| Quan hệ giữa các biến, kiểm soát nhiễu | liên tục/phân loại | Hồi quy tuyến tính (mục 2.9) | Bootstrap, hồi quy bền vững |
| Kết quả 0/1 theo nhiều yếu tố | nhị phân | Hồi quy logistic (mục 2.10) | |

**Vì sao mặc định dùng Welch**: Student t giả định hai nhóm có cùng phương sai; Welch (B. L. Welch, 1947) không cần giả định đó và gần như không mất gì khi phương sai bằng nhau. Kiểm tra phương sai bằng kiểm định sơ bộ rồi mới chọn phép kiểm làm tăng sai số tổng thể, nên cách an toàn là **luôn dùng Welch**.

#### 2.6.2. Công thức cốt lõi

| Phép kiểm | Thống kê | SE | Phân phối dưới $H_0$ |
|---|---|---|---|
| t một mẫu | $t=\dfrac{\bar{x}-\mu_0}{s/\sqrt{n}}$ | $s/\sqrt{n}$ | $t_{n-1}$ |
| Welch t | $t=\dfrac{\bar{x}_1-\bar{x}_2}{SE}$ | $\sqrt{\dfrac{s_1^2}{n_1}+\dfrac{s_2^2}{n_2}}$ | $t$ với df Welch–Satterthwaite |
| t ghép cặp | $t=\dfrac{\bar{d}}{s_d/\sqrt{n}}$ ($d_i$ = hiệu từng cặp) | $s_d/\sqrt{n}$ | $t_{n-1}$ |
| z hai tỷ lệ | $z=\dfrac{\hat{p}_1-\hat{p}_2}{\sqrt{\hat{p}(1-\hat{p})(\frac1{n_1}+\frac1{n_2})}}$, $\hat{p}$ gộp | | $N(0,1)$ |
| Chi-bình phương | $\chi^2=\sum\dfrac{(O-E)^2}{E}$, $E=\dfrac{\text{tổng hàng}\times\text{tổng cột}}{N}$ | | $\chi^2_{(r-1)(c-1)}$ |
| ANOVA | $F=\dfrac{MS_{\text{giữa}}}{MS_{\text{trong}}}$ | | $F_{k-1,\,N-k}$ |

**Vì sao ghép cặp mạnh hơn** khi dữ liệu thật sự là cặp: nó lấy hiệu từng cặp nên **loại bỏ sai khác giữa các cá nhân** (người bán giỏi luôn giỏi). Ở L2, cùng dữ liệu 12 nhân viên, t ghép cặp cho p = 0,139 còn dùng nhầm t độc lập cho p = 0,649: chọn sai phép kiểm làm mất đi gần hết bằng chứng.

**Vì sao ANOVA thay vì nhiều t**: so 3 chi nhánh cần 3 phép kiểm cặp; mỗi phép α = 5% làm sai lầm loại I tổng cộng tăng (mục 2.8). ANOVA kiểm tra "có ít nhất một nhóm khác" bằng **một** phép F, rồi mới tìm cặp nào khác (Tukey).

#### 2.6.3. Ví dụ chạy và kết quả

**Mã L2** (đã chạy, seed 7 cho dữ liệu giả lập, seed 11 cho mục so sánh nhiều lần; mọi dữ liệu là giả định minh họa):

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(7)
# ---------- 1. Welch t: giá trị đơn (nghìn đồng) chi nhánh A và B ----------
A = rng.normal(95, 28, 48).round(0); B = rng.normal(108, 40, 52).round(0)
r = stats.ttest_ind(B, A, equal_var=False)
d = B.mean()-A.mean(); se = np.sqrt(A.var(ddof=1)/A.size + B.var(ddof=1)/B.size); tc = stats.t.ppf(.975, r.df)
sp = np.sqrt(((A.size-1)*A.var(ddof=1)+(B.size-1)*B.var(ddof=1))/(A.size+B.size-2))
print(f"A: TB {A.mean():.2f}, SD {A.std(ddof=1):.2f}, n={A.size} | B: TB {B.mean():.2f}, SD {B.std(ddof=1):.2f}, n={B.size}")
print(f"Welch: chênh {d:.2f}, SE {se:.2f}, t={r.statistic:.3f}, df={r.df:.1f}, p={r.pvalue:.5f}, CI95 [{d-tc*se:.2f}, {d+tc*se:.2f}], Cohen d={d/sp:.3f}")
print(f"Student (gộp phương sai): p={stats.ttest_ind(B, A).pvalue:.5f}")
# ---------- 2. t ghép cặp: doanh số tuần (triệu đồng) của 12 nhân viên trước/sau đào tạo ----------
bef = rng.normal(40, 8, 12).round(1); aft = (bef + rng.normal(2.5, 3.5, 12)).round(1); dd = aft-bef
rp = stats.ttest_rel(aft, bef); se = dd.std(ddof=1)/np.sqrt(12); tc = stats.t.ppf(.975, 11)
print(f"\nGhép cặp: chênh TB {dd.mean():.3f}, SD chênh {dd.std(ddof=1):.3f}, t={rp.statistic:.3f}, p={rp.pvalue:.4f}, CI95 [{dd.mean()-tc*se:.3f}, {dd.mean()+tc*se:.3f}], dz={dd.mean()/dd.std(ddof=1):.3f}")
print(f"Nếu dùng nhầm t độc lập: p={stats.ttest_ind(aft, bef, equal_var=False).pvalue:.4f} | Wilcoxon cặp: p={stats.wilcoxon(aft, bef).pvalue:.4f}")
# ---------- 3. z cho hai tỷ lệ: khách quay lại theo kênh ----------
x1, n1, x2, n2 = 62, 400, 40, 380; p1, p2 = x1/n1, x2/n2; pp = (x1+x2)/(n1+n2)
z = (p1-p2)/np.sqrt(pp*(1-pp)*(1/n1+1/n2)); se = np.sqrt(p1*(1-p1)/n1 + p2*(1-p2)/n2)
print(f"\nZalo {p1:.3f} vs Facebook {p2:.3f}; tỷ lệ gộp {pp:.4f}; z={z:.3f}, p={2*stats.norm.sf(abs(z)):.4f}; CI95 chênh [{p1-p2-1.96*se:.4f}, {p1-p2+1.96*se:.4f}]; Cohen h={2*np.arcsin(np.sqrt(p1))-2*np.arcsin(np.sqrt(p2)):.3f}")
# ---------- 4. Chi-bình phương: 3 kênh x (quay lại / không) ----------
obs = np.array([[62, 338], [40, 340], [30, 170]])
chi2, p, dof, exp = stats.chi2_contingency(obs, correction=False)
print(f"\nChi2={chi2:.3f}, df={dof}, p={p:.4f}, Cramér V={np.sqrt(chi2/(obs.sum()*(min(obs.shape)-1))):.3f}")
print("Kỳ vọng:\n", exp.round(2)); print("Phần dư chuẩn hóa:\n", ((obs-exp)/np.sqrt(exp)).round(2))
# ---------- 5. ANOVA 1 yếu tố: doanh thu ngày (triệu) của 3 chi nhánh, 30 ngày mỗi nơi ----------
g1 = rng.normal(12, 2.5, 30); g2 = rng.normal(13.2, 2.5, 30); g3 = rng.normal(12.4, 2.5, 30)
F, pf = stats.f_oneway(g1, g2, g3); allv = np.concatenate([g1, g2, g3])
eta2 = sum(30*(g.mean()-allv.mean())**2 for g in (g1, g2, g3))/((allv-allv.mean())**2).sum()
print(f"\nTB: {g1.mean():.2f} / {g2.mean():.2f} / {g3.mean():.2f}; F={F:.3f}, p={pf:.4f}, eta^2={eta2:.4f}; Kruskal p={stats.kruskal(g1, g2, g3).pvalue:.4f}")
# ---------- 6. Mann-Whitney: thời gian giao hàng (phút), lệch phải ----------
X = rng.lognormal(np.log(30), 0.5, 40); Y = rng.lognormal(np.log(36), 0.5, 40)
mw = stats.mannwhitneyu(Y, X, alternative='two-sided')
print(f"\nTrung vị X {np.median(X):.2f}, Y {np.median(Y):.2f}; TB X {X.mean():.2f}, Y {Y.mean():.2f}; MWU U={mw.statistic:.0f}, p={mw.pvalue:.5f}; P(Y>X)={mw.statistic/(40*40):.3f}; Welch p={stats.ttest_ind(Y, X, equal_var=False).pvalue:.5f}")
# ---------- 7. Power: cỡ mẫu mỗi nhóm cho power 80% (t hai mẫu, alpha 5%) ----------
def power(d, n, alpha=.05):
    df = 2*n-2; nc = d*np.sqrt(n/2); tc = stats.t.ppf(1-alpha/2, df)
    return stats.nct.sf(tc, df, nc) + stats.nct.cdf(-tc, df, nc)
print("\nd  | n mỗi nhóm cho power 80% | power khi n=30")
for dv in (.2, .5, .8):
    n = 2
    while power(dv, n) < .8: n += 1
    print(f"{dv} | {n:>4} | {power(dv, 30):.3f}")
print(f"Power khi d=0.3, n=48/nhóm: {power(.3, 48):.3f}")
# ---------- 8. So sánh nhiều lần: 20 chỉ số, 3 chỉ số có hiệu ứng thật ----------
rng = np.random.default_rng(11); m = 20; ps = []
for i in range(m):
    eff = 0.9 if i < 3 else 0.0
    ps.append(stats.ttest_ind(rng.normal(eff, 1, 60), rng.normal(0, 1, 60)).pvalue)
ps = np.array(ps); o = np.argsort(ps)
bonf = np.minimum(ps*m, 1); holm = np.empty(m); run = 0
for k, i in enumerate(o): run = max(run, (m-k)*ps[i]); holm[i] = min(run, 1)
bh = np.empty(m); mn = 1
for k in range(m-1, -1, -1): i = o[k]; mn = min(mn, ps[i]*m/(k+1)); bh[i] = mn
print("\nChỉ số | p thô | Bonferroni | Holm | BH (FDR)")
for i in o[:6]: print(f"#{i:<5} | {ps[i]:.2e} | {bonf[i]:.2e} | {holm[i]:.2e} | {bh[i]:.2e}")
print("p<0.05 thô:", sorted(np.where(ps < .05)[0].tolist()), "| sau Bonferroni:", sorted(np.where(bonf < .05)[0].tolist()), "| Holm:", sorted(np.where(holm < .05)[0].tolist()), "| BH:", sorted(np.where(bh < .05)[0].tolist()))
print("FWER lý thuyết khi 20 phép kiểm độc lập, alpha=5%:", round(1-.95**20, 4))
```

Kết quả chạy:

```
A: TB 85.69, SD 23.70, n=48 | B: TB 106.94, SD 35.72, n=52
Welch: chênh 21.25, SE 6.02, t=3.530, df=89.2, p=0.00066, CI95 [9.29, 33.22], Cohen d=0.696
Student (gộp phương sai): p=0.00076

Ghép cặp: chênh TB 1.275, SD chênh 2.768, t=1.596, p=0.1388, CI95 [-0.484, 3.034], dz=0.461
Nếu dùng nhầm t độc lập: p=0.6488 | Wilcoxon cặp: p=0.1514

Zalo 0.155 vs Facebook 0.105; tỷ lệ gộp 0.1308; z=2.059, p=0.0395; CI95 chênh [0.0027, 0.0967]; Cohen h=0.148

Chi2=4.641, df=2, p=0.0982, Cramér V=0.069
Kỳ vọng:
 [[ 53.88 346.12]
 [ 51.18 328.82]
 [ 26.94 173.06]]
Phần dư chuẩn hóa:
 [[ 1.11 -0.44]
 [-1.56  0.62]
 [ 0.59 -0.23]]

TB: 11.59 / 12.59 / 12.77; F=2.161, p=0.1213, eta^2=0.0473; Kruskal p=0.1115

Trung vị X 28.14, Y 36.79; TB X 28.39, Y 40.94; MWU U=1150, p=0.00077; P(Y>X)=0.719; Welch p=0.00122

d  | n mỗi nhóm cho power 80% | power khi n=30
0.2 |  394 | 0.119
0.5 |   64 | 0.478
0.8 |   26 | 0.861
Power khi d=0.3, n=48/nhóm: 0.307

Chỉ số | p thô | Bonferroni | Holm | BH (FDR)
#1     | 1.44e-09 | 2.88e-08 | 2.88e-08 | 2.88e-08
#2     | 5.09e-05 | 1.02e-03 | 9.68e-04 | 5.09e-04
#0     | 8.65e-05 | 1.73e-03 | 1.56e-03 | 5.77e-04
#15    | 4.02e-02 | 8.05e-01 | 6.84e-01 | 2.01e-01
#8     | 7.59e-02 | 1.00e+00 | 1.00e+00 | 3.03e-01
#9     | 1.43e-01 | 1.00e+00 | 1.00e+00 | 4.78e-01
p<0.05 thô: [0, 1, 2, 15] | sau Bonferroni: [0, 1, 2] | Holm: [0, 1, 2] | BH: [0, 1, 2]
FWER lý thuyết khi 20 phép kiểm độc lập, alpha=5%: 0.6415
```

**Diễn giải từng phép kiểm**:

1. **Welch (hai chi nhánh)**: B hơn A 21,25 nghìn đồng/đơn (SE 6,02; $t=21{,}25/6{,}02=3{,}53$; df ≈ 89,2). p = 0,00066 và CI95 [9,3; 33,2] không chứa 0. Cohen $d=0{,}70$ (vừa–lớn). Cả khoảng đều dương: đủ chắc để nói B cao hơn, nhưng độ lớn có thể từ 9 đến 33 nghìn: đừng ghi một con số duy nhất vào kế hoạch.
2. **Ghép cặp (đào tạo nhân viên)**: tăng 1,275 triệu/tuần (SD chênh 2,77), $t=1{,}596$, p = 0,139, CI [−0,48; 3,03] chứa 0. **Không bác bỏ $H_0$ nhưng đây không phải bằng chứng "đào tạo vô ích"**: $d_z=0{,}46$ (vừa) và n = 12 quá nhỏ.
3. **z hai tỷ lệ**: Zalo 15,5% (62/400) so Facebook 10,5% (40/380), $z=2{,}06$, p = 0,0395, CI chênh [0,3; 9,7] điểm %. p sát 0,05 và CI gần chạm 0: bằng chứng **yếu**; $h=0{,}15$ (nhỏ).
4. **Chi-bình phương 3 kênh**: $\chi^2=4{,}64$, df = 2, p = 0,098, Cramér's V = 0,069 (rất nhỏ). Phần dư chuẩn hóa lớn nhất −1,56 (ô "Facebook quay lại"), vẫn dưới 2: không ô nào gây bất thường.
5. **ANOVA 3 chi nhánh**: TB 11,59 / 12,59 / 12,77 triệu; $F=2{,}16$, p = 0,121, $\eta^2=0{,}047$. Khác biệt giữa các chi nhánh **chưa đủ** để loại trừ may rủi (Kruskal p = 0,112 cùng kết luận). Với ANOVA không đáng kể thì **không** chạy tiếp so cặp (sẽ là "săn" p-value).
6. **Mann–Whitney (thời gian giao hàng, lệch phải)**: trung vị 28,1 vs 36,8 phút, U = 1.150, p = 0,0008; xác suất "một lần giao ngẫu nhiên của Y chậm hơn X" là 0,719 (đây là effect size của phép kiểm hạng).
7. **Power**: để phát hiện $d=0{,}2$ (nhỏ) cần ≈ 394 người/nhóm; $d=0{,}5$ cần 64; $d=0{,}8$ cần 26. Ở n=30/nhóm power chỉ 12%, 48% và 86%.
8. **So sánh nhiều lần**: xem 2.8.

#### 2.6.4. Phi tham số: khi nào và đánh đổi gì

Mann–Whitney không so trung bình mà so **xác suất** một quan sát từ nhóm này lớn hơn nhóm kia (dựa trên hạng), nên chịu được ngoại lệ và dữ liệu lệch. Đánh đổi: hơi kém power khi dữ liệu thật sự chuẩn (khoảng 95%), và kết luận là về "xu hướng lớn hơn" chứ không về chênh lệch trung bình bằng tiền. Dùng khi: dữ liệu thứ bậc (thang 1–5), mẫu nhỏ và rất lệch, có ngoại lệ không thể loại. Với mẫu lớn và dữ liệu doanh thu, thường **bootstrap trung bình/trung vị** (2.11) hợp lý hơn.

### 2.7. Kiểm tra giả định trước khi tin kết quả

| Phép kiểm | Giả định chính | Cách kiểm tra | Nếu vi phạm |
|---|---|---|---|
| t, ANOVA | Quan sát **độc lập**; trung bình xấp xỉ chuẩn (CLT) | Thiết kế dữ liệu; biểu đồ phân phối; cỡ mẫu | Dữ liệu lặp (cùng khách nhiều đơn): gộp theo khách hoặc dùng mô hình cụm; bootstrap/phi tham số |
| Welch t | Không cần phương sai bằng nhau | | |
| Chi-bình phương | Tần số kỳ vọng mỗi ô ≥ 5 | Xem bảng $E$ | Gộp ô hoặc Fisher exact |
| z tỷ lệ | $n\hat{p}$ và $n(1-\hat{p})$ ≥ 10 | | Wilson, Fisher |
| Hồi quy | Mục 2.9.5 | Phần dư | Biến đổi, SE bền vững, thêm biến |

**Độc lập là giả định bị vi phạm nhiều nhất ở SME**: 400 đơn có thể chỉ từ 120 khách quen; coi 400 như 400 quan sát độc lập làm SE quá nhỏ, p quá đẹp. Đơn vị phân tích nên là khách hoặc ngày, tùy câu hỏi.

### 2.8. Nhiều phép kiểm cùng lúc: Bonferroni, Holm, FDR

**Vấn đề**: một dashboard 20 chỉ số, mỗi chỉ số kiểm ở α = 5%. Nếu **không chỉ số nào** thật sự thay đổi, xác suất có **ít nhất một** chỉ số "có ý nghĩa" là:

$$P(\ge 1 \text{ dương tính giả}) = 1-(1-\alpha)^m = 1-0{,}95^{20} \approx 0{,}64$$

Tức là "nhìn đủ nhiều thì thế nào cũng thấy gì đó" (mô phỏng ở L4 cho 0,646). Đây là nền tảng của p-hacking (mục 2.12).

| Phương pháp | Cách làm | Kiểm soát | Khi dùng |
|---|---|---|---|
| **Bonferroni** | Dùng ngưỡng $\alpha/m$, hay nhân p với $m$ | Tỷ lệ sai lầm cả họ (FWER) | Ít phép kiểm; hậu quả sai rất đắt; đơn giản nhất nhưng **bảo thủ** |
| **Holm** (1979) | Sắp p tăng dần $p_{(1)}\le\dots\le p_{(m)}$; p hiệu chỉnh $=\max_{j\le i}(m-j+1)p_{(j)}$ | FWER | **Luôn tốt hơn hoặc bằng Bonferroni**, nên dùng thay nó |
| **Benjamini–Hochberg** (1995) | p hiệu chỉnh $=\min_{j\ge i}\dfrac{m}{j}p_{(j)}$ | **Tỷ lệ phát hiện sai (FDR)**: trong các kết quả "có ý nghĩa", tỷ lệ sai kỳ vọng ≤ $q$ | Khám phá nhiều chỉ số/nhiều phân khúc; chấp nhận vài phát hiện sai để không bỏ sót |

**Ví dụ ở L2**: 20 chỉ số, 3 chỉ số có hiệu ứng thật ($d=0{,}9$). Thô: bốn chỉ số có p < 0,05 (#0, #1, #2 và #15 với p = 0,040, chỉ số **không** có hiệu ứng thật). Bonferroni, Holm và BH đều giữ lại đúng #0, #1, #2 và loại #15 (p hiệu chỉnh: 0,805; 0,684; 0,201). Kết luận: khi báo cáo nhiều chỉ số, **ghi rõ số phép kiểm đã xem**, và hiệu chỉnh nếu cần quyết định.

Cách đơn giản nhất để tránh vấn đề: **chọn trước một chỉ số chính** (primary metric); các chỉ số còn lại chỉ để tham khảo/khám phá (nguyên tắc dùng thêm ở file 08).

### 2.9. Hồi quy tuyến tính

#### 2.9.1. Vấn đề và logic: tách đóng góp của nhiều yếu tố

**Vấn đề**: doanh thu ngày phụ thuộc đồng thời vào quảng cáo, cuối tuần, khuyến mãi, giá. So sánh từng cặp (kiểm định t) không tách được: cuối tuần ta chi quảng cáo nhiều hơn, nên doanh thu cao hơn là do quảng cáo hay do cuối tuần? **Hồi quy bội** ước lượng tác động của *từng biến khi giữ các biến còn lại không đổi* (ceteris paribus thống kê).

$$y_i = \beta_0 + \beta_1 x_{i1} + \dots + \beta_k x_{ik} + \varepsilon_i \quad\Longleftrightarrow\quad \mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}$$

#### 2.9.2. OLS: vì sao "bình phương tối thiểu"

Chọn $\hat{\boldsymbol\beta}$ làm **tổng bình phương phần dư** nhỏ nhất, $\sum e_i^2 = \sum (y_i-\hat{y}_i)^2$. Lý do dùng bình phương (Legendre 1805, Gauss): (1) triệt tiêu dấu (sai lệch dương/âm không bù nhau); (2) phạt nặng sai lệch lớn; (3) có nghiệm đóng; (4) với sai số chuẩn là ước lượng hợp lý cực đại. Nghiệm:

$$\hat{\boldsymbol\beta}=(\mathbf{X}^{\top}\mathbf{X})^{-1}\mathbf{X}^{\top}\mathbf{y}, \qquad s^2=\frac{\sum e_i^2}{n-k}, \qquad \widehat{\text{Var}}(\hat{\boldsymbol\beta})=s^2(\mathbf{X}^{\top}\mathbf{X})^{-1}$$

Trong đó $k$ = số tham số (kể cả hằng số), $n-k$ là bậc tự do của phần dư. Căn bậc hai các phần tử đường chéo của $\widehat{\text{Var}}$ là **sai số chuẩn** $SE(\hat\beta_j)$; $t_j=\hat\beta_j/SE(\hat\beta_j)$ kiểm $H_0:\beta_j=0$ với $t_{n-k}$.

#### 2.9.3. Các chỉ số tóm tắt mô hình

| Chỉ số | Công thức | Ý nghĩa và lưu ý |
|---|---|---|
| $R^2$ | $1-\dfrac{SSE}{SST}$ | Tỷ lệ biến thiên của $y$ mà mô hình giải thích **trong mẫu**. Thêm *bất kỳ* biến nào cũng không làm $R^2$ giảm, kể cả biến vô nghĩa |
| $R^2$ hiệu chỉnh | $1-(1-R^2)\dfrac{n-1}{n-k}$ | Phạt số biến; giảm nếu thêm biến không đáng |
| Sai số chuẩn của phần dư $s$ | $\sqrt{SSE/(n-k)}$ | Độ lệch điển hình của dự đoán, **cùng đơn vị với $y$** (hữu ích hơn $R^2$ để đánh giá sai số kinh doanh) |
| F toàn mô hình | $\dfrac{(SST-SSE)/(k-1)}{SSE/(n-k)}$ | $H_0$: mọi hệ số (trừ hằng số) = 0 |
| F lồng nhau | $\dfrac{(SSE_{\text{nhỏ}}-SSE_{\text{lớn}})/q}{SSE_{\text{lớn}}/(n-k)}$ | Kiểm $q$ biến thêm vào có đáng không |

$R^2$ **không phải** thước đo "mô hình tốt": $R^2$ cao có thể do quan hệ giả (mục 2.12), $R^2$ thấp vẫn có thể có hệ số hữu ích. Nó cũng không nói mô hình dự đoán tốt ngoài mẫu (xem file 03, mục chia train/test).

#### 2.9.4. Biến giả (dummy) và tương tác

- **Biến giả** (0/1) đưa yếu tố phân loại vào mô hình, ví dụ cuối tuần = 1, ngày thường = 0. Hệ số của nó là **chênh lệch trung bình so với nhóm gốc** khi giữ các biến khác không đổi. Với biến có $m$ nhóm cần $m-1$ biến giả (nhóm còn lại là nhóm gốc); dùng đủ $m$ biến cùng với hằng số gây đa cộng tuyến hoàn hảo ("bẫy biến giả").
- **Tương tác** $x_1\times x_2$: cho phép tác động của $x_1$ **thay đổi** tùy mức của $x_2$ (khuyến mãi mạnh hơn vào cuối tuần?). Hệ số tương tác cho biết phần chênh lệch thêm; khi thêm tương tác phải đọc hệ số chính với điều kiện biến kia = 0.

#### 2.9.5. Giả định và chẩn đoán phần dư (LINE)

| Giả định | Nếu vi phạm | Cách kiểm tra | Cách xử lý |
|---|---|---|---|
| **L**inearity: quan hệ đúng dạng tuyến tính | Hệ số sai/tác động trung bình đánh lừa | Phần dư vs giá trị dự đoán: có đường cong? | Biến đổi (log), thêm bình phương, thêm tương tác |
| **I**ndependence: sai số độc lập | SE quá nhỏ, p quá đẹp (chuỗi thời gian, dữ liệu theo khách) | Durbin–Watson ≈ 2 là ổn (cho chuỗi thời gian), thiết kế dữ liệu | Mô hình chuỗi thời gian, SE theo cụm |
| **N**ormality: sai số xấp xỉ chuẩn | Quan trọng chủ yếu với CI/khoảng dự báo ở mẫu nhỏ (CLT che bớt) | Shapiro–Wilk, Q–Q plot | Mẫu lớn thì ít lo; bootstrap |
| **E**qual variance (đồng phương sai) | Hệ số vẫn **không chệch** nhưng **SE sai**; khoảng dự báo sai | Biểu đồ phần dư; Breusch–Pagan | **SE bền vững (HC)**, biến đổi log |

Ngoài LINE: (i) **không có ngoại lệ/đòn bẩy lớn** làm lệch hồi quy; (ii) **không đa cộng tuyến nặng**; (iii) **không bỏ sót biến gây nhiễu** (đây là rủi ro lớn nhất cho diễn giải nhân quả).

**Đa cộng tuyến và VIF**: khi hai biến giải thích gần như cùng thông tin (quảng cáo và lượt tiếp cận), mô hình không phân biệt được ai đóng góp, nên SE các hệ số phình ra dù dự đoán tổng thể vẫn tốt. VIF của biến $j$:

$$VIF_j=\frac{1}{1-R_j^2}$$

với $R_j^2$ là $R^2$ khi hồi quy biến $j$ lên các biến giải thích còn lại. $SE$ nở ra khoảng $\sqrt{VIF}$ lần: VIF = 20 thì SE gấp ≈ 4,5 lần. Quy ước: VIF > 5 cần chú ý, > 10 là nghiêm trọng. Cách xử lý: bỏ/gộp biến trùng thông tin, hoặc chấp nhận nếu chỉ cần dự đoán.

#### 2.9.6. Ví dụ đầy đủ bằng numpy: doanh thu ngày của một cửa hàng trà (mã đã chạy)

**Bối cảnh (giả định minh họa)**: 180 ngày dữ liệu giả lập (seed 2026). Doanh thu ngày (triệu đồng) phụ thuộc: chi quảng cáo `ads` (triệu/ngày, chi nhiều hơn vào cuối tuần), `weekend`, `promo` (ngày có khuyến mãi), `price` (giá TB/ly, nghìn đồng). Nhiễu cuối tuần lớn hơn ngày thường. Ta cố ý sinh dữ liệu **có** ba cái bẫy: bỏ sót biến, đa cộng tuyến (`reach`), phương sai không đổi bị vi phạm; hệ số "thật" biết trước (ads 0,9; weekend 3,0; promo 1,5; tương tác promo×weekend 1,0; price −0,25) để so với ước lượng.

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(2026)
# ---------- 1. Dữ liệu giả lập (giả định minh họa): 180 ngày bán hàng của một cửa hàng trà ----------
n = 180
day = np.arange(n)
weekend = ((day % 7) >= 5).astype(float)                    # T7, CN
promo = (rng.random(n) < 0.25).astype(float)                # ngày có khuyến mãi
ads = np.clip(rng.normal(2.0, 0.6, n) + 0.8*weekend, 0.3, None)   # chi quảng cáo (triệu đồng/ngày), cuối tuần chi nhiều hơn
reach = 40*ads + rng.normal(0, 6, n)                        # lượt tiếp cận (nghìn), gần như đồng biến với ads
price = rng.normal(35, 2, n)                                # giá trung bình/ly (nghìn đồng)
noise = rng.normal(0, 1.6, n) * (1 + 0.5*weekend)           # nhiễu: cuối tuần dao động mạnh hơn (phương sai không đổi bị vi phạm)
rev = 5 + 0.9*ads + 3.0*weekend + 1.5*promo + 1.0*promo*weekend - 0.25*(price-35) + noise   # doanh thu (triệu đồng/ngày)

def ols(X, y, names):
    n, k = X.shape
    XtXi = np.linalg.inv(X.T @ X)
    b = XtXi @ X.T @ y
    e = y - X @ b
    sse = e @ e; sst = ((y - y.mean())**2).sum()
    s2 = sse/(n-k)
    se = np.sqrt(np.diag(XtXi)*s2)
    t = b/se; p = 2*stats.t.sf(abs(t), n-k)
    r2 = 1 - sse/sst; adj = 1 - (1-r2)*(n-1)/(n-k)
    F = ((sst-sse)/(k-1))/s2; pF = stats.f.sf(F, k-1, n-k)
    # sai số chuẩn bền vững HC1
    meat = X.T @ (X * (e**2)[:, None]); se_r = np.sqrt(np.diag(XtXi @ meat @ XtXi)*n/(n-k))
    tc = stats.t.ppf(.975, n-k)
    print(f"n={n}, k={k}, R2={r2:.4f}, adjR2={adj:.4f}, s={np.sqrt(s2):.3f}, F={F:.1f} (p={pF:.2g})")
    print(f"{'biến':<14}{'hệ số':>8}{'SE':>8}{'t':>8}{'p':>9}{'CI95 thấp':>11}{'CI95 cao':>10}{'SE_HC1':>8}")
    for i,nm in enumerate(names):
        print(f"{nm:<14}{b[i]:>8.3f}{se[i]:>8.3f}{t[i]:>8.2f}{p[i]:>9.4f}{b[i]-tc*se[i]:>11.3f}{b[i]+tc*se[i]:>10.3f}{se_r[i]:>8.3f}")
    return b, e, XtXi, r2

one = np.ones(n)
# ---------- 2. Hồi quy đơn: doanh thu ~ quảng cáo ----------
print("== Mô hình 1: rev ~ ads =="); b1, e1, _, _ = ols(np.column_stack([one, ads]), rev, ["const","ads"])
# ---------- 3. Hồi quy bội: thêm cuối tuần, khuyến mãi, giá ----------
print("\n== Mô hình 2: rev ~ ads + weekend + promo + price =="); X2 = np.column_stack([one, ads, weekend, promo, price])
b2, e2, XtXi2, r2_2 = ols(X2, rev, ["const","ads","weekend","promo","price"])
# ---------- 4. Tương tác khuyến mãi x cuối tuần ----------
print("\n== Mô hình 3: + promo*weekend =="); X3 = np.column_stack([one, ads, weekend, promo, price, promo*weekend])
b3, e3, XtXi3, r2_3 = ols(X3, rev, ["const","ads","weekend","promo","price","promo_x_wkd"])
# ---------- 5. Đa cộng tuyến: thêm 'reach' ----------
print("\n== Mô hình 4: thêm reach (gần như = 40*ads) =="); X4 = np.column_stack([X3, reach])
ols(X4, rev, ["const","ads","weekend","promo","price","promo_x_wkd","reach"])
def vif(Z, names):
    for j in range(Z.shape[1]):
        others = np.column_stack([np.ones(len(Z)), np.delete(Z, j, axis=1)])
        bj = np.linalg.lstsq(others, Z[:, j], rcond=None)[0]
        r2j = 1 - ((Z[:, j]-others@bj)**2).sum()/((Z[:, j]-Z[:, j].mean())**2).sum()
        print(f"  VIF[{names[j]}] = {1/(1-r2j):.2f}")
print("corr(ads, reach) =", round(np.corrcoef(ads, reach)[0,1], 3))
print("VIF mô hình 3:"); vif(X3[:, 1:], ["ads","weekend","promo","price","promo_x_wkd"])
print("VIF mô hình 4:"); vif(X4[:, 1:], ["ads","weekend","promo","price","promo_x_wkd","reach"])
# ---------- 6. Chẩn đoán phần dư (mô hình 3) ----------
fit3 = X3 @ b3
print("\n== Chẩn đoán phần dư mô hình 3 ==")
dw = ((np.diff(e3))**2).sum()/(e3**2).sum(); print("Durbin-Watson =", round(dw, 3))
# Breusch-Pagan: hồi quy e^2 lên X, LM = n*R2 ~ chi2(k-1)
e2sq = e3**2; g = np.linalg.lstsq(X3, e2sq, rcond=None)[0]
r2bp = 1 - ((e2sq - X3@g)**2).sum()/((e2sq-e2sq.mean())**2).sum(); LM = n*r2bp
print("Breusch-Pagan LM =", round(LM, 2), ", p =", round(stats.chi2.sf(LM, X3.shape[1]-1), 4))
print("Shapiro-Wilk p của phần dư =", round(stats.shapiro(e3).pvalue, 4))
print("sd phần dư ngày thường / cuối tuần =", round(e3[weekend==0].std(ddof=1), 3), "/", round(e3[weekend==1].std(ddof=1), 3))
# ---------- 7. Thiên lệch do bỏ sót biến (omitted variable bias) ----------
print("\nHệ số ads: mô hình 1 =", round(b1[1], 3), "| mô hình 3 =", round(b3[1], 3), "| giá trị thật = 0.9")
print("corr(ads, weekend) =", round(np.corrcoef(ads, weekend)[0, 1], 3))
# ---------- 8. Dự báo cho một ngày cụ thể + khoảng dự báo 95% ----------
x0 = np.array([1, 2.5, 1, 1, 35, 1.0]); yhat = x0 @ b3
s2 = (e3@e3)/(n-6); se_mean = np.sqrt(s2 * x0 @ XtXi3 @ x0); se_pred = np.sqrt(s2*(1 + x0 @ XtXi3 @ x0)); tc = stats.t.ppf(.975, n-6)
print(f"\nNgày T7 có KM, ads=2.5, giá 35: dự báo {yhat:.2f}; CI trung bình [{yhat-tc*se_mean:.2f}, {yhat+tc*se_mean:.2f}]; khoảng dự báo [{yhat-tc*se_pred:.2f}, {yhat+tc*se_pred:.2f}]")
# ---------- 9. Kiểm tra bằng F-test lồng nhau: tương tác có cần không? ----------
sse2 = e2@e2; sse3 = e3@e3; Fn = ((sse2-sse3)/1)/(sse3/(n-6)); print("F lồng nhau (thêm tương tác) =", round(Fn, 2), ", p =", round(stats.f.sf(Fn, 1, n-6), 4))
```

Kết quả chạy:

```
== Mô hình 1: rev ~ ads ==
n=180, k=2, R2=0.2337, adjR2=0.2294, s=2.466, F=54.3 (p=6.2e-12)
biến             hệ số      SE       t        p  CI95 thấp  CI95 cao  SE_HC1
const            4.061   0.607    6.70   0.0000      2.864     5.258   0.529
ads              1.905   0.259    7.37   0.0000      1.395     2.415   0.236

== Mô hình 2: rev ~ ads + weekend + promo + price ==
n=180, k=5, R2=0.5616, adjR2=0.5515, s=1.881, F=56.0 (p=2.3e-30)
biến             hệ số      SE       t        p  CI95 thấp  CI95 cao  SE_HC1
const           15.654   2.526    6.20   0.0000     10.670    20.638   2.597
ads              0.689   0.234    2.94   0.0037      0.227     1.152   0.220
weekend          3.797   0.371   10.23   0.0000      3.064     4.529   0.415
promo            1.165   0.341    3.42   0.0008      0.492     1.837   0.336
price           -0.291   0.072   -4.05   0.0001     -0.433    -0.149   0.075

== Mô hình 3: + promo*weekend ==
n=180, k=6, R2=0.5617, adjR2=0.5491, s=1.886, F=44.6 (p=1.8e-29)
biến             hệ số      SE       t        p  CI95 thấp  CI95 cao  SE_HC1
const           15.627   2.536    6.16   0.0000     10.621    20.632   2.638
ads              0.691   0.235    2.94   0.0037      0.227     1.155   0.221
weekend          3.761   0.412    9.14   0.0000      2.949     4.573   0.489
promo            1.121   0.404    2.78   0.0061      0.324     1.918   0.399
price           -0.290   0.072   -4.02   0.0001     -0.432    -0.148   0.077
promo_x_wkd      0.153   0.762    0.20   0.8407     -1.350     1.657   0.783

== Mô hình 4: thêm reach (gần như = 40*ads) ==
n=180, k=7, R2=0.5620, adjR2=0.5468, s=1.891, F=37.0 (p=1.2e-28)
biến             hệ số      SE       t        p  CI95 thấp  CI95 cao  SE_HC1
const           15.795   2.584    6.11   0.0000     10.695    20.895   2.735
ads              0.359   0.941    0.38   0.7029     -1.498     2.217   0.977
weekend          3.763   0.413    9.12   0.0000      2.949     4.577   0.493
promo            1.110   0.406    2.73   0.0069      0.309     1.912   0.401
price           -0.295   0.073   -4.01   0.0001     -0.440    -0.150   0.079
promo_x_wkd      0.138   0.765    0.18   0.8573     -1.372     1.647   0.781
reach            0.008   0.023    0.36   0.7161     -0.036     0.053   0.024
corr(ads, reach) = 0.976
VIF mô hình 3:
  VIF[ads] = 1.41
  VIF[weekend] = 1.72
  VIF[promo] = 1.40
  VIF[price] = 1.01
  VIF[promo_x_wkd] = 1.68
VIF mô hình 4:
  VIF[ads] = 22.52
  VIF[weekend] = 1.72
  VIF[promo] = 1.41
  VIF[price] = 1.05
  VIF[promo_x_wkd] = 1.69
  VIF[reach] = 22.33

== Chẩn đoán phần dư mô hình 3 ==
Durbin-Watson = 2.159
Breusch-Pagan LM = 15.6 , p = 0.0081
Shapiro-Wilk p của phần dư = 0.5259
sd phần dư ngày thường / cuối tuần = 1.645 / 2.348

Hệ số ads: mô hình 1 = 1.905 | mô hình 3 = 0.691 | giá trị thật = 0.9
corr(ads, weekend) = 0.537

Ngày T7 có KM, ads=2.5, giá 35: dự báo 12.24; CI trung bình [11.11, 13.37]; khoảng dự báo [8.35, 16.13]
F lồng nhau (thêm tương tác) = 0.04 , p = 0.8407
```

**Diễn giải từng bước**:

1. **Mô hình 1 (chỉ `ads`)**: hệ số 1,905 (SE 0,259; p < 0,0001), $R^2=0{,}23$. Đọc nhanh sẽ nói "thêm 1 triệu quảng cáo tăng 1,9 triệu doanh thu", **nhưng sai**: giá trị thật là 0,9.
2. **Mô hình 2 (thêm `weekend`, `promo`, `price`)**: hệ số ads còn **0,689** (CI [0,23; 1,15], chứa giá trị thật 0,9). $R^2$ tăng lên 0,56 (hiệu chỉnh 0,55). Lý do chênh: cuối tuần vừa chi nhiều quảng cáo (corr(ads, weekend) = 0,54) vừa tự bán nhiều hơn. Mô hình 1 "gán công" của cuối tuần cho quảng cáo: đây là **thiên lệch do bỏ sót biến** (omitted variable bias), cùng bản chất với biến gây nhiễu ở file 02 (mục 2.5). Cuối tuần cộng thêm ≈ 3,8 triệu/ngày; khuyến mãi ≈ +1,17; mỗi nghìn đồng giá tăng làm doanh thu giảm ≈ 0,29 triệu/ngày.
3. **Mô hình 3 (thêm tương tác `promo×weekend`)**: hệ số 0,153 (SE 0,76; p = 0,84; F lồng nhau 0,04). **Không đáng kể**, mặc dù giá trị thật là 1,0! Một hệ số tương tác thường cần cỡ mẫu lớn hơn nhiều so với hệ số chính để phát hiện (power thấp). "Không đáng kể" ≠ "bằng 0": CI của nó [−1,35; 1,66] chứa cả 0 lẫn giá trị thật.
4. **Mô hình 4 (thêm `reach`, tương quan 0,976 với `ads`)**: $R^2$ gần như không đổi (0,562), nhưng hệ số ads rớt về 0,359 với SE **0,941** (gấp 4 lần so với 0,235), p = 0,70; VIF của ads và reach đều ≈ 22. Đây là đa cộng tuyến: mô hình không tách được hai biến; **dự đoán vẫn tốt nhưng diễn giải hệ số thì hỏng**. Giải pháp: giữ một trong hai (ads, là biến ta kiểm soát được).
5. **Chẩn đoán phần dư (mô hình 3)**: Durbin–Watson = 2,16 (không dấu hiệu tự tương quan); Shapiro–Wilk p = 0,53 (không bác bỏ chuẩn); nhưng Breusch–Pagan LM = 15,6 (p = 0,008): **phương sai không đổi bị vi phạm** (SD phần dư 1,65 ngày thường so với 2,35 cuối tuần). Hệ quả: SE kinh điển hơi sai; so với SE bền vững HC1: SE của `weekend` 0,41 → 0,49, `promo` 0,40 → 0,40. Với dữ liệu này các kết luận không đổi, nhưng thói quen đúng là **báo cáo SE bền vững** khi nghi ngờ.
6. **Dự báo**: ngày T7 có khuyến mãi, ads = 2,5 triệu, giá 35 nghìn: dự báo 12,24 triệu; CI cho **trung bình** [11,11; 13,37]; **khoảng dự báo** cho **một ngày cụ thể** [8,35; 16,13]. Khoảng dự báo rộng hơn nhiều vì chứa thêm nhiễu của riêng ngày đó ($s\sqrt{1+\mathbf{x}_0^\top(\mathbf{X}^\top\mathbf{X})^{-1}\mathbf{x}_0}$). Lập kế hoạch tồn kho theo khoảng dự báo, không theo điểm.

**Công thức**: hệ số $\hat\beta_j$ = "thay đổi kỳ vọng của $y$ khi $x_j$ tăng 1 đơn vị, các biến khác giữ nguyên **trong mô hình**". Cụm cuối cùng quan trọng: nếu bỏ sót biến, "giữ nguyên" bị ảo.

### 2.10. Hồi quy logistic: khái niệm (chi tiết cài đặt ở file 03)

Khi kết quả là 0/1 (mua/không mua, rời bỏ/không), hồi quy tuyến tính có thể cho xác suất ngoài [0, 1] và phương sai không hằng. Logistic mô hình hóa **log-odds** là hàm tuyến tính:

$$\ln\frac{p}{1-p}=\beta_0+\beta_1x_1+\dots+\beta_kx_k, \qquad \text{odds}=\frac{p}{1-p}$$

| $p$ | odds | logit |
|---|---|---|
| 0,10 | 0,111 | −2,197 |
| 0,25 | 0,333 | −1,099 |
| 0,50 | 1,000 | 0,000 |
| 0,75 | 3,000 | 1,099 |
| 0,90 | 9,000 | 2,197 |

(đã tính bằng mã L4, phần E). **Đọc hệ số**: $e^{\beta_j}$ là **tỷ số odds (odds ratio)**: tăng $x_j$ 1 đơn vị nhân odds lên $e^{\beta_j}$ lần. Ví dụ odds ratio 1,5 với $p=0{,}2$ (odds 0,25) cho odds mới 0,375, tức $p=0{,}273$ (xem bài tập 8). Tỷ số odds **không** bằng tỷ số xác suất, trừ khi $p$ nhỏ. Cách ước lượng (Newton–Raphson, phạt L2), AUC, hiệu chuẩn và chọn ngưỡng theo chi phí: xem [03-predictive-analytics.md](03-predictive-analytics.md), mục 2.5-2.7 và 2.10. Ở file này, logistic chỉ cần nhớ ba điều: dùng cho kết quả 0/1; hệ số đọc qua odds ratio; vẫn chịu các rủi ro như hồi quy tuyến tính (bỏ sót nhiễu, đa cộng tuyến, mẫu nhỏ).

### 2.11. Bootstrap

**Vấn đề**: nhiều thống kê không có công thức SE đơn giản (trung vị, chênh lệch trung vị, tỷ lệ phần trăm, tương quan, hệ số hồi quy với dữ liệu lệch). **Ý tưởng (Efron, 1979)**: coi mẫu là "tổng thể thu nhỏ", **lấy mẫu có hoàn lại** cùng cỡ $n$ nhiều lần ($B$ = 5.000-10.000), tính thống kê mỗi lần; độ phân tán của các giá trị đó xấp xỉ độ bất định thật.

```
mẫu gốc (n) ──► lấy lại có hoàn lại ×B ──► B giá trị thống kê ──► SE = SD của chúng;
                                                                  CI percentile = phân vị 2,5% và 97,5%
```

Ưu điểm: không cần giả định chuẩn, dùng được cho gần như mọi thống kê. Hạn chế: mẫu quá nhỏ (n < 20-30) vẫn kém; **không** sửa được thiên lệch do thiết kế (chọn mẫu lệch); dữ liệu có cụm (nhiều đơn/khách) phải lấy lại **theo khách**, không theo đơn. Ví dụ L4 (phần A): chênh lệch trung vị thời gian giao hàng hai đối tác là 12,24 phút, CI bootstrap 95% [4,0; 19,3]; SE bootstrap 3,64.

### 2.12. Sai lầm phổ biến

#### 2.12.1. Diễn giải sai p-value

| Phát biểu sai | Vì sao sai | Phát biểu đúng |
|---|---|---|
| "p = 0,03 nghĩa là $H_0$ đúng với xác suất 3%" | p-value tính **giả sử $H_0$ đúng**; không phải xác suất của $H_0$ (cùng lỗi $P(A\mid B)$ vs $P(B\mid A)$ ở mục 2.1) | "Nếu $H_0$ đúng, dữ liệu như vậy hoặc cực đoan hơn xảy ra khoảng 3% số lần" |
| "p = 0,03 nên hiệu ứng lớn/quan trọng" | p phụ thuộc mẫu; mẫu lớn cho p nhỏ với chênh lệch tí hon | Luôn báo effect size và CI |
| "p = 0,08 nên không có hiệu ứng" | Không bác bỏ ≠ chứng minh $H_0$; có thể power thấp | "Chưa đủ bằng chứng; CI là [...], tương thích cả với hiệu ứng có ý nghĩa" |
| "p = 0,049 'có', p = 0,051 'không'" | Ngưỡng 0,05 là quy ước (từ Fisher), bằng chứng là liên tục | Xem p như một thang đo độ mạnh bằng chứng |
| "p < 0,05 thì kết quả sẽ lặp lại" | Xác suất lặp lại phụ thuộc power và tỷ lệ giả thuyết đúng (mục 3.2) | Cần tái lập/kiểm chứng ngoài mẫu |

Năm 2016, Hiệp hội Thống kê Mỹ (ASA) đã ra tuyên bố về p-value nêu chính các điểm trên: p-value không đo xác suất giả thuyết, không nên dùng ngưỡng cứng làm cơ sở duy nhất cho quyết định (Wasserstein và Lazar, 2016, *The American Statistician*; chưa đọc bản gốc trong phiên soạn này).

#### 2.12.2. p-hacking và "khu vườn của những lối rẽ"

p-hacking là thử nhiều cách phân tích (đổi chỉ số, đổi nhóm con, loại ngoại lệ, đổi mốc thời gian) đến khi có p < 0,05, rồi chỉ báo cáo kết quả đẹp. Ngay cả khi hoàn toàn không có hiệu ứng, thử 20 chỉ số cho xác suất ≥ 1 kết quả "có ý nghĩa" khoảng 64% (L4 phần B: mô phỏng 0,646 so với công thức 0,6415). Dùng ngưỡng Bonferroni ($0{,}05/20$) đưa tỷ lệ này về ≈ 0,052.

**Phòng tránh**: (1) ghi trước giả thuyết, chỉ số chính, quy tắc loại dữ liệu; (2) đếm số phép kiểm đã chạy và hiệu chỉnh; (3) tách dữ liệu: khám phá trên nửa đầu, **xác nhận** trên nửa sau; (4) báo cáo cả kết quả không đáng kể.

#### 2.12.3. Tương quan và nhân quả

Tương quan mạnh có thể do: A gây ra B, B gây ra A, yếu tố thứ ba gây cả hai (confounder), hoặc trùng hợp. Hồi quy bội chỉ kiểm soát **các biến có trong mô hình**; biến bỏ sót vẫn làm lệch (mục 2.9.6, bước 2). Quan hệ giả đặc biệt hay xảy ra với chuỗi thời gian có xu hướng: **hai bước đi ngẫu nhiên độc lập, mỗi chuỗi 100 điểm, cho tương quan "có ý nghĩa" (p < 0,05) tới 75,4% số lần** (L4, phần D). Quy tắc: hai chuỗi tăng cùng nhau theo thời gian chưa nói lên gì nếu chưa bỏ xu hướng. Chi tiết về ba kiểu tương quan "đánh lừa", xem 02 mục 1.5; cách chứng minh nhân quả: file 08.

#### 2.12.4. Mẫu nhỏ và "lời nguyền của người thắng"

Khi power thấp, kết quả đạt p < 0,05 phải là kết quả **ước lượng quá lớn** (nếu không, nó đã không đạt ngưỡng). Mô phỏng L4 phần C: hiệu ứng thật $d=0{,}3$, 20 người/nhóm: power ≈ 15%; trung bình ước lượng qua mọi lần chạy = 0,30 (không chệch), nhưng nếu chỉ giữ các lần "có ý nghĩa" thì trung bình ước lượng là **0,78, gấp 2,6 lần giá trị thật**. Đây là *Type M (magnitude) error* (A. Gelman và J. Carlin). Hệ quả: kết quả "bất ngờ lớn" từ thí điểm nhỏ thường **co lại** khi nhân rộng, nên kế hoạch mở rộng nên dựa vào cận dưới CI, không dựa vào ước lượng điểm.

**Mã L4** (đã chạy; bootstrap, p-hacking, mẫu nhỏ, tương quan giả, odds):

```python
import numpy as np
from scipy import stats
# ---------- A. Bootstrap: trung vị thời gian giao hàng & chênh lệch trung vị ----------
rng = np.random.default_rng(7)
X = rng.lognormal(np.log(30), 0.5, 40); Y = rng.lognormal(np.log(36), 0.5, 40)   # thời gian giao (phút), 2 đối tác (giả định minh họa)
B = 10000; brng = np.random.default_rng(123)
dmed = np.empty(B); medY = np.empty(B)
for i in range(B):
    xs = brng.choice(X, X.size); ys = brng.choice(Y, Y.size)
    dmed[i] = np.median(ys) - np.median(xs); medY[i] = np.median(ys)
print("trung vị X, Y:", round(np.median(X),2), round(np.median(Y),2), "| chênh lệch:", round(np.median(Y)-np.median(X),2))
print("bootstrap percentile CI95 chênh lệch trung vị:", np.percentile(dmed, [2.5, 97.5]).round(2))
print("SE bootstrap:", round(dmed.std(ddof=1), 2))
# Bootstrap CI cho hệ số tương quan
a = rng.normal(0, 1, 50); b2 = 0.4*a + rng.normal(0, 1, 50); r = np.corrcoef(a, b2)[0, 1]
rs = [np.corrcoef(a[i], b2[i])[0, 1] for i in (brng.integers(0, 50, 50) for _ in range(5000))]
print("r =", round(r, 3), "bootstrap CI95 =", np.percentile(rs, [2.5, 97.5]).round(3))

# ---------- B. p-hacking: 20 chỉ số, KHÔNG có hiệu ứng thật, 5000 lần "thí nghiệm" ----------
rng = np.random.default_rng(99)
hits = 0; sims = 5000; m = 20
for _ in range(sims):
    a = rng.normal(0, 1, (m, 40)); b3 = rng.normal(0, 1, (m, 40))
    p = stats.ttest_ind(a, b3, axis=1).pvalue
    hits += (p < 0.05).any()
print("\nP(ít nhất 1 chỉ số p<0.05 | 20 chỉ số, không có hiệu ứng) mô phỏng =", hits/sims, "| công thức =", round(1-0.95**20, 4))
print("Bonferroni (ngưỡng 0.05/20 = 0.0025): FWER mô phỏng ≈", end=" ")
hits = 0
for _ in range(sims):
    a = rng.normal(0, 1, (m, 40)); b3 = rng.normal(0, 1, (m, 40))
    hits += (stats.ttest_ind(a, b3, axis=1).pvalue < 0.05/m).any()
print(hits/sims)

# ---------- C. Cỡ mẫu nhỏ + lọc theo ý nghĩa thống kê: hiệu ứng bị thổi phồng ----------
rng = np.random.default_rng(5)
true_d = 0.3; n = 20; sig = []; allest = []
for _ in range(20000):
    a = rng.normal(0, 1, n); b4 = rng.normal(true_d, 1, n)
    est = b4.mean() - a.mean(); allest.append(est)
    if stats.ttest_ind(b4, a).pvalue < 0.05 and est > 0: sig.append(est)
print("\nhiệu ứng thật d=0.3, n=20/nhóm: power ≈", round(len(sig)/20000, 3), "| trung bình ước lượng mọi lần =", round(np.mean(allest), 3),
      "| trung bình khi chỉ giữ kết quả 'có ý nghĩa' =", round(np.mean(sig), 3), "| hệ số thổi phồng =", round(np.mean(sig)/true_d, 2))

# ---------- D. Tương quan giả (spurious): hai bước đi ngẫu nhiên độc lập ----------
rng = np.random.default_rng(2)
cnt = 0
for _ in range(2000):
    u = np.cumsum(rng.normal(size=100)); v = np.cumsum(rng.normal(size=100))
    cnt += stats.pearsonr(u, v).pvalue < 0.05
print("\nHai chuỗi bước đi ngẫu nhiên ĐỘC LẬP (n=100): tỷ lệ cho ra p<0.05 =", cnt/2000)
# ---------- E. Odds và log-odds (khái niệm logistic) ----------
print("\np -> odds -> logit")
for p in (0.1, 0.25, 0.5, 0.75, 0.9):
    print(f"p={p:.2f}  odds={p/(1-p):.3f}  logit={np.log(p/(1-p)):.3f}")
```

Kết quả chạy:

```
trung vị X, Y: 25.03 37.27 | chênh lệch: 12.24
bootstrap percentile CI95 chênh lệch trung vị: [ 4.01 19.26]
SE bootstrap: 3.64
r = 0.045 bootstrap CI95 = [-0.222  0.312]

P(ít nhất 1 chỉ số p<0.05 | 20 chỉ số, không có hiệu ứng) mô phỏng = 0.6458 | công thức = 0.6415
Bonferroni (ngưỡng 0.05/20 = 0.0025): FWER mô phỏng ≈ 0.052

hiệu ứng thật d=0.3, n=20/nhóm: power ≈ 0.149 | trung bình ước lượng mọi lần = 0.3 | trung bình khi chỉ giữ kết quả 'có ý nghĩa' = 0.778 | hệ số thổi phồng = 2.59

Hai chuỗi bước đi ngẫu nhiên ĐỘC LẬP (n=100): tỷ lệ cho ra p<0.05 = 0.7535

p -> odds -> logit
p=0.10  odds=0.111  logit=-2.197
p=0.25  odds=0.333  logit=-1.099
p=0.50  odds=1.000  logit=0.000
p=0.75  odds=3.000  logit=1.099
p=0.90  odds=9.000  logit=2.197
```

### 2.13. Dữ liệu cá nhân và đạo đức khi phân tích khách hàng (Việt Nam)

Phân tích hồi quy/kiểm định trên dữ liệu khách hàng thường chạm dữ liệu cá nhân (số điện thoại, lịch sử mua, vị trí). Nguyên tắc ngắn gọn: (1) chỉ dùng dữ liệu đã có **căn cứ pháp lý/đồng ý** cho mục đích phân tích; (2) **ẩn danh/giả danh** trước khi phân tích (thay số điện thoại bằng mã khách); (3) hạn chế biến nhạy cảm; (4) kết quả thống kê **không** được dùng để phân biệt đối xử. Việt Nam đã có Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP (thay thế Nghị định 13/2023); số hiệu, hiệu lực và nghĩa vụ cụ thể **cần đối chiếu văn bản hiện hành**. Xem `../9-business-law-and-ethics/07-data-privacy.md`. Dữ liệu POS và hóa đơn điện tử là nguồn đầu vào phổ biến của SME, nên cần lưu ý ngay từ khâu trích xuất.

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Gosset ("Student") và phép kiểm t tại nhà máy bia Guinness

#### Bối cảnh

Đầu thế kỷ 20, William Sealy Gosset làm việc tại nhà máy bia Guinness (Dublin) với nhiệm vụ kiểm soát chất lượng nguyên liệu (như lúa mạch, hoa bia) và nhiệt độ ủ. Mỗi lô chỉ cho phép lấy **mẫu rất nhỏ** (vài mẫu, do thí nghiệm tốn kém và nguyên liệu biến thiên). Lý thuyết lúc đó (dựa trên phân phối chuẩn và biết $\sigma$) chỉ chắc chắn với mẫu lớn. Gosset công bố "The probable error of a mean" trên tạp chí *Biometrika* năm 1908 dưới bút danh "Student", do chính sách của hãng không cho nhân viên công bố nghiên cứu của công ty (nguồn: Wikipedia và bài tiểu sử, tra tháng 12/2026; các nguồn kể khác nhau về mức độ hãng biết chuyện).

#### Dữ liệu và câu hỏi

Câu hỏi: khi dùng $s$ (ước lượng từ chính mẫu nhỏ) thay cho $\sigma$ (không biết), ngưỡng nào đúng để quyết định "trung bình khác giá trị chuẩn"? Số liệu trong phần dưới là **mô phỏng giả định minh họa** do ta sinh (seed 1908), không phải dữ liệu Guinness.

#### Phân tích từng bước

Mô phỏng 100.000 mẫu từ phân phối chuẩn thật sự có $\mu=0$ (tức $H_0$ đúng), tính $t=\bar{x}/(s/\sqrt{n})$, rồi hỏi: nếu dùng ngưỡng của phân phối chuẩn (1,96) thì bác bỏ sai bao nhiêu lần? (mã L5, phần 1)

```python
import numpy as np
from scipy import stats
# ===== Case 3.1: Gosset - z (dùng s thay sigma) vs t với mẫu nhỏ =====
rng = np.random.default_rng(1908)
print("Tỷ lệ bác bỏ sai H0 (H0 đúng, mức 5%) khi dùng ngưỡng z=1.96 so với ngưỡng t:")
for n in (3, 4, 5, 10, 30):
    x = rng.normal(0, 1, (100000, n)); tstat = x.mean(1)/(x.std(1, ddof=1)/np.sqrt(n))
    tc = stats.t.ppf(.975, n-1)
    print(f"n={n:>2}: ngưỡng t={tc:.3f} | bác bỏ nếu dùng 1.96: {(abs(tstat)>1.96).mean():.4f} | nếu dùng t: {(abs(tstat)>tc).mean():.4f}")
# ===== Case 3.2: mô phỏng kiểu 'tái lập' =====
rng = np.random.default_rng(2015)
N = 4000; n = 25; d = 0.4
real = rng.random(N) < 0.5                       # 50% giả thuyết có hiệu ứng thật (giả định minh họa)
def run(real):
    a = rng.normal(0, 1, (N, n)); b = rng.normal(0, 1, (N, n)) + d*real[:, None]
    return stats.ttest_ind(b, a, axis=1)
o = run(real); sig = (o.pvalue < .05) & (o.statistic > 0)
print("\nTỷ lệ nghiên cứu có p<0.05 trong tổng thể:", round(sig.mean(), 3))
print("  trong số đó, hiệu ứng thật:", round(real[sig].mean(), 3), "(còn lại là dương tính giả)")
est1 = (o.statistic*np.sqrt(2/n))      # ước lượng d lần 1 (xấp xỉ theo t*sqrt(2/n))
rep = run(real)                                   # lặp lại đúng thiết kế cho những nghiên cứu 'được công bố'
rsig = (rep.pvalue < .05) & (rep.statistic > 0)
print("Tái lập đúng thiết kế, chỉ với nghiên cứu 'được công bố' (p<0.05):", round(rsig[sig].mean(), 3))
est2 = rep.statistic*np.sqrt(2/n)
print("d ước lượng TB của nhóm 'được công bố': lần 1 =", round(est1[sig].mean(), 3), "| lần tái lập =", round(est2[sig].mean(), 3), "| d thật TB của nhóm đó =", round(d*real[sig].mean(), 3))
```

```
Tỷ lệ bác bỏ sai H0 (H0 đúng, mức 5%) khi dùng ngưỡng z=1.96 so với ngưỡng t:
n= 3: ngưỡng t=4.303 | bác bỏ nếu dùng 1.96: 0.1872 | nếu dùng t: 0.0498
n= 4: ngưỡng t=3.182 | bác bỏ nếu dùng 1.96: 0.1452 | nếu dùng t: 0.0499
n= 5: ngưỡng t=2.776 | bác bỏ nếu dùng 1.96: 0.1210 | nếu dùng t: 0.0493
n=10: ngưỡng t=2.262 | bác bỏ nếu dùng 1.96: 0.0808 | nếu dùng t: 0.0493
n=30: ngưỡng t=2.045 | bác bỏ nếu dùng 1.96: 0.0589 | nếu dùng t: 0.0493

Tỷ lệ nghiên cứu có p<0.05 trong tổng thể: 0.157
  trong số đó, hiệu ứng thật: 0.922 (còn lại là dương tính giả)
Tái lập đúng thiết kế, chỉ với nghiên cứu 'được công bố' (p<0.05): 0.28
d ước lượng TB của nhóm 'được công bố': lần 1 = 0.75 | lần tái lập = 0.384 | d thật TB của nhóm đó = 0.369
```

| $n$ | Ngưỡng $t^*$ | Bác bỏ sai nếu dùng 1,96 | Bác bỏ sai nếu dùng $t^*$ |
|---|---|---|---|
| 3 | 4,303 | 18,7% | 5,0% |
| 5 | 2,776 | 12,1% | 4,9% |
| 10 | 2,262 | 8,1% | 4,9% |
| 30 | 2,045 | 5,9% | 4,9% |

(Mã L5 chạy được cả phần 2, case 3.2.)

#### Diễn giải kinh doanh

Khi $n=5$, "cứ thấy |z| > 1,96 là kết luận khác biệt" làm tỷ lệ báo động giả lên 12% thay vì 5%: gần gấp 2,5 lần mức tự nhận. Phân phối t chỉ ra **ngưỡng nên nới ra bao nhiêu** để bù cho việc $s$ cũng là một ước lượng nhiễu, và tiến dần về 1,96 khi $n$ tăng (n=30: 2,045).

#### Bài học và hành động

(1) Với mẫu nhỏ, **luôn dùng t** (hoặc phương pháp phi tham số/bootstrap), không dùng ngưỡng chuẩn; (2) đây là ví dụ kinh điển cho việc **kiểm soát sai lầm loại I** bằng đúng phân phối; (3) với SME, hầu hết thí điểm đều là mẫu nhỏ: hãy dùng t, báo cáo CI và đừng ngạc nhiên khi CI rộng.

### 3.2. Case study thất bại: khủng hoảng tái lập trong tâm lý học (Open Science Collaboration, 2015)

#### Bối cảnh

Nhiều ngành (tâm lý học, y sinh, marketing học thuật) dựa vào "p < 0,05" để công bố kết quả. Năm 2015, Open Science Collaboration (OSC) công bố trên *Science* một nỗ lực quy mô lớn: tái lập 100 nghiên cứu thực nghiệm đã đăng trong ba tạp chí tâm lý học năm 2008.

#### Dữ liệu công bố (tra tháng 12/2026, nguồn tóm tắt PubMed/Science, [pubmed.ncbi.nlm.nih.gov/26315443](https://pubmed.ncbi.nlm.nih.gov/26315443/))

- 100 nghiên cứu được tái lập bởi nhóm 270 tác giả.
- 97% nghiên cứu gốc có kết quả có ý nghĩa thống kê; chỉ **36%** bản tái lập có ý nghĩa thống kê.
- Hiệu ứng trung bình của bản tái lập khoảng **một nửa** của bản gốc.
- Chú ý: con số 36% là tỷ lệ bản tái lập "có ý nghĩa", không phải bằng chứng trực tiếp rằng 64% còn lại là sai.

#### Phân tích từng bước (mô phỏng giả định minh họa, không phải dữ liệu OSC)

Mô phỏng (mã L5, phần 2, seed 2015): 4.000 "nghiên cứu", 50% có hiệu ứng thật $d=0{,}4$ (giả định), mỗi nghiên cứu 25 người/nhóm, một phía, chỉ nghiên cứu có p < 0,05 mới "được công bố":

1. Tỷ lệ nghiên cứu có p < 0,05 (hướng dương): **15,7%** (vì power với $d=0{,}4$, $n=25$ chỉ khoảng 30%).
2. Trong các nghiên cứu "được công bố" đó, 92,2% có hiệu ứng thật (còn lại ≈ 7,8% là dương tính giả).
3. **Tái lập đúng thiết kế, cùng cỡ mẫu**: chỉ **28%** các nghiên cứu "được công bố" tái lập được p < 0,05. Lý do chính **không** phải vì kết quả đều sai, mà vì power thấp: ngay cả khi hiệu ứng có thật, mỗi lần chạy chỉ ≈ 30% lần "có ý nghĩa".
4. $d$ ước lượng trung bình của nhóm "được công bố" là **0,75**, khi tái lập chỉ **0,38** (trong khi $d$ thật trung bình của nhóm đó là 0,37): hiệu ứng ban đầu bị thổi phồng gấp đôi do lọc theo p < 0,05 (đã thấy ở mục 2.12.4).

#### Diễn giải kinh doanh

Một kết quả "có ý nghĩa" từ một nghiên cứu nhỏ đơn lẻ **chưa đủ** làm nền tảng cho quyết định lớn. Hai cơ chế cộng dồn: **lọc theo ý nghĩa** (chỉ kết quả đẹp được thấy) và **power thấp** (hiệu ứng ước lượng quá lớn). Trong doanh nghiệp tương tự: thí điểm khuyến mãi tại một cửa hàng, "tuần đầu rất tốt" rồi nhân rộng thì kết quả co lại.

#### Bài học và hành động

(1) Đặt **cỡ mẫu theo power** từ đầu (mục 2.5.2, bảng L2: $d=0{,}5$ cần 64 người/nhóm); (2) báo cáo cả CI và dùng cận dưới để lập kế hoạch; (3) **tái lập** trước khi mở rộng (thí điểm lần hai ở cửa hàng khác); (4) ghi trước giả thuyết, tránh p-hacking (mục 2.12.2); (5) thiết kế thí nghiệm có đối chứng: file 08.

### 3.3. Case study SME Việt Nam: tiệm bánh "Bếp Nhà Mai" đánh giá chương trình thẻ thành viên (giả định minh họa)

#### Bối cảnh

Bếp Nhà Mai (tên giả định) là tiệm bánh và trà ở TP.HCM, 1.200 đơn trong tháng được ghi bằng POS và hóa đơn điện tử, có phân biệt khách có thẻ thành viên (407 đơn) và không (793 đơn). Chủ tiệm thấy đơn của thành viên lớn hơn rõ rệt và muốn **tặng thêm ưu đãi để phát triển thêm thành viên**, cần biết: (1) thẻ thành viên có làm đơn lớn hơn không? (2) thẻ làm tăng tỷ lệ quay lại không? (3) đầu tư ưu đãi có nên không? Toàn bộ dữ liệu là **giả lập** (seed 88, mã L6), mọi số liệu là giả định minh họa.

#### Dữ liệu (cách sinh để người đọc tái lập)

Thành viên thường ghé nhiều hơn (số lần ghé tháng trước ~ Poisson(2 + 3·thẻ)), đi theo nhóm lớn hơn (kích thước nhóm = 1 + Poisson(0,6 + 0,9·thẻ)) và hay đi cuối tuần hơn. Giá trị đơn (nghìn đồng) = 30 + 2·lần ghé + 18·(người − 1) + 12·cuối tuần + **4·thẻ** + nhiễu N(0, 22²). Tức hiệu ứng **thật** của thẻ chỉ là +4 nghìn/đơn; phần còn lại đến từ việc thành viên là loại khách khác (confounding). Chủ tiệm **không biết** điều này, ta biết vì dữ liệu giả lập.

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(88)
n = 1200
member = (rng.random(n) < 0.35).astype(float)
# người quen/ghé thường xuyên và đi nhóm dễ đăng ký thẻ: nhiễu (confounder)
visits = np.clip(rng.poisson(2 + 3*member, n), 0, None).astype(float)       # số lần ghé tháng trước
group = np.clip(1 + rng.poisson(0.6 + 0.9*member, n), 1, 8).astype(float)   # số người trong nhóm
weekend = (rng.random(n) < 0.4 + 0.1*member).astype(float)
order = 30 + 2.0*visits + 18*(group-1) + 12*weekend + 4*member + rng.normal(0, 22, n)   # nghìn đồng/đơn
order = np.maximum(order, 15)
print("Số đơn thành viên/không:", int(member.sum()), int((1-member).sum()))
m, nm = order[member==1], order[member==0]
print("TB đơn: thành viên", m.mean().round(1), "| không", nm.mean().round(1), "| chênh", (m.mean()-nm.mean()).round(1))
r = stats.ttest_ind(m, nm, equal_var=False); print("Welch t, p =", r.statistic.round(2), r.pvalue)
se = np.sqrt(m.var(ddof=1)/m.size + nm.var(ddof=1)/nm.size); print("CI95 chênh (thô):", (m.mean()-nm.mean()-1.96*se).round(1), (m.mean()-nm.mean()+1.96*se).round(1))
sp = np.sqrt(((m.size-1)*m.var(ddof=1)+(nm.size-1)*nm.var(ddof=1))/(n-2)); print("Cohen d:", ((m.mean()-nm.mean())/sp).round(2))
print("TB visits / group / weekend theo nhóm:", [(round(v[member==g].mean(), 2)) for v in (visits, group, weekend) for g in (1, 0)])
def ols(X, y):
    k = X.shape[1]; XtXi = np.linalg.inv(X.T@X); b = XtXi@X.T@y; e = y-X@b; s2 = e@e/(len(y)-k); se = np.sqrt(np.diag(XtXi)*s2)
    r2 = 1-e@e/((y-y.mean())**2).sum(); return b, se, r2
one = np.ones(n)
b, se, r2 = ols(np.column_stack([one, member]), order); print("\nMô hình A (chỉ thành viên): hệ số thành viên", b[1].round(2), "SE", se[1].round(2), "R2", r2.round(3))
Xc = np.column_stack([one, member, visits, group, weekend]); b, se, r2 = ols(Xc, order)
tt = b/se; pp = 2*stats.t.sf(abs(tt), n-5)
for nm_, bb, ss, p_ in zip(["const","member","visits","group","weekend"], b, se, pp): print(f"  {nm_:<8} {bb:8.2f} SE {ss:6.2f} p={p_:.4f}")
print("R2 mô hình B:", r2.round(3), "| CI95 hệ số thành viên:", (b[1]-1.96*se[1]).round(2), (b[1]+1.96*se[1]).round(2))
# bootstrap CI cho hệ số member (cặp)
brng = np.random.default_rng(5); bs = []
for _ in range(3000):
    i = brng.integers(0, n, n); bs.append(ols(Xc[i], order[i])[0][1])
print("bootstrap CI95 hệ số thành viên:", np.percentile(bs, [2.5, 97.5]).round(2))
# Thành viên có tăng tỷ lệ quay lại? chi-bình phương
ret = rng.random(n) < (0.30 + 0.05*visits/5 + 0.10*member*0)   # tỷ lệ quay lại không phụ thuộc thẻ, chỉ phụ thuộc visits
tab = np.array([[ (ret&(member==1)).sum(), (~ret&(member==1)).sum()],[ (ret&(member==0)).sum(), (~ret&(member==0)).sum()]])
chi2, p, dof, ex = stats.chi2_contingency(tab, correction=False); print("\nBảng quay lại (thành viên / không):", tab.tolist(), "chi2 =", chi2.round(2), "p =", p.round(4))
print("tỷ lệ:", (tab[:, 0]/tab.sum(1)).round(3))
```

```
Số đơn thành viên/không: 407 793
TB đơn: thành viên 77.2 | không 51.5 | chênh 25.7
Welch t, p = 14.26 1.213134681781718e-40
CI95 chênh (thô): 22.2 29.2
Cohen d: 0.93
TB visits / group / weekend theo nhóm: [4.96, 2.06, 2.5, 1.62, 0.51, 0.4]

Mô hình A (chỉ thành viên): hệ số thành viên 25.71 SE 1.69 R2 0.162
  const       15.42 SE   1.55 p=0.0000
  member       4.39 SE   1.76 p=0.0126
  visits       1.66 SE   0.36 p=0.0000
  group       17.46 SE   0.63 p=0.0000
  weekend     10.54 SE   1.24 p=0.0000
R2 mô hình B: 0.513 | CI95 hệ số thành viên: 0.94 7.83
bootstrap CI95 hệ số thành viên: [0.64 8.11]

Bảng quay lại (thành viên / không): [[142, 265], [263, 530]] chi2 = 0.36 p = 0.5498
tỷ lệ: [0.349 0.332]
```

#### Phân tích từng bước

**Bước 1: So sánh thô.** Thành viên: 77,2 nghìn/đơn; không thành viên: 51,5 nghìn; chênh **25,7**. Welch: $t=14{,}26$, p ≈ $10^{-40}$; CI95 [22,2; 29,2]; Cohen $d=0{,}93$ (lớn). Nếu dừng ở đây: "thẻ làm tăng ≈ 26 nghìn/đơn, có ý nghĩa cực mạnh".

**Bước 2: Soi nhóm.** Trung bình theo nhóm (thành viên / không): số lần ghé 4,96 / 2,06; kích thước nhóm 2,50 / 1,62; tỷ lệ cuối tuần 0,51 / 0,40. Hai nhóm **khác nhau về nhiều thứ ngoài thẻ**, và các thứ đó đều làm tăng giá trị đơn. So sánh thô gộp mọi khác biệt vào "hiệu ứng của thẻ".

**Bước 3: Hồi quy kiểm soát nhiễu.** Mô hình A (chỉ thẻ): hệ số 25,71 (SE 1,69), $R^2=0{,}162$. Mô hình B (thêm lần ghé, quy mô nhóm, cuối tuần): hệ số của thẻ giảm còn **4,39** (SE 1,76; p = 0,013; CI95 [0,94; 7,83]); bootstrap theo cặp (3.000 lần) cho CI [0,64; 8,11], rất gần. $R^2$ tăng lên 0,513. Hệ số quy mô nhóm 17,46 nghìn/người thêm (SE 0,63), cuối tuần +10,5 nghìn.

**Bước 4: Tỷ lệ quay lại.** Chạy chi-bình phương trên bảng 2×2: thành viên 142/407 = 34,9% quay lại, không thành viên 263/793 = 33,2%; $\chi^2=0{,}36$, p = 0,55: **không có bằng chứng** thẻ làm tăng quay lại (trong dữ liệu sinh, quay lại chỉ phụ thuộc vào số lần ghé).

#### Diễn giải kinh doanh

- Chênh lệch thô 25,7 nghìn **bị thổi phồng gần 6 lần** so với hiệu ứng gần nhất với nhân quả đã kiểm soát (4,4 nghìn). Nhầm lẫn này dẫn tới quyết định sai: kỳ vọng mỗi thành viên mới đem thêm 26 nghìn/đơn.
- Hiệu ứng 4,4 nghìn/đơn (CI [0,9; 7,8]) rất nhỏ so với đơn trung bình 60-77 nghìn; với 400 đơn thành viên/tháng, đóng góp ≈ 1,8 triệu đồng/tháng (4,39 × 407 ≈ 1,79 triệu), phải so với chi phí ưu đãi, in thẻ và nhân công. Nếu chương trình ưu đãi tốn hơn mức đó, **không đáng**.
- **Giới hạn**: hồi quy chỉ kiểm soát các biến **có trong dữ liệu**. Ngoài thực tế, người đăng ký thẻ có thể khác ở các thứ không quan sát được (thu nhập, gần nhà). Nhân quả thật phải kiểm bằng thí nghiệm (file 08).

#### Bài học và hành động

1. **Đừng đọc chênh lệch thô như hiệu ứng của chương trình**; thành viên là nhóm tự chọn.
2. Báo cáo cho chủ tiệm bằng **tiền và khoảng**: "thẻ có thể làm đơn lớn hơn 1-8 nghìn đồng, tương đương 0,4-3,2 triệu/tháng", không phải "thẻ làm tăng 26 nghìn".
3. Trước khi đầu tư thêm: chạy **thử nghiệm ngẫu nhiên** (một nửa khách mới được mời thẻ có ưu đãi, nửa còn lại thì không), thiết kế ở file 08.
4. Ghi lại dữ liệu cần thiết (số lần ghé, nhóm) để kiểm soát nhiễu; lưu ý dữ liệu cá nhân (mục 2.13).

---

## IV. Ứng dụng cho SME

### 4.1. Thống kê có thể dùng ngay với dữ liệu POS và hóa đơn điện tử

| Câu hỏi | Dữ liệu cần | Phương pháp | Mục |
|---|---|---|---|
| Chi nhánh/ca/nhân viên nào thật sự bán tốt hơn? | Doanh thu theo ngày/đơn | Welch t, ANOVA + hiệu chỉnh, CI | 2.6, 2.8 |
| Kênh nào cho khách quay lại nhiều hơn? | Có/không quay lại theo kênh | z hai tỷ lệ, chi-bình phương, Wilson | 2.4, 2.6 |
| Khuyến mãi, quảng cáo, giá ảnh hưởng doanh thu thế nào? | Chuỗi ngày + biến giải thích | Hồi quy bội có biến giả, SE bền vững | 2.9 |
| Đào tạo/thay đổi quy trình có tác dụng không? | Đo trước/sau cùng đối tượng | t ghép cặp, bootstrap | 2.6, 2.11 |
| Thời gian giao hàng/chờ món đổi sau thay đối tác? | Thời gian từng đơn (lệch phải) | Mann–Whitney, bootstrap trung vị | 2.6.4, 2.11 |
| Cần bao nhiêu dữ liệu để kết luận? | Ước lượng độ lớn và SD | Power và cỡ mẫu | 2.5.2 |

### 4.2. Quy tắc thực dụng cho SME (mẫu nhỏ, ít thời gian)

1. **Bắt đầu bằng khoảng, không bằng p**: tính CI trước, sau đó mới hỏi "CI có chứa 0 hoặc mức hòa vốn không?".
2. **Đặt "mức tối thiểu có ý nghĩa kinh doanh"** trước khi xem dữ liệu (ví dụ chênh ≥ 5 nghìn/đơn mới đáng làm). Chỉ khi CI nằm hẳn trên mức này mới hành động.
3. **Nếu không đủ cỡ mẫu**, nói thẳng: "chưa đủ bằng chứng, cần thêm X đơn/tuần" thay vì cố rút kết luận.
4. **Một chỉ số chính cho mỗi thử nghiệm**; chỉ số khác là khám phá.
5. **Kiểm tra độc lập**: đơn từ cùng khách không phải quan sát độc lập.
6. **Với mẫu dưới 30 hoặc dữ liệu lệch**, ưu tiên bootstrap hoặc Mann–Whitney.
7. **Đừng diễn giải hệ số hồi quy là nhân quả** nếu chưa kiểm soát nhiễu và chưa có thí nghiệm.

### 4.3. Sai lầm thường gặp ở SME

| Sai lầm | Hệ quả | Cách tránh |
|---|---|---|
| So hai tuần liền kề rồi kết luận | Nhiễu mùa vụ, ngày lễ, thời tiết | So cùng kỳ hoặc dùng hồi quy có biến cuối tuần/lễ |
| Dùng cả 3 tháng dữ liệu của 20 khách rồi coi là mẫu lớn | Quan sát không độc lập | Đơn vị phân tích là khách |
| Thấy "p < 0,05" ở 1 trong 10 chỉ số rồi báo cáo | Nhiều phép kiểm | Chỉ số chính + hiệu chỉnh |
| Loại ngoại lệ tùy ý | p-hacking | Quy tắc loại bỏ ghi trước; báo cả hai kết quả |
| Đọc $R^2$ cao là "mô hình đúng" | Quan hệ giả, overfitting | Kiểm tra ngoài mẫu (03), phần dư |
| Tin kết quả thí điểm một cửa hàng | Winner's curse | Dùng cận dưới CI; tái lập |

---

## V. Tools & Templates

### 5.1. Công cụ

| Công cụ | Dùng cho | Chi phí/giới hạn (tra tháng 12/2026; tham khảo, có thể thay đổi) |
|---|---|---|
| **Google Sheets** | `T.TEST`, `CHISQ.TEST`, `NORM.S.DIST`, `LINEST`, `CORREL`; đủ cho kiểm định cơ bản và hồi quy bội nhỏ | Miễn phí với tài khoản Google; giới hạn của gói xem trang chính thức |
| **Microsoft Excel** | Cùng nhóm hàm; thêm tiện ích *Data Analysis ToolPak* (t-test, ANOVA, hồi quy) | Một tra cứu tháng 12/2026 cho thấy Microsoft 365 Personal (Mỹ) niêm yết 99,99 USD/năm hoặc 9,99 USD/tháng, gói Classic 69,99 USD/năm; giá Việt Nam chưa tra được (nguồn: office-watch.com, Capterra; cần đối chiếu trang Microsoft) |
| **Python (numpy, pandas, scipy)** | Mọi phép tính trong file này (mã đã chạy: numpy 1.26, pandas 2.3, scipy 1.17) | Miễn phí, mã nguồn mở |
| **Python statsmodels / scikit-learn** | Hồi quy có bảng tóm tắt đầy đủ, hồi quy logistic, chẩn đoán | Miễn phí; **chưa chạy thử trong phiên soạn**, cần kiểm tra khi dùng |
| **R** | Thống kê chuyên sâu (`lm`, `t.test`, `p.adjust`) | Miễn phí, mã nguồn mở (chưa tra lại trong phiên soạn) |
| **jamovi, JASP** | Phần mềm thống kê giao diện chuột, miễn phí, hợp người không viết mã | Theo hiểu biết của người soạn là miễn phí, mã nguồn mở; **chưa tra nguồn trong phiên này**, cần kiểm tra trang chính thức |

**Hàm Excel/Google Sheets tương ứng** (cú pháp tên hàm tham khảo, cần kiểm tra theo ngôn ngữ/phiên bản của phần mềm):

| Việc cần làm | Hàm |
|---|---|
| p-value t hai mẫu, phương sai không bằng nhau | `=T.TEST(mảng1; mảng2; 2; 3)` |
| t ghép cặp | `=T.TEST(mảng1; mảng2; 2; 1)` |
| Chi-bình phương độc lập | `=CHISQ.TEST(thực_tế; kỳ_vọng)` |
| Hệ số hồi quy và thống kê | `=LINEST(y; X; TRUE; TRUE)` |
| Giá trị tới hạn t | `=T.INV.2T(0,05; df)` |
| Khoảng tin cậy cho trung bình (t) | `=CONFIDENCE.T(0,05; độ_lệch_chuẩn; n)` |

### 5.2. Template tóm tắt kết quả cho chủ doanh nghiệp (1 trang)

```
CÂU HỎI: ................................................................
DỮ LIỆU: nguồn ........ | giai đoạn ........ | n = ...... | loại bỏ: .......
CHỈ SỐ CHÍNH (chọn trước): ................  Số phép kiểm đã xem: ......
KẾT QUẢ: chênh lệch = ...... (đơn vị) | CI95 = [......, ......] | p = ......
ĐỘ LỚN QUY RA TIỀN: ...... đồng/tháng (khoảng: ...... đến ......)
GIẢ ĐỊNH ĐÃ KIỂM TRA: độc lập □  phân phối □  nhiễu đã kiểm soát □
KẾT LUẬN: □ Hành động  □ Thu thêm dữ liệu  □ Không đủ bằng chứng
GIỚI HẠN: quan sát hay thí nghiệm? ...................................
```

---

## VI. Bài tập thực hành

Các đáp án số bên dưới đã được kiểm chứng bằng mã (L7 trong phiên soạn; mỗi phép tính có thể chạy lại bằng scipy/numpy theo cùng công thức).

**Bài 1 (nhị thức).** Một ngày có 25 đơn, xác suất mỗi đơn bị khách trả lại là 0,2. Tính số đơn trả lại kỳ vọng, độ lệch chuẩn, và $P(X\ge 9)$.

**Bài 2 (khoảng tin cậy).** Mẫu $n=36$ đơn, trung bình 85 nghìn đồng, độ lệch chuẩn 18. Tính CI95 cho trung bình thật (dùng $t_{35}^*=2{,}030$).

**Bài 3 (hai tỷ lệ).** Chiến dịch A: 90/600 khách phản hồi; chiến dịch B: 120/600. Kiểm định chênh lệch và dựng CI95 cho chênh.

**Bài 4 (power).** Muốn phát hiện tỷ lệ chuyển đổi tăng từ 10% lên 12% (power 80%, $\alpha=5\%$ hai phía). Mỗi nhóm cần khoảng bao nhiêu khách? Bạn nhận xét gì về thử nghiệm với 500 khách mỗi nhóm?

**Bài 5 (so sánh nhiều lần).** Năm kiểm định cho p thô: 0,001; 0,012; 0,030; 0,040; 0,200. Tính p hiệu chỉnh Bonferroni, Holm và BH; có bao nhiêu kết quả còn "có ý nghĩa" ở mức 5%?

**Bài 6 ($R^2$ hiệu chỉnh).** Mô hình hồi quy có $n=40$, 5 biến giải thích, $R^2=0{,}60$. Tính $R^2$ hiệu chỉnh.

**Bài 7 (VIF).** Một biến có $R_j^2=0{,}95$ khi hồi quy lên các biến còn lại. Tính VIF và SE của hệ số bị phình khoảng bao nhiêu lần.

**Bài 8 (odds).** Xác suất khách mua lại hiện là 0,2. Một yếu tố làm tăng odds lên 1,5 lần. Tính xác suất mới.

**Bài 9 (diễn giải).** Hồi quy doanh thu ngày theo chi quảng cáo cho hệ số 1,9 (p < 0,001). Thêm biến "cuối tuần" thì hệ số còn 0,7. Giải thích hiện tượng và nêu kết luận nên báo cho chủ cửa hàng.

**Bài 10 (case).** Một quán thí điểm khuyến mãi 2 tuần, doanh thu tăng 8% (p = 0,04, n = 14 ngày). Chủ quán muốn mở rộng 10 chi nhánh. Nêu ba lý do cần thận trọng và bạn đề xuất gì.

### Đáp án

**Bài 1.** $E[X]=25\times0{,}2=5$; $SD=\sqrt{25\times0{,}2\times0{,}8}=2{,}0$; $P(X\ge9)\approx 0{,}0468$ (khoảng 4,7%: ngày có ≥ 9 đơn trả lại là hiếm, cần soi nguyên nhân).

**Bài 2.** $SE=18/\sqrt{36}=3$; CI = $85\pm2{,}03\times3$ = **[78,91; 91,09]** nghìn đồng.

**Bài 3.** $\hat p_A=0{,}15$, $\hat p_B=0{,}20$, tỷ lệ gộp 0,175; $z=0{,}05/\sqrt{0{,}175\times0{,}825\times(2/600)}=2{,}279$, p = 0,0227. CI95 chênh (không gộp): [0,0071; 0,0929], tức B hơn A từ 0,7 đến 9,3 điểm %: có bằng chứng B tốt hơn, độ lớn chưa chắc.

**Bài 4.** Công thức xấp xỉ $n=\dfrac{\left(1{,}96\sqrt{2\bar p(1-\bar p)}+0{,}842\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_2-p_1)^2}\approx 3.841$ khách mỗi nhóm. Với 500 khách mỗi nhóm, power rất thấp (nhỏ hơn 20%): kết quả "không đáng kể" gần như chắc chắn dù hiệu ứng thật, và nếu có "đáng kể" thì ước lượng sẽ bị thổi phồng. Bài học: hiệu ứng nhỏ trên tỷ lệ thấp cần mẫu rất lớn (xem file 08).

**Bài 5.** Bonferroni (×5, tối đa 1): 0,005; 0,060; 0,150; 0,200; 1,000. Holm: 0,005; 0,048; 0,090; 0,090; 0,200. BH: 0,005; 0,030; 0,050; 0,050; 0,200. Ở mức 5%: Bonferroni giữ **1** kết quả; Holm giữ **2**; BH giữ **4** theo quy tắc chuẩn của BH (bác bỏ khi $p_{(i)}\le \frac{i}{m}\alpha$; $0{,}030\le 0{,}030$ và $0{,}040\le 0{,}040$ nên cả hai đều được giữ), nhưng chỉ còn **2** nếu đòi p hiệu chỉnh nhỏ hơn hẳn 0,05; hai giá trị bằng đúng 0,05 nằm sát ngưỡng nên nên báo cáo là "ranh giới". Holm không bao giờ kém hơn Bonferroni; BH kiểm soát FDR nên rộng hơn.

**Bài 6.** $R^2_{adj}=1-0{,}40\times\dfrac{39}{34}=0{,}5412$. Thấp hơn 0,60 vì phạt 5 biến trên 40 quan sát.

**Bài 7.** $VIF=1/(1-0{,}95)=20$; SE phình $\sqrt{20}\approx4{,}47$ lần: biến này gần như thừa thông tin so với các biến khác.

**Bài 8.** Odds hiện tại $0{,}2/0{,}8=0{,}25$; nhân 1,5 → 0,375; $p=0{,}375/1{,}375=0{,}2727$ (tăng 7,3 điểm %, chứ không phải tăng 50%).

**Bài 9.** Quảng cáo và cuối tuần đi cùng nhau (cuối tuần chi nhiều quảng cáo hơn và tự bán nhiều hơn). Mô hình đầu "gán" công của cuối tuần cho quảng cáo, nên hệ số bị thổi phồng (thiên lệch do bỏ sót biến). Báo chủ cửa hàng hiệu ứng của quảng cáo xấp xỉ 0,7 triệu doanh thu cho mỗi triệu chi (kèm CI), và nhắc rằng đây vẫn là quan sát, nên cần thí nghiệm để chắc nhân quả (như ở mục 2.9.6, hệ số thật 0,9 so với 1,9 thô).

**Bài 10.** Ba lý do: (1) mẫu 14 ngày, p sát 0,05, power thấp nên ước lượng 8% nhiều khả năng bị thổi phồng (winner's curse, mục 2.12.4); (2) không có nhóm đối chứng cùng thời gian: có thể do mùa vụ/lễ/thời tiết; (3) một cửa hàng đơn lẻ, khả năng không khái quát hóa. Đề xuất: thí điểm lặp ở 2-3 cửa hàng có đối chứng cùng thời gian, ghi trước chỉ số chính, tính cỡ mẫu theo mức hiệu quả tối thiểu cần để hòa vốn khuyến mãi, mở rộng theo cận dưới CI.

---

## PHỤ LỤC: CHECKLIST PHÂN TÍCH THỐNG KÊ TỔNG HỢP

### A. Trước khi phân tích

- □ Viết lại câu hỏi kinh doanh thành giả thuyết kiểm chứng được; chọn **một chỉ số chính** trước khi xem dữ liệu
- □ Xác định **đơn vị quan sát** (đơn, khách, ngày, cửa hàng) và kiểm tra tính độc lập
- □ Đặt **mức chênh lệch tối thiểu có ý nghĩa kinh doanh** (quy ra tiền)
- □ Tính cỡ mẫu theo power 80% nếu còn thu thập thêm dữ liệu
- □ Kiểm tra chất lượng dữ liệu (thiếu, trùng, lỗi nhập, đơn hủy/hoàn)
- □ Dữ liệu cá nhân đã ẩn danh/giả danh; mục đích phân tích có căn cứ (xem 9-business-law-and-ethics/07)

### B. Trong khi phân tích

- □ Chọn phép kiểm theo bảng 2.6.1 (mặc định hai nhóm độc lập: Welch)
- □ Kiểm tra giả định (độc lập, ngoại lệ, tần số kỳ vọng ≥ 5, phần dư)
- □ Báo cáo **chênh lệch, CI95, effect size** cùng với p-value
- □ Nếu xem nhiều chỉ số/nhóm: ghi rõ số phép kiểm; hiệu chỉnh Holm hoặc BH
- □ Với hồi quy: kiểm tra VIF, phần dư, Breusch–Pagan; dùng SE bền vững khi nghi ngờ
- □ Với dữ liệu lệch/mẫu nhỏ: bootstrap hoặc phi tham số

### C. Khi diễn giải

- □ Không diễn giải p-value như xác suất giả thuyết đúng
- □ "Không đáng kể" được nói là "chưa đủ bằng chứng", kèm power/CI
- □ Hệ số hồi quy chỉ đọc là "giữ các biến *trong mô hình* không đổi", chưa phải nhân quả
- □ Với kết quả từ mẫu nhỏ/thí điểm: dùng cận dưới CI để lập kế hoạch
- □ Quy kết quả ra **tiền** và ghi giới hạn (quan sát hay thí nghiệm)
- □ Tái lập/kiểm tra ngoài mẫu trước khi mở rộng; thí nghiệm có đối chứng ở file 08

### D. Bảng công thức tổng hợp

| Nội dung | Công thức |
|---|---|
| Nhị thức | $P(X=k)=\binom nk p^k(1-p)^{n-k}$; $E=np$; $Var=np(1-p)$ |
| Poisson | $P(X=k)=\lambda^ke^{-\lambda}/k!$; $E=Var=\lambda$ |
| Chuẩn hóa | $z=(x-\mu)/\sigma$ |
| Bayes | $P(A\mid B)=P(B\mid A)P(A)/P(B)$ |
| Sai số chuẩn trung bình | $SE=s/\sqrt n$ |
| CI trung bình | $\bar x\pm t^*_{n-1}\,s/\sqrt n$ |
| CI tỷ lệ (Wald / Wilson) | $\hat p\pm z\sqrt{\hat p(1-\hat p)/n}$ / công thức Wilson (2.4) |
| Cỡ mẫu cho sai số biên $E$ (tỷ lệ) | $n=z^2p(1-p)/E^2$ |
| t một mẫu / ghép cặp | $t=(\bar x-\mu_0)/(s/\sqrt n)$; $t=\bar d/(s_d/\sqrt n)$ |
| Welch t | $t=(\bar x_1-\bar x_2)/\sqrt{s_1^2/n_1+s_2^2/n_2}$ |
| z hai tỷ lệ | $z=(\hat p_1-\hat p_2)/\sqrt{\hat p(1-\hat p)(1/n_1+1/n_2)}$ |
| Chi-bình phương | $\chi^2=\sum(O-E)^2/E$; $df=(r-1)(c-1)$ |
| ANOVA | $F=MS_{giữa}/MS_{trong}$; $\eta^2=SS_{giữa}/SS_{tổng}$ |
| Cohen $d$ / $h$ | $d=(\bar x_1-\bar x_2)/s_p$; $h=2\arcsin\sqrt{p_1}-2\arcsin\sqrt{p_2}$ |
| Family-wise error | $1-(1-\alpha)^m$ |
| Bonferroni / Holm / BH | $p\cdot m$; $\max_{j\le i}(m-j+1)p_{(j)}$; $\min_{j\ge i}\,m\,p_{(j)}/j$ |
| OLS | $\hat\beta=(X^\top X)^{-1}X^\top y$; $s^2=SSE/(n-k)$; $Var(\hat\beta)=s^2(X^\top X)^{-1}$ |
| $R^2$ / hiệu chỉnh | $1-SSE/SST$; $1-(1-R^2)(n-1)/(n-k)$ |
| VIF | $1/(1-R_j^2)$ |
| Khoảng dự báo 1 điểm | $\hat y\pm t^*\,s\sqrt{1+x_0^\top(X^\top X)^{-1}x_0}$ |
| Logit / odds ratio | $\ln\frac p{1-p}=X\beta$; $OR=e^{\beta}$ |
| Bootstrap CI percentile | phân vị 2,5% và 97,5% của $B$ thống kê lấy lại mẫu |

---

*Tài liệu tham khảo: W. S. Gosset ("Student", 1908), "The probable error of a mean", Biometrika 6(1), 1-25 (thông tin lịch sử qua Wikipedia và bài tiểu sử, tra tháng 12/2026; chưa đọc bản gốc); Open Science Collaboration (2015), "Estimating the reproducibility of psychological science", Science 349(6251), aac4716 (số liệu 97%/36%/một nửa hiệu ứng tra qua PubMed và tóm tắt, tháng 12/2026); R. A. Fisher (1925), Statistical Methods for Research Workers; J. Neyman và E. S. Pearson (1933), Philosophical Transactions of the Royal Society A; B. Efron (1979), "Bootstrap Methods: Another Look at the Jackknife", Annals of Statistics; Y. Benjamini và Y. Hochberg (1995), JRSS B; S. Holm (1979), Scandinavian Journal of Statistics; E. B. Wilson (1927), JASA; B. L. Welch (1947), Biometrika; J. Cohen (1988), Statistical Power Analysis for the Behavioral Sciences; Wasserstein và Lazar (2016), The American Statistician (tuyên bố ASA về p-value; chưa đọc bản gốc); A. Gelman và J. Carlin (2014), Perspectives on Psychological Science (sai lầm loại S/M); tra cứu giá Microsoft 365 qua office-watch.com và Capterra (tháng 12/2026, giá có thể thay đổi, chưa có giá Việt Nam); Luật 91/2025/QH15 và Nghị định 356/2025 (cần đối chiếu văn bản hiện hành). Mã L1-L7 chạy với Python 3 (numpy 1.26, scipy 1.17); mọi dữ liệu trong ví dụ và case là giả lập (seed 42, 7, 11, 2026, 99, 1908, 2015, 88), mọi tên doanh nghiệp SME là giả định minh họa.*
