# 02. Mua hàng và Tìm nguồn cung (Procurement & Sourcing) - Mua đúng thứ, từ đúng nguồn, với đúng tổng chi phí

> **Mục tiêu**: Giúp người mới hiểu vì sao mua hàng không chỉ là "xin ba báo giá rồi chọn rẻ nhất", nắm quy trình từ nhu cầu đến thanh toán, các công cụ Kraljic, TCO, chấm điểm, RFI/RFQ/RFP, lựa chọn đơn hay đa nguồn, should-cost, đàm phán giá và liêm chính mua hàng, rồi áp dụng được ở quy mô SME.

> Liên kết: [01-supply-chain-design.md](./01-supply-chain-design.md) | [05-supplier-relationship-management.md](./05-supplier-relationship-management.md) | [10-inventory-optimization.md](./10-inventory-optimization.md) | [11-supply-chain-risk-and-resilience.md](./11-supply-chain-risk-and-resilience.md) | Nền tảng: [6-operations-management/03-supply-chain-management.md](../6-operations-management/03-supply-chain-management.md)

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST MUA HÀNG VÀ TÌM NGUỒN TỔNG HỢP](#phụ-lục-checklist-mua-hàng-và-tìm-nguồn-tổng-hợp)

> **Quy ước**: Số liệu của các case tự thiết kế, ví dụ tính và bài tập đều là **giả định minh họa** (đã tính bằng Python). Sự kiện của doanh nghiệp thật chỉ nêu điều đã công bố, có ghi nguồn. Văn bản pháp luật nêu ở đây **cần đối chiếu văn bản hiện hành**; đây không phải tư vấn pháp lý hay thuế.

---

## I. Khái niệm & Lý thuyết

### 1.1. Ba từ hay bị dùng lẫn

| Thuật ngữ | Nghĩa | Câu hỏi nó trả lời | Ví dụ |
|---|---|---|---|
| **Mua hàng (Purchasing)** | Hoạt động giao dịch: đặt hàng, nhận hàng, trả tiền | Đơn này mua thế nào? | Gửi đơn đặt 2 tấn vải |
| **Tìm nguồn (Sourcing)** | Chọn thị trường, nhà cung cấp, hợp đồng cho một nhóm hàng | Mua nhóm này từ ai, theo cơ chế nào? | Chọn 2 nhà dệt cho vải thun trong 12 tháng |
| **Thu mua (Procurement)** | Bao trùm cả hai, cộng quản trị chi tiêu, chính sách, rủi ro, tuân thủ | Tiền doanh nghiệp chi ra có tạo đúng giá trị không? | Chính sách mua hàng, phân quyền, đo tiết kiệm |

**Nhà cung cấp chiến lược** được quản trị tiếp ở [05-supplier-relationship-management.md](./05-supplier-relationship-management.md). Bài này tập trung vào phần "chọn và mua".

### 1.2. Vấn đề kinh doanh mà thu mua giải quyết: đòn bẩy lợi nhuận

**Tại sao chủ doanh nghiệp nên để tâm?** Ở doanh nghiệp sản xuất hoặc thương mại, tiền mua ngoài thường là khoản chi lớn nhất. Một đồng tiết kiệm được ở mua hàng đi thẳng vào lợi nhuận, còn một đồng doanh thu tăng thêm chỉ mang về phần biên lợi nhuận.

Ví dụ (giả định minh họa): doanh thu 18.000 triệu đồng, mua ngoài 10.800 triệu (60%), lợi nhuận trước thuế 900 triệu (5%).

- Giảm 3% chi mua ngoài: $10.800 \times 3\% = 324$ triệu, lợi nhuận tăng từ 900 lên 1.224 triệu (+36%).
- Để có thêm 324 triệu lợi nhuận bằng bán hàng ở biên 5%: cần thêm $324 / 5\% = 6.480$ triệu doanh thu (+36%).

Hai con số +36% luôn bằng nhau khi doanh thu tăng thêm có biên đúng bằng biên hiện tại (cả hai đều bằng tiền tiết kiệm chia lợi nhuận). Ý nghĩa: **chi mua ngoài càng lớn và biên càng mỏng thì đòn bẩy thu mua càng mạnh**. Giới hạn của phép tính: nếu "tiết kiệm" đến từ vật liệu kém hơn khiến hàng bị trả lại thì lợi nhuận không tăng; đó là lý do cần TCO (mục 2.4).

### 1.3. Nguồn gốc tư duy thu mua chiến lược

- **Peter Kraljic (McKinsey), 1983**, bài "Purchasing Must Become Supply Management" trên *Harvard Business Review*: viết sau các cú sốc dầu mỏ, khi nhiều công ty nhận ra phòng mua hàng chỉ lo ép giá mà bỏ qua rủi ro đứt nguồn. Ông đề xuất phân loại danh mục mua theo tác động lợi nhuận và rủi ro cung ứng.
- **Lisa Ellram, khoảng giữa thập niên 1990**: hệ thống hóa cách tiếp cận **Tổng chi phí sở hữu (Total Cost of Ownership - TCO)** trong mua hàng, tức nhìn mọi chi phí phát sinh khi mua một thứ, không chỉ giá trên báo giá.
- Nền tảng quy trình 7 bước và ma trận Kraljic cơ bản đã trình bày ở [bài SCM nền tảng](../6-operations-management/03-supply-chain-management.md); bài này đi sâu hơn: thao tác, công thức, bẫy và phản biện.

### 1.4. Một số hiểu lầm phổ biến cần chỉnh

| Hiểu lầm | Thực tế |
|---|---|
| "Ba báo giá là đủ công bằng" | Ba báo giá không so sánh được nếu yêu cầu kỹ thuật, điều kiện giao, thanh toán khác nhau |
| "TCO chính là giá cộng cước và thuế" | Đó là **chi phí đến kho (Landed Cost)**, một phần của TCO; TCO còn có lỗi, giao trễ, vốn tồn kho, vận hành, thanh lý |
| "Đa nguồn thì an toàn" | Hai nhà cung cấp cùng mua sợi ở một nhà máy, cùng một khu công nghiệp thì rủi ro vẫn chung |
| "Kraljic xếp ô theo giá trị mua" | Cần **hai** trục; một mặt hàng rất rẻ vẫn có thể là nút thắt |
| "Đấu giá ngược luôn tiết kiệm" | Tiết kiệm giá trên giấy có thể mất ở chất lượng và quan hệ (mục 2.7) |
| "Doanh nghiệp tư nhân phải đấu thầu theo Luật Đấu thầu" | Luật Đấu thầu chủ yếu điều chỉnh các hoạt động gắn với vốn nhà nước; SME tư nhân thường tự đặt quy chế (cần đối chiếu văn bản hiện hành, mục 2.10) |

---

## II. Chi tiết từng thành phần

### 2.1. Quy trình từ nhu cầu đến thanh toán (Procure-to-Pay, P2P)

**Tại sao cần quy trình?** Khi ai cũng tự mua, doanh nghiệp không biết đã cam kết bao nhiêu tiền, hóa đơn đến mới biết có đơn, và không ai đối chiếu được hàng nhận với hàng tính tiền. Quy trình P2P tạo dấu vết và tách người ra quyết định khỏi người trả tiền.

```
[Đề nghị mua - PR]      người cần hàng ghi rõ quy cách, số lượng, ngày cần
        │  duyệt theo hạn mức
        ▼
[Tìm nguồn / chọn NCC]  dùng hợp đồng khung sẵn có hoặc RFQ
        ▼
[Đơn đặt hàng - PO]     giá, số lượng, ngày giao, điều khoản, người duyệt
        ▼
[Nhận hàng - GRN]       kho đếm, QC kiểm; ghi số thực nhận và hàng lỗi
        ▼
[Hóa đơn điện tử]       đối chiếu 3 chiều: PO ↔ GRN ↔ Hóa đơn
        ▼
[Thanh toán]            kế toán trả theo điều khoản, không trả khi lệch
```

**Đối chiếu ba chiều (3-way match)** chặn các lỗi hay gặp: trả tiền cho hàng chưa về, trả giá cao hơn giá đã chốt, trả trùng hóa đơn. Tự động hóa bước này: xem [08-automation-and-rpa.md](../13-technology-and-digital-transformation/08-automation-and-rpa.md).

| Chỉ số quy trình | Cách tính | Dùng để |
|---|---|---|
| Thời gian chu kỳ PR → PO | ngày từ đề nghị đến đơn | tìm chỗ tắc duyệt |
| Tỷ lệ mua ngoài quy trình (maverick buying) | giá trị mua không PO / tổng mua | đo kỷ luật |
| Tỷ lệ khớp ba chiều ngay lần đầu | hóa đơn khớp / tổng hóa đơn | đo chất lượng dữ liệu |
| Tỷ lệ chi tiêu dưới hợp đồng | chi theo hợp đồng / tổng chi | đo mức kiểm soát giá |

### 2.2. Phân tích chi tiêu (Spend Analysis)

**Tại sao làm trước mọi thứ khác?** Không biết mình mua gì, từ ai, bao nhiêu thì mọi chiến lược chỉ là cảm giác. Lấy dữ liệu 12 tháng từ kế toán, gom về nhóm hàng và nhà cung cấp, rồi xếp giảm dần (phân tích ABC).

Ví dụ: xưởng may đồng phục, tổng mua 10.800 triệu đồng/năm (giả định minh họa; cùng doanh nghiệp ở case III.3):

| Nhóm chi | Triệu đồng | Tỷ trọng | Lũy kế |
|---|---:|---:|---:|
| Vải thun cotton | 5.400 | 50,0% | 50,0% |
| Vải kate/polyester | 2.100 | 19,4% | 69,4% |
| Gia công in-thêu ngoài | 1.500 | 13,9% | 83,3% |
| Chỉ may, phụ liệu | 620 | 5,7% | 89,1% |
| Vận chuyển | 430 | 4,0% | 93,1% |
| Văn phòng phẩm, điện, khác | 340 | 3,1% | 96,2% |
| Bao bì | 280 | 2,6% | 98,8% |
| Nhãn dệt riêng | 90 | 0,8% | 99,6% |
| Thuốc nhuộm mẫu | 40 | 0,4% | 100,0% |

**Đọc kết quả**: ba nhóm đầu chiếm 83,3% chi tiêu, là nơi đáng đầu tư công sức đàm phán. Nhưng đừng dừng ở đây: nhãn dệt riêng chỉ 0,8% mà thiếu thì không giao được đơn đồng phục; Kraljic (mục 2.3) bắt đúng điểm mù này.

**Làm sạch dữ liệu** là phần tốn công nhất: một nhà cung cấp ghi ba tên khác nhau, khoản mua lẻ hạch toán vào "chi phí khác". Cách làm: chuẩn hóa mã số thuế làm khóa nhà cung cấp và đặt danh mục khoảng 10-20 nhóm, không nhiều hơn.

### 2.3. Ma trận Kraljic: chiến lược khác nhau cho nhóm hàng khác nhau

```
Rủi ro cung ứng
  Cao │ NÚT THẮT (Bottleneck)      │ CHIẾN LƯỢC (Strategic)
      │ bảo đảm nguồn, đệm, tìm    │ hợp tác sâu, chia sẻ dự báo,
      │ phương án thay thế         │ hợp đồng dài hạn
      ├────────────────────────────┼───────────────────────────
 Thấp │ THÔNG THƯỜNG               │ ĐÒN BẨY (Leverage)
      │ (Non-critical)             │ đấu thầu, gộp khối lượng,
      │ tự động hóa, gộp đơn       │ đổi nguồn khi cần
      └────────────────────────────┴───────────────────────────
              Thấp                          Cao
                      Tác động lợi nhuận
```

**Cách chấm cho người mới** (thang 1-5, ngưỡng "cao" từ 3,5):
- Tác động lợi nhuận: tỷ trọng chi tiêu và mức ảnh hưởng đến chất lượng/giá bán.
- Rủi ro cung ứng: số nhà cung cấp khả dụng, thời gian chuyển đổi, biến động giá, khả năng tự làm.

**Phản biện và giới hạn (biết để dùng đúng)**:
1. **Bỏ qua tương quan quyền lực**: Caniëls và Gelderman (2005, *Journal of Purchasing & Supply Management*) khảo sát người làm mua hàng ở Hà Lan và thấy ngay trong ô "chiến lược" bên cung thường ở thế mạnh hơn, không cân bằng như thường giả định. Hợp tác "đối tác" không tự động công bằng.
2. **Điểm chấm chủ quan**: hai người chấm cùng một mặt hàng có thể ra hai ô. Cách giảm: ghi rõ tiêu chí cho từng mức điểm và chấm chéo.
3. **Ảnh chụp tĩnh**: một mặt hàng đòn bẩy có thể thành nút thắt chỉ sau một lệnh cấm xuất khẩu; rà soát mỗi 6-12 tháng.
4. **Gán ô không phải đích đến**: doanh nghiệp có thể chủ động "kéo" nút thắt sang thông thường bằng cách chuẩn hóa thiết kế để dùng loại phổ biến.

Ma trận áp dụng cho một SME thật sự cụ thể: xem case III.3.

### 2.4. Tổng chi phí sở hữu (TCO)

#### 2.4.1. Tại sao giá báo không phải chi phí

Giá rẻ nhưng lỗi nhiều, giao trễ, đặt tối thiểu lớn, đòi trả trước thì doanh nghiệp trả bằng cách khác. TCO cộng mọi khoản mà **lựa chọn nhà cung cấp làm thay đổi**, tính trên mỗi đơn vị hoặc cả vòng đời.

$$TCO = P + F + H + Q + L - T$$

- $P$: giá mua; $F$: vận chuyển, thuế, thủ tục (landed cost = $P + F$).
- $H$: chi phí lưu kho do lô đặt tối thiểu (MOQ): $H = \dfrac{MOQ}{2} \times P \times h \div D$, với $h$ là tỷ lệ chi phí lưu kho một năm và $D$ là nhu cầu năm.
- $Q$: chi phí chất lượng = tỷ lệ lỗi $\times$ (giá thay thế + công đã bỏ vào hàng lỗi).
- $L$: chi phí giao trễ = tỷ lệ trễ $\times$ phí xử lý mỗi đơn vị trễ.
- $T$: lợi ích được trả chậm = $P \times r \times \text{số ngày trả chậm} / 365$ (với $r$ là chi phí vốn năm). Lợi ích này được trừ đi.

Công thức tồn kho lô là công thức gần đúng (tồn kho chu kỳ trung bình bằng nửa lô). Tồn kho an toàn khi lead time biến động: xem [10-inventory-optimization.md](./10-inventory-optimization.md).

#### 2.4.2. Ví dụ: ba báo giá vải, cần 45.000 kg/năm

Giả định minh họa: $r = 14\%$, $h = 22\%$, công cắt may đã bỏ vào mỗi kg vải lỗi 45.000 đồng, phí xử lý mỗi kg giao trễ 30.000 đồng.

| Điều kiện | NCC A | NCC B | NCC C |
|---|---:|---:|---:|
| Giá (đồng/kg) | 118.000 | 112.000 | 124.000 |
| Cước (đồng/kg) | 1.500 | 3.200 | 800 |
| Tỷ lệ lỗi | 2,0% | 5,5% | 0,8% |
| Tỷ lệ giao trễ | 3% | 14% | 1% |
| Trả chậm (ngày) | 30 | 0 | 45 |
| MOQ (kg) | 2.000 | 5.000 | 1.000 |

**Tính từng bước cho A**:
- $H = (2.000/2) \times 118.000 \times 22\% / 45.000 \approx 577$.
- $Q = 2\% \times (118.000 + 45.000) = 3.260$.
- $L = 3\% \times 30.000 = 900$.
- $T = 118.000 \times 14\% \times 30/365 \approx 1.358$.
- $TCO_A = 118.000 + 1.500 + 577 + 3.260 + 900 - 1.358 \approx 122.879$.

Làm tương tự cho B và C:

| Thành phần | A | B | C |
|---|---:|---:|---:|
| Giá + cước | 119.500 | 115.200 | 124.800 |
| Lưu kho do MOQ | 577 | 1.369 | 303 |
| Chất lượng | 3.260 | 8.635 | 1.352 |
| Giao trễ | 900 | 4.200 | 300 |
| Trừ lợi ích trả chậm | -1.358 | 0 | -2.140 |
| **TCO (đồng/kg)** | **122.879** | **129.404** | **124.615** |
| TCO năm (triệu) | 5.529,6 | 5.823,2 | 5.607,7 |

**Diễn giải**: B rẻ hơn A 6.000 đồng/kg trên báo giá nhưng đắt hơn khoảng 6.525 đồng/kg theo TCO. C đắt nhất trên báo giá, TCO chỉ hơn A khoảng 1.700 đồng/kg. Nếu khách hàng khó tính về chất lượng, chênh 1.700 đồng là phí đáng trả.

**Giới hạn của TCO**: các tỷ lệ lỗi/trễ là lịch sử, nhà cung cấp mới không có; phí trễ 30.000 đồng là ước lượng. Hãy **thử độ nhạy**: nếu phí trễ gấp đôi hay tỷ lệ lỗi B chỉ bằng nửa thì kết luận có đổi không? Kết luận chỉ đáng tin khi nó đứng vững trong khoảng hợp lý của giả định.

#### 2.4.3. TCO khi mua tài sản (thiết bị): cần chiết khấu dòng tiền

Với máy móc, chi phí trải nhiều năm nên phải quy về giá trị hiện tại (xem [02-capital-budgeting.md](../3-financial-management/02-capital-budgeting.md)). Ví dụ (giả định minh họa, triệu đồng, chiết khấu 12%, 5 năm):

| | Máy X | Máy Y |
|---|---:|---:|
| Giá mua (năm 0) | 420 | 560 |
| Vận hành + bảo trì mỗi năm | 75 | 38 |
| Giá thanh lý cuối năm 5 | 40 | 110 |
| Tổng danh nghĩa | 755 | 640 |
| **Giá trị hiện tại chi phí** | **667,7** | **634,6** |

Y đắt hơn 140 triệu lúc mua nhưng rẻ hơn khoảng 33 triệu tính theo giá trị hiện tại. Ngưỡng đảo ngược: chi phí vốn khoảng **19,7%** trở lên thì X rẻ hơn, vì tiền tiết kiệm ở các năm sau bị chiết khấu mạnh. Doanh nghiệp đang vay đắt nên tính lại với lãi suất thật của mình.

### 2.5. RFI, RFQ, RFP và đấu thầu nội bộ

| Công cụ | Hỏi gì | Khi nào dùng | Nhà cung cấp trả lời |
|---|---|---|---|
| **RFI** (Request for Information - yêu cầu thông tin) | Anh làm được gì, năng lực ra sao? | Thị trường lạ, cần sàng lọc | Hồ sơ năng lực, công suất, chứng nhận |
| **RFQ** (Request for Quotation - yêu cầu báo giá) | Đúng quy cách này, giá bao nhiêu? | Yêu cầu đã rõ, so sánh được | Giá, lead time, điều kiện |
| **RFP** (Request for Proposal - yêu cầu đề xuất) | Vấn đề này anh giải thế nào và giá? | Dịch vụ, giải pháp, phần mềm | Phương án, đội ngũ, giá, tiến độ |

**Tại sao phân biệt?** Gửi RFQ khi chưa rõ yêu cầu sẽ nhận các báo giá không cùng "thứ" để so. Gửi RFP cho ốc vít thì phí thời gian cả hai bên.

**Một RFQ tốt gồm**: quy cách đo được (định lượng vải g/m², thành phần, độ co rút, màu theo mã), số lượng năm và nhịp giao, điều kiện giao (Incoterms nếu nhập khẩu, xem [10-incoterms-payment-and-fta.md](../15-international-business/10-incoterms-payment-and-fta.md)), điều khoản thanh toán, mẫu bảng giá bắt buộc điền, tiêu chí và trọng số chấm công bố trước, hạn nộp, người hỏi đáp duy nhất.

**Quy trình đấu thầu nội bộ rút gọn cho SME**:

```
Yêu cầu kỹ thuật → Danh sách ngắn (3-5 NCC) → Phát RFQ (cùng lúc, cùng nội dung)
→ Hỏi đáp công khai cho mọi NCC → Mở báo giá (2 người) → Loại hồ sơ không đạt điều kiện bắt buộc
→ Chấm điểm kỹ thuật → Tính TCO → Đàm phán 2 NCC dẫn đầu → Lô thử → Ký hợp đồng
```

### 2.6. Chấm điểm nhà cung cấp và bẫy công thức giá

**Tại sao dùng điểm có trọng số?** Để công bố trước "cái gì quan trọng" và ngăn người chọn đổi tiêu chí sau khi thấy giá.

$$\text{Điểm} = \sum_i w_i \times s_i, \qquad \sum_i w_i = 1$$

Tiêu chí loại trực tiếp (bắt buộc đạt: giấy phép, mẫu đạt độ co rút, năng lực tối thiểu) **không** đưa vào tổng điểm; không đạt thì loại.

**Hai cách quy giá thành điểm 1-5**:
- Tỷ lệ: $s_{gia} = 5 \times \dfrac{P_{min}}{P}$.
- Min-max: $s_{gia} = 5 - 4 \times \dfrac{P - P_{min}}{P_{max} - P_{min}}$.

Với trọng số giá 35%, chất lượng 30%, giao hàng 20%, dịch vụ 10%, ESG 5% và điểm phi giá (chất lượng; giao hàng; dịch vụ; ESG): A = (4; 4; 4; 3), B = (2; 2; 3; 2), C = (5; 5; 4; 4):

| Công thức giá | Điểm giá A / B / C | Tổng điểm A | B | C | Thứ hạng |
|---|---|---:|---:|---:|---|
| Tỷ lệ | 4,75 / 5,00 / 4,52 | 4,21 | 3,15 | **4,68** | C > A > B |
| Min-max | 3,00 / 5,00 / 1,00 | **3,60** | 3,15 | 3,45 | A > C > B |

**Bài học quan trọng**: chỉ đổi công thức quy điểm giá là người thắng đổi. Min-max phóng đại chênh lệch nhỏ (C chỉ đắt hơn A 5% nhưng điểm giá tụt từ 3 xuống 1) và phụ thuộc giá của người đắt nhất, kể cả hồ sơ "lót". Hãy **chọn công thức và công bố trước khi mở giá**, rồi thử độ nhạy.

**Độ nhạy theo trọng số giá** (công thức tỷ lệ, chia phần còn lại theo cùng tỷ lệ):

| Trọng số giá | 35% | 50% | 60% | 70% | 80% |
|---|---:|---:|---:|---:|---:|
| A | 4,21 | 4,33 | 4,42 | 4,50 | 4,58 |
| B | 3,15 | 3,58 | 3,86 | 4,15 | 4,43 |
| C | 4,68 | 4,64 | 4,62 | 4,59 | 4,57 |

C dẫn đầu ở hầu hết dải trọng số, chỉ bị A vượt khi giá chiếm khoảng 80%. Kết quả bền như vậy đáng tin hơn một điểm số đơn lẻ. Lưu ý: nếu đưa TCO vào làm "giá" thì đừng chấm lại lỗi và giao trễ ở tiêu chí chất lượng, kẻo **đếm hai lần**.

### 2.7. Đấu giá ngược (Reverse Auction)

Người mua đăng yêu cầu, các nhà cung cấp hạ giá cạnh tranh trong thời gian giới hạn. Dùng được khi hàng chuẩn hóa, nhiều nhà cung cấp đủ điều kiện, giá trị đủ lớn (thường là ô đòn bẩy).

**Vì sao thận trọng**: nghiên cứu của Sandy Jap (đầu những năm 2000, *Journal of the Academy of Marketing Science* 2002 và *Journal of Marketing* 2007) cảnh báo đấu giá mở có thể làm nhà cung cấp nghi ngờ người mua chỉ muốn ép giá, ảnh hưởng quan hệ lâu dài. Không dùng cho hàng cần đồng thiết kế, hàng đặc thù, hoặc khi chỉ có một-hai nguồn. Chuẩn bị: loại hồ sơ không đạt kỹ thuật **trước** phiên đấu giá và ghi rõ giá thắng không tự động thắng hợp đồng nếu có điều kiện khác.

### 2.8. Đơn nguồn hay đa nguồn

| Phương án | Ưu | Nhược | Hợp khi |
|---|---|---|---|
| **Độc quyền (Sole source)** | Không có lựa chọn khác (sáng chế, chứng nhận) | Phụ thuộc hoàn toàn | Buộc phải vậy, cần đệm và phương án B |
| **Đơn nguồn (Single source)** | Giá lượng lớn, đồng bộ chất lượng | Rủi ro dừng máy | Hợp tác sâu, có khuôn/quy trình riêng |
| **Đa nguồn (Multi source)** | Cạnh tranh, dự phòng | Chi phí quản lý, chia nhỏ lượng | Hàng chuẩn, thị trường nhiều người bán |
| **Phân bổ 70/30** | Giữ lợi thế lượng, giữ nguồn dự phòng "nóng" | Nguồn phụ cần đủ đơn để giữ cam kết | Phần lớn hàng đòn bẩy và chiến lược |

**Tính xác suất mất nguồn** (giả định minh họa: mỗi nhà cung cấp 10% khả năng gián đoạn nghiêm trọng/năm):
- Đơn nguồn: $P = 10\%$.
- Hai nguồn **độc lập**: $P(\text{cả hai}) = 10\% \times 10\% = 1\%$.
- Hai nguồn có **nguyên nhân chung** (cùng nhà máy sợi): nếu xác suất sự cố chung $\beta = 4\%$ và phần riêng $q = 6{,}25\%$ mỗi bên (giữ tổng rủi ro mỗi bên 10% vì $4\% + 96\% \times 6{,}25\% = 10\%$) thì:

$$P(\text{cả hai}) = \beta + (1-\beta) q^2 = 4\% + 96\% \times 0{,}0625^2 = 4{,}375\%$$

Rủi ro cao gấp hơn bốn lần so với giả định độc lập. **Hãy hỏi nhà cung cấp phụ mua nguyên liệu ở đâu** trước khi tin vào hai nguồn. Phần chấm rủi ro, thời gian phục hồi: [11-supply-chain-risk-and-resilience.md](./11-supply-chain-risk-and-resilience.md).

### 2.9. Đàm phán giá và should-cost

#### 2.9.1. Đàm phán: chuẩn bị quyết định kết quả

Trước khi gặp, xác định **BATNA** (phương án tốt nhất nếu không đạt thỏa thuận), giá trần chấp nhận, giá mục tiêu và vùng thỏa thuận. Xem [01-principled-negotiation.md](../12-negotiation-and-communication/01-principled-negotiation.md), [02-batna.md](../12-negotiation-and-communication/02-batna.md), [03-zopa.md](../12-negotiation-and-communication/03-zopa.md).

Đàm phán không chỉ có giá. Các "đồng tiền" khác: thời hạn thanh toán, MOQ, lead time, cam kết lượng, lịch giao, bảo hành, chia chi phí mẫu. Đổi thứ rẻ với mình, quý với bên kia.

#### 2.9.2. Should-cost (chi phí đáng lẽ phải là)

**Tại sao?** Không có should-cost thì "giảm giá 3%" chỉ là trò mặc cả. Should-cost ước lượng giá hợp lý từ cấu phần: nguyên liệu, gia công, chi phí chung, lợi nhuận, vận chuyển. Nó trả lời hai câu: giá chào có hợp lý không, và giá **quá rẻ** có đáng ngờ không.

Ví dụ vải thun (giả định minh họa, đồng/kg): sợi 60.000 với hao hụt 8%; dệt 9.000; nhuộm 17.000; hoàn tất 4.000; chi phí chung 8%; lợi nhuận hợp lý 9%; vận chuyển 1.500.

1. Nguyên liệu sợi có hao hụt: $60.000 \times 1{,}08 = 64.800$.
2. Chi phí trực tiếp: $64.800 + 9.000 + 17.000 + 4.000 = 94.800$.
3. Cộng chi phí chung: $94.800 \times 1{,}08 = 102.384$.
4. Cộng lợi nhuận: $102.384 \times 1{,}09 = 111.599$.
5. Cộng vận chuyển: khoảng **113.100**.

**Độ nhạy theo giá sợi**: sợi 55.000 → khoảng 106.700; 66.000 → khoảng 120.700. Vậy giá sợi giảm 5.000 đồng kéo giá vải hợp lý xuống khoảng 6.400 đồng.

**Đọc kết quả với ba báo giá ở mục 2.4**: A chào 118.000 (cao hơn should-cost khoảng 4.900, còn chỗ đàm phán); C chào 124.000 (chênh khoảng 10.900, chấp nhận được nếu chất lượng chứng minh được); B chào 112.000, **thấp hơn** should-cost. Với B, hãy hỏi: họ dùng sợi gì, định lượng thật bao nhiêu? Tỷ lệ lỗi 5,5% củng cố nghi ngờ.

**Giới hạn**: should-cost là ước lượng; nhà cung cấp có lợi thế riêng (máy, quy mô, giá mua sợi) mà người mua không biết. Dùng để đặt câu hỏi, không để ra lệnh.

#### 2.9.3. Điều khoản điều chỉnh giá theo chỉ số

Khi giá nguyên liệu biến động, chốt giá cố định một năm khiến một bên thiệt và dễ bỏ cuộc. Công thức:

$$P_1 = P_0 \times \left(a + b \times \frac{I_1}{I_0} + c \times \frac{W_1}{W_0}\right), \quad a + b + c = 1$$

$a$ là phần cố định, $b$ phần theo giá sợi $I$, $c$ phần theo chi phí gia công $W$. Với $P_0 = 115.000$, $a = 0{,}15$, $b = 0{,}60$, $c = 0{,}25$: nếu sợi +8% và gia công +5% thì $P_1 \approx 121.958$; nếu sợi -8% và gia công +5% thì $P_1 \approx 110.918$. Công thức **hai chiều** nên công bằng; nhớ chỉ rõ nguồn chỉ số, kỳ xét, ngưỡng kích hoạt và trần điều chỉnh.

### 2.10. Liêm chính mua hàng

**Tại sao quan trọng?** Mua hàng là nơi tiền ra khỏi công ty dựa trên phán đoán của vài người, nên là điểm dễ bị thông đồng: nâng giá, nhận hoa hồng, quy cách viết riêng cho một nhà cung cấp, nhận hàng khống.

| Kiểm soát | Cách làm ở SME nhỏ |
|---|---|
| **Tách nhiệm vụ** | Người đề nghị, người duyệt PO, người nhận hàng, người trả tiền không là một người |
| **Khai báo xung đột lợi ích** | Mỗi năm, và khi có người thân/bạn làm nhà cung cấp |
| **Quy tắc quà tặng** | Đặt ngưỡng, từ chối tiền và quà trong kỳ đấu thầu, ghi sổ |
| **Hai người mở báo giá** | Lưu email gốc, không nhận báo giá qua tin nhắn riêng |
| **Kiểm tra nhà cung cấp mới** | Mã số thuế, địa chỉ thật, người đại diện, tài khoản trùng nhân viên không |
| **Đổi tài khoản nhận tiền** | Gọi xác minh qua số đã biết, chống lừa đảo email |
| **Đường dây phản ánh** | Người báo cáo không bị trả đũa |

**Dấu hiệu đỏ**: chỉ một nhà cung cấp "đáp ứng đủ"; báo giá trùng lỗi chính tả hoặc định dạng; giá thắng sát trần dự toán; đơn chia nhỏ ngay dưới hạn mức duyệt; nhà cung cấp mới được ưu tiên bất thường; khiếu nại chất lượng bị bỏ qua.

**Khung pháp lý cần biết (cần đối chiếu văn bản hiện hành)**:
- **Bộ luật Hình sự 2015 (đã sửa đổi, gồm Luật 86/2025/QH15)** mở rộng một số tội về hối lộ sang người có chức vụ trong doanh nghiệp, tổ chức ngoài nhà nước (ví dụ khoản 6 Điều 354). Đừng nghĩ "tư nhân thì chỉ là chuyện nội quy".
- **Luật Cạnh tranh 2018** cấm thỏa thuận thông đồng trong đấu thầu.
- **Luật Đấu thầu 2023** được sửa bởi Luật 90/2025/QH15 (hiệu lực 01/7/2025), trong đó có thay đổi phạm vi áp dụng với doanh nghiệp nhà nước; SME bán cho khối công hoặc vốn nhà nước cần đọc kỹ.
- **Thuế GTGT**: theo Luật thuế GTGT 48/2024/QH15 và Nghị định 181/2025/NĐ-CP, hàng hóa, dịch vụ mua vào **từ 5 triệu đồng** (đã gồm thuế) cần chứng từ thanh toán không dùng tiền mặt mới được khấu trừ; mua nhiều hóa đơn nhỏ cùng ngày từ một người bán cũng có thể bị gộp ngưỡng (hỏi kế toán).

---

## III. Case Studies thực tế

### 1. Case Study Thành công: Chrysler và chương trình SCORE (thập niên 1990), rồi cú quay đầu

#### Bối cảnh

Đầu thập niên 1990, hãng xe Mỹ Chrysler đổi cách làm việc với nhà cung cấp. Theo bài của Jeffrey Dyer trên *Harvard Business Review* (1996, "How Chrysler Created an American Keiretsu"), thay vì ép giá qua đấu thầu ngắn hạn, Chrysler mời nhà cung cấp đề xuất ý tưởng giảm chi phí và chia phần tiết kiệm, qua chương trình SCORE (Supplier COst Reduction Effort).

#### Số liệu công bố

| Chỉ tiêu | Số liệu | Nguồn/Ghi chú |
|---|---|---|
| Số nhà cung cấp | 2.500 (1989) → 1.140 (1996) | nguồn thứ cấp dẫn lại Dyer |
| Tiết kiệm hằng năm | hơn 1,7 tỷ USD | tóm tắt bài HBR |
| Tiết kiệm cộng dồn thập niên 1990 | các nguồn nêu 5,5 đến hơn 7 tỷ USD | định nghĩa và kỳ khác nhau, chưa đối chiếu được |
| Cắt giá đơn phương | 5% áp dụng từ 01/01/2001, công bố 07/12/2000 | báo ngành (WardsAuto, IndustryWeek) |

#### Phân tích từng bước

**Bước 1 - Thu hẹp danh mục nhà cung cấp**: từ 2.500 xuống 1.140, giảm $(2.500-1.140)/2.500 = 54{,}4\%$. Mỗi nhà cung cấp còn lại có lượng đơn lớn hơn, đáng để đầu tư vào ý tưởng cải tiến.

**Bước 2 - Vì sao chia tiết kiệm?** Nếu toàn bộ tiết kiệm thuộc Chrysler thì nhà cung cấp không có lý do gửi ý tưởng, vì doanh thu của họ còn giảm. Giả sử (minh họa) một ý tưởng tiết kiệm 100, chia 50/50: Chrysler được 50, nhà cung cấp được 50 (cộng thêm cơ hội tăng đơn). Cả hai cùng lợi thì dòng ý tưởng tiếp tục.

**Bước 3 - Cú quay đầu**: cuối năm 2000, sau khi sáp nhập thành DaimlerChrysler và chịu áp lực lỗ, hãng công bố cắt giá 5% áp cho nhà cung cấp, chỉ báo trước vài tuần. Nhà cung cấp phản ứng công khai; một số cảnh báo nhà cung cấp biên mỏng khó trụ nổi.

**Bước 4 - Tính vì sao 5% đau đến vậy** (giả định minh họa): một nhà cung cấp có biên lợi nhuận 6% trên doanh thu. Giảm giá 5% mà chi phí không đổi thì lợi nhuận còn khoảng 1% trên giá cũ, tức mất $5/6 \approx 83\%$ lợi nhuận. Với biên mỏng, "chỉ 5%" là gần hết lãi.

#### Diễn giải

SCORE tạo giá trị vì biến quan hệ từ "chia bánh" sang "làm bánh to hơn". Cú cắt giá đơn phương làm ngược lại: báo chí ngành ghi nhận nghi ngại rằng nó phủ bóng lên chính chương trình SCORE. Không nên suy diễn thêm rằng việc này là nguyên nhân duy nhất của khó khăn sau đó; còn nhiều yếu tố khác (thị trường, sản phẩm, sáp nhập).

#### Bài học và hành động

1. Muốn nhà cung cấp góp ý tưởng, phải viết rõ cách chia lợi ích.
2. Thay đổi lớn về giá phải có lộ trình và đối thoại.
3. Uy tín với nhà cung cấp mất nhanh hơn nhiều so với lúc xây.

*Nguồn*: [HBR 1996, tóm tắt](https://store.hbr.org/product/how-chrysler-created-an-american-keiretsu/96403); [IndustryWeek](https://www.industryweek.com/supply-chain/article/22010943/chrysler-revives-the-classic-spirit-of-adversarial-relationships); [WardsAuto](https://wardsauto.com/chrysler/daimlerchrysler-is-not-alone).

### 2. Case Study Thất bại: Volkswagen và Prevent, tháng 8/2016 - đơn nguồn bị tắc

#### Bối cảnh

Hai công ty thuộc tập đoàn Prevent (Car Trim cung cấp bọc ghế, ES Automobilguss cung cấp phôi đúc hộp số) ngừng giao hàng cho Volkswagen trong tranh chấp hợp đồng. Báo chí dẫn rằng đây là nguồn **duy nhất** cho các chi tiết liên quan. Volkswagen chuẩn bị cho khoảng 28.000 nhân viên ở nhiều nhà máy làm ngắn giờ, gồm cả dây chuyền Golf. Ngày 23/8/2016 hai bên đạt thỏa thuận và nối lại giao hàng.

Hai bên đưa ra lập luận khác nhau về việc hủy hợp đồng và bồi thường; bài này không kết luận ai đúng.

#### Số liệu

| Chỉ tiêu | Số liệu |
|---|---|
| Thời điểm | tháng 8/2016, dàn xếp ngày 23/8 |
| Người bị ảnh hưởng | khoảng 28.000 lao động (các nguồn nêu 27.000-28.000) |
| Phụ thuộc | một nguồn cho chi tiết liên quan |
| Sau sự cố | lãnh đạo VW nói sẽ rà soát các hợp đồng khiến hãng phụ thuộc một nhà cung cấp; về sau VW chấm dứt phần lớn hợp đồng với Prevent, dẫn tới kiện tụng |

#### Phân tích từng bước

**Bước 1 - Xếp Kraljic**: bọc ghế và phôi đúc có khuôn riêng, thiếu thì xe không lắp được, nên rủi ro cung ứng cao dù giá trị từng cái không lớn: ít nhất là "nút thắt".

**Bước 2 - Vì sao một chi tiết dừng cả nhà máy?** Sản xuất tinh gọn giữ tồn kho thấp, nên đệm chỉ chịu được vài ngày. Giảm tồn kho là đúng khi nguồn tin cậy; khi nguồn là một và quan hệ xấu đi thì tồn kho thấp biến tranh chấp thành đòn bẩy của bên cung.

**Bước 3 - Tính xem phí dự phòng có đáng không** (giả định minh họa, không phải số VW): mua 100 triệu EUR/năm, giữ nguồn thứ hai tốn thêm 3% (3 triệu EUR); một đợt dừng gây thiệt hại 40 triệu EUR. Phí đáng chi khi:

$$p \times L \ge \text{phí} \;\Rightarrow\; p \ge \frac{3}{40} = 7{,}5\%/\text{năm}$$

Nếu khả năng tranh chấp hoặc sự cố trên 7,5% mỗi năm thì nguồn dự phòng đáng, và đây mới chỉ tính kỳ vọng, chưa tính rủi ro uy tín.

**Bước 4 - Vai trò vị thế**: theo mục 2.3, quyền lực phụ thuộc vào ai cần ai hơn. Khi người mua không thể thay nguồn trong vài tuần, người bán có lá bài rất mạnh, dù người mua lớn hơn nhiều.

#### Diễn giải

Thiệt hại không đến từ giá mua mà từ **cấu trúc phụ thuộc**. Tiết kiệm nhờ đơn nguồn đã đi kèm quyền chọn bất lợi: khi có tranh chấp, hãng không có đường lui ngắn hạn.

#### Bài học và hành động

1. Với mỗi chi tiết đơn nguồn, trả lời: nguồn này dừng thì sau mấy ngày mình dừng? Bao lâu có nguồn mới?
2. Đừng để hủy đơn/thay đổi lớn khi chưa có nguồn dự phòng.
3. Hợp đồng cần cơ chế giải quyết tranh chấp và nghĩa vụ tiếp tục cung cấp, nhưng phải hiểu: lệnh tòa không tự làm ra hàng trong đêm.

*Nguồn*: [Fortune, 24/8/2016](https://fortune.com/2016/08/24/volkswagen-car-production-supplier-deal/); [Irish Times](https://www.irishtimes.com/business/manufacturing/vw-reviews-procurement-after-dispute-with-parts-supplier-1.2773329).

### 3. Case Study SME Việt Nam: Công ty TNHH May đồng phục An Phát (giả định minh họa)

#### Bối cảnh

An Phát (tên giả) may đồng phục học đường và doanh nghiệp ở TP.HCM, doanh thu khoảng 18 tỷ đồng/năm, mua ngoài 10,8 tỷ (bảng mục 2.2), dùng 45.000 kg vải thun cotton/năm. Hiện mua toàn bộ từ một đại lý quen, giá 121.000 đồng/kg, MOQ 3.000 kg, trả ngay khi nhận, tỷ lệ lỗi 3%, giao trễ 6%. Đúng vụ tựu trường, vải về trễ là mất đơn.

#### Số liệu hiện trạng

TCO hiện trạng: $121.000 + 1.500 + (3.000/2) \times 121.000 \times 22\%/45.000 + 3\% \times 166.000 + 6\% \times 30.000 - 0 \approx 130.167$ đồng/kg.

(Gồm cước 1.500; lưu kho khoảng 887; chất lượng 4.980; giao trễ 1.800.)

#### Bước 1 - Phân loại Kraljic

| Mặt hàng | Tác động LN | Rủi ro | Ô | Hướng xử lý |
|---|---:|---:|---|---|
| Vải thun cotton | 5 | 4 | Chiến lược | 2 nguồn, hợp đồng khung, chỉ số giá |
| Vải kate/polyester | 4 | 2 | Đòn bẩy | đấu thầu 6 tháng |
| In-thêu gia công | 4 | 3 | Đòn bẩy | 3 xưởng, mẫu duyệt trước |
| Nhãn dệt riêng | 1,5 | 4 | Nút thắt | đặt trước vụ, lưu file thiết kế, nguồn phụ |
| Chỉ, phụ liệu | 2 | 2 | Thông thường | hợp đồng khung, gộp đơn |
| Bao bì | 1,5 | 1,5 | Thông thường | chuẩn hóa quy cách |

#### Bước 2 - RFQ cho vải thun

Phát cùng một quy cách (g/m², thành phần, độ co rút tối đa 5%, mã màu) cho 5 nhà cung cấp; 3 đạt mẫu: A, B, C (số liệu mục 2.4). Điều kiện loại trực tiếp: mẫu co rút quá 5%, không xuất được hóa đơn.

#### Bước 3 - TCO, điểm và should-cost

- TCO: A 122.879; B 129.404; C 124.615.
- Điểm (công thức tỷ lệ, công bố trước): C 4,68; A 4,21; B 3,15.
- Should-cost khoảng 113.100 → A còn chỗ đàm phán; B bị đặt câu hỏi chất lượng và loại.

#### Bước 4 - Đàm phán

BATNA với A là C và ngược lại. An Phát đổi **cam kết lượng** và **lịch giao đều** để lấy giá: A giảm từ 118.000 xuống 115.000, C từ 124.000 xuống 121.500 (C giữ vì đảm bảo chất lượng cho đơn cao cấp). Phân bổ 70% A, 30% C.

#### Bước 5 - Kết quả dự kiến

TCO sau đàm phán: A khoảng 119.839, C khoảng 122.132. Bình quân: $0{,}7 \times 119.839 + 0{,}3 \times 122.132 \approx 120.527$ đồng/kg.

| Khoản | Triệu đồng/năm |
|---|---:|
| Tiết kiệm TCO so hiện trạng: $(130.167 - 120.527) \times 45.000$ | 433,8 |
| Trong đó từ giá: $(121.000 - 116.950) \times 45.000$ | 182,3 |
| Trong đó ngoài giá (lỗi, trễ, trả chậm, MOQ, cước) | 251,6 |
| Phí "bảo hiểm" khi giữ C: chênh so với mua 100% A | 31,0 |

**Chi phí chuyển đổi một lần** (mẫu, lô thử, đi lại): giả định 85 triệu, hoàn vốn khoảng 2,4 tháng nếu đạt đủ tiết kiệm.

**Giá trị của nguồn thứ hai** (giả định C đủ công suất gánh khi A gián đoạn và hai nguồn có nguyên nhân chung như mục 2.8): xác suất mất nguồn giảm từ 10% xuống 4,375%. Với thiệt hại 900 triệu cho một vụ lỡ mùa tựu trường, tổn thất kỳ vọng tránh được $\approx (10\% - 4{,}375\%) \times 900 \approx 50{,}6$ triệu, lớn hơn phí 31 triệu.

#### Diễn giải

Giá chỉ đóng góp khoảng 42% khoản tiết kiệm; phần còn lại nằm ở lỗi, giao trễ, điều khoản thanh toán. Các con số này là **kế hoạch**, chỉ thành tiết kiệm thật khi A đạt tỷ lệ lỗi/trễ cam kết. Cần kiểm tra sau 3 lô: lỗi và giao trễ của A có đúng 2% và 3% không?

#### Bài học và hành động

1. Xác định nhóm "chiến lược" trước, đừng đàm phán dàn trải.
2. Công bố công thức chấm trước khi mở giá.
3. Chạy lô thử (ví dụ 2 tấn) trước khi chuyển 70%.
4. Ghi điều khoản chất lượng, phạt trễ, chỉ số giá; rà soát hằng quý theo [05-supplier-relationship-management.md](./05-supplier-relationship-management.md).

### 4. Case Study Việt Nam: vụ Việt Á - bài học về giá và liêm chính trong mua sắm

#### Bối cảnh

Trong đại dịch COVID-19, Công ty Cổ phần Công nghệ Việt Á cung cấp kit xét nghiệm cho nhiều đơn vị. Vụ án được xét xử, trong đó có mua sắm thuộc khối công nên áp dụng quy định đấu thầu. Bài này chỉ nêu điều đã công bố qua phiên tòa và báo chí.

#### Số liệu công bố

| Chỉ tiêu | Số liệu | Ghi chú |
|---|---|---|
| Giá thành nêu trong cáo trạng | 143.000 đồng/test (gồm chi phí và lãi 5%) | theo báo chí dẫn cáo trạng |
| Giá hiệp thương/bán | 470.000 đồng/test | |
| Án sơ thẩm (12/01/2024) | Tổng giám đốc Phan Quốc Việt 29 năm (tổng hợp); cựu Bộ trưởng Y tế Nguyễn Thanh Long 18 năm về nhận hối lộ | |
| Phúc thẩm (17/5/2024) | ông Long còn 17 năm; y án 29 năm với ông Việt | |

#### Phân tích từng bước

**Bước 1 - Chênh lệch giá**: $470.000 / 143.000 \approx 3{,}29$ lần, chênh 327.000 đồng/test.

**Bước 2 - Should-cost làm được gì?** Một người mua có ước lượng cấu phần (nguyên liệu, gia công, chi phí chung, lãi) sẽ thấy giá chào cao hơn nhiều lần và yêu cầu giải trình. Minh họa: nếu mua 1 triệu test, chênh $327.000 \times 1.000.000 = 327$ tỷ đồng. Đây là **phép tính giả định** theo lượng tự đặt, không phải số thiệt hại của vụ án.

**Bước 3 - Kiểm soát nào đã cần**: tách nhiệm vụ giữa người đề xuất giá, người thẩm định và người duyệt; so sánh đa nguồn; công khai giá mua giữa các đơn vị; kênh phản ánh. Theo tòa án, có hành vi đưa và nhận hối lộ; khi người duyệt bị mua chuộc thì quy trình trên giấy không đủ.

#### Diễn giải

"Giá hiệp thương" không tự chứng minh giá hợp lý. Khẩn cấp làm người mua dễ bỏ qua kiểm tra, đúng lúc nên kiểm tra kỹ hơn (ví dụ: chốt giá tạm có hậu kiểm, đối chiếu nhiều nơi).

#### Bài học và hành động cho SME

1. Mọi giá mua lớn cần ít nhất một cách kiểm chứng độc lập (should-cost, giá thị trường, giá nhập khẩu).
2. Mua gấp không được bỏ tách nhiệm vụ; chỉ rút ngắn thời gian duyệt.
3. Người bán cho khối công hoặc vốn nhà nước phải nắm quy định đấu thầu và không "chi hoa hồng".

*Nguồn*: [VnExpress English](https://e.vnexpress.net/news/crime/former-health-minister-nguyen-thanh-long-gets-18-years-in-jail-4700129.html); [VnExpress English, phúc thẩm](https://e.vnexpress.net/news/news/former-health-minister-receives-reduced-sentence-in-covid-test-kit-bribery-scandal-4747395.html); [báo Lào Cai](https://baolaocai.vn/cuu-bo-truong-y-te-nguyen-thanh-long-duoc-giam-an-y-an-voi-phan-quoc-viet-post384212.html).

### 5. Bảng tổng hợp bài học

| Case | Điểm cốt lõi | Con số then chốt | Công cụ |
|---|---|---|---|
| Chrysler SCORE | chia lợi ích tạo ý tưởng; cắt giá đơn phương phá niềm tin | 2.500 → 1.140 NCC; hơn 1,7 tỷ USD/năm | hợp tác, chia tiết kiệm |
| VW - Prevent | đơn nguồn biến tranh chấp thành dừng máy | khoảng 28.000 lao động | Kraljic, nguồn dự phòng |
| An Phát (giả định) | tiết kiệm đến nhiều từ ngoài giá | TCO 130.167 → 120.527 đồng/kg | TCO, RFQ, should-cost |
| Việt Á | giá chênh lớn, liêm chính thủng | 470.000 so 143.000 đồng | should-cost, tách nhiệm vụ |

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

| Giai đoạn | Việc làm | Kết quả cần có |
|---|---|---|
| Ngày 1-30 | Gom chi tiêu 12 tháng, chuẩn hóa tên nhà cung cấp, ABC | bảng chi tiêu; 3 nhóm lớn nhất |
| Ngày 31-60 | Chấm Kraljic; viết quy cách đo được cho 2 nhóm đầu; lập hạn mức duyệt | chính sách mua hàng 2 trang |
| Ngày 61-90 | RFQ một nhóm đòn bẩy, tính TCO, đàm phán, thử lô nhỏ | hợp đồng mới, đo lỗi và giao trễ |

Đừng làm tất cả nhóm cùng lúc: chọn một nhóm có tiền lớn và thay đổi được.

### 4.2. Chính sách mua hàng tối thiểu (đặt hạn mức theo quy mô mình)

| Giá trị đơn (ví dụ) | Cách làm | Người duyệt |
|---|---|---|
| Dưới 5 triệu | mua theo danh mục hoặc hợp đồng khung | trưởng bộ phận |
| 5-50 triệu | 2-3 báo giá cùng quy cách, không tiền mặt | quản lý + kế toán |
| 50-500 triệu | RFQ chính thức, chấm điểm, TCO | giám đốc |
| Trên 500 triệu | RFP/RFQ, 2 người mở hồ sơ, hợp đồng, pháp chế xem | chủ doanh nghiệp/HĐQT |

Hạn mức là gợi ý; không chia nhỏ đơn để lách.

### 4.3. Đo tiết kiệm cho trung thực

**Tại sao cần quy tắc?** Người mua dễ tự tuyên bố "tiết kiệm" so với giá chào ban đầu cao bất thường.

- **Tiết kiệm giá thật** = (giá kỳ trước đã trả − giá mới) × lượng thực mua, loại ảnh hưởng chỉ số nguyên liệu.
- **Tránh chi phí (cost avoidance)**: ngăn giá tăng; báo cáo riêng, không cộng vào tiết kiệm.
- Đối chiếu với kế toán: tiết kiệm không xuất hiện trong chi phí thực thì chưa phải tiết kiệm.
- Trừ chi phí chuyển đổi và tăng tồn kho (xem [06-working-capital-management.md](../3-financial-management/06-working-capital-management.md)).

### 4.4. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách làm đúng |
|---|---|---|
| Chọn theo giá rẻ nhất | lỗi, trễ, tăng tổng chi phí | TCO |
| Đổi tiêu chí sau khi mở giá | mất công bằng, nguy cơ thông đồng | công bố trước |
| Kéo dài nợ nhà cung cấp quá hạn để giữ tiền | mất ưu tiên giao khi khan hiếm | trả đúng hạn, đàm phán hạn rõ ràng |
| Hợp đồng miệng | không ràng buộc được chất lượng | PO + điều khoản |
| Một người làm từ đặt đến trả | dễ gian lận | tách nhiệm vụ |
| Tin lời "nguồn khan hiếm" không kiểm chứng | mua giá đắt, tồn dư | hỏi nguồn thứ ba, xem chỉ số |
| Đặt MOQ lớn để được giá | vốn đọng, hàng cũ | tính $H$ trong TCO |

### 4.5. Vị thế của SME nhỏ khi không có sức mạnh mua

- Gộp nhu cầu với doanh nghiệp cùng ngành hoặc mua qua hội (lưu ý: phối hợp mua chung khác với thỏa thuận hạn chế cạnh tranh, hỏi luật sư nếu chia thị trường hay ấn định giá).
- Đề nghị cam kết lượng và lịch đặt ổn định để đổi giá.
- Chuẩn hóa quy cách để dùng loại phổ biến.
- Trả đúng hạn, phản hồi lỗi nhanh, để được ưu tiên khi thiếu hàng.

---

## V. Tools & Templates

### 5.1. Công cụ

| Nhu cầu | Công cụ | Ghi chú |
|---|---|---|
| Bắt đầu (spend analysis, TCO, chấm điểm) | Excel/Google Sheets | đủ cho phần lớn SME |
| P2P cơ bản (PR, PO, kho, hóa đơn) | Odoo (module Mua hàng), phần mềm kế toán/ERP trong nước | trang giá Odoo niêm yết gói Standard khoảng 31,10 USD/người/tháng trả năm (tra 25/12/2026; giá tại VN và khuyến mãi có thể khác, hỏi trực tiếp) |
| Hóa đơn, chữ ký điện tử | nhà cung cấp hóa đơn điện tử được phép | theo quy định thuế hiện hành |
| Sàn/mạng đấu thầu công | Hệ thống mạng đấu thầu quốc gia | áp dụng cho gói thầu thuộc phạm vi Luật Đấu thầu |

Giá phần mềm thay đổi nhanh; luôn xin báo giá kèm phí triển khai, đào tạo, tích hợp.

### 5.2. Mẫu bảng TCO (Google Sheets/Excel)

```
Cột: NCC | P | Cước | D (kg/năm) | MOQ | h | lỗi% | công/đv | trễ% | phí trễ | ngày trả chậm | r
Lưu kho H     = MOQ/2 * P * h / D
Chất lượng Q  = lỗi% * (P + công_dv)
Giao trễ L    = trễ% * phí_trễ
Lợi trả chậm  = P * r * ngày / 365
TCO           = P + Cước + H + Q + L - Lợi_trả_chậm
TCO năm       = TCO * D
```

### 5.3. Mã Python tính TCO và độ nhạy (chạy được, chỉ dùng thư viện chuẩn)

```python
def tco(p, cuoc, moq, loi, tre, ngay, D=45000, h=0.22, r=0.14,
        cong=45000, phi_tre=30000):
    H = moq / 2 * p * h / D
    Q = loi * (p + cong)
    L = tre * phi_tre
    T = p * r * ngay / 365
    return p + cuoc + H + Q + L - T

ncc = {"A": (118000, 1500, 2000, .02, .03, 30),
       "B": (112000, 3200, 5000, .055, .14, 0),
       "C": (124000, 800, 1000, .008, .01, 45)}
for ten, a in ncc.items():
    print(ten, round(tco(*a)), "phi trễ x2:", round(tco(*a, phi_tre=60000)))
```

### 5.4. Mẫu RFQ một trang

```
RFQ số: ...   Ngày phát: ...   Hạn nộp: ...   Đầu mối duy nhất: ...
1. Quy cách (đo được) + mẫu tham chiếu
2. Lượng năm, nhịp giao, địa điểm giao
3. Điều kiện giao, đóng gói, hóa đơn
4. Bảng giá theo mẫu (đơn giá, cước, thuế, hiệu lực giá)
5. Lead time, MOQ, công suất, nguyên liệu đầu vào mua ở đâu
6. Thanh toán, bảo hành, phạt trễ, chỉ số điều chỉnh giá
7. Điều kiện loại trực tiếp + tiêu chí, trọng số, công thức điểm giá
8. Cam kết liêm chính, khai báo xung đột lợi ích
```

### 5.5. Mẫu hợp đồng khung: các mục cần có

Phạm vi và quy cách; giá và cơ chế điều chỉnh; lịch giao và phạt trễ; nghiệm thu, hàng lỗi, đổi trả; thanh toán; công suất dự phòng; sở hữu khuôn/thiết kế; bảo mật; liêm chính và quyền kiểm tra; bất khả kháng; chấm dứt, chuyển giao khi chấm dứt; giải quyết tranh chấp. Đưa luật sư rà soát trước khi ký hợp đồng lớn.

---

## VI. Bài tập thực hành

**Bài 1 (Đòn bẩy lợi nhuận).** Doanh thu 30 tỷ, mua ngoài 18 tỷ, lợi nhuận 1,5 tỷ. Giảm 2% chi mua ngoài thì lợi nhuận tăng bao nhiêu %? Cần thêm bao nhiêu doanh thu để đạt cùng mức lợi nhuận?

*Đáp án*: tiết kiệm 0,36 tỷ; lợi nhuận +24%. Biên 5% nên cần thêm $0{,}36/0{,}05 = 7{,}2$ tỷ doanh thu (+24%).

**Bài 2 (TCO).** Hai nhà cung cấp, nhu cầu 20.000 đơn vị/năm, $h = 20\%$, $r = 12\%$. X: giá 50.000, cước 2.000, MOQ 4.000, lỗi 3%, công 10.000/đơn vị, trễ 8%, phí trễ 20.000, trả chậm 0. Y: giá 53.000, cước 1.000, MOQ 1.000, lỗi 1%, cùng công, trễ 2%, trả chậm 30 ngày. Chọn ai?

*Đáp án*: X: $H = 1.000$; $Q = 1.800$; $L = 1.600$; $TCO = 56.400$. Y: $H = 265$; $Q = 630$; $L = 400$; $T \approx 523$; $TCO \approx 54.772$. Chọn Y (rẻ hơn khoảng 1.628 đồng/đơn vị, khoảng 32,6 triệu/năm) dù giá niêm yết cao hơn 6%.

**Bài 3 (Công thức điểm giá).** Ba giá: 100, 104, 125. Tính điểm giá theo tỷ lệ và min-max, nhận xét về giá 104.

*Đáp án*: tỷ lệ: 5,00; 4,81; 4,00. Min-max: 5,00; 4,36; 1,00. Với min-max, chỉ cần người đắt nhất đổi giá thì điểm của 104 đổi theo; đó là lý do cần công bố công thức trước.

**Bài 4 (Đa nguồn).** Mỗi nguồn gián đoạn 8%/năm, nguyên nhân chung 3%. Tính xác suất mất cả hai.

*Đáp án*: $q = (8\% - 3\%)/97\% \approx 5{,}155\%$; $P = 3\% + 97\% \times q^2 \approx 3{,}258\%$, không phải $0{,}64\%$.

**Bài 5 (Tình huống).** Trưởng phòng mua đề xuất chia một đơn 120 triệu thành ba đơn 40 triệu cùng nhà cung cấp trong một tuần. Bạn kiểm gì?

*Đáp án gợi ý*: dấu hiệu lách hạn mức duyệt (50 triệu trong bảng 4.2); xem lịch nhu cầu thật; xét theo tổng giá trị; kiểm xung đột lợi ích; lưu ý quy định gộp ngưỡng thanh toán không tiền mặt nếu trong cùng ngày.

**Bài 6 (Should-cost).** Với mô hình mục 2.9.2, giá sợi 70.000. Tính giá hợp lý.

*Đáp án*: $70.000 \times 1{,}08 = 75.600$; trực tiếp 105.600; nhân $1{,}08 \times 1{,}09 = 1{,}1772$ được 124.312; cộng 1.500 ≈ **125.812** đồng/kg.

**Bài 7 (Thực hành).** Lấy 30 hóa đơn mua gần nhất: gom nhóm, tính tỷ lệ mua không có PO, chọn một nhóm để viết quy cách đo được. Kết quả mong đợi: 1 bảng ABC, 1 trang quy cách.

---

## PHỤ LỤC: CHECKLIST MUA HÀNG VÀ TÌM NGUỒN TỔNG HỢP

### Trước khi mua
- □ Có đề nghị mua ghi quy cách đo được, lượng, ngày cần
- □ Đã biết nhóm hàng thuộc ô Kraljic nào
- □ Người đề nghị, duyệt, nhận, trả tiền khác nhau

### Khi tìm nguồn
- □ Chọn đúng công cụ RFI/RFQ/RFP
- □ Mọi nhà cung cấp nhận cùng nội dung, cùng hạn
- □ Công bố trước điều kiện loại, trọng số, công thức điểm giá
- □ Tính TCO và thử độ nhạy
- □ Có should-cost cho nhóm lớn; giải thích giá quá thấp
- □ Đơn nguồn đã có kế hoạch dự phòng và biết nguyên nhân chung của hai nguồn

### Khi ký và triển khai
- □ Hợp đồng có chất lượng, phạt trễ, điều chỉnh giá, chấm dứt
- □ Chạy lô thử trước khi chuyển lượng lớn
- □ Đối chiếu ba chiều PO - GRN - hóa đơn
- □ Thanh toán không dùng tiền mặt khi cần khấu trừ (đối chiếu quy định)

### Liêm chính và đo lường
- □ Khai báo xung đột lợi ích, quy tắc quà tặng
- □ Xác minh khi đổi tài khoản nhận tiền
- □ Đo tiết kiệm so với giá đã trả, tách cost avoidance
- □ Rà soát Kraljic và nhà cung cấp mỗi 6-12 tháng

### Bảng công thức và khung tổng hợp

| Công cụ | Công thức/Khung | Dùng khi |
|---|---|---|
| TCO | $P + F + H + Q + L - T$ | so sánh nhà cung cấp |
| Lưu kho theo MOQ | $MOQ/2 \times P \times h / D$ | đánh giá MOQ |
| Lợi ích trả chậm | $P \times r \times \text{ngày}/365$ | so điều khoản thanh toán |
| Điểm có trọng số | $\sum w_i s_i$ | chọn nhà cung cấp |
| Điểm giá tỷ lệ | $5 \times P_{min}/P$ | công bố trước khi mở giá |
| Should-cost | (vật liệu + gia công) × (1 + chung) × (1 + lãi) + vận chuyển | kiểm giá |
| Điều chỉnh giá | $P_0(a + b I_1/I_0 + c W_1/W_0)$ | hợp đồng dài hạn |
| Hai nguồn | $\beta + (1-\beta)q^2$ | xét rủi ro chung |
| Ngưỡng dự phòng | $p \ge \text{phí}/L$ | quyết định nguồn thứ hai |
| Kraljic | 4 ô theo tác động và rủi ro | chọn chiến lược |

---

*Tài liệu tham khảo: Kraljic, P. (1983), "Purchasing Must Become Supply Management", Harvard Business Review; Dyer, J. H. (1996), "How Chrysler Created an American Keiretsu", Harvard Business Review; Ellram, L. M. (1995), "Total cost of ownership: an analysis approach for purchasing", International Journal of Physical Distribution & Logistics Management; Caniëls, M. C. J. & Gelderman, C. J. (2005), "Purchasing strategies in the Kraljic matrix: a power and dependence perspective", Journal of Purchasing & Supply Management; Jap, S. (2002, 2007) về đấu giá ngược; Fortune và Irish Times (8/2016) về Volkswagen - Prevent; VnExpress và báo Lào Cai (2024) về vụ Việt Á; Luật thuế GTGT 48/2024/QH15, Nghị định 181/2025/NĐ-CP, Luật 86/2025/QH15, Luật 90/2025/QH15 (cần đối chiếu văn bản hiện hành); trang giá Odoo (tra 25/12/2026).*
