# 08. Tự động hóa & RPA (Automation & Robotic Process Automation) - Tự động hóa đúng quy trình, đúng công cụ, có lãi và có người chịu trách nhiệm

> **Mục tiêu**: Giúp chủ SME chọn **quy trình nào nên tự động hóa**, **bằng công cụ gì** (API, công cụ workflow, RPA, AI agent), tính được **ROI và thời gian hoàn vốn** một cách trung thực, **quản trị bot** để nó không gây sự cố, và xử lý đúng mực **tác động đến nhân sự**.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST TỰ ĐỘNG HÓA & RPA TỔNG HỢP](#phụ-lục-checklist-tự-động-hóa--rpa-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà tự động hóa giải quyết

Trong một SME điển hình, rất nhiều giờ công đi vào những việc **lặp lại, theo quy tắc, chuyển dữ liệu từ nơi này sang nơi khác**: chép đơn hàng từ Zalo/email vào phần mềm bán hàng, đối chiếu sao kê ngân hàng với công nợ, nhập hóa đơn đầu vào, lập báo cáo tồn kho mỗi sáng. Những việc đó gây ra bốn loại chi phí:

| Loại chi phí | Biểu hiện | Vì sao khó thấy |
|--------------|-----------|-----------------|
| Giờ công | Nhân viên giỏi làm việc chép-dán | Nằm trong lương, không có dòng riêng trên báo cáo |
| Sai sót | Nhập sai số lượng, trùng đơn, lệch công nợ | Phát hiện muộn, sửa tốn hơn làm đúng |
| Độ trễ | Đơn chờ 1 ngày mới vào hệ thống | Khách không phàn nàn, chỉ lặng lẽ bỏ đi |
| Trần tăng trưởng | Muốn bán gấp đôi phải tuyển gấp đôi | Chỉ lộ ra khi mùa cao điểm |

**Tự động hóa (automation)** là để phần mềm hoặc máy thực hiện một chuỗi việc mà trước đó con người làm, với quy tắc đã định và có cơ chế xử lý khi có ngoại lệ. Mục tiêu đúng **không phải "có robot"**, mà là giảm một trong bốn chi phí trên **nhiều hơn** chi phí dựng và nuôi công cụ.

### 1.2. Nguồn gốc và các mốc tư duy

| Mốc | Ý tưởng | Điều còn giá trị hôm nay |
|-----|---------|--------------------------|
| 1951 - Paul Fitts | Danh sách "người giỏi gì, máy giỏi gì" khi thiết kế hệ thống người-máy | Phân vai phải có chủ đích |
| 1983 - Lisanne Bainbridge, *"Ironies of Automation"* (Automatica) | Càng tự động hóa, con người càng ít thực hành, nhưng lại được gọi vào đúng lúc khó nhất | Phải giữ kỹ năng và quy trình dự phòng thủ công |
| 1990 - Michael Hammer, *"Reengineering Work: Don't Automate, Obliterate"* (HBR) | Đừng dùng máy tính để làm nhanh một quy trình vô lý; hãy bỏ hoặc thiết kế lại trước | **Loại bỏ → đơn giản hóa → chuẩn hóa → rồi mới tự động hóa** |
| 2000 - Parasuraman, Sheridan, Wickens | Tự động hóa có **nhiều cấp độ**, không phải công tắc bật/tắt | Chọn mức tự chủ theo rủi ro |
| Đầu thập niên 2010 | Thuật ngữ **RPA** phổ biến; Blue Prism, UiPath, Automation Anywhere là các hãng tiêu biểu | Tự động hóa qua giao diện người dùng, không cần sửa hệ thống cũ |
| Từ 2023 | LLM và **AI agent** | Xử lý được dữ liệu phi cấu trúc, nhưng kết quả mang tính xác suất |

**Giới hạn và phê bình của "Don't automate, obliterate"**: tư tưởng này gắn với làn sóng tái cấu trúc quy trình (BPR) thập niên 1990, từng bị phê bình vì làm thay đổi quá lớn, tốn kém và dùng làm cớ cắt giảm nhân sự. Với SME, hiểu theo nghĩa vừa phải: **dành một buổi hỏi "bước này có cần tồn tại không?"** trước khi viết bot.

### 1.3. RPA là gì, và vì sao nó tồn tại

**RPA (Robotic Process Automation)** là phần mềm "giả làm người dùng": đăng nhập, bấm nút, chép ô này dán sang ô kia, theo kịch bản. "Robot" ở đây là **một tài khoản/giấy phép phần mềm**, không phải máy vật lý.

**Vì sao cần?** Nhiều hệ thống cũ (phần mềm kế toán cài máy, cổng thông tin của đối tác, website cơ quan) **không có API** (giao diện lập trình để hai phần mềm nói chuyện trực tiếp), hoặc muốn có API phải trả tiền và chờ nhà cung cấp. RPA đi đường vòng qua giao diện.

**Cái giá của đường vòng**: giao diện đổi một nút, thêm một hộp thoại quảng cáo, đổi tên cột là bot hỏng. API ít gãy hơn vì nó là "hợp đồng" giữa hai phần mềm.

```
Ít gãy, rẻ nuôi  <---------------------------------------->  Dễ gãy, đắt nuôi
   Tính năng sẵn      Tích hợp       Công cụ        RPA (giả     AI agent tự
   có trong phần      API / webhook  workflow       thao tác     quyết từng bước
   mềm (bật lên)                     (iPaaS)        giao diện)
```

Thứ tự ưu tiên khuyến nghị: **đi từ trái sang phải**, chỉ lùi sang phải khi bên trái không làm được.

### 1.4. Bốn lựa chọn công nghệ: RPA, API, workflow, AI agent

| Tiêu chí | Tích hợp API trực tiếp | Công cụ workflow/iPaaS (Zapier, Make, n8n, Power Automate) | RPA | AI agent |
|----------|------------------------|-----------------------------------------------------------|-----|----------|
| Cách làm việc | Phần mềm gọi phần mềm | Kéo-thả các bước nối API/connector | Bắt chước thao tác trên màn hình | Mô hình ngôn ngữ chọn bước và công cụ |
| Dữ liệu phù hợp | Có cấu trúc | Có cấu trúc | Có cấu trúc, trên giao diện | Cả văn bản, ảnh, email tự do |
| Kết quả | Tất định (cùng vào, cùng ra) | Tất định | Tất định khi giao diện không đổi | **Xác suất** - có thể trả lời khác nhau |
| Chi phí dựng | Cao (cần lập trình) | Thấp | Trung bình-cao | Thấp để demo, cao để tin cậy được |
| Chi phí nuôi | Thấp | Thấp-trung bình | Trung bình-cao | Trung bình-cao (token, kiểm tra, giám sát) |
| Dùng khi | Luồng quan trọng, khối lượng lớn | Nối ứng dụng đám mây phổ biến | Hệ thống cũ không có API | Đầu vào lộn xộn, có người duyệt |
| Không dùng khi | Không ai bảo trì mã | Cần logic phức tạp, dữ liệu nhạy cảm chưa đánh giá | Giao diện đổi liên tục | Sai một lần là mất tiền/pháp lý mà không có người duyệt |

**Kết hợp thường hợp lý hơn chọn một**: AI đọc đơn hàng dạng tin nhắn → trả về dữ liệu có cấu trúc → **quy tắc cứng kiểm tra** (mã hàng có tồn tại? giá có trong khoảng?) → API ghi vào phần mềm → dòng nghi ngờ đẩy cho người. Phần "trí tuệ" nằm ở khâu đọc, phần "kiểm soát" nằm ở quy tắc. Xem thêm [`03-ai-ml-for-business.md`](./03-ai-ml-for-business.md).

### 1.5. Bảng thuật ngữ nền tảng

| Thuật ngữ | Nghĩa dễ hiểu |
|-----------|----------------|
| Attended bot | Bot chạy trên máy nhân viên, người bấm nút khi cần |
| Unattended bot | Bot tự chạy theo lịch hoặc sự kiện, không người ngồi cạnh |
| Exception (ngoại lệ) | Trường hợp bot không xử lý được, phải chuyển người |
| STP (Straight-Through Processing) | Tỷ lệ giao dịch đi trọn quy trình không cần người chạm vào |
| Orchestrator | Nơi lập lịch, theo dõi, ghi nhật ký cho nhiều bot |
| Human-in-the-loop | Người duyệt trước khi hành động có hiệu lực |
| Idempotent | Chạy lại nhiều lần không tạo thêm bản ghi trùng |
| Kill switch | Nút dừng khẩn cấp toàn bộ bot |
| CoE (Center of Excellence) | Nhóm/quy trình chung quản tiêu chuẩn tự động hóa; ở SME có thể chỉ là 1 người kiêm nhiệm |

---

## II. Chi tiết từng thành phần

### 2.1. Chọn quy trình: phần quyết định thành bại

#### 2.1.1. Vì sao chọn sai quy trình là lỗi đắt nhất

Công cụ tốt áp vào quy trình xấu chỉ **tạo ra lỗi nhanh hơn**. Một quy trình đáng tự động hóa thường có: khối lượng lớn, quy tắc rõ, dữ liệu số có cấu trúc, ít thay đổi. Telefónica O2 (case 3.1) còn cho thấy bước đi trước đó: **loại bỏ và cải tiến quy trình rồi mới dùng RPA**.

#### 2.1.2. Phiếu chấm điểm 6 tiêu chí (trọng số tổng = 100%)

| Tiêu chí | Trọng số | Điểm 1 | Điểm 5 | Vì sao quan trọng |
|----------|----------|--------|--------|-------------------|
| Khối lượng (giờ/tháng) | 25% | < 10 giờ | > 150 giờ | Không có khối lượng thì không bù được chi phí cố định |
| Quy tắc rõ ràng | 20% | Toàn phán đoán | Viết thành lưu đồ được | Máy chỉ làm được cái ta nói rõ |
| Dữ liệu số, có cấu trúc | 20% | Giấy, giọng nói, ảnh mờ | Bảng/file chuẩn | Quyết định chi phí và tỷ lệ ngoại lệ |
| Ổn định (quy trình, giao diện) | 15% | Đổi hằng tháng | Ít đổi > 1 năm | Mỗi lần đổi là một lần sửa bot |
| Chi phí của lỗi hiện tại | 10% | Không đáng kể | Mất tiền, mất khách | Lợi ích "ngầm" của tự động hóa |
| Rủi ro khi tự động sai (đảo điểm) | 10% | Sai là thảm họa | Sai dễ phát hiện, dễ đảo ngược | Hạn chế thiệt hại |

Ngưỡng gợi ý (tự điều chỉnh): **≥ 3,8 làm trước; 3,0-3,8 xem xét sau khi chuẩn hóa; < 3,0 chưa tự động hóa**. Đây là công cụ để **ép tranh luận có cấu trúc**, không phải phép đo khoa học: trọng số là phán đoán của người lập.

#### 2.1.3. Sơ đồ quyết định

```
Quy trình ứng viên
   |
   v
Bước này có cần tồn tại không? --Không--> BỎ (rẻ nhất, không cần bot)
   |Có
   v
Đã viết được quy trình chuẩn 1 trang? --Không--> CHUẨN HÓA trước
   |Có
   v
Phần mềm hiện có đã có tính năng này? --Có--> BẬT LÊN, đào tạo
   |Không
   v
Có API/connector? --Có--> API hoặc workflow
   |Không
   v
Thao tác giao diện ổn định, quy tắc rõ? --Có--> RPA (kèm kế hoạch bảo trì)
   |Không
   v
Đầu vào là văn bản tự do, chấp nhận người duyệt? --Có--> AI + quy tắc + duyệt
   |Không
   v
GIỮ THỦ CÔNG, đo lại sau 6 tháng
```

#### 2.1.4. Nút thắt: đừng tự động hóa nhầm chỗ

Theo [Lý thuyết ràng buộc (TOC)](../6-operations-management/09-theory-of-constraints.md), tăng tốc một bước **không phải nút thắt** chỉ làm hàng chờ dồn trước nút thắt, không tăng sản lượng. Ví dụ: tự động nhập đơn nhanh gấp 10 lần nhưng kho chỉ đóng gói được 80 đơn/ngày thì doanh thu không tăng. Vẽ quy trình theo [phân tích quy trình](../6-operations-management/01-process-design-analysis.md) trước khi chọn.

### 2.2. Đo đúng: tại sao "giờ tiết kiệm" thường bị thổi phồng

#### 2.2.1. Công thức có tính ngoại lệ

Cách tính ngây thơ: "nhập tay 6 phút, bot làm 0 phút, tiết kiệm 6 phút mỗi đơn". Thực tế người vẫn phải **kiểm tra** đầu ra, và ngoại lệ có khi **lâu hơn làm tay** (phải tìm hiểu bot kẹt ở đâu).

$$H = \frac{V \times \left[(1-e)(t_m - t_c) - e\,(t_x - t_m)\right]}{60}$$

| Ký hiệu | Ý nghĩa |
|---------|---------|
| $H$ | Số giờ tiết kiệm/tháng |
| $V$ | Số giao dịch/tháng |
| $t_m$ | Phút làm tay mỗi giao dịch (đo bằng bấm giờ, không hỏi cảm tính) |
| $t_c$ | Phút người kiểm tra một giao dịch bot làm trót lọt |
| $e$ | Tỷ lệ ngoại lệ |
| $t_x$ | Phút xử lý một ngoại lệ |

**Ví dụ (giả định minh họa)**: $V=2.000$, $t_m=6$, $t_c=0,5$, $t_x=12$.

| Tỷ lệ ngoại lệ $e$ | Giờ tiết kiệm/tháng |
|--------------------|---------------------|
| 5% | 164,2 |
| 15% | 125,8 |
| 30% | 68,3 |
| 45% | 10,8 |

Ngưỡng hòa vốn về thời gian (H = 0): $e^* = \dfrac{t_m - t_c}{(t_m - t_c) + (t_x - t_m)} = \dfrac{5,5}{11,5} \approx 47,8\%$. **Bài học**: tỷ lệ ngoại lệ quan trọng hơn tốc độ bot. Đo nó bằng cách chạy thử trên **dữ liệu thật của một tháng**, không dùng vài mẫu đẹp.

#### 2.2.2. Chuỗi nhiều bước: độ tin cậy nhân lên, không cộng

Nếu quy trình có $n$ bước độc lập, mỗi bước thành công với xác suất $p$, xác suất cả chuỗi chạy trót lọt là $P = p^n$.

| Số bước $n$ | p = 99% mỗi bước | p = 95% mỗi bước |
|-------------|------------------|------------------|
| 3 | 97,0% | 85,7% |
| 6 | 94,1% | 73,5% |
| 10 | 90,4% | 59,9% |
| 20 | 81,8% | 35,8% |

Đây là lý do AI agent "tự làm 20 bước" trông ấn tượng trong demo nhưng khó tin cậy trong vận hành: chèn **điểm kiểm tra** giữa các bước và cho người duyệt ở bước không đảo ngược được. (Giả định các bước độc lập là đơn giản hóa; thực tế lỗi có thể tương quan.)

#### 2.2.3. Giờ tiết kiệm không tự biến thành tiền

Tiết kiệm 1,5 người-tháng **rải rác** trên 5 người không làm quỹ lương giảm đồng nào. Gọi $r$ là **tỷ lệ hiện thực hóa** (phần giờ tiết kiệm thật sự thành tiền: không phải tuyển thêm, giảm làm thêm giờ, chuyển người sang việc tạo doanh thu). Lập kế hoạch nên thử $r$ = 40-60%, không mặc định 100%.

### 2.3. ROI, hoàn vốn, NPV của tự động hóa

#### 2.3.1. Tổng chi phí sở hữu (TCO)

| Nhóm chi phí | Gồm | Hay bị quên |
|--------------|-----|-------------|
| Một lần | Phân tích quy trình, xây dựng, tích hợp, kiểm thử, đào tạo | Thời gian của chính nhân viên tham gia |
| Định kỳ | Giấy phép/thuê bao, máy chủ/máy chạy bot, token AI | Giá tăng theo khối lượng |
| Bảo trì | Sửa khi giao diện/quy định đổi, giám sát, xử lý ngoại lệ | Thường là khoản bị đánh giá thấp nhất |
| Rủi ro | Bot chạy sai, ngừng, lộ dữ liệu | Không ai đưa vào bảng tính |

#### 2.3.2. Công thức

$$\text{Lợi ích tháng } B = H \times c \times r + \text{Chi phí lỗi tránh được}$$

$$\text{Hoàn vốn (tháng)} \approx \frac{\text{Chi phí ban đầu}}{B - \text{Chi phí định kỳ tháng}}$$

$$ROI_{3\,năm} = \frac{\text{Tổng lợi ích} - TCO}{TCO}, \qquad NPV = \sum_{t=0}^{3} \frac{CF_t}{(1+k)^t}$$

trong đó $c$ là chi phí giờ công đầy đủ (lương + bảo hiểm + phúc lợi), $k$ là tỷ suất chiết khấu. Vì sao cần NPV ngoài "hoàn vốn": hoàn vốn bỏ qua tiền sau mốc hoàn và giá trị thời gian của tiền (xem [TVM](../3-financial-management/01-time-value-of-money.md)).

**Cách đọc số ROI của người khác**: O2 công bố ROI 3 năm 650-800%. Nếu định nghĩa là (lợi ích − chi phí)/chi phí thì nghĩa là lợi ích ≈ **7,5-9 lần** chi phí. Luôn hỏi: tính lợi ích kiểu gì, $r$ bằng bao nhiêu, có gồm bảo trì không?

### 2.4. Chi phí công cụ: cùng một quy trình, ba cách tính tiền

Vấn đề: mỗi nền tảng đếm "đơn vị" khác nhau, nên so giá niêm yết là vô nghĩa. Ví dụ (**giả định khối lượng**): quy trình gồm 1 bước kích hoạt + 5 bước hành động, chạy 2.000 lần/tháng.

| Công cụ | Đơn vị tính tiền | Tiêu thụ ước tính | Gói tham khảo (trả theo năm) |
|---------|------------------|-------------------|------------------------------|
| Zapier | **Task** (mỗi hành động; giả định bước kích hoạt không tính) | 10.000 task | Pro 10.000 task: **129 USD/tháng** |
| Make | **Credit** (mỗi module một credit) | 12.000 credit | Core 9 USD (10.000 credit) + 2.000 credit × 0,90/1.000 ≈ **10,8 USD** |
| n8n Cloud | **Execution** (mỗi lần chạy trọn luồng) | 2.000 execution | Starter **20 EUR/tháng** (2.500 execution) |

*Nguồn: trang giá chính thức [Zapier](https://zapier.com/pricing), [Make](https://www.make.com/en/pricing), [n8n](https://n8n.io/pricing), tra tháng 12/2026. Giá tham khảo, có thể thay đổi; chưa gồm thuế; phí mua thêm của Make cần xác nhận theo chu kỳ thanh toán. Rẻ hơn không có nghĩa tốt hơn: còn xét connector cho phần mềm Việt Nam, hỗ trợ, nơi lưu dữ liệu, người bảo trì.*

Với hệ sinh thái Microsoft, [Power Automate](https://powerautomate.microsoft.com/pricing) niêm yết (tra 12/2026, trả theo năm, chưa VAT): Premium **15 USD/người/tháng**; Process **150 USD/bot/tháng**; Hosted Process **215 USD/bot/tháng**. UiPath: gói doanh nghiệp phải liên hệ bán hàng, gói thấp nhất đang được điều chỉnh ([trang giá](https://www.uipath.com/pricing)) - không nên đoán giá.

**Tự host (ví dụ n8n bản cộng đồng)**: không trả phí thuê bao cho bản đó nhưng tự lo máy chủ, sao lưu, vá lỗi, bảo mật; đọc điều khoản giấy phép trước khi dùng thương mại.

### 2.5. Quản trị bot: coi mỗi bot như một "nhân viên" có hồ sơ

#### 2.5.1. Tại sao cần quản trị?

Bot làm sai **rất nhanh, rất nhiều, không biết ngượng**. Người nhập nhầm một đơn; bot nhập nhầm 2.000 đơn trước khi ai nhìn thấy (xem case 3.2).

#### 2.5.2. Bảy nguyên tắc tối thiểu

| # | Nguyên tắc | Cách làm cho SME |
|---|-----------|------------------|
| 1 | Có **chủ sở hữu nghiệp vụ** (không phải chỉ IT) | Ghi tên người chịu trách nhiệm và người thay thế |
| 2 | **Tài khoản riêng** cho bot, quyền tối thiểu | Không dùng mật khẩu của nhân viên hay giám đốc; lưu bí mật trong trình quản lý mật khẩu |
| 3 | **Nhật ký** đủ để truy vết | Ai/bot nào, làm gì, lúc nào, trên bản ghi nào |
| 4 | **Giới hạn và cảnh báo** | Trần số giao dịch/giá trị mỗi lượt; vượt thì dừng và báo người |
| 5 | **Kill switch + phương án thủ công** | Một người biết dừng; quy trình tay viết sẵn, tập lại định kỳ |
| 6 | **Kiểm soát thay đổi** | Thử ở môi trường thử, người thứ hai kiểm tra trước khi đưa lên, có cách quay lại |
| 7 | **Rà soát định kỳ** | Mỗi quý: bot còn cần không, tỷ lệ ngoại lệ, quyền còn đúng không |

Phân tách nhiệm vụ (segregation of duties) vẫn áp dụng: bot **không được vừa tạo vừa duyệt** lệnh chi.

#### 2.5.3. Rủi ro riêng của AI agent

| Rủi ro | Nghĩa là gì | Phòng ngừa |
|--------|-------------|------------|
| Bịa/đọc sai (hallucination) | Đưa ra mã hàng, số tiền không có | Đối chiếu danh mục gốc bằng quy tắc cứng |
| Prompt injection | Nội dung email/tài liệu chứa câu lệnh khiến agent làm việc ngoài ý muốn | Coi dữ liệu đầu vào là không đáng tin, hạn chế quyền công cụ, người duyệt hành động nhạy cảm |
| Chi phí token tăng | Vòng lặp, ngữ cảnh dài | Trần chi tiêu, cảnh báo |
| Khó giải thích | Không biết vì sao làm vậy | Lưu đầu vào, đầu ra, phiên bản mô hình |

Gartner (thông cáo 06/2025) dự báo **hơn 40% dự án agentic AI sẽ bị hủy trước cuối 2027** vì chi phí tăng, giá trị không rõ hoặc kiểm soát rủi ro yếu, và cảnh báo tình trạng "agent washing" (gắn nhãn agent cho sản phẩm cũ). Đó là **dự báo**, không phải kết quả đã đo ([nguồn](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)). Bảo mật: xem [`05-cybersecurity.md`](./05-cybersecurity.md).

### 2.6. Pháp lý cần để ý (cần đối chiếu văn bản hiện hành; không phải tư vấn pháp lý)

| Chủ đề | Văn bản (tra 12/2026) | Vì sao liên quan đến tự động hóa |
|--------|----------------------|----------------------------------|
| Dữ liệu cá nhân | Luật 91/2025/QH15, Nghị định 356/2025/NĐ-CP (hiệu lực 01/01/2026, thay Nghị định 13/2023) | Bot đọc đơn hàng, hồ sơ nhân viên là đang xử lý dữ liệu cá nhân; chuyển ra nước ngoài (công cụ đám mây) có yêu cầu riêng. Luật có quy định riêng cho doanh nghiệp nhỏ/khởi nghiệp được chọn thực hiện một số nghĩa vụ - đọc kỹ phạm vi |
| AI | Luật Trí tuệ nhân tạo 134/2025/QH15 (hiệu lực 01/3/2026) | Phân loại theo rủi ro, giữ giám sát của con người, nghĩa vụ với nội dung do AI tạo; có giai đoạn chuyển tiếp |
| Hóa đơn điện tử | Nghị định 254/2026/NĐ-CP và Thông tư 91/2026/TT-BTC (từ 01/7/2026, thay Nghị định 123/2020 và 70/2025) | Bot/tích hợp nhập hay phát hành hóa đơn phải theo quy định mới |
| Lao động | Bộ luật Lao động 45/2019/QH14, Điều 42, 44, 47 | Cắt giảm do thay đổi công nghệ có thủ tục riêng (mục 2.7) |

Chi tiết: [bảo vệ dữ liệu](../9-business-law-and-ethics/07-data-privacy.md), [pháp luật lao động](../9-business-law-and-ethics/04-employment-law.md).

### 2.7. Tác động nhân sự

#### 2.7.1. Bằng chứng nói gì, và chưa nói gì

- **David Autor (2015, Journal of Economic Perspectives)**: tự động hóa thay thế *một số nhiệm vụ* nhưng cũng bổ trợ các nhiệm vụ khác; nghề thường là một gói nhiệm vụ, nên mất một phần gói không đồng nghĩa mất cả nghề. Đây là phân tích lịch sử, không bảo đảm cho từng cá nhân hay từng làn sóng công nghệ mới.
- **ILO (2025)**: khoảng **1/4 lao động** làm nghề có mức tiếp xúc nhất định với GenAI, **3,3% việc làm toàn cầu** ở nhóm tiếp xúc cao nhất; **nghề hành chính-văn phòng** tiếp xúc cao nhất; ILO cho rằng khả năng lớn nhất là công việc **được chuyển đổi** hơn là biến mất ([WP 140](https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure)). "Tiếp xúc" là tiềm năng kỹ thuật, không phải dự báo mất việc.

#### 2.7.2. Nếu công việc thay đổi

| Lựa chọn (ưu tiên từ trên xuống) | Ghi chú |
|----------------------------------|---------|
| Chuyển người sang việc tạo giá trị (chăm khách, thu hồi nợ, phân tích) | Cần kế hoạch đào tạo, không chỉ hứa |
| Không tuyển thay người nghỉ tự nhiên | Giảm sốc |
| Giảm giờ làm thêm | Cách hiện thực hóa $r$ dễ nhất |
| Cắt giảm | Theo Điều 42, 44: phương án sử dụng lao động, ưu tiên đào tạo lại, trao đổi với tổ chức đại diện người lao động, thông báo trước cho cơ quan quản lý lao động cấp tỉnh và người lao động khi cho thôi việc nhiều người; trợ cấp mất việc làm (Điều 47) - **cần đối chiếu văn bản và hỏi luật sư** |

**Truyền thông**: nói sớm mục đích ("bớt việc chép-dán, không phải đánh giá ai lười"), mời người làm việc đó **tham gia thiết kế** - họ biết ngoại lệ mà sơ đồ không có. Người sợ mất việc sẽ không tiết lộ mẹo, và bot sẽ hỏng ở đúng chỗ đó. Xem [quản trị thay đổi](../5-organizational-behavior/07-change-management.md).

### 2.8. Lộ trình 5 giai đoạn và các nguyên nhân thất bại

```
[0. Kiểm kê]      [1. Chọn]         [2. Thí điểm]       [3. Vận hành]       [4. Mở rộng]
 bấm giờ,          chấm điểm,        1 quy trình,        chủ sở hữu,         danh mục,
 đếm lỗi           chuẩn hóa         dữ liệu thật        giám sát, kill      chuẩn chung
 2-3 tuần          1-2 tuần          4-8 tuần            liên tục            sau khi có lãi
      |__________________ tiêu chí dừng đặt trước ở mỗi cổng __________________|
```

EY (tài liệu *Get ready for robots*, khoảng 2016) nhận định **30-50% dự án RPA ban đầu thất bại**; đây là kinh nghiệm tư vấn, không phải nghiên cứu đo lường có kiểm soát, và hãng tư vấn có lợi ích trong việc nhấn mạnh độ khó ([bản PDF](https://www.eyfinancialservicesthoughtgallery.ie/wp-content/uploads/2016/11/ey-get-ready-for-robots.pdf)). Những lỗi thường nêu: coi là dự án IT thuần túy, đánh giá thấp việc sau khi đã tự động hóa, không rõ ai vận hành "đội robot". Một phê bình khác: RPA có thể **đóng băng quy trình xấu** và tạo "nợ tự động hóa" (nhiều bot chắp vá thay cho việc sửa hệ thống).

---

## III. Case Studies thực tế

> **Quy ước nguồn**: phân biệt **dữ liệu công khai** (kèm nguồn), **giả định minh họa** (số tự đặt) và **diễn giải** (áp dụng khung của file này, không phải lời của tổ chức liên quan).

### 3.1. Case study thành công: Telefónica O2 (Anh) - RPA sau khi đã chạm trần thuê ngoài

#### Bối cảnh

Nguồn chính: Lacity, Willcocks và Craig, *Robotic Process Automation at Telefónica O2*, LSE Outsourcing Unit, tháng 4/2015 ([bản LSE](https://eprints.lse.ac.uk/id/eprint/64516)). Theo bài này, O2 đã chuyển nhiều việc back office sang đối tác ở Ấn Độ; khối lượng tăng từ khoảng 400.000 lên hơn 1 triệu giao dịch/tháng, chi phí leo thang và hợp đồng tính theo giờ không khuyến khích đối tác đổi mới.

#### Dữ liệu công khai

| Chỉ tiêu (tính đến 04/2015) | Giá trị |
|------------------------------|---------|
| Quy trình lõi được tự động hóa | 15 |
| Số "robot" (= giấy phép Blue Prism) | hơn 160 |
| Giao dịch RPA/tháng | 400.000 - 500.000 |
| Thời gian hoàn vốn | 12 tháng |
| ROI 3 năm | 650% - 800% |
| FTE tiết kiệm hoặc điều chuyển | "hàng trăm" (không công bố số chính xác) |

#### Phân tích từng bước (diễn giải theo khung của file này)

**Bước 1 - Thí điểm nhỏ, đúng loại việc.** Năm 2010 thử hai quy trình **khối lượng cao, độ phức tạp thấp**: đổi SIM và cộng khoản tín dụng đã tính sẵn vào tài khoản khách. Kéo dài khoảng hai tuần, trả lời ba câu hỏi: có tích hợp được mà không làm hỏng hệ thống không, chất lượng có đạt không, lợi nhuận có đủ không.

**Bước 2 - So sánh phương án thay vì mặc định.** O2 cho đội BPMS (hệ quản lý quy trình) làm hai quy trình tương tự. Theo bài viết, dự phóng RPA cho 10 quy trình hoàn vốn trong 10 tháng, còn BPMS tới 3 năm. Đó là so sánh **trong bối cảnh của O2** (hệ thống sẵn có, nhóm triển khai), không phải kết luận chung rằng RPA luôn rẻ hơn.

**Bước 3 - Sự cố đáng nhớ khi thí điểm.** Bot chạy giao dịch quá nhanh khiến bộ phận chống gian lận tưởng có kẻ đột nhập. Bài học quản trị: **bảo mật và IT phải biết bot tồn tại** ngay từ đầu; tài khoản bot phải được khai báo.

**Bước 4 - Ngưỡng khối lượng.** Tại thời điểm đó, người phụ trách cho biết không đáng tự động hóa một quy trình tiết kiệm dưới **3 FTE**, và họ đo được FTE nhờ hệ thống quản lý khối lượng của đối tác rất chi tiết. **Đo được trước khi làm** là điều kiện của chọn đúng.

**Bước 5 - Thứ tự công cụ.** O2 nhấn mạnh **loại bỏ quy trình và cải tiến quy trình đi trước RPA**; vẫn dùng BPMS và tự phục vụ trực tuyến cho các trường hợp khác.

#### Diễn giải kinh doanh

Lợi ích không chỉ là FTE: thời gian xử lý một số việc giảm từ nhiều ngày xuống vài phút, cuộc gọi "hỏi thăm tiến độ" giảm hơn 80% mỗi năm, và có thể nhân đôi "nhân lực robot" khi ra sản phẩm mới. **Điều chưa biết/hạn chế**: số liệu do doanh nghiệp và nhóm nghiên cứu công bố, chụp tại một thời điểm, không có đối chứng; "hàng trăm FTE" không kiểm tra được; không rõ chi phí bảo trì dài hạn.

#### Bài học và hành động cho SME

1. Bạn không có 160 bot, nhưng có **cùng thứ tự**: đo khối lượng → loại bỏ → cải tiến → tự động hóa.
2. Ngưỡng 3 FTE là của tổ chức lớn; SME tính ngưỡng theo công thức 2.3.
3. Thí điểm 2 quy trình đơn giản, tiêu chí đo trước, báo bộ phận bảo mật.

### 3.2. Case study thất bại: Knight Capital (01/8/2012) - tự động hóa thiếu kiểm soát triển khai

#### Bối cảnh

Đây là hệ thống định tuyến lệnh chứng khoán tự động (SMARS), **không phải RPA**, nhưng là bài học kinh điển về **quản trị phần mềm tự động hành động thay người**. Nguồn: Lệnh của Ủy ban Chứng khoán Mỹ (SEC), [Release 70694, 16/10/2013](https://www.sec.gov/litigation/admin/2013/34-70694.pdf). Công ty đồng ý với lệnh **không thừa nhận cũng không phủ nhận** các nhận định trong đó.

#### Dữ liệu công khai (theo SEC)

| Chỉ tiêu | Giá trị |
|----------|---------|
| Đơn khách lẻ gốc đang xử lý | 212 |
| Kết quả | hơn 4 triệu lệnh khớp, hơn 397 triệu cổ phiếu, 154 mã, trong khoảng 45 phút |
| Khoản lỗ | hơn 460 triệu USD |
| Tiền phạt SEC | 12 triệu USD |

#### Phân tích từng bước

**Bước 1 - Mã cũ không bị xóa.** Chức năng cũ "Power Peg" đã ngừng dùng nhiều năm nhưng vẫn còn và vẫn gọi được. Mã mới lại **tái sử dụng cờ (flag)** vốn để bật Power Peg.

**Bước 2 - Triển khai thiếu một máy.** Kỹ thuật viên không chép mã mới vào **1 trong 8 máy chủ**. SEC ghi nhận không có người thứ hai kiểm tra và không có quy trình văn bản yêu cầu việc đó.

**Bước 3 - Cảnh báo bị bỏ qua.** Từ khoảng 8h01, hệ thống gửi **97 email** báo lỗi "Power Peg disabled" trước giờ mở cửa; chúng không được thiết kế là cảnh báo nên không ai xem kỹ.

**Bước 4 - Không có quy trình ứng cứu.** Khi đang xử lý, công ty gỡ mã mới khỏi 7 máy còn lại - hành động này **làm tình hình xấu hơn**, vì thêm đơn kích hoạt mã cũ.

**Bước 5 - Tính mức độ.** 4.000.000 lệnh khớp / 212 đơn gốc ≈ **18.900 lần**; 460 triệu / 45 phút ≈ **10,2 triệu USD/phút**; khoản lỗ gấp ≈ **38 lần** tiền phạt. Thiệt hại lớn nhất là thị trường, không phải chế tài.

#### Diễn giải kinh doanh

Không có "AI nổi loạn". Đây là **một chuỗi lỗ hổng quản trị thông thường**: mã chết, triển khai không kiểm tra chéo, cảnh báo không ai nhận, không có kill switch và kịch bản ứng cứu. Tốc độ máy biến lỗi nhỏ thành thảm họa.

#### Bài học và hành động (tương ứng 2.5.2)

| Lỗ hổng | Kiểm soát cho SME |
|---------|-------------------|
| Mã/bot cũ còn chạy được | Tắt và xóa bot, khóa tài khoản khi ngừng dùng |
| Triển khai không kiểm tra chéo | Checklist, người thứ hai xác nhận |
| Cảnh báo lẫn vào email | Một kênh cảnh báo riêng, có người trực, đúng ít ồn |
| Không có nút dừng | Kill switch + trần giá trị/số giao dịch |

### 3.3. Case study thất bại thứ hai: Robodebt (Úc, 2016-2019) - tự động hóa một lập luận sai

#### Bối cảnh

Chương trình thu hồi nợ phúc lợi của Chính phủ Úc dùng so khớp dữ liệu tự động và **"chia trung bình thu nhập"** (lấy thu nhập năm chia đều cho các kỳ) để suy ra khoản chi thừa. Kết luận dưới đây theo **Ủy ban Hoàng gia**, báo cáo ngày 07/7/2023 ([bản tổng quan đăng tại APRA](https://www.apra.gov.au/sites/default/files/2024-02/Robodebt%20Royal%20Commision%20-%20Overview%20of%20Final%20Report.pdf)); trang gốc: robodebt.royalcommission.gov.au (cần đối chiếu).

#### Dữ liệu công khai (theo Ủy ban, trích qua nguồn tổng hợp)

| Chỉ tiêu | Giá trị |
|----------|---------|
| Đánh giá | cơ chế thô thiển và khắc nghiệt, không công bằng cũng không hợp pháp |
| Số tiền thu sai | hơn 750 triệu AUD từ khoảng 381.000 người |
| Tiết kiệm kỳ vọng / thực đạt | 4,7 tỷ / 406 triệu AUD |
| Chi phí của chương trình | 971 triệu AUD |
| Khuyến nghị | 56, Chính phủ chấp nhận toàn bộ hoặc về nguyên tắc |

#### Phân tích từng bước (diễn giải)

**Bước 1 - Giả định nghiệp vụ sai.** Thu nhập người làm thời vụ **không đều**; chia trung bình cả năm tạo "nợ" không có thật. Tự động hóa nhân giả định sai lên hàng trăm nghìn hồ sơ.

**Bước 2 - Đảo gánh nặng kiểm tra.** Người bị ảnh hưởng phải tìm chứng cứ để phản bác kết quả của máy. Trong thiết kế tốt, **hệ thống mới phải chứng minh** trước khi hành động gây thiệt hại.

**Bước 3 - Số học của "tiết kiệm".** 406 / 4.700 ≈ **8,6%** mục tiêu; tiết kiệm trừ chi phí = 406 − 971 = **−565 triệu AUD** (theo hai con số công bố ở trên; chưa gồm thiệt hại con người và các khoản giải quyết sau đó). Khoản tiền thu sai bình quân ≈ 750 triệu / 381.000 ≈ **1.970 AUD/người**.

**Bước 4 - Thiếu đường khiếu nại.** Khuyến nghị 17.1 của Ủy ban đề nghị khung pháp lý cho tự động hóa, **đường khiếu nại rõ ràng** và giải thích bằng ngôn ngữ dễ hiểu; 17.2 đề nghị cơ quan giám sát/kiểm toán quyết định tự động.

#### Diễn giải kinh doanh và bài học

Công nghệ chạy đúng theo thiết kế; **thiết kế và quyết định đằng sau nó mới sai**. Với SME (ví dụ tự động gửi thông báo nợ, khóa tài khoản đại lý, trừ lương theo dữ liệu chấm công): trước khi cho bot **gây hậu quả bất lợi** cho một người, phải (1) kiểm chứng giả định nghiệp vụ, (2) có người duyệt, (3) có cách khiếu nại nhanh, (4) theo dõi tỷ lệ kết quả bị đảo lại.

### 3.4. Case study Việt Nam công khai: TPBank và tự động hóa bằng akaBot (FPT)

#### Bối cảnh

Ngân hàng có nhiều thao tác lặp lại theo quy tắc (mở/đóng tài khoản, giao dịch), khối lượng lớn, chi phí sai sót cao - đúng hồ sơ của RPA. TPBank triển khai trên nền tảng akaBot của FPT. **Lưu ý: số liệu dưới đây do nhà cung cấp, ngân hàng công bố qua báo chí và tiếp thị, chưa được kiểm toán độc lập, và các nguồn không hoàn toàn khớp.**

#### Dữ liệu công khai

| Nguồn | Thông tin |
|-------|-----------|
| [VnExpress, 19/02/2021](https://vnexpress.net/tro-ly-robot-ao-akabot-tang-hieu-qua-hoat-dong-cho-tpbank-4237371.html) | 75 trợ lý robot ảo; tiết kiệm khoảng 45 nhân sự; kết quả gấp đôi giá trị đầu tư; dự kiến thêm 145 robot trong 2021 |
| [Trang akaBot](https://akabot.com/thunderbolt-akabot-banking-vietnam/) | Bắt đầu 2019; gần 300 bot cuối 2021; hơn 400 quy trình; ROI 2 lần trong 3 năm; giảm 98% lỗi con người; "tiết kiệm 97% FTE" (không nêu mẫu số). Một số nguồn khác lại ghi bắt đầu từ nửa cuối 2020 |
| [Trang FPT IS](https://fpt-is.com/khach-hang/tu-dong-hoa-cung-ngan-hang-tmcp-tpbank/) (qua trích đoạn tìm kiếm) | Hơn 310.000 giờ tiết kiệm/năm, hơn 400 bot |

#### Phân tích từng bước (diễn giải)

**Bước 1 - Đổi giờ thành FTE để kiểm tra độ hợp lý.** 310.000 giờ / (176 giờ × 12 tháng) ≈ **147 FTE** quy đổi. Con số "97% tiết kiệm FTE" và "45 nhân sự" (đầu 2021) đo ở **thời điểm và phạm vi khác nhau**; không so trực tiếp được.

**Bước 2 - Đọc "ROI gấp 2".** Không công bố công thức, chu kỳ hay chi phí. Nếu là tổng lợi ích gấp 2 lần đầu tư trong 3 năm thì khiêm tốn hơn nhiều so với 650-800% của O2; cũng không biết hai bên tính cùng định nghĩa không.

**Bước 3 - Quỹ đạo.** 75 robot (đầu 2021) → gần 300 (cuối 2021) → mở rộng sang tự động hóa thông minh. Mở rộng nhanh đòi hỏi quản trị bot; nguồn công khai **không mô tả** cơ chế quản trị, nên không kết luận.

#### Bài học

Với số liệu từ nhà cung cấp, hỏi: **đếm FTE thế nào, thời kỳ nào, có gồm bảo trì, FTE "tiết kiệm" đi đâu?** Nhiệm vụ ngân hàng (khối lượng lớn, quy tắc rõ) thuận lợi hơn việc của SME nhỏ, nên đừng ngoại suy tỷ lệ.

### 3.5. Case study SME Việt Nam: Công ty phân phối "Minh Phát" tự động hóa văn phòng (GIẢ ĐỊNH MINH HỌA)

> Tên doanh nghiệp và **mọi số liệu** dưới đây là hư cấu để luyện phân tích.

#### Bối cảnh

Minh Phát phân phối đồ gia dụng ở TP.HCM, 35 nhân viên, 3 kế toán và 4 nhân viên đơn hàng. Đơn đến từ Zalo, email, sàn; nhập tay vào phần mềm bán hàng. Kế toán đối chiếu sao kê thủ công, mùa cuối năm làm thêm giờ, có đơn nhập trùng và xuất sai. Giám đốc muốn "mua robot".

#### Số liệu đầu vào

| Mã | Quy trình | Số lần/tháng | Phút/lần | Giờ/tháng |
|----|-----------|--------------|----------|-----------|
| A | Nhập đơn từ Zalo/email/sàn | 2.400 | 6 | 240,0 |
| B | Đối chiếu sao kê - công nợ | 1.500 | 3 | 75,0 |
| C | Nhập hóa đơn đầu vào | 600 | 5 | 50,0 |
| D | Báo cáo tồn kho ngày | 26 | 45 | 19,5 |
| E | Xử lý khiếu nại | 120 | 25 | 50,0 |
| | **Tổng** | | | **434,5** |

Chi phí giờ công đầy đủ: lương 11.000.000 đ/tháng × 1,235 (bảo hiểm, phúc lợi) / 176 giờ ≈ **77.188 đ/giờ**.

#### Phân tích từng bước

**Bước 1 - Chấm điểm (mục 2.1.2).** Thứ tự tiêu chí: khối lượng, quy tắc, dữ liệu, ổn định, chi phí lỗi, rủi ro đảo.

| Quy trình | Điểm từng tiêu chí | Tổng có trọng số | Quyết định |
|-----------|--------------------|------------------|------------|
| B | 4,5,4,4,4,3 | **4,10** | Làm trước |
| A | 5,4,3,4,4,4 | **4,05** | Làm trước (chuẩn hóa mẫu đặt hàng) |
| D | 2,5,5,5,2,5 | **3,95** | Dễ, nhưng ít giờ |
| C | 3,4,4,4,3,4 | **3,65** | Xem xét sau |
| E | 2,1,2,2,5,1 | **2,00** | **Không tự động hóa** (phán đoán, rủi ro cao) |

**Bước 2 - Bỏ và chuẩn hóa trước.** Đại lý gửi đơn theo **một mẫu**; sao kê tải dạng file; D thử bật báo cáo có sẵn của phần mềm.

**Bước 3 - Giờ tiết kiệm có tính ngoại lệ** (A-D, công thức 2.2.1).

| Quy trình | $t_c$ / $e$ / $t_x$ | Giờ tiết kiệm/tháng | Quy tiền (đ, chưa tính $r$) |
|-----------|---------------------|---------------------|-----------------------------|
| A | 0,8 / 15% / 9 | 158,8 | 12.257.375 |
| B | 0,3 / 12% / 6 | 50,4 | 3.890.250 |
| C | 0,7 / 10% / 8 | 35,7 | 2.755.594 |
| D | 5 / 4% / 60 | 16,4 | 1.264.331 |
| **Tổng** | | **261,3** (≈ 1,48 FTE) | **20.167.550** |

**Bước 4 - Ba phương án cho A-D** ($r$ = 60%; năm 1 đạt 70% do đưa vào dần; chi phí lỗi hiện tại: (2.400+1.500+600) × 1,5% × 80.000 đ = 5.400.000 đ/tháng, giả định tự động hóa giảm 60%; chiết khấu 14%/năm).

| Phương án | Chi phí ban đầu | Chi phí/tháng | Hệ số hiệu quả | TCO 3 năm |
|-----------|-----------------|----------------|----------------|-----------|
| API + workflow | 150 triệu | 5,0 triệu | 100% | 330 triệu |
| RPA | 240 triệu | 9,5 triệu | 95% | 582 triệu |
| AI agent | 180 triệu | 13,0 triệu | 90% | 648 triệu |

| Phương án | Lợi ích/tháng khi ổn định | ROI 3 năm | Hoàn vốn | NPV (14%) | IRR |
|-----------|---------------------------|-----------|----------|-----------|-----|
| API + workflow | 15,34 triệu | 50,6% | 19,8 tháng | **+89,6 triệu** | 43,6% |
| RPA | 14,57 triệu | −18,9% | 57,6 tháng | −144,7 triệu | −22,1% |
| AI agent | 13,81 triệu | −31,0% | không trong 10 năm | −201,1 triệu | âm |

(Kết quả xếp hạng phụ thuộc hoàn toàn vào giả định chi phí ở bảng trên, không phải tính chất cố hữu của công nghệ. Ở công ty khác, nơi phần mềm không có API, RPA có thể là lựa chọn duy nhất.)

**Bước 5 - Độ nhạy của phương án API.**

| $r$ (hiện thực hóa) | 20% | 40% | 60% | 80% | 100% |
|---------------------|-----|-----|-----|-----|------|
| NPV (triệu đ) | −109,6 | −10,0 | 89,6 | 189,3 | 288,9 |

| Khối lượng so với hiện tại | 50% | 75% | 100% | 125% |
|----------------------------|-----|-----|------|------|
| NPV (triệu đ) | −59,8 | 14,9 | 89,6 | 164,4 |

- Điểm hòa vốn NPV: **$r$ ≈ 42%**.
- Chi phí xây dựng tăng 50% (225 triệu): NPV còn 14,6 triệu.
- Không tính lợi ích giảm lỗi: NPV chỉ còn 9,6 triệu.
- Kịch bản xấu (225 triệu, 6,5 triệu/tháng, hiệu quả 80%, $r$ 40%, không giảm lỗi): **NPV −246,7 triệu**.

**Bước 6 - Làm theo pha.** Pha 1 chỉ A + B: giờ tiết kiệm 209,2/tháng, lợi ích ≈ 12,50 triệu/tháng; giả định chi phí ban đầu 95 triệu, 3,0 triệu/tháng → TCO 203 triệu, **NPV +130,1 triệu**, hoàn vốn **14,7 tháng**. Cao hơn làm cả A-D (+89,6 triệu): **C và D không bù được phần chi phí tăng thêm** theo các giả định này.

#### Diễn giải

"Mua robot" là câu trả lời cho câu hỏi chưa đặt. Giá trị nằm ở hai quy trình khối lượng lớn; và **mọi con số sống hay chết theo $r$**: nếu 209 giờ rải ra mà không ai đổi lịch, không có đồng nào.

#### Kế hoạch hành động 90 ngày

| Tuần | Việc | Tiêu chí qua cổng |
|------|------|-------------------|
| 1-2 | Bấm giờ, đếm lỗi, chuẩn hóa mẫu đơn | Có đường cơ sở |
| 3-6 | Thí điểm B trên 1 tháng sao kê thật | Ngoại lệ ≤ 15% |
| 7-12 | Thí điểm A với 3 đại lý lớn, người duyệt 100% đơn | Lỗi nghiêm trọng = 0; $t_c$ ≤ 1 phút |
| 13 | Quyết định mở rộng/dừng | $r$ ≥ 45% có kế hoạch cụ thể (bỏ làm thêm, chuyển 1 người sang thu nợ) |

Nói với 7 người liên quan: mục tiêu là bỏ làm thêm và không tuyển thêm mùa cao điểm; ai được giải phóng giờ sẽ nhận việc chăm sóc đại lý, có đào tạo.

---

## IV. Ứng dụng cho SME

### 4.1. Bắt đầu nhỏ: ứng viên phổ biến

| Phòng ban | Ứng viên tốt | Công cụ hợp lý để bắt đầu |
|-----------|--------------|---------------------------|
| Bán hàng | Phản hồi form, tạo khách vào CRM, nhắc theo dõi | Tính năng CRM, workflow |
| Kế toán | Đối chiếu sao kê, nhắc công nợ (có người duyệt) | Tính năng phần mềm kế toán, API ngân hàng |
| Kho | Cảnh báo tồn dưới ngưỡng, báo cáo ngày | Báo cáo/cảnh báo sẵn có |
| Nhân sự | Onboarding checklist, nhắc hợp đồng hết hạn | Workflow |
| CSKH | Phân loại tin nhắn, gợi ý trả lời | AI + người duyệt |

Công cụ Việt Nam và giá: xem [công cụ quản trị SME](../cong-cu-quan-tri-doanh-nghiep-sme.md). Nhiều nhu cầu giải quyết được bằng **nâng gói phần mềm đang dùng**.

### 4.2. Tự làm, thuê ngoài hay mua sẵn?

| Cách | Ưu | Rủi ro |
|------|----|--------|
| Tự làm (citizen developer) | Rẻ, nhanh, hiểu nghiệp vụ | Người làm nghỉ là không ai hiểu; thiếu kiểm soát |
| Thuê đơn vị triển khai | Có chuyên môn | Phụ thuộc; phải yêu cầu **mã/luồng, tài liệu, tài khoản thuộc công ty** |
| Mua phần mềm chuyên dụng | Đã đóng gói quy định | Kém linh hoạt, khóa nhà cung cấp |

### 4.3. Hợp đồng và bàn giao (khi thuê ngoài)

- Phạm vi: danh sách quy trình, tỷ lệ ngoại lệ mục tiêu, cách đo.
- Sở hữu: tài khoản, giấy phép, mã/luồng, dữ liệu đứng tên công ty.
- Bảo trì: thời gian phản hồi khi giao diện/quy định đổi, giá sửa.
- Dữ liệu cá nhân: thỏa thuận xử lý dữ liệu, nơi lưu, xóa khi kết thúc.
- Thanh toán theo mốc gắn với kết quả đo trên dữ liệu thật.

### 4.4. KPI vận hành bot

| KPI | Công thức | Vì sao |
|-----|-----------|--------|
| STP | Giao dịch không cần người / tổng giao dịch | Chất lượng thật |
| Tỷ lệ ngoại lệ | Ngoại lệ / tổng | Đầu vào của công thức giờ tiết kiệm |
| Tỷ lệ bị đảo lại | Kết quả bot phải sửa / tổng | Phát hiện lỗi "im lặng" |
| Thời gian khôi phục | Từ lúc hỏng đến khi chạy lại | Độ phụ thuộc |
| $r$ thực tế | Tiền tiết kiệm thật / tiền lý thuyết | Kiểm tra lời hứa ban đầu |

Đưa vào [dashboard KPI](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md); xem thêm [quản lý chất lượng](../6-operations-management/02-quality-management.md) cho tư duy phòng lỗi.

### 4.5. Rủi ro kỳ vọng: đưa rủi ro vào bảng tính (giả định minh họa)

$$\text{Tổn thất kỳ vọng/năm} = \sum p_{tháng} \times L \times 12$$

| Sự cố | Xác suất/tháng | Thiệt hại $L$ | Kỳ vọng/năm |
|-------|----------------|---------------|-------------|
| Bot chi tiền sai | 2% | 300 triệu | 72 triệu |
| Bot ngừng 2 ngày | 25% | 8 triệu | 24 triệu |
| Gửi nhầm dữ liệu khách | 1% | 150 triệu | 18 triệu |

Khoản 72 triệu/năm cho chi tiền sai đủ đảo dấu NPV nhiều dự án nhỏ → **bot không được tự chi tiền; người duyệt**. Xác suất ở đây là ước đoán; giá trị của bảng là buộc ta bàn về nó.

### 4.6. Sai lầm điển hình

1. Tự động hóa quy trình chưa viết ra được.
2. Lấy demo 10 mẫu đẹp làm bằng chứng.
3. Tính giờ tiết kiệm không trừ kiểm tra/ngoại lệ, coi $r$ = 100%.
4. Dùng tài khoản cá nhân của nhân viên cho bot.
5. Không có người chủ sở hữu khi người làm bot nghỉ.
6. Cho AI gửi/chi/xóa mà không duyệt.
7. Giấu mục đích với nhân viên.
8. Mua giấy phép theo năm trước khi thí điểm.

---

## V. Tools & Templates

### 5.1. Nhóm công cụ (không xếp hạng; giá tham khảo, có thể thay đổi)

| Nhóm | Ví dụ | Ghi chú chọn |
|------|-------|--------------|
| Workflow/iPaaS | Zapier, Make, n8n, Power Automate | Xem cách tính đơn vị (2.4) |
| RPA | UiPath, Power Automate (desktop/unattended), Automation Anywhere, Blue Prism, akaBot | Hỏi chi phí bot unattended, máy chạy, orchestrator |
| Vẽ quy trình | draw.io, Lucidchart, giấy và bút | Công cụ không quan trọng bằng đi xem thực địa |
| Process mining | Celonis, Microsoft Process Mining | Đọc nhật ký hệ thống để vẽ quy trình thực; thường dành cho doanh nghiệp lớn |
| Quản lý bí mật | Trình quản lý mật khẩu doanh nghiệp | Cho tài khoản bot |

### 5.2. Mẫu "Phiếu quy trình" (một trang/quy trình)

```
Tên quy trình:                          Chủ sở hữu:            Người thay thế:
Kích hoạt bởi:                          Đầu ra:
Số lần/tháng:        Phút/lần (đo):     Lỗi/tháng:             Chi phí/lỗi:
Các bước (1-10):
Ngoại lệ đã biết:                       Ai xử lý:
Hệ thống liên quan / có API?:
Dữ liệu cá nhân? (loại):
Bước không đảo ngược được (cần duyệt):
Điểm chấm (6 tiêu chí):                 Quyết định: Bỏ / Chuẩn hóa / Bật tính năng / API / Workflow / RPA / AI+duyệt / Giữ tay
```

### 5.3. Mẫu "Hồ sơ bot"

```
Mã bot:            Mục đích:                     Ngày lên:
Chủ sở hữu:        Tài khoản bot:                Quyền:
Trần mỗi lượt (số giao dịch / giá trị):
Cảnh báo gửi ai, qua kênh nào:
Cách dừng khẩn cấp:                              Quy trình thủ công dự phòng:
Phiên bản & cách quay lại:                       Ngày rà soát tiếp theo:
```

### 5.4. Bảng tính Excel/Google Sheets

| Ô | Công thức (ví dụ) |
|---|-------------------|
| B2..B6 | V, tm, tc, e, tx |
| B7 (giờ tiết kiệm) | `=B2*((1-B5)*(B3-B4)-B5*(B6-B3))/60` |
| B8 (giờ công) | chi phí đầy đủ/giờ |
| B9 (r), B10 (lỗi tránh được/tháng) | nhập |
| B11 (lợi ích/tháng) | `=B7*B8*B9+B10` |
| B12 (chi phí ban đầu), B13 (chi phí/tháng) | nhập |
| B14 (hoàn vốn) | `=IF(B11>B13,B12/(B11-B13),"Không hoàn")` |
| NPV | `=-B12+NPV(14%,năm1,năm2,năm3)` |

Công thức B14 giả định lợi ích ổn định từ tháng đầu; nếu có giai đoạn đưa vào dần thì hoàn vốn thật dài hơn.

### 5.5. Script Python tính giờ tiết kiệm và hoàn vốn

```python
def gio_tiet_kiem(V, tm, tc, e, tx):
    return V * ((1 - e) * (tm - tc) - e * (tx - tm)) / 60

def npv(k, cfs):
    return sum(cf / (1 + k) ** t for t, cf in enumerate(cfs))

H = gio_tiet_kiem(2400, 6, 0.8, 0.15, 9)     # 158.8 giờ (quy trình A)
loi_ich = H * 77_188 * 0.6                   # chưa gồm lỗi tránh được
print(round(H, 1), round(loi_ich))
```

---

## VI. Bài tập thực hành

### Câu 1. Giờ tiết kiệm (cơ bản)

Một quy trình 1.800 lần/tháng, làm tay 4 phút. Bot: kiểm tra 0,5 phút, ngoại lệ 10%, mỗi ngoại lệ 8 phút. Giờ công 90.000 đ. Tính (a) giờ làm tay; (b) giờ tiết kiệm.

**Đáp án**: (a) 1.800 × 4 / 60 = **120 giờ** (10,8 triệu đ/tháng, ≈ 129,6 triệu/năm). (b) H = 1.800 × [0,9 × 3,5 − 0,1 × 4] / 60 = **82,5 giờ** (không phải 120).

### Câu 2. Hoàn vốn

Dùng kết quả câu 1, $r$ = 50%, chi phí ban đầu 60 triệu, 1,5 triệu/tháng. Tính lợi ích ròng, hoàn vốn, ROI và NPV 3 năm (14%, dòng tiền năm).

**Đáp án**: lợi ích = 82,5 × 90.000 × 0,5 = **3.712.500 đ/tháng**; ròng **2.212.500 đ**; hoàn vốn 60 / 2,2125 ≈ **27,1 tháng**; ROI 3 năm ≈ **17,2%**; NPV ≈ **+1,6 triệu đ** - gần hòa vốn, chỉ cần $r$ hay ngoại lệ xấu đi một chút là âm.

### Câu 3. Chuỗi bước

Quy trình AI gồm 8 bước, mỗi bước đúng 98%, 3.000 giao dịch/tháng. Bao nhiêu giao dịch kỳ vọng có ít nhất một lỗi?

**Đáp án**: P = 0,98⁸ ≈ 85,1% trót lọt; lỗi ≈ (1 − 0,851) × 3.000 ≈ **448 giao dịch**. Cần kiểm tra giữa các bước.

### Câu 4. Ngưỡng ngoại lệ

$t_m$ = 4, $t_c$ = 0,5, $t_x$ = 8 phút. Tỷ lệ ngoại lệ bao nhiêu thì tự động hóa hết tiết kiệm thời gian?

**Đáp án**: e* = 3,5 / (3,5 + 4) ≈ **46,7%**.

### Câu 5. Chọn công cụ (tình huống)

Cửa hàng cần lấy đơn từ một cổng đối tác **không có API**, giao diện đổi mỗi 2 tháng, 40 đơn/tuần.

**Gợi ý đáp án**: khối lượng nhỏ (≈ 170 đơn/tháng), giao diện hay đổi → RPA khó hoàn vốn. Trước tiên hỏi đối tác file xuất/email định kỳ; nếu không được, giữ thủ công có mẫu nhập nhanh, đo lại sau 6 tháng.

### Câu 6. Quản trị và đạo đức

Sếp muốn bot tự khóa đại lý quá hạn công nợ. Bạn đề xuất gì?

**Gợi ý đáp án**: kiểm chứng dữ liệu (thanh toán đã ghi nhận chưa, có tranh chấp không), bot chỉ **đề xuất** danh sách, người duyệt, thông báo trước, đường khiếu nại, theo dõi tỷ lệ bị đảo - rút từ case Robodebt.

---

## PHỤ LỤC: CHECKLIST TỰ ĐỘNG HÓA & RPA TỔNG HỢP

### A. Trước khi làm

□ Đã hỏi: bước này có cần tồn tại không?
□ Quy trình viết được trên 1 trang, đã đo phút/lần, số lần, số lỗi (đường cơ sở).
□ Đã kiểm tra tính năng sẵn có và API trước khi nghĩ tới RPA/AI.
□ Đã chấm 6 tiêu chí và biết nút thắt của cả chuỗi.
□ Đã tính giờ tiết kiệm có kiểm tra và ngoại lệ, với $r$ < 100%.
□ Đã tính TCO 3 năm gồm bảo trì; thử kịch bản xấu.
□ Đặt trước tiêu chí dừng của thí điểm.

### B. Khi triển khai

□ Thử trên dữ liệu thật ít nhất một chu kỳ tháng.
□ Tài khoản bot riêng, quyền tối thiểu, không dùng mật khẩu cá nhân.
□ Trần giao dịch/giá trị, cảnh báo có người nhận, kill switch.
□ Người thứ hai kiểm tra trước khi đưa lên; có cách quay lại.
□ Hành động không đảo ngược hoặc gây bất lợi cho người khác có người duyệt.
□ Đã rà dữ liệu cá nhân, nơi lưu, nghĩa vụ AI (đối chiếu văn bản hiện hành).

### C. Con người

□ Đã nói rõ mục đích với người bị ảnh hưởng và mời họ thiết kế.
□ Có kế hoạch cụ thể cho giờ được giải phóng.
□ Nếu ảnh hưởng việc làm: đối chiếu Điều 42, 44, 47 Bộ luật Lao động và hỏi luật sư.

### D. Sau khi chạy

□ Theo dõi STP, ngoại lệ, tỷ lệ bị đảo, $r$ thực tế.
□ Rà soát bot mỗi quý; tắt bot không còn dùng, khóa tài khoản.
□ Tập lại quy trình thủ công dự phòng.

### E. Bảng công thức và khung tổng hợp

| Nội dung | Công thức/khung |
|----------|-----------------|
| Giờ tiết kiệm | $H = V[(1-e)(t_m-t_c) - e(t_x-t_m)]/60$ |
| Ngoại lệ hòa vốn | $e^* = (t_m-t_c)/[(t_m-t_c)+(t_x-t_m)]$ |
| Độ tin cậy chuỗi | $P = p^n$ |
| Lợi ích tháng | $B = H \times c \times r + \text{lỗi tránh được}$ |
| Hoàn vốn | $\text{Đầu tư} / (B - \text{chi phí tháng})$ |
| ROI 3 năm | $(\text{Lợi ích} - TCO)/TCO$ |
| NPV | $\sum_{t} CF_t/(1+k)^t$ |
| Tổn thất kỳ vọng | $\sum p \times L$ |
| Thứ tự ưu tiên | Bỏ → Chuẩn hóa → Tính năng sẵn có → API → Workflow → RPA → AI + duyệt |

### F. Liên kết nội bộ

- [01 - Chiến lược chuyển đổi số](./01-digital-transformation-strategy.md)
- [02 - Điện toán đám mây](./02-cloud-computing.md)
- [03 - AI/ML cho kinh doanh](./03-ai-ml-for-business.md)
- [05 - An ninh mạng](./05-cybersecurity.md)
- [07 - IoT](./07-iot-internet-of-things.md)
- [Thiết kế quy trình](../6-operations-management/01-process-design-analysis.md) · [TOC](../6-operations-management/09-theory-of-constraints.md)

*Tài liệu tham khảo: Lacity, M., Willcocks, L. & Craig, A. (2015), "Robotic Process Automation at Telefónica O2", LSE OUWRPS 15/02; U.S. SEC, Release No. 70694 (16/10/2013), Knight Capital Americas LLC; Royal Commission into the Robodebt Scheme, Report (07/2023); VnExpress (19/02/2021), akaBot và FPT IS về TPBank; Hammer, M. (1990), HBR; Bainbridge, L. (1983), "Ironies of Automation", Automatica; Parasuraman, Sheridan & Wickens (2000), IEEE Trans. SMC-A; Autor, D. (2015), Journal of Economic Perspectives; ILO Working Paper 140 (2025); EY, "Get ready for robots"; Gartner (25/6/2025); trang giá Zapier, Make, n8n, Microsoft Power Automate, UiPath (tra 12/2026); các văn bản pháp luật nêu ở mục 2.6 (cần đối chiếu bản hiện hành).*
