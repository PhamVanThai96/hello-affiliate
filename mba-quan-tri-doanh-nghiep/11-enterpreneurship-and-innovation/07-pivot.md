# 07. Chuyển hướng (Pivot) - Đổi hướng có kỷ luật khi dữ liệu bác bỏ giả thuyết, và biết khi nào nên kiên trì hay dừng

> **Mục tiêu**: Hiểu **pivot** (Eric Ries, *The Lean Startup*, 2011) là một **thay đổi hướng có cấu trúc để kiểm chứng một giả thuyết căn bản mới**, không phải "đổi ý" hay "thử đại cái khác". Nắm **10 loại pivot** (zoom-in, zoom-out, khách hàng, nhu cầu, nền tảng, kiến trúc kinh doanh, thu giá trị, động cơ tăng trưởng, kênh, công nghệ); phân biệt **ba quyết định** *persevere - pivot - shutdown*; đọc các **dấu hiệu** (chỉ số đình trệ, runway, tốc độ học); thiết kế **cuộc họp pivot với tiêu chí đặt trước**; hiểu **chi phí cảm xúc và cam kết leo thang** (chi phí chìm); lường **hậu quả pháp lý - tổ chức** (nhà đầu tư, thỏa thuận cổ đông, đội ngũ, hợp đồng); và biết **kết thúc có trách nhiệm** khi dữ liệu nói rằng không còn đường. Có mã Python (đã chạy) cho kiểm định xu hướng chuyển đổi/retention, runway và "đủ thời gian cho bao nhiêu thí nghiệm". Dành cho chủ SME, founder startup Việt Nam; **không phải tư vấn pháp lý/đầu tư**.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST PIVOT TỔNG HỢP](#phụ-lục-checklist-pivot-tổng-hợp)

> **Phân vai trong thư mục** (không chép lại, chỉ liên kết): phương pháp luận nền và khung "pivot hay persevere" rút gọn ở [`01-lean-startup.md`](./01-lean-startup.md) (mục 2.7); dựng sản phẩm thử nhỏ nhất ở [`04-mvp-minimum-viable-product.md`](./04-mvp-minimum-viable-product.md); biết "đã khớp thị trường chưa" ở [`05-product-market-fit.md`](./05-product-market-fit.md); thực nghiệm tăng trưởng ở [`06-growth-hacking.md`](./06-growth-hacking.md); thấu cảm khách hàng ở [`02-design-thinking.md`](./02-design-thinking.md); đổi mô hình kinh doanh ở [`03-business-model-innovation.md`](./03-business-model-innovation.md); gọi vốn (vốn mới trong lúc pivot) ở [`08-startup-funding.md`](./08-startup-funding.md); lý thuyết hiệu quả hóa ở [`09-effectuation-theory.md`](./09-effectuation-theory.md); đổi mới phá vỡ ở [`10-disruptive-innovation.md`](./10-disruptive-innovation.md). Kiến thức nền khác: thí nghiệm A/B ở [`10-data-analytics-and-business-intelligence/08-ab-testing.md`](../10-data-analytics-and-business-intelligence/08-ab-testing.md); dashboard KPI ở [`09-kpi-dashboard-design.md`](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md); công ty, cổ phần, thỏa thuận cổ đông, giải thể - phá sản ở [`9-business-law-and-ethics/02-corporate-law.md`](../9-business-law-and-ethics/02-corporate-law.md); dữ liệu cá nhân ở [`9-business-law-and-ethics/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md); Ansoff, Blue Ocean ở [`1-strategic-management/04-chien-luoc-tang-truong.md`](../1-strategic-management/04-chien-luoc-tang-truong.md) và [`05-blue-ocean.md`](../1-strategic-management/05-blue-ocean.md); CLV, vòng đời sản phẩm, định giá ở [`2-marketing-management/03-customer-life-time-value.md`](../2-marketing-management/03-customer-life-time-value.md), [`09-product-life-cycle.md`](../2-marketing-management/09-product-life-cycle.md), [`10-pricing-strategies.md`](../2-marketing-management/10-pricing-strategies.md); NPV và định giá ở [`3-financial-management/`](../3-financial-management/); lộ trình SME ở [`quan-tri-doanh-nghiep-vua-va-nho.md`](../quan-tri-doanh-nghiep-vua-va-nho.md). (Tên file anh em chưa tồn tại có thể được đặt khác khi hoàn thiện; cần đối chiếu liên kết.)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà "pivot" giải quyết

**Bối cảnh**: một doanh nghiệp mới (hoặc một dòng sản phẩm mới trong SME) bắt đầu từ **giả thuyết**: "nhóm khách X có vấn đề Y, sẽ trả tiền Z cho giải pháp S, qua kênh C". Sau vài tháng thử, dữ liệu cho thấy một hoặc nhiều vế **sai**. Người sáng lập đứng trước một câu hỏi rất người: *tiếp tục hay đổi?*

**Hai kiểu sai ngược chiều nhau**:

| Kiểu sai | Biểu hiện | Hệ quả |
|----------|-----------|--------|
| **Kiên trì quá lâu** | Giữ nguyên hướng dù chỉ số không nhúc nhích; biện minh "sắp rồi", "thị trường chưa sẵn sàng" | Đốt hết tiền và niềm tin của đội trước khi kịp thử hướng khác ("vùng sống dở chết dở" - *land of the living dead*) |
| **Đổi hướng quá sớm / quá thường** | Bỏ khi mới thử 2 tuần; "pivot" mỗi khi có ý tưởng mới | Không bao giờ đủ dữ liệu để học; đội kiệt sức; mất tích lũy (khách, thương hiệu, kỹ năng) |

**Pivot có kỷ luật** nằm giữa hai kiểu sai này: *đổi có chủ đích, dựa trên dữ liệu, giữ lại những gì đã học được, và có điều kiện đánh giá đặt trước*.

**Định nghĩa (diễn đạt lại theo Ries, 2011; cần đối chiếu nguyên văn)**: pivot là **một thay đổi hướng có cấu trúc, được thiết kế để kiểm chứng một giả thuyết căn bản mới về sản phẩm, chiến lược và động cơ tăng trưởng**. Ba chữ quan trọng: *có cấu trúc* (không tùy hứng), *giả thuyết mới* (có thứ gì đó để kiểm chứng), *căn bản* (không phải chỉnh nút, đổi màu - đó là tối ưu hóa/optimize).

**Pivot khác gì các thay đổi khác?**

| Loại thay đổi | Phạm vi | Ví dụ | Là pivot? |
|---------------|---------|-------|-----------|
| **Tối ưu hóa** (*optimize*, *iterate*) | Chỉnh biến số trong cùng giả thuyết | Đổi màu nút, giảm giá 5%, sửa thứ tự menu | Không |
| **Pivot** | Đổi một **giả thuyết căn bản** nhưng giữ một phần đã học (đội, công nghệ, khách...) | Quán cà phê sinh viên chuyển sang cà phê làm việc cho dân văn phòng | **Có** |
| **Bắt đầu lại hoàn toàn** | Bỏ gần như mọi thứ | Đóng quán, mở xưởng sản xuất | Không (thường là *shutdown + khởi nghiệp mới*) |
| **Mở rộng** (*scale*) | Làm nhiều hơn cùng một thứ đã chứng minh | Mở chi nhánh thứ 2 của quán đã hòa vốn | Không (nên làm *sau khi* có PMF - xem [`05`](./05-product-market-fit.md)) |

> **Thông điệp cho người mới**: pivot **không có nghĩa là thất bại**; thất bại thật sự là **tiếp tục làm điều dữ liệu đã nói là sai** cho đến khi hết tiền. Nhưng cũng đừng thần thánh hóa: nhiều lần pivot **không** cứu được công ty, và các câu chuyện "pivot thần kỳ" thường là chuyện của người sống sót (xem 1.4).

### 1.2. Nguồn gốc và bối cảnh lịch sử

| Mốc | Người / sự kiện | Đóng góp |
|-----|-----------------|----------|
| 1950s-1970s | Toyota Production System (Taiichi Ohno) | Tư tưởng "dừng dây chuyền khi có lỗi", cải tiến liên tục - nền của lean |
| 2005 | Steve Blank, *The Four Steps to the Epiphany* | **Customer Development**: kiểm chứng giả thuyết với khách trước khi mở rộng; Blank cũng dùng khái niệm "đổi hướng" khi giả thuyết sai (cách dùng chữ "pivot" chính xác cần đối chiếu) |
| 2008-2009 | Eric Ries, blog *Startup Lessons Learned*, cộng đồng "lean startup" ở Silicon Valley | Phổ biến chữ **pivot** như một thuật ngữ quản trị |
| **2011** | Eric Ries, *The Lean Startup* | Đưa pivot vào khung **Build-Measure-Learn**; đặt **10 loại pivot**; nêu "cuộc họp pivot-hay-persevere định kỳ" (Chương 8) |
| 1976 | Barry Staw, *Knee-deep in the big muddy* | Nghiên cứu kinh điển về **cam kết leo thang** (*escalation of commitment*): người đã đầu tư càng nhiều càng khó rút (cần đối chiếu bản gốc) |
| 1985 | Hal Arkes và Catherine Blumer, *The psychology of sunk cost* | Thực nghiệm về **thiên lệch chi phí chìm** (cần đối chiếu bản gốc) |
| 1979 | Kahneman và Tversky, *Prospect Theory* | Cơ sở của **ác cảm mất mát** (*loss aversion*): mất 100 đau hơn được 100 sướng - làm ta ngại "chốt lỗ" |
| 2011 | Startup Genome Report | Báo cáo (dữ liệu hàng nghìn startup web sớm) gợi ý startup pivot 1-2 lần có kết quả tốt hơn nhóm không pivot hoặc pivot quá nhiều (xem 1.4 - có phản biện) |

**Tại sao Ries đặt tên "pivot"?** Hình ảnh của một vận động viên bóng rổ **giữ một chân cố định** (chân trụ) và xoay chân kia sang hướng khác. Hàm ý then chốt: **không bỏ tất cả**; giữ lại cái đã học (khách, công nghệ, đội, thương hiệu...), đổi **một thứ có chủ đích**. Điều này giúp người mới phân biệt pivot với "làm lại từ đầu".

### 1.3. Ba quyết định: Persevere - Pivot - Shutdown

```
                 DỮ LIỆU SAU MỘT CHU KỲ THỬ NGHIỆM
                              |
        +---------------------+---------------------+
        |                     |                     |
 Chỉ số tiến gần ngưỡng   Chỉ số đình trệ      Chỉ số xấu đi,
 các cohort mới tốt hơn   dù đã thử các biến    hoặc hết runway
        |                 thể khác BẢN CHẤT     mà không còn hướng
        v                     |                  đáng thử
   PERSEVERE                  v                     v
 (tiếp tục, tinh        PIVOT (đổi 1 giả         SHUTDOWN
  chỉnh, đo tiếp)       thuyết căn bản,        (kết thúc có
                         đặt tiêu chí mới)      trách nhiệm)
        ^                     |                     |
        +---- vòng lặp mới ---+                     v
                                              Bài học ->
                                              khởi sự lần sau
```

| Quyết định | Khi nào hợp lý | Điều kiện cần |
|------------|----------------|---------------|
| **Persevere** | Có tiến triển thật (không chỉ ở một điểm đo); giả thuyết chưa bị bác bỏ rõ | Đủ runway cho ít nhất một vài chu kỳ nữa; tiêu chí và hạn đặt trước |
| **Pivot** | Giả thuyết căn bản bị bác bỏ hoặc không thể đạt ngưỡng; có **hướng mới có cơ sở dữ liệu** | Còn đủ runway cho chu kỳ kiểm chứng hướng mới; giữ lại được tài sản học tập |
| **Shutdown** | Hết hướng đáng thử, hoặc runway không đủ cho bất kỳ thí nghiệm có ý nghĩa nào, hoặc chi phí cơ hội của đội quá lớn | Đóng cửa **có trách nhiệm** (trả nợ, lương, thuế, thông báo, giữ uy tín) - xem 2.9 |

> Một sai lầm hay gặp: coi pivot là **lựa chọn duy nhất ngoài persevere**. Thực tế có lựa chọn thứ ba **hoàn toàn chính đáng**: dừng khi đã dừng đúng lúc, trả đủ nghĩa vụ, và giữ lại vốn (tiền, quan hệ, danh tiếng) cho lần sau.

### 1.4. Bằng chứng ủng hộ và phản biện (không thần thánh hóa)

**Ủng hộ**:
- **Startup Genome Report (2011)**: theo các bản tóm tắt tra được, báo cáo nêu startup pivot **một hoặc hai lần** gọi vốn nhiều hơn khoảng **2,5 lần**, tăng trưởng người dùng tốt hơn khoảng **3,6 lần** và ít bị "mở rộng quá sớm" (*premature scaling*) hơn khoảng **52%** so với nhóm không pivot hoặc pivot nhiều hơn hai lần. Mẫu: hơn 3.200 startup công nghệ tăng trưởng cao. Nguồn: Startup Genome (2011), bản tóm tắt trên [Fortune (31/5/2011)](https://fortune.com/2011/05/31/the-startup-genome-project) và [báo cáo gốc](https://cdn.startupgenome.com/sites/62c58b4d00b3f50043b92724/content_entry62c58c4b00b3f50043b92770/62c59def61a37b0042c28e59/files/Startup_Genome_-_Why_Startups_Succeed.pdf).
- Nhiều công ty nổi tiếng có lịch sử đổi hướng (mục III).

**Phản biện và giới hạn - đọc kỹ**:

| Phản biện | Giải thích |
|-----------|-----------|
| **Chất lượng bằng chứng của Startup Genome** | Chính Steve Blank (viết trên Fortune) nói chưa chắc tin mọi kết luận của báo cáo vì chỉ gồm startup web rất sớm và phương pháp luận còn lỏng, dù gọi đây là một nghiên cứu có ý nghĩa. Tương quan "pivot 1-2 lần ↔ kết quả tốt" **không chứng minh nhân quả**: startup tốt có thể vừa dễ gọi vốn vừa có dư địa để pivot |
| **Thiên lệch người sống sót** (*survivorship bias*) | Ta nghe về Instagram, Slack vì chúng thành công *sau* khi pivot; không nghe về hàng nghìn công ty pivot rồi vẫn chết. Câu chuyện "xoay sang đúng thứ" thường được **kể lại sau khi biết kết quả** |
| **Pivot có thể là lời bao biện** | "Chúng tôi đang pivot" đôi khi chỉ là cách nói đẹp cho việc **chưa từng kiểm chứng giả thuyết nào** |
| **Không phải mọi ngành hợp pivot nhanh** | Ngành cần vốn cố định lớn, giấy phép, chuỗi cung ứng (nhà máy, nhà hàng đầu tư lớn, y tế) đổi hướng **đắt và chậm**; "pivot hàng tuần" chỉ khả thi với phần mềm/dịch vụ nhẹ |
| **Chu kỳ ra quyết định ngắn có thể gây học sai** | Dữ liệu ít nhiễu cao: kết luận từ 2 tuần, vài chục khách dễ sai (xem cỡ mẫu ở [`01-lean-startup.md`](./01-lean-startup.md) mục 2.3 và 08-ab-testing) |
| **Con số 'thất bại' hay được trích** | CB Insights (9/2014) phân tích 101 "thư tử vong" của startup; 42% nêu "không có nhu cầu thị trường" (tự báo cáo, mẫu nhỏ, thiên lệch công nghệ Mỹ) - chỉ là *dấu hiệu*, không phải xác suất chung (xem cảnh báo ở [`01-lean-startup.md`](./01-lean-startup.md) mục 1.1) |

### 1.5. Bảng thuật ngữ nền tảng

| Thuật ngữ | Giải thích |
|-----------|------------|
| **Pivot** | Đổi hướng có cấu trúc để kiểm chứng giả thuyết căn bản mới |
| **Persevere** | Tiếp tục hướng hiện tại vì dữ liệu cho phép |
| **Zoom-in / zoom-out pivot** | Một tính năng thành cả sản phẩm / cả sản phẩm thành một tính năng |
| **Runway** | Số tháng công ty còn sống với tốc độ đốt tiền hiện tại: $\text{Runway}=\text{Cash}/\text{Net burn}$ |
| **Burn rate** | Tiền mặt tiêu hao mỗi tháng (gross burn) hoặc sau trừ doanh thu (net burn) |
| **Kill criteria / tripwire** | Điều kiện **đặt trước** mà nếu xảy ra thì phải dừng/đổi hướng |
| **Sunk cost** | Chi phí đã bỏ ra, không thu hồi được; **không nên** ảnh hưởng quyết định tương lai |
| **Escalation of commitment** | Xu hướng đổ thêm nguồn lực vào hướng đã đầu tư dù dữ liệu xấu đi |
| **Learning velocity** | Tốc độ học: số giả thuyết quan trọng được kiểm chứng mỗi đơn vị thời gian |
| **Dead zone ("sống dở chết dở")** | Có doanh thu nhỏ nhưng không tăng, đốt tiền chậm, không đủ để thành công cũng chưa đủ gấp để buộc phải đổi |
| **Cap table** | Bảng vốn cổ phần: ai sở hữu bao nhiêu (xem [`9/02-corporate-law.md`](../9-business-law-and-ethics/02-corporate-law.md)) |
| **Wind-down** | Quy trình đóng cửa có trật tự |

---

## II. Chi tiết từng thành phần

### 2.1. Mười loại pivot của Ries

#### 2.1.1. Danh mục và logic phân loại

**Tại sao có danh mục này?** Nếu chỉ nói "hãy pivot", người mới không biết *đổi cái gì*. Ries (2011) gom các kiểu đổi hướng quan sát được thành **10 loại**, mỗi loại ứng với **một giả thuyết khác nhau** bị bác bỏ. Danh mục có tác dụng như **menu chẩn đoán**: xác định *vế nào của giả thuyết sai* trước khi chọn pivot. (Các nguồn thứ cấp tra được đều thống nhất về tên 10 loại; diễn giải chi tiết "kiến trúc kinh doanh" và "công nghệ" cần đối chiếu sách gốc/bài của Ries trên Fast Company.)

| # | Loại pivot | Cái gì **đổi** | Cái gì **giữ** | Ví dụ thường dẫn (xem mục III để biết mức kiểm chứng) |
|---|-----------|----------------|----------------|-------------------------------------------------------|
| 1 | **Zoom-in** | Một tính năng trở thành **cả sản phẩm** | Khách, công nghệ cốt lõi | Burbn → Instagram (chỉ giữ ảnh) |
| 2 | **Zoom-out** | Cả sản phẩm trở thành **một tính năng** của sản phẩm lớn hơn | Khách, công nghệ | Nhiều sản phẩm đơn lẻ gộp thành nền tảng/gói lớn hơn |
| 3 | **Khách hàng (customer segment)** | Phân khúc khách mục tiêu | Giải pháp, công nghệ | Sản phẩm làm cho sinh viên chuyển sang bán cho doanh nghiệp |
| 4 | **Nhu cầu (customer need)** | Vấn đề giải quyết | Nhóm khách | Cùng nhóm khách, giải quyết nỗi đau quan trọng hơn mà ta phát hiện được |
| 5 | **Nền tảng (platform)** | Từ ứng dụng đơn lẻ sang **nền tảng**, hoặc ngược lại | Công nghệ, một phần khách | Snowdevil → Shopify (từ cửa hàng bán snowboard sang nền tảng cho nhiều cửa hàng) |
| 6 | **Kiến trúc kinh doanh (business architecture)** | Chuyển giữa **biên lợi nhuận cao - lượng thấp** và **biên thấp - lượng cao** | Giá trị cốt lõi | Từ bán giải pháp doanh nghiệp (ít khách, giá cao) sang sản phẩm đại trà (nhiều khách, giá thấp) hoặc ngược lại |
| 7 | **Thu giá trị (value capture)** | Cách kiếm tiền | Sản phẩm, khách | Từ miễn phí + quảng cáo sang thuê bao; từ bán một lần sang bán gói |
| 8 | **Động cơ tăng trưởng (engine of growth)** | Viral ↔ dính (sticky) ↔ trả tiền (paid) | Sản phẩm | Chuyển từ phụ thuộc quảng cáo trả tiền sang giữ chân/giới thiệu |
| 9 | **Kênh (channel)** | Cách đưa sản phẩm tới khách | Sản phẩm, khách | Từ bán trực tiếp sang qua đại lý, từ cửa hàng sang sàn TMĐT |
| 10 | **Công nghệ (technology)** | Giải pháp đạt cùng giá trị bằng công nghệ khác (rẻ/tốt hơn) | Khách, nhu cầu | Thay quy trình thủ công bằng phần mềm; chuyển sang nền tảng khác |

> **Lưu ý**: các loại **không loại trừ nhau**. Một lần pivot thực tế thường kết hợp (ví dụ Instagram vừa zoom-in vừa đổi cách nhìn nhu cầu khách). Danh mục là **công cụ tư duy**, không phải phân loại khoa học nghiêm ngặt.

**Chia nhóm theo "tầng" để dễ nhớ**:

```
TẦNG SẢN PHẨM      : 1 Zoom-in   2 Zoom-out   5 Nền tảng   10 Công nghệ
TẦNG KHÁCH/VẤN ĐỀ  : 3 Phân khúc khách   4 Nhu cầu khách
TẦNG MÔ HÌNH       : 6 Kiến trúc kinh doanh   7 Thu giá trị
TẦNG TĂNG TRƯỞNG   : 8 Động cơ tăng trưởng   9 Kênh
```

#### 2.1.2. Chọn loại pivot từ giả thuyết bị bác bỏ

**Nguyên tắc**: *đừng chọn loại pivot trước rồi tìm lý do*; hãy hỏi **vế nào của giả thuyết sai**, rồi chọn loại pivot tương ứng.

| Quan sát từ dữ liệu | Giả thuyết bị nghi sai | Loại pivot ứng viên | Kiểm chứng nhỏ nhất (ví dụ) |
|---------------------|------------------------|---------------------|-----------------------------|
| Người dùng chỉ dùng **một** tính năng, bỏ mọi tính năng khác | "Cần cả bộ tính năng" | Zoom-in | Chỉ giữ tính năng đó, xem retention |
| Khách thử nhưng **không** trả tiền; ai trả lại là nhóm khác | "Phân khúc X trả tiền" | Phân khúc khách | Phỏng vấn nhóm khác, bán thử |
| Khách dùng đều nhưng **không** thấy đáng mua | "Vấn đề này đau" | Nhu cầu | Hỏi "việc nào khiến anh/chị mất thời gian/tiền nhất?" |
| Retention tốt, nhưng CAC quá cao | "Kênh/động cơ tăng trưởng này sống được" | Kênh/động cơ tăng trưởng | Thử kênh khác (xem [`06`](./06-growth-hacking.md)) |
| Có người trả nhưng **biên lợi nhuận mỏng** | "Cách thu tiền/giá" | Thu giá trị | Thử gói thuê bao/giá khác |
| Chi phí giao hàng/vận hành ăn hết lợi nhuận | "Công nghệ/quy trình hiện tại" | Công nghệ | Thử quy trình tự động rẻ hơn |
| Nhiều ứng dụng nhỏ lẻ, khách muốn gộp | "Một tính năng riêng đủ" | Zoom-out/nền tảng | Gộp thử một bộ |

> **Quy tắc quan trọng**: mỗi lần pivot, **chỉ thay một giả thuyết căn bản** nếu có thể. Thay quá nhiều thứ cùng lúc thì không biết cái nào làm kết quả đổi (không học được). Ngoại lệ: khi runway quá ngắn, buộc phải thử "gói" nhiều thay đổi - hãy ghi rõ đó là rủi ro học tập.

### 2.2. Dấu hiệu cần pivot và dấu hiệu nên persevere

#### 2.2.1. Ba nhóm tín hiệu

**Tại sao cần "nhóm tín hiệu" thay vì một chỉ số?** Một chỉ số đơn lẻ dễ gây hiểu lầm (nhiễu, mùa vụ, một chiến dịch ngẫu nhiên). Nhìn **đồng thời** ba nhóm giúp quyết định vững hơn.

| Nhóm | Câu hỏi | Chỉ số ví dụ | Ngưỡng cảnh báo (ví dụ, tự đặt trước) |
|------|---------|-------------|----------------------------------------|
| **A. Chỉ số đình trệ** (*stagnation metrics*) | Chỉ số **hành động** (không phải hư danh) có đang di chuyển không? | Tỷ lệ chuyển đổi, retention theo cohort, doanh thu lặp lại, NPS nhóm khách trả tiền | Không tăng có ý nghĩa sau ≥ 3 cohort / ≥ 8-12 tuần dù đã thử biến thể khác bản chất |
| **B. Runway còn lại** | Còn bao nhiêu thời gian/tiền để học? | $\text{Runway}$, số thí nghiệm khả thi $k$ | Runway khả dụng < 6 tháng, hoặc $k < 3$ |
| **C. Tốc độ học** (*learning velocity*) | Ta có đang học nhanh không? | Số giả thuyết kiểm chứng/quý; tỷ lệ giả thuyết bị bác bỏ rõ ràng | < 1 giả thuyết quan trọng/tháng, hoặc nhiều thí nghiệm "không kết luận" |

**Chỉ số hư danh vs hành động** (nhắc lại từ Lean Startup): lượt tải, lượt xem, số người "thích" là *hư danh*; tỷ lệ khách quay lại, tỷ lệ trả tiền, biên lợi nhuận/đơn vị là *hành động* (xem [`01-lean-startup.md`](./01-lean-startup.md) mục 2.4).

**Dấu hiệu NÊN persevere (không vội pivot)**:
- Chỉ số tiến gần ngưỡng, **các cohort mới tốt hơn cohort cũ** (cải tiến thật);
- Nhóm khách đã trả tiền **nói tốt và giới thiệu** (dấu hiệu sớm của PMF - xem [`05`](./05-product-market-fit.md));
- Retention có **"phẳng"** (plateau) khác 0 thay vì giảm dần về 0 (xem mã 2.2.3);
- Chưa thử đủ biến thể *khác bản chất* (mới chỉ thử 1-2 cách);
- Mẫu quá nhỏ để kết luận (cần kiểm tra cỡ mẫu trước).

**Dấu hiệu NÊN cân nhắc pivot**:
- Chỉ số "kẹt" ở mức thấp qua nhiều vòng cải tiến **khác bản chất**;
- Khách thực sự dùng/trả tiền là **nhóm khác** với giả định ban đầu;
- Unit economics âm bền vững (LTV < CAC) và không giảm được sau ≥ 2 kênh/ cách thu tiền;
- Phản hồi định tính nhất quán: "hay đấy, nhưng tôi không cần/không mua";
- Đội mất động lực không phải vì mệt mà vì **không thấy bằng chứng đi lên**.

#### 2.2.2. Phân biệt "chưa đủ dữ liệu" với "dữ liệu đã đủ xấu"

Trước khi kết luận, kiểm tra ba câu hỏi: (1) **Cỡ mẫu đủ chưa?** (2) **Đã thử biến thể khác bản chất chưa?** (3) **Có yếu tố mùa vụ/ngoại lệ nào làm lệch không?** (ví dụ Tết, mùa mưa, đợt khuyến mãi đối thủ). Nếu cả ba đều ổn mà chỉ số vẫn đình trệ, mới nên coi đó là tín hiệu pivot.

#### 2.2.3. Mã Python (đã chạy) - kiểm định xu hướng chuyển đổi và khoảng tin cậy

**Bài toán**: một cửa hàng online có tỷ lệ chuyển đổi mục tiêu **5%** (ngưỡng đặt trước). Sau 12 tuần (900 lượt truy cập/tuần), ta hỏi: *chỉ số có đang đi lên không, và 4 tuần gần nhất có đạt 5% không?*

```python
import numpy as np
from scipy import stats
# Du lieu gia lap, seed 7 (gia dinh minh hoa): chuyen doi that gan nhu phang quanh 3,1-3,3%
rng = np.random.default_rng(7)
weeks = np.arange(1, 13)
visits = np.full(12, 900)
true_p = 0.031 + 0.0002 * (weeks - 1)
conv = rng.binomial(visits, true_p)
rate = conv / visits
res = stats.linregress(weeks, rate)
tau, p_tau = stats.kendalltau(weeks, rate)
print("rate tuan (%):", np.round(rate * 100, 2))
print(f"slope={res.slope*100:.3f} diem%/tuan, p={res.pvalue:.3f}, tau={tau:.2f}, p_tau={p_tau:.3f}")
ci = res.slope + np.array([-1, 1]) * stats.t.ppf(0.975, 10) * res.stderr
print("CI95 slope (diem%/tuan):", np.round(ci * 100, 3))
tw_hi = weeks.mean() + (0.05 - rate.mean()) / ci[1]  # duong can tren di qua trong tam du lieu
print("tuan cham 5% neu slope = can tren CI:", round(tw_hi, 1))
def wilson(x, n, z=1.96):
    p = x / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h
x, n = conv[-4:].sum(), visits[-4:].sum()
print("4 tuan cuoi:", x, n, round(x / n * 100, 2), np.round(np.array(wilson(x, n)) * 100, 2))
```

**Kết quả đã chạy (seed 7)**:

| Chỉ số | Giá trị | Diễn giải |
|--------|---------|-----------|
| Tỷ lệ chuyển đổi 12 tuần (%) | 3,22; 3,89; 3,56; 2,67; 2,89; 3,89; 1,78; 3,78; 3,78; 3,22; 3,00; 3,00 | Dao động quanh 3,2%, không có xu hướng rõ |
| Độ dốc hồi quy | $-0{,}023$ điểm %/tuần, $p=0{,}674$ | Không khác 0 có ý nghĩa |
| Kendall $\tau$ | $-0{,}16$, $p=0{,}489$ | Không có thứ hạng tăng đơn điệu |
| CI 95% của độ dốc | $[-0{,}143;\ +0{,}097]$ điểm %/tuần | Bao gồm cả 0 lẫn mức "tăng khá" |
| 4 tuần cuối | 117/3.600 = **3,25%**, Wilson 95% = **[2,72%; 3,88%]** | **Cả khoảng tin cậy nằm dưới ngưỡng 5%** |
| Nếu độ dốc ở **cận trên** CI | Chạm 5% ở tuần thứ ~24,9 (tính từ tuần 1) | Ngay cả kịch bản lạc quan nhất cũng còn ~13 tuần nữa |

**Cách đọc cho người mới**:
1. **Wilson CI** (khoảng tin cậy cho tỷ lệ, tốt hơn công thức "chuẩn" khi tỷ lệ nhỏ) cho thấy 4 tuần cuối **chắc chắn dưới 5%** - đây là bằng chứng mạnh nhất vì nó trả lời trực tiếp câu hỏi "đã đạt ngưỡng chưa".
2. **Xu hướng** không cho thấy cải thiện; CI rộng vì chỉ có 12 điểm. Đừng đọc "p = 0,67" thành "chắc chắn phẳng" - chỉ là *không có bằng chứng tăng*.
3. **Kết luận quyết định**: tiêu chí đặt trước ("4 tuần liên tiếp ≥ 5%") **không đạt**, xu hướng không tăng ⇒ vào **cuộc họp pivot** với dữ liệu nghiêng về "đổi/đổi biến thể bản chất", **không** nghiêng về "tiếp tục như cũ". (Có thể cho thêm vài tuần *nếu* ta có thay đổi bản chất mới để thử; xem 2.3.)

> **Lưu ý thống kê**: Kendall $\tau$ không giả định tuyến tính; hồi quy tuyến tính giả định phần dư độc lập - dữ liệu theo tuần thực tế có thể có tự tương quan. Đây là công cụ hỗ trợ, không phải phán quyết.

#### 2.2.4. Kiểm tra bằng retention: "phẳng" hay "rơi về 0"?

**Tại sao retention quan trọng hơn chuyển đổi khi đánh giá pivot?** Chuyển đổi đo "khách có thử không"; retention đo "khách có **giữ lại** không". Một sản phẩm có retention rơi dần về 0 là *xô thủng*: đổ thêm khách mới chỉ làm đầy rồi rò hết. Retention **phẳng ở mức > 0** (plateau) là dấu hiệu có một nhóm khách thực sự dùng - nền của PMF (xem [`05`](./05-product-market-fit.md)).

**Mô hình**: $r(t) = L + (1-L)e^{-kt}$, trong đó $L$ là mức "phẳng" dài hạn, $k$ tốc độ rơi ban đầu.

```python
import numpy as np
from scipy import stats, optimize
# Du lieu gia lap, seed 11 (gia dinh minh hoa): cohort A = truoc pivot, cohort B = sau pivot
rng = np.random.default_rng(11)
months = np.arange(0, 7)
def sim(n, base, plateau):
    p = plateau + (1 - plateau) * np.exp(-base * months)
    return rng.binomial(n, p)
n = 400
a = sim(n, 0.9, 0.05)
b = sim(n, 0.9, 0.22)
f = lambda t, L, k: L + (1 - L) * np.exp(-k * t)
for name, c in (("A_truoc_pivot", a), ("B_sau_pivot", b)):
    r = c / n
    popt, pcov = optimize.curve_fit(f, months, r, p0=[0.1, 0.5], bounds=([0, 0], [1, 5]))
    se = np.sqrt(np.diag(pcov))
    print(name, np.round(r * 100, 1), f"L={popt[0]*100:.1f}% (SE {se[0]*100:.1f})")
x = np.array([a[-1], b[-1]])
z = (x[1]/n - x[0]/n) / np.sqrt((x/n*(1-x/n)).sum()/n)
print("M6:", x, "z=", round(z, 2), "p=", round(2 * (1 - stats.norm.cdf(abs(z))), 5))
post = stats.beta(1 + x[1], 1 + n - x[1])
print("P(M6_B > 0.15) =", round(1 - post.cdf(0.15), 4))
```

**Kết quả đã chạy (seed 11)**:

| Cohort | Retention tháng 0→6 (%) | $L$ ước lượng | Diễn giải |
|--------|-------------------------|---------------|-----------|
| A (trước pivot) | 100; 44,5; 20,5; 9,8; 8,8; 7,0; 6,0 | **5,4%** (SE 0,7) | Rơi gần về 0: "xô thủng" |
| B (sau pivot) | 100; 52,2; 36,8; 27,5; 22,5; 26,0; 24,5 | **23,7%** (SE 1,1) | Phẳng ở khoảng 1/4: có "nhóm lõi" |
| So sánh M6 | 24/400 so với 98/400 | $z=7{,}53$, $p<0{,}001$ | Khác biệt rất lớn, không phải nhiễu |
| Bayes (Beta(1,1)) | $P(M6_B>15\%)\approx 1{,}000$ | | Gần như chắc chắn trên 15% |

**Diễn giải**: pivot **có hiệu quả đo được** ở cohort B (retention tháng 6 từ 6% lên 24,5%). *Nhưng* đây là so sánh giữa **hai cohort khác thời điểm** (không ngẫu nhiên): có thể khách đến sau khác khách đến trước (thiên lệch chọn lọc). Muốn mạnh hơn: chạy song song hai phiên bản nếu số khách đủ lớn (xem [`08-ab-testing.md`](../10-data-analytics-and-business-intelligence/08-ab-testing.md)). Quy tắc thực dụng: **ngưỡng L** (ví dụ "≥ 15% tại tháng 6") phải **đặt trước** thay vì chọn sau khi thấy dữ liệu.

### 2.3. Runway và "đủ thời gian cho bao nhiêu thí nghiệm?"

#### 2.3.1. Tại sao phải đổi cách nghĩ từ "tiền" sang "số lần thử"?

**Vấn đề**: nhiều founder chỉ nhìn "còn bao nhiêu tháng". Nhưng startup tồn tại để **học**; điều quan trọng là *còn đủ cho bao nhiêu chu kỳ học có ý nghĩa*. Nếu mỗi chu kỳ mất 4 tuần và runway chỉ đủ 3 chu kỳ, xác suất tìm ra hướng đúng rất thấp; cần chọn: **cắt chi phí để kéo dài runway**, **tăng tốc chu kỳ**, **gọi vốn**, hoặc **dừng có trách nhiệm**.

**Công thức**:

$$\text{Net burn} = \text{Chi phí hàng tháng} - \text{Doanh thu thu được hàng tháng}$$

$$\text{Runway} = \frac{\text{Cash}}{\text{Net burn}}$$

$$k = \left\lfloor \frac{(\text{Runway} - R_{\text{dự phòng}})\times 4{,}345}{\text{Chu kỳ (tuần)}} \right\rfloor$$

Trong đó $R_{\text{dự phòng}}$ là số tháng **dự phòng đóng cửa có trách nhiệm** (lương, thuế, nhà cung cấp, thuê mặt bằng còn nợ...). **Tại sao phải trừ dự phòng?** Vì nếu dùng sạch tiền cho thí nghiệm rồi thất bại, ta không còn khả năng **dừng đàng hoàng** - hậu quả pháp lý và uy tín (xem 2.9).

**Xác suất có ít nhất một thành công** trong $k$ thí nghiệm độc lập, mỗi thí nghiệm xác suất $p$:

$$P(\ge 1) = 1-(1-p)^k \qquad k_{80\%} = \left\lceil \frac{\ln(1-0{,}8)}{\ln(1-p)} \right\rceil$$

> **Giả định mạnh**: các thí nghiệm **độc lập** và $p$ không đổi - trên thực tế mỗi thí nghiệm sau thường học được từ thí nghiệm trước nên $p$ có thể **tăng**; nhưng cũng có thể giảm khi hết hướng tốt. $p$ do founder **ước lượng chủ quan** (ví dụ 10-25%): kết quả mang tính **minh họa tư duy**, không phải dự báo.

#### 2.3.2. Mã Python (đã chạy) - runway, $k$ và chi phí chuyển đổi

**Số liệu giả định minh họa** (triệu VND): tiền mặt 480; chi phí 108/tháng; doanh thu 38/tháng; dự phòng đóng cửa 3 tháng burn; chu kỳ 4 tuần; giai đoạn chuyển đổi 1,5 tháng với doanh thu giảm 40% và chi phí tăng 20 triệu.

```python
import numpy as np
cash, revenue, costs = 480.0, 38.0, 108.0     # trieu VND (gia dinh minh hoa)
burn = costs - revenue
runway = cash / burn
reserve_months, cycle_weeks = 3.0, 4
usable = runway - reserve_months
k = int(np.floor(usable * 4.345 / cycle_weeks))
print(f"burn={burn:.0f}tr/thang, runway={runway:.2f} thang, usable={usable:.2f}, k={k}")
for p in (0.10, 0.15, 0.25):
    pk = 1 - (1 - p) ** k
    kneed = int(np.ceil(np.log(1 - 0.8) / np.log(1 - p)))
    print(f"p={p:.2f}: P(>=1 trong k={k}) = {pk:.3f}; so thi nghiem de dat 80% = {kneed}")
trans_months, extra_cost, rev_drop = 1.5, 20.0, 0.4
burn_trans = (costs + extra_cost) - revenue * (1 - rev_drop)
cash_after = cash - burn_trans * trans_months
print(f"burn qua do={burn_trans:.1f}, cash sau qua do={cash_after:.1f}, runway moi={cash_after/burn:.2f}")
for newrev in (38, 60, 90, 108):
    b = costs - newrev
    print(newrev, "burn", b, "runway", round(cash_after / b, 2) if b > 0 else "hoa von")
```

**Kết quả đã chạy**:

| Đại lượng | Giá trị |
|-----------|---------|
| Net burn | 108 − 38 = **70** triệu/tháng |
| Runway | 480 / 70 = **6,86 tháng** |
| Runway khả dụng (trừ 3 tháng dự phòng) | **3,86 tháng** |
| Số thí nghiệm khả thi $k$ | $\lfloor 3{,}86\times4{,}345/4\rfloor =$ **4** |
| $P(\ge1)$ với $p=10\%$ / $15\%$ / $25\%$ | **34,4%** / **47,8%** / **68,4%** |
| Số thí nghiệm để đạt 80% | **16** / **10** / **6** |
| Burn trong giai đoạn chuyển đổi | 128 − 22,8 = **105,2** triệu/tháng |
| Tiền sau 1,5 tháng chuyển đổi | 480 − 105,2×1,5 = **322,2** triệu |
| Runway mới nếu doanh thu chưa tăng | 322,2/70 = **4,60 tháng** |
| Runway nếu doanh thu mới = 60 / 90 / 108 | **6,71** / **17,9** tháng / **hòa vốn** |

**Diễn giải kinh doanh**:
- Với $k=4$ và $p\approx15\%$, xác suất tìm ra hướng đúng chỉ **khoảng một nửa**; muốn 80% cần ~10 thí nghiệm, tức **gần gấp 2,5 lần** thời gian hiện có. Bốn lựa chọn: (1) **cắt burn** (giảm 70 → 50 triệu/tháng kéo runway lên 9,6 tháng); (2) **rút ngắn chu kỳ** (2 tuần/thí nghiệm gấp đôi $k$); (3) **gọi thêm vốn** (xem [`08-startup-funding.md`](./08-startup-funding.md)); (4) **dừng sớm có trách nhiệm** nếu không làm được gì trong ba việc trên.
- **Chi phí của pivot** (1,5 tháng "đào hố") làm giảm runway từ 6,86 xuống còn 4,60 tháng *nếu doanh thu mới chưa kịp lên*. Điều này nhấn mạnh: **pivot không miễn phí** - phải trừ vào ngân sách học.

### 2.4. Cuộc họp pivot-hay-persevere với tiêu chí đặt trước

#### 2.4.1. Tại sao phải "đặt trước"?

**Vấn đề**: nếu tiêu chí quyết định được viết **sau khi** thấy dữ liệu, bộ não con người sẽ tìm cách chọn tiêu chí để dữ liệu "trông ổn" (thiên lệch xác nhận - *confirmation bias*; nhà đầu tư và founder đều dính). Cam kết trước ("đến ngày X, nếu chỉ số Y < Z thì dừng/đổi") giúp **tách quyết định lý trí khỏi cảm xúc lúc đó**. Cơ chế giống "cài giờ báo thức trước khi ngủ".

**Ries gợi ý** (diễn đạt lại): một **nhịp họp định kỳ** (nhiều đội chọn 4-8 tuần) với đội sản phẩm và các bên liên quan để trả lời: thí nghiệm đã chạy cho biết gì, chỉ số đã di chuyển thế nào, và ta nên tiếp tục, đổi hướng hay dừng.

#### 2.4.2. Mẫu "Hồ sơ tiêu chí" (viết ở đầu chu kỳ, ký tên)

| Trường | Ví dụ điền (giả định minh họa) |
|--------|--------------------------------|
| Giả thuyết cần kiểm chứng | "Dân văn phòng quanh khu A sẽ mua cà phê làm việc ≥ 3 lần/tuần" |
| Chỉ số hành động chính | Số khách trả tiền lặp lại ≥ 3 lần/tuần |
| **Ngưỡng thành công** | ≥ 35 khách/ngày sau 8 tuần |
| **Ngưỡng dừng/đổi (kill)** | < 20 khách/ngày sau 8 tuần **hoặc** retention tuần 4 < 25% |
| Ngưỡng "tiếp tục có điều kiện" | 20-35 khách/ngày: được thêm tối đa 4 tuần với **một thay đổi bản chất** đã định rõ |
| Hạn quyết định | Ngày cụ thể |
| Ngân sách tối đa cho chu kỳ | Số tiền và **dự phòng đóng cửa** |
| Ai quyết định | Người, vai trò; có ai bên ngoài đội tham dự không |
| Dữ liệu nguồn và người kiểm tra | Hệ thống POS/Sheets, người xác nhận số |

#### 2.4.3. Chương trình họp (60-90 phút)

```
1. Nhắc lại giả thuyết & tiêu chí đã ký (5')            <- KHÔNG sửa lại tiêu chí tại cuộc họp
2. Trình dữ liệu thô -> chỉ số, khoảng tin cậy (15')    <- chỉ số hành động, cohort, không chỉ trung bình
3. Điều đã học: giả thuyết nào đúng/sai? (15')
4. "Bên ngoài" cho ý kiến: cố vấn/nhà đầu tư/khách (10')
5. Pre-mortem: giả sử 6 tháng nữa thất bại, vì sao? (10')
6. Ba lựa chọn: persevere / pivot (loại nào) / shutdown (10')
7. Quyết định, tiêu chí mới, hạn mới, người chịu trách nhiệm (10')
8. Ghi biên bản & thông báo cho đội (5')
```

**Kỹ thuật chống thiên lệch**:

| Kỹ thuật | Cách làm | Lý do |
|----------|----------|-------|
| **Pre-mortem** (Gary Klein, 2007; cần đối chiếu) | Tưởng tượng dự án đã thất bại, viết lý do | Làm người nhút nhát dám nêu rủi ro |
| **Người phản biện được chỉ định** (*devil's advocate*) | Một người có nhiệm vụ biện luận cho phương án ngược | Giảm đồng thuận giả |
| **Câu hỏi "người mới"** (kiểu Andy Grove; cần đối chiếu) | "Nếu hôm nay ta bị thay bằng người mới, họ có tiếp tục hướng này không?" | Cắt sunk cost và cái tôi |
| **Tách "đánh giá dữ liệu" và "quyết định"** | Một người độc lập chuẩn bị bản số liệu | Giảm thao túng chỉ số |
| **Ghi chú trước, bỏ phiếu kín** | Mỗi người viết quyết định trước khi thảo luận | Tránh người nói to làm lệch |

> **Cảnh báo**: nếu cuộc họp **luôn luôn** kết luận "persevere", hãy nghi ngờ quy trình. Nếu **luôn** "pivot", hãy nghi ngờ chu kỳ quá ngắn hoặc tiêu chí quá cao. Quy trình tốt có **cả ba kết quả** trong dài hạn.

### 2.5. Chi phí cảm xúc, chi phí chìm và cam kết leo thang

#### 2.5.1. Tại sao đây là phần khó nhất của pivot?

Phần kỹ thuật (đo chỉ số, tính runway) tương đối dễ. Phần khó là **con người**: founder đã bỏ nhiều năm, tiền tiết kiệm, quan hệ gia đình, danh tiếng trước đội và nhà đầu tư vào một hướng. Ba cơ chế tâm lý cộng hưởng:

| Cơ chế | Nguồn gốc | Nội dung | Biểu hiện trong startup/SME |
|--------|-----------|----------|------------------------------|
| **Chi phí chìm** (*sunk cost fallacy*) | Arkes và Blumer (1985) | Tiếp tục vì "đã bỏ quá nhiều rồi", dù chi phí đó không thu hồi được và không nên ảnh hưởng quyết định tương lai | "Đã đầu tư 800 triệu fit-out, không thể đổi mô hình" |
| **Cam kết leo thang** (*escalation of commitment*) | Staw (1976) | Khi kết quả xấu, người ra quyết định ban đầu có xu hướng **đổ thêm** nguồn lực để biện minh cho quyết định cũ | Rót thêm vốn gia đình, vay thêm "chỉ lần này nữa" |
| **Ác cảm mất mát** (*loss aversion*) | Kahneman và Tversky (1979) | Mất mát đau hơn lợi ích tương đương nên ta tránh "chốt lỗ" | Giữ mặt bằng, giữ nhân viên, giữ thương hiệu dù lỗ nặng |
| **Gắn bó bản sắc** (*identity*) | Nhiều nghiên cứu hành vi | "Tôi là người làm X"; bỏ X = bỏ một phần bản thân | Founder khó nói "ý tưởng của tôi sai" |

(Số năm và tên nghiên cứu theo trí nhớ/nguồn thứ cấp; cần đối chiếu bản gốc khi trích dẫn học thuật.)

**Ví dụ định lượng giúp "thấy" chi phí chìm**: Một chủ quán đã chi 800 triệu fit-out. Quán lỗ 20 triệu/tháng. Hai phương án: (A) giữ nguyên, kỳ vọng hòa vốn sau 12 tháng; (B) pivot tốn 85 triệu, kỳ vọng lãi 15 triệu/tháng sau 3 tháng. **800 triệu không có mặt trong phép tính so sánh A và B**, vì đã chi dù chọn A hay B. Chỉ **dòng tiền tương lai** của mỗi phương án mới đáng so sánh (xem NPV ở [`3-financial-management/01-time-value-of-money.md`](../3-financial-management/01-time-value-of-money.md) và [`02-capital-budgeting.md`](../3-financial-management/02-capital-budgeting.md)).

#### 2.5.2. Chi phí cảm xúc: gì xảy ra với con người?

| Đối tượng | Cảm xúc/rủi ro thường gặp | Điều có thể làm |
|-----------|--------------------------|-----------------|
| **Founder** | Xấu hổ, tự trách, kiệt sức, sợ mất uy tín với gia đình/nhà đầu tư | Nói chuyện với người đã trải qua; tách "ý tưởng sai" khỏi "tôi sai"; ngủ đủ trước họp quyết định |
| **Đồng sáng lập** | Bất đồng về hướng đi → rạn nứt; có người muốn rút | Thỏa thuận cổ đông có điều khoản vesting/thoát (xem 2.7) |
| **Đội ngũ** | Mất niềm tin, sợ mất việc, tin đồn | Thông báo sớm, minh bạch, nêu rõ **ai ở lại, vai trò mới**, tiêu chí mới |
| **Nhà đầu tư** | Lo vốn mất, ngại "đổi chuyện" | Trình bày **bằng dữ liệu**, nêu rõ chi phí và kịch bản (xem 2.7, 2.8) |
| **Khách hàng cũ** | Cảm giác bị bỏ rơi nếu pivot bỏ nhóm của họ | Thông báo, chuyển tiếp/hoàn tiền nếu đã trả trước |

#### 2.5.3. Cách giảm leo thang cam kết (đã được ghi nhận trong nghiên cứu hành vi, nhưng hiệu quả tùy bối cảnh)

1. **Tách người ra quyết định tiếp tục khỏi người đã khởi xướng** (người độc lập/cố vấn tham gia quyết định).
2. **Đặt giới hạn vốn theo giai đoạn** (*staged commitment*): chỉ cấp vốn cho chu kỳ tiếp theo khi đạt mốc của chu kỳ trước.
3. **Tripwire**: điều kiện tự động kích hoạt họp quyết định (ví dụ "runway khả dụng < 3 tháng" hoặc "2 chu kỳ liên tiếp không đạt ngưỡng").
4. **Ghi lại giả thuyết và tiêu chí từ đầu** (2.4.2) để sau này không thể "viết lại lịch sử".
5. **Đo "chi phí cơ hội của đội"**: mỗi tháng đội làm hướng cũ là một tháng không làm hướng tốt hơn.

### 2.6. Pivot hay "bỏ hẳn cái đã có tín hiệu tốt"?

Một lỗi kinh điển: **pivot khi sản phẩm đã có dấu hiệu PMF** chỉ vì ... chán, hoặc bị "ý tưởng mới sáng chói" cám dỗ. Bảng sau giúp phân biệt:

| Câu hỏi | Nếu "có" thì |
|---------|--------------|
| Có nhóm khách **trả tiền, quay lại, giới thiệu** không? | Cẩn thận: có thể đang có PMF cục bộ (xem [`05-product-market-fit.md`](./05-product-market-fit.md)) - cân nhắc **zoom-in** vào nhóm đó thay vì bỏ hết |
| Retention có "phẳng" ở mức > 0? | Có nền để xây; pivot nên **giữ nhóm lõi** |
| Pivot dự kiến phải **bỏ toàn bộ** khách hiện tại? | Đó có thể là *bắt đầu lại*; cần lý do chắc chắn hơn |
| Lý do pivot là **dữ liệu** hay **cảm giác chán/FOMO**? | Cảm giác chán không phải bằng chứng |

> **Quy tắc thực dụng**: nếu một nhóm nhỏ khách *yêu* sản phẩm còn đa số *thờ ơ*, đừng vội kết luận "thất bại"; hãy xem có thể **pivot sang nhóm nhỏ đó** (customer segment/zoom-in) - nhiều câu chuyện nổi tiếng thuộc dạng này (xem mục III).

### 2.7. Hậu quả pháp lý và tổ chức của một lần pivot

> **Lưu ý**: phần này nêu **nguyên tắc để biết cần hỏi gì**, **không phải tư vấn pháp lý**. Mọi điều khoản, tỷ lệ, thủ tục cần đối chiếu **văn bản hiện hành** và hỏi luật sư. Nhiều luật có thay đổi 2025-2027 (xem bản đồ văn bản ở [`9/02-corporate-law.md`](../9-business-law-and-ethics/02-corporate-law.md) mục 1.2).

#### 2.7.1. Bản đồ các bên chịu tác động

| Bên | Pivot có thể tác động | Câu hỏi cần trả lời | Liên kết |
|-----|----------------------|---------------------|----------|
| **Nhà đầu tư / cổ đông** | Thay đổi mục tiêu kinh doanh, kế hoạch dùng vốn, có thể cần vốn mới (pha loãng) | Thỏa thuận đầu tư/cổ đông có điều khoản **cần chấp thuận** của nhà đầu tư khi đổi hướng kinh doanh, ngành nghề, sử dụng vốn? | [`9/02` mục 2.13](../9-business-law-and-ethics/02-corporate-law.md); [`08-startup-funding.md`](./08-startup-funding.md) |
| **Điều lệ và đăng ký kinh doanh** | Thay đổi ngành, nghề; ngành nghề kinh doanh **có điều kiện** cần giấy phép | Ngành mới có cần giấy phép/điều kiện? Phải đăng ký/thông báo thay đổi nội dung nào? Cơ quan nào? | [`9/02` mục 2.8 và 2.11](../9-business-law-and-ethics/02-corporate-law.md) |
| **Cơ quan quản trị nội bộ** (HĐTV/HĐQT/ĐHĐCĐ) | Quyết định chiến lược lớn thường cần nghị quyết theo tỷ lệ thông qua | Ai có quyền quyết định? Tỷ lệ bao nhiêu? | [`9/02` mục 2.11](../9-business-law-and-ethics/02-corporate-law.md) |
| **Cap table** | Vốn mới → pha loãng; có thể có điều khoản chống pha loãng/ưu tiên thanh lý | Founder còn bao nhiêu %? Có ESOP? (xem 2.8.3) | [`9/02` mục 2.12-2.14](../9-business-law-and-ethics/02-corporate-law.md) |
| **Đội ngũ và nhân sự** | Đổi vai trò, địa điểm, lương; có thể cắt giảm | Thay đổi **điều kiện hợp đồng lao động** phải theo thủ tục nào? Chấm dứt do thay đổi cơ cấu/công nghệ có nghĩa vụ gì (thông báo, trợ cấp)? | `7-human-resource-management/05-labor-relations.md` (liên kết trong [`9/04-employment-law.md`](../9-business-law-and-ethics/04-employment-law.md)) |
| **Khách hàng đã ký/đã trả trước** | Ngừng/đổi sản phẩm | Hợp đồng có điều khoản chấm dứt, hoàn tiền, bảo hành? Thẻ trả trước/gói thuê bao còn hiệu lực? | [`9/01-contract-law.md`](../9-business-law-and-ethics/01-contract-law.md) |
| **Nhà cung cấp, chủ nhà, đối tác** | Hợp đồng thuê, cam kết mua tối thiểu, độc quyền | Điều khoản **phạt vi phạm/chấm dứt sớm**? Cam kết số lượng tối thiểu? | [`9/01-contract-law.md`](../9-business-law-and-ethics/01-contract-law.md) |
| **Sở hữu trí tuệ** | Thương hiệu, tên miền, mã nguồn, tài sản sáng tạo chuyển sang hướng mới | Ai sở hữu? Nhãn hiệu có đăng ký đúng nhóm hàng hóa/dịch vụ mới không? | [`9/03-intellectual-property.md`](../9-business-law-and-ethics/03-intellectual-property.md) |
| **Dữ liệu khách hàng** | Dùng dữ liệu đã thu cho **mục đích mới** | Mục đích mới có phù hợp mục đích đã thông báo/đồng ý không? Cần đồng ý lại không? | [`9/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md) (Luật 91/2025/QH15 và NĐ 356/2025/NĐ-CP: **cần đối chiếu**) |
| **Thuế, kế toán** | Tài sản cố định, hàng tồn, hóa đơn, ưu đãi thuế gắn với ngành cũ | Xử lý tài sản/hàng tồn thế nào? Ưu đãi có còn không? | [`9/06-tax-law.md`](../9-business-law-and-ethics/06-tax-law.md) |
| **Hỗ trợ/ưu đãi cho DNNVV, khởi nghiệp sáng tạo** | Điều kiện hưởng ưu đãi có thể gắn với lĩnh vực/quy mô | Đổi hướng có làm mất điều kiện ưu đãi? | Luật Hỗ trợ DNNVV và văn bản hướng dẫn (hiện hành: cần đối chiếu; xem [`9/02` mục 2.14](../9-business-law-and-ethics/02-corporate-law.md)) |

#### 2.7.2. Điểm đặc biệt với **nhà đầu tư**

**Tại sao nhà đầu tư quan tâm?** Họ đầu tư vào **một giả thuyết cụ thể** (một thị trường, một đội, một mô hình). Pivot lớn làm thay đổi nền tảng định giá của họ. Do đó thỏa thuận đầu tư thường có:

| Điều khoản thường gặp (tên theo thông lệ quốc tế) | Ý nghĩa | Hệ quả với pivot |
|---------------------------------------------------|---------|-------------------|
| **Protective provisions / reserved matters** | Danh sách quyết định cần nhà đầu tư đồng ý | Đổi ngành, bán tài sản lớn, thay đổi mục tiêu hoạt động có thể thuộc danh sách |
| **Use of proceeds** | Vốn được dùng cho mục đích nêu trong thỏa thuận | Pivot nếu thay đổi cách dùng vốn cần chấp thuận |
| **Thông tin định kỳ / information rights** | Báo cáo cho nhà đầu tư | Phải thông báo thay đổi lớn đúng hạn |
| **Chống pha loãng (anti-dilution)** | Bảo vệ giá khi vòng sau thấp hơn (down round) | Nếu pivot dẫn đến vòng giá thấp hơn, điều khoản này làm founder bị pha loãng thêm |
| **Vesting của founder** | Cổ phần được "chín" theo thời gian | Founder rời đi sau pivot có thể mất phần chưa vest |
| **Thanh lý ưu tiên (liquidation preference)** | Nhà đầu tư ưu tiên nhận lại vốn trước khi chia cho cổ đông phổ thông | Quyết định *đóng cửa* hoặc *bán* ảnh hưởng phần chia |

**Giới hạn pháp lý tại Việt Nam**: các công cụ nước ngoài như **SAFE** và **convertible note** *không* được quy định nguyên dạng trong Luật Doanh nghiệp VN; nhiều giao dịch thực tế phải dựa vào **thỏa thuận dân sự/hợp đồng đầu tư**, **cấu trúc công ty nước ngoài (Singapore, Delaware...)** hoặc **chuyển nhượng/ phát hành cổ phần** theo luật. Chi tiết và rủi ro: [`08-startup-funding.md`](./08-startup-funding.md) và [`9/02-corporate-law.md`](../9-business-law-and-ethics/02-corporate-law.md); **cần đối chiếu văn bản hiện hành** (Luật DN 59/2020/QH14 và 76/2025/QH15, Luật Đầu tư 143/2025/QH15, các nghị định hướng dẫn).

#### 2.7.3. Đội ngũ: thông báo thế nào cho công bằng và đúng luật?

| Tình huống | Nguyên tắc tốt | Cần đối chiếu |
|-----------|----------------|---------------|
| Giữ nguyên người, đổi nhiệm vụ | Thông báo sớm, giải thích lý do bằng dữ liệu, cập nhật mô tả công việc | Thay đổi nội dung hợp đồng lao động phải thỏa thuận/ thông báo theo luật |
| Thu hẹp, cắt giảm vị trí | Có kế hoạch minh bạch, ưu tiên chuyển vị trí khác trước, hỗ trợ tìm việc | Thủ tục chấm dứt hợp đồng do thay đổi cơ cấu/công nghệ hoặc lý do kinh tế: thời hạn báo trước, trợ cấp, thương lượng với đại diện người lao động |
| Founder/đồng sáng lập rời | Thỏa thuận thoát rõ (cổ phần, bảo mật, không cạnh tranh trong phạm vi hợp pháp) | Điều khoản không cạnh tranh có giới hạn theo luật; thỏa thuận cổ đông |

> **Nguyên tắc đạo đức**: nói thật với đội. Đội đoán được khi công ty gặp khó; che giấu làm mất lòng tin lâu hơn là thông báo trung thực. Xem thêm [`9/08-business-ethics.md`](../9-business-law-and-ethics/08-business-ethics.md).

### 2.8. Quy trình ra quyết định pivot bằng dữ liệu

#### 2.8.1. Bảy bước

```
 1. XÁC ĐỊNH giả thuyết đã đặt & tiêu chí ĐÃ KÝ  ──┐
 2. THU DỮ LIỆU: chỉ số hành động, cohort, cỡ mẫu    │
 3. KIỂM ĐỊNH: so với ngưỡng (CI), xu hướng, retention│  Vòng lặp
 4. CHẨN ĐOÁN: vế nào của giả thuyết sai?             │  dữ liệu
    (map sang 10 loại pivot - 2.1.2)                  │
 5. TÍNH runway, k thí nghiệm, chi phí pivot  ───────┘
 6. HỌP QUYẾT ĐỊNH: persevere / pivot / shutdown (2.4)
 7. THỰC THI: truyền thông, pháp lý, tiêu chí mới, hạn mới (2.7)
        │
        └──> Chu kỳ BML mới (xem 01-lean-startup.md)
```

#### 2.8.2. Bảng ngưỡng ví dụ (tự điều chỉnh theo ngành; đặt trước)

| Chỉ số | Persevere | Cân nhắc pivot | Dừng/pivot |
|--------|-----------|----------------|------------|
| Chuyển đổi (so với ngưỡng 5%) | CI dưới chạm hoặc vượt 5% | CI trên ≥ 5% nhưng điểm giữa < 5% | CI trên < 5% **ở ≥ 4 tuần** và xu hướng không tăng |
| Retention (tháng 6) | ≥ 15% và phẳng | 8-15% | < 8% và rơi về 0 |
| LTV/CAC (xem [`2/03`](../2-marketing-management/03-customer-life-time-value.md)) | ≥ 3 | 1-3 và có đường cải thiện | < 1 sau ≥ 2 kênh |
| Runway khả dụng (trừ dự phòng) | ≥ 9 tháng | 4-9 tháng | < 4 tháng và $k<3$ |
| Tốc độ học | ≥ 1 giả thuyết quan trọng/tháng | 1 giả thuyết/ 2 tháng | Không có giả thuyết mới |

(Ngưỡng chỉ để minh họa cách đặt; **không phải chuẩn ngành**.)

#### 2.8.3. Pivot thường đi kèm vốn mới: pha loãng cổ phần

**Tại sao phải tính?** Khi pivot cần thêm tiền, founder thường chấp nhận vốn từ nhà đầu tư mới; đồng thời có thể phát hành thêm cho ESOP (quyền chọn cổ phiếu nhân viên). Mỗi lần như vậy, tỷ lệ sở hữu của founder **giảm** (pha loãng). Phép tính cần có trước khi họp với nhà đầu tư.

$$\text{Tỷ lệ nhà đầu tư mới} = \frac{\text{Vốn rót}}{\text{Pre-money} + \text{Vốn rót}} = \frac{I}{V_{\text{pre}}+I}$$

```python
# Pha loang sau vong pivot (gia dinh minh hoa, ty VND)
pre, raise_amt = 8.0, 2.0
post = pre + raise_amt
new_investor = raise_amt / post
print("post-money:", post, "ty; nha dau tu moi:", round(new_investor * 100, 1), "%")
founder_after_round = 1 - new_investor
esop = 0.10    # ESOP 10% tren co phan sau vong
print("founder sau vong:", round(founder_after_round * 100, 1), "%")
print("founder sau ESOP 10% tren post-money:", round(founder_after_round * (1 - esop) * 100, 1), "%")
```

**Kết quả đã chạy**: post-money **10 tỷ**; nhà đầu tư mới **20%**; founder (giả định ban đầu sở hữu 100%) còn **80%** sau vòng và **72%** nếu thêm ESOP 10%. Định giá, SAFE, down round chi tiết ở [`08-startup-funding.md`](./08-startup-funding.md); **đừng** coi ví dụ này là mức định giá thực tế.

### 2.9. Kết thúc có trách nhiệm (Shutdown)

#### 2.9.1. Khi nào dừng là quyết định đúng?

- Giả thuyết căn bản bị bác bỏ **và** không còn hướng pivot nào có cơ sở dữ liệu;
- Runway khả dụng không đủ cho bất kỳ thí nghiệm có ý nghĩa nào ($k\le1$) và không có nguồn vốn/biện pháp cắt chi phí khả thi;
- Chi phí cơ hội của đội (và của founder) lớn hơn xác suất thành công còn lại;
- Có cơ hội **thoát có giá trị** (bán tài sản, bán nhóm/"acqui-hire", chuyển giao khách) tốt hơn tiếp tục đốt tiền.

> **Nguyên tắc**: dừng *sớm* (còn tiền để trả nghĩa vụ và giữ uy tín) tốt hơn dừng *muộn* (nợ lương, nợ thuế, nợ nhà cung cấp, mất cả vốn gia đình).

#### 2.9.2. Khung kết thúc có trách nhiệm (nguyên tắc; cần đối chiếu văn bản hiện hành)

| Bước | Nội dung | Ghi chú |
|------|----------|---------|
| 1. Đánh giá khả năng thanh toán | Liệt kê nợ phải trả, tài sản, tiền mặt | Quyết định đường đi: giải thể (còn khả năng thanh toán) hay thủ tục phục hồi/phá sản (mất khả năng thanh toán hoặc có nguy cơ) |
| 2. Giữ quyền lợi người lao động | Lương, bảo hiểm, trợ cấp theo luật; thông báo đúng thời hạn | Ưu tiên theo thứ tự thanh toán pháp lý |
| 3. Nghĩa vụ thuế, hóa đơn, kế toán | Quyết toán thuế, đóng mã số thuế đúng thủ tục | [`9/06-tax-law.md`](../9-business-law-and-ethics/06-tax-law.md) |
| 4. Khách hàng, nhà cung cấp, đối tác | Thông báo, hoàn tiền/chuyển giao dịch vụ; thương lượng chấm dứt hợp đồng | [`9/01-contract-law.md`](../9-business-law-and-ethics/01-contract-law.md) |
| 5. Dữ liệu cá nhân | Xóa/chuyển giao đúng luật; không bán dữ liệu bừa bãi | [`9/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md) |
| 6. Tài sản và IP | Bán/chuyển giao nhãn hiệu, mã nguồn, thiết bị | [`9/03-intellectual-property.md`](../9-business-law-and-ethics/03-intellectual-property.md) |
| 7. Thủ tục pháp lý | **Giải thể** (nếu còn khả năng thanh toán) hoặc **phục hồi/phá sản** | Xem dưới |
| 8. Truyền thông & học hỏi | Viết bài học (post-mortem), cảm ơn đội, giữ quan hệ | Cộng đồng khởi nghiệp nhỏ; uy tín là tài sản |

**Về pháp luật phục hồi, phá sản (chỉ nêu nguyên tắc; phải đối chiếu)**: theo các nguồn tra được (xem thêm [`9/02-corporate-law.md`](../9-business-law-and-ethics/02-corporate-law.md) mục 2.17), **Luật Phục hồi, phá sản số 142/2025/QH15** được Quốc hội thông qua ngày 11/12/2025, **có hiệu lực từ 01/3/2026**, thay thế Luật Phá sản 2014 (51/2014/QH13), gồm 8 chương, 88 điều. Điểm đáng lưu ý cho founder: (i) **phục hồi là một thủ tục độc lập**, doanh nghiệp có thể nộp đơn khi **mới có nguy cơ** mất khả năng thanh toán chứ không phải đợi đến lúc phá sản; (ii) có **thủ tục rút gọn** cho doanh nghiệp nhỏ/siêu nhỏ hoặc ít chủ nợ; (iii) vụ việc đang xử lý theo quy định chuyển tiếp (Điều 88). **Nguồn**: [Luật 142/2025/QH15 - Công báo Chính phủ](https://congbao.chinhphu.vn/van-ban/luat-so-142-2025-qh15-468702.htm); [toàn văn trên Thư viện Pháp luật](https://thuvienphapluat.vn/van-ban/Doanh-nghiep/Luat-Phuc-hoi-pha-san-2025-so-142-2025-QH15-675210.aspx). **Chưa kiểm chứng trong tài liệu này**: định nghĩa chính xác "mất khả năng thanh toán", nghĩa vụ nộp đơn của người quản lý, thứ tự phân chia tài sản, trách nhiệm cá nhân người quản lý - **bắt buộc hỏi luật sư và đối chiếu toàn văn**. Tài liệu này **không** hướng dẫn cách lách luật hay trốn nợ; **giải thể trong khi che giấu nợ là hành vi bị cấm** (xem [`9/02` mục 2.16](../9-business-law-and-ethics/02-corporate-law.md)).

### 2.10. Phê bình khung pivot và các điều kiện hạn chế

| Phê bình/giới hạn | Nội dung | Gợi ý xử lý |
|-------------------|----------|-------------|
| **Danh mục 10 loại không phải khoa học chính xác** | Ranh giới mờ, một lần pivot thường pha trộn | Dùng như menu chẩn đoán, không tranh cãi nhãn |
| **"Pivot" bị lạm dụng làm lời giải thích** | Nhiều đội gọi mọi thay đổi là pivot | Yêu cầu có **giả thuyết cũ bị bác bỏ + giả thuyết mới + tiêu chí** |
| **Dữ liệu ít, nhiễu cao** | Startup nhỏ có vài chục khách | Dùng khoảng tin cậy, Bayes, phỏng vấn định tính bổ sung ([`01-lean-startup.md`](./01-lean-startup.md) 2.3) |
| **Pivot kiểu "rút lui" khi gặp khó vận hành** | Đôi khi vấn đề là *thực thi*, không phải *giả thuyết* | Phân biệt "chiến lược sai" và "làm chưa tốt" bằng phỏng vấn khách và cohort |
| **Không phải ngành nào cũng "pivot nhanh"** | Ngành vốn cố định lớn, quy định chặt | Dùng thử nhỏ/thử giả (smoke test) trước khi cam kết |
| **Bằng chứng thực nghiệm mỏng** | Startup Genome có hạn chế phương pháp (Blank) | Coi như gợi ý, không phải quy luật |
| **Văn hóa Việt Nam** | Thể diện, gia đình đồng sở hữu, quan hệ chủ - thợ lâu năm làm quyết định khó hơn | Tách bạch vai trò chủ sở hữu/quản lý; có người ngoài gia đình trong cuộc họp |

### 2.11. Các sai lầm điển hình

| # | Sai lầm | Hệ quả | Cách tránh |
|---|---------|--------|-----------|
| 1 | **Pivot quá muộn** (hết tiền mới đổi) | Không còn runway cho chu kỳ thử mới | Tripwire runway; 2.3 |
| 2 | **Pivot liên tục** (mỗi vài tuần) | Không đủ dữ liệu; đội kiệt sức | Chu kỳ tối thiểu, tiêu chí ký trước |
| 3 | **Bỏ nhóm khách đã yêu sản phẩm** | Mất tài sản học tập | 2.6; zoom-in vào nhóm lõi |
| 4 | **Đổi nhiều thứ cùng lúc** | Không biết cái nào có tác dụng | Một giả thuyết căn bản/lần |
| 5 | **Sửa tiêu chí sau khi thấy dữ liệu** | Tự lừa mình | Ký trước, lưu bản gốc |
| 6 | **Không tính chi phí pivot** (thời gian chuyển đổi, doanh thu giảm) | Hết tiền giữa chừng | Mã 2.3.2 |
| 7 | **Che giấu đội/nhà đầu tư** | Mất niềm tin, tranh chấp | Thông báo sớm, dữ liệu minh bạch (2.7) |
| 8 | **Bỏ qua pháp lý** (đổi ngành nghề không đăng ký, dùng dữ liệu sai mục đích) | Phạt, tranh chấp | Bảng 2.7.1 |
| 9 | **Nhầm tối ưu hóa với pivot** | Dành thời gian chỉnh nút trong khi giả thuyết sai | 1.1 |
| 10 | **Coi shutdown là "thất bại" không bàn được** | Kéo dài đau khổ, nợ nần | 2.9 |

---

## III. Case Studies thực tế

> **Quy ước nguồn**: ở mỗi case, thông tin được chia thành **"dữ liệu công khai đã tra"** (kèm nguồn và mức tin cậy), **"giả định minh họa"** (số tự đặt để tập phân tích) và **"diễn giải"** (cách ta áp dụng khung của file này - không phải lời của chính các công ty). Câu chuyện pivot thường được **kể lại sau khi đã biết kết quả**; vì thế mỗi case có phần "điều chưa biết".

### 3.1. Case study thành công: Burbn → Instagram (2010) - zoom-in từ một app "check-in" thành một app ảnh

#### Bối cảnh

Kevin Systrom (sau này là CEO) bắt đầu dự án **Burbn** (khoảng 2009-2010), một ứng dụng di động kết hợp nhiều chức năng (theo các mô tả báo chí: check-in địa điểm, lên kế hoạch đi chơi, tích điểm, đăng ảnh). Ông gọi được vốn hạt giống, rồi tập trung xây phiên bản iPhone cùng Mike Krieger. Điều đáng học: họ **nhìn vào cách người dùng thật sự dùng** chứ không phải cách họ *tưởng* người dùng sẽ dùng.

#### Dữ liệu công khai (đã tra; nguồn thứ cấp, cần đối chiếu nguồn gốc)

| Mốc | Thông tin | Nguồn |
|-----|-----------|-------|
| 05/03/2010 | Vòng hạt giống **500.000 USD** (Baseline Ventures và Andreessen Horowitz) khi còn là Burbn | [Wikipedia - Timeline of Instagram](https://en.wikipedia.org/wiki/Timeline_of_Instagram) |
| 03-05/2010 | Mike Krieger gia nhập (nguồn mâu thuẫn: Fortune nói tháng 3; Wikipedia ghi 19/5/2010) | [Fortune (10/2014)](https://fortune.com/2014/10/10/how-kevin-systrom-got-started/); Wikipedia |
| Giữa 2010 | Nhóm nhận thấy người dùng **bỏ qua gần như mọi tính năng, chỉ dùng chia sẻ ảnh**; họ bỏ phần lớn tính năng và xây lại quanh ảnh (một số nguồn nói bản mới mất khoảng 8 tuần - nguồn thứ cấp, mức tin cậy thấp hơn) | [TechCrunch: "A Pivotal Pivot" (08/11/2010)](https://techcrunch.com/2010/11/08/instagram-a-pivotal-pivot/) |
| **06/10/2010** | Instagram ra mắt trên App Store; hơn **25.000** người đăng ký ngày đầu, hơn **100.000** trong một tuần | Wikipedia - Timeline of Instagram |
| 02/2011 | Vòng Series A khoảng **7 triệu USD** (có Benchmark Capital), định giá khoảng 25 triệu USD (báo chí) | Wikipedia - Timeline of Instagram |

> Một số thông tin hay lan truyền (ví dụ: chi tiết cụ thể về những tính năng nào của Burbn bị cắt, hay các cuộc trò chuyện nội bộ) **chưa được kiểm chứng** trong phiên tra cứu này; coi là "giai thoại" nếu không có nguồn gốc.

#### Phân tích từng bước (diễn giải theo khung của file này)

**Bước 1 - Giả thuyết ban đầu và tín hiệu bác bỏ**

- *Giả thuyết ban đầu*: "Người dùng muốn một ứng dụng check-in đa năng" (nhiều tính năng).
- *Dữ liệu quan sát*: người dùng chỉ sử dụng chức năng **ảnh**. Đây là tín hiệu nhóm A (chỉ số hành động: *hành vi thực sự*, không phải lời nói).

**Bước 2 - Chẩn đoán loại pivot (bảng 2.1.2)**

| Quan sát | Vế giả thuyết bị nghi sai | Loại pivot |
|----------|---------------------------|------------|
| Dùng một tính năng, bỏ phần còn lại | "Cần cả bộ tính năng" | **Zoom-in** (một tính năng → cả sản phẩm) |
| Nhu cầu thật là chia sẻ ảnh đẹp, nhanh, dễ trên điện thoại | Nhu cầu "check-in" | **Nhu cầu** (customer need) ở mức nào đó |

**Bước 3 - Điều gì giữ, điều gì đổi?** *Giữ*: đội hai người, kiến thức nền tảng iPhone, phản hồi từ người dùng thử. *Đổi*: sản phẩm thu về một thao tác chính (ảnh + bộ lọc + chia sẻ). *Bỏ*: phần còn lại.

**Bước 4 - Tính mức độ "đốt" thời gian (minh họa, dựa trên mốc công khai và một giả định tự đặt)**

- Từ vòng hạt giống (05/03/2010) đến ngày ra mắt bản mới (06/10/2010): **215 ngày** (≈ 7,1 tháng).
- *Giả định minh họa*: nếu burn khoảng 25.000 USD/tháng (tự đặt, **không phải số thật**), 500.000 USD tương ứng runway **20 tháng**; thời gian từ hạt giống đến ra mắt bản mới đã dùng ≈ **35%** runway. Ý nghĩa: họ vẫn còn đủ thời gian cho chu kỳ học tiếp theo - đúng điều kiện để pivot có ý nghĩa (so với bảng 2.8.2).
- Tốc độ đăng ký tuần đầu: 100.000/7 ≈ **14.286 lượt/ngày**; ngày đầu 25.000 lượt (≈ **25%** tổng tuần đầu, nếu số "hơn 100.000" đúng bằng 100.000). Con số cho thấy tín hiệu cầu *rất mạnh*, nhưng đây là **chỉ số hư danh** (lượt đăng ký) chứ chưa phải retention; muốn kết luận PMF cần thêm dữ liệu quay lại (xem [`05`](./05-product-market-fit.md)).

**Bước 5 - Điều chúng ta chưa biết**: (1) tỷ lệ giữ chân thực tế; (2) có bao nhiêu hướng đã bị bỏ trước khi chọn ảnh; (3) may mắn về thời điểm (iPhone 4 có camera tốt hơn, mạng xã hội di động đang lên). **Thiên lệch người sống sót** (mục 1.4): ta nghe vì họ thành công.

#### Diễn giải kinh doanh

Điểm đúng ở đây không phải "họ pivot" mà là **họ đọc hành vi, không đọc ý định**. Quan sát hành vi thật là bằng chứng mạnh hơn lời khách nói. Họ cũng **bỏ nhiều thứ** (dám loại tính năng) - phản trực giác với founder yêu sản phẩm của mình. Instagram sau đó được Facebook mua lại (04/2012, khoảng 1 tỷ USD theo báo chí - **cần đối chiếu**), nhưng đó là câu chuyện khác với quyết định pivot.

#### Bài học và hành động

1. Với mỗi sản phẩm nhiều tính năng: **đo xem người dùng thật sự dùng tính năng nào** (tỷ lệ dùng theo cohort).
2. Nếu một tính năng chiếm hết hoạt động, **thử zoom-in**: xây bản chỉ có tính năng đó.
3. Đừng dùng *lượt đăng ký* làm bằng chứng PMF; đo **quay lại sau 7/30 ngày**.

#### Các pivot nổi tiếng khác (bảng tóm tắt; mức kiểm chứng ghi rõ)

| Công ty | Từ → Sang | Loại pivot (diễn giải) | Điều tra được | Lưu ý |
|---------|-----------|------------------------|---------------|-------|
| **YouTube** (2005) | Trang hẹn hò bằng video ("Tune In, Hook Up") → chia sẻ video nói chung | Khách/nhu cầu, zoom-out | Các nguồn thống nhất ý chính; Jawed Karim nói về việc quảng bá như một "trang hẹn hò kiểu mới" (trích qua [Vice/Motherboard](https://motherboard.vice.com/en_us/article/78xqjx/10-years-ago-today-youtube-launched-as-a-dating-website)) | Chi tiết "trả 20 USD cho phụ nữ đăng video" và thời điểm pivot chỉ xuất hiện trên blog: **giai thoại, chưa kiểm chứng** |
| **Slack** (Tiny Speck) | Trò chơi **Glitch** (đóng cửa 09/12/2012) → công cụ giao tiếp nội bộ thành Slack | Công nghệ/nhu cầu (sản phẩm phụ trợ thành sản phẩm chính) | Glitch đóng cửa 12/2012; công cụ nội bộ trở thành sản phẩm; ngày công bố công chúng **mâu thuẫn nguồn** (08/2013 theo Wikipedia; 02/2014 theo nguồn khác) ([Wikipedia](https://en.wikipedia.org/wiki/Slack_Technologies)) | Một số bản tường thuật có thêm chi tiết nội bộ - cần nguồn gốc |
| **Twitter** (Odeo) | Nền tảng podcast (Odeo) → dịch vụ trạng thái 140 ký tự | Nền tảng/nhu cầu; đồng thời giải quyết **vấn đề nhà đầu tư** | Apple vào thị trường podcast làm Odeo bế tắc; **09/2006** Evan Williams đề xuất mua lại cổ phần của nhà đầu tư; nhiều nhà đầu tư nói họ được hoàn vốn (khoảng 5 triệu USD tổng); lập Obvious Corp. ([Fast Company](https://www.fastcompany.com/1837848/insiders-history-how-podcasting-startup-pivoted-become-twitter); [NBC News](https://www.nbcnews.com/id/wbna42577600)) | Cách mô tả động cơ khác nhau (Forbes: muốn cứu nhà đầu tư; có ý kiến cho rằng một số cảm thấy bị "dắt mũi") - **không nên khẳng định thiện chí/ác ý** |
| **Shopify** | Cửa hàng online bán snowboard (Snowdevil, 2004) → **nền tảng** cho các cửa hàng khác (2006) | Nền tảng | Founder Tobias Lütke và cộng sự thấy công cụ có sẵn không đủ, tự viết phần mềm (Ruby on Rails) rồi bán cho người khác; hồ sơ IPO ghi thành lập 28/09/2004 ([Wikipedia - Tobias Lütke](https://en.wikipedia.org/wiki/Tobias_L%C3%BCtke) và các nguồn lịch sử) | Số liệu doanh thu cửa hàng snowboard **không công khai**; tên công ty ban đầu (Jaded Pixel) chưa xác minh |

> **Đọc bảng này thế nào?** Quan sát chung: nhiều pivot thành công *xuất phát từ một thứ đã có tín hiệu sử dụng thật* (một tính năng, một công cụ nội bộ, một phần mềm bán hàng) chứ không phải ý tưởng hoàn toàn mới. Nhưng đây là **mẫu chọn lọc từ người thắng**; không suy ra "pivot ⇒ thành công".

### 3.2. Case study thất bại: Quibi (2018-2020) - xây lớn, bán thử muộn, hết thời gian để đổi hướng

#### Bối cảnh

Quibi (viết tắt *quick bites*) là dịch vụ video ngắn trả phí cho **điện thoại**, do Jeffrey Katzenberg (cựu lãnh đạo Disney, DreamWorks) và Meg Whitman (cựu CEO HP, eBay) điều hành, ra mắt tháng 4/2020. Giả thuyết cốt lõi: *người dùng sẵn sàng trả thuê bao cho các chương trình "premium" dài 10 phút hoặc ngắn hơn, xem trên điện thoại khi di chuyển.*

#### Dữ liệu công khai (đã tra; nguồn báo chí)

| Mốc/chỉ số | Giá trị | Nguồn |
|-----------|---------|-------|
| Vốn huy động | **1,75 tỷ USD** | [Yahoo Finance (tổng hợp)](https://finance.yahoo.com/media-advertising/articles/jeffrey-katzenberg-raised-1-75-230653286.html); [CBS News](https://www.cbsnews.com/news/quibi-shutting-down/) |
| Ra mắt | 06/04/2020 | CBS News |
| Thông báo đóng cửa | 21/10/2020 (theo WSJ trích) | [CBS News](https://www.cbsnews.com/news/quibi-shutting-down/); [Variety](https://variety.com/2020/digital/news/quibi-confirms-shutdown-jeffrey-katzenberg-meg-whitman-1234812643/) |
| Ngày ngừng dịch vụ | **01/12/2020** | [Deadline](https://deadline.com/2020/12/quibi-fades-to-black-december-1-jeffery-katzenberg-meg-whitman-1234602207/) |
| Số liệu người dùng (do Quibi tự công bố, qua NBC) | **3,5 triệu** lượt tải, **1,3 triệu** người dùng hoạt động | [NBC News](https://www.nbcnews.com/news/all/quibi-shutting-down-just-months-after-launching-n1244215) |
| Vốn hoàn lại cho nhà đầu tư | khoảng **350 triệu USD** | Yahoo Finance; các nguồn khác |
| Lời giải thích của lãnh đạo | Ý tưởng chưa đủ mạnh để thành dịch vụ riêng, hoặc thời điểm không đúng | [CBS News](https://www.cbsnews.com/news/quibi-shutting-down/) |

> Một số trang thứ cấp nêu số thuê bao trả phí khác (ví dụ 500 nghìn); **không kiểm chứng được**, không dùng ở đây.

#### Phân tích từng bước (diễn giải; thông tin nội bộ không công khai)

**Bước 1 - Giả thuyết niềm tin và việc kiểm chứng**: giả thuyết "xem premium ngắn trên điện thoại, trả phí" là một **giả thuyết rất lớn**, nhưng (theo những gì công khai) công ty đã **huy động và tiêu một lượng vốn khổng lồ trước khi ra mắt thực sự**, tức *kiểm chứng muộn* so với tinh thần MVP/thử sớm (xem [`04-mvp-minimum-viable-product.md`](./04-mvp-minimum-viable-product.md)). Cùng một mức vốn, Dropbox kiểm chứng bằng video demo (xem [`01-lean-startup.md`](./01-lean-startup.md) mục 3.1).

**Bước 2 - Tính toán nhanh bằng số công bố (độ chính xác thấp, chỉ để định cỡ)**

```python
from datetime import date
raised, returned = 1750.0, 350.0     # trieu USD (so bao chi)
active, downloads = 1.3, 3.5         # trieu nguoi (Quibi tu cong bo, qua NBC)
used = raised - returned
print("Tien dung xap xi (trieu USD):", used)
print("USD / nguoi dung hoat dong:", round(used / active))
print("USD / luot tai:", round(used / downloads))
print("Ty le hoat dong/tai:", round(active / downloads * 100, 1), "%")
print("So ngay phuc vu:", (date(2020, 12, 1) - date(2020, 4, 6)).days)
```

**Kết quả đã chạy**: số tiền "dùng xấp xỉ" = 1.750 − 350 = **1.400 triệu USD**; ≈ **1.077 USD** cho mỗi người dùng hoạt động; ≈ **400 USD**/lượt tải; tỷ lệ hoạt động/tải = **37,1%**; thời gian phục vụ **239 ngày**. **Giới hạn**: "vốn đã dùng" không bằng "vốn đã tiêu cho vận hành" (một phần là nội dung dài hạn, tài sản còn lại); số người dùng hoạt động do công ty công bố, chưa kiểm toán độc lập. Con số chỉ để cảm nhận cỡ: **chi phí học cực lớn cho một giả thuyết chưa được kiểm chứng ở quy mô nhỏ**.

**Bước 3 - Pivot ở đâu, khi nào?** Khi dữ liệu sau ra mắt cho thấy cầu thấp, công ty chỉ có gần tám tháng (239 ngày) từ ra mắt đến ngừng dịch vụ. Ở lăng kính của file này: (a) **loại pivot ứng viên** là *kênh* (không chỉ điện thoại), *thu giá trị* (miễn phí kèm quảng cáo), *phân khúc khách*, hoặc *zoom-out* thành một mảng nội dung trong dịch vụ khác; (b) nhưng với **cấu trúc chi phí nội dung đắt, thời gian ngắn**, mỗi pivot đều cần thời gian đủ để chạy ít nhất vài chu kỳ (mục 2.3: $k$ thí nghiệm). Nếu quyết định đóng cửa sớm là kết luận hợp lý khi $k$ nhỏ, thì phần đáng khen là **hoàn lại khoảng 350 triệu USD cho nhà đầu tư** - một dạng **shutdown có trách nhiệm** (mục 2.9).

**Bước 4 - Điều chưa biết**: nội bộ có dữ liệu retention thế nào; vì sao không thử các hướng khác trước khi đóng; mức độ ảnh hưởng của đại dịch COVID-19 (ra mắt đúng giai đoạn phong tỏa, người dùng ít di chuyển - lý giải của chính lãnh đạo nhắc đến "thời điểm", cần đọc thư công khai). Đánh giá "pivot quá muộn" ở đây là **suy luận**, không phải kết luận đã chứng minh.

#### Diễn giải kinh doanh

Quibi không thiếu tiền hay nhân tài; thiếu **vòng học rẻ và sớm**. Khi giả thuyết lớn nhưng bằng chứng nhỏ, vốn lớn *làm tăng* chứ không *giảm* rủi ro (vì tạo áp lực thương mại hóa nhanh và chi phí chìm lớn). Bài học về **cam kết leo thang**: càng bỏ nhiều tiền vào, càng khó đổi (mục 2.5).

#### Bài học và hành động

1. **Chia vốn theo giai đoạn gắn với bằng chứng** (staged commitment); đừng "all-in" một giả thuyết.
2. **Bán thử/thử giả trước khi xây** (xem [`04`](./04-mvp-minimum-viable-product.md)).
3. Chuẩn bị **kịch bản pivot và kịch bản dừng** trước ngày ra mắt: ai quyết định, tiêu chí gì.
4. So sánh nhanh: MoviePass (Mỹ, 2017-2019) cho thấy một dạng sai khác: **thu giá trị** (thuê bao 9,95 USD/tháng không giới hạn) *không khớp chi phí* (phải trả rạp gần giá vé đầy đủ); công ty đổi chính sách nhiều lần rồi ngừng dịch vụ (09/2019), công ty mẹ nộp đơn Chapter 7 (28/01/2020) ([Hollywood Reporter](https://www.hollywoodreporter.com/news/general-news/moviepass-parent-company-helios-matheson-file-bankruptcy-1274423/); [NBC News](https://www.nbcnews.com/business/business-news/surprise-no-one-moviepass-parent-files-chapter-7-n1125936)). Cặp Quibi - MoviePass minh họa **hai kiểu thất bại khác nhau**: (a) sai nhu cầu ở quy mô quá lớn; (b) sai **mô hình thu giá trị/unit economics** nhưng vẫn "tăng trưởng". Chi tiết các thay đổi chính sách của MoviePass **chưa kiểm chứng đầy đủ** ở đây.

### 3.3. Case study Việt Nam công khai: MoMo - từ nạp tiền điện thoại cho đại lý đến ví trên smartphone (2007-2014) (diễn giải; cần đối chiếu nguồn)

#### Bối cảnh

MoMo là một trong những ví điện tử nổi bật của Việt Nam. Câu chuyện của họ thường được kể như **chuỗi chuyển hướng** trong bối cảnh hạ tầng ngân hàng, điện thoại và quy định thanh toán thay đổi. **Cảnh báo về nguồn**: nội dung dưới đây dựa trên báo chí và một tài liệu cộng đồng; chi tiết nội bộ (doanh số, số người dùng ở từng giai đoạn) **không công khai** nên ta không tính được hiệu quả từng pivot.

#### Dữ liệu công khai (đã tra)

| Mốc | Thông tin | Nguồn |
|-----|-----------|-------|
| 2007 (nguồn nêu năm này) | M_Service nạp tiền vào thẻ sim đa năng để **đại lý** nạp tiền điện thoại cho khách của bảy nhà mạng; thương hiệu MoMo ra đời năm 2010 | [Forbes Việt Nam - "Đường tới kỳ lân của MoMo"](https://forbes.vn/duong-toi-ky-lan-cua-momo/) |
| Cuối 2010 | Giới thiệu ví điện tử MoMo với dịch vụ chuyển/nạp tiền điện thoại, thanh toán hóa đơn tại Hà Nội | [VnExpress](https://vnexpress.net/momo-tu-vuot-kho-ket-noi-ngan-hang-den-tro-thu-tai-chinh-voi-ai-4810354.html) |
| 11/2010 - 05/2014 | Ví ban đầu là chuyển tiền/nạp tiền qua **SMS**; **chuyển sang mô hình ứng dụng di động vào tháng 05/2014** | [Genk](https://genk.vn/tu-vi-dien-tu-den-sieu-ung-dung-tai-chinh-momo-tung-buoc-tro-thanh-ung-dung-dai-chung-tren-thiet-bi-di-dong-165260929114837675.chn) |
| (tài liệu cộng đồng) | Sau hai năm thử mô hình chuyển tiền kiểu M-Pesa chưa thành công, đổi hướng sang ứng dụng thanh toán trên smartphone | [UpYouth](https://upyouth.org/playgineer/validated-problem-bank/case-studies/momo) (mức tin cậy thấp hơn báo chí) |
| Bài báo kể về "hai lần chết" | Tiêu đề Cafebiz: "Giấc mơ từ quán nước mía, 2 lần 'chết', mất nhiều anh em chủ chốt..." | [Cafebiz (12/2020)](https://cafebiz.vn/sep-momo-ke-chuyen-10-nam-lam-vi-dien-tu-giac-mo-tu-quan-nuoc-mia-2-lan-chet-mat-nhieu-nhan-su-chu-chot-vi-doi-khong-nhu-mo-20201211101823279.chn) - **tôi chỉ thấy tiêu đề, cần đọc toàn bài** |

> **Dữ liệu mâu thuẫn**: năm thành lập pháp lý của M_Service ghi khác nhau giữa các nguồn (2007 so với 2010). Không dùng năm cụ thể để suy luận chính xác.

#### Phân tích từng bước (diễn giải; mọi liên hệ với "loại pivot" là suy luận của người viết)

**Bước 1 - Chuỗi giả thuyết**

| Giai đoạn | Giả thuyết (diễn giải) | Dấu hiệu bị thử | Loại pivot gần đúng |
|-----------|-----------------------|-----------------|---------------------|
| ~2007-2010 | Đại lý cần cách nạp tiền điện thoại tiện/nhanh | Dịch vụ nạp qua SIM đa năng cho đại lý | (Khách = đại lý; B2B2C) |
| 2010 | Người dân cần ví/chuyển tiền qua SMS khi chưa có smartphone phổ biến | Ra mắt ví và nạp/chuyển qua SMS | **Khách + nhu cầu + công nghệ** |
| 2014 | Smartphone + ứng dụng làm trải nghiệm tốt hơn nhiều | Chuyển sang ứng dụng di động (05/2014) | **Công nghệ + nền tảng + kênh** |

**Bước 2 - Tính "độ trễ" giữa hai bước**: từ 11/2010 đến 05/2014 là **42 tháng** (≈ 3,5 năm) theo mốc của Genk. Ý nghĩa: pivot công nghệ (SMS → app) không diễn ra "trong vài tuần" mà **đi theo hạ tầng thị trường** (độ phủ smartphone, 3G/4G, liên kết ngân hàng). Đây là phản ví dụ với quan niệm "pivot nhanh mới đúng": ở ngành tài chính - thanh toán, **quy định, đối tác ngân hàng, niềm tin** khiến chu kỳ dài.

**Bước 3 - Điều có thể rút ra với khung của file**
- *Giữ lõi*: ý tưởng "giao dịch tiền qua điện thoại"; *đổi*: công nghệ tiếp cận và cách đưa tới khách.
- *Điều kiện để kiên trì 42 tháng*: nhà đầu tư/nguồn vốn đủ lâu, đội dám chịu chu kỳ dài - **không có dữ liệu công khai** để ta đo runway hay unit economics. Đây là điều **chưa biết**.
- *Chi phí con người*: tiêu đề Cafebiz nhắc việc "mất nhiều anh em chủ chốt" - minh họa rằng **pivot kéo theo chi phí cảm xúc và tổ chức** (mục 2.5, 2.7). Cần đọc bài gốc để dùng làm bằng chứng.

**Bước 4 - Giới hạn**: đây là câu chuyện một công ty thành công; ta không nghe về các ví điện tử khác đã dừng. Không nên suy ra "kiên trì pivot nhiều năm luôn đúng".

#### Diễn giải kinh doanh

Khi môi trường chưa sẵn sàng (hạ tầng, pháp lý, thói quen), **đổi hướng theo công nghệ** có thể là *chờ đúng điều kiện* thay vì *bỏ ý tưởng*. Tuy vậy, "chờ" cũng có giá: phải có runway và thỏa thuận cổ đông chịu được. Với SME, tương đương: cửa hàng truyền thống chuyển lên bán online khi khách quen đã quen mua qua điện thoại - nhưng không cần 42 tháng nếu hạ tầng sẵn.

#### Bài học và hành động

1. Liệt kê **điều kiện môi trường** mà mô hình của bạn phụ thuộc (hạ tầng, quy định, thói quen). Nếu điều kiện chưa có, hãy **chuẩn bị bước đệm** thay vì chờ.
2. Ghi nhật ký **các giả thuyết đã đổi và vì sao** (tài sản học tập).
3. Tính trước **chi phí con người** của pivot dài hạn (giữ người chủ chốt, thỏa thuận cổ phần).

### 3.4. Case study SME Việt Nam tự thiết kế (giả định minh họa): "Cà Phê Ký Túc" - đổi từ quán sinh viên sang cà phê làm việc (tính lại unit economics)

> **Toàn bộ số liệu dưới đây là giả định minh họa**, không phải doanh nghiệp thật. Tính toán đã chạy bằng Python (seed 21 cho dữ liệu thí điểm). Đơn vị: triệu VND (tr) nếu không ghi khác.

#### Bối cảnh

Chị Hà mở quán cà phê 40 chỗ gần một cụm trường đại học ở TP. Thủ Đức, bán đồ uống 20-35 nghìn đồng cho sinh viên. Sau hai năm: tháng bình thường vẫn có lãi, nhưng **mùa hè (3 tháng)** sinh viên về quê, doanh thu rơi mạnh; khách hàng văn phòng quanh khu (công ty phần mềm nhỏ, văn phòng đại lý) hay ghé buổi sáng và hỏi về chỗ ngồi làm việc yên tĩnh, ổ cắm, Wi-Fi tốt. Chị đang cân nhắc **pivot từ "quán sinh viên đông - giá rẻ" sang "cà phê làm việc - ít khách hơn nhưng chi tiêu cao hơn"**. Chị có 480 tr tiền mặt (phục vụ cả cuộc sống gia đình). *Quyết định*: persevere, pivot, hay đóng?

#### Dữ liệu (giả định minh họa) và cấu trúc chi phí

| Hạng mục | Mô hình hiện tại (sinh viên) | Mô hình dự kiến (làm việc) |
|----------|------------------------------|----------------------------|
| Khách/ngày (tháng bình thường) | 140 | 95 |
| Khách/ngày (mùa hè, 3 tháng) | 55 | (kỳ vọng ổn định quanh năm) |
| Giá trị đơn trung bình | 28.000 đ | 47.000 đ (đồ uống + bánh/ăn nhẹ + "vé làm việc") |
| Giá vốn (GVHB) | 36% | 33% |
| Thuê mặt bằng | 22 | 22 |
| Nhân sự | 5 người × 6 = 30 | 4 người × 7 = 28 |
| Chi phí khác | 9 | 10,5 (Wi-Fi, điện, điều hòa) |
| **Tổng chi phí cố định (opex)** | **61** | **60,5** |
| Chi phí đầu tư chuyển đổi | - | 85 (ổ cắm, bàn ghế, cách âm, Wi-Fi) |
| Giai đoạn chuyển đổi | - | 1,5 tháng, doanh thu giảm 40% so với bình thường, chi phí thêm 8/tháng |

#### Phân tích từng bước

**Bước 1 - Tính lại EBITDA hiện tại (mô hình sinh viên)**

- Doanh thu tháng bình thường: $140 \times 28.000 \times 30 = 117{,}6$ tr; lợi nhuận gộp: $117{,}6\times(1-0{,}36)=75{,}3$ tr; EBITDA: $75{,}3-61 = \mathbf{14{,}3}$ tr.
- Mùa hè: $55\times 28.000\times 30 = 46{,}2$ tr; lợi nhuận gộp $46{,}2\times0{,}64 = 29{,}6$; EBITDA $= 29{,}6-61 = \mathbf{-31{,}4}$ tr.
- **EBITDA năm** $= 9\times14{,}3 + 3\times(-31{,}4) = \mathbf{34{,}1}$ tr (khoảng **2,8 tr/tháng trung bình**), *chưa tính lương của chủ quán, khấu hao, thuế*. Kết luận: mô hình hiện tại **mỏng và rất nhạy mùa vụ**.

**Bước 2 - Điểm hòa vốn của mô hình mới**

$$\text{BEP (khách/ngày)} = \frac{\text{Opex}}{(1-\text{GVHB})\times\text{Giá trị đơn}\times 30}= \frac{60{,}5\times10^6}{0{,}67\times 47.000\times 30}\approx \mathbf{64}$$

Nghĩa là mô hình mới chỉ cần **64 khách/ngày** để hòa vốn EBITDA, thấp hơn nhiều so với 113 khách/ngày của mô hình cũ (tính tương tự: $61/(0{,}64\times28.000\times30)\times10^6\approx 113$). **Tại sao?** Giá trị đơn tăng 68% (28k → 47k) làm mỗi khách đóng góp nhiều hơn, nên cần ít khách hơn để trang trải chi phí cố định.

**Bước 3 - Kịch bản "kỳ vọng" (95 khách/ngày, đơn 47k)**: doanh thu $133{,}9$ tr, lợi nhuận gộp $89{,}7$ tr, **EBITDA $= 29{,}2$ tr/tháng** (≈ 351 tr/năm). So với mô hình cũ trung bình 2,8 tr/tháng thì **tăng khoảng 26,4 tr/tháng**.

**Bước 4 - Chi phí pivot và hoàn vốn**

- Giai đoạn chuyển đổi 1,5 tháng: 84 khách/ngày (= 60% × 140) × 28k × 30 = 70,6 tr; chi phí thêm 8; EBITDA $\approx -23{,}8$ tr/tháng. So với EBITDA tháng bình thường (14,3): thiếu hụt $(14{,}3 - (-23{,}8))\times1{,}5 = \mathbf{57{,}2}$ tr.
- Tổng chi phí pivot $= 85 + 57{,}2 = \mathbf{142{,}2}$ tr.
- **Hoàn vốn** $= 142{,}2 / 26{,}4 \approx \mathbf{5{,}4}$ tháng (nếu kịch bản kỳ vọng đạt). Lưu ý: chi phí chuyển đổi được so với tháng bình thường (14,3) còn lợi ích so với trung bình năm (2,8). Nếu cả hai cùng so với 14,3 thì hoàn vốn khoảng $142{,}2/(29{,}2-14{,}3)\approx9{,}5$ tháng.

**Bước 5 - Độ nhạy (nếu các giả định sai)**

| Giả định thay đổi | EBITDA/tháng |
|-------------------|--------------|
| 55 khách/ngày (bằng mùa hè cũ), đơn 47k | **-8,5** (lỗ) |
| 64 khách/ngày | **~0** (hòa vốn) |
| 75 khách/ngày | 10,4 |
| 85 khách/ngày | 19,8 |
| 95 khách/ngày | 29,2 |
| 95 khách, đơn 40k | 15,9 |
| 95 khách, đơn 52k | 38,8 |

**Giải thích**: kết quả **nhạy với cả hai biến**: số khách và giá trị đơn. Tuy lợi thế lớn trên giấy, **giả định 47k/đơn chưa được kiểm chứng**; nếu chỉ đạt 40k thì lợi nhuận gần giảm một nửa so với kỳ vọng. Vì thế chị **không pivot ngay**, mà thí điểm.

**Bước 6 - Thí điểm 6 tuần trước khi cam kết 85 tr (áp dụng 2.4 và 2.8)**

Chị đặt **tiêu chí trước** (ký lại với chồng, người cùng góp vốn):

| Tiêu chí | Giá trị đặt trước |
|----------|-------------------|
| Giả thuyết | "Dân văn phòng quanh khu sẽ ghé đủ để đạt ≥ 65 khách/ngày với đơn ≥ 45k" |
| Thí điểm | 6 tuần (42 ngày), mở khu làm việc ở 12 chỗ, bán "vé làm việc" 3 giờ |
| **Ngưỡng tiếp tục (pivot toàn phần)** | Trung bình ≥ 65 khách/ngày *và* khoảng tin cậy dưới ≥ 64 |
| **Ngưỡng dừng** | < 55 khách/ngày hoặc đơn < 40k |
| Ngân sách thí điểm tối đa | 15 tr |

Dữ liệu thí điểm mô phỏng (seed 21, 42 ngày, trung bình giả định 78, độ lệch chuẩn 12):

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(21)
d = np.clip(np.round(rng.normal(78, 12, 42)), 0, None)
m, s = d.mean(), d.std(ddof=1)
se = s / np.sqrt(len(d))
t = stats.t.ppf(0.975, len(d) - 1)
print(f"TB={m:.1f}, SD={s:.1f}, CI95=[{m - t*se:.1f},{m + t*se:.1f}]")
print("P(TB > 64):", round(1 - stats.t.cdf((64 - m) / se, len(d) - 1), 6))
```

**Kết quả đã chạy**: trung bình **79,8** khách/ngày, SD 11,8; CI 95% = **[76,1; 83,5]**; xác suất trung bình thật > 64 xấp xỉ 1. Khoảng tin cậy dưới (76,1) **cao hơn ngưỡng 64-65** nên đạt tiêu chí "tiếp tục".

**Bước 7 - Giới hạn của kết luận**: (1) thí điểm chỉ ở **12 chỗ** và có thể **cướp khách** từ khu cũ - nếu khách văn phòng bị chuyển từ nhóm cũ thì cần tính lại; (2) 42 ngày là *mùa thấp điểm hoặc cao điểm?* - nếu rơi vào mùa hè thì ngược lại đây là bằng chứng mạnh, nếu rơi vào đợt khuyến mãi thì cần trừ; (3) giá trị đơn thực tế phải đo, không chỉ đếm khách; (4) **chi phí cơ hội của chị** (tiền lương chủ quán) chưa tính; (5) nhân sự 4 người có đủ phục vụ không. Chị quyết định **pivot từng phần** (giai đoạn 1: mở rộng khu làm việc lên 24 chỗ) thay vì cải tạo toàn bộ, để giữ nhóm sinh viên vào buổi tối (tránh lỗi "bỏ hết khách cũ", mục 2.6).

**Bước 8 - Kiểm tra pháp lý/tổ chức nhẹ (không phải tư vấn)**: nếu chị đang là **hộ kinh doanh** thì việc thêm dịch vụ/ngành nghề, hóa đơn, thuế có thể thay đổi - cần đối chiếu quy định hiện hành về hộ kinh doanh và chuyển đổi (xem [`9/02-corporate-law.md`](../9-business-law-and-ethics/02-corporate-law.md) mục 2.1 và 2.15). Nếu thu "vé làm việc" trả trước theo gói, phải có **điều khoản hoàn/hết hạn** rõ ràng ([`9/01-contract-law.md`](../9-business-law-and-ethics/01-contract-law.md)). Nếu thu thập số điện thoại/email khách văn phòng cho chương trình thành viên, cần tuân thủ quy định bảo vệ dữ liệu cá nhân (Luật 91/2025/QH15 và nghị định hướng dẫn; **cần đối chiếu**; xem [`9/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md)).

#### Diễn giải kinh doanh

Điều biến "pivot" từ cảm tính thành quyết định là **tính lại unit economics** của mô hình mới trước khi đầu tư: BEP từ 113 xuống 64 khách/ngày nhờ giá trị đơn tăng; hoàn vốn 5,4 tháng; nhưng độ nhạy cao nên cần thí điểm. Phần định lượng giúp chị thấy *ngưỡng* ("dưới 64 khách thì lỗ"), không phải "cảm giác sẽ ổn".

#### Bài học và hành động

1. Tính **BEP khách/ngày** của cả mô hình cũ và mới; so sánh với khả năng thực tế.
2. **Thí điểm nhỏ** (6 tuần, ngân sách giới hạn) trước khi cam kết đầu tư lớn; đặt **ngưỡng trước**.
3. **Pivot từng phần** để giữ tài sản học tập (nhóm khách quen).
4. Tách riêng **ngân sách dự phòng** (ở đây: 480 tr tiền mặt cần giữ ≥ 3 tháng chi phí cố định 61 tr ≈ 183 tr, phòng trường hợp phải đóng cửa có trách nhiệm).

---

## IV. Ứng dụng cho SME

### 4.1. Pivot trong SME khác startup công nghệ ở đâu?

| Khía cạnh | Startup công nghệ (thường gặp trong sách) | SME truyền thống Việt Nam |
|-----------|------------------------------------------|---------------------------|
| Chi phí đổi hướng | Thấp (đổi phần mềm, nội dung) | **Cao hơn**: sửa quán, hàng tồn, hợp đồng thuê dài hạn, thiết bị |
| Nguồn vốn | Nhà đầu tư, có thể gọi thêm | Vốn gia đình/tiết kiệm/vay ngân hàng, **tài sản bảo đảm** |
| Tốc độ thử | Hàng tuần | Hàng tháng; mùa vụ chi phối |
| Rủi ro tâm lý | Cổ phần, uy tín trước nhà đầu tư | **Thể diện, nhân viên lâu năm, gia đình đồng sở hữu** |
| Dữ liệu | Nhiều (log, cohort) | Ít, rải rác (POS, sổ tay) → cần thiết lập đo từ đầu |
| Hình thức pháp lý | Công ty cổ phần/TNHH | Hộ kinh doanh, DNTN, TNHH - đổi ngành nghề/điều kiện có thể khác nhau (xem [`9/02`](../9-business-law-and-ethics/02-corporate-law.md)) |

**Hệ quả**: SME nên pivot **từng phần**, thử nhỏ trước (thí điểm một khu, một ca, một thực đơn, một kênh), và **đặt tripwire cho dòng tiền** (ví dụ "tiền mặt thấp hơn 3 tháng chi phí cố định thì dừng chạy thử").

### 4.2. Các tình huống pivot điển hình trong SME Việt Nam

| Tình huống | Loại pivot gần nhất | Dữ liệu cần xem | Rủi ro/pháp lý cần kiểm |
|-----------|---------------------|-----------------|------------------------|
| Quán sinh viên → khách làm việc (case 3.4) | Khách + giá trị đơn | Khách/ngày, giá trị đơn, retention tuần | Hóa đơn/thuế, gói trả trước |
| Cửa hàng truyền thống → thêm bán online/TikTok Shop | Kênh | CAC, tỷ lệ hoàn, biên sau phí sàn | Quy định thương mại điện tử, thuế (xem [`9/06`](../9-business-law-and-ethics/06-tax-law.md)) |
| Cơ sở chế biến bán lẻ → bán sỉ cho nhà hàng | Khách + kiến trúc kinh doanh (biên thấp, lượng lớn) | Biên đóng góp/kg, công nợ, chu kỳ thu tiền | Hợp đồng bán hàng, công nợ ([`3/06`](../3-financial-management/06-working-capital-management.md)) |
| Xưởng sản xuất gia công → thương hiệu riêng | Thu giá trị + kiến trúc kinh doanh | Biên, vốn lưu động, kênh phân phối | Nhãn hiệu, quy chuẩn sản phẩm ([`9/03`](../9-business-law-and-ethics/03-intellectual-property.md)) |
| Bán lẻ từng món → gói thuê bao | Thu giá trị | Churn, LTV ([`2/03`](../2-marketing-management/03-customer-life-time-value.md)) | Điều khoản hoàn tiền, hợp đồng với người tiêu dùng |
| Dịch vụ theo giờ → sản phẩm hóa gói cố định | Thu giá trị | Giờ công thực tế, margin gói | Hợp đồng dịch vụ |

### 4.3. Lộ trình 30-60-90 ngày khi nghi ngờ cần pivot

| Giai đoạn | Việc làm | Sản phẩm đầu ra |
|-----------|---------|------------------|
| **Tuần 1-2: Chẩn đoán** | Thu số liệu 8-12 tuần gần nhất; chia cohort; tính runway khả dụng, $k$ (mã 2.3.2); phỏng vấn 10-15 khách (cả khách bỏ) | Báo cáo 1 trang: giả thuyết nào sai? |
| **Tuần 3-4: Chọn hướng** | Dùng bảng 2.1.2; lập **hồ sơ tiêu chí** (2.4.2); thống nhất với đồng sở hữu và người cho vay | Tiêu chí ký trước; ngân sách thí điểm tối đa |
| **Tuần 5-10: Thí điểm** | Chạy thí điểm nhỏ (một khu/ca/kênh); ghi dữ liệu hằng ngày; không đổi tiêu chí | Dữ liệu thí điểm + CI |
| **Tuần 11-12: Họp pivot** | Quy trình 2.4.3; pre-mortem; quyết định persevere/pivot/shutdown | Biên bản quyết định |
| **Sau đó** | Nếu pivot: thông báo đội, cập nhật pháp lý (2.7), tiêu chí mới; nếu dừng: kế hoạch kết thúc có trách nhiệm (2.9) | Kế hoạch 90 ngày |

### 4.4. Pivot và vốn gia đình / vay ngân hàng

- **Vay có tài sản bảo đảm**: đổi hướng có thể làm thay đổi mục đích sử dụng vốn vay đã thỏa thuận; cần đọc hợp đồng tín dụng (điều khoản mục đích vay, thông báo thay đổi) - xem [`9/01-contract-law.md`](../9-business-law-and-ethics/01-contract-law.md).
- **Vốn góp của người thân**: nên có văn bản rõ về vai trò, quyền biểu quyết, thoát vốn; phần này hay bị bỏ qua vì "người nhà" nhưng là nơi tranh chấp phát sinh khi pivot (xem [`9/02` mục 2.13](../9-business-law-and-ethics/02-corporate-law.md)).
- **Nhà đầu tư thiên thần/quỹ nhỏ**: báo cáo định kỳ và xin ý kiến sớm; xem [`08-startup-funding.md`](./08-startup-funding.md).

### 4.5. Chính sách hỗ trợ DNNVV và khởi nghiệp sáng tạo

Nhiều chính sách (hỗ trợ tư vấn, đào tạo, quỹ, ưu đãi thuế cho doanh nghiệp nhỏ và vừa, doanh nghiệp khởi nghiệp sáng tạo) có điều kiện về **quy mô, lĩnh vực, thời gian hoạt động**. Khi pivot sang lĩnh vực khác, cần kiểm tra lại có còn đủ điều kiện hưởng không. **Không bịa mức ưu đãi cụ thể**: mức hỗ trợ và điều kiện cần tra trực tiếp Luật Hỗ trợ DNNVV hiện hành và văn bản hướng dẫn trên cổng thông tin chính thức (cần đối chiếu; xem [`9/02-corporate-law.md`](../9-business-law-and-ethics/02-corporate-law.md) mục 2.14).

---

## V. Tools & Templates

### 5.1. Công cụ gợi ý (giá tham khảo, có thể thay đổi; hãy kiểm tra trang chính thức)

| Việc cần làm | Công cụ | Ghi chú |
|--------------|---------|---------|
| Theo dõi chỉ số, cohort | Google Sheets / Excel | Miễn phí/tính phí gói; nhập tay từ POS cũng được |
| Phân tích sản phẩm số | Google Analytics 4, Mixpanel, Amplitude (có gói miễn phí giới hạn) | Chọn theo quy mô; chú ý dữ liệu cá nhân |
| Bảng điều khiển KPI | Looker Studio, Power BI | Xem [`09-kpi-dashboard-design.md`](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md) |
| POS với báo cáo theo giờ/ngày | Các POS phổ biến tại Việt Nam | Xem danh mục ở [`cong-cu-quan-tri-doanh-nghiep-sme.md`](../cong-cu-quan-tri-doanh-nghiep-sme.md) |
| Ghi biên bản và quyết định | Notion, Google Docs | Lưu bản **tiêu chí đã ký** để không "viết lại lịch sử" |
| Khảo sát/phỏng vấn | Google Forms, Typeform; gọi điện trực tiếp | Với khách bỏ đi, ưu tiên phỏng vấn trực tiếp |

### 5.2. Mẫu "Hồ sơ Pivot" (copy sử dụng)

```
HỒ SƠ QUYẾT ĐỊNH PIVOT - [Tên doanh nghiệp] - Ngày: ____
1. GIẢ THUYẾT BAN ĐẦU (khách, vấn đề, giải pháp, kênh, cách thu tiền):
2. CHỈ SỐ HÀNH ĐỘNG & NGƯỠNG ĐÃ KÝ TRƯỚC (kèm ngày ký, người ký):
3. DỮ LIỆU THỰC TẾ (khoảng thời gian, cỡ mẫu, khoảng tin cậy):
4. GIẢ THUYẾT NÀO ĐÚNG / SAI?
5. LOẠI PIVOT ỨNG VIÊN (bảng 2.1.2) + LÝ DO:
6. TÀI SẢN HỌC TẬP GIỮ LẠI (khách, đội, công nghệ, thương hiệu):
7. RUNWAY: cash, net burn, dự phòng đóng cửa, số thí nghiệm k:
8. CHI PHÍ PIVOT (đầu tư + doanh thu mất trong quá độ):
9. PHÁP LÝ / TỔ CHỨC CẦN XỬ LÝ (bảng 2.7.1):
10. TIÊU CHÍ MỚI (ngưỡng tiếp tục / dừng / hạn):
11. QUYẾT ĐỊNH: [ ] Persevere  [ ] Pivot: loại ____  [ ] Shutdown
12. NGƯỜI CHỊU TRÁCH NHIỆM / NGÀY HỌP TIẾP:
```

### 5.3. Công thức Google Sheets (chưa chạy thử trong phiên này; kiểm tra lại trước khi dùng)

| Mục đích | Công thức (giả sử ô B1=Cash, B2=Chi phí tháng, B3=Doanh thu tháng, B4=Dự phòng (tháng), B5=Chu kỳ (tuần)) |
|----------|-------------------------------------------------------------------------------------------------------------|
| Net burn | `=B2-B3` |
| Runway | `=B1/(B2-B3)` |
| Số thí nghiệm khả thi $k$ | `=FLOOR(((B1/(B2-B3))-B4)*4.345/B5,1)` |
| $P(\ge 1)$ với xác suất $p$ ở B6 | `=1-(1-B6)^FLOOR(((B1/(B2-B3))-B4)*4.345/B5,1)` |
| Khoảng tin cậy Wilson (cận dưới, x ở B7, n ở B8) | `=((B7/B8)+1.96^2/(2*B8)-1.96*SQRT((B7/B8)*(1-B7/B8)/B8+1.96^2/(4*B8^2)))/(1+1.96^2/B8)` |
| BEP khách/ngày | `=Opex/((1-GVHB)*GiaTriDon*30)` |

### 5.4. Mẫu "Kill criteria / Tripwire" (viết ở đầu chu kỳ)

| Tripwire | Ngưỡng | Hành động tự động |
|----------|--------|-------------------|
| Runway khả dụng < 3 tháng | Tính hằng tháng | Họp quyết định trong 7 ngày |
| 2 chu kỳ liên tiếp không đạt ngưỡng | Theo hồ sơ tiêu chí | Bắt buộc họp pivot-hay-persevere |
| Retention tháng 3 < 10% và rơi về 0 | Cohort mới nhất | Không đổ thêm tiền marketing |
| Tiền mặt < 3 tháng chi phí cố định | Hằng tuần | Dừng chi đầu tư mới; chuẩn bị kịch bản kết thúc |
| Đồng sáng lập/người chủ chốt tuyên bố rút | Ngay lập tức | Mở cuộc họp thỏa thuận cổ đông |

---

## VI. Bài tập thực hành

**Bài 1 (Runway và $k$).** Một cửa hàng có tiền mặt 360 triệu, chi phí 90 triệu/tháng, doanh thu 30 triệu/tháng. Dự phòng đóng cửa 2 tháng burn, mỗi chu kỳ thử nghiệm kéo dài 3 tuần. (a) Tính net burn và runway. (b) Tính $k$. (c) Nếu xác suất mỗi thí nghiệm thành công là 20%, xác suất có ít nhất một thành công là bao nhiêu?

**Đáp án**: (a) Net burn = 90 − 30 = **60** triệu/tháng; runway = 360/60 = **6** tháng. (b) $k=\lfloor (6-2)\times4{,}345/3\rfloor=\lfloor 5{,}79\rfloor=\mathbf{5}$. (c) $1-0{,}8^5=\mathbf{0{,}672}$ (≈ 67,2%). *(Đã kiểm bằng Python.)*

**Bài 2 (Ngưỡng và khoảng tin cậy).** Ngưỡng chuyển đổi đặt trước là 5%. Sau 4 tuần: (i) 30/1.000 truy cập chuyển đổi; (ii) 40/1.000; (iii) 55/1.000. Với khoảng tin cậy Wilson 95%, trường hợp nào bạn có thể nói "chắc chắn dưới 5%"?

**Đáp án**: (i) 3,0%, Wilson = **[2,11%; 4,25%]** → **dưới 5%**: đủ bằng chứng dưới ngưỡng. (ii) 4,0%, CI = **[2,95%; 5,40%]** → **chứa 5%**, chưa kết luận; cần thêm dữ liệu. (iii) 5,5%, CI = **[4,25%; 7,09%]** → chứa 5%, không thể nói dưới ngưỡng (điểm ước lượng còn trên ngưỡng). *(Đã kiểm bằng Python.)*

**Bài 3 (Pha loãng).** Pivot cần 1,5 tỷ đồng; định giá pre-money 6 tỷ; sau vòng bạn muốn cấp ESOP 8% (tính trên cổ phần sau vòng). Founder ban đầu sở hữu 100%. Tính phần trăm của nhà đầu tư và của founder.

**Đáp án**: tỷ lệ nhà đầu tư $=1{,}5/(6+1{,}5)=\mathbf{20\%}$; founder sau vòng $=\mathbf{80\%}$; sau ESOP 8%: $80\%\times0{,}92=\mathbf{73{,}6\%}$. *(Đã kiểm bằng Python.)*

**Bài 4 (Phân loại pivot).** Phân loại và giải thích: (a) Một ứng dụng quản lý nhiều thứ, người dùng chỉ dùng chức năng ghi chú, đội chuyển sang chỉ bán ứng dụng ghi chú. (b) Một cửa hàng đồ gỗ bán cho gia đình, sau đó chuyển bán cho khách sạn mini. (c) Một công ty bán phần mềm một lần chuyển sang thuê bao tháng. (d) Một đội chuyển từ chạy quảng cáo trả tiền sang xây cộng đồng giới thiệu.

**Đáp án**: (a) **Zoom-in** (một tính năng thành cả sản phẩm). (b) **Phân khúc khách** (customer segment), có thể kéo theo thay đổi *kiến trúc kinh doanh* (đơn lớn, biên khác). (c) **Thu giá trị** (value capture). (d) **Động cơ tăng trưởng** (paid → viral/sticky). *Lưu ý*: nhiều pivot thực tế pha trộn các loại.

**Bài 5 (Chi phí chìm).** Một quán đã chi 800 triệu fit-out. Phương án A: giữ nguyên, lỗ 10 triệu/tháng trong 12 tháng tới. Phương án B: pivot, chi 60 triệu đầu tư, 2 tháng quá độ lỗ 20 triệu/tháng, sau đó lãi 8 triệu/tháng trong 10 tháng còn lại. So sánh dòng tiền 12 tháng (không chiết khấu). 800 triệu có ảnh hưởng không?

**Đáp án**: A = −10×12 = **−120** triệu; B = −60 − 2×20 + 10×8 = **−20** triệu; B hơn A **100** triệu. 800 triệu **không** xuất hiện trong phép so sánh vì đã chi dù chọn A hay B. Với bài toán thật, cần chiết khấu và kiểm tra giả định lãi 8 triệu/tháng (mục 3.4 cho thấy giả định đó cần thí điểm). *(Đã kiểm bằng Python.)*

**Bài 6 (Họp pivot).** Viết hồ sơ tiêu chí (bảng 2.4.2) cho một quán trà sữa muốn thử bán thêm "set ăn trưa" cho dân văn phòng. Nêu ít nhất: giả thuyết, chỉ số hành động, ngưỡng thành công, ngưỡng dừng, hạn, ngân sách tối đa, người quyết định. *Gợi ý đáp án*: giả thuyết "≥ 20 đơn set ăn trưa/ngày sau 6 tuần với biên đóng góp ≥ 35%"; ngưỡng dừng "< 10 đơn/ngày hoặc biên < 25%"; ngân sách 10 triệu; người quyết định gồm chủ và một cố vấn ngoài.

**Bài 7 (Thảo luận).** (a) Vì sao nói "Startup Genome gợi ý pivot 1-2 lần tốt hơn" không đủ để quyết định pivot? (b) Vì sao Quibi đóng cửa và hoàn lại khoảng 350 triệu USD có thể được xem là kết thúc có trách nhiệm, dù sản phẩm thất bại? *Gợi ý*: (a) tương quan không phải nhân quả; mẫu startup web sớm; thiên lệch người sống sót; Blank đã nêu phương pháp lỏng. (b) giữ lại phần vốn chưa dùng cho nhà đầu tư thay vì đốt tiếp hoặc đẩy vào nợ; nhưng cần lưu ý đánh giá mức độ đầy đủ khi không có dữ liệu nội bộ.

---

## PHỤ LỤC: CHECKLIST PIVOT TỔNG HỢP

**A. Trước khi nghĩ đến pivot**
- □ Đã có **giả thuyết viết ra** và **tiêu chí đặt trước (ký, ghi ngày)**?
- □ Đã xem **chỉ số hành động** (chuyển đổi, retention theo cohort, doanh thu lặp lại), không chỉ chỉ số hư danh?
- □ Cỡ mẫu đủ? Đã tính **khoảng tin cậy** thay vì chỉ trung bình?
- □ Đã thử **biến thể khác bản chất** (không chỉ chỉnh màu/nút/giảm giá nhẹ)?
- □ Đã loại trừ yếu tố mùa vụ/khuyến mãi bất thường?

**B. Chẩn đoán**
- □ Xác định **vế nào của giả thuyết sai** (khách, nhu cầu, giải pháp, giá, kênh, kinh tế đơn vị)?
- □ Chọn **loại pivot** từ bảng 2.1.2 và nêu **cái giữ, cái đổi**?
- □ Có **nhóm khách yêu thích** để zoom-in thay vì bỏ hết?
- □ Đã phỏng vấn **khách bỏ đi**, không chỉ khách ở lại?

**C. Tài chính**
- □ Tính **net burn, runway, runway khả dụng (trừ dự phòng đóng cửa), $k$**?
- □ Tính **chi phí pivot** (đầu tư + doanh thu mất trong quá độ)?
- □ Tính **BEP** của mô hình mới và **độ nhạy** của hai biến chính?
- □ Nếu cần vốn mới: tính **pha loãng**, hiểu điều khoản (anti-dilution, thanh lý ưu tiên)?
- □ **Bỏ qua chi phí chìm** khi so sánh phương án?

**D. Con người và quản trị**
- □ Cuộc họp có **người ngoài** và **người phản biện**; có **pre-mortem**?
- □ Quyết định có **ba lựa chọn** (persevere/pivot/shutdown) được xét nghiêm túc?
- □ Có **tripwire** tự kích hoạt họp?
- □ Đã chuẩn bị **thông báo cho đội** (ai ở lại, vai trò mới, tiêu chí mới)?

**E. Pháp lý và tổ chức (cần đối chiếu văn bản hiện hành)**
- □ Thỏa thuận cổ đông/đầu tư: có điều khoản cần chấp thuận khi đổi hướng, sử dụng vốn?
- □ Điều lệ, đăng ký ngành nghề, giấy phép (ngành có điều kiện)?
- □ Hợp đồng lao động, khách hàng, nhà cung cấp, thuê mặt bằng: điều khoản chấm dứt/điều chỉnh?
- □ Sở hữu trí tuệ (nhãn hiệu, tên miền, mã nguồn) phù hợp hướng mới?
- □ Dữ liệu cá nhân: mục đích mới có phù hợp mục đích đã thông báo/đồng ý (Luật 91/2025/QH15, NĐ 356/2025/NĐ-CP: cần đối chiếu)?
- □ Thuế, kế toán, tài sản cố định, hàng tồn, ưu đãi gắn với ngành cũ?

**F. Nếu chọn shutdown**
- □ Đã đánh giá **khả năng thanh toán** và chọn đúng đường (giải thể, phục hồi, phá sản - Luật 142/2025/QH15, cần đối chiếu)?
- □ Lương, bảo hiểm, trợ cấp, thuế, nhà cung cấp theo **thứ tự và thời hạn luật định**?
- □ Thông báo khách hàng, hoàn tiền, xử lý dữ liệu, bán/chuyển IP?
- □ Viết **post-mortem** và cảm ơn đội?

**G. Bảng công thức/chỉ số tổng hợp**

| Chỉ số | Công thức | Ý nghĩa/ghi chú |
|--------|-----------|-----------------|
| Net burn | $\text{Chi phí} - \text{Doanh thu}$ | Tiền mặt hao mỗi tháng |
| Runway | $\text{Cash}/\text{Net burn}$ | Số tháng còn sống |
| Số thí nghiệm khả thi | $k=\lfloor(\text{Runway}-R_{dp})\times4{,}345/\text{chu kỳ (tuần)}\rfloor$ | $R_{dp}$ = dự phòng đóng cửa |
| Xác suất ≥ 1 thành công | $1-(1-p)^k$ | Giả định độc lập |
| Số thí nghiệm cho 80% | $\lceil\ln(0{,}2)/\ln(1-p)\rceil$ | |
| Wilson CI (tỷ lệ) | $\dfrac{\hat p+\frac{z^2}{2n}\pm z\sqrt{\frac{\hat p(1-\hat p)}{n}+\frac{z^2}{4n^2}}}{1+\frac{z^2}{n}}$ | $z=1{,}96$ cho 95% |
| Retention có "phẳng" | $r(t)=L+(1-L)e^{-kt}$ | $L$ = mức phẳng dài hạn |
| BEP khách/ngày | $\dfrac{\text{Opex tháng}}{(1-\text{GVHB})\times\text{Giá trị đơn}\times30}$ | Điểm hòa vốn EBITDA |
| Tỷ lệ nhà đầu tư mới | $I/(V_{pre}+I)$ | Pha loãng |
| Founder sau ESOP | $(1-\frac{I}{V_{post}})\times(1-e)$ | $e$ = % ESOP trên post-money |
| LTV/CAC | xem [`2/03`](../2-marketing-management/03-customer-life-time-value.md) | ≥ 3 là ngưỡng thường dùng; không phải quy luật |

---

*Tài liệu tham khảo: Ries, E. (2011), *The Lean Startup* (Crown Business; 10 loại pivot, chương "Pivot (or Persevere)"; diễn giải ở đây cần đối chiếu sách gốc); Blank, S. (2005), *The Four Steps to the Epiphany*; Blank, S. & Dorf, B. (2012), *The Startup Owner's Manual*; Startup Genome (2011), *Startup Genome Report* (xem [Fortune, 31/5/2011](https://fortune.com/2011/05/31/the-startup-genome-project) và [bản gốc](https://cdn.startupgenome.com/sites/62c58b4d00b3f50043b92724/content_entry62c58c4b00b3f50043b92770/62c59def61a37b0042c28e59/files/Startup_Genome_-_Why_Startups_Succeed.pdf)); CB Insights (2014), phân tích 101 post-mortem của startup (số liệu 42% qua Fortune/Inc., cần đối chiếu); Staw, B. (1976), "Knee-deep in the big muddy"; Arkes, H. & Blumer, C. (1985), "The psychology of sunk cost"; Kahneman, D. & Tversky, A. (1979), "Prospect Theory"; Klein, G. (2007), "Performing a project premortem" (cần đối chiếu); TechCrunch, "A Pivotal Pivot" (8/11/2010); Wikipedia, "Timeline of Instagram"; Fortune (10/2014) về Kevin Systrom; Fast Company và NBC News về Odeo/Twitter; Vice/Motherboard về YouTube; Wikipedia về Slack Technologies và Tobias Lütke; CBS News, Variety, Deadline, NBC News, Yahoo Finance về Quibi; Hollywood Reporter, NBC News về MoviePass; Forbes Việt Nam, VnExpress, Genk, Cafebiz, UpYouth về MoMo; Luật Phục hồi, phá sản số 142/2025/QH15 (Công báo Chính phủ, Thư viện Pháp luật), Luật Doanh nghiệp 59/2020/QH14 và 76/2025/QH15, Luật Đầu tư 143/2025/QH15, Luật 91/2025/QH15 và NĐ 356/2025/NĐ-CP (cần đối chiếu toàn văn); các file trong repo: `9-business-law-and-ethics/02-corporate-law.md`, `07-data-privacy.md`, `10-data-analytics-and-business-intelligence/08-ab-testing.md`. Tra cứu ngày 22/12/2026; nguồn thứ cấp, chưa đối chiếu bản gốc từng trích dẫn.*
