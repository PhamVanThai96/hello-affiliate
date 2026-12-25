# 08. Tỷ giá hối đoái (Exchange Rates) - Hiểu giá của đồng tiền để bảo vệ biên lợi nhuận

> **Mục tiêu**: Giúp chủ SME đọc đúng bảng tỷ giá, hiểu vì sao tỷ giá biến động (cung cầu, ngang giá sức mua, ngang giá lãi suất, chính sách của Ngân hàng Nhà nước), đo được rủi ro tỷ giá của chính doanh nghiệp mình và chọn công cụ phòng ngừa phù hợp khi báo giá, nhập hàng, vay vốn và xuất khẩu.

*Thời điểm cập nhật số liệu: 11/12/2026. Tỷ giá thay đổi hằng ngày; trước khi ra quyết định phải lấy số mới từ Ngân hàng Nhà nước (NHNN) và ngân hàng giao dịch.*

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist và công thức tổng hợp

## I. Khái niệm & Lý thuyết

### 1.1. Tỷ giá giải quyết vấn đề gì?

Mỗi quốc gia dùng một đồng tiền riêng, nhưng hàng hóa, vốn và con người đi qua biên giới. Một xưởng gỗ ở Bình Dương trả lương bằng đồng (VND), nhập gỗ bằng đô la Mỹ (USD) và bán ghế cho khách Mỹ bằng USD. Để so được chi phí với doanh thu, cần một "giá" quy đổi giữa hai đồng tiền. **Tỷ giá hối đoái (exchange rate)** chính là giá đó.

Tỷ giá quan trọng với SME vì nó có thể đổi lãi thành lỗ dù không có gì thay đổi trong xưởng:

| Quyết định kinh doanh | Tỷ giá tác động thế nào |
|---|---|
| Báo giá xuất khẩu | Giá USD cố định, đồng thu về bằng VND thay đổi theo tỷ giá |
| Nhập nguyên liệu, máy móc | Giá vốn tính bằng VND tăng khi USD, EUR, CNY lên giá |
| Định giá bán trong nước | Hàng nhập đắt lên, phải chọn tăng giá hay chịu giảm biên |
| Tồn kho | Mua trước khi tỷ giá tăng có lợi, nhưng tốn vốn và rủi ro ế |
| Vay vốn | Vay USD lãi thấp hơn nhưng nợ gốc tăng nếu VND mất giá |
| Đầu tư ra nước ngoài | Giá trị tài sản quy đổi về VND lên xuống |

### 1.2. Cách niêm yết tỷ giá

#### 1.2.1. Niêm yết trực tiếp và gián tiếp

| Kiểu | Ý nghĩa | Ví dụ | Đọc là |
|---|---|---|---|
| Trực tiếp (direct quotation) | Số đơn vị **nội tệ** đổi 1 đơn vị ngoại tệ | USD/VND = 26.250 | 1 USD = 26.250 đồng |
| Gián tiếp (indirect quotation) | Số đơn vị **ngoại tệ** đổi 1 đơn vị nội tệ | VND/USD = 0,0000381 | 1 đồng = 0,0000381 USD |

Việt Nam dùng niêm yết trực tiếp. Hệ quả cần nhớ: **tỷ giá USD/VND tăng nghĩa là VND mất giá** (phải bỏ nhiều đồng hơn để mua 1 USD).

Lưu ý ký hiệu: thị trường viết "USD/VND = 26.250" theo quy ước cặp tiền (đồng yết giá đứng trước). Một số báo viết "26.250 VND/USD" theo nghĩa đơn vị. Cả hai cùng chỉ một điều, nên hãy luôn tự hỏi: "1 đơn vị đồng nào bằng bao nhiêu đơn vị đồng kia?".

#### 1.2.2. Giá mua, giá bán và chênh lệch (spread)

Ngân hàng niêm yết từ **phía ngân hàng**:

- **Giá mua (bid)**: ngân hàng mua ngoại tệ của bạn. Đây là giá nhà xuất khẩu nhận.
- **Giá bán (ask)**: ngân hàng bán ngoại tệ cho bạn. Đây là giá nhà nhập khẩu trả.

Bảng Vietcombank lúc 19:42 ngày 11/12/2026 (đồng trên 1 đơn vị ngoại tệ), nguồn [VietNamNet tổng hợp tỷ giá Vietcombank](https://dantocphattrien.vietnamnet.vn/ngan-hang/vietcombank/ty-gia):

| Ngoại tệ | Mua tiền mặt | Mua chuyển khoản | Bán ra |
|---|---|---|---|
| USD | 25.840 | 25.870 | 26.250 |
| EUR | 27.485 | 27.763 | 28.935 |
| JPY | 155,83 | 157,40 | 166,56 |
| CNY | 3.803 | 3.842 | 3.965 |

Chênh lệch USD giữa bán ra và mua chuyển khoản: $26.250 - 25.870 = 380$ đồng, tức $380 / 25.870 = 1{,}47\%$. **Tại sao có spread?** Ngân hàng chịu chi phí vận hành và rủi ro giữ ngoại tệ khi chưa tìm được người mua đối ứng. Với doanh nghiệp, spread là chi phí thật: đổi 1 triệu USD sang VND rồi đổi ngược lại mất khoảng 380 triệu đồng. Đó là lý do phòng ngừa tự nhiên (dùng USD thu được để trả USD) rất có giá trị.

Doanh nghiệp doanh số ngoại tệ đáng kể thường **thỏa thuận được giá tốt hơn bảng niêm yết**. Giá giữa các thời điểm trong ngày cũng khác nhau: sáng cùng ngày 11/12, [Báo Tin tức](https://baotintuc.vn/ty-gia-usd-hom-nay-1112-vietcombank-bidv-cung-tang-gia-post1410145.html) ghi Vietcombank mua 25.800, bán 26.180.

#### 1.2.3. Tỷ giá chéo (cross rate)

Khi không có thị trường trực tiếp giữa hai ngoại tệ, suy ra qua đồng thứ ba. Ví dụ muốn đổi EUR sang USD qua VND:

$$S_{EUR/USD}^{\text{mua EUR}} = \frac{\text{Ngân hàng mua EUR bằng VND}}{\text{Ngân hàng bán USD lấy VND}} = \frac{27.763}{26.250} = 1{,}0576$$

Bạn bán EUR cho ngân hàng nhận 27.763 đồng, rồi dùng đồng mua USD ở giá 26.250. Qua hai lần giao dịch, bạn trả spread hai lần. Chiều ngược lại: $28.935 / 25.870 = 1{,}1185$. Khoảng cách 1,0576 đến 1,1185 (khoảng 5,8%) cho thấy đổi vòng rất tốn kém; hãy hỏi ngân hàng giá EUR/USD trực tiếp.

#### 1.2.4. Tính phần trăm mất giá cho đúng

Nếu USD/VND đi từ 25.000 lên 26.250 (giả định minh họa):

- USD **tăng giá**: $26.250/25.000 - 1 = 5{,}00\%$.
- VND **mất giá**: $\dfrac{1/26.250 - 1/25.000}{1/25.000} = 25.000/26.250 - 1 = -4{,}76\%$.

Hai con số khác nhau vì mẫu số khác nhau. Khi nói chuyện với ngân hàng hoặc đối tác, phải nói rõ "đồng nào tăng hay giảm bao nhiêu".

| Thuật ngữ | Cơ chế gây ra |
|---|---|
| Lên giá/giảm giá (appreciation/depreciation) | Thị trường tự vận động |
| Nâng giá/phá giá (revaluation/devaluation) | Nhà nước chủ động đổi mức neo |

### 1.3. Tỷ giá danh nghĩa và tỷ giá thực

**Tỷ giá danh nghĩa (nominal exchange rate, $E$)** là con số trên bảng giá. Nó không nói hàng Việt Nam đắt hay rẻ, vì giá cả hai nước cũng thay đổi.

**Tỷ giá thực (real exchange rate, RER)** điều chỉnh theo lạm phát:

$$RER = E \times \frac{P^*}{P}$$

Trong đó $E$ là số đồng đổi 1 USD, $P^*$ là mức giá ở nước ngoài, $P$ là mức giá trong nước.

**Tại sao công thức này?** Tử số $E \times P^*$ là giá của một giỏ hàng Mỹ tính bằng đồng. Mẫu số $P$ là giá của giỏ tương tự ở Việt Nam. Tỷ số cho biết một giỏ hàng Mỹ đổi được bao nhiêu giỏ hàng Việt:

- RER **tăng**: hàng Việt rẻ tương đối (VND mất giá thực), có lợi cho xuất khẩu.
- RER **giảm**: hàng Việt đắt tương đối (VND lên giá thực), bất lợi cho xuất khẩu.

Dạng thay đổi theo năm:

$$\frac{RER_1}{RER_0} = \frac{E_1}{E_0} \times \frac{1+\pi^*}{1+\pi}$$

#### 1.3.1. Ví dụ với số công bố gần nhất

Dữ kiện:

- Giá bán USD tại Vietcombank: 26.377 ngày 31/12/2025 ([Thị trường Tài chính Tiền tệ](https://thitruongtaichinhtiente.vn/ngay-31-12-ty-gia-trung-tam-giam-3-dong-75828.html)) và 26.250 ngày 11/12/2026.
- Lạm phát Việt Nam: CPI tháng 11/2026 tăng 3,14% so cùng kỳ; bình quân 11 tháng tăng 4,44% ([Cục Thống kê qua Thị trường Tài chính Tiền tệ](https://thitruongtaichinhtiente.vn/11-thang-nam-2026-cpi-tang-4-44-lam-phat-co-ban-tang-4-19-87488.html)).
- Lạm phát Mỹ: số chính thức 12 tháng gần nhất tìm được là 3,7% đến tháng 9/2026 ([BLS CPI](https://www.bls.gov/news.release/cpi.htm)); do gián đoạn thu thập dữ liệu cuối 2025, một số kỳ sau không công bố được mức 12 tháng.

Tính với CPI Việt Nam 3,14%:

1. $E_1/E_0 = 26.250/26.377 = 0{,}99519$
2. $(1+\pi^*)/(1+\pi) = 1{,}037/1{,}0314 = 1{,}00543$
3. $RER_1/RER_0 = 0{,}99519 \times 1{,}00543 = 1{,}0006$

Tính với CPI bình quân 4,44%: $0{,}99519 \times 1{,}037/1{,}0444 = 0{,}988$.

**Đọc kết quả**: so với USD, giá thực gần như đi ngang hoặc VND lên giá thực khoảng 1,2%, tùy chọn chỉ số lạm phát. Đây là phép minh họa vì **kỳ của hai chỉ số lạm phát không trùng nhau**. Bài học là phương pháp: đừng kết luận "xuất khẩu đang được lợi tỷ giá" chỉ vì nhìn con số danh nghĩa.

### 1.4. NEER và REER

Việt Nam buôn bán với nhiều nước, nên chỉ nhìn USD là thiếu.

- **NEER (Nominal Effective Exchange Rate)**: chỉ số tỷ giá danh nghĩa bình quân theo trọng số thương mại.
- **REER (Real Effective Exchange Rate)**: NEER điều chỉnh lạm phát.

Quy ước dùng trong bài (theo cách IMF thường làm): **chỉ số tăng nghĩa là đồng nội tệ lên giá**. Với $e_i$ là số đồng đổi 1 đơn vị ngoại tệ $i$ và $w_i$ là trọng số thương mại ($\sum w_i = 1$):

$$REER = 100 \times \prod_i \left( \frac{1+\pi_{VN}}{(1+\Delta e_i)(1+\pi_i)} \right)^{w_i}$$

**Tại sao dùng trung bình nhân thay vì trung bình cộng?** Vì tỷ giá là tỷ số: tăng 100% rồi giảm 50% phải về lại điểm đầu. Trung bình nhân bảo đảm điều đó, còn trung bình cộng thì không.

Ví dụ giả định minh họa (trọng số và biến động của CNY, EUR và lạm phát đối tác là số tự đặt):

| Đối tác | Trọng số $w_i$ | $\Delta e_i$ (VND/ngoại tệ) | Lạm phát đối tác | Tỷ số thực $q_i$ |
|---|---|---|---|---|
| Trung Quốc | 45% | +2,00% | 1,0% | 1,0012 |
| Mỹ | 35% | -0,48% | 3,7% | 0,9994 |
| Khu vực Euro | 20% | +3,00% | 2,5% | 0,9769 |

Lạm phát Việt Nam lấy 3,14%. Kết quả: $REER = 100 \times 1{,}0012^{0{,}45} \times 0{,}9994^{0{,}35} \times 0{,}9769^{0{,}20} \approx 99{,}57$, còn $NEER \approx 98{,}70$.

Diễn giải: về danh nghĩa VND mất giá khoảng 1,3% so với rổ, nhưng lạm phát trong nước (3,14%) cao hơn của Trung Quốc và khu vực Euro đã bù lại phần lớn, nên chỉ còn mất giá thực khoảng 0,4%.

### 1.5. Dòng lịch sử lý thuyết

| Thời điểm | Mốc | Đóng góp |
|---|---|---|
| Thế kỷ 16 | Trường phái Salamanca (Tây Ban Nha) | Ý tưởng sơ khai: tiền nhiều ở đâu thì mua được ít hơn ở đó |
| 1918 | Gustav Cassel (Thụy Điển) | Đặt tên và phát triển ngang giá sức mua (PPP) khi các nước phải định lại tỷ giá sau Thế chiến I |
| 1923 | John Maynard Keynes, *A Tract on Monetary Reform* | Trình bày ngang giá lãi suất có phòng ngừa |
| 1944-1971 | Hệ thống Bretton Woods | Tỷ giá neo theo USD, USD đổi ra vàng |
| 1960s | Robert Mundell, Marcus Fleming | Mô hình nền kinh tế mở, nền tảng của "bộ ba bất khả thi" |
| 1976 | Rudiger Dornbusch | Mô hình "overshooting": giá hàng chậm điều chỉnh nên tỷ giá phản ứng quá mức |
| 1983 | Meese và Rogoff | Chỉ ra các mô hình khó dự báo tỷ giá ngắn hạn tốt hơn bước đi ngẫu nhiên |

Mốc 1983 là điều SME nên nhớ nhất: **không ai dự báo tỷ giá ngắn hạn đáng tin**. Mục tiêu quản trị rủi ro không phải đoán đúng mà là **chịu được khi đoán sai**.

## II. Chi tiết từng thành phần

### 2.1. Cung cầu ngoại tệ

Trong thị trường thả nổi, tỷ giá là giá cân bằng của cung và cầu ngoại tệ.

| Nguồn **cung** USD (người bán USD lấy VND) | Nguồn **cầu** USD (người cần mua USD) |
|---|---|
| Doanh nghiệp xuất khẩu | Doanh nghiệp nhập khẩu |
| Vốn FDI giải ngân | Trả nợ, trả lãi vay nước ngoài |
| Kiều hối, khách du lịch quốc tế | Người Việt du học, du lịch, chữa bệnh |
| Vay nước ngoài, đầu tư gián tiếp vào | Chuyển lợi nhuận FDI về nước, vốn rút ra |
| NHNN bán dự trữ | NHNN mua vào bổ sung dự trữ |

```
  Tỷ giá (VND/USD)
      |
      |   \                              /  S (cung USD)
      |     \                          /
      |       \                      /
   E1 |---------\------------------+·········· cân bằng mới khi D dịch phải
      |           \              /  \
   E0 |·············\··········+     \  D1 (cầu USD tăng: nhập khẩu, trả nợ)
      |               \      /  \      \
      |                 \  /      \  D0
      |                  /          \
      +---------------------------------------- Lượng USD
                          Q0     Q1
```

**Tại sao đường cầu dốc xuống?** USD đắt thì hàng nhập đắt theo đồng, người ta mua ít hơn nên cần ít USD hơn. **Tại sao đường cung dốc lên?** USD đắt thì hàng Việt rẻ theo USD, bán được nhiều hơn, thu về nhiều USD hơn (điều này phụ thuộc độ co giãn, xem mục 2.7).

| Yếu tố tăng | Tác động lên USD/VND | Kênh truyền |
|---|---|---|
| Lạm phát Việt Nam cao hơn đối tác | Tăng | Hàng Việt đắt, giảm xuất, tăng nhập |
| Lãi suất USD (Fed) | Tăng | Vốn muốn giữ USD |
| Lãi suất VND | Giảm | Giữ VND hấp dẫn hơn |
| Xuất siêu, FDI, kiều hối | Giảm | Cung USD tăng |
| Nhập siêu, trả nợ ngoại tệ dồn dập | Tăng | Cầu USD tăng |
| Kỳ vọng VND mất giá | Tăng | Găm giữ ngoại tệ, mua sớm |

Ví dụ thực: ngày 9/12/2026, Fed nâng lãi suất lên khoảng 4,00-4,25% ([thông cáo FOMC](https://www.federalreserve.gov/monetarypolicy/files/monetary20261209a1.pdf)), nhưng tuần 7-11/12 tỷ giá USD/VND lại **giảm** ([Thời báo Tài chính](https://thoibaotaichinhvietnam.vn/thi-truong-tien-te-tuan-7-11-12-fed-tang-lai-suat-song-usd-giam-ngan-hang-nha-nuoc-hut-rong-hon-25-000-ty-dong-208428.html)). Lý do được nêu: thị trường đã phản ánh việc tăng lãi từ trước và phát biểu của Chủ tịch Fed bớt cứng rắn hơn dự đoán. Bài học: giá phản ứng với **điều bất ngờ so với kỳ vọng**, không phải với bản thân tin tức.

### 2.2. Ngang giá sức mua (Purchasing Power Parity - PPP)

#### 2.2.1. Quy luật một giá

Nếu không có chi phí vận chuyển, thuế và rào cản, một hàng hóa giống hệt nhau phải có cùng giá khi quy về một đồng tiền. Nếu không, người ta mua nơi rẻ, bán nơi đắt (arbitrage) cho đến khi giá hội tụ.

$$P = E \times P^*$$

#### 2.2.2. PPP tuyệt đối và tương đối

| Dạng | Công thức | Ý nghĩa |
|---|---|---|
| Tuyệt đối | $E_{PPP} = P / P^*$ | Tỷ giá làm hai giỏ hàng giống nhau có cùng giá |
| Tương đối | $\dfrac{E_1}{E_0} = \dfrac{1+\pi}{1+\pi^*}$ | Nước lạm phát cao hơn thì đồng tiền mất giá tương ứng |

**Tại sao PPP tương đối dùng được hơn?** Phần chi phí cố định (vận chuyển, thuế) làm mức giá không bằng nhau, nhưng nếu chúng không đổi nhiều thì **tốc độ thay đổi** vẫn tuân theo chênh lệch lạm phát.

Ví dụ giả định minh họa dài hạn: $E_0 = 26.250$, lạm phát Việt Nam 4%/năm, Mỹ 2,5%/năm.

- Sau 1 năm: $26.250 \times 1{,}04/1{,}025 = 26.634$.
- Sau 5 năm: $26.250 \times (1{,}04/1{,}025)^5 \approx 28.228$.

Doanh nghiệp ký hợp đồng dài hạn nên chạy kịch bản này như một đường nền, không phải dự báo.

#### 2.2.3. Chỉ số Big Mac và PPP của World Bank

The Economist giới thiệu chỉ số Big Mac năm 1986 để minh họa PPP bằng một sản phẩm gần như đồng nhất toàn cầu. Một trang tổng hợp bên thứ ba ([bigmacindex.app](https://bigmacindex.app/country/vietnam/)) ghi giá Big Mac Việt Nam tháng 7/2026 là 76.000 đồng, tức VND "bị định giá thấp" khoảng 53,5% so với USD. Số này chưa đối chiếu được với công bố gốc của The Economist, chỉ nên xem là minh họa:

- Quy đổi: $76.000 / 26.255 = 2{,}89$ USD.
- Giá ngụ ý tại Mỹ: $2{,}89 / (1-0{,}535) \approx 6{,}22$ USD.
- Tỷ giá PPP theo bánh: $76.000 / 6{,}22 \approx 12.219$ đồng/USD.

Ngân hàng Thế giới ước tính hệ số quy đổi PPP (GDP) của Việt Nam năm 2025 khoảng 6.991 đồng cho 1 đô la quốc tế ([World Bank PPP conversion factor](https://data.worldbank.org/indicator/PA.NUS.PPP)). Chia cho tỷ giá hiện hành 26.250 (khác kỳ, chỉ để minh họa) cho ra mức giá chung ở Việt Nam khoảng 27% mức quốc tế.

**Đọc đúng**: "VND bị định giá thấp 50%" **không** có nghĩa VND sắp tăng giá gấp đôi. Nước thu nhập thấp thường có dịch vụ (tiền thuê, lương phục vụ) rẻ vì năng suất khu vực này thấp hơn so với khu vực xuất khẩu (hiệu ứng Balassa-Samuelson, 1964). Với SME, PPP cho thấy **lợi thế chi phí nội địa**, không phải tín hiệu mua bán ngoại tệ.

| Hạn chế của PPP | Hệ quả thực tế |
|---|---|
| Nhiều hàng không trao đổi được (cắt tóc, thuê nhà) | Giá không hội tụ |
| Thuế nhập khẩu, vận chuyển, hạn ngạch | Chênh lệch giá tồn tại lâu |
| Giá cứng, hợp đồng dài | Điều chỉnh chậm, thường nhiều năm |
| Dòng vốn chi phối ngắn hạn | PPP vô dụng cho dự báo vài tháng |

### 2.3. Ngang giá lãi suất (Interest Rate Parity)

#### 2.3.1. Vấn đề

Lãi suất VND cao hơn nhiều lãi suất USD. Tại sao không vay USD rồi gửi VND để ăn chênh lệch? Vì cuối kỳ phải đổi VND về USD, và tỷ giá lúc đó là ẩn số.

#### 2.3.2. Ngang giá lãi suất có phòng ngừa (Covered Interest Parity - CIP)

Nếu khóa tỷ giá tương lai bằng hợp đồng kỳ hạn, hai cách làm sau phải cho cùng kết quả:

- Cách A: có 1 USD, đổi sang VND ($S$), gửi lãi VND, được $S \times (1 + r_{VND} \cdot t)$ đồng.
- Cách B: gửi 1 USD lãi $r_{USD}$, được $(1 + r_{USD} \cdot t)$ USD, bán kỳ hạn ở giá $F$, được $F \times (1 + r_{USD} \cdot t)$ đồng.

Cân bằng hai vế:

$$F = S \times \frac{1 + r_{VND} \times t}{1 + r_{USD} \times t}$$

**Tại sao phải bằng?** Nếu cách A lời hơn, mọi người làm cách A, đẩy $S$, $F$ và lãi suất dịch chuyển đến khi hết chênh lệch. Do đó **tỷ giá kỳ hạn không phải dự báo tương lai**; nó là phép tính từ lãi suất.

Ví dụ minh họa 90 ngày: $S = 26.250$; lãi VND 3 tháng liên ngân hàng khoảng 8% (tuần 7-11/12/2026, [Thời báo Tài chính](https://thoibaotaichinhvietnam.vn/thi-truong-tien-te-tuan-7-11-12-fed-tang-lai-suat-song-usd-giam-ngan-hang-nha-nuoc-hut-rong-hon-25-000-ty-dong-208428.html)); lãi USD 3 tháng giả định 4,2%; quy ước 360 ngày.

$$F = 26.250 \times \frac{1 + 0{,}08 \times 0{,}25}{1 + 0{,}042 \times 0{,}25} = 26.250 \times \frac{1{,}0200}{1{,}0105} \approx 26.497$$

Tức kỳ hạn cao hơn giao ngay khoảng 0,94% cho 3 tháng (khoảng 3,8%/năm).

#### 2.3.3. Thực tế Việt Nam: trần tỷ giá kỳ hạn

CIP giả định vốn chạy tự do. Ở Việt Nam, tỷ giá kỳ hạn USD/VND của ngân hàng với khách hàng bị **trần** theo Thông tư 02/2021/TT-NHNN (bản hợp nhất [108/2026/VBHN-TT-NHNN](https://lawplayer.com/vn/act/vn-congbao-470602), cần đối chiếu văn bản hiện hành): trần được xác định từ tỷ giá giao ngay tại ngày giao dịch, chênh lệch giữa **lãi suất tái cấp vốn** của NHNN và **lãi suất mục tiêu của Fed** (lấy mức thấp của khoảng), và kỳ hạn. Kỳ hạn tối đa 365 ngày.

Diễn đạt thành công thức xấp xỉ (cách hiểu của người viết, ngân hàng có thể tính theo quy ước ngày khác):

$$F_{max} \approx S \times \left(1 + (r_{TCV} - r_{Fed}) \times \frac{n}{365}\right)$$

Với $r_{TCV} = 4{,}5\%$ (mức áp dụng từ 2023 theo trang [lãi suất NHNN](https://sbv.gov.vn/en/l%C3%A3i-su%E1%BA%A5t1); chưa thấy quyết định thay đổi trong 2026), $r_{Fed} = 4{,}00\%$, $S = 26.250$:

| Kỳ hạn | Trần xấp xỉ |
|---|---|
| 30 ngày | 26.261 |
| 90 ngày | 26.282 |
| 180 ngày | 26.315 |
| 365 ngày | 26.381 |

So với CIP thị trường (26.497 cho 90 ngày), trần thấp hơn nhiều. Hệ quả thực tế cho SME nhập khẩu: khi trần "ràng buộc", ngân hàng ít hào hứng bán kỳ hạn, hoặc yêu cầu điều kiện kèm theo; đừng mặc định luôn mua được kỳ hạn đúng lượng, đúng giá. Hỏi giá sớm.

Cùng thời kỳ, NHNN triển khai hoán đổi USD/VND 182 ngày với các ngân hàng (mua giao ngay 24.399, bán kỳ hạn 24.704, chênh khoảng 2,51%/năm, quy mô tối đa 2 tỷ USD, theo [Vietstock](https://vietstock.vn/2026/11/nhnn-trien-khai-nghiep-vu-hoan-doi-ngoai-te-ky-han-6-thang-757-1511563.htm)). Đây là nghiệp vụ giữa NHNN và ngân hàng để bơm thanh khoản đồng, **không phải** tỷ giá doanh nghiệp giao dịch được.

#### 2.3.4. Ngang giá lãi suất không phòng ngừa (UIP)

$$E[S_1] = S_0 \times \frac{1 + r_{VND}}{1 + r_{USD}}$$

UIP nói chênh lệch lãi suất bằng mức mất giá **kỳ vọng**. Thực tế UIP thường sai ngắn hạn: đồng tiền lãi cao nhiều khi không mất giá tương ứng trong thời gian dài rồi sụt mạnh một lần. Giao dịch ăn chênh lệch này (carry trade) giống "nhặt đồng xu trước đầu xe lu". Doanh nghiệp không nên vay USD chỉ vì lãi USD thấp hơn nếu không có nguồn thu USD.

### 2.4. Chế độ tỷ giá

| Chế độ | Cách vận hành | Ưu điểm | Nhược điểm | Ví dụ điển hình |
|---|---|---|---|---|
| Dùng đồng tiền nước khác | Bỏ nội tệ | Hết rủi ro tỷ giá với đồng neo | Mất chính sách tiền tệ | Ecuador (USD) |
| Hội đồng tiền tệ | Neo cứng, nội tệ được đảm bảo bằng ngoại tệ | Kỷ luật, lạm phát thấp | Không thể làm người cho vay cuối cùng | Hồng Kông |
| Neo cố định | Giữ quanh mức công bố | Dễ lập kế hoạch | Dễ bị tấn công đầu cơ | Ả Rập Xê Út |
| Thả nổi có quản lý | Thị trường định giá trong khuôn khổ, nhà nước can thiệp | Linh hoạt có kiểm soát | Cần dự trữ và uy tín | Việt Nam |
| Thả nổi hoàn toàn | Thị trường quyết định | Chính sách tiền tệ độc lập | Biến động lớn | Mỹ, khu vực Euro |

#### 2.4.1. Bộ ba bất khả thi

Một nước không thể đồng thời có cả ba: (1) tỷ giá ổn định, (2) vốn tự do di chuyển, (3) chính sách tiền tệ độc lập.

```
               Tỷ giá ổn định
                    /\
                   /  \
        Hội đồng  /    \  Việt Nam: ưu tiên ổn định tỷ giá
        tiền tệ  /      \  và độc lập tiền tệ tương đối,
                /        \  nên giữ quản lý dòng vốn
               /__________\
   Vốn tự do            Chính sách tiền tệ độc lập
         \                /
          Thả nổi (Mỹ, Euro)
```

**Tại sao?** Nếu vốn tự do và tỷ giá cố định, lãi suất trong nước phải bám lãi suất nước neo, nếu không vốn sẽ chạy ra hoặc đổ vào làm vỡ mức neo. Vì thế Việt Nam duy trì quản lý ngoại hối: hạn chế thanh toán, niêm yết bằng ngoại tệ, điều kiện cho vay ngoại tệ, trần kỳ hạn.

### 2.5. Cơ chế tỷ giá của Việt Nam: tỷ giá trung tâm và biên độ

#### 2.5.1. Cách vận hành

Từ ngày 04/01/2016, theo Quyết định 2730/QĐ-NHNN, NHNN công bố **tỷ giá trung tâm** hằng ngày. NHNN nêu tỷ giá này tham chiếu diễn biến bình quân liên ngân hàng, rổ 8 đồng tiền (USD, EUR, CNY, JPY, SGD, KRW, TWD, THB) và cân đối vĩ mô; trọng số không công bố ([EBC tổng hợp](https://www.ebc.com/vi/forex/ty-gia-trung-tam-la-gi-cach-nhnn-xac-dinh-va-vi-sao-khac-ty-gia-ngan-hang)).

Ngân hàng được giao dịch giao ngay USD/VND trong biên độ **±5%** quanh tỷ giá trung tâm (từ 17/10/2022, Quyết định 1747/QĐ-NHNN, nới từ ±3%; [SGGP](https://www.sggp.org.vn/ngan-hang-nha-nuoc-tang-bien-do-ty-gia-usdvnd-tu-3-len-5-post655300.html)).

Ngày 11/12/2026 ([Báo Tin tức](https://baotintuc.vn/ty-gia-usd-hom-nay-1112-vietcombank-bidv-cung-tang-gia-post1410145.html)):

| Chỉ tiêu | Tính toán | Giá trị (đồng/USD) |
|---|---|---|
| Tỷ giá trung tâm | Công bố | 25.689 |
| Trần | $25.689 \times 1{,}05$ | 26.973 |
| Sàn | $25.689 \times 0{,}95$ | 24.405 |
| Vietcombank bán (19:42) | Niêm yết | 26.250 (cao hơn trung tâm 2,18%, cách trần 2,75%) |

```
 24.405           25.689              26.250          26.973
   |----------------|------------------|----------------|
  SÀN           TRUNG TÂM          VCB bán            TRẦN
                  (-5% / +5%: khoảng ngân hàng được phép giao dịch)
```

#### 2.5.2. Tại sao thiết kế như vậy?

- **Tỷ giá trung tâm đổi hằng ngày** thay vì giữ cố định nhiều tháng: giảm tình trạng dồn nén rồi phá giá sốc, khiến đầu cơ khó đoán hướng một chiều.
- **Biên độ** cho thị trường phản ứng trong ngày nhưng chặn cú nhảy hoảng loạn.
- **NHNN còn công cụ khác**: bán hoặc mua ngoại tệ từ dự trữ, hoán đổi, lãi suất tiền đồng, quy định cho vay ngoại tệ.

#### 2.5.3. Một số mốc và số liệu cần biết

| Mốc | Sự kiện | Ý nghĩa cho SME |
|---|---|---|
| 11/02/2011 | NHNN nâng tỷ giá bình quân liên ngân hàng từ 18.932 lên 20.693 (+9,3%) và thu hẹp biên độ về ±1% ([VnEconomy](https://vneconomy.vn/tang-ty-gia-usdvnd-rut-bien-do.htm)) | Rủi ro phá giá một lần rất lớn |
| 04/01/2016 | Chuyển sang tỷ giá trung tâm | Biến động nhỏ nhưng thường xuyên |
| 17/10/2022 | Biên độ ±3% lên ±5% | Khoảng dao động rộng hơn |
| 31/12/2025 đến 11/12/2026 | Trung tâm 25.121 lên 25.689 (+2,26%), VCB bán 26.377 xuống 26.250 (-0,48%) | Tỷ giá trung tâm và giá thị trường có thể đi **ngược chiều** |

Dòng cuối rất đáng chú ý: tỷ giá trung tâm **không phải** giá bạn giao dịch. Dùng giá ngân hàng thực tế để lập ngân sách. Đầu tháng 12, giá bán tại ngân hàng đã từng quanh 26.350-26.470 ([Vietstock](https://vietstock.vn/2026/12/tuan-3011-412-usd-index-tiep-tuc-lap-dinh-21-thang-gia-usd-ngan-hang-va-tu-do-trai-chieu-757-1520869.htm), [Dân trí](https://dantri.com.vn/kinh-doanh/yeu-to-day-gia-usd-ngan-hang-lien-tuc-tang-20261203155725600.htm)), cho thấy biến động vài trăm đồng trong một đến hai tuần là bình thường.

#### 2.5.4. Quy định ngoại hối cơ bản SME cần nhớ (cần đối chiếu văn bản hiện hành)

- Trên lãnh thổ Việt Nam, nói chung **không được** niêm yết, báo giá, ký hợp đồng, thanh toán bằng ngoại tệ, trừ trường hợp được phép (Pháp lệnh Ngoại hối và Thông tư 32/2013/TT-NHNN cùng các văn bản sửa đổi). Bán trong nước thì ghi giá bằng đồng; có thể đưa **điều khoản điều chỉnh giá theo tỷ giá** nhưng nhờ luật sư rà cách viết.
- Mua ngoại tệ kỳ hạn phải xuất trình chứng từ mục đích, số lượng, thời hạn thanh toán.
- Vay ngoại tệ chỉ trong một số trường hợp, phổ biến là **ngắn hạn và phải có đủ nguồn thu ngoại tệ để trả nợ** (Thông tư 24/2015/TT-NHNN và các sửa đổi). Điều kiện cụ thể có thể đã thay đổi; hỏi ngân hàng.
- Lãi suất tham khảo: cho vay USD bình quân khoảng 5,4% trong tháng 10/2026, so với 8,4-11,1% cho vay VND bình quân ([VnExpress](https://vnexpress.net/ngan-hang-cho-vay-lai-suat-binh-quan-vuot-11-mot-nam-5150533.html)). Lãi tiền gửi USD là 0%/năm theo trang NHNN (kiểm tra lại với ngân hàng).

### 2.6. Cán cân thanh toán (Balance of Payments - BOP)

#### 2.6.1. BOP là gì và tại sao SME cần đọc

BOP là bảng ghi toàn bộ giao dịch kinh tế giữa một nước và phần còn lại của thế giới trong một kỳ, theo chuẩn IMF (BPM6). Nó cho biết ngoại tệ **vào từ đâu, ra qua đâu**, tức là áp lực cung cầu đằng sau tỷ giá.

| Hạng mục | Gồm |
|---|---|
| Cán cân vãng lai | Hàng hóa, dịch vụ, thu nhập sơ cấp (lãi, lợi nhuận), thu nhập thứ cấp (kiều hối) |
| Cán cân vốn | Chuyển giao vốn, thường rất nhỏ |
| Cán cân tài chính | FDI, đầu tư gián tiếp, vay nợ, tiền gửi |
| Lỗi và sai sót | Chênh lệch thống kê, thường phản ánh dòng tiền không ghi nhận |
| Cán cân tổng thể | Dương: dự trữ ngoại hối tăng; âm: dự trữ giảm |

**Nguyên tắc**: theo cách trình bày đơn giản, vãng lai + vốn + tài chính + lỗi sai sót = thay đổi dự trữ. Lưu ý dấu của tài khoản tài chính khác nhau giữa các chuẩn trình bày.

#### 2.6.2. Việt Nam 2026

Số công bố qua báo chí dẫn NHNN, [Thời báo Tài chính](https://thoibaotaichinhvietnam.vn/can-can-thanh-toan-quoc-te-bop-tro-lai-thang-du-suc-ep-ty-gia-chua-voi-206261-206261.html), đơn vị tỷ USD:

| Hạng mục quý 2/2026 | Giá trị |
|---|---|
| Cán cân vãng lai | -11,1 |
| Trong đó: hàng hóa | -5,5 |
| Dịch vụ | -3,6 |
| Thu nhập sơ cấp (ròng) | -5,7 |
| Thu nhập thứ cấp (suy ra: $-11{,}1 + 5{,}5 + 3{,}6 + 5{,}7$) | khoảng +3,7 |
| Cán cân tài chính | +1,9 |
| Lỗi và sai sót | +9,283 |
| Cán cân tổng thể | +0,081 |

Kiểm tra: $-11{,}1 + 1{,}9 + 9{,}283 = 0{,}083 \approx 0{,}081$ (chênh do làm tròn và cán cân vốn nhỏ).

Quý 1/2026: cán cân tổng thể -1,078, lỗi sai sót -4,049. Riêng cán cân vãng lai quý 1 **các nguồn không khớp** (khoảng +2,2 theo bài trên, +2,716 theo [bài khác](https://thoibaotaichinhvietnam.vn/ty-gia-trung-tam-neo-dinh-can-can-thanh-toan-quoc-te-bop-he-lo-bo-dem-giua-ap-luc-nhap-sieu-203512-203512.html)), có thể do số điều chỉnh.

Thương mại hàng hóa 11 tháng 2026 (số Hải quan/Thống kê theo giá tính khác BOP): xuất khẩu 564,68 tỷ USD, nhập khẩu 572,49 tỷ USD, **nhập siêu 7,81 tỷ USD** ([VOH](https://voh.com.vn/kinh-te/kim-ngach-xuat-nhap-khau-11-thang-dat-hon-1137-ty-usd-684039.html)). Đoàn tham vấn IMF tháng 11/2026 nhận định cán cân vãng lai chuyển sang thâm hụt, tỷ giá và dự trữ vẫn tương đối ổn định nhờ FDI và lãi suất cao hơn, và khuyến nghị tỷ giá linh hoạt hơn, tăng dự trữ dần ([IMF](https://www.imf.org/en/news/articles/2026/11/13/pr26361-vietnam-imf-staff-completes-2026-article-iv-mission)). Số dự trữ ngoại hối mới nhất các nguồn nêu khác nhau (khoảng 82-88 tỷ USD trong 2026) nên bài không dùng làm đầu vào tính toán.

**Cách đọc cho SME**: nhập siêu cùng vãng lai thâm hụt là tín hiệu **rủi ro tỷ giá nghiêng về phía VND mất giá**, đáng để nhà nhập khẩu tăng tỷ lệ phòng ngừa. Đây là tín hiệu rủi ro, không phải dự báo.

### 2.7. Tỷ giá truyền vào giá, đường cong J và điều kiện Marshall-Lerner

#### 2.7.1. Truyền tỷ giá (exchange rate pass-through)

Không phải tỷ giá tăng 5% là giá bán tăng 5%.

$$\text{Tăng chi phí đơn vị} \approx \text{Tỷ trọng chi phí nhập khẩu} \times \%\Delta E \times \text{Hệ số truyền từ nhà cung cấp}$$

Ví dụ (giả định minh họa): chi phí gồm 60% hàng nhập; tỷ giá tăng 4%; nhà cung cấp truyền 100%. Giá vốn tăng $0{,}6 \times 4\% = 2{,}4\%$. Có tăng giá bán được không phụ thuộc độ co giãn cầu (xem [02-elasticity.md](02-elasticity.md)) và cạnh tranh.

#### 2.7.2. Marshall-Lerner và đường cong J

Phá giá chỉ cải thiện cán cân thương mại khi tổng trị tuyệt đối độ co giãn cầu xuất khẩu và nhập khẩu lớn hơn 1:

$$|\varepsilon_X| + |\varepsilon_M| > 1$$

**Tại sao?** Phá giá có hai hiệu ứng ngược nhau: **giá** (mỗi đơn vị nhập đắt hơn theo đồng) làm xấu đi ngay, còn **lượng** (xuất nhiều hơn, nhập ít hơn) làm tốt lên chậm. Chỉ khi lượng phản ứng đủ mạnh thì tổng mới tốt lên.

```
  Cán cân
  thương mại
     |                                    ___________
     |                               ____/
  ---+------------------------------/----------------- thời gian
     |\                       _____/
     |  \                ____/
     |    \____________/   <- đáy: hợp đồng cũ, giá đã đổi, lượng chưa đổi
     |  ^ ngày phá giá
```

Ý nghĩa với doanh nghiệp: ngay sau khi tỷ giá tăng, đơn hàng cũ **đã ký giá** nên chưa đem lại lợi ích cho nhà xuất khẩu nhập nguyên liệu; lợi ích (nếu có) đến khi đàm phán đơn mới.

### 2.8. Ba loại rủi ro tỷ giá

| Loại | Câu hỏi | Chân trời | Đo bằng | Công cụ chính |
|---|---|---|---|---|
| Giao dịch (transaction) | Khoản ngoại tệ đã cam kết sẽ đổi được bao nhiêu đồng? | Đến ngày thanh toán | Vị thế ngoại tệ ròng theo ngày đáo hạn | Kỳ hạn, hoán đổi, thị trường tiền, điều khoản giá |
| Chuyển đổi (translation) | Báo cáo tài chính quy đổi lệch bao nhiêu? | Ngày lập báo cáo | Tài sản ròng bằng ngoại tệ | Cân đối tài sản và nợ cùng đồng tiền |
| Kinh tế (economic/operating) | Dòng tiền tương lai và lợi thế cạnh tranh thay đổi ra sao? | Nhiều năm | Độ nhạy của doanh số, biên theo tỷ giá thực | Đa dạng thị trường, nguồn cung, định vị |

#### 2.8.1. Rủi ro giao dịch

Phát sinh từ lúc **ký hợp đồng hoặc báo giá** (thậm chí trước khi có hóa đơn) đến lúc thanh toán. Công thức:

$$\text{Lãi/lỗ tỷ giá của khoản phải thu USD} = Q_{USD} \times (S_1 - S_0)$$

Với khoản phải trả USD, dấu đảo lại.

#### 2.8.2. Rủi ro chuyển đổi

Doanh nghiệp có công ty con ở nước ngoài hoặc khoản mục tiền tệ gốc ngoại tệ phải quy đổi khi lập báo cáo. Ví dụ giả định minh họa: công ty con ở Thái Lan có tài sản ròng 10 triệu THB; tỷ giá cuối kỳ đi từ 760 xuống 720 đồng/THB. Giá trị quy đổi giảm $10.000.000 \times (720-760) = -400$ triệu đồng, dù tiền mặt không mất. Nhưng khoản này vẫn có thể ảnh hưởng chỉ số nợ mà ngân hàng soi.

Với khoản mục tiền tệ (phải thu, phải trả, vay), chênh lệch đánh giá lại cuối năm đi vào kế toán theo chế độ hiện hành (Thông tư 99/2025/TT-BTC thay Thông tư 200/2014 từ năm tài chính 2026, cần đối chiếu). Cách xử lý **thuế** đối với chênh lệch chưa thực hiện khác với kế toán; hỏi kế toán trưởng.

#### 2.8.3. Rủi ro kinh tế

Doanh nghiệp không hề có hợp đồng ngoại tệ vẫn bị ảnh hưởng. Ví dụ: xưởng nội địa bán đồ gỗ; VND lên giá thực khiến hàng nhập từ Trung Quốc rẻ hơn, khách chuyển sang mua hàng nhập. Phòng ngừa bằng hợp đồng kỳ hạn **không** chữa được rủi ro này; phải sửa chiến lược (khác biệt hóa, đổi nguồn cung, đổi thị trường).

### 2.9. Công cụ phòng ngừa

| Công cụ | Cách làm | Ưu điểm | Nhược điểm | Phù hợp khi |
|---|---|---|---|---|
| Phòng ngừa tự nhiên (natural hedge) | Khớp thu và chi cùng đồng tiền, cùng thời điểm | Không phí, tránh spread | Khó khớp đủ lượng, đúng ngày | Vừa xuất vừa nhập |
| Hóa đơn bằng đồng | Yêu cầu đối tác thanh toán VND | Hết rủi ro cho mình | Đối tác tính thêm phí rủi ro | Mua hàng từ nhà cung cấp trong nước |
| Điều khoản điều chỉnh giá | Giá thay đổi khi tỷ giá vượt ngưỡng | Chia sẻ rủi ro | Cần khách chấp nhận | Hợp đồng dài, B2B |
| Hợp đồng kỳ hạn (forward) | Khóa giá hôm nay, giao ngoại tệ ngày sau | Chắc chắn dòng tiền | Mất cơ hội nếu tỷ giá đi có lợi; cần hạn mức, chứng từ, bị trần giá | Khoản đã chắc chắn, kỳ hạn đến 365 ngày |
| Hoán đổi (swap) | Mua giao ngay, bán kỳ hạn (hoặc ngược lại) cùng lúc | Dịch chuyển thời điểm, xử lý lệch ngày | Phức tạp hơn | Thu và chi lệch ngày |
| Quyền chọn (option) | Trả phí mua **quyền** giao dịch ở giá thực hiện | Có "bảo hiểm" mà vẫn hưởng lợi thế | Phí; theo định nghĩa hiện hành không gồm cặp USD/VND | Đơn hàng chưa chắc chắn |
| Thị trường tiền (money market hedge) | Vay hoặc gửi ngoại tệ để khóa giá trị hôm nay | Dùng được khi kỳ hạn không hấp dẫn | Cần điều kiện vay ngoại tệ | Có khoản phải thu USD chắc chắn |
| Dẫn trước/trì hoãn (leads/lags) | Trả sớm hoặc thu muộn theo kỳ vọng | Không phí | Là đặt cược, ảnh hưởng đối tác | Hạn chế |

**Lưu ý về quyền chọn tại Việt Nam:** ngân hàng được bán quyền chọn cho tổ chức kinh tế ([Điều 4 khoản 2, VBHN 108/2026](https://lawplayer.com/vn/act/vn-congbao-470602)), nhưng Điều 2 khoản 10 định nghĩa quyền chọn là mua hoặc bán **ngoại tệ này với ngoại tệ khác**. VND không phải ngoại tệ, nên theo cách đọc này không có quyền chọn USD/VND (văn bản không nói thẳng; hỏi ngân hàng). Với phơi nhiễm USD/VND, công cụ thực tế là kỳ hạn, hoán đổi và phòng ngừa tự nhiên.

#### 2.9.1. Thị trường tiền: logic bằng sơ đồ (nhà xuất khẩu)

```
Hôm nay                                          90 ngày sau
--------                                         -----------
Vay USD = R/(1+r_usd*t) ----+                    Khách trả R USD
                            |                         |
Đổi sang VND (giá mua S) <--+                         v
Trả bớt nợ VND (lãi r_vnd)                       Trả đúng R USD cho khoản vay
=> Khóa được số đồng ngay hôm nay; nợ USD tự tất toán bằng tiền khách trả
```

**Vì sao khóa được?** Nợ USD và khoản thu USD bằng nhau tại cùng ngày nên tỷ giá ngày đó không còn quan trọng.

## III. Case Studies thực tế

> Độ tin cậy: case Porsche và PPC dựa trên dữ kiện công bố qua nguồn thứ cấp (nghiên cứu tình huống, báo chí), được dẫn nguồn; phần tính toán minh họa được gắn nhãn "giả định minh họa". Case 3.3 và 3.4 là tình huống SME tự thiết kế.

### 3.1. Case thành công (có cảnh báo): Porsche dùng quyền chọn bảo vệ doanh thu USD

#### Bối cảnh

Đầu thập niên 2000, Porsche sản xuất chủ yếu tại Đức (và một phần ở Phần Lan), trong khi Bắc Mỹ chiếm khoảng 40% doanh số năm 2001; không có nhà máy tại Mỹ ([tình huống Porsche](https://internationalbusinessstrategy.org/8-2-porsche-fighting-with-currency-swingingi/)). Chi phí bằng EUR, doanh thu một phần lớn bằng USD: **USD yếu đi là biên lợi nhuận bốc hơi**. Hãng không thể phòng ngừa tự nhiên nên mua quyền chọn bán USD (put option), phòng ngừa tới 100% doanh số dự kiến và kéo dài nhiều năm. Nguồn này dẫn ước tính của Goldman Sachs rằng phòng ngừa tạo khoảng 250 triệu EUR lợi ích mỗi năm.

#### Phân tích định lượng (giả định minh họa)

Doanh thu 1 tỷ USD kỳ vọng nhận sau một năm. Tỷ giá tính bằng **EUR trên 1 USD**. Mua put giá thực hiện 0,90 EUR/USD, phí 3% trên danh nghĩa (30 triệu EUR).

Công thức giá trị sau phòng ngừa: $V = 1.000 \times \max(S_1, 0{,}90) - 30$ (triệu EUR).

| EUR/USD khi thu tiền ($S_1$) | Không phòng ngừa | Có put | Chênh lệch |
|---|---|---|---|
| 1,10 (USD mạnh) | 1.100 | 1.070 | -30 |
| 0,95 | 950 | 920 | -30 |
| 0,80 | 800 | 870 | +70 |
| 0,70 | 700 | 870 | +170 |

Từng bước ở mức 0,70: không phòng ngừa thu $1.000 \times 0{,}70 = 700$; thực hiện quyền được $900$; trừ phí 30 còn 870.

#### Diễn giải kinh doanh

- Quyền chọn giống bảo hiểm: mất phí khi thuận lợi, cứu khi bất lợi. Sàn doanh thu 870 triệu EUR giúp lập ngân sách và giữ giá bán ở Mỹ ổn định.
- Giới chuyên môn từng phê bình Porsche vì mức phòng ngừa tự nhiên thấp nhất ngành, tức dựa nhiều vào công cụ tài chính. Giai đoạn sau, hãng còn tham gia các giao dịch quyền chọn quy mô rất lớn trên cổ phiếu Volkswagen, dẫn tới cuộc sáp nhập đầy sóng gió.

#### Bài học

1. Phòng ngừa phải gắn với **dòng tiền kinh doanh thật**; khi vị thế vượt dòng tiền, đó là đầu cơ.
2. Phí bảo hiểm là chi phí bình thường, đừng đánh giá phòng ngừa theo "năm nay lãi hay lỗ so với không phòng".
3. Về dài hạn, phòng ngừa chỉ **mua thời gian**; nên kết hợp chuyển một phần sản xuất hoặc mua hàng sang đồng tiền doanh thu.

### 3.2. Case thất bại: Nhiệt điện Phả Lại (PPC) và khoản vay đồng yên

#### Bối cảnh

PPC (công ty nhiệt điện niêm yết tại Việt Nam) vay lại vốn từ EVN theo hợp đồng của Ngân hàng Hợp tác Quốc tế Nhật Bản (JBIC) bằng **JPY**, trong khi doanh thu bán điện bằng đồng. Đây là lệch đồng tiền (currency mismatch) điển hình. Dư nợ ngày 31/3/2016 và 30/6/2016 khoảng 22,2 tỷ JPY. Đầu năm 2016 đồng yên tăng giá mạnh.

#### Số liệu công bố

| Kỳ | Lỗ chênh lệch tỷ giá | Ghi chú |
|---|---|---|
| Quý 1/2016 | khoảng 261-262 tỷ đồng | Lỗ ròng quý khoảng 157 tỷ |
| Quý 2/2016 | gần 416 tỷ đồng | Lỗ sau thuế quý 191,83 tỷ ([Báo Đấu thầu](https://baodauthau.vn/quy-ii-ppc-chiu-lo-do-chenh-lech-ty-gia-gan-416-ty-dong-post15748.html)) |
| 6 tháng 2016 | khoảng 672,66 tỷ đồng (một nguồn); cộng hai quý được khoảng 677 | Lỗ sau thuế 6 tháng 348,7 tỷ, cùng kỳ 2015 lãi 369,15 tỷ |

#### Từng bước suy ra độ nhạy (tính của người viết từ số công bố)

1. Độ nhạy của khoản nợ: mỗi đồng thay đổi trên 1 JPY làm giá trị nợ đổi $22{,}2 \text{ tỷ JPY} \times 1 \text{ đồng} = 22{,}2$ tỷ đồng.
2. Quý 1: $261{,}5 / 22{,}2 \approx 11{,}8$ đồng/JPY (mức tăng ngụ ý, gồm cả chênh lệch kế toán khác).
3. Quý 2: $416 / 22{,}2 \approx 18{,}7$ đồng/JPY.
4. Gần đúng, lợi nhuận 6 tháng nếu không có lỗ tỷ giá: $-348{,}7 + 672{,}66 \approx +324$ tỷ (cộng số sau thuế với số trước thuế nên chỉ là ước lượng thô).

#### Diễn giải kinh doanh

- Nhà máy vẫn sản xuất, bán điện, nhưng **một biến số tài chính ngoài tầm kiểm soát** xóa hết lợi nhuận và thành lỗ.
- Phần lớn là lỗ đánh giá lại (chưa chi tiền), nhưng vẫn ảnh hưởng cổ tức, giá cổ phiếu, khả năng vay.
- Khoản vay đồng yên trông "rẻ" vì lãi suất thấp, nhưng lãi suất thấp là một mặt của UIP: đồng tiền lãi thấp có thể lên giá.

#### Bài học và hành động

1. Vay đồng nào thì cần thu đồng đó; nếu không, phải tính **tổng chi phí = lãi + chênh lệch tỷ giá**.
2. Lập bảng độ nhạy trước khi ký (như bước 1) và đặt ngưỡng cảnh báo.
3. Tái cơ cấu nợ, trả sớm, hoặc phòng ngừa một phần khi dư nợ lớn so với vốn chủ.

### 3.3. Case SME Việt Nam: Xưởng đồ gỗ "Mộc An Phát" (giả định minh họa)

#### Bối cảnh

Xưởng ở Bình Dương, xuất đồ gỗ sang Mỹ, nhập gỗ nguyên liệu và phụ kiện bằng USD. Số liệu giả định một năm:

| Chỉ tiêu | Giá trị |
|---|---|
| Doanh thu xuất khẩu | 2.400.000 USD |
| Nhập khẩu | 900.000 USD |
| Chi phí bằng đồng (lương, gỗ nội địa, vận hành) | 36 tỷ đồng |
| Tỷ giá bán USD cho ngân hàng (mua chuyển khoản) | 25.870 |
| Tỷ giá mua USD từ ngân hàng (bán ra) | 26.250 |
| Nợ vay VND đang có, lãi 11%/năm | đủ lớn để trả bớt |

#### Bước 1 - Lợi nhuận kế hoạch khi đổi hết qua ngân hàng

- Thu: $2.400.000 \times 25.870 = 62{,}088$ tỷ.
- Chi nhập: $900.000 \times 26.250 = 23{,}625$ tỷ.
- Lợi nhuận: $62{,}088 - 23{,}625 - 36 = 2{,}463$ tỷ (khoảng 4% doanh thu).

#### Bước 2 - Độ nhạy theo tỷ giá (mua và bán cùng đổi tỷ lệ)

| Tỷ giá thay đổi | -5% | -3% | 0 | +3% | +5% |
|---|---|---|---|---|---|
| Lợi nhuận (tỷ đồng) | 0,540 | 1,309 | 2,463 | 3,617 | 4,386 |

Mỗi 1% tỷ giá đổi làm lợi nhuận đổi $(62{,}088 - 23{,}625) \times 1\% = 0{,}385$ tỷ, tức **15,6% lợi nhuận**. Điểm hòa vốn: tỷ giá giảm $2{,}463 / 38{,}463 = 6{,}40\%$.

**Diễn giải**: đòn bẩy tỷ giá khoảng 15,6 lần. Đây là lý do một biến động nhỏ trong vài tuần đáng để chủ xưởng chú ý hơn cả giá gỗ.

#### Bước 3 - Phòng ngừa tự nhiên (netting)

Thay vì bán USD rồi mua lại, xưởng giữ USD trên tài khoản ngoại tệ để trả nhà cung cấp:

- Chỉ đổi phần ròng $2.400.000 - 900.000 = 1.500.000$ USD: $1.500.000 \times 25.870 - 36 \text{ tỷ} = 2{,}805$ tỷ.
- Lợi thêm $2{,}805 - 2{,}463 = 0{,}342$ tỷ, đúng bằng spread $900.000 \times (26.250 - 25.870) = 342$ triệu.
- Điểm hòa vốn mới: tỷ giá giảm $2{,}805 / 38{,}805 = 7{,}23\%$ (về khoảng 24.000), rộng hơn.

Điều kiện: ngày thu và ngày trả phải gần nhau; phải được phép giữ ngoại tệ trên tài khoản theo quy định (cần đối chiếu).

#### Bước 4 - Phòng ngừa phần ròng của một quý

Khoản thu ròng quý tới: 375.000 USD sau 90 ngày. So ba lựa chọn:

**(a) Không phòng ngừa**: nhận $375.000 \times S_1$.

**(b) Bán kỳ hạn**: ngân hàng báo giá (giả định) 25.960 → nhận chắc $375.000 \times 25.960 = 9{,}735$ tỷ.

**(c) Thị trường tiền** (nếu đủ điều kiện vay USD ngắn hạn, lãi 5,4%):

1. Vay USD: $375.000 / (1 + 0{,}054 \times 90/365) = 370.072$ USD.
2. Đổi ngay: $370.072 \times 25.870 = 9{,}574$ tỷ.
3. Dùng trả bớt nợ VND lãi 11%, giá trị sau 90 ngày: $9{,}574 \times (1 + 0{,}11 \times 90/365) = 9{,}833$ tỷ.
4. Sau 90 ngày khách trả 375.000 USD, tất toán khoản vay USD (gồm lãi khoảng 4.928 USD).
5. Tỷ giá hiệu quả: $9{,}833 / 375.000 = 26.223$ đồng/USD.

| Kịch bản $S_1$ (giá mua) | Không phòng | Kỳ hạn 25.960 | Thị trường tiền | Phòng 50% bằng kỳ hạn |
|---|---|---|---|---|
| 25.100 | 9,413 | 9,735 | 9,833 | 9,574 |
| 25.870 | 9,701 | 9,735 | 9,833 | 9,718 |
| 26.600 | 9,975 | 9,735 | 9,833 | 9,855 |

(Đơn vị: tỷ đồng.)

#### Bước 5 - Quyết định

- Thị trường tiền hơn kỳ hạn khoảng 98 triệu và cũng loại bỏ rủi ro tỷ giá, **nhờ chênh lệch lãi VND và USD lớn**. Không phòng ngừa chỉ thắng phương án này khi $S_1$ vượt 26.223.
- Giám đốc chọn: phòng ngừa 70% khoản thu bằng phương án (c), để 30% tự do, vì đơn hàng có thể trễ hoặc hủy. Không phòng 100% cho đơn chưa giao.
- Chính sách: ngân sách tỷ giá 25.600 cho báo giá mới (thấp hơn giá hiện tại khoảng 1%), ghi điều khoản đàm phán lại khi tỷ giá lệch quá 3%.

#### Bài học

1. Việc đầu tiên không phải mua công cụ phái sinh mà là **netting** (342 triệu/năm miễn phí).
2. So sánh **tỷ giá hiệu quả** giữa các công cụ, không chỉ nhìn báo giá.
3. Điều kiện pháp lý và hạn mức tín dụng quyết định công cụ nào dùng được.

### 3.4. Case SME thất bại: Nhập khẩu thiết bị bếp "Nam Phát" (giả định minh họa)

#### Bối cảnh

Doanh nghiệp thương mại ký bán một dự án bếp nhà hàng **giá cố định 13,2 tỷ đồng**. Hàng nhập 500.000 USD, trả sau 90 ngày. Chi phí khác (thuế, vận chuyển, lắp đặt) 0,75 tỷ đồng. Lúc ký, tỷ giá bán 23.600 (số giả định minh họa, không phải tỷ giá thật). Giám đốc nghĩ "NHNN giữ ổn định nên khỏi lo".

#### Bước 1 - Lợi nhuận kế hoạch

- Giá vốn ngoại tệ: $500.000 \times 23.600 = 11{,}8$ tỷ.
- Lợi nhuận: $13{,}2 - 11{,}8 - 0{,}75 = 0{,}65$ tỷ (biên 4,9%).

#### Bước 2 - Thực tế ngày thanh toán

Tỷ giá lên 24.850 (+5,30%):

- Giá vốn: $500.000 \times 24.850 = 12{,}425$ tỷ.
- Lợi nhuận: $13{,}2 - 12{,}425 - 0{,}75 = 0{,}025$ tỷ.

Lợi nhuận mất 96% chỉ vì tỷ giá. Nếu tỷ giá lên 25.100 thì lỗ 100 triệu.

Điểm hòa vốn: $S^* = (13{,}2 - 0{,}75) \text{ tỷ} / 500.000 = 24.900$. Chỉ cần tỷ giá tăng thêm 5,5% từ lúc ký là hết lãi.

#### Bước 3 - Hai phương án đã có thể làm

**(a) Mua kỳ hạn** giá giả định 23.750: lợi nhuận $13{,}2 - 11{,}875 - 0{,}75 = 0{,}575$ tỷ. Phí bảo vệ so với kế hoạch: 75 triệu.

**(b) Điều khoản điều chỉnh giá**: vượt ngưỡng 2% thì khách chia 70% phần vượt, áp trên tỷ trọng nhập khẩu.

1. Phần vượt: $24.850/23.600 - 1 - 2\% = 3{,}30\%$.
2. Tỷ trọng ngoại tệ trong giá bán: $11{,}8 / 13{,}2 = 0{,}894$.
3. Giá mới: $13{,}2 \times (1 + 0{,}894 \times 0{,}7 \times 0{,}0330) = 13{,}472$ tỷ.
4. Lợi nhuận: $13{,}472 - 12{,}425 - 0{,}75 = 0{,}297$ tỷ.

| Phương án | Lợi nhuận khi tỷ giá 24.850 (tỷ) |
|---|---|
| Không làm gì | 0,025 |
| Điều khoản giá | 0,297 |
| Kỳ hạn 23.750 | 0,575 |

#### Diễn giải và hành động

- Biên 4,9% mà biến động có thể 5% nghĩa là **không phòng ngừa tức là đánh cược toàn bộ lợi nhuận**.
- Quy trình mới: không ký giá cố định quá 30 ngày nếu chưa khóa tỷ giá; báo giá ghi hiệu lực 7-15 ngày; xin hạn mức kỳ hạn từ trước; đặt giá tối thiểu theo "tỷ giá chịu đựng".

#### Bài học

1. Rủi ro giao dịch bắt đầu từ lúc **ký giá**, không phải lúc nhận hóa đơn.
2. "Tỷ giá được quản lý" không có nghĩa không đổi; biên độ ±5% đủ để xóa biên lợi nhuận mỏng.
3. Kết hợp điều khoản hợp đồng với kỳ hạn tốt hơn chỉ dùng một công cụ.

## IV. Ứng dụng cho SME

### 4.1. Quy trình 6 bước quản trị rủi ro tỷ giá

```
(1) Lập bảng vị thế  ->  (2) Đo độ nhạy  ->  (3) Đặt chính sách
                                                    |
(6) Đánh giá hằng quý <- (5) Theo dõi cảnh báo <- (4) Thực hiện phòng ngừa
```

#### Bước 1 - Bảng vị thế ngoại tệ theo kỳ

Mẫu (giả định minh họa):

| Tháng | Thu USD | Chi USD | Ròng | Thu EUR | Chi EUR | Ghi chú |
|---|---|---|---|---|---|---|
| T1 | 200.000 | 80.000 | +120.000 | 0 | 15.000 | Đơn đã ký |
| T2 | 150.000 | 90.000 | +60.000 | 0 | 0 | 50% đã ký |
| T3 | 180.000 | 100.000 | +80.000 | 20.000 | 0 | Dự báo |

#### Bước 2 - Đo độ nhạy

$$\Delta LN = (\text{Thu ngoại tệ} \times S_{mua} - \text{Chi ngoại tệ} \times S_{bán}) \times \%\Delta S$$

Hỏi ba câu: lỗ tối đa chịu được là bao nhiêu? Điểm hòa vốn ở tỷ giá nào? Biến động bao nhiêu % trong 3 tháng là xấu nhưng có thể xảy ra (thử 2%, 5%, 10%)?

#### Bước 3 - Chính sách phòng ngừa theo độ chắc chắn

| Trạng thái khoản ngoại tệ | Tỷ lệ phòng ngừa gợi ý (giả định minh họa) |
|---|---|
| Đã giao hàng, có hóa đơn | 80-100% |
| Hợp đồng đã ký, chưa giao | 60-80% |
| Đơn khả năng cao, chưa ký | 30-50% |
| Dự báo xa | 0-25% |

**Phòng ngừa phân tầng** (layered hedging): khóa dần theo thời gian thay vì một lần, tránh dồn vào đúng một ngày giá xấu.

#### Bước 4 - Chọn công cụ theo tình huống

| Tình huống | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|
| Vừa thu vừa chi USD | Netting | Hoán đổi khi lệch ngày |
| Chỉ chi ngoại tệ (nhập, bán trong nước) | Điều khoản giá, mua kỳ hạn | Tăng giá có kế hoạch, tìm nguồn trong nước |
| Chỉ thu ngoại tệ (xuất, chi phí đồng) | Bán kỳ hạn hoặc thị trường tiền | Đa dạng đồng tiền doanh thu |
| Đấu thầu, chưa chắc trúng | Điều khoản giá, hiệu lực báo giá ngắn | Quyền chọn (chỉ cặp ngoại tệ, ví dụ EUR/USD; không gồm USD/VND) |
| Vay vốn | Vay đồng tiền có doanh thu | Phòng ngừa lãi và gốc |

#### Bước 5 - Ngưỡng cảnh báo

Ví dụ: tỷ giá đi bất lợi 1% thì xem lại báo giá; 2% thì phòng thêm; 3% thì họp ban giám đốc. Theo dõi tuần: tỷ giá trung tâm, giá ngân hàng, lãi liên ngân hàng, quyết định Fed.

### 4.2. Định giá và hợp đồng

#### 4.2.1. Tỷ giá ngân sách

Dùng tỷ giá bảo thủ cho báo giá: nhà xuất khẩu lấy thấp hơn giá mua hiện tại; nhà nhập khẩu lấy cao hơn giá bán hiện tại. Ví dụ: giá bán 26.250, ngân sách nhập khẩu $26.250 \times 1{,}02 = 26.775$.

#### 4.2.2. Mẫu điều khoản điều chỉnh giá (cần luật sư rà soát)

> "Đơn giá được xác định theo tỷ giá bán USD của Ngân hàng [tên] ngày ký. Nếu tỷ giá ngày thanh toán chênh lệch quá [2]% so với ngày ký, phần chênh lệch vượt ngưỡng được chia [70/30] giữa bên mua và bên bán, áp dụng trên tỷ trọng chi phí nhập khẩu [__]% của đơn giá."

Hợp đồng trong nước phải ghi giá và thanh toán bằng đồng, theo quy định hạn chế dùng ngoại hối.

#### 4.2.3. Quyết định tồn kho và nhập trước

Nhập sớm để né tỷ giá chỉ đáng khi mức mất giá kỳ vọng lớn hơn **chi phí lưu kho cộng vốn** cùng kỳ. Ví dụ: giữ thêm 3 tháng với chi phí vốn 11% và lưu kho 8%/năm tốn khoảng $(11\%+8\%)/4 = 4{,}75\%$. Chỉ khi chắc VND mất hơn mức đó trong 3 tháng thì mới đáng, điều rất khó chắc.

### 4.3. Liên hệ vay vốn

So sánh hiệu quả vay USD và vay VND, một năm:

$$\text{Chi phí vay USD quy đổi} \approx (1+r_{USD})\times(1+d) - 1$$

với $d$ là mức VND mất giá trong năm. Điểm hòa vốn: $d^* = (1+r_{VND})/(1+r_{USD}) - 1$. Với 11% và 5,4%: $d^* = 1{,}11/1{,}054 - 1 = 5{,}31\%$. Dù vậy, doanh nghiệp không có nguồn thu USD thường **không đủ điều kiện vay** và không nên chịu rủi ro này.

### 4.4. Rủi ro kinh tế: giữ giá hay chuyển giá?

Giả định minh họa: bán sản phẩm 100 USD/đơn vị, chi phí đồng 2.000.000 đồng/đơn vị, bán 100 đơn vị. Tỷ giá 25.870, rồi VND lên giá 3% (còn 25.094).

| Phương án | Biên đơn vị (đồng) | Lượng | Tổng (triệu) |
|---|---|---|---|
| Trước biến động | 587.000 | 100 | 58,7 |
| Giữ giá 100 USD | 509.390 | 100 | 50,9 (biên giảm 13%) |
| Tăng 1,5%, co giãn -4 | 547.031 | 94 | 51,4 |
| Tăng 1,5%, co giãn -8 | 547.031 | 88 | 48,1 |

Lượng tính: $100 \times (1 - 4 \times 1{,}5\%) = 94$. Kết luận: với khách ít nhạy giá (-4) chuyển một phần là có lợi nhẹ; với khách rất nhạy (-8, hàng gia công đại trà) nên giữ giá và cắt chi phí hoặc nâng giá trị sản phẩm.

### 4.5. Những sai lầm thường gặp

| Sai lầm | Vì sao sai | Cách đúng |
|---|---|---|
| Dùng tỷ giá trung tâm để lập ngân sách | Không phải giá giao dịch | Dùng giá mua/bán của ngân hàng mình |
| Dự đoán tỷ giá rồi mới quyết phòng | Dự báo ngắn hạn kém tin cậy | Quy tắc tỷ lệ phòng theo độ chắc chắn |
| Phòng ngừa 100% đơn chưa chắc | Hủy đơn thì thành đầu cơ | Phân tầng |
| Đánh giá kỳ hạn bằng "lãi/lỗ" so với giao ngay | Mục tiêu là chắc chắn | Đánh giá so với tỷ giá ngân sách |
| Vay ngoại tệ vì lãi thấp | Bỏ qua rủi ro tỷ giá | Tính chi phí quy đổi |
| Găm giữ ngoại tệ chờ tăng | Lãi tiền gửi USD 0%, nợ VND lãi cao | So lợi ích kỳ vọng với lãi mất |
| Quên spread, phí, hạn mức | Công cụ "rẻ" hóa đắt | Hỏi giá all-in |

### 4.6. Câu hỏi nên hỏi ngân hàng

- □ Giá mua/bán cho doanh số của tôi, tốt hơn niêm yết bao nhiêu?
- □ Giá kỳ hạn 30/90/180 ngày hôm nay, có bán đủ khối lượng không?
- □ Hạn mức phái sinh cần tài sản bảo đảm hay ký quỹ bao nhiêu?
- □ Gia hạn hoặc tất toán sớm kỳ hạn mất bao nhiêu?
- □ Tôi có đủ điều kiện vay USD ngắn hạn không? Lãi bao nhiêu?
- □ Chứng từ cần cho từng giao dịch?

## V. Tools & Templates

### 5.1. Nguồn dữ liệu

| Dữ liệu | Nguồn | Tần suất |
|---|---|---|
| Tỷ giá trung tâm, lãi suất điều hành | Trang NHNN (sbv.gov.vn) | Ngày |
| Tỷ giá ngân hàng | Website, app ngân hàng giao dịch | Trong ngày |
| CPI, xuất nhập khẩu | Cục Thống kê (nso.gov.vn), Hải quan | Tháng |
| Lãi suất Mỹ | federalreserve.gov | Theo kỳ họp FOMC |
| BOP, đánh giá vĩ mô | NHNN, IMF, World Bank | Quý, năm |

### 5.2. Mẫu Google Sheets/Excel: bảng vị thế và độ nhạy

Cột đề xuất: A Ngày đến hạn, B Đồng tiền, C Thu/Chi, D Số lượng, E Trạng thái, F Tỷ lệ phòng mục tiêu, G Đã phòng, H Còn thiếu.

```
H2 = D2*F2 - G2
Vị thế ròng USD tháng 1:
=SUMIFS(D:D,B:B,"USD",C:C,"Thu",A:A,">="&DATE(2027,1,1),A:A,"<"&DATE(2027,2,1))
 -SUMIFS(D:D,B:B,"USD",C:C,"Chi",A:A,">="&DATE(2027,1,1),A:A,"<"&DATE(2027,2,1))
Lợi nhuận theo tỷ giá (ô $B$1 = % thay đổi):
=Thu_USD*S_mua*(1+$B$1) - Chi_USD*S_ban*(1+$B$1) - Chi_phi_VND
```

Thêm Data Table của Excel (What-If Analysis) để chạy một dãy % thay đổi.

### 5.3. Máy tính kỳ hạn và thị trường tiền

| Ô | Nội dung | Công thức |
|---|---|---|
| B1 | S giao ngay | nhập |
| B2, B3 | Lãi VND, lãi USD | nhập |
| B4 | Số ngày | nhập |
| B5 | Kỳ hạn lý thuyết (CIP) | `=B1*(1+B2*B4/360)/(1+B3*B4/360)` |
| B6 | Trần xấp xỉ | `=B1*(1+(TCV-Fed)*B4/365)` |
| B7 | Tỷ giá hiệu quả thị trường tiền | `=S_mua*(1+B2*B4/365)/(1+B3*B4/365)` |

### 5.4. Phần mềm và dịch vụ

| Công cụ | Dùng cho | Chi phí (ước tính, tùy gói) |
|---|---|---|
| Google Sheets/Excel | Bảng vị thế, độ nhạy | Miễn phí hoặc đã có sẵn |
| Phần mềm kế toán (MISA, Fast, ...) | Theo dõi ngoại tệ, đánh giá chênh lệch | Hỏi nhà cung cấp |
| Ngân hàng điện tử doanh nghiệp | Báo giá, đặt lệnh FX | Theo biểu phí |
| Cảnh báo tỷ giá qua app ngân hàng | Ngưỡng cảnh báo | Thường miễn phí |

SME nhỏ chưa cần phần mềm quản trị nguồn vốn (treasury); một bảng tính được cập nhật hằng tuần và một người chịu trách nhiệm là đủ.

### 5.5. Mẫu chính sách một trang

```
CHÍNH SÁCH TỶ GIÁ - [Tên doanh nghiệp]
1. Mục tiêu: bảo vệ biên lợi nhuận kế hoạch, không đầu cơ.
2. Phạm vi: các khoản thu, chi, nợ ngoại tệ trong 12 tháng tới.
3. Tỷ lệ phòng ngừa theo độ chắc chắn: ___ / ___ / ___ %
4. Công cụ cho phép: netting, điều khoản giá, kỳ hạn, hoán đổi, ___
5. Công cụ cấm: giao dịch không có giao dịch cơ sở.
6. Thẩm quyền: kế toán trưởng đến ___ USD; trên mức này giám đốc duyệt.
7. Báo cáo: hằng tuần vị thế; hằng quý so tỷ giá thực hiện với ngân sách.
```

## VI. Bài tập thực hành

**Bài 1 - Đọc bảng giá.** Dùng bảng Vietcombank ở mục 1.2.2. Doanh nghiệp bán 200.000 USD chuyển khoản và mua 50.000 EUR. Tính số đồng.

**Bài 2 - Biên độ.** Tỷ giá trung tâm 25.689, biên độ ±5%. Một người báo giá bán 27.100 đồng/USD qua ngân hàng được không?

**Bài 3 - PPP tương đối.** $E_0 = 26.250$, lạm phát VN 5%, Mỹ 3%. Tỷ giá theo PPP sau 1 năm?

**Bài 4 - CIP.** $S = 26.250$, lãi VND 7%, lãi USD 4%, kỳ hạn 180 ngày, cơ sở 360. Tính $F$.

**Bài 5 - Tỷ giá thực.** Tỷ giá danh nghĩa tăng 3%, lạm phát VN 6%, đối tác 2%. RER thay đổi bao nhiêu và ý nghĩa?

**Bài 6 - Netting.** Xuất 800.000 USD, nhập 500.000 USD, giá mua 25.870, bán 26.250. Netting tiết kiệm bao nhiêu?

**Bài 7 - Thị trường tiền cho nhà nhập khẩu.** Phải trả 100.000 USD sau 90 ngày. Phương án mua USD ngay (26.250), trả bằng vốn vay VND 11%, gửi USD lãi 0%. Tỷ giá hiệu quả là bao nhiêu? Khi nào đáng làm?

**Bài 8 - Quyền chọn.** Nhà nhập khẩu mua quyền chọn mua USD giá thực hiện 26.400, phí 250 đồng/USD (giả định, chỉ để hiểu cơ chế; quyền chọn USD/VND không nằm trong định nghĩa hiện hành). Tính giá hiệu quả khi thị trường là 25.500, 26.250, 26.900.

**Bài 9 - Tình huống.** Quán cà phê rang xay nhập hạt từ nước ngoài thanh toán USD, bán trong nước. Tỷ giá tăng 4%, giá hạt chiếm 25% giá bán. Tính tác động và đề xuất 3 hành động.

### Đáp án

**Bài 1.** Bán USD: $200.000 \times 25.870 = 5{,}174$ tỷ. Mua EUR: $50.000 \times 28.935 = 1{,}44675$ tỷ.

**Bài 2.** Trần $= 25.689 \times 1{,}05 = 26.973$. Mức 27.100 vượt trần, ngân hàng không được giao dịch giao ngay ở giá này.

**Bài 3.** $26.250 \times 1{,}05/1{,}03 = 26.760$ đồng/USD (VND mất giá khoảng 1,9%). Đây là đường nền, không phải dự báo.

**Bài 4.** $F = 26.250 \times (1+0{,}07 \times 0{,}5)/(1+0{,}04 \times 0{,}5) = 26.250 \times 1{,}035/1{,}02 = 26.636$. So với trần pháp lý ở Việt Nam thì giá này có thể vượt trần nên ngân hàng không được chào.

**Bài 5.** $RER_1/RER_0 = 1{,}03 \times 1{,}02/1{,}06 = 0{,}9911$, tức giảm 0,89%: VND lên giá thực dù mất giá danh nghĩa 3%, hàng Việt đắt tương đối.

**Bài 6.** Netting 500.000 USD: $500.000 \times (26.250 - 25.870) = 190$ triệu.

**Bài 7.** Số đồng cần hôm nay $= 100.000 \times 26.250 = 2{,}625$ tỷ; chi phí vốn 90 ngày: $2{,}625 \times (1 + 0{,}11 \times 90/365) = 2{,}696$ tỷ. Tỷ giá hiệu quả khoảng 26.962 đồng/USD. Chỉ đáng khi dự kiến tỷ giá bán sau 90 ngày trên mức này (+2,7%) hoặc không mua được kỳ hạn mà cần chắc chắn.

**Bài 8.** Giá hiệu quả $= \min(S_1, 26.400) + 250$: tại 25.500 là 25.750 (bỏ quyền); tại 26.250 là 26.500; tại 26.900 là 26.650 (thực hiện quyền).

**Bài 9.** Giá vốn trên giá bán tăng $25\% \times 4\% = 1$ điểm phần trăm. Nếu biên ròng 8%, lợi nhuận giảm khoảng 12,5%. Hành động: (1) mua kỳ hạn cho 2-3 tháng nhập đã chắc; (2) tăng giá nhỏ ở món ít nhạy giá hoặc đổi cỡ ly, tính độ co giãn trước; (3) đàm phán giá với nhà cung cấp, so nguồn hạt nội địa.

## PHỤ LỤC: CHECKLIST TỶ GIÁ TỔNG HỢP

### Hiểu số liệu

- □ Biết con số đang đọc là giá mua hay bán, trung tâm hay giao dịch
- □ Ghi rõ nguồn và giờ lấy tỷ giá
- □ Phân biệt tỷ giá danh nghĩa với tỷ giá thực
- □ Không dùng PPP để dự báo ngắn hạn

### Đo rủi ro

- □ Có bảng vị thế thu, chi, nợ theo đồng tiền và ngày đến hạn
- □ Biết lợi nhuận đổi bao nhiêu khi tỷ giá đổi 1%
- □ Biết tỷ giá hòa vốn của từng đơn hàng lớn
- □ Xem cả rủi ro chuyển đổi (đánh giá lại) và rủi ro kinh tế (đối thủ nhập khẩu)

### Phòng ngừa

- □ Netting trước, công cụ tài chính sau
- □ Tỷ lệ phòng ngừa gắn với độ chắc chắn của giao dịch
- □ So sánh tỷ giá hiệu quả (all-in) giữa kỳ hạn, thị trường tiền, điều khoản giá
- □ Đã hỏi ngân hàng về hạn mức, chứng từ, trần giá kỳ hạn, kỳ hạn tối đa 365 ngày
- □ Không mở vị thế khi không có giao dịch cơ sở

### Pháp lý và quản trị

- □ Hợp đồng trong nước ghi giá, thanh toán bằng đồng
- □ Điều kiện vay ngoại tệ đã đối chiếu văn bản hiện hành
- □ Hỏi kế toán trưởng về hạch toán và thuế của chênh lệch tỷ giá
- □ Có chính sách tỷ giá một trang, người chịu trách nhiệm, báo cáo định kỳ

### Công thức tổng hợp

| Tên | Công thức | Dùng khi |
|---|---|---|
| % thay đổi tỷ giá (ngoại tệ lên giá) | $S_1/S_0 - 1$ | Đo ngoại tệ |
| % thay đổi giá trị nội tệ | $S_0/S_1 - 1$ | Đo VND |
| Tỷ giá chéo | $A/B = (A/VND)/(B/VND)$ | Hai ngoại tệ |
| Tỷ giá thực | $RER = E \times P^*/P$ | Năng lực cạnh tranh |
| Thay đổi RER | $\frac{E_1}{E_0}\times\frac{1+\pi^*}{1+\pi}$ | Theo năm |
| REER | $100 \times \prod_i q_i^{w_i}$ | Nhiều đối tác |
| PPP tương đối | $E_1 = E_0 \times \frac{1+\pi}{1+\pi^*}$ | Đường nền dài hạn |
| CIP | $F = S \times \frac{1+r_{VND}t}{1+r_{USD}t}$ | Giá kỳ hạn lý thuyết |
| UIP | $E[S_1] = S_0 \times \frac{1+r_{VND}}{1+r_{USD}}$ | Hiểu chênh lệch lãi suất |
| Trần kỳ hạn (xấp xỉ) | $S \times (1 + (r_{TCV}-r_{Fed}) \times n/365)$ | Việt Nam |
| Biên độ | $TT \times (1 \pm 5\%)$ | Giao ngay USD/VND |
| Thị trường tiền (phải thu) | $S_{mua} \times \frac{1+r_{VND}t}{1+r_{USD}t}$ | Tỷ giá hiệu quả |
| Điểm hòa vốn nhập khẩu | $S^* = (\text{Giá bán} - \text{CP khác})/Q_{USD}$ | Giá cố định |
| Marshall-Lerner | $\vert\varepsilon_X\vert + \vert\varepsilon_M\vert > 1$ | Tác động phá giá |
| Hòa vốn vay ngoại tệ | $d^* = \frac{1+r_{VND}}{1+r_{USD}} - 1$ | Chọn đồng tiền vay |

*Tài liệu tham khảo: Cassel, G. (1918) "Abnormal Deviations in International Exchanges", Economic Journal; Keynes, J.M. (1923) A Tract on Monetary Reform; Dornbusch, R. (1976) "Expectations and Exchange Rate Dynamics"; Meese, R. & Rogoff, K. (1983); Eiteman, Stonehill & Moffett, Multinational Business Finance; Krugman, Obstfeld & Melitz, International Economics. Số liệu và văn bản: Ngân hàng Nhà nước Việt Nam, Cục Thống kê, Vietcombank, IMF, World Bank, Federal Reserve và các báo được dẫn liên kết trong bài (truy cập ngày 11/12/2026). Các quy định pháp lý và thuế cần đối chiếu văn bản hiện hành trước khi áp dụng.*
