# 02. Phân tích chẩn đoán (Diagnostic Analytics) - Đi từ "chuyện gì đã xảy ra" đến "tại sao nó xảy ra"

> **Mục tiêu**: Hiểu bản chất của phân tích chẩn đoán - quy trình bóc tách một biến động (doanh thu giảm, chi phí tăng, khách bỏ đi) thành các nguyên nhân có thể kiểm chứng và hành động được. Biết dùng cây driver, phân rã Giá-Lượng-Cơ cấu (Price-Volume-Mix), drill-down, phân tích phễu, phát hiện bất thường, cohort, và biết dừng đúng lúc: tương quan chưa phải nhân quả. Chủ SME Việt Nam tự chạy được quy trình này bằng Excel/Google Sheets hoặc Python, không cần đội data riêng.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST PHÂN TÍCH CHẨN ĐOÁN TỔNG HỢP](#phụ-lục-checklist-phân-tích-chẩn-đoán-tổng-hợp)

> **Phân vai trong thư mục**: file này trả lời "tại sao". Bảng mô tả (KPI, tổng hợp) ở file 01; dự báo/dự đoán ở file 03; tối ưu/ra quyết định ở file 04; vẽ biểu đồ ở file 05; suy diễn thống kê, hồi quy, kiểm định ở file 06 (ở đây chỉ dùng ở mức vừa đủ và trỏ sang); thí nghiệm ngẫu nhiên có kiểm soát ở file 08. Phân tích chênh lệch kế toán (giá chuẩn, biến động nguyên vật liệu/nhân công theo chi phí tiêu chuẩn) nằm ở [`4-accounting/05-variance-analysis.md`](../4-accounting/05-variance-analysis.md) - file này **không chép lại**, chỉ mở rộng sang chiều doanh thu - khách hàng - vận hành bằng dữ liệu.

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà phân tích chẩn đoán giải quyết

Mỗi sáng thứ Hai, chủ quán nhìn báo cáo tuần: doanh thu giảm 6%. Có ba phản ứng thường gặp:

1. **Hoảng và hành động đại trà**: giảm giá toàn menu, tăng ngân sách quảng cáo. Tốn tiền, có thể chữa nhầm bệnh.
2. **Đổ lỗi theo cảm tính**: "do thời tiết", "do đối thủ khuyến mãi", "do nhân viên mới". Không kiểm chứng được.
3. **Chẩn đoán**: bóc từng lớp - giảm ở đâu, ở nhóm khách nào, do lượng hay do giá, do khách ít vào hay vào rồi không mua - rồi mới chọn hành động.

Phân tích chẩn đoán là kỷ luật của cách thứ ba. Nó biến câu hỏi mơ hồ "tại sao giảm?" thành chuỗi câu hỏi nhỏ, mỗi câu trả lời được bằng một phép tính hoặc một kiểm định.

```
┌────────────────────────────────────────────────────────────────────┐
│  4 CẤP PHÂN TÍCH (Gartner, mô hình phổ biến)                       │
│                                                                    │
│  01 Mô tả        "Chuyện gì đã xảy ra?"     doanh thu -6%          │
│       ▼                                                            │
│  02 CHẨN ĐOÁN    "TẠI SAO xảy ra?"   ◄── FILE NÀY                  │
│       ▼                                    giảm ở Q7, do khách ít  │
│  03 Dự đoán      "Sẽ xảy ra gì?"           qua cửa, không do giá   │
│       ▼                                                            │
│  04 Đề xuất      "Nên làm gì?"                                     │
└────────────────────────────────────────────────────────────────────┘
```

### 1.2. Ba tính chất của một chẩn đoán tốt

| Tính chất | Ý nghĩa | Ví dụ xấu | Ví dụ tốt |
|---|---|---|---|
| **Đầy đủ (MECE)** | Các nguyên nhân giả định loại trừ nhau, gộp lại bao phủ toàn bộ biến động | "Do thời tiết, do đối thủ, do khác" chồng chéo | Doanh thu = Lượng × Giá × Cơ cấu: ba phần cộng đúng bằng tổng chênh lệch |
| **Định lượng** | Mỗi nguyên nhân có số đo đóng góp | "Chủ yếu do khách ít" | "Khách ít qua cửa đóng góp -747 đơn trên tổng -623 đơn" |
| **Hành động được** | Dừng ở nguyên nhân mà ta có tay chạm tới | "Do kinh tế khó khăn" | "Đường Nguyễn Thị Thập rào chắn, lượng người qua cửa -30%" |

> **MECE** (Mutually Exclusive, Collectively Exhaustive - loại trừ lẫn nhau, bao phủ toàn bộ) là nguyên tắc cấu trúc vấn đề của McKinsey, do Barbara Minto phổ biến từ thập niên 1960-1970 trong "Pyramid Principle". Đây là khung tư duy, không phải công thức toán, nhưng nó là lý do ta chọn phép phân rã cộng được thay vì liệt kê lộn xộn.

### 1.3. Quy trình chẩn đoán 7 bước

```
  ① ĐỊNH NGHĨA biến động          giảm bao nhiêu, so với cái gì, khi nào bắt đầu?
         ▼
  ② KIỂM TRA dữ liệu/đo lường     lỗi nhập? đổi cách tính? có thật là giảm?
         ▼
  ③ PHÂN RÃ bằng cây driver       Doanh thu = Lượng × Giá × Cơ cấu ...
         ▼
  ④ DRILL-DOWN & so sánh nhóm      cửa hàng? kênh? sản phẩm? khách mới/cũ?
         ▼
  ⑤ TÌM THỜI ĐIỂM & BẤT THƯỜNG     z-score, IQR, biểu đồ kiểm soát
         ▼
  ⑥ ĐẶT GIẢ THUYẾT NGUYÊN NHÂN    5 Whys, Ishikawa → kiểm bằng dữ liệu/kiểm định
         ▼
  ⑦ KẾT LUẬN + hành động + theo dõi  ước lượng đóng góp; đề xuất; kiểm tra lại sau can thiệp
```

**Tại sao bước ② quan trọng hơn người mới nghĩ**: một phần đáng kể "biến động" thực chất là lỗi đo lường (đổi cách xuất hóa đơn, POS bị mất đồng bộ, đổi định nghĩa "khách mới"). Phân tích kỹ trên số sai chỉ cho ra nguyên nhân sai một cách rất thuyết phục.

### 1.4. Nguồn gốc các công cụ nền tảng

| Công cụ | Người/Nơi tạo | Bối cảnh |
|---|---|---|
| **5 Whys** | Sakichi Toyoda, được Taiichi Ohno (Toyota) phổ biến | Hỏi "tại sao" liên tiếp (thường 5 lần) để đi từ triệu chứng đến gốc, trong Hệ thống Sản xuất Toyota (TPS). Ohno nêu ví dụ máy dừng do quá tải → cầu chì → trục bơm mòn → lọc dầu thiếu |
| **Biểu đồ xương cá (Ishikawa/Fishbone)** | Kaoru Ishikawa, Nhật Bản, thập niên 1960 | Công cụ quản lý chất lượng: nhóm nguyên nhân thành 6M (Man, Machine, Material, Method, Measurement, Mother nature) |
| **Biểu đồ kiểm soát (SPC)** | Walter Shewhart, Bell Labs, 1924 | Phân biệt "biến thiên thường" (nhiễu tự nhiên) với "biến thiên đặc biệt" (có nguyên nhân gán được) |
| **Nghịch lý Simpson** | Edward Simpson (1951); Karl Pearson/Udny Yule mô tả hiện tượng tương tự trước đó | Xu hướng của dữ liệu gộp có thể ngược với xu hướng trong từng nhóm |
| **Phân rã Oaxaca-Blinder** | Ronald Oaxaca (1973), Alan Blinder (1973) | Tách chênh lệch trung bình giữa hai nhóm thành phần "do khác biệt đặc điểm" và "phần còn lại" - gốc từ kinh tế lao động (chênh lệch lương) |
| **Dịch tễ học mô tả** | John Snow, London, 1854 | Dùng bản đồ và so sánh nhóm để tìm nguồn dịch tả - xem Case 3.1 |

### 1.5. Tương quan, nhân quả và ba cách tương quan "đánh lừa" ta

**Tương quan (correlation)** đo hai biến cùng biến đổi; **nhân quả (causation)** nói thay đổi X *làm* Y thay đổi. Chẩn đoán buộc ta đi từ cái trước sang cái sau, và có ba lý do khiến cùng tăng-cùng giảm không đồng nghĩa với nguyên nhân:

```
 (a) Biến gây nhiễu (confounder)         (b) Đảo chiều nhân quả         (c) Ngẫu nhiên / chọn lọc

         Mùa Tết                              Doanh thu cao                Soi 20 nhóm, thấy 1 nhóm
        ╱        ╲                                 │                       "p = 0,039"
   Chi QC ↑     Doanh thu ↑                   Chi QC ↑ (vì có tiền)        → đào dữ liệu (p-hacking)
   (không có tác động thật giữa hai biến này)
```

- **Confounder**: biến thứ ba ảnh hưởng đồng thời cả nguyên nhân giả định lẫn kết quả. Mục 2.5 và 2.13 có mô phỏng: chi quảng cáo "tương quan" +0,93 với doanh thu chỉ vì cả hai cùng tăng vào mùa cao điểm.
- **Đảo chiều**: nhà hàng đông khách nên tăng ngân sách quảng cáo, chứ không phải ngược lại.
- **Ngẫu nhiên và chọn lọc**: xem đủ nhiều lát cắt thì chắc chắn có lát cắt "có ý nghĩa". Xác suất ít nhất 1 trong 20 phép thử độc lập cho $p<0{,}05$ dù không có hiệu ứng thật là $1-0{,}95^{20}=64{,}2\%$.

Chuẩn vàng để khẳng định nhân quả là **thí nghiệm ngẫu nhiên có đối chứng** (file 08); ngoài thí nghiệm, ta chỉ có thể **làm yếu dần các giải thích cạnh tranh** (kiểm soát confounder, so sánh trước-sau có nhóm đối chứng, kiểm tra thứ tự thời gian, cơ chế hợp lý).

---

## II. Chi tiết từng thành phần

### 2.1. Bước đầu: định nghĩa biến động và kiểm tra dữ liệu

Trước khi phân rã, trả lời bốn câu:

| Câu hỏi | Vì sao cần |
|---|---|
| Biến động tuyệt đối và tương đối là bao nhiêu, **so với kỳ nào**? (tháng trước, cùng kỳ năm trước, kế hoạch) | So tháng 10 với tháng 9 khác với so với tháng 10 năm ngoái (mùa vụ) |
| Đó có vượt biến thiên thông thường không? | Tránh "chữa" nhiễu (xem 2.8) |
| Định nghĩa và nguồn đo có đổi không? | Đổi POS, đổi cách tính "đơn hoàn" tạo "biến động giả" |
| Dữ liệu đầy đủ không? (ngày thiếu, đơn trùng, đơn test) | Kiểm tra tổng ngày, đếm trùng mã đơn, so doanh thu POS với sao kê/hóa đơn điện tử |

**Mẹo SME**: đối chiếu tổng doanh thu POS với tổng hóa đơn điện tử đã phát hành và với sao kê ngân hàng/ví. Lệch quá 1-2% thì xử lý trước, rồi mới phân tích nguyên nhân.

### 2.2. Cây driver (Driver Tree / KPI Tree) và phân rã doanh thu

#### 2.2.1. Vấn đề và logic

Một chỉ số tổng như "doanh thu" là tích hoặc tổng của nhiều chỉ số con. **Cây driver** vẽ các mối quan hệ đó thành cây để ta biết nhánh nào có thể gây ra thay đổi. Điều kiện để cây hữu ích: mỗi nút là **phép tính chính xác** (cộng hoặc nhân) của các nút con, không phải liên tưởng.

```
Doanh thu tháng
├── Σ theo cửa hàng (cộng)
│    ├── Q1  ─┐
│    ├── Q7   ├─ mỗi cửa hàng × kênh (tại quán / app giao):
│    └── TD  ─┘
│            Doanh thu = Lượt qua cửa/lượt truy cập
│                         × Tỷ lệ vào quán/xem menu
│                         × Tỷ lệ mua
│                         × Giá trị đơn trung bình (AOV)
│                              └── AOV = Số món/đơn × Giá món trung bình
```

Với SME bán lẻ/F&B, ba cây hay dùng:

| Tình huống | Công thức cây |
|---|---|
| Doanh thu cửa hàng | Khách qua cửa × Tỷ lệ vào × Tỷ lệ mua × AOV |
| Doanh thu online | Lượt hiển thị × CTR × Tỷ lệ chuyển đổi × AOV (hoặc Chi phí QC ÷ CPC × CR × AOV) |
| Lợi nhuận | Doanh thu − Giá vốn − Chi phí hoạt động; mỗi khoản lại có driver riêng |

#### 2.2.2. Giá - Lượng - Cơ cấu (Price-Volume-Mix, PVM)

**Vấn đề**: giá trị đơn trung bình toàn công ty có thể tăng dù mọi sản phẩm không đổi giá - chỉ vì khách chuyển sang món đắt hơn (cơ cấu). Ngược lại, giá từng món tăng mà doanh thu tổng không tăng vì khách chuyển sang món rẻ. Gộp ba tác động thành một con số che mất bản chất.

**Logic xây dựng**: với danh mục $i$ (cửa hàng-kênh, sản phẩm...), kỳ gốc (0) và kỳ so sánh (1), doanh thu $R=\sum q_i p_i$. Chọn quy ước **thay lần lượt**: đổi tổng lượng trước (giữ cơ cấu và giá cũ), rồi cơ cấu, rồi giá.

$$\Delta R = \underbrace{(Q_1-Q_0)\,\bar p_0}_{\text{Lượng (Volume)}} + \underbrace{\sum_i (s_{1i}-s_{0i})\,Q_1\,p_{0i}}_{\text{Cơ cấu (Mix)}} + \underbrace{\sum_i q_{1i}\,(p_{1i}-p_{0i})}_{\text{Giá (Price)}}$$

với $Q=\sum q_i$ (tổng lượng), $s_i=q_i/Q$ (tỷ trọng), $\bar p_0=R_0/Q_0$ (giá trung bình kỳ gốc).

Kiểm tra cộng đúng: ba số hạng cộng lại bằng $\sum q_{1i}p_{1i}-\sum q_{0i}p_{0i}$ (chứng minh bằng cách khai triển, và được kiểm bằng mã ở Case 3.4). Lưu ý: thứ tự thay (volume → mix → price) ảnh hưởng nhẹ đến độ lớn từng phần; luôn ghi rõ quy ước. Đây là cách làm quen thuộc ở kế toán quản trị (tương tự biến động giá/lượng/cơ cấu ở `4-accounting/05-variance-analysis.md`), nhưng ở đây ta dùng cho doanh thu và đơn hàng đa chiều.

#### 2.2.3. Biểu đồ cầu (Bridge / Waterfall)

Biểu đồ thác nước vẽ từ doanh thu kỳ gốc, cộng/trừ lần lượt từng nguyên nhân, đến doanh thu kỳ sau. Mỗi bậc là một số hạng của phép phân rã, nên người xem thấy ngay "mất tiền ở đâu". Cách vẽ trong Excel/Sheets/Power BI nằm ở file 05; ở đây cần nhớ **nguyên tắc**: các bậc phải cộng đúng bằng tổng chênh lệch (cầu "đóng"), nếu không là phân rã sai.

### 2.3. Drill-down, roll-up và so sánh nhóm (Segment comparison)

**Drill-down** là đi từ tổng xuống chi tiết theo một chiều (cửa hàng → kênh → sản phẩm → giờ trong ngày); **roll-up** là chiều ngược lại. Quy trình chuẩn:

1. Chọn chiều có **phương sai lớn nhất** để cắt trước (cửa hàng hoặc kênh).
2. Tính **đóng góp vào tổng thay đổi** của từng nhóm (không chỉ % thay đổi của nhóm), vì nhóm nhỏ thay đổi 50% có thể chẳng đáng kể.
3. Đào tiếp nhóm đóng góp lớn nhất; dừng khi (a) nguyên nhân hành động được, hoặc (b) nhóm quá nhỏ để tin được.

| Nhóm | ΔDoanh thu | % đóng góp vào tổng thay đổi | % thay đổi của nhóm |
|---|---|---|---|
| Nhóm A | −44.059 | 108% | −21% |
| Nhóm B | −14.450 | 36% | −5% |
| Nhóm C | +17.850 | −44% | +13% |

(Số minh họa lấy từ Case 3.4: nhóm đóng góp chính không nhất thiết là nhóm giảm phần trăm sâu nhất.)

**Cái bẫy cắt lát**: mỗi lần cắt thêm chiều, số mẫu mỗi ô giảm và số phép so sánh tăng, nên khả năng thấy "bất thường giả" tăng theo (mục 2.13).

### 2.4. Phân tích đóng góp theo tỷ trọng (Contribution & Share analysis)

Hai đại lượng hay bị nhầm:

- **Đóng góp vào thay đổi** = $\Delta R_i/\Delta R_{\text{tổng}}$: nhóm nào "giải thích" mức giảm tổng.
- **Tỷ suất thay đổi nội bộ** = $\Delta R_i/R_{0i}$: nhóm nào thay đổi mạnh theo cỡ của chính nó.

Tổng đóng góp có thể vượt 100% (khi có nhóm tăng bù lại), như bảng trên: 108% + 36% − 44% = 100%.

### 2.5. Nghịch lý Simpson và biến gây nhiễu (Confounder)

#### 2.5.1. Hiện tượng

Một xu hướng xuất hiện ở dữ liệu gộp có thể biến mất hoặc đảo chiều khi tách theo nhóm. Nguyên nhân: **trọng số của các nhóm khác nhau giữa hai đối tượng so sánh**. Ví dụ kinh điển ở Đại học California, Berkeley (Case 3.3): tỷ lệ trúng tuyển gộp của nam cao hơn nữ rất rõ, nhưng trong từng khoa, nữ không thua và ở nhiều khoa còn nhỉnh hơn - vì nữ nộp nhiều hơn vào khoa có tỷ lệ nhận thấp.

#### 2.5.2. Công thức nhìn bản chất

Tỷ lệ gộp là trung bình có trọng số của tỷ lệ theo nhóm:

$$r_{\text{gộp}}=\sum_k w_k\, r_k, \qquad w_k=\frac{n_k}{N}$$

Hai đối tượng A và B có thể có $r_{kA}\ge r_{kB}$ ở mọi nhóm $k$ nhưng $r_{\text{gộp},A}<r_{\text{gộp},B}$ nếu $w_{kA}$ dồn vào nhóm có $r_k$ thấp. Cách xử lý: **chuẩn hóa theo cùng một trọng số** (direct standardization) để so sánh "táo với táo".

#### 2.5.3. Khi nào dùng số gộp, khi nào dùng số theo nhóm?

Không có quy tắc toán học để quyết; phải dựa vào **cấu trúc nhân quả**. Nếu nhóm là *biến gây nhiễu* (xuất hiện trước cả nguyên nhân và kết quả, như mùa vụ, khu vực) thì nên kiểm soát. Nếu nhóm là *biến trung gian* (nằm trên đường nhân quả: ví dụ khuyến mãi → tăng khách → tăng doanh thu) thì kiểm soát sẽ xóa mất hiệu ứng thật. Đây là lý do chẩn đoán cần hiểu nghiệp vụ, không chỉ toán.

### 2.6. Phân rã chênh lệch kiểu Oaxaca-Blinder (mức khái niệm)

**Vấn đề**: chi nhánh A có tỷ lệ chuyển đổi cao hơn B. Do A có nhiều khách "dễ mua" hơn (khác cơ cấu), hay do A *bán giỏi hơn* trên từng loại khách (khác hiệu quả)? Câu trả lời quyết định ta nên đổi **vị trí/khách mục tiêu** hay đổi **kỹ năng/quy trình**.

Phiên bản hai nhóm, trung bình có trọng số (còn gọi phân rã Kitagawa 1955, dạng đơn giản của Oaxaca-Blinder):

$$r_A-r_B=\underbrace{\sum_k (s_{kA}-s_{kB})\,\tfrac{r_{kA}+r_{kB}}{2}}_{\text{Khác cơ cấu (explained)}}+\underbrace{\sum_k \tfrac{s_{kA}+s_{kB}}{2}\,(r_{kA}-r_{kB})}_{\text{Khác tỷ lệ trong nhóm (unexplained)}}$$

Dạng đầy đủ của Oaxaca-Blinder dùng hồi quy: $\bar y_A-\bar y_B=(\bar X_A-\bar X_B)'\beta_B+\bar X_A'(\beta_A-\beta_B)$; phần thứ hai gom cả hệ số khác biệt lẫn biến không quan sát được, nên **"unexplained" không đồng nghĩa với "kỹ năng tốt hơn" hay "phân biệt đối xử"** - nó chỉ là phần dư chưa được các biến đã có giải thích. Ví dụ số ở mục 3.4 (Bước 7).

### 2.7. Phân tích phễu (Funnel Analysis) và điểm rơi

**Vấn đề**: doanh thu là kết quả của chuỗi bước (thấy → vào → chọn → trả tiền). Mất khách xảy ra ở bước nào quyết định can thiệp vào đâu: quảng cáo, bố trí cửa hàng, giao diện đặt món, hay thanh toán.

| Bước | Số lượng | Tỷ lệ chuyển từ bước trước | Tỷ lệ rơi |
|---|---|---|---|
| Qua cửa (đếm tay/cảm biến) | 30.000 | - | - |
| Vào quán | 2.700 | 9,0% | 91,0% |
| Mua | 2.417 | 89,5% | 10,5% |

Quy tắc đọc:

1. **Điểm rơi lớn nhất chưa chắc là điểm sửa được nhiều nhất**: 91% khách qua cửa không vào là bình thường với cửa hàng phố; mục tiêu là *so với kỳ trước/đối thủ*, không phải so với 100%.
2. So **cùng bước, hai kỳ** để biết bước nào thay đổi: phễu Q7 tháng 10 (21.000 → 2.000 → 1.794) cho thấy tỷ lệ vào quán tăng (9,0% → 9,52%) và tỷ lệ mua giữ nguyên (89,5% → 89,7%) - mất khách hoàn toàn ở **bước đầu** (lượng người qua cửa), không phải ở sức hấp dẫn quán.
3. Phễu đa kênh cần **thống nhất định nghĩa "cùng một người"** (cookie, số điện thoại, Zalo ID); phân tích trên dữ liệu cá nhân phải tuân thủ quy định bảo vệ dữ liệu (mục 4.4).

Công thức ước lượng đóng góp theo bước (phễu nhân): xem 2.11 (Shapley).

### 2.8. Phát hiện bất thường (Anomaly Detection): z-score, IQR, biểu đồ kiểm soát

#### 2.8.1. Vấn đề: khi nào một biến động là "tín hiệu", khi nào là "nhiễu"?

Doanh thu ngày nào cũng dao động. Nếu phản ứng với mọi dao động, ta "chữa" nhiễu và làm hệ thống rối thêm (W. Edwards Deming gọi là *tampering*). Nếu không phản ứng với tín hiệu thật, ta mất thời gian quý giá. Hai họ công cụ giúp phân biệt:

| Công cụ | Công thức | Cờ báo khi | Điểm mạnh | Điểm yếu |
|---|---|---|---|---|
| **z-score** | $z=\dfrac{x-\mu}{\sigma}$ | $\lvert z\rvert>3$ (hoặc 2,5) | Dễ hiểu, hợp dữ liệu gần chuẩn | $\mu,\sigma$ bị chính ngoại lệ kéo lệch ("masking") |
| **IQR (Tukey, 1977)** | $[Q_1-1{,}5\,\text{IQR},\; Q_3+1{,}5\,\text{IQR}]$ | Ngoài hàng rào | Bền với ngoại lệ, không cần giả định chuẩn | Dữ liệu ít điểm → hàng rào lỏng/chặt thất thường |
| **Biểu đồ kiểm soát cá nhân (Shewhart)** | $\bar x\pm 3\sigma$ + luật chạy (run rules) | Điểm vượt giới hạn hoặc chuỗi bất thường | Bắt cả dịch chuyển nhỏ kéo dài | Cần kỳ gốc "ổn định" để tính giới hạn |

> **Tại sao $3\sigma$**: với phân phối chuẩn, xác suất một điểm ngẫu nhiên nằm ngoài $\pm3\sigma$ chỉ ≈ 0,27% (khoảng 1 điểm trong 370). Shewhart (1924) chọn $3\sigma$ như điểm cân bằng thực dụng giữa báo động giả và bỏ sót, không phải "định luật tự nhiên".

#### 2.8.2. Ví dụ nhỏ cho thấy hiện tượng "masking"

Mười số lượt đơn: 12, 13, 14, 15, 15, 16, 16, 17, 18, 45. Trung bình = 18,1; độ lệch chuẩn mẫu = 9,62 → $z$ của 45 chỉ **2,80** (không vượt 3, bị "che" vì chính 45 làm $\sigma$ phình ra). Nếu tính $\mu,\sigma$ trên 9 điểm còn lại, $z=15{,}7$. Dùng IQR: $Q_1=14{,}25$, $Q_3=16{,}75$, IQR = 2,5 → hàng rào trên = 20,5 → 45 bị cờ ngay. **Bài học**: tính ngưỡng trên kỳ gốc "sạch" hoặc dùng thước đo bền (IQR, MAD), đừng tính trên dữ liệu đã chứa sự cố.

#### 2.8.3. Mã Python (đã chạy, numpy 1.26 / scipy 1.17) - dữ liệu giả lập, seed 42

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(42)
base = rng.poisson(80, 30)                                   # Tháng 9: ~80 đơn/ngày, Q7 tại quán
oct_ = np.concatenate([rng.poisson(80, 10), rng.poisson(48, 21)])  # Tháng 10: từ ngày 11 giảm còn ~48

mu, sd = base.mean(), base.std(ddof=1)                       # 80,57 ; 7,07
ucl, lcl = mu + 3 * sd, mu - 3 * sd                          # 101,79 ; 59,34
z = (oct_ - mu) / sd
print("ngày đầu tiên |z|>3:", np.argmax(np.abs(z) > 3) + 1)  # 11  (z = -5,7)

q1, q3 = np.percentile(base, [25, 75])                       # 77 ; 86,5
lo, hi = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)          # 62,75 ; 100,75
print("IQR cờ ngày:", [i + 1 for i, v in enumerate(oct_) if v < lo or v > hi])

# luật chạy: 8 ngày liên tiếp cùng một phía so với đường tâm
run, first = 0, None
for i, v in enumerate(oct_):
    run = run + 1 if v < mu else 0
    if run == 8 and first is None:
        first = i + 1
print("8 ngày liên tiếp dưới TB, ngày thứ", first)           # 17

print(stats.ttest_ind(oct_[10:], base, equal_var=False))     # t = -16,54 ; p ≈ 1,7e-20
```

Kết quả: giới hạn kiểm soát [59,3; 101,8]. Ngày 11 (40 đơn, $z=-5{,}7$) vượt giới hạn dưới ngay lập tức; luật "8 ngày liên tiếp dưới đường tâm" chỉ cho tín hiệu muộn hơn (ngày 17) - đó là lý do biểu đồ kiểm soát dùng *cả hai* kiểu luật. Ngày 4 tháng 10 (62 đơn, $z=-2{,}6$) bị IQR gắn cờ nhưng nằm trong giới hạn $3\sigma$: ví dụ một **báo động giả nhẹ** của IQR khi kỳ gốc có độ phân tán nhỏ. Trung bình ngày 11-31 tháng 10 là 47,8 đơn so với 80,6 của tháng 9; kiểm định Welch cho $p\approx1{,}7\times10^{-20}$ - rất khó là ngẫu nhiên (ý nghĩa thống kê, **không phải bằng chứng về nguyên nhân**).

#### 2.8.4. Với dữ liệu có mùa vụ

Cuối tuần luôn đông hơn ngày thường nên z-score trên toàn chuỗi sẽ báo sai. Cách làm: (i) so cùng thứ trong tuần; (ii) chia cho hệ số mùa (xem file 03); (iii) kiểm tra phần dư sau khi trừ mùa vụ và xu hướng. Mô hình dự báo ở file 03 và `6-operations-management/07-forecasting.md` cung cấp "giá trị kỳ vọng" để so; file này chỉ dùng cho bước "đã lệch bao nhiêu so với kỳ vọng".

### 2.9. Phân tích cohort và phân bổ đóng góp kênh (Attribution) cơ bản

#### 2.9.1. Cohort (nhóm theo thời điểm gia nhập)

**Vấn đề**: tỷ lệ khách quay lại toàn công ty giảm có thể do (a) khách mới đến dồn dập (nhiều khách mới thì tỷ lệ "đã quay lại" bị pha loãng), hay (b) chất lượng giữ chân thật sự tệ đi. Cohort tách (a) khỏi (b) bằng cách so khách cùng "tuổi" ở cùng thời điểm.

Bảng giữ chân theo tháng gia nhập (số khách thanh toán trong tháng, số liệu giả định minh họa):

| Cohort (tháng đầu mua) | Quy mô | Tháng +1 | Tháng +2 | Tháng +3 |
|---|---|---|---|---|
| T7 | 400 | 168 (42,0%) | 124 (31,0%) | 104 (26,0%) |
| T8 | 420 | 168 (40,0%) | 126 (30,0%) | 105 (25,0%) |
| T9 | 450 | 184 (40,9%) | 130 (28,9%) | - |
| T10 | 380 | 114 (30,0%) | - | - |

Cohort T10 giữ chân ở tháng +1 chỉ 30,0% so với 40-42% các cohort trước: tín hiệu **cụ thể theo cohort** - gợi ý nguyên nhân gắn với *thời điểm khách đến* (ví dụ chiến dịch mua khách bằng voucher lớn trong T10 thu hút nhóm "săn ưu đãi"), không phải suy giảm đồng loạt toàn hệ thống. Chi tiết CLV/RFM ở `2-marketing-management/03-customer-lifetime-value.md`; ở đây chỉ dùng cohort làm công cụ chẩn đoán.

#### 2.9.2. Phân bổ đóng góp kênh (Attribution)

Một đơn hàng có thể đi qua nhiều điểm chạm (Facebook → Zalo → mua tại quán). Ba quy tắc cơ bản:

| Quy tắc | Cách chia | Thiên lệch |
|---|---|---|
| Last-touch | 100% cho điểm chạm cuối | Đánh giá cao kênh "chốt" (Zalo, tìm kiếm thương hiệu), coi nhẹ kênh tạo nhận biết |
| First-touch | 100% cho điểm chạm đầu | Ngược lại |
| Linear | Chia đều | Không phân biệt vai trò |

Ví dụ 4 hành trình: [FB, Zalo, Tại quán], [TikTok, FB], [Google, FB, Zalo], [FB]. Last-touch: FB 2, Zalo 1, Tại quán 1; First-touch: FB 2, TikTok 1, Google 1; Linear: FB 2,17, Zalo 0,67, TikTok 0,5, Tại quán 0,33, Google 0,33. **Facebook đứng đầu ở cả ba quy tắc, nhưng Zalo "biến mất" khi dùng first-touch và TikTok "biến mất" khi dùng last-touch.** Phân bổ không phải sự thật khách quan mà là quy ước kế toán cho đóng góp; muốn biết **tác động nhân quả thật** của một kênh phải dùng thí nghiệm (tắt kênh ở một vùng/nhóm, file 08), không phải quy tắc phân bổ.

### 2.10. Công cụ định tính có cấu trúc: 5 Whys và Ishikawa

Số liệu cho biết *ở đâu* và *bao nhiêu*; hai công cụ này giúp đặt **giả thuyết về cơ chế** để kiểm chứng.

#### 2.10.1. 5 Whys (ví dụ Q7)

| Cấp | Câu hỏi | Trả lời (giả thuyết) | Kiểm chứng bằng |
|---|---|---|---|
| 1 | Vì sao doanh thu Q7 giảm 21%? | Số đơn tại quán giảm 26% | Bảng PVM (Case 3.4) |
| 2 | Vì sao đơn tại quán giảm? | Ít người qua cửa (-30%), tỷ lệ vào và mua không đổi | Phễu 2.7 |
| 3 | Vì sao ít người qua cửa? | Từ ngày 11 có rào chắn thi công | Nhật ký/ảnh/hỏi nhân viên; ngày bắt đầu khớp với điểm gãy |
| 4 | Vì sao ta không biết sớm? | Chỉ xem báo cáo tuần, không có cảnh báo ngày | Lịch sử báo cáo |
| 5 | Vì sao không có cảnh báo? | Chưa có biểu đồ kiểm soát/ngưỡng cảnh báo | Hành động: dựng cảnh báo (mục 4.2) |

Lưu ý: 5 Whys có thể cho ra "gốc" khác nhau tùy người hỏi, và không có cơ chế kiểm tra nhiều nhánh nguyên nhân cùng lúc. Vì vậy phải **ghép với số liệu ở mỗi cấp** (cột cuối), không chỉ đồng thuận bằng miệng.

#### 2.10.2. Ishikawa (xương cá) cho một vấn đề hoạt động

```
 Con người           Quy trình            Nguyên liệu/Sản phẩm
   │ nhân viên mới     │ đổi ca             │ đổi nhà cung cấp
   │ thiếu đào tạo     │ SOP thay đổi       │ chất lượng không đều
   └────────┐          └─────────┐          └───────┐
            ▼                    ▼                  ▼
  ═══════════════════════════════════════════════════════►  Điểm đánh giá
            ▲                    ▲                  ▲       giảm 4,6 → 4,2
   ┌────────┘          ┌─────────┘          ┌───────┘
   │ máy pha cũ        │ POS ghi sai        │ rào chắn, mưa
   │ lỗi thiết bị      │ cách đếm đơn       │ đối thủ mở mới
 Thiết bị             Đo lường            Môi trường
```

Dùng xương cá để **liệt kê** giả thuyết, rồi mỗi nhánh gán *một phép kiểm* (số liệu nào bác bỏ được nhánh này?). Nhánh nào không có phép kiểm thì xếp cuối.

### 2.11. Ước lượng đóng góp của từng yếu tố (Contribution Estimation)

#### 2.11.1. Vấn đề với phép nhân

Khi $Y=T\cdot E\cdot B$ (lưu lượng × tỷ lệ vào × tỷ lệ mua), nhiều yếu tố đổi cùng lúc nên chênh lệch có **thành phần tương tác**: không có cách duy nhất để chia "đóng góp riêng" cho từng yếu tố. Ba lựa chọn:

| Cách | Ý tưởng | Nhược điểm |
|---|---|---|
| Thay lần lượt (sequential) | Đổi từng yếu tố theo thứ tự cố định | Kết quả phụ thuộc thứ tự |
| Logarit | $\ln(Y_1/Y_0)=\sum\ln(x_{1}/x_{0})$ rồi chia tỷ lệ | Cần giá trị dương; chia đều phần tương tác |
| **Shapley** (Lloyd Shapley, 1953, lý thuyết trò chơi hợp tác) | Lấy trung bình mức đóng góp biên của yếu tố trên **mọi thứ tự** có thể | Với $n$ yếu tố có $n!$ thứ tự; vẫn là quy ước công bằng, không phải nhân quả |

Với 3 yếu tố, Shapley chỉ cần 6 thứ tự nên tính tay/Excel được. Tính chất hấp dẫn: tổng đóng góp **đúng bằng** tổng chênh lệch và các yếu tố đối xứng nhận phần như nhau.

#### 2.11.2. Mã Python (đã chạy) - đóng góp vào thay đổi số đơn của Q7 tại quán

```python
import itertools

base = (30000, 2700/30000, 2417/2700)    # (người qua cửa, tỷ lệ vào, tỷ lệ mua) tháng 9
new  = (21000, 2000/21000, 1794/2000)    # tháng 10
f = lambda T, E, B: T * E * B
names = ["qua cửa", "tỷ lệ vào", "tỷ lệ mua"]
shap = dict.fromkeys(names, 0.0)
for perm in itertools.permutations(range(3)):
    cur = list(base)
    for i in perm:
        before = f(*cur); cur[i] = new[i]
        shap[names[i]] += (f(*cur) - before) / 6
print(shap, sum(shap.values()))   # qua cửa -747,0 ; vào +119,7 ; mua +4,3 ; tổng -623
```

Kết quả: tổng thay đổi −623 đơn = −747,0 (lưu lượng) + 119,7 (tỷ lệ vào) + 4,3 (tỷ lệ mua). Lưu lượng "giải thích" 120% mức giảm; hai yếu tố còn lại bù một phần nhỏ.

#### 2.11.3. Hồi quy đa biến để tách đóng góp

Khi có nhiều driver liên tục (giá, quảng cáo, thời tiết, ngày lễ), hồi quy tuyến tính $y=\beta_0+\beta_1x_1+\dots+\varepsilon$ cho "hiệu ứng của $x_1$ khi giữ các biến khác không đổi". Giá trị chẩn đoán nằm ở việc đưa biến gây nhiễu vào mô hình (ví dụ mùa vụ ở mục 2.13.1). Lý thuyết hồi quy, kiểm tra giả định, đa cộng tuyến ở file 06; ước lượng độ co giãn giá ở `8-ECONOMICS/02-elasticity.md`.

### 2.12. Kiểm tra giả thuyết bằng dữ liệu

#### 2.12.1. Chọn phép kiểm theo loại dữ liệu

| Câu hỏi chẩn đoán | Dữ liệu | Phép kiểm gợi ý |
|---|---|---|
| Doanh thu/đơn trung bình hai kỳ khác nhau thật không? | Liên tục, 2 nhóm | Welch t-test (hoặc Mann-Whitney nếu lệch nhiều) |
| Tỷ lệ chuyển đổi hai kênh khác nhau thật không? | Tỷ lệ | Kiểm định hai tỷ lệ / chi-bình phương |
| Cơ cấu khách thay đổi giữa hai kỳ? | Đếm theo nhóm | Chi-bình phương độc lập |
| Có điểm gãy tại một ngày? | Chuỗi thời gian | So trước/sau điểm gãy, biểu đồ kiểm soát, hồi quy có biến "sau" |

#### 2.12.2. Ba nguyên tắc khi dùng p-value trong chẩn đoán

1. **p thấp không nói nguyên nhân là gì**, chỉ nói "khó là nhiễu ngẫu nhiên".
2. **Luôn báo kèm độ lớn hiệu ứng** (−32,8 đơn/ngày, khoảng tin cậy), không chỉ p.
3. **Khai báo trước giả thuyết** càng nhiều càng tốt; giả thuyết sinh ra sau khi nhìn dữ liệu chỉ là *gợi ý* cần kiểm trên dữ liệu mới hoặc thí nghiệm.

Chi tiết về khoảng tin cậy, sức mạnh kiểm định, đa so sánh: file 06 và file 08.

### 2.13. Các sai lầm điển hình

#### 2.13.1. Quy kết nhân quả từ tương quan

Ví dụ mô phỏng (seed 7, 104 tuần, hiệu ứng thật của quảng cáo = 0):

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(7)
n = 104
season = np.sin(np.linspace(0, 4 * np.pi, n))            # mùa vụ 2 năm
ad  = 50 + 20 * season + rng.normal(0, 5, n)             # chi quảng cáo (triệu đ): chi nhiều vào mùa cao điểm
rev = 300 + 60 * season + rng.normal(0, 12, n)           # doanh thu (triệu đ): KHÔNG phụ thuộc ad
print(np.corrcoef(ad, rev)[0, 1])                        # 0,925

def ols(X, y):
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    r = y - X @ b; s2 = r @ r / (len(y) - X.shape[1])
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    return b, 2 * stats.t.sf(np.abs(b / se), len(y) - X.shape[1])

print(ols(np.c_[np.ones(n), ad], rev))                   # hệ số ad = 2,65 ; p ~ 9e-45
print(ols(np.c_[np.ones(n), ad, season], rev))           # hệ số ad = 0,15 ; p = 0,52
```

Hồi quy đơn cho thấy "mỗi triệu quảng cáo thêm 2,65 triệu doanh thu, p cực nhỏ", sai hoàn toàn. Khi đưa mùa vụ vào mô hình, hệ số quảng cáo về 0,15 và p = 0,52: không còn bằng chứng. Hiệu ứng này quen thuộc trong marketing: ngân sách thường *được tăng vào đúng lúc nhu cầu tăng*.

#### 2.13.2. Đào dữ liệu và p-hacking

Mô phỏng 20 phân khúc, mỗi phân khúc hai nhóm 150 người từ **cùng một phân phối** (seed 2026): nhỏ nhất $p=0{,}039$ - có đúng 1 phân khúc "có ý nghĩa" dù không có hiệu ứng nào.

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(2026)
ps = []
for _ in range(20):
    a = rng.normal(100, 20, 150); b = rng.normal(100, 20, 150)
    ps.append(stats.ttest_ind(a, b, equal_var=False).pvalue)
ps = np.array(ps)
print(ps.min(), (ps < .05).sum(), 0.05 / 20, 1 - 0.95**20)   # 0,039 ; 1 ; 0,0025 ; 0,642
```

Xác suất ít nhất một lần dương tính giả với 20 phép thử độc lập là 64,2%. Cách chữa: (i) **hiệu chỉnh đa so sánh** (Bonferroni: ngưỡng 0,05/20 = 0,0025 - phân khúc "p = 0,039" không qua); (ii) **tách mẫu**: khám phá trên một nửa, kiểm lại trên nửa kia; (iii) ghi nhật ký mọi lát cắt đã thử; (iv) với quyết định lớn, chạy thí nghiệm (file 08).

#### 2.13.3. Danh sách lỗi khác

| Lỗi | Biểu hiện | Cách tránh |
|---|---|---|
| **Survivorship bias** (thiên lệch người sống sót) | Phân tích chỉ khách còn hoạt động, "khách rất hài lòng" | Đưa cả khách rời bỏ vào mẫu |
| **Hồi quy về trung bình** | Chi nhánh tệ nhất tháng này "cải thiện" tháng sau dù không làm gì | Dùng nhóm đối chứng; kiểm tra có biến động cực trị không |
| **Sai kỳ so sánh** | So tháng Tết với tháng thường | So cùng kỳ năm ngoái / điều chỉnh mùa vụ |
| **Gộp sai mức độ (ecological fallacy)** | Từ số liệu khu vực suy ra hành vi cá nhân | Nêu rõ đơn vị phân tích |
| **Dừng ở triệu chứng** | "Do thời tiết xấu" | Hỏi tiếp cơ chế và kiểm chứng |
| **Số nhỏ** | Kết luận từ 12 đơn | Báo kèm n, khoảng tin cậy; gộp nhóm |

### 2.14. Quan hệ với phân tích chênh lệch kế toán

| Khía cạnh | `4-accounting/05-variance-analysis.md` | File này |
|---|---|---|
| So sánh với | Tiêu chuẩn/ngân sách (standard cost) | Kỳ trước, nhóm khác, kỳ vọng thống kê |
| Đối tượng | Giá/lượng vật tư, nhân công, chi phí chung | Doanh thu, khách hàng, kênh, hành vi |
| Mục tiêu | Quy trách nhiệm theo trung tâm chi phí | Tìm nguyên nhân giải thích được bằng dữ liệu |
| Phương pháp | Công thức variance chuẩn theo chuẩn mực quản trị | PVM, drill-down, phễu, cohort, kiểm định |

Hai bộ công cụ bổ sung nhau: khi biến động lợi nhuận được truy về **giá vốn** hoặc **nhân công**, dùng tiếp variance accounting; khi truy về **lượng khách, cơ cấu bán, chuyển đổi**, dùng các công cụ trong file này.

---

## III. Case Studies thực tế

### 3.1. Case study thành công: John Snow và dịch tả London 1854 - chẩn đoán bằng so sánh nhóm

#### Bối cảnh
Năm 1854 London có dịch tả. Quan điểm chủ đạo thời đó là bệnh lây qua "khí độc" (miasma). Bác sĩ John Snow nghi nguồn nước. Ông có hai thứ: bản đồ ca tử vong quanh phố Broad và một "thí nghiệm tự nhiên" - ở một số khu vực Nam London, hai công ty cấp nước (Southwark & Vauxhall, và Lambeth) cùng cấp cho các nhà trên cùng tuyến phố, nhưng nguồn lấy nước khác nhau (Southwark & Vauxhall lấy nước phía dưới điểm xả nước thải trên sông Thames; Lambeth chuyển điểm lấy nước lên thượng nguồn).

#### Số liệu (bảng của Snow, 1855; trích từ nguồn dưới, cần đối chiếu bản gốc)
| Nhà cung cấp nước | Số nhà | Tử vong do tả | Tử vong / 10.000 nhà |
|---|---|---|---|
| Southwark & Vauxhall | 40.046 | 1.263 | 315 |
| Lambeth | 26.107 | 98 | 37 |

#### Phân tích từng bước
1. **Tính tỷ lệ chuẩn hóa theo số nhà** (không so số ca thô vì quy mô khác nhau): $1.263/40.046\times10.000=315{,}4$; $98/26.107\times10.000=37{,}5$.
2. **Tỷ số**: $315{,}4/37{,}5\approx8{,}4$ lần.
3. **Loại giải thích cạnh tranh**: nếu "khí độc" hay mức sống là nguyên nhân thì hai nhóm sống xen kẽ cùng khu phố sẽ có tỷ lệ gần nhau. Snow lập luận vì hai công ty phục vụ nhà xen kẽ, khác biệt chủ yếu là **nguồn nước** - đây là *thiết kế so sánh* gần giống thí nghiệm, giảm confounder.
4. **Cơ chế hợp lý** ở bản đồ: nhiều ca quanh một máy bơm, và những trường hợp ngoại lệ (người ở xa nhưng uống nước máy bơm đó) được giải thích bằng thói quen dùng nước.

#### Diễn giải kinh doanh
Đây là hình mẫu của chẩn đoán: **chia nhóm theo giả thuyết nguyên nhân, so cùng chuẩn (trên 10.000 nhà), kiểm cơ chế và nhóm nhiễu**. SME làm tương tự khi so chi nhánh có/không có một yếu tố (có cảm biến khách, đổi nhà cung cấp, đổi công thức).

#### Bài học và hành động
- Luôn **chuẩn hóa** trước khi so (trên số nhà, trên 1.000 lượt khách).
- Nhóm so sánh càng giống nhau ở mọi thứ *trừ* yếu tố nghi vấn, bằng chứng càng mạnh.
- Cẩn trọng với giai thoại "gỡ tay cầm máy bơm chấm dứt dịch": dịch đã giảm sẵn trước đó, nên câu chuyện này thường bị đơn giản hóa.

*Nguồn: bảng số liệu của Snow trích tại [data8.datascience.uchicago.edu](https://data8.datascience.uchicago.edu/chapters/02/2/snow-s-grand-experiment) và [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7150208/table/t0010); John Snow, "Cholera and the Water Supply in the South Districts of London in 1854" (Project Gutenberg). Truy cập 12/2026.*

### 3.2. Case study thất bại: Google Flu Trends - tương quan trong mẫu không bảo đảm đúng ngoài mẫu

#### Bối cảnh
Google Flu Trends (GFT) ước tính mức độ cúm từ tần suất tìm kiếm, nhằm theo dõi nhanh hơn báo cáo của CDC. Lazer, Kennedy, King, Vespignani ("The Parable of Google Flu: Traps in Big Data Analysis", *Science* 343, 14/3/2014, tr. 1203-1205) chỉ ra các sai số lớn: theo bài đó và các bài tường thuật, mùa 2011-2012 GFT ước tính vượt hơn 50%, mùa 2012-2013 dự đoán số lượt khám cúm cao hơn **hơn gấp đôi** số liệu CDC. Nhóm tác giả quy cho "big data hubris" (tin dữ liệu lớn thay thế được dữ liệu truyền thống) và "algorithm dynamics" (bản thân thuật toán và hành vi tìm kiếm thay đổi theo thời gian).

#### Mô phỏng minh họa (không phải dữ liệu GFT; seed 5)
Để thấy cơ chế, ta mô phỏng 156 tuần: 104 tuần huấn luyện, 52 tuần kiểm tra. Truy vấn ban đầu tỷ lệ với số ca cúm; từ tuần 105, một đợt truyền thông "hoảng cúm" làm truy vấn tăng (+30 điểm) vào mùa cao điểm mà số ca không tăng.

```python
import numpy as np
rng = np.random.default_rng(5)
w = np.arange(156)
flu = 100 + 80*np.maximum(0, np.sin(2*np.pi*w/52 - 1.0))**2 + rng.normal(0, 5, 156)
qry = 0.5*flu + rng.normal(0, 4, 156)
qry[104:] += np.where((w[104:] % 52 >= 10) & (w[104:] % 52 <= 30), 30, 0)   # nhiễu hành vi
tr, te = slice(0, 104), slice(104, 156)
X = np.c_[np.ones(104), qry[tr]]
b = np.linalg.lstsq(X, flu[tr], rcond=None)[0]
pred = np.c_[np.ones(52), qry[te]] @ b
print(np.corrcoef(qry[tr], flu[tr])[0,1], np.corrcoef(qry[te], flu[te])[0,1])   # 0,959 ; 0,940
print(np.mean(abs(X @ b - flu[tr]) / flu[tr]), np.mean(abs(pred - flu[te]) / flu[te]))  # 5,4% ; 18,3%
print(pred.mean() / flu[te].mean(), pred.max() / flu[te].max())                  # 1,18 ; 1,31
```

#### Phân tích từng bước
1. Trong mẫu huấn luyện, tương quan 0,959 và sai số trung bình 5,4% - mô hình "rất đẹp".
2. Ngoài mẫu, tương quan vẫn 0,940 (nên nhìn hệ số tương quan *không* cảnh báo được), nhưng sai số lên 18,3% và dự đoán trung bình cao hơn thực tế 18%, đỉnh cao hơn 31%.
3. Nguyên nhân: mối quan hệ truy vấn - ca bệnh *không bất biến*; nó phụ thuộc truyền thông và cách công cụ gợi ý tìm kiếm.

#### Diễn giải kinh doanh
Tương quan cao trong lịch sử là điều kiện cần, không phải đủ, để dùng làm chỉ báo nguyên nhân hay dự báo. Với SME: lượt tìm kiếm thương hiệu, lượt xem Fanpage... tương quan với doanh thu lúc này không bảo đảm còn đúng khi nền tảng đổi thuật toán.

#### Bài học và hành động
- Kiểm tra mô hình trên **dữ liệu kỳ sau** (out-of-sample), không chỉ trong mẫu.
- Luôn **neo vào chỉ số gốc** (doanh thu thật, đơn thật) và theo dõi sai lệch định kỳ.
- Cẩn thận khi chỉ báo thay thế bị chính hành vi người dùng/nền tảng làm lệch.

*Nguồn: Lazer et al., Science 2014 ([bản Harvard DASH](https://dash.harvard.edu/handle/1/12016836); tường thuật [MIT Technology Review](https://www.technologyreview.com/2014/04/23/173144/mistaken-analysis/)). Tra 12/2026. Số liệu trong khối mã là mô phỏng.*

### 3.3. Case study quốc tế: Nghịch lý Simpson ở tuyển sinh sau đại học UC Berkeley (mùa tuyển 1973)

#### Bối cảnh
Bickel, Hammel và O'Connell (*Science*, 1975) phân tích dữ liệu tuyển sinh sau đại học của Berkeley khi nhà trường bị nghi ngờ thiên vị nam giới. Dữ liệu dưới đây là 6 khoa lớn nhất, theo bộ dữ liệu `UCBAdmissions` thường được phân phối cùng R (số liệu tôi nhập theo bộ dữ liệu phổ biến, chưa đối chiếu lại với bài gốc trong phiên soạn này).

#### Số liệu
| Khoa | Nam nộp | Nam nhận | % nam | Nữ nộp | Nữ nhận | % nữ | Nữ chiếm % hồ sơ |
|---|---|---|---|---|---|---|---|
| A | 825 | 512 | 62,1 | 108 | 89 | 82,4 | 11,6 |
| B | 560 | 353 | 63,0 | 25 | 17 | 68,0 | 4,3 |
| C | 325 | 120 | 36,9 | 593 | 202 | 34,1 | 64,6 |
| D | 417 | 138 | 33,1 | 375 | 131 | 34,9 | 47,3 |
| E | 191 | 53 | 27,7 | 393 | 94 | 23,9 | 67,3 |
| F | 373 | 22 | 5,9 | 341 | 24 | 7,0 | 47,8 |
| **Gộp** | **2.691** | **1.198** | **44,5** | **1.835** | **557** | **30,4** | |

#### Phân tích từng bước
1. **Số gộp**: nam 1.198/2.691 = 44,5%; nữ 557/1.835 = 30,4%; chênh 14,1 điểm %. Kiểm định chi-bình phương trên bảng gộp: $\chi^2=92{,}2$, $p\approx7{,}8\times10^{-22}$ - khác biệt "cực kỳ có ý nghĩa".
2. **Theo từng khoa**: nữ có tỷ lệ nhận cao hơn ở 4/6 khoa (A, B, D, F), thấp hơn ở C và E, nhưng chênh nhỏ ở các khoa này.
3. **Cơ chế**: nữ nộp nhiều vào khoa C-F (47-67% hồ sơ) là các khoa tỷ lệ nhận thấp; nam nộp nhiều vào A, B (tỷ lệ nhận 62-63%).
4. **Chuẩn hóa**: dùng cùng trọng số (tổng hồ sơ mỗi khoa) cho cả hai giới: tỷ lệ nhận chuẩn hóa nam = 38,7%, nữ = 43,0% - nữ cao hơn 4,3 điểm %.

#### Diễn giải kinh doanh
Số gộp cho một câu chuyện, số theo nhóm cho câu chuyện ngược lại. Cách đọc đúng: khác biệt gộp phần lớn do **lựa chọn khoa** (cơ cấu), không phải do cách từng khoa đối xử với hồ sơ. Lưu ý quan trọng: kết luận này chỉ chuyển câu hỏi sang "vì sao nữ và nam chọn khoa khác nhau" - nó không chứng minh không có bất bình đẳng ở khâu trước đó.

#### Bài học và hành động
- Trước khi so tỷ lệ gộp giữa hai nhóm (kênh, chi nhánh, khách mới/cũ), **luôn so sánh cơ cấu** của chúng.
- Chuẩn hóa theo trọng số chung để so công bằng.
- Chọn "gộp hay tách" dựa trên cấu trúc nhân quả (mục 2.5.3).

### 3.4. Case study SME Việt Nam (giả định minh họa): chuỗi trà - cà phê "Mộc Trà" giảm doanh thu 6,2% trong tháng 10

#### Bối cảnh
"Mộc Trà" là chuỗi giả định ba cửa hàng (Q1, Q7, Thủ Đức - TD), mỗi nơi bán tại quán và qua app giao hàng. Doanh thu tháng 10 giảm so với tháng 9. Chủ chuỗi định giảm giá toàn hệ thống và tăng quảng cáo. Kế toán đề nghị chẩn đoán trước. Toàn bộ dữ liệu dưới đây là **giả lập** (seed 42 cho chuỗi theo ngày; bảng tháng nhập tay), đơn vị tiền: nghìn đồng.

#### Dữ liệu
| Cửa hàng | Kênh | Đơn T9 | Giá TB T9 | Đơn T10 | Giá TB T10 | Doanh thu T9 | Doanh thu T10 |
|---|---|---|---|---|---|---|---|
| Q1 | Tại quán | 3.000 | 62 | 2.900 | 61 | 186.000 | 176.900 |
| Q1 | App giao | 1.500 | 78 | 1.450 | 77 | 117.000 | 111.650 |
| Q7 | Tại quán | 2.417 | 55 | 1.794 | 54 | 132.935 | 96.876 |
| Q7 | App giao | 1.100 | 70 | 1.000 | 69 | 77.000 | 69.000 |
| TD | Tại quán | 1.600 | 50 | 1.650 | 50 | 80.000 | 82.500 |
| TD | App giao | 900 | 66 | 1.150 | 65 | 59.400 | 74.750 |
| **Tổng** | | **10.517** | **62,03** | **9.944** | **61,51** | **652.335** | **611.676** |

#### Bước 0 - Kiểm tra dữ liệu
Giả định: tổng doanh thu POS đã đối chiếu với hóa đơn điện tử và sao kê, lệch dưới 1%; không có ngày thiếu hay đơn trùng (mục 2.1).

#### Bước 1 - Mô tả biến động
$\Delta R = 611.676-652.335=-40.659$ nghìn (≈ −40,7 triệu đồng), tức −6,23%. Số đơn giảm từ 10.517 xuống 9.944 (−5,45%); giá trị đơn trung bình giảm nhẹ từ 62,03 xuống 61,51 nghìn (−0,83%).

#### Bước 2 - Phân rã Giá - Lượng - Cơ cấu
Dùng công thức mục 2.2.2:

```python
import numpy as np
q0 = np.array([3000, 1500, 2417, 1100, 1600, 900], float)
p0 = np.array([62, 78, 55, 70, 50, 66], float)
q1 = np.array([2900, 1450, 1794, 1000, 1650, 1150], float)
p1 = np.array([61, 77, 54, 69, 50, 65], float)
Q0, Q1 = q0.sum(), q1.sum()
R0, R1 = (q0*p0).sum(), (q1*p1).sum()
P0 = R0 / Q0
vol   = (Q1 - Q0) * P0                    # lượng
mix   = (q1 * p0).sum() - Q1 * P0         # cơ cấu
price = (q1 * (p1 - p0)).sum()            # giá
print(R1 - R0, vol, mix, price, vol + mix + price)
# -40659.0  -35541.3  3176.3  -8294.0  -40659.0
```

| Thành phần | Giá trị (nghìn đ) | % trong tổng thay đổi |
|---|---|---|
| Lượng ($(9.944-10.517)\times62{,}03$) | −35.541 | 87,4% |
| Cơ cấu | +3.176 | −7,8% |
| Giá (mỗi đơn rẻ hơn ~1 nghìn do voucher giả định) | −8.294 | 20,4% |
| **Tổng** | **−40.659** | **100%** |

Diễn giải: sụt giảm chủ yếu do **ít đơn** hơn, không phải do giá. Cơ cấu thậm chí giúp nhẹ vì lượng đơn dịch khỏi dòng giá thấp (Q7 tại quán, 55 nghìn/đơn) sang dòng giá cao hơn (TD app, 66). Giảm giá toàn hệ thống sẽ càng làm thành phần giá âm hơn mà không chữa được vấn đề lượng.

#### Bước 3 - Drill-down theo cửa hàng
| Cửa hàng | Doanh thu T9 | Doanh thu T10 | Δ | % đóng góp vào tổng thay đổi | % thay đổi nội bộ |
|---|---|---|---|---|---|
| Q1 | 303.000 | 288.550 | −14.450 | 35,5% | −4,8% |
| Q7 | 209.935 | 165.876 | −44.059 | 108,4% | −21,0% |
| TD | 139.400 | 157.250 | +17.850 | −43,9% | +12,8% |

Q7 một mình "giải thích" hơn 100% mức giảm; TD tăng bù lại. Vì vậy hành động "giảm giá toàn hệ thống" nhắm sai: Q1 ổn (−4,8%), TD đang tốt.

#### Bước 4 - Phễu của Q7 tại quán và đóng góp từng bước
Có cảm biến đếm người qua cửa:
| Bước | T9 | T10 | Thay đổi |
|---|---|---|---|
| Người qua cửa | 30.000 | 21.000 | −30,0% |
| Vào quán (tỷ lệ) | 2.700 (9,00%) | 2.000 (9,52%) | +0,52 điểm % |
| Mua (tỷ lệ) | 2.417 (89,5%) | 1.794 (89,7%) | +0,2 điểm % |

Shapley (mục 2.11.2): tổng −623 đơn = −747,0 (người qua cửa) + 119,7 (tỷ lệ vào) + 4,3 (tỷ lệ mua). Vấn đề **không nằm ở** sức hút của quán hay thao tác bán hàng mà ở **lượng khách tiếp cận**.

#### Bước 5 - Tìm thời điểm gãy
Theo mục 2.8.3: giới hạn kiểm soát [59,3; 101,8] từ dữ liệu tháng 9; ngày 11 tháng 10 có 40 đơn ($z=-5{,}7$) và liên tục thấp sau đó; 21 ngày sau đó trung bình 47,8 đơn so với 80,6 (−32,8 đơn/ngày; Welch $p\approx1{,}7\times10^{-20}$). Biến động *có điểm gãy rõ ràng tại ngày 11*, khớp với giả thuyết một sự kiện bên ngoài.

#### Bước 6 - Giả thuyết cơ chế và phép kiểm chéo
Giả thuyết (5 Whys, mục 2.10): từ ngày 11 có rào chắn thi công trước cửa Q7 làm khách đi bộ giảm. Phép kiểm chéo:
- Nếu nguyên nhân là chất lượng đồ uống hay giá, **kênh app của Q7** cũng phải giảm mạnh. Thực tế đơn app Q7 giảm 9,1% (1.100 → 1.000), nhẹ hơn nhiều so với −25,8% tại quán (cần thêm bước kiểm: có thể app cũng ảnh hưởng do giao hàng khó vào đường).
- Điểm gãy ngày 11 khớp với ngày thi công (cần xác nhận bằng nhật ký/ảnh/hỏi nhân viên; đây là giả thuyết còn chờ bằng chứng ngoài số liệu).

#### Bước 7 - Phân rã chênh lệch tỷ lệ chuyển đổi giữa hai chi nhánh (Oaxaca-style)
Để không đổ lỗi nhầm cho đội Q7: chuyển đổi app (xem menu → đặt đơn) của Q1 là 9,20% còn Q7 là 6,81%. Khách chia hai nhóm: văn phòng và vãng lai, với cơ cấu Q1 (60%/40%) và Q7 (30%/70%), tỷ lệ chuyển đổi Q1 (12,0%/5,0%) và Q7 (11,5%/4,8%) - **giả định minh họa**.

```python
import numpy as np
sA, rA = np.array([.6, .4]), np.array([.12, .05])    # Q1
sB, rB = np.array([.3, .7]), np.array([.115, .048])  # Q7
diff = sA @ rA - sB @ rB                              # 0,0239
expl = ((sA - sB) * (rA + rB) / 2).sum()              # 0,02055 (do cơ cấu khách)
unex = (((sA + sB) / 2) * (rA - rB)).sum()            # 0,00335 (trong từng nhóm)
print(diff, expl, unex, expl + unex)
```

Chênh 2,39 điểm %: 2,055 điểm (86%) do **cơ cấu khách** khác nhau (Q7 nhiều khách vãng lai), chỉ 0,335 điểm (14%) do khác tỷ lệ trong từng nhóm. Kết luận: đội Q7 không "bán kém"; vị trí/khách mục tiêu khác.

#### Bước 8 - Kết luận và hành động
| Phát hiện | Mức tin cậy | Hành động |
|---|---|---|
| Giảm do lượng, 87% | Cao (phép tính cộng đúng) | Không giảm giá đồng loạt |
| Q7 tại quán là gốc | Cao (số liệu) | Chỉ xử lý Q7 |
| Nguyên nhân là rào chắn thi công | Trung bình (giả thuyết khớp thời điểm, chưa chứng minh) | Xác minh hiện trường; làm biển báo, khuyến mãi mang đi, đẩy kênh app cho khu Q7 |
| TD app tăng +27,8% đơn nhờ chiến dịch | Thấp (chưa kiểm nhân quả) | Thử nghiệm có đối chứng trước khi nhân rộng |

**Bài học**: chẩn đoán 30 phút bằng bảng và vài dòng mã tránh được một đợt giảm giá toàn hệ thống (hạ thêm 1 nghìn/đơn trên 9.944 đơn là mất thêm khoảng 9,9 triệu đồng/tháng mà không chữa được vấn đề lượng) và chỉ rõ nơi đáng can thiệp.

---

## IV. Ứng dụng cho SME

### 4.1. Bản chẩn đoán 30 phút (khung dùng lại)
| Phút | Việc | Đầu ra |
|---|---|---|
| 0-5 | Xác định biến động, so với kỳ nào; kiểm tra dữ liệu | 1 dòng mô tả |
| 5-12 | Phân rã Lượng - Giá - Cơ cấu | Bảng 3 dòng |
| 12-20 | Drill-down cửa hàng/kênh/sản phẩm theo đóng góp | Bảng đóng góp |
| 20-25 | Phễu của nhóm nổi bật và tìm điểm gãy | Biểu đồ |
| 25-30 | Giả thuyết + phép kiểm + hành động | 3 dòng kết luận |

### 4.2. Hệ thống cảnh báo ngày (Google Sheets / Excel)
Cột A: ngày; B: số đơn. Tính z-score so với 28 ngày trước (cùng thứ nếu có mùa tuần):

```
C30: =AVERAGE(B2:B29)                  ' trung bình 28 ngày trước
D30: =STDEV.S(B2:B29)                  ' độ lệch chuẩn mẫu (Sheets: STDEV)
E30: =(B30-C30)/D30                    ' z-score
F30: =IF(ABS(E30)>3,"BÁO ĐỘNG",IF(ABS(E30)>2,"Theo dõi",""))
```
Gửi cảnh báo qua Zalo/Email bằng Apps Script hoặc dịch vụ tích hợp (chưa chạy thử trong phiên soạn). Tránh tự "dọn" ngoại lệ trong cửa sổ tính.

### 4.3. Nguồn dữ liệu của SME
| Nguồn | Dữ liệu chẩn đoán | Lưu ý |
|---|---|---|
| POS (KiotViet, Sapo, iPOS...) | Đơn, món, giờ, nhân viên | Xuất theo đơn, không chỉ báo cáo tổng |
| Hóa đơn điện tử | Đối chiếu doanh thu | Kiểm tra chênh lệch |
| App giao hàng | Đơn, đánh giá, hoàn | Tên khác nhau theo nền tảng, chuẩn hóa mã |
| Cảm biến/đếm người qua cửa | Đầu phễu | Có thể đếm tay 1 tuần để hiệu chỉnh |
| Zalo OA/Facebook/Google Analytics | Nguồn khách, chuyển đổi | Tính phân bổ có quy ước |

### 4.4. Dữ liệu cá nhân khi phân tích khách hàng
Phân tích cohort, phễu, attribution thường đụng đến dữ liệu cá nhân (số điện thoại, lịch sử mua). Theo hướng dẫn của dự án (cần đối chiếu văn bản hiện hành): Luật 91/2025/QH15 và Nghị định 356/2025 thay thế Nghị định 13/2023; xem [`9-business-law-and-ethics/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md). Nguyên tắc thực hành: (1) dùng dữ liệu **tổng hợp** khi đủ; (2) **bí danh hóa** (băm số điện thoại) trước khi đưa vào bảng phân tích; (3) chỉ dùng cho mục đích đã thông báo; (4) giới hạn quyền truy cập và thời gian lưu.

### 4.5. Sai lầm thường gặp của SME
| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Chỉ nhìn tổng doanh thu | Chữa nhầm cửa hàng/kênh | Luôn drill-down theo đóng góp |
| Giảm giá khi doanh thu giảm | Hạ biên lợi nhuận khi vấn đề ở lượng | Phân rã giá-lượng-cơ cấu trước |
| Kết luận từ vài ngày dữ liệu | Nhầm nhiễu thành tín hiệu | Dùng giới hạn kiểm soát |
| Coi tương quan là nhân quả | Tiêu tiền cho kênh vô hiệu | Kiểm soát mùa vụ, thử nghiệm |
| Quá nhiều lát cắt | Dương tính giả | Khai báo trước, hiệu chỉnh đa so sánh |

### 4.6. Lộ trình 4 tuần
| Tuần | Việc |
|---|---|
| 1 | Chuẩn hóa dữ liệu POS theo đơn; đối chiếu hóa đơn điện tử |
| 2 | Dựng cây driver và bảng PVM tháng; thử trên 3 tháng lịch sử |
| 3 | Dựng cảnh báo z-score ngày; xác định ngưỡng |
| 4 | Họp chẩn đoán hàng tháng 30 phút theo mẫu mục 4.1 |

---

## V. Tools & Templates

### 5.1. Công cụ và giá (tra 12/2026)
| Công cụ | Giá / giới hạn | Dùng cho | Ghi chú nguồn |
|---|---|---|---|
| Excel / Google Sheets | Sheets miễn phí cá nhân; Excel theo gói Microsoft 365 | PVM, z-score, cohort bảng | Giá thay đổi theo gói |
| Python (numpy/pandas/scipy) | Miễn phí | Mọi phép tính ở file này | Mã đã chạy với numpy 1.26, pandas 2.3, scipy 1.17 |
| Looker Studio | Bản thường miễn phí; bản Pro khoảng $9/người/dự án/tháng | Dashboard từ Sheets/GA | Theo các nguồn tra được ([Coupler.io](https://blog.coupler.io/looker-studio-vs-looker-studio-pro/), [Google Cloud docs](https://docs.cloud.google.com/looker/docs/studio/pro-subscription-overview)); một nguồn ghi $7, một nguồn nói tên có thể đổi - đối chiếu trang chính thức |
| Power BI | Pro $14/người/tháng; Premium Per User $24/người/tháng (từ 1/4/2025, giá Mỹ, thanh toán năm) | Dashboard, bridge | [Microsoft pricing](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing); giá theo vùng khác |
| Metabase | Mã nguồn mở miễn phí (tự host); gói Cloud Starter khoảng $100/tháng cho 5 người (một nguồn cũ ghi $85) | Truy vấn SQL, dashboard nội bộ | [Metabase pricing](https://www.metabase.com/pricing/); đối chiếu trang chính thức |
| Tableau | Không tra được giá trong phiên soạn | Trực quan hóa | Tham khảo, có thể thay đổi; xem file 05 |

### 5.2. Template bảng PVM (Sheets)
| Cột | Công thức | Ý nghĩa |
|---|---|---|
| A-C | Dòng, q0, p0 | Kỳ gốc |
| D-E | q1, p1 | Kỳ sau |
| F | `=SUM(B:B)` / `=SUM(D:D)` | Q0, Q1 |
| G | `=SUMPRODUCT(B:B,C:C)/SUM(B:B)` | Giá TB gốc $\bar p_0$ |
| H | `=(SUM(D:D)-SUM(B:B))*G2` | Lượng |
| I | `=SUMPRODUCT(D:D,C:C)-SUM(D:D)*G2` | Cơ cấu |
| J | `=SUMPRODUCT(D:D,E:E-C:C)` | Giá |
| K | `=H2+I2+J2` | Phải bằng `SUMPRODUCT(D:D,E:E)-SUMPRODUCT(B:B,C:C)` |

### 5.3. Mẫu SQL (chưa chạy thử trong phiên soạn, cần kiểm tra khi dùng)
```sql
-- Doanh thu và đơn theo cửa hàng, kênh, tháng
SELECT store, channel, DATE_TRUNC('month', order_date) AS m,
       COUNT(*) AS orders, SUM(net_amount) AS revenue,
       SUM(net_amount) * 1.0 / COUNT(*) AS aov
FROM orders
GROUP BY store, channel, DATE_TRUNC('month', order_date);
```
Cú pháp `DATE_TRUNC` khác nhau giữa các cơ sở dữ liệu.

---

## VI. Bài tập thực hành

### Bài 1 - Phân rã Giá - Lượng - Cơ cấu
Quán có hai món: cà phê (T9: 1.000 ly, giá 40 nghìn; T10: 900 ly, 42 nghìn) và trà (T9: 500 ly, 30 nghìn; T10: 650 ly, 30 nghìn). Tính Δdoanh thu, thành phần Lượng, Cơ cấu, Giá.

**Đáp án**: $R_0=55.000$, $R_1=57.300$, $\Delta R=+2.300$. $\bar p_0=36{,}67$. Lượng $=(1.550-1.500)\times36{,}67=+1.833$; Cơ cấu $=-1.333$; Giá $=+1.800$. Tổng $=2.300$ ✓. Diễn giải: lượng và giá tăng doanh thu, nhưng dịch sang món rẻ hơn (trà) kéo đi 1.333.

### Bài 2 - z-score và IQR
Dữ liệu 10 ngày: 22, 25, 24, 27, 23, 26, 25, 24, 60, 26. (a) Tính z của 60. (b) Hàng rào IQR. (c) Giải thích.

**Đáp án**: (a) trung bình 28,2, độ lệch chuẩn mẫu 11,27 → $z=2{,}82<3$ (bị masking). (b) $Q_1=24$, $Q_3=26$, IQR = 2; hàng rào [21; 29] → 60 bị cờ. (c) Bỏ 60: trung bình 24,67, độ lệch chuẩn 1,58, $z=22{,}3$. Thước đo bền (IQR) bắt được ngoại lệ mà z-score trên dữ liệu chứa ngoại lệ bỏ sót.

### Bài 3 - Đóng góp trong phễu nhân
Cửa hàng online: T9: 10.000 lượt, CR 3%, AOV 200 nghìn; T10: 8.000 lượt, CR 3,5%, AOV 190 nghìn. Tính Δdoanh thu và đóng góp (Shapley) từng yếu tố.

**Đáp án**: $R_0=60.000$, $R_1=53.200$, $\Delta=-6.800$. Shapley: lượt −12.667; CR +8.783; AOV −2.917; tổng −6.800 ✓. Cách thay lần lượt (lượt → CR → AOV): −12.000; +8.000; −2.800 (cùng tổng nhưng phần chia khác - thể hiện phụ thuộc thứ tự).

### Bài 4 - Nghịch lý Simpson
Khuyến mãi (P) và không (N). Ngày thường: P có 800 lượt, CR 5%; N có 200 lượt, CR 4%. Cuối tuần: P có 200 lượt, CR 12%; N có 800 lượt, CR 10%. So CR gộp và CR chuẩn hóa.

**Đáp án**: CR gộp P = (800×5% + 200×12%)/1.000 = 6,4%; N = (200×4% + 800×10%)/1.000 = 8,8%: nhìn gộp khuyến mãi "kém hơn". Trong từng nhóm P đều cao hơn N (5% vs 4%; 12% vs 10%). Chuẩn hóa cùng trọng số 50/50: P = 8,5%, N = 7,0%. Khác biệt do P chạy chủ yếu ngày thường (CR nền thấp).

### Bài 5 - Đa so sánh
Soi 40 phân khúc khách, mỗi phân khúc một kiểm định ở mức 5%, giả sử không có hiệu ứng thật. (a) Xác suất ít nhất một dương tính giả? (b) Số dương tính giả kỳ vọng? (c) Ngưỡng Bonferroni?

**Đáp án**: (a) $1-0{,}95^{40}=87{,}1\%$. (b) $40\times0{,}05=2$. (c) $0{,}05/40=0{,}00125$.

---

## PHỤ LỤC: CHECKLIST PHÂN TÍCH CHẨN ĐOÁN TỔNG HỢP

□ Đã định nghĩa biến động: bao nhiêu, so với kỳ nào, bắt đầu khi nào
□ Đã kiểm tra dữ liệu (đối chiếu POS - hóa đơn điện tử - sao kê, ngày thiếu, đơn trùng)
□ Đã dựng cây driver với các nút cộng/nhân chính xác
□ Đã phân rã Lượng - Giá - Cơ cấu và kiểm tra tổng bằng đúng ΔR
□ Đã drill-down theo đóng góp (không chỉ theo % thay đổi nhóm)
□ Đã so cơ cấu giữa các nhóm trước khi so tỷ lệ gộp (kiểm tra Simpson)
□ Đã phân tích phễu và so cùng bước giữa hai kỳ
□ Đã tìm điểm gãy bằng z-score/IQR/biểu đồ kiểm soát trên kỳ gốc sạch
□ Đã đặt giả thuyết nguyên nhân (5 Whys/Ishikawa) và gán mỗi giả thuyết một phép kiểm
□ Đã kiểm soát confounder (mùa vụ, khu vực, khuyến mãi) khi quy kết
□ Đã khai báo số lát cắt đã thử và hiệu chỉnh đa so sánh
□ Đã báo kèm độ lớn hiệu ứng và cỡ mẫu, không chỉ p-value
□ Đã xác minh cơ chế ngoài số liệu (hiện trường, nhật ký, khách hàng) trước khi kết luận
□ Đã chọn hành động nhắm đúng nhóm/nguyên nhân và đặt cách đo kết quả sau can thiệp
□ Đã tuân thủ quy định dữ liệu cá nhân (tổng hợp, bí danh hóa, mục đích, quyền truy cập)

**Bảng công thức tổng hợp**

| Nội dung | Công thức |
|---|---|
| Phân rã doanh thu | $\Delta R=(Q_1-Q_0)\bar p_0+\sum_i(s_{1i}-s_{0i})Q_1p_{0i}+\sum_i q_{1i}(p_{1i}-p_{0i})$ |
| Đóng góp vào thay đổi | $\Delta R_i/\Delta R_{\text{tổng}}$ |
| z-score | $z=(x-\mu)/\sigma$ |
| Hàng rào IQR | $[Q_1-1{,}5\,\text{IQR},\;Q_3+1{,}5\,\text{IQR}]$ |
| Giới hạn kiểm soát Shewhart | $\bar x\pm3\sigma$ |
| Tỷ lệ gộp | $r=\sum_k w_kr_k$ |
| Phân rã hai nhóm | $r_A-r_B=\sum(s_{kA}-s_{kB})\tfrac{r_{kA}+r_{kB}}2+\sum\tfrac{s_{kA}+s_{kB}}2(r_{kA}-r_{kB})$ |
| Xác suất ≥1 dương tính giả | $1-(1-\alpha)^m$ |
| Ngưỡng Bonferroni | $\alpha/m$ |
| Shapley cho yếu tố $i$ | $\phi_i=\frac1{n!}\sum_{\pi}[v(S_\pi\cup i)-v(S_\pi)]$ |

---

*Tài liệu tham khảo: Lazer, Kennedy, King, Vespignani (2014), "The Parable of Google Flu", Science 343; Bickel, Hammel, O'Connell (1975), "Sex Bias in Graduate Admissions", Science 187; John Snow (1855), On the Mode of Communication of Cholera; Shewhart (1931), Economic Control of Quality of Manufactured Product; Tukey (1977), Exploratory Data Analysis; Ohno (1988), Toyota Production System; Oaxaca (1973), Blinder (1973); Kitagawa (1955); Shapley (1953); Minto, The Pyramid Principle; `4-accounting/05-variance-analysis.md`; `8-ECONOMICS/02-elasticity.md`; `9-business-law-and-ethics/07-data-privacy.md`. Giá công cụ tra tháng 12/2026, có thể thay đổi.*
