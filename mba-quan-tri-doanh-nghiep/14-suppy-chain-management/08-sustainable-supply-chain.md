# 08. Chuỗi Cung ứng Bền vững (Sustainable Supply Chain)

> **Mục tiêu**: Biến "bền vững" từ khẩu hiệu thành việc đo được và quản được: tính phát thải Scope 1-2-3, thiết kế logistics ngược và vòng tuần hoàn có lãi, thẩm định nhà cung cấp, đáp ứng EPR tại Việt Nam và yêu cầu của khách EU/Mỹ, và nói về môi trường mà không greenwashing. Dành cho chủ SME và người học MBA; **không phải tư vấn pháp lý, thuế hay đầu tư**. Số liệu quy định cập nhật đến **tháng 12/2026** và cần đối chiếu văn bản hiện hành.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST CHUỖI CUNG ỨNG BỀN VỮNG TỔNG HỢP](#phụ-lục-checklist-chuỗi-cung-ứng-bền-vững-tổng-hợp)

> **Phân vai trong thư mục**: thiết kế mạng lưới ở [`01-supply-chain-design.md`](./01-supply-chain-design.md); mua hàng và TCO ở [`02-procurement-and-sourcing.md`](./02-procurement-and-sourcing.md); vận tải ở [`03-logistics-and-distribution.md`](./03-logistics-and-distribution.md); quản lý nhà cung cấp ở [`05-supplier-relationship-management.md`](./05-supplier-relationship-management.md); giao chặng cuối ở [`07-last-mile-delivery.md`](./07-last-mile-delivery.md); rủi ro ở [`11-supply-chain-risk-and-resilience.md`](./11-supply-chain-risk-and-resilience.md); KPI ở [`12-performance-measurement-and-sop.md`](./12-performance-measurement-and-sop.md). Kiến thức nền: [`6-operations-management/03-supply-chain-management.md`](../6-operations-management/03-supply-chain-management.md) (mục 2.7); CBAM, EUDR, truy xuất khi xuất khẩu đã trình bày sâu ở [`15-international-business/07-global-supply-chain.md`](../15-international-business/07-global-supply-chain.md) (mục 2.7), file này **không chép lại**.

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà chuỗi cung ứng bền vững giải quyết

Chuỗi cung ứng truyền thống tối ưu ba thứ: **chi phí, tốc độ, chất lượng**. Nó bỏ sót những chi phí mà doanh nghiệp đẩy ra ngoài bảng lãi lỗ (ngoại ứng - externality): khí nhà kính, chất thải bao bì, điều kiện lao động ở xưởng gia công. Các chi phí đó đang quay lại doanh nghiệp qua bốn con đường:

| Con đường | Ví dụ | Tác động tiền |
|---|---|---|
| **Quy định** | EPR (Việt Nam), CBAM/EUDR (EU) | Phải nộp tiền, bị giữ hàng, mất thị trường |
| **Khách hàng B2B** | Nhãn hàng yêu cầu dữ liệu phát thải, audit lao động | Rớt khỏi danh sách nhà cung cấp |
| **Vốn** | Ngân hàng, quỹ hỏi ESG khi cấp tín dụng xanh | Lãi suất, điều kiện vay |
| **Vận hành** | Hao hụt vật tư, điện, nhiên liệu | Chi phí trực tiếp; đây thường là phần **lãi nhanh nhất** |

Con đường thứ tư quan trọng nhất với SME: phần lớn hành động xanh đầu tiên (giảm bao bì, gộp chuyến, tiết kiệm điện) thực chất là **tinh gọn (lean)**, tức giảm lãng phí.

### 1.2. Nguồn gốc các khung tư duy

| Khung | Nguồn gốc | Ý chính |
|---|---|---|
| Phát triển bền vững | Báo cáo Brundtland, Liên Hợp Quốc, 1987 | Đáp ứng nhu cầu hiện tại mà không làm tổn hại khả năng của thế hệ sau |
| Triple Bottom Line (3P: People - Planet - Profit) | John Elkington, 1994 | Đo cả con người và môi trường, không chỉ lợi nhuận. Năm 2018 chính Elkington viết trên HBR đề nghị "thu hồi" khái niệm vì nó bị biến thành công cụ báo cáo |
| ESG (Environmental - Social - Governance) | Thuật ngữ phổ biến từ báo cáo *Who Cares Wins* (UN Global Compact, 2004) | Góc nhìn **nhà đầu tư**: rủi ro phi tài chính ảnh hưởng giá trị |
| GHG Protocol | WRI và WBCSD; chuẩn doanh nghiệp đầu tiên 2001, chuẩn Scope 3 năm 2011 | Cách kế toán khí nhà kính chia Scope 1-2-3 |
| Logistics ngược (reverse logistics) | Rogers & Tibben-Lembke, 1998-1999 | Dòng hàng đi ngược từ khách về để thu hồi giá trị hoặc xử lý đúng |
| Chuỗi cung ứng vòng kín (closed-loop) | Guide & Van Wassenhove và cộng sự, đầu 2000s | Thiết kế cả dòng đi và dòng về như một hệ thống có lợi nhuận |
| Kinh tế tuần hoàn (circular economy) | Pearce & Turner (1990) đặt tên; Ellen MacArthur Foundation phổ biến từ 2010s | Thay "khai thác - sản xuất - vứt" bằng giữ vật liệu ở giá trị cao nhất |

### 1.3. Ba khái niệm hay bị trộn lẫn

```text
ESG          : khung ĐÁNH GIÁ / công bố (nhà đầu tư, khách hàng hỏi)
Bền vững     : MỤC TIÊU vận hành lâu dài (kinh tế + xã hội + môi trường)
Tuần hoàn    : một CHIẾN LƯỢC vật liệu (giảm, tái sử dụng, sửa, tái chế)
```

Điểm ESG cao **không** đồng nghĩa phát thải thấp; một chương trình tái chế **không** đồng nghĩa chuỗi bền vững nếu nhà cung cấp cấp 2 bóc lột lao động.

### 1.4. Bằng chứng và phê bình (đọc để không thần thánh hóa)

| Câu hỏi | Bằng chứng | Giới hạn |
|---|---|---|
| ESG có làm giảm lợi nhuận? | Friede, Busch & Bassen (2015) tổng hợp hơn 2.000 nghiên cứu: đa số ghi nhận quan hệ **không âm** với hiệu quả tài chính | Tương quan không phải nhân quả; công ty lãi có tiền làm ESG |
| Điểm ESG có đáng tin? | Berg, Kölbel & Rigobon (2022, *Review of Finance*): điểm giữa các tổ chức xếp hạng tương quan chỉ khoảng 0,38-0,71 | Cùng một công ty có thể "xanh" ở hãng này, "vàng" ở hãng khác |
| Audit nhà máy có bảo vệ công nhân? | Richard Locke (2013), *The Promise and Limits of Private Power*: audit tuân thủ đơn lẻ cải thiện hạn chế, cần nâng năng lực và thay đổi cách mua hàng | Đừng coi chứng chỉ là bằng chứng đã an toàn |
| Tiết kiệm có giảm tổng tài nguyên? | Nghịch lý Jevons/hiệu ứng bật lại: hiệu quả cao hơn làm giá rẻ và có thể tăng tiêu dùng | Phải đo **tổng** phát thải, không chỉ cường độ trên đơn vị |

Pagell & Shevchenko (2014) còn phê bình rằng phần lớn nghiên cứu "chuỗi cung ứng bền vững" chỉ làm cho chuỗi hiện tại **bớt xấu** chứ chưa chứng minh chuỗi đó thật sự bền vững.

### 1.5. Năm nhầm lẫn phổ biến

1. **"Scope 3 là việc của công ty lớn"**. SME nhà cung cấp chính là Scope 3 của khách; họ sẽ hỏi bạn.
2. **"Mua tín chỉ carbon là đã giảm phát thải"**. Bù trừ (offset) khác giảm (reduction); nhiều khung không cho tính bù trừ vào mục tiêu giảm.
3. **"Tái chế được" nghĩa là "được tái chế"**. Còn phụ thuộc hệ thống thu gom thực tế (xem case Keurig).
4. **"CBAM, EUDR, CSDDD là một thứ"**. Ba quy định khác đối tượng, khác nghĩa vụ.
5. **"Đường biển luôn xanh hơn"**. Theo tấn-km thì thường đúng, nhưng phải cộng chặng đường bộ hai đầu, hàng tồn thêm và hàng hỏng.

---

## II. Chi tiết từng thành phần

### 2.1. Chọn vấn đề trọng yếu (materiality) trước khi làm

**Tại sao?** Danh sách chủ đề ESG dài hàng trăm mục; SME không đủ nguồn lực làm hết. Cần chọn vấn đề vừa **ảnh hưởng lớn đến xã hội/môi trường** vừa **ảnh hưởng tiền của doanh nghiệp**. Chỉ thị CSRD của EU gọi đây là **trọng yếu kép (double materiality)**.

```text
Tác động ra bên ngoài
   cao │ Theo dõi & cải thiện     │ ƯU TIÊN SỐ 1
       │ (chất thải, nước)        │ (lao động NCC, bao bì, phát thải)
  thấp │ Ghi nhận, chưa đầu tư    │ Quản trị rủi ro
       │                          │ (giá điện, thuế carbon, mất khách)
       └──────────────────────────┴─────────────────────────────
                 thấp                 cao    Ảnh hưởng tài chính lên DN
```

### 2.2. Phát thải Scope 1-2-3

#### 2.2.1. Vì sao chia ba "scope"?

Để tránh đếm trùng giữa trách nhiệm trực tiếp và gián tiếp, đồng thời buộc doanh nghiệp nhìn cả chuỗi.

| Scope | Định nghĩa | Ví dụ xưởng sản xuất |
|---|---|---|
| **1** | Phát thải trực tiếp từ nguồn sở hữu/kiểm soát | Dầu xe tải nhà, lò hơi, rò rỉ gas lạnh |
| **2** | Gián tiếp từ điện, hơi, nhiệt **mua vào** | Điện lưới |
| **3** | Mọi phát thải gián tiếp khác trong chuỗi giá trị | Nguyên liệu, bao bì, vận tải thuê ngoài, khách dùng sản phẩm |

**Scope 3 có 15 hạng mục** theo GHG Protocol: (1) hàng hóa, dịch vụ mua vào; (2) tài sản vốn; (3) năng lượng, nhiên liệu ngoài Scope 1-2; (4) vận tải thượng nguồn; (5) chất thải; (6) công tác; (7) đi lại của nhân viên; (8) tài sản thuê (thượng nguồn); (9) vận tải hạ nguồn; (10) gia công sản phẩm đã bán; (11) sử dụng sản phẩm; (12) cuối đời sản phẩm; (13) tài sản cho thuê; (14) nhượng quyền; (15) đầu tư.

**Lưu ý cập nhật**: GHG Protocol đang sửa chuẩn Scope 2 và Scope 3 (ví dụ đề xuất yêu cầu bao phủ tối thiểu 95% Scope 3); đến cuối 2026 đây vẫn là **dự thảo**, chuẩn hiện hành là bản Scope 2 (2015) và Scope 3 (2011) ([tiến độ Scope 3](https://ghgprotocol.org/sites/default/files/2026-03/S3-Phase1ProgressUpdate-20260331.pdf)).

#### 2.2.2. Công thức và ba cấp chất lượng dữ liệu

$$E = \sum_i A_i \times EF_i$$

($A_i$: dữ liệu hoạt động như lít dầu, kWh, tấn nhựa, tấn-km; $EF_i$: hệ số phát thải; $E$: tCO2e. "e" nghĩa là quy đổi mọi khí nhà kính về CO2 tương đương.)

| Cấp dữ liệu | Cách tính | Ưu | Nhược |
|---|---|---|---|
| Theo chi tiêu (spend-based) | Số tiền mua × hệ số/đồng | Nhanh, làm trong 1 ngày | Giá tăng thì "phát thải tăng" dù lượng không đổi |
| Theo hoạt động (activity-based) | Tấn, kWh, tấn-km × hệ số trung bình ngành | Đủ tốt để ra quyết định | Không phân biệt NCC xanh hay bẩn |
| Dữ liệu sơ cấp từ NCC | Số đo của chính NCC, có thẩm tra | Phản ánh đúng cải thiện | Tốn công, cần NCC hợp tác |

**Cách làm đúng**: bắt đầu bằng spend-based để tìm "điểm nóng", rồi nâng cấp dữ liệu **chỉ cho 3-5 hạng mục lớn nhất**.

#### 2.2.3. Hệ số phát thải điện ở Việt Nam

Hệ số lưới điện năm 2024 được công bố là **0,6187 tCO2/MWh** (công văn của Bộ Nông nghiệp và Môi trường ngày 30/9/2026; các nguồn thứ cấp ghi số hiệu không thống nhất, cần tra văn bản gốc) ([LuatVietnam](https://luatvietnam.vn/dien-luc/cong-van-11232-bnnmt-bdkh-2026-cong-bo-ket-qua-tinh-toan-he-so-phat-thai-luoi-dien-viet-nam-451912-d6.html)). Năm trước đó là 0,6592. Dùng đúng hệ số của **năm kiểm kê**, và ghi rõ nguồn trong báo cáo.

#### 2.2.4. Ví dụ: xưởng đồ uống đóng chai "Mộc Lan" *(giả định minh họa)*

Dữ liệu một năm: dầu diesel xe nhà 42.000 lít; điện 600.000 kWh; mua 120 tấn PET, 80 tấn giấy/carton, 600 tấn đường; thuê vận tải 1.800.000 tấn-km bằng xe tải cứng 12-20 tấn. Hệ số dùng để minh họa: diesel 2,68 kgCO2/lít (xấp xỉ), điện 0,6187, PET 2,3, giấy 1,0, đường 0,7 tCO2e/tấn (ba hệ số vật liệu là **giả định**), xe tải 0,191 kgCO2e/tấn-km (hệ số mặc định châu Âu của khung GLEC, trích qua nguồn thứ cấp).

| Hạng mục | Phép tính | tCO2e | Tỷ trọng |
|---|---|---|---|
| Scope 1 (dầu) | 42.000 × 2,68 / 1.000 | 112,6 | 7,0% |
| Scope 2 (điện) | 600.000 kWh × 0,6187 / 1.000 | 371,2 | 23,1% |
| Scope 3: PET | 120 × 2,3 | 276,0 | |
| Scope 3: giấy | 80 × 1,0 | 80,0 | |
| Scope 3: đường | 600 × 0,7 | 420,0 | |
| Scope 3: vận tải thuê | 1.800.000 × 0,191 / 1.000 | 343,8 | |
| **Scope 3 cộng** | | **1.119,8** | **69,8%** |
| **Tổng** | | **1.603,6** | 100% |

**Diễn giải**: gần 70% nằm ngoài tường nhà máy. Nếu chỉ lắp đèn LED và tiết kiệm dầu, công ty đang tối ưu phần nhỏ. Ba điểm nóng là đường, vận tải thuê và PET, nên đàm phán với nhà cung cấp và thiết kế lại chai quan trọng không kém điện.

### 2.3. Vận tải xanh: đo bằng tấn-km

**Tại sao dùng tấn-km?** Nó tách **khối lượng công việc** (chở bao nhiêu, đi bao xa) khỏi **cường độ** (mỗi tấn-km thải bao nhiêu). Muốn giảm thì hoặc bớt tấn-km (đặt kho gần hơn, bớt chở "không khí"), hoặc giảm cường độ (đổi phương thức, chạy đầy tải).

$$E_{vt} = m \times d \times EF_{mode}$$

| Phương thức | gCO2e/tấn-km (tham khảo, mặc định châu Âu/quốc tế) | Ghi chú |
|---|---|---|
| Đầu kéo diesel 34-40 tấn | ~101 | Tải trung bình |
| Xe tải cứng 12-20 tấn | ~191 | Xe càng nhỏ càng cao |
| Đường sắt diesel (EU) | ~31 | Điện khí hóa thấp hơn |
| Tàu container (bình quân đội tàu) | ~8 | Tàu ven biển cỡ nhỏ cao hơn |
| Hàng không | khoảng 600-1.500 | Phụ thuộc cự ly, loại máy bay |

Nguồn: tổng hợp thứ cấp từ khung **GLEC** (Smart Freight Centre, phù hợp ISO 14083), các nguồn không hoàn toàn khớp nhau ([tài liệu GLEC trên ECTA](https://knowledgeplatform.ecta.com/wp-content/uploads/2024/10/GLEC_FRAMEWORK_v3_23_10_24_B.pdf)). Đường Việt Nam, xe và tải trọng khác có thể lệch đáng kể; hãy đối chiếu bảng GLEC bản mới nhất hoặc đo nhiên liệu thực.

#### 2.3.1. Ví dụ: 20 tấn TP.HCM - Hà Nội (khoảng 1.700 km, 34.000 tấn-km) *(giả định minh họa)*

| Phương án | Phát thải (tCO2e) |
|---|---|
| Đường bộ đầu kéo | 3,43 |
| Đường sắt diesel (chưa tính chặng đầu/cuối) | 1,04 |
| Đường biển 1.750 km + 2 chặng xe tải cứng 50 km | 0,66 |

Phương án biển giảm khoảng **81%** so với đường bộ nhưng thời gian dài hơn, nên tăng tồn kho trên đường. Quyết định phải cộng cả **chi phí vốn tồn kho** (xem [`03-logistics-and-distribution.md`](./03-logistics-and-distribution.md)).

#### 2.3.2. Lấp đầy tải: cách giảm phát thải không cần mua xe mới

Chở 100 tấn trên tuyến 300 km (tính cả lượt về rỗng), mức tiêu hao giả định $22 + 0{,}6 \times$ tải (lít/100 km):

| Tải trung bình | Số chuyến | Km | Lít dầu | tCO2 | Tiền dầu (20.000 đ/lít, giả định) |
|---|---|---|---|---|---|
| 6 tấn | 17 | 10.200 | 2.428 | 6,51 | 48,6 triệu |
| 8,5 tấn | 12 | 7.200 | 1.768 | 4,74 | 35,4 triệu |

Gộp đơn từ 6 lên 8,5 tấn giảm khoảng 27% lượng dầu và cả tiền dầu (lượt đi chở hàng, lượt về rỗng chỉ tốn 22 lít/100 km).

**Vận tải biển quốc tế**: khung Net-Zero của IMO (có cơ chế định giá phát thải tàu) đã bị hoãn thông qua hai lần; lịch mới nhắm bỏ phiếu khoảng tháng 10/2027 ([SWZ Maritime](https://swzmaritime.nl/news/2026/12/07/imo-postpones-net-zero-framework-again/)). Đừng đưa phụ phí này vào giá như một điều chắc chắn.

### 2.4. Logistics ngược (reverse logistics)

#### 2.4.1. Vì sao khó hơn chiều đi?

Chiều đi: ít điểm xuất phát, hàng đồng nhất, dự báo được. Chiều về: rất nhiều điểm, **không biết khi nào về, về bao nhiêu, tình trạng gì**. Do đó thiết kế cần quy tắc **sàng lọc sớm (gatekeeping)**: hàng nào được nhận trả, kiểm ở đâu, xử lý thế nào.

```text
Khách → Thu hồi → Kiểm định/phân loại ─┬─ Bán lại nguyên trạng (A)
                                       ├─ Tân trang/đóng gói lại (B)
                                       ├─ Tái chế / thu hồi vật liệu (C)
                                       └─ Tiêu hủy có kiểm soát (D)
```

#### 2.4.2. Giá trị thu hồi ròng

$$V_{net} = N\left[\sum_k s_k (R_k - C_k) - c_{ship} - c_{insp}\right]$$

($N$: số hàng trả; $s_k$: tỷ trọng nhóm $k$; $R_k$: giá trị thu được; $C_k$: chi phí xử lý; $c_{ship}$, $c_{insp}$: phí vận chuyển về và kiểm định mỗi món.)

Ví dụ *(giả định minh họa)*: 1.000 đơn đồ gia dụng trả về, phí về 30.000 đ, kiểm định 8.000 đ.

| Nhóm | Tỷ trọng | $R_k$ | $C_k$ |
|---|---|---|---|
| A bán lại | 50% | 200.000 | 25.000 |
| B tân trang | 20% | 120.000 | 45.000 |
| C tái chế | 20% | 30.000 | 15.000 |
| D tiêu hủy | 10% | 0 | 8.000 |

Kết quả: thu hồi ròng **66,7 triệu đ** (66.700 đ/món). Nếu đóng gói tốt hơn làm tỷ trọng A tăng lên 60% (B 18%, C 14%, D 8%), ròng thành 81,96 triệu, **thêm 15,26 triệu**. Bài học: đòn bẩy lớn nhất thường nằm ở **thiết kế bao gói để hàng về còn nguyên**, không phải thương lượng phí chuyển hoàn. Giao hàng thất bại và hoàn COD xem [`07-last-mile-delivery.md`](./07-last-mile-delivery.md).

### 2.5. Kinh tế tuần hoàn

#### 2.5.1. Thang ưu tiên R

Potting và cộng sự (2017, PBL Hà Lan) xếp các chiến lược theo mức giữ giá trị. Rút gọn từ cao xuống thấp:

| Bậc | Chiến lược | Ví dụ chuỗi cung ứng |
|---|---|---|
| R0-R2 | Từ chối, nghĩ lại, giảm (Refuse, Rethink, Reduce) | Bỏ lớp bọc thừa, giảm trọng lượng chai |
| R3-R4 | Tái sử dụng, sửa chữa (Reuse, Repair) | Sọt, pallet, két quay vòng |
| R5-R7 | Tân trang, tái sản xuất, chuyển công dụng | Máy, linh kiện tái sản xuất |
| R8-R9 | Tái chế, thu hồi năng lượng | Nhựa thành hạt, đốt phát điện |

**Tại sao tái chế xếp gần cuối?** Nó tốn năng lượng thu gom, phân loại, xử lý lại và thường làm giảm chất lượng vật liệu; giảm dùng thì không tốn gì.

#### 2.5.2. Bao bì quay vòng: tính điểm hòa vốn

Gọi $C_1$ là giá thùng dùng một lần, $C_r$ giá sọt tái sử dụng, $T$ chi phí mỗi vòng (chở về, rửa), $r$ tỷ lệ sọt quay về. Số vòng kỳ vọng của một sọt là $n = 1/(1-r)$.

$$c_{vòng} = C_r (1-r) + T \qquad n^* = \frac{C_r}{C_1 - T} \qquad r^* = 1 - \frac{C_1 - T}{C_r}$$

Với $C_1$ = 14.000 đ, $C_r$ = 180.000 đ, $T$ = 5.000 đ *(giả định minh họa)*:

| Tỷ lệ quay về $r$ | Số vòng $n$ | Chi phí mỗi vòng (đ) | So với thùng dùng một lần |
|---|---|---|---|
| 99% | 100 | 6.800 | Rẻ hơn nhiều |
| 97% | 33 | 10.400 | Rẻ hơn |
| 95% | 20 | 14.000 | Hòa vốn |
| 90% | 10 | 23.000 | Đắt hơn |
| 80% | 5 | 41.000 | Đắt gần gấp 3 |
| 60% | 2,5 | 77.000 | Thất bại |

```python
def chi_phi_moi_vong(Cr, T, r):
    return Cr * (1 - r) + T

for r in (0.99, 0.97, 0.95, 0.90, 0.80):
    print(r, round(chi_phi_moi_vong(180_000, 5_000, r)))
print("r* =", round(1 - (14_000 - 5_000) / 180_000, 4))  # 0.95
```

**Diễn giải**: bao bì tái sử dụng sống hay chết theo **tỷ lệ thu hồi**, không theo ý định tốt. Chỉ triển khai nơi kiểm soát được vòng (B2B tuyến cố định, đặt cọc). Phát thải cũng cần so theo số vòng (đánh giá vòng đời - LCA): sọt nặng, rửa tốn nước; ít vòng thì có thể **tệ hơn** thùng giấy.

### 2.6. Thẩm định nhà cung cấp (supplier due diligence)

#### 2.6.1. Tại sao không chỉ "xin chứng chỉ"?

Rủi ro nặng nhất thường ở **tầng 2-3** (nhà thầu phụ, vùng nguyên liệu), nơi chứng chỉ của nhà máy cấp 1 không chạm tới. Khung tham chiếu phổ biến là **OECD Due Diligence Guidance for Responsible Business Conduct (2018)**, gồm sáu bước:

1. Đưa trách nhiệm vào chính sách và hệ thống quản trị.
2. Nhận diện, đánh giá tác động tiêu cực (dựa trên rủi ro).
3. Ngăn chặn, giảm thiểu.
4. Theo dõi kết quả.
5. Truyền đạt cách đã xử lý.
6. Khắc phục khi phù hợp.

#### 2.6.2. Chấm rủi ro để dồn nguồn lực

$$\text{Điểm} = L \times S \quad (1..25), \qquad \text{Điểm có trọng số} = L \times S \times w_{chi\ tiêu}$$

*(giả định minh họa; $L$: khả năng xảy ra, $S$: mức nghiêm trọng, $w$: tỷ trọng chi tiêu)*

| NCC | L | S | L×S | Chi tiêu | Có trọng số |
|---|---|---|---|---|---|
| A đường | 2 | 2 | 4 | 25% | 1,00 |
| B chai PET | 3 | 4 | 12 | 35% | **4,20** |
| C nhãn | 4 | 3 | 12 | 10% | 1,20 |
| D vận tải | 4 | 4 | 16 | 15% | 2,40 |
| E trái cây (hộ thu mua) | 5 | 3 | 15 | 15% | 2,25 |

**Diễn giải**: xếp theo chi tiêu, B dẫn đầu; xếp theo L×S, D và E dẫn đầu. Không dùng một cột duy nhất: **L×S quyết định ai cần kiểm tra trước** (hại cho con người không giảm vì bạn mua ít), còn chi tiêu cho biết nơi bạn có **đòn bẩy** đàm phán. Trọng số scorecard xem [`05-supplier-relationship-management.md`](./05-supplier-relationship-management.md).

#### 2.6.3. Mức độ kiểm chứng

| Mức | Công cụ | Dùng khi |
|---|---|---|
| Tự khai | Bảng hỏi, cam kết quy tắc ứng xử (CoC) | Rủi ro thấp |
| Kiểm tra giấy tờ | Giấy phép, hợp đồng lao động, chứng từ nguồn gốc | Trung bình |
| Audit tại chỗ (amfori BSCI, SA8000, SMETA) | Kiểm tra có báo trước hoặc không | Cao |
| Kênh phản ánh của công nhân + hỗ trợ cải thiện | Đường dây ẩn danh, đồng hành 6-12 tháng | Rất cao |

### 2.7. EPR và kiểm kê khí nhà kính tại Việt Nam

#### 2.7.1. EPR (Extended Producer Responsibility - trách nhiệm mở rộng của nhà sản xuất)

**Vấn đề nó giải quyết**: nhà sản xuất hưởng doanh thu còn xã hội trả tiền dọn rác bao bì. EPR buộc người đưa sản phẩm ra thị trường chịu phần cuối đời. Ý tưởng được Thomas Lindhqvist (Thụy Điển) đặt tên đầu những năm 1990.

Căn cứ: Luật Bảo vệ môi trường 2020, **Nghị định 110/2026/NĐ-CP** (ngày 01/4/2026, hiệu lực 25/5/2026) và **Thông tư 24/2026/TT-BNNMT** ([Công báo](https://congbaocdn.chinhphu.vn/180507251028987904/2026/4/20/469301-1776647243_v1_1776647876_signed.pdf)). Cần đối chiếu văn bản hiện hành.

**Ai phải làm**: nhà sản xuất, nhập khẩu các sản phẩm, bao bì trong danh mục (bao bì; pin, ắc quy; dầu nhớt; săm lốp; điện, điện tử; phương tiện giao thông). Khi gia công cho nhãn hàng, bên đặt gia công/ghi nhãn là bên có nghĩa vụ. **Ba trường hợp không phải thực hiện trách nhiệm tái chế** (khoản 3 Điều 4, tóm tắt qua [LuatVietnam](https://luatvietnam.vn/tin-van-ban-moi/3-truong-hop-doanh-nghiep-khong-phai-thuc-hien-trach-nhiem-tai-che-san-pham-bao-bi-tu-25-5-2026-186-108205-article.html)):

1. Hàng để xuất khẩu, tạm nhập tái xuất, hoặc nghiên cứu/thử nghiệm.
2. Doanh thu dưới **30 tỷ đồng/năm** từ các nhóm được nêu (thực phẩm trừ kẹo cao su, mỹ phẩm, thuốc, phân bón, thức ăn chăn nuôi, thuốc thú y, chất tẩy rửa, xi măng).
3. Tự thu hồi và tái sử dụng bao bì đạt tỷ lệ bằng hoặc cao hơn tỷ lệ tái chế bắt buộc.

**Tỷ lệ tái chế bắt buộc (trích)** ([PRO Vietnam](https://provietnam.com.vn/tin-tuc-chung/doanh-nghiep-phai-nop-tien-tai-che-rac-tuong-ung-luong-thai/)):

| Bao bì | Tỷ lệ R |
|---|---|
| Giấy, carton | 20% |
| Giấy hỗn hợp đa lớp | 15% |
| Nhôm | 22% |
| PET cứng | 22% |
| HDPE, LDPE, PP, PS cứng | 15% |
| Nhựa mềm | 10% |
| Thủy tinh | 15% |

**Hai cách thực hiện**: tự tổ chức tái chế (hoặc thuê, ủy quyền), hoặc đóng góp tiền vào Quỹ Bảo vệ môi trường Việt Nam:

$$F = R \times V \times F_s$$

($V$: khối lượng bao bì đưa ra thị trường (kg); $F_s$: mức đóng góp đ/kg do cơ quan quản lý ban hành.) Theo bài tổng hợp của PRO Vietnam, kế hoạch và báo cáo tự tái chế nộp trước 01/4, tiền đóng góp nộp trước 20/4 hằng năm (kiểm tra lại trong văn bản).

> **Lưu ý**: các $F_s$ dùng trong ví dụ của bài này là **giả định để luyện tính**, không phải mức chính thức. Lấy $F_s$ từ phụ lục văn bản hiện hành.

#### 2.7.2. Kiểm kê khí nhà kính và thị trường carbon

- **Danh mục cơ sở phải kiểm kê**: Quyết định **42/2026/QĐ-TTg** (các nguồn báo chí nêu 2.441 cơ sở, hiệu lực 25/9/2026, thay Quyết định 13/2024) ([VietnamPlus](https://www.vietnamplus.vn/hon-2400-co-so-phat-thai-khi-nha-kinh-phai-thuc-hien-kiem-ke-post1129571.vnp)). SME thường **không** trong danh mục, nhưng nên kiểm tra tên cơ sở của mình và của khách.
- **Sàn carbon trong nước**: Nghị định 29/2026/NĐ-CP; vận hành thí điểm từ 29/6/2026 tại HNX; giai đoạn 2025-2026 cấp hạn ngạch cho 110 cơ sở nhiệt điện, thép, xi măng ([VCCI](https://vcci.com.vn/news/khoi-dong-thi-truong-carbon-mo-duong-don-von-xanh)). Đa số SME chưa là đối tượng trực tiếp.
- **Kinh tế tuần hoàn**: Quyết định **222/QĐ-TTg** (23/01/2025) ban hành Kế hoạch hành động quốc gia đến 2035.

### 2.8. Quy định của EU và Mỹ: hiện trạng tháng 12/2026

Chi tiết CBAM, EUDR xem [`15-international-business/07-global-supply-chain.md`](../15-international-business/07-global-supply-chain.md). Bảng dưới để **định vị** nhanh:

| Quy định | Trạng thái | Ảnh hưởng đến SME Việt |
|---|---|---|
| **CBAM** (carbon hàng nhập EU: thép, nhôm, xi măng, phân bón, điện, hydro) | Giai đoạn chính thức từ 01/01/2026; miễn nhà nhập khẩu dưới 50 tấn/năm (trừ điện, hydro) | Khách hỏi dữ liệu phát thải |
| **EUDR** (chống phá rừng: cà phê, cao su, gỗ...) | Áp dụng **30/12/2026** (doanh nghiệp lớn, vừa); siêu nhỏ, nhỏ 30/06/2027 có ngoại lệ ([Access2Markets](https://trade.ec.europa.eu/access-to-markets/en/news/delay-until-december-2026-and-other-developments-implementation-eudr-regulation)) | Tọa độ vùng trồng, truy xuất lô |
| **CSDDD** sau Omnibus I, Chỉ thị (EU) 2026/470 | Chỉ công ty trên 5.000 lao động **và** trên 1,5 tỷ EUR doanh thu (công ty ngoài EU: doanh thu tại EU); áp dụng từ 26/07/2029 ([Latham](https://www.lw.com/en/insights/eu-sustainability-omnibus-published-in-the-official-journal)) | Ảnh hưởng gián tiếp qua hợp đồng |
| **CSRD** (báo cáo bền vững) | Ngưỡng thu hẹp còn trên 1.000 lao động và trên 450 triệu EUR ([Covington](https://www.cov.com/en/news-and-insights/insights/2026/02/eu-csddd-csrd-omnibus-published-in-official-journal-transposition-delegated-acts-and-guidelines-are-next)) | Khách lớn cần dữ liệu từ NCC |
| **Cấm hàng lao động cưỡng bức** (Quy định (EU) 2024/3015) | Áp dụng từ 14/12/2027 ([EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/3015/oj/eng)) | Cần truy được nguồn lao động |
| **PPWR** (bao bì, Quy định (EU) 2025/40) | Áp dụng chung từ 12/08/2026; nhiều yêu cầu (tái chế được, hàm lượng tái chế, tái sử dụng) theo lộ trình đến các năm sau ([Lexology](https://www.lexology.com/library/detail.aspx?g=19b093fe-c4ff-412f-90cb-54e95f987b4a)) | Bao bì xuất khẩu phải đạt giới hạn mới (ví dụ PFAS trong bao bì thực phẩm) |
| **Trao quyền cho người tiêu dùng** (Chỉ thị (EU) 2024/825) | Áp dụng từ 27/09/2026 | Cấm tuyên bố xanh chung chung không có bằng chứng; cấm tuyên bố sản phẩm trung hòa/giảm tác động dựa vào bù trừ |
| **UFLPA** (Mỹ) | Từ 06/2022 | Giả định hàng liên quan Tân Cương vi phạm trừ khi chứng minh ngược lại |

Đề xuất **Green Claims Directive** riêng của EU đã đình trệ từ 2025 (các nguồn không thống nhất về việc đã chính thức rút hay chưa); **chưa phải luật**.

### 2.9. Greenwashing (tẩy xanh): nhận diện và tránh

**Định nghĩa**: truyền đạt khiến người ta tin sản phẩm/doanh nghiệp thân thiện môi trường hơn thực tế. Thuật ngữ thường gắn với bài viết của Jay Westerveld (1986).

| Kiểu | Ví dụ nói sai | Cách viết đúng hơn |
|---|---|---|
| Mơ hồ | "Sản phẩm xanh, thân thiện môi trường" | "Chai dùng 30% nhựa tái chế sau tiêu dùng, theo chứng từ NCC lô 2026" |
| Đánh tráo phạm vi | "Công ty trung hòa carbon" khi chỉ một nhà máy | "Nhà máy X trung hòa carbon năm 2025 theo ISO 14068-1, gồm Scope 1-2" |
| Che phần xấu | Khoe túi giấy, giấu việc tăng khí thải vận chuyển | Nêu cả đánh đổi |
| Hứa không có lộ trình | "Net Zero 2050" | Kèm năm gốc, mốc trung gian, phạm vi, tỷ lệ bù trừ |
| Đúng nhưng vô nghĩa | "Không chứa CFC" (chất đã bị cấm) | Bỏ |
| Tái chế được ≠ được tái chế | "Tái chế 100%" khi hệ thống không nhận | "Nhựa PP số 5; hãy hỏi đơn vị thu gom địa phương" |

**Quy tắc bốn câu hỏi** trước khi đăng: (1) Số nào? (2) Phạm vi/năm nào? (3) Ai kiểm chứng? (4) Khách có hiểu nhầm không? Không trả lời được thì không công bố.

### 2.10. Đường cong chi phí giảm phát thải biên (MACC) và mục tiêu

#### 2.10.1. Vì sao cần MACC?

Ngân sách có hạn; MACC (phổ biến qua các báo cáo của McKinsey cuối 2000s) xếp dự án theo **chi phí ròng cho mỗi tấn CO2 giảm được**:

$$CRF = \frac{i}{1-(1+i)^{-n}} \qquad MAC = \frac{Vốn \times CRF - Tiết\ kiệm\ năm}{tCO2\ giảm\ mỗi\ năm}$$

MAC **âm** nghĩa là dự án vừa giảm phát thải vừa lãi.

**Giới hạn**: bỏ qua phụ thuộc giữa các dự án, rủi ro, vốn khan hiếm và giả định giá năng lượng cố định.

#### 2.10.2. Ví dụ Mộc Lan ($i$ = 11%) *(giả định minh họa)*

| Dự án | Vốn | Vòng đời | Tiết kiệm/năm | Giảm tCO2/năm | MAC (triệu đ/t) | NPV (triệu đ) | Hoàn vốn (năm) |
|---|---|---|---|---|---|---|---|
| Giảm 15% trọng lượng chai | 300 tr | 5 | 611,6 tr | 41,4 | **-12,81** | 1.961 | 0,49 |
| Tối ưu tuyến xe nhà (bớt 6.000 lít dầu) | 150 tr | 3 | 120 tr | 16,1 | **-3,65** | 143 | 1,25 |
| Điện mặt trời mái 400 kWp | 4,4 tỷ | 15 | 804 tr | 267,3 | **-0,72** | 1.381 | 5,47 |
| Chuyển lò hơi sang sinh khối | 2,0 tỷ | 10 | 200 tr | 150 | **+0,93** | -822 | 10,0 |

Giả định: điện mặt trời 1.200 kWh/kWp/năm, tự dùng 90%, giá điện thay thế 2.000 đ/kWh, vận hành 60 triệu/năm; lợi ích chai gồm 18 tấn PET × 32 triệu đ cộng 35,64 triệu đ EPR giảm (xem case 5). **Chính sách đấu nối, mua bán điện mặt trời thay đổi**, cần kiểm tra trước khi đầu tư.

**Diễn giải**: làm ba dự án đầu (giảm khoảng 325 tCO2, tức 20% tổng) trước; sinh khối chỉ làm nếu khách hàng trả thêm hoặc giá carbon tăng. Cách tính NPV xem [`3-financial-management/02-capital-budgeting.md`](../3-financial-management/02-capital-budgeting.md).

#### 2.10.3. Tính lại bằng Python và thử độ nhạy

**Tại sao phải thử độ nhạy?** MAC phụ thuộc giá điện, giá vật liệu và sản lượng. Một dự án "âm" hôm nay có thể thành "dương" khi giả định xấu đi, nên cần biết ngưỡng đảo chiều.

```python
def mac(von, n, tiet_kiem, tco2, i=0.11):
    crf = i / (1 - (1 + i) ** -n)
    return (von * crf - tiet_kiem) / tco2 / 1e6   # triệu đ/tCO2

du_an = {
    "chai_nhe":   (300e6, 5, 611.64e6, 41.4),
    "tuyen_xe":   (150e6, 3, 120e6, 16.08),
    "mat_troi":   (4.4e9, 15, 804e6, 267.278),
    "sinh_khoi":  (2.0e9, 10, 200e6, 150),
}
for ten, d in sorted(du_an.items(), key=lambda kv: mac(*kv[1])):
    print(ten, round(mac(*d), 2))

# Độ nhạy điện mặt trời theo giá điện thay thế
for gia in (1400, 1600, 2000):
    tiet_kiem = 480_000 * 0.9 * gia - 60e6
    print(gia, round(mac(4.4e9, 15, tiet_kiem, 267.278), 2))
```

Kết quả chạy: thứ tự MAC là chai nhẹ (-12,81), tuyến xe (-3,65), mặt trời (-0,72), sinh khối (+0,93). Với điện mặt trời:

| Giá điện thay thế (đ/kWh, giả định) | MAC (triệu đ/tCO2) | Kết luận |
|---|---|---|
| 2.000 | -0,72 | Có lãi |
| 1.600 | -0,07 | Gần hòa vốn |
| 1.400 | +0,25 | Lỗ nhẹ ở lãi suất 11% |

Vì vậy quyết định mặt trời phụ thuộc mạnh vào **giá điện giờ phát và tỷ lệ tự dùng**; hãy lấy hóa đơn điện 12 tháng theo khung giờ trước khi ký hợp đồng.

#### 2.10.4. Đặt mục tiêu

- Chọn **năm gốc**, phạm vi (Scope nào), chỉ số tuyệt đối (tCO2e) và cường độ (tCO2e/tỷ đồng doanh thu). Mộc Lan: 1.603,6 t / 150 tỷ = **10,7 t/tỷ**.
- Muốn theo chuẩn khoa học: **SBTi** (Science Based Targets initiative). Net-Zero Standard V2.0 công bố 06/2026, còn đang lấy ý kiến một số sửa đổi; xem bản hiện hành trước khi cam kết.
- Bù trừ chỉ là bước cuối cho phần còn lại. Nếu mua tín chỉ giá giả định 150.000 đ/t cho toàn bộ 1.603,6 t, tốn khoảng 240 triệu đ mỗi năm mà **không tiết kiệm được gì**; tiền đó đủ tài trợ tối ưu tuyến.

---

## III. Case Studies thực tế

### 1. Case Study Thành công (có điều kiện): Walmart - Project Gigaton

#### Bối cảnh
Walmart công bố Project Gigaton năm 2017 với mục tiêu cùng nhà cung cấp tránh/giảm **1 tỷ tấn CO2e** trong chuỗi giá trị đến 2030. Phần phát thải lớn nhất của nhà bán lẻ nằm ở sản phẩm họ mua, không phải ở cửa hàng.

#### Số liệu
- Tháng 2/2024, Walmart cho biết nhà cung cấp đã báo cáo các dự án **được kỳ vọng** vượt 1 tỷ tấn, sớm khoảng sáu năm ([Supply Chain Dive](https://www.supplychaindive.com/news/walmart-project-gigaton-scope-3-supplier-emissions-6-years-early/708192/)).
- Báo cáo ESG FY2025 ghi 1,19 tỷ tấn lũy kế tính đến năm dương lịch 2024 theo số nhà cung cấp tự báo cáo ([Walmart FY2025 ESG](https://corporate.walmart.com/content/dam/corporate/documents/esgreport/2025/FY2025-Walmart-ESG-Report.pdf)).

#### Phân tích từng bước
1. **Đòn bẩy**: khách mua lớn biến mục tiêu của mình thành chương trình cho hàng nghìn NCC.
2. **Hạ rào cản**: cho NCC công cụ tính theo nhóm hành động (năng lượng, vận tải, bao bì, nông nghiệp, chất thải), báo cáo tự nguyện, có ghi nhận.
3. **Đọc số cẩn thận**: "1 tỷ tấn" là tổng **dự kiến tránh/giảm lũy kế đến 2030** do NCC tự khai, gồm cả lượng "tránh được" so với kịch bản giả định. Nó **không** có nghĩa phát thải tuyệt đối của Walmart hay NCC đã giảm 1 tỷ tấn.
4. **Kiểm chứng**: trong các tài liệu đã tra không thấy kiểm toán độc lập cho con số 2024.

#### Bài học / hành động
- Thiết kế chương trình NCC cần **công cụ đơn giản + ghi nhận**, không chỉ yêu cầu.
- Phân biệt rõ **giảm thực** (so năm gốc) với **tránh được** (so kịch bản); đừng cộng chung.
- SME Việt bán cho nhà bán lẻ lớn nên chuẩn bị sẵn dữ liệu điện, nhiên liệu, bao bì theo năm.

### 2. Case Study Thất bại: Rana Plaza (Bangladesh, 2013) - giới hạn của audit

#### Bối cảnh
Tòa nhà Rana Plaza chứa nhiều xưởng may sập tháng 4/2013, hơn **1.100 người chết** (các báo cáo ILO nêu quanh 1.135). Nhiều nhãn hàng quốc tế có đơn đặt tại các xưởng trong tòa nhà.

#### Số liệu và sự kiện đã công bố
- Theo Human Rights Watch, hai xưởng trong tòa nhà từng được audit theo chuẩn amfori BSCI; đơn vị audit của một xưởng thừa nhận họ **không đánh giá an toàn công trình** ([HRW, 2023](https://hrw.org/news/2023/04/17/decade-after-rana-plaza-safety-flaws-persist)).
- Sau thảm họa, **Accord on Fire and Building Safety** ra đời, là thỏa thuận ràng buộc giữa thương hiệu và công đoàn, sau phát triển thành International Accord.

#### Phân tích từng bước
1. **Phạm vi audit sai**: kiểm chính sách lao động, không kiểm kết cấu nhà; rủi ro chí mạng nằm ngoài bảng hỏi.
2. **Động lực**: áp lực giá và thời gian đặt hàng đẩy sản xuất về nơi rẻ, nhà thầu phụ.
3. **Không ai sở hữu rủi ro**: mỗi bên coi việc kiểm là của bên khác.
4. **Giải pháp có hiệu lực**: ràng buộc pháp lý, kiểm tra độc lập chuyên môn (kỹ sư), công bố công khai, có kinh phí sửa chữa.

#### Bài học / hành động
- Hỏi: audit này kiểm **cái gì** và **bỏ sót gì**?
- Với rủi ro tính mạng, cần chuyên gia đúng lĩnh vực và quyền dừng việc.
- Đừng ép giá, ép tiến độ rồi yêu cầu chứng chỉ: cách mua hàng là một phần của rủi ro.

### 3. Case Study Thất bại về truyền thông: Keurig Dr Pepper và K-Cup (2019-2020, dàn xếp 2024)

#### Bối cảnh
Keurig bán viên nén cà phê dùng một lần. Báo cáo thường niên năm tài chính 2019 và 2020 nêu các thử nghiệm cho thấy viên nhựa có thể "tái chế hiệu quả".

#### Sự kiện đã công bố
Theo Ủy ban Chứng khoán Mỹ (SEC), báo cáo không nêu việc hai trong số các công ty tái chế lớn nhất nước Mỹ đã bày tỏ nghi ngại đáng kể và cho biết không định nhận loại viên này. Tháng 9/2024 Keurig đồng ý lệnh chấm dứt vi phạm và nộp phạt **1,5 triệu USD**, **không thừa nhận cũng không bác bỏ** kết luận ([SEC 2024-122](https://sec.gov/newsroom/press-releases/2024-122)).

#### Phân tích từng bước
1. **Kỹ thuật khác thực tế**: vật liệu PP số 5 có thể tái chế về kỹ thuật, nhưng hệ thống thu gom có thể không nhận vật nhỏ.
2. **Thiếu thông tin bất lợi**: công bố kết quả thử nghiệm mà bỏ phản hồi của người xử lý.
3. **Đối tượng quan tâm**: môi trường là yếu tố mua hàng của một phần khách, nên thông tin có tính trọng yếu.
4. **Hệ quả**: tiền phạt nhỏ so doanh nghiệp, nhưng rủi ro uy tín và pháp lý lan sang cả công bố cho nhà đầu tư.

#### Bài học / hành động
- "Tái chế được" phải kiểm bằng **đơn vị tái chế thật** ở thị trường bán.
- Hỏi phòng pháp chế trước khi ghi nhãn; lưu hồ sơ bằng chứng.

### 4. Case Study Việt Nam: Vinamilk và lộ trình Net Zero

#### Bối cảnh
Ngành sữa có phát thải từ chăn nuôi (khí methane), năng lượng nhà máy và vận chuyển. Ngày 26/05/2023 Vinamilk công bố chương trình "Vinamilk Pathways to Dairy Net Zero 2050" ([Bộ Công Thương](https://moit.gov.vn/phat-trien-ben-vung/viet-nam-co-nha-may-va-trang-trai-dat-trung-hoa-carbon-theo-tieu-chuan-pas-2060.html)).

#### Số liệu đã công bố
- Mốc: cắt giảm 15% phát thải vào 2027, cắt giảm và trung hòa 55% vào 2035, hướng đến phát thải ròng bằng 0 năm 2050.
- Nhà máy sữa và trang trại bò sữa Nghệ An đạt trung hòa carbon theo **PAS 2060:2014**; một số nguồn nêu tổng 17.560 tấn CO2 được trung hòa ở hai đơn vị.
- Tháng 5/2024 công bố đơn vị thứ ba đạt chứng nhận ([Vinamilk](https://www.vinamilk.com.vn/events-news/sau-1-nam-cong-bo-ke-hoach-net-zero-2050-vinamilk-co-3-don-vi-dat-chung-nhan-quoc-te-ve-trung-hoa-carbon)).

#### Phân tích từng bước
1. **Đo trước**: chứng nhận dựa trên kiểm kê (năm 2022) rồi mới giảm và trung hòa.
2. **Phạm vi**: chứng nhận cho **đơn vị cụ thể**, không phải toàn công ty; người đọc phải phân biệt.
3. **Cấu trúc mục tiêu**: chữ "cắt giảm **và trung hòa**" nghĩa là một phần đến từ hấp thụ/bù trừ; nên tách con số giảm thực.
4. **Chuẩn thay đổi**: PAS 2060 đang được thay bằng **ISO 14068-1**, doanh nghiệp cần kế hoạch chuyển tiếp.

#### Bài học / hành động
- Bắt đầu từ một cơ sở làm mẫu, đo được, có đơn vị thứ ba chứng nhận.
- Công bố rõ phạm vi, năm, tỷ lệ bù trừ. Đây là mô tả từ công bố của doanh nghiệp, bài này không đánh giá độc lập tính đúng đắn của số liệu.

### 5. Case Study SME Việt Nam: Đồ uống Mộc Lan *(giả định minh họa)*

#### Bối cảnh
Công ty giả định ở Bình Dương, doanh thu 150 tỷ đồng/năm, đồ uống đóng chai PET; đưa ra thị trường 120 tấn PET, 80 tấn carton, 15 tấn màng nhựa mềm. Một chuỗi siêu thị yêu cầu dữ liệu phát thải; bộ phận kế toán vừa hỏi về EPR. Doanh thu thực phẩm trên 30 tỷ nên **thuộc diện** EPR.

#### Bước 1 - Kiểm kê
Kết quả ở mục 2.2.4: **1.603,6 tCO2e**, Scope 3 chiếm 69,8%.

#### Bước 2 - Tính EPR (tỷ lệ R theo bảng; $F_s$ giả định)

| Bao bì | $V$ (kg) | $R$ | $F_s$ (đ/kg, giả định) | Phải tái chế (kg) | $F$ (triệu đ) |
|---|---|---|---|---|---|
| PET | 120.000 | 22% | 9.000 | 26.400 | 237,6 |
| Carton | 80.000 | 20% | 4.000 | 16.000 | 64,0 |
| Màng mềm | 15.000 | 10% | 11.000 | 1.500 | 16,5 |
| **Tổng** | | | | | **318,1** |

318,1 triệu đ tương đương **0,21% doanh thu**. Phương án thay thế: tự thu gom/thuê tái chế, chỉ lợi nếu chi phí thấp hơn $F$.

#### Bước 3 - Giảm ở gốc
Giảm 15% trọng lượng chai = 18 tấn PET/năm. Lợi ích: tiền nhựa 576 triệu đ (32 triệu đ/tấn), EPR giảm 35,64 triệu đ (còn 282,46), phát thải giảm 41,4 tCO2e. Phải thử độ bền chai trên dây chuyền và khi xếp pallet trước khi đổi.

#### Bước 4 - Xếp hạng dự án
Theo MACC (mục 2.10.2): chai nhẹ → tuyến xe → điện mặt trời; hoãn sinh khối.

#### Bước 5 - Nhà cung cấp
Chấm rủi ro (mục 2.6.2): đưa vận tải thuê và hộ thu mua trái cây vào đợt thăm thực địa đầu tiên; yêu cầu chai PET cung cấp dữ liệu phát thải năm.

#### Bước 6 - Công bố cho siêu thị
Câu đề xuất: *"Năm 2026, phát thải ước tính 1.604 tCO2e (Scope 1, 2 và một số hạng mục Scope 3), hệ số trung bình ngành, chưa thẩm tra độc lập."* Không viết "sản phẩm xanh".

#### Kết quả kỳ vọng và diễn giải
Ba dự án đầu giảm khoảng 325 tCO2 (20,3%) và tiết kiệm ròng hằng năm, **nếu** các giả định đúng. Rủi ro lớn nhất: giá điện/nhựa đổi, chai nhẹ bị móp, NCC không cung cấp dữ liệu.

#### Bài học
Bắt đầu từ chỗ **xanh mà lãi**, dùng tiền tiết kiệm trả phần tuân thủ (EPR) và đầu tư dữ liệu.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 12 tháng

| Tháng | Việc | Sản phẩm đầu ra | Chi phí chính |
|---|---|---|---|
| 1 | Chỉ định người phụ trách; liệt kê khách và thị trường yêu cầu gì | Bảng yêu cầu theo khách | Thời gian nội bộ |
| 2 | Kiểm tra nghĩa vụ EPR, danh mục kiểm kê, quy định xuất khẩu | Ma trận tuân thủ | Tư vấn khi cần |
| 3 | Kiểm kê Scope 1-2 và 3-5 hạng mục Scope 3 lớn | File Excel năm gốc | Công nội bộ |
| 4-5 | Dự án MAC âm đầu tiên (bao bì, tải, điện) | Trước/sau đo được | Vốn nhỏ |
| 6-7 | Chấm rủi ro NCC, gửi CoC, thăm 3 NCC rủi ro cao | Hồ sơ thẩm định | Đi lại |
| 8-9 | Lập quy tắc hàng trả, thử bao bì quay vòng ở 1 tuyến | Tỷ lệ thu hồi $r$ | Sọt, hệ thống đếm |
| 10-11 | Rà soát tuyên bố môi trường trên bao bì, website | Sổ bằng chứng | Pháp chế |
| 12 | Báo cáo ngắn 2-4 trang, đặt mục tiêu năm sau | Báo cáo + mục tiêu | |

### 4.2. Phân công tối thiểu

| Vai | Trách nhiệm |
|---|---|
| Chủ doanh nghiệp | Quyết định trọng yếu, ngân sách, tuyên bố công khai |
| Kế toán | Dữ liệu chi tiêu, hóa đơn điện/dầu, EPR |
| Kho/logistics | Tấn-km, tỷ lệ tải, hàng trả |
| Mua hàng | CoC, dữ liệu NCC, điều khoản hợp đồng |

### 4.3. Điều khoản hợp đồng nên có (mẫu ý, cần luật sư rà soát)

- Quy tắc ứng xử lao động, môi trường; quyền kiểm tra có/không báo trước.
- Nghĩa vụ cung cấp dữ liệu (điện, nhiên liệu, nguồn gốc nguyên liệu) theo năm.
- Kế hoạch khắc phục có thời hạn; chấm dứt khi vi phạm nghiêm trọng không sửa.
- Chia chi phí và lợi ích cải thiện; không đẩy toàn bộ cho NCC nhỏ.

### 4.4. Các sai lầm thường gặp

| Sai lầm | Hệ quả | Cách tránh |
|---|---|---|
| Làm báo cáo đẹp trước, chưa có dữ liệu | Greenwashing | Đo trước, nói sau |
| Theo mọi chuẩn cùng lúc | Kiệt sức | Theo khách và thị trường cụ thể |
| Chỉ audit cấp 1 | Bỏ sót rủi ro lớn | Truy đến vùng nguyên liệu với hàng rủi ro |
| Triển khai bao bì quay vòng mà không đo $r$ | Lỗ và phát thải tăng | Thử nhỏ, đặt cọc, đếm |
| Coi EPR là việc kế toán cuối năm | Thiếu số liệu khối lượng | Ghi khối lượng bao bì theo SKU từ đầu |
| Chỉ tính chi phí, không tính doanh thu giữ được | Bác dự án có lợi | Cộng rủi ro mất khách vào phân tích |

---

## V. Tools & Templates

### 5.1. Công cụ (kiểm tra giá, phiên bản tại thời điểm dùng)

| Công cụ | Dùng làm gì | Chi phí |
|---|---|---|
| Excel/Google Sheets | Kiểm kê năm đầu, MACC, EPR | Sẵn có |
| Tài liệu GHG Protocol + công cụ tính của họ | Phương pháp Scope 1-2-3 | Miễn phí |
| GLEC Framework (Smart Freight Centre) | Phát thải vận tải | Miễn phí tải |
| openLCA | Đánh giá vòng đời sơ bộ | Phần mềm miễn phí; cơ sở dữ liệu có thể trả phí |
| EcoVadis, CDP | Khách B2B yêu cầu đánh giá/công bố | Có phí, tra trang chính thức |
| Phần mềm ESG thương mại | Tự động thu dữ liệu | Chỉ mua khi Excel không còn đủ |

### 5.2. Template kiểm kê phát thải (một dòng mỗi nguồn)

```text
Nguồn | Scope | Dữ liệu hoạt động | Đơn vị | Hệ số | Nguồn hệ số (năm) | tCO2e | Chất lượng dữ liệu (A/B/C) | Người cung cấp | Bằng chứng (hóa đơn)
```

A = đo trực tiếp/chứng từ; B = ước tính từ hoạt động; C = theo chi tiêu.

### 5.3. Template hồ sơ nhà cung cấp

```text
Tên NCC | Địa chỉ xưởng | Nhà thầu phụ | Nguồn nguyên liệu | Điểm L | Điểm S | Chứng chỉ (hạn) | Ngày thăm | Phát hiện | Hành động | Hạn | Trạng thái
```

### 5.4. Template sổ bằng chứng tuyên bố xanh

| Tuyên bố | Phạm vi/năm | Số liệu | Chứng từ | Người duyệt | Ngày rà lại |
|---|---|---|---|---|---|
| "Chai nhẹ hơn 15%" | Dòng 500ml, 2026 so 2025 | g/chai | Phiếu cân, hồ sơ mua PET | GĐ sản xuất | 12 tháng |

### 5.5. Dashboard KPI

| KPI | Công thức | Tần suất |
|---|---|---|
| Cường độ phát thải | tCO2e / tỷ đồng doanh thu | Năm |
| Phát thải vận tải | gCO2e / tấn-km | Quý |
| Tỷ lệ tải | khối lượng chở / tải trọng | Tháng |
| Tỷ lệ thu hồi bao bì | sọt về / sọt đi | Tháng |
| Vật liệu tái chế đầu vào | % khối lượng | Quý |
| NCC rủi ro cao đã thăm | số đã thăm / tổng số | Quý |

---

## VI. Bài tập thực hành

### A. Bài tính toán

**Bài 1.** Xưởng dùng 25.000 lít diesel và 300.000 kWh/năm. Tính Scope 1, Scope 2 (diesel 2,68 kg/lít; điện 0,6187 t/MWh).

**Bài 2.** Chở 500 tấn đi 800 km. So sánh phát thải đường bộ đầu kéo (101 g/tkm) và đường sắt diesel (30,7 g/tkm).

**Bài 3.** Công ty đưa ra thị trường 50.000 kg bao bì nhựa HDPE ($R$ = 15%, $F_s$ giả định 5.000 đ/kg). Tính tiền đóng góp.

**Bài 4.** Sọt giá 120.000 đ, chi phí mỗi vòng 4.000 đ, thùng một lần 11.000 đ. Tìm số vòng và tỷ lệ thu hồi hòa vốn.

**Bài 5.** Đánh giá câu quảng cáo: "Công ty chúng tôi đã trung hòa carbon" khi chỉ một kho được bù trừ bằng tín chỉ. Viết lại.

**Bài 6.** Dự án thay máy nén khí tốn 500 triệu đ, vòng đời 5 năm, tiết kiệm 180 triệu đ/năm, giảm 50 tCO2/năm, lãi suất 11%. Tính MAC.

### B. Đáp án

1. Scope 1 = 25.000 × 2,68 / 1.000 = **67,0 t**. Scope 2 = 300 MWh × 0,6187 = **185,6 t**. Tổng 252,6 t.
2. Tấn-km = 400.000. Đường bộ = **40,4 t**; đường sắt = **12,3 t** (chưa tính chặng nối).
3. $F$ = 0,15 × 50.000 × 5.000 = **37.500.000 đ**.
4. $n^*$ = 120.000 / (11.000 − 4.000) = **17,1 vòng**; $r^*$ = 1 − 7.000/120.000 = **94,2%**.
5. Sai phạm vi (cả công ty), dựa bù trừ (bị cấm ở EU theo Chỉ thị 2024/825 khi tuyên bố về sản phẩm trung hòa dựa vào bù trừ; cách áp dụng cần pháp chế xác nhận). Viết lại: "Kho X năm 2026: phát thải Scope 1-2 là ... tCO2e; chúng tôi mua tín chỉ ... tấn (đơn vị phát hành, mã lô). Phần giảm thực so 2025 là ...%."
6. CRF = 0,11 / (1 − 1,11⁻⁵) = 0,2706; chi phí vốn năm = 135,3 triệu; MAC = (135,3 − 180) / 50 = **-0,89 triệu đ/tCO2** (âm: nên làm).

### C. Bài tình huống mở

Một xưởng gỗ xuất EU được khách yêu cầu chứng minh nguồn gốc gỗ và dữ liệu phát thải. Lập kế hoạch 90 ngày: (1) quy định nào liên quan (gợi ý: EUDR, PPWR cho bao bì), (2) dữ liệu gì thu từ NCC, (3) ai chịu chi phí, (4) rủi ro nếu không làm.

---

## PHỤ LỤC: CHECKLIST CHUỖI CUNG ỨNG BỀN VỮNG TỔNG HỢP

### P.1. Đo lường
- □ Xác định năm gốc và phạm vi (Scope 1, 2, hạng mục Scope 3 nào).
- □ Thu dữ liệu hoạt động có chứng từ; ghi nguồn và năm của hệ số.
- □ Dùng hệ số điện đúng năm kiểm kê.
- □ Nhận diện 3-5 điểm nóng.

### P.2. Vận hành
- □ Theo dõi tỷ lệ tải, chuyến rỗng, tấn-km.
- □ Có quy tắc nhận hàng trả và phân nhóm A/B/C/D.
- □ Tính $r$ thực tế trước khi mở rộng bao bì quay vòng.
- □ Xếp dự án theo MAC và NPV.

### P.3. Nhà cung cấp
- □ Chấm L×S, ưu tiên thăm NCC rủi ro cao.
- □ CoC và điều khoản dữ liệu trong hợp đồng.
- □ Biết nhà thầu phụ và vùng nguyên liệu của hàng rủi ro.
- □ Có kế hoạch khắc phục kèm hỗ trợ.

### P.4. Tuân thủ
- □ Đối chiếu EPR: thuộc diện không, khối lượng theo loại bao bì, hạn 1/4 và 20/4.
- □ Kiểm tra danh mục kiểm kê khí nhà kính.
- □ Lập ma trận khách - thị trường - quy định (CBAM, EUDR, PPWR, UFLPA).
- □ Rà văn bản mỗi quý vì quy định đổi nhanh.

### P.5. Truyền thông
- □ Mỗi tuyên bố trả lời đủ: số nào, phạm vi/năm, ai kiểm chứng, có dễ hiểu nhầm không.
- □ Tách giảm thực, bù trừ, "tránh được".
- □ Không dùng "xanh/thân thiện" trơn.

### P.6. Bảng công thức tổng hợp

| Công thức | Ý nghĩa |
|---|---|
| $E = \sum A_i \times EF_i$ | Phát thải |
| $E_{vt} = m \times d \times EF$ | Phát thải vận tải |
| $F = R \times V \times F_s$ | Đóng góp EPR |
| $n = 1/(1-r)$ | Số vòng bao bì |
| $c_{vòng} = C_r(1-r) + T$ | Chi phí mỗi vòng |
| $r^* = 1 - (C_1 - T)/C_r$ | Tỷ lệ thu hồi hòa vốn |
| $V_{net} = N[\sum s_k(R_k - C_k) - c_{ship} - c_{insp}]$ | Giá trị thu hồi ngược |
| $MAC = (Vốn \times CRF - Tiết\ kiệm)/tCO2$ | Chi phí giảm biên |
| $Điểm = L \times S$ | Rủi ro NCC |

*Tài liệu tham khảo: WCED, "Our Common Future" (1987); Elkington, "Cannibals with Forks" (1997) và bài HBR 2018; Rogers & Tibben-Lembke, "Going Backwards" (1998); GHG Protocol Corporate Standard và Scope 3 Standard; OECD Due Diligence Guidance for Responsible Business Conduct (2018); Potting et al., "Circular Economy: Measuring Innovation in the Product Chain" (PBL, 2017); Locke, "The Promise and Limits of Private Power" (2013); Friede, Busch & Bassen (2015); Berg, Kölbel & Rigobon (2022); Pagell & Shevchenko (2014); Smart Freight Centre GLEC Framework; các nguồn pháp lý và công bố dẫn trực tiếp trong bài (tra cứu 12/2026).*
