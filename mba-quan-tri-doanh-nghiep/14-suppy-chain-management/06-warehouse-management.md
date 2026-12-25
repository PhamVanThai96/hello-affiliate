# 06. Quản lý Kho (Warehouse Management) - Nhận, cất, nhặt, đóng, xuất đúng hàng, đúng lúc, ít đi bộ nhất

> **Mục tiêu**: Hiểu vì sao kho tạo ra chi phí và sai sót; biết thiết kế quy trình, bố trí vị trí hàng (slotting), chọn phương pháp nhặt hàng, đo năng suất và độ chính xác tồn kho, quyết định khi nào cần WMS, và vận hành kho an toàn.

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist Quản lý Kho tổng hợp

Liên quan: [Layout Strategy](../6-operations-management/08-layout-strategy.md) (bố trí mặt bằng nói chung), [Inventory Management](../6-operations-management/04-inventory-management.md) (EOQ, điểm đặt hàng), [Inventory Optimization](./10-inventory-optimization.md), [Logistics & Distribution](./03-logistics-and-distribution.md), [Last-mile Delivery](./07-last-mile-delivery.md), [Performance Measurement & S&OP](./12-performance-measurement-and-sop.md).

---

## I. Khái niệm & Lý thuyết

### 1.1. Kho giải quyết vấn đề kinh doanh nào?

Kho tồn tại vì **cung và cầu không khớp nhau** về thời gian, số lượng và địa điểm:

| Sự lệch pha | Ví dụ | Kho làm gì |
|-------------|-------|------------|
| Thời gian | Nhập một container mỗi tháng, bán mỗi ngày | Giữ tồn kho đệm |
| Số lượng | Mua nguyên pallet, khách mua lẻ từng cái | Chia lẻ (break bulk) |
| Chủng loại | 20 nhà cung cấp, khách muốn 1 kiện gồm 5 món | Gom và phối hàng (consolidation) |
| Địa điểm | Nhà máy xa khách | Đưa hàng đến gần thị trường |

Nhận thức quan trọng: **kho không làm tăng giá trị vật lý của sản phẩm**. Mọi lần chạm tay, mỗi mét đi bộ đều là chi phí. Vì vậy câu hỏi quản trị là: *làm cách nào đạt mức phục vụ cam kết (đúng hàng, đúng giờ) với ít lần chạm, ít đi lại và ít sai nhất?*

### 1.2. Ba loại kho theo vai trò

| Loại | Đặc điểm | Thước đo quan trọng |
|------|----------|---------------------|
| Kho dự trữ (storage) | Hàng nằm lâu, ít lượt xuất | Mật độ lưu trữ, chi phí/pallet |
| Trung tâm phân phối (DC) | Nhập lớn, chia và giao đến cửa hàng | Thời gian xoay vòng, độ chính xác |
| Trung tâm xử lý đơn (fulfillment center) | Đơn lẻ nhiều, dòng ít (thương mại điện tử) | Đơn/giờ, tỷ lệ nhặt sai, giờ cắt đơn (cut-off) |

Kho cross-docking (chuyển thẳng, gần như không lưu) được trình bày ở [03-logistics-and-distribution.md](./03-logistics-and-distribution.md).

### 1.3. Chi phí kho nằm ở đâu?

Các tổng quan học thuật (De Koster, Le-Duc và Roodbergen, 2007, *European Journal of Operational Research*, dẫn lại giáo trình thiết kế cơ sở của Tompkins và cộng sự) nêu rằng **nhặt hàng (order picking)** thường chiếm phần lớn nhất của chi phí vận hành kho, ước chừng khoảng một nửa, và **di chuyển** chiếm khoảng một nửa thời gian của người nhặt trong kho nhặt thủ công. Đây là con số khái quát từ kho truyền thống ở phương Tây; kho của bạn phải tự đo.

```
Thời gian 1 lượt nhặt = Đi bộ + Tìm vị trí + Lấy hàng + Kiểm/ghi + Chuẩn bị (lấy phiếu, xe) + Chờ
                        ^^^^^^
                        thường là khoản lớn nhất -> slotting, gom đơn, định tuyến
```

**Vì sao đây là logic của cả bài**: muốn giảm chi phí kho, hãy giảm *quãng đường* (slotting, gom đơn, định tuyến), giảm *sai sót* (quét mã, địa chỉ vị trí), rồi mới nghĩ đến *tự động hoá*.

### 1.4. Nguồn gốc một vài ý tưởng

| Ý tưởng | Tác giả/năm | Nội dung |
|---------|-------------|----------|
| Cube-per-Order Index (COI) | J. L. Heskett, 1963 | Xếp vị trí theo tỷ số thể tích cần lưu / tần suất yêu cầu |
| Định tuyến tối ưu trong kho hình chữ nhật | Ratliff & Rosenthal, 1983 | Giải được tối ưu bằng quy hoạch động cho bố cục một khối |
| Dây chuyền "bucket brigade" | Bartholdi & Eisenstein, 1996 | Công nhân tự cân bằng tải bằng cách chuyển việc cho người phía sau |
| Luật Little (L = λW) | J. D. C. Little, 1961 (chứng minh) | Liên hệ tồn kho trung bình, thông lượng và thời gian lưu |

---

## II. Chi tiết từng thành phần

### 2.1. Quy trình chuẩn: Nhập - Cất - Lưu - Nhặt - Đóng - Xuất

```
 Nhà cung cấp
      │
 [NHẬN HÀNG] ── đối chiếu PO/ASN, đếm, kiểm chất lượng, dán mã
      │
 [CẤT HÀNG] ── hệ thống/quy tắc chỉ định vị trí, quét xác nhận
      │
 [LƯU TRỮ] ──(bổ sung từ khu dự trữ xuống khu nhặt: replenishment)
      │
 [NHẶT] ── theo đơn/gom đơn/khu vực/đợt
      │
 [KIỂM + ĐÓNG GÓI] ── quét đối chiếu, chọn hộp, dán vận đơn
      │
 [XUẤT] ── sắp theo tuyến/hãng vận chuyển, bàn giao có ký nhận
      │
 Khách / cửa hàng ──► [HÀNG HOÀN] ── kiểm, phân loại, nhập lại hoặc loại
```

| Công đoạn | Điểm kiểm soát | Lỗi điển hình |
|-----------|----------------|---------------|
| Nhận | Đối chiếu đơn mua và phiếu giao; từ chối hàng lỗi ngay tại cửa | Ký nhận trước rồi mới đếm |
| Cất | Mỗi vị trí một mã (khu-dãy-kệ-tầng-ô, ví dụ A-03-05-2-04) | "Để tạm" ở lối đi rồi quên |
| Lưu | Quy tắc vị trí cố định/linh hoạt | Một SKU rải nhiều chỗ không ghi |
| Nhặt | Quét mã vị trí **và** mã hàng | Lấy nhầm SKU giống nhau đặt cạnh |
| Đóng | Quét đối chiếu lần cuối; cân trọng lượng | Đóng thiếu quà tặng, nhầm size |
| Xuất | Quét từng kiện khi bàn giao | Thất lạc không xác định được trách nhiệm |
| Hoàn | Khu cách ly riêng, xử lý trong 24-48 giờ (mục tiêu gợi ý) | Hàng hoàn trộn hàng bán, tồn kho ảo |

**Nguyên tắc "làm đúng từ cửa nhận"**: lỗi ở khâu nhận (đếm sai, sai mã) lan sang mọi khâu sau và chỉ lộ ra khi khách đã đặt mua hàng "có trên hệ thống nhưng không có trên kệ".

Mã vạch nội bộ và mã GS1: hàng có sẵn mã GTIN của nhà sản xuất thì dùng luôn; hàng chưa có mã thì tự sinh mã SKU và in tem. Vị trí kệ cũng cần tem.

### 2.2. Lưu trữ, thiết bị và dung lượng

#### 2.2.1. Chính sách vị trí lưu trữ

| Chính sách | Cách làm | Ưu | Nhược |
|------------|----------|----|-------|
| Cố định (dedicated) | Mỗi SKU một ô cố định | Dễ nhớ | Tốn chỗ: ô trống khi hết hàng |
| Ngẫu nhiên/linh hoạt (chaotic/random) | Cất vào ô trống bất kỳ, hệ thống ghi | Dùng chỗ tốt | **Bắt buộc** có hệ thống và quét mã |
| Theo lớp (class-based) | Chia lớp A/B/C theo tần suất; trong lớp đặt linh hoạt | Cân bằng quãng đường và chỗ | Phải cập nhật lớp định kỳ |

**Vì sao "ngẫu nhiên" tiết kiệm chỗ?** Với vị trí cố định, mỗi SKU phải đặt chỗ cho *mức tồn tối đa* của nó, dù các SKU hiếm khi đầy cùng lúc. Vị trí linh hoạt chỉ cần chỗ theo tổng tồn thực tế. Đổi lại, mất hệ thống là mất hàng.

#### 2.2.2. Kệ và thiết bị

| Loại | Phù hợp | Đánh đổi |
|------|---------|----------|
| Kệ chọn lọc (selective pallet rack) | Nhiều SKU, cần lấy bất kỳ pallet | Mật độ vừa phải |
| Drive-in / push-back | Ít SKU, số lượng lớn | Thường LIFO, khó đúng FIFO |
| Lối hẹp (VNA) | Đất đắt | Xe chuyên dụng, sàn phẳng |
| Kệ con lăn (flow rack) | Nhặt nhanh, FIFO tự nhiên | Chi phí cao hơn kệ thường |
| Kệ tầng/kệ trung tải | Thương mại điện tử, hàng nhỏ | Giới hạn chiều cao tay với |

#### 2.2.3. Tính dung lượng cần thiết

Kho không nên đầy 100%: khi ô trống quá ít, người cất hàng phải đi xa hơn, hàng tạm nằm ở lối đi. **Quy tắc kinh nghiệm** là thiết kế cho mức sử dụng khoảng 80-85% (không phải hằng số khoa học; tuỳ biến động hàng).

$$\text{Số vị trí pallet cần} = \frac{\text{Tồn kho đỉnh (pallet)}}{\text{Hệ số sử dụng mục tiêu}}$$

Ví dụ: đỉnh 420 pallet, mục tiêu 85% → $420/0{,}85 \approx 495$ vị trí (làm tròn lên). Phải tính theo **đỉnh mùa** (Tết, sale 9.9/11.11), không theo trung bình.

Thời gian lưu trung bình (Little): $W = L/\lambda$. Nếu tồn trung bình 420 pallet, xuất 60 pallet/ngày → $W = 7$ ngày. Công thức này cho thấy: muốn giảm tồn mà giữ thông lượng thì phải giảm thời gian lưu.

#### 2.2.4. Cửa dock

$$\text{Số cửa} \approx \frac{\text{Số xe đến giờ cao điểm} \times \text{Giờ dỡ/xếp mỗi xe}}{\text{Mức sử dụng mục tiêu}}$$

Ví dụ: 4 xe/giờ, mỗi xe 0,75 giờ, mục tiêu 80% → $3{,}75$, làm tròn **4 cửa**. Công thức này bỏ qua ngẫu nhiên của giờ xe đến; nếu xe đến dồn cục, hãy lên lịch hẹn xe (dock appointment).

Bố cục dòng chữ U (nhận và xuất cùng một phía) tiết kiệm mặt bằng và dùng chung nhân lực; dòng chữ I (nhận một đầu, xuất đầu kia) giảm giao cắt khi khối lượng lớn. Chi tiết layout ở [08-layout-strategy.md](../6-operations-management/08-layout-strategy.md).

### 2.3. Slotting - Đặt hàng nào ở đâu

**Slotting** là gán SKU vào vị trí sao cho tổng công sức nhặt (và bổ sung) nhỏ nhất.

Quy tắc theo thứ tự ưu tiên:

1. **Theo lượt nhặt (số dòng đơn), không theo doanh thu**. Một món rẻ bán 500 lượt/ngày cần gần cửa hơn món đắt bán 2 lượt/tuần. (Phân loại ABC theo giá trị ở bài tồn kho phục vụ mục đích khác: kiểm soát vốn.)
2. **Vùng vàng (golden zone)**: khoảng từ thắt lưng đến vai, không phải cúi hay kiễng, dành cho hàng nhặt nhiều.
3. **Hàng nặng ở thấp**, hàng nhẹ ở trên.
4. **Affinity**: hàng hay mua cùng đặt gần nhau.
5. **Tách hàng dễ nhầm**: cùng mẫu khác size/màu không đặt sát nhau nếu không có quét mã.
6. **Ràng buộc**: hàng nguy hiểm, mùi, nhiệt độ, giá trị cao.

**COI (Heskett)**: $\text{COI} = \dfrac{\text{Thể tích phải dành cho SKU}}{\text{Số lượt nhặt trong kỳ}}$. SKU có COI **thấp** (nhiều lượt, chiếm ít chỗ) được ưu tiên vị trí tốt. Lý do: mỗi mét khối "đất vàng" nên mang lại càng nhiều lượt nhặt càng tốt. Giới hạn: giả định mỗi lần đi chỉ lấy một SKU và bỏ qua tương quan giữa các SKU.

**Bằng chứng từ mô phỏng** (giả định minh họa, Python): kho 10 dãy × 40 ô mỗi dãy (400 SKU), tần suất nhặt lệch kiểu Pareto (20% SKU nhiều nhất chiếm ~69% lượt), 300 đơn/ngày, đi theo tuyến chữ S, 60 ngày mô phỏng:

| Cách đặt hàng | Mét/đơn (nhặt từng đơn) | Mét/đơn (gom 8 đơn) |
|---------------|------------------------:|--------------------:|
| Ngẫu nhiên | 83,0 | 28,1 |
| Theo tần suất, lấp đầy từng dãy gần cửa trước | **51,7** | **21,1** |
| Theo tần suất, đặt ô "gần cửa nhất theo khoảng cách" | 54,4 | 22,1 |

**Vì sao cách "gần nhất" lại kém hơn?** Với tuyến chữ S, đã vào dãy nào thường phải đi hết dãy đó. Đặt hàng hot rải đều ở đầu nhiều dãy buộc người nhặt vào nhiều dãy; dồn chúng vào ít dãy làm số dãy phải vào ít đi. Bài học: slotting **phải đi cùng cách định tuyến**, đừng sao chép sơ đồ "hàng A gần cửa" mà không tính tuyến đi.

### 2.4. Phương pháp nhặt hàng và định tuyến

| Phương pháp | Cách làm | Khi dùng | Nhược |
|-------------|----------|----------|-------|
| Từng đơn (discrete) | Một người, một đơn | Ít đơn, đơn nhiều dòng | Đi nhiều |
| Gom đơn (batch) | Nhặt nhiều đơn một chuyến, chia sau | Đơn nhỏ, trùng SKU | Cần công đoạn chia |
| Cluster | Gom đơn nhưng mỗi đơn một ngăn trên xe | Đơn nhỏ, muốn khỏi chia sau | Xe cồng kềnh |
| Theo khu (zone) | Mỗi người một khu, đơn chuyền qua khu | Kho lớn | Cân tải khu |
| Theo đợt (wave) | Phát lệnh theo đợt gắn giờ xe đi | Nhiều tuyến, cut-off rõ | Đợt cứng nhắc, dồn việc |
| Hàng-đến-người (goods-to-person) | Robot/kệ di động đưa đến trạm | Khối lượng lớn, ổn định | Vốn đầu tư lớn, phụ thuộc hệ thống |

**Công nghệ hỗ trợ**: máy quét cầm tay, pick-to-light (đèn báo ô), nhặt bằng giọng nói, kính thực tế tăng cường. Đối với SME, **quét mã vạch** thường cho tỷ lệ lợi ích/chi phí tốt nhất trước khi tính đến các công nghệ khác.

**Định tuyến đơn giản**: chữ S (đi hết dãy có hàng), quay đầu (vào rồi ra cùng đầu dãy), khoảng trống lớn nhất (largest gap); tối ưu thuật toán theo Ratliff-Rosenthal. Quy tắc đơn giản dễ tuân thủ thường thắng tuyến "tối ưu" mà nhân viên không làm theo.

**Đánh đổi gom đơn**: trong mô phỏng ở mục 2.3, gom 8 đơn giảm số chuyến từ 300 xuống 38/ngày và giờ công từ 18,91 xuống 8,51 giờ (bố trí ngẫu nhiên), *đã tính 6 giây chia hàng mỗi dòng*. Gom quá lớn sẽ tăng lỗi chia và thời gian chờ; thử 4, 8, 12 đơn rồi đo.

### 2.5. Năng suất kho

| KPI | Công thức | Lưu ý |
|-----|-----------|-------|
| Dòng nhặt/giờ công (lines per labor hour) | Số dòng nhặt / Tổng giờ công | So cùng loại đơn |
| Đơn xử lý/giờ công | Số đơn / Giờ công | Phụ thuộc số dòng mỗi đơn |
| Chi phí nhân công/đơn | Lương toàn phần / Số đơn | Gồm cả tăng ca, thời vụ |
| Dock-to-stock | Giờ từ xe đến đến khi hàng bán được | Nhận chậm = tồn "ảo" |
| Tỷ lệ đơn xuất đúng giờ cắt | Đơn xuất trước cut-off / Đơn phải xuất | Gắn với cam kết khách |
| Tỷ lệ nhặt đúng | Dòng đúng / Tổng dòng | Đo tại đóng gói và phản hồi khách |

**Vì sao không chỉ đo tốc độ?** Ép tốc độ đơn lẻ làm tăng lỗi và chấn thương. Luôn đo cặp *năng suất + chính xác + an toàn*. Định mức nên lấy từ quan sát thực tế (nhiều người, nhiều ngày), công bố rõ, và điều chỉnh theo loại đơn.

### 2.6. Độ chính xác tồn kho

Hệ thống nói có 10, kệ có 7: khách đặt được hàng không tồn tại (huỷ đơn), hoặc máy không đặt hàng bổ sung vì "vẫn còn". Sai lệch **không tự lộ ra**.

**Bằng chứng**: DeHoratius và Raman (2008, *Management Science*) phân tích khoảng 370.000 bản ghi tồn kho ở 37 cửa hàng của một nhà bán lẻ Mỹ và thấy **khoảng 65% bản ghi không khớp**. Đây là cửa hàng bán lẻ, không phải kho, và thuộc một công ty; đừng lấy làm chuẩn cho kho của bạn, nhưng nó cho thấy vấn đề phổ biến hơn người ta tưởng.

**Đo lường**:

$$\text{IRA} = \frac{\text{Số vị trí/SKU đếm khớp trong dung sai}}{\text{Số vị trí/SKU được đếm}}$$

Ví dụ: đếm 200 SKU, 164 khớp → IRA = 82%. Công thức tính theo **số bản ghi**, không phải theo giá trị; lấy tổng giá trị thừa trừ thiếu sẽ che lấp sai sót bù trừ nhau (thừa mã A, thiếu mã B vẫn "cân").

**Kiểm đếm luân phiên (cycle counting)** thay cho kiểm kê đại trà mỗi năm: đếm mỗi ngày một ít, ưu tiên hàng quan trọng, và **tìm nguyên nhân** của lệch. Ví dụ lịch cho 400 SKU (80 loại A đếm hàng tháng, 120 B hàng quý, 200 C hai lần/năm):

$$80\times12 + 120\times4 + 200\times2 = 1.840 \text{ lượt/năm} \approx 6 \text{ lượt/ngày (312 ngày)}$$

Với giả định 4 phút mỗi lượt, khoảng 24 phút/ngày, rẻ hơn đóng kho 2 ngày. Bổ sung đếm khi: ô về 0, lệch khi nhặt, hàng giá trị cao.

Nguyên nhân lệch thường gặp: nhận sai, cất sai vị trí, nhặt nhầm, hàng hoàn chưa nhập lại, hư hỏng/mất cắp không ghi, đơn vị tính (thùng vs cái). Nguyên nhân cuối rất phổ biến và dễ sửa: quy định **một đơn vị cơ sở** và hệ số quy đổi trên hệ thống.

**RFID**: đọc hàng loạt không cần nhìn thấy, hữu ích với hàng may mặc hay tài sản tái sử dụng; cần thử nghiệm với kim loại/chất lỏng. Xem [IoT](../13-technology-and-digital-transformation/07-iot-internet-of-things.md).

### 2.7. WMS - Hệ thống quản lý kho

| Lớp | Vai trò |
|-----|---------|
| Phần mềm bán hàng/kế toán | Tồn tổng theo kho, phiếu nhập xuất |
| WMS | Tồn theo **vị trí**, chỉ định cất/nhặt, lô/hạn dùng, quét mã, nhiệm vụ, cycle count |
| WCS | Điều khiển thiết bị tự động (băng tải, robot) |
| ERP | Mua, bán, tài chính; kết nối WMS |

**Nhầm phổ biến**: phần mềm POS có "quản lý kho" (nhập-xuất-tồn) **không phải** WMS (không biết hàng ở ô nào, không dẫn đường người nhặt). Với một cửa hàng và vài trăm SKU, POS kèm kỷ luật mã vị trí là đủ.

**Dấu hiệu nên nâng lên WMS** (cần 2-3 dấu hiệu cùng lúc): nhiều người nhặt, nhiều ca; nhiều đơn lẻ mỗi ngày; phải theo lô/hạn dùng; người mới mất vài tuần mới tìm được hàng; lỗi nhặt và hoàn tốn đáng kể.

**Triển khai**: (1) chuẩn hoá dữ liệu gốc (mã SKU, mã vạch, đơn vị, kích thước, vị trí); (2) viết quy trình "tương lai"; (3) thử một khu vực; (4) kiểm đếm toàn bộ để có số mở đầu sạch; (5) chạy song song ngắn, đào tạo người thật trên đơn thật; (6) tránh đúng đỉnh mùa. **Phần mềm không sửa được dữ liệu bẩn**: xem case Target Canada ở mục III.

### 2.8. FIFO, FEFO và một nhầm lẫn thường gặp

| Khái niệm | Ý nghĩa | Dùng cho |
|-----------|---------|----------|
| FIFO (nhập trước xuất trước) | Lô nhập trước ra trước | Hàng không hạn hoặc hạn rất dài |
| FEFO (hết hạn trước xuất trước) | Lô gần hết hạn ra trước, **bất kể** nhập khi nào | Thực phẩm, dược, mỹ phẩm, hoá chất |
| LIFO (nhập sau xuất trước) | Lô mới nhất ra trước | Vật liệu rời xếp chồng không lo hỏng |

**Điểm hay sai**:

1. **FIFO vật lý ≠ phương pháp tính giá tồn kho trong kế toán.** Doanh nghiệp có thể tính giá theo bình quân gia quyền nhưng vẫn xuất vật lý theo FEFO. Về kế toán Việt Nam, chế độ doanh nghiệp từ Thông tư 200/2014 không còn cho áp dụng LIFO; chế độ đã được cập nhật sau đó nên **cần đối chiếu văn bản hiện hành** với kế toán của bạn.
2. FIFO không đủ cho hàng có hạn: lô nhập sau có thể hết hạn trước (nhà cung cấp giao lô cũ). Phải **ghi hạn dùng lúc nhận** và quy định tỷ lệ hạn còn lại tối thiểu (ví dụ ≥ 70%, do bạn thoả thuận với nhà cung cấp).
3. Kệ quyết định khả thi: kệ drive-in khó đảm bảo FIFO; flow rack làm FIFO gần như tự động.

### 2.9. An toàn kho

Theo phát biểu tại OSHA (Mỹ), trích số liệu Cục Thống kê Lao động Mỹ, có **84 người lao động tử vong** trong các sự cố liên quan xe nâng và xe công nghiệp có động cơ năm 2024. Đó là số của Mỹ; rủi ro tại Việt Nam tương tự về cơ chế.

| Rủi ro | Biện pháp |
|--------|-----------|
| Xe nâng đâm người | Tách lối xe và lối người bằng vạch/rào; gương góc khuất; còi, đèn; tốc độ giới hạn |
| Xe nâng lật | Lái đã đào tạo, không chở quá tải, càng hạ thấp khi chạy |
| Đổ kệ | Ghi tải trọng từng tầng; chống va chân cột; kiểm tra định kỳ; bỏ thanh cong |
| Nâng vác sai, mỏi cơ | Hàng nặng ở tầm thắt lưng; xe đẩy; luân phiên việc |
| Nóng, thiếu thông gió | Quạt, nước uống, nghỉ ca; đặc biệt kho mái tôn mùa nắng |
| Cháy | Giữ lối thoát, không chặn đầu phun/bình; tách pin lithium sạc và hàng dễ cháy |

**Pháp lý Việt Nam (tham khảo, cần đối chiếu văn bản hiện hành; không phải tư vấn pháp lý)**:

- Thông tư 36/2019/TT-BLĐTBXH đưa xe nâng hàng dùng động cơ tải trọng nâng từ 1.000 kg trở lên vào danh mục thiết bị có yêu cầu nghiêm ngặt về an toàn, vệ sinh lao động (kéo theo yêu cầu kiểm định, huấn luyện). Cơ quan quản lý lao động đã thay đổi sau khi sắp xếp bộ máy năm 2025, hãy kiểm tra hiệu lực và văn bản thay thế.
- Luật Phòng cháy, chữa cháy và cứu nạn, cứu hộ số 55/2024/QH15 và Nghị định 105/2025/NĐ-CP (hiệu lực 01/7/2025) quy định nghĩa vụ PCCC, trong đó có kho; diện thẩm định thiết kế tùy hạng nguy hiểm cháy nổ và quy mô. Đã có nguồn thứ cấp nhắc đến sửa đổi trong năm 2026 (chưa kiểm chứng), hãy tra bản hợp nhất.

### 2.10. Bổ sung khu nhặt (replenishment)

Nhiều kho tách **khu dự trữ** (pallet/thùng, trên cao) và **khu nhặt** (mặt nhặt, ngang tầm tay). Nếu khu nhặt hết hàng giữa ca, người nhặt phải chờ hoặc quay lại: chi phí ẩn lớn mà bảng năng suất thường không tách ra.

$$\text{Min mặt nhặt} = \text{Tốc độ lấy/giờ} \times \text{Thời gian bổ sung (giờ)} + \text{Đệm}$$

Ví dụ (giả định minh họa): một SKU bán 60 cái/ngày, ca 8 giờ (7,5 cái/giờ), bổ sung mất 2 giờ, đệm 15 cái → **Min = 30**. Nếu mỗi lần bổ sung 2 thùng × 24 cái → **Max = 78**, tức khoảng 1,25 lần bổ sung mỗi ngày. Ô mặt nhặt phải đủ chứa Max; nếu không, hãy tăng ô hoặc bổ sung thường xuyên hơn. Đặt lịch bổ sung **trước** giờ nhặt cao điểm (đầu ca, sau giờ cắt đơn) để tránh xe bổ sung và người nhặt chen nhau trong lối đi.

### 2.11. Đóng gói và xuất hàng

Đóng gói là điểm kiểm soát cuối, đồng thời quyết định cước phí:

- **Trọng lượng quy đổi** = Dài × Rộng × Cao (cm) / hệ số chia. Hộp 30×20×15 cm quy đổi 1,8 kg với hệ số 5.000, hoặc 1,5 kg với 6.000. Hệ số tùy hãng và dịch vụ, phải đọc hợp đồng. Hộp quá rộng làm trả cước cho không khí (chi tiết ở [03-logistics-and-distribution.md](./03-logistics-and-distribution.md)).
- Chuẩn hóa 3-6 cỡ hộp; quy định vật chèn cho từng nhóm hàng.
- Quét đối chiếu SKU và cân kiểm: cân lệch quá dung sai thì mở ra kiểm.
- Sắp kiện theo hãng/tuyến vào làn riêng; bàn giao bằng quét từng kiện.
- Ghi hình khu đóng gói có thể giúp xử lý khiếu nại; cần thông báo cho nhân viên và tuân thủ quy định bảo vệ dữ liệu cá nhân.

### 2.12. Lập kế hoạch nhân lực cho ngày cao điểm

Năng suất trung bình không đủ: đơn ngày sale có thể gấp nhiều lần ngày thường. Dùng giờ công/đơn để tính số người:

$$\text{Số người} = \left\lceil \frac{\text{Số đơn} \times \text{Giờ công/đơn}}{\text{Giờ làm hữu ích mỗi người}} \right\rceil$$

Ví dụ (giả định minh họa, dùng kết quả gom đơn + slotting ở trên): nhặt 7,86 giờ/300 đơn, đóng gói 2,5 phút/đơn → khoảng 0,068 giờ công/đơn; một người làm hữu ích 7 giờ.

| Ngày | Đơn | Giờ công | Số người |
|------|----:|---------:|---------:|
| Thường | 300 | 20,4 | 3 |
| Sale (×3) | 900 | 61,1 | 9 |

Không nhất thiết thuê 9 người cố định: chuẩn bị thời vụ đã tập huấn trước, đóng gói sẵn combo bán chạy, chuyển người từ việc khác, hoặc thuê 3PL cho phần vượt. Lưu ý giờ làm thêm chịu giới hạn của pháp luật lao động (cần đối chiếu văn bản hiện hành) và người mới làm chậm, lỗi nhiều hơn, nên đừng tính năng suất bằng người thạo việc.

### 2.13. Hàng hoàn trong kho

Hàng hoàn là "cửa nhận thứ hai", đặc biệt với bán online có thu hộ (COD). Quy trình tối thiểu:

1. Quét mã vận đơn hoàn khi nhận, đối chiếu đơn gốc.
2. Kiểm tra và phân loại: bán lại được / đóng gói lại / trả nhà cung cấp / thanh lý / hủy.
3. Cập nhật tồn **chỉ sau** khi phân loại; không để hàng chờ kiểm lẫn hàng bán.
4. Ghi lý do hoàn để trả về cho bán hàng và mô tả sản phẩm.
5. Đo thời gian từ nhận đến nhập lại: hàng càng nằm lâu càng mất giá, nhất là hàng theo mùa hoặc có hạn.

Góc độ logistics ngược và kinh tế tuần hoàn: xem [08-sustainable-supply-chain.md](./08-sustainable-supply-chain.md).

---

## III. Case Studies thực tế

### 3.1. Case study thành công: DHL Supply Chain và Ricoh thử nhặt hàng bằng kính thực tế tăng cường (Hà Lan)

#### Bối cảnh

DHL Supply Chain cùng khách hàng Ricoh và công ty Ubimax thử nghiệm "vision picking" tại kho của Ricoh ở Bergen op Zoom: người nhặt đeo kính (Google Glass, Vuzix M100) hiển thị dãy, vị trí, số lượng, nhờ đó rảnh hai tay. Đây là một **thử nghiệm ngắn**, công bố đầu năm 2015.

#### Số liệu công bố

- Thời gian thử: 3 tuần; 10 người nhặt.
- Hơn 20.000 món, khoảng 9.000 đơn.
- DHL công bố hiệu quả khâu nhặt tăng **25%**.
- Thời điểm công bố, hai bên còn đang đánh giá việc triển khai rộng.

#### Phân tích từng bước

1. **Đơn hàng cỡ nào?** $20.000/9.000 \approx 2{,}2$ món/đơn: đơn nhỏ, khâu tìm vị trí chiếm tỷ trọng cao, nên chỉ dẫn trực quan có đất dụng võ.
2. **"Tăng 25%" nghĩa là gì?** Nếu hiểu là *năng suất* (món/giờ) tăng 25% thì thời gian cho mỗi món chỉ giảm $1-1/1{,}25 = 20\%$. Hai con số này hay bị lẫn khi lập bảng hoàn vốn.
3. **Cái gì không biết?** Công bố không nêu năng suất nền, chi phí thiết bị và phần mềm, tỷ lệ lỗi trước/sau, hiệu ứng "mới lạ" (người làm chăm hơn khi được quan sát). Vì thế không thể tính ROI từ thông cáo.
4. **Liên hệ lý thuyết**: kính chỉ giảm thời gian *tìm và xác nhận*; không rút ngắn quãng đường. Nếu kho của bạn mất thời gian chủ yếu do đi bộ, slotting và gom đơn đáng làm trước.

#### Diễn giải và bài học

- Thử nghiệm nhỏ, có khách hàng thật, là cách tốt để kiểm chứng công nghệ trước khi đầu tư lớn.
- Khi nghe "tăng x% năng suất", hỏi: so với cái gì, đo trong bao lâu, đơn loại nào, chi phí bao nhiêu.
- SME nên A/B đơn giản: hai tổ cùng loại đơn, một tổ dùng máy quét + mã vị trí, đo 2 tuần.

Nguồn: [DHL, thử nghiệm AR trong kho](https://www.dhl.com/global-en/delivered/digitalization/dhl-successfully-tests-augmented-reality-application-in-warehouse.html); [FreightWaves](https://www.freightwaves.com/news/dhl-tests-wearable-technology-warehousing-with-ricoh).

### 3.2. Case study thất bại: Target Canada (2013-2015) - kho đầy mà kệ trống

#### Bối cảnh

Target (Mỹ) mở chuỗi ở Canada từ năm 2013 với quy mô lớn trong thời gian ngắn. Ngày 15/01/2015 công ty công bố ngừng hoạt động: **133 cửa hàng**, khoảng 17.600 nhân viên.

#### Số liệu

- Target dự kiến lỗ trước thuế từ hoạt động bị ngừng khoảng **5,4 tỷ USD** (công bố tháng 01/2015); báo cáo thường niên 10-K sau đó ghi khoản tổn thất và chi phí liên quan khoảng **5,1 tỷ USD**.
- Theo các bài điều tra báo chí (ví dụ Canadian Business), dữ liệu sản phẩm trên hệ thống chỉ chính xác khoảng **30%**, trong khi hoạt động ở Mỹ đạt khoảng 98-99% (con số do báo chí dẫn nguồn nội bộ, không phải số công ty công bố).

#### Phân tích từng bước

1. **Triệu chứng**: báo chí mô tả trung tâm phân phối bị ùn hàng trong khi kệ cửa hàng trống; dữ liệu mã hàng, kích thước, mã vạch trên hệ thống mới (SAP) không khớp thực tế, hệ thống kho và hệ thống hoạch định không "nói chuyện" đúng với nhau.
2. **Vì sao dữ liệu sai làm kho tắc?** Sai kích thước làm hệ thống tính sai chỗ chứa và cách xếp xe; sai mã vạch làm hàng không nhận được hoặc nhận nhầm; sai tồn làm lệnh bổ sung sai. Mỗi lỗi chặn một khâu, hàng dồn ở cửa nhận.
3. **Sai số nhân lên** (minh hoạ toán, không phải số Target): nếu một bản ghi có 5 trường quan trọng, mỗi trường đúng độc lập 99% thì bản ghi đúng hoàn toàn khoảng $0{,}99^5 \approx 95\%$; mỗi trường 90% chỉ còn $0{,}90^5 \approx 59\%$.
4. **Không chỉ là kho**: báo chí cũng nêu lịch mở cửa hàng gấp, hệ thống mới cùng lúc với thị trường mới, đội ngũ thiếu kinh nghiệm, cùng các vấn đề về giá và chủng loại. Không thể quy thất bại cho một nguyên nhân duy nhất.

#### Diễn giải và bài học

- Triển khai hệ thống + mạng lưới mới + quy mô lớn **cùng lúc** là rủi ro cộng dồn.
- Kiểm tra dữ liệu gốc (kích thước, mã vạch, đơn vị tính) bằng lấy mẫu **trước khi** chạy; đặt ngưỡng đạt mới được mở.
- Thí điểm ít cửa hàng, ít SKU, rồi mở rộng.

Nguồn: [Thông cáo Target 15/01/2015](https://corporate.target.com/press/release/2015/01/target-corporation-announces-plans-to-discontinue-canadian-operations); [10-K trên SEC](https://www.sec.gov/Archives/edgar/data/0000027419/000002741915000012/tgt-20150131x10k.htm); [Canadian Business, "The Last Days of Target Canada"](https://canadianbusiness.com/ideas/the-last-days-of-target-canada/) (qua trích dẫn thứ cấp).

### 3.3. Case study Việt Nam: Kho tự động tại nhà máy sữa của Vinamilk ở Bình Dương

#### Bối cảnh

Nhà máy sữa Việt Nam của Vinamilk (Bình Dương, nay thuộc địa giới TP.HCM sau sáp nhập 2025) được báo chí mô tả dùng xe tự hành (LGV) chuyển pallet thành phẩm vào kho tự động giá cao tầng có máy xếp dỡ (stacker crane).

#### Số liệu báo chí (không thống nhất, chưa đối chiếu được với công bố chính thức)

| Nguồn | Số liệu nêu |
|-------|-------------|
| VnBusiness | Kho 17 tầng giá, sức chứa 27.168 pallet, khoảng 1.630.000 thùng |
| Báo Nghệ An | Kho khoảng 6.000 m², chứa tới 3 triệu thùng |
| Tiền Phong | Các kho thông minh tổng sức chứa 50.000 pallet |

#### Phân tích từng bước

1. **Kiểm tra tính hợp lý**: $1.630.000/27.168 \approx 60$ thùng/pallet, hợp lý cho sữa hộp đóng thùng. $27.168/17 \approx 1.598$ vị trí mỗi tầng.
2. **Vì sao hai con số về sức chứa lệch nhau?** Có thể khác phạm vi (một kho so với cả hệ thống), khác loại thùng, hoặc trích sai. Không nên chọn số "đẹp nhất" để trích.
3. **Vì sao tự động hoá hợp lý ở đây?** Ít SKU, pallet đồng nhất, sản lượng lớn, chạy nhiều ca, hàng thực phẩm cần quản lý lô và hạn dùng (FEFO). Đó là bốn điều kiện mà kho bán lẻ nhỏ thường **không** có.
4. **Đánh đổi**: vốn lớn, phụ thuộc hệ thống điều khiển, khó thay đổi khi đổi quy cách bao bì; phải có phương án dự phòng khi hỏng.

#### Bài học

- Tự động hoá đi sau **chuẩn hoá** (pallet, mã, quy trình) chứ không thay thế nó.
- SME có thể học nguyên tắc (mã hóa vị trí, quét xác nhận, theo lô) mà không cần sao chép phần cứng.
- Khi trích số liệu doanh nghiệp, ghi nguồn và độ tin cậy.

Nguồn: [VnBusiness](https://vnbusiness.vn/73-tham-tan-thuong-mai-cong-su-tham-sieu-nha-may-sua-cua-vinamilk.html); [Tuổi Trẻ](https://tuoitre.vn/kham-pha-day-chuyen-san-xuat-sua-tuoi-tiet-trung-hien-dai-cua-vinamilk-1240666.htm); [Báo Nghệ An](https://baonghean.vn/en/kham-pha-day-chuyen-san-xuat-cua-thuong-hieu-sua-so-1-viet-nam-10123788.html).

### 3.4. Case study SME Việt Nam (giả định minh họa): "Mộc An" - kho phụ kiện mỹ phẩm bán online

> **Toàn bộ số liệu là giả định minh họa**, không phải doanh nghiệp thật. Quãng đường và giờ công được mô phỏng bằng Python (seed cố định).

#### Bối cảnh

Mộc An bán online phụ kiện và mỹ phẩm qua sàn TMĐT, kho 400 SKU, trung bình **300 đơn/ngày**, khoảng 2,5 dòng/đơn (744 dòng/ngày), làm 312 ngày/năm. Vấn đề: hàng đặt "chỗ nào trống thì để", người nhặt đi từng đơn, nhân viên tăng ca ngày sale, tỷ lệ nhặt sai khoảng 0,8% số dòng.

Giả định chi phí: nhân công toàn phần 45.000 đ/giờ; tốc độ đi 0,9 m/giây; 18 giây lấy mỗi dòng; 90 giây chuẩn bị mỗi chuyến; 6 giây chia mỗi dòng khi gom đơn; mỗi lỗi nhặt tốn 60.000 đ (vận chuyển hai chiều, đóng lại, mất thiện cảm chưa tính).

#### Bước 1 - Hiện trạng (vị trí ngẫu nhiên, nhặt từng đơn)

- Đi 24.904 m/ngày (83 m/đơn), 18,91 giờ công/ngày, 39 dòng/giờ, đi bộ chiếm 41% thời gian.
- Chi phí nhân công nhặt: $18{,}91 \times 45.000 \times 312 \approx 265$ triệu/năm (≈ 2.837 đ/đơn).

#### Bước 2 - Phương án slotting theo tần suất

20% SKU nhặt nhiều nhất chiếm khoảng 69% lượt nhặt. Đặt chúng tập trung ở các dãy gần cửa: giờ công còn 16,01 giờ/ngày (đi 15.525 m). Tiết kiệm $2{,}89$ giờ/ngày ≈ **40,6 triệu/năm** nếu giờ công giải phóng thật sự được cắt giảm.

#### Bước 3 - Thêm gom đơn 8 đơn/chuyến (cluster)

| Phương án | Mét/ngày | Giờ công/ngày | Dòng/giờ | Chi phí/năm (triệu) |
|-----------|---------:|--------------:|---------:|--------------------:|
| Ngẫu nhiên, từng đơn | 24.904 | 18,91 | 39 | 265,4 |
| Theo tần suất, từng đơn | 15.525 | 16,01 | 46 | 224,8 |
| Ngẫu nhiên, gom 8 đơn | 8.434 | 8,51 | 87 | 119,5 |
| Theo tần suất, gom 8 đơn | 6.322 | 7,86 | 95 | 110,3 |

**Diễn giải**: gom đơn (đơn nhỏ) mang lợi lớn hơn slotting nhiều; slotting *sau khi* gom đơn chỉ còn tiết kiệm thêm 0,65 giờ/ngày. Thứ tự đúng ở Mộc An: gom đơn trước, rồi slotting.

#### Bước 4 - Quét mã để giảm lỗi

- Dòng nhặt/năm: $744 \times 312 \approx 232.000$.
- Lỗi 0,8% → 0,2%: tiết kiệm $232.050 \times 0{,}006 \times 60.000 \approx$ **83,5 triệu/năm**.
- Nếu chỉ giảm còn 0,4%: còn khoảng 55,7 triệu/năm.

#### Bước 5 - Đầu tư và hoàn vốn

| Khoản | Triệu đồng |
|-------|-----------:|
| 6 máy quét cầm tay | 36 |
| Máy in tem, nhãn vị trí | 10 |
| Công sắp xếp lại (một lần) | 20 |
| Xe đẩy chia ngăn | 16 |
| **Đầu tư ban đầu** | **82** |
| Phí phần mềm (hằng năm) | 18 |

Lợi ích thuần = tiết kiệm nhân công (155,1 triệu) × tỷ lệ *thực hiện được* + tiết kiệm lỗi (83,5) − phí phần mềm (18):

| Tỷ lệ giờ công thực sự tiết kiệm | Lợi ích thuần/năm (triệu) | Hoàn vốn (tháng) |
|---------------------------------:|--------------------------:|-----------------:|
| 100% | 220,6 | 4,5 |
| 50% | 143,1 | 6,9 |
| 0% (chỉ lợi ích lỗi) | 65,5 | 15,0 |

**Vì sao phải chia kịch bản?** Giờ công tiết kiệm chỉ thành tiền nếu bớt tăng ca, không phải thuê thời vụ, hoặc xử lý thêm đơn. Nếu nhân viên chỉ làm thong thả hơn, lợi ích trên sổ sách bằng 0.

#### Bước 6 - Kế hoạch và rủi ro

- Tuần 1-2: mã vị trí, chuẩn hóa mã SKU, kiểm đếm toàn kho.
- Tuần 3-4: gom đơn thử ở một ca; đo lỗi chia.
- Tuần 5-6: quét mã xác nhận; slotting lại; tránh đúng tuần sale.
- Rủi ro: lỗi chia khi gom đơn, pin máy quét, nhân viên bỏ quét khi vội (theo dõi tỷ lệ quét).

#### Bài học

Đo trước, ưu tiên thay đổi rẻ (gom đơn, mã vị trí), rồi mới đầu tư. Mô phỏng đơn giản hóa (không tắc lối đi, không bổ sung hàng, đơn đến đều), vì vậy phải thử thực địa trước khi nhân rộng.

---

## IV. Ứng dụng cho SME

### 4.1. Mức độ theo quy mô (gợi ý, không phải ngưỡng cứng)

| Quy mô | Đủ dùng | Chưa nên |
|--------|---------|----------|
| < 50 đơn/ngày | Mã vị trí, sổ/Google Sheets, FEFO, đếm luân phiên | WMS riêng, robot |
| 50-500 đơn/ngày | Máy quét, POS/phần mềm kho, gom đơn, slotting quý | Tự động hóa lớn |
| > 500 đơn/ngày, nhiều ca | WMS, nhiều khu nhặt, cân/kiểm tự động | Tự động hóa khi nhu cầu còn biến động mạnh |

### 4.2. Tự vận hành hay thuê 3PL?

Thuê kho/fulfillment khi: đơn biến động mạnh theo mùa, không muốn đầu tư cố định, hàng không đòi hỏi quy trình đặc biệt. Tự vận hành khi: trải nghiệm đóng gói là lợi thế, hàng nhạy cảm, khối lượng ổn định. So sánh **tổng chi phí mỗi đơn** (thuê chỗ, nhận, nhặt, đóng, vật tư, tồn kho, phí đỉnh mùa, phí rút hàng) và xem [03-logistics-and-distribution.md](./03-logistics-and-distribution.md).

**Giá thuê kho/xưởng**: một trang tổng hợp ghi giá chào nhà kho xây sẵn khu vực phía Nam quanh **5 USD/m²/tháng** trong quý 3/2026 ([SeeTheSpace](https://seethespace.vn/chi-tiet-tin-tuc/gia-thue-dat-khu-cong-nghiep-phia-nam-q3-2026)); giá thay đổi theo vị trí, chiều cao, PCCC, thời hạn và chưa đối chiếu với báo cáo gốc của CBRE/Savills. Ví dụ kho 1.000 m² ≈ 5.000 USD/tháng theo mức này, chưa gồm thuế, phí quản lý, đặt cọc.

### 4.3. Lộ trình 90 ngày

```
Ngày 1-30   : Đo hiện trạng (lỗi, giờ công, IRA) → mã vị trí → dọn hàng chết → tách khu hoàn
Ngày 31-60  : Slotting theo tần suất → gom đơn thử → kiểm đếm luân phiên → vạch lối xe/người
Ngày 61-90  : Quét mã ở nhặt/đóng → bảng KPI tuần → quyết định phần mềm/thiết bị
```

### 4.4. Sai lầm thường gặp

1. Mua phần mềm khi dữ liệu mã hàng còn rối.
2. Thưởng theo tốc độ mà không đo lỗi.
3. Kiểm kê một lần/năm rồi "điều chỉnh cho khớp" mà không tìm nguyên nhân.
4. Đặt hàng theo doanh thu thay vì lượt nhặt.
5. Xếp kho chật hơn 85% rồi than nhân viên chậm.
6. Coi an toàn là việc "phải làm khi có đoàn kiểm tra".

### 4.5. Chọn mặt bằng kho: danh sách kiểm tra

| Hạng mục | Câu hỏi cần trả lời | Vì sao |
|----------|--------------------|--------|
| Vị trí | Gần khách, nhà cung cấp, điểm lấy hàng của hãng vận chuyển? | Cước và giờ cắt đơn |
| Đường vào | Xe tải cỡ nào vào được, giờ cấm tải? | Quyết định cỡ lô nhận/giao |
| Sàn | Chịu tải bao nhiêu, phẳng không? | Kệ cao, xe nâng |
| Chiều cao thông thủy | Xếp được mấy tầng? | Trả tiền theo m² nhưng dùng theo m³ |
| Dock | Có sàn nâng/dốc, mái che? | Thời gian dỡ hàng, hàng ướt mùa mưa |
| Ngập | Lịch sử ngập, cốt nền? | Rủi ro mất hàng |
| PCCC | Hồ sơ hiện có khớp công năng kho và loại hàng? | Có thể không được dùng làm kho như dự định |
| Hợp đồng | Thời hạn, tăng giá, trả mặt bằng, chi phí cải tạo? | Khó chuyển kho giữa mùa cao điểm |

### 4.6. Câu hỏi khi phỏng vấn nhà cung cấp 3PL

- Phí tính theo gì (pallet-ngày, dòng nhặt, đơn, vật tư), có phụ phí đỉnh mùa và đơn tối thiểu không?
- Cam kết tỷ lệ đúng và thời gian xử lý là bao nhiêu, bồi thường thế nào khi sai hoặc mất hàng?
- Tích hợp với sàn/phần mềm của bạn bằng cách nào, dữ liệu tồn cập nhật bao lâu một lần?
- Chi phí và thời gian khi rút hàng, chấm dứt hợp đồng; ai sở hữu dữ liệu?

---

## V. Tools & Templates

### 5.1. Công cụ (giá tham khảo, truy cập 12/2026, phải kiểm tra lại)

| Công cụ | Loại | Giá tham khảo | Ghi chú |
|---------|------|---------------|---------|
| Sapo | POS/quản lý bán hàng có kho | 170.000 - 999.000 đ/tháng theo gói ([bảng giá](https://www.sapo.vn/bang-gia.html)) | Điều kiện theo kỳ đăng ký; không phải WMS |
| KiotViet | POS có kho | Khoảng 270.000 / 330.000 / 490.000 đ/tháng (nguồn bên thứ ba) | Đối chiếu bảng phí chính thức; không phải WMS |
| Nhanh.vn | Bán hàng đa kênh, kho | Nguồn tổng hợp nêu mức khác nhau | Xin báo giá |
| Google Sheets + đầu đọc mã vạch | Tự làm | Chủ yếu là chi phí đầu đọc | Chỉ phù hợp quy mô nhỏ, một người sửa dữ liệu |
| Odoo Inventory | ERP/WMS module | Tùy gói và đơn vị triển khai | Cần người cấu hình |
| SAP EWM, Oracle WMS, Manhattan, Blue Yonder | WMS doanh nghiệp | Báo giá riêng, chi phí cao | Doanh nghiệp lớn |

### 5.2. Mẫu mã vị trí

```
[Khu]-[Dãy]-[Cột]-[Tầng]-[Ô]     ví dụ: A-03-05-2-04
Khu: A = hàng nhặt nhanh, B = dự trữ, H = hàng hoàn, Q = chờ kiểm
```

### 5.3. Mẫu bảng slotting (Google Sheets)

| SKU | Lượt nhặt 90 ngày | Thể tích cần chứa (dm³) | COI = thể tích/lượt | Xếp hạng | Vị trí mới |
|-----|------------------:|------------------------:|--------------------:|---------:|------------|
| SKU001 | 1.200 | 30 | 0,025 | 1 | A-01-01-2 |

Công thức: `=C2/B2` cho COI; `=RANK(D2;$D$2:$D$401;1)` cho hạng (hạng nhỏ = ưu tiên; dấu phân cách `;` hoặc `,` tùy thiết lập vùng).

### 5.4. Phiếu đếm luân phiên

| Ngày | Vị trí | SKU | Số hệ thống | Số đếm (đếm mù) | Lệch | Nguyên nhân | Hành động |
|------|--------|-----|------------:|----------------:|-----:|-------------|-----------|

"Đếm mù": người đếm **không** nhìn số hệ thống trước.

### 5.5. Bảng KPI tuần một trang

| KPI | Mục tiêu (tự đặt sau khi đo nền) | Tuần này | Xu hướng |
|-----|----------------------------------|----------|----------|
| IRA | | | |
| Tỷ lệ nhặt đúng | | | |
| Dòng/giờ công | | | |
| Đơn xuất trước cut-off | | | |
| Dock-to-stock (giờ) | | | |
| Sự cố và suýt-sự-cố | 0 sự cố; khuyến khích báo suýt-sự-cố | | |

### 5.6. Mã Python mô phỏng slotting/gom đơn (rút gọn)

```python
import random
AISLES, BAYS, LEN, PITCH = 10, 20, 20.0, 3.0   # dãy, ô mỗi bên, dài dãy (m), cách dãy (m)

def tour(picks):              # picks: [(dãy, ô, bên)], tuyến chữ S
    aisles = sorted({p[0] for p in picks})
    d = 2 * PITCH * aisles[-1]
    if len(aisles) % 2 == 0:
        return d + len(aisles) * LEN
    far = max(b for a, b, s in picks if a == aisles[-1]) + 0.5
    return d + (len(aisles) - 1) * LEN + 2 * far

locs = sorted((a, b, s) for a in range(AISLES) for b in range(BAYS) for s in range(2))
w = [1 / (i + 1) ** 0.9 for i in range(400)]     # độ lệch nhu cầu (giả định)
rng = random.Random(7)
shuffled = locs[:]; random.Random(1).shuffle(shuffled)
for name, layout in [("ngau nhien", shuffled), ("theo tan suat", locs)]:
    total = 0
    for _ in range(3000):
        k = rng.choices([1, 2, 3, 4, 5, 6], [30, 28, 20, 12, 6, 4])[0]
        items = set()
        while len(items) < k:
            items.add(rng.choices(range(400), w)[0])
        total += tour([layout[i] for i in items])
    print(name, round(total / 3000, 1), "m/don")
```

Thay `w` bằng tần suất nhặt thực của bạn (SKU sắp theo tần suất giảm dần). Số in ra của bản rút gọn sẽ lệch nhẹ so với bảng ở mục 2.3 (mẫu khác).

---

## VI. Bài tập thực hành

**Bài 1**. Đỉnh tồn 1.200 pallet, mức sử dụng mục tiêu 80%, mỗi khoang kệ chứa 3 pallet × 4 tầng ở mỗi mặt, tính hai mặt. Cần bao nhiêu vị trí và khoang (khoang hai mặt)?

*Đáp án*: $1.200/0{,}8 = 1.500$ vị trí; mỗi khoang hai mặt $3\times4\times2 = 24$ vị trí; $1.500/24 = 62{,}5$, làm tròn **63 khoang**.

**Bài 2**. Đếm 500 ô, 35 ô lệch ngoài dung sai. IRA?

*Đáp án*: $(500-35)/500 = 93\%$.

**Bài 3**. Tồn trung bình 900 pallet, xuất 75 pallet/ngày. Thời gian lưu trung bình?

*Đáp án*: $900/75 = 12$ ngày.

**Bài 4**. Một người đi từng đơn, mỗi đơn đi thêm 45 giây do bố trí kém; 600 đơn/ngày. Mất bao nhiêu giờ công/ngày?

*Đáp án*: $600\times45/3600 = 7{,}5$ giờ công/ngày (khoảng một người toàn thời gian).

**Bài 5**. Sữa chua: lô A nhập ngày 1, hạn 30/6; lô B nhập ngày 5, hạn 20/6. Xuất lô nào trước theo FEFO và FIFO?

*Đáp án*: FEFO xuất **B** (hết hạn trước); FIFO xuất A, có nguy cơ để B hết hạn.

**Bài 6**. 6 xe/giờ cao điểm, mỗi xe dỡ 0,5 giờ, mục tiêu sử dụng cửa 80%. Số cửa?

*Đáp án*: $6\times0{,}5/0{,}8 = 3{,}75$ → **4 cửa**; nếu xe đến dồn cục, cân nhắc lịch hẹn hoặc thêm 1 cửa dự phòng.

**Bài 7 (suy luận)**. Năng suất công bố tăng 25%. Thời gian mỗi món giảm bao nhiêu phần trăm?

*Đáp án*: $1 - 1/1{,}25 = 20\%$.

**Bài 8**. Hộp 40×30×20 cm, hệ số chia 5.000, cân thực 2 kg. Cước tính theo bao nhiêu kg (nếu hãng lấy số lớn hơn)?

*Đáp án*: $24.000/5.000 = 4{,}8$ kg > 2 kg → tính **4,8 kg** (chưa kể làm tròn theo bậc của hãng).

**Bài 9 (thiết kế)**. Đo 1 tuần kho của bạn: số dòng/đơn, lượt nhặt theo SKU, lỗi. Đề xuất thứ tự cải tiến và giải thích bằng số.

*Gợi ý đáp án*: đơn ít dòng, trùng SKU → thử gom đơn; đơn nhiều dòng → zone/tối ưu tuyến; lỗi cao → quét mã và tách SKU giống nhau; IRA thấp → chặn nguyên nhân ở khâu nhận và hàng hoàn trước khi đầu tư phần mềm.

---

## PHỤ LỤC: CHECKLIST QUẢN LÝ KHO TỔNG HỢP

### Quy trình và dữ liệu
□ Mỗi SKU có một mã, một đơn vị cơ sở, hệ số quy đổi
□ Mỗi vị trí có mã và tem dán
□ Nhận hàng: đối chiếu đơn mua, đếm trước khi ký
□ Hàng hoàn có khu riêng và thời hạn xử lý
□ Ghi lô/hạn dùng lúc nhận (hàng có hạn)

### Bố trí và nhặt hàng
□ Xếp theo lượt nhặt, hàng nặng ở thấp, hàng hot ở vùng vàng
□ SKU dễ nhầm được tách
□ Đã đo quãng đường/giờ công trước khi đổi
□ Đã thử gom đơn/wave theo đặc điểm đơn
□ Dung lượng tính theo đỉnh mùa, mục tiêu sử dụng khoảng 80-85%

### Chính xác và hiệu suất
□ Đếm luân phiên, đếm mù, ghi nguyên nhân
□ Đo IRA, tỷ lệ nhặt đúng, dòng/giờ, dock-to-stock
□ Không thưởng tốc độ mà bỏ chính xác

### An toàn và pháp lý (đối chiếu văn bản hiện hành)
□ Tách lối người và xe nâng
□ Người lái xe nâng được đào tạo; thiết bị thuộc diện kiểm định được kiểm định
□ Kệ ghi tải trọng, kiểm tra hư hỏng định kỳ
□ Lối thoát, bình chữa cháy không bị che; hồ sơ PCCC phù hợp

### Công nghệ
□ Dữ liệu gốc sạch trước khi mua phần mềm
□ Thử một khu vực, tránh mùa cao điểm
□ Tính hoàn vốn với nhiều kịch bản

### Bảng công thức/khung tổng hợp

| Chỉ số | Công thức | Dùng để |
|--------|-----------|---------|
| Vị trí cần | Tồn đỉnh / Hệ số sử dụng | Thiết kế dung lượng |
| Thời gian lưu | $W = L/\lambda$ | Liên hệ tồn kho - thông lượng |
| Số cửa dock | Xe/giờ × giờ mỗi xe / mức sử dụng | Thiết kế cửa nhận |
| COI | Thể tích cần chứa / Lượt nhặt | Slotting |
| IRA | Số bản ghi đúng / Số bản ghi đếm | Chính xác tồn |
| Min mặt nhặt | Tốc độ lấy × thời gian bổ sung + đệm | Bổ sung khu nhặt |
| Trọng lượng quy đổi | D×R×C / hệ số chia | Chọn hộp, cước |
| Số người cao điểm | ⌈Đơn × giờ/đơn / giờ hữu ích⌉ | Kế hoạch nhân lực |
| Giảm thời gian từ tăng năng suất x | $1 - 1/(1+x)$ | Lập hoàn vốn đúng |
| Hoàn vốn (tháng) | Đầu tư / Lợi ích thuần năm × 12 | Quyết định đầu tư |

### Thuật ngữ nhanh

| Thuật ngữ | Nghĩa |
|-----------|-------|
| ASN (Advance Shipping Notice) | Thông báo trước lô hàng sắp đến |
| Dock-to-stock | Thời gian từ khi xe đến đến khi hàng sẵn sàng bán |
| Cut-off | Giờ chốt đơn để kịp chuyến giao |
| SKU | Đơn vị hàng hóa được quản lý riêng |
| Honeycombing | Chỗ trống lãng phí do ô chỉ đầy một phần mà không dùng cho hàng khác được |
| Put-away | Đưa hàng đã nhận vào vị trí lưu |
| Cycle count | Kiểm đếm luân phiên |

---

*Tài liệu tham khảo: De Koster, R., Le-Duc, T., & Roodbergen, K. J. (2007), "Design and control of warehouse order picking: A literature review", EJOR 182(2); Heskett, J. L. (1963), "Cube-per-order index - a key to warehouse stock location", Transportation and Distribution Management; Ratliff, H. D. & Rosenthal, A. S. (1983), "Order-picking in a rectangular warehouse", Operations Research 31(3); Bartholdi, J. J. & Eisenstein, D. D. (1996), "A production line that balances itself", Operations Research 44(1); Bartholdi & Hackman, "Warehouse & Distribution Science" (sách trực tuyến miễn phí); DeHoratius, N. & Raman, A. (2008), "Inventory record inaccuracy: An empirical analysis", Management Science 54(4); Little, J. D. C. (1961), "A proof for the queuing formula L = λW", Operations Research 9(3); [OSHA, phát biểu 2026 về an toàn xe nâng](https://www.osha.gov/news/speeches/20260609); các nguồn case nêu tại mục III. Số liệu giá và quy định truy cập tháng 12/2026, cần đối chiếu lại trước khi sử dụng.*
