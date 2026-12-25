# 01. Chiến lược chuyển đổi số (Digital Transformation Strategy) - Đổi cách tạo giá trị bằng công nghệ, không chỉ mua phần mềm

> **Mục tiêu**: Giúp chủ SME phân biệt "số hóa" với "chuyển đổi số", biết bắt đầu từ bài toán kinh doanh nào, tính được đầu tư (TCO, ROI, NPV, payback), dẫn dắt con người qua thay đổi và nhận ra sớm các dấu hiệu thất bại.

> **Lưu ý về thời điểm và nguồn**: Thông tin pháp lý, chính sách hỗ trợ và khảo sát được tra cứu đến **tháng 12/2026**. Cần đối chiếu văn bản hiện hành; tài liệu không phải tư vấn pháp lý hay đầu tư. Số liệu gắn nhãn **"giả định minh họa"** là số tự thiết kế để luyện tính toán, không phải số thật.

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist và công thức tổng hợp

Chủ đề liên quan trong thư mục: [Cloud](./02-cloud-computing.md) · [AI/ML](./03-ai-ml-for-business.md) · [TMĐT & nền tảng](./04-ecommerce-and-platform-business.md) · [An ninh mạng](./05-cybersecurity.md) · [Blockchain](./06-blockchain-and-web3.md) · [IoT](./07-iot-internet-of-things.md) · [Tự động hóa & RPA](./08-automation-and-rpa.md)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh cần giải quyết

Một chủ chuỗi bán lẻ thường gặp những câu như: "Kho báo còn hàng nhưng kệ trống", "Cuối tháng mới biết lãi hay lỗ", "Khách mua một lần rồi mất hút", "Nhân viên nghỉ là mất luôn cách làm". Đây không phải "thiếu phần mềm" mà là **thiếu thông tin đúng lúc, đúng người, gắn với quyết định**. Công nghệ chỉ là công cụ làm giảm chi phí thu thập, truyền và xử lý thông tin. Khi chi phí đó giảm đủ mạnh, doanh nghiệp có thể **tổ chức công việc khác đi** (và đôi khi bán thứ khác đi). Phần "tổ chức khác đi" mới là chuyển đổi.

### 1.2. Số hóa khác chuyển đổi số thế nào

Trong tiếng Việt, "số hóa" bị dùng cho nhiều thứ. Ba tầng nên tách rõ (cách phân tầng phổ biến trong tài liệu hệ thống thông tin):

| Tầng | Tiếng Anh | Làm gì | Ví dụ quán phở | Thước đo |
|---|---|---|---|---|
| 1. Số hóa dữ liệu | Digitization | Đưa thông tin từ giấy sang dạng số | Nhập sổ thu chi vào Excel | Giảm giấy, tìm nhanh |
| 2. Số hóa quy trình | Digitalization | Dùng dữ liệu số để chạy quy trình | Order trên máy, bếp thấy ngay, tự trừ kho | Thời gian, lỗi, chi phí |
| 3. Chuyển đổi số | Digital transformation | Đổi cách tạo giá trị, mô hình và năng lực tổ chức | Đặt trước, combo theo dữ liệu, bán kit tại nhà, quản lý theo ca bằng số liệu | Doanh thu mới, biên lợi nhuận, khả năng thích ứng |

Kiểm tra nhanh: nếu **bỏ phần mềm đi mà cách bạn kiếm tiền và ra quyết định vẫn y nguyên**, bạn mới số hóa quy trình.

Nghiên cứu tổng quan của Vial (2019, *Journal of Strategic Information Systems*, tổng hợp 282 công trình) nhận thấy định nghĩa hiện có còn lẫn lộn giữa công nghệ và tác động của nó; ông đề xuất hiểu chuyển đổi số là **quá trình** cải thiện một thực thể bằng những thay đổi đáng kể do công nghệ số kích hoạt. ([tóm tắt](https://digital-work-lab.github.io/literature-reviews-in-information-systems/papers/Vial2019.html))

### 1.3. Nguồn gốc và bối cảnh

| Mốc | Sự kiện | Ý nghĩa |
|---|---|---|
| 1987 | Robert Solow nhận xét: máy tính có mặt khắp nơi trừ trong thống kê năng suất ("nghịch lý Solow") | Mua công nghệ không tự sinh năng suất |
| 2002 | Bresnahan, Brynjolfsson & Hitt (QJE) thấy giá trị CNTT đi cùng **tổ chức lại công việc** và kỹ năng cao hơn | Công nghệ, quy trình, con người bổ sung cho nhau |
| 2012 | Bloom, Sadun & Van Reenen (AER): doanh nghiệp Mỹ khai thác CNTT tốt hơn một phần nhờ thực hành quản trị | Quản trị là "bộ khuếch đại" |
| 2014 | Westerman, Bonnet & McAfee, sách *Leading Digital* (MIT/Capgemini) | Khung "digital masters" |
| 2015 | MIT Sloan Management Review & Deloitte, khảo sát hơn 4.800 người: "Strategy, not technology, drives digital transformation" | Chiến lược và văn hóa quyết định mức trưởng thành |
| 2021 | Brynjolfsson, Rock & Syverson: **đường cong J của năng suất** | Đầu tư vô hình (đào tạo, tái thiết kế) làm năng suất đo được giảm trước, tăng sau |

Tại sao các mốc này quan trọng? Chúng cho người mới một kỳ vọng thực tế: **lợi ích đến chậm và cần đầu tư kèm theo** vào quy trình và con người. Ai hứa "cài xong lãi ngay" là đang bỏ qua 40 năm bằng chứng.

Nguồn khảo sát 2015: [MIT SMR/Deloitte](https://sloanreview.mit.edu/projects/strategy-drives-digital-transformation).

### 1.4. Ba miền chuyển đổi

Theo khung *Leading Digital* (diễn giải), chuyển đổi số tác động ba miền:

```
                 ┌──────────────────────────────┐
                 │   MÔ HÌNH KINH DOANH         │  bán gì, thu tiền thế nào
                 │   (business model)           │
                 └──────────▲───────────────────┘
        ┌───────────────────┴───────────────┐
┌───────┴──────────┐              ┌─────────┴─────────┐
│ TRẢI NGHIỆM      │              │ VẬN HÀNH          │
│ KHÁCH HÀNG       │◀── dữ liệu ──▶│ (operations)      │
│ kênh, cá nhân hóa│    chung     │ quy trình, kho,   │
│ phục vụ tự động  │              │ cộng tác nội bộ   │
└──────────────────┘              └───────────────────┘
```

Phần đổi **mô hình kinh doanh** khó và rủi ro nhất; xem [Đổi mới mô hình kinh doanh](../11-enterpreneurship-and-innovation/03-business-model-innovation.md). Phần **vận hành** thường cho lợi ích đo được sớm nhất nên là điểm khởi đầu hợp lý cho đa số SME.

### 1.5. Thuật ngữ nền tảng

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Hệ thống lõi (System of record) | Nơi giữ "sự thật" về đơn hàng, kho, tiền (POS, kế toán, ERP) |
| Tích hợp (Integration/API) | Cách hai phần mềm nói chuyện với nhau |
| Đầu mối sở hữu sản phẩm (Product owner) | Người trong doanh nghiệp chịu trách nhiệm kết quả, không phải IT |
| Triển khai theo giai đoạn (Stage-gate) | Chỉ cấp vốn tiếp khi giai đoạn trước đạt ngưỡng đặt trước |
| TCO (Total Cost of Ownership) | Tổng chi phí cả đời dự án, không chỉ giá mua |
| Mức chấp nhận (Adoption) | Tỷ lệ người thật sự dùng đúng cách |

---

## II. Chi tiết từng thành phần

### 2.1. Đo vị trí hiện tại: mô hình trưởng thành (maturity model)

#### 2.1.1. Vì sao cần

Nếu không biết mình đang ở đâu, doanh nghiệp dễ mua công cụ cao cấp khi nền móng (dữ liệu sạch, quy trình chuẩn) chưa có. Mô hình trưởng thành là "bảng khám sức khỏe" để sắp thứ tự đầu tư, **không phải** thành tích để khoe.

#### 2.1.2. Ma trận "cường độ số" × "cường độ quản trị chuyển đổi"

Westerman và cộng sự phân nhóm doanh nghiệp theo hai trục (diễn giải):

```
 Cường độ
 SỐ (công cụ)      Cao │  Fashionistas          │  Digital Masters
                       │  (nhiều đồ chơi,       │  (đầu tư + dẫn dắt
                       │   rời rạc)             │   đồng bộ)
                       ├────────────────────────┼──────────────────
                   Thấp│  Beginners             │  Conservatives
                       │  (chưa làm gì nhiều)   │  (cẩn trọng, có
                       │                        │   quản trị, chậm)
                       └────────────────────────┴──────────────────
                           Thấp                      Cao
                             Cường độ QUẢN TRỊ CHUYỂN ĐỔI
```

Các tác giả công bố rằng nhóm "digital masters" có **lợi nhuận cao hơn khoảng 26%** so với đối thủ cùng ngành ([MIT IDE, 2013](https://ide.mit.edu/insights/digitally-mature-firms-are-26-more-profitable-than-their-peers)). Đây là **tương quan, không phải nhân quả**: doanh nghiệp đã lãi thường có tiền và quản trị tốt hơn để làm số. Đừng dùng con số này để hứa lợi nhuận.

#### 2.1.3. Thang 5 bậc đơn giản cho SME (tự thiết kế)

| Bậc | Dấu hiệu | Việc nên làm | Chưa nên làm |
|---|---|---|---|
| 0 - Giấy | Sổ tay, Zalo, nhớ bằng đầu | Chuẩn hóa danh mục hàng, khách, giá | Mua ERP lớn |
| 1 - Rời rạc | Excel + vài app không nối nhau | Chọn một hệ thống lõi (POS/kế toán) | AI dự báo |
| 2 - Có lõi | Dữ liệu bán, kho, tiền khớp hằng ngày | Đo KPI theo tuần, tự động hóa việc lặp | Tự viết phần mềm |
| 3 - Kết nối | Kênh online/offline dùng chung tồn kho, khách | CRM, phân tích, thử nghiệm | Đổi mô hình ồ ạt |
| 4 - Dẫn dắt bằng dữ liệu | Quyết định theo dữ liệu, thử nghiệm thường xuyên | Mô hình doanh thu mới, AI có kiểm soát | Dừng cải tiến |

#### 2.1.4. Bộ chỉ số DBI của Việt Nam

Việt Nam có Bộ chỉ số đánh giá mức độ chuyển đổi số doanh nghiệp (**DBI**). Quyết định 1970/QĐ-BTTTT (13/12/2021) đã được thay bằng **Quyết định 2158/QĐ-BTTTT (07/11/2023)**, có bộ tiêu chí riêng cho doanh nghiệp nhỏ và vừa. Bản gốc dùng 6 trụ cột (trải nghiệm khách hàng số, chiến lược số, hạ tầng công nghệ, vận hành, văn hóa chuyển đổi số, dữ liệu và tài sản thông tin). Đối chiếu văn bản và cổng dbi.gov.vn trước khi dùng ([MISA tổng hợp](https://amis.misa.vn/54491/bo-chi-so-danh-gia-chuyen-doi-so-dbi/), [VnEconomy](https://vneconomy.vn/danh-gia-tien-trinh-chuyen-doi-so-cua-doanh-nghiep-thong-qua-bo-chi-so-dbi.htm)).

**Phê bình chung về mô hình trưởng thành**: điểm số tự đánh giá dễ lạc quan; "bậc cao hơn" không luôn tốt hơn (quán 3 nhân viên không cần bậc 4); khung không nói bài toán nào sinh tiền. Dùng nó để **đặt câu hỏi**, không để chấm thi.

### 2.2. Xuất phát từ bài toán kinh doanh

#### 2.2.1. Cây giá trị (value driver tree)

Trước khi chọn công cụ, phân rã mục tiêu thành đòn bẩy đo được:

```
Lợi nhuận hoạt động
├── Doanh thu = Khách x Tần suất x Giá trị đơn
│     ├── Hết hàng làm mất doanh thu      ← tồn kho chính xác
│     └── Khách không quay lại            ← CRM, nhắc mua
├── Giá vốn                               ← hao hụt, mua hàng
├── Chi phí vận hành = giờ công, lỗi      ← tự động hóa
└── Vốn lưu động = tồn kho + phải thu     ← dự báo, đối soát
```

Quy tắc: mỗi dự án số phải trỏ vào **ít nhất một lá cây** và có **chỉ số gốc (baseline) đo trước khi làm**. Không có baseline thì sau này không chứng minh được gì. Xem [KPI và dashboard](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md).

#### 2.2.2. Chấm điểm ưu tiên

Chấm 1-5 theo bốn tiêu chí, trọng số: giá trị 35%, khả thi 25%, dữ liệu sẵn có 20%, khả năng được dùng 20%.

$$S = 0{,}35V + 0{,}25F + 0{,}20D + 0{,}20A$$

| Sáng kiến (giả định minh họa) | V | F | D | A | S |
|---|---:|---:|---:|---:|---:|
| A. Tồn kho và POS thống nhất | 5 | 4 | 3 | 4 | **4,15** |
| E. Hóa đơn điện tử và kế toán | 3 | 5 | 4 | 5 | **4,10** |
| B. CRM và khách thân thiết | 4 | 4 | 3 | 3 | **3,60** |
| D. Dự báo nhu cầu bằng AI | 4 | 2 | 1 | 2 | **2,50** |
| C. Chatbot AI | 2 | 3 | 2 | 3 | **2,45** |

Diễn giải: AI dự báo có giá trị tiềm năng cao nhưng dữ liệu yếu (1/5) nên **xếp sau** việc làm sạch tồn kho. Chấm điểm là công cụ thảo luận, không phải sự thật toán học: đổi trọng số 10 điểm % và xem thứ hạng có đảo không. Với use case AI, xem thêm [AI/ML cho kinh doanh](./03-ai-ml-for-business.md).

### 2.3. Lộ trình: làm theo nhịp, có cửa kiểm soát

#### 2.3.1. Tại sao không "làm một lần cho xong"

Dự án lớn triển khai đồng loạt (big-bang) gom mọi rủi ro vào một ngày: sai dữ liệu, người dùng chưa quen, tích hợp lỗi cùng xảy ra. Chia giai đoạn cho phép **học rẻ** và dừng sớm, tương tự tinh thần [Lean Startup](../11-enterpreneurship-and-innovation/01-lean-startup.md).

#### 2.3.2. Bản đồ 24 tháng

```
Tháng 0-1      Tháng 1-4            Tháng 4-9             Tháng 9-24
┌──────────┐   ┌───────────────┐    ┌──────────────────┐  ┌─────────────────┐
│ CHẨN ĐOÁN│→G1│ NỀN MÓNG      │→G2 │ KẾT NỐI           │→G3│ TỐI ƯU & MỞ RỘNG│
│ baseline │   │ POS, kho, kế  │    │ CRM, kênh online  │  │ dự báo, mô hình │
│ chọn 1-2 │   │ toán, dữ liệu │    │ dashboard         │  │ doanh thu mới   │
│ bài toán │   │ chuẩn         │    │                  │  │                 │
└──────────┘   └───────────────┘    └──────────────────┘  └─────────────────┘
      G = cửa kiểm soát (gate): đạt ngưỡng đặt trước mới cấp vốn tiếp
```

| Cửa | Ngưỡng ví dụ (đặt trước) | Không đạt thì |
|---|---|---|
| G1 | Baseline đã đo, chủ sở hữu được chỉ định | Không mua gì |
| G2 | ≥ 90% giao dịch đi qua hệ thống; lệch kiểm kê ≤ 2% | Sửa quy trình, chưa thêm module |
| G3 | Hết hàng giảm ≥ 1/3 so baseline; nhân viên dùng đều 8 tuần | Đánh giá lại hoặc dừng |

#### 2.3.3. Nền móng dữ liệu: việc nhàm chán nhưng quyết định

Vì sao phải làm trước? Mọi báo cáo, tự động hóa và AI đều nhân rộng lỗi của dữ liệu đầu vào: mã hàng trùng làm tồn kho sai, tồn sai làm đặt hàng sai. Sửa sau khi đã tích hợp đắt hơn sửa lúc đầu vì lỗi đã lan sang nhiều hệ thống.

| Nhóm dữ liệu | Quy tắc tối thiểu | Người chủ |
|---|---|---|
| Hàng hóa (SKU) | Một mã một mặt hàng; đơn vị tính thống nhất; không xóa, chỉ ngừng dùng | Mua hàng |
| Khách hàng | Định danh bằng số điện thoại; ghi nguồn và sự đồng ý | Bán hàng |
| Nhà cung cấp | Mã, điều khoản thanh toán, thời gian giao | Kế toán |
| Giá và khuyến mãi | Có ngày bắt đầu/kết thúc, ai được sửa | Chủ cửa hàng |
| Tồn đầu kỳ | Kiểm kê thật trước go-live, biên bản ký | Kho |

Kiểm tra nhanh: lấy ngẫu nhiên 30 mã, đếm hàng thật và so hệ thống; tỷ lệ khớp dưới mức đã đặt (ví dụ 95%) thì chưa làm bước tiếp theo.

### 2.4. Đầu tư: TCO, ROI, payback, NPV

#### 2.4.1. Vì sao phải tính TCO

Giá phần mềm thường là phần nhìn thấy. TCO gồm: thiết lập, thiết bị, thuê bao, tích hợp, chuyển dữ liệu, đào tạo, thời gian của nhân viên, hỗ trợ, nâng cấp, chi phí rời nhà cung cấp.

$$TCO = C_0 + \sum_{t=1}^{n} C_t$$

$$ROI = \frac{\sum B_t - TCO}{TCO}, \qquad NPV = -C_0 + \sum_{t=1}^{n}\frac{B_t - C_t}{(1+r)^t}$$

- $C_0$: chi phí ban đầu; $C_t$: chi phí vận hành năm $t$; $B_t$: lợi ích năm $t$; $r$: suất chiết khấu (chi phí vốn). Ôn thêm ở [Capital budgeting](../3-financial-management/02-capital-budgeting.md) và [Time value of money](../3-financial-management/01-time-value-of-money.md).
- **ROI không tính thời gian**: hai dự án cùng ROI nhưng một trả sau 1 năm, một sau 3 năm thì không bằng nhau, nên cần NPV. **Payback** trả lời câu hỏi "bao lâu thu hồi tiền" vốn quan trọng với SME ít tiền mặt, nhưng bỏ qua lợi ích sau điểm hoàn vốn.

#### 2.4.2. Ví dụ từng bước (giả định minh họa, triệu đồng)

Một cửa hàng triển khai POS và quản lý kho: đầu tư 90, vận hành 36/năm, lợi ích 96/năm, 3 năm, $r = 15\%$.

1. $TCO = 90 + 3 \times 36 = 198$.
2. Tổng lợi ích $= 3 \times 96 = 288$; $ROI = (288-198)/198 = 45{,}5\%$.
3. Dòng tiền: $-90;\ +60;\ +60;\ +60$.
4. $NPV = 47{,}0$; $IRR \approx 44{,}6\%$; payback $= 1{,}5$ năm.

Kết luận: đáng làm **nếu** lợi ích 96 triệu là thật. Lợi ích là phần dễ bị thổi phồng nhất, nên mục 2.4.3 buộc ta thử các kịch bản.

#### 2.4.3. Lợi ích "cứng" và "mềm", kịch bản

| Loại lợi ích | Ví dụ | Quy tắc tính |
|---|---|---|
| Cứng (ra tiền) | Giảm hao hụt, giảm tồn kho, bỏ phí công cụ cũ | Được tính, kiểm chứng được qua sổ |
| Năng suất | Tiết kiệm 3 giờ/ngày | Chỉ tính khi **giờ đó thật sự cắt giảm chi phí hoặc tạo doanh thu**; nếu không, đặt tỷ lệ 0-50% |
| Mềm | Khách hài lòng, thương hiệu | Ghi riêng, không cộng vào NPV cơ sở |

Công thức kỳ vọng có trọng số:

$$E[NPV] = \sum_{k} p_k \cdot NPV_k$$

Xác suất $p_k$ là phán đoán chủ quan. Viết chúng ra để tranh luận được, đừng giấu trong một con số đẹp.

#### 2.4.4. Đường cong J

```
Năng suất/lợi ích
   │                                      ___------
   │                                 __--
───┼───────\─────────────────────_--──────────── baseline
   │        \                 _/
   │         \_____         _/
   │               \______/   ← đáy: học, sửa dữ liệu, làm song song
   └───────────────────────────────────────────▶ thời gian
       triển khai      3-9 tháng            12+ tháng
```

Ví dụ lũy kế (giả định minh họa, triệu đồng): dòng tiền theo quý $-100, -30, +20, +80, +120$ cho lũy kế $-100, -130, -110, -30, +90$. Nếu chủ doanh nghiệp đánh giá ở quý 2 sẽ thấy "lỗ nặng nhất" và hủy đúng lúc đáy. Do đó phải **đặt trước** ngưỡng và thời điểm đánh giá, đồng thời kiểm tra chỉ số dẫn trước (tỷ lệ dùng, độ chính xác dữ liệu) chứ không chỉ tiền.

### 2.5. Quản trị thay đổi (change management)

#### 2.5.1. Vì sao công nghệ chết ở con người

Phần mềm mới đổi quyền lực (ai thấy số liệu), đổi thói quen và làm lộ sai sót cũ. Người dùng không chống "công nghệ", họ chống **mất kiểm soát, sợ lộ lỗi, sợ mất việc**. Chi tiết khung Lewin, Kotter, ADKAR ở [Change management](../5-organizational-behavior/07-change-management.md).

#### 2.5.2. Công cụ tối thiểu

| Câu hỏi ADKAR (Jeff Hiatt, Prosci) | Hành động SME |
|---|---|
| **A**wareness: biết vì sao đổi? | Nói bằng số: "tháng trước mất 40 đơn vì hết hàng" |
| **D**esire: muốn đổi? | Nêu lợi ích cho chính nhân viên; cam kết về việc làm (nếu cam kết được) |
| **K**nowledge: biết làm? | Đào tạo tại quầy, tài liệu 1 trang, video 3 phút |
| **A**bility: làm được trong thực tế? | Người hỗ trợ tại chỗ 2 tuần đầu; giảm chỉ tiêu tạm thời |
| **R**einforcement: giữ thói quen? | Dashboard tuần, khen người dùng đúng, bỏ sổ song song đúng hạn |

John Kotter (HBR 1995) nhấn mạnh tạo cảm giác cấp bách, liên minh dẫn dắt và "chiến thắng ngắn hạn". Các khung này dễ hiểu nhưng bằng chứng thực nghiệm kiểm chứng từng bước còn hạn chế; dùng như checklist, không phải định luật.

#### 2.5.3. Vai trò

| Vai trò | Trách nhiệm | Lỗi thường gặp |
|---|---|---|
| Chủ doanh nghiệp (sponsor) | Đặt ưu tiên, gỡ cản trở, dùng số liệu trong họp | Ký mua rồi giao hết cho IT |
| Product owner (quản lý vận hành) | Quyết định quy trình, đo kết quả | Không có thời gian được cấp |
| Champion ở mỗi cửa hàng | Hỗ trợ đồng nghiệp, báo lỗi | Chọn người giỏi máy tính nhưng không được tin |
| Nhà cung cấp | Cấu hình, đào tạo | Được để tự định nghĩa yêu cầu |
| Kế toán/pháp chế | Kiểm soát dữ liệu, thuế, quyền riêng tư | Tham gia quá muộn |

### 2.6. Build, buy, rent, partner

| Phương án | Ưu | Nhược | Phù hợp SME khi |
|---|---|---|---|
| Thuê bao SaaS (rent) | Nhanh, chi phí đầu thấp | Phụ thuộc nhà cung cấp, tùy biến hạn chế | Quy trình chuẩn (POS, kế toán, CRM) |
| Mua/cấu hình | Kiểm soát hơn | Chi phí triển khai và nâng cấp | Quy trình khá đặc thù |
| Tự xây (build) | Khác biệt | Đắt, phụ thuộc người viết | Đó là **lợi thế cạnh tranh lõi** |
| Hợp tác/nền tảng | Tiếp cận khách nhanh | Trả hoa hồng, ít sở hữu dữ liệu | Bán hàng qua sàn ([xem TMĐT](./04-ecommerce-and-platform-business.md)) |

Nguyên tắc: **mua cái mọi người đều có, xây cái làm bạn khác**. Hỏi nhà cung cấp cách xuất dữ liệu khi rời đi ngay từ đầu (chống khóa chặt, xem [Cloud](./02-cloud-computing.md)).

### 2.7. Vì sao chuyển đổi số thất bại

#### 2.7.1. Đọc con số thất bại cho đúng

| Phát biểu | Nguồn | Cách hiểu đúng |
|---|---|---|
| Khoảng 70% chuyển đổi số **không đạt mục tiêu** | BCG, 10/2020: khảo sát 825 lãnh đạo và kinh nghiệm 70 doanh nghiệp ([BCG](https://www.bcg.com/publications/2020/increasing-odds-of-success-in-digital-transformation)) | Tự đánh giá theo thang đo của BCG; "không đạt" khác "sụp đổ" |
| Chỉ 48% sáng kiến số đạt hoặc vượt mục tiêu; nhóm "vanguard" đạt 71% | Gartner, 10/2024 ([thông cáo](https://www.gartner.com/en/newsroom/press-releases/2024-10-22-gartner-survey-reveals-that-only-48-percent-of-digital-initiatives-meet-or-exceed-their-business-outcome-targets)) | Khảo sát CIO và lãnh đạo doanh nghiệp lớn, không đại diện SME Việt Nam |
| "70% mọi chương trình thay đổi thất bại" | Lưu truyền rộng | Hughes (2011, *Journal of Change Management*) rà các nguồn và **không tìm thấy bằng chứng thực nghiệm vững** |

BCG cho rằng làm đúng sáu yếu tố (chiến lược tích hợp có mục tiêu định lượng; lãnh đạo cam kết; nhân tài; quản trị linh hoạt; theo dõi tiến độ; nền tảng công nghệ và dữ liệu mô-đun) nâng khả năng thành công lên khoảng 80%. Đây là công bố của một công ty tư vấn, chưa được kiểm chứng độc lập; dùng như danh sách tự rà.

#### 2.7.2. Mẫu hình thất bại và dấu hiệu sớm

| Mẫu hình | Dấu hiệu sớm | Đối sách |
|---|---|---|
| Công nghệ đi trước bài toán | "Chúng ta cần AI" | Viết 1 trang bài toán + baseline |
| Không có chủ sở hữu kinh doanh | Họp dự án chỉ có IT/nhà cung cấp | Chỉ định product owner có quyền |
| Dữ liệu bẩn | Mã hàng trùng, tồn kho âm | Làm sạch trước, khóa quy tắc nhập |
| Big-bang đúng mùa cao điểm | Ngày go-live trước Tết | Thí điểm 1 điểm, tránh mùa đỉnh, có phương án quay lui |
| Đào tạo một lần rồi bỏ | Sổ giấy vẫn chạy song song | Hỗ trợ tại chỗ, hạn tắt sổ cũ |
| Không tính đường cong J | Đòi hoàn vốn sau 2 tháng | Đặt trước mốc đánh giá |
| Bỏ qua bảo mật/pháp lý | Thu dữ liệu khách không có thông báo | Xem [An ninh mạng](./05-cybersecurity.md), [Dữ liệu cá nhân](../9-business-law-and-ethics/07-data-privacy.md) |

**Pre-mortem** (Gary Klein, HBR 2007): trước khi khởi động, cả nhóm giả định "12 tháng sau dự án đã thất bại", mỗi người tự viết lý do, rồi gom lại thành danh sách rủi ro có người theo dõi. Lý do tâm lý: khi được phép coi thất bại là chuyện đã xảy ra, người ta dễ nói ra lo ngại hơn.

### 2.8. Phê bình và giới hạn của khung "chuyển đổi số"

- **Từ ngữ quá rộng**: mọi dự án CNTT được gắn nhãn chuyển đổi số, khiến khó đánh giá.
- **Thiên lệch người sống sót**: câu chuyện được kể thường là thành công; đối thủ làm y hệt rồi phá sản ít được biết.
- **Nhân quả khó tách**: doanh nghiệp số hóa mạnh thường đã mạnh sẵn.
- **Lợi ích có thể bị cạnh tranh ăn mất**: khi mọi người đều có công cụ, công cụ là "điều kiện ở lại", không còn là lợi thế. Lợi thế đến từ cách dùng và dữ liệu riêng (liên hệ [VRIO](../1-strategic-management/02-phan-tich-noi-bo.md)).
- **Không phải ai cũng cần**: hộ kinh doanh ổn định, chủ tự làm, có thể chỉ cần số hóa cơ bản và tuân thủ.

---

## III. Case Studies thực tế

> **Quy ước**: "dữ liệu công khai" đi kèm nguồn; "giả định minh họa" là số tự đặt; "diễn giải" là cách tài liệu này áp khung, không phải lời của doanh nghiệp.

### 3.1. Case study thành công: Ngân hàng DBS (Singapore) - đo được giá trị của khách hàng số

#### Bối cảnh

DBS công bố chiến lược chuyển đổi số xuyên suốt nhiều năm, từ số hóa quy trình nội bộ đến đổi trải nghiệm khách hàng. Tại Investor Day 2017, ngân hàng công bố cách tách khách hàng **số** và khách hàng **truyền thống** để đo giá trị của số hóa. Đây là điểm đáng học: họ biến "chuyển đổi số" thành chỉ số tài chính cổ đông đọc được. ([Investor Day](https://dbs.com/investorday/2017/index.html); [bài thuyết trình](https://www.dbs.com/investorday/presentations/Creating_shareholder_value_from_digitalisation.pdf); [Báo cáo thường niên 2017](https://www.dbs.com/annualreports/2017/pdfs/performance/DBS-AR17-38-41.pdf))

#### Dữ liệu công khai (mảng bán lẻ và SME tại Singapore và Hong Kong, 2017)

| Chỉ số | Khách số | Khách truyền thống |
|---|---:|---:|
| Tỷ trọng số khách | 42% | 58% |
| Tỷ trọng tổng thu nhập | 63% | 37% |
| Tỷ trọng lợi nhuận trước dự phòng | 72% | 28% |
| Cost-to-income ratio (chi phí/thu nhập) | khoảng 34% | khoảng 54-55% |
| ROE | 27% | khoảng 18% |

#### Phân tích từng bước

1. **Thu nhập bình quân mỗi khách**, tương đối: $\dfrac{63/42}{37/58} \approx 2{,}35$. Khách số tạo thu nhập bình quân cao hơn khoảng 2,35 lần.
2. **Lợi nhuận trước dự phòng bình quân**: $\dfrac{72/42}{28/58} \approx 3{,}55$ lần.
3. **Vì sao chi phí/thu nhập thấp hơn khoảng 20 điểm %?** Giao dịch tự phục vụ rẻ hơn phục vụ tại quầy, và thu nhập mỗi khách cao hơn làm mẫu số lớn.
4. **Vì sao chênh lệch ROE khoảng 9 điểm %?** ROE cao hơn khi cùng lượng vốn chủ tạo nhiều lợi nhuận hơn (hiệu quả + thu nhập).

#### Diễn giải kinh doanh và điều chưa biết

- **Rủi ro chọn mẫu**: khách dùng kênh số thường trẻ hơn, thu nhập cao hơn, nhiều sản phẩm hơn. Chênh lệch 2,35 lần **không chứng minh** việc "chuyển một khách truyền thống sang số sẽ tăng thu nhập 2,35 lần". Muốn biết nhân quả cần so sánh nhóm tương đương hoặc thử nghiệm (xem [A/B testing](../10-data-analytics-and-business-intelligence/08-ab-testing.md)).
- Số liệu do ngân hàng tự công bố theo cách phân loại nội bộ.
- Điều vẫn có giá trị: định nghĩa rõ "khách số", theo dõi **kinh tế đơn vị** của từng nhóm, và báo cáo cùng một cách qua nhiều kỳ.

#### Bài học và hành động

1. Định nghĩa "khách/đơn hàng số" bằng tiêu chí đo được.
2. So chi phí phục vụ, thu nhập, tỷ lệ quay lại theo nhóm, có kiểm soát sai lệch.
3. Đo kết quả tài chính, không chỉ số lượt tải app.

### 3.2. Case study thất bại: Revlon (Mỹ, 2018) - go-live ERP làm gián đoạn nhà máy

#### Bối cảnh

Năm 2018 Revlon đưa hệ thống ERP của SAP vào hoạt động tại Mỹ. Theo báo cáo 10-K nộp SEC, việc triển khai gây gián đoạn mức dịch vụ tại nhà máy Oxford (bang North Carolina): sản xuất thấp hơn và giao hàng cho nhà bán lẻ bị trễ. ([10-K năm tài chính 2018](https://www.sec.gov/Archives/edgar/data/887921/000088792119000004/rev201810-k.htm))

#### Dữ liệu công khai

| Chỉ tiêu | Giá trị |
|---|---|
| Doanh thu thuần 2018 | 2.564,5 triệu USD |
| Doanh thu thuần 2017 | 2.693,7 triệu USD |
| Doanh thu thuần bị giảm do sự cố ERP (ước tính của công ty) | khoảng 64 triệu USD |
| Chi phí phát sinh thêm trong 2018 | 53,6 triệu USD |
| Kiểm soát nội bộ | Công ty công bố **yếu kém trọng yếu** (material weakness) chủ yếu liên quan đến triển khai ERP |
| Cuối 2018 | Nhà máy đã trở lại mức vận hành trước SAP, vẫn đang bù hàng cho một số khách |

#### Phân tích từng bước

1. Doanh thu giảm: $2.693{,}7 - 2.564{,}5 = 129{,}2$ triệu USD, tức $-4{,}8\%$.
2. Phần công ty quy cho ERP là 64 triệu USD, bằng $64/2.564{,}5 \approx 2{,}5\%$ doanh thu 2018 và khoảng một nửa mức giảm. Phần còn lại do nguyên nhân khác, không được quy hết cho ERP.
3. Tổn thất kinh tế không bằng 64 triệu USD: doanh thu mất phải nhân biên lợi nhuận, cộng chi phí khắc phục 53,6 triệu USD và rủi ro mất kệ hàng (ước lượng rủi ro kệ hàng không có trong số liệu công bố).
4. Yếu kém kiểm soát nội bộ là hệ quả thứ hai: hệ thống mới đổi cả luồng ghi nhận kế toán.

#### Diễn giải kinh doanh

Theo mô tả công khai, đây là thất bại của **thời điểm go-live và mức sẵn sàng vận hành**, không phải "ERP là xấu": khi hệ thống điều khiển sản xuất và giao hàng không chạy trơn, thiệt hại lan sang khách. Tài liệu này không quy kết nguyên nhân chi tiết hay lỗi của bên nào, vì không có kết luận chính thức.

#### Bài học và hành động

1. Đặt **mức dịch vụ** (tỷ lệ giao đủ, đúng hạn) làm điều kiện go/no-go, không chỉ "phần mềm chạy được".
2. Có tồn kho đệm hoặc kế hoạch thủ công cho tuần chuyển đổi.
3. Chạy thử toàn luồng đơn hàng → sản xuất → giao → ghi sổ với dữ liệu thật.
4. Đưa kế toán, kiểm soát nội bộ vào thiết kế từ đầu.
5. SME: không go-live hệ thống kho ngay trước mùa đỉnh (Tết, 11.11).

### 3.3. Case study Việt Nam công khai: Rạng Đông - lộ trình nhiều vòng và cách đọc số liệu

#### Bối cảnh

Công ty CP Bóng đèn Phích nước Rạng Đông (mã RAL), doanh nghiệp sản xuất lâu đời, công bố lộ trình chuyển đổi số theo **ba vòng lặp** từ 2020, có FPT IS tham gia triển khai: vòng 1 (2020-2021) khởi động và số hóa; vòng 2 (2022-2023) kết nối các quy trình đã số hóa riêng lẻ; vòng 3 (2024-2025) đồng bộ mở rộng, gắn với chuyển đổi xanh. Sau đó công ty công bố hướng "chuyển đổi kép" (số - AI và xanh). ([FPT IS](https://fpt-is.com/khach-hang/hien-tuong-rang-dong-khai-mo-banh-da-tang-truong-tu-chuyen-doi-so/); [Tạp chí Công Thương](https://tapchicongthuong.vn/rang-dong--cuoc-chuyen-minh-chien-luoc-trong-ky-nguyen-so-va-xanh--ky-2--so-ai-va-xanh--tru-cot-chien-luoc-cho-giai-doan-moi-515121.htm); [VnExpress](https://vnexpress.net/rang-dong-doanh-thu-tang-gap-doi-nho-chuyen-doi-so-4661526.html))

#### Dữ liệu công khai

| Chỉ tiêu | Số công bố | Ghi chú |
|---|---|---|
| Tăng trưởng doanh thu trước CĐS | khoảng 8-10%/năm | Do công ty/đối tác nêu |
| Sau CĐS | 15-21%/năm tùy nguồn và giai đoạn | Các nguồn dùng mốc so sánh khác nhau |
| Doanh thu thuần 2024 | khoảng 8.357 tỷ đồng (+18,5%) | [Báo Pháp luật](https://doanhnhan.baophapluat.vn/rang-dong-ral-bao-lai-giam-39-nam-2025-truoc-suc-ep-canh-tranh-va-rui-ro-thi-truong.html) |
| Doanh thu thuần 2025 | 6.359,6 tỷ đồng (-24%); lợi nhuận sau thuế 361,1 tỷ (-39%) | Công ty nêu tác động bỏ thuế khoán đối với hộ kinh doanh và áp lực hàng ngoại ([TheLeader](https://theleader.vn/bo-thue-khoan-khien-bong-den-phich-nuoc-rang-dong-mat-hang-tram-ty-dong-doanh-thu-d40661.html)) |

*Số liệu 2024-2025 lấy từ báo chí tổng hợp báo cáo công ty; đối chiếu BCTC kiểm toán trên HOSE trước khi trích dẫn.*

#### Phân tích từng bước

1. Kiểm tra số học: $8.356{,}6 \times (1-0{,}239) \approx 6.359{,}6$, khớp mức giảm khoảng 24%.
2. Lợi nhuận giảm nhanh hơn doanh thu (-39% so với -24%) vì phần chi phí cố định không co kịp (đòn bẩy hoạt động).
3. Biên lợi nhuận sau thuế: $593{,}1/8.356{,}6 \approx 7{,}1\%$ (2024) so với $361{,}1/6.359{,}6 \approx 5{,}7\%$ (2025).
4. **Không thể kết luận** chuyển đổi số "làm tăng" hay "không cứu được" doanh thu: cùng kỳ có Covid-19, chính sách thuế với hộ kinh doanh (kênh phân phối), cạnh tranh. Chuỗi thời gian một công ty không tách được nhân quả.

#### Diễn giải kinh doanh

Lộ trình ba vòng (số hóa → kết nối → đồng bộ) là mẫu hợp lý cho doanh nghiệp sản xuất. Đồng thời, cú giảm 2025 nhắc rằng **chuyển đổi số không miễn nhiễm với cú sốc chính sách và thị trường**; cần kết hợp [lập kế hoạch kịch bản](../1-strategic-management/07-scenario-planning.md). Riêng việc thuế khoán cũng cho thấy kênh phân phối (đại lý, hộ kinh doanh) là một phần của chuỗi giá trị số.

#### Bài học và hành động

1. Chia lộ trình thành vòng có mục tiêu rõ, không làm một lần.
2. Khi báo cáo "kết quả CĐS", tách rõ yếu tố thị trường; công bố cả chỉ số vận hành (thời gian, lỗi, tồn kho).
3. Theo dõi sức khỏe của đại lý/kênh, không chỉ hệ thống nội bộ.

### 3.4. Case study SME Việt Nam tự thiết kế: Chuỗi "Gia Phúc" - cắt gói lớn thành gói tinh gọn (giả định minh họa)

#### Bối cảnh

Gia Phúc (tên hư cấu) có 8 cửa hàng đồ gia dụng tại Bình Dương. Doanh thu 48 tỷ/năm, biên gộp 28%, tồn kho 9 tỷ, chi phí giữ tồn 18%/năm; mất bán do hết hàng ước 4% doanh thu. Kho, POS, kế toán rời nhau; kiểm kê lệch thường xuyên. Một nhà cung cấp đề xuất "gói chuyển đổi số trọn bộ": ERP, CRM, app riêng, dự báo AI.

#### Số liệu giả định

| Khoản | Trọn bộ (A) | Tinh gọn (B) |
|---|---:|---:|
| Đầu tư ban đầu | 0,90 tỷ + 0,45 tỷ năm 1 | 0,55 tỷ |
| Vận hành/năm | 0,30 / 0,42 / 0,42 | 0,22 |
| Tiến độ lợi ích (năm 1/2/3) | 35% / 80% / 100% | 40% / 85% / 100% |
| Lợi ích ổn định/năm | 0,8395 tỷ | 0,6466 tỷ |

Lợi ích ổn định của gói B (tính cẩn trọng): thu lại 1,5% doanh thu mất do hết hàng × biên gộp = 0,2016 tỷ; tiết kiệm chi phí giữ tồn (giảm 12% tồn kho = 1,08 tỷ × 18%) = 0,1944 tỷ; giờ công 7.488 giờ × 40.000 đ, **chỉ tính 50%** = 0,1498 tỷ; giảm hao hụt 70% của 0,144 = 0,1008 tỷ. Gói A giả định tính đủ 100% giờ công và hao hụt. Suất chiết khấu 16%, thời gian 3 năm, không có giá trị cuối kỳ.

#### Phân tích từng bước

**Bước 1 - TCO và ROI gói A**: $TCO = 0{,}90+0{,}45+1{,}14 = 2{,}49$ tỷ. Lợi ích 3 năm $\approx 1{,}80$ tỷ. $ROI \approx -27{,}5\%$.

**Bước 2 - NPV gói A (chưa giải phóng vốn lưu động)**: dòng tiền $-0{,}90;\ -0{,}456;\ 0{,}252;\ 0{,}420$ tỷ, $NPV \approx -0{,}84$ tỷ.

**Bước 3 - Cộng giải phóng tồn kho** (giảm 1,08 tỷ tiền nằm trong kho, thu nửa năm 2 và nửa năm 3): dòng tiền $-0{,}90;\ -0{,}456;\ 0{,}792;\ 0{,}960$, $NPV \approx -0{,}09$ tỷ, IRR khoảng 12,3% < 16%. Vẫn không đạt.

**Bước 4 - Thiết kế lại thành gói B** (bỏ app riêng và AI, dùng SaaS): TCO $= 0{,}55 + 3 \times 0{,}22 = 1{,}21$ tỷ.

| Kịch bản B | Xác suất | Giả định | NPV có vốn lưu động (tỷ) | NPV không tính tiền thu hồi tồn (tỷ) |
|---|---:|---|---:|---:|
| Tốt | 35% | Lợi ích ×1,15; tiến độ 50/95/100% | 1,14 | 0,28 |
| Cơ sở | 45% | Như bảng trên | 0,75 | 0,00 |
| Xấu | 20% | Lợi ích ×0,5; tiến độ 20/50/70%; chi phí ×1,2 | -0,45 | -0,82 |
| Kỳ vọng | | | **0,65** | **-0,07** |

Dòng tiền cơ sở (có giải phóng tồn): $-0{,}55;\ 0{,}039;\ 0{,}870;\ 0{,}967$; IRR khoảng 66%, payback khoảng 1,6 năm.

**Bước 5 - Ngưỡng hòa vốn**: gói B cần đạt ít nhất khoảng **58%** lợi ích giả định (≈ 0,38 tỷ/năm) để NPV = 0 nếu thu được vốn lưu động; nếu không thu được, cần gần **100%** (≈ 0,65 tỷ/năm).

**Bước 6 - Tồn kho hoàn toàn không giảm**: cột "không tính tiền thu hồi" ở trên vẫn còn giữ khoản tiết kiệm chi phí giữ tồn 0,1944 tỷ/năm. Nếu tồn kho không giảm, khoản này cũng mất: lợi ích ổn định còn 0,4522 tỷ/năm và NPV cơ sở $\approx -0{,}31$ tỷ.

#### Diễn giải kinh doanh

- Gói A không phải "công nghệ xấu"; chi phí vượt xa lợi ích khi dữ liệu và năng lực còn thấp. AI dự báo không có dữ liệu sạch để học.
- Giá trị gói B **phụ thuộc vào việc tồn kho thật sự giảm**. Phần mềm không tự giảm tồn; quy trình đặt hàng phải đổi (điểm đặt lại, người chịu trách nhiệm, ngưỡng tồn). Xem [Quản lý tồn kho](../6-operations-management/04-inventory-management.md).
- Kịch bản xấu có NPV âm: cần cửa kiểm soát để dừng sớm thay vì đã lỡ thì làm tiếp (chi phí chìm).

#### Bài học và hành động

1. Đo baseline 4 tuần: hết hàng, lệch kiểm kê, giờ công, tồn theo mã.
2. Thí điểm 2 cửa hàng trong 8 tuần; G2: lệch kiểm kê ≤ 2%, ≥ 90% giao dịch qua hệ thống.
3. Giao mục tiêu giảm tồn 12% cho quản lý mua hàng, theo dõi hằng tuần.
4. Chỉ xét CRM/AI khi G3 đạt.
5. Hỏi về hỗ trợ (mục 4.2), nhưng tính dự án có lãi **ngay cả khi không được hỗ trợ**.

---

## IV. Ứng dụng cho SME

### 4.1. Kế hoạch 90 ngày

| Tuần | Việc | Sản phẩm đầu ra |
|---|---|---|
| 1-2 | Chủ doanh nghiệp + vận hành liệt kê 10 nỗi đau, đo baseline | 1 trang bài toán và số gốc |
| 3 | Chấm điểm ưu tiên (mục 2.2.2), chọn 1 bài toán | Danh sách ưu tiên có người chịu trách nhiệm |
| 4-5 | Vẽ quy trình hiện tại, bỏ bước thừa trước khi số hóa | Sơ đồ as-is/to-be ([Process design](../6-operations-management/01-process-design-analysis.md)) |
| 6-7 | Xin 2-3 báo giá, demo bằng dữ liệu thật của bạn | Bảng so sánh TCO 3 năm |
| 8 | Pre-mortem, kế hoạch quay lui | Sổ rủi ro |
| 9-12 | Thí điểm một điểm/nhóm, đào tạo tại chỗ | Báo cáo tỷ lệ dùng, lỗi, quyết định G2 |

Quy tắc vàng: **đừng số hóa một quy trình hỏng**. Bỏ bước thừa trước ([Theory of Constraints](../6-operations-management/09-theory-of-constraints.md) giúp tìm điểm nghẽn).

#### 4.1.1. Gợi ý lộ trình theo loại hình (tham khảo)

| Loại hình | Nỗi đau thường gặp | Bắt đầu từ | Bước kế | Chưa cần |
|---|---|---|---|---|
| Quán cà phê, nhà hàng | Thất thoát nguyên liệu, giờ cao điểm chậm | POS + định lượng món + kho | Đặt trước, khách thân thiết | ERP, app riêng |
| Bán lẻ nhiều điểm | Hết hàng, tồn đọng | Tồn kho thống nhất, mã hàng chuẩn | CRM, kênh online đồng bộ tồn | Dự báo AI khi chưa đủ lịch sử sạch |
| Xưởng sản xuất nhỏ | Không biết giá thành, trễ đơn | Lệnh sản xuất, ghi nguyên liệu và giờ máy | Kế hoạch sản xuất, [IoT](./07-iot-internet-of-things.md) cho máy chính | Nhà máy thông minh toàn phần |
| Dịch vụ (spa, sửa chữa) | Trễ lịch, khách quên | Lịch hẹn và nhắc tự động | Hồ sơ khách, gói dịch vụ | Nền tảng tự xây |
| Bán online | Đối soát sàn, phí ẩn | Sổ đơn hàng hợp nhất, unit economics từng đơn | Website riêng có điều kiện ([TMĐT](./04-ecommerce-and-platform-business.md)) | Quảng cáo lớn trước khi biết biên đơn |

Công việc lặp, quy tắc rõ (đối soát, nhập hóa đơn) là ứng viên cho [tự động hóa](./08-automation-and-rpa.md) sau khi quy trình ổn định.

### 4.2. Chính sách và pháp lý Việt Nam (tính đến 12/2026, cần đối chiếu văn bản hiện hành)

| Văn bản | Nội dung liên quan | Việc SME nên làm |
|---|---|---|
| Nghị quyết 57-NQ/TW (22/12/2024) | Đột phá khoa học, công nghệ, đổi mới sáng tạo, chuyển đổi số | Theo dõi chương trình địa phương |
| Quyết định 433/QĐ-TTg (16/3/2026) | Đề án chuyển đổi số doanh nghiệp nhỏ và vừa 2026-2030; báo chí nêu mục tiêu hỗ trợ ít nhất 500.000 doanh nghiệp đến 2030 ([VCCI](https://www.vcci.com.vn/tin-tuc/phe-duyet-de-an-chuyen-doi-so-cac-doanh-nghiep-nho-va-vua-giai-doan-2026-2030)) | Hỏi Sở KH&CN/đầu mối tỉnh về gói tư vấn |
| Nghị định 80/2021/NĐ-CP | Hỗ trợ tư vấn giải pháp CĐS tối đa 50% hợp đồng (trần 50 triệu/năm DN nhỏ, 100 triệu DN vừa); thuê, mua giải pháp tối đa 50% (trần 20/50/100 triệu cho siêu nhỏ/nhỏ/vừa) | Kiểm tra điều kiện, nguồn kinh phí địa phương ([VCCI](https://vcci.com.vn/legal-document/nghi-dinh-802021nd-cp-huong-dan-luat-ho-tro-doanh-nghiep-nho-va-vua)) |
| Luật Chuyển đổi số 148/2025/QH15 | Thông qua 11/12/2025, hiệu lực 01/7/2026, thay Luật Công nghệ thông tin 2006 ([Thư viện pháp luật](https://thuvienphapluat.vn/van-ban/cong-nghe-thong-tin/Luat-Chuyen-doi-so-2025-so-148-2025-QH15-675262.aspx)) | Rà nghĩa vụ mới nếu cung cấp dịch vụ số |
| Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Nghị định 356/2025/NĐ-CP | Hiệu lực 01/01/2026 | Thông báo, đồng ý, hợp đồng xử lý ([chi tiết](../9-business-law-and-ethics/07-data-privacy.md)) |
| Luật Công nghiệp công nghệ số 71/2025/QH15 | Hiệu lực 01/01/2026 | Liên quan nếu phát triển sản phẩm công nghệ số |
| Luật Trí tuệ nhân tạo 134/2025/QH15 | Hiệu lực 01/03/2026 | Phân loại rủi ro trước khi dùng AI ([AI/ML](./03-ai-ml-for-business.md)) |

Số tiền hỗ trợ và điều kiện có thể thay đổi; nhiều địa phương có hạn đăng ký hằng năm.

### 4.3. Chọn nhà cung cấp

| Câu hỏi | Câu trả lời đạt |
|---|---|
| Xuất toàn bộ dữ liệu của tôi thế nào? | File chuẩn, miễn phí hoặc phí ghi trong hợp đồng |
| Mất mạng thì sao? | Có chế độ ngoại tuyến và đồng bộ lại |
| Uptime và thời gian phản hồi? | Ghi trong SLA, có bồi hoàn |
| Ai là chủ dữ liệu khách? | Doanh nghiệp bạn |
| Tích hợp kế toán, hóa đơn điện tử, sàn? | Demo thật, không chỉ slide |
| Phí tăng thế nào sau năm 1? | Cam kết trần tăng giá |
| Bảo mật, sao lưu, xác thực 2 lớp? | Có bằng chứng, xem [An ninh mạng](./05-cybersecurity.md) |

Công cụ và giá cụ thể cho POS, kế toán, CRM: xem [Công cụ quản trị SME](../cong-cu-quan-tri-doanh-nghiep-sme.md) (giá tham khảo, có thể thay đổi).

### 4.4. Sai lầm phổ biến của SME

| Sai lầm | Sửa |
|---|---|
| Mua vì "đối thủ có" | Nêu chỉ số sẽ đổi |
| Quên chi phí thời gian của nhân viên | Đưa vào TCO |
| Tự viết phần mềm cho việc chuẩn | Thuê SaaS |
| Không xóa quyền nhân viên nghỉ việc | Quy trình onboarding/offboarding |
| Đo "đã cài đặt" thay vì "đã dùng" | Theo dõi tỷ lệ giao dịch qua hệ thống |
| Không dự phòng khi hệ thống sập | Quy trình giấy tạm, sao lưu có thử phục hồi |

---

## V. Tools & Templates

### 5.1. Trang "Hồ sơ dự án số" (Digital business case)

```
BÀI TOÁN:        [1-2 câu, ai đau, tốn bao nhiêu]
BASELINE:        [chỉ số, giá trị, ngày đo]
MỤC TIÊU:        [chỉ số, giá trị, hạn]
CHỦ SỞ HỮU:      [tên, giờ/tuần được cấp]
PHƯƠNG ÁN:       [A / B / "không làm"]
TCO 3 NĂM:       [ban đầu + vận hành + thời gian nhân viên]
LỢI ÍCH:         [cứng | năng suất (tỷ lệ tính) | mềm]
KỊCH BẢN:        [tốt / cơ sở / xấu, xác suất]
CỬA KIỂM SOÁT:   [ngưỡng, ngày, người quyết]
RỦI RO & QUAY LUI:
```

Luôn có phương án "không làm": nó buộc bạn so với chi phí giữ nguyên.

### 5.2. Công thức Excel/Google Sheets

| Cần tính | Công thức (B1 = suất chiết khấu, B2 = dòng tiền năm 0, C2:E2 = năm 1-3) |
|---|---|
| NPV | `=B2+NPV(B1,C2:E2)` |
| IRR | `=IRR(B2:E2)` |
| Lũy kế (payback) | B3: `=B2`; C3: `=B3+C2`, rồi kéo sang phải |
| ROI | `=(SUM(lợi ích)-TCO)/TCO` |

Lưu ý: hàm `NPV` của bảng tính coi giá trị đầu tiên trong vùng là **cuối kỳ 1**, nên đầu tư ban đầu để ngoài hàm.

### 5.3. Đoạn Python tính nhanh

```python
def npv(r, cf):
    return sum(c / (1 + r) ** t for t, c in enumerate(cf))

def payback(cf):
    s = 0
    for t, c in enumerate(cf):
        if t and s + c >= 0:
            return t - 1 + (-s) / c
        s += c
    return None

cf = [-0.55, 0.039, 0.870, 0.967]   # gia dinh minh hoa (ty dong)
print(round(npv(0.16, cf), 2), round(payback(cf), 2))
```

### 5.4. Bảng theo dõi tuần (mẫu)

| Chỉ số | Baseline | Mục tiêu | Tuần này | Người chịu trách nhiệm |
|---|---|---|---|---|
| % giao dịch qua hệ thống | | ≥ 90% | | Cửa hàng trưởng |
| Lệch kiểm kê | | ≤ 2% | | Kho |
| Tỷ lệ hết hàng nhóm A | | giảm 1/3 | | Mua hàng |
| Ngày tồn kho | | giảm 12% | | Mua hàng |
| Số lỗi cần sửa tay | | giảm dần | | Kế toán |

---

## VI. Bài tập thực hành

### Bài 1. Phân tầng

Một phòng khám (a) scan hồ sơ giấy, (b) đặt lịch online tự nhắc bệnh nhân, (c) bán gói theo dõi sức khỏe từ xa theo tháng. Xếp tầng.

**Đáp án**: (a) digitization; (b) digitalization; (c) chuyển đổi số (đổi nguồn doanh thu và quan hệ khách). Lưu ý dữ liệu y tế là dữ liệu nhạy cảm, cần tuân thủ.

### Bài 2. NPV dự án

Đầu tư 600 triệu, dòng lợi ích thuần 200; 320; 400 triệu; $r = 14\%$. Tính ROI, NPV, IRR, payback.

**Đáp án**: ROI đơn giản $= (920-600)/600 \approx 53{,}3\%$; $NPV \approx 91{,}7$ triệu; IRR $\approx 21{,}9\%$; payback $= 2{,}2$ năm (sau năm 2 thu 520, còn 80/400 = 0,2 năm). NPV > 0 nên nên làm nếu giả định đáng tin.

### Bài 3. TCO

Giải pháp tự vận hành: 300 triệu ban đầu + 120/năm trong 3 năm. SaaS: 50 triệu thiết lập + 180/năm. Chọn?

**Đáp án**: tự vận hành $= 660$; SaaS $= 590$ triệu. SaaS rẻ hơn 70 triệu, nhưng cần xét rủi ro khóa chặt, chi phí rời đi, mức tùy biến và giá tăng sau năm 3.

### Bài 4. Kỳ vọng kịch bản

Dự án có NPV: 800 triệu (xác suất 50%), 200 triệu (30%), -500 triệu (20%).

**Đáp án**: $E[NPV] = 0{,}5\times800 + 0{,}3\times200 + 0{,}2\times(-500) = 360$ triệu. Kỳ vọng dương nhưng 20% khả năng lỗ 500 triệu: SME cần hỏi có chịu được khoản lỗ đó không; nếu không, chia giai đoạn.

### Bài 5. Tình huống

Chủ cửa hàng muốn đưa ERP mới vào vận hành ngày 20 tháng Chạp. Bạn khuyên gì?

**Đáp án gợi ý**: hoãn qua mùa đỉnh; thí điểm một điểm sau Tết; làm sạch mã hàng; đặt ngưỡng go/no-go về giao đủ đúng hạn; có phương án quay lui; chạy song song ngắn hạn với ngày tắt rõ ràng (liên hệ case Revlon).

### Bài 6. Chọn ưu tiên khi đổi trọng số

Với bảng 2.2.2, đổi trọng số thành giá trị 50%, khả thi 20%, dữ liệu 15%, được dùng 15%. Thứ hạng có đổi không?

**Đáp án**: A = 4,35; E = 3,85; B = 3,70; D = 2,85; C = 2,35. Thứ hạng không đổi (A, E, B, D, C) nhưng khoảng cách giữa A và E giãn từ 0,05 lên 0,50 điểm. Với trọng số ban đầu, A và E gần như ngang nhau nên không nên coi chênh lệch đó là bằng chứng; hãy chọn dựa thêm vào chi phí và nghĩa vụ tuân thủ.

### Bài 7. Mini case

Dùng số liệu Gia Phúc (gói B): nếu tồn kho không giảm, dự án còn đáng làm không?

**Đáp án**: tồn không giảm thì mất cả tiền thu hồi lẫn khoản tiết kiệm chi phí giữ tồn; NPV cơ sở ≈ -0,31 tỷ (không đáng làm nếu chỉ vì tài chính). Lưu ý: nếu chỉ bỏ tiền thu hồi mà vẫn giữ khoản tiết kiệm giữ tồn thì NPV ≈ 0, nhưng hai giả định đó mâu thuẫn nhau. Chỉ làm nếu có lý do khác (tuân thủ, giảm rủi ro mất kiểm soát) hoặc sửa được quy trình mua hàng để giảm tồn; nếu không, đàm phán giảm phí hoặc thu hẹp phạm vi.

---

## PHỤ LỤC: CHECKLIST CHUYỂN ĐỔI SỐ TỔNG HỢP

### A. Trước khi bắt đầu
□ Viết được bài toán trong 2 câu và đo được baseline
□ Biết dự án thuộc tầng số hóa hay chuyển đổi
□ Đã chấm điểm và chỉ chọn 1-2 sáng kiến
□ Có chủ sở hữu kinh doanh với thời gian được cấp
□ Đã bỏ bước thừa của quy trình

### B. Đầu tư
□ TCO 3 năm gồm thời gian nhân viên và chi phí rời đi
□ Tách lợi ích cứng, năng suất, mềm
□ Có ba kịch bản và ngưỡng hòa vốn
□ NPV, payback và ngưỡng dừng được viết trước
□ Không trông chờ vào tiền hỗ trợ để dự án có lãi

### C. Triển khai
□ Thí điểm nhỏ, không trúng mùa đỉnh
□ Dữ liệu được làm sạch trước khi chuyển
□ Có phương án quay lui và quy trình thủ công
□ Đào tạo tại chỗ, có champion
□ Có hạn tắt hệ thống/sổ cũ

### D. Rủi ro
□ Sao lưu và đã thử phục hồi
□ Xác thực nhiều lớp, thu hồi quyền khi nghỉ việc
□ Dữ liệu cá nhân: thông báo, đồng ý, hợp đồng xử lý
□ Hợp đồng quy định quyền và cách xuất dữ liệu

### E. Công thức và khung tổng hợp

| Công thức/khung | Dùng để |
|---|---|
| $TCO = C_0 + \sum C_t$ | Tổng chi phí sở hữu |
| $ROI = (\sum B_t - TCO)/TCO$ | Hiệu quả tổng, bỏ qua thời gian |
| $NPV = -C_0 + \sum (B_t - C_t)/(1+r)^t$ | Giá trị hiện tại thuần |
| Payback | Thời điểm dòng tiền lũy kế bằng 0 |
| $E[NPV] = \sum p_k NPV_k$ | Kết hợp kịch bản |
| $S = 0{,}35V+0{,}25F+0{,}20D+0{,}20A$ | Ưu tiên sáng kiến (trọng số tùy chỉnh) |
| Digitization / Digitalization / DX | Phân tầng tham vọng |
| Ma trận số × quản trị | Chẩn đoán mức trưởng thành |
| ADKAR, Kotter, pre-mortem | Quản trị thay đổi và rủi ro |

---

*Tài liệu tham khảo: Vial, G. (2019), Understanding digital transformation, Journal of Strategic Information Systems 28(2); Westerman, Bonnet & McAfee (2014), Leading Digital; MIT SMR & Deloitte (2015); Bresnahan, Brynjolfsson & Hitt (2002), QJE; Bloom, Sadun & Van Reenen (2012), AER; Brynjolfsson, Rock & Syverson (2021), AEJ: Macroeconomics; Kotter (1995), HBR; Hughes (2011), Journal of Change Management; Klein (2007), HBR; BCG (2020); Gartner (2024); DBS Investor Day 2017 và Annual Report 2017; Revlon Form 10-K FY2018; thông tin Rạng Đông từ FPT IS, VnExpress, Tạp chí Công Thương, TheLeader; các văn bản pháp luật Việt Nam dẫn trong mục 4.2 (cần đối chiếu văn bản hiện hành).*
