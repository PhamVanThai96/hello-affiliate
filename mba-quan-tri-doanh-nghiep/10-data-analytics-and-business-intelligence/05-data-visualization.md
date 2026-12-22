# 05. Trực quan hóa dữ liệu (Data Visualization) - Từ nhận thức thị giác đến báo cáo Tableau, Power BI cho SME

> **Mục tiêu**: Hiểu vì sao mắt người đọc một số biểu đồ nhanh và chính xác hơn các biểu đồ khác, biết chọn loại biểu đồ theo câu hỏi kinh doanh, tránh các biểu đồ gây hiểu lầm, kể được câu chuyện bằng dữ liệu, chọn đúng công cụ (Excel, Power BI, Tableau, Looker Studio, Metabase) và tự dựng một báo cáo bán hàng từ file CSV.

*Phạm vi và phân vai*: file này chỉ bàn về **cách hiển thị** dữ liệu. Tính các chỉ số mô tả xem file 01 (Phân tích mô tả); tìm nguyên nhân xem file 02; dự báo xem file 03 và [07-forecasting.md](../6-operations-management/07-forecasting.md); suy diễn thống kê xem file 06; thiết kế dashboard theo KPI (chọn KPI, bố cục, cảnh báo) xem file 09. Ở đây chỉ nhắc dashboard ở mức nguyên lý thị giác và quy trình dựng báo cáo.

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates (gồm hướng dẫn thực hành từ CSV)
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist và công thức tổng hợp

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà trực quan hóa giải quyết

Chủ một cửa hàng có 6.000 dòng đơn hàng trong năm. Bảng số 6.000 dòng thì không ai đọc nổi; bảng tổng hợp 12 tháng x 3 chi nhánh = 36 con số thì đọc được nhưng chậm, và rất khó thấy **hình dạng** của dữ liệu: tháng nào đột biến, chi nhánh nào tụt hậu, nhóm hàng nào gánh doanh thu.

Trực quan hóa là việc **chuyển con số thành hình ảnh để mắt làm hộ phần việc so sánh**. Hệ thị giác của người xử lý song song và rất nhanh: nhìn một cột cao gấp đôi cột kia trong chưa đến một giây, còn so sánh 12 con số trong bảng cần đọc từng ô. Nhưng chính vì mắt "tin" hình ảnh nhanh như vậy, biểu đồ làm sai (trục cắt, tỉ lệ méo, màu gây nhầm) sẽ dẫn người xem đến kết luận sai mà không hề nhận ra.

Có ba việc khác nhau, thường bị nhầm:

| Mục đích | Người xem | Câu hỏi | Ví dụ |
|---|---|---|---|
| **Khám phá (Exploratory)** | Chính nhà phân tích | "Dữ liệu có gì lạ không?" | Vẽ nhanh 20 biểu đồ để tìm mẫu hình |
| **Giải thích (Explanatory)** | Sếp, đối tác, khách | "Tôi muốn bạn hiểu và hành động điều gì?" | 1 biểu đồ có tiêu đề kết luận |
| **Giám sát (Monitoring)** | Người vận hành | "Hôm nay có gì bất thường?" | Dashboard KPI (file 09) |

Sai lầm phổ biến là mang biểu đồ khám phá (nhiều màu, nhiều chi tiết) đi trình bày, hoặc dùng dashboard giám sát để thuyết phục người chưa biết bối cảnh.

### 1.2. Nguồn gốc lý thuyết (ai nghĩ ra, vì sao)

| Mốc | Người | Đóng góp | Vì sao quan trọng |
|---|---|---|---|
| 1923 | Max Wertheimer (tâm lý học Gestalt) | Các luật tri giác nhóm: gần nhau, giống nhau, liên tục, khép kín... | Giải thích vì sao mắt tự nhóm các phần tử thành "một khối" |
| 1967 | Jacques Bertin (*Sémiologie graphique*) | Hệ "biến thị giác": vị trí, kích thước, giá trị sáng tối, màu, hướng, hình dạng, kết cấu | Khung đầu tiên để chọn cách mã hóa dữ liệu |
| 1973 | Francis Anscombe | Bộ 4 tập dữ liệu có cùng trung bình, phương sai, hệ số tương quan và đường hồi quy nhưng hình dạng khác hẳn | Chứng minh chỉ số tóm tắt không thay được việc nhìn đồ thị |
| 1980 | Anne Treisman & Garry Gelade | Lý thuyết tích hợp đặc trưng; thuộc tính **tiền chú ý** | Giải thích vì sao một chấm đỏ giữa các chấm xám "nhảy" ra tức thì |
| 1983 | Edward Tufte (*The Visual Display of Quantitative Information*) | Tỉ lệ mực-dữ liệu, hệ số nói dối, chống "chartjunk" | Đặt nền đạo đức và thẩm mỹ cho thiết kế biểu đồ |
| 1984 | William Cleveland & Robert McGill (*Journal of the American Statistical Association*) | Thí nghiệm xếp hạng độ chính xác của các phép đọc đồ thị | Cơ sở thực nghiệm cho việc chọn loại biểu đồ |
| 2015 | Cole Nussbaumer Knaflic (*Storytelling with Data*) | Quy trình kể chuyện, giảm nhiễu, nhấn mạnh | Đưa lý thuyết vào thực hành báo cáo doanh nghiệp |

### 1.3. Mô hình tổng quát của một biểu đồ

```
 Dữ liệu            Mã hóa thị giác                 Người xem
(bảng, số)  --->  (vị trí, độ dài, màu, ...)  --->  (mắt đọc, não so sánh)  --->  Quyết định
                         ^                                  ^
                  chọn đúng thang mã hóa            tiền chú ý, Gestalt, trí nhớ ngắn hạn
```

Hai câu hỏi chi phối mọi lựa chọn:
1. **Mã hóa**: biến dữ liệu nào ánh xạ vào thuộc tính thị giác nào (số tiền -> độ dài cột, nhóm hàng -> màu)?
2. **Giải mã**: người xem phải làm phép so sánh gì (hai cột cao thấp, hai góc, hai diện tích) và phép đó chính xác đến đâu?

---

## II. Chi tiết từng thành phần

### 2.1. Nguyên lý nhận thức thị giác

#### 2.1.1. Thuộc tính tiền chú ý (Pre-attentive attributes)

**Vấn đề**: người xem chỉ dành vài giây cho mỗi biểu đồ. Cần cách để mắt lao thẳng vào điều quan trọng mà không phải "tìm".

**Logic** (Treisman & Gelade, 1980): một số đặc trưng đơn lẻ (màu, độ đậm nhạt, kích thước, hướng, vị trí, chuyển động) được não xử lý **song song, trong khoảng vài trăm mili giây**, trước khi sự chú ý có ý thức vào việc. Một phần tử khác biệt ở đúng một thuộc tính sẽ "nổi" ra bất kể có bao nhiêu phần tử xung quanh. Nhưng nếu phần tử khác biệt ở **tổ hợp** nhiều thuộc tính (ví dụ đỏ VÀ tròn trong khi nhiễu có đỏ-vuông và xanh-tròn), mắt phải tìm tuần tự và chậm.

| Thuộc tính | Hợp với dữ liệu | Dùng để | Lưu ý |
|---|---|---|---|
| Vị trí | Số, thứ tự | Mã hóa giá trị chính | Chính xác nhất |
| Độ dài | Số | Cột, thanh | Cần gốc 0 |
| Màu sắc (hue) | Danh mục | Phân nhóm, nhấn mạnh | Tối đa 5-7 màu; lo mù màu |
| Độ đậm nhạt (value/lightness) | Thứ tự, số | Thang liên tục | Hợp bản đồ nhiệt |
| Kích thước/diện tích | Số (ước chừng) | Bong bóng | Đọc kém chính xác |
| Hướng, hình dạng | Danh mục | Ký hiệu | Dễ rối nếu quá nhiều |

**Ứng dụng**: để chọn *một* điều muốn người xem thấy, dùng **một** tín hiệu tiền chú ý (ví dụ cột tháng 11 màu cam, các cột còn lại xám). Nếu tô 5 cột cam, mất hiệu quả nhấn mạnh.

#### 2.1.2. Các luật Gestalt (Gestalt principles)

**Vấn đề**: mắt không nhìn từng điểm riêng lẻ mà tự gom thành nhóm. Nếu bố cục gom sai, người xem hiểu sai quan hệ.

| Luật | Nội dung | Ví dụ khi thiết kế báo cáo |
|---|---|---|
| Gần nhau (Proximity) | Phần tử gần nhau được xem là cùng nhóm | Đặt nhãn sát cột mình, không để xa; nhóm các thẻ KPI cùng chủ đề |
| Giống nhau (Similarity) | Cùng màu/hình được xem là cùng loại | Cùng một nhóm hàng luôn dùng cùng một màu trên mọi biểu đồ |
| Khép kín (Closure) | Mắt tự điền phần thiếu | Không cần vẽ khung bao quanh biểu đồ; khoảng trắng đã đủ phân nhóm |
| Liên tục (Continuity) | Mắt đi theo đường trơn | Đường xu hướng; hạn chế đường gãy khúc không cần thiết |
| Kết nối (Connection) | Phần tử nối bằng đường thì thuộc nhau | Đường nối các điểm theo thời gian |
| Hình - nền (Figure/Ground) | Phân biệt chủ thể và nền | Nền nhạt, dữ liệu đậm |
| Vùng chung (Common region) | Phần tử trong cùng khung thuộc nhóm | Một ô nền xám nhạt gom nhóm các KPI |

#### 2.1.3. Thang mã hóa của Cleveland-McGill và Bertin

**Vấn đề**: cùng một bộ số, vẽ bằng cột, bằng tròn bánh hay bằng bong bóng cho độ chính xác đọc khác nhau. Cần xếp hạng.

**Thí nghiệm gốc** (Cleveland & McGill, 1984): cho người tham gia ước lượng tỉ lệ giữa hai giá trị được hiển thị bằng các cách khác nhau, rồi đo sai số. Kết quả sắp xếp các "phép đọc" từ chính xác đến kém chính xác (xếp hạng theo bài báo gốc; xem phần tài liệu tham khảo):

```
Chính xác nhất
  1. Vị trí trên cùng một thang chung        (cột có chung đường gốc, điểm trên cùng trục)
  2. Vị trí trên các thang không thẳng hàng  (các biểu đồ nhỏ lặp lại, mỗi cái một trục)
  3. Độ dài, hướng, góc                      (thanh riêng lẻ, góc của lát bánh, độ dốc)
  4. Diện tích                               (bong bóng, treemap)
  5. Thể tích, độ cong                       (3D, cột khối)
  6. Độ đậm nhạt, độ bão hòa màu             (bản đồ nhiệt, tô màu vùng)
Kém chính xác nhất
```

**Hệ quả thực tế**:
- Muốn người xem so sánh chính xác -> dùng **vị trí/độ dài trên cùng gốc** (biểu đồ cột, dot plot).
- Biểu đồ tròn bánh buộc mắt đọc **góc/cung** (hạng 3, kém hơn vị trí), nên chỉ dùng khi ít lát và chỉ cần thấy "phần lớn / phần nhỏ".
- Màu đậm nhạt chỉ nên làm lớp thứ cấp (bản đồ nhiệt để thấy hình mẫu, không để đọc giá trị chính xác).
- Bertin phân biệt các biến thị giác theo **mức đo** của dữ liệu: màu hue cho danh mục (không có thứ tự), độ sáng và kích thước cho dữ liệu có thứ tự hoặc số. Dùng gam cầu vồng cho số liên tục là lỗi cổ điển vì hue không có thứ tự tự nhiên.

*Lưu ý*: xếp hạng này nói về **độ chính xác đọc giá trị**, không nói rằng tròn bánh "cấm dùng". Một số nghiên cứu sau này cho thấy khác biệt giữa tròn bánh và cột nhỏ hơn dự đoán khi chỉ có 2-3 lát; nguyên tắc "đừng bắt người xem so sánh hơn vài lát" vẫn đúng.

### 2.2. Chọn loại biểu đồ theo câu hỏi

**Vấn đề**: người mới thường chọn biểu đồ theo "cái nào trông đẹp". Cách đúng: bắt đầu từ **câu hỏi** người xem cần trả lời, sau đó chọn biểu đồ có phép so sánh phù hợp.

| Câu hỏi | Biểu đồ nên dùng | Tránh | Ví dụ SME |
|---|---|---|---|
| **So sánh** giữa các nhóm | Cột đứng/ngang (đã sắp xếp), dot plot, bullet chart | Tròn bánh nhiều lát, 3D | Doanh thu 3 chi nhánh |
| **Xu hướng** theo thời gian | Đường (line), cột theo tháng (ít kỳ), vùng (area) có 1-2 chuỗi | Cột 3D, đường quá nhiều chuỗi | Doanh thu 12 tháng |
| **Phân phối** | Histogram, box plot, violin, density | Chỉ vẽ trung bình | Giá trị đơn hàng |
| **Quan hệ** giữa hai biến số | Scatter, bong bóng (thêm biến thứ 3), scatter có đường hồi quy | Hai trục khác thang đặt chồng nhau | Chi phí quảng cáo và số đơn |
| **Thành phần** (phần của tổng) | Cột xếp chồng 100%, treemap, tròn bánh khi <=4 lát, waterfall | Nhiều lát, 3D | Cơ cấu doanh thu theo kênh |
| **Dòng chảy / biến đổi** | Waterfall, Sankey, funnel | Bảng số | Phễu bán hàng; bridge lợi nhuận |
| **Địa lý** | Bản đồ tô vùng (choropleth), bản đồ điểm, bản đồ bong bóng | Bản đồ khi vị trí không phải biến chính | Doanh thu theo tỉnh |
| **Xếp hạng** | Cột ngang sắp xếp, lollipop | Cột không sắp xếp | Top 10 sản phẩm |
| **Mức đạt mục tiêu** | Bullet chart, thanh tiến độ, chỉ số + mũi tên | Đồng hồ kim (gauge) tốn chỗ | Doanh thu so kế hoạch |

#### Cây quyết định nhanh

```
Bạn muốn người xem thấy điều gì?
 |-- Giá trị chính xác của vài mục  --> Bảng nhỏ hoặc nhãn số trên cột
 |-- So sánh các nhóm               --> Cột ngang, sắp xếp giảm dần
 |-- Thay đổi theo thời gian        --> Đường (nhiều kỳ) / cột (ít kỳ)
 |-- Cơ cấu                         --> <=4 phần: tròn bánh/donut; nhiều hơn: cột ngang hoặc treemap
 |-- Hai biến liên quan nhau không  --> Scatter (+ đường hồi quy, file 06)
 |-- Dữ liệu phân tán ra sao        --> Histogram / box plot
 |-- Cầu nối từ A đến B             --> Waterfall
 `-- Theo vị trí địa lý             --> Bản đồ (chỉ khi vị trí là chủ đề)
```

#### Một số biểu đồ hay bị hiểu sai

- **Histogram khác cột thường**: histogram chia một biến **liên tục** thành các khoảng; cột thường so sánh các **nhóm rời rạc**. Cột histogram sát nhau, cột thường có khoảng trống.
- **Box plot** (John Tukey, 1970s): hộp là khoảng tứ phân vị (Q1 đến Q3), vạch giữa là trung vị, "râu" kéo tới giá trị trong khoảng 1,5 lần khoảng tứ phân vị (IQR); chấm ngoài là điểm ngoại lai. Cho phép so sánh phân phối nhiều nhóm trong một hình.
- **Scatter không chứng minh nhân quả**: chỉ cho thấy hai biến cùng biến động; xem file 02 và 06.
- **Waterfall**: dùng cho bài toán "từ doanh thu đến lợi nhuận sau thuế đi qua các khoản nào".

### 2.3. Thiết kế: tỉ lệ mực-dữ liệu, màu sắc, nhãn, trục, tiêu đề

#### 2.3.1. Tỉ lệ mực-dữ liệu (Data-ink ratio) của Tufte

**Vấn đề**: nhiều biểu đồ Excel mặc định có đường lưới đậm, viền, nền, bóng, hiệu ứng 3D... làm mắt phải lọc nhiễu để tìm dữ liệu.

$$\text{Data-ink ratio} = \frac{\text{Mực dùng để hiển thị dữ liệu}}{\text{Tổng lượng mực dùng trong biểu đồ}}$$

Trong đó *mực dữ liệu* là phần nếu bỏ đi thì mất thông tin (cột, đường, nhãn giá trị). Tufte (1983) đề xuất: tối đa hóa tỉ lệ này **trong giới hạn hợp lý**, bằng cách xóa mực không dữ liệu (viền, lưới thừa) và mực lặp (trùng thông tin). "Chartjunk" là trang trí không chở thông tin: hiệu ứng 3D, hình nền, biểu tượng minh họa che dữ liệu.

*Cân nhắc*: bản thân Tufte về sau và nhiều nhà nghiên cứu khác lưu ý rằng xóa tất cả trang trí không phải lúc nào cũng làm biểu đồ dễ nhớ hay dễ hiểu hơn (các nghiên cứu về hình ảnh gắn với nội dung cho kết quả không đồng nhất). Quy tắc thực dụng: xóa những gì **không giúp đọc đúng**, giữ những gì giúp nhóm hoặc nhấn mạnh.

Việc nên làm: (1) bỏ viền khung và lưới dọc; (2) lưới ngang nhạt hoặc bỏ hẳn nếu đã có nhãn số; (3) gộp chú giải vào nhãn trực tiếp (direct labeling); (4) dùng một gam màu có chủ đích.

#### 2.3.2. Màu sắc và khả năng tiếp cận (Accessibility)

**Ba loại bảng màu và khi nào dùng**

| Loại | Dùng cho | Ví dụ |
|---|---|---|
| Định tính (Categorical) | Nhóm không có thứ tự (chi nhánh, nhóm hàng) | Tối đa 5-7 màu khác hue; Okabe-Ito |
| Tuần tự (Sequential) | Giá trị số từ thấp đến cao | Một hue, nhạt đến đậm |
| Phân kỳ (Diverging) | Số có điểm giữa ý nghĩa (0, mục tiêu, trung bình) | Xanh - trắng - cam, trung tâm ở 0 |

**Mù màu (Color vision deficiency - CVD)**: theo các số liệu phổ biến, khoảng 8% nam giới gốc Bắc Âu và khoảng 0,5% nữ giới thiếu hụt thị lực màu đỏ-xanh lá (con số ước tính phổ biến, chưa tra lại nguồn trong phiên soạn; tỉ lệ ở dân số Việt Nam có thể khác). Nên đừng chỉ dùng cặp đỏ-xanh lá để phân biệt tốt/xấu.

Cách làm cho an toàn:
1. Dùng bảng **Okabe-Ito** (Masataka Okabe & Kei Ito, 2008, thiết kế để phân biệt được với đa số kiểu mù màu): `#E69F00`, `#56B4E9`, `#009E73`, `#F0E442`, `#0072B2`, `#D55E00`, `#CC79A7`, đen `#000000`.
2. **Không mã hóa chỉ bằng màu**: thêm nhãn, hình dạng, hoặc mũi tên tăng/giảm.
3. Độ tương phản chữ/nền theo WCAG 2.1: tối thiểu 4,5:1 với chữ thường, 3:1 với thành phần đồ họa (cần đối chiếu bản WCAG hiện hành).
4. Quy ước màu theo văn hóa: ở nhiều nước đỏ là xấu, xanh là tốt, nhưng trong thị trường chứng khoán Việt Nam đỏ = giảm, xanh lá = tăng, tím = trần, xanh dương = sàn (có thể gây hiểu nhầm nếu dùng quy ước ngược trong báo cáo cho người quen bảng điện). Chọn một quy ước và ghi chú rõ.
5. Gam cầu vồng (rainbow/jet) nên tránh với dữ liệu số liên tục vì không có thứ tự độ sáng đều.

#### 2.3.3. Nhãn, trục và tiêu đề

| Thành phần | Nguyên tắc | Lý do |
|---|---|---|
| **Trục cột bắt đầu từ 0** | Luôn bắt đầu từ 0 với cột/thanh | Mắt đọc *độ dài*; cắt trục làm méo tỉ lệ |
| Trục đường (line) | Có thể không bắt đầu từ 0, nhưng nêu rõ | Mắt đọc *độ dốc*, không đọc độ dài |
| Đơn vị | Ghi trong tiêu đề trục hoặc tiêu đề (triệu VND, %) | Tránh hiểu nhầm đơn vị |
| Nhãn trực tiếp | Ghi tên ngay đầu đường/cuối cột thay vì chú giải | Mắt không phải đi qua lại |
| Sắp xếp | Cột theo giá trị giảm dần (trừ thứ tự tự nhiên: thời gian, nhóm tuổi) | Dễ xếp hạng |
| Số | Làm tròn hợp lý (412 thay vì 411.634.000); dùng dấu phân cách VN nhất quán | Giảm tải đọc |
| **Tiêu đề kể chuyện** | Viết kết luận, không viết mô tả: "Tháng 11 đạt 412 triệu, +24% so với tháng 10" thay vì "Doanh thu theo tháng" | Người xem biết ngay phải nhìn gì |
| Chú thích nguồn | Nguồn dữ liệu, kỳ, người cập nhật | Tin cậy và kiểm chứng được |

### 2.4. Biểu đồ gây hiểu lầm (Misleading charts)

**Vấn đề**: có thể nói dối bằng biểu đồ mà không nói sai số nào. Tufte đặt tên thước đo mức nói dối:

$$\text{Hệ số nói dối (Lie Factor)} = \frac{\text{Kích thước hiệu ứng thể hiện trên hình}}{\text{Kích thước hiệu ứng trong dữ liệu}}$$

Giá trị gần 1 là trung thực; Tufte coi lệch ngoài khoảng 0,95 đến 1,05 là đáng ngờ.

| Lỗi | Cơ chế gây hiểu lầm | Cách sửa |
|---|---|---|
| **Trục cắt (truncated axis)** | Cột bắt đầu ở giá trị > 0 nên chênh lệch nhỏ trông to | Cột luôn gốc 0; nếu cần nhấn mạnh chênh lệch, dùng đường hoặc biểu đồ chênh lệch (delta) |
| **3D** | Phối cảnh làm cột/lát phía trước to hơn, khó đọc giá trị | Dùng 2D |
| **Tròn bánh quá nhiều lát** | Mắt không so được góc nhỏ gần nhau | Cột ngang sắp xếp; gộp lát nhỏ thành "Khác" |
| **Trục kép (dual-axis)** | Hai trục tùy chỉnh tỉ lệ có thể làm hai chuỗi "trông" tương quan | Tách thành hai biểu đồ xếp dọc chung trục thời gian; hoặc chỉ số hóa về 100 |
| **Chọn kỳ có lợi (cherry-picking)** | Cắt khung thời gian để ra xu hướng mong muốn | Hiện đủ chu kỳ (ít nhất một năm để thấy mùa vụ) |
| **Diện tích/kích thước thay vì độ dài** | Nhân đôi bán kính thì diện tích gấp 4 | Mã hóa bằng độ dài; nếu dùng bong bóng thì diện tích tỉ lệ giá trị |
| **Thang không đều** | Trục thời gian không đều khoảng cách | Dùng trục thời gian thật |
| **Không nêu mẫu/đơn vị** | Phần trăm không có mẫu số | Ghi n, mẫu số |

#### Trục kép và tương quan giả

Khi hai chuỗi thời gian có xu hướng tăng hoặc giảm tích lũy (như bước đi ngẫu nhiên), chúng có thể cho tương quan cao dù **hoàn toàn độc lập**. Mô phỏng (mã trong mục 5.4): sinh 2.000 cặp chuỗi độc lập, mỗi chuỗi 24 điểm theo bước đi ngẫu nhiên; **38,95%** cặp có $|r| > 0{,}5$ (seed 11). Vì vậy một biểu đồ trục kép "chi phí quảng cáo" và "doanh thu" đi cùng chiều không đủ làm bằng chứng quảng cáo kéo doanh thu; cần thiết kế kiểm tra ở file 06 và 08.

*Hệ số nói dối trong ví dụ SME của file này*: doanh thu tháng 10 là 330,8 triệu, tháng 11 là 411,6 triệu (dữ liệu giả lập, mục 5.3). Tăng thực: $411{,}6/330{,}8 - 1 = 24{,}4\%$. Nếu trục cột cắt ở 300: chiều cao cột là 30,8 và 111,6, tức hình hiển thị tăng $111{,}6/30{,}8 - 1 = 261{,}9\%$. Hệ số nói dối $= 261{,}9/24{,}4 = 10{,}7$. Nghĩa là mức tăng bị phóng đại hơn 10 lần. Cắt tại 250 thì hệ số 4,09; cắt tại 320 thì 30,57; gốc 0 cho hệ số 1,0.

### 2.5. Kể chuyện với dữ liệu (Data storytelling)

**Vấn đề**: báo cáo có đủ số liệu nhưng người nghe vẫn hỏi "vậy thì sao?". Dữ liệu không tự nói, người trình bày phải dẫn dắt.

**Cấu trúc ba hồi** (đúc kết từ Knaflic, 2015 và truyền thống kể chuyện nói chung):

| Phần | Nội dung | Ví dụ SME |
|---|---|---|
| Bối cảnh | Hiện trạng, vì sao cần quan tâm | "Doanh thu 7 tháng đầu giảm dần, từ 340 xuống 309 triệu/tháng" |
| Xung đột / phát hiện | Điều bất ngờ hoặc vấn đề | "Nhóm khóa học chiếm 10% số đơn nhưng 28% doanh thu" |
| Giải pháp / hành động | Điều cần quyết định | "Đẩy khóa học vào mùa cao điểm quý IV, mục tiêu +x triệu" |

**Kỹ thuật**:
1. **Biết khán giả** và điều họ cần quyết định; một biểu đồ trả lời một câu hỏi.
2. **Giảm nhiễu (declutter)**: xóa lưới, viền, chú giải thừa.
3. **Hướng mắt**: dùng tiền chú ý (một màu nhấn, đậm, mũi tên, chú thích ngay trên biểu đồ).
4. **Tiêu đề là kết luận**; phụ đề nêu bối cảnh.
5. **So sánh có ý nghĩa**: so với kỳ trước, kế hoạch, đối chuẩn; con số đơn lẻ không có nghĩa.
6. **Thứ tự kể**: kết luận trước (mô hình kim tự tháp), bằng chứng sau; hoặc diễn tiến từng bước khi khán giả cần được dẫn dắt (Hans Rosling trình bày Gapminder là ví dụ nổi tiếng về dẫn dắt bằng chuyển động).

*Ranh giới đạo đức*: nhấn mạnh không phải che giấu. Nếu có dữ liệu mâu thuẫn quan trọng, nêu ra; xem Case Challenger ở mục 3.2.

### 2.6. So sánh công cụ: Excel, Power BI, Tableau, Looker Studio, Metabase

*Giá và giới hạn cập nhật theo kết quả tra cứu ngày 22/12/2026, nguồn ở cuối mục; giá là giá niêm yết USD, có thể khác theo khu vực, thuế, hợp đồng. Cần đối chiếu trang nhà cung cấp trước khi mua.*

| Tiêu chí | Excel (Microsoft 365) | Power BI | Tableau | Looker Studio (Google) | Metabase |
|---|---|---|---|---|---|
| **Vị thế** | Phổ biến nhất, phân tích ad-hoc | BI doanh nghiệp, hệ Microsoft | Trực quan hóa/khám phá mạnh | Báo cáo web miễn phí, hợp hệ Google | BI mã nguồn mở, truy vấn SQL/GUI |
| **Học nhanh** | Rất dễ | Trung bình | Trung bình | Dễ | Dễ với người biết SQL |
| **Mô hình dữ liệu** | Bảng, PivotTable; Data Model (Power Pivot) có quan hệ nhiều bảng | Mô hình quan hệ (star schema), động cơ VertiPaq (Import) hoặc DirectQuery | Quan hệ (relationships) + Hyper extract hoặc live | Nối bảng (blend) hạn chế, hợp bảng đơn | Câu hỏi (questions), model trên CSDL |
| **Ngôn ngữ tính** | Công thức, DAX trong Power Pivot | **DAX** (ngôn ngữ phép đo), Power Query M | **Calculated field**, **LOD expression**, table calc | Công thức trường tính toán đơn giản | SQL, biểu thức tùy chỉnh |
| **Tương tác** | Slicer, timeline | Rất tốt (cross-filter, drill) | Rất tốt (khám phá) | Có bộ lọc, hạn chế sâu | Bộ lọc, drill cơ bản |
| **Chia sẻ** | File, OneDrive/SharePoint | Cloud service, ứng dụng, nhúng | Tableau Cloud/Server, Public | Link, nhúng Google | Tự host hoặc cloud |
| **Giá khởi điểm (tham khảo)** | Nằm trong gói Microsoft 365 (giá không tra trong phiên này) | Desktop miễn phí; **Pro 14 USD**, **Premium Per User 24 USD** / người / tháng (trả hằng năm; từ 1/4/2025) | Cloud tiêu chuẩn: Creator 75, Explorer 42, Viewer 15 USD; Enterprise: 115 / 70 / 35 USD / người / tháng, trả hằng năm | Bản thường miễn phí; bản Pro khoảng 9 USD / người / dự án / tháng (nguồn thứ cấp, có thể đã đổi tên và giá) | Mã nguồn mở miễn phí (tự host); bản cloud trả phí, giá nguồn thứ cấp không thống nhất (vài chục đến vài trăm USD / tháng cho gói nhỏ) |
| **Giới hạn đáng biết** | Giới hạn ~1.048.576 dòng/trang tính; dữ liệu lớn nên dùng Data Model | Pro: mô hình tối đa 1 GB, làm mới ~8 lần/ngày (số làm mới theo diễn đàn Microsoft, cần đối chiếu); chia sẻ cần giấy phép Pro hoặc capacity | Người xem cần giấy phép; Desktop (Creator) tính trong gói Creator | Phụ thuộc nguồn kết nối; truy vấn chậm nếu nguồn lớn, hạn chế mô hình hóa | Tính năng quản trị (SSO, phân quyền hàng) ở gói cao |

**Nguồn tra cứu (22/12/2026)**: [Microsoft - Power BI pricing](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing) (Pro 14 USD, PPU 24 USD, hiệu lực từ 01/04/2025; một trang tổng hợp bên thứ ba vẫn ghi giá cũ 10/20 USD là lạc hậu); [Tableau pricing](https://www.tableau.com/pricing/cloud); [Microsoft Learn - Power BI Premium](https://learn.microsoft.com/en-us/fabric/enterprise/powerbi/service-premium-what-is) (giới hạn kích thước mô hình: Pro 1 GB, PPU tối đa 100 GB, làm mới PPU 48 lần/ngày theo một phiên bản trang FAQ, bản khác ghi không giới hạn, cần đối chiếu); [Microsoft Learn - license](https://learn.microsoft.com/power-bi/fundamentals/end-user-license) (người dùng miễn phí không chia sẻ được nội dung ngoài capacity đủ điều kiện như Fabric F64 trở lên); [Google - Looker Studio Pro](https://docs.cloud.google.com/looker/docs/studio/pro-subscription-overview) (giá 9 USD/người/dự án/tháng lấy từ nguồn thứ cấp, một nguồn nói đã đổi tên thành Data Studio Pro tháng 4/2026 - chưa xác minh); [Metabase pricing](https://www.metabase.com/pricing) (trang chính thức không hiển thị giá khi tra; số liệu từ G2 và các trang thứ cấp mâu thuẫn nhau: gói Starter khoảng 85-100 USD/tháng cho 5 người, Pro khoảng 500 USD/tháng cho 10 người). **Chưa tra**: giá Microsoft 365/Excel; giá tại thị trường Việt Nam (phân phối qua đối tác, có VAT).

#### DAX và calculated field: hai cách nghĩ khác nhau

**Vấn đề**: người dùng Excel quen "ô công thức", còn BI hiện đại tính **phép đo (measure)** theo ngữ cảnh lọc. Cùng một công thức cho ra giá trị khác nhau tùy bộ lọc đang chọn (tháng nào, chi nhánh nào).

| Khái niệm | Power BI (DAX) | Tableau |
|---|---|---|
| Cột tính toán theo từng dòng | Calculated column | Calculated field (cấp dòng) |
| Phép đo tổng hợp theo ngữ cảnh | **Measure**: `Total Revenue = SUM(Sales[revenue])` | Calculated field tổng hợp: `SUM([revenue])` |
| Thay đổi ngữ cảnh lọc | `CALCULATE(..., bộ lọc)` | LOD: `{ FIXED [branch] : SUM([revenue]) }` |
| So sánh kỳ trước | `DATEADD`, `SAMEPERIODLASTYEAR` (cần bảng ngày) | Table calc: `LOOKUP(SUM([revenue]), -1)` |
| Mô hình | Star schema, quan hệ 1-nhiều | Quan hệ linh hoạt, extract |

Ví dụ ý niệm: "tỉ trọng chi nhánh trong tổng" cần *bỏ* bộ lọc chi nhánh khi tính mẫu số. DAX: `DIVIDE([Total Revenue], CALCULATE([Total Revenue], ALL(Sales[branch])))`. Tableau: `SUM([revenue]) / TOTAL(SUM([revenue]))`. Đây là lý do DAX và LOD tồn tại: thay đổi "bối cảnh" tính toán mà công thức ô Excel không làm được gọn.

### 2.7. Quy trình xây báo cáo

```
1. Câu hỏi & người dùng  -->  2. Dữ liệu & chất lượng  -->  3. Mô hình hóa
        |                                                       |
        v                                                       v
 6. Kiểm thử & phản hồi  <--  5. Dựng biểu đồ  <--  4. Phép đo & phác thảo giấy
        |
        v
 7. Xuất bản & phân quyền  -->  8. Vận hành: làm mới, theo dõi sử dụng, cập nhật
```

| Bước | Việc cần làm | Sản phẩm |
|---|---|---|
| 1. Câu hỏi | Ai dùng, quyết định gì, tần suất | 3-5 câu hỏi kinh doanh |
| 2. Dữ liệu | Nguồn (POS, hóa đơn điện tử, kế toán, quảng cáo), làm sạch, trùng lặp | Bộ dữ liệu sạch, từ điển dữ liệu |
| 3. Mô hình | Bảng sự kiện (đơn hàng) và bảng chiều (ngày, chi nhánh, sản phẩm) | Star schema |
| 4. Phép đo | Định nghĩa: doanh thu có VAT không? tính theo ngày xuất hay ngày thu? | Danh mục phép đo có định nghĩa |
| 5. Phác thảo | Vẽ tay layout trước khi chạm công cụ | Wireframe |
| 6. Dựng | Biểu đồ đúng loại, theo nguyên tắc mục 2.3 | Bản nháp |
| 7. Kiểm thử | Đối chiếu số tổng với hệ thống gốc; thử với người dùng thật | Biên bản đối chiếu |
| 8. Xuất bản | Phân quyền, lịch làm mới | Báo cáo chạy ổn định |

*Quy tắc vàng*: **đối chiếu tổng** với nguồn gốc (ví dụ tổng doanh thu trên báo cáo phải khớp báo cáo kế toán/POS) trước khi chia sẻ. Một báo cáo đẹp mà sai một lần sẽ mất lòng tin lâu dài.

### 2.8. Tối ưu hiệu năng

**Vấn đề**: báo cáo mở 30 giây thì người dùng bỏ.

| Nguyên nhân | Biện pháp chung | Power BI | Tableau | Looker Studio |
|---|---|---|---|---|
| Quá nhiều cột/dòng thừa | Chỉ nạp cột cần dùng | Xóa cột ở Power Query; star schema | Ẩn trường không dùng | Chọn trường tối thiểu |
| Cột nhiều giá trị khác nhau (cardinality cao) | Tách/bỏ mã định danh, tách ngày-giờ | Tách cột ngày-giờ | Giảm độ chi tiết | Tránh blend nặng |
| Nhiều biểu đồ trên một trang | Giới hạn 6-8 hình/trang | Performance Analyzer; DAX Studio (ngoài) | Performance Recorder | Giảm số biểu đồ động |
| Truy vấn trực tiếp chậm | Tổng hợp trước | Aggregations, làm mới tăng dần (incremental refresh) | Extract, tổng hợp | Extract Data |
| Bộ lọc tự động quá nhiều | Giảm bộ lọc cấp trang | Dùng slicer có chọn lọc | Giảm quick filter | Bộ lọc kiểm soát |

Công cụ đo hiệu năng và tên tính năng có thể thay đổi theo phiên bản; cần đối chiếu tài liệu hiện hành.

### 2.9. Quản trị dữ liệu và phân quyền

**Vấn đề**: dashboard chia sẻ rộng có thể làm lộ dữ liệu khách hàng, lương, giá vốn.

| Cấp | Việc cần làm |
|---|---|
| Phân loại dữ liệu | Công khai / Nội bộ / Mật (lương, giá vốn, dữ liệu cá nhân) |
| Phân quyền theo vai | Xem / Sửa / Quản trị; nhóm theo vai trò thay vì từng cá nhân |
| **Bảo mật cấp dòng (RLS)** | Quản lý chi nhánh chỉ thấy chi nhánh mình (Power BI RLS; Tableau user filter; Metabase sandboxing ở gói cao) |
| Che/ẩn dữ liệu cá nhân | Ẩn số điện thoại, email; chỉ giữ mã khách đã băm khi phân tích tổng hợp |
| Một nguồn sự thật | Một bộ phép đo chuẩn; tránh mỗi người một file Excel |
| Nhật ký và vòng đời | Ai sửa gì; ngày làm mới; khi nhân viên nghỉ thì thu hồi quyền |

*Bối cảnh Việt Nam*: khi phân tích dữ liệu khách hàng (tên, số điện thoại, lịch sử mua) cần tuân thủ quy định bảo vệ dữ liệu cá nhân hiện hành (Luật 91/2025/QH15 và Nghị định 356/2025 thay Nghị định 13/2023, theo thông tin trong tài liệu nội bộ; cần đối chiếu văn bản hiện hành). Nguyên tắc thực dụng: chỉ thu thập đúng mục đích, tổng hợp thay vì hiển thị cá nhân, phân quyền tối thiểu. Xem [07-data-privacy.md](../9-business-law-and-ethics/07-data-privacy.md).

### 2.10. Vì sao phải nhìn đồ thị: bộ bốn của Anscombe và biểu đồ nhỏ lặp lại

**Vấn đề**: nhiều báo cáo chỉ in trung bình, độ lệch, hệ số tương quan. Anscombe (1973) dựng bốn tập dữ liệu có **cùng** các chỉ số tóm tắt nhưng hình dạng khác hẳn (đường thẳng, đường cong, một điểm ngoại lai kéo lệch đường, một điểm đòn bẩy). Mã dưới đây (đã chạy, dùng dữ liệu công bố trong bài báo gốc) cho thấy các chỉ số gần như trùng nhau:

```python
import numpy as np
x123 = np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5], float)
sets = {
 "I":   (x123, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
 "II":  (x123, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
 "III": (x123, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
 "IV":  ([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8], [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
}
for k, (x, y) in sets.items():
    x, y = np.array(x, float), np.array(y, float)
    slope, icpt = np.polyfit(x, y, 1)
    print(k, round(x.mean(), 2), round(y.mean(), 2), round(y.var(ddof=1), 2),
          round(np.corrcoef(x, y)[0, 1], 3), round(slope, 2), round(icpt, 2))
```

Kết quả đã chạy: cả bốn tập đều có trung bình x = 9,0; trung bình y = 7,5; phương sai y xấp xỉ 4,12-4,13; hệ số tương quan 0,816-0,817; đường hồi quy $y \approx 3{,}0 + 0{,}5x$. Chỉ nhìn bảng chỉ số thì không phân biệt được; chỉ cần vẽ scatter là thấy ngay. Đây là lý do kinh doanh của việc vẽ trước khi mô hình hóa (xem file 06).

**Biểu đồ nhỏ lặp lại (small multiples)**: thay vì chồng 12 đường lên một hình, vẽ 12 biểu đồ nhỏ cùng thang đo, mỗi biểu đồ một chi nhánh hoặc sản phẩm. Mắt so sánh hình dạng rất nhanh và thang chung giữ được độ chính xác (hạng 1-2 trong mục 2.1.3). **Sparkline** (đường nhỏ không trục) hợp để đặt cạnh thẻ KPI cho thấy xu hướng.

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Bản đồ dịch tả Broad Street của John Snow (1854)

*Mô tả theo tài liệu lịch sử phổ biến; các chi tiết định lượng không trích lại trong phiên soạn nên không nêu con số chính xác.*

#### Bối cảnh
Tháng 8-9/1854, một đợt dịch tả bùng phát ở khu Soho, London. Quan điểm chủ đạo lúc đó là bệnh lây qua "chướng khí" (miasma, không khí độc). Bác sĩ John Snow nghi ngờ nguồn nước.

#### Dữ liệu
Danh sách các ca tử vong theo địa chỉ nhà và vị trí các máy bơm nước công cộng trong khu vực.

#### Phân tích từng bước
1. **Đặt câu hỏi cụ thể**: các ca bệnh tập trung quanh đâu?
2. **Mã hóa vị trí**: đánh dấu mỗi ca tử vong bằng một vạch tại địa chỉ nhà trên bản đồ phố (mã hóa bằng *vị trí* - thang chính xác nhất theo Cleveland-McGill).
3. **Thêm lớp tham chiếu**: đánh dấu các máy bơm. Các vạch dày đặc quanh bơm ở phố Broad.
4. **Kiểm tra ngoại lệ**: Snow tìm hiểu những nơi "lệch quy luật" (người ở xa nhưng vẫn mắc vì lấy nước từ bơm này; một số nơi gần mà ít ca) để củng cố giả thuyết. Bản đồ giúp nhận ra các ngoại lệ đáng điều tra.
5. **Kiến nghị hành động**: ông trình bày với chính quyền địa phương; việc tháo tay bơm được cho là diễn ra ngày 8/9/1854.

Để thấy logic "gán ca bệnh về điểm gần nhất", ví dụ **minh họa phương pháp (dữ liệu giả, không phải dữ liệu của Snow)**: 200 ca giả lập phân bố quanh 3 điểm, gán mỗi ca về bơm gần nhất (seed 54):

```python
import numpy as np
rng = np.random.default_rng(54)
pumps = {"A": (0.0, 0.0), "B": (3.0, 1.0), "C": (-2.0, 3.0)}      # toạ độ giả định (đơn vị tuỳ ý)
# 200 ca bệnh minh hoạ: 70% quanh bơm A, 15% quanh B, 15% quanh C
centers = rng.choice(["A", "B", "C"], 200, p=[0.70, 0.15, 0.15])
pts = np.array([np.array(pumps[c]) + rng.normal(0, 0.8, 2) for c in centers])
names = list(pumps)
d = np.stack([np.linalg.norm(pts - np.array(pumps[k]), axis=1) for k in names], axis=1)
nearest = np.array(names)[d.argmin(axis=1)]
for k in names:
    print(k, int((nearest == k).sum()), round((nearest == k).mean() * 100, 1), "%")
```

Kết quả đã chạy: bơm A 139 ca (69,5%), B 32 ca (16,0%), C 29 ca (14,5%). Mẫu mô phỏng được thiết kế với 70% ca quanh A nên kết quả khớp thiết kế; ý nghĩa là minh họa cách bản đồ + "điểm gần nhất" biến một danh sách địa chỉ thành một bằng chứng có thể nhìn thấy.

#### Diễn giải kinh doanh
- Hình ảnh đúng loại (bản đồ điểm) trả lời câu hỏi "ở đâu" mà bảng danh sách không làm được.
- **Điều cần cẩn trọng** (dựa trên các phân tích lịch sử): đợt dịch vào thời điểm tháo tay bơm đã có dấu hiệu giảm, nên bản đồ không phải bằng chứng duy nhất; Snow còn dùng so sánh số liệu theo nhà cung cấp nước. Bản đồ giúp thuyết phục và khoanh vùng, không thay cho kiểm chứng thống kê.

#### Bài học và hành động cho SME
- Dùng bản đồ khi **vị trí là biến chính** (khu vực giao hàng, chi nhánh); đặt lớp tham chiếu (cửa hàng, đối thủ) lên cùng bản đồ.
- Biểu đồ mạnh nhất khi nó trả lời một câu hỏi cụ thể và dẫn đến hành động cụ thể.

### 3.2. Case study thất bại: Biểu đồ O-ring trước vụ tàu con thoi Challenger (1986)

*Theo phân tích của Edward Tufte (Visual Explanations, 1997) và báo cáo Ủy ban Rogers; các tác giả khác nhấn mạnh yếu tố tổ chức (như khái niệm "bình thường hóa sai lệch" của Diane Vaughan), nên đây là một trong nhiều nguyên nhân. Các số liệu dưới đây là thông tin phổ biến, chưa tra lại nguồn gốc trong phiên soạn.*

#### Bối cảnh
Ngày 28/1/1986, tàu con thoi Challenger phát nổ sau khi phóng. Nguyên nhân kỹ thuật được xác định là hỏng vòng đệm O-ring ở khớp nối tên lửa đẩy rắn khi thời tiết rất lạnh (nhiệt độ lúc phóng khoảng 36°F, tức gần 2°C, thấp hơn nhiều so với các lần phóng trước). Đêm trước, các kỹ sư nhà thầu đã lo ngại và trình bày với NASA qua điện đàm.

#### Dữ liệu
Lịch sử hư hại O-ring ở các lần phóng trước, và nhiệt độ lúc phóng.

#### Phân tích từng bước (theo lập luận của Tufte)
1. **Sai trục tổ chức**: các biểu đồ trình bày sắp xếp các lần phóng **theo thời gian** (ngày phóng), không theo **nhiệt độ**. Câu hỏi thật là "hư hại có liên quan đến nhiệt độ không?", nên trục x đúng phải là nhiệt độ.
2. **Mất dữ liệu quan trọng**: các biểu đồ chỉ liệt kê những lần phóng *có* hư hại; những lần *không* hư hại bị loại ra. Không có các điểm "0 hư hại" ở nhiệt độ ấm, mối quan hệ nhiệt độ - hư hại không hiện ra.
3. **Thao tác đúng** sẽ là vẽ scatter: trục x nhiệt độ, trục y mức hư hại, **gồm cả lần không hư hại**. Khi đó xu hướng "lạnh hơn thì hư hại nhiều hơn" hiện ra, và lần phóng dự kiến ở nhiệt độ thấp hơn mọi lần trước nằm ngoài vùng dữ liệu đã có.
4. **Tiêu đề và hình ảnh**: tiêu đề mô tả chung chung, hình minh họa trang trí che lấp thông điệp; không có kết luận rõ ràng.

#### Diễn giải kinh doanh
Rủi ro lớn nhất của biểu đồ kém không phải xấu, mà là **không trả lời đúng câu hỏi quyết định**: bỏ dữ liệu "không có vấn đề", sai trục so sánh, tiêu đề không nêu kết luận. Một biểu đồ đúng chưa chắc đảm bảo quyết định đúng (áp lực tổ chức vẫn còn), nhưng biểu đồ sai làm yếu đi tiếng nói của người cảnh báo.

#### Bài học và hành động
- Trước khi vẽ: hỏi "quyết định này phụ thuộc vào quan hệ nào?" rồi đặt đúng biến lên trục.
- Đưa cả trường hợp "không xảy ra" vào dữ liệu (tỉ lệ cần cả mẫu số).
- Viết tiêu đề là kết luận có thể bị bác bỏ. Xem thêm file 06 về mẫu số và suy diễn.

### 3.3. Case study SME Việt Nam (giả định minh họa): "Hạt Sài Gòn Xanh" cứu một báo cáo Excel nói dối

*Toàn bộ doanh nghiệp, số liệu là giả lập để minh họa. Dữ liệu sinh bằng mã ở mục 5.2 (seed 20261222), có thể tái lập.*

#### Bối cảnh
Hạt Sài Gòn Xanh là cửa hàng cà phê hạt, phụ kiện, quà tặng và khóa học pha chế, có 3 chi nhánh (Q1, Q7, Thủ Đức), bán tại quán, mang đi và online. Cuối năm, chị chủ nhận báo cáo Excel từ kế toán: biểu đồ cột doanh thu tháng cắt trục ở 300, một biểu đồ tròn 9 lát (chi nhánh x kênh), một biểu đồ trục kép (doanh thu và số đơn). Chị hỏi: "Tháng 11 tăng gấp mấy lần tháng 10? Chi nhánh nào đáng đầu tư? Nên đẩy nhóm hàng nào?"

#### Dữ liệu
6.000 đơn năm 2026, tổng doanh thu 4.046,2 triệu VND, giá trị đơn trung bình (AOV) 674.368 VND.

#### Phân tích từng bước
**Bước 1: Kiểm tra biểu đồ cũ.** Tháng 10 là 330,8 và tháng 11 là 411,6 triệu. Tăng thực $= 411{,}6/330{,}8 - 1 = 24{,}4\%$. Trên biểu đồ cắt tại 300, cột cao 30,8 và 111,6: tăng hiển thị 261,9%; **Lie Factor = 10,7**. Người xem dễ hiểu nhầm "tháng 11 gấp 3,6 lần tháng 10" (chiều cao cột 111,6/30,8 = 3,62) trong khi thực tế chỉ gấp 1,24 lần.

**Bước 2: Dựng lại xu hướng trung thực.** Vẽ cột gốc 0, tô cam tháng 11, xám các tháng khác, tiêu đề: "Tháng 11 đạt 412 triệu, +24% so với tháng 10". Phát hiện thêm: doanh thu giảm từ tháng 1 (339,6) xuống tháng 7 (308,7), tức -9,1%, rồi mới hồi phục; trung bình tháng 11-12 là 396,4 so với 325,4 của tháng 1-10: **+21,8%**, hợp với mùa quà tặng cuối năm.

**Bước 3: Thay tròn bánh 9 lát bằng cột ngang sắp xếp.** Ba lát nhỏ nhất chỉ 4,9% (Thủ Đức - mang đi), 5,6% (Q7 - mang đi), 7,3% (Thủ Đức - online) khó so. Cột ngang cho thấy ngay thứ hạng: Q1 - tại quán 897,6 triệu (22,2%) đứng đầu, Q1 - online 526,8 (13,0%).

**Bước 4: Chi nhánh.** Q1 1.779,3 triệu (44,0%), Q7 1.216,1 (30,1%), Thủ Đức 1.050,9 (26,0%). Q1 gấp Thủ Đức $1{,}779/1{,}051 = 1{,}69$ lần. Cơ cấu kênh của ba chi nhánh gần như giống nhau (tại quán 48,8-52,8%, online 28,1-32,4%, mang đi 18,8-19,9%), nên chênh lệch chủ yếu đến từ **số đơn**, không phải cách bán.

**Bước 5: Nhóm hàng - điều biểu đồ cũ che giấu.**

| Nhóm hàng | Số đơn | % số đơn | Doanh thu (triệu) | % doanh thu | AOV (nghìn VND) |
|---|---|---|---|---|---|
| Cà phê hạt | 3.252 | 54,2 | 1.217,3 | 30,1 | 374,3 |
| Phụ kiện | 1.202 | 20,0 | 781,4 | 19,3 | 650,1 |
| Quà tặng | 924 | 15,4 | 898,0 | 22,2 | 971,9 |
| Khóa học | 622 | 10,4 | 1.149,5 | 28,4 | 1.848,0 |

**Khóa học chỉ chiếm 10,4% số đơn nhưng 28,4% doanh thu**, gần bằng nhóm cà phê hạt chiếm 54,2% số đơn. Biểu đồ đếm đơn sẽ cho kết luận ngược lại ("cà phê hạt là trụ cột"). Chọn thước đo (đơn hay tiền) quyết định câu chuyện.

**Bước 6: Trục kép.** Biểu đồ doanh thu - số đơn trục kép tạo cảm giác hai đường song hành, nhưng vì doanh thu = số đơn x giá trị đơn, hai đường tất nhiên liên quan; không có thông tin mới. Thay bằng: doanh thu theo tháng (cột) và AOV theo tháng (đường nhỏ ở dưới), hai biểu đồ xếp dọc chung trục thời gian.

#### Diễn giải kinh doanh
Câu trả lời cho chị chủ: (1) tháng 11 chỉ tăng 24%, không phải 3,6 lần, nên kế hoạch tồn kho cuối năm tăng khoảng một phần tư, không gấp ba; (2) Q1 lớn nhờ lượng đơn, nên nhân bản mô hình bán hàng của Q1 sang Thủ Đức thay vì đổi kênh; (3) khóa học là "động cơ giá trị": 622 đơn tạo 28% doanh thu, cần xem công suất lớp và biên lợi nhuận (xem file 04 để tối ưu).

#### Bài học và hành động
- Chọn số đo (đơn, tiền, biên lợi nhuận) trước khi chọn biểu đồ.
- Thay biểu đồ cắt trục, tròn nhiều lát, trục kép bằng cột gốc 0, cột ngang sắp xếp, hai biểu đồ xếp dọc.
- Kiểm tra mọi con số hiển thị với nguồn trước khi gửi cho sếp (mục 2.7).
- Dữ liệu cá nhân khách hàng (tên, số điện thoại trong file POS) cần ẩn trước khi chia sẻ báo cáo.

---

## IV. Ứng dụng cho SME

### 4.1. Chọn công cụ theo quy mô và ngân sách

| Giai đoạn | Quy mô | Gợi ý | Chi phí tham khảo | Ghi chú |
|---|---|---|---|---|
| Khởi đầu | 1-3 người, <1.000 đơn/tháng | Excel/Google Sheets + PivotTable | Gần như 0 nếu đã có gói văn phòng | Học đúng nguyên tắc biểu đồ trước khi học công cụ |
| Báo cáo chia sẻ | 3-10 người xem, dữ liệu từ Google (Ads, Analytics, Sheets) | Looker Studio (bản thường) | 0 | Hợp báo cáo marketing |
| BI chuẩn | Có người phụ trách dữ liệu, nguồn POS + kế toán | Power BI Desktop + Pro cho người sửa/chia sẻ | Pro 14 USD/người/tháng (trả năm) | Hợp nếu dùng hệ sinh thái Microsoft |
| Khám phá sâu | Nhà phân tích chuyên trách | Tableau (Creator) + Viewer cho người xem | Creator 75 + Viewer 15 USD/người/tháng | Chi phí cao với SME nhỏ |
| Tự chủ hạ tầng | Có người biết SQL, kho dữ liệu riêng | Metabase mã nguồn mở | 0 phần mềm + chi phí máy chủ, nhân sự | Cần vận hành |

*Ví dụ tính chi phí*: 1 người dựng (Pro) + 5 người xem. Power BI: nếu tất cả cần Pro thì 6 x 14 = 84 USD/tháng. Tableau Standard: 1 Creator + 5 Viewer = 75 + 5 x 15 = 150 USD/tháng. Looker Studio bản thường: 0. Đây là ước tính từ giá niêm yết ở mục 2.6; chưa gồm thuế, hợp đồng và chênh lệch theo khu vực.

### 4.2. Nguồn dữ liệu SME và cách đưa vào báo cáo

| Nguồn | Dữ liệu | Lưu ý |
|---|---|---|
| POS (KiotViet, Sapo, iPOS...) | Đơn hàng, sản phẩm, nhân viên | Xuất CSV/Excel hoặc API; chuẩn hóa mã sản phẩm |
| Hóa đơn điện tử | Doanh thu theo hóa đơn, thuế | Đối chiếu tổng với sổ kế toán |
| Kế toán (MISA, Fast) | Chi phí, công nợ | Thống nhất kỳ ghi nhận |
| Quảng cáo (Meta, Google) | Chi phí, hiển thị, click | Liên kết đơn hàng bằng mã chiến dịch |
| Sàn TMĐT | Đơn, phí, hoàn | Khác định nghĩa "doanh thu" (trước/sau phí) |

### 4.3. Sai lầm thường gặp

1. Dashboard 15 biểu đồ trên một trang, không có câu hỏi trung tâm.
2. Mỗi người một file Excel, mỗi file một định nghĩa "doanh thu".
3. Dùng 3D và màu mặc định vì "trông chuyên nghiệp".
4. Không có tiêu đề kết luận, không ghi nguồn và ngày cập nhật.
5. Chia sẻ file có dữ liệu cá nhân khách hàng hoặc giá vốn cho người không cần biết.
6. Mua giấy phép đắt trước khi làm rõ câu hỏi cần trả lời.

---

## V. Tools & Templates

### 5.1. Template layout báo cáo bán hàng SME (một trang)

```
+-----------------------------------------------------------------+
| Tiêu đề kết luận: "Tháng 11 +24%, khóa học 28% doanh thu"       |
+----------+----------+----------+----------+---------------------+
| Doanh thu| Số đơn   | AOV      | % vs kỳ  |  Bộ lọc: tháng,     |
| (thẻ KPI)| (thẻ KPI)| (thẻ KPI)| trước    |  chi nhánh, kênh    |
+----------+----------+----------+----------+---------------------+
| Xu hướng doanh thu theo tháng (cột/đường) | Doanh thu theo      |
| nhấn mạnh 1 điểm                          | chi nhánh (cột ngang)|
+-------------------------------------------+---------------------+
| Cơ cấu nhóm hàng: % đơn vs % doanh thu    | Top 10 sản phẩm     |
| (hai cột song song)                       | (cột ngang)         |
+-------------------------------------------+---------------------+
| Nguồn: POS xuất ngày dd/mm; định nghĩa doanh thu: trước VAT      |
+-----------------------------------------------------------------+
```

Quy tắc: thẻ KPI ở trên cùng, phần giải thích phía dưới; tối đa 6-8 hình; cùng nhóm hàng cùng màu trên mọi biểu đồ.

### 5.2. Hướng dẫn thực hành: dữ liệu CSV giả lập và mã sinh

*Mã đã chạy với numpy, pandas (interpreter của dự án); lưu vào thư mục tạm của hệ điều hành, không lưu vào kho mã.* Mã sinh 6.000 đơn:

```python
import os, tempfile
import numpy as np, pandas as pd

OUT = os.path.join(tempfile.gettempdir(), "sme_viz")   # thư mục tạm, KHÔNG phải repo
os.makedirs(OUT, exist_ok=True)

rng = np.random.default_rng(20261222)                  # seed cố định để tái lập
n = 6000
dates = pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
branch  = rng.choice(["Q1", "Q7", "Thu Duc"], n, p=[0.45, 0.30, 0.25])
channel = rng.choice(["Tai quan", "Mang di", "Online"], n, p=[0.50, 0.20, 0.30])
cat     = rng.choice(["Ca phe hat", "Phu kien", "Qua tang", "Khoa hoc"], n, p=[0.55, 0.20, 0.15, 0.10])
base = {"Ca phe hat": 180_000, "Phu kien": 320_000, "Qua tang": 450_000, "Khoa hoc": 900_000}
qty = rng.integers(1, 4, n)
price = np.array([base[c] for c in cat]) * rng.normal(1, 0.08, n)
season = 1 + 0.25 * np.isin(dates.month, [11, 12]) + 0.10 * (dates.month == 2)
revenue = (np.round(price * qty * season / 1000) * 1000).astype(int)

df = pd.DataFrame(dict(order_date=dates.date, branch=branch, channel=channel,
                       category=cat, qty=qty, revenue=revenue)).sort_values("order_date")
df.to_csv(os.path.join(OUT, "sales_2026.csv"), index=False)
print(df.shape, round(df.revenue.sum() / 1e6, 1), "trieu VND")
```

Kết quả đã chạy: `(6000, 6) 4046.2 trieu VND`. Cột: `order_date, branch, channel, category, qty, revenue` (tên không dấu để tránh lỗi mã hóa khi nhập vào công cụ).

### 5.3. Số liệu tổng hợp và Lie Factor

```python
import os, tempfile
import pandas as pd
OUT = os.path.join(tempfile.gettempdir(), "sme_viz")
df = pd.read_csv(os.path.join(OUT, "sales_2026.csv"), parse_dates=["order_date"])
df["month"] = df.order_date.dt.to_period("M")

m = df.groupby("month").revenue.sum() / 1e6            # triệu VND
print(m.round(1).to_string())
for col in ["branch", "channel", "category"]:
    s = df.groupby(col).revenue.sum().sort_values(ascending=False) / 1e6
    print(col, (s / s.sum() * 100).round(1).to_dict())
print("AOV", round(df.revenue.mean()))

# Hệ số nói dối (Lie Factor, Tufte): tháng 10 -> tháng 11, trục cắt tại 300
a, b, axis_min = m.iloc[9], m.iloc[10], 300
real  = b / a - 1
shown = (b - axis_min) / (a - axis_min) - 1
print("thuc", round(real * 100, 1), "% | hien thi", round(shown * 100, 1), "% | LF", round(shown / real, 1))
```

Kết quả đã chạy (rút gọn): doanh thu tháng 1-12 lần lượt 339,6; 331,6; 320,9; 323,7; 315,7; 301,7; 308,7; 319,9; 360,8; 330,8; 411,6; 381,1 triệu; cơ cấu chi nhánh Q1 44,0%, Q7 30,1%, Thủ Đức 26,0%; kênh tại quán 50,6%, online 30,1%, mang đi 19,4%; `thuc 24.4 % | hien thi 261.9 % | LF 10.7`.

Phép tính theo nhóm hàng (đã chạy):

```python
import os, tempfile, pandas as pd
OUT = os.path.join(tempfile.gettempdir(), "sme_viz")
df = pd.read_csv(os.path.join(OUT, "sales_2026.csv"), parse_dates=["order_date"])
g = df.groupby("category").revenue.agg(orders="count", revenue="sum", aov="mean")
g["share_orders_pct"] = g.orders / g.orders.sum() * 100
g["share_revenue_pct"] = g.revenue / g.revenue.sum() * 100
print(g.round(1).to_string())
m = df.groupby(df.order_date.dt.month).revenue.sum() / 1e6
print("Jan->Jul", round((m.loc[7] / m.loc[1] - 1) * 100, 1), "%")
print("NovDec vs JanOct", round((m.loc[11:12].mean() / m.loc[1:10].mean() - 1) * 100, 1), "%")
```

### 5.4. Mô phỏng tương quan giả khi so hai chuỗi trục kép

```python
import numpy as np
r = np.random.default_rng(11)
hit, n = 0, 2000
for _ in range(n):
    x = np.cumsum(r.normal(0, 1, 24)); y = np.cumsum(r.normal(0, 1, 24))
    hit += abs(np.corrcoef(x, y)[0, 1]) > 0.5
print("ti le cap chuoi ngau nhien doc lap co |r|>0.5:", hit / n)
```

Kết quả đã chạy: `0.3895`. Đây là mô phỏng với bước đi ngẫu nhiên 24 điểm, nhằm minh họa rằng tương quan giữa hai chuỗi có xu hướng không đủ làm bằng chứng.

### 5.5. Vẽ bằng matplotlib: biểu đồ sai và biểu đồ đúng

```python
import os, tempfile
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT = os.path.join(tempfile.gettempdir(), "sme_viz")
df = pd.read_csv(os.path.join(OUT, "sales_2026.csv"), parse_dates=["order_date"])
m = df.groupby(df.order_date.dt.to_period("M")).revenue.sum() / 1e6
labels = [str(p)[-2:] for p in m.index]
BLUE, GREY, ORANGE = "#0072B2", "#BBBBBB", "#D55E00"   # Okabe-Ito

# (a) Biểu đồ gây hiểu lầm: trục cắt tại 300
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.bar(labels, m.values, color=BLUE); ax.set_ylim(300, 420)
ax.set_title("SAI: trục Y cắt tại 300")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "a_truncated.png"), dpi=120); plt.close(fig)

# (b) Phiên bản trung thực + tiêu đề kể chuyện, nhấn màu 1 điểm
fig, ax = plt.subplots(figsize=(6, 3.2))
colors = [ORANGE if l == "11" else GREY for l in labels]
ax.bar(labels, m.values, color=colors); ax.set_ylim(0, 450)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_title("Tháng 11 đạt 412 triệu, +24% so với tháng 10", loc="left")
ax.annotate("412", (labels.index("11"), m.iloc[10]), ha="center", va="bottom")
ax.set_xlabel("Tháng 2026"); ax.set_ylabel("Triệu VND")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "b_honest.png"), dpi=120); plt.close(fig)

# (c) Thanh ngang đã sắp xếp theo doanh thu cho chi nhánh x kênh
bc = (df.groupby(["branch", "channel"]).revenue.sum() / 1e6).sort_values()
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.barh([f"{b} - {c}" for b, c in bc.index], bc.values, color=BLUE)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Triệu VND"); ax.set_title("Doanh thu theo chi nhánh và kênh", loc="left")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "c_sorted_bar.png"), dpi=120); plt.close(fig)
print(sorted(os.listdir(OUT)))
```

Mã tạo ba ảnh PNG trong thư mục tạm của hệ điều hành: `a_truncated.png` (trục cắt tại 300, ví dụ SAI), `b_honest.png` (gốc 0, nhấn mạnh tháng 11, tiêu đề kể chuyện), `c_sorted_bar.png` (cột ngang sắp xếp thay cho tròn bánh 9 lát). Đã chạy được; ảnh không lưu vào kho mã.

### 5.6. Dựng báo cáo bằng Excel (mô tả từng bước, chưa chạy thử trong phiên soạn)

1. **Nhập dữ liệu**: Data > From Text/CSV (Power Query); kiểm tra kiểu dữ liệu: `order_date` là Date, `revenue` là số nguyên; Close & Load.
2. **Tạo Table**: chọn dữ liệu > Insert > Table, đặt tên `Sales`.
3. **Thêm cột tháng**: `=TEXT([@[order_date]],"yyyy-mm")` hoặc dùng cột Month trong PivotTable.
4. **PivotTable**: Insert > PivotTable từ `Sales`; Rows = tháng; Values = Sum of revenue. Đổi định dạng số sang triệu: Number Format `#,##0.0,,`.
5. **Biểu đồ cột**: chọn PivotTable > Insert > Clustered Column; đặt trục Y gốc 0 (Format Axis > Minimum = 0); bỏ lưới, tô cột tháng 11 màu cam, các cột còn lại xám; thêm tiêu đề kết luận.
6. **Hai PivotTable còn lại**: doanh thu theo chi nhánh x kênh (sắp xếp giảm dần, chọn biểu đồ cột ngang); số đơn và doanh thu theo nhóm hàng (hai cột song song, sau khi quy ra %).
7. **Slicer**: Insert > Slicer cho chi nhánh, kênh; Report Connections để một slicer điều khiển nhiều PivotTable.
8. **Kiểm tra**: tổng Grand Total phải bằng `=SUM(Sales[revenue])` và khớp báo cáo gốc.

### 5.7. Dựng báo cáo bằng Power BI Desktop (mô tả từng bước; DAX chưa chạy thử trong phiên soạn, cần kiểm tra khi dùng)

1. **Get Data > Text/CSV** > Transform Data (Power Query): kiểm tra kiểu cột, loại dòng lỗi.
2. **Bảng ngày**: tạo bảng `Date` (CALENDAR/CALENDARAUTO), đánh dấu Mark as Date Table, nối quan hệ `Date[Date]` 1-nhiều tới `Sales[order_date]`.
3. **Phép đo (DAX, chưa chạy thử)**:

```
Total Revenue = SUM(Sales[revenue])
Orders        = COUNTROWS(Sales)
AOV           = DIVIDE([Total Revenue], [Orders])
Revenue PM    = CALCULATE([Total Revenue], DATEADD('Date'[Date], -1, MONTH))
MoM %         = DIVIDE([Total Revenue] - [Revenue PM], [Revenue PM])
Share of Total = DIVIDE([Total Revenue], CALCULATE([Total Revenue], ALL(Sales[branch])))
```

4. **Hình**: thẻ (Card) cho Total Revenue, Orders, AOV; cột theo `Date[Month]`; cột ngang theo chi nhánh; matrix cho nhóm hàng. Định dạng: bỏ lưới, đặt Minimum = 0 cho trục cột, đặt màu từng điểm (Format > Data colors).
5. **Slicer**: chi nhánh, kênh, tháng.
6. **Bảo mật cấp dòng (RLS)**: Modeling > Manage roles, tạo vai `Q1_Manager` với bộ lọc `[branch] = "Q1"`; View as để kiểm tra; gán người dùng ở dịch vụ Power BI.
7. **Xuất bản**: Publish lên workspace (cần giấy phép Pro hoặc tương đương để chia sẻ; xem mục 2.6); đặt lịch làm mới.
8. **Kiểm tra**: Total Revenue với bộ lọc rỗng phải bằng 4.046.211.000 VND (giá trị của dữ liệu mẫu).

### 5.8. Dựng báo cáo bằng Tableau (mô tả từng bước; công thức chưa chạy thử)

1. **Connect > Text file** chọn CSV; kiểm tra kiểu dữ liệu (Date, Number).
2. **Sheet 1 - xu hướng**: kéo `order_date` (Month) vào Columns, `revenue` (SUM) vào Rows; chuyển Mark thành Bar; Edit Axis > Include zero; đặt màu cam cho tháng 11 bằng Color > công thức.
3. **Calculated field (chưa chạy thử)**:

```
// Nhấn mạnh tháng 11
IF DATEPART('month',[order_date]) = 11 THEN "Nhấn mạnh" ELSE "Khác" END

// Tỉ trọng chi nhánh trong tổng
SUM([revenue]) / TOTAL(SUM([revenue]))

// LOD: doanh thu của chi nhánh bất kể bộ lọc chiều khác
{ FIXED [branch] : SUM([revenue]) }
```

4. **Sheet 2 - chi nhánh x kênh**: Rows = `branch`, `channel`; Columns = SUM(revenue); sort giảm dần.
5. **Dashboard**: kéo các sheet vào Dashboard, dùng bộ lọc áp dụng cho nhiều sheet (Apply to Worksheets).
6. **Xuất bản**: Tableau Cloud/Server (cần giấy phép Creator/Explorer/Viewer tùy vai); hoặc Tableau Public (dữ liệu công khai, không dùng cho dữ liệu nội bộ).
7. **Kiểm tra**: tổng SUM(revenue) bằng 4.046.211.000.

### 5.9. Bộ công cụ hỗ trợ khác

| Việc | Công cụ | Ghi chú |
|---|---|---|
| Chọn bảng màu an toàn | Okabe-Ito (mã ở mục 2.3.2) | Thêm nhãn bên cạnh màu |
| Kiểm tra mù màu | Bộ mô phỏng của hệ điều hành/trình duyệt, tiện ích ngoài | Cần tự kiểm tra tiện ích mới nhất |
| Thư viện Python | matplotlib, seaborn, plotly | Trong dự án này chỉ matplotlib đã chạy |
| Học | Sách: Tufte (1983), Knaflic (2015), Few (*Show Me the Numbers*) | Xem phần tài liệu tham khảo |

---

## VI. Bài tập thực hành

*Dữ liệu dùng chung: bộ dữ liệu giả lập ở mục 5.2 (seed 20261222). Đáp án tính bằng mã ở mục 5.3.*

**Bài 1.** Cột doanh thu tháng 10 (330,8) và tháng 11 (411,6) vẽ với trục Y cắt tại 250. Tính hệ số nói dối. Cắt tại 0 thì sao?
**Đáp án**: hiển thị $(411{,}6-250)/(330{,}8-250)-1 = 161{,}6/80{,}8 - 1 = 100\%$; thực $24{,}4\%$; $LF = 100/24{,}4 \approx 4{,}09$. Gốc 0: hiển thị bằng thực, $LF = 1{,}0$.

**Bài 2.** Biểu đồ tròn nhóm hàng có bốn góc: cà phê hạt 108,3°, khóa học 102,3°, quà tặng 79,9°, phụ kiện 69,5°. Một người nói "cà phê hạt là trụ cột doanh thu". Hãy phản biện và đề xuất biểu đồ thay thế.
**Đáp án**: chênh giữa hai nhóm đầu chỉ 6° (30,1% so với 28,4% doanh thu), khó phân biệt bằng mắt; vì vậy dùng cột ngang sắp xếp có nhãn số, và so sánh thêm % số đơn (54,2% với 10,4%) để thấy khóa học có giá trị đơn cao.

**Bài 3.** Với 12 tổ hợp chi nhánh x nhóm hàng, cộng dồn doanh thu từ lớn xuống nhỏ: 5 tổ hợp đầu chiếm 53,6%, 8 đầu chiếm 77,1%, 9 đầu chiếm 83,4%. Cần mấy tổ hợp để đạt 80% doanh thu? Biểu đồ nào phù hợp?
**Đáp án**: 9 trên 12 tổ hợp (không tập trung kiểu 80/20; ở dữ liệu này doanh thu khá dàn trải). Dùng biểu đồ Pareto (cột giảm dần + đường % cộng dồn).

**Bài 4.** Chọn loại biểu đồ cho năm câu hỏi: (a) so sánh doanh thu 3 chi nhánh; (b) xu hướng doanh thu 12 tháng; (c) AOV phân bố thế nào; (d) cơ cấu 4 nhóm hàng; (e) chi phí quảng cáo có liên quan số đơn không.
**Đáp án**: (a) cột/cột ngang đã sắp xếp; (b) cột hoặc đường; (c) histogram hoặc box plot theo nhóm hàng; (d) cột ngang (hoặc cột xếp chồng 100%); (e) scatter, rồi kiểm định ở file 06.

**Bài 5.** Giải thích vì sao "khóa học 10,4% số đơn nhưng 28,4% doanh thu" và biểu đồ đếm đơn gây hiểu lầm. Đề xuất hai biểu đồ.
**Đáp án**: AOV khóa học 1.848.005 VND gấp khoảng 4,9 lần cà phê hạt (374.321). Hai cột song song (% đơn, % doanh thu) mỗi nhóm; hoặc bubble chart (x = số đơn, y = AOV, kích cỡ = doanh thu).

**Bài 6.** Doanh thu trung bình tháng 1-10 là 325,4 triệu; tháng 11-12 là 396,4 triệu. Mùa cuối năm tăng bao nhiêu? Viết tiêu đề kể chuyện.
**Đáp án**: $396{,}4/325{,}4 - 1 = 21{,}8\%$. Tiêu đề: "Cuối năm kéo doanh thu bình quân tháng lên 396 triệu, cao hơn 22% so với 10 tháng đầu".

**Bài 7.** Một biểu đồ trục kép cho thấy "ngân sách quảng cáo" và "doanh thu" cùng tăng, tương quan 0,6. Có kết luận được quảng cáo hiệu quả không? Dùng kết quả mô phỏng.
**Đáp án**: không đủ. Trong mô phỏng, 38,95% cặp chuỗi ngẫu nhiên độc lập có $|r|>0{,}5$. Cần thiết kế thí nghiệm hoặc kiểm soát biến nhiễu (file 08).

**Bài 8.** Thiết kế lại biểu đồ có hai màu đỏ - xanh lá cho "đạt/không đạt" sao cho an toàn mù màu.
**Đáp án**: dùng cặp xanh dương `#0072B2` / cam `#D55E00` (Okabe-Ito), thêm ký hiệu (dấu ✓/✗ hoặc mũi tên) và nhãn chữ; kiểm tra độ tương phản.

---

## PHỤ LỤC: CHECKLIST TRỰC QUAN HÓA DỮ LIỆU TỔNG HỢP

**Trước khi vẽ**
□ Đã viết ra câu hỏi và quyết định mà biểu đồ phục vụ
□ Đã chọn thước đo đúng (số đơn, doanh thu, biên lợi nhuận) và định nghĩa rõ
□ Đã đối chiếu tổng với hệ thống gốc

**Chọn và thiết kế**
□ Loại biểu đồ khớp câu hỏi (so sánh, xu hướng, phân phối, quan hệ, thành phần, địa lý)
□ Cột bắt đầu từ 0; không dùng 3D; không tròn bánh quá 4 lát
□ Màu: <=5-7 màu, bảng an toàn mù màu, không chỉ phân biệt bằng màu
□ Xóa viền, lưới thừa; nhãn trực tiếp; sắp xếp có chủ đích
□ Tiêu đề là kết luận; ghi đơn vị, nguồn, ngày cập nhật

**Kể chuyện**
□ Một biểu đồ một thông điệp; một điểm nhấn
□ Có so sánh (kỳ trước, kế hoạch)
□ Có hành động đề xuất

**Công cụ và vận hành**
□ Chọn công cụ theo quy mô, ngân sách và giấy phép cần cho người xem
□ Phép đo có định nghĩa chuẩn một nguồn sự thật
□ Kiểm tra hiệu năng; làm mới theo lịch
□ Phân quyền tối thiểu; RLS khi cần; ẩn dữ liệu cá nhân; đối chiếu quy định hiện hành

### Bảng công thức và nguyên tắc tổng hợp

| Khái niệm | Công thức / quy tắc | Ý nghĩa |
|---|---|---|
| Tỉ lệ mực-dữ liệu | $\dfrac{\text{mực dữ liệu}}{\text{tổng mực}}$ | Càng cao càng ít nhiễu (trong giới hạn hợp lý) |
| Hệ số nói dối | $\dfrac{\text{hiệu ứng trên hình}}{\text{hiệu ứng trong dữ liệu}}$ | Gần 1 là trung thực |
| Hiệu ứng hiển thị (cột cắt tại $a_0$) | $\dfrac{b-a_0}{a-a_0}-1$ | Phóng đại khi $a_0>0$ |
| Tăng trưởng thực | $\dfrac{b}{a}-1$ | So sánh hai kỳ |
| Thang Cleveland-McGill | Vị trí chung > vị trí không thẳng hàng > độ dài/góc > diện tích > thể tích > đậm nhạt màu | Chọn mã hóa chính xác |
| Tỉ trọng | $\dfrac{x_i}{\sum x}$ | Cơ cấu |
| Tương phản WCAG | 4,5:1 chữ thường; 3:1 thành phần đồ họa | Khả năng tiếp cận (đối chiếu bản hiện hành) |

---

*Tài liệu tham khảo: Wertheimer (1923) về tổ chức tri giác (Gestalt); Bertin (1967) Sémiologie graphique; Anscombe (1973) "Graphs in Statistical Analysis", The American Statistician; Treisman & Gelade (1980) "A feature-integration theory of attention", Cognitive Psychology; Tufte (1983) The Visual Display of Quantitative Information và (1997) Visual Explanations; Cleveland & McGill (1984) "Graphical Perception", Journal of the American Statistical Association; Okabe & Ito (2008) "Color Universal Design"; Knaflic (2015) Storytelling with Data; Few (2012) Show Me the Numbers; Vaughan (1996) The Challenger Launch Decision; Rogers Commission Report (1986). Giá và giới hạn: Microsoft Power BI pricing; Tableau pricing; Microsoft Learn (Power BI Premium, license); Google Looker Studio Pro; Metabase pricing - tra cứu 22/12/2026, cần đối chiếu. Dữ liệu SME là giả lập (seed 20261222, 54, 11).*
