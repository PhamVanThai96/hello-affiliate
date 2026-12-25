# 12. Đo lường hiệu quả chuỗi cung ứng và quy trình S&OP / IBP (Performance Measurement and S&OP)

> **Mục tiêu**: Biết **đo đúng** hiệu quả chuỗi cung ứng (SCOR Digital Standard hiện hành, OTIF, đơn hàng hoàn hảo, chu kỳ tiền, chi phí phục vụ khách hàng - cost-to-serve), thiết kế dashboard không tự đánh lừa mình, và vận hành được một **chu trình S&OP/IBP hàng tháng** để Kinh doanh, Sản xuất, Mua hàng, Tài chính cùng làm theo **một kế hoạch**. Dành cho chủ SME Việt Nam, người mới. Các số liệu tự thiết kế đều gắn nhãn **giả định minh họa**; không phải tư vấn đầu tư, pháp lý hay thuế.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST ĐO LƯỜNG VÀ S&OP TỔNG HỢP](#phụ-lục-checklist-đo-lường-và-sop-tổng-hợp)

> **Phân vai trong thư mục** (không chép lại, chỉ liên kết): thiết kế chuỗi ở [`01-supply-chain-design.md`](./01-supply-chain-design.md); mua hàng ở [`02-procurement-and-sourcing.md`](./02-procurement-and-sourcing.md); vận tải ở [`03-logistics-and-distribution.md`](./03-logistics-and-distribution.md); dự báo và đồng thuận dự báo ở [`04-demand-planning-and-forecasting.md`](./04-demand-planning-and-forecasting.md); scorecard nhà cung cấp ở [`05-supplier-relationship-management.md`](./05-supplier-relationship-management.md); kho ở [`06-warehouse-management.md`](./06-warehouse-management.md); chặng cuối ở [`07-last-mile-delivery.md`](./07-last-mile-delivery.md); bền vững ở [`08-sustainable-supply-chain.md`](./08-sustainable-supply-chain.md); hiệu ứng roi da ở [`09-bullwhip-effect.md`](./09-bullwhip-effect.md); tồn kho an toàn, fill rate ở [`10-inventory-optimization.md`](./10-inventory-optimization.md); rủi ro ở [`11-supply-chain-risk-and-resilience.md`](./11-supply-chain-risk-and-resilience.md). Nền tảng nhập môn: [`6-operations-management/03-supply-chain-management.md`](../6-operations-management/03-supply-chain-management.md). Liên quan: [`3-financial-management/06-working-capital-management.md`](../3-financial-management/06-working-capital-management.md), [`1-strategic-management/06-balanced-score-card.md`](../1-strategic-management/06-balanced-score-card.md), [`10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md`](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md).

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà đo lường giải quyết

Một doanh nghiệp nhỏ thường có các "sự thật" mâu thuẫn nhau:

- Kinh doanh: "Khách phàn nàn giao thiếu, tại kho."
- Kho: "Kho giao 96% sản lượng, tại sản xuất không kịp."
- Sản xuất: "Chạy đúng kế hoạch, tại kinh doanh dự báo sai."
- Kế toán: "Tiền đang nằm hết trong tồn kho và công nợ."

Cả bốn có thể cùng đúng, vì mỗi người đo một thứ khác nhau, ở một điểm khác nhau của chuỗi. Đo lường chuỗi cung ứng làm ba việc: (1) tạo **một định nghĩa chung**, (2) nối chỉ số vận hành với **tiền** và **khách hàng**, (3) biến con số thành **quyết định** có người chịu trách nhiệm. Đo mà không dẫn đến quyết định chỉ là trang trí.

### 1.2. Nguồn gốc các khung đo lường

| Khung | Người tạo / thời điểm | Vấn đề giải quyết |
|---|---|---|
| SCOR (Supply Chain Operations Reference) | Supply Chain Council (PRTM và AMR Research cùng nhóm doanh nghiệp), 1996; nay thuộc ASCM | Ngôn ngữ chung và bộ chỉ số phân cấp để so sánh |
| S&OP (Sales & Operations Planning) | Gắn với Dick Ling và hãng tư vấn Oliver Wight, thập niên 1980 (sách *Orchestrating Success*, Ling và Goddard, 1988) | Cân cung-cầu ở cấp lãnh đạo, gắn với tài chính |
| IBP (Integrated Business Planning) | Oliver Wight và các hãng khác phổ biến từ khoảng những năm 2000 | Mở rộng S&OP: thêm danh mục sản phẩm, chiến lược, tài chính |
| Balanced Scorecard | Kaplan và Norton, 1992 | Tránh chỉ nhìn chỉ số tài chính trễ |
| Cost-to-serve | Braithwaite và Samakh, 1998 (*The cost-to-serve method*); cùng họ với chi phí theo hoạt động (ABC) | Biết khách hàng/kênh nào thực sự lãi |

### 1.3. Ba nguyên tắc nền tảng

**1. Chỉ số có đánh đổi.** Giao đúng hạn, tồn kho, chi phí vận tải và chu kỳ tiền kéo nhau. Tăng tồn kho thì dễ giao đủ, nhưng tiền bị chôn. Vì vậy phải nhìn **một bộ cân bằng**, không tối ưu từng số.

**2. Chỉ số dẫn (leading) và chỉ số trễ (lagging).** Lợi nhuận quý là chỉ số trễ. Độ lệch dự báo, tỷ lệ đơn hàng không đủ tồn, lead time nhà cung cấp kéo dài là chỉ số dẫn: cho bạn thời gian sửa.

**3. Định luật Goodhart.** Khi một thước đo trở thành mục tiêu (nhất là gắn thưởng phạt), người ta tối ưu thước đo thay vì mục đích: đẩy hàng sớm cuối tháng để đẹp số, sửa "ngày hứa giao" để đúng hạn 100%, tách đơn để tỷ lệ đẹp hơn. Cách chống: định nghĩa rõ, đo nhiều chỉ số đối trọng, kiểm tra ngẫu nhiên dữ liệu gốc.

### 1.4. Phạm vi của bằng chứng

S&OP có nhiều tài liệu thực hành nhưng bằng chứng định lượng nhân quả còn khiêm tốn. Tổng quan của Thomé và cộng sự (2012, *International Journal of Production Economics*) cho thấy nghiên cứu ủng hộ việc S&OP liên quan đến phối hợp và hiệu quả tốt hơn, nhưng phần lớn là nghiên cứu tình huống và khảo sát, khó tách ảnh hưởng của S&OP khỏi năng lực quản trị chung. Hãy xem các con số "S&OP giúp giảm X% tồn kho" của nhà tư vấn/nhà bán phần mềm là **lời quảng bá cần kiểm chứng**, không phải quy luật.

---

## II. Chi tiết từng thành phần

### 2.1. SCOR Digital Standard (phiên bản hiện hành)

#### 2.1.1. Tại sao cần biết phiên bản mới

Nhiều giáo trình (kể cả bài nhập môn trong kho này) vẫn mô tả SCOR theo 5 hoặc 6 quy trình **Plan - Source - Make - Deliver - Return - Enable**. Đó là bản cũ. ASCM đã chuyển sang **SCOR Digital Standard (SCOR DS)**; bản tra được tại thời điểm tháng 12/2026 là **SCOR DS phiên bản 14.0** (© 2025 ASCM, giấy phép CC BY-NC-ND 4.0). Trong lúc tra không thấy bản mới hơn; hãy kiểm tra tại scor.ascm.org trước khi trích dẫn.

#### 2.1.2. Bảy quy trình

| Quy trình (SCOR DS) | Ý nghĩa đơn giản | Gần với tên cũ |
|---|---|---|
| **Orchestrate** | Điều phối chiến lược, quy tắc, dữ liệu, rủi ro, hợp đồng, nhân lực | Enable (mở rộng) |
| **Plan** | Cân đối cung-cầu | Plan |
| **Order** | Nhận, cấu hình và quản lý đơn hàng của khách | Một phần của Deliver |
| **Source** | Tìm nguồn, mua | Source |
| **Transform** | Sản xuất, sửa chữa, chế biến | Make |
| **Fulfill** | Lấy hàng, đóng gói, vận chuyển, giao | Phần còn lại của Deliver |
| **Return** | Trả hàng, thu hồi, tái chế | Return |

Thay đổi đáng chú ý: tách **Order** (mặt thương mại, khách) khỏi **Fulfill** (mặt vật lý), và đặt **Orchestrate** làm lớp điều phối. SCOR DS cũng mô tả các quy trình dạng mạng liên kết thay vì một đường thẳng.

```
                    ┌──────────── ORCHESTRATE ────────────┐
                    │ chiến lược · dữ liệu · rủi ro · HĐ  │
                    └──────────────────┬──────────────────┘
                                       │
NCC ──► SOURCE ──► TRANSFORM ──► FULFILL ──► KHÁCH
                        ▲             ▲          │
                        └─── PLAN ────┴── ORDER ◄┘
                    RETURN ◄──────────────────── (hàng trả)
```

#### 2.1.3. Tám thuộc tính hiệu quả

| Mã | Thuộc tính | Câu hỏi trả lời | Ví dụ chỉ số cấp 1 |
|---|---|---|---|
| RL | Reliability (độ tin cậy) | Có giao đúng như hứa? | RL.1.1 Perfect Order Fulfillment |
| RS | Responsiveness (tốc độ đáp ứng) | Nhanh cỡ nào? | RS.1.1 Order Fulfillment Cycle Time |
| AG | Agility (linh hoạt) | Ứng phó thay đổi ra sao? | Supply chain agility |
| CO | Cost (chi phí) | Tốn bao nhiêu? | CO.1.1 Total supply chain management cost |
| PR | Profit (lợi nhuận) | Có tạo lãi? | EBIT theo % doanh thu |
| AM | Asset management (tài sản) | Vốn bị chôn bao lâu? | AM.1.1 Cash-to-Cash Cycle Time; ROFA |
| EV | Environmental (môi trường) | Tác động vật liệu, nước, năng lượng? | Xem [`08-sustainable-supply-chain.md`](./08-sustainable-supply-chain.md) |
| SC | Social (xã hội) | Lao động, đa dạng, đào tạo? | Chỉ số xã hội |

Mã và tên lấy từ tài liệu ASCM và tài liệu tổng hợp thứ cấp; khi cần dùng chính xác trong hợp đồng/báo cáo, đối chiếu bản gốc.

#### 2.1.4. Chỉ số phân cấp: từ triệu chứng đến nguyên nhân

Chỉ số cấp 1 nói *có vấn đề*; cấp 2 và 3 nói *ở đâu*. Ví dụ:

```
Cấp 1: Perfect Order 80%
   ├─ Cấp 2: giao đủ? đúng hạn? đúng tình trạng? đúng chứng từ?
   │       └─ Cấp 3 (khi "đủ" thấp): thiếu do dự báo / tồn kho ảo /
   │          nhặt sai / NCC trễ / hệ thống giữ hàng sai
```

**Giới hạn của SCOR**: là khung mô tả và đo, không tự nói chiến lược nào đúng; áp dụng đầy đủ tốn công dữ liệu; so sánh benchmark chỉ có nghĩa khi định nghĩa trùng nhau và doanh nghiệp cùng mô hình. SME nên mượn **ngôn ngữ và 5-8 chỉ số**, không triển khai cả bộ.

### 2.2. OTIF (On-Time In-Full)

#### 2.2.1. Ý nghĩa và các bẫy định nghĩa

OTIF đo tỷ lệ đơn (hoặc dòng, hoặc thùng) **vừa đúng hạn vừa đủ số lượng**. Nó xuất phát từ góc nhìn của khách: giao đủ nhưng trễ, hay đúng ngày mà thiếu, đều làm khách chịu thiệt.

Trước khi đo, phải viết ra 6 lựa chọn (nếu không, hai bộ phận sẽ ra hai con số khác nhau từ cùng dữ liệu):

| Lựa chọn | Phương án | Gợi ý |
|---|---|---|
| Đơn vị đếm | đơn / dòng hàng / thùng / đơn vị | Đơn: khắt khe nhất, sát trải nghiệm khách |
| "Đúng hạn" so với gì | ngày khách yêu cầu / ngày ta hứa | So với **ngày khách yêu cầu**, ghi thêm ngày hứa |
| Cửa sổ giao | ±0 ngày, -1/+0... | Giao sớm cũng có thể là lỗi (kho khách không nhận) |
| "Đủ" | 100% hay ≥95% | Nên 100% ở mức đơn; theo dõi fill rate riêng |
| Nơi ghi nhận thời điểm | rời kho / đến nơi / khách ký nhận | Khách ký nhận |
| Đơn khách tự đổi/hủy | loại hay giữ | Quy tắc rõ, ghi lý do |

#### 2.2.2. OTIF, fill rate và cycle service level KHÔNG giống nhau

Đây là nhầm lẫn rất phổ biến:

| Chỉ số | Đếm cái gì | Ví dụ |
|---|---|---|
| **Cycle service level** | % **chu kỳ bổ sung** không bị hết hàng | 20 chu kỳ, 4 chu kỳ hết → 80% |
| **Fill rate** | % **đơn vị** nhu cầu được đáp ứng ngay | thiếu 200 trên 10.000 → 98% |
| **OTIF** | % đơn/dòng **đủ và đúng hạn** | Phụ thuộc cả vận tải, không chỉ tồn kho |

Một công ty có thể đạt cycle service level 80% mà fill rate 98% (mỗi lần hết chỉ thiếu ít). Nói "mức phục vụ 98%" mà không nói loại nào là vô nghĩa. Công thức tồn kho an toàn theo từng loại: xem [`10-inventory-optimization.md`](./10-inventory-optimization.md).

#### 2.2.3. Tại sao nhà bán lẻ phạt OTIF

Nhà bán lẻ lớn muốn hàng đến đúng cửa sổ để kệ không trống và kho không tắc. Walmart là ví dụ công khai: áp dụng OTIF từ 2017; tháng 9/2020 nâng yêu cầu lên 98%; theo các tường thuật báo chí, từ đầu 2024 nới còn khoảng **90% đúng hạn và 95% đủ hàng** (có nguồn nêu mức "đủ hàng" khác theo ngành hàng), phạt **3% giá vốn** của số thùng không đạt. Ngưỡng thay đổi theo thời gian; nhà cung cấp phải đọc hướng dẫn hiện hành trên cổng nhà cung cấp.

Cách tính minh họa (giả định): 500 thùng không đạt × giá vốn 20 USD/thùng × 3% = **300 USD**. Số tiền nhỏ, nhưng mất khách hoặc mất vị trí kệ mới là chi phí thật.

### 2.3. Đơn hàng hoàn hảo (Perfect Order)

#### 2.3.1. Định nghĩa và logic

Đơn chỉ hoàn hảo khi **đồng thời** đúng hạn (OT), đủ (IF), không hỏng (ND) và đúng chứng từ (CD). Cách ước lượng hay gặp:

$$\text{POF}_{\text{ước lượng}} = p_{OT}\times p_{IF}\times p_{ND}\times p_{CD}$$

**Công thức nhân chỉ đúng khi 4 lỗi độc lập.** Thực tế lỗi thường dính nhau (kho thiếu hàng làm vừa thiếu vừa trễ). Phải **tính trên từng đơn**. Ví dụ giả định 400 đơn trong một tháng:

| Loại lỗi trên đơn | Số đơn |
|---|---|
| Chỉ trễ (OT) | 22 |
| Chỉ thiếu (IF) | 14 |
| Trễ + thiếu | 22 |
| Chỉ hỏng (ND) | 6 |
| Chỉ sai chứng từ (CD) | 6 |
| Trễ + sai chứng từ | 4 |
| Thiếu + hỏng | 2 |
| Thiếu + sai chứng từ | 2 |
| **Tổng đơn có lỗi** | **78** |

Từng chỉ số: OT = 1 - 48/400 = 88%; IF = 1 - 40/400 = 90%; ND = 98%; CD = 97%.

- Ước lượng nhân: $0{,}88\times0{,}90\times0{,}98\times0{,}97 = 75{,}3\%$
- Đo trên từng đơn: $1-78/400 = 80{,}5\%$
- OTIF (không lỗi OT lẫn IF): $1-66/400 = 83{,}5\%$

Lệch 5 điểm phần trăm, đủ làm lệch cả ưu tiên cải tiến. Lỗi trùng nhau cũng gợi ý một nguyên nhân gốc chung (ở đây: trễ và thiếu đi cùng 22 đơn).

#### 2.3.2. Mã Python (đã chạy) - đo từ bảng đơn hàng

```python
# Gia dinh minh hoa: so don theo to hop loi (400 don)
combos = {'OT':22,'IF':14,'OT+IF':22,'ND':6,'CD':6,
          'OT+CD':4,'IF+ND':2,'IF+CD':2}
N = 400
fails = {k: sum(v for c, v in combos.items() if k in c.split('+'))
         for k in ['OT','IF','ND','CD']}
bad = sum(combos.values())
prod = 1
for v in fails.values():
    prod *= 1 - v / N
otif_bad = sum(v for c, v in combos.items() if {'OT','IF'} & set(c.split('+')))
print(fails)          # {'OT': 48, 'IF': 40, 'ND': 8, 'CD': 12}
print(1 - bad / N)    # 0.805  (do tren tung don)
print(round(prod, 4)) # 0.7529 (uoc luong nhan)
print(1 - otif_bad/N) # 0.835  (OTIF)
```

### 2.4. Chu kỳ tiền (Cash-to-Cash Cycle Time, CCC)

$$\text{CCC}=\text{DIO}+\text{DSO}-\text{DPO}$$

$$\text{DIO}=\frac{\text{Tồn kho bình quân}}{\text{Giá vốn}}\times365,\quad \text{DSO}=\frac{\text{Phải thu bình quân}}{\text{Doanh thu}}\times365,\quad \text{DPO}=\frac{\text{Phải trả bình quân}}{\text{Giá vốn}}\times365$$

**Tại sao cộng trừ như vậy?** Đồng tiền rời túi khi mua hàng, nằm trong kho (DIO), rồi nằm ở khách chưa trả (DSO); phần nhà cung cấp cho nợ (DPO) là tiền của người khác tài trợ cho bạn. CCC âm nghĩa là khách trả bạn trước khi bạn phải trả nhà cung cấp.

**Lưu ý**: (1) DPO đúng nhất nên so với **giá trị mua hàng**; dùng giá vốn là xấp xỉ. (2) Dùng số bình quân, không chỉ cuối kỳ (cuối năm có thể "làm đẹp"). (3) Kéo dài DPO bằng cách ép nhà cung cấp nhỏ có thể làm họ kiệt vốn, giá tăng hoặc gián đoạn; xem [`05-supplier-relationship-management.md`](./05-supplier-relationship-management.md). Chi tiết quản trị vốn lưu động: [`06-working-capital-management.md`](../3-financial-management/06-working-capital-management.md).

### 2.5. Cost-to-serve (chi phí phục vụ khách hàng)

#### 2.5.1. Tại sao biên lợi nhuận gộp chưa đủ

Biên gộp chỉ trừ giá vốn. Hai khách mua cùng doanh thu có thể khác hẳn: khách A đặt ít đơn lớn, trả nhanh; khách B đặt hàng trăm đơn lẻ, giao nhiều điểm, trả hàng nhiều, nợ 60 ngày. Cost-to-serve phân bổ chi phí theo **hoạt động gây ra chi phí** (đơn, dòng, chuyến giao, đơn trả, ngày nợ, phí sàn).

```
Lãi sau phục vụ = Doanh thu - Giá vốn - Σ (số lần hoạt động × đơn giá hoạt động)
                  - chi phí vốn công nợ - phí kênh
```

#### 2.5.2. Ví dụ một tháng (giả định minh họa; doanh thu và chi phí tính bằng triệu đồng)

Đơn giá: xử lý đơn 80 nghìn đồng/đơn; nhặt 4 nghìn/dòng; giao siêu thị 900 nghìn/chuyến, đại lý 450 nghìn/chuyến, giao lẻ 35 nghìn/đơn; trả hàng 600 nghìn/lần (lẻ 90 nghìn); vốn công nợ 1%/30 ngày; phí kênh siêu thị 5%, sàn/online 8%.

| Chỉ tiêu | Siêu thị (MT) | Đại lý (GT) | Online/lẻ |
|---|---|---|---|
| Doanh thu | 1.800 | 1.700 | 500 |
| Biên gộp (%) | 28 | 22 | 35 |
| Lãi gộp | 504,0 | 374,0 | 175,0 |
| Số đơn / dòng / chuyến | 120 / 1.800 / 120 | 240 / 1.920 / 200 | 1.500 / 2.400 / 1.500 |
| Số lần trả; ngày nợ | 30; 60 | 8; 30 | 90; 7 |
| Xử lý đơn | 9,6 | 19,2 | 120,0 |
| Nhặt hàng | 7,2 | 7,7 | 9,6 |
| Giao hàng | 108,0 | 90,0 | 52,5 |
| Trả hàng | 18,0 | 4,8 | 8,1 |
| Vốn công nợ | 36,0 | 17,0 | 1,2 |
| Phí kênh | 90,0 | 0 | 40,0 |
| **Tổng chi phí phục vụ** | **268,8** | **138,7** | **231,4** |
| **Lãi sau phục vụ** | **235,2 (13,1%)** | **235,3 (13,8%)** | **-56,4 (-11,3%)** |

(Số nhặt hàng đại lý là 7,68 làm tròn 7,7.)

Diễn giải: online có biên gộp **cao nhất** (35%) nhưng **lỗ** sau khi trừ chi phí phục vụ, chủ yếu do xử lý đơn thủ công (120 triệu). Nếu tự động hóa giảm chi phí đơn từ 80 xuống 20 nghìn đồng, chi phí giảm 90 triệu và kênh chuyển thành lãi 33,6 triệu. Hành động đúng là sửa quy trình (hoặc đặt đơn tối thiểu, thu phí giao), không phải cắt kênh ngay.

**Giới hạn**: đơn giá hoạt động là ước lượng; nhiều chi phí cố định không biến mất khi bỏ khách. Dùng cost-to-serve để tìm câu hỏi, rồi kiểm tra chi phí **tránh được** trước khi quyết định. Kaplan và Anderson (2004) đề xuất biến thể ABC theo thời gian (time-driven ABC) để đơn giản hóa việc ước lượng.

### 2.6. Dashboard chuỗi cung ứng

#### 2.6.1. Nguyên tắc thiết kế

1. Mỗi chỉ số có **định nghĩa, công thức, nguồn dữ liệu, chủ sở hữu, tần suất, ngưỡng và hành động** khi vượt ngưỡng.
2. Nhiều nhất 6-8 chỉ số trên một trang.
3. Luôn hiển thị xu hướng 12-13 kỳ, không chỉ số tháng này.
4. Ghép đối trọng: OTIF đi cùng tồn kho (DIO) và chi phí giao trên đơn.
5. Lưu danh sách đơn lỗi kèm mã nguyên nhân để vẽ Pareto.

```
┌─ Khách hàng ───────┐  ┌─ Tiền ─────────────┐  ┌─ Chi phí ─────────┐
│ OTIF      83,5% ▼  │  │ CCC      94 ngày ▲ │  │ Giao/đơn       ▲  │
│ Perfect   80,5%    │  │ DIO      76 ngày   │  │ Cost-to-serve     │
└────────────────────┘  └────────────────────┘  └───────────────────┘
┌─ Kế hoạch (dẫn) ──────────────────────────────────────────────────┐
│ Sai lệch dự báo (WAPE, Bias) · Số SKU dưới điểm đặt hàng · NCC trễ│
└───────────────────────────────────────────────────────────────────┘
(Số trong sơ đồ: giả định minh họa, khớp mục III.4)
```

#### 2.6.2. Độ chính xác dự báo trong dashboard

$$\text{WAPE}=\frac{\sum|A_t-F_t|}{\sum A_t},\qquad \text{Bias}=\frac{\sum (F_t-A_t)}{\sum A_t}$$

WAPE nói sai bao nhiêu; Bias nói sai **một chiều** không (Bias dương: dự báo thừa kéo dài, thường do mục tiêu kinh doanh bị biến thành dự báo). Chi tiết: [`04-demand-planning-and-forecasting.md`](./04-demand-planning-and-forecasting.md).

#### 2.6.3. Thời gian chu kỳ đơn hàng: đừng chỉ xem trung bình

Order Fulfillment Cycle Time (từ lúc khách đặt đến lúc khách nhận) có phân bố lệch: vài đơn rất chậm kéo trải nghiệm xuống nhưng trung bình vẫn đẹp. Ví dụ giả định 10 đơn (ngày): 2, 2, 2, 3, 3, 3, 3, 4, 9, 14. Trung bình **4,5 ngày**, trung vị **3 ngày**, nhưng 2/10 đơn mất từ 9 ngày trở lên. Vì vậy nên báo cáo trung vị cùng phân vị 90% (hoặc % đơn đúng cam kết), và tách thời gian theo chặng (nhận đơn, chờ hàng, nhặt, vận chuyển) để biết chặng nào gây đuôi dài.

#### 2.6.4. Từ chỉ số đến hành động: mã nguyên nhân và Pareto

Gắn cho mỗi đơn lỗi **một mã nguyên nhân chính** (hết tồn, tồn ảo, nhặt sai, trễ sản xuất, hãng vận chuyển, địa chỉ sai, lỗi hóa đơn). Xếp giảm dần theo số đơn và xử lý 1-2 nguyên nhân đầu trước. Danh sách mã nên ngắn (dưới 10) và có "khác"; nếu "khác" vượt 15% thì định nghĩa lại mã. Người ghi mã không nên là người bị đánh giá theo chính mã đó, để giảm động cơ đổ lỗi sang chỗ khác.

### 2.7. Quy trình S&OP / IBP hàng tháng

#### 2.7.1. Tại sao cần một nhịp tháng và một con số

Không có S&OP, mỗi phòng ban có một kế hoạch: Kinh doanh muốn nhiều hàng, Sản xuất muốn lô dài, Tài chính muốn tồn kho thấp. Mâu thuẫn chỉ lộ ra khi đã trễ: thiếu hàng, tăng ca gấp, gửi máy bay. S&OP **đưa đánh đổi lên bàn trước**, nhìn **3-18 tháng** (đủ xa để còn đổi năng lực), ở mức **nhóm sản phẩm** (không phải từng SKU), do người đủ quyền quyết.

| Khái niệm | Trọng tâm |
|---|---|
| S&OP | Cân cung-cầu |
| IBP | S&OP cộng thêm danh mục sản phẩm, tài chính và chiến lược, dùng chung số tiền (doanh thu, biên, dòng tiền) |
| S&OE (Sales and Operations Execution) | Điều chỉnh ngắn hạn theo tuần/ngày |

IBP thực chất là S&OP làm trưởng thành hơn; tên gọi khác nhau giữa các nhà tư vấn. SME cứ gọi S&OP, chỉ cần đưa **tiền** vào từ đầu.

#### 2.7.2. Năm bước trong tháng

```
Ngày 1-5    ① RÀ SOÁT DANH MỤC     SP mới, SP ngừng, khuyến mãi
Ngày 4-10   ② RÀ SOÁT NHU CẦU      dự báo "không ràng buộc" (unconstrained)
Ngày 10-16  ③ RÀ SOÁT CUNG ỨNG     năng lực, vật tư, NCC, gap và phương án
Ngày 17-20  ④ TIỀN S&OP            phương án + tác động doanh thu/biên/tiền
Ngày 22-25  ⑤ S&OP ĐIỀU HÀNH       lãnh đạo chọn, phê duyệt, giao việc
                                    ▲__________________________________│
```

| Bước | Ai chủ trì | Đầu vào | Đầu ra bắt buộc |
|---|---|---|---|
| 1 | Sản phẩm/Marketing | Vòng đời SKU | Danh sách vào/ra, lịch khuyến mãi |
| 2 | Kinh doanh + Planner | Lịch sử bán, đơn hàng, thị trường | Dự báo đồng thuận + giả định + rủi ro |
| 3 | Sản xuất + Mua + Kho | Dự báo, năng lực, tồn | Kế hoạch cung; gap; phương án |
| 4 | Planner + Tài chính | Bước 2 và 3 | 2-3 kịch bản có số tiền, khuyến nghị |
| 5 | Giám đốc | Hồ sơ bước 4 | Quyết định, người chịu trách nhiệm, hạn |

Quy tắc vàng: **dự báo nhu cầu không bị bóp theo năng lực** ở bước 2 (nếu không, bạn không bao giờ biết mình đang mất bao nhiêu nhu cầu); ràng buộc xử lý ở bước 3-4.

#### 2.7.3. Chương trình họp điều hành 90 phút

1. 10 phút: việc tồn từ kỳ trước đã làm chưa.
2. 15 phút: KPI (OTIF, CCC, Bias), chỉ nói về ngoại lệ.
3. 40 phút: **quyết định** (mỗi mục có 2-3 phương án và số tiền).
4. 15 phút: rủi ro 3-6 tháng ([`11-supply-chain-risk-and-resilience.md`](./11-supply-chain-risk-and-resilience.md)).
5. 10 phút: chốt người, hạn, con số công bố cho cả công ty.

#### 2.7.4. Ví dụ so sánh phương án năng lực (giả định minh họa)

Nhà máy năng lực thường 10.000 thùng/tháng, tăng ca thêm tối đa 1.500 (phụ trội 25.000 đồng/thùng). Giữ tồn một thùng tốn 6.000 đồng/tháng; mất một thùng bán mất biên 90.000 đồng. Tồn đầu kỳ 1.000 thùng. Nhu cầu tháng 10 đến tháng 3 (cao điểm Tết): 9.000; 9.500; 10.500; 12.500; 13.000; 7.000 (tổng 61.500).

| Phương án | Sản xuất | Tăng ca | Giữ tồn | Mất doanh số | Tổng chi phí liên quan |
|---|---|---|---|---|---|
| A: bám cầu, không tăng ca | tối đa 10.000, không vượt cầu | 0 | 15,0 tr | 450,0 tr (5.000 thùng) | **465,0 tr** |
| B: tăng ca tháng cao điểm | 9.000; 9.500; 10.500; 11.500; 11.500; 7.000 | 87,5 tr | 18,0 tr | 135,0 tr (1.500 thùng) | **240,5 tr** |
| C: xây tồn trước + tăng ca | 10.000; 10.000; 11.500; 11.500; 11.500; 7.000 | 112,5 tr | 75,0 tr | 0 | **187,5 tr** |

Tồn cuối kỳ của C: 2.000; 2.500; 3.500; 2.500; 1.000; 1.000 thùng. C thắng trong giả định này (C còn dư 1.000 thùng cuối tháng 3, A và B không dư; nếu tháng 3 chỉ sản xuất 6.000 thùng thì chi phí C còn 181,5 triệu), nhưng phải hỏi thêm: nếu dự báo Tết quá cao 15% thì tồn dư có hạn dùng không? Tiền mua vật tư sớm lấy đâu ra? Kho đủ chỗ không? Vì vậy bước 4 trình **kèm kịch bản cầu thấp/cao**.

```python
# Gia dinh minh hoa
dem = [9000, 9500, 10500, 12500, 13000, 7000]
REG, OTC, HOLD, LOST = 10000, 25000, 6000, 90000
def run(prod):
    inv, o, h, L = 1000, 0, 0, 0
    for d, p in zip(dem, prod):
        o += max(0, p - REG) * OTC
        avail = inv + p
        sold = min(d, avail)
        L += (d - sold) * LOST
        inv = avail - sold
        h += inv * HOLD
    return o/1e6, h/1e6, L/1e6, (o+h+L)/1e6
print(run([min(d, REG) for d in dem]))                  # (0, 15, 450, 465)
print(run([9000, 9500, 10500, 11500, 11500, 7000]))     # (87.5, 18, 135, 240.5)
print(run([10000, 10000, 11500, 11500, 11500, 7000]))   # (112.5, 75, 0, 187.5)
```

#### 2.7.5. Mức trưởng thành và vì sao S&OP thường chết

| Mức | Dấu hiệu |
|---|---|
| 1. Phản ứng | Mỗi phòng một số, họp khi cháy |
| 2. Họp cân cung-cầu | Có lịch, nhưng chủ yếu báo cáo quá khứ |
| 3. S&OP thật | Một dự báo, có phương án, có quyết định |
| 4. IBP | Kế hoạch bằng tiền, gắn ngân sách và chiến lược |

Nguyên nhân thất bại hay gặp: lãnh đạo không dự; họp thành đọc báo cáo; dữ liệu cãi nhau; thưởng phạt trái chiều (sales thưởng theo doanh số, không ai chịu tồn kho); đầu tư phần mềm trước khi có quy trình.

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Dell - chu kỳ tiền âm (năm tài chính 1999-2001)

#### Bối cảnh

Dell bán máy tính trực tiếp theo đơn đặt hàng (build-to-order), khách thanh toán sớm (nhiều qua thẻ), linh kiện được giữ rất ít. Đây là một mô hình vận hành mà hiệu quả thể hiện rõ qua chỉ số chu kỳ tiền, công bố trong báo cáo 10-K nộp SEC.

#### Số liệu công bố (10-K năm tài chính 2001)

| Năm tài chính | FY1999 | FY2000 | FY2001 |
|---|---|---|---|
| DSO (ngày) | 36 | 34 | 32 |
| Ngày tồn kho | 6 | 6 | 5 |
| DPO (ngày) | 54 | 58 | 58 |
| CCC (ngày) | -12 | -18 | -21 |
| Doanh thu thuần (triệu USD) | 18.243 | 25.265 | 31.888 |
| Biên lợi nhuận hoạt động | 11,2% | 9,0% | 8,4% |

#### Phân tích từng bước

1. Kiểm tra số học: FY1999 = 36 + 6 - 54 = -12; FY2000 = 34 + 6 - 58 = -18; FY2001 = 32 + 5 - 58 = -21.
2. DIO 5-6 ngày: linh kiện vào rồi ra gần như ngay. Công nghệ PC mất giá nhanh nên tồn kho thấp còn giảm rủi ro giảm giá.
3. DPO 58 ngày lớn hơn DSO + DIO: nhà cung cấp tài trợ vốn lưu động cho tăng trưởng.
4. Doanh thu tăng mạnh mà không cần thêm vốn lưu động tương ứng.

#### Diễn giải kinh doanh

CCC âm không phải chỉ là "đàm phán cứng với nhà cung cấp": nó đến từ cả mô hình bán (đơn trước, thu trước), thiết kế sản phẩm cấu hình và nhà cung cấp đặt gần nhà máy (thường được mô tả trong tài liệu học thuật; chi tiết nên đọc nguồn gốc). Đồng thời, biên lợi nhuận hoạt động **giảm** qua ba năm: chỉ số chu kỳ tiền đẹp không bảo đảm biên lợi nhuận đẹp.

#### Bài học và hành động

- Đo CCC cùng lúc với biên lợi nhuận; đừng xem một mình.
- Hỏi: khách của mình có thể đặt cọc/trả trước không? SKU nào đặt theo đơn được?
- Đừng sao chép DPO dài nếu bạn không có sức mua hay không làm nhà cung cấp được lợi gì.
- Lợi thế mô hình có thời hạn: khi thị trường chuyển sang bán lẻ và máy tính xách tay, mô hình này bị thách thức; đánh giá lại định kỳ.

### 3.2. Case study thất bại: Nike 2000-2001 - hệ thống hoạch định nhu cầu mới gây thừa và thiếu cùng lúc

#### Bối cảnh

Nike triển khai hệ thống hoạch định cung - cầu mới (có mô-đun dự báo của hãng i2) như một phần của chương trình tái cấu trúc hệ thống lớn (được tường thuật khoảng 400 triệu USD, con số không thống nhất giữa các nguồn).

#### Số liệu công bố

| Chỉ tiêu | Giá trị |
|---|---|
| Dự báo lãi mỗi cổ phiếu quý 3 FY2001 (đã công bố trước) | 0,50-0,55 USD |
| Sau cảnh báo tháng 2/2001 | 0,34-0,38 USD |
| Thực tế | 0,35 USD (cùng kỳ năm trước 0,52) |
| Doanh thu quý | khoảng 2,2 tỷ USD, đi ngang |
| Doanh thu mất theo báo chí dẫn phía Nike | khoảng 80-100 triệu USD |

Nike công khai cho biết các trục trặc khi triển khai hệ thống và quy trình hoạch định mới dẫn đến **thiếu hàng ở một số mẫu, thừa ở mẫu khác và giao muộn**; i2 không đồng ý rằng phần mềm là nguyên nhân và nêu vấn đề tích hợp, triển khai.

#### Phân tích từng bước (diễn giải theo khung của bài; nội bộ không công khai đầy đủ)

1. So với khoảng dự báo giữa (0,525), lãi thực tế 0,35 thấp hơn khoảng 33%; so với cùng kỳ giảm 33% (0,35/0,52 - 1).
2. Triệu chứng "vừa thừa vừa thiếu" là dấu hiệu kế hoạch ở mức SKU sai, không phải tổng cầu sai: đo ở mức tổng sẽ không phát hiện được.
3. Hệ thống đưa vào cùng lúc khi đang nhập dữ liệu cho dòng sản phẩm mới (theo tường thuật, việc chuyển đổi chưa xong).
4. Nếu có bước đối chiếu người-máy (đồng thuận dự báo), ngưỡng cảnh báo cho dự báo SKU lệch bất thường và chạy song song với quy trình cũ, sai lệch có thể được phát hiện trước khi đặt nhà máy. Đây là suy luận, không phải sự kiện đã xác nhận.

#### Diễn giải kinh doanh

Quy trình và dữ liệu quyết định hơn phần mềm. S&OP là nơi con người thách thức con số của hệ thống trước khi nó thành đơn đặt hàng nhiều tháng.

#### Bài học và hành động

- Chạy song song hệ thống cũ/mới ít nhất một chu kỳ, so WAPE và Bias theo SKU.
- Không chuyển đổi đúng mùa cao điểm.
- Đặt ngưỡng ngoại lệ (ví dụ dự báo lệch >30% so với lịch sử phải có người duyệt).
- Đo cả mức tổng và SKU.

### 3.3. Case Việt Nam công khai: Thế Giới Di Động (MWG) 2023 - giảm tồn kho, nhưng chỉ số tồn kho không nói hết câu chuyện

#### Bối cảnh

Năm 2023 ngành bán lẻ điện máy - điện thoại khó khăn; MWG (công ty niêm yết) đẩy mạnh cạnh tranh giá và giảm tồn kho. (Góc độ bán lẻ đa kênh, hàng tươi đã phân tích ở [`03-supply-chain-management.md`](../6-operations-management/03-supply-chain-management.md).)

#### Số liệu (từ báo chí và báo cáo công ty chứng khoán dẫn BCTC; cần đối chiếu BCTC kiểm toán)

| Chỉ tiêu (tỷ đồng) | 2022 | 2023 |
|---|---|---|
| Doanh thu thuần | 133.405 | 118.280 |
| Lợi nhuận gộp | 30.782 | 22.521 |
| Giá vốn (= doanh thu - lãi gộp) | 102.623 | 95.759 |
| Biên gộp | 23,1% | 19,0% |
| Hàng tồn kho cuối năm | khoảng 25.675 (suy ra) | 21.824 |

Tồn cuối 2022 ở đây suy ngược từ thông tin "giảm 15%": $21.824/0{,}85$. Có nguồn khác ước tính mức giảm 18%, nên chỉ xem là gần đúng.

#### Phân tích từng bước

1. Ngày tồn kho tính trên **số cuối năm** (thiếu số bình quân trong nguồn đã tra): 2022 = 25.675/102.623×365 ≈ **91 ngày**; 2023 = 21.824/95.759×365 ≈ **83 ngày**.
2. Nếu dùng bình quân hai đầu năm cho 2023: (25.675+21.824)/2 / 95.759×365 ≈ **90,5 ngày**. Cùng một năm, hai cách tính cho hai con số khác nhau (83 và 90,5 ngày). Không được so 90,5 ngày (bình quân) với 91 ngày (cuối kỳ 2022) để kết luận "không đổi": chỉ so hai số tính cùng một cách.
3. Tồn kho giảm khoảng 3.850 tỷ đồng, giải phóng tiền mặt tương ứng (chưa xét công nợ phải trả thay đổi).
4. Đồng thời biên gộp giảm khoảng 4,1 điểm phần trăm và lãi sau thuế cả năm chỉ khoảng 168 tỷ đồng theo báo chí.

#### Diễn giải kinh doanh

Giảm tồn kho trong một năm xả hàng, cạnh tranh giá có thể đi cùng biên lợi nhuận thấp. Không thể kết luận từ các số công khai này rằng quản lý chuỗi "tốt hơn" hay "kém đi"; cần số bình quân, phải trả người bán (không tra được trong lần này) và cơ cấu ngành hàng.

#### Bài học và hành động

- Ghi rõ công thức (cuối kỳ hay bình quân) trước khi so sánh.
- Đi kèm DIO với biên gộp và doanh thu mất do hết hàng.
- Phân tích theo nhóm hàng: điện thoại và hàng tươi có vòng quay hoàn toàn khác nhau.

### 3.4. Case study SME Việt Nam: Công ty sốt gia vị "An Phúc" (Bình Dương) xây S&OP và bộ đo lường *(giả định minh họa)*

#### Bối cảnh

An Phúc (tên hư cấu) sản xuất sốt gia vị, doanh thu 48 tỷ đồng/năm, giá vốn 36 tỷ, khoảng 60 nhân viên, bán qua siêu thị, đại lý và online. Cuối năm 2026, siêu thị phàn nàn giao thiếu trước Tết, kế toán báo thiếu tiền mặt. Không có S&OP: kinh doanh gửi "kế hoạch" qua tin nhắn.

#### Bước 1 - Lập đường cơ sở (baseline)

Từ 400 đơn của một tháng (mục 2.3): OTIF 83,5%, perfect order 80,5%. Tính CCC:

| Khoản (bình quân) | Giá trị | Ngày |
|---|---|---|
| Tồn kho 7,5 tỷ / giá vốn 36 tỷ | | DIO = 76,0 |
| Phải thu 6,4 tỷ / doanh thu 48 tỷ | | DSO = 48,7 |
| Phải trả 3,0 tỷ / giá vốn 36 tỷ | | DPO = 30,4 |
| **CCC** | 76,0 + 48,7 - 30,4 | **94,3 ngày** |

Cost-to-serve (mục 2.5.2) cho thấy kênh online lỗ 56,4 triệu/tháng.

#### Bước 2 - Chẩn đoán

- 66 đơn lỗi OTIF; 22 đơn vừa trễ vừa thiếu → nghi thiếu tồn kho thành phẩm ở SKU bán chạy, không phải lỗi vận tải riêng lẻ. Cần mã nguyên nhân để xác nhận trong 4 tuần.
- DIO 76 ngày mà vẫn thiếu hàng → **tồn sai thứ**, không phải tồn thiếu (dấu hiệu cần ABC-XYZ, xem [`10-inventory-optimization.md`](./10-inventory-optimization.md)).

#### Bước 3 - Thiết lập S&OP tinh gọn

| Tuần | Hoạt động | Thời lượng |
|---|---|---|
| 1 | Sales gửi dự báo theo 3 nhóm sản phẩm, có lý do | 60 phút |
| 2 | Sản xuất + mua hàng đánh giá năng lực, vật tư | 60 phút |
| 3 | Kế toán tính tiền cho các phương án | 45 phút |
| 4 | Giám đốc chốt kế hoạch 6 tháng | 60 phút |

Phương án mùa Tết chọn theo mục 2.7.4: xây tồn trước kết hợp tăng ca (187,5 triệu chi phí liên quan, so với 465 triệu nếu không làm gì). Điều kiện kèm: chỉ xây tồn cho SKU hạn dài; chốt lại kế hoạch mỗi 2 tuần.

#### Bước 4 - Mục tiêu 6 tháng và tiền giải phóng

Mục tiêu (kịch bản, không phải kết quả đã đạt): tồn kho 6,0 tỷ, phải thu 5,6 tỷ, phải trả 3,4 tỷ.

| Chỉ số | Hiện tại | Mục tiêu |
|---|---|---|
| DIO / DSO / DPO (ngày) | 76,0 / 48,7 / 30,4 | 60,8 / 42,6 / 34,5 |
| CCC (ngày) | 94,3 | 68,9 |
| OTIF | 83,5% | 93% |

Tiền giải phóng = (7,5-6,0) + (6,4-5,6) + (3,4-3,0) = **2,7 tỷ đồng**. Nếu chi phí vốn 10%/năm, tiết kiệm khoảng **270 triệu/năm** (chưa trừ chi phí triển khai và rủi ro thiếu hàng).

#### Bước 5 - Xử lý kênh online

Tích hợp nhận đơn (giảm chi phí đơn từ 80 xuống 20 nghìn đồng) đưa kênh từ -56,4 lên +33,6 triệu/tháng trong giả định; thử 2 tháng rồi đo lại, nếu không đạt thì đặt đơn tối thiểu hoặc thu phí giao.

#### Diễn giải và bài học

- Số đo đầu tiên phải đến từ **dữ liệu đơn hàng thật**, không từ cảm giác.
- Lãnh đạo dự họp là điều kiện; không cần phần mềm mới.
- Mục tiêu OTIF 93% phải ghi giả thuyết nguyên nhân; nếu sau 3 tháng không đổi, giả thuyết sai.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

| Giai đoạn | Việc làm | Sản phẩm |
|---|---|---|
| Ngày 1-15 | Viết định nghĩa OTIF, perfect order, tồn kho; chọn 6 chỉ số | Từ điển chỉ số 1 trang |
| Ngày 16-45 | Gắn mã nguyên nhân cho đơn lỗi; tính CCC 12 tháng | Baseline + Pareto |
| Ngày 30-60 | Họp S&OP thử 2 vòng ở 3-5 nhóm sản phẩm | Kế hoạch 6 tháng |
| Ngày 60-90 | Cost-to-serve cho top 10 khách/kênh; điều chỉnh giá, đơn tối thiểu | Quyết định cụ thể |

### 4.2. Bộ 6 chỉ số khởi đầu

| Chỉ số | Tần suất | Chủ sở hữu | Hành động khi xấu |
|---|---|---|---|
| OTIF | Tuần | Trưởng kho/giao | Pareto nguyên nhân |
| Perfect order | Tháng | Vận hành | Xử lý lỗi trùng nhau |
| WAPE + Bias | Tháng | Planner/Sales | Sửa giả định |
| DIO theo nhóm | Tháng | Mua hàng | Xả/ngừng đặt SKU chậm |
| CCC | Tháng | Kế toán | Rà công nợ, điều khoản |
| Chi phí giao/đơn | Tháng | Logistics | Gộp tuyến, đổi hãng |

### 4.3. Sai lầm phổ biến

- Nhân 4 tỷ lệ rồi gọi là perfect order.
- Tự đổi ngày hứa giao để OTIF đẹp.
- Gọi cycle service level là fill rate.
- Dashboard 40 chỉ số, không ai hành động.
- Mua phần mềm IBP khi chưa có dữ liệu tồn kho chính xác.
- Dùng số cuối kỳ (dễ bị "làm đẹp") để đánh giá CCC.
- Ép nhà cung cấp nhỏ nhận trả chậm mà không tính rủi ro.

### 4.4. Gắn thưởng phạt mà không bóp méo dữ liệu

- Đo ít nhất một quý trước khi gắn lương.
- Thưởng theo **bộ đôi đối trọng** (ví dụ OTIF và DIO) thay vì một số.
- Chỉ số chung cho Sales, Vận hành, Tài chính ở cấp S&OP, để không ai thắng nhờ người khác thua.

---

## V. Tools & Templates

### 5.1. Công cụ theo quy mô

| Mức | Công cụ | Ghi chú |
|---|---|---|
| Bắt đầu | Google Sheets / Excel | Đủ cho 6 chỉ số và S&OP nhóm sản phẩm |
| Phân tích | Power BI hoặc Looker Studio | Tự động hóa dashboard; xem [`09-kpi-dashboard-design.md`](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md) |
| Vận hành | ERP/POS có phân hệ kho, đơn hàng | Nguồn dữ liệu gốc; chất lượng quyết định mọi thứ |
| Chuyên dụng | Phần mềm hoạch định (IBP/APS) | Chỉ khi quy trình chạy ổn 6 tháng |

Giá phần mềm thay đổi thường xuyên nên bài này không nêu con số; xem báo giá hiện hành của nhà cung cấp.

### 5.2. Mẫu từ điển chỉ số

```
Tên: OTIF (đơn)
Công thức: đơn đủ 100% và đến đúng cửa sổ / tổng đơn đến hạn
Cửa sổ: ngày khách yêu cầu, -1/+0 ngày
Thời điểm ghi: khách ký nhận
Loại trừ: đơn khách hủy trước khi xuất kho (ghi log)
Nguồn: bảng đơn hàng + phiếu giao | Chủ: trưởng kho | Tuần
Ngưỡng: <90% → lập Pareto trong 48 giờ
```

### 5.3. Mẫu hồ sơ S&OP (mỗi nhóm sản phẩm, 1 trang)

| Tháng | T+1 | T+2 | T+3 | ... | T+6 |
|---|---|---|---|---|---|
| Nhu cầu dự báo (không ràng buộc) | | | | | |
| Năng lực thường / tối đa | | | | | |
| Sản xuất/mua kế hoạch | | | | | |
| Tồn cuối kỳ | | | | | |
| Gap (thiếu) | | | | | |
| Doanh thu, biên, tiền bị chôn | | | | | |
| Giả định chính và rủi ro | | | | | |

Công thức tồn cuối kỳ: `Tồn cuối = Tồn đầu + Sản xuất/mua - Lượng bán`.

### 5.4. Công thức Excel/Sheets

- OTIF: `=COUNTIFS(Đúng_hạn,1,Đủ,1)/COUNTA(Mã_đơn)`
- CCC: `=AVERAGE(TonKho)/GiaVon*365 + AVERAGE(PhaiThu)/DoanhThu*365 - AVERAGE(PhaiTra)/GiaVon*365`
- WAPE: `=SUMPRODUCT(ABS(ThucTe-DuBao))/SUM(ThucTe)`
- Bias: `=(SUM(DuBao)-SUM(ThucTe))/SUM(ThucTe)`

---

## VI. Bài tập thực hành

**Bài 1.** 500 đơn: 40 đơn trễ, 35 đơn thiếu, trong đó 20 đơn vừa trễ vừa thiếu. Tính OTIF và so với ước lượng nhân.

**Bài 2.** Doanh thu 30 tỷ, giá vốn 21 tỷ, tồn kho 4,2 tỷ, phải thu 3,0 tỷ, phải trả 2,1 tỷ. Tính CCC. Giảm DIO 15 ngày giải phóng bao nhiêu tiền?

**Bài 3.** Khách X: doanh thu tháng 200 triệu, biên gộp 18%, 50 đơn (80 nghìn/đơn), 20 chuyến (900 nghìn/chuyến), 10 lần trả (600 nghìn), nợ 90 ngày (vốn 1%/30 ngày). Lãi sau phục vụ?

**Bài 4.** Trong 20 chu kỳ bổ sung có 4 chu kỳ hết hàng; nhu cầu 10.000 đơn vị, thiếu 200. Cycle service level và fill rate?

**Bài 5.** Ở họp S&OP, Sales đề nghị hạ dự báo xuống bằng năng lực nhà máy "cho thực tế". Bạn trả lời thế nào?

**Bài 6.** Kho đạt OTIF 99% sau khi thưởng theo OTIF, khách vẫn phàn nàn. Kiểm tra gì?

### Đáp án

**Bài 1.** Đơn lỗi = 40 + 35 - 20 = 55; OTIF = 1 - 55/500 = **89%**. Nhân: (1 - 40/500)×(1 - 35/500) = 0,92×0,93 = **85,6%**; thấp hơn vì lỗi trùng nhau.

**Bài 2.** DIO = 4,2/21×365 = 73 ngày; DSO = 3/30×365 = 36,5; DPO = 2,1/21×365 = 36,5. CCC = **73 ngày**. Giảm DIO 15 ngày giải phóng 21×15/365 ≈ **0,86 tỷ đồng**.

**Bài 3.** Lãi gộp 36 triệu. Chi phí: đơn 4 + giao 18 + trả 6 + vốn 200×90/30×1% = 6 → 34 triệu. Lãi sau phục vụ **2 triệu (1%)**: đàm phán gộp chuyến, rút hạn nợ trước khi giữ khách nguyên trạng.

**Bài 4.** Cycle service level = 16/20 = **80%**; fill rate = 1 - 200/10.000 = **98%**.

**Bài 5.** Giữ dự báo không ràng buộc; ghi phần vượt năng lực là "gap", rồi trình phương án (tăng ca, gia công, xây tồn, ưu tiên khách). Nếu bóp dự báo, doanh nghiệp không còn biết nhu cầu bị mất.

**Bài 6.** Ai đổi ngày hứa giao? Đo ở rời kho hay khách nhận? Đơn thiếu có bị tách/hủy khỏi mẫu số không? Có hỏng hàng/sai chứng từ (perfect order) không? Đối chiếu ngẫu nhiên 30 đơn với phiếu ký nhận.

---

## PHỤ LỤC: CHECKLIST ĐO LƯỜNG VÀ S&OP TỔNG HỢP

**Định nghĩa và dữ liệu**
- □ Mỗi chỉ số có định nghĩa viết, chủ sở hữu, nguồn, tần suất, ngưỡng, hành động
- □ OTIF đo theo ngày khách yêu cầu, tại điểm khách nhận
- □ Perfect order tính trên từng đơn, không nhân tỷ lệ
- □ Phân biệt cycle service level, fill rate, OTIF
- □ CCC dùng số bình quân; ghi rõ công thức
- □ Trích dẫn SCOR theo SCOR DS (7 quy trình), không dùng bản cũ mà không nói rõ

**Quyết định**
- □ Đơn lỗi có mã nguyên nhân, Pareto hàng tuần
- □ Cost-to-serve cho top khách/kênh; kiểm tra chi phí tránh được trước khi bỏ
- □ Chỉ số có đối trọng; không gắn thưởng ngay khi mới đo

**S&OP**
- □ Lịch tháng cố định; giám đốc dự họp điều hành
- □ Dự báo không ràng buộc; một con số sau cùng
- □ Nhìn 3-18 tháng theo nhóm sản phẩm
- □ Mỗi quyết định có 2-3 phương án bằng tiền, người chịu, hạn
- □ Rà soát WAPE và Bias; ghi giả định để kiểm tra lại

### Bảng công thức và khung tổng hợp

| Tên | Công thức / Khung |
|---|---|
| Perfect order (đúng) | 1 - số đơn có ≥1 lỗi / tổng đơn |
| Ước lượng nhân (chỉ khi độc lập) | $p_{OT}\,p_{IF}\,p_{ND}\,p_{CD}$ |
| OTIF | đơn đúng hạn **và** đủ / tổng đơn đến hạn |
| Cycle service level | 1 - chu kỳ hết hàng / tổng chu kỳ |
| Fill rate | 1 - lượng thiếu / lượng cầu |
| DIO; DSO; DPO | tồn/GV×365; phải thu/DT×365; phải trả/GV×365 |
| CCC | DIO + DSO - DPO |
| WAPE; Bias | $\sum\lvert A-F\rvert/\sum A$; $\sum(F-A)/\sum A$ |
| Cost-to-serve | Σ hoạt động × đơn giá + vốn công nợ + phí kênh |
| Tồn cuối kỳ | tồn đầu + sản xuất/mua - bán |
| S&OP | Danh mục → Nhu cầu → Cung → Tiền S&OP → Điều hành |
| SCOR DS | Orchestrate, Plan, Order, Source, Transform, Fulfill, Return; RL, RS, AG, CO, PR, AM, EV, SC |

---

*Tài liệu tham khảo: ASCM, SCOR Digital Standard phiên bản 14.0 (2025), scor.ascm.org (tra tháng 12/2026); Ling, R.C. & Goddard, W.E., Orchestrating Success (1988); Thomé, A.M.T. và cộng sự, "Sales and operations planning: a research synthesis", International Journal of Production Economics (2012); Braithwaite, A. & Samakh, E., "The cost-to-serve method", International Journal of Logistics Management (1998); Kaplan, R.S. & Anderson, S.R., "Time-driven activity-based costing", Harvard Business Review (2004); Kaplan & Norton, Balanced Scorecard (HBR 1992); Dell Computer Corporation, Form 10-K năm tài chính 2001 (SEC EDGAR); Computerworld, CIO, eWeek về Nike và i2 (2001-2004); SupplyChainBrain và TalkBusiness về OTIF của Walmart (2020, 2024); KBSV, Tạp chí Công Thương, Vietstock và báo chí về kết quả MWG 2022-2023. Số liệu đánh dấu "giả định minh họa" do tác giả tự thiết kế.*
