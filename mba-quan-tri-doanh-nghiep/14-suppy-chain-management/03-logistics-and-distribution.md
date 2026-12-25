# 03. Logistics & Phân phối (Logistics & Distribution) - Đưa đúng hàng đến đúng nơi với tổng chi phí hợp lý

> **Mục tiêu**: Hiểu logistics là bài toán **đánh đổi** giữa cước vận tải, chi phí tồn kho và mức dịch vụ; biết chọn **phương thức vận tải**, tính **cước và trọng lượng quy đổi**, quyết định **FTL hay LTL**, thiết kế **milk run** và **cross-docking**, cân nhắc **3PL/4PL**, tổ chức **kênh phân phối** và **định tuyến**. Dành cho chủ SME Việt Nam; số ví dụ là **giả định minh họa** trừ khi có ghi nguồn.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST LOGISTICS & PHÂN PHỐI TỔNG HỢP](#phụ-lục-checklist-logistics--phân-phối-tổng-hợp)

> **Phân vai trong thư mục** (không lặp, chỉ liên kết): thiết kế mạng lưới và số lượng kho ở [`01-supply-chain-design.md`](./01-supply-chain-design.md); mua hàng và đấu thầu nhà vận tải ở [`02-procurement-and-sourcing.md`](./02-procurement-and-sourcing.md); vận hành bên trong kho ở [`06-warehouse-management.md`](./06-warehouse-management.md); giao chặng cuối, COD, shipper ở [`07-last-mile-delivery.md`](./07-last-mile-delivery.md); phát thải và logistics ngược ở [`08-sustainable-supply-chain.md`](./08-sustainable-supply-chain.md); tồn kho an toàn chuyên sâu ở [`10-inventory-optimization.md`](./10-inventory-optimization.md); rủi ro và phục hồi ở [`11-supply-chain-risk-and-resilience.md`](./11-supply-chain-risk-and-resilience.md); OTIF, perfect order, S&OP ở [`12-performance-measurement-and-sop.md`](./12-performance-measurement-and-sop.md). Nền tảng SCM chung ở [`6-operations-management/03-supply-chain-management.md`](../6-operations-management/03-supply-chain-management.md); cước biển, chuỗi toàn cầu ở [`15-international-business/07-global-supply-chain.md`](../15-international-business/07-global-supply-chain.md); Incoterms ở [`15-international-business/10-incoterms-payment-and-fta.md`](../15-international-business/10-incoterms-payment-and-fta.md).

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà logistics giải quyết

Hàng được làm ra ở một nơi, khách cần ở nơi khác và vào lúc khác. Logistics lấp ba khoảng cách đó:

| Khoảng cách | Công cụ | Chi phí kèm theo | Nếu làm kém |
|---|---|---|---|
| **Không gian** (địa điểm) | Vận tải | Cước, xăng dầu, lương tài xế | Hàng không tới nơi có nhu cầu |
| **Thời gian** | Kho, tồn kho | Vốn bị giam, kho bãi, hư hỏng | Thiếu hàng hoặc ứ đọng |
| **Số lượng & chủng loại** | Gom hàng, tách lô, phối đơn | Công xử lý | Khách nhận sai, nhận lẻ tẻ, cước cao |

**Logistics** là phần của quản trị chuỗi cung ứng lo việc lập kế hoạch, thực hiện và kiểm soát dòng hàng, dịch vụ và thông tin từ điểm xuất phát đến điểm tiêu dùng (cách mô tả tương đương của CSCMP). **Phân phối** nhìn từ phía đầu ra: đưa hàng tới khách qua kênh nào, từ kho nào, tần suất ra sao.

### 1.2. Nguồn gốc: từ quân sự đến quản trị doanh nghiệp

- Từ "logistics" vốn thuộc ngôn ngữ quân sự (tiếp vận: lương thực, đạn dược, quân trang).
- Trong doanh nghiệp, giữa thế kỷ 20 người ta gọi là **phân phối vật chất (physical distribution)**; dần dần gộp cả đầu vào (nguyên liệu) và đầu ra thành "logistics".
- Từ thập niên 1980, khái niệm mở rộng thành **supply chain management**, trong đó logistics là một thành phần (xem [`6-operations-management/03`](../6-operations-management/03-supply-chain-management.md)).

**Vì sao điều này quan trọng?** Trước khi nhìn gộp, mỗi phòng ban tối ưu riêng: phòng mua mua lô lớn để được giảm giá, phòng vận tải chờ đầy xe mới đi, phòng bán hàng hứa giao ngay. Mỗi bên "tối ưu" nhưng cả công ty chịu thiệt. Logistics tích hợp buộc nhìn **tổng chi phí**.

### 1.3. Chi phí logistics Việt Nam: đọc số cho đúng

Tại các diễn đàn và bài báo năm 2026, con số thường nêu là chi phí logistics của Việt Nam khoảng **16-17% GDP**, so với mức bình quân thế giới thường được nói là khoảng 10-12% (nguồn: [CafeBiz, phát biểu tại Diễn đàn Logistics Việt Nam](https://cafebiz.vn/pho-thu-tuong-thuong-truc-pham-gia-tuc-chi-phi-logistics-cua-viet-nam-con-cao-so-voi-the-gioi-176261108062642112.chn); một số trích dẫn khác nêu 16-20%). **Chiến lược phát triển dịch vụ logistics Việt Nam 2025-2035, tầm nhìn 2050** (Quyết định 2229/QĐ-TTg ngày 09/10/2025) đặt mục tiêu giảm tỷ trọng này; báo chí nêu mức hướng tới khoảng 12-15% GDP nhưng mốc thời gian mỗi nơi ghi khác nhau ([Cổng Bộ Công Thương](https://moit.gov.vn/chuyen-muc/chien-luoc-quy-hoach-ke-hoach-phat-trien/chien-luoc-phat-trien-dich-vu-logistics-viet-nam-thoi-ky-2025-2035-tam-nhin-den-2050.html) - cần đối chiếu văn bản gốc).

> ⚠️ **Hiểu lầm thường gặp**: "% GDP" **không** phải "% doanh thu của doanh nghiệp bạn". Phương pháp đo giữa các nước, các tổ chức cũng khác nhau. SME nên tự đo **chi phí logistics / doanh thu** của mình (mục 4.2) thay vì so với con số quốc gia.

### 1.4. Đánh đổi tổng chi phí (Total Cost Trade-off)

Đây là tư tưởng nền của logistics: **giảm một khoản thường làm tăng khoản khác**.

| Quyết định | Được | Mất |
|---|---|---|
| Đi xe lớn, ghép đầy | Cước/kg giảm | Tồn kho tăng, giao thưa hơn |
| Thêm kho vùng | Giao nhanh, cước chặng cuối giảm | Tồn kho an toàn tăng, chi phí cố định tăng |
| Đi đường biển thay đường bộ | Cước giảm | Thời gian dài, tồn hàng đi đường và tồn an toàn tăng |
| Giao thường xuyên, lô nhỏ | Tồn kho điểm bán giảm | Nhiều chuyến, xe chạy non tải |

```
Chi phí
  │ \                              ___--- Tổng chi phí
  │  \\__                    __---
  │      \\___          ___--             . . . Tồn kho + kho bãi
  │           \\___ ___--    . . . . . . .
  │     . . . . .  *  . . .
  │  . .                    - - - - - - - - - - Vận tải (giảm dần)
  └──────────────────┼───────────────────────▶ Kích thước lô / độ thưa giao
                  điểm cực tiểu
```

**Vì sao cần tối ưu tổng?** Nếu thưởng phòng vận tải theo "cước/kg", họ sẽ chờ đầy xe: cước đẹp, nhưng cửa hàng hết hàng và kho phình. Chỉ số phải là **chi phí đến kho (landed cost) + tồn kho + mất doanh số**.

### 1.5. Ba dòng logistics

```
           LOGISTICS ĐẦU VÀO           LOGISTICS ĐẦU RA
 [Nhà cung cấp] ──▶ [Nhà máy/Kho] ──▶ [Kho phân phối] ──▶ [Đại lý/Khách]
        ▲                                                     │
        └────────── LOGISTICS NGƯỢC (đổi trả, bảo hành, ◀─────┘
                     thu gom bao bì, tái chế)
```

Logistics ngược được bàn kỹ ở [`08-sustainable-supply-chain.md`](./08-sustainable-supply-chain.md).

### 1.6. Bảng thuật ngữ và hiểu lầm cần sửa ngay

| Thuật ngữ | Nghĩa |
|---|---|
| FTL (Full Truckload) / LTL (Less Than Truckload) | Thuê trọn xe / hàng lẻ ghép xe |
| Chargeable weight (trọng lượng tính cước) | Số lớn hơn giữa cân thật và cân quy đổi |
| Milk run | Một xe chạy vòng lấy/giao nhiều điểm theo tuyến cố định |
| Cross-docking | Hàng vào bãi rồi đi ngay, hầu như không cất kho |
| 3PL / 4PL | Thuê ngoài vận hành logistics / đơn vị điều phối nhiều 3PL |
| Lead time | Thời gian từ đặt hàng đến nhận hàng |

| Hiểu lầm | Sự thật |
|---|---|
| "Cước rẻ nhất là phương án tốt nhất" | Phải cộng tồn hàng đi đường, tồn an toàn, hư hỏng, trễ hẹn |
| "Cân nặng bao nhiêu trả bấy nhiêu" | Hàng nhẹ cồng kềnh bị tính theo thể tích |
| "Hệ số quy đổi là 5000, hãng nào cũng vậy" | Mỗi hãng, mỗi dịch vụ một hệ số (mục 2.2) |
| "Cross-docking = không cần kho" | Vẫn cần mặt bằng, dock, lịch xe và dữ liệu chính xác |
| "Thuê 3PL thì khỏi quản" | Trách nhiệm với khách vẫn là của bạn (case KFC) |

---

## II. Chi tiết từng thành phần

### 2.1. Phương thức vận tải

#### 2.1.1. So sánh

| Phương thức | Tốc độ | Cước đơn vị | Linh hoạt | Hợp với | Điểm yếu |
|---|---|---|---|---|---|
| Đường bộ | Nhanh, giao tận cửa | Trung bình | Cao nhất | Nội địa, chặng ngắn-trung | Ùn tắc, giới hạn giờ lái, tải trọng |
| Đường sắt | Trung bình | Thấp ở chặng dài | Thấp (cần trung chuyển) | Khối lượng lớn, xa | Phải đưa hàng ra ga |
| Đường biển/thủy | Chậm | Thấp nhất theo tấn-km | Thấp | Hàng nặng, không gấp, liên vùng | Lịch tàu, thời tiết, bốc dỡ |
| Hàng không | Nhanh nhất | Cao nhất | Trung bình | Giá trị cao, mau hỏng, gấp | Giới hạn kích thước, an ninh |
| Đa phương thức | Tùy tổ hợp | Tối ưu chặng | Trung bình | Chặng dài | Thêm điểm chuyển tải, dễ lỗi bàn giao |

**Vì sao đường sắt/thủy rẻ theo tấn-km?** Một đầu kéo hay tàu chở được khối lượng rất lớn với ít nhân công, ma sát lăn/thủy thấp. Đổi lại phải gom/rã hàng hai đầu (chi phí cố định), nên **chỉ lợi khi chặng đủ dài**.

Ví dụ công khai tại Việt Nam: đường sắt khai trương tàu container lạnh Sóng Thần - Đồng Đăng ([Báo Đầu tư](https://baodautu.vn/khai-truong-doan-tau-container-lanh-song-than---dong-dang-d194029.html)). Đây là lựa chọn thay thế đường bộ cho nông sản; cước cụ thể phải xin báo giá.

#### 2.1.2. Chọn phương thức bằng tổng chi phí, không chỉ cước

**Công thức** (chi phí năm, cho phần khác nhau giữa các phương án):

$$TC = n \cdot F + n \cdot \frac{V \cdot i \cdot L}{365} + i \cdot z \sqrt{L\,\sigma_d^2 + \bar d^{\,2}\sigma_L^2}$$

- $n$: số lô/năm; $F$: cước + phí mỗi lô; $V$: giá trị một lô; $i$: chi phí giữ vốn %/năm
- $L$: thời gian vận chuyển (ngày); $\sigma_L$: độ lệch chuẩn thời gian (ngày)
- $\bar d$, $\sigma_d$: cầu trung bình và độ lệch chuẩn (đồng/ngày); $z$: hệ số mức phục vụ

Số hạng 1 là **cước**, số hạng 2 là **vốn nằm trên đường** (hàng đã trả tiền nhưng chưa bán được), số hạng 3 là **tồn kho an toàn** để chịu được cầu và thời gian biến động (giải thích ở [`10-inventory-optimization.md`](./10-inventory-optimization.md)). Tồn chu kỳ không đổi giữa các phương án nếu kích thước lô như nhau nên bỏ qua.

**Ví dụ (giả định minh họa)**: nhà phân phối chuyển hàng Bắc - Nam, mỗi lô $V$ = 2 tỷ đồng, 36 lô/năm, $i$ = 20%, $z$ = 1,65, $\bar d$ = 200 triệu/ngày, $\sigma_d$ = 80 triệu/ngày.

| Phương án | Cước/lô | $L$ / $\sigma_L$ (ngày) | Cước/năm (tr) | Vốn trên đường (tr) | Tồn an toàn (tr giá trị) | Chi phí giữ TAT (tr) | **Tổng (tr/năm)** |
|---|---|---|---|---|---|---|---|
| Đường bộ | 30 tr | 4 / 1,0 | 1.080 | 157,8 | 422,6 | 84,5 | **1.322,3** |
| Đường sắt | 24 tr | 6 / 1,5 | 864 | 236,7 | 591,2 | 118,2 | **1.219,0** |
| Biển nội địa | 18 tr | 9 / 2,5 | 648 | 355,1 | 915,1 | 183,0 | **1.186,1** |
| Hàng không | 150 tr | 1 / 0,3 | 5.400 | 39,5 | 165,0 | 33,0 | **5.472,5** |

**Diễn giải**:
1. Biển rẻ nhất, nhưng chỉ hơn đường sắt khoảng **33 triệu/năm**, dù cước thấp hơn 216 triệu. Phần còn lại bị tồn kho và vốn ăn mất.
2. Đường bộ đắt hơn biển khoảng **136 triệu/năm**, đổi lại nhanh hơn 5 ngày và ổn định hơn. Nếu khách phạt trễ hẹn hoặc hàng mau lỗi mốt, đường bộ có thể đúng hơn.
3. Nếu $i$ cao hơn (vốn vay đắt), phương án chậm càng kém hấp dẫn. **Luôn chạy độ nhạy** với $i$ và $\sigma_L$.

```python
import math
V, i, n = 2e9, 0.20, 36
d, sd, z = 200e6, 80e6, 1.65
modes = {"Duong bo": (30e6, 4, 1.0), "Duong sat": (24e6, 6, 1.5),
         "Bien noi dia": (18e6, 9, 2.5), "Hang khong": (150e6, 1, 0.3)}
for name, (F, L, sL) in modes.items():
    pipe = V * i * L / 365
    ss = z * math.sqrt(L * sd**2 + d**2 * sL**2)
    total = n * F + n * pipe + i * ss
    print(name, round(total / 1e6, 1))
```

### 2.2. Cước và trọng lượng quy đổi

#### 2.2.1. Tại sao có "cân quy đổi"?

Một chiếc xe hay khoang máy bay bị giới hạn **cả tải trọng lẫn thể tích**. Thùng gối bông nhẹ nhưng chiếm chỗ như thùng nặng. Nếu chỉ tính theo cân thật, hãng vận tải lỗ với hàng cồng kềnh. Vì vậy:

$$W_{qđ} = \frac{D \times R \times C \ (\text{cm})}{k}, \qquad W_{tính\ cước} = \max(W_{thực},\ W_{qđ})$$

Hệ số $k$ càng **nhỏ** thì cân quy đổi càng **lớn** (bất lợi cho người gửi).

| $k$ | 1 m³ tương đương | Cân quy đổi kiện 50×40×30 cm | Thường gặp |
|---|---|---|---|
| 3000 | 333 kg | 20 kg | Một số dịch vụ đường bộ |
| 5000 | 200 kg | 12 kg | Chuyển phát nhanh quốc tế, nhiều hãng bưu kiện nội địa |
| 6000 | 167 kg | 10 kg | Hàng không (air cargo) theo quy ước phổ biến |

**Phải kiểm tra bảng giá thật**: bài hướng dẫn của GHN ([cập nhật 05/2026](https://ghn.vn/blogs/thong-tin-giao-hang/cach-tinh-khoi-luong-hang-hoa)) liệt kê hệ số 3000 cho đường bộ nội địa, 6000 cho hàng không nội địa, 5000 cho quốc tế, nhưng phần hỏi đáp của chính bài đó lại nói chia 5000. Các trang bên thứ ba về Viettel Post, GHTK cũng ghi số khác nhau. **Kết luận: không có một hệ số chung; hãy hỏi hãng và ghi hệ số vào hợp đồng.**

Thêm nữa, có hãng so cân **từng kiện**, có hãng so **cả lô**. Chia nhỏ hay gộp kiện vì thế cho kết quả khác nhau.

#### 2.2.2. Cấu trúc một báo giá cước

```
Tổng tiền = Cước cơ bản (theo tuyến, bậc cân)
          + Phụ phí nhiên liệu
          + Phụ phí (vùng xa, bốc xếp, chờ xe, COD, bảo hiểm, hàng nguy hiểm)
          + Thuế GTGT (nếu báo giá chưa gồm)
```

**Phụ phí nhiên liệu** tồn tại vì giá dầu dao động nhanh hơn chu kỳ ký hợp đồng. Một cách viết điều khoản:

$$\Delta = C_{cơ\ bản} \times s_{dầu} \times \frac{P - P_0}{P_0}$$

($s_{dầu}$: tỷ trọng nhiên liệu trong cước; $P_0$: giá dầu gốc hợp đồng; $P$: giá hiện hành.)

*Ví dụ minh họa*: cước cơ bản 12 triệu, $s_{dầu}$ = 35%, $P_0$ = 20.000 đ/lít, $P$ = 22.188 đ/lít thì $\Delta$ = 12.000.000 × 0,35 × 2.188/20.000 = **459.480 đ**. Mức 22.188 đ/lít là giá diesel được báo chí đưa sau kỳ điều hành 17/12/2026 ([VietBao](https://vietbao.vn/gia-xang-dau-dong-loat-giam-e10-con-18044-dong-va-dau-diesel-ve-muc-22188-dong-619308.html)); giá đổi theo từng kỳ, tra lại trên [moit.gov.vn](https://moit.gov.vn). Điều khoản nên **hai chiều**: dầu giảm thì cước giảm.

#### 2.2.3. Cước đường bộ: đừng tin một "giá thị trường"

Bảng giá container TP.HCM - Hà Nội đăng trên mạng năm 2026 chênh nhau rất lớn (từ khoảng hơn 10 triệu đến trên 30 triệu đồng, khác loại container, điểm giao, thời điểm). Đó là bảng quảng cáo của từng đơn vị, không phải số liệu chính thức. Cách làm đúng: gửi **cùng một đề bài** (tuyến, hàng, thời gian, điều kiện) cho ít nhất 3 nhà vận tải và so trên tổng tiền (xem RFQ ở [`02-procurement-and-sourcing.md`](./02-procurement-and-sourcing.md)).

### 2.3. FTL, LTL và bài toán đầy xe

#### 2.3.1. Vì sao chọn lựa này quan trọng?

Xe tải có **chi phí gần như cố định theo chuyến** (tài xế, khấu hao, phí đường, nhiên liệu). Chở 2 tấn hay 8 tấn chênh không nhiều. FTL bán **cả chiếc xe**; LTL bán **một phần xe**, giá/kg cao hơn vì hãng phải gom, phân loại, chuyển tải.

**Điểm hòa vốn**:

$$W^* = \frac{C_{FTL}}{p_{LTL}}$$

*Ví dụ (giả định)*: FTL 12.000.000 đ/chuyến, LTL 3.000 đ/kg → $W^*$ = **4.000 kg**.

| Lô (kg) | LTL (đ) | FTL (đ) | Chọn | FTL quy ra đ/kg |
|---|---|---|---|---|
| 1.500 | 4.500.000 | 12.000.000 | LTL | 8.000 |
| 3.000 | 9.000.000 | 12.000.000 | LTL | 4.000 |
| 4.000 | 12.000.000 | 12.000.000 | Hòa vốn | 3.000 |
| 5.000 | 15.000.000 | 12.000.000 | FTL | 2.400 |
| 8.000 | 24.000.000 | 12.000.000 | FTL | 1.500 |

Ngoài tiền, LTL thường chậm hơn và chuyển tải nhiều lần nên dễ móp méo; FTL có thể khóa niêm phong từ đầu đến cuối.

#### 2.3.2. Kinh tế của xe tự có: tận dụng là tất cả

Xe riêng có **định phí tháng** $F$ (khấu hao, lãi vay, lương, bảo hiểm, đăng kiểm) và **biến phí/km** $v$.

$$\text{Chi phí/km} = \frac{F + v \cdot Q}{Q}$$

*Ví dụ (giả định)*: $F$ = 30 triệu/tháng, $v$ = 9.000 đ/km.

| Quãng đường/tháng | Chi phí/km |
|---|---|
| 2.500 km | 21.000 đ |
| 4.000 km | 16.500 đ |
| 6.000 km | 14.000 đ |

Xe nằm bãi hoặc về rỗng làm chi phí/km tăng mạnh. Ba chỉ số phải theo dõi: **hệ số tải** (kg chở / kg sức chở, hoặc theo thể tích), **tỷ lệ km rỗng**, **số giờ xe lăn bánh**.

#### 2.3.3. Gom hàng (consolidation)

| Kiểu gom | Cách làm | Đổi lại |
|---|---|---|
| Theo thời gian | Gộp đơn 2-3 ngày | Giao chậm hơn |
| Theo địa lý | Gom đơn cùng hướng | Cần dữ liệu địa chỉ sạch |
| Theo nhà cung cấp | Milk run | Lịch cố định, kỷ luật |
| Theo khách | Ngày giao cố định cho từng khu vực | Khách phải đồng ý lịch |
| Chở chiều về | Kết hợp hàng về | Lệch thời gian, lệch loại hàng |

#### 2.3.4. Giờ lái xe: ràng buộc thật khi lập tuyến

Theo Điều 64 Luật Trật tự, an toàn giao thông đường bộ 2024 (hiệu lực 01/01/2025): lái xe ô tô không quá **10 giờ/ngày**, **48 giờ/tuần**, và không quá **4 giờ liên tục**; lái quá 4 giờ liên tục với xe kinh doanh vận tải bị xử phạt theo Nghị định 168/2024/NĐ-CP ([LuatVietnam](https://luatvietnam.vn/tin-van-ban-moi/de-tai-xe-lai-xe-lien-tuc-qua-4h-chu-phuong-tien-bi-phat-den-12-trieu-dong-186-100622-article.html)). Luật và nghị định đang/đã được sửa đổi bổ sung trong 2025-2026, **cần đối chiếu văn bản hiện hành**. Hệ quả thực tế: tuyến dài cần hai tài xế hoặc đổi tài, và thời gian giao phải cộng giờ nghỉ. Đây là thông tin quản trị, không phải tư vấn pháp lý.

### 2.4. Milk run

#### 2.4.1. Tại sao có milk run?

Muốn giao/lấy **lô nhỏ, thường xuyên** (để giảm tồn kho) nhưng không muốn xe chạy non tải. Giải pháp: một xe chạy vòng qua nhiều điểm, giống người giao sữa đi từng nhà và thu lại chai rỗng. Trong hệ thống sản xuất Toyota, ý tưởng vận chuyển lô nhỏ tần suất cao theo vòng (mizusumashi) được ghi nhận từ giữa thập niên 1950 và phát triển thành giao nhiều điểm sau đó (theo tài liệu học thuật trích Toyota; mốc cụ thể nên đối chiếu [trang lịch sử Toyota](https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html)).

```
Trực tiếp: 3 chuyến riêng            Milk run: 1 vòng
      NCC A                                NCC A ──▶ NCC B
     ↗↙                                    ▲            │
 Nhà máy ⇄ NCC B                           │            ▼
     ↘↖                                 Nhà máy ◀──── NCC C
      NCC C
```

#### 2.4.2. Điều kiện để làm được

| Điều kiện | Vì sao |
|---|---|
| Điểm lấy/giao **gần nhau** | Vòng ngắn mới hơn đi riêng |
| Cầu **khá ổn định** | Tuyến cố định không chịu được dao động lớn |
| Lịch và **cửa sổ giờ** được tôn trọng | Trễ một điểm kéo trễ cả vòng |
| Bao bì chuẩn (pallet, sọt) | Xếp/dỡ nhanh, hàng không bị chôn sâu |
| Thứ tự xếp ngược thứ tự dỡ (LIFO) | Không phải bốc dỡ lại giữa đường |

Đơn hàng quá gấp, hàng cần nhiệt độ khác nhau, điểm quá xa: **không nên** ghép.

### 2.5. Cross-docking

#### 2.5.1. Vấn đề và logic

Kho truyền thống: nhận → cất → lưu nhiều ngày → nhặt → xuất. Phần "cất-lưu-nhặt" tốn công và vốn mà không tạo giá trị. Cross-docking chỉ **nhận → phân loại theo điểm đến → xuất**, thường trong khoảng một ngày.

```
 Xe NCC 1 ─┐   Cửa NHẬP        Sàn phân loại        Cửa XUẤT   ┌─ Xe CH A
 Xe NCC 2 ─┼──▶ ▤▤▤▤  ──────▶  theo điểm đến  ──────▶ ▤▤▤▤ ──┼─ Xe CH B
 Xe NCC 3 ─┘                    (không cất kệ)                 └─ Xe CH C
```

**Ví dụ tuyến**: 4 nhà cung cấp, 10 cửa hàng. Giao thẳng cần 4 × 10 = **40** tuyến; qua một điểm chuyển tải cần 4 + 10 = **14** tuyến.

**Ví dụ vốn tồn kho (giả định)**: 1.000 đơn vị, 200.000 đ/đơn vị, vốn 20%/năm. Lưu 10 ngày tốn chi phí vốn ≈ 1.095.890 đ cho mỗi lô; lưu 1 ngày ≈ 109.589 đ. Lợi ích lớn hơn thường đến từ **mặt bằng và công cất-nhặt** được tiết kiệm, và hàng mau hỏng bớt hao.

#### 2.5.2. Các loại và điều kiện

| Loại | Mô tả | Ví dụ hàng |
|---|---|---|
| Pre-distributed | NCC đã đóng theo từng cửa hàng | Hàng bán lẻ có đơn sẵn |
| Post-distributed (consolidation) | Phân bổ tại điểm chuyển tải theo cầu mới nhất | Rau quả, thời trang |
| Gộp đơn (merge-in-transit) | Ghép linh kiện từ nhiều nguồn rồi giao một lần | Máy tính, nội thất |

Cần có: **lịch xe đến chính xác**, **thông báo giao trước (ASN)**, mã vạch trên thùng, đủ cửa dock, khối lượng đủ lớn. Thiếu một điều kiện, hàng nằm sàn và cross-docking thành "kho lộn xộn". Walmart thường được dẫn làm ví dụ kinh điển: Stalk, Evans & Shulman, "Competing on Capabilities", HBR 03-04/1992, mô tả cross-docking như một năng lực cạnh tranh (con số chi tiết trong các tài liệu thứ cấp không thống nhất, nên đọc bài gốc). Cách triển khai bên trong kho ở [`06-warehouse-management.md`](./06-warehouse-management.md).

### 2.6. Thuê ngoài logistics: 1PL → 4PL

| Cấp | Ai làm | Bạn giữ gì |
|---|---|---|
| 1PL | Tự vận chuyển, tự kho | Tất cả |
| 2PL | Thuê phương tiện (hãng xe, hãng tàu) | Điều hành, kho |
| 3PL | Thuê trọn mảng: kho, đóng gói, giao, công nghệ | Chiến lược, khách hàng, KPI |
| 4PL | Một đơn vị điều phối nhiều 3PL, thiết kế chuỗi | Mục tiêu, giám sát |

Thuật ngữ "4PL" gắn với Andersen Consulting (nay là Accenture): hãng nộp đơn nhãn hiệu "Fourth Party Logistics" tháng 04/1996 ([hồ sơ nhãn hiệu](https://trademark.justia.com/owners/andersen-worldwide-societe-cooperative-696090); [bối cảnh ngành](https://www.supplychainbrain.com/articles/2147-just-what-is-a-4pl-anyway)). Về sau nghĩa bị dùng rất lỏng: khi ai đó tự xưng 4PL, hãy hỏi cụ thể họ làm gì.

#### 2.6.1. Khi nào nên thuê?

**Lý do thuê**: chuyển định phí thành biến phí, tận dụng mạng lưới và công nghệ có sẵn, co giãn theo mùa. **Rủi ro**: phụ thuộc, khó đổi, mất dữ liệu khách, chất lượng ngoài tầm tay, điểm hỏng đơn lẻ.

**Điểm hòa vốn tự làm vs thuê** ($F$ định phí, $v$ biến phí tự làm, $p$ giá 3PL):

$$Q^* = \frac{F}{p - v}$$

*Ví dụ (giả định)*: $F$ = 180 triệu/tháng, $v$ = 1,4 triệu/chuyến, $p$ = 2,3 triệu/chuyến → $Q^*$ = **200 chuyến/tháng**.

| Chuyến/tháng | Tự làm (tr) | 3PL (tr) | Lợi thế |
|---|---|---|---|
| 120 | 348 | 276 | 3PL |
| 200 | 460 | 460 | Hòa |
| 300 | 600 | 690 | Tự làm |

Công thức giả định chất lượng như nhau và không tính vốn đầu tư ban đầu; phải cộng thêm chi phí chuyển đổi và rủi ro.

#### 2.6.2. Điều khoản tối thiểu trong hợp đồng 3PL

- SLA đo được: tỷ lệ giao đúng hẹn, giao đủ, hư hỏng, thời gian phản hồi sự cố.
- Cách đo, nguồn dữ liệu, thưởng/phạt.
- Quyền sở hữu và truy cập dữ liệu, bàn giao khi chấm dứt.
- Phương án dự phòng (kho/tuyến thay thế), lộ trình chuyển đổi **theo từng phần**.
- Bảo hiểm, bồi thường hư hỏng, bất khả kháng.

Ở Việt Nam, hoạt động dịch vụ logistics vẫn được điều chỉnh bởi Nghị định 163/2017/NĐ-CP; Bộ Công Thương đang rà soát để thay thế trong giai đoạn 2025-2027 và đến các bài viết cuối 2026 vẫn ở mức đề xuất ([Cổng Bộ Công Thương](https://moit.gov.vn/tin-tuc/ra-soat-nghi-dinh-163-mo-duong-cho-logistics-phat-trien-hien-dai.html); cần đối chiếu văn bản hiện hành).

### 2.7. Kênh phân phối

#### 2.7.1. Vì sao cần trung gian?

Trung gian làm giúp nhà sản xuất: chia nhỏ lô, gom nhiều chủng loại, ở gần khách, ứng vốn (mua đứt), chịu rủi ro tồn. Đổi lại họ lấy **biên lợi nhuận**. Cắt trung gian không làm chức năng biến mất: **bạn phải tự làm và tự trả**.

```
Kênh 0 cấp: Sản xuất ──────────────────────────────▶ Khách
Kênh 1 cấp: Sản xuất ──▶ Bán lẻ ───────────────────▶ Khách
Kênh 2 cấp: Sản xuất ──▶ Bán sỉ ──▶ Bán lẻ ────────▶ Khách
Kênh sàn TMĐT: Sản xuất ──▶ Sàn (+ đơn vị giao) ───▶ Khách
```

| Chiến lược độ phủ | Mô tả | Hợp với |
|---|---|---|
| Đại trà (intensive) | Càng nhiều điểm càng tốt | Đồ uống, bánh kẹo |
| Chọn lọc (selective) | Một số đại lý đủ chuẩn | Điện máy, mỹ phẩm |
| Độc quyền (exclusive) | Một đại lý mỗi khu vực | Ô tô, hàng cao cấp |

#### 2.7.2. So kênh bằng lãi đóng góp (giả định)

Giá bán lẻ 100.000 đ, giá vốn 45.000 đ.

| Kênh | Thu về | Chi phí kênh/đơn | Lãi đóng góp/đơn |
|---|---|---|---|
| Đại lý (chiết khấu 30%) | 70.000 | 4.000 (giao sỉ) | 70.000 − 45.000 − 4.000 = **21.000** |
| Tự bán online (phí sàn + QC + giao 28%) | 100.000 | 28.000 | 100.000 − 45.000 − 28.000 = **27.000** |

Online lãi mỗi đơn cao hơn 6.000 đ nhưng cần vốn tồn, nhân sự đóng gói, rủi ro hoàn hàng; đại lý cho khối lượng ổn định. Phí sàn, quảng cáo thay đổi thường xuyên, hãy thay bằng số của bạn.

**Xung đột kênh** (online bán rẻ hơn đại lý) làm đại lý ngừng đẩy hàng. Cách giảm: phân dòng sản phẩm theo kênh, chính sách giá bán tối thiểu cần **đối chiếu pháp luật cạnh tranh**, chia hoa hồng đơn online theo khu vực đại lý. Xem thêm [`13-technology-and-digital-transformation/04-ecommerce-and-platform-business.md`](../13-technology-and-digital-transformation/04-ecommerce-and-platform-business.md) và [`2-marketing-management/02-marketing-mix-4p-7p.md`](../2-marketing-management/02-marketing-mix-4p-7p.md).

### 2.8. Định tuyến (Vehicle Routing)

#### 2.8.1. Vì sao khó?

Một xe đi 10 điểm có 10! = 3.628.800 thứ tự; thêm nhiều xe, sức chở, giờ nhận hàng thì không thể thử hết. Bài toán **VRP** được Dantzig & Ramser nêu năm 1959 ("The Truck Dispatching Problem", *Management Science*). **Clarke & Wright (1964)**, *Operations Research* 12(4), đưa ra **thuật toán tiết kiệm (savings)** đơn giản, đến nay vẫn là điểm khởi đầu tốt ([thông tin xuất bản](https://econpapers.repec.org/RePEc:inm:oropre:v:12:y:1964:i:4:p:568-581)).

**Logic**: ban đầu mỗi điểm một chuyến riêng (kho → điểm → kho). Nếu nối điểm $i$ và $j$ vào cùng chuyến, tiết kiệm được:

$$s_{ij} = d_{0i} + d_{0j} - d_{ij}$$

Sắp xếp $s_{ij}$ giảm dần, ghép lần lượt nếu không vượt tải và hai điểm đang ở **đầu mút** tuyến.

#### 2.8.2. Ví dụ chạy được

Kho tại (0,0); 6 điểm giao (tọa độ km, nhu cầu kg); xe 1.000 kg.

| Điểm | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Tọa độ | (10,0) | (12,4) | (2,11) | (−3,10) | (−9,−2) | (−7,−6) |
| Nhu cầu (kg) | 300 | 400 | 350 | 250 | 500 | 200 |

```python
import math, itertools
P = {0:(0,0),'A':(10,0),'B':(12,4),'C':(2,11),'D':(-3,10),'E':(-9,-2),'F':(-7,-6)}
q = {'A':300,'B':400,'C':350,'D':250,'E':500,'F':200}
CAP = 1000
d = lambda a, b: math.dist(P[a], P[b])
S = sorted(((d(0,a)+d(0,b)-d(a,b), a, b)
            for a, b in itertools.combinations(q, 2)), reverse=True)
routes = [[k] for k in q]
find = lambda x: next(r for r in routes if x in r)
for s, a, b in S:
    ra, rb = find(a), find(b)
    if ra is rb or s <= 0 or sum(q[x] for x in ra + rb) > CAP:
        continue
    if a not in (ra[0], ra[-1]) or b not in (rb[0], rb[-1]):
        continue
    if ra[0] == a: ra.reverse()
    if rb[-1] == b: rb.reverse()
    ra.extend(rb); routes.remove(rb)
L = lambda r: d(0,r[0]) + sum(d(x,y) for x,y in zip(r,r[1:])) + d(r[-1],0)
print(routes, round(sum(map(L, routes)), 2), round(sum(2*d(0,k) for k in q), 2))
```

**Kết quả**: ba tuyến **A-B (700 kg)**, **C-D (600 kg)**, **E-F (700 kg)**, tổng **76,75 km** so với **125,42 km** nếu mỗi điểm một chuyến: giảm khoảng **38,8%**.

**Giới hạn**: (1) đây là phương pháp kinh nghiệm (heuristic), không bảo đảm tối ưu; (2) khoảng cách đường chim bay khác đường thật; (3) chưa có giờ nhận hàng, giờ cấm tải, tắc đường, giờ lái. Khi đủ lớn, dùng [Google OR-Tools](https://developers.google.com/optimization/routing) (mã nguồn mở) hoặc phần mềm TMS. VRP chặng cuối ở [`07-last-mile-delivery.md`](./07-last-mile-delivery.md).

### 2.9. KPI logistics

| KPI | Công thức | Cảnh báo khi dùng |
|---|---|---|
| Chi phí logistics / doanh thu | (vận tải + kho + đóng gói + quản lý + vốn tồn kho) / doanh thu | Phải thống nhất khoản nào được tính |
| Cước / tấn-km | Cước / (tấn × km) | Đừng so hàng khác loại |
| Hệ số tải | Kg (hoặc m³) thực chở / sức chở | Cả chiều về |
| Tỷ lệ km rỗng | Km rỗng / tổng km | |
| Giao đúng hẹn và đủ (OTIF) | Đơn đúng hẹn **và** đủ / tổng đơn | Định nghĩa cửa sổ giờ trước |
| Tỷ lệ hư hỏng | Giá trị hỏng / giá trị giao | |

Định nghĩa chi tiết OTIF, perfect order, cash-to-cash ở [`12-performance-measurement-and-sop.md`](./12-performance-measurement-and-sop.md).

---

## III. Case Studies thực tế

> **Quy ước nguồn**: "dữ liệu công khai" là số đã tra kèm nguồn (đa số là nguồn báo chí/bên liên quan); phần "minh họa" là số tự đặt để tập phân tích, không phải số của doanh nghiệp.

### 3.1. Case study thành công: UPS và hệ thống định tuyến ORION

#### Bối cảnh

UPS giao bưu kiện với hàng chục nghìn tuyến mỗi ngày. Mỗi tài xế có hàng trăm điểm dừng tiềm năng, thứ tự đi quyết định quãng đường, giờ làm và nhiên liệu. UPS phát triển **ORION** (On-Road Integrated Optimization and Navigation) và được INFORMS trao giải Franz Edelman 2016 ([INFORMS](https://www.informs.org/News-Room/INFORMS-Releases/Awards-Releases/INFORMS-R-Awards-UPS-its-2016-Edelman-Prize-The-leading-award-in-Analytics-and-Operations-Research); [bài trên Interfaces](https://pubsonline.informs.org/doi/abs/10.1287/inte.2016.0875)).

#### Số liệu công khai

- Khi triển khai đầy đủ tới khoảng **55.000 tài xế**: ước tính giảm **100 triệu dặm** lái/năm và **10 triệu gallon** nhiên liệu/năm (ước tính của UPS và INFORMS, không phải kiểm toán độc lập).
- Tiết kiệm và chi phí tránh được được nêu khoảng 300-400 triệu USD/năm; đến cuối 2015 đã đạt hơn 320 triệu USD lũy kế.

#### Phân tích từng bước

**Bước 1 - Quy đổi về một tài xế**: 100.000.000 / 55.000 ≈ **1.818 dặm/tài xế/năm**.

**Bước 2 - Quy đổi về một ngày** (minh họa 260 ngày làm việc): 1.818 / 260 ≈ **7 dặm/ngày** (≈ 11 km). Khớp với mức 6-8 dặm mỗi tuyến được báo cáo.

**Bước 3 - Nhiên liệu**: 100 triệu dặm / 10 triệu gallon = **10 dặm/gallon**, hợp lý với xe giao hàng.

**Bước 4 - Vì sao khoảng "nhỏ" tạo số lớn?** Cải thiện vài km mỗi xe tưởng không đáng, nhưng nhân với hàng chục nghìn xe, hằng ngày, nhiều năm thì thành hàng trăm triệu USD. Ngược lại, SME với 3 xe giảm 11 km/ngày chỉ được vài triệu đến chục triệu đồng mỗi năm: phần mềm đắt có thể **không đáng**.

#### Diễn giải

Thành công không chỉ nhờ thuật toán: dữ liệu địa chỉ và quy tắc thực địa (giờ nhận, vị trí đỗ, hạn chế rẽ), thiết bị trên xe và thay đổi thói quen tài xế đều cần thiết. Định tuyến tối ưu trên giấy mà tài xế không tin dùng thì không có lợi ích.

#### Bài học và hành động

1. Đo **quãng đường thật** hiện tại (GPS) trước khi mua phần mềm.
2. Ước tính lợi ích theo công thức: km tiết kiệm × chi phí biến đổi/km × số xe × số ngày, so với phí phần mềm.
3. Cho tài xế góp ý tuyến; thử trên 1-2 tuyến rồi mở rộng.

### 3.2. Case study thất bại: KFC Anh đổi nhà vận tải (02/2018)

#### Bối cảnh

Tháng 02/2018, KFC tại Anh chuyển hợp đồng phân phối từ Bidvest Logistics sang liên danh DHL và Quick Service Logistics, chuyển sang **phục vụ từ một kho ở Rugby**, trong khi hệ thống cũ dùng nhiều điểm (công đoàn GMB nói là sáu kho - bên có lợi ích trong tranh cãi; báo chí khác nói năm điểm vùng). Ngay sau khi chuyển, nhiều nhà hàng không nhận được gà.

#### Số liệu công khai

| Mốc | Thông tin |
|---|---|
| 14/02/2018 | DHL bắt đầu làm đối tác; vấn đề xuất hiện ngay |
| Cao điểm | Hơn **560/900** nhà hàng phải đóng cửa do giao gà thiếu/trễ (báo chí) |
| 08/03/2018 | KFC chuyển tối đa **350** nhà hàng phía bắc về lại Bidvest (từ 26/03) |
| Phản hồi | DHL nói tiếp tục cam kết phục vụ khoảng 550 nhà hàng còn lại |

Nguồn: [Food Manufacture 08/03/2018](https://foodmanufacture.co.uk/Article/2018/03/08/Fast-food-chain-returns-to-old-distribution-partner-for-northern-deliveries), [Logistics Manager](https://www.logisticsmanager.com/kfc-returns-bidvest/), [Fox News](https://www.foxnews.com/food-drink/kfc-returns-to-previous-supplier-after-widespread-chicken-shortages), [PressReader - Sunday Times SA](https://www.pressreader.com/south-africa/sunday-times-1107/20180311/282673277838565). Tổng số nhà hàng được các nguồn nêu 850-900. Một số bài nêu thêm sự cố giao thông gần kho ngay đầu đợt chuyển đổi; chi tiết này chúng tôi chưa kiểm chứng bằng nguồn chính thức.

#### Phân tích từng bước

**Bước 1 - Quy mô ảnh hưởng**: 560/900 ≈ **62%** mạng lưới đóng cửa ở thời điểm cao nhất.

**Bước 2 - Quyết định sửa sai**: 350/900 ≈ **39%** được trả về nhà cung cấp cũ, còn 550/900 ≈ **61%** ở lại: không phải hủy toàn bộ mà chia mạng lưới, giảm phụ thuộc một đầu mối.

**Bước 3 - Cấu trúc rủi ro**: nhiều kho vùng → sự cố một nơi chỉ ảnh hưởng một phần. Một kho → mọi sự cố (hệ thống, đường vào, nhân sự) lan ra toàn mạng. Gà tươi **không trữ lâu được** nên không có đệm.

**Bước 4 - Thời điểm chuyển đổi**: chuyển cả mạng cùng lúc ("big bang") khiến không còn đường lùi. Cách an toàn hơn: chuyển theo vùng, chạy song song.

#### Diễn giải

Lợi ích tập trung hóa (ít kho, ít tồn kho, giá rẻ) là thật; vấn đề là **rủi ro chuyển đổi và điểm hỏng đơn** không được đệm. Đây không phải kết luận rằng 3PL hay tập trung hóa là sai, cũng không quy kết lỗi cho một bên cụ thể.

#### Bài học và hành động

1. Đổi nhà vận tải/kho: chuyển **từng phần**, có tiêu chí dừng và đường lùi.
2. Chạy thử khối lượng đỉnh trước ngày cắt chuyển.
3. Ghi vào hợp đồng phương án dự phòng; giữ quan hệ với nhà vận tải thứ hai (xem [`11-supply-chain-risk-and-resilience.md`](./11-supply-chain-risk-and-resilience.md)).

### 3.3. Case study Việt Nam (công khai): ùn tắc cửa khẩu Lạng Sơn cuối 2021

#### Bối cảnh

Cuối 2021, do các biện pháp kiểm soát COVID-19 phía Trung Quốc, nhiều cửa khẩu hạn chế hoặc tạm dừng thông quan. Nông sản (thanh long, mít, dưa hấu, chuối, xoài) chở bằng đường bộ, nhiều xe container lạnh, ùn lại tại Lạng Sơn.

#### Số liệu công khai

| Ngày | Số xe tồn (3 cửa khẩu Hữu Nghị, Tân Thanh, Chi Ma) | Nguồn |
|---|---|---|
| 17/12/2021 | **4.758** (Hữu Nghị 1.354; Tân Thanh 2.739; Chi Ma 665) | [Dân Trí 18/12](https://dantri.com.vn/kinh-doanh/vu-gan-5000-container-tac-o-cua-khau-pho-thu-tuong-chi-dao-nong-20211218171409767.htm) |
| 26/12 | Hơn 5.000 | [SGGP 31/12](https://www.sggp.org.vn/hang-ngan-xe-nong-san-trai-cay-quay-lai-thi-truong-noi-dia-post622562.html) |
| 30/12 | **2.971**; nhiều xe quay về tiêu thụ nội địa | SGGP 31/12 |

Theo SGGP, ngày 30/12 chỉ có 81 xe được thông quan và Trung Quốc tạm dừng nhập thanh long qua khu vực này từ 29/12 đến 26/01. Số xe giảm chủ yếu do **quay đầu**, không phải do thông quan nhanh.

#### Phân tích từng bước

**Bước 1 - Định luật hàng đợi**: thời gian xử lý lượng tồn ≈ số xe tồn / năng lực thông quan mỗi ngày (bỏ qua xe mới đến).

**Bước 2 - Độ nhạy với năng lực (minh họa)**:

| Năng lực giả định | Thời gian xử lý 4.758 xe |
|---|---|
| 150 xe/ngày | 31,7 ngày |
| 300 xe/ngày | 15,9 ngày |
| 500 xe/ngày | 9,5 ngày |

Nếu xe mới vẫn đến bằng hoặc hơn năng lực, hàng đợi **không bao giờ giảm**. Vì thế biện pháp đầu tiên là **hãm dòng vào** (điều tiết từ nơi xuất phát), không chỉ tăng thông quan.

**Bước 3 - Chi phí chờ (giả định minh họa)**: nếu chờ tốn 2 triệu đ/xe/ngày (phí bãi, chạy máy lạnh, tài xế), chờ 10 ngày là **20 triệu đ/xe**; 500 container lạnh chờ 10 ngày là **10 tỷ đồng**, chưa tính hàng hỏng.

#### Diễn giải

Rủi ro nằm ở **một phương thức, một hướng cửa khẩu, một thị trường** với hàng không chịu được chờ. Đường sắt, đường biển, chế biến/cấp đông, đa dạng thị trường và đăng ký lịch giao là các hướng giảm phụ thuộc; mỗi hướng có chi phí và điều kiện kiểm dịch riêng. Đây không phải lỗi của một doanh nghiệp: phần lớn nguyên nhân là chính sách kiểm soát dịch bên kia biên giới.

#### Bài học và hành động

1. Theo dõi tình trạng điểm nghẽn **trước khi xe lăn bánh**; đặt ngưỡng dừng xuất hàng.
2. Có kế hoạch B (tiêu thụ nội địa, kho lạnh, chế biến) tính sẵn giá.
3. Ghi trong hợp đồng bán: ai chịu chi phí lưu bãi, quay đầu (Incoterms và điều khoản bất khả kháng).

### 3.4. Case study SME Việt Nam: công ty đồ gia dụng An Phát *(giả định minh họa)*

#### Bối cảnh

An Phát (tên giả) ở Bình Dương, giao đồ nhựa gia dụng cho 40 đại lý trong bán kính khoảng 40 km, đồng thời bán online khoảng 1.500 kiện/tháng. Hiện trạng: thuê xe 2,5 tấn, mỗi đại lý khi đặt hàng là điều xe, **6 chuyến/ngày, 60 km/chuyến**, 9.000 kg/ngày, 26 ngày/tháng. Chủ doanh nghiệp than cước "ăn hết lãi".

#### Bước 1 - Chẩn đoán

- Hệ số tải: 9.000 / (6 × 2.500) = **60%**.
- Phí mỗi chuyến: 450.000 đ cố định + 60 km × 9.000 đ = 990.000 đ.
- Chi phí ngày: 6 × 990.000 = **5.940.000 đ**; tháng **154,44 triệu**; 360 km/ngày.

#### Bước 2 - Phương án milk run

Chia 40 đại lý thành 3 vòng theo hướng, giao cố định 2-3 ngày/tuần mỗi đại lý, dùng xe 3,5 tấn: 3 vòng, 85 km/vòng, cố định 650.000 đ, biến phí 10.500 đ/km, thêm 120.000 đ/vòng phụ cấp bốc dỡ nhiều điểm.

Mỗi vòng: 650.000 + 85 × 10.500 + 120.000 = 1.662.500 đ.

| Chỉ số | Hiện tại | Milk run |
|---|---|---|
| Chuyến/ngày | 6 | 3 |
| Km/ngày | 360 | 255 |
| Hệ số tải | 60% | 86% |
| Chi phí/ngày | 5,94 tr | 4,99 tr |
| Chi phí/tháng | 154,44 tr | 129,68 tr |

**Tiết kiệm**: 24,77 triệu/tháng (≈ **297 triệu/năm**, giảm khoảng 16%). Nếu pilot (khảo sát, sắp lịch, phần mềm, tập huấn) tốn 45 triệu, hoàn vốn sau khoảng **1,8 tháng**.

#### Bước 3 - Điều kiện đi kèm

- Đại lý phải chấp nhận lịch cố định (đổi từ "đặt là giao" sang "đặt trước giờ chốt").
- Tồn kho đại lý có thể tăng nhẹ vì giao thưa hơn; cần hỏi và đo.
- Giờ lái và giờ cấm tải nội đô (quy định địa phương) phải được đưa vào lịch.

#### Bước 4 - Kiện online: thùng to hơn hàng

Thùng hiện tại 45×35×30 cm, hàng thật 4 kg. Cân quy đổi ($k$ = 5000) = **9,45 kg**, tính cước theo 9,45. Đổi thùng 40×30×25 cm (vẫn vừa hàng, đã thử rơi): quy đổi 6,0 kg.

Giả định biểu cước: 30.000 đ cho 2 kg đầu + 6.000 đ/kg tiếp (không làm tròn bậc):

| | Thùng cũ | Thùng mới |
|---|---|---|
| Cân tính cước | 9,45 kg | 6,0 kg |
| Cước/kiện | 74.700 đ | 54.000 đ |

Tiết kiệm 20.700 đ/kiện; trừ chi phí thùng mới thêm 500 đ/kiện; 1.500 kiện/tháng → **30,3 triệu/tháng** (≈ 364 triệu/năm). *Việc này rẻ và nhanh hơn đổi tuyến*, nên làm trước.

#### Bước 5 - Có nên thuê 3PL?

Ba báo giá 3PL được chấm theo trọng số (thang 1-5):

| Tiêu chí | Trọng số | A (rẻ nhất) | B | C |
|---|---|---|---|---|
| Giá | 30% | 5 | 3 | 4 |
| SLA giao đúng hẹn | 25% | 3 | 5 | 4 |
| Công nghệ/truy vết | 15% | 3 | 4 | 3 |
| Năng lực mùa cao điểm | 15% | 3 | 4 | 2 |
| Dự phòng, bồi thường | 15% | 2 | 4 | 4 |
| **Điểm** | | **3,45** | **3,95** | **3,55** |

**Độ nhạy**: nếu giảm trọng số giá còn 20% và nâng SLA lên 35%, điểm là A 3,25 / B 4,15 / C 3,55: **B vẫn dẫn** nên kết luận khá vững. Chủ doanh nghiệp chọn **thử B cho kiện online 3 tháng**, giữ đội xe thuê cho đại lý.

#### Ý nghĩa và bài học

- Thứ tự ưu tiên: **bao bì → lịch giao → nhà vận tải → mua phần mềm**.
- Mọi số ở đây là giả định; cần thay bằng dữ liệu thật của 4-8 tuần đo.
- Rủi ro còn lại: đại lý không chịu lịch; dữ liệu địa chỉ sai; giá dầu tăng (đưa điều khoản phụ phí hai chiều).

### 3.5. Bảng tổng hợp bài học

| Case | Đòn bẩy | Bài học chính |
|---|---|---|
| UPS ORION | Định tuyến ở quy mô lớn | Cải thiện nhỏ × quy mô lớn; SME phải tính trước khi mua |
| KFC 2018 | Đổi 3PL, tập trung một kho | Chuyển đổi từng phần, có đường lùi |
| Lạng Sơn 2021 | Một phương thức/thị trường | Hàng mau hỏng cần kế hoạch B trước khi xuất |
| An Phát (minh họa) | Milk run, bao bì, 3PL | Đo trước, làm việc rẻ trước |

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

```
Tuần 1-2  │ ĐO: chi phí theo khoản, chuyến, km, hệ số tải, đúng hẹn
Tuần 3-4  │ PHÂN LOẠI: tuyến/khách/SKU nào chiếm phần lớn chi phí (Pareto)
Tuần 5-6  │ VIỆC RẺ: thùng vừa hàng, gom đơn, giờ chốt đơn, đổi bậc cân
Tuần 7-9  │ THỬ: 1 vòng milk run hoặc 1 3PL cho 1 khu vực, có nhóm đối chứng
Tuần 10-12│ SO SÁNH, CHUẨN HÓA: SLA, hợp đồng, dashboard, phương án dự phòng
```

### 4.2. Đo chi phí logistics của chính bạn

| Khoản | Gồm | Thường bị quên |
|---|---|---|
| Vận tải | Cước thuê, xe riêng (đủ khấu hao) | Đi giao gấp, xe máy nhân viên |
| Kho | Thuê, điện, nhân công | Mặt bằng nhà chủ dùng "miễn phí" |
| Đóng gói | Thùng, băng keo, công | |
| Vốn tồn kho | Tồn bình quân × lãi vay | Hay bị bỏ hoàn toàn |
| Lỗi | Hỏng, mất, hoàn, giao lại, phạt | |

Chi phí logistics/doanh thu = tổng 5 khoản / doanh thu. So **với chính mình** theo tháng; so ngành chỉ khi cùng định nghĩa.

### 4.3. Chọn mức độ phù hợp

| Giai đoạn | Nên làm | Chưa nên |
|---|---|---|
| Ít đơn (dưới vài chục/ngày) | Hãng chuyển phát, sổ Excel, thùng chuẩn | Xe riêng, WMS đắt tiền |
| Đơn tăng, nhiều đại lý | Lịch giao cố định, milk run, so 3 báo giá | Định tuyến thủ công quá 30 điểm/ngày |
| Đa tỉnh, nhiều kho | 3PL, TMS, cross-dock, SLA | Một nhà vận tải duy nhất không dự phòng |

### 4.4. Đàm phán với nhà vận tải

Gửi RFQ cùng mẫu; so tổng tiền kể cả phụ phí; ghi hệ số quy đổi, cách làm tròn bậc cân, công thức phụ phí dầu hai chiều, thời hạn khiếu nại và mức bồi thường. Kỹ năng đàm phán: [`12-negotiation-and-communication/02-batna.md`](../12-negotiation-and-communication/02-batna.md) (phương án thay thế cho bạn lực đàm phán). Thanh toán cước ảnh hưởng vốn lưu động: [`3-financial-management/06-working-capital-management.md`](../3-financial-management/06-working-capital-management.md).

### 4.5. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Chọn hãng rẻ nhất theo cân thật | Hóa đơn bất ngờ do cân quy đổi | Tính $\max$ trước khi chọn thùng |
| Chờ đầy xe mới giao | Khách hết hàng | Đặt lịch và tải tối thiểu cân bằng |
| Mua xe vì "thuê đắt" mà không tính tận dụng | Định phí đè | Tính $Q^*$ và km/tháng |
| Chuyển 3PL một đêm | Đứt chuỗi | Chuyển từng phần |
| Không đo đúng hẹn | Không biết lỗi ở đâu | Ghi giờ hẹn và giờ đến mỗi đơn |
| Bỏ qua chiều về | Trả tiền cho xe rỗng | Tìm hàng chiều về, hàng thu hồi |

---

## V. Tools & Templates

### 5.1. Công cụ (giá thay đổi nhanh, kiểm tra lại trước khi mua)

| Nhu cầu | Công cụ | Ghi chú chi phí |
|---|---|---|
| Đo, mô phỏng | Excel / Google Sheets + Solver | Có sẵn |
| Định tuyến | Google OR-Tools (mã nguồn mở) | Miễn phí bản quyền; cần người lập trình |
| Bản đồ, khoảng cách | Google Maps Platform, OpenStreetMap/OSRM | Google tính theo lượt gọi; xem bảng giá chính thức |
| Gửi bưu kiện, so hãng | Cổng của GHN, Viettel Post, GHTK, hoặc nền tảng tổng hợp | Theo biểu cước từng hãng |
| TMS/WMS | Phần mềm trong nước và quốc tế | Xin báo giá; yêu cầu dùng thử trên dữ liệu thật |

### 5.2. Template so sánh báo giá cước

| Hãng | Tuyến | Cước cơ bản | Phụ phí dầu | Phụ phí khác | Hệ số $k$ | Bậc làm tròn | Thời gian cam kết | Bồi thường | Tổng |
|---|---|---|---|---|---|---|---|---|---|
| A | | | | | | | | | |
| B | | | | | | | | | |
| C | | | | | | | | | |

### 5.3. Template tính cân tính cước (Sheets)

```
A: Dài (cm)  B: Rộng  C: Cao  D: Cân thật (kg)  E: k
F (quy đổi)     = A2*B2*C2/E2
G (tính cước)   = MAX(D2, F2)
H (tỷ lệ rỗng)  = IF(F2>D2, 1-D2/F2, 0)
```

H cao (ví dụ trên 30%) là dấu hiệu nên thu nhỏ thùng.

### 5.4. Sổ chuyến xe hằng ngày

| Ngày | Xe | Tuyến | Km đi/về rỗng | Kg/m³ chở | Sức chở | Giờ hẹn | Giờ đến | Đủ hàng? | Sự cố |
|---|---|---|---|---|---|---|---|---|---|

### 5.5. Cây quyết định nhanh

```
Lô ≥ điểm hòa vốn W*? ── Có ─▶ FTL
        │ Không
        ▼
Nhiều điểm gần nhau, cầu ổn định? ── Có ─▶ Milk run
        │ Không
        ▼
Nhiều NCC → nhiều điểm, có lịch và mã vạch? ── Có ─▶ Cross-dock
        │ Không
        ▼
Hàng lẻ, khách rải rác ─▶ LTL / chuyển phát / 3PL
```

---

## VI. Bài tập thực hành

**Bài 1 - Cân quy đổi.** Thùng 60×45×40 cm, nặng 9 kg. Tính cân tính cước với $k$ = 6000 và $k$ = 5000.

**Bài 2 - FTL/LTL.** FTL 9.000.000 đ, LTL 2.500 đ/kg. Điểm hòa vốn? Lô 2.800 kg chọn gì?

**Bài 3 - Tự làm hay thuê.** Định phí 90 triệu/tháng, biến phí 1,3 triệu/chuyến, 3PL 1,9 triệu/chuyến. Hòa vốn bao nhiêu chuyến?

**Bài 4 - Tiết kiệm Clarke-Wright.** Kho (0,0), A (6,0), B (6,8). Tính $s_{AB}$.

**Bài 5 - Chọn phương án có vốn trên đường.** Lô 900 triệu, vốn 18%/năm. Phương án nhanh: cước 8 triệu, 3 ngày; chậm: cước 5 triệu, 8 ngày. Chọn nào (chưa tính tồn an toàn)?

**Bài 6 - Tấn-km.** Chuyến 1.700 km, cước 14 triệu. So đ/tấn-km khi chở 10 tấn và 7 tấn.

**Bài 7 - Phân tích.** Nhà bán rau sạch giao 25 quán ăn trong nội thành mỗi sáng. Chọn mô hình và nêu 3 KPI. Nêu một điều kiện khiến mô hình thất bại.

### Đáp án

**Bài 1**: thể tích 108.000 cm³. $k$ = 6000: 18 kg; $k$ = 5000: 21,6 kg. Cả hai lớn hơn 9 kg nên tính theo quy đổi.

**Bài 2**: $W^*$ = 9.000.000 / 2.500 = 3.600 kg. 2.800 kg < 3.600 → LTL (7 triệu so với 9 triệu).

**Bài 3**: $Q^*$ = 90 / (1,9 − 1,3) = 150 chuyến/tháng. Dưới 150: thuê; trên 150: tự làm (nếu chất lượng tương đương).

**Bài 4**: $d_{0A}$ = 6, $d_{0B}$ = 10, $d_{AB}$ = 8 → $s_{AB}$ = 6 + 10 − 8 = 8 km.

**Bài 5**: vốn trên đường nhanh = 900 triệu × 18% × 3/365 ≈ 1.331.507 đ → tổng ≈ 9.331.507 đ; chậm ≈ 3.550.685 đ → tổng ≈ 8.550.685 đ. Phương án chậm rẻ hơn ≈ 780.822 đ. Nếu chênh lệch thời gian làm tăng tồn an toàn hoặc mất khách, kết luận có thể đảo.

**Bài 6**: 14.000.000 / (10 × 1.700) ≈ 824 đ/tấn-km; 14.000.000 / (7 × 1.700) ≈ 1.176 đ/tấn-km (cao hơn khoảng 43% vì non tải).

**Bài 7** (gợi ý): milk run theo khu vực, xuất phát rất sớm, xe lạnh hoặc thùng giữ nhiệt; KPI: đúng hẹn (trước giờ mở bếp), tỷ lệ hư/trả, chi phí/đơn. Thất bại khi quán đặt muộn và thay đổi liên tục, hoặc tắc đường làm lệch cửa sổ giờ cả vòng.

---

## PHỤ LỤC: CHECKLIST LOGISTICS & PHÂN PHỐI TỔNG HỢP

### P.1. Đo lường
- □ Đã tính chi phí logistics/doanh thu gồm cả vốn tồn kho và chi phí lỗi
- □ Biết hệ số tải, tỷ lệ km rỗng, tỷ lệ đúng hẹn-đủ hàng
- □ Có dữ liệu địa chỉ sạch và giờ nhận hàng của khách

### P.2. Cước và phương thức
- □ Ghi hệ số $k$, cách làm tròn bậc cân, phụ phí trong hợp đồng
- □ Thùng vừa hàng; đã kiểm tra cân quy đổi
- □ So phương thức bằng tổng chi phí (cước + vốn trên đường + tồn an toàn)
- □ Biết điểm hòa vốn FTL/LTL cho tuyến chính

### P.3. Vận hành
- □ Đã xét milk run / cross-docking với đủ điều kiện
- □ Lịch tuyến tuân thủ giờ lái, giờ cấm tải (đối chiếu văn bản hiện hành)
- □ Tài xế được góp ý tuyến

### P.4. Thuê ngoài và kênh
- □ Đã tính $Q^*$ tự làm vs thuê
- □ Hợp đồng có SLA, dữ liệu, dự phòng, điều khoản chấm dứt
- □ Chuyển đổi theo từng phần, có đường lùi
- □ Kênh không tạo xung đột giá; đã tính lãi đóng góp mỗi kênh

### P.5. Rủi ro
- □ Không phụ thuộc duy nhất một tuyến/hãng/cửa khẩu cho hàng mau hỏng
- □ Có kế hoạch B và ngưỡng dừng xuất hàng

### P.6. Bảng công thức tổng hợp

| Công thức | Ý nghĩa |
|---|---|
| $W_{qđ}=D R C/k$; $W=\max(W_{thực},W_{qđ})$ | Trọng lượng tính cước |
| $\Delta = C \cdot s \cdot (P-P_0)/P_0$ | Phụ phí nhiên liệu |
| $W^* = C_{FTL}/p_{LTL}$ | Hòa vốn FTL/LTL |
| $(F+vQ)/Q$ | Chi phí/km xe riêng |
| $Q^*=F/(p-v)$ | Hòa vốn tự làm - 3PL |
| $TC = nF + n V i L/365 + i z\sqrt{L\sigma_d^2+\bar d^2\sigma_L^2}$ | Tổng chi phí phương thức |
| $s_{ij}=d_{0i}+d_{0j}-d_{ij}$ | Tiết kiệm Clarke-Wright |

*Tài liệu tham khảo: Dantzig & Ramser (1959), "The Truck Dispatching Problem", Management Science 6(1); Clarke & Wright (1964), Operations Research 12(4); Stalk, Evans & Shulman (1992), "Competing on Capabilities", HBR; INFORMS (Edelman 2016, UPS ORION); Christopher, M., Logistics & Supply Chain Management; Quyết định 2229/QĐ-TTg (2025); Luật Trật tự, an toàn giao thông đường bộ 2024; Nghị định 163/2017/NĐ-CP; các nguồn báo chí dẫn tại từng mục. Dữ liệu tra cứu đến 25/12/2026.*
