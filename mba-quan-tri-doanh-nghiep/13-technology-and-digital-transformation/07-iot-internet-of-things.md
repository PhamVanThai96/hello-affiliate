# 07. Internet vạn vật (IoT) - Ứng dụng trong vận hành doanh nghiệp

> **Mục tiêu**: Giúp chủ SME hiểu IoT như một hệ thống "đo - truyền - quyết định - hành động", chọn đúng bài toán vận hành (hiệu suất máy, bảo trì, chuỗi lạnh, phương tiện), tính được lợi ích và chi phí trọn vòng đời trước khi mua cảm biến, và không biến thiết bị kết nối thành lỗ hổng an ninh.

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist IoT tổng hợp

Liên kết trong thư mục: [Chiến lược chuyển đổi số](01-digital-transformation-strategy.md) · [Điện toán đám mây](02-cloud-computing.md) · [AI/ML](03-ai-ml-for-business.md) · [An ninh mạng](05-cybersecurity.md) · [Tự động hóa & RPA](08-automation-and-rpa.md)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà IoT giải quyết

Nhiều quyết định vận hành đang dựa trên dữ liệu **thiếu, trễ hoặc do người ghi tay**:

- Máy ép dừng 40 phút giữa ca, cuối ca tổ trưởng ghi "trục trặc nhỏ".
- Kho lạnh tăng lên -8°C lúc 2 giờ sáng, 6 giờ mới có người mở cửa và phát hiện.
- Xe tải giao hàng lạnh tắt máy lạnh khi chờ bốc dỡ, không ai biết cho đến khi khách trả hàng.

IoT (Internet of Things) giải quyết bằng cách để **vật thể tự báo trạng thái** của nó. Giá trị không nằm ở dữ liệu, mà ở **hành động sớm hơn hoặc đúng hơn** mà dữ liệu cho phép. Vì vậy logic kiểm tra một dự án IoT là:

```
 Đo được gì?  ->  Ai nhận tin?  ->  Họ làm gì khác đi?  ->  Tiết kiệm/kiếm được bao nhiêu?
     |                 |                    |                          |
 cảm biến          cảnh báo/             quy trình                 tiền (VND/năm)
                   dashboard             xử lý (SOP)
```

Đứt ở bất kỳ mắt xích nào thì dự án chỉ tạo ra biểu đồ đẹp.

### 1.2. Định nghĩa và phân biệt

**IoT**: mạng lưới thiết bị vật lý có cảm biến/bộ chấp hành, định danh và khả năng kết nối, để thu thập dữ liệu và/hoặc điều khiển từ xa qua mạng.

| Khái niệm | Trọng tâm | Ví dụ |
|---|---|---|
| M2M (Machine to Machine) | Hai thiết bị nói chuyện trực tiếp, thường đóng | Máy bán hàng gửi SMS hết hàng |
| SCADA/PLC | Điều khiển và giám sát công nghiệp tại chỗ, thời gian thực | Dây chuyền nhà máy nước |
| IoT | Kết nối rộng qua IP, dữ liệu gom về nền tảng để phân tích | Cảm biến kho lạnh đẩy lên đám mây |
| IIoT (Industrial IoT) | IoT trong công nghiệp, yêu cầu độ tin cậy/an toàn cao | Theo dõi rung động động cơ |
| Digital Twin (bản sao số) | Mô hình số cập nhật theo dữ liệu thật | Mô phỏng một máy nén đang chạy |

### 1.3. Nguồn gốc và bối cảnh

- Thuật ngữ "Internet of Things" thường được ghi nhận do **Kevin Ashton** dùng năm **1999** khi làm dự án RFID chuỗi cung ứng tại Procter & Gamble (MIT Auto-ID Center sau đó phát triển ý tưởng).
- Trước đó đã có các thử nghiệm kết nối máy bán nước ở đại học Carnegie Mellon đầu thập niên 1980 (giai thoại phổ biến, chi tiết chưa kiểm chứng trong tài liệu này).
- Ý tưởng cũ (SCADA, M2M) trở nên khả thi với SME nhờ: cảm biến và vi điều khiển rẻ, mạng di động/Wi-Fi/LPWAN phủ rộng, và đám mây tính tiền theo mức dùng ([02-cloud-computing.md](02-cloud-computing.md)).

**Quy mô**: IoT Analytics (báo cáo xuân 2026, ước tính của hãng nghiên cứu) đưa ra khoảng **21 tỷ** kết nối IoT năm 2025 và dự báo **23,8 tỷ** cuối 2026, **37,9 tỷ** năm 2030. Các bản cập nhật trước đó dự báo cao hơn, tức là chính nguồn này đã **hạ kỳ vọng**; hãy xem đây là xu hướng, không phải con số chính xác.

### 1.4. Bằng chứng: hứa hẹn và thực tế

- Khảo sát của **Cisco (2017, 1.845 người ra quyết định ở Mỹ, Anh, Ấn Độ)**: khoảng 60% sáng kiến IoT dừng ở giai đoạn thử nghiệm (Proof of Concept) và chỉ 26% doanh nghiệp có một sáng kiến họ coi là thành công hoàn toàn. Lưu ý: khảo sát do nhà cung cấp thực hiện, cũ, và dựa trên tự đánh giá; dùng làm cảnh báo, không phải tỷ lệ thất bại của Việt Nam.
- **Bảo trì dự đoán** không tự động có lãi: McKinsey lưu ý cảnh báo giả (false positive) thường là yếu tố ăn mất lợi ích, và giám sát theo tình trạng (condition-based maintenance) đôi khi hợp lý hơn dự đoán phức tạp.

**Giới hạn của chính khung IoT** (phê bình cần biết):

1. Đo được không có nghĩa là quan trọng. Người ta hay đo cái dễ đo.
2. Cảm biến cũng hỏng, lệch chuẩn, hết pin; dữ liệu sai dẫn đến hành động sai.
3. Chi phí ẩn (lắp đặt, tích hợp, người xử lý cảnh báo, hiệu chuẩn) thường lớn hơn tiền phần cứng.
4. Mỗi thiết bị kết nối là một điểm có thể bị tấn công.

---

## II. Chi tiết từng thành phần

### 2.1. Kiến trúc nhiều lớp

```
  [5] Ứng dụng & hành động   dashboard, cảnh báo Zalo/SMS, phiếu công việc, ERP
              ^                        |
  [4] Nền tảng dữ liệu        lưu trữ, quy tắc, phân tích, quản lý thiết bị
              ^                        | lệnh điều khiển
  [3] Kết nối mạng            Wi-Fi / Ethernet / LoRaWAN / NB-IoT / 4G-5G
              ^                        v
  [2] Cổng kết nối/biên       gateway, PLC, máy tính nhỏ (lọc, đệm khi mất mạng)
              ^                        v
  [1] Thiết bị                cảm biến (đo)  +  bộ chấp hành (bật/tắt, đóng van)
  ====== Xuyên suốt: định danh thiết bị, mã hóa, cập nhật phần mềm, phân quyền ======
```

**Tại sao phải chia lớp?** Để thay được một lớp mà không đập cả hệ thống. Nếu cảm biến chỉ gửi được vào đúng một ứng dụng của một nhà cung cấp, bạn bị **khóa nhà cung cấp** (vendor lock-in).

### 2.2. Cảm biến: đo gì, để quyết định gì

| Cảm biến | Đo | Quyết định phục vụ | Lỗi hay gặp |
|---|---|---|---|
| Nhiệt độ/độ ẩm | Kho lạnh, xe lạnh, nhà xưởng | Xử lý sự cố, chứng minh điều kiện bảo quản | Đặt ngay cửa gió nên đọc lạc quan |
| Cảm biến dòng điện (CT) | Máy chạy/dừng/quá tải | Đếm dừng máy, OEE | Không phân biệt "chạy không tải" nếu ngưỡng sai |
| Rung động | Ổ bi, động cơ, bơm | Bảo trì theo tình trạng | Gắn lỏng gây tín hiệu nhiễu |
| Áp suất/lưu lượng | Khí nén, nước, gas | Phát hiện rò rỉ | Cần hiệu chuẩn định kỳ |
| Cảm biến đếm/quang | Sản lượng | Hiệu suất, tồn kho bán thành phẩm | Đếm trùng khi sản phẩm rung |
| GPS + nhiên liệu | Phương tiện | Lộ trình, chống thất thoát | Đụng quyền riêng tư người lái |
| Cửa mở/đóng | Kho, tủ | Phát hiện quên đóng | Pin yếu, gắn sai khe |
| Công tơ thông minh | Điện năng theo thiết bị | Cắt đỉnh, tìm máy tốn điện | Không tách được tải nếu lắp ở tổng |

**Nguyên tắc chọn**: xuất phát từ *quyết định cần ra*, suy ra *đại lượng*, rồi mới chọn cảm biến, độ chính xác và tần suất đo.

### 2.3. Kết nối: chọn theo khoảng cách, pin, lượng dữ liệu

| Công nghệ | Tầm điển hình | Pin | Dữ liệu | Phù hợp | Cần lưu ý |
|---|---|---|---|---|---|
| Ethernet (dây) | Trong nhà | Cấp nguồn | Cao | Máy cố định, camera | Kéo dây tốn công |
| Wi-Fi | Vài chục mét | Tốn | Cao | Văn phòng, cửa hàng | Kho kim loại dễ mất sóng |
| Bluetooth LE | Ngắn | Rất tiết kiệm | Thấp | Đeo, thẻ định vị | Cần gateway gần |
| Zigbee/Thread | Mạng lưới ngắn | Tiết kiệm | Thấp | Tòa nhà, chiếu sáng | Tương thích giữa hãng |
| LoRaWAN | Xa (hàng km, tùy địa hình) | Rất tiết kiệm | Rất thấp | Nông nghiệp, khu công nghiệp | Phải tự có gateway/mạng |
| NB-IoT / LTE-M | Theo sóng di động | Tiết kiệm | Thấp - vừa | Công tơ, cảm biến rải rác | Phụ thuộc vùng phủ nhà mạng, phí SIM |
| 4G/5G | Theo sóng di động | Tốn | Cao | Xe, camera di động | Phí dữ liệu |

**Lưu ý Việt Nam (cần đối chiếu văn bản hiện hành):**

- **2G đã tắt** trên toàn quốc từ giữa tháng 9/2026 (công bố 15/9/2026; một số nguồn ghi hiệu lực từ 0 giờ ngày 16/9). Các thiết bị định vị, máy tính tiền, tủ báo động dùng SIM 2G mua trước đây cần được kiểm tra và thay. Hỏi nhà cung cấp rõ thiết bị dùng 4G/LTE-M/NB-IoT.
- **LoRa/LPWAN 920-923 MHz**: thiết bị cự ly ngắn thuộc diện miễn giấy phép tần số chỉ khi đúng điều kiện công suất, quy chuẩn (tham chiếu Thông tư 08/2021/TT-BTTTT, được sửa đổi bởi Thông tư 01/2025; QCVN 122:2020/BTTTT). Đừng mua gateway nhập khẩu cấu hình băng tần nước khác (ví dụ 868 MHz) rồi dùng luôn.

### 2.4. Xử lý tại biên (edge) hay đám mây, và giao thức

- **Biên**: phản ứng nhanh (ngắt máy, mở van), vẫn chạy khi mất mạng, gửi ít dữ liệu hơn.
- **Đám mây**: lưu lịch sử, so sánh nhiều địa điểm, quản lý thiết bị từ xa.
- Quy tắc thực dụng: **an toàn và điều khiển ở biên; phân tích xu hướng ở mây**.
- **MQTT** (publish/subscribe, nhẹ) phổ biến cho thiết bị; **HTTP** đơn giản nhưng nặng hơn; **OPC UA/Modbus** hay gặp trên PLC, máy công nghiệp cũ.

**Tại sao tần suất đo quyết định chi phí?** Với 200 cảm biến, mỗi tin 100 byte, tháng 30 ngày:

| Chu kỳ gửi | Số tin/cảm biến/tháng | Tổng dữ liệu 200 cảm biến |
|---|---:|---:|
| 1 giây | 2.592.000 | 51,84 GB |
| 1 phút | 43.200 | 0,864 GB |
| 10 phút | 4.320 | 0,0864 GB |

(Chưa tính phần đầu gói và mã hóa, nên thực tế cao hơn.) Đo 1 giây một lần cho nhiệt độ kho gần như luôn lãng phí: nhiệt độ kho thay đổi theo phút.

### 2.5. Tuổi thọ pin: tính trước khi mua

Vì sao cảm biến "pin 5 năm" lại hết sau 6 tháng? Vì con số quảng cáo gắn với một chu kỳ gửi cụ thể. Công thức gần đúng:

$$I_{tb} = I_{ngủ} + \frac{I_{phát} \times t_{phát} \times n}{3600}, \qquad T_{năm} = \frac{C \times \eta}{I_{tb} \times 8760}$$

- $I_{ngủ}$: dòng khi ngủ (mA); $I_{phát}$: dòng khi phát (mA); $t_{phát}$: giây mỗi lần phát; $n$: số lần phát mỗi giờ.
- $C$: dung lượng pin (mAh); $\eta$: phần dung lượng dùng được.

Ví dụ (giả định minh họa: 2.400 mAh, $\eta$ = 0,8; ngủ 0,01 mA; phát 40 mA trong 2 giây):

| Chu kỳ gửi | Dòng trung bình | Tuổi thọ lý thuyết |
|---|---:|---:|
| 1 phút | 1,343 mA | 0,16 năm (khoảng 2 tháng) |
| 10 phút | 0,143 mA | 1,53 năm |
| 60 phút | 0,032 mA | 6,80 năm |

Thực tế còn thấp hơn do pin tự xả, nhiệt độ thấp và sóng yếu (phát lại). Trong kho đông nên chọn pin chịu lạnh hoặc cấp nguồn.

### 2.6. OEE - Hiệu suất thiết bị tổng thể

**Tại sao cần?** Nhìn "máy chạy gần cả ngày" không cho biết vốn đầu tư máy đang sinh ra bao nhiêu sản phẩm tốt. OEE tách tổn thất thành ba nhóm để biết sửa ở đâu. Chỉ số gắn với **Total Productive Maintenance (TPM)**, phát triển tại Nhật (Japan Institute of Plant Maintenance); **Seiichi Nakajima** được xem là người hệ thống hóa OEE và "6 tổn thất lớn" khoảng đầu thập niên 1970.

$$OEE = A \times P \times Q$$

$$A = \frac{\text{Thời gian chạy}}{\text{Thời gian kế hoạch}}, \quad P = \frac{\text{Chu kỳ chuẩn} \times \text{Sản lượng}}{\text{Thời gian chạy}}, \quad Q = \frac{\text{Sản phẩm tốt}}{\text{Sản lượng}}$$

| Nhóm | 6 tổn thất lớn | IoT đo bằng |
|---|---|---|
| Sẵn sàng (A) | Hỏng máy; thay khuôn/chỉnh máy | Cảm biến dòng, tín hiệu PLC, mã lý do dừng |
| Hiệu suất (P) | Dừng vặt; chạy chậm hơn chuẩn | Đếm chu kỳ |
| Chất lượng (Q) | Phế phẩm khi ổn định; phế phẩm khi khởi động | Đếm lỗi, camera kiểm tra |

**Ví dụ (giả định minh họa)**: ca kế hoạch 480 phút; dừng do hỏng 55 phút; thay khuôn 35 phút; chu kỳ chuẩn 0,5 phút/sản phẩm; làm được 620, trong đó 25 phế phẩm.

1. Thời gian chạy = 480 - 55 - 35 = **390 phút**.
2. A = 390 / 480 = **81,25%**.
3. P = 0,5 × 620 / 390 = **79,49%**.
4. Q = (620 - 25) / 620 = **95,97%**.
5. OEE = 0,8125 × 0,7949 × 0,9597 = **61,98%**.

Kiểm tra chéo: sản phẩm tốt × chu kỳ chuẩn / thời gian kế hoạch = 595 × 0,5 / 480 = 61,98%.

**Phê bình**: con số "OEE 85% là đẳng cấp thế giới" bắt nguồn từ bối cảnh công nghiệp ô tô Nhật thập niên 1970; đừng lấy làm mục tiêu cho mọi ngành (xưởng đổi mẫu liên tục khác hẳn dây chuyền một sản phẩm). OEE cũng có thể bị "làm đẹp" bằng cách đổi thời gian kế hoạch hoặc chu kỳ chuẩn. Theo lý thuyết ràng buộc ([09-theory-of-constraints.md](../6-operations-management/09-theory-of-constraints.md)), nâng OEE máy **không phải nút thắt** có thể chỉ tạo thêm tồn kho.

### 2.7. Bốn chiến lược bảo trì và bài toán cảnh báo giả

| Chiến lược | Khi nào sửa | Ưu | Nhược | Hợp với |
|---|---|---|---|---|
| Chạy đến hỏng (Run-to-failure) | Hỏng rồi sửa | Không tốn giám sát | Dừng đột ngột | Thiết bị rẻ, có dự phòng |
| Phòng ngừa theo lịch (TBM) | Định kỳ | Dễ lập kế hoạch | Thay thừa | Hao mòn đều theo giờ chạy |
| Theo tình trạng (CBM) | Chỉ số vượt ngưỡng | Sát thực tế | Cần cảm biến, ngưỡng tốt | Máy quan trọng, có dấu hiệu trước hỏng |
| Dự đoán (PdM) | Mô hình dự báo | Lập kế hoạch sớm | Cần dữ liệu lỗi nhiều | Đội máy lớn, hỏng đắt |

**Vì sao cảnh báo giả là vấn đề toán học, không chỉ kỹ thuật?** Hỏng hóc là sự kiện hiếm. Giả sử mỗi tuần xác suất một máy sắp hỏng là 2/52 = 3,85%; hệ thống bắt được 80% ca thật (độ nhạy) và đúng 95% khi máy bình thường (độ đặc hiệu):

$$P(\text{hỏng} \mid \text{cảnh báo}) = \frac{se \cdot p}{se \cdot p + (1-sp)(1-p)} = 39\%$$

Tức là **6 trên 10 cảnh báo là giả**. Với độ đặc hiệu 99%, độ chính xác lên 76%; với 90%, tụt còn 24%. Đội bảo trì bị báo sai liên tục sẽ bắt đầu bỏ qua cảnh báo.

**So sánh kinh tế (giả định minh họa)**: 8 máy, mỗi máy 2 lần hỏng/năm. Hỏng đột ngột: dừng 10 giờ × 2,5 triệu + phụ tùng 12 triệu. Sửa có kế hoạch: 3 giờ × 2,5 triệu + 7 triệu. Mỗi cảnh báo giả: kiểm tra 1 giờ + 0,5 triệu.

| Phương án | Tỷ lệ bắt được lỗi | Cảnh báo giả/máy/năm | Chi phí bảo trì + dừng (triệu/năm) | Tiết kiệm sau phí vận hành 43,2 triệu |
|---|---:|---:|---:|---:|
| Chạy đến hỏng | 0% | 0 | 592 | (gốc) |
| Theo lịch (giả định giảm 50% hỏng, 4 lần bảo dưỡng/năm) | - | - | 552 | chưa trừ phí |
| CBM tốt | 80% | 1 | 328 | **+220,8** |
| CBM trung bình | 60% | 2 | 424 | **+124,8** |
| CBM nhiễu | 60% | 8 | 568 | **-19,2** |
| CBM kém | 30% | 8 | 676 | **-127,2** |

Cùng phần cứng, lãi hay lỗ tùy **chất lượng cảnh báo**. Đo độ chính xác trong thử nghiệm trước khi nhân rộng.

### 2.8. Chuỗi lạnh và thiết kế cảnh báo

Chuỗi lạnh là nơi IoT thường dễ chứng minh giá trị vì thiệt hại một lần lớn và hậu quả pháp lý/uy tín rõ. Ba nguyên tắc:

1. **Ngưỡng + thời gian trễ**: cảnh báo khi nhiệt vượt ngưỡng liên tục N phút (tránh báo giả khi mở cửa xuất hàng).
2. **Leo thang**: người trực 1 không xác nhận sau 10 phút thì gọi người 2, rồi quản lý.
3. **Hành động viết sẵn**: chuyển hàng sang kho dự phòng, gọi thợ lạnh, cô lập lô, ghi biên bản.

Ngành dược, vắc xin có yêu cầu riêng: Thông tư 36/2018/TT-BYT về thực hành tốt bảo quản thuốc (GSP, được hợp nhất trong VBHN 12/2025/VBHN-BYT) và Thông tư 13/2026/TT-BYT về tiêm chủng (vắc xin, thiết bị theo danh mục WHO tiền thẩm định tại trạm y tế). Đối chiếu văn bản hiện hành và hỏi người phụ trách chất lượng; đừng coi dashboard tự làm là đã "đạt chuẩn".

### 2.9. TCO, ROI, NPV, hoàn vốn

$$TCO_n = CAPEX + \sum_{t=1}^{n}\frac{OPEX_t}{(1+r)^t}, \qquad NPV = -CAPEX + \sum_{t=1}^{n}\frac{B_t - OPEX_t}{(1+r)^t}$$

$$\text{Hoàn vốn (tháng)} = \frac{CAPEX}{B - OPEX}\times 12$$

Giải thích: NPV trừ giá trị thời gian của tiền (xem [01-time-value-of-money.md](../3-financial-management/01-time-value-of-money.md)); hoàn vốn dễ hiểu nhưng bỏ qua dòng tiền sau điểm hoàn vốn. $B$ phải là **lợi ích tăng thêm thực sự**: thiệt hại tránh được so với tình trạng hiện tại, không phải tổng thiệt hại.

Các dòng chi phí thường bị quên: khảo sát, lắp đặt, kéo nguồn; tích hợp ERP/kế toán; phí SIM và nền tảng; hiệu chuẩn; thay pin, thiết bị hỏng; **giờ công người trực cảnh báo**; đào tạo lại; chi phí rời nhà cung cấp.

### 2.10. Nền tảng và khóa nhà cung cấp

- **Ví dụ giá đám mây (tham khảo, có thể thay đổi; trang giá AWS IoT Core, tra 12/2026)**: kết nối $0,08 cho 1 triệu phút; bản tin MQTT/HTTP $1 cho 1 triệu tin (1 tỷ tin đầu, ví dụ tại Ireland). 200 cảm biến gửi mỗi phút: 8,64 triệu tin ≈ $8,64 cộng kết nối $0,69, tổng khoảng **$9,33/tháng (khoảng $112/năm)**, chưa gồm lưu trữ, xử lý và dashboard. Kết luận: tiền nhắn tin thường rất nhỏ so với phần cứng, tích hợp và con người.
- **Azure IoT Hub** tính theo đơn vị (unit) với hạn mức tin mỗi ngày (bậc S1: 400.000 tin/ngày/unit); tra giá theo vùng.
- **Bài học khóa nhà cung cấp**: Google công bố (8/2022) ngừng dịch vụ **Cloud IoT Core** từ ngày 16/8/2023, khách hàng phải chuyển đổi. Ngay cả hãng lớn cũng có thể rút sản phẩm.
- Hỏi trước khi ký: xuất dữ liệu được định dạng gì; thiết bị có dùng giao thức chuẩn (MQTT, Modbus) và đổi được máy chủ không; nhà cung cấp ngừng dịch vụ thì thiết bị còn chạy cục bộ không.

### 2.11. Bảo mật thiết bị

Thiết bị IoT thường yếu vì: mật khẩu mặc định, hiếm khi cập nhật, đặt ngoài tầm mắt, chung mạng với máy tính kế toán. Khung tham chiếu:

- **ETSI EN 303 645** (IoT tiêu dùng; phiên bản V3.1.3, 9/2024): không dùng mật khẩu mặc định chung, có cơ chế nhận báo lỗ hổng, giữ phần mềm cập nhật...
- **NIST SP 800-82 Rev. 3** (9/2023): an ninh công nghệ vận hành (OT: PLC, máy sản xuất). NIST đã công bố bản nháp Rev. 4 để lấy ý kiến (2026).
- **EU Cyber Resilience Act**: nghĩa vụ báo cáo lỗ hổng/sự cố của nhà sản xuất áp dụng từ 11/9/2026; phần lớn yêu cầu sản phẩm từ 11/12/2027. Doanh nghiệp Việt bán thiết bị/sản phẩm số sang EU cần rà soát.
- **Camera IP tại Việt Nam**: yêu cầu an ninh mạng theo QCVN 11:2026/BCA (Thông tư 48/2026/TT-BCA, hiệu lực từ 1/7/2026 theo tóm tắt đã tra, thay QCVN 135:2024/BTTTT). Hỏi nhà bán chứng nhận hợp quy.

**Tối thiểu cho SME**: (1) đổi toàn bộ mật khẩu mặc định; (2) VLAN/mạng riêng cho thiết bị, không chung mạng kế toán; (3) không mở cổng thiết bị ra Internet, truy cập từ xa qua VPN; (4) kiểm kê thiết bị, phiên bản firmware; (5) lịch cập nhật; (6) mua từ nhà cung cấp cam kết thời gian hỗ trợ cập nhật. Chi tiết ứng cứu sự cố: [05-cybersecurity.md](05-cybersecurity.md).

### 2.12. Dữ liệu cá nhân và pháp lý Việt Nam (cần đối chiếu văn bản hiện hành, không phải tư vấn pháp lý)

| Văn bản | Liên quan IoT | Hiệu lực |
|---|---|---|
| Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 và Nghị định 356/2025/NĐ-CP | GPS lái xe, camera, thẻ ra vào, thiết bị đeo | 1/1/2026 |
| Luật An ninh mạng 116/2025/QH15 | Bảo vệ hệ thống thông tin | 1/7/2026 |
| Luật Công nghiệp công nghệ số 71/2025/QH15 | Khung phát triển công nghiệp công nghệ số | 1/1/2026 (một số điều sớm hơn) |

Nguyên tắc thực hành: thông báo cho nhân viên đo gì, để làm gì, ai xem, lưu bao lâu; chỉ thu dữ liệu cần thiết. Xem [07-data-privacy.md](../9-business-law-and-ethics/07-data-privacy.md).

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Rolls-Royce - "Power-by-the-Hour" và giám sát tình trạng động cơ

#### Bối cảnh

Theo thông cáo kỷ niệm 50 năm của Rolls-Royce (2012), mô hình "Power-by-the-Hour" được đưa ra năm 1962 cho động cơ Viper trên máy bay phản lực kinh doanh: khách trả theo giờ bay thay vì trả cho mỗi lần sửa. Sau này dịch vụ TotalCare tính phí cố định theo giờ bay, đi kèm giám sát tình trạng động cơ (Engine Health Monitoring) bằng cảm biến trên động cơ.

#### Dữ liệu công khai

- Theo tạp chí Ingenia, hệ thống ghi khoảng 20-30 thông số kỹ thuật, nhiều lần trong mỗi chuyến bay.
- Trang Rolls-Royce (2026) nói đội ngũ phân tích khoảng 5 triệu điểm dữ liệu mỗi ngày từ đội động cơ Trent.
- Đây là số liệu do doanh nghiệp tự công bố; không có đánh giá độc lập trong tài liệu này.

#### Phân tích từng bước

1. **Vấn đề khách hàng**: hãng bay muốn máy bay bay được và chi phí dự đoán được, không muốn "mua sửa chữa".
2. **Xung đột lợi ích**: bán theo lần sửa thì nhà cung cấp được lợi khi động cơ hỏng. Tính theo giờ bay thì chỉ có lợi khi động cơ chạy tốt.
3. **Vai trò IoT**: cảm biến là điều kiện để nhà cung cấp chấp nhận rủi ro đó, vì họ thấy được tình trạng và lên lịch bảo dưỡng sớm.
4. **Chuyển đổi mô hình kinh doanh**: từ bán sản phẩm sang bán kết quả (xem [Đổi mới mô hình kinh doanh](../11-enterpreneurship-and-innovation/03-business-model-innovation.md)).

**Minh họa logic kinh tế cho quy mô SME (giả định minh họa, không phải số của Rolls-Royce)**: nhà cung cấp máy nén khí cho thuê với giá 60.000 đ/giờ, máy chạy 4.000 giờ/năm, doanh thu 240 triệu/năm.

| Khoản | Không giám sát | Có giám sát |
|---|---:|---:|
| Bảo dưỡng và phụ tùng | 150 | 110 |
| Đền bù dừng máy (30 triệu/lần) | 3 lần = 90 | 1 lần = 30 |
| Chi phí giám sát | 0 | 15 |
| **Tổng chi phí** | 240 | 155 |
| **Lãi trước chi phí khác** | 0 | **85** |

#### Diễn giải kinh doanh

Cảm biến không tạo doanh thu trực tiếp; nó **giảm phương sai** chi phí, nhờ đó nhà cung cấp định giá được cam kết. Không có dữ liệu, hợp đồng theo giờ là đánh bạc.

#### Bài học và hành động

- Nếu bạn bán thiết bị (máy lọc nước, máy pha cà phê, máy phát), hãy hỏi: có thể bán **thời gian hoạt động** hoặc **đầu ra** thay vì bán máy?
- Trước khi cam kết SLA, thu thập dữ liệu hỏng hóc ít nhất vài tháng và thử trên một nhóm khách nhỏ.
- Ghi rõ quyền dữ liệu trong hợp đồng: ai sở hữu dữ liệu từ thiết bị đặt tại nhà khách.

### 3.2. Case study thất bại (hoặc chưa đạt kỳ vọng): GE Digital và nền tảng Predix (2013-2018)

#### Bối cảnh

GE công bố **Predix**, nền tảng phần mềm cho Internet công nghiệp (2013), với tham vọng trở thành một trong những công ty phần mềm lớn (mục tiêu "top 10 phần mềm" vào 2020 được báo chí ghi nhận).

#### Dữ liệu công khai (Reuters, 28/8/2017 và báo chí)

- GE ngân sách thêm 700 triệu USD cho chi tiêu số trong 2017, tổng **2,1 tỷ USD**; lãnh đạo cho rằng đó có thể là đỉnh.
- Đơn hàng Predix nửa đầu 2017 tăng 24% lên 2,3 tỷ USD.
- Mục tiêu doanh thu số 2020 đổi thành **12 tỷ USD** theo định nghĩa mới (bỏ khoảng 3 tỷ phần cứng), so với 15 tỷ trước đó theo định nghĩa cũ.
- GE từ bỏ kế hoạch tự xây trung tâm dữ liệu đám mây và dùng AWS, sau đó Azure.
- Sau khi đổi CEO, GE thu hẹp trọng tâm vào khách hàng sẵn có trong năng lượng, hàng không, dầu khí; báo chí đưa tin mục tiêu cắt 400 triệu USD chi phí GE Digital. Tháng 12/2018 GE đề xuất tách mảng IoT thành công ty riêng; Power Magazine sau đó đưa tin kế hoạch tách này bị gác lại.

#### Phân tích từng bước (diễn giải; không suy đoán động cơ nội bộ)

1. **Phạm vi**: làm đồng thời nền tảng, đám mây, ứng dụng và bán cho nhiều ngành mới.
2. **Build vs buy**: tự làm hạ tầng đám mây là đối đầu với các nhà cung cấp quy mô lớn; lãnh đạo GE Digital đã công khai nói đó không phải khoản đầu tư họ cạnh tranh được.
3. **Đầu tư đi trước nhu cầu**: chi hàng tỷ USD đòi hỏi doanh thu lặp lại lớn để bù.
4. **Thu hẹp**: quay về phục vụ cơ sở khách hàng đã lắp đặt thiết bị GE, nơi có sẵn dữ liệu và chuyên môn ngành.

Lưu ý: GE Digital vẫn tồn tại (nay thuộc GE Vernova). Đây là trường hợp **chiến lược nền tảng không đạt tham vọng ban đầu**, không phải "IoT công nghiệp vô dụng".

#### Diễn giải kinh doanh

Lợi thế của GE nằm ở **hiểu thiết bị của mình**, không tự động chuyển thành lợi thế làm nền tảng cho mọi ngành. Nền tảng đòi hỏi hiệu ứng mạng và hệ sinh thái lập trình viên (xem [04-ecommerce-and-platform-business.md](04-ecommerce-and-platform-business.md)).

#### Bài học và hành động

- SME: đừng tự xây nền tảng IoT khi có thể dùng dịch vụ có sẵn; hãy tập trung vào phần bạn hiểu hơn người khác.
- Đặt **cổng quyết định** (stage gate): chỉ rót thêm tiền khi chỉ số của giai đoạn trước đạt ngưỡng đã ghi trước.

### 3.3. Case study thất bại về bảo mật: botnet Mirai (2016)

#### Bối cảnh

Mirai là mã độc nhắm vào thiết bị IoT như router gia đình, camera mạng, đầu ghi hình. Tháng 10/2016, CISA (Mỹ) phát cảnh báo TA16-288A.

#### Dữ liệu công khai

- Theo CISA, Mirai thử một danh sách ngắn khoảng **62 cặp tên/mật khẩu mặc định** phổ biến.
- Tháng 12/2017, ba người nhận tội liên quan đến việc vận hành botnet; theo KrebsOnSecurity, lúc cao điểm botnet gồm hơn 300.000 thiết bị bị chiếm.
- Cuộc tấn công vào nhà cung cấp DNS Dyn (10/2016) khiến nhiều trang lớn gián đoạn; báo chí ước tính khoảng 100.000 thiết bị IoT tham gia. Một người nhận tội trong vụ Mirai không bị cáo buộc trực tiếp tham gia vụ Dyn (mã Mirai đã được phát tán công khai).

#### Phân tích từng bước

1. **Lỗ hổng**: mật khẩu mặc định không đổi.
2. **Phát tán**: thiết bị bị quét và lây tự động, chủ sở hữu thường không biết.
3. **Ngoại ứng** (externality): thiệt hại rơi lên bên thứ ba, nên người mua thiết bị rẻ có ít động lực bỏ công bảo mật (xem [05-externalities-and-public-goods.md](../8-ECONOMICS/05-externalities-and-public-goods.md)).
4. **Phản ứng chính sách**: đó là một lý do các chuẩn như ETSI EN 303 645 và luật như CRA đẩy trách nhiệm về nhà sản xuất.

#### Diễn giải kinh doanh

Camera giá rẻ trong cửa hàng có thể vừa là rủi ro lộ hình ảnh khách hàng, vừa là công cụ cho người khác tấn công.

#### Bài học và hành động

- Ngay tuần này: liệt kê camera, router, đầu ghi; đổi mật khẩu; tắt truy cập từ Internet nếu không cần; cập nhật firmware.
- Theo khuyến cáo CISA thời đó: khởi động lại có thể xóa mã độc trong bộ nhớ, nhưng phải đổi mật khẩu trước khi nối mạng lại, nếu không sẽ nhiễm lại.

### 3.4. Case study Việt Nam công khai: TH true MILK và vòng đeo cảm biến cho đàn bò

#### Bối cảnh

Trang trại của TH tại Nghĩa Đàn (Nghệ An) áp dụng công nghệ quản lý đàn của Afimilk (Israel). Theo VCCI, đàn bò được đeo chip cảm biến AfiTag/AfiCollar, dữ liệu truyền về phần mềm quản lý đàn Afifarm.

#### Dữ liệu công khai

- Theo VnExpress (bài chuyên đề về trang trại TH), hệ thống cảnh báo được viêm vú trước khoảng 4 ngày và máy vắt tự động từ chối vắt con đang có biểu hiện; bài cũng nêu quy mô 45.000 con khiến phát hiện động dục bằng mắt là không khả thi.
- Đây là thông tin từ doanh nghiệp/báo chí, **chưa có đánh giá độc lập** về hiệu quả kinh tế tại trang trại này.

#### Phân tích từng bước

1. **Vấn đề**: phát hiện động dục muộn kéo dài khoảng cách lứa đẻ; bệnh vú phát hiện muộn làm mất sữa và chi phí điều trị.
2. **Quy mô**: càng nhiều bò, quan sát thủ công càng không khả thi, nên chi phí cố định của hệ thống được chia nhỏ.
3. **Vòng phản hồi**: cảm biến đến cảnh báo đến hành động tự động/thú y. Đây là vòng kín, điều kiện để tạo giá trị.

**Ước tính cho một trang trại nhỏ hơn (giả định minh họa, KHÔNG phải số của TH)**: 300 bò; vòng đeo 2,8 triệu/con + gateway, phần mềm, lắp đặt 120 triệu (vốn đầu tư 960 triệu); phí vận hành 135 triệu/năm; lợi ích mỗi bò lấy theo khoảng €8 - €92/bò/năm (mức tăng lãi gộp) của một nghiên cứu mô phỏng tại Pháp (Bekara và cộng sự, 2017), quy đổi 30.000 đ/€. Hai giới hạn: nghiên cứu mô phỏng đàn 30-119 bò, khác đàn 300 bò ở đây; và tài liệu này chưa đọc toàn văn để biết khoản đó đã trừ chi phí thiết bị hay chưa (ở đây coi là chưa trừ).

| Lợi ích/bò/năm | Lợi ích đàn (triệu) | Ròng sau phí (triệu) | Hoàn vốn (tháng) | NPV 5 năm, 12% (triệu) |
|---|---:|---:|---:|---:|
| €8 | 72 | -63 | không hoàn vốn | -1.187 |
| €50 | 450 | 315 | 36,6 | +176 |
| €92 | 828 | 693 | 16,6 | +1.538 |

Điểm hòa vốn NPV cần khoảng **401 triệu/năm** lợi ích, tức khoảng **€45/bò/năm**.

#### Diễn giải kinh doanh

Tóm tắt của chính nghiên cứu đó cho thấy đầu tư có lãi ở khoảng hai phần ba tình huống (giá sữa cao, đàn lớn hoặc chỉ gắn thiết bị cho một phần đàn). Không có "ROI chuẩn"; phải tính theo trang trại.

#### Bài học và hành động

- Đo đường cơ sở (khoảng cách lứa đẻ, tỷ lệ viêm vú, sản lượng) trước khi lắp.
- Gắn thử một nhóm và so với nhóm đối chứng.
- Nông trại nhỏ có thể dùng dịch vụ thuê theo tháng hoặc hợp tác xã mua chung.

### 3.5. Case study SME Việt Nam (giả định minh họa): Công ty TNHH Thực phẩm Lạnh Hải Vân - giám sát chuỗi lạnh

#### Bối cảnh

Doanh nghiệp phân phối thủy sản và thịt đông lạnh tại Đà Nẵng: 3 kho lạnh, 4 xe tải lạnh, tồn kho trung bình khoảng 3,5 tỷ. Nhiệt độ ghi tay 3 lần/ngày. Toàn bộ số liệu dưới đây là giả định để minh họa phương pháp.

#### Bước 1: ước lượng tổn thất hiện tại (đơn vị triệu đồng/năm)

| Nguồn tổn thất | Cách tính | Tổn thất kỳ vọng |
|---|---|---:|
| Sự cố kho (lỗi máy nén, cửa hở) | 1,6 vụ × 180 | 288 |
| Sự cố xe lạnh | 6 vụ × 25 | 150 |
| Khách trả hàng/từ chối | Ước tính | 60 |
| Công ghi tay | 1,5 giờ × 365 ngày × 35.000 đ | 19,2 |
| **Tổng** | | **517,2** |

#### Bước 2: lợi ích tăng thêm (không phải tổng tổn thất)

| Nguồn | Giảm được (giả định) | Lợi ích/năm |
|---|---:|---:|
| Kho | 60% | 172,8 |
| Xe | 40% | 60,0 |
| Từ chối | 30% | 18,0 |
| Công ghi tay | 75% | 14,4 |
| **Tổng** | | **265,2** |

Vì sao không phải 100%? Cảm biến **phát hiện** chứ không **ngăn** máy nén hỏng; thiệt hại chỉ giảm khi có người phản ứng và có kho dự phòng.

#### Bước 3: chi phí

- CAPEX: 24 cảm biến × 1,8 = 43,2; 2 gateway × 6 = 12; 4 bộ theo dõi xe (4G) × 4,5 = 18; lắp đặt 20; tích hợp 30. **Tổng 123,2 triệu**.
- OPEX/năm: phí phần mềm 36; SIM 3,6; hiệu chuẩn 6; thay thế dự phòng 5,9; một phần công người phụ trách 24; xử lý cảnh báo giả 18. **Tổng 93,5 triệu**.

#### Bước 4: kết quả (chiết khấu 12%, 5 năm)

| Kịch bản | Lợi ích đạt | Ròng/năm | Hoàn vốn (tháng) | NPV (triệu) | IRR |
|---|---:|---:|---:|---:|---:|
| Đạt kế hoạch | 100% | 171,7 | 8,6 | +495,8 | 138% |
| Thận trọng | 60% | 65,6 | 22,5 | +113,4 | 45% |
| Yếu | 40% | 12,6 | 117 | -77,7 | âm |

- Điểm hòa vốn NPV: đạt khoảng **48%** lợi ích kế hoạch.
- TCO 5 năm: 590,5 triệu danh nghĩa; 460,1 triệu theo giá trị hiện tại.
- Nếu năm đầu chỉ đạt 50% lợi ích (đang học cách vận hành), NPV còn khoảng +377 triệu.

#### Bước 5: diễn giải

Dự án hấp dẫn nhưng **phụ thuộc giả định "giảm 60% thiệt hại kho"**. Nếu không ai trực đêm, lợi ích thật có thể rơi về mức 40% và dự án lỗ.

#### Bài học và hành động

1. Trước khi mua: kiểm tra lịch sử 24 tháng các vụ sự cố (biên bản, hóa đơn sửa, hàng hủy) để thay số giả định.
2. Thí điểm 1 kho + 1 xe trong 8 tuần; đo số cảnh báo đúng/giả và thời gian phản ứng.
3. Viết SOP leo thang và phân công trực trước khi bật cảnh báo.
4. Cổng quyết định: nhân rộng khi thời gian phản ứng trung vị dưới 30 phút và cảnh báo giả dưới 1 lần/kho/tuần.

### 3.6. Case study SME Việt Nam (giả định minh họa): Xưởng ép nhựa Minh Phát - OEE trước, bảo trì dự đoán sau

#### Bối cảnh

Xưởng tại Bình Dương, 8 máy ép, 2 ca/ngày, 300 ngày/năm. Chủ xưởng muốn "làm AI dự đoán hỏng máy". Toàn bộ số liệu là giả định.

#### Bước 1: đo trước, chưa mua AI

Lắp cảm biến dòng và nút chọn lý do dừng cho 1 máy trong 4 tuần. Dữ liệu trung bình một ca chính là ví dụ ở mục 2.6: **OEE 62%**, mất 90 phút/ca cho hỏng và thay khuôn, chạy chậm hơn chu kỳ chuẩn.

#### Bước 2: cải tiến không cần thuật toán

Giả sử chuẩn hóa thay khuôn (SMED) giảm thay khuôn từ 35 xuống 25 phút, sửa nguyên nhân hỏng lặp lại giảm 55 xuống 35 phút:

- Thời gian chạy = 480 - 35 - 25 = 420 phút, A = 87,5%.
- Nếu P lên 85%: sản lượng = 420 × 0,85 / 0,5 = 714; trừ 3% phế phẩm còn 693 tốt, OEE = **72,2%**.
- Tăng 98 sản phẩm tốt/ca so với 595. Nếu lãi đóng góp 1.500 đ/sản phẩm và **bán được hết**: 98 × 1.500 × 2 ca × 300 ngày = **88,2 triệu/năm/máy**.

Cảnh báo quan trọng: nếu máy này không phải nút thắt hoặc thị trường không mua thêm, lợi ích tiền mặt gần bằng 0.

#### Bước 3: thí điểm CBM cho 8 máy

Chi phí (giả định): vốn 127 triệu (8 bộ cảm biến × 9 triệu + gateway/tích hợp 55), phí 43,2 triệu/năm. Đợt đầu đặt ngưỡng quá nhạy: hệ thống báo giả khoảng 8 lần/máy/năm, chỉ bắt 60% lỗi. Theo bảng mục 2.7, tiết kiệm sau phí là **-19,2 triệu/năm** (lỗ). Đội bảo trì bắt đầu tắt thông báo.

#### Bước 4: điều chỉnh

Thêm thời gian trễ cảnh báo, ngưỡng riêng từng máy, ghi nhận kết quả mỗi cảnh báo (đúng/sai) để hiệu chỉnh. Nếu đạt 60% bắt lỗi và 2 cảnh báo giả/máy/năm: tiết kiệm **124,8 triệu/năm**, hoàn vốn 12,2 tháng, NPV 5 năm khoảng **+323 triệu**, IRR 95%. Nếu chỉ đạt 30% và 8 giả: NPV khoảng -586 triệu.

#### Diễn giải

Quick win là **hiện thị dừng máy và chuẩn hóa thay khuôn**. CBM chỉ đáng khi cảnh báo đủ tin cậy. "Bảo trì dự đoán bằng AI" là giai đoạn sau, khi đã có dữ liệu lỗi.

#### Bài học và hành động

- Đo độ chính xác cảnh báo trong thí điểm (đúng/tổng cảnh báo), đặt ngưỡng dừng trước.
- Thưởng theo phát hiện và sửa đúng, không theo "số cảnh báo đóng".
- Truyền thông rõ: cảm biến để cải tiến quy trình, không để chấm công lén (xem [07-change-management.md](../5-organizational-behavior/07-change-management.md)).

---

## IV. Ứng dụng cho SME

### 4.1. Chọn bài toán bằng bảng điểm

Chấm 1-5 mỗi tiêu chí; điểm = tổng có trọng số.

| Tiêu chí | Trọng số | Kho lạnh | Máy ép (OEE) | Theo dõi xe | Đèn văn phòng tự động |
|---|---:|---:|---:|---:|---:|
| Thiệt hại/lợi ích tiền lớn | 35% | 5 | 4 | 3 | 1 |
| Hành động rõ khi có tin | 25% | 5 | 3 | 3 | 4 |
| Dễ lắp và đo | 20% | 4 | 3 | 5 | 5 |
| Rủi ro (riêng tư, an ninh) thấp | 20% | 5 | 4 | 2 | 4 |
| **Điểm** | 100% | **4,80** | **3,55** | **3,20** | **3,15** |

(Điểm số là ví dụ; tự chấm lại theo thực tế.) Nguyên tắc: **một bài toán, một chủ sở hữu, một chỉ số**.

### 4.2. Lộ trình 6 bước

| Bước | Thời gian gợi ý | Đầu ra | Cổng quyết định |
|---|---|---|---|
| 1. Đo đường cơ sở thủ công | 2-4 tuần | Bảng tổn thất hiện tại | Có thiệt hại đủ lớn? |
| 2. Thiết kế hành động | 1 tuần | SOP cảnh báo, người trực | Ai xử lý lúc 2 giờ sáng? |
| 3. Thí điểm nhỏ | 6-10 tuần | Độ chính xác, thời gian phản ứng | Đạt ngưỡng đã ghi trước |
| 4. Tính lại ROI bằng số thật | 1 tuần | NPV, kịch bản | NPV dương ở kịch bản thận trọng |
| 5. Nhân rộng + tích hợp | 2-6 tháng | Đào tạo, hợp đồng bảo trì | Có người phụ trách vận hành |
| 6. Cải tiến | Liên tục | Xem xét ngưỡng hàng tháng | Gỡ cảm biến không ai dùng |

### 4.3. Mua sẵn, tự ghép, hay thuê dịch vụ

| Phương án | Khi nào | Ưu | Rủi ro |
|---|---|---|---|
| Giải pháp đóng gói (SaaS + thiết bị) | Bài toán phổ biến (kho lạnh, GPS xe) | Nhanh, ít kỹ thuật | Khóa nhà cung cấp |
| Tích hợp viên (system integrator) | Nhà máy, máy cũ, PLC | Chuyên môn tại chỗ | Chất lượng khác nhau |
| Tự ghép (ESP32, mã nguồn mở) | Có người kỹ thuật, thử nghiệm | Rẻ, linh hoạt | Phụ thuộc một người, bảo mật, không chứng nhận hợp quy |

### 4.4. Con người và đạo đức

- **GPS và camera**: nói trước mục đích, phạm vi giờ làm, người được xem, thời hạn lưu.
- **Cảnh báo quá tải**: mỗi người chỉ nhận cảnh báo họ xử lý được.
- **Phản ứng của nhân viên**: cảm giác bị giám sát làm dữ liệu bị né (rút phích, che cảm biến). Cho họ thấy lợi ích (ít bị gọi đêm, bớt ghi tay).

### 4.5. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Mua nền tảng trước khi chọn bài toán | Dashboard không ai xem | Bắt đầu từ quyết định |
| Không có đường cơ sở | Không chứng minh được lợi ích | Đo trước 2-4 tuần |
| Đo quá dày | Tốn pin, dữ liệu, tiền | Chu kỳ theo tốc độ biến động |
| Quên người trực cảnh báo | Biết sự cố mà vẫn hỏng | SOP leo thang |
| Giữ mật khẩu mặc định, chung mạng | Bị chiếm thiết bị | Mục 2.11 |
| Dùng thiết bị 2G cũ | Mất kết nối | Kiểm kê, thay thế |
| Tính lợi ích = toàn bộ tổn thất | ROI ảo | Ước lượng tỷ lệ giảm, có kịch bản |
| Quên hiệu chuẩn | Dữ liệu sai dẫn đến hành động sai | Lịch hiệu chuẩn, đối chiếu nhiệt kế chuẩn |

---

## V. Tools & Templates

### 5.1. Công cụ tham khảo (giá thay đổi; hỏi báo giá)

| Nhóm | Ví dụ | Ghi chú |
|---|---|---|
| Đám mây IoT | AWS IoT Core, Azure IoT Hub | Tính theo tin/đơn vị; xem 2.10 |
| Mã nguồn mở | ThingsBoard (Community), Node-RED, Mosquitto (MQTT) | Phần mềm miễn phí, chi phí ở vận hành và máy chủ |
| Dashboard | Grafana, Power BI, Looker Studio | Xem [09-kpi-dashboard-design.md](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md) |
| Thiết bị phổ biến | Cảm biến nhiệt tự ghi, bộ đo dòng CT, gateway LoRaWAN | Kiểm tra chứng nhận hợp quy, băng tần |
| Giải pháp Việt Nam | Nhà cung cấp GPS, kho lạnh, công tơ thông minh trong nước | Yêu cầu tham chiếu khách hàng và SLA |

Tiếp nối phần phân tích: [03-predictive-analytics.md](../10-data-analytics-and-business-intelligence/03-predictive-analytics.md) (dự báo), [05-capacity-planning.md](../6-operations-management/05-capacity-planning.md) (công suất), [02-quality-management.md](../6-operations-management/02-quality-management.md) (SPC cho dữ liệu cảm biến).

### 5.2. Mẫu "Phiếu yêu cầu dự án IoT" (1 trang)

```
Bài toán:            __________________ (một câu, gắn tiền)
Chủ sở hữu:          __________________
Chỉ số thành công:   ______ hiện tại ______ -> mục tiêu ______ sau ___ tuần
Đại lượng đo:        ______ độ chính xác ______ chu kỳ ______
Cảnh báo:            ngưỡng ______ kéo dài ___ phút -> ai ______ -> leo thang sau ___ phút
Hành động:           1) ______  2) ______  3) ______
Dữ liệu cá nhân:     có/không; mục đích; người xem; thời hạn lưu
Bảo mật:             mạng riêng [ ] đổi mật khẩu [ ] VPN [ ] cập nhật [ ]
Ngân sách 5 năm:     CAPEX ______  OPEX/năm ______
Tiêu chí DỪNG:       __________________
```

### 5.3. Script Python tính ROI theo kịch bản (chạy được, chỉ dùng thư viện chuẩn)

```python
def npv(rate, flows):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))

capex = 123.2          # trieu dong
opex = 93.456          # trieu dong/nam
benefit = 265.171875   # loi ich dat 100% ke hoach

for factor in (1.0, 0.6, 0.4):
    net = benefit * factor - opex
    flows = [-capex] + [net] * 5
    payback = capex / net * 12 if net > 0 else float("inf")
    print(f"{factor:.0%}: rong {net:.1f} | hoan von {payback:.1f} thang | NPV {npv(0.12, flows):.1f}")
```

Đây là số của case 3.5. Thay `capex`, `opex`, `benefit` bằng số của bạn.

### 5.4. Công thức Excel / Google Sheets

| Cần tính | Công thức (ví dụ ô) |
|---|---|
| OEE | `=(Run/Planned)*(Ideal*Count/Run)*(Good/Count)` |
| NPV | `=NPV(12%, C2:G2) - B2` (B2 là CAPEX dương) |
| IRR | `=IRR(B2:G2)` (B2 âm) |
| Hoàn vốn (tháng) | `=IF(Net>0, Capex/Net*12, "Không hoàn vốn")` |
| Độ chính xác cảnh báo | `=Cảnh_báo_đúng / Tổng_cảnh_báo` |
| Tỷ lệ tuân thủ nhiệt độ | `=COUNTIF(Range,"<=-18")/COUNT(Range)` |

---

## VI. Bài tập thực hành

### Bài 1 - OEE

Ca 450 phút; dừng hỏng 45 phút; thay mẫu 30 phút; chu kỳ chuẩn 1 phút/sản phẩm; làm 320, phế phẩm 16. Tính A, P, Q, OEE.

**Đáp án**: Thời gian chạy 375. A = 375/450 = 83,33%; P = 320/375 = 85,33%; Q = 304/320 = 95%; OEE = **67,56%** (kiểm tra: 304/450). Hành động: xem tổn thất lớn nhất theo phút (P mất 55 phút).

### Bài 2 - Cảnh báo giả

Xác suất sự cố thật 1%; độ nhạy 90%; độ đặc hiệu 98%. Một cảnh báo đúng với xác suất bao nhiêu?

**Đáp án**: 0,009 / (0,009 + 0,0198) = **31,25%**. Tức khoảng 7/10 cảnh báo là giả; tăng độ đặc hiệu hoặc yêu cầu vượt ngưỡng kéo dài.

### Bài 3 - ROI cảm biến tủ cấp đông

Vốn 60 triệu; phí 30 triệu/năm; thiệt hại tránh được 80 triệu/năm; 3 năm; chiết khấu 10%. Tính hoàn vốn và NPV.

**Đáp án**: Ròng 50 triệu/năm; hoàn vốn **14,4 tháng**; NPV = -60 + 50 × 2,4869 = **+64,3 triệu**. Phải kiểm tra độ nhạy: nếu tránh được chỉ 50 triệu, ròng 20 triệu, NPV âm (-10,3 triệu).

### Bài 4 - Tuổi thọ pin

Dùng giả định mục 2.5 nhưng gửi mỗi 5 phút.

**Đáp án**: $I_{tb}$ = 0,01 + 40 × 2 × 12 / 3600 = 0,277 mA; tuổi thọ = 1.920 / 0,277 / 8.760 = **0,79 năm**. Muốn hơn 2 năm: giãn chu kỳ (chỉ gửi ngay khi vượt ngưỡng) hoặc cấp nguồn.

### Bài 5 - Chọn chiến lược bảo trì

Máy bơm rẻ có máy dự phòng; lò nhiệt là nút thắt, hỏng mất 2 ngày sản xuất; dây curoa mòn đều theo giờ chạy.

**Đáp án gợi ý**: bơm: chạy đến hỏng; lò nhiệt: CBM (nhiệt, rung, dòng) và chuẩn bị phụ tùng; dây curoa: bảo trì theo giờ chạy.

### Bài 6 - Tình huống

Công ty giao hàng đang dùng 15 thiết bị định vị SIM 2G mua năm 2021, nay không còn tín hiệu. Lập kế hoạch 30 ngày.

**Đáp án gợi ý**: (1) kiểm kê thiết bị, loại SIM, hợp đồng; (2) xác nhận với nhà mạng và nhà bán; (3) thay bằng thiết bị 4G/LTE-M, yêu cầu xuất dữ liệu cũ; (4) cập nhật thông báo cho tài xế về dữ liệu thu thập theo quy định bảo vệ dữ liệu cá nhân; (5) thiết lập cảnh báo "mất tín hiệu quá 2 giờ" để phát hiện sớm lần sau.

---

## PHỤ LỤC: CHECKLIST IOT TỔNG HỢP

### A. Trước khi mua

- □ Viết được bài toán bằng một câu gắn với tiền
- □ Có đường cơ sở đo ít nhất 2-4 tuần
- □ Xác định ai hành động khi có cảnh báo, kể cả ban đêm
- □ Đã ước lượng lợi ích tăng thêm (không phải toàn bộ tổn thất)
- □ Tính NPV ở cả kịch bản đạt, thận trọng, yếu
- □ Ghi tiêu chí dừng thí điểm

### B. Chọn thiết bị và nhà cung cấp

- □ Kết nối phù hợp khoảng cách, pin, lượng dữ liệu; không dùng 2G
- □ Băng tần và chứng nhận hợp quy tại Việt Nam
- □ Xuất dữ liệu được; giao thức chuẩn; điều khoản khi nhà cung cấp ngừng dịch vụ
- □ Cam kết thời gian cập nhật firmware
- □ Kiểm tra pin ở nhiệt độ và chu kỳ thật

### C. Triển khai và bảo mật

- □ Đổi mật khẩu mặc định, mạng riêng cho thiết bị, không mở cổng Internet
- □ Kiểm kê thiết bị, phiên bản, người chịu trách nhiệm
- □ SOP leo thang; thử diễn tập cảnh báo
- □ Lịch hiệu chuẩn và thay pin
- □ Thông báo người lao động về dữ liệu thu thập

### D. Vận hành

- □ Theo dõi tỷ lệ cảnh báo đúng và thời gian phản ứng
- □ Xem lại ngưỡng hàng tháng
- □ Gỡ hoặc tắt cảm biến không ai dùng
- □ Tính lại ROI sau 6 và 12 tháng bằng số thật

### Bảng công thức tổng hợp

| Tên | Công thức | Dùng khi |
|---|---|---|
| OEE | $A \times P \times Q$ | Hiệu suất máy |
| Độ chính xác cảnh báo | $\dfrac{se \cdot p}{se \cdot p + (1-sp)(1-p)}$ | Đánh giá CBM/PdM |
| Tuổi thọ pin | $\dfrac{C\eta}{I_{tb}\times 8760}$ | Chọn chu kỳ gửi |
| TCO | $CAPEX + \sum \dfrac{OPEX_t}{(1+r)^t}$ | So phương án |
| NPV | $-CAPEX + \sum \dfrac{B_t-OPEX_t}{(1+r)^t}$ | Quyết định đầu tư |
| Hoàn vốn (tháng) | $\dfrac{CAPEX}{B-OPEX}\times 12$ | Giao tiếp nhanh |

### Khung nhớ một dòng

**Bài toán tiền → hành động → dữ liệu cần → cảm biến và mạng → bảo mật → thí điểm → tính lại → nhân rộng.**

---

*Tài liệu tham khảo: [IoT Analytics - số thiết bị IoT kết nối](https://iot-analytics.com/number-connected-iot-devices/) (bản 2026); [Cisco - khảo sát dự án IoT, 2017](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2017/m05/cisco-survey-reveals-close-to-three-fourths-of-iot-projects-are-failing.html); [McKinsey - chiến lược bảo trì dựa trên phân tích](https://www.mckinsey.com/capabilities/operations/our-insights/establishing-the-right-analytics-based-maintenance-strategy); [OEE.com - World Class OEE](https://oee.com/world-class-oee); [Rolls-Royce - 50 năm Power-by-the-Hour](https://www.rolls-royce.com/media/press-releases/yr-2012/121030-the-hour.aspx); [Ingenia - Engine Health Management](https://ingenia.org.uk/articles/engine-health-managment/); [Reuters qua Yahoo - GE Digital, 8/2017](https://ca.finance.yahoo.com/news/ge-shifts-strategy-financial-targets-050842685.html); [TechCrunch - GE tách mảng IoT, 12/2018](https://techcrunch.com/2018/12/14/ge-s-digital-future-looking-murkier-with-move-to-spin-off-industrial-iot-biz); [Power Magazine - GE gác kế hoạch tách](https://www.powermag.com/ge-shelves-plans-to-spin-off-digital-business/); [CISA TA16-288A](https://www.cisa.gov/ncas/alerts/TA16-288A); [KrebsOnSecurity - các tác giả Mirai nhận tội](https://krebsonsecurity.com/2017/12/mirai-iot-botnet-co-authors-plead-guilty/); [Bộ Tư pháp Mỹ - một vụ nhận tội liên quan biến thể Mirai](https://www.justice.gov/opa/pr/individual-pleads-guilty-participating-internet-things-cyberattack-2016); [VnExpress - trang trại TH](https://vnexpress.net/projects/mo-hinh-trang-trai-cong-nghe-cao-ty-do-cua-th-group-3760083/index.html); [VCCI - đàn bò TH](https://vcci.com.vn/tin-tuc/bo-sua-th-toi-uu-dinh-duong-cung-gop-phan-giam-phat-thai-khi-nha-kinh); [Bekara và cộng sự 2017 - tóm tắt trên AGRIS](https://agris.fao.org/search/en/records/6474725379cbb2c2c1b262bf); [Tổng quan kinh tế phát hiện động dục tự động](https://pmc.ncbi.nlm.nih.gov/articles/PMC7401606/); [VietnamNet - tắt sóng 2G 2026](https://vietnamnet.vn/en/vietnam-to-shut-down-all-2g-networks-from-september-15-2026-2533864.html); [Thông tư 08/2021/TT-BTTTT](https://thuvienphapluat.vn/van-ban/cong-nghe-thong-tin/circular-08-2021-tt-btttt-prescribing-list-of-license-exempt-radio-devices-494188.aspx); [Thông tư 48/2026/TT-BCA](https://luatvietnam.vn/an-ninh-quoc-gia/thong-tu-48-2026-tt-bca-quy-chuan-ky-thuat-camera-giam-sat-internet-va-an-ninh-mang-434446-d1.html); [Luật 91/2025/QH15](https://thuvienphapluat.vn/van-ban/EN/Bo-may-hanh-chinh/Law-91-2025-QH15-Personal-Data-Protection/665440/tieng-anh.aspx); [Luật 116/2025/QH15](https://thuvienphapluat.vn/van-ban/cong-nghe-thong-tin/Luat-An-ninh-mang-2025-so-116-2025-QH15-666020.aspx); [Luật 71/2025/QH15](https://thuvienphapluat.vn/van-ban/EN/Cong-nghe-thong-tin/Law-71-2025-QH15-Digital-Technology-Industry/668801/tieng-anh.aspx); [EU CRA - báo cáo](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting); [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final); [AWS IoT Core - giá](https://aws.amazon.com/iot-core/pricing/); [Azure IoT Hub - giá](https://azure.microsoft.com/en-us/pricing/details/iot-hub/); [InfoQ - Google ngừng IoT Core](https://www.infoq.com/news/2022/08/google-iot-core-discontinued/). Giá, chuẩn và pháp luật tra tháng 12/2026, cần đối chiếu bản hiện hành.*
