# 05. Product-Market Fit (Sự phù hợp sản phẩm - thị trường) - Khi thị trường "kéo" sản phẩm ra khỏi startup

> **Mục tiêu**: Hiểu PMF là gì (và không phải là gì), biết đo PMF bằng cả tín hiệu định tính lẫn con số (khảo sát Sean Ellis, đường cong giữ chân theo cohort, NPS, tăng trưởng hữu cơ, unit economics), tránh scale quá sớm, và áp dụng cách đo này cho cả doanh nghiệp nhỏ truyền thống tại Việt Nam.

**Liên kết trong thư mục này**: vòng lặp thực nghiệm nằm ở [01 Lean Startup](./01-lean-startup.md) và [04 MVP](./04-mvp-minimum-viable-product.md); khi PMF không đến thì xem [07 Pivot](./07-pivot.md); sau PMF mới nói chuyện tăng trưởng ở [06 Growth Hacking](./06-growth-hacking.md) và gọi vốn ở [08 Gọi vốn khởi nghiệp](./08-startup-funding.md). Không chép lại các nội dung đó ở đây.

> **Lưu ý**: Mọi số liệu "giả lập" trong tài liệu được gắn nhãn *giả định minh họa* và sinh bằng mã có seed cố định. Số liệu thật của công ty/nghiên cứu có nguồn ở cuối tài liệu và ghi rõ chỗ nào chưa kiểm chứng gốc. Đây là tài liệu học tập, không phải tư vấn pháp lý hay đầu tư.

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần (định tính, Ellis test, retention/cohort, NPS, k-factor, unit economics, PMF engine, Olsen, PMF nhiều tầng, mất PMF, premature scaling, sai lầm, phê bình)
- III. Case Studies thực tế (Superhuman, Slack, Airbnb; Webvan, Quibi; Mio Việt Nam; SME giả định "Rang Nhà")
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist & bảng công thức

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà PMF giải quyết

Hầu hết startup không chết vì làm sản phẩm tệ về kỹ thuật, mà vì làm ra thứ **không đủ nhiều người cần đến mức sẵn sàng trả tiền, quay lại và giới thiệu**. Phân tích hậu kiểm của CB Insights trên các bài "post-mortem" do chính founder viết cho thấy "không có nhu cầu thị trường" thường đứng đầu danh sách (xem 1.2 để biết con số và hạn chế của nó).

PMF trả lời câu hỏi nền tảng trước mọi quyết định tốn tiền (thuê người, chạy quảng cáo, mở chi nhánh, gọi vốn):

> "Có một nhóm khách hàng đủ lớn, thật sự cần sản phẩm này, đến mức nếu mất nó họ sẽ khó chịu - và việc đó lặp lại được, không phụ thuộc vào việc ta ép bán?"

Nếu chưa, mọi đồng chi cho tăng trưởng đều là đổ nước vào thùng thủng: khách vào rồi đi (churn cao), CAC không thu hồi được. Nếu đã có, tăng trưởng trở nên **"rẻ"** hơn rõ rệt vì có truyền miệng, giữ chân và khả năng lặp lại.

### 1.2. Nguồn gốc và những thuật ngữ hay bị gán nhầm

| Mốc | Ai | Nội dung (đã tra) |
|---|---|---|
| Trước 2007 | Andy Rachleff | Nhiều nguồn cho rằng Rachleff là người đặt ra thuật ngữ "product/market fit"; Andreessen gọi ý tưởng này là "Rachleff's Corollary of Startup Success" trong bài của mình. |
| 25/06/2007 | Marc Andreessen | Bài "The only thing that matters" (phần 4 của series hướng dẫn startup, lưu ở pmarchive.com). Định nghĩa thường trích: PMF là ở trong một thị trường tốt với một sản phẩm thỏa mãn được thị trường đó. Ý chính: trong thị trường tốt, khách hàng "kéo" sản phẩm ra khỏi startup. |
| 2005-2013 | Steve Blank | Customer Development: "tìm kiếm" mô hình kinh doanh lặp lại trước khi "thực thi" (xem 1.4 và [01 Lean Startup](./01-lean-startup.md)). Blank có tên trong danh sách tác giả/cộng tác của báo cáo Startup Genome (2011) theo nguồn tra cứu. |
| 2010 | Sean Ellis | Bài "How to Measure Product-Market Fit" (theo các nguồn thứ cấp); ngưỡng "40% rất thất vọng" rút từ việc đối chiếu khoảng 100 startup. |
| 2011 | Startup Genome (Marmer, Herrmann, Dogrultan, Berman) | Báo cáo "Why Startups Fail: Premature Scaling": dữ liệu Blackbox/Startup Genome Compass, hơn 3.200 startup công nghệ tăng trưởng cao; nhóm tác giả kết luận scale sớm là nguyên nhân hàng đầu. |
| 2015 | Dan Olsen | "The Lean Product Playbook", đưa ra Kim tự tháp PMF 5 tầng. |
| ~2017-2018 | Rahul Vohra (Superhuman) | "How Superhuman built an engine to find product-market fit" (First Round Review): dùng khảo sát Ellis làm chỉ số có thể tối ưu hóa. |
| 2019 | a16z | Bài "Product-user fit comes before product-market fit" (16/09/2019): tách "khớp với người dùng" khỏi "khớp với thị trường" (tác giả cần đối chiếu tại nguồn). |

**Cảnh báo về số liệu hay trích**:
- **Ngưỡng 40%**: nguồn gốc là quan sát thực nghiệm của Ellis trên khoảng 100 startup. Các bài thứ cấp lặp lại con số, nhưng **không tìm được bộ dữ liệu gốc công khai**. Nên coi 40% là *heuristic* chứ không phải định luật.
- **"42% startup thất bại vì không có nhu cầu thị trường"** (CB Insights): đến từ phân tích khoảng 101 bài post-mortem (2014), cỡ mẫu nhỏ, nguồn là founder tự báo cáo (thiên lệch lựa chọn và thiên lệch gán lỗi). Các phiên bản sau của CB Insights cho số khác (ví dụ khoảng 35% trên 111 bài, đứng sau hết tiền 38%; bản 2017 lại 42% và hết tiền 29%, theo bài thứ cấp). Dùng như **dấu hiệu định hướng**, không phải tỷ lệ thật của quần thể startup.
- **"Premature scaling 70%"**: Startup Genome nói thiếu cân bằng/scale sớm xuất hiện ở khoảng 70% startup trong bộ dữ liệu của họ. Một số báo chí đưa 74% hay gắn với tỷ lệ thất bại 90%; bản gốc chưa được tôi đối chiếu trực tiếp nên **ghi là "chưa kiểm chứng bản gốc"** (xem 2.10).

### 1.3. PMF là gì, và không phải là gì

**Định nghĩa làm việc** trong tài liệu này: PMF đạt được khi (1) có một **phân khúc rõ ràng**, (2) sản phẩm giải quyết một nhu cầu **đủ đau**, (3) phân khúc đó **giữ chân** (retention đi ngang ở mức dương), (4) có **tăng trưởng không phụ thuộc hoàn toàn vào trả tiền** (truyền miệng/giới thiệu), và (5) **unit economics** có đường đến lãi.

| Là PMF | Không phải PMF |
|---|---|
| Khách tự tìm đến, hỏi mua, giới thiệu | Có vài khách đầu tiên do người quen ủng hộ |
| Retention của cohort đi ngang ở mức > 0 | Doanh thu tăng nhưng mỗi cohort đều rơi về 0 |
| Sản phẩm bán được ở giá niêm yết | Bán được nhờ giảm giá sâu/tặng quà |
| Nhóm khách mục tiêu hẹp, rõ | "Ai cũng cần" |
| Quá trình lặp: có thể đo, cải thiện | Cảm giác chủ quan "mọi người đều thích" |

### 1.4. Vị trí của PMF trong hành trình startup

```
  TÌM KIẾM (Search)                              THỰC THI (Execute)
  ┌─────────────────────────────────────┐        ┌──────────────────────────┐
  │ Vấn đề → Giải pháp → MVP → Học      │  PMF   │ Scale: bán hàng, marketing│
  │ (Lean Startup 01, MVP 04, Pivot 07) │ ─────► │ tuyển dụng, mở rộng       │
  └─────────────────────────────────────┘ cổng   │ (Growth 06, Funding 08)   │
        Dòng tiền = Runway, không phải lợi nhuận  └──────────────────────────┘
        Sai lầm kinh điển: vượt "cổng" trước khi PMF = premature scaling
```

Steve Blank mô tả hai pha: **tìm kiếm** một mô hình lặp lại và có thể mở rộng, rồi mới **thực thi** nó. PMF chính là "cổng chuyển pha". Eric Ries đặt trong Lean Startup câu hỏi tương tự: "pivot hay kiên trì" dựa trên bằng chứng học được (xem [01](./01-lean-startup.md) và [07](./07-pivot.md)).

### 1.5. Bảng thuật ngữ

| Thuật ngữ | Nghĩa ngắn gọn |
|---|---|
| Cohort | Nhóm khách cùng bắt đầu trong một kỳ (ví dụ tháng 1) |
| Retention (giữ chân) | % khách của cohort còn hoạt động ở kỳ $t$ |
| Churn | % khách rời đi trong kỳ |
| Flattening | Đường retention ngừng dốc xuống, đi ngang |
| Ellis score | % người khảo sát trả lời "rất thất vọng" nếu không còn sản phẩm |
| NPS | Net Promoter Score: % Promoters (9-10) trừ % Detractors (0-6) |
| k-factor | Số khách mới trung bình do mỗi khách cũ tạo ra |
| CMGR | Compound Monthly Growth Rate, tăng trưởng gộp theo tháng |
| LTV, CAC | Giá trị vòng đời khách, chi phí có được khách (xem [CLV](../2-marketing-management/03-customer-life-time-value.md)) |
| Magic number | Hiệu suất bán hàng-marketing của doanh nghiệp SaaS |
| Premature scaling | Mở rộng (người, chi tiêu, kênh) trước khi có PMF |

---

## II. Chi tiết từng thành phần

### 2.1. Tín hiệu định tính: "thị trường kéo"

Andreessen mô tả cảm giác khi chưa có PMF là "mọi thứ chậm, bán khó, khách không hiểu", còn khi đã có PMF là "khách mua nhanh hơn ta sản xuất kịp, máy chủ quá tải, nhân viên không kịp đón". Đó là mô tả mang tính **trải nghiệm**, hữu ích nhưng dễ bị ngộ nhận (bias xác nhận). Các tín hiệu có thể quan sát được, để hỏi lại bằng số:

| Tín hiệu | Cách kiểm tra bằng số | Nguy cơ sai lệch |
|---|---|---|
| Khách tự tìm đến, hỏi mua | % khách đến từ truyền miệng/tìm kiếm trực tiếp | Chỉ vài người thân/nhóm bạn |
| Khách phàn nàn khi sản phẩm gián đoạn | Tin nhắn/khiếu nại khi hết hàng/lỗi | Một khách "to tiếng" ≠ nhiều khách |
| Khách đòi tính năng thay vì hỏi "để làm gì" | Phân loại phản hồi (xin thêm vs. không hiểu) | Khách tốt nhất chưa chắc đại diện |
| Bán được ở giá niêm yết | Tỷ lệ chuyển đổi không cần giảm giá | Giảm giá ẩn (tặng kèm, hoa hồng) |
| Cohort đi ngang | Bảng retention theo tháng | Cỡ cohort nhỏ, nhiễu |

**Nguyên tắc**: tín hiệu định tính để **sinh giả thuyết**, con số để **kiểm chứng**. Cả hai cần song song.

### 2.2. Sean Ellis test: "40% rất thất vọng"

#### 2.2.1. Vấn đề nó giải quyết và nguồn gốc

Retention và doanh thu là **chỉ báo trễ**: phải chờ vài tháng mới có số. Ellis (người sau này gắn với thuật ngữ growth hacking, xem [06](./06-growth-hacking.md)) cần một **chỉ báo sớm** để quyết định có nên đầu tư vào tăng trưởng hay không. Ông hỏi người dùng một câu duy nhất và so kết quả của khoảng 100 startup: các công ty có tăng trưởng bền vững hầu như đều có **trên 40%** người dùng trả lời "rất thất vọng" nếu không còn sản phẩm; nhóm gặp khó thường dưới 40%. Lưu ý: dữ liệu gốc không công bố nên đây là **quan sát heuristic**; tương quan chưa chứng minh nhân quả.

#### 2.2.2. Cách thực hiện

**Câu hỏi cốt lõi** (tiếng Anh gốc: *"How would you feel if you could no longer use [product]?"*):
- Rất thất vọng (Very disappointed)
- Hơi thất vọng (Somewhat disappointed)
- Không thất vọng (Not disappointed - it isn't really that useful)
- (Tùy chọn) Tôi không dùng nữa

**Bốn câu bổ sung (theo mô hình Vohra)**: (1) Bạn sẽ dùng sản phẩm thay thế nào nếu không có nó? (2) Lợi ích chính bạn nhận được là gì? (3) Bạn nghĩ ai sẽ hưởng lợi nhiều nhất? (4) Ta nên cải thiện điều gì để phục vụ bạn tốt hơn?

**Chọn đúng người trả lời** (rất quan trọng):
- Người đã **trải nghiệm phần cốt lõi** của sản phẩm (đã dùng ít nhất vài lần).
- Dùng gần đây (ví dụ trong 2 tuần qua) để ký ức còn mới.
- Không chỉ hỏi người "yêu sản phẩm" (thiên lệch sống sót); gồm cả người dùng nhẹ.
- Hỏi qua email/tin nhắn có trả lời bắt buộc ngắn, không có mồi giảm giá để tránh bị lệch.

#### 2.2.3. Cỡ mẫu và khoảng tin cậy (tính bằng mã)

Điểm số là một **tỷ lệ mẫu**, nên có sai số. Dùng khoảng tin cậy **Wilson** (ổn hơn xấp xỉ chuẩn khi $n$ nhỏ):

$$\hat{p}=\frac{k}{n},\qquad \text{Wilson}=\frac{\hat{p}+\dfrac{z^2}{2n}\pm z\sqrt{\dfrac{\hat{p}(1-\hat{p})}{n}+\dfrac{z^2}{4n^2}}}{1+\dfrac{z^2}{n}}$$

Cỡ mẫu để đạt sai số biên $m$ (xấp xỉ chuẩn): $n=\dfrac{z^2\,p(1-p)}{m^2}$.

**Kết quả đã chạy** (mã ở mục 2.6.5):

| $k/n$ | Điểm | CI 95% (Wilson) | Đọc kết quả |
|---|---|---|---|
| 11/50 | 22,0% | 12,8% - 35,2% | Dưới 40% rõ ràng (cả khoảng) |
| 20/50 | 40,0% | 27,6% - 53,8% | **Không kết luận được**: khoảng bao trọn 40% |
| 40/100 | 40,0% | 30,9% - 49,8% | Vẫn mơ hồ ở $n=100$ |
| 48/120 | 40,0% | 31,7% - 48,9% | Gần ngưỡng, chưa chắc |
| 70/200 | 35,0% | 28,7% - 41,8% | Có thể nhỏ hơn 40%, chưa chắc |
| 58/100 | 58,0% | 48,2% - 67,2% | Trên 40% khá chắc chắn |

**Sai số biên và cỡ mẫu ($p=0{,}4$)**: ±10 điểm cần $n\approx 93$; ±7,5 điểm cần $n\approx 164$; ±5 điểm cần $n\approx 369$.

**Rủi ro "đo sớm với mẫu nhỏ"**: nếu mức thật là 33% (chưa đạt), xác suất mẫu cho ra ≥ 40% là 32,7% ở $n=20$; 26,3% ở $n=30$; 18,3% ở $n=50$; 8,5% ở $n=100$; 2,2% ở $n=200$. Nghĩa là với mẫu 20-30 người, cứ **3-4 lần khảo sát thì 1 lần** ta tưởng nhầm đã có PMF.

**Hệ quả thực hành**: không nói "đạt 40%" từ 15-20 phản hồi. Báo cáo kèm **khoảng tin cậy**; nếu khoảng bao trùm 40% thì coi là "chưa kết luận" và thu thêm dữ liệu. Với SME có ít khách, hãy hỏi **toàn bộ** khách hàng thường xuyên thay vì lấy mẫu.

#### 2.2.4. Giới hạn của Ellis test

1. Hỏi **cảm xúc giả định**, không phải hành vi. Người ta nói "rất thất vọng" nhưng không trả tiền.
2. Không có ngưỡng "ma thuật": 40% từ đối chiếu của một người, cỡ mẫu ~100 và không công bố dữ liệu.
3. Phụ thuộc **ai** được hỏi: hỏi khách trung thành thì điểm cao ảo.
4. Với sản phẩm theo mùa/mua hiếm (nội thất, cưới hỏi), "thất vọng khi mất" có ý nghĩa khác.
5. Phải đi cùng retention và số tiền thực thu. Tài liệu này dùng Ellis như **một phần** của bảng điểm, không phải phán quyết.

### 2.3. Retention theo cohort và "đường cong phẳng" (flattening)

#### 2.3.1. Vì sao cohort, không phải tổng số khách?

Nếu chỉ nhìn "tổng khách hoạt động", ta bị đánh lừa: khách mới vào nhiều che lấp việc khách cũ bỏ đi (một cái xô thủng vẫn đầy nếu vòi chảy đủ mạnh). Phân tích cohort tách từng nhóm khách theo thời điểm bắt đầu và theo dõi họ riêng. Đây là điều **retention curve** cho thấy: một sản phẩm có PMF có đường cong **dốc xuống rồi đi ngang** ở mức dương; sản phẩm chưa có PMF thì đường cong **tiếp tục tiến về 0**.

```
 Retention %
 100 ┤●
     │ ╲
  60 ┤  ●╲
     │     ╲___            Có PMF: đi ngang ở ~35% (flattening)
  35 ┤         ●─●─●─●
     │
  10 ┤   ●╲
     │       ╲●╲__         Chưa PMF: tiếp tục trôi về 0
   0 ┼────────────────●──► Tháng kể từ khi đăng ký
      0  1  2  3  4  5  6
```

#### 2.3.2. Công thức

- Retention kỳ $t$ của cohort $c$: $R_{c,t}=\dfrac{N_{c,t}}{N_{c,0}}$
- Churn kỳ $t$: $\text{churn}_{c,t}=1-\dfrac{N_{c,t}}{N_{c,t-1}}$
- "Phẳng" khi churn kỳ muộn tiến về gần 0 (ví dụ dưới 2-3%/tháng với sản phẩm thuê bao) và **các cohort mới không tệ hơn cohort cũ** (cải thiện cohort-over-cohort).

#### 2.3.3. Ví dụ dữ liệu giả lập (seed 505) - *giả định minh họa*

6 cohort tháng, đường cong "thật" sinh bằng $R(m)=0{,}32+0{,}68\,e^{-0{,}9m}$, rồi lấy mẫu nhị thức (mã ở 2.6.5).

| Cohort | M0 | M1 | M2 | M3 | M4 | M5 | M6 |
|---|---|---|---|---|---|---|---|
| C1 | 180 | 118 | 80 | 72 | 68 | 65 | 64 |
| C2 | 210 | 134 | 98 | 83 | 76 | 74 | - |
| C3 | 200 | 121 | 98 | 77 | 68 | - | - |
| C4 | 240 | 151 | 98 | 81 | - | - | - |
| C5 | 260 | 154 | 107 | - | - | - | - |
| C6 | 280 | 167 | - | - | - | - | - |

Retention % (tính $N/N_0$): C1 = 100 → 65,6 → 44,4 → 40,0 → 37,8 → 36,1 → 35,6. Churn tháng của C1: 34,4%; 32,2%; 10,0%; 5,6%; 4,4%; 1,5%. **Đọc**: churn giảm dần từ 34% xuống 1,5%, đường cong đi ngang quanh 35-36% → **dấu hiệu PMF với phân khúc này**. Đối chiếu một cohort "không PMF" (200 khách, cùng seed): 200 → 135 → 78 → 55 → 37 → 22 → 14, tức 100% → 67,5% → 39,0% → 27,5% → 18,5% → 11,0% → 7,0%, **không có điểm uốn**.

#### 2.3.4. Những chỗ dễ nhầm

- **Định nghĩa "hoạt động"**: đăng nhập vs. dùng tính năng cốt lõi vs. mua hàng. Chọn hành vi phản ánh **giá trị**, không phải "mở app".
- **Cohort nhỏ** sẽ nhiễu: dùng khoảng tin cậy.
- **Retention theo doanh thu** (net revenue retention) khác retention theo số khách: có thể > 100% nếu khách cũ chi thêm (xem Slack ở III).
- **Nhóm phù hợp**: retention tổng thể có thể thấp nhưng **một phân khúc** thì cao (xem mục 2.7, 2.9). Phân tích theo phân khúc trước khi kết luận "không có PMF".

### 2.4. NPS (Net Promoter Score)

Do Fred Reichheld (Bain & Company) đề xuất, công bố trên Harvard Business Review năm 2003 ("The One Number You Need to Grow" - cần đối chiếu số trang). Câu hỏi: "Khả năng bạn giới thiệu [sản phẩm] cho bạn bè/đồng nghiệp, từ 0 đến 10?"

$$\text{NPS}=\%\text{Promoters}\,(9\text{-}10)-\%\text{Detractors}\,(0\text{-}6)$$

| Điểm | Phân loại |
|---|---|
| 9-10 | Promoters |
| 7-8 | Passives (không tính) |
| 0-6 | Detractors |

**Vai trò với PMF**: NPS bắt "ý định giới thiệu" nên gần với truyền miệng hơn Ellis ("tiếc nuối"). **Giới hạn**: (1) ý định ≠ hành vi giới thiệu; (2) khác biệt văn hóa trả lời (người Việt Nam, Nhật hay chấm giữa thang); (3) không có mốc PMF phổ quát, chỉ so với **chính mình theo thời gian** hoặc đối thủ cùng ngành. Dùng NPS như chỉ báo phụ, đi cùng Ellis và retention.

### 2.5. Tăng trưởng hữu cơ và k-factor

**K-factor** (hệ số lan truyền):

$$k=i\times c$$

$i$ = số lời mời/giới thiệu trung bình mỗi khách gửi đi, $c$ = tỷ lệ lời mời chuyển thành khách mới. Nếu $k<1$ mỗi lượt "hạt giống" chỉ tạo thêm một lượng giảm dần; nếu $k>1$ tăng trưởng tự duy trì (lan truyền "virus").

**Ví dụ** ($i=2{,}4$ lời mời, $c=12\%$): $k=0{,}288$. Với $k<1$, tổng khách sinh ra từ 1.000 khách "hạt giống" qua nhiều vòng là $\dfrac{1000}{1-k}$: $k=0{,}2\Rightarrow 1.250$; $k=0{,}5\Rightarrow 2.000$; $k=0{,}9\Rightarrow 10.000$. Hệ số khuếch đại nhạy với $k$ khi $k$ gần 1.

**Thực tế**: $k>1$ cực hiếm bền vững; đa số sản phẩm có $k$ từ 0,1 đến 0,5. Ý nghĩa với PMF không phải "phải viral", mà là: **tỷ lệ khách đến từ truyền miệng** (không trả quảng cáo) tăng dần, **CAC pha trộn (blended CAC)** giảm khi quy mô tăng. Cách đo cho SME: hỏi "Bạn biết đến chúng tôi từ đâu?" tại điểm mua và ghi lại.

Chi tiết các vòng lặp tăng trưởng xem [06 Growth Hacking](./06-growth-hacking.md) và [2-marketing 05](../2-marketing-management/05-digital-marketing-growth-hacking.md).

### 2.6. Unit economics: LTV/CAC, payback, CMGR, magic number

#### 2.6.1. Vì sao cần?

Khách quay lại (retention) và khách giới thiệu là **điều kiện cần**; nhưng PMF còn phải **kinh tế**: mỗi khách đem lại nhiều tiền hơn chi phí có được họ. Nguyên lý LTV/CAC xem [Customer Lifetime Value](../2-marketing-management/03-customer-life-time-value.md).

#### 2.6.2. Công thức

- $\text{LTV}\approx\dfrac{\text{ARPU}\times \text{GM}}{\text{churn}}$ (churn ổn định, GM = biên lợi nhuận gộp)
- $\text{CAC}=\dfrac{\text{Chi phí bán hàng + marketing kỳ}}{\text{Khách mới kỳ}}$
- Payback (tháng) $=\dfrac{\text{CAC}}{\text{ARPU}\times\text{GM}}$
- CMGR $=\left(\dfrac{V_{\text{cuối}}}{V_{\text{đầu}}}\right)^{\frac{1}{n}}-1$
- Magic number (SaaS) $=\dfrac{(\text{Doanh thu quý }t-\text{Doanh thu quý }t-1)\times 4}{\text{Chi S\&M quý }t-1}$

**Ngưỡng tham khảo (kinh nghiệm phổ biến, không phải luật)**: LTV/CAC ≥ 3; payback < 12 tháng (consumer) hoặc ≤ 18 tháng (B2B); magic number > 0,75 thường coi là tín hiệu nên tăng đầu tư (cần đối chiếu từng ngành).

#### 2.6.3. Ví dụ (*giả định minh họa*)

- **LTV/CAC**: ARPU 120.000đ/tháng, GM 70%, churn 8%/tháng, CAC 450.000đ → LTV $=\dfrac{120.000\times0{,}7}{0{,}08}=1.050.000$đ; LTV/CAC $=2{,}33$ (< 3: chưa đủ); payback $=\dfrac{450.000}{84.000}=5{,}36$ tháng. **Đọc**: hồi vốn nhanh nhưng vòng đời ngắn do churn cao; giải pháp là giảm churn, không phải giảm CAC trước.
- **CMGR**: MRR 100 → 176 triệu trong 5 kỳ ⇒ $(176/100)^{1/5}-1=11{,}97\%$/tháng. Kiểm: $100\times1{,}1197^5=176$.
- **Magic number**: doanh thu quý 420→510→640→760 triệu, chi S&M quý trước 300; 330; 380 triệu ⇒ Q2 $=\dfrac{(510-420)\times4}{300}=1{,}20$; Q3 $=\dfrac{(640-510)\times4}{330}=1{,}58$; Q4 $=\dfrac{(760-640)\times4}{380}=1{,}26$.

#### 2.6.4. Hạn chế

LTV phụ thuộc giả định churn ổn định, trong khi churn **thay đổi theo tuổi khách** (cao ở tháng đầu, thấp về sau). Với mẫu ít dữ liệu, dùng **LTV theo cửa sổ cố định** (ví dụ 6 tháng thực tế) an toàn hơn, như trong case Rang Nhà (3.7).

#### 2.6.5. Mã Python (đã chạy) - toolkit đo PMF

Interpreter: numpy/pandas/scipy; seed cố định 505.

```python
import numpy as np, pandas as pd
from scipy import stats
from math import sqrt, ceil

def wilson(k, n, conf=0.95):
    z = stats.norm.ppf(1-(1-conf)/2)
    p = k/n
    d = 1+z*z/n
    c = (p+z*z/(2*n))/d
    h = z*sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return c-h, c+h

print("== A. Wilson CI cho ty le 'rat that vong' ==")
for k,n in [(11,50),(20,50),(40,100),(48,120),(70,200),(22,100),(58,100)]:
    lo,hi = wilson(k,n); print(f"k={k} n={n} p={k/n:.1%} CI95=[{lo:.1%},{hi:.1%}]")

print("\n== B. Co mau cho sai so +-5/+-7.5/+-10 diem (p=0.4, 95%) ==")
for m in [0.05,0.075,0.10]:
    n = ceil(1.96**2*0.4*0.6/m**2); print(m, n)

print("\n== C. Xac suat quan sat >=40% khi that su 33% (n khac nhau) ==")
for n in [20,30,50,100,200]:
    thr = ceil(0.40*n)
    print(n, thr, round(1-stats.binom.cdf(thr-1, n, 0.33),3))

print("\n== D. Cohort retention gia lap seed=505 ==")
rng = np.random.default_rng(505)
# 6 cohort thang, ky vong: retention giam roi phang ~ 35% (co PMF) vs ve 0 (khong)
months = 7
def curve(floor, decay):
    return np.array([floor+(1-floor)*np.exp(-decay*m) for m in range(months)])
sizes = [180,210,200,240,260,280]
true = curve(0.32,0.9)
rows=[]
for i,s in enumerate(sizes):
    ret=[s]
    for m in range(1,months-i):
        # xac suat con lai tuong doi theo thang truoc
        p = true[m]/true[m-1]
        ret.append(rng.binomial(ret[-1], p))
    rows.append(ret+[np.nan]*(months-len(ret)))
df = pd.DataFrame(rows, columns=[f"M{m}" for m in range(months)], index=[f"C{i+1}" for i in range(6)])
print(df.astype("Int64"))
pct=(df.div(df["M0"],axis=0)*100).round(1)
print(pct)
df.to_pickle("cohort.pkl")
print("churn thang (cohort C1):", [round(1-df.iloc[0,m]/df.iloc[0,m-1],3) for m in range(1,months)])
# retention khong PMF
rng2=np.random.default_rng(505)
true2=curve(0.02,0.5)
r=[200]
for m in range(1,months): r.append(rng2.binomial(r[-1], true2[m]/true2[m-1]))
print("no-PMF cohort:",r,[round(x/200*100,1) for x in r])

print("\n== E. CMGR ==")
rev=[100,112,126,139,158,176]  # trieu VND MRR gia dinh
cmgr=(rev[-1]/rev[0])**(1/(len(rev)-1))-1
print("CMGR",round(cmgr*100,2),"%")
print("check", rev[0]*(1+cmgr)**5)

print("\n== F. k-factor ==")
i=2.4; c=0.12
print("k",i*c)
for k in [0.2,0.5,0.9]:
    print(k, "tong khach tu 1000 hat giong (vong vo han):", round(1000/(1-k)))

print("\n== G. LTV/CAC va payback (SME app, GM=70%) ==")
arpu=120_000; gm=0.70; churn=0.08; cac=450_000
ltv=arpu*gm/churn
print("LTV",ltv,"LTV/CAC",ltv/cac,"payback thang",cac/(arpu*gm))

print("\n== H. Magic number ==")
rev_q=[420,510,640,760]; sm=[300,330,380,420]  # trieu VND, gia dinh
for q in range(1,4):
    mn=(rev_q[q]-rev_q[q-1])*4/sm[q-1]
    print(f"Q{q+1}", round(mn,2))

print("\n== I. Airbnb: phi hang tuan (Paul Graham, T2/2009) ==")
w=[460,897,1428]
print([round(w[i+1]/w[i]-1,4) for i in range(2)], "TB hinh hoc/tuan:", round((w[2]/w[0])**0.5-1,4))
print("\n== J. Slack: ty le tra phi (S-1, so lam tron) ==")
print(round(88000/(88000+500000),4))
print("\n== K. Bai tap ==")
print("B1 Wilson 30/80:", [f"{x:.1%}" for x in wilson(30,80)], 30/80)
print("B2 n p=.5 +-5%:", ceil(1.96**2*0.25/0.05**2))
print("B3 magic number:", (360-300)*4/200)
a,g,c=200_000,0.60,0.05; L=a*g/c; print("B4 LTV",L,"LTV/CAC",L/800_000,"payback",800_000/(a*g))
print("B5 k",3*0.2,"khuech dai",1/(1-0.6))

print("\n== L. Webvan minh hoa (gia dinh) ==")
dc=1_000_000_000/26; print("chi phi/kho neu 1 ty/26:", round(dc))
fixed=dc/10+8_000_000; contrib=6
be=fixed/contrib; print("co dinh/nam", round(fixed), "don hoa von/nam", round(be), "don/ngay", round(be/365))
```

### 2.7. Superhuman's PMF Engine (Rahul Vohra)

**Vấn đề**: Ellis test cho điểm tổng; Vohra muốn biến nó thành **vòng lặp tối ưu**. Ông khảo sát người dùng Superhuman (ứng dụng email trả phí) và điểm ban đầu chỉ **22%** "rất thất vọng" - thấp hơn ngưỡng 40%. Thay vì thất vọng, nhóm phân tích sâu **ai** nằm trong nhóm "rất thất vọng".

**Bốn bước** (theo First Round Review; một số nguồn mô tả 5 giai đoạn - tùy cách chia):
1. **Phân khúc** để tìm người ủng hộ và mô tả "khách hàng kỳ vọng cao" (high-expectation customer): chỉ tập trung vào những người **có khả năng** rất thất vọng.
2. **Phân tích phản hồi**: từ nhóm "rất thất vọng" xác định lợi ích cốt lõi (vì sao họ yêu); từ nhóm "hơi thất vọng" xác định điều **chặn** họ trở thành fan.
3. **Xây roadmap**: chia nửa sức lực **nhân đôi điều fan yêu**, nửa còn lại **gỡ rào cản** của nhóm nửa vời.
4. **Lặp**: khảo sát lại mỗi quý, theo dõi điểm. Theo nguồn thứ cấp (podcast SaaS Club), điểm tăng lên **58% trong vòng khoảng một năm**; **con số 58% tôi chưa xác minh trong bài First Round gốc**, nên coi là "theo nguồn thứ cấp, chưa kiểm chứng gốc".

**Điểm hay**: (a) biến PMF thành **chỉ số có thể di chuyển**; (b) lọc phân khúc thay vì cố làm vừa lòng mọi người; (c) dùng câu hỏi mở để tìm đòn bẩy sản phẩm.

**Phản biện**: cách làm này phù hợp khi đã có **đủ người dùng** để khảo sát (hàng trăm); với startup mới chỉ có vài chục người dùng thì không đủ mẫu (xem 2.2.3). Ngoài ra Superhuman là sản phẩm cao cấp với tệp khách hẹp, chưa chắc khái quát hóa cho mọi ngành. Tối ưu điểm Ellis cũng có thể thành "tối ưu cho người đã yêu mình" (thiên lệch sống sót).

### 2.8. Kim tự tháp PMF của Dan Olsen

Olsen (The Lean Product Playbook, 2015) mô tả PMF như một **kim tự tháp 5 tầng**, từ dưới lên:

```
              ┌───────────┐
              │    UX     │  5. Trải nghiệm người dùng
            ┌─┴───────────┴─┐
            │   Features    │  4. Tính năng
          ┌─┴───────────────┴─┐
          │ Value Proposition │  3. Đề xuất giá trị
        ┌─┴───────────────────┴─┐
        │  Underserved Needs    │  2. Nhu cầu chưa được phục vụ tốt
      ┌─┴───────────────────────┴─┐
      │    Target Customer        │  1. Khách hàng mục tiêu
      └───────────────────────────┘
      ▲ Phần dưới = THỊ TRƯỜNG   ▲ Phần trên = SẢN PHẨM
```

- **PMF nằm ở ranh giới** giữa phần thị trường (hai tầng dưới) và phần sản phẩm (ba tầng trên).
- Mỗi tầng **phụ thuộc** tầng dưới: không thể sửa UX để bù cho việc chọn sai khách hàng.
- **Ý nghĩa thực tế**: khi chưa có PMF, hãy quay về tầng dưới thay vì chỉnh tính năng. Chẩn đoán "sai tầng" là nguyên nhân hay gặp (xem 2.12).

*Lưu ý*: các bước chi tiết của tầng 3 (đề xuất giá trị) tôi chưa đối chiếu trực tiếp trong sách, chỉ qua tóm tắt; xem sách gốc nếu cần.

### 2.9. PMF nhiều tầng: B2B vs consumer, và "product-user fit"

PMF không phải một con số duy nhất. Một startup có thể có **nhiều "lớp" PMF**:

| Chiều | Consumer (B2C) | B2B / doanh nghiệp |
|---|---|---|
| Đơn vị | Cá nhân | Tổ chức: người dùng ≠ người mua ≠ người duyệt ngân sách |
| Chỉ báo chính | Retention/DAU, viral, ARPU | Net revenue retention, thời gian chốt hợp đồng, mở rộng tài khoản |
| Chu kỳ bán | Ngắn, nhiều giao dịch nhỏ | Dài, ít giao dịch lớn, cỡ mẫu Ellis nhỏ |
| Rủi ro "false PMF" | Ưu đãi/viral ngắn hạn | Vài khách "design partner" lớn trả tiền nhưng không tái lập được |

**Product-user fit trước PMF**: bài a16z (2019) lập luận rằng nên đạt **khớp với người dùng** (người dùng sử dụng và yêu sản phẩm) trước khi nói đến **khớp thị trường** (thị trường đủ lớn, mô hình kinh doanh khả thi). Quan điểm này hữu ích vì giúp tách "sản phẩm tốt" khỏi "doanh nghiệp tốt". Marketplace/hai phía còn phải đạt PMF **cho cả hai phía** và cân bằng cung-cầu (xem [03 Đổi mới mô hình KD](./03-business-model-innovation.md)).

### 2.10. Trước/sau PMF, mất PMF và scale quá sớm

#### 2.10.1. Hai pha và quy tắc tiêu tiền

| | Trước PMF | Sau PMF |
|---|---|---|
| Mục tiêu | Học nhanh, chi phí thấp | Mở rộng, tối ưu hiệu suất |
| Chi tiêu chính | Thử nghiệm, phỏng vấn khách, MVP | Bán hàng, marketing, vận hành, tuyển dụng |
| Chỉ số trọng tâm | Ellis, retention cohort, lý do rời đi | CAC, LTV/CAC, magic number, NRR |
| Rủi ro | Hết runway trước khi tìm ra | Scale sai, kỷ luật vận hành lỏng |
| Quyết định lớn | Pivot hay kiên trì ([07](./07-pivot.md)) | Gọi vốn mở rộng ([08](./08-startup-funding.md)) |

#### 2.10.2. Premature scaling (scale quá sớm)

Báo cáo Startup Genome (2011), dữ liệu hơn 3.200 startup từ công cụ Blackbox/Compass: nhóm tác giả cho rằng **scale quá sớm** (tuyển dụng, chi marketing, mở rộng trước khi sản phẩm được xác nhận) là nguyên nhân chính khiến startup thất bại, và khoảng **70% startup** trong bộ dữ liệu có biểu hiện này. **Chưa kiểm chứng bản gốc**: một số báo chí đưa 74% hoặc gắn với "90% thất bại"; con số có sai khác giữa nguồn. Hạn chế: dữ liệu là startup công nghệ tự tham gia khảo sát, thiên lệch chọn mẫu.

**Cơ chế**: chi phí cố định tăng (nhân sự, cửa hàng, hợp đồng) nhưng doanh thu tái lập chưa chắc → **burn rate** tăng, runway rút ngắn, khó pivot vì quy mô đã khóa. Các "cổng kiểm soát" trước khi scale: xem bảng ở 2.13 (checklist cổng PMF).

#### 2.10.3. Mất PMF (PMF không tĩnh)

PMF có thể **mất** khi: (1) khách hàng đổi (thế hệ mới, thói quen mới); (2) đối thủ mới/công nghệ thay thế (xem [10 Disruptive Innovation](./10-disruptive-innovation.md)); (3) mở rộng sang phân khúc mới nhưng giữ nguyên sản phẩm; (4) chất lượng/đội ngũ xuống cấp; (5) môi trường vĩ mô/chính sách thay đổi. **Hệ quả**: cần theo dõi chỉ số PMF **định kỳ**, không chỉ một lần: retention của cohort mới có kém hơn cohort cũ không? tỷ lệ truyền miệng có giảm không?

### 2.11. Sai lầm điển hình: "false PMF"

| Sai lầm | Biểu hiện | Cách phát hiện |
|---|---|---|
| **Giảm giá/quảng cáo trả tiền che lấp** | Doanh thu tăng, nhưng cohort rơi mạnh khi hết khuyến mãi | So retention của nhóm có khuyến mãi vs. giá gốc (xem case 3.7) |
| **Đo quá sớm / mẫu nhỏ** | "Đạt 40%" từ 15 người | Tính CI; xác suất nhầm ở 2.2.3 |
| **Nhầm nhóm khách đầu** | Khách đầu là bạn bè/early adopter đặc biệt, không đại diện | Tách theo nguồn đến; thử với khách lạ |
| **Chỉ nhìn tổng, không nhìn cohort** | Tổng người dùng tăng che lấp churn | Bảng cohort |
| **Doanh thu một lần lớn** | 1-2 hợp đồng lớn tạo ảo giác | Đếm số khách trả tiền, tính tập trung doanh thu |
| **Nhầm "đông khách" với "giữ chân"** | Lượt truy cập cao, ít quay lại | Đo tần suất quay lại |
| **Tối ưu chỉ số thay vì khách hàng** | Thưởng nhân viên theo điểm khảo sát → sai lệch dữ liệu | Tách người thiết kế khỏi người đo |
| **Hiệu ứng "tiền rẻ"** | Vốn dồi dào che lấp unit economics xấu (xem Mio/Telio ở III) | Tính LTV/CAC và payback không tính vốn đổ vào |

### 2.12. Phê bình và giới hạn của khái niệm PMF

1. **Định nghĩa vòng tròn**: "thị trường tốt + sản phẩm thỏa mãn thị trường" khó **bác bỏ**; PMF thường chỉ nhận ra **sau khi** thành công.
2. **Nhị phân giả**: Andreessen coi như "có hoặc không", thực tế PMF là **phổ** theo phân khúc, thời gian, kênh.
3. **Survivorship bias**: các câu chuyện kinh điển (Slack, Airbnb) được kể lại sau thành công, "bài học" dễ bị ngộ nhận.
4. **Ngưỡng 40% không có cơ sở công bố** (xem 1.2). Một số nhà đầu tư/founder còn dùng chỉ số khác (retention, NPS, tốc độ tăng trưởng).
5. **Không phải sản phẩm nào cũng nên tối ưu cho "40%"**: sản phẩm ngách có thể có PMF với tệp nhỏ nhưng trả cao.
6. **Dễ lạm dụng** để biện minh cho việc "kiên trì mãi" hoặc "pivot liên tục"; cần ngưỡng quyết định trước (xem [07](./07-pivot.md)).

### 2.13. Cổng PMF: bảng điểm đề xuất trước khi scale

Dưới đây là **bảng tự đánh giá đề xuất của tài liệu** (không phải chuẩn ngành), dùng 6 "cổng"; nên đạt đa số **liên tục 2-3 kỳ** trước khi tăng chi tiêu mạnh:

| # | Cổng | Ngưỡng tham khảo | Cách đo |
|---|---|---|---|
| 1 | Ellis score (có CI) | Cận dưới CI ≥ 35-40% với $n\ge100$ | 2.2.3 |
| 2 | Retention phẳng | Churn tháng kỳ muộn < 3-5% (consumer) | 2.3 |
| 3 | Cohort mới ≥ cohort cũ | Không xấu đi 3 cohort liên tiếp | 2.3.3 |
| 4 | Truyền miệng | ≥ 20-30% khách đến từ giới thiệu/trực tiếp | 2.5 |
| 5 | Unit economics | LTV/CAC ≥ 3 (hoặc có lộ trình), payback < 12 tháng | 2.6 |
| 6 | Bán ở giá niêm yết | Không phụ thuộc chiết khấu sâu | 2.11 |

*Các ngưỡng là kinh nghiệm; điều chỉnh theo ngành, cần đối chiếu.*

---

## III. Case Studies thực tế

> Quy ước: số liệu "thật" có nguồn ở cuối tài liệu; số "giả định minh họa" do tác giả tự đặt để thực hành tính toán. Với mọi case nổi tiếng, cần nhớ **thiên lệch người sống sót**: ta nghe nhiều hơn về người thắng và kể lại sau khi biết kết quả.

### 3.1. Case thành công: Superhuman - biến PMF thành chỉ số có thể tối ưu

#### Bối cảnh
Superhuman là ứng dụng email trả phí, nhắm người dùng chuyên nghiệp muốn xử lý email nhanh. CEO Rahul Vohra chia sẻ trên First Round Review cách nhóm dùng khảo sát kiểu Ellis như một **vòng lặp quản trị sản phẩm**.

#### Số liệu (đã tra)
- Lần khảo sát đầu: **22%** trả lời "rất thất vọng", dưới ngưỡng 40% (First Round Review).
- Sau khoảng một năm lặp: điểm tăng lên **58%** (theo nguồn thứ cấp là trang podcast SaaS Club; **chưa xác minh trong bài gốc**).
- Cỡ mẫu khảo sát không được tôi xác minh; phần tính CI dưới đây dùng $n=100$ làm **giả định minh họa**.

#### Phân tích từng bước
1. **Chẩn đoán điểm đầu**: 22 trên 100 → Wilson CI 95% = **[15,0%; 31,1%]** (từ mã). Cả khoảng nằm dưới 40% ⇒ kết luận "chưa đạt" khá chắc.
2. **Khoảng cách**: cần thêm $40-22=18$ điểm phần trăm; nghĩa là phải **tạo thêm** khoảng 18 người "rất thất vọng" trên mỗi 100 khách, bằng cách biến "hơi thất vọng" thành "rất thất vọng" hoặc thu hút đúng khách hơn.
3. **Lọc phân khúc**: chỉ tập trung nhóm có xác suất "rất thất vọng" cao. Điều này nâng điểm vì **loại bỏ** những người không bao giờ là khách đúng (thay đổi mẫu số).
4. **Chia roadmap 50/50**: nửa nhân đôi điều fan yêu; nửa gỡ rào cản nhóm nửa vời. Logic: nhóm "hơi thất vọng" là tập có tiềm năng chuyển nhanh nhất vì họ đã nhìn thấy giá trị.
5. **Kiểm sau đổi**: nếu điểm cuối là 58/100 → CI **[48,2%; 67,2%]**, cận dưới > 40% ⇒ bằng chứng khá chắc đã vượt ngưỡng (với $n=100$).

#### Diễn giải
Giá trị lớn nhất của case không phải con số 58%, mà là **thay đổi cách nhìn**: PMF từ "cảm giác" thành một chỉ số hằng quý với hành động cụ thể. Điều cần thận trọng: kết quả do chính công ty kể lại; không có nhóm đối chứng để biết điểm tăng nhờ roadmap hay nhờ thay đổi thành phần người dùng.

#### Bài học và hành động
- Khảo sát Ellis **kèm câu hỏi mở**; đọc câu trả lời của nhóm "hơi thất vọng".
- Báo cáo điểm kèm CI, theo dõi **mỗi quý**.
- Thận trọng khi áp dụng cho ngành có ít khách: cần mẫu đủ lớn.

### 3.2. Case thành công: Slack - từ trò chơi thất bại đến sản phẩm "kéo"

#### Bối cảnh
Stewart Butterfield, đồng sáng lập Flickr, điều hành Tiny Speck phát triển game Glitch. Khoảng cuối 2012-đầu 2013, ông báo với nhà đầu tư về việc chuyển hướng sang phần mềm doanh nghiệp (TechCrunch, "The Slack origin story"); công cụ nhắn tin nội bộ của nhóm game trở thành sản phẩm. Theo các nguồn, "preview release" bắt đầu **tháng 8/2013** (tránh gọi là "beta"), mở rộng theo từng đợt mời, và ra công chúng **tháng 2/2014**. Độ dài giai đoạn thử khác nhau giữa các nguồn (6-7 tháng).

#### Số liệu (đã tra)
- Theo S-1 (nộp 2019): tại 31/01/2019, **Net Dollar Retention = 143%**.
- Theo phân tích của Motley Fool dựa trên S-1: hơn **88.000 khách trả phí** và hơn **500.000 tổ chức** dùng gói miễn phí; Inc. cũng nêu khoảng **15%** khách trả phí.
- **Giai thoại phổ biến "đội đạt 2.000 tin nhắn thì gần như ở lại 93%"**: tôi **không tìm được nguồn xác nhận** trong S-1/bài tra; xem là **giai thoại, chưa kiểm chứng**.

#### Phân tích từng bước
1. **Tỷ lệ trả phí**: $\dfrac{88.000}{88.000+500.000}=14{,}97\%\approx 15\%$ - khớp con số 15% (số làm tròn từ nguồn thứ cấp). Đây là mô hình **freemium**: PMF đo ở **chuyển đổi và mở rộng**, không phải tỷ lệ trả phí đơn thuần.
2. **Ý nghĩa NDR 143%**: một nhóm khách trả phí đầu kỳ sẽ chi **1,43 lần** sau 12 tháng (đã trừ khách rời đi). *Minh họa*: 100 khách mỗi người trả 1 đơn vị = 100; nếu 10 khách rời đi còn 90, để NDR = 143 thì mức chi trung bình của 90 khách còn lại phải là $143/90=1{,}59$ lần ⇒ mở rộng chỗ ngồi/gói là đòn bẩy chính.
3. **Hàm ý PMF**: NDR > 100% nghĩa là **cohort doanh thu đi lên**, không chỉ đi ngang - dạng bằng chứng PMF mạnh nhất cho SaaS. Thông tin trong S-1 cũng cho thấy tỷ lệ này **giảm dần** theo thời gian (Motley Fool), vì cơ sở doanh thu lớn lên.
4. **Thị trường kéo**: nhóm mời khách trong từng đợt, quan sát cách họ dùng; điều này khớp mô hình "học theo cohort" ở [01 Lean Startup](./01-lean-startup.md).

#### Diễn giải
Slack là ví dụ của **pivot từ sản phẩm sang công cụ nội bộ**: nhu cầu thật xuất hiện từ chính vấn đề của đội ([07 Pivot](./07-pivot.md)). Tuy nhiên: (1) số liệu NDR là **sau** khi đã thành công; (2) môi trường cạnh tranh sau này (các nền tảng lớn đưa công cụ tương tự) cho thấy **PMF không bảo vệ vĩnh viễn** (xem 2.10.3).

#### Bài học và hành động
- Với sản phẩm B2B, theo dõi **doanh thu theo cohort (NRR/NDR)**, không chỉ số khách.
- Mở rộng theo **đợt mời nhỏ có kiểm soát** thay vì ra mắt đại trà.
- Đừng trích "93%/2.000 tin nhắn" như sự thật; chỉ dùng như ví dụ về một **chỉ báo kích hoạt (activation)** cần tự tìm cho sản phẩm của mình.

### 3.3. Case thành công (nhưng đọc có phản biện): Airbnb và giai đoạn "trước PMF"

#### Bối cảnh
Theo bài "The Airbnbs" của Paul Graham (YC), Airbnb gần như hết đường trước khi vào Y Combinator (đầu 2009). Hai founder (Brian Chesky, Joe Gebbia) bay đến New York, nơi có nhiều nhu cầu nhất, gặp người dùng trong nhà họ và nhận ra **ảnh chụp** kém là rào cản; họ thuê máy ảnh chụp lại chỗ ở của chủ nhà.

#### Số liệu (đã tra)
Theo Graham, doanh thu phí của ba tuần đầu tháng 2/2009 lần lượt **$460, $897, $1.428**; ngày 22/2 Chesky báo đã đạt "ramen profitability". Con số "$200/tuần" trước YC chỉ xuất hiện trong các bài thứ cấp, **chưa kiểm chứng**.

#### Phân tích từng bước
1. **Tăng trưởng tuần**: $897/460-1=95{,}0\%$; $1.428/897-1=59{,}2\%$. Trung bình hình học: $(1.428/460)^{1/2}-1=76{,}2\%$/tuần (từ mã).
2. **Cảnh báo về nền thấp**: tăng 76%/tuần trên cơ sở vài trăm đô-la **không** ngoại suy được. Doanh thu nhỏ nên phần trăm đẹp nhưng dễ đảo chiều.
3. **Hành động "không scale được"**: đến tận nhà chủ nhà, chụp ảnh thủ công. Mục tiêu: **học nhu cầu thật** (ảnh là rào cản chuyển đổi) và thử giả thuyết trên một thị trường nhỏ (New York) trước khi mở rộng.
4. **Chẩn đoán đúng tầng** (Olsen): vấn đề không ở "tính năng đặt phòng" mà ở **niềm tin/trình bày** (tầng value proposition và UX).

#### Diễn giải và phản biện
Case thường được dùng như "bằng chứng làm việc không scale được dẫn đến PMF". Nhưng đây là **chuyện kể sau thành công** từ một nhà đầu tư có lợi ích; vô số startup làm tương tự và thất bại không được kể lại. Giá trị thực: **cách học** (gặp khách tại hiện trường, đổi một biến, đo tuần), không phải "công thức chắc thắng".

#### Bài học và hành động
Gặp khách ở bối cảnh dùng thật; chọn một thị trường hẹp để đo trước; theo dõi tăng trưởng **tuần** trong giai đoạn đầu nhưng luôn gắn với quy mô tuyệt đối.

### 3.4. Case thất bại: Webvan - scale hạ tầng trước khi chứng minh nhu cầu và unit economics

#### Bối cảnh
Webvan (Mỹ) bán tạp hóa trực tuyến, ra mắt khu vực Vịnh San Francisco tháng 6/1999 với hơn **122 triệu USD** vốn khởi đầu từ nhà đầu tư mạo hiểm (nguồn Wikipedia). Công ty ký hợp đồng với Bechtel tháng 7/1999 xây tối đa 26 trung tâm phân phối tự động hóa cao; **giá trị hợp đồng khác nhau giữa các nguồn** (Wharton và Wikipedia nêu khoảng 1 tỷ USD; một bách khoa toàn thư nêu mức khác), nên con số 1 tỷ cần đối chiếu. Webvan nộp Chapter 11 tháng 7/2001, hơn 2.000 nhân viên bị cho nghỉ, và theo tiêu đề của San Francisco Chronicle (qua Wikipedia) "mất khoảng 830 triệu USD".

#### Phân tích từng bước (kèm giả định minh họa)
1. **Chi phí/trung tâm** (nếu 1 tỷ cho 26 trung tâm): $\dfrac{1.000.000.000}{26}\approx 38{,}5$ triệu USD/kho.
2. **Điểm hòa vốn mỗi kho** (*giả định minh họa*, không phải số của Webvan): khấu hao 10 năm $=3{,}85$ triệu/năm cộng chi phí vận hành cố định 8 triệu ⇒ chi phí cố định $\approx 11{,}85$ triệu/năm; nếu đóng góp mỗi đơn là 6 USD thì cần $\dfrac{11{,}85\text{ triệu}}{6}\approx 1{,}97$ triệu đơn/năm $\approx 5.400$ đơn/ngày **cho mỗi kho**, trước khi tính chi phí trụ sở, công nghệ, marketing.
3. **Cấu trúc rủi ro**: chi phí cố định khổng lồ **cam kết trước khi** biết nhu cầu ở mỗi khu vực (một dạng *premature scaling về hạ tầng*). Nếu nhu cầu thực chỉ bằng 50% kế hoạch thì mỗi kho lỗ nặng và khó đảo chiều.
4. **Cổng PMF chưa qua**: chưa có bằng chứng về retention, tần suất mua, giá niêm yết đủ biên lãi tạp hóa (biên mỏng).

#### Diễn giải
Webvan thường được dạy như ví dụ **mở rộng quá sớm**. Nhưng cần cân bằng: các nhà phân tích như Wharton còn so sánh mô hình với Tesco (mở rộng dần từ cửa hàng sẵn có) và nhiều dịch vụ giao tạp hóa sau này sống được; nghĩa là **ý tưởng không sai hoàn toàn, mà trình tự và hạ tầng sai** (xem Wharton ở nguồn).

#### Bài học và hành động
Dùng **cổng PMF** (2.13) và ngưỡng unit economics tại **một khu vực nhỏ** trước khi nhân bản; ưu tiên hạ tầng **biến đổi** (thuê, đối tác) thay vì cố định khi chưa chắc nhu cầu; liên hệ [Capital Budgeting](../3-financial-management/02-capital-budgeting.md).

### 3.5. Case thất bại: Quibi - tiền lớn không thay thế được nhu cầu

#### Bối cảnh và số liệu (đã tra)
Quibi là dịch vụ video ngắn trả phí cho di động, ra mắt tháng 4/2020 (8 USD/tháng, hoặc 5 USD có quảng cáo) và thông báo đóng cửa tháng 10/2020, tức khoảng sáu tháng. Tổng vốn huy động được nêu khác nhau giữa các nguồn: Yahoo Finance nêu 1,75 tỷ USD; TechCrunch nêu "gần 2 tỷ".

#### Phân tích từng bước
1. **Vòng thử nghiệm bị bỏ qua**: sản phẩm ra mắt đại trà với nội dung đầu tư lớn **trước khi** có dữ liệu retention hay Ellis test từ nhóm người dùng đại diện. Không có MVP ([04 MVP](./04-mvp-minimum-viable-product.md)).
2. **Giả thuyết chưa kiểm chứng**: "mọi người sẵn sàng trả tiền cho video ngắn chất lượng cao xem lúc di chuyển". Đây là giả thuyết **nhu cầu**, phải kiểm bằng hành vi trả tiền và quay lại.
3. **Cạnh tranh với miễn phí**: sản phẩm thay thế (nền tảng video ngắn miễn phí) đặt mức trả tiền sẵn sàng thấp.
4. **Đánh giá bằng cổng PMF**: khó có cổng nào đã được kiểm (retention, truyền miệng, giá niêm yết).

#### Diễn giải
Các bài bình luận còn nêu bối cảnh COVID-19 (người dùng ở nhà thay vì di chuyển) như một nguyên nhân; đây là **giải thích hợp lý nhưng chưa có bằng chứng định lượng đầy đủ**. Dù thế, bản chất bài học không đổi: **vốn không tạo ra PMF**; nó chỉ làm sai lầm tốn kém hơn.

#### Bài học và hành động
Kiểm chứng nhu cầu bằng sản phẩm tối thiểu và khảo sát nhóm nhỏ; đặt **ngưỡng dừng** trước; đừng nhầm "tiền" với "tín hiệu thị trường". Liên hệ [07 Pivot](./07-pivot.md).

### 3.6. Case Việt Nam (công khai): Mio và dấu hiệu "phía cung" không tái lập được

#### Bối cảnh (đã tra)
Theo bài phỏng vấn trên e27 (10/2024), Trung Huynh - founder/CEO của Mio - cho biết startup đi từ lúc thành lập đến **term sheet Series A trong khoảng một năm**, nhưng thách thức cốt lõi nằm ở **phía cung**; khi đã cải thiện vận hành bằng công nghệ mà vấn đề vẫn còn, nhóm chọn **đóng cửa thay vì pivot lần nữa**. Bài cũng nhắc việc chuyển sang mảng thịt. Một bài của DealStreetAsia mô tả Telio (B2B thương mại điện tử Việt Nam) chấm dứt hoạt động khi không huy động được vốn mới; đây là bối cảnh chung "tiền rẻ khiến mở rộng nhanh nhưng chưa chắc bền".

> *Giới hạn nguồn*: chỉ có lời của founder; tôi không có số liệu retention/unit economics của Mio, nên **không** kết luận định lượng.

#### Phân tích (định tính, có khung)
1. **PMF hai phía**: thị trường hai phía/chuỗi cung ứng cần **cả cầu và cung** tái lập được; có khách (cầu) chưa đủ nếu nguồn cung không ổn định về chất lượng/giá.
2. **Tốc độ gọi vốn ≠ PMF**: có term sheet nhanh là tín hiệu quan tâm của nhà đầu tư, chưa phải bằng chứng retention/unit economics.
3. **Quyết định dừng**: founder chọn dừng thay vì pivot tiếp; đây là quyết định **dựa trên giới hạn cấu trúc**, minh họa ngưỡng "kill" ở [07 Pivot](./07-pivot.md).

#### Bài học và hành động
Trước khi nhân rộng, kiểm tra **cả hai phía** (cung ổn định, cầu lặp lại) bằng bảng cohort của từng phía; xem thêm tình huống nguồn cung ở [6-operations](../6-operations-management) và [14-supply chain](../14-suppy-chain-management).

### 3.7. Case SME/startup Việt Nam tự thiết kế (*giả định minh họa*): "Rang Nhà" - cà phê hạt thuê bao

> Toàn bộ số liệu dưới đây là **dữ liệu giả lập, seed 505**, tạo bằng mã ở cuối mục này. Doanh nghiệp, tên và số liệu không có thật.

#### Bối cảnh
"Rang Nhà" là cơ sở rang xay nhỏ ở TP.HCM, bán **cà phê hạt đăng ký giao hàng hàng tháng**. Chủ cơ sở thấy đơn tăng nhưng nhiều khách chỉ mua 1-2 lần. Chủ định mở xưởng thứ hai (đầu tư khoảng 600 triệu đồng) và muốn biết **đã có PMF chưa**. Ba phân khúc khách: văn phòng (mua cho nhóm), cá nhân yêu cà phê, và người mua làm quà tặng. AOV 380.000đ/đơn, biên lãi gộp 42%, CAC 420.000đ.

#### Bước 1: Ellis test toàn bộ
Khảo sát 160 khách đã mua ≥ 2 đơn (giả lập): 48 người "rất thất vọng" = **30,0%**, Wilson CI 95% **[23,4%; 37,5%]**. Cả khoảng nằm **dưới 40%** ⇒ chưa đạt tổng thể.

#### Bước 2: Tách theo phân khúc
| Phân khúc | k/n | Điểm | CI 95% |
|---|---|---|---|
| Văn phòng | 24/52 | 46,2% | [33,3%; 59,5%] |
| Cá nhân | 22/64 | 34,4% | [23,9%; 46,6%] |
| Quà tặng | 2/44 | 4,5% | [1,3%; 15,1%] |

Kiểm định Fisher so sánh Văn phòng với phần còn lại: odds ratio = 3,0; $p=0{,}0030$ ⇒ khác biệt có ý nghĩa thống kê. Gộp Văn phòng + Cá nhân: 46/116 = **39,7%**, CI **[31,2%; 48,8%]** (bao trọn 40% nên "chưa chắc").

**Đọc**: điểm tổng 30% bị **kéo xuống bởi nhóm Quà tặng** (mua một lần, không dùng thường xuyên). Phân khúc Văn phòng có tín hiệu tốt nhưng CI còn rộng (n=52).

#### Bước 3: Retention theo cohort (hai nhóm văn phòng, mỗi nhóm 150 khách mới)
| Tháng | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Giá gốc (số khách) | 150 | 126 | 115 | 101 | 94 | 91 | 89 |
| % | 100 | 84,0 | 76,7 | 67,3 | 62,7 | 60,7 | 59,3 |
| Khuyến mãi 30% tháng đầu | 150 | 77 | 49 | 38 | 26 | 20 | 13 |
| % | 100 | 51,3 | 32,7 | 25,3 | 17,3 | 13,3 | 8,7 |

Nhóm giá gốc: churn giảm dần, đi ngang quanh 60% (từ tháng 4 → 5 → 6 chỉ rơi ~3%, ~2%). Nhóm khuyến mãi rơi về 8,7%: khách đến vì giá, không vì sản phẩm ⇒ **false PMF** (xem 2.11).

#### Bước 4: Unit economics
- Đóng góp/tháng/khách $=380.000\times0{,}42=159.600$đ.
- Payback $=420.000/159.600=2{,}63$ tháng.
- LTV theo cửa sổ **6 tháng thực tế** (giá gốc): tổng khách-tháng $=766$ trên 150 khách ⇒ 5,107 đơn/khách; $5{,}107\times159.600\approx 815.024$đ ⇒ **LTV₆/CAC = 1,94**. Lưu ý: 766 khách-tháng gồm M0 đến M6, tức 7 kỳ mua; nếu chỉ lấy 6 kỳ (M0-M5, 677 khách-tháng) thì LTV/CAC khoảng 1,72. Kết luận "chưa đạt 3" không đổi.
- Nhóm khuyến mãi: 2,487 đơn/khách ⇒ LTV₆/CAC = **0,94** (chưa trừ giá khuyến mãi, thực tế còn thấp hơn).
- Cách tính theo churn ổn định 4%/tháng cho LTV $=\dfrac{159.600}{0{,}04}=3.990.000$đ và LTV/CAC = 9,5 là **lạc quan** vì churn tháng đầu cao hơn nhiều; ta không dùng làm căn cứ.

#### Bước 5: Quyết định
- **Chưa mở xưởng thứ hai**. PMF chỉ **có tín hiệu** ở phân khúc Văn phòng (46,2%; retention phẳng ~60%; LTV₆/CAC 1,94 chưa đủ 3).
- Hành động 90 ngày: (1) ngừng quảng bá cho nhóm Quà tặng; (2) gói thuê bao theo nhóm văn phòng với giá gốc; (3) khảo sát lại khi có ≥ 100 khách văn phòng; (4) theo dõi 3 cohort mới; (5) kiểm tra nâng LTV bằng giao nhiều lần/tháng; (6) không dùng khuyến mãi sâu để "làm đẹp số".
- **Cổng mở rộng** (đề xuất): cận dưới CI Ellis phân khúc ≥ 40%, retention tháng 6 ≥ 55%, LTV₆/CAC ≥ 2,5 trong 2 cohort liên tiếp.

#### Bài học
1. Điểm tổng che nhiều phân khúc trộn lẫn.
2. Khuyến mãi tạo doanh thu nhưng không tạo PMF.
3. Dùng LTV cửa sổ cố định khi dữ liệu còn ít.

#### Mã Python (đã chạy, seed 505)

```python
import numpy as np, pandas as pd
from math import sqrt
from scipy import stats

def wilson(k, n, conf=0.95):
    z = stats.norm.ppf(1-(1-conf)/2); p = k/n; d = 1+z*z/n
    c = (p+z*z/(2*n))/d; h = z*sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return c-h, c+h

rng = np.random.default_rng(505)   # seed co dinh
seg = {"Van phong":(52,0.55), "Ca nhan":(64,0.34), "Qua tang":(44,0.11)}
rows=[]
for name,(n,p) in seg.items():
    ans = rng.choice(["Rat that vong","Hoi that vong","Khong that vong"], size=n,
                     p=[p,(1-p)*0.55,(1-p)*0.45])
    rows += [(name,a) for a in ans]
d = pd.DataFrame(rows, columns=["segment","answer"])
d["vd"] = d.answer.eq("Rat that vong")
tot = d.vd.agg(["sum","count"])
print("Tong:", tot.tolist(), f"{tot['sum']/tot['count']:.1%}", [f"{x:.1%}" for x in wilson(int(tot['sum']),int(tot['count']))])
for s,g in d.groupby("segment", sort=False):
    k,n=int(g.vd.sum()),len(g); lo,hi=wilson(k,n)
    print(f"{s:10s} k={k} n={n} p={k/n:.1%} CI=[{lo:.1%},{hi:.1%}]")
# Hon hop sau khi chi lay van phong + ca nhan
sub = d[d.segment.isin(["Van phong","Ca nhan"])]
k,n=int(sub.vd.sum()),len(sub); print("VP+CN", k,n,f"{k/n:.1%}",[f"{x:.1%}" for x in wilson(k,n)])
# Fisher: van phong vs con lai
a=d[d.segment=="Van phong"].vd; b=d[d.segment!="Van phong"].vd
tab=[[a.sum(),len(a)-a.sum()],[b.sum(),len(b)-b.sum()]]
print("Fisher", tab, stats.fisher_exact(tab))

# Retention: 2 cohort 150 khach moi (VP) – thang 0..6; mot nhom mua gia goc, mot nhom giam 30% thang dau
def sim(n, probs):
    r=[n]
    for p in probs: r.append(rng.binomial(r[-1], p))
    return r
vp_probs=[0.80,0.82,0.90,0.94,0.96,0.97]      # co 'mat phang'
disc_probs=[0.55,0.62,0.70,0.75,0.78,0.80]   # khach san giam gia roi bo
a=sim(150,vp_probs); b=sim(150,disc_probs)
print("VP full price:", a, [f"{x/150:.1%}" for x in a])
print("Discount    :", b, [f"{x/150:.1%}" for x in b])
# Don vi kinh te gia dinh
aov=380_000; orders_per_month=1.0; gm=0.42; cac=420_000
churn_late=1-0.96
ltv=aov*orders_per_month*gm/ (1-0.96)
print("LTV (churn 4%/thang) =", ltv, " LTV/CAC =", ltv/cac, " payback thang =", cac/(aov*gm))
# Chi phi giam gia lam khach "hoc sai"
orders6 = sum(a)/150           # so don ky vong/khach trong 7 thang (M0..M6), moi con active mua 1 don/thang
ltv6 = orders6*aov*gm
print("don/khach 6T:", round(orders6,3), " LTV6:", round(ltv6), " LTV6/CAC:", round(ltv6/cac,2))
orders6d = sum(b)/150
print("Nhom giam gia: don/khach", round(orders6d,3), " LTV6/CAC (AOV danh nghia 380k, bo qua giam gia):", round(orders6d*aov*gm/cac,2))
```

---

## IV. Ứng dụng cho SME

### 4.1. PMF với doanh nghiệp truyền thống: đổi tên chỉ số, giữ nguyên logic

SME không có "DAU" hay "app retention", nhưng có tương đương:

| Khái niệm PMF | Tiệm/quán | Shop online | Dịch vụ B2B nhỏ |
|---|---|---|---|
| Retention | % khách quay lại trong 30/60/90 ngày | % mua lại ≥ 2 lần | % hợp đồng gia hạn |
| Truyền miệng | % khách "nghe bạn giới thiệu" | % đơn có mã giới thiệu | % khách mới từ giới thiệu |
| Doanh thu lặp lại | Thẻ thành viên, gói tháng | Đơn định kỳ | Hợp đồng/tháng |
| Ellis test | Hỏi trực tiếp khách quen | Form sau giao hàng | Hỏi người quyết định |
| Giá niêm yết | Bán không cần giảm | Tỷ lệ đơn không dùng mã | Không giảm giá để chốt |

### 4.2. Quy trình 90 ngày đo PMF cho SME

```
 Ngày 1-7   : Xác định phân khúc & hành vi "quay lại" (định nghĩa 1 dòng)
 Ngày 8-30  : Thu dữ liệu: ghi nguồn khách, ngày mua (Google Sheets)
 Ngày 31-45 : Khảo sát Ellis (≥ 50-100 khách thật, đã mua ≥ 2 lần)
 Ngày 46-75 : Bảng cohort theo tháng + phân khúc
 Ngày 76-90 : Họp quyết định: tiếp tục / đổi phân khúc / pivot / dừng
```

### 4.3. Sai lầm riêng của SME

1. Nhầm khách quen/người thân với thị trường.
2. Chạy khuyến mãi liên tục rồi gọi đó là "tăng trưởng".
3. Mở chi nhánh/nhượng quyền sớm (premature scaling theo kiểu SME): tiền thuê mặt bằng là chi phí cố định khó đảo.
4. Không ghi dữ liệu khách ⇒ không tính được retention.
5. Hỏi khảo sát bằng lời trước mặt khách ⇒ khách nể nang trả lời "rất thất vọng".

### 4.4. Bối cảnh pháp lý - chính sách Việt Nam (cần đối chiếu văn bản hiện hành)

> Đây là thông tin tham khảo, **không phải tư vấn pháp lý**. Văn bản thay đổi nhanh trong 2025-2027; luôn đối chiếu Công báo/cơ sở dữ liệu pháp luật chính thức.

- **Hỗ trợ DNNVV**: Luật Hỗ trợ DNNVV số **04/2017/QH14** (12/6/2017) là văn bản được các tài liệu rà soát nhắc đến như luật hiện hành tại thời điểm tra cứu. Theo các bài báo, Quốc hội đã thông qua **Luật Phát triển DNNVV** (4 chương, 32 điều) với hiệu lực dự kiến **1/7/2027**; **số hiệu/ngày chính thức cần đối chiếu**.
- **Doanh nghiệp khởi nghiệp sáng tạo**: Nghị quyết **198/2025/QH15** về cơ chế, chính sách đặc biệt phát triển kinh tế tư nhân có định nghĩa doanh nghiệp khởi nghiệp sáng tạo (dựa trên khai thác sở hữu trí tuệ, công nghệ, mô hình kinh doanh mới và có khả năng tăng trưởng nhanh). Mức ưu đãi (ví dụ miễn thuế TNDN) thấy ở bài bình luận thứ cấp - **cần đối chiếu điều khoản**.
- **Dữ liệu cá nhân khi khảo sát/đo hành vi**: Luật **91/2025/QH15** và Nghị định **356/2025** về dữ liệu cá nhân (xem [9/07 Data Privacy](../9-business-law-and-ethics/07-data-privacy.md)) - cần đối chiếu: nêu rõ mục đích, có đồng ý khi cần, hạn chế dữ liệu thu thập, bảo mật file khảo sát.
- **Cổ phần/vốn góp, SAFE/convertible note**: xem [9/02 Corporate Law](../9-business-law-and-ethics/02-corporate-law.md) và [08 Gọi vốn](./08-startup-funding.md); không bàn chi tiết ở đây.

---

## V. Tools & Templates

### 5.1. Công cụ (giá tham khảo, có thể thay đổi - kiểm tra trang chính thức)

| Mục đích | Công cụ gợi ý | Ghi chú |
|---|---|---|
| Khảo sát Ellis/NPS | Google Forms, Typeform, Tally | Gói miễn phí thường đủ cho vài trăm phản hồi |
| Bảng cohort | Google Sheets / Excel | Đủ cho SME |
| Phân tích sản phẩm | Mixpanel, Amplitude, PostHog, GA4 | Có gói miễn phí/giới hạn |
| CRM nhỏ | KiotViet, Sapo, HubSpot (free) | Ghi nguồn khách + lịch sử mua |
| Phân tích nâng cao | Python (pandas/scipy) | Mã ở 2.6.5 và 3.7 |

### 5.2. Mẫu khảo sát Ellis (rút gọn)

1. Bạn sẽ cảm thấy thế nào nếu không thể dùng [sản phẩm] nữa? (Rất thất vọng / Hơi thất vọng / Không thất vọng / Tôi không dùng nữa)
2. Bạn sẽ dùng gì thay thế?
3. Lợi ích chính bạn nhận được là gì?
4. Theo bạn ai sẽ hưởng lợi nhất?
5. Ta nên cải thiện điều gì?
(Kèm lưu ý riêng tư; chỉ thu thông tin tối thiểu; xem 4.4.)

### 5.3. Mẫu bảng cohort trong Google Sheets (*chưa chạy thử*)

- Cột A: ID khách; B: ngày mua đầu; C: tháng đầu `=TEXT(B2,"yyyy-mm")`.
- Ma trận: `=COUNTIFS($C:$C,$F2,$G:$G,H$1)` (G là tháng quay lại).
- Retention: `=H3/$G3`; churn: `=1-H3/G3`.
- CMGR: `=(B7/B2)^(1/5)-1`.

### 5.4. Mẫu SQL cohort (*chưa chạy thử*)

```sql
-- Retention theo cohort tháng đầu mua (PostgreSQL)
WITH first_order AS (
  SELECT customer_id, date_trunc('month', MIN(order_date)) AS cohort
  FROM orders GROUP BY customer_id
),
activity AS (
  SELECT DISTINCT o.customer_id,
         date_trunc('month', o.order_date) AS active_month
  FROM orders o
)
SELECT f.cohort,
       (EXTRACT(YEAR FROM age(a.active_month, f.cohort))*12
        + EXTRACT(MONTH FROM age(a.active_month, f.cohort))) AS month_n,
       COUNT(DISTINCT a.customer_id) AS active_customers
FROM first_order f JOIN activity a USING (customer_id)
GROUP BY 1, 2 ORDER BY 1, 2;
```

---

## VI. Bài tập thực hành

**Bài 1.** Khảo sát Ellis có 30/80 trả lời "rất thất vọng". Tính điểm và khoảng tin cậy Wilson 95%. Kết luận về ngưỡng 40%?

**Bài 2.** Cần cỡ mẫu tối thiểu bao nhiêu để sai số biên ±5 điểm (95%, $p=0{,}5$)?

**Bài 3.** Doanh thu quý t-1 = 300 triệu, quý t = 360 triệu; chi S&M quý t-1 = 200 triệu. Tính magic number.

**Bài 4.** ARPU = 200.000đ/tháng, GM = 60%, churn = 5%/tháng, CAC = 800.000đ. Tính LTV, LTV/CAC và payback.

**Bài 5.** $i=3$ lời mời, $c=20\%$. Tính k và hệ số khuếch đại $1/(1-k)$.

**Bài 6 (tình huống).** Quán có 40 khách thân quen, Ellis 55% (22/40). Có kết luận đã có PMF không?

### Đáp án

1. Điểm = 30/80 = 37,5%; Wilson CI 95% = [27,7%; 48,5%] (bao trọn 40%) ⇒ **chưa kết luận**; cần thêm mẫu.
2. $n=1{,}96^2\times0{,}25/0{,}05^2=384{,}16\Rightarrow 385$.
3. $(360-300)\times4/200=1{,}2$ ⇒ hiệu suất tốt (> 0,75), có thể cân nhắc tăng đầu tư.
4. LTV $=200.000\times0{,}6/0{,}05=2.400.000$đ; LTV/CAC $=3{,}0$; payback $=800.000/120.000=6{,}67$ tháng.
5. $k=0{,}6$; khuếch đại $=1/(1-0{,}6)=2{,}5$ (mỗi 1.000 khách hạt giống ⇒ 2.500 khách tổng).
6. Không: mẫu nhỏ, nhóm là khách thân quen (thiên lệch). Wilson CI 95% cho 22/40 (55%) = [39,8%; 69,3%] (từ mã), cận dưới sát 40%; cần khảo sát khách lạ, thêm retention và truyền miệng.

---

## PHỤ LỤC: CHECKLIST PRODUCT-MARKET FIT TỔNG HỢP

**Trước khi nói "đã có PMF":**
- □ Phân khúc khách mục tiêu được mô tả cụ thể (không "ai cũng cần")
- □ Có ≥ 50-100 phản hồi Ellis từ khách đã dùng ≥ 2 lần; báo cáo kèm CI
- □ Retention cohort đi ngang ở mức > 0; cohort mới không kém cohort cũ
- □ Tỷ lệ khách đến từ truyền miệng/giới thiệu được ghi và tăng dần
- □ Bán được ở giá niêm yết; kiểm tra nhóm có khuyến mãi vs. không
- □ LTV/CAC ≥ 3 (hoặc lộ trình rõ) và payback chấp nhận được
- □ Không phụ thuộc 1-2 khách lớn/người thân
- □ Đã phân tích theo phân khúc, không chỉ điểm tổng
- □ Dữ liệu cá nhân thu thập có cơ sở, tối thiểu, bảo mật (cần đối chiếu Luật 91/2025/QH15)
- □ Có ngưỡng quyết định pivot/dừng đặt trước

**Trước khi scale:**
- □ Đạt đa số cổng ở 2.13 trong ≥ 2 kỳ liên tiếp
- □ Chi phí cố định mới có thể đảo ngược hoặc nằm trong runway
- □ Đã thử nhân bản ở **một** khu vực nhỏ trước

### Bảng công thức/chỉ số tổng hợp

| Chỉ số | Công thức | Ghi chú |
|---|---|---|
| Điểm Ellis | $k/n$ | Kèm Wilson CI |
| Wilson CI | xem 2.2.3 | $z=1{,}96$ cho 95% |
| Cỡ mẫu | $n=z^2p(1-p)/m^2$ | Sai số biên $m$ |
| Retention | $N_{c,t}/N_{c,0}$ | Theo cohort |
| Churn | $1-N_{c,t}/N_{c,t-1}$ | Theo kỳ |
| NPS | %Promoters − %Detractors | 9-10 vs 0-6 |
| k-factor | $i\times c$ | Khuếch đại $1/(1-k)$ nếu $k<1$ |
| LTV | $ARPU\times GM/churn$ | Dùng cửa sổ cố định khi ít dữ liệu |
| Payback | $CAC/(ARPU\times GM)$ | Tháng |
| CMGR | $(V_n/V_0)^{1/n}-1$ | Tăng trưởng gộp |
| Magic number | $(\Delta Q\ \text{rev}\times4)/S\&M_{t-1}$ | SaaS |

---

*Tài liệu tham khảo: Andreessen, M. (25/06/2007), "The only thing that matters" (Pmarchive, series "The Pmarca Guide to Startups"); Ellis, S. (2010), "How to Measure Product-Market Fit" (theo nguồn thứ cấp; ngưỡng 40% chưa có dữ liệu gốc công bố); Vohra, R., "How Superhuman built an engine to find product-market fit", First Round Review (review.firstround.com); SaaS Club podcast (số liệu 58%, thứ cấp); Olsen, D. (2015), *The Lean Product Playbook* (qua tóm tắt Mind the Product); a16z (16/09/2019), "Product-user fit comes before product-market fit"; Marmer, Herrmann, Dogrultan, Berman (2011), Startup Genome Report Extra: "Premature Scaling" (startupgenome.com, một số con số chưa kiểm chứng bản gốc); CB Insights, "Top Reasons Startups Fail" (qua Fortune, Inc., Angel Capital Association; số liệu 2014-2021 khác nhau); Reichheld, F. (2003), "The One Number You Need to Grow", HBR (cần đối chiếu); Graham, P., "The Airbnbs" (paulgraham.com); TechCrunch (30/05/2019), "The Slack origin story" và TechCrunch (12/02/2014) "Slack exits beta"; Slack Technologies S-1 (SEC, 2019); Motley Fool (29/04/2019); Wharton Knowledge, "What Webvan could have learned from Tesco"; Wikipedia "Webvan"; Yahoo Finance và TechCrunch (21/10/2020) về Quibi; e27 (03/10/2024), phỏng vấn founder Mio; DealStreetAsia về Telio; Luật Hỗ trợ DNNVV 04/2017/QH14, Nghị quyết 198/2025/QH15, Luật 91/2025/QH15 và NĐ 356/2025 (cần đối chiếu văn bản hiện hành); knowledge base nội bộ: 01-lean-startup, 04-mvp, 07-pivot, 06-growth-hacking, 08-startup-funding, CLV, Corporate Law, Data Privacy.*
