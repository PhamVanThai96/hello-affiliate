# 09. Thiết kế Dashboard KPI (KPI Dashboard Design) - Từ chiến lược đến chỉ số, từ chỉ số đến màn hình ra quyết định

> **Mục tiêu**: Biết biến chiến lược thành một bộ KPI ít mà đúng, định nghĩa từng chỉ số đủ chặt để hai người tính ra cùng một con số, dựng "nguồn sự thật duy nhất" cho SME, thiết kế dashboard mà người dùng thực sự mở mỗi tuần để quyết định, và quản lý vòng đời để dashboard không thành "nghĩa địa biểu đồ".

*Phạm vi*: file này là **thiết kế hệ thống KPI + dashboard**. Không lặp lại: nguyên lý nhận thức thị giác, chọn loại biểu đồ, biểu đồ gây hiểu lầm, so sánh công cụ ở [05-data-visualization.md](./05-data-visualization.md); khung Balanced Scorecard ở [06-balanced-score-card.md](../1-strategic-management/06-balanced-score-card.md); KPI/OKR dùng để **đánh giá nhân sự** (trọng số, thang điểm, MBO) ở [03-performance-management.md](../7-human-resource-management/03-performance-management.md); số liệu mô tả nền ở [01-descriptive-analytics.md](./01-descriptive-analytics.md); phân tích nguyên nhân khi KPI lệch ở [02-diagnostic-analytics.md](./02-diagnostic-analytics.md); CLV chi tiết ở [03-customer-life-time-value.md](../2-marketing-management/03-customer-life-time-value.md). Ở đây chỉ nói phần còn thiếu: **chọn KPI nào, định nghĩa ra sao, đặt lên màn hình thế nào, vận hành thế nào**.

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist và công thức tổng hợp

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà dashboard KPI giải quyết

Một chủ shop bán hàng đa kênh mở ba tab: Shopee Seller Centre, TikTok Shop và Excel của kế toán. Ba nơi cho ba con số "doanh thu tháng 11" khác nhau (vì mỗi nơi tính trước/sau hoàn, trước/sau chiết khấu khác nhau). Cuộc họp thứ Hai mất 40 phút để cãi nhau xem **con số nào đúng**, chỉ còn 10 phút để quyết định. Đây là ba bệnh kinh điển:

| Bệnh | Triệu chứng | Hậu quả |
|---|---|---|
| **Nhiều nguồn, nhiều phiên bản số** | Mỗi phòng một file, mỗi file một cách tính | Họp để đối chiếu thay vì để quyết định |
| **Quá tải chỉ số** | Màn hình 40 biểu đồ, không biết nhìn đâu | Người dùng bỏ không mở; dashboard chết |
| **Chỉ số sai chỗ** | Đo cái dễ đo (lượt xem, số ticket) thay vì cái quan trọng | Con người tối ưu con số, không tối ưu kết quả (mục 2.9) |

**Dashboard KPI tốt** trả lời ba câu hỏi trong vài giây: *Đang tốt hay xấu so với mục tiêu? Đang xu hướng đi lên hay xuống? Nếu xấu thì ai phải làm gì, bắt đầu nhìn ở đâu?* Nếu không dẫn tới hành động, nó chỉ là báo cáo trang trí.

### 1.2. Nguồn gốc lý thuyết

- **Peter Drucker, *The Practice of Management* (1954)**: "quản trị theo mục tiêu" (MBO) - nền tảng của việc đặt chỉ tiêu có thể đo.
- **Kaplan & Norton, Balanced Scorecard (1992, *Harvard Business Review*)**: chỉ đo tài chính là "nhìn qua gương chiếu hậu", cần bốn góc nhìn; chi tiết ở file BSC.
- **Stephen Few, *Information Dashboard Design* (2006)**: định nghĩa dashboard là "hiển thị trực quan những thông tin quan trọng nhất cần để đạt một hay nhiều mục tiêu, được hợp nhất trên **một màn hình** để có thể theo dõi trong nháy mắt". Few là người nhấn mạnh tính "một màn hình, xem nhanh".
- **Goodhart (1975) / Campbell (1979)**: khi một thước đo trở thành mục tiêu, nó không còn là thước đo tốt; xem 2.9.
- **Amazon - "controllable input metrics" và Weekly Business Review (WBR)**: Amazon phân biệt chỉ số đầu vào kiểm soát được và chỉ số đầu ra; được trình bày trong sách *Working Backwards* của Colin Bryar & Bill Carr (2021). Xem case 3.1.

### 1.3. Từ chiến lược đến KPI: "cây truyền dẫn"

```
 CHIẾN LƯỢC (vd: "tăng trưởng có lãi, giữ khách quay lại")
        │
        ▼
 MỤC TIÊU ĐỊNH TÍNH  (3-5 mục tiêu / năm)
        │   "Tăng lợi nhuận kênh Website"
        ▼
 CÂU HỎI QUYẾT ĐỊNH  (người dùng phải ra quyết định gì?)
        │   "Tăng hay giảm ngân sách quảng cáo kênh X tuần này?"
        ▼
 KPI (đầu ra - lagging)  ──►  KPI ĐẦU VÀO (leading, kiểm soát được)
        │   Lợi nhuận đóng góp           CAC, tỷ lệ chuyển đổi, tỷ lệ hoàn
        ▼
 CHỈ SỐ CHẨN ĐOÁN (drill-down)  ──►  dữ liệu thô (đơn hàng)
```

Quy tắc đặt tên: **chiến lược → mục tiêu → câu hỏi quyết định → KPI**. Đi ngược (có sẵn dữ liệu rồi mới "xem đo được gì") là nguồn gốc của dashboard đầy biểu đồ nhưng không ai dùng. BSC cung cấp bốn góc nhìn (Tài chính, Khách hàng, Quy trình nội bộ, Học hỏi & Phát triển); file này đi tiếp: mỗi góc chọn **1-3 KPI** và định nghĩa chúng chặt đến mức máy tính được.

### 1.4. Phân biệt các lớp chỉ số

| Lớp | Câu hỏi | Ví dụ SME bán lẻ | Vòng xem |
|---|---|---|---|
| **Chỉ số kết quả (lagging / output)** | Ta đã đạt gì? | Doanh thu thuần, lợi nhuận đóng góp | Tuần/tháng |
| **Chỉ số dẫn dắt (leading / input)** | Điều gì sẽ quyết định kết quả? | Tỷ lệ chuyển đổi, số khách mới, tỷ lệ còn hàng | Ngày/tuần |
| **Chỉ số chẩn đoán** | Vì sao lệch? | Hoàn theo lý do, doanh thu theo SKU | Khi có cảnh báo |
| **Chỉ số vận hành sức khỏe** | Hệ thống có đáng tin không? | Độ trễ làm mới dữ liệu, % đơn thiếu thông tin | Liên tục |
| **Vanity metric** (chỉ số hào nhoáng) | Nghe hay nhưng không dẫn tới quyết định | Lượt xem, lượt thích, số tải app | Tránh |

Điểm then chốt của "leading vs lagging": **lagging cho biết kết quả quá muộn để sửa**; leading cho phép can thiệp sớm nhưng phải chứng minh nó thực sự dự báo kết quả (nếu quan hệ bằng không hoặc âm thì bỏ chỉ số đó - đây chính là chức năng "an toàn" của WBR ở Amazon).

---

## II. Chi tiết từng thành phần

### 2.1. Tiêu chí một KPI tốt

SMART (Specific, Measurable, Achievable, Relevant, Time-bound; nguồn gốc ở file performance management) là điều kiện cần. Cho dashboard cần bổ sung:

| Tiêu chí | Câu kiểm tra | Ví dụ đạt | Ví dụ trượt |
|---|---|---|---|
| **Gắn quyết định** | Nếu số này đổi, ai sẽ làm khác đi? | "Tỷ lệ hoàn TikTok" → đổi chính sách mô tả sản phẩm | "Lượt xem trang" |
| **Hành động được (actionable)** | Người xem có đòn bẩy để tác động? | CAC theo kênh | Doanh thu toàn thị trường |
| **Một chủ sở hữu** | Có đúng một người chịu trách nhiệm số này? | "Trưởng kênh Shopee" | "Cả phòng" |
| **So sánh được** | Có mục tiêu hoặc kỳ trước? | 5,4% vs mục tiêu 5,0% | "5,4%" đứng một mình |
| **Khó bị thao túng** | Có cách đạt số mà làm hại thật? | Tỷ lệ giải quyết ngay lần đầu | "Số ticket đóng trong 24h" (case 3.3) |
| **Có ngưỡng** | Bao nhiêu thì xanh/vàng/đỏ? | ≥100% / 90-100% / <90% | Không ngưỡng |

**Vì sao mỗi KPI phải có "một chủ sở hữu"?** Bài toán *diffusion of responsibility*: số của mọi người là số của không ai. Khi một chỉ số lệch, câu hỏi đầu tiên là "ai nhận cuộc gọi lúc đó?"; chưa có tên thì chưa phải KPI.

### 2.2. Định nghĩa chỉ số: "thẻ KPI" (KPI definition card)

Hai người cùng tính "tỷ lệ hoàn" có thể ra 5,4% (theo số đơn) và 6,1% (theo giá trị). Vì vậy mỗi KPI cần **thẻ định nghĩa** gồm bảy trường:

| Trường | Nội dung | Ví dụ: Tỷ lệ hoàn |
|---|---|---|
| Tên & mã | Tên thống nhất, mã duy nhất | `KPI_RETURN_RATE` |
| Câu hỏi nó trả lời | 1 câu | "Bao nhiêu % đơn bị khách trả lại?" |
| **Công thức** | Tử, mẫu, đơn vị, loại trừ | Số đơn hoàn / tổng số đơn đã giao trong kỳ (theo ngày tạo đơn); loại trừ đơn huỷ trước khi giao |
| **Nguồn dữ liệu** | Bảng, hệ thống, trường | Bảng `orders`, trường `returned`; xuất từ sàn + POS |
| **Chủ sở hữu** | Người chịu trách nhiệm | Trưởng kênh |
| **Tần suất** | Làm mới và xem | Làm mới hàng ngày 06:00; xem hàng tuần |
| **Ngưỡng & hành động** | Xanh/vàng/đỏ + việc cần làm | ≤5,0% xanh; 5,0-6,0% vàng; >6,0% đỏ → rà soát mô tả/đóng gói trong 48h |

Hai chi tiết hay bị bỏ: **"kỳ nào tính vào"** (hoàn của đơn tháng 10 nhưng xảy ra tháng 11 tính vào tháng nào? chọn *theo ngày tạo đơn* hay *theo ngày hoàn*; đây là tranh cãi muôn thuở giữa bán hàng và kế toán) và **loại trừ** (đơn thử, đơn nội bộ, đơn tặng). Quy chuẩn tính theo ngày tạo đơn hay ngày hoàn nên chốt một lần và ghi vào thẻ.

### 2.3. Cây KPI theo vai trò

Một dashboard cho mọi người = dashboard cho không ai. Thiết kế **một trang tổng quan (CEO) + một trang mỗi chức năng**, mỗi trang 5-9 KPI.

| Vai trò | Câu hỏi quyết định | KPI cốt lõi (leading → lagging) |
|---|---|---|
| **CEO/Chủ DN** | Doanh nghiệp có đang tạo tiền không? | Doanh thu thuần; biên lợi nhuận gộp; lợi nhuận đóng góp; số dư tiền & số ngày chạy được (cash runway); tăng trưởng so cùng kỳ |
| **Bán hàng** | Kênh nào đáng đẩy? | Số đơn; AOV; tỷ lệ chuyển đổi; doanh thu theo kênh/SKU; tỷ trọng đơn giảm giá |
| **Marketing** | Đồng quảng cáo cuối còn sinh lãi không? | CAC; ROAS; số khách mới; tỷ lệ mua lại; LTV/CAC |
| **Vận hành/Kho** | Hàng có đủ và có kịp không? | Vòng quay tồn kho; tỷ lệ còn hàng (in-stock); đơn giao đúng hạn; tỷ lệ hoàn do lỗi vận hành |
| **Tài chính** | Có đủ tiền, có thu được tiền không? | DSO; DPO; tiền mặt; biên đóng góp; chênh lệch ngân sách (xem [05-variance-analysis.md](../4-accounting/05-variance-analysis.md)) |
| **Nhân sự** | Có giữ và dùng đúng người không? | Tỷ lệ nghỉ việc; doanh thu/nhân viên; thời gian tuyển; (chi tiết ở [06-hr-analytics.md](../7-human-resource-management/06-hr-analytics.md)) |
| **CSKH** | Khách có được giải quyết thật không? | Tỷ lệ giải quyết ngay lần đầu (FCR); CSAT; thời gian phản hồi đầu tiên; tỷ lệ mở lại ticket |

Quy tắc **"3 lớp"**: trang CEO chỉ có KPI đầu ra + 1-2 KPI cảnh báo; chi tiết nằm ở trang chức năng; chi tiết hơn nữa nằm ở drill-down (2.7). Nhờ vậy 1 màn hình mà vẫn đi sâu được.

### 2.4. "Nguồn sự thật duy nhất" (Single Source of Truth) và data dictionary

**Vì sao cần?** Khi mỗi bộ phận tự xuất file, "doanh thu" có 3-4 nghĩa. Giải pháp không phải là bắt mọi người cùng dùng một phần mềm, mà là bắt mọi người cùng dùng **một định nghĩa và một nơi lưu số đã tính**. Nơi đó là "nguồn sự thật duy nhất": một bảng (hay một tab, một schema) mà dashboard, báo cáo kế toán, và file họp đều đọc từ đó.

**Data dictionary** (từ điển dữ liệu) là tài liệu đi kèm: mô tả từng trường (field) và từng chỉ số. Mẫu tối thiểu:

| Trường/Chỉ số | Kiểu | Định nghĩa | Nguồn | Chủ sở hữu | Ghi chú |
|---|---|---|---|---|---|
| `order_id` | text | Mã đơn duy nhất trên mọi kênh | Hệ thống đơn hàng | IT/Vận hành | Khóa chính; không được trùng |
| `gross` | VNĐ | Giá trị hàng trước chiết khấu, đã gồm VAT | Sàn/POS | Kế toán | Đối soát với hóa đơn điện tử |
| `discount` | VNĐ | Tổng giảm giá do shop chịu (không gồm voucher sàn) | Sàn/POS | Marketing | Tách rõ voucher sàn |
| `returned` | bool | Đơn đã được trả lại và hoàn tiền | Sàn/POS | CSKH | Cập nhật tối đa T+30 |
| `net_revenue` (chỉ số) | VNĐ | Σ(gross − discount) của đơn **không hoàn** | Tính từ `orders` | Kế toán | Doanh thu thuần dùng cho BCTC quản trị |
| `new_customer` | bool | Đơn đầu tiên của `customer_id` | Tính từ `orders` | Marketing | Phụ thuộc cách ghép ID giữa kênh |

Dictionary nên nằm **cùng chỗ với dữ liệu** (một tab "README" trong Google Sheets, hoặc trong catalog) để không bị lỗi thời. Nguyên tắc: *thay đổi định nghĩa = thay đổi phiên bản*, ghi ngày và lý do (ví dụ "từ 01/10 net_revenue loại đơn hoàn").

### 2.5. Kiến trúc dữ liệu cho SME

```
 NGUỒN                    THU THẬP / BIẾN ĐỔI          LƯU TRỮ              TRÌNH BÀY
 ───────                  ───────────────────          ────────             ──────────
 Shopee/TikTok (export,   ETL/ELT:                     Mức 1: Google        Looker Studio /
  API)                    - lấy dữ liệu                Sheets + Apps        Power BI /
 POS (KiotViet, Sapo...)  - chuẩn hóa cột,             Script (≤ vài        Metabase
 Hóa đơn điện tử, kế toán   múi giờ, tiền tệ           trăm nghìn dòng)
 Quảng cáo (Meta, TikTok  - khử trùng, ghép            Mức 2: BigQuery /
  Ads, Google Ads)           customer_id               Postgres (hàng triệu
 CRM, form, CSKH          - tính chỉ số theo thẻ KPI   dòng, nhiều người)
```

- **ETL vs ELT**: ETL biến đổi *trước* khi nạp (dữ liệu vào kho đã sạch); ELT nạp thô trước rồi biến đổi *trong kho* bằng SQL (rẻ, dễ truy vết, phổ biến với kho đám mây). SME mới bắt đầu: **ELT bằng Google Sheets + công thức/Apps Script**, lên BigQuery khi dòng dữ liệu vượt giới hạn hoặc cần nhiều người truy cập đồng thời.
- **Quy tắc ba tầng dữ liệu**: *raw* (nguyên bản, không sửa) → *clean* (đã chuẩn hóa) → *metrics* (chỉ số theo thẻ KPI). Dashboard chỉ đọc tầng *metrics*. Nếu cần sửa số, sửa ở tầng clean/metrics, không sửa tay trên dashboard.
- **Khi nào lên mức 2**: >1 triệu dòng; file mở chậm >30 giây; nhiều người cùng sửa gây xung đột; cần lịch sử làm mới tự động. Chi phí và giới hạn công cụ ở mục 5.1.

### 2.6. Quy trình thiết kế dashboard (từ người dùng đến bố cục)

1. **Phỏng vấn người dùng (30 phút/người)**: "Sáng thứ Hai bạn mở gì đầu tiên? Quyết định nào bạn đã phải đoán mò tháng trước? Con số nào bạn không tin?". Ghi lại **câu hỏi quyết định**, không ghi "yêu cầu biểu đồ".
2. **Chốt danh sách KPI + thẻ định nghĩa** (mục 2.2) - tối đa 5-9 KPI mỗi trang.
3. **Phác thảo wireframe trên giấy/ASCII** trước khi mở công cụ BI (mục 5.2). Phản hồi trên bản vẽ rẻ gấp hàng chục lần trên dashboard đã dựng.
4. **Dựng bản đầu bằng dữ liệu thật nhỏ**, cho người dùng thử 1-2 tuần.
5. **Kiểm tra "5 giây"**: cho người chưa từng thấy nhìn 5 giây rồi che; hỏi "tháng này tốt hay xấu? chỗ nào cần chú ý?". Không trả lời được → bố cục chưa đúng.
6. **Đo mức sử dụng** (mục 2.10) và rà soát hàng quý.

**Bố cục theo mẫu quét F (F-pattern)**: nghiên cứu theo dõi mắt của Nielsen Norman Group cho thấy người đọc trang web quét theo hình chữ F - thanh ngang trên cùng, thanh ngang ngắn hơn bên dưới, rồi dọc theo cạnh trái. Hệ quả thực hành: **KPI quan trọng nhất ở góc trên bên trái**, hàng thẻ KPI ở trên cùng, biểu đồ xu hướng bên dưới, bảng chi tiết cuối; bộ lọc ở cạnh trên hoặc trái. Đây là heuristic, không phải luật cứng; kiểm tra bằng bài "5 giây".

**Thứ bậc thông tin (information hierarchy)**: kích thước chữ/vị trí/độ tương phản thể hiện mức quan trọng: (1) con số đầu ra lớn nhất, (2) so sánh với mục tiêu/kỳ trước, (3) xu hướng, (4) chi tiết. Nguyên lý thị giác nền (tiền chú ý, màu, nhãn) xem 05-data-visualization.md mục 2.1-2.3, không nhắc lại.

### 2.7. Các thành phần của dashboard

#### 2.7.1. Thẻ KPI (KPI card)

Một thẻ tốt có đủ: **con số hiện tại lớn**, **so kỳ trước** (±%), **so mục tiêu** (% đạt), **trạng thái** (xanh/vàng/đỏ) và **sparkline**. Công thức:

$$\text{Đạt mục tiêu} = \frac{\text{Thực tế}}{\text{Mục tiêu}} \quad (\text{chỉ số càng cao càng tốt}), \qquad \frac{\text{Mục tiêu}}{\text{Thực tế}} \quad (\text{chỉ số càng thấp càng tốt, như tỷ lệ hoàn})$$

$$\text{So kỳ trước} = \frac{\text{Kỳ này}}{\text{Kỳ trước}} - 1$$

Vì sao đảo tử-mẫu cho chỉ số "thấp là tốt"? Để mọi thẻ cùng quy ước: **≥100% luôn là tốt**, giúp người xem không phải suy nghĩ chiều tốt/xấu mỗi lần.

#### 2.7.2. Sparkline và bullet chart

- **Sparkline** (Edward Tufte đề xuất, 2004-2006): đường xu hướng cỡ chữ, không trục, không nhãn; cho thấy hình dạng chuỗi trong 1 ô nhỏ. Dùng cho 12-26 kỳ gần nhất.
- **Bullet chart** (Stephen Few, 2005-2006): thay cho đồng hồ kim (gauge) vốn tốn chỗ và khó so sánh. Một thanh ngang cho giá trị thực, vạch đứng cho mục tiêu, các dải nền nhạt cho vùng kém/đạt/tốt. Đọc nhanh, nhiều KPI xếp chồng gọn.

```
 Doanh thu thuần  ████████████████████│░░░  1,19 tỷ  (mục tiêu 1,15 tỷ)
 Lợi nhuận đóng góp ██████████████░░░░│░░░  277 tr   (mục tiêu 300 tr)
```

#### 2.7.3. Cảnh báo ngưỡng, đèn giao thông và rủi ro màu sắc

Đèn giao thông (xanh/vàng/đỏ) trực quan nhưng có ba bẫy:

1. **Mù màu**: khoảng 8% nam giới gốc Bắc Âu bị mù màu đỏ-lục (ước lượng phổ biến; cần đối chiếu nguồn y khoa); luôn thêm **biểu tượng/chữ** (▲▼, "ĐẠT/CHÚ Ý/KÉM"), không chỉ màu. Chi tiết bảng màu an toàn: 05-data-visualization.md mục 2.3.2.
2. **Ngưỡng cố định gây "mệt mỏi cảnh báo" (alert fatigue)**: nếu ngưỡng đặt ngay tại trung bình, **một nửa số ngày** sẽ đỏ dù không có vấn đề gì, người dùng học cách phớt lờ. Ví dụ mô phỏng ở mục 5.3: ngưỡng cố định cho 28/60 ngày đỏ; giới hạn kiểm soát 3σ chỉ 2/60 ngày đỏ nhưng bắt được cả 5 ngày sự cố thật.
3. **Quá nhiều đỏ = không đỏ nào được xử lý**: giới hạn "tối đa 3 cảnh báo đỏ đồng thời trên trang CEO"; các cảnh báo khác đẩy xuống trang chức năng.

**Vì sao 3σ?** Biểu đồ kiểm soát (control chart) do Walter Shewhart (Bell Labs, 1920s) phát minh để phân biệt *biến thiên bình thường* và *biến thiên bất thường*. Với dữ liệu gần chuẩn, khoảng 99,7% điểm nằm trong ±3σ; điểm ngoài khoảng đó đáng điều tra. Hiệu chỉnh ngưỡng theo biến động tự nhiên của chính chỉ số thay vì "con số tròn".

#### 2.7.4. Drill-down

Quy tắc: mỗi KPI ở trang tổng quan phải **nhấn được** để xuống: theo kênh → theo SKU → theo đơn. Nên giới hạn 3 cấp. Ở mỗi cấp giữ nguyên **định nghĩa chỉ số** (tổng các cấp dưới phải bằng cấp trên - xem kiểm tra đối soát ở 2.8).

#### 2.7.5. So sánh đúng kỳ: mùa vụ và "so cùng kỳ"

Thẻ "so kỳ trước" có bẫy mùa vụ: doanh thu T11 (mùa 11.11) cao hơn trung bình T7-T10 khoảng **19,1%** (ví dụ ở 5.3), nhưng đó là **mùa vụ**, chưa chắc là tăng trưởng. Cách xử lý: (1) thêm so **cùng kỳ năm trước** (YoY) khi có ≥13 tháng dữ liệu; (2) khi chưa đủ, so với **trung bình nhiều kỳ** hoặc kỳ cùng loại (T11 với T11); (3) ghi chú sự kiện (Flash Sale, đổi chính sách giá) lên biểu đồ xu hướng để người xem không diễn giải sai. Lý do: não người tự gán nguyên nhân cho mọi dao động; chú thích giảm việc "giải thích" nhầm.


### 2.8. Chất lượng dữ liệu, đối soát và độ trễ

Dashboard đẹp mà số sai là **tệ hơn không có dashboard**, vì tạo niềm tin giả. Khung kiểm tra (nền tảng chi tiết ở 01-descriptive-analytics.md):

| Kiểm tra | Cách làm | Ngưỡng dung sai gợi ý |
|---|---|---|
| **Đối soát tổng** | Tổng dashboard vs sổ kế toán/hóa đơn điện tử cùng kỳ | ≤0,5% (mục 5.3 mô phỏng lệch 0,74% → phải điều tra) |
| **Khóa trùng** | `order_id` duy nhất; đơn trùng (cùng ngày, khách, giá trị) | 0 |
| **Thiếu giá trị** | % dòng thiếu trường then chốt | <1% |
| **Tính nhất quán các cấp** | Σ kênh = tổng | 0 |
| **Độ trễ làm mới (freshness)** | Thời điểm cập nhật cuối hiển thị trên dashboard | Theo thẻ KPI |

**Độ trễ làm mới (latency)**: KPI cần *bao nhiêu mới* là câu hỏi kinh doanh, không phải kỹ thuật. Doanh thu theo giờ trong ngày Flash Sale cần gần thời gian thực; tỷ lệ hoàn (xác nhận trong 7-30 ngày) chỉ cần hàng ngày và phải ghi chú "chưa chốt" cho các đơn mới. **Luôn hiển thị "Cập nhật lần cuối: dd/mm hh:mm"** trên dashboard; số cũ không ghi ngày còn nguy hiểm hơn số sai.

**Đơn chưa chốt (right-censoring)**: tỷ lệ hoàn của đơn bán hôm qua luôn thấp giả, vì khách chưa kịp hoàn. Cách tránh: chỉ đánh giá tỷ lệ hoàn trên **cohort đã đủ thời gian** (ví dụ đơn >30 ngày) hoặc ghi rõ "đang tạm tính".

### 2.9. Vanity metrics và Định luật Goodhart

**Vanity metric**: số trông đẹp, tăng dễ, nhưng không dẫn đến quyết định hay không gắn với tiền (tổng lượt theo dõi, tổng lượt xem video). Phép thử: *"Nếu số này tăng gấp đôi nhưng doanh thu không đổi, ta có vui không?"* Nếu câu trả lời là "không", nó không nên ở trang CEO.

**Định luật Goodhart**: nhà kinh tế Charles Goodhart (1975, phát biểu về chính sách tiền tệ Anh); phiên bản phổ biến "khi một thước đo trở thành mục tiêu, nó không còn là thước đo tốt". Marilyn Strathern diễn đạt lại (1997). Cơ chế: thước đo là **đại diện (proxy)** cho kết quả thật; khi gắn thưởng/phạt vào proxy, người ta tối ưu proxy, nhiều khi tách khỏi kết quả thật. Cách giảm:

1. **Cặp chỉ số đối trọng**: mỗi KPI "tốc độ" đi kèm 1 KPI "chất lượng" (thời gian đóng ticket + tỷ lệ mở lại; doanh thu + tỷ lệ hoàn).
2. **Đo kết quả cuối** thay vì hoạt động trung gian khi có thể (khách được giải quyết, không phải số ticket đóng).
3. **Không gắn thưởng lớn vào đúng một chỉ số**; xem quy tắc trọng số/gate ở file performance management mục 2.1.3.
4. **Kiểm toán định kỳ** mẫu dữ liệu gốc: số liệu có bị "làm đẹp" không.
5. **Minh bạch định nghĩa** để không thể "lách" bằng cách đổi định nghĩa âm thầm.

Tác động đạo đức của việc gắn KPI với áp lực: xem [08-business-ethics.md](../9-business-law-and-ethics/08-business-ethics.md).

### 2.10. Phân quyền, dữ liệu cá nhân và vòng đời dashboard

**Phân quyền**: nguyên tắc *tối thiểu cần biết* - nhân viên bán hàng thấy doanh thu kênh mình, không cần thấy lương, giá vốn từng SKU. Phân quyền theo **vai trò** (nhóm) thay vì từng người; thu hồi quyền khi nghỉ việc; không chia sẻ dashboard bằng link công khai nếu có dữ liệu khách hàng.

**Dữ liệu cá nhân trên dashboard**: dashboard điều hành thường **chỉ cần số tổng hợp**; tên, số điện thoại, địa chỉ khách thuộc dữ liệu cá nhân. Từ ngày hiệu lực của Luật Bảo vệ dữ liệu cá nhân (nêu trong tài liệu pháp lý của repo là Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP; **cần đối chiếu văn bản hiện hành**), nguyên tắc thực hành: dùng mã hóa/giả danh (`customer_id` thay vì SĐT), ẩn một phần ở drill-down cuối, chỉ người có nhiệm vụ mới thấy chi tiết. Xem [07-data-privacy.md](../9-business-law-and-ethics/07-data-privacy.md).

**Vòng đời dashboard**:

| Giai đoạn | Việc cần làm | Chỉ báo |
|---|---|---|
| Ra mắt | Tập huấn 30 phút, gắn vào cuộc họp tuần | Số người mở tuần đầu |
| Vận hành | Dashboard là **tài liệu cuộc họp chính thức** | **Adoption** = người dùng mở ≥1 lần/tuần ÷ người được cấp quyền |
| Rà soát hàng quý | Hỏi: KPI nào không ai nhìn? KPI nào không dẫn tới hành động? Có KPI mới nào cần? | Số KPI thêm/bỏ |
| **Tắt** | Dashboard không ai mở 90 ngày → thông báo → lưu trữ | Số dashboard hoạt động |

Phép tắc: **mỗi KPI mới thêm vào phải bỏ đi một KPI cũ** (ngân sách chú ý có hạn).

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Amazon, "chỉ số đầu vào kiểm soát được" và Weekly Business Review (WBR)

#### Bối cảnh

Amazon là công ty bán lẻ/điện toán đám mây toàn cầu. Trong cuốn *Working Backwards* (2021), Colin Bryar và Bill Carr (hai cựu lãnh đạo Amazon) mô tả một cơ chế quản trị bằng chỉ số. Số liệu trong case này chỉ gồm mô tả định tính từ sách và các bài tổng hợp; bài viết này **không** trích dẫn con số nội bộ của Amazon.

#### Dữ liệu (cách nhìn nhận chỉ số)

Theo mô tả công khai từ sách và các bài tổng hợp (Holistics, Commoncog - các bài này là nguồn thứ cấp; cần đối chiếu sách để lấy nguyên văn): Amazon tách **chỉ số đầu ra** (doanh thu, lợi nhuận, số đơn) và **chỉ số đầu vào kiểm soát được** (controllable input metrics) - những thứ đội nhóm trực tiếp tác động như độ rộng danh mục hàng, giá, tốc độ giao. Họp **WBR** hàng tuần xem lại mối quan hệ giữa chỉ số đầu vào và đầu ra, theo cấu trúc phân tầng: lãnh đạo toàn công ty, rồi từng bộ phận.

#### Phân tích từng bước

1. **Vấn đề của chỉ số đầu ra**: doanh thu tuần này là kết quả của quyết định cách đây nhiều tuần; không "điều chỉnh" được.
2. **Giải pháp**: tìm chỉ số đầu vào mà đội kiểm soát được và **được cho là** dẫn dắt đầu ra (ví dụ: danh mục hàng có sẵn nhiều hơn → nhiều đơn hơn).
3. **Kiểm chứng giả thuyết hằng tuần**: nếu đầu vào tăng mà đầu ra không tăng (hoặc ngược lại), giả thuyết sai → đổi chỉ số đầu vào. WBR vì vậy là một vòng **học**, không chỉ báo cáo.
4. **Một người chịu trách nhiệm mỗi chỉ số** và họp mang tính chất rà soát ngoại lệ (tập trung chỗ lệch).

Cách đối chiếu cho SME (không dùng số của Amazon): với shop ở mục 5.3, thử giả thuyết "tăng CAC kênh X thì tăng khách mới": nếu sau 4 tuần quan hệ không còn, dừng đo CAC đó như KPI chính.

#### Diễn giải kinh doanh

Điểm mạnh thiết kế: KPI **gắn với đòn bẩy** và được **kiểm tra định kỳ**. Điểm cần dè dặt: đây là mô tả của chính người trong cuộc về một công ty đã thành công, có thể có thiên lệch hồi tưởng; tính phổ quát cho SME chưa được kiểm chứng độc lập. Hãy xem đây là **nguyên tắc thiết kế** chứ không phải bằng chứng thực nghiệm rằng WBR gây ra thành công.

#### Bài học và hành động

- Chia KPI thành **đầu vào kiểm soát được** và **đầu ra**; đặt cả hai trên cùng một trang.
- Tổ chức **họp tuần theo ngoại lệ**, mỗi chỉ số một chủ.
- Định kỳ **kiểm tra giả thuyết** "đầu vào này có thực sự dẫn tới đầu ra?".

### 3.2. Case study thất bại: Hệ thống chỉ số thời gian chờ của VA Hoa Kỳ (2014)

#### Bối cảnh

Năm 2014, Văn phòng Tổng Thanh tra Bộ Cựu chiến binh Hoa Kỳ (VA OIG) điều tra cáo buộc về thời gian chờ khám và cách xếp lịch tại Phoenix VA Health Care System. Báo cáo **số 14-02603-267** (26/08/2014; báo cáo tạm thời ra ngày 28/05/2014) là nguồn công khai của case này.

#### Dữ liệu (những điều xác nhận được từ nguồn)

Theo tóm tắt báo cáo mà nguồn thứ cấp (AHRQ PSNet) công bố và kết quả tìm kiếm của tôi trong phiên soạn:

- OIG kết luận các **cách xếp lịch không phù hợp** khiến **thời gian chờ báo cáo không đáng tin**.
- Cách xếp lịch này gắn với việc làm cho cơ sở trông **đạt các chỉ số chất lượng** của VA.
- Từ 2005, OIG đã ban hành **18 báo cáo** chỉ ra thiếu sót xếp lịch, và đưa **24 khuyến nghị** ở báo cáo 2014.

*Ghi chú trung thực*: tôi **không** tải được toàn văn PDF trong phiên soạn (tệp nén, không có công cụ giải nén), nên các con số chi tiết khác (tỷ lệ chỉ tiêu 14 ngày, số cựu chiến binh nằm ngoài danh sách chờ, mối liên hệ với thưởng) **không** nêu ở đây; người đọc cần xem báo cáo gốc ở vaoig.gov.

#### Phân tích từng bước (theo logic Goodhart)

1. **Thước đo**: thời gian chờ khám (chỉ số tốc độ), được dùng để đánh giá cơ sở.
2. **Áp lực**: cơ sở bị đánh giá theo thước đo → có động cơ làm đẹp con số.
3. **Hành vi**: thao tác xếp lịch/danh sách chờ sao cho con số báo cáo đạt chuẩn.
4. **Hậu quả**: số trên báo cáo **không phản ánh thực tế**; nhà quản lý cấp cao ra quyết định dựa trên dữ liệu sai; bệnh nhân chờ lâu thực sự.
5. **Không có chỉ số đối trọng độc lập**: thiếu kiểm toán dữ liệu gốc, thiếu chỉ số chất lượng/kết quả sức khỏe để đối chiếu.

#### Diễn giải kinh doanh

Đây là ví dụ **thất bại của KPI**, không phải của dashboard: dashboard hiển thị đúng thứ mà dữ liệu nạp vào. Vấn đề nằm ở *thiết kế động cơ* và *thiếu kiểm toán dữ liệu*. Bài học này **tổng quát hóa** cho SME: bất kỳ KPI nào gắn thưởng/phạt đều cần cặp đối trọng và kiểm tra mẫu dữ liệu gốc.

#### Bài học và hành động

- Gắn mỗi KPI "tốc độ/số lượng" với một KPI "chất lượng/kết quả".
- **Kiểm toán ngẫu nhiên** 1-2% bản ghi gốc mỗi quý.
- Tách người **báo cáo dữ liệu** khỏi người **được thưởng theo dữ liệu** khi có thể.
- Xem thêm vụ Wells Fargo (KPI "cross-sell" gây hành vi sai) trong các file chuyên về đạo đức/nhân sự để không lặp ở đây: [03-performance-management.md](../7-human-resource-management/03-performance-management.md), [08-business-ethics.md](../9-business-law-and-ethics/08-business-ethics.md).

### 3.3. Case study SME Việt Nam (giả định minh họa): "Thảo Mộc An" - từ dashboard 42 chỉ số đến 9 chỉ số

> *Toàn bộ số liệu dưới đây là **giả định minh họa**, sinh bằng mã ở mục 5.3 (seed 2026) hoặc đặt theo giả định; không phải dữ liệu thực của doanh nghiệp nào.*

#### Bối cảnh

"Thảo Mộc An" là thương hiệu trà thảo mộc và mỹ phẩm thiên nhiên, bán trên **Shopee, TikTok Shop và Website**, 18 nhân sự (chủ, nhóm bán hàng theo kênh, marketing, kho, CSKH, kế toán). Tháng 11/2026 là mùa cao điểm (11.11 và đợt cuối năm). Chủ doanh nghiệp từng thuê freelancer dựng một dashboard Looker Studio **42 biểu đồ**; họ nhận thấy chỉ 5/18 người cấp quyền mở nó mỗi tuần (adoption 27,8%). Họp thứ Hai vẫn tranh cãi doanh thu.

#### Dữ liệu

Bảng `orders` mô phỏng 20.095 đơn từ 01/07 đến 15/12/2026 (ba kênh); bảng `ads` chi quảng cáo theo tháng. Bảng dưới là kết quả **đã chạy** ở mục 5.3 cho tháng 11 (chỉ tính đơn không hoàn trừ khi nói khác):

| Kênh | Đơn | Doanh thu thuần (tr) | Tỷ lệ hoàn | AOV (đ) | Chi QC (tr) | Khách mới | CAC (đ) | ROAS | LN đóng góp (tr) |
|---|---|---|---|---|---|---|---|---|---|
| Shopee | 2.226 | 622,3 | 4,94% | 294.081 | 93,9 | 1.810 | 51.878 | 6,63 | 152,6 |
| TikTok | 1.385 | 317,9 | 7,73% | 248.719 | 72,9 | 1.190 | 61.261 | 4,36 | 59,0 |
| Website | 631 | 247,7 | 1,90% | 400.216 | 55,2 | 384 | 143.750 | 4,49 | 65,4 |
| **Tổng** | **4.242** | **1.187,9** | **5,40%** | **296.006** | **222,0** | **3.384** | **65.603** | **5,35** | **277,0** |

#### Phân tích từng bước

**Bước 1 - Định nghĩa trước khi dựng.** Họp 90 phút chốt 9 thẻ KPI. Ví dụ: Doanh thu thuần = Σ(gross − discount) của đơn **không hoàn**, theo ngày tạo đơn; Tỷ lệ hoàn = đơn hoàn / tổng đơn; LN đóng góp = doanh thu thuần − giá vốn − phí sàn − chi quảng cáo.

**Bước 2 - Tính chỉ số từ nguồn chung** (mã mục 5.3):

- Doanh thu thuần T11: $1{,}187{,}872{,}000$ đ. Tỷ lệ hoàn T11: $229/4242 = 5{,}40\%$ (T10: $6{,}35\%$).
- AOV: $1.187.872.000 / (4242 - 229) = 296.006$ đ.
- Biên gộp: $1 - \text{COGS}/\text{doanh thu thuần} = 51{,}60\%$.
- CAC tổng: $222.000.000 / 3.384 = 65.603$ đ. Website: $55.200.000/384 = 143.750$ đ.
- LN đóng góp tổng: $277.040.000$ đ, tương đương $23{,}3\%$ doanh thu thuần.

**Bước 3 - Thẻ KPI so mục tiêu** (giả định mục tiêu doanh thu 1,15 tỷ, hoàn ≤5,0%): doanh thu **103,3%** mục tiêu, +17,4% so T10 → xanh; tỷ lệ hoàn 5,40% → đạt $5{,}0/5{,}40 = 92{,}6\%$ mục tiêu, giảm 15,0% so T10 → **vàng**.

**Bước 4 - Chỉ số then chốt gây bất ngờ.** Website có **LN đóng góp/doanh thu cao nhất (26,4%)** nhưng **CAC cao nhất** (143.750 đ). LTV tạm tính của khách Website (lãi gộp sau phí/đơn $193.450 \times 1{,}2719$ đơn/khách; hệ số hiển thị làm tròn là 1,27, nhân với 1,27 sẽ ra 245.681) $= 246.057$ đ → $\text{LTV}/\text{CAC} = 1{,}71$ (<3, dưới ngưỡng khuyến nghị thông thường; xem file CLV). Kết luận: kênh Website lãi nhờ AOV cao và hoàn thấp, nhưng khả năng mở rộng quảng cáo **chưa được chứng minh**; cần tăng tỷ lệ mua lại (hiện 23,1% khách mua ≥2 lần) trước khi tăng ngân sách.

**Bước 5 - Trang 1 màn hình** (wireframe ở mục 5.2): 6 thẻ KPI, 1 biểu đồ xu hướng doanh thu 6 tháng có sparkline, 1 bảng ba kênh có đèn trạng thái, và dòng "Cập nhật lần cuối".

**Bước 6 - Đối soát.** Cuối tháng 10, tổng hệ thống $1.012.124.000$ đ so với sổ kế toán $1.019.624.000$ đ: lệch $7.500.000$ đ (0,74% > ngưỡng 0,5%). Điều tra (giả định): +14,3 triệu doanh thu ghi sổ muộn và −6,8 triệu hoàn tiền ghi sang tháng sau, chênh ròng 7,5 triệu. Bài học: ghi **quy tắc cắt kỳ** vào thẻ KPI.

**Bước 7 - Adoption.** Sau 8 tuần (giả định): 14/18 người mở hằng tuần = **77,8%** (từ 27,8%).

#### Diễn giải kinh doanh

Không phải biểu đồ đẹp hơn tạo ra thay đổi, mà là: (1) họp xong còn 40 phút quyết định thay vì tranh cãi, (2) mỗi KPI có chủ nên lệch là có người trả lời, (3) phát hiện Website "lãi nhưng khó nhân rộng" - quyết định không xuất hiện khi chỉ nhìn doanh thu.

#### Bài học và hành động

- **Thu từ 42 xuống 9**: giữ các chỉ số dẫn tới quyết định; chuyển phần còn lại sang drill-down.
- **Cặp đối trọng**: Doanh thu ↔ Tỷ lệ hoàn; CAC ↔ Tỷ lệ mua lại.
- **Quy tắc cắt kỳ và thẻ định nghĩa** là thứ giảm tranh cãi, không phải công cụ BI.

### 3.4. Case study SME (giả định minh họa): "Thảo Mộc An" - KPI CSKH gây hành vi sai (Goodhart)

> *Số liệu giả định minh họa, tính bằng mã ở mục 5.3.*

#### Bối cảnh

Bộ phận CSKH có 600 ticket/tháng. Chủ DN đặt KPI "**% ticket đóng trong 24 giờ**" và gắn 10% thưởng. Mục tiêu 95% (từ 62%).

#### Dữ liệu

| | Trước | Sau KPI mới |
|---|---|---|
| Ticket/tháng | 600 | 600 |
| Đóng ≤24h | 62% = 372 | 95% = 570 |
| Tỷ lệ mở lại (ticket đóng rồi khách hỏi lại) | 8% | 31% |

#### Phân tích từng bước

1. Ticket **giải quyết thật** = đóng − mở lại.
2. Trước: $372 - 0{,}08 \times 372 = 372 - 30 = 342$ → $342/600 = 57{,}0\%$.
3. Sau: $570 - 0{,}31\times570 = 570 - 177 = 393$ → $393/600 = 65{,}5\%$.
4. KPI tăng **33 điểm**, giải quyết thật tăng chỉ **8,5 điểm**; ticket phát sinh thêm do mở lại: $177 - 30 = 147$.

#### Diễn giải kinh doanh

Nhân viên "đóng trước, hỏi sau" để đạt chỉ số. Khách phải hỏi lại, CSAT giảm, khối lượng việc tăng. KPI đo hoạt động (đóng) thay vì kết quả (giải quyết).

#### Bài học và hành động

Đổi KPI chính thành **tỷ lệ giải quyết ngay lần đầu** (FCR) kèm **tỷ lệ mở lại ≤10%** và CSAT; thưởng theo nhóm, kiểm tra mẫu 20 ticket/tuần.

---

## IV. Ứng dụng cho SME

### 4.1. Bộ KPI mẫu theo ngành

| Ngành | KPI cốt lõi (5-9) | Công thức chính |
|---|---|---|
| **Bán lẻ** | Doanh thu/m²; AOV; tỷ lệ chuyển đổi cửa hàng; vòng quay tồn kho; biên gộp | AOV = Doanh thu / số đơn |
| **F&B** | Doanh thu/bàn/ngày; giá vốn hàng bán (food cost %); chi phí lao động %; lãng phí %; điểm hài lòng | Food cost % = Giá vốn NVL / Doanh thu |
| **Thương mại điện tử** | Doanh thu thuần; tỷ lệ hoàn; CAC; ROAS; tỷ lệ mua lại; LN đóng góp | CAC = Chi QC / Khách mới |
| **Dịch vụ B2B** | MRR/ARR; tỷ lệ rời bỏ; DSO; tỷ lệ sử dụng nhân sự (utilization) | DSO = Phải thu / Doanh thu tín dụng × số ngày |

### 4.2. Công thức chỉ số tài chính-vận hành thường dùng

| Chỉ số | Công thức | Ý nghĩa |
|---|---|---|
| Doanh thu thuần | $\sum(\text{gross}-\text{discount})$ của đơn không hoàn | Tiền thật giữ lại |
| AOV | $\dfrac{\text{Doanh thu thuần}}{\text{Số đơn không hoàn}}$ | Giá trị trung bình/đơn |
| Tỷ lệ hoàn | $\dfrac{\text{Đơn hoàn}}{\text{Tổng đơn}}$ | Chất lượng/mô tả/giao |
| Biên gộp | $1-\dfrac{\text{COGS}}{\text{Doanh thu thuần}}$ | Sức khỏe giá/giá vốn |
| CAC | $\dfrac{\text{Chi QC}}{\text{Khách mới}}$ | Chi phí kéo 1 khách mới |
| ROAS | $\dfrac{\text{Doanh thu thuần}}{\text{Chi QC}}$ | Doanh thu trên đồng quảng cáo |
| LTV (tạm tính) | $\text{Lãi gộp sau phí/đơn}\times\text{Đơn/khách}$ | Xem file CLV cho phiên bản chuẩn |
| Vòng quay tồn kho | $\dfrac{\text{COGS năm}}{\text{Tồn kho bình quân}}$ | Số lần tồn được "thay mới"/năm |
| DIO | $\dfrac{365}{\text{Vòng quay tồn kho}}$ | Số ngày giữ hàng |
| DSO | $\dfrac{\text{Phải thu}}{\text{Doanh thu tín dụng}}\times N$ | Số ngày thu tiền |

Ví dụ đã chạy (mục 5.3): COGS 5 tháng $2{,}506$ tỷ, quy năm $6{,}013$ tỷ, tồn kho bình quân giả định 610 triệu → vòng quay $9{,}86$ lần, DIO $37{,}0$ ngày. Phải thu giả định 380 triệu, doanh thu tín dụng 90 ngày 1.260 triệu → DSO $27{,}1$ ngày.

### 4.3. Bộ KPI mẫu cho dashboard bán hàng đa kênh (một trang)

| Nhóm | KPI | Chủ sở hữu | Tần suất | Xanh / Vàng / Đỏ |
|---|---|---|---|---|
| Kết quả | Doanh thu thuần | Chủ DN | Ngày | ≥100% / 90-100% / <90% mục tiêu |
| Kết quả | LN đóng góp (%) | Kế toán | Tuần | ≥25% / 20-25% / <20% (giả định) |
| Dẫn dắt | Số đơn/ngày | Trưởng bán hàng | Ngày | Theo giới hạn kiểm soát |
| Dẫn dắt | AOV | Trưởng bán hàng | Tuần | ±5% so TB 4 tuần |
| Dẫn dắt | CAC & ROAS | Marketing | Tuần | CAC ≤ LTV/3 |
| Chất lượng | Tỷ lệ hoàn | Trưởng kênh | Tuần | ≤5% / 5-6% / >6% |
| Chất lượng | Tỷ lệ mua lại 90 ngày | Marketing | Tháng | ≥30% (giả định) |
| Vận hành | Vòng quay tồn kho/DIO | Kho | Tháng | DIO ≤45 ngày (giả định) |
| Sức khỏe dữ liệu | Độ trễ làm mới, lệch đối soát | Kế toán/IT | Ngày | ≤24h, ≤0,5% |

*Các ngưỡng đánh dấu "giả định" cần điều chỉnh theo lịch sử và ngành của từng DN.*

### 4.4. Lộ trình triển khai 8 tuần

| Tuần | Việc | Sản phẩm |
|---|---|---|
| 1 | Phỏng vấn người dùng; chốt câu hỏi quyết định | Danh sách câu hỏi |
| 2 | Viết thẻ KPI + data dictionary | 9 thẻ KPI |
| 3 | Gom dữ liệu về một Google Sheets (tầng raw → clean) | Bảng `orders` chuẩn |
| 4 | Tính tầng metrics + đối soát | Bảng KPI + báo cáo lệch |
| 5 | Wireframe → dựng dashboard | Bản v1 |
| 6 | Thử với 3-5 người; kiểm tra "5 giây" | Danh sách sửa |
| 7 | Phân quyền, đặt lịch làm mới | Dashboard v2 |
| 8 | Chạy họp tuần bằng dashboard; đo adoption | Báo cáo adoption |

### 4.5. Nhịp họp gắn với dashboard

Dashboard chỉ sống khi gắn với một **nhịp họp** cố định. Gợi ý cho SME:

| Nhịp | Thời lượng | Dashboard/trang | Câu hỏi chính |
|---|---|---|---|
| Hằng ngày (stand-up) | 10 phút | Doanh thu, số đơn, tồn kho cảnh báo | Hôm nay có gì bất thường cần xử lý? |
| Hằng tuần | 45 phút | Trang điều hành + trang chức năng có đèn đỏ | Chỉ số nào lệch? Ai làm gì trước thứ Sáu? |
| Hằng tháng | 90 phút | KPI tài chính, CAC/LTV, tồn kho, DSO | Có đổi phân bổ ngân sách kênh không? |
| Hằng quý | 2 giờ | Rà soát danh sách KPI, adoption | KPI nào thêm/bỏ/đổi định nghĩa? |

Quy tắc họp theo ngoại lệ: chỉ bàn các chỉ số **đỏ hoặc vàng**; chỉ số xanh không cần đọc lại.

### 4.6. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Có dữ liệu mới nghĩ ra KPI | Dashboard không dẫn tới quyết định | Bắt đầu từ câu hỏi quyết định |
| Dashboard 30+ biểu đồ | Không ai dùng | 5-9 KPI/trang, drill-down |
| Không có thẻ định nghĩa | Hai người ra hai con số | Thẻ KPI + data dictionary |
| Ngưỡng đặt ngay tại trung bình | Báo động liên tục, bị phớt lờ | Giới hạn kiểm soát 3σ, ngưỡng theo lịch sử |
| Chỉ dùng màu | Người mù màu bỏ sót | Thêm biểu tượng/chữ |
| Gắn thưởng vào một chỉ số tốc độ | Goodhart | Cặp đối trọng + kiểm toán mẫu |
| Hiển thị dữ liệu cá nhân thô | Rủi ro pháp lý | Số tổng hợp; mã hóa; phân quyền |
| Không ghi thời điểm cập nhật | Quyết định bằng số cũ | "Cập nhật lần cuối" |
| Không rà soát/tắt dashboard | Nghĩa địa dashboard | Rà soát quý, tắt sau 90 ngày không dùng |

---

## V. Tools & Templates

### 5.1. Công cụ và chi phí (tham khảo)

> *Tra cứu ngày 22/12/2026 qua tìm kiếm web. Nguồn gồm các trang so sánh giá bên thứ ba (goodfirms.co, hackceleration.com, coefficient.io, ecorpit.com, resources.rework.com); chúng **không hoàn toàn nhất quán** với nhau và tôi không đối chiếu được trang giá chính thức của nhà cung cấp. Coi là "tham khảo, có thể thay đổi"; kiểm tra trang giá chính thức trước khi mua.*

| Công cụ | Giá tham khảo | Ghi chú cho SME |
|---|---|---|
| **Google Sheets / Excel** | Gói miễn phí hoặc kèm Microsoft 365/Google Workspace | Đủ cho mức 1; giới hạn dòng/độ chậm |
| **Looker Studio** | Bản miễn phí; Pro ~9 USD/người/tháng (nguồn thứ cấp) | Đọc tốt từ Sheets/BigQuery; có thể đổi tên/gói - cần kiểm tra |
| **Power BI** | Pro ~14 USD/người/tháng (nhiều nguồn thứ cấp) | Mạnh mô hình dữ liệu/DAX; cần thêm giấy phép người xem |
| **Tableau** | Nguồn mâu thuẫn (Viewer từ ~15, Creator ~75 USD/người/tháng) | Đắt hơn; chi tiết công cụ ở 05-data-visualization.md |
| **Metabase** | Cloud Starter khoảng 90-100 USD/tháng (nguồn thứ cấp); có bản tự host mã nguồn mở | Thân thiện với người dùng SQL; không có chi phí mỗi người dùng ở gói Starter theo nguồn |
| **Python (pandas)** | Miễn phí | Dùng để tính KPI/kiểm tra, xem mục 5.3 |
| **BigQuery** | Tính theo dung lượng/truy vấn, có hạn mức miễn phí (kiểm tra trang chính thức) | Khi vượt giới hạn Sheets |

Chọn công cụ theo quy mô: ≤15 người xem, dữ liệu <vài trăm nghìn dòng → **Sheets + Looker Studio**; dùng Microsoft nhiều → **Power BI**; có người biết SQL → **Metabase**. Bài toán này được 05-data-visualization.md phân tích sâu hơn.

### 5.2. Mẫu wireframe ASCII (dashboard điều hành một trang)

```
┌──────────────────────────────────────────────────────────────────────────┐
│ THẢO MỘC AN · Điều hành · Tháng 11/2026    [Kỳ ▾] [Kênh ▾]    Cập nhật: 16/12 06:00 │
├────────────┬────────────┬────────────┬────────────┬────────────┬─────────┤
│ DOANH THU  │ LN ĐÓNG GÓP│ TỶ LỆ HOÀN │ CAC        │ ROAS       │ DIO     │
│ 1,19 tỷ    │ 277 tr     │ 5,40%      │ 65.603 đ   │ 5,35       │ 37 ngày │
│ ▲17,4% T10 │ 23,3% DT   │ ▼15,0% T10 │ so mục tiêu│            │         │
│ 103% ● XANH│ ...        │ 93% ▲ VÀNG │            │            │         │
│ ╱╲╱╲_/     │ ╱╲_╱─      │ ╲_╱╲_      │            │            │         │
├────────────┴────────────┴────────────┴────────────┴────────────┴─────────┤
│ XU HƯỚNG DOANH THU THUẦN 6 THÁNG (đường, mục tiêu = vạch)                │
├───────────────────────────────────────┬──────────────────────────────────┤
│ BẢNG KÊNH (nhấn để drill-down)        │ CẢNH BÁO (tối đa 3)               │
│ Kênh | DT | Hoàn | CAC | LN đ.góp     │ ▲ Tỷ lệ hoàn TikTok 7,7% > 6%     │
│ Shopee  622 | 4,9% | 51,9k | 152,6    │ ● ...                             │
│ TikTok  318 | 7,7% | 61,3k |  59,0    │                                   │
│ Website 248 | 1,9% | 143,8k|  65,4    │                                   │
└───────────────────────────────────────┴──────────────────────────────────┘
```

### 5.3. Hướng dẫn thực hành: dữ liệu giả lập và mã đã chạy

Các tệp mã dưới đây đã chạy bằng Python 3 với numpy 1.26, pandas 2.3, scipy 1.17 (không dùng scikit-learn/statsmodels). Seed cố định để tái lập.

#### 5.3.1. Sinh dữ liệu giả lập (seed 2026)

```python
import numpy as np, pandas as pd
rng = np.random.default_rng(2026)
days = pd.date_range("2026-07-01", "2026-12-15")  # 168 ngày
ch_cfg = {  # kênh: (đơn/ngày, AOV trung bình, % hoàn, phí sàn)
    "Shopee": (60, 310_000, 0.045, 0.12),
    "TikTok": (35, 260_000, 0.090, 0.10),
    "Website": (18, 420_000, 0.020, 0.03),
}
rows = []; oid = 0
cust_pool = {c: 0 for c in ch_cfg}
for d in days:
    for ch, (n, aov, rr, fee) in ch_cfg.items():
        k = rng.poisson(n * (1.25 if d.month == 11 else 1.0))
        for _ in range(k):
            oid += 1
            gross = max(80_000, rng.normal(aov, aov * 0.35))
            disc = gross * rng.choice([0, 0.05, 0.10, 0.20], p=[.5, .2, .2, .1])
            rows.append((oid, d, ch, rng.integers(1, {"Shopee": 40000, "TikTok": 30000, "Website": 6000}[ch]),
                         round(gross, -3), round(disc, -3), rng.random() < rr))
o = pd.DataFrame(rows, columns=["order_id", "date", "channel", "customer_id", "gross", "discount", "returned"])
o["customer_id"] = o["channel"].str[0] + o["customer_id"].astype(str)
o["net"] = o["gross"] - o["discount"]
o["cogs"] = (o["gross"] * 0.46).round(-3)
o["fee"] = (o["net"] * o["channel"].map({k: v[3] for k, v in ch_cfg.items()})).round(-3)
o["month"] = o["date"].dt.to_period("M")
o.to_csv("orders.csv", index=False)
ads = pd.DataFrame({"month": pd.period_range("2026-07", "2026-12", freq="M")})
for ch, base in [("Shopee", 95e6), ("TikTok", 70e6), ("Website", 60e6)]:
    ads[ch] = (base * rng.uniform(0.9, 1.15, len(ads))).round(-5)
ads.to_csv("ads.csv", index=False)
print(len(o), o.date.min().date(), o.date.max().date())
```

#### 5.3.2. Tính KPI từ bảng `orders`

```python
import numpy as np, pandas as pd
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.float_format", "{:,.2f}".format)
o = pd.read_csv("orders.csv", parse_dates=["date"]); o["month"] = o["date"].dt.to_period("M")
ads = pd.read_csv("ads.csv"); ads["month"] = pd.PeriodIndex(ads["month"], freq="M")
o = o[o["month"] <= "2026-11"]
kept = o[~o["returned"]]
print("== 1. Tổng quan theo tháng ==")
m = pd.DataFrame({
  "orders": o.groupby("month").size(),
  "net_kept": kept.groupby("month")["net"].sum(),
  "returned_orders": o.groupby("month")["returned"].sum()})
m["AOV"] = m["net_kept"] / (m["orders"] - m["returned_orders"])
m["return_rate"] = m["returned_orders"] / m["orders"]
cogs = kept.groupby("month")["cogs"].sum(); m["GM%"] = (m["net_kept"] - cogs) / m["net_kept"]
print(m)
print("\n== 2. Theo kênh, tháng 11 ==")
n = o[o.month == "2026-11"]; nk = n[~n.returned]
c = pd.DataFrame({"orders": n.groupby("channel").size(),
  "net_kept": nk.groupby("channel")["net"].sum(),
  "ret_rate": n.groupby("channel")["returned"].mean(),
  "AOV": nk.groupby("channel")["net"].mean()})
cg = nk.groupby("channel")["cogs"].sum(); fee = nk.groupby("channel")["fee"].sum()
c["GM%"] = (c.net_kept - cg) / c.net_kept
adn = ads[ads.month == "2026-11"].iloc[0]
c["ads"] = [adn[ch] for ch in c.index]
c["contrib"] = c.net_kept - cg - fee - c.ads
c["contrib%"] = c.contrib / c.net_kept
first = o.sort_values("date").groupby("customer_id")["date"].min().dt.to_period("M")
newc = first[first == "2026-11"].index.str[0].map({"S":"Shopee","T":"TikTok","W":"Website"}).value_counts()
c["new_cust"] = newc.reindex(c.index)
c["CAC"] = c.ads / c.new_cust
c["ROAS"] = c.net_kept / c.ads
print(c); print("Tổng:", c[["orders","net_kept","ads","contrib"]].sum().to_dict())
print("CAC blended:", c.ads.sum() / c.new_cust.sum())
print("\n== 3. Tỷ lệ mua lại (kênh Website, tới 15/12) và LTV 90 ngày ==")
w = o[(o.channel=="Website") & (~o.returned)]
cnt = w.groupby("customer_id").size()
print("khách:", len(cnt), "mua >=2:", (cnt>=2).sum(), "repeat%:", (cnt>=2).mean())
gm_order = (w.net - w.cogs - w.fee).mean()
print("lãi gộp sau phí/đơn:", gm_order, "đơn/khách:", cnt.mean(), "LTV(tạm):", gm_order*cnt.mean())
```

Kết quả đã chạy (tóm tắt): doanh thu thuần theo tháng T7-T11 = 973,9 / 1.030,0 / 974,0 / 1.012,1 / 1.187,9 triệu; tỷ lệ hoàn 4,89% / 5,62% / 5,91% / 6,35% / 5,40%; biên gộp 51,5-51,7% (T11: 51,60%); số liệu kênh T11 như bảng ở 3.3. LTV tạm tính của Website: $193.450 \times 1{,}27 \approx 246.057$ đ (làm tròn đơn/khách 1,2719). *Lưu ý phương pháp*: "khách mới" tính từ lần đầu xuất hiện trong dữ liệu 01/07-15/12 nên **thổi phồng** khách mới ở các tháng đầu; T11 chỉ minh họa; ID khách giữa các kênh không ghép chung.

#### 5.3.3. Thẻ KPI, cảnh báo, đối soát, case CSKH

```python
import numpy as np, pandas as pd
o = pd.read_csv("orders.csv", parse_dates=["date"]); o["month"]=o.date.dt.to_period("M")
o = o[o.month <= "2026-11"]; kept = o[~o.returned]
print("== A. Báo động: ngưỡng cố định vs giới hạn kiểm soát ==")
rng = np.random.default_rng(7)
d = rng.poisson(130, 90)               # 90 ngày, quá trình ổn định
mu, sd = d[:30].mean(), d[:30].std(ddof=1)   # 30 ngày đầu làm nền
test = d[30:]
fixed = (test < 130).sum()
ctrl = (test < mu - 3*sd).sum()
print("mu=%.1f sd=%.2f lcl=%.1f; ngày test=%d; đỏ-ngưỡng-cố-định(<130)=%d; đỏ-3sigma=%d"%(mu,sd,mu-3*sd,len(test),fixed,ctrl))
# có sự cố thật: 5 ngày cuối giảm còn 85
d2 = test.copy(); d2[-5:] = rng.poisson(85, 5)
print("sau sự cố thật: đỏ cố định=%d; đỏ 3sigma=%d (5 ngày cuối: %s)"%((d2<130).sum(), (d2<mu-3*sd).sum(), d2[-5:]))
print("\n== B. Đối soát tháng 10 ==")
oct_ = kept[kept.month=="2026-10"]
sys_total = oct_.net.sum()
ledger = sys_total + 14_300_000 - 6_800_000
diff = ledger - sys_total
print("hệ thống:", sys_total, "sổ kế toán:", ledger, "lệch:", diff, "lệch%%: %.3f"%(diff/sys_total*100))
dup = o.duplicated(subset=["date","channel","customer_id","gross"]).sum()
print("đơn nghi trùng (date,channel,customer,gross):", dup, "id trùng:", o.order_id.duplicated().sum())
print("\n== C. Vòng quay tồn kho, DSO ==")
cogs5 = kept.cogs.sum(); cogs_ann = cogs5*12/5; avg_inv = 610_000_000
t = cogs_ann/avg_inv; print("COGS 5T:", cogs5, "annualized:", cogs_ann, "turn: %.2f DIO: %.1f"%(t,365/t))
ar, cr90 = 380_000_000, 1_260_000_000
print("DSO: %.1f"%(ar/cr90*90))
print("\n== D. Case SME: Goodhart ticket ==")
T=600
b_closed=round(.62*T); b_reop=round(.08*b_closed); b_res=b_closed-b_reop
a_closed=round(.95*T); a_reop=round(.31*a_closed); a_res=a_closed-a_reop
print("trước: closed",b_closed,"reopen",b_reop,"resolved",b_res,"%.1f%%"%(b_res/T*100))
print("sau  : closed",a_closed,"reopen",a_reop,"resolved",a_res,"%.1f%%"%(a_res/T*100))
print("KPI +%.0f điểm; thực +%.1f điểm; ticket phát sinh thêm: %d"%(33,(a_res-b_res)/T*100,a_reop-b_reop))
print("adoption: %.1f%% -> %.1f%%"%(5/18*100,14/18*100))
print("\n== E. thẻ KPI ==")
def card(name,cur,prev,target,higher_better=True):
    mom=(cur/prev-1)*100; ach=cur/target*100 if higher_better else target/cur*100
    st="XANH" if ach>=100 else ("VÀNG" if ach>=90 else "ĐỎ")
    return f"{name}: {cur:,.1f} | so kỳ trước {mom:+.1f}% | đạt mục tiêu {ach:.1f}% | {st}"
print(card("Doanh thu thuần T11",1_187_872_000,1_012_124_000,1_150_000_000))
print(card("Tỷ lệ hoàn T11 (%)",5.40,6.35,5.0,False))
m=o[o.month=="2026-11"]; print("hoàn T11 thực: %.2f%%"%(m.returned.mean()*100)); o10=o[o.month=="2026-10"]; print("hoàn T10: %.2f%%"%(o10.returned.mean()*100))
print("\n== F. Đáp án bài tập ==")
print("BT1 AOV =", 1_187_872_000/(4242-229))
print("BT2 CAC Website T11 =", 55_200_000/384, " LTV/CAC=", 246057/143750)
```

Kết quả đã chạy: (A) giới hạn kiểm soát dưới 99,3; ngày đỏ theo ngưỡng cố định 28/60, theo 3σ 2/60; sau sự cố thật 5 ngày: 30/60 và 7/60 (bắt đủ 5 ngày sự cố). (B) lệch đối soát 7,5 triệu = 0,741%; không có `order_id` trùng. (C) vòng quay tồn kho 9,86, DIO 37,0, DSO 27,1. (D) 57,0% → 65,5% giải quyết thật; adoption 27,8% → 77,8%. (E) thẻ doanh thu: +17,4% so kỳ trước, đạt 103,3%; thẻ hoàn: 5,40% so 6,35% (−15,0%), đạt mục tiêu 92,6% → vàng. Doanh thu T11 cao hơn trung bình T7-T10 (997,5 triệu) khoảng 19,1%.

### 5.4. Mẫu data dictionary và thẻ KPI (copy vào Google Sheets)

| field | type | definition | source | owner | version | note |
|---|---|---|---|---|---|---|
| order_id | text | Mã đơn duy nhất | Hệ thống đơn | IT | v1 | PK |
| net_revenue | VND | Σ(gross − discount) đơn không hoàn | orders | Kế toán | v2 (01/10: loại đơn hoàn) | cắt kỳ theo ngày tạo đơn |
| return_rate | % | Đơn hoàn / tổng đơn | orders | Trưởng kênh | v1 | cohort ≥30 ngày mới "chốt" |

### 5.5. Mã DAX/SQL minh họa (chưa chạy thử trong phiên soạn, cần kiểm tra khi dùng)

```sql
-- Chưa chạy thử trong phiên soạn, cần kiểm tra khi dùng (BigQuery/Postgres)
SELECT DATE_TRUNC(date, MONTH) AS month, channel,
       SUM(CASE WHEN NOT returned THEN gross - discount END) AS net_revenue,
       AVG(CAST(returned AS INT64)) AS return_rate
FROM orders
GROUP BY 1, 2;
```

```
-- Chưa chạy thử trong phiên soạn, cần kiểm tra khi dùng (DAX, Power BI)
Return Rate = DIVIDE( COUNTROWS( FILTER( Orders, Orders[returned] = TRUE() ) ), COUNTROWS( Orders ) )
```

---

## VI. Bài tập thực hành

**Bài 1.** Với dữ liệu tháng 11: doanh thu thuần 1.187.872.000 đ, 4.242 đơn, 229 đơn hoàn. Tính AOV. 

**Bài 2.** Website tháng 11 chi QC 55.200.000 đ, 384 khách mới, LTV tạm tính 246.057 đ. Tính CAC và LTV/CAC. Nên tăng ngân sách ngay không?

**Bài 3.** Viết thẻ KPI (7 trường) cho "Tỷ lệ còn hàng (in-stock rate)" của một cửa hàng online.

**Bài 4.** Dashboard CEO có 18 thẻ đỏ/vàng/xanh, 11 thẻ đỏ mỗi tuần. Chẩn đoán hai nguyên nhân khả dĩ và nêu cách sửa.

**Bài 5.** Một DN có phải thu 380 triệu, doanh thu bán chịu 90 ngày là 1.260 triệu. Tính DSO. Nếu mục tiêu 25 ngày, cần thu thêm bao nhiêu tiền phải thu giảm?

**Bài 6.** Phân tích: nhà hàng đặt KPI "thời gian lên món trung bình ≤12 phút" gắn thưởng cho bếp. Nêu rủi ro Goodhart và 2 chỉ số đối trọng.

**Bài 7.** Với số đơn/ngày trung bình nền 130,5 và độ lệch chuẩn 10,4, giới hạn kiểm soát dưới là bao nhiêu? Một ngày chỉ có 110 đơn có nên báo đỏ không?

### Đáp án

**Bài 1.** Đơn không hoàn $=4242-229=4013$. $\text{AOV}=1.187.872.000/4013\approx 296.006$ đ (đã chạy: 296.005,98).

**Bài 2.** $\text{CAC}=55.200.000/384=143.750$ đ. $\text{LTV}/\text{CAC}=246.057/143.750\approx1{,}71$ (đã chạy: 1,7117). Chưa nên tăng ngân sách mạnh: dưới mức 3 thường dùng; ưu tiên tăng tỷ lệ mua lại/AOV hoặc giảm CAC trước, thử nghiệm tăng nhỏ rồi đo.

**Bài 3.** Gợi ý: Tên `KPI_INSTOCK`; Câu hỏi: "Bao nhiêu % SKU bán chạy còn hàng?"; Công thức: số SKU nhóm A còn tồn >0 / tổng SKU nhóm A, đo cuối ngày; Nguồn: bảng tồn kho; Chủ: trưởng kho; Tần suất: hàng ngày; Ngưỡng: ≥95% xanh, 90-95% vàng, <90% đỏ → đặt hàng bổ sung trong 24h; loại trừ SKU ngừng bán.

**Bài 4.** (1) Ngưỡng đặt quá chặt/ngay tại trung bình → báo động liên tục (alert fatigue); (2) quá nhiều KPI trên một trang. Sửa: đổi sang giới hạn kiểm soát theo lịch sử; ≤3 đỏ trên trang CEO; chuyển KPI phụ xuống trang chức năng.

**Bài 5.** $\text{DSO}=380/1260\times 90=27{,}1$ ngày (đã chạy). Với DSO mục tiêu 25: phải thu mục tiêu $=25/90\times1260=350$ triệu → cần giảm $380-350=30$ triệu.

**Bài 6.** Rủi ro: bếp đẩy món ra sớm hơn, món chưa chín/hỏng, hoặc nhân viên bấm "xong" sớm trên hệ thống để đạt số. Chỉ số đối trọng: tỷ lệ món trả lại/làm lại; điểm hài lòng khách (CSAT) hoặc số khiếu nại.

**Bài 7.** $\text{LCL}=130{,}5-3\times10{,}4=99{,}3$ (đã chạy). 110 > 99,3 nên **không** báo đỏ theo 3σ (có thể ghi chú theo dõi); chỉ khi <99,3 mới báo đỏ. Dùng ngưỡng cố định 130 thì ngày 110 đơn đỏ, đồng thời khoảng một nửa số ngày bình thường cũng đỏ.

---

## PHỤ LỤC: CHECKLIST DASHBOARD KPI TỔNG HỢP

**Trước khi thiết kế**
□ Đã phỏng vấn người dùng và liệt kê **câu hỏi quyết định** (không phải yêu cầu biểu đồ)
□ Đã nối KPI với chiến lược/mục tiêu (BSC, OKR)
□ Mỗi trang ≤9 KPI; có trang tổng quan + trang theo vai trò

**Định nghĩa**
□ Mỗi KPI có thẻ 7 trường (công thức, nguồn, chủ, tần suất, ngưỡng...)
□ Có quy tắc cắt kỳ và loại trừ (đơn thử, đơn nội bộ)
□ Có data dictionary, có phiên bản
□ Mỗi KPI "tốc độ/số lượng" có KPI "chất lượng" đối trọng

**Dữ liệu**
□ Một nguồn sự thật duy nhất (raw → clean → metrics)
□ Đối soát với kế toán/hóa đơn điện tử ≤0,5%
□ Không có `order_id` trùng; kiểm tra thiếu giá trị
□ Hiển thị "Cập nhật lần cuối"; cohort chưa chốt ghi rõ "tạm tính"

**Thiết kế**
□ KPI quan trọng nhất ở trên-trái; qua bài kiểm tra "5 giây"
□ Thẻ KPI có so kỳ trước, so mục tiêu, sparkline, trạng thái
□ Trạng thái không chỉ bằng màu (thêm biểu tượng/chữ)
□ Ngưỡng theo biến động lịch sử; ≤3 cảnh báo đỏ trên trang CEO
□ Drill-down ≤3 cấp, tổng khớp giữa các cấp

**Quản trị**
□ Phân quyền theo vai trò; thu hồi quyền khi nghỉ việc
□ Dữ liệu cá nhân được tổng hợp/giả danh; đã đối chiếu quy định hiện hành
□ Có đo adoption; rà soát hàng quý; tắt dashboard không dùng 90 ngày
□ Mỗi KPI thêm vào thì bỏ một KPI cũ

### Công thức tổng hợp

| Chỉ số | Công thức |
|---|---|
| Đạt mục tiêu (cao tốt) | $\dfrac{\text{Thực tế}}{\text{Mục tiêu}}$ |
| Đạt mục tiêu (thấp tốt) | $\dfrac{\text{Mục tiêu}}{\text{Thực tế}}$ |
| So kỳ trước | $\dfrac{\text{Kỳ này}}{\text{Kỳ trước}}-1$ |
| Giới hạn kiểm soát | $\mu\pm3\sigma$ |
| Doanh thu thuần | $\sum(\text{gross}-\text{discount})$ đơn không hoàn |
| AOV | $\dfrac{\text{Doanh thu thuần}}{\text{Số đơn không hoàn}}$ |
| Tỷ lệ hoàn | $\dfrac{\text{Đơn hoàn}}{\text{Tổng đơn}}$ |
| Biên gộp | $1-\dfrac{\text{COGS}}{\text{Doanh thu thuần}}$ |
| LN đóng góp | Doanh thu thuần − COGS − phí sàn − chi QC |
| CAC | $\dfrac{\text{Chi QC}}{\text{Khách mới}}$ |
| ROAS | $\dfrac{\text{Doanh thu thuần}}{\text{Chi QC}}$ |
| Vòng quay tồn kho | $\dfrac{\text{COGS năm}}{\text{Tồn kho bình quân}}$ |
| DIO | $\dfrac{365}{\text{Vòng quay}}$ |
| DSO | $\dfrac{\text{Phải thu}}{\text{Doanh thu tín dụng}}\times N$ |
| Adoption | $\dfrac{\text{Người mở}\ge1\text{ lần/tuần}}{\text{Người được cấp quyền}}$ |
| Giải quyết thật (ticket) | Đóng − Mở lại |

---

*Tài liệu tham khảo: Few, S. (2006), Information Dashboard Design; Kaplan & Norton (1992), The Balanced Scorecard - Measures That Drive Performance, HBR; Bryar & Carr (2021), Working Backwards; Drucker, P. (1954), The Practice of Management; Goodhart, C. (1975); Strathern, M. (1997); Shewhart, W. (1931), Economic Control of Quality of Manufactured Product; VA OIG, báo cáo 14-02603-267 (26/08/2014), tóm tắt tại AHRQ PSNet; Nielsen Norman Group, nghiên cứu theo dõi mắt (mẫu quét F); các trang so sánh giá BI (tra 22/12/2026, cần đối chiếu trang giá chính thức); 9-business-law-and-ethics/07-data-privacy.md.*
