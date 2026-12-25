# 07. Giao hàng chặng cuối (Last-mile Delivery) - Mật độ, chi phí mỗi đơn và lần giao thất bại

> **Mục tiêu**: Hiểu vì sao đoạn đường ngắn nhất của chuỗi cung ứng thường khó sinh lời nhất, biết tính chi phí mỗi đơn **giao thành công** (không phải mỗi đơn gửi đi), chọn giữa shipper riêng - hãng chuyển phát - điểm nhận hàng, xử lý COD và giao thất bại, và áp dụng được cho một SME Việt Nam.

**Vị trí trong bộ tài liệu**: File này chỉ đi sâu vào chặng cuối. Vận tải đường dài, phương thức, cước và 3PL tổng quát ở [03. Logistics & Distribution](03-logistics-and-distribution.md); quy trình trong kho ở [06. Warehouse Management](06-warehouse-management.md); tồn kho tại điểm giao ở [10. Inventory Optimization](10-inventory-optimization.md); phát thải và logistics ngược ở [08. Sustainable Supply Chain](08-sustainable-supply-chain.md). Nền tảng SCM ở [../6-operations-management/03-supply-chain-management.md](../6-operations-management/03-supply-chain-management.md).

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist giao hàng chặng cuối

---

## I. Khái niệm & Lý thuyết

### 1.1. Last-mile là gì?

**Giao hàng chặng cuối (Last-mile Delivery)** là đoạn vận chuyển từ điểm tập kết cuối cùng (bưu cục, kho phân loại, cửa hàng, dark store) đến tay người nhận. "Mile" chỉ là cách nói: đoạn này có thể dài 500 m hoặc 30 km.

Cần phân biệt ba chặng:

| Chặng | Từ → đến | Đặc trưng | Đòn bẩy chi phí chính |
|---|---|---|---|
| First mile | Người bán → bưu cục gửi | Gom hàng | Gom nhiều đơn một lượt |
| Middle mile | Trung tâm chia chọn → bưu cục phát | Xe tải, khối lượng lớn | Tỷ lệ lấp đầy xe |
| **Last mile** | Bưu cục phát/kho → khách | Từng kiện, từng địa chỉ | **Mật độ điểm giao, tỷ lệ giao thành công** |

### 1.2. Vấn đề kinh doanh: vì sao chặng cuối đắt?

Ở chặng giữa, một xe tải chở hàng nghìn kiện trên một tuyến nên chi phí cố định được chia cho rất nhiều đơn vị. Ở chặng cuối, mỗi điểm dừng thường chỉ có 1 kiện. Chi phí của một ca giao (lương, xe, điện thoại) gần như cố định, nên **số điểm giao thành công trong một ca** quyết định chi phí mỗi đơn.

Năm yếu tố làm con số đó thấp:

1. **Mật độ thấp**: khách ở xa nhau, thời gian chạy xe lớn hơn thời gian giao.
2. **Thời gian tại điểm**: chờ khách xuống, tìm hẻm, thu tiền, cho kiểm hàng.
3. **Giao thất bại**: khách vắng, không nghe máy, từ chối nhận, sai địa chỉ. Công đã bỏ ra, doanh thu chưa có.
4. **Khung giờ hẹn hẹp**: càng hẹp, tuyến càng khó tối ưu.
5. **Cầu biến động**: ngày sale dồn đơn gấp nhiều lần ngày thường.

**Sai phổ biến về con số "53%"**: nhiều bài viết nói "chặng cuối chiếm 53% chi phí vận chuyển". Con số được truy nguyên rõ hơn là **41% tổng chi phí chuỗi cung ứng** trong báo cáo *The Last-Mile Delivery Challenge* của Capgemini Research Institute (khoảng 2019), dựa trên khảo sát ở các thị trường phát triển. Con số 53% lưu hành chủ yếu qua nguồn thứ cấp và chưa kiểm chứng được nguồn gốc. Hai tỷ lệ có mẫu số khác nhau, không được thay thế cho nhau, và càng không nên áp thẳng vào SME Việt Nam. Hãy tự đo bằng số của mình (mục 2.3).

### 1.3. Nguồn gốc lý thuyết

| Mốc | Ai | Đóng góp | Ý nghĩa cho bạn |
|---|---|---|---|
| 1959 | Dantzig & Ramser, "The Truck Dispatching Problem" | Đặt nền cho bài toán định tuyến xe (**VRP**) | Chia đơn cho xe và xếp thứ tự giao là bài toán toán học |
| 1959 | Beardwood, Halton, Hammersley | Độ dài hành trình qua $n$ điểm ngẫu nhiên tỷ lệ với $\sqrt{nA}$ | Giải thích hiệu ứng mật độ |
| 1964 | Clarke & Wright | Thuật toán **tiết kiệm (savings)** | Vẫn là heuristic dễ hiểu, dễ cài đặt |
| 1980s | Daganzo và cộng sự | Xấp xỉ liên tục (continuous approximation) cho thiết kế mạng phân phối | Ước lượng chi phí khi chưa có địa chỉ cụ thể |
| 2016 | UPS nhận giải Franz Edelman (INFORMS) cho hệ thống ORION | Định tuyến quy mô lớn trong thực tế | Xem case 3.1 |

VRP thuộc lớp **NP-khó**: số phương án tăng bùng nổ theo số điểm, nên thực tế dùng heuristic (lời giải đủ tốt, không bảo đảm tối ưu).

### 1.4. Logic kinh tế cốt lõi

$$C_{\text{đơn thành công}} = \frac{C_{\text{ca}} + c_{km}\cdot L}{n\cdot(1-f)}$$

- $C_{\text{ca}}$: chi phí cố định một ca (lương, khấu hao xe, điện thoại, quản lý phân bổ).
- $c_{km}$: chi phí biến đổi mỗi km (xăng/điện, bảo dưỡng).
- $L$: quãng đường của ca.
- $n$: số lần giao thử trong ca.
- $f$: tỷ lệ thất bại.

Công thức cho thấy **4 đòn bẩy**: giảm chi phí ca, giảm km, tăng số điểm, giảm thất bại. Đa số SME chỉ mặc cả cước (đòn bẩy 1) và bỏ qua đòn bẩy 4, vốn thường rẻ nhất.

### 1.5. Tam giác đánh đổi: tốc độ - chi phí - linh hoạt

```
                 Tốc độ (2 giờ, trong ngày)
                          /\
                         /  \
                        /    \
                       /      \
        Chi phí thấp  /________\  Linh hoạt (khung giờ, đổi địa chỉ)
```

Giao càng nhanh càng ít thời gian gom đơn, mật độ mỗi chuyến giảm, chi phí tăng. Vì vậy câu hỏi đúng không phải "giao nhanh được không" mà là "**khách có trả tiền (trực tiếp hoặc qua tỷ lệ chuyển đổi) đủ bù chi phí của tốc độ đó không?**".

---

## II. Chi tiết từng thành phần

### 2.1. Các mô hình giao hàng

| Mô hình | Cách hoạt động | Ưu | Nhược | Hợp khi |
|---|---|---|---|---|
| Giao tận nhà qua hãng chuyển phát | Thuê GHN, GHTK, Viettel Post, J&T, SPX... | Không đầu tư, phủ toàn quốc | Ít kiểm soát trải nghiệm | Đơn phân tán, liên tỉnh |
| Shipper riêng | Nhân viên/xe của shop | Kiểm soát, giao trong ngày, bán thêm | Chi phí cố định, khó co giãn | Đơn dày trong bán kính hẹp |
| Giao tức thời qua nền tảng | Gọi tài xế qua app | Nhanh, không cố định | Giá theo km và cao điểm | Đồ ăn, hoa, đơn gấp |
| Crowdsourced | Người giao tự do nhận đơn | Co giãn cao | Chất lượng không đều, vấn đề pháp lý lao động | Cầu đỉnh |
| Click & collect | Khách tự đến cửa hàng lấy | Gần như bỏ được chặng cuối | Khách phải đi | Đã có cửa hàng |
| Tủ khóa (parcel locker) / điểm gửi-nhận (PUDO) | Một điểm dừng, nhiều kiện | Mật độ cao, không lo khách vắng | Vốn tủ, cần khách quen dùng | Chung cư, văn phòng, trường |
| Dark store / micro-fulfilment | Kho nhỏ sát khu dân cư chỉ phục vụ đơn online | Giao rất nhanh | Tiền thuê và tồn kho phân mảnh | Đơn cực dày |
| Hybrid | Riêng ở vùng lõi, hãng ở vùng xa | Cân bằng | Quản lý hai quy trình | Phần lớn SME đang lớn |

**Tại sao locker giảm chi phí?** Nó biến nhiều điểm dừng thành một điểm dừng và loại bỏ rủi ro "khách không ở nhà". Về quy mô, InPost (Ba Lan, hoạt động ở nhiều nước châu Âu) công bố số liệu sơ bộ năm 2025: khoảng 1,4 tỷ kiện và 61.196 tủ khóa cuối năm (thông cáo kết quả FY2025). Ước tính thô của tài liệu này: khoảng 63 kiện mỗi tủ mỗi ngày (lấy toàn bộ kiện chia cho số tủ, **bỏ qua** phần giao tận nhà nên là cận trên). Mô hình cần mạng lưới dày và thói quen tự lấy hàng; không nên giả định khách Việt Nam đã quen như khách Ba Lan.

### 2.2. Mật độ điểm giao: đòn bẩy lớn nhất

#### 2.2.1. Trực giác

Nếu $n$ điểm rải ngẫu nhiên trên diện tích $A$, độ dài hành trình ngắn nhất xấp xỉ $L \approx k\sqrt{nA}$ (kết quả Beardwood-Halton-Hammersley; $k \approx 0{,}7124$ với khoảng cách đường thẳng và $n$ lớn). Chia cho $n$:

$$d_{\text{giữa hai điểm}} \approx \frac{k}{\sqrt{\delta}}\cdot RF, \qquad \delta = \frac{n}{A}$$

- $\delta$: mật độ điểm giao (điểm/km²) trong khu vực của tuyến.
- $RF$: hệ số đường vòng (giả định 1,3 vì đường thực dài hơn đường chim bay).

**Hệ quả**: mật độ tăng 4 lần thì khoảng cách giữa hai điểm chỉ giảm một nửa. Lợi ích có nhưng **giảm dần**, đặc biệt khi thời gian tại điểm đã chiếm phần lớn ca.

#### 2.2.2. Mô hình một ca giao (đã chạy Python)

Giả định minh họa: ca 540 phút; đi từ kho đến vùng giao 5 km mỗi chiều, tốc độ 18 km/h; 5 phút tại mỗi điểm; lương và phụ cấp 11.000.000đ/tháng, chi phí cố định khác 1.000.000đ, 26 ngày công; 900đ/km.

```python
import math
K, RF = 0.7124, 1.3

def ca_giao(delta, s=5.0, T=540, stem=5.0, v=18.0):
    d = K / math.sqrt(delta) * RF                  # km giữa hai điểm
    phut_moi_diem = s + d / v * 60
    n = int((T - 2 * stem / v * 60) / phut_moi_diem)
    km = 2 * stem + n * d
    chi_phi = (11_000_000 + 1_000_000) / 26 + km * 900
    return d, n, km, chi_phi

for delta in (0.5, 2, 8, 30):
    d, n, km, c = ca_giao(delta)
    print(delta, round(d, 2), n, round(km, 1), round(c / n), round(c / (n * 0.9)))
```

| Mật độ (điểm/km²) | Km giữa 2 điểm | Điểm tối đa/ca | Tổng km | Chi phí/lần giao | Chi phí/đơn thành công (90%) |
|---|---|---|---|---|---|
| 0,5 (ngoại thành thưa) | 1,31 | 54 | 80,7 | 9.892đ | 10.992đ |
| 2 | 0,65 | 70 | 55,8 | 7.311đ | 8.124đ |
| 8 | 0,33 | 83 | 37,2 | 5.964đ | 6.626đ |
| 30 (lõi đô thị) | 0,17 | 91 | 25,4 | 5.323đ | 5.914đ |

Đây là **công suất lý thuyết**, giả định đủ đơn để lấp đầy ca và chưa tính nghỉ, kẹt xe, mưa, COD. Thực tế thấp hơn.

#### 2.2.3. Thời gian tại điểm cũng quan trọng

Ở mật độ 8 điểm/km²:

| Phút/điểm | Điểm/ca | Chi phí/lần giao |
|---|---|---|
| 3 | 123 | 4.120đ |
| 5 | 83 | 5.964đ |
| 8 | 55 | 8.850đ |

Giảm thời gian tại điểm từ 8 xuống 5 phút (nhắn trước giờ đến, thanh toán trước, chuẩn hóa địa chỉ) tiết kiệm nhiều hơn cả việc tăng mật độ từ 8 lên 30 điểm/km².

**Cách tăng mật độ cho SME**: tập trung quảng cáo vào ít phường; ưu đãi gom đơn theo ngày cố định; khuyến khích đặt chung tại văn phòng/chung cư; chia khu vực giao theo ngày; đặt đơn tối thiểu cho vùng xa.

### 2.3. Chi phí mỗi đơn (Cost-to-deliver)

#### 2.3.1. Tính đủ, không chỉ cước

| Khoản | Ví dụ | Hay bị quên? |
|---|---|---|
| Cước chính | Theo tuyến và khối lượng tính cước | Không |
| Phụ phí | Xăng dầu, đổi địa chỉ, khai giá, giao lại | Có |
| Phí chuyển tiền COD | Tính theo lần chuyển, tùy hãng | Có |
| Đóng gói và nhân công đóng | Hộp, băng keo, thời gian | Có |
| Hoàn hàng | Cước hoàn, kiểm hàng, hư hỏng | **Rất hay** |
| Vốn đọng | Tiền COD chờ đối soát, hàng đang đi đường | **Rất hay** |
| Chăm sóc khách | Gọi xác nhận, xử lý khiếu nại | Có |

Phần vốn đọng liên hệ trực tiếp [quản trị vốn lưu động](../3-financial-management/06-working-capital-management.md).

#### 2.3.2. Khối lượng quy đổi

Hãng tính cước theo giá trị lớn hơn giữa cân thực và khối lượng quy đổi theo thể tích. Trang bảng giá GHN nêu công thức:

$$W_{\text{quy đổi}}\,(kg) = \frac{D \times R \times C\,(cm^3)}{5000}$$

Ví dụ: hộp 40×30×20 cm nặng 2 kg có khối lượng quy đổi 4,8 kg. Theo quy tắc làm tròn GHN công bố (phần lẻ trên 0,5 kg lên 1 kg), shop trả cước cho **5 kg**. Thu nhỏ hộp là cách giảm cước không cần đàm phán. Hệ số chia khác nhau giữa các hãng và dịch vụ, phải kiểm tra hợp đồng.

#### 2.3.3. Tham chiếu cước công bố (GHN, tra tháng 12/2026)

Nguồn: trang bảng giá ghn.vn; bảng cước theo tuyến là hình ảnh, giá hợp đồng có thể khác. **Kiểm tra lại trước khi dùng.**

| Mục | Mức công bố |
|---|---|
| Cước nội tỉnh | "Từ" 15.500đ/đơn (mức khởi điểm; một số khu vực cao hơn) |
| Phụ phí xăng dầu | 10% cước, áp dụng từ 20/03/2026 đến khi có thông báo mới |
| Phí chuyển tiền COD | 5.500đ mỗi giao dịch chuyển tiền (đơn từ sàn/đối tác có thỏa thuận được miễn) |
| Hoàn hàng, giao một phần | Nội tỉnh 5.000đ; tuyến khác 50% cước chiều đi |
| Giao lại | 3 lần đầu miễn phí; từ lần 4: 11.000đ |
| Khai giá trên 1.000.000đ | 0,5% giá trị khai; bồi thường tối đa 5.000.000đ |

"Phí mỗi giao dịch chuyển tiền" **không** đồng nghĩa "phí mỗi đơn": một lần đối soát có thể gồm nhiều đơn. Đọc kỹ định nghĩa trước khi đưa vào mô hình. Viettel Post và GHTK cũng điều chỉnh phụ phí xăng dầu nhiều lần trong 2026; so sánh phải dùng bảng giá cùng thời điểm.

### 2.4. COD và giao thất bại

#### 2.4.1. Vì sao COD tạo rủi ro?

Với COD (thanh toán khi nhận), khách chưa bỏ tiền nên chi phí "đổi ý" gần bằng 0, trong khi người bán đã trả chi phí đóng gói và vận chuyển. COD còn làm chậm dòng tiền và tăng thời gian tại điểm.

Tại Việt Nam, Cục Thương mại điện tử và Kinh tế số (Bộ Công Thương) nêu tại hội thảo tháng 6/2025 rằng **77,5%** người tiêu dùng TMĐT chọn COD. Lưu ý mẫu số: đây là **tỷ lệ người chọn**, không phải tỷ trọng **giá trị giao dịch** (các báo cáo đo theo giá trị cho số thấp hơn nhiều). Tỷ lệ hoàn 15-20% hay được lặp lại trên mạng chủ yếu dẫn lại nghiên cứu cũ và blog; chưa có số chính thức mới nhất mà tài liệu này kiểm chứng được. Hãy dùng tỷ lệ hoàn **của chính bạn** theo nguồn đơn.

#### 2.4.2. Giá trị kỳ vọng một đơn COD

$$E[\pi] = (1-r)\cdot m - S - r\cdot(F_{\text{hoàn}} + H + D) - c_{\text{xác nhận}}$$

- $r$: tỷ lệ từ chối/không giao được; $m$: lãi gộp một đơn; $S$: cước chiều đi (trả dù thành công hay không).
- $F_{\text{hoàn}}$: phí hoàn; $H$: công xử lý hàng về; $D$: hư hỏng, mất giá kỳ vọng.

Một đơn bị hoàn gây thiệt hại so với đơn giao thành công bằng $m + F_{\text{hoàn}} + H + D$, không chỉ là phí hoàn. Nhờ đó tính được mức giảm $r$ tối thiểu để một biện pháp đáng làm:

$$\Delta r_{\min} = \frac{c_{\text{biện pháp}}}{m + F_{\text{hoàn}} + H + D}$$

#### 2.4.3. Công cụ giảm giao thất bại (xếp theo chi phí tăng dần)

| Biện pháp | Cơ chế | Lưu ý |
|---|---|---|
| Kiểm tra số điện thoại, địa chỉ lúc đặt | Loại đơn lỗi | Gần như miễn phí |
| Nhắn xác nhận kèm thời gian dự kiến | Khách nhớ đơn, sắp xếp nhận | Cần sự đồng ý liên hệ |
| Gọi xác nhận đơn rủi ro cao | Lọc đơn ảo | Chỉ gọi nhóm rủi ro |
| Giao nhanh hơn | Ít thời gian "nguội" | Đắt hơn |
| Ưu đãi trả trước | Khách đã cam kết tiền | Tính cả chi phí ưu đãi cho người vốn đã trả trước |
| Cho đồng kiểm có điều kiện | Giảm sợ hàng không đúng | Tăng thời gian tại điểm; chính sách tùy hãng |
| Đặt cọc cho đơn giá trị cao/hàng làm riêng | Chia sẻ rủi ro | Phải công bố rõ trước khi đặt |

Về đạo đức và pháp lý: danh sách "khách bom hàng" chia sẻ giữa các shop có rủi ro vi phạm bảo vệ dữ liệu cá nhân. **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15** hiệu lực từ 1/1/2026 (cần đối chiếu văn bản hiện hành, hỏi chuyên gia trước khi chia sẻ dữ liệu khách).

### 2.5. Định tuyến (Vehicle Routing Problem - VRP)

#### 2.5.1. Bài toán

Cho một kho, nhiều điểm giao, một hoặc nhiều xe có sức chứa giới hạn; tìm cách chia điểm cho xe và thứ tự giao sao cho tổng quãng đường (hoặc chi phí) nhỏ nhất. Biến thể thực tế: khung giờ (**VRPTW**), vừa giao vừa nhận, nhiều kho, đội xe khác nhau, xe điện giới hạn quãng đường.

#### 2.5.2. Thuật toán tiết kiệm Clarke-Wright

Bắt đầu bằng mỗi điểm một chuyến riêng (kho → điểm → kho). Ghép chuyến qua $i$ và $j$ thì tiết kiệm:

$$s_{ij} = d_{0i} + d_{0j} - d_{ij}$$

Xếp các cặp theo $s_{ij}$ giảm dần, lần lượt ghép nếu không vượt sức chứa và $i, j$ đang nằm ở đầu/cuối chuyến.

#### 2.5.3. So sánh thử (đã chạy Python)

40 điểm ngẫu nhiên trong ô 8×8 km, kho ở giữa, mỗi chuyến tối đa 10 đơn, hệ số đường vòng 1,3 (giả định minh họa, seed 42). Ba cách: giao theo **thứ tự đơn đến**, **điểm gần nhất** (nearest neighbor), Clarke-Wright.

```python
import math, random
random.seed(42)
depot = (0.0, 0.0)
pts = [(round(random.uniform(-4, 4), 2), round(random.uniform(-4, 4), 2)) for _ in range(40)]
CAP = 10
dist = lambda a, b: math.dist(a, b) * 1.3

def dai(r):
    p = [depot] + [pts[i] for i in r] + [depot]
    return sum(dist(p[i], p[i + 1]) for i in range(len(p) - 1))

theo_don = [list(range(i, i + CAP)) for i in range(0, 40, CAP)]

def gan_nhat():
    con, tuyen = set(range(40)), []
    while con:
        cur, r = depot, []
        while con and len(r) < CAP:
            j = min(con, key=lambda k: dist(cur, pts[k]))
            r.append(j); con.remove(j); cur = pts[j]
        tuyen.append(r)
    return tuyen

def clarke_wright():
    R = {i: [i] for i in range(40)}
    o = {i: i for i in range(40)}
    S = sorted(((dist(depot, pts[i]) + dist(depot, pts[j]) - dist(pts[i], pts[j]), i, j)
                for i in range(40) for j in range(i + 1, 40)), reverse=True)
    for _, i, j in S:
        a, b = o[i], o[j]
        if a == b or len(R[a]) + len(R[b]) > CAP:
            continue
        ra, rb = R[a], R[b]
        if i not in (ra[0], ra[-1]) or j not in (rb[0], rb[-1]):
            continue
        if ra[-1] != i: ra = ra[::-1]
        if rb[0] != j: rb = rb[::-1]
        R[a] = ra + rb
        for k in R[b]: o[k] = a
        del R[b]
    return list(R.values())

def two_opt(r):          # đảo đoạn để gỡ đường cắt chéo
    cai_thien = True
    while cai_thien:
        cai_thien = False
        for i in range(len(r)):
            for j in range(i + 1, len(r)):
                moi = r[:i] + r[i:j + 1][::-1] + r[j + 1:]
                if dai(moi) < dai(r) - 1e-9:
                    r, cai_thien = moi, True
    return r

for ten, T in (("theo don", theo_don), ("gan nhat", gan_nhat()), ("clarke-wright", clarke_wright())):
    print(ten, len(T), round(sum(map(dai, T)), 1), round(sum(dai(two_opt(r)) for r in T), 1))
```

| Cách làm | Số chuyến | Tổng km | Sau 2-opt trong từng chuyến |
|---|---|---|---|
| Theo thứ tự đơn đến | 4 | 224,0 | 117,6 |
| Điểm gần nhất | 4 | 81,9 | 78,3 |
| Clarke-Wright | 4 | 70,9 | 70,4 |

Đọc kết quả: phần lớn lợi ích đến từ việc **chia cụm đúng** (không giao theo thứ tự đơn đến). Ngay cả khi sắp lại thứ tự trong từng chuyến, cách chia theo thứ tự đơn vẫn dài hơn hẳn. Đây là một bộ dữ liệu ngẫu nhiên, không phải kết luận chung về mức tiết kiệm; đường một chiều, cầu, giờ cấm làm khoảng cách thực khác đi.

**Giới hạn của phần mềm định tuyến**: tài xế biết những điều bản đồ không biết (hẻm cụt, bảo vệ chung cư, khách chỉ nhận sau 18h). Nên cho phép chỉnh tuyến và ghi lại lý do để cập nhật dữ liệu.

### 2.6. Shipper riêng, hãng hay hybrid?

#### 2.6.1. Điểm hòa vốn

$$q^{*} = \frac{F_{\text{ngày}}}{P_{\text{hãng}} - c_{\text{biến đổi/đơn}}}$$

Dùng giả định mục 2.2 (cố định 12.000.000đ/26 ngày, quãng đi kho-vùng 10 km, 900đ/km) và cước hãng 17.050đ (15.500đ cộng 10% phụ phí):

| Mật độ (điểm/km²) | Điểm hòa vốn (đơn/shipper/ngày) | Chi phí/đơn khi 20 | 30 | 40 |
|---|---|---|---|---|
| 2 | ~28,6 | 24.116đ | 16.274đ | 12.353đ |
| 4 | ~28,3 | 23.944đ | 16.101đ | 12.180đ |
| 8 | ~28,1 | 23.822đ | 15.979đ | 12.058đ |

Dưới khoảng 29 đơn **ổn định** mỗi ngày trong một vùng gọn, shipper riêng đắt hơn hãng. Chữ "ổn định" quan trọng: trung bình 35 đơn nhưng ngày 15 ngày 60 là bài toán khác hẳn. Lưu ý phép so sánh chưa gồm thời gian quản lý, người thay ca, bảo hiểm và rủi ro tai nạn.

#### 2.6.2. Tiêu chí ngoài chi phí

| Tiêu chí | Nghiêng về shipper riêng | Nghiêng về hãng |
|---|---|---|
| Sản phẩm | Dễ hỏng, giá trị cao, cần lắp đặt | Hàng khô, tiêu chuẩn |
| Trải nghiệm | Người giao là một phần thương hiệu | Khách chỉ cần nhận hàng |
| Cầu | Đều, dày, lặp lại | Theo mùa, theo sale |
| Địa bàn | Bán kính hẹp | Toàn quốc |
| Năng lực quản lý | Có người phụ trách giao vận | Không có |

### 2.7. Dark store và giao nhanh (quick commerce)

Dark store đưa hàng đến gần khách để giao trong 10-30 phút. Kinh tế của nó có ba ràng buộc đồng thời:

1. **Đủ đơn mỗi điểm** để bù tiền thuê và nhân sự cố định.
2. **Giá trị đơn đủ lớn** để lãi gộp gánh được chi phí giao gần như đơn lẻ (ít có thời gian gom).
3. **Tồn kho phân mảnh**: nhiều điểm nhỏ làm tăng tồn kho an toàn và hao hụt (xem [10. Inventory Optimization](10-inventory-optimization.md)).

Ví dụ thực tế: ngày 29/4/2024, Getir (Thổ Nhĩ Kỳ; đã mua Gorillas năm 2022) công bố rút khỏi Anh, Đức, Hà Lan và Mỹ để tập trung vào thị trường nhà. Công ty cho biết bốn thị trường này tạo 7% doanh thu. Điều này không chứng minh giao nhanh luôn lỗ; nó cho thấy mô hình nhạy cảm với mật độ, giá trị đơn và chi phí vốn.

### 2.8. Bối cảnh Việt Nam (cập nhật đến tháng 12/2026)

#### 2.8.1. Quy mô

| Chỉ tiêu 2025 | Số liệu | Nguồn |
|---|---|---|
| Bán lẻ TMĐT | ~31 tỷ USD (Cục TMĐT và Kinh tế số); ~32 tỷ USD (Báo cáo thị trường trong nước) | Báo chí dẫn lại; hai phương pháp khác nhau |
| Doanh thu bưu chính | Hơn 87.000 tỷ đồng (ước) | Bộ KH&CN qua báo chí |
| Sản lượng bưu gửi | Khoảng 4 tỷ | Bộ KH&CN qua báo chí |
| Doanh nghiệp bưu chính | Khoảng 760 | Vụ Bưu chính qua báo chí |

#### 2.8.2. Quy định và chính sách ảnh hưởng chặng cuối

Tất cả mục dưới đây **cần đối chiếu văn bản hiện hành**; đây không phải tư vấn pháp lý.

| Văn bản/chính sách | Nội dung liên quan | Trạng thái theo nguồn đã tra |
|---|---|---|
| Luật Thương mại điện tử số 122/2025/QH15 | Khung mới cho sàn và dịch vụ hỗ trợ TMĐT (trong đó có logistics) | Hiệu lực 1/7/2026 |
| Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 | Tên, số điện thoại, địa chỉ, vị trí của người nhận và shipper | Hiệu lực 1/1/2026 |
| Luật Bưu chính (sửa đổi) | Thay Luật Bưu chính 2010 | Dự kiến thông qua cuối 2026, hiệu lực 1/7/2027; **chưa xác nhận đã thông qua** |
| Hà Nội: vùng phát thải thấp, Quyết định 3273/QĐ-UBND ngày 29/6/2026 | Giai đoạn 2 (1/1/2027-31/12/2027) tại một số khu vực thuộc phường Hoàn Kiếm và Cửa Nam: xe máy xăng kinh doanh qua ứng dụng (gồm shipper công nghệ) bị cấm ở khu vực 3; khu vực 1 cấm mọi xe từ 19-24h thứ Sáu đến Chủ nhật; xe tải bị hạn chế theo tải trọng | Theo Dân trí ngày 22/12/2026 |
| TP.HCM: đề án chuyển xe hai bánh chạy xăng của tài xế công nghệ, shipper sang điện | Viện Nghiên cứu Phát triển TP.HCM đề xuất (7/2025), mục tiêu 2029 | Là **đề xuất**; chưa thấy nguồn xác nhận đã phê duyệt |

**Việc cần làm cho SME giao ở nội đô**: kiểm tra tuyến có đi vào vùng hạn chế không; hỏi hãng vận chuyển phương án xe điện; khi mua xe mới, so sánh tổng chi phí sở hữu xe điện - xe xăng theo số km thực (xem [02. Procurement](02-procurement-and-sourcing.md) về TCO).

### 2.9. Đo lường chặng cuối

| KPI | Công thức | Bẫy đo lường |
|---|---|---|
| Tỷ lệ giao thành công lần đầu (FADR) | Đơn thành công ngay lần 1 / đơn đi giao | Nhầm với tỷ lệ thành công cuối cùng |
| Tỷ lệ hoàn | Đơn hoàn / đơn gửi đã kết thúc | Tính trên đơn còn đang đi làm số đẹp giả |
| Đúng hẹn (On-time) | Đơn đúng hẹn / đơn giao | Hãng tự đổi mốc hẹn |
| Chi phí/đơn thành công | Tổng chi phí giao (kể cả hoàn) / đơn thành công | Chia cho đơn gửi thì thấp giả |
| Điểm dừng/giờ | Điểm / giờ ca | Ép cao quá làm mất an toàn và chất lượng |
| Thời gian đối soát COD | Ngày từ giao đến tiền về | Ảnh hưởng vốn lưu động |
| Khiếu nại/1.000 đơn | Khiếu nại × 1000 / đơn | Kênh khiếu nại khó dùng làm số thấp giả |

Đo theo **đội, vùng, hãng, nguồn đơn**; số trung bình toàn shop che mất nhóm đang lỗ. Xem khung KPI tổng ở [12. Performance Measurement & S&OP](12-performance-measurement-and-sop.md).

---

## III. Case Studies thực tế

### 3.1. Case study thành công: UPS ORION - định tuyến bằng dữ liệu ở quy mô lớn

#### Bối cảnh

UPS giao kiện với đội tài xế rất lớn ở Mỹ; mỗi tài xế có hơn một trăm điểm mỗi ngày là phổ biến, và số thứ tự giao khả dĩ lớn đến mức không thể thử hết. **ORION** (On-Road Integrated Optimization and Navigation) là hệ thống đề xuất thứ tự giao, xây trên nền hệ thống dữ liệu kiện hàng đã có trước. Dự án được trao giải Franz Edelman 2016 của INFORMS.

#### Số liệu công bố (ước tính của UPS thời điểm 2016)

| Chỉ tiêu | Con số |
|---|---|
| Phạm vi khi triển khai đầy đủ | Khoảng 55.000 tài xế ở Mỹ |
| Chi phí xây dựng và triển khai | Khoảng 250 triệu USD |
| Quãng đường giảm kỳ vọng mỗi năm | Khoảng 100 triệu dặm |
| Nhiên liệu giảm mỗi năm | Khoảng 10 triệu gallon |
| CO₂ giảm mỗi năm | Khoảng 100.000 tấn |
| Tiết kiệm và chi phí tránh được mỗi năm | 300-400 triệu USD |

#### Phân tích từng bước (phép tính của tài liệu này trên số công bố)

1. Quãng đường giảm bình quân: 100.000.000 / 55.000 ≈ **1.818 dặm/tài xế/năm**. Giả định 250 ngày làm việc: ≈ **7,3 dặm/ngày** (khoảng 12 km).
2. Lợi ích bình quân: 300 đến 400 triệu / 55.000 ≈ **5.450-7.270 USD/tài xế/năm**.
3. So với chi phí 250 triệu USD: nếu đạt mức công bố, hoàn vốn giản đơn dưới một năm khi đã triển khai đủ. Phép này bỏ qua thời gian triển khai nhiều năm, chi phí duy trì và chiết khấu.

#### Diễn giải

Mỗi ngày mỗi tài xế chỉ bớt một quãng ngắn, nhưng nhân với hàng chục nghìn người và cả năm thành con số lớn. Đây là lý do định tuyến đáng đầu tư ở **quy mô lớn**, còn SME chỉ cần công cụ nhẹ.

#### Bài học

- Dữ liệu sạch (địa chỉ, kiện hàng) có trước, tối ưu có sau.
- Số "tiết kiệm và chi phí tránh được" là ước tính của doanh nghiệp, không phải số kiểm toán độc lập.
- Công cụ chỉ tạo giá trị khi người giao thực sự làm theo; phải tính chi phí đào tạo và thay đổi thói quen.

*Nguồn: thông cáo giải Edelman 2016 của INFORMS/UPS (GlobeNewswire, 12/4/2016); tường thuật của Transport Topics.*

### 3.2. Case study thất bại: Webvan - xây công suất trước khi có mật độ

#### Bối cảnh

Webvan (Mỹ) bán tạp hóa trực tuyến và giao tận nhà, nhận đơn từ 6/1999 tại vùng vịnh San Francisco. Công ty IPO tháng 11/1999, huy động 375 triệu USD, được định giá hơn 4,8 tỷ USD; đặt hàng Bechtel 1 tỷ USD để xây kho và mua đội xe giao. Công ty đóng cửa và nộp đơn phá sản giữa năm 2001.

#### Số liệu công bố

| Chỉ tiêu | Con số |
|---|---|
| Doanh thu năm 2000 | ~178,5 triệu USD |
| Chi phí năm 2000 | ~525,4 triệu USD |
| Lỗ cộng dồn | Hơn 800 triệu USD (một số nguồn nêu mức đốt tiền cao hơn) |

#### Phân tích từng bước

1. Chênh lệch: 525,4 − 178,5 = **346,9 triệu USD** trong một năm.
2. Mỗi 1 USD doanh thu kéo theo khoảng **2,94 USD** chi phí.
3. Tại sao mở rộng không tự cứu được? Vì kho tự động và đội xe là chi phí cố định, còn lãi mỗi đơn tạp hóa mỏng. Mô hình **giả định minh họa** (không phải số của Webvan): một kho có chi phí cố định 12 triệu USD/năm, lãi đóng góp 8 USD/đơn, công suất 8.000 đơn/ngày.
   - Hòa vốn: 12.000.000 / (8 × 365) ≈ **4.110 đơn/ngày** (51% công suất).
   - Chạy 33% công suất (2.640 đơn/ngày): 8 × 2.640 × 365 − 12.000.000 ≈ **−4,29 triệu USD/năm**.
   - Chạy 75% (6.000 đơn/ngày): **+5,52 triệu USD/năm**.
4. Mở nhiều thành phố cùng lúc nghĩa là nhân nhiều kho thiếu tải thay vì làm đầy một kho.

#### Diễn giải

Những nguyên nhân thường được nêu gồm mở rộng nhanh sang nhiều thành phố trước khi chứng minh mô hình ở thị trường đầu tiên, nhắm khách đại trà nhạy giá thay vì nhóm chịu trả phí, và tự xây kho thay vì tận dụng cửa hàng sẵn có (như Peapod). Đây là phân tích hậu nghiệm; bối cảnh bong bóng dot-com tan cũng làm cạn nguồn vốn.

#### Bài học

- Chứng minh kinh tế đơn vị ở **một** khu vực trước khi nhân rộng.
- Đầu tư cố định theo mật độ đơn đã đạt, không theo dự báo lạc quan.
- Ý tưởng "giao tạp hóa tại nhà" không sai; thời điểm, chi phí và tốc độ mở rộng mới là vấn đề.

*Nguồn: Wikipedia "Webvan"; Knowledge@Wharton "What Webvan could have learned from Tesco".*

### 3.3. Case study Việt Nam: Baemin rời thị trường giao đồ ăn (2023)

#### Bối cảnh

Baemin (vận hành bởi Woowa Brothers Việt Nam) là ứng dụng giao đồ ăn được nhiều người trẻ biết đến. Từ tháng 9/2023 công ty thu hẹp địa bàn; ngày 24/11/2023 thông báo ngừng hoạt động từ 0h ngày 8/12/2023. Công ty nêu lý do là bối cảnh kinh tế toàn cầu khó khăn và cạnh tranh gay gắt tại thị trường trong nước.

#### Số liệu công khai

| Chỉ tiêu | Con số | Ghi chú |
|---|---|---|
| Thị phần giao đồ ăn VN 2022 | Grab 45%, ShopeeFood 41%, Baemin 12% | Ước tính của Momentum Works, báo chí dẫn lại |

#### Phân tích từng bước (mô hình minh họa, **không phải số của Baemin**)

Giao đồ ăn là chặng cuối ở dạng khắc nghiệt: đơn nhỏ, phải giao trong vài chục phút, khó gom. Giả định một đơn:

| Khoản | Kịch bản 1: đơn lẻ, khuyến mãi mạnh | Kịch bản 2: ghép 2 đơn, giảm khuyến mãi |
|---|---|---|
| Thu (hoa hồng 22.000 + phí giao 15.000) | 37.000đ | 37.000đ |
| Trả tài xế | 25.000đ | 16.000đ |
| Khuyến mãi | 15.000đ | 8.000đ |
| Hỗ trợ, thanh toán, khác | 4.000đ | 4.000đ |
| **Lãi đóng góp/đơn** | **−7.000đ** | **+9.000đ** |

1. Ở kịch bản 1, tăng số đơn làm lỗ **tăng**.
2. Ghép đơn cần mật độ, mà mật độ thường nghiêng về nền tảng có nhiều đơn hơn (hiệu ứng mạng lưới).
3. Nền tảng đứng thứ ba về thị phần khó đạt mật độ ghép đơn như hai nền tảng dẫn đầu nếu không chi thêm khuyến mãi.

Đây là logic kinh tế có thể giải thích khó khăn của người đứng sau; tài liệu này không khẳng định đó là nguyên nhân thực tế của quyết định.

#### Diễn giải và bài học

- Thương hiệu được yêu thích không thay được kinh tế đơn vị.
- Khi phụ thuộc một nền tảng giao hàng, quán ăn SME cần **kế hoạch dự phòng**: kênh đặt riêng, khách trong danh bạ (có đồng ý), vài nền tảng song song (xem [11. Supply Chain Risk](11-supply-chain-risk-and-resilience.md)).
- Theo dõi lãi đóng góp từng kênh, không chỉ doanh số.

*Nguồn: Người Quan Sát, VnExpress International, VietnamNet (11-12/2023).*

### 3.4. Case study SME (giả định minh họa): Mỹ phẩm thiên nhiên Mộc An

#### Bối cảnh

Shop mỹ phẩm thiên nhiên tại TP.HCM (**toàn bộ tên và số liệu là giả định minh họa**): 1.500 đơn/tháng, giá trị đơn 320.000đ, lãi gộp 45% (144.000đ) trước vận chuyển, shop chịu cước. 75% đơn COD; tỷ lệ hoàn đơn COD 12%, đơn trả trước 2%. Khoảng 900 đơn/tháng nằm trong vùng nội thành gọn. Chủ shop đang tính: (a) gọi/nhắn xác nhận đơn COD, (b) giảm 10.000đ cho đơn trả trước, (c) tự thuê shipper.

#### Bước 1 - Chi phí một đơn hoàn

- Cước đi: 15.500 × 1,1 = **17.050đ**.
- Phí hoàn 5.000đ + công xử lý 8.000đ + hư hỏng kỳ vọng 5% giá vốn (176.000 × 5% = 8.800đ) = **21.800đ**.
- So với giao thành công, một đơn hoàn mất 144.000 + 21.800 = **165.800đ**, gấp gần 13 lần riêng "phí hoàn + xử lý" 13.000đ mà chủ shop thường nhìn.

#### Bước 2 - Lợi nhuận hiện tại

Tỷ lệ hoàn chung $r = 0{,}75 \times 12\% + 0{,}25 \times 2\% = 9{,}5\%$.

$$E[\pi] = 0{,}905 \times 144.000 - 17.050 - 0{,}095 \times 21.800 = 111.199đ$$

Cả tháng: khoảng **166,8 triệu đồng** (sau cước và hoàn, chưa gồm quảng cáo và chi phí cố định).

#### Bước 3 - So sánh bốn kịch bản

Giả định: xác nhận tốn 1.500đ mỗi đơn COD và hạ tỷ lệ hoàn COD từ 12% xuống 8%; ưu đãi 10.000đ cho **mọi** đơn trả trước giao thành công kéo tỷ trọng COD từ 75% xuống 55%.

| Kịch bản | Tỷ lệ hoàn chung | Lãi/đơn | Lãi/tháng |
|---|---|---|---|
| A. Hiện tại | 9,5% | 111.199đ | 166,8 triệu |
| B. Xác nhận đơn COD | 6,5% | 115.048đ | **172,6 triệu** |
| C. Ưu đãi trả trước | 7,5% | 110.105đ | 165,2 triệu |
| D. Cả hai | 5,3% | 112.928đ | 169,4 triệu |

#### Bước 4 - Diễn giải

- Xác nhận đơn chỉ cần giảm tỷ lệ hoàn COD **0,9 điểm %** (1.500 / 165.800) là hòa vốn, nên biên an toàn lớn.
- Ưu đãi 10.000đ làm **giảm** lãi dù tỷ lệ hoàn giảm, vì shop trả ưu đãi cho cả 25% khách vốn đã trả trước. Mức ưu đãi hòa vốn so với hiện tại khoảng **7.500đ**, với giả định tỷ trọng chuyển đổi không đổi khi giảm mức ưu đãi (thực tế ưu đãi thấp hơn sẽ kéo được ít người hơn). Hãy A/B test, ví dụ chỉ tặng quà giá vốn thấp.

#### Bước 5 - Shipper riêng cho 900 đơn nội thành

900 đơn / 26 ngày ≈ 34,6 đơn/ngày. Với mật độ 4 điểm/km² và thêm 15% chi phí dự phòng nghỉ phép, cao điểm:

| Đơn nội thành/tháng | Shipper riêng (1 người, +15%) | Thuê hãng (17.050đ/đơn) | Chênh lệch có lợi cho riêng |
|---|---|---|---|
| 600 | 14,36 triệu | 10,23 triệu | −4,13 triệu |
| 900 | 14,50 triệu | 15,35 triệu | +0,84 triệu |
| 1.100 | 14,60 triệu | 18,76 triệu | +4,16 triệu |

Ở 900 đơn, tiết kiệm chỉ khoảng 0,8 triệu/tháng: không đủ bù rủi ro nghỉ việc, tai nạn, quản lý tiền COD. Đến quanh 1.100 đơn ổn định thì đáng cân nhắc.

#### Bước 6 - Quyết định và hành động

1. Triển khai **B** ngay: tin nhắn tự động cho mọi đơn COD, chỉ gọi nhóm rủi ro (khách mới, đơn lớn, địa chỉ thiếu).
2. Chưa giảm giá trả trước đại trà; thử ưu đãi nhỏ trên một phần khách.
3. Chưa thuê shipper; xem lại khi đơn nội thành vượt 1.100 trong 3 tháng liên tiếp.
4. Theo dõi hàng tuần: tỷ lệ hoàn theo nguồn quảng cáo, phường, hãng.

#### Bài học

Đòn bẩy rẻ nhất nằm ở **tỷ lệ giao thành công**, không nằm ở mặc cả cước. Phải tính tác dụng phụ của ưu đãi trước khi tung ra.

### 3.5. Tổng hợp bài học

| Case | Đòn bẩy | Bài học một câu |
|---|---|---|
| UPS ORION | Km trên mỗi tuyến | Cải thiện nhỏ × quy mô lớn = giá trị lớn |
| Webvan | Công suất/mật độ | Đừng xây trước khi có mật độ |
| Baemin | Kinh tế đơn vị, mạng lưới | Tăng trưởng không chữa được đơn lỗ |
| Mộc An | Tỷ lệ thành công | Đo đúng chi phí một đơn hoàn |

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

```
Tuần 1-2            Tuần 3-6                Tuần 7-10              Tuần 11-13
ĐO HIỆN TRẠNG  -->  GIẢM THẤT BẠI     -->   TỐI ƯU HÃNG/VÙNG  -->  QUYẾT ĐỊNH MÔ HÌNH
- chi phí/đơn       - kiểm tra địa chỉ      - so sánh 2-3 hãng     - tính điểm hòa vốn
  thành công        - nhắn xác nhận         - tách theo vùng       - thử shipper riêng
- tỷ lệ hoàn        - đóng gói gọn          - thỏa thuận SLA         1 vùng (nếu đủ đơn)
  theo nguồn        - A/B ưu đãi trả trước  - đối soát COD         - đặt ngưỡng xem lại
```

### 4.2. Theo quy mô đơn

| Đơn/ngày | Khuyến nghị | Không nên |
|---|---|---|
| < 30 | Dùng 1-2 hãng; chuẩn hóa đóng gói; theo dõi hoàn trên Sheet | Thuê shipper toàn thời gian, mua phần mềm định tuyến |
| 30-150 | Hybrid: shipper riêng vùng lõi nếu đủ dày; phần mềm quản lý đa hãng | Phụ thuộc một hãng |
| > 150 | Đàm phán hợp đồng, SLA; định tuyến tự động; cân nhắc điểm trung chuyển | Mở kho mới khi chưa tính mật độ |

Các ngưỡng là gợi ý thực hành (giả định), phụ thuộc mật độ và giá trị đơn; tính lại điểm hòa vốn theo số của bạn.

### 4.3. Đàm phán với hãng vận chuyển

Mang dữ liệu đến bàn đàm phán: số đơn mỗi tháng, cơ cấu khối lượng, tuyến, tỷ lệ hoàn, giờ lấy hàng. Thương lượng cả **hệ số quy đổi, phí hoàn, lịch đối soát COD, bồi thường mất/hỏng, SLA giờ lấy**, không chỉ cước. Kỹ thuật chuẩn bị phương án thay thế xem [BATNA](../12-negotiation-and-communication/02-batna.md). Phân khúc và chấm điểm nhà cung cấp xem [05. SRM](05-supplier-relationship-management.md).

### 4.4. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách sửa |
|---|---|---|
| Chọn hãng chỉ theo cước thấp nhất | Giao chậm, hoàn cao | So theo chi phí/đơn thành công |
| Chia chi phí cho đơn gửi | Đẹp giả | Chia cho đơn thành công |
| Freeship toàn quốc không ngưỡng | Đơn xa lỗ | Ngưỡng theo vùng và giá trị đơn |
| Thuê shipper khi đơn chưa đều | Trả lương cho thời gian chờ | Tính hòa vốn bằng ngày thấp điểm |
| Hộp to so với hàng | Trả cước theo thể tích | Chuẩn hóa 3-5 cỡ hộp |
| Không đối soát COD | Thất thoát, lệch dòng tiền | Đối soát mỗi kỳ theo mã vận đơn |
| Ép năng suất shipper | Tai nạn, nghỉ việc | Đặt định mức có đệm, đo an toàn |
| Lưu dữ liệu khách tùy tiện | Rủi ro pháp lý | Phân quyền, thu thập tối thiểu |

### 4.5. Trải nghiệm khách tại chặng cuối

Người giao thường là người duy nhất khách gặp mặt. Tối thiểu: báo trước thời gian, mã theo dõi, kênh đổi giờ/địa chỉ, quy tắc đổi trả rõ ràng, phản hồi khiếu nại trong thời hạn công bố. Hàng xuyên biên giới có thêm thủ tục và hoàn quốc tế, xem [Cross-border E-commerce](../15-international-business/08-cross-border-ecommerce.md); kênh và nền tảng xem [E-commerce & Platform Business](../13-technology-and-digital-transformation/04-ecommerce-and-platform-business.md).

---

## V. Tools & Templates

### 5.1. Công cụ (không nêu giá vì thay đổi nhanh; hỏi nhà cung cấp)

| Nhu cầu | Gợi ý | Ghi chú |
|---|---|---|
| Gửi đa hãng, đối soát | Nền tảng kết nối vận chuyển trong phần mềm bán hàng (KiotViet, Sapo, Haravan...) | Kiểm tra hãng được kết nối và phí đối soát |
| Định tuyến miễn phí cho vài điểm | Google Maps (nhiều điểm dừng) | Không tự tối ưu thứ tự toàn bộ |
| Định tuyến tự viết | Google OR-Tools (mã nguồn mở, hỗ trợ VRP có khung giờ) | Cần người biết Python |
| Theo dõi KPI | Google Sheets | Đủ cho dưới ~150 đơn/ngày (ước lượng) |

### 5.2. Template: nhật ký đơn giao (Google Sheets)

```
Mã đơn | Ngày | Phường/xã | Nguồn đơn | COD/Trả trước | Hãng | Khối lượng tính cước
| Cước | Phụ phí | Kết quả (OK/Hoàn) | Số lần giao | Lý do thất bại | Ngày tiền về
```

Lý do thất bại chuẩn hóa: `Không nghe máy`, `Vắng nhà`, `Từ chối - đổi ý`, `Từ chối - sai hàng`, `Sai địa chỉ`, `Giao trễ`, `Khác`.

### 5.3. Công thức Sheets

```
Tỷ lệ hoàn          = COUNTIFS(Kết_quả,"Hoàn") / (COUNTIFS(Kết_quả,"OK")+COUNTIFS(Kết_quả,"Hoàn"))
Chi phí/đơn thành công = (SUM(Cước)+SUM(Phụ_phí)+Chi_phí_hoàn_khác) / COUNTIFS(Kết_quả,"OK")
Khối lượng quy đổi  = D*R*C/5000        (thay hệ số theo hợp đồng)
Điểm hòa vốn shipper = Chi_phí_cố_định_ngày / (Cước_hãng - Chi_phí_biến_đổi_đơn)
```

### 5.4. Template: bảng chọn hãng (trọng số ví dụ)

| Tiêu chí | Trọng số | Hãng A | Hãng B |
|---|---|---|---|
| Chi phí/đơn thành công | 35% | /10 | /10 |
| Tỷ lệ đúng hẹn (đo thử 2 tuần) | 25% | | |
| Tỷ lệ giao thành công | 20% | | |
| Đối soát COD (tốc độ, chính xác) | 10% | | |
| Xử lý khiếu nại, bồi thường | 10% | | |

So hai hãng bằng đơn **chia ngẫu nhiên cùng khu vực, cùng thời gian**; nếu giao hãng A toàn đơn nội thành còn B toàn đơn xa thì so sánh vô nghĩa.

---

## VI. Bài tập thực hành

### Bài 1 - Khối lượng quy đổi
Hộp 40×30×20 cm, cân thực 2 kg, hệ số 5000. Khối lượng tính cước (theo quy tắc làm tròn GHN ở 2.3.2)?

### Bài 2 - Chi phí mỗi đơn
Chi phí cố định một ngày 500.000đ, chạy 40 km với 900đ/km, đi giao 40 đơn, thành công 90%. Chi phí/đơn thành công? Nếu thành công 80% thì sao?

### Bài 3 - Có nên nhắn xác nhận?
Lãi gộp 100.000đ; phí hoàn cộng xử lý và hư hỏng 30.000đ; chi phí xác nhận 2.000đ/đơn. Cần giảm tỷ lệ hoàn ít nhất bao nhiêu?

### Bài 4 - Hòa vốn shipper
Cố định 480.000đ/ngày, biến đổi 1.000đ/đơn, cước hãng 18.000đ. Cần bao nhiêu đơn mỗi ngày?

### Bài 5 - Clarke-Wright
Kho đến A = 5 km, kho đến B = 6 km, A đến B = 3 km. Tiết kiệm khi ghép?

### Bài 6 - Phân tích
Một quán cơm muốn hứa "giao trong 20 phút toàn quận". Nêu 3 câu hỏi cần trả lời trước khi hứa.

### Đáp án

1. Quy đổi 4,8 kg > 2 kg; phần lẻ 0,8 lên 1 → **5 kg**.
2. (500.000 + 36.000) / (40 × 0,9) = 536.000 / 36 ≈ **14.889đ**. Ở 80%: 536.000 / 32 = **16.750đ** (tăng khoảng 12,5%), chưa gồm phí hoàn.
3. 2.000 / (100.000 + 30.000) ≈ **1,54 điểm %**.
4. 480.000 / (18.000 − 1.000) ≈ 28,2 → **29 đơn/ngày**.
5. 5 + 6 − 3 = **8 km**.
6. Gợi ý: (a) Thời gian làm món + chờ tài xế + đi đường ở **giờ cao điểm** (phân vị 90, không phải trung bình) là bao nhiêu? (b) Bán kính nào đạt được cam kết; vùng ngoài đó hứa mức khác? (c) Trễ thì đền gì, chi phí đền kỳ vọng bao nhiêu, và cam kết có khiến shipper chạy ẩu không?

---

## PHỤ LỤC: CHECKLIST GIAO HÀNG CHẶNG CUỐI TỔNG HỢP

### P.1. Đo lường

□ Biết chi phí/đơn **thành công** (gồm hoàn, đóng gói, phí COD)
□ Tỷ lệ hoàn tách theo nguồn đơn, phường, hãng, hình thức thanh toán
□ Phân biệt giao thành công lần đầu và cuối cùng
□ Đối soát COD theo mã vận đơn, biết số ngày tiền về

### P.2. Giảm thất bại

□ Kiểm tra số điện thoại và địa chỉ khi đặt
□ Nhắn trước khi giao; có cách đổi giờ
□ Gọi xác nhận nhóm rủi ro cao
□ Đã tính tác dụng phụ của ưu đãi trả trước
□ Chính sách đồng kiểm, đổi trả công bố rõ

### P.3. Chi phí và mô hình

□ Hộp gọn, đã tính khối lượng quy đổi
□ Cước, phụ phí là bản hiện hành, ghi ngày tra
□ Tính điểm hòa vốn shipper riêng bằng số ngày thấp điểm
□ Có hãng dự phòng
□ Thử mô hình ở một vùng trước khi nhân rộng

### P.4. Tuân thủ và an toàn

□ Dữ liệu người nhận thu thập tối thiểu, phân quyền (cần đối chiếu văn bản hiện hành)
□ Kiểm tra vùng hạn chế xe theo địa phương
□ Định mức giao không ép mất an toàn
□ Kế hoạch ngày mưa, ngập, sale lớn

### P.5. Bảng công thức tổng hợp

| Công thức | Dùng khi |
|---|---|
| $C = \dfrac{C_{ca} + c_{km}L}{n(1-f)}$ | Chi phí một đơn thành công |
| $L \approx k\sqrt{nA}$, $k \approx 0{,}7124$ | Ước lượng quãng đường khi chưa có địa chỉ |
| $d \approx \dfrac{k}{\sqrt{\delta}}RF$ | Ảnh hưởng của mật độ |
| $W = \dfrac{D R C}{5000}$ | Khối lượng quy đổi (hệ số tùy hãng) |
| $E[\pi] = (1-r)m - S - r(F+H+D) - c$ | Giá trị kỳ vọng đơn COD |
| $\Delta r_{\min} = \dfrac{c}{m+F+H+D}$ | Ngưỡng đáng làm một biện pháp |
| $q^{*} = \dfrac{F_{ngày}}{P - c_{bđ}}$ | Hòa vốn shipper riêng |
| $s_{ij} = d_{0i} + d_{0j} - d_{ij}$ | Tiết kiệm khi ghép chuyến |

---

*Tài liệu tham khảo: Dantzig & Ramser (1959), "The Truck Dispatching Problem", Management Science; Beardwood, Halton & Hammersley (1959), "The shortest path through many points"; Clarke & Wright (1964), Operations Research; Daganzo, Logistics Systems Analysis; Capgemini Research Institute, "The Last-Mile Delivery Challenge"; thông cáo INFORMS/UPS về giải Franz Edelman 2016; Wikipedia "Webvan" và Knowledge@Wharton; InPost Group FY2025 press release (số sơ bộ); ghn.vn - bảng giá dịch vụ (tra 12/2026); Bộ Công Thương, Bộ KH&CN qua báo chí (số liệu 2025); Dân trí 22/12/2026 (Quyết định 3273/QĐ-UBND Hà Nội); Người Quan Sát, VnExpress International, VietnamNet (Baemin, 2023). Số liệu gắn "giả định minh họa" do tài liệu tự thiết kế.*
