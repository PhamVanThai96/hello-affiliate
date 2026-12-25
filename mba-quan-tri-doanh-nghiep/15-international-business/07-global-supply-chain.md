# 07. Chuỗi cung ứng toàn cầu (Global Supply Chain)

> **Mục tiêu**: Biết thiết kế mạng lưới sản xuất - cung ứng xuyên biên giới, chọn nguồn cung bằng **tổng chi phí đến kho** thay vì đơn giá, đánh giá **China+1** bằng số, quản trị rủi ro đứt gãy và đáp ứng yêu cầu truy xuất - carbon (CBAM, EUDR) khi bán ra thế giới.

> **Phạm vi**: Nền tảng SCM (SCOR, Bullwhip, Kraljic, scorecard nhà cung cấp, TCO cơ bản) đã có ở [Quản trị chuỗi cung ứng](../6-operations-management/03-supply-chain-management.md), bài này **không lặp lại** mà chỉ đi vào phần "xuyên biên giới". Thông tin chính sách được tra cứu đến **25/12/2026** và đổi rất nhanh: cần đối chiếu văn bản hiện hành; nội dung không phải tư vấn pháp lý, thuế hay đầu tư.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: Checklist chuỗi cung ứng toàn cầu tổng hợp](#phụ-lục-checklist-chuỗi-cung-ứng-toàn-cầu-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh cần giải quyết

Một chiếc áo, một chiếc điện thoại hay một con bu lông thường đi qua nhiều nước trước khi đến tay người mua: bông từ nước này, vải từ nước khác, may ở Việt Nam, bán tại Đức. **Chuỗi cung ứng toàn cầu** là mạng lưới các nhà cung cấp, nhà máy, kho, hãng vận tải, cơ quan hải quan và khách hàng ở nhiều quốc gia phối hợp để làm ra và giao sản phẩm.

So với chuỗi trong nước, chuỗi xuyên biên giới thêm năm biến số mà bảng giá không thể hiện:

| Biến số thêm vào | Hậu quả nếu bỏ qua |
|---|---|
| Khoảng cách và thời gian dài | Vốn bị chôn trong hàng đang đi đường; dự báo sai lâu mới sửa được |
| Thuế quan và quy tắc xuất xứ | Mất ưu đãi FTA, bị truy thu, lợi nhuận đảo chiều sau một đêm |
| Tỷ giá | Giá vốn đổi trong khi giá bán đã chốt (xem [quản trị ngoại hối](./05-foreign-exchange-management.md)) |
| Chính trị, địa lý | Cấm vận, tắc eo biển, đóng cửa nhà máy (xem [rủi ro quốc gia](./06-country-risk-analysis.md)) |
| Quy định của thị trường đích | Hàng bị giữ ở cảng vì thiếu dữ liệu nguồn gốc hoặc carbon |

### 1.2. Vì sao doanh nghiệp trải chuỗi ra nhiều nước?

Bốn động lực thường gặp, mỗi động lực dẫn đến một kiểu thiết kế khác nhau:

1. **Chi phí**: lao động, năng lượng, đất, quy mô cụm ngành.
2. **Năng lực**: công nghệ, nhà cung cấp chuyên sâu, kỹ sư (ví dụ cụm điện tử Đông Á).
3. **Thị trường**: sản xuất gần người mua để giao nhanh, đáp ứng tỷ lệ nội địa hóa.
4. **Tiếp cận thương mại**: chọn nơi sản xuất để hưởng ưu đãi FTA.

Phần lý thuyết "vì sao các nước chuyên môn hóa" nằm ở [lý thuyết thương mại quốc tế](./04-international-trade-theories.md); ở đây ta quan tâm đến quyết định của **một doanh nghiệp**.

### 1.3. Chuỗi giá trị toàn cầu (Global Value Chain) và quyền lực trong chuỗi

Khung **quản trị chuỗi giá trị toàn cầu** của Gereffi, Humphrey và Sturgeon (2005) trả lời câu hỏi: *ai ra luật trong chuỗi, và nhà cung cấp nhỏ bị ràng buộc đến đâu?* Câu trả lời phụ thuộc ba yếu tố: giao dịch phức tạp đến mức nào, có mã hóa thành tiêu chuẩn được không, và nhà cung cấp giỏi đến đâu.

| Kiểu quản trị | Đặc điểm | Ví dụ điển hình (minh họa) | Vị thế nhà cung cấp |
|---|---|---|---|
| **Thị trường (Market)** | Mua theo giá, đổi người bán dễ | Ốc vít tiêu chuẩn, bao bì phổ thông | Tự do nhưng bị ép giá |
| **Mô-đun (Modular)** | NCC làm cả cụm theo đặc tả chuẩn | Gia công điện tử theo hợp đồng | Khá mạnh nếu phục vụ nhiều khách |
| **Quan hệ (Relational)** | Hai bên cùng phát triển, tin cậy cao | Linh kiện thiết kế riêng | Khó bị thay, khó rời đi |
| **Bị chi phối (Captive)** | NCC nhỏ phụ thuộc một khách lớn, bị giám sát chặt | Gia công may theo mẫu | Yếu nhất |
| **Thứ bậc (Hierarchy)** | Tự làm trong công ty (FDI) | Nhà máy 100% vốn | Không còn là NCC độc lập |

**Đường cong nụ cười (Smile Curve)**, ý tưởng gắn với Stan Shih (sáng lập Acer) đầu thập niên 1990: giá trị gia tăng thường cao ở hai đầu (thiết kế, thương hiệu, phân phối) và thấp ở giữa (lắp ráp).

```
Giá trị gia tăng
  cao │ R&D/thiết kế                              Thương hiệu/dịch vụ
      │    ●                                               ●
      │      ●                                           ●
      │         ●                                    ●
 thấp │             ●───── Lắp ráp / gia công ─────●
      └──────────────────────────────────────────────────────►
          Trước sản xuất          Sản xuất           Sau sản xuất
```

Đây là **mô hình khái quát**, không phải quy luật: nhiều nhà sản xuất có quy trình khó (chip, khuôn mẫu chính xác) vẫn thu biên cao ở khâu "giữa". Bài học cho SME Việt: đừng chỉ hỏi "làm rẻ hơn thế nào" mà hỏi "làm thế nào để đi từ *captive* sang *modular/relational*".

### 1.4. Vai trò chiến lược của nhà máy ở nước ngoài (Ferdows)

Kasra Ferdows (1997) nhận thấy các công ty hay đặt nhà máy chỉ vì chi phí rẻ rồi bỏ phí tiềm năng. Ông xếp nhà máy theo hai trục: *lý do chọn địa điểm* (chi phí thấp, tiếp cận kỹ năng, gần thị trường) và *năng lực của nhà máy* (thấp, cao).

| Lý do chọn địa điểm | Năng lực thấp | Năng lực cao |
|---|---|---|
| Chi phí thấp | **Offshore** (làm theo chỉ đạo) | **Source** (chủ động mua, cải tiến) |
| Gần thị trường | **Server** (phục vụ thị trường địa phương) | **Contributor** (đóng góp thiết kế sản phẩm) |
| Tiếp cận tri thức | **Outpost** (thu thập kiến thức) | **Lead** (dẫn dắt công nghệ cho cả mạng lưới) |

### 1.5. Bảng phân biệt thuật ngữ

| Thuật ngữ | Nghĩa | Hay bị nhầm với |
|---|---|---|
| **Offshoring** | Chuyển hoạt động ra nước ngoài (tự làm hoặc thuê) | Outsourcing (thuê ngoài, có thể ngay trong nước) |
| **Nearshoring** | Chuyển đến nước gần thị trường tiêu thụ | Reshoring |
| **Reshoring** | Đưa sản xuất về nước mình | Nearshoring |
| **Friendshoring** | Ưu tiên nước có quan hệ chính trị ổn định (xem [toàn cầu hóa](./01-globalization.md)) | Nearshoring (tiêu chí là khoảng cách) |
| **China+1** | Giữ nguồn/nhà máy ở Trung Quốc **và** thêm ít nhất một nước khác | "Rời Trung Quốc", hoặc tệ hơn là "đổi nhãn" |
| **Transshipment** (chuyển tải lẩn tránh) | Đi qua nước thứ ba mà không chế biến đủ để đổi xuất xứ | China+1 hợp pháp |

### 1.6. Năm hiểu lầm cần sửa ngay

1. **"Chuỗi cung ứng toàn cầu = logistics quốc tế"**. Logistics là một mảng; chuỗi cung ứng gồm cả nguồn cung, sản xuất, dữ liệu, tiền và tuân thủ.
2. **"Đơn giá thấp nhất là rẻ nhất"**. Phải tính tổng chi phí đến kho (mục 2.4).
3. **"China+1 nghĩa là rời Trung Quốc"**. Nhiều chuỗi "+1" vẫn nhập phần lớn nguyên liệu từ Trung Quốc (mục 2.3).
4. **"CBAM, EUDR và CSDDD là một thứ"**. CBAM tính carbon của một số hàng nhập khẩu; EUDR cấm một số hàng gắn với phá rừng; CSDDD là nghĩa vụ thẩm định nhân quyền - môi trường của doanh nghiệp rất lớn (mục 2.7).
5. **"Đa nguồn thì hết rủi ro"**. Hai nhà cung cấp cùng mua một nguyên liệu từ một nhà máy thứ cấp vẫn là **đơn nguồn ẩn** (mục 2.6).

---

## II. Chi tiết từng thành phần

### 2.1. Thiết kế mạng lưới toàn cầu (Global Network Design)

#### 2.1.1. Ba tầng quyết định

| Tầng | Chân trời | Câu hỏi | Đổi ý được không? |
|---|---|---|---|
| Chiến lược | 3-10 năm | Đặt nhà máy/nước nào? Tự làm hay thuê? | Rất đắt |
| Chiến thuật | 6-24 tháng | Phân bổ sản lượng, chọn NCC, hợp đồng vận tải | Được, có chi phí |
| Vận hành | Ngày - tuần | Đặt hàng, đi tàu hay máy bay | Dễ |

Vì quyết định chiến lược khó đảo ngược, cần kiểm tra bằng kịch bản ([scenario planning](../1-strategic-management/07-scenario-planning.md)) trước khi ký.

#### 2.1.2. Chọn địa điểm bằng chấm điểm có trọng số

**Tại sao?** Quyết định địa điểm trộn yếu tố tiền (lương, thuê đất) với yếu tố khó quy tiền (kỹ năng, rủi ro chính sách). Bảng chấm điểm buộc nhóm nói rõ *cái gì quan trọng hơn* trước khi nhìn kết quả.

$$S_j = \sum_{i=1}^{n} w_i \cdot s_{ij}, \qquad \sum w_i = 1$$

($w_i$: trọng số tiêu chí $i$; $s_{ij}$: điểm 1-5 của địa điểm $j$.)

*Giả định minh họa* cho một SME điện tử cân nhắc ba phương án: A (miền Bắc Việt Nam), B (miền Nam Việt Nam), C (một nước ASEAN láng giềng).

| Tiêu chí | Trọng số | A | B | C |
|---|---|---|---|---|
| Chi phí lao động, đất | 0,25 | 4 | 3 | 2 |
| Gần nhà cung cấp chính | 0,20 | 4 | 3 | 4 |
| Cảng, hạ tầng logistics | 0,15 | 3 | 4 | 4 |
| Tiếp cận thị trường, FTA | 0,15 | 4 | 4 | 3 |
| Tay nghề lao động | 0,10 | 4 | 3 | 4 |
| Rủi ro chính sách, điện, thiên tai (điểm cao = ít rủi ro) | 0,15 | 3 | 4 | 4 |
| **Điểm tổng** | 1,00 | **3,70** | **3,45** | **3,35** |

**Phân tích độ nhạy (bắt buộc)**: đổi trọng số sang ưu tiên chi phí (0,40 cho chi phí; 0,15; 0,10; 0,15; 0,10; 0,10) được A = 3,80; B = 3,35; C = 3,05. Thứ hạng **không đổi**, nên kết luận chọn A là vững. Nếu thứ hạng đảo khi đổi trọng số nhẹ, bảng điểm chưa đủ để quyết định, cần thêm dữ liệu chi phí thật.

**Giới hạn**: điểm số là phán đoán chủ quan được "mặc áo số". Đừng dùng để hợp thức hóa lựa chọn đã quyết.

#### 2.1.3. Trọng tâm (Center of Gravity): điểm khởi đầu, không phải đáp án

Phương pháp trọng tâm tính vị trí kho "trung bình theo khối lượng":

$$x^* = \frac{\sum x_i V_i}{\sum V_i}, \qquad y^* = \frac{\sum y_i V_i}{\sum V_i}$$

*Giả định minh họa*: nhu cầu tấn/năm tại Hà Nội (4.000), Đà Nẵng (1.000), TP.HCM (5.000), Cần Thơ (1.500). Kết quả: vĩ độ $14{,}71$, kinh độ $106{,}41$. Điểm này rơi **ra ngoài lãnh thổ Việt Nam**, về phía tây khu vực Tây Nguyên. Phương pháp dùng đường chim bay, bỏ qua đường bộ, cảng, biên giới và giá thuê, nên chỉ để khoanh vùng tìm kiếm. Ở đây câu trả lời thực tế thường là **hai kho** (Bắc và Nam), không phải một kho "giữa".

#### 2.1.4. Bao nhiêu kho? Quy tắc căn bậc hai

**Tại sao?** Gom tồn kho về một nơi thì biến động nhu cầu các vùng bù trừ nhau, nên tồn kho an toàn giảm. Nếu nhu cầu các vùng độc lập và giống nhau, tổng tồn an toàn khi có $n$ kho tỷ lệ với $\sqrt{n}$ (Maister, 1976):

$$SS(n) = z \cdot \sigma \cdot \sqrt{L} \cdot \sqrt{n}$$

($z$: hệ số mức phục vụ; $\sigma$: độ lệch chuẩn nhu cầu **toàn thị trường** mỗi tuần khi gom một kho; $L$: lead time tuần.)

*Giả định minh họa*: $z=1{,}65$; $\sigma = 3.000$; $L = 2$; giá trị 8 USD/đơn vị; chi phí giữ kho 22%/năm; 520.000 đơn vị/năm.

| Số kho | Tồn an toàn (đơn vị) | Chi phí giữ (USD) | Vận chuyển đến khách (USD) | Chi phí cố định kho (USD) | **Tổng (USD/năm)** |
|---|---|---|---|---|---|
| 1 | 7.000 | 12.321 | 624.000 | 60.000 | 696.321 |
| 3 | 12.125 | 21.340 | 416.000 | 150.000 | **587.340** |
| 5 | 15.653 | 27.550 | 374.400 | 240.000 | 641.950 |

**Diễn giải**: 3 kho tốt nhất. Thêm kho giảm cước giao hàng nhưng lợi ích giảm dần, còn chi phí cố định và tồn kho tăng. **Giới hạn**: nhu cầu các vùng tương quan mạnh (cùng mùa vụ, cùng khuyến mãi) thì lợi ích gom kho nhỏ hơn quy tắc dự đoán. Công thức tồn kho an toàn đầy đủ: [quản trị tồn kho](../6-operations-management/04-inventory-management.md).

### 2.2. Nguồn cung toàn cầu (Global Sourcing)

#### 2.2.1. Tự làm, thuê gia công hay liên doanh?

| Tiêu chí | Nghiêng về tự làm | Nghiêng về mua/thuê |
|---|---|---|
| Năng lực tạo khác biệt | Cốt lõi | Phổ thông |
| Rủi ro lộ công nghệ | Cao | Thấp |
| Quy mô sản lượng | Đủ lớn để khấu hao | Nhỏ, biến động |
| Thị trường nhà cung cấp | Ít, dễ bị ép | Nhiều, cạnh tranh |

Các phương thức thâm nhập (OEM, hợp đồng gia công, liên doanh, FDI) xem [phương thức thâm nhập](./02-entry-modes.md).

#### 2.2.2. Đơn nguồn, song nguồn, đa nguồn

Đơn nguồn cho giá tốt và quan hệ sâu nhưng tạo điểm gãy duy nhất. Song nguồn "trả phí bảo hiểm" hằng năm để giảm thiệt hại khi có sự cố.

*Giả định minh họa*: mua 10 triệu linh kiện/năm, giá 2 USD. Xác suất nguồn chính gián đoạn dài: 5%/năm. Thiệt hại nếu đơn nguồn: 40 triệu USD; nếu đã có nguồn phụ 30% sản lượng: 12 triệu USD. Nguồn phụ đắt hơn 6%.

| Phương án | Phí bảo hiểm/năm (USD) | Thiệt hại kỳ vọng/năm (USD) | Tổng (USD) |
|---|---|---|---|
| Đơn nguồn | 0 | 2.000.000 | 2.000.000 |
| Song nguồn 70/30 | 360.000 | 600.000 | **960.000** |

Song nguồn vẫn đáng làm khi xác suất sự cố lớn hơn khoảng **1,29%/năm** ($360.000 / (40{.}000{.}000 - 12{.}000{.}000)$). Đây là cách nói chuyện với ban giám đốc: không tranh luận "sự cố có xảy ra không" mà hỏi "ta có tin xác suất dưới 1,29% không?". **Giới hạn**: xác suất và thiệt hại là ước lượng khó kiểm chứng; hãy thử nhiều giá trị.

### 2.3. China+1 và tái cấu trúc địa lý

#### 2.3.1. Bối cảnh Việt Nam: "+1" vẫn gắn chặt với Trung Quốc

Theo số liệu sơ bộ của cơ quan Hải quan được báo chí dẫn lại cho **11 tháng 2026** ([Báo Văn Hóa](https://baovanhoa.vn/viet-nam-nhap-sieu-gan-150-ti-usd-tu-trung-quoc-sau-11-thang.html), [VnEconomy](https://vneconomy.vn/xuat-nhap-khau-11-thang-dat-tren-1137-ty-usd-ba-thang-lien-tiep-xuat-sieu.htm)):

| Chỉ tiêu (11T/2026) | Giá trị (tỷ USD) | Tỷ trọng |
|---|---|---|
| Nhập khẩu từ Trung Quốc | 240,05 | ≈ 41,9% tổng nhập khẩu 572,49 |
| Xuất khẩu sang Mỹ | 179,03 | ≈ 31,7% tổng xuất khẩu 564,68 |

Hình dạng chung: **đầu vào phụ thuộc một nguồn, đầu ra phụ thuộc một thị trường**. Số liệu gộp này không chứng minh hàng hóa đi chuyển tải, vì linh kiện nhập về được chế biến là hoạt động bình thường của chuỗi giá trị. Nhưng nó giải thích vì sao cơ quan thương mại nước nhập khẩu soi kỹ xuất xứ.

#### 2.3.2. Thuế quan Mỹ: phải đọc theo kỳ, không theo trí nhớ

Bức tranh đến 25/12/2026 (cần đối chiếu thông báo chính thức):

| Mốc | Diễn biến | Trạng thái |
|---|---|---|
| 02/2026 | Tòa án Tối cao Mỹ bác việc dùng IEEPA để áp thuế; sau đó áp phụ thu tạm theo Section 122 | Đã qua |
| 24/07/2026 | Phụ thu Section 122 hết hạn; Section 301 (lao động cưỡng bức) áp **12,5%** lên hàng Việt Nam thuộc diện chịu thuế, có danh mục miễn trừ ([Federal Register](https://www.federalregister.gov/documents/2026/07/28/2026-15181/notice-of-actions-in-section-301-investigations-of-acts-policies-and-practices-of-various-economies), [EY](https://taxnews.ey.com/news/2026-1607-ustr-finalizes-section-301-forced-labor-tariffs-on-60-economies-additional-tariffs-of-10-percent-or-125-percent-take-effect-24-july-2026)) | Đang áp dụng |
| 03/12/2026 | USTR công bố **đề xuất** Section 301 về dư thừa công suất: đến 35% với Việt Nam (tính gộp cả Section 301 hiện có), phương án 20% nếu đạt hiệp định; hạn góp ý 05/01/2027, điều trần từ 25/01/2027 ([Federal Register](https://www.federalregister.gov/documents/2026/12/03/2026-24545/notice-of-determination-and-request-for-comments-concerning-proposed-action-in-the-section-301)) | **Chưa áp dụng** |
| 14/12/2026 | Việt Nam - Mỹ ra tuyên bố chung kết thúc đàm phán Hiệp định thương mại đối ứng; **chưa ký**, bài tra cứu không nêu mức thuế ([VietnamPlus](https://en.vietnamplus.vn/vietnam-us-sign-joint-statement-concluding-negotiations-on-reciprocal-trade-agreement-post357199.vnp)) | Chờ thủ tục |

**Kịch bản hóa thay vì đoán**. *Giả định minh họa*: giá FOB 10 USD/sản phẩm, thuế MFN 5%, cộng Section 301 theo ba kịch bản (hiểu đơn giản là tổng phần 301 bằng mức kịch bản):

| Kịch bản phần Section 301 | Thuế trên mỗi sản phẩm (USD) |
|---|---|
| 12,5% (hiện hành) | 1,75 |
| 20% (phương án có hiệp định) | 2,50 |
| 35% (mức trần đề xuất) | 4,00 |

Chênh 2,25 USD/sản phẩm giữa thấp nhất và cao nhất. Khi báo giá, hãy ghi rõ **điều khoản chia sẻ biến động thuế** và Incoterms (ai chịu thuế nhập khẩu, xem [Incoterms, thanh toán và FTA](./10-incoterms-payment-and-fta.md)).

#### 2.3.3. Xuất xứ: ranh giới giữa "+1" thật và chuyển tải

Hàng được coi là xuất xứ Việt Nam khi đáp ứng quy tắc xuất xứ áp dụng cho thị trường đó (chuyển đổi mã HS, hàm lượng giá trị khu vực, công đoạn gia công cụ thể, hoặc tiêu chí "biến đổi cơ bản" theo luật nước nhập khẩu). Thay nhãn, đóng gói lại, lắp ráp đơn giản thường **không đủ**. Khai sai xuất xứ dẫn đến truy thu, phạt, mất ưu đãi và có thể trách nhiệm hình sự. Hãy giữ hồ sơ BOM, hóa đơn, quy trình sản xuất và giải thích được từng công đoạn tạo giá trị.

#### 2.3.4. "+1" có đáng tiền không? Điểm hòa vốn

Cơ sở sản xuất thứ hai thêm chi phí cố định (quản lý, khuôn, kiểm định, nhân sự) nhưng có thể giảm chi phí biến đổi (thuế, cước, lương):

$$Q^* = \frac{F}{\Delta c}$$

($F$: chi phí cố định tăng thêm mỗi năm; $\Delta c$: tiết kiệm trên mỗi đơn vị.)

*Giả định minh họa*: $F = 900.000$ USD; $\Delta c = 0{,}55$ USD. $Q^* \approx 1.636.364$ đơn vị/năm.

| Sản lượng/năm | Lãi/lỗ tăng thêm (USD) |
|---|---|
| 1.000.000 | -350.000 |
| 2.000.000 | +200.000 |
| 3.000.000 | +750.000 |

Vì $\Delta c$ phần lớn đến từ chính sách thuế có thể đổi, hãy coi nó là biến ngẫu nhiên: tính lại với $\Delta c = 0{,}3$ (khi ưu đãi mất) trước khi đầu tư.

### 2.4. Tổng chi phí đến kho (Total Landed Cost - TLC) trong mua hàng quốc tế

#### 2.4.1. Công thức mở rộng

Công thức TCO cơ bản xem ở [bài SCM](../6-operations-management/03-supply-chain-management.md). Mua xuyên biên giới cần tách thêm:

$$TLC = P + F + I + D + C_{pipe} + C_{inv} + C_{qual} + C_{delay}$$

| Thành phần | Công thức ước tính | Vì sao phải có |
|---|---|---|
| $P$ giá mua | báo giá | |
| $F+I$ cước, bảo hiểm | cước/đơn vị + % giá | Cước biển biến động mạnh |
| $D$ thuế nhập khẩu | thuế suất × trị giá tính thuế | Phụ thuộc mã HS và C/O |
| $C_{pipe}$ hàng đi đường | $P \times i \times L/365$ | Đã trả tiền nhưng chưa bán được |
| $C_{inv}$ tồn chu kỳ + an toàn | $(Q_{lô}/2 + SS) \times P \times i / Q_{năm}$ | Xa nguồn thì phải trữ nhiều hơn |
| $C_{qual}$ chất lượng | $P \times \%lỗi \times$ hệ số xử lý | Trả hàng quốc tế rất đắt |
| $C_{delay}$ giao trễ | số lần trễ kỳ vọng × chi phí mỗi lần $/Q_{năm}$ | Dừng chuyền, đi máy bay gấp |

VAT khâu nhập khẩu thường được khấu trừ nên không tính vào TLC, nhưng **ảnh hưởng dòng tiền** (cần đối chiếu văn bản hiện hành).

#### 2.4.2. Ví dụ: chọn nguồn vải

*Giả định minh họa*: xưởng may mua 600.000 m vải/năm; chi phí vốn $i = 14\%$; lô hàng 4 tuần; hệ số xử lý lỗi 1,5; mỗi lần trễ tốn 9.000 USD; thuế suất là số giả định, phải tra biểu thuế thực.

| USD/m | Trung Quốc có C/O form E | Trung Quốc không C/O | Ấn Độ | Trong nước |
|---|---|---|---|---|
| Giá $P$ | 2,000 | 2,000 | 1,880 | 2,220 |
| Cước + bảo hiểm | 0,106 | 0,106 | 0,166 | 0,030 |
| Thuế nhập khẩu | 0 | 0,253 (12%) | 0 (có C/O) | 0 |
| Hàng đi đường | 0,015 | 0,015 | 0,032 | 0,006 |
| Tồn chu kỳ + an toàn | 0,027 | 0,027 | 0,041 | 0,021 |
| Chất lượng | 0,060 | 0,060 | 0,099 | 0,050 |
| Giao trễ | 0,060 | 0,060 | 0,090 | 0,030 |
| **TLC/m** | **2,268** | **2,521** | **2,307** | **2,357** |
| **TLC/năm (USD)** | **1.360.959** | **1.512.591** | **1.384.369** | **1.414.098** |
| Lead time, mức trễ | 20 ngày, 4 lần | 20 ngày, 4 lần | 45 ngày, 6 lần | 7 ngày, 2 lần |

**Diễn giải từng bước**:
1. Theo đơn giá, Ấn Độ rẻ nhất (1,88). Theo TLC, Ấn Độ đứng sau Trung Quốc có C/O vì lead time dài, lỗi và trễ nhiều.
2. **Một tờ C/O đáng giá khoảng 151.632 USD/năm** ở ví dụ này. Việc xin chứng từ xuất xứ đúng là việc của mua hàng, không phải "giấy tờ phụ".
3. Trong nước đắt hơn Trung Quốc có C/O khoảng 53.139 USD/năm. Nhưng nếu thị trường xuất khẩu yêu cầu nguyên liệu trong khối (quy tắc xuất xứ của một số FTA), mua trong nước hoặc trong khối có thể giúp **áo thành phẩm** được hưởng thuế 0%. Khi đó phải so cả chuỗi, không so riêng vải.

#### 2.4.3. Đừng quên phương án đi máy bay

Biển rẻ nhưng chậm; hàng không đắt nhưng giải cứu được. So sánh: chi phí đi máy bay tăng thêm so với (chi phí vốn + rủi ro mất đơn do chờ biển). Với hàng giá trị cao, nhẹ, mùa vụ ngắn, đôi khi máy bay là rẻ nhất.

### 2.5. Cước biển, điểm nghẽn địa lý và vận tải

Theo UNCTAD, *Review of Maritime Transport 2026* (công bố 26/11/2026; số liệu đọc qua bản tóm tắt), thương mại hàng hải được dự báo **đi ngang trong 2026** rồi tăng 3,2% năm 2027; gián đoạn tại eo Hormuz làm lưu lượng giảm khoảng 95% đầu tháng 3/2026, và cước container giao ngay tăng hơn gấp đôi từ tháng 1 đến tháng 8/2026. Cùng lúc các điểm nghẽn Biển Đỏ - Suez, Biển Đen và Panama kéo dài hành trình ([UNCTAD](https://unctad.org/publication/review-maritime-transport-2026)).

**Bài học thiết kế**: đừng lập kế hoạch bằng một giá cước duy nhất. Giữ ba mức (bình thường, +50%, +150%), ký hợp đồng cước dài hạn cho một phần khối lượng, giữ một phương án tuyến/cảng thay thế và quy định ai chịu phụ phí chiến tranh, phụ phí nhiên liệu trong hợp đồng.

### 2.6. Rủi ro đứt gãy và khả năng phục hồi

Ma trận xác suất × tác động đã có ở [bài SCM](../6-operations-management/03-supply-chain-management.md). Với mạng toàn cầu nên dùng thêm hai chỉ số do David Simchi-Levi và cộng sự đề xuất (khoảng 2014), vì xác suất của sự kiện hiếm gần như không ước lượng được:

- **TTR (Time To Recover)**: thời gian để một mắt xích phục hồi năng lực sau khi hỏng.
- **TTS (Time To Survive)**: thời gian chuỗi vẫn phục vụ được khách khi mắt xích đó mất.

$$\text{Khoảng hở} = \max(0,\ TTR - TTS)$$

Câu hỏi đổi từ "sự cố có xảy ra không?" thành "**nếu** mắt xích này mất, ta chịu được bao lâu và phải chờ bao lâu?". Ưu tiên nơi khoảng hở × lợi nhuận mất mỗi tuần lớn nhất (tính ví dụ ở case Toyota).

**Bốn đòn bẩy phục hồi**:

| Đòn bẩy | Ví dụ | Đánh đổi |
|---|---|---|
| Dự phòng (redundancy) | Tồn kho chiến lược, công suất dư | Tốn vốn |
| Linh hoạt (flexibility) | Linh kiện dùng chung, khuôn di chuyển được | Tốn công thiết kế |
| Đa dạng hóa | Song nguồn khác khu vực địa lý | Mất lợi thế quy mô |
| Tầm nhìn (visibility) | Bản đồ NCC cấp 2, cấp 3 | Cần NCC chịu chia sẻ |

Công nghệ theo dõi lô hàng: [IoT](../13-technology-and-digital-transformation/07-iot-internet-of-things.md).

### 2.7. Truy xuất nguồn gốc và quy định bền vững ở thị trường đích

#### 2.7.1. CBAM (Carbon Border Adjustment Mechanism) của EU

**Vấn đề nó giải quyết**: nhà sản xuất trong EU trả tiền carbon (hệ thống EU ETS) còn hàng nhập thì không, dễ khiến sản xuất dời sang nơi quy định lỏng ("rò rỉ carbon").

- **Phạm vi hiện tại**: xi măng, sắt thép, nhôm, phân bón, điện, hydro ([Ủy ban châu Âu](https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en)).
- **Giai đoạn chính thức từ 01/01/2026**. Nghĩa vụ nằm ở **nhà nhập khẩu EU** (khai báo, được cấp phép, mua và nộp chứng chỉ). Nhà sản xuất nước ngoài không nộp trực tiếp nhưng bị hỏi dữ liệu phát thải và thường bị đàm phán giá.
- **Ngưỡng miễn**: nhà nhập khẩu có dưới 50 tấn hàng CBAM/năm được miễn (điện và hydro không áp ngưỡng này; cần đối chiếu văn bản).
- **Giá chứng chỉ** theo quý năm 2026, bình quân giá đấu giá ETS: Q3/2026 công bố 05/10/2026 là **82,32 EUR/tCO2** ([Ủy ban châu Âu](https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/price-cbam-certificates_en)); từ 2027 công bố theo tuần. Bán chứng chỉ từ 02/2027, hạn khai và nộp đầu tiên cho hàng 2026 là 30/09/2027.
- **Giá trị mặc định (default values)**: dùng khi không có dữ liệu thực đã thẩm tra, bị cộng thêm 10% (2026), 20% (2027), 30% (từ 2028) với đa số mặt hàng (Quy định thực thi (EU) 2025/2621; phân bón có mức riêng).
- **Điều chỉnh theo phân bổ miễn phí**: phần được trừ giảm dần theo "hệ số CBAM" 97,5% (2026), 95% (2027), 90% (2028), 77,5% (2029), 51,5% (2030), về 0 từ 2034. Ủy ban đã đề xuất nới lịch từ 2028 (chưa thành luật), cần theo dõi.

$$\text{Chi phí CBAM} \approx P_{cert} \times \max\big(0,\ E - f \times B\big) \times Q$$

($E$: phát thải nhúng tCO2/tấn; $B$: mức chuẩn (benchmark) tCO2/tấn; $f$: hệ số CBAM; $Q$: sản lượng tấn. Đây là **công thức đơn giản hóa**, chưa gồm hệ số hiệu chỉnh liên ngành và khoản trừ giá carbon đã trả ở nước xuất xứ.)

#### 2.7.2. EUDR (quy định chống phá rừng)

- **Hàng hóa**: cà phê, ca cao, cao su, gỗ, cọ dầu, đậu nành, gia súc và nhiều sản phẩm dẫn xuất trong phụ lục (phạm vi đang được rà soát).
- **Yêu cầu cốt lõi**: hàng không gắn với phá rừng sau **31/12/2020**, hợp pháp theo luật nước sản xuất, có **tọa độ vùng trồng** (thửa trên 4 ha cần đa giác; nhỏ hơn có thể dùng điểm) và tuyên bố thẩm định.
- **Ngày áp dụng** (sau Quy định (EU) 2025/2650): **30/12/2026** với doanh nghiệp lớn và vừa; doanh nghiệp siêu nhỏ, nhỏ lùi đến **30/06/2027** trừ sản phẩm thuộc phụ lục quy định gỗ EUTR, nhóm này vẫn 30/12/2026 ([EU Access2Markets](https://trade.ec.europa.eu/access-to-markets/en/news/delay-until-december-2026-and-other-developments-implementation-eudr-regulation)). Ủy ban đã rà soát đơn giản hóa (05/2026) mà không lùi ngày.
- **Việt Nam** được xếp **rủi ro thấp** (công bố 05/2025, sẽ rà soát; [Báo Chính phủ](https://en.baochinhphu.vn/viet-nam-classified-as-a-low-risk-country-under-eu-deforestation-law-111250524092529466.htm)): thẩm định đơn giản và tỷ lệ kiểm tra thấp hơn (1% so với 3% nhóm chuẩn, 9% rủi ro cao), **nhưng vẫn phải thu thập tọa độ và thông tin**.
- Mức phạt tối đa theo quy định khung ít nhất 4% doanh thu năm tại EU (mỗi nước thành viên cụ thể hóa).

#### 2.7.3. CSDDD, lao động cưỡng bức và các yêu cầu khác

| Quy định | Đối tượng trực tiếp | Vì sao SME Việt vẫn bị ảnh hưởng |
|---|---|---|
| CSDDD (sửa bởi Omnibus I, Chỉ thị (EU) 2026/470) | Doanh nghiệp trên 5.000 lao động và trên 1,5 tỷ EUR doanh thu; áp dụng từ 26/07/2029 ([CMS](https://cms.law/en/lux/legal-updates/final-adoption-of-omnibus-i-directive-simplifying-csrd-and-csddd)) | Khách lớn sẽ hỏi NCC; doanh nghiệp ≤1.000 lao động được từ chối yêu cầu vượt chuẩn tự nguyện |
| UFLPA (Mỹ, từ 06/2022) | Hàng nhập vào Mỹ | Giả định hàng liên quan Tân Cương vi phạm trừ khi chứng minh ngược lại; cần truy nguồn tới nguyên liệu |
| Section 301 lao động cưỡng bức | Hàng nhiều nền kinh tế | Ảnh hưởng thuế suất (mục 2.3.2) |

**Nguyên tắc**: đừng xây hệ thống riêng cho từng quy định. Xây **một lõi dữ liệu truy xuất** (lô → nhà cung cấp → vùng trồng/nhà máy → chứng từ → phát thải), rồi xuất ra theo mẫu từng khách.

---

## III. Case Studies thực tế

### 1. Case Study Thành công: Toyota và "bản đồ chuỗi cung ứng" sau thảm họa 2011

#### Bối cảnh

Động đất, sóng thần Đông Nhật Bản tháng 3/2011 làm đứt nhiều nguồn linh kiện, trong đó có chip. Toyota vốn nổi tiếng với sản xuất tinh gọn (JIT), tức tồn kho tối thiểu, và nhận ra mình không biết rõ ai cung cấp cho nhà cung cấp của mình.

#### Sự kiện đã công bố

- Toyota xây cơ sở dữ liệu chuỗi cung ứng từ sau 2011; hệ thống được biết với tên **RESCUE** ([Toyota](https://global.toyota/en/detail/11373994)). Theo Fortune (08/2021), một lãnh đạo nói hệ thống giúp rút thời gian định vị nguồn sự cố từ khoảng hai tuần xuống khoảng 12 giờ ([Fortune](https://fortune.com/2021/08/02/toyota-cars-chip-shortage-semiconductors/)).
- Kế hoạch kinh doanh liên tục yêu cầu dự trữ thêm cho linh kiện trọng yếu như chip; nguồn báo chí nêu tối đa khoảng bốn tháng, hoặc hai đến sáu tháng theo nguồn ẩn danh ([Japan Times](https://www.japantimes.co.jp/news/2021/03/09/business/corporate-business/toyota-semiconductors-3-11)).
- Khi thiếu chip toàn cầu đầu 2021, Toyota ban đầu chịu ảnh hưởng nhẹ hơn nhiều hãng. Nhưng đến nửa cuối 2021, Toyota **cũng phải cắt mạnh sản lượng** do thiếu chip và dịch COVID ở Đông Nam Á.

#### Phân tích từng bước (khung TTR/TTS, số liệu giả định minh họa)

Bước 1 - liệt kê mắt xích và ước lượng TTR, TTS (tuần) cùng lợi nhuận mất mỗi tuần dừng (tỷ đồng):

| Mắt xích | TTR | TTS | Khoảng hở | Mất mát khi hở (tỷ đồng) |
|---|---|---|---|---|
| Chip điều khiển (một nhà máy) | 20 | 6 | 14 | 14 × 2,5 = **35** |
| Cụm ghế (NCC gần nhà máy) | 4 | 3 | 1 | 1 × 1,0 = 1 |
| Bu lông tiêu chuẩn (nhiều NCC) | 2 | 8 | 0 | 0 |

Bước 2 - tập trung tiền vào chip: tăng TTS (trữ thêm) và giảm TTR (nhà máy thay thế đã được duyệt trước).

Bước 3 - **không** trữ thêm bu lông: khoảng hở bằng 0 nên mỗi đồng tồn kho thêm là lãng phí.

#### Diễn giải

Toyota không từ bỏ tinh gọn mà **tinh gọn có chọn lọc**: trữ nơi khoảng hở lớn, giữ mỏng nơi phục hồi nhanh. Câu chuyện nửa cuối 2021 cho thấy dự trữ chỉ **mua thêm thời gian**; khủng hoảng dài hơn thời gian đó thì vẫn dừng.

#### Bài học và hành động

1. Vẽ NCC cấp 2, cấp 3 cho các linh kiện trọng yếu.
2. Gán TTR/TTS, xếp hạng khoảng hở, đầu tư theo thứ tự.
3. Diễn tập "mất NCC X trong 8 tuần" mỗi năm.

### 2. Case Study Thất bại: Ericsson và đám cháy ở Albuquerque (2000)

#### Bối cảnh

Tháng 3/2000, một đám cháy nhỏ (theo mô tả, do sét) tại nhà máy chip của Philips ở Albuquerque (Mỹ) làm nhiễm bẩn phòng sạch. Cả Nokia và Ericsson đều mua chip điện thoại từ đây. Đám cháy được dập nhanh, nhưng phục hồi phòng sạch mất nhiều tuần đến nhiều tháng.

#### Sự kiện đã công bố

- Theo bài trên [MIT Sloan Management Review](https://sloanreview.mit.edu/article/managing-risk-to-avoid-supplychain-breakdown), Ericsson áp dụng đơn nguồn nên không có nơi thay thế; Nokia phản ứng nhanh, dùng nguồn khác và phối hợp với Philips.
- Yossi Sheffi (*The Resilient Enterprise*, 2005) dùng vụ này mở đầu sách và cho rằng số phận hai công ty đã được định đoạt từ **trước** đám cháy, bởi cách tổ chức và văn hóa.
- Các nguồn đưa con số thiệt hại của Ericsson **không thống nhất** (vài trăm triệu USD mất doanh số đến hàng tỷ USD lỗ mảng điện thoại cả năm). Bài này không chọn một con số. Mảng điện thoại của Ericsson còn chịu nhiều vấn đề khác, nên không nên quy toàn bộ kết quả cho đám cháy.

#### Phân tích từng bước

**Bước 1 - Tín hiệu**: cả hai cùng nhận một tin xấu. Khác biệt nằm ở tốc độ nâng cấp cảnh báo: thông tin đến đúng người có quyền hành động sớm hay muộn.

**Bước 2 - Phụ thuộc**: với đơn nguồn, TTS gần như chỉ bằng tồn kho đang có, còn TTR do nhà cung cấp quyết định.

**Bước 3 - Phép tính bảo hiểm** (bảng ở mục 2.2.2, giả định minh họa): phí song nguồn 360.000 USD/năm mua được mức giảm thiệt hại kỳ vọng 1,4 triệu USD/năm. Đơn nguồn chỉ "rẻ" khi sự cố không xảy ra.

**Bước 4 - Phản ứng**: kế hoạch dự phòng không viết sẵn thì tốc độ phản ứng phụ thuộc vào vài cá nhân.

#### Diễn giải và bài học

Rủi ro thật không phải đám cháy mà là **không biết mình đang cược vào một điểm duy nhất**. Hành động: (1) lập danh sách linh kiện chỉ có một nguồn; (2) quy định "sự cố ở NCC trọng yếu phải báo giám đốc trong 24 giờ"; (3) duyệt sẵn nguồn thay thế (mẫu thử, khuôn, hợp đồng khung).

### 3. Case Study Thất bại: KFC Anh và cuộc khủng hoảng thiếu gà (2018)

#### Bối cảnh

Tháng 2/2018, KFC tại Anh chuyển nhà phân phối từ Bidvest Logistics sang DHL (cùng QSL). Ngay sau chuyển đổi, gà không đến cửa hàng.

#### Sự kiện đã công bố

- KFC gọi đó là trục trặc giai đoạn đầu; theo báo chí, hệ thống mới dồn về **một kho ở Rugby** trong khi mạng cũ có nhiều điểm phân phối ([FreightWaves](https://www.freightwaves.com/news/europe-england-where-did-all-that-chicken-go-kf)).
- Một ảnh chụp tình hình ngày 19/02/2018 cho thấy **562 cửa hàng đóng, 338 mở** (trên khoảng 900) ([Fortune](https://fortune.com/2018/02/19/kfc-closed-chicken-shortage/)).
- Cuối tháng 3/2018, KFC chuyển lại một phần hợp đồng (tối đa 350 cửa hàng phía bắc) cho Bidvest ([Skift Table](https://table.skift.com/2018/03/12/kfc-goes-back-to-original-chicken-distributor-after-u-k-logistics-failure/)).

#### Phân tích từng bước

**Bước 1 - Quy mô**: 562/900 ≈ **62%** cửa hàng đóng tại thời điểm chụp.

**Bước 2 - Thiết kế**: một kho = một điểm hỏng. Quy tắc căn bậc hai (mục 2.1.4) giải thích vì sao gom kho hấp dẫn, nhưng công thức **không tính** rủi ro kho đó tắc.

**Bước 3 - Chuyển đổi**: chuyển toàn bộ cùng một lúc (big-bang) thì không còn đường lui. Cách an toàn: chạy song song, chuyển theo vùng, có tiêu chí dừng.

**Bước 4 - Hàng tươi**: thời hạn sử dụng ngắn nên không thể bù bằng tồn kho; TTS tính bằng giờ.

#### Diễn giải và bài học

Đây là chuỗi trong một nước, nhưng bài học áp dụng nguyên vẹn khi SME đổi forwarder, cảng hay nhà phân phối ở nước ngoài: **thí điểm trước, giữ đường lui trong hợp đồng cũ, đo độ đầy đủ đơn hàng từng ngày trong giai đoạn chuyển đổi**.

### 4. Case Study Việt Nam: Đóng cửa nhà máy 2021 và rủi ro tập trung địa lý (nhìn từ khách mua Nike)

#### Bối cảnh

Quý III/2021, đợt dịch COVID-19 khiến nhiều nhà máy gia công giày, may ở phía Nam Việt Nam phải ngừng hoặc giảm công suất theo quy định phòng dịch.

#### Sự kiện đã công bố

- Trong năm tài chính 2021, Việt Nam sản xuất khoảng **51% giày và 30% quần áo** thương hiệu Nike ([SEC 10-Q](https://www.sec.gov/Archives/edgar/data/320187/000032018722000017/nke-20220228.htm)).
- Tại buổi công bố kết quả tháng 9/2021, Nike cho biết đã mất **10 tuần** sản xuất tại Việt Nam và cần vài tháng để phục hồi ([FreightWaves](https://www.freightwaves.com/news/supply-chain-woes-drag-down-nike-sales), [CNBC](https://www.cnbc.com/2021/09/23/nike-nke-q1-2022-earnings.html)).
- Báo cáo năm tài chính 2022 cho biết gần như toàn bộ nhà cung cấp đã hoạt động lại ([SEC 10-K](https://www.sec.gov/Archives/edgar/data/320187/000032018722000038/nke-20220531.htm)).

#### Phân tích từng bước (ước lượng giả định đơn giản)

1. 10 tuần trên 52 tuần ≈ **19%** công suất năm của cụm Việt Nam.
2. Nếu toàn bộ cụm mất 19% và chiếm 51% giày, nguồn giày toàn năm thiếu khoảng **10%** (cận trên thô: bỏ qua việc làm bù, chuyển đơn và mức đóng cửa không đồng đều).
3. Với nhà máy gia công Việt: rủi ro nằm ở cả hai chiều. Khách mua có lý do chia đơn sang nước khác; nhà máy phụ thuộc một khách mất đơn lâu hơn thời gian đóng cửa.

#### Diễn giải và bài học

"Cụm ngành mạnh" đồng thời là "rủi ro tương quan": nhiều NCC cùng một vùng dừng cùng lúc, nên đa nguồn **trong cùng tỉnh** không phải đa nguồn thật. Hành động cho xưởng: có phương án ca kíp/giãn cách, quỹ tiền mặt đủ vài tháng chi phí cố định, điều khoản bất khả kháng rõ ràng (xem [luật hợp đồng](../9-business-law-and-ethics/01-contract-law.md)).

### 5. Case Study Việt Nam: Cà phê và EUDR - truy xuất từng vườn

#### Bối cảnh

Cà phê Việt Nam phần lớn do hộ nhỏ canh tác (bình quân khoảng 1,3 ha/hộ theo báo chí trong nước), trong khi EUDR đòi tọa độ từng thửa.

#### Số liệu đã công bố (báo chí trong nước, nguồn thứ cấp)

- Đến 19/10/2026 cả nước đã xây cơ sở dữ liệu cho khoảng **400.000 ha cà phê, 51,3% diện tích** ([Nông nghiệp và Môi trường](https://nongnghiepmoitruong.vn/ho-chieu-xanh-vuot-ai-eudr-bai-4-truy-xuat-nguon-goc-tung-vuon-ca-phe-d841576.html), [Go Việt](https://www.goviet.org/2026/12/eudr-ap-dung-tu-30122026-doanh-nghiep.html)).
- Các bài báo dùng mẫu số diện tích khác nhau (khoảng 690.000-780.000 ha), nên đừng so tỷ lệ giữa các nguồn.

#### Phân tích từng bước

1. 400.000 / 51,3% hàm ý mẫu số khoảng **780.000 ha**; phần chưa có dữ liệu xấp xỉ 380.000 ha.
2. Thời điểm áp dụng 30/12/2026 chỉ còn **5 ngày** so với ngày soạn bài; phần cà phê chưa có dữ liệu khó bán cho khách EU thuộc diện lớn/vừa.
3. Người xuất khẩu thường tách **luồng hàng**: lô đủ dữ liệu đi EU, lô còn lại đi thị trường khác. Phải tách vật lý và chứng từ, tránh trộn lẫn làm hỏng cả lô.
4. Lô "đạt" có thể được giá tốt hơn; lô "chưa đạt" bị ép giá. Người thu gom chủ động số hóa vùng nguyên liệu có vị thế đàm phán tốt hơn.

#### Diễn giải và bài học

Dữ liệu truy xuất trở thành **điều kiện thị trường**, giống chứng nhận chất lượng. Rủi ro thấp của Việt Nam giảm gánh thẩm định nhưng không miễn tọa độ. Hành động: thu thập tọa độ ngay khi mua, gắn mã hộ cho từng bao, lưu hồ sơ 5 năm, làm thử tuyên bố thẩm định với một khách EU.

### 6. Case Study SME Việt Nam: Cơ khí Tín Phát và CBAM cho bu lông xuất sang EU *(giả định minh họa)*

#### Bối cảnh

Công ty TNHH Cơ khí **Tín Phát** (tên giả định, Hải Phòng) xuất 1.200 tấn bu lông thép/năm sang EU, giá 1.400 EUR/tấn (doanh thu 1,68 triệu EUR). Thép thanh mua từ nhà máy lò cao (BOF). Khách Đức (nhập khẩu trên 50 tấn) báo: từ 2026 họ phải tính CBAM và muốn **trừ vào giá** nếu Tín Phát không cung cấp dữ liệu phát thải.

#### Giả định số liệu

| Thông số | Giá trị giả định |
|---|---|
| Phát thải nhúng thực, thép BOF | 1,90 tCO2/tấn sản phẩm |
| Phát thải nhúng thực, thép lò điện hồ quang (EAF) | 0,80 |
| Giá trị mặc định (chưa cộng phụ phí) | 2,80 |
| Benchmark đường lò cao / lò điện / mặc định | 1,30 / 0,30 / 1,30 |
| Giá chứng chỉ (lấy mức Q3/2026, giữ nguyên để so) | 82,32 EUR |
| Phụ giá thép EAF | +25 EUR/tấn |
| Xây hệ thống dữ liệu / thẩm tra hằng năm | 12.000 EUR một lần / 6.000 EUR |

*Benchmark và giá trị mặc định thật tra theo mã CN, nước và công nghệ trong văn bản CBAM; số trên chỉ để minh họa cách tính.*

#### Bước 1 - Chi phí CBAM của khách nếu dùng dữ liệu thực (BOF)

2026: $1{,}90 - 0{,}975 \times 1{,}30 = 0{,}6325$ tCO2/tấn → $0{,}6325 \times 1.200 \times 82{,}32 \approx$ **62.481 EUR** (3,7% doanh thu).

#### Bước 2 - Nếu không có dữ liệu (mặc định + phụ phí)

2026: $2{,}80 \times 1{,}10 = 3{,}08$; trừ $1{,}2675$ còn $1{,}8125$ → **179.046 EUR** (10,7% doanh thu).

#### Bước 3 - So sánh ba lựa chọn theo năm

| EUR/năm | 2026 | 2028 | 2030 |
|---|---|---|---|
| Hệ số CBAM $f$ | 97,5% | 90% | 51,5% |
| Dùng mặc định (phụ phí 10%/30%/30%) | 179.046 | 243.996 | 293.438 |
| Dữ liệu thực, thép BOF | 62.481 | 72.112 | 121.554 |
| Dữ liệu thực, thép EAF | 50.133 | 52.356 | 63.765 |
| **Lợi từ có dữ liệu thực (BOF)** | 116.565 | 171.884 | 171.884 |
| Tiết kiệm CBAM khi chuyển EAF | 12.348 | 19.757 | 57.789 |
| Trừ phụ giá thép (30.000) | **-17.652** | **-10.243** | **+27.789** |

#### Bước 4 - Ngưỡng phụ giá tối đa nên trả cho thép EAF

2026: **10,29 EUR/tấn**; 2028: **16,46**; 2030: **48,16**. Phụ giá 25 EUR nằm trên ngưỡng 2026-2028, dưới ngưỡng 2030.

Độ nhạy giá chứng chỉ (lợi ròng chuyển EAF, EUR/năm):

| Giá chứng chỉ | 2026 | 2028 | 2030 |
|---|---|---|---|
| 60 EUR | -21.000 | -15.600 | +12.120 |
| 82,32 EUR | -17.652 | -10.243 | +27.789 |
| 110 EUR | -13.500 | -3.600 | +47.220 |

#### Bước 5 - Quyết định và lộ trình

1. **Làm ngay**: xây dữ liệu phát thải (18.000 EUR năm đầu gồm thẩm tra) - lợi tiềm năng 116.565 EUR trong 2026 cho phía khách, là con bài giữ giá. Yêu cầu nhà máy thép cung cấp phát thải của tiền chất (precursor), vì không có thì bu lông không tính được dữ liệu thực.
2. **Đàm phán**: đề nghị chia sẻ phần chênh, ghi công thức vào hợp đồng; không nhận trừ cố định theo mức mặc định.
3. **Chưa đổi thép** toàn bộ: mua thử 10-20% EAF để thẩm định chất lượng cơ tính, ký điều khoản chuyển dần khi ngưỡng kinh tế đạt (khoảng 2029-2030) hoặc khi khách trả thêm cho "thép carbon thấp".
4. **Theo dõi**: đề xuất sửa lịch hệ số CBAM, mở rộng sang sản phẩm hạ nguồn, giá chứng chỉ.

#### Diễn giải và bài học

Đòn bẩy lớn nhất không phải đổi công nghệ mà là **có số liệu**. Một quyết định đúng ở 2026 (chưa đổi thép) có thể sai ở 2030, nên đặt lịch xét lại mỗi năm. Nếu khách chấp nhận trả cao hơn cho thép EAF, phải tính lại.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 6 bước (khoảng 6-9 tháng)

```
B1 Bản đồ chuỗi        → Liệt kê NCC cấp 1 (và cấp 2 của món trọng yếu), nước, cảng, tuyến
        ▼
B2 Tính TLC            → Cho 10 mặt hàng chiếm chi tiêu lớn nhất
        ▼
B3 Chấm rủi ro         → TTR/TTS; đánh dấu đơn nguồn
        ▼
B4 Hồ sơ xuất xứ & dữ liệu → BOM, C/O, tọa độ, phát thải (theo thị trường đích)
        ▼
B5 Thử nguồn/thị trường +1 → Đơn nhỏ 10-20%, đo chất lượng, lead time
        ▼
B6 Rà soát định kỳ     → Quý: thuế, cước, tỷ giá; năm: thiết kế mạng
```

| Tháng | Việc | Sản phẩm đầu ra |
|---|---|---|
| 1 | B1 | Bản đồ 1 trang |
| 2 | B2 | Bảng TLC 10 mặt hàng |
| 3 | B3 | Danh sách 5 rủi ro lớn nhất, người phụ trách |
| 4-5 | B4 | Thư mục chứng từ theo lô |
| 6-9 | B5 | Báo cáo thử nghiệm, quyết định mở rộng/dừng |

### 4.2. Ưu tiên theo quy mô

| Quy mô | Nên làm | Chưa cần |
|---|---|---|
| Dưới 20 người | TLC bằng bảng tính, 2 nguồn cho món trọng yếu, forwarder tin cậy | ERP lớn, control tower |
| 20-200 người | Scorecard NCC, S&OP hằng tháng, dữ liệu truy xuất theo lô | Tự xây hệ thống blockchain |
| Trên 200 người hoặc nhiều nước | Mô phỏng kịch bản, bản đồ cấp 2-3, chuyên trách tuân thủ thương mại | |

### 4.3. Mẫu điều khoản cần có trong hợp đồng mua bán quốc tế

- Incoterms (ghi rõ phiên bản **Incoterms 2020** và địa điểm).
- Ai chịu thay đổi thuế quan, phụ phí cước; cơ chế điều chỉnh giá.
- Nghĩa vụ cung cấp C/O và dữ liệu (tọa độ, phát thải) kèm chế tài.
- Bất khả kháng, thời hạn thông báo sự cố (ví dụ 24-48 giờ).
- Quyền kiểm toán NCC và quyền chuyển nguồn khi NCC trễ liên tiếp.

Phần này chỉ để rà soát; cần luật sư soạn và đối chiếu pháp luật áp dụng.

### 4.4. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| So báo giá FOB với giá trong nước | Chọn nhầm nguồn | Tính TLC cùng một điểm giao |
| Ký "+1" chỉ vì tin thời sự | Đầu tư không hòa vốn | Tính $Q^*$, thử đơn nhỏ |
| Lắp ráp qua loa để đổi xuất xứ | Truy thu, mất thị trường, rủi ro pháp lý | Tư vấn quy tắc xuất xứ trước khi sản xuất |
| Hai NCC chung một nguồn thượng nguồn | Đa nguồn giả | Hỏi NCC cấp 2 |
| Đợi khách hỏi mới thu thập dữ liệu | Mất đơn, bị áp giá trị mặc định | Thu thập từ khi mua nguyên liệu |
| Quên vốn lưu động của hàng đi đường | Hụt tiền mặt dù có lãi | Tính vòng quay tiền (xem [vốn lưu động](../3-financial-management/06-working-capital-management.md)) |

---

## V. Tools & Templates

### 5.1. Công cụ (giá thay đổi, kiểm tra trực tiếp nhà cung cấp)

| Nhu cầu | Công cụ | Ghi chú |
|---|---|---|
| Tra thuế, quy tắc xuất xứ EU | [Access2Markets](https://trade.ec.europa.eu/access-to-markets/en/home) | Miễn phí |
| Tra thuế Mỹ | HTSUS tại hts.usitc.gov | Miễn phí, kiểm tra cả Chương 99 |
| Tra biểu thuế, FTA của Việt Nam | Cổng thông tin Hải quan, Bộ Công Thương | Cần đối chiếu văn bản |
| CBAM | Trang CBAM của Ủy ban châu Âu (bảng giá trị mặc định, benchmark) | Miễn phí |
| Bảng TLC, điểm hòa vốn | Excel/Google Sheets | Đủ cho phần lớn SME |
| Quản lý đơn hàng, tồn kho | ERP nhỏ (ví dụ Odoo, MISA) | Giá theo gói |
| Theo dõi lô hàng | Cổng theo dõi của forwarder/hãng tàu | Thường miễn phí |
| Vẽ vùng trồng | Ứng dụng GPS xuất file GeoJSON | Kiểm tra định dạng khách yêu cầu |

### 5.2. Template: Bảng TLC (mỗi cột một nguồn)

```
Mặt hàng: ______   Sản lượng năm Q: ______   Chi phí vốn i: ____%
                         Nguồn A     Nguồn B     Nguồn C
P  Giá mua               ______      ______      ______
F+I Cước + bảo hiểm      ______      ______      ______
D  Thuế (mã HS, C/O?)    ______      ______      ______
Cpipe = P*i*L/365        ______      ______      ______
Cinv = (Qlô/2+SS)*P*i/Q  ______      ______      ______
Cqual = P*%lỗi*hệ số     ______      ______      ______
Cdelay = lần trễ*phí/Q   ______      ______      ______
TLC/đơn vị               ______      ______      ______
TLC/năm                  ______      ______      ______
Độ nhạy: cước +50% / tỷ giá +5% / mất C/O  → TLC mới: ______
```

### 5.3. Template: Sổ rủi ro TTR/TTS

| Mắt xích | Nhà cung cấp/nước | Đơn nguồn? | TTR (tuần) | TTS (tuần) | Lợi nhuận mất/tuần | Khoảng hở × lợi nhuận | Hành động | Người phụ trách | Hạn |
|---|---|---|---|---|---|---|---|---|---|

### 5.4. Template: Hồ sơ truy xuất một lô hàng

```
Mã lô: ______   Sản phẩm/mã HS: ______   Thị trường: ______
├─ Nguyên liệu: NCC, hóa đơn, ngày, khối lượng
├─ Nguồn gốc: vùng trồng (GeoJSON) / nhà máy
├─ Sản xuất: lệnh sản xuất, BOM, công đoạn tạo xuất xứ
├─ Chứng từ: C/O, chứng nhận, kết quả kiểm định
├─ Phát thải (nếu CBAM): trực tiếp, điện, tiền chất, người thẩm tra
└─ Lưu trữ: nơi lưu, thời hạn (tối thiểu theo quy định khắt khe nhất)
```

### 5.5. Cây quyết định nhanh: có nên thêm nguồn "+1"?

```
Mặt hàng trọng yếu và đang đơn nguồn?
 ├─ Không → giữ, rà soát hằng năm
 └─ Có → TTR > TTS?
          ├─ Không → tồn kho vừa đủ, có NCC dự phòng danh sách
          └─ Có → chi phí bảo hiểm < p × (L1 − L2)?
                   ├─ Có → song nguồn, thử 10-20%
                   └─ Không → tăng tồn kho / thiết kế lại dùng linh kiện thay thế được
```

---

## VI. Bài tập thực hành

### A. Bài tính toán

**Bài 1.** Một kho trung tâm có $\sigma = 400$ đơn vị/tuần, $L = 4$ tuần, $z = 1{,}65$. Tính tồn an toàn. Nếu tách thành 4 kho giống nhau, độc lập thì tổng tồn an toàn là bao nhiêu?

**Bài 2.** Nguồn nhập: giá 12 USD, cước 1,2 USD, thuế 5% trên CIF, lead time 40 ngày, chi phí vốn 14%. Nguồn nội: 13,6 USD, lead time 5 ngày. Bỏ qua các yếu tố khác, nguồn nào rẻ hơn theo TLC?

**Bài 3.** Cơ sở thứ hai tốn thêm 500.000 USD/năm cố định; chi phí biến đổi giảm từ 3,0 xuống 2,2 USD. Sản lượng hòa vốn?

**Bài 4.** Xác suất sự cố 8%/năm, thiệt hại 20 tỷ đồng; một biện pháp giảm còn 30% thiệt hại. Chi tối đa bao nhiêu mỗi năm cho biện pháp này (theo giá trị kỳ vọng)?

### B. Bài phân tích

**Bài 5.** Một xưởng lắp ráp nhập 90% linh kiện từ một nước, khách đề nghị "làm sao cho ra xuất xứ Việt Nam". Bạn kiểm tra gì trước khi trả lời?

**Bài 6.** Khách EU yêu cầu tọa độ vùng nguyên liệu gỗ trong 2 tuần. Lập 4 việc ưu tiên.

### Đáp án

**Bài 1.** $SS = 1{,}65 \times 400 \times \sqrt{4} = 1.320$. Bốn kho: $1.320 \times \sqrt{4} = 2.640$ (gấp đôi).

**Bài 2.** Nhập: CIF = 13,2; thuế 0,66; vốn đi đường $12 \times 14\% \times 40/365 \approx 0{,}184$ → TLC ≈ **14,04**. Nội: $13{,}6 + 13{,}6 \times 14\% \times 5/365 \approx$ **13,63**. Nội rẻ hơn khoảng 0,42 USD dù giá mua cao hơn.

**Bài 3.** $500.000 / (3{,}0 - 2{,}2) = 625.000$ đơn vị/năm.

**Bài 4.** Thiệt hại kỳ vọng tránh được $= 8\% \times 20 \times (1 - 30\%) = 1{,}12$ tỷ đồng/năm. Chi nhiều hơn chỉ hợp lý nếu tính thêm rủi ro mất khả năng sống còn.

**Bài 5.** Gợi ý: (i) quy tắc xuất xứ cụ thể theo mã HS và thị trường đích; (ii) công đoạn nào làm ở Việt Nam, giá trị gia tăng bao nhiêu; (iii) hồ sơ BOM, hóa đơn; (iv) hỏi chuyên gia hải quan, không hứa "lách"; nếu không đạt thì nói rõ và tính phương án tăng công đoạn thật.

**Bài 6.** Gợi ý: (i) lọc lô đã bán/sắp bán cho khách này; (ii) lấy tọa độ và chứng từ hợp pháp từ NCC theo từng lô; (iii) tách lô chưa đủ dữ liệu, không trộn; (iv) thỏa thuận lịch giao và trách nhiệm bằng văn bản, ngày áp dụng theo quy mô doanh nghiệp khách.

---

## PHỤ LỤC: CHECKLIST CHUỖI CUNG ỨNG TOÀN CẦU TỔNG HỢP

### Thiết kế mạng lưới và nguồn cung
□ Có bản đồ NCC cấp 1 và cấp 2 của các món trọng yếu, kèm nước và cảng
□ Đã đánh dấu món đơn nguồn và nguồn "chung thượng nguồn"
□ Quyết định địa điểm có phân tích độ nhạy trọng số
□ Đã tính TLC (không chỉ đơn giá) cho các món chiếm chi tiêu lớn

### Thương mại và xuất xứ
□ Biết mã HS, thuế suất, quy tắc xuất xứ cho từng thị trường đích (đối chiếu văn bản hiện hành)
□ Hồ sơ xuất xứ (BOM, hóa đơn, quy trình) sẵn sàng kiểm tra
□ Hợp đồng ghi Incoterms 2020 và cơ chế chia sẻ biến động thuế, cước
□ Có kịch bản thuế cho thị trường chiếm trên 20% doanh thu

### Rủi ro và phục hồi
□ Có sổ rủi ro TTR/TTS, người phụ trách, hạn
□ Quy định báo cáo sự cố trong 24 giờ
□ Đổi nhà vận tải/kho theo giai đoạn, không big-bang
□ Diễn tập mất một NCC trọng yếu mỗi năm

### Truy xuất và bền vững
□ Xác định mặt hàng thuộc CBAM, EUDR; hỏi khách thuộc diện CSDDD
□ Dữ liệu theo lô: nguồn gốc, tọa độ, phát thải, chứng từ
□ Đã hỏi nhà cung cấp dữ liệu phát thải tiền chất (nếu CBAM)
□ Lịch rà soát quy định mỗi quý

### Bảng công thức và khung tổng hợp

| Công cụ | Công thức / khung | Dùng khi |
|---|---|---|
| Chấm điểm địa điểm | $S_j = \sum w_i s_{ij}$ | So địa điểm nhiều tiêu chí |
| Trọng tâm | $x^* = \sum x_iV_i / \sum V_i$ | Khoanh vùng đặt kho |
| Căn bậc hai | $SS(n) = z\sigma\sqrt{L}\sqrt{n}$ | Quyết định số kho |
| TLC | $P+F+I+D+C_{pipe}+C_{inv}+C_{qual}+C_{delay}$ | Chọn nguồn |
| Hòa vốn "+1" | $Q^* = F/\Delta c$ | Mở cơ sở thứ hai |
| Ngưỡng song nguồn | $p^* = \text{phí} / (L_{đơn} - L_{song})$ | Mua "bảo hiểm" nguồn |
| Khoảng hở phục hồi | $\max(0, TTR - TTS)$ | Ưu tiên rủi ro |
| Chi phí CBAM (đơn giản) | $P_{cert} \times \max(0, E - fB) \times Q$ | Đàm phán giá thép, nhôm... |
| Kiểu quản trị chuỗi | Market / Modular / Relational / Captive / Hierarchy | Xác định vị thế NCC |
| Vai trò nhà máy | Offshore, Source, Server, Contributor, Outpost, Lead | Nâng cấp nhà máy |

---

**Liên kết nội bộ**: [SCM nền tảng](../6-operations-management/03-supply-chain-management.md) · [Tồn kho](../6-operations-management/04-inventory-management.md) · [Toàn cầu hóa](./01-globalization.md) · [Phương thức thâm nhập](./02-entry-modes.md) · [Ngoại hối](./05-foreign-exchange-management.md) · [Rủi ro quốc gia](./06-country-risk-analysis.md) · [TMĐT xuyên biên giới](./08-cross-border-ecommerce.md) · [Incoterms, thanh toán, FTA](./10-incoterms-payment-and-fta.md) · [Thuế, pháp lý và tuân thủ quốc tế](./11-international-tax-legal-and-compliance.md) · [Thương mại quốc tế (kinh tế học)](../8-ECONOMICS/10-international-trade.md)

*Tài liệu tham khảo: Gereffi, Humphrey & Sturgeon (2005), "The governance of global value chains", Review of International Political Economy; Ferdows (1997), "Making the Most of Foreign Factories", HBR; Fisher (1997), HBR; Maister (1976) về quy tắc căn bậc hai; Simchi-Levi và cộng sự (2014), HBR về TTR/TTS; Sheffi (2005), The Resilient Enterprise; UNCTAD, Review of Maritime Transport 2026; Ủy ban châu Âu (CBAM, EUDR); USTR/Federal Register (Section 301); các nguồn báo chí và hồ sơ SEC dẫn tại từng case. Dữ liệu chính sách tra cứu đến 25/12/2026.*
