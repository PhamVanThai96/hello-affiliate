# 08. Thí nghiệm A/B (A/B Testing) - Từ "tôi nghĩ" đến "dữ liệu chứng minh" bằng thí nghiệm ngẫu nhiên có kiểm soát

> **Mục tiêu**: Hiểu bản chất của thí nghiệm kiểm soát ngẫu nhiên (Randomized Controlled Experiment) - công cụ duy nhất trả lời được câu hỏi nhân quả "nếu tôi đổi X thì kết quả Y có thật sự thay đổi không?". Biết thiết kế một A/B test đúng (giả thuyết, đơn vị ngẫu nhiên hóa, chỉ số chính/phụ/guardrail), tính cỡ mẫu và thời lượng, phân tích bằng z-test/t-test/khoảng tin cậy, phát hiện các lỗi làm hỏng thí nghiệm (SRM, peeking, nhiều chỉ số, novelty), và biết cách làm thí nghiệm khi lưu lượng thấp (Bayesian, thí nghiệm theo cửa hàng/ngày). Chủ SME Việt Nam áp dụng được cho website bán hàng, quảng cáo, email/Zalo, giá, khuyến mãi và bố trí cửa hàng.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST A/B TESTING TỔNG HỢP](#phụ-lục-checklist-ab-testing-tổng-hợp)

> **Phân vai trong thư mục**: file này là **thiết kế và vận hành thí nghiệm**. Lý thuyết kiểm định giả thuyết, p-value, khoảng tin cậy, sai số loại I/II, hồi quy nằm ở [`06-statistical-analysis.md`](./06-statistical-analysis.md) - ở đây chỉ dùng lại và trỏ sang, **không chép lại**. Tìm nguyên nhân từ dữ liệu quan sát (không ngẫu nhiên hóa) ở [`02-diagnostic-analytics.md`](./02-diagnostic-analytics.md); mô hình dự đoán ở file 03; tối ưu và bandit (học trong khi làm) ở [`04-prescriptive-analytics.md`](./04-prescriptive-analytics.md) mục 2.7; vẽ kết quả ở file 05; dashboard theo dõi thí nghiệm ở file 09. Ước lượng độ co giãn giá từ dữ liệu quan sát xem [`8-ECONOMICS/02-elasticity.md`](../8-ECONOMICS/02-elasticity.md); thí nghiệm giá trong file này là cách đo trực tiếp thay thế. Dữ liệu cá nhân xem [`9-business-law-and-ethics/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md).

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà A/B test giải quyết

Chủ shop online đổi nút "Mua ngay" từ màu xám sang màu đỏ. Tuần sau doanh thu tăng 9%. Có ăn mừng được không? Chưa. Cùng tuần đó có thể đang là tuần lương, có đợt quảng cáo Facebook mới, đối thủ hết hàng, hoặc đơn giản là dao động ngẫu nhiên. So sánh "trước và sau" luôn trộn lẫn tác động của thay đổi với **mọi thứ khác cùng thay đổi theo thời gian**.

A/B test giải quyết đúng vấn đề này: **chạy đồng thời hai (hoặc nhiều) phiên bản, chia khách ngẫu nhiên**, để mọi yếu tố khác (thời điểm, mùa vụ, kênh quảng cáo, thời tiết) ảnh hưởng đều như nhau lên hai nhóm. Chênh lệch còn lại, ngoài nhiễu ngẫu nhiên đo được, chỉ có thể do thay đổi ta thử.

Ba phản ứng điển hình khi gặp một ý tưởng cải tiến:

| Cách ra quyết định | Ưu điểm | Rủi ro |
|--------------------|---------|--------|
| **Ý kiến/trực giác** (người có chức vụ cao nhất quyết, HiPPO - Highest Paid Person's Opinion) | Nhanh, rẻ | Con người dự đoán kém hiệu ứng thực của ý tưởng; Bing từng xếp một thay đổi hạ ưu tiên rồi hóa ra tăng doanh thu 12% (xem Case 3.1) |
| **Trước-sau** (before/after) | Dễ làm, không cần công cụ | Nhầm lẫn với mùa vụ, xu hướng, chiến dịch khác (xem 1.4) |
| **A/B test** | Cho kết luận nhân quả có định lượng sai số | Tốn thời gian, cần đủ lưu lượng, dễ làm sai nếu không kỷ luật (peeking, SRM...) |

### 1.2. Nguồn gốc: Fisher, thí nghiệm lâm sàng và thí nghiệm trực tuyến

- **Ronald A. Fisher (1890-1962)**, nhà thống kê làm việc tại trạm nông nghiệp Rothamsted (Anh) những năm 1920, là người đặt nền móng cho thiết kế thí nghiệm hiện đại: *Statistical Methods for Research Workers* (1925) và *The Design of Experiments* (1935). Vấn đề của ông rất thực tế: một mảnh ruộng bón phân A cho năng suất cao hơn mảnh bón phân B, nhưng đất mảnh nào cũng khác nhau (độ ẩm, độ dốc, lịch sử canh tác). Giải pháp của Fisher: **phân phối ngẫu nhiên** phương án (phân A/B) cho các mảnh ruộng. Ngẫu nhiên hóa không làm hai nhóm giống hệt nhau, nhưng làm cho sự khác biệt còn lại **không có hệ thống**, từ đó sai số có thể đo bằng xác suất.
- **Thí nghiệm "cô gái nếm trà" (lady tasting tea)** (Fisher kể trong *The Design of Experiments*, 1935; chuyện được thuật lại rộng rãi, chi tiết bối cảnh Cambridge những năm 1920 cần đối chiếu nguồn gốc): một phụ nữ tuyên bố phân biệt được tách trà cho sữa vào trước hay cho trà vào trước. Fisher đề xuất 8 tách, 4 mỗi loại, thứ tự ngẫu nhiên. Nếu chỉ đoán mò, xác suất đoán đúng cả 8 tách là $1/\binom{8}{4} = 1/70 \approx 0{,}0143$ (đã kiểm tra bằng mã). Đây là hình mẫu của **kiểm định hoán vị (randomization test)**: phân phối của thống kê khi giả thuyết "không có hiệu ứng" đúng được **suy ra từ chính cách ngẫu nhiên hóa**, không cần giả định về hình dạng dữ liệu. Ta dùng lại ý này ở mục 2.10.
- **Thử nghiệm ngẫu nhiên có đối chứng (RCT) trong y học**: ví dụ nổi tiếng là thử nghiệm streptomycin điều trị lao của Hội đồng Nghiên cứu Y khoa Anh (MRC, công bố 1948) thường được nêu là một trong những RCT lâm sàng hiện đại đầu tiên. Logic y hệt: nhóm thuốc vs nhóm đối chứng, phân ngẫu nhiên.
- **Thí nghiệm kiểm soát trực tuyến (Online Controlled Experiments)**: các công ty web lớn (Amazon, Google, Microsoft, Booking.com...) từ đầu những năm 2000 chạy A/B test ở quy mô hàng nghìn thí nghiệm mỗi năm. Tài liệu nền tảng là sách **Kohavi, Tang, Xu (2020), *Trustworthy Online Controlled Experiments* (Cambridge University Press)**. Điểm mới so với nông nghiệp/y học: chi phí mỗi thí nghiệm rất thấp, số đơn vị rất lớn, kết quả có ngay - nhưng đổi lại có thêm nhiều "bẫy" kỹ thuật (SRM, peeking, hiệu ứng mạng) mà ta bàn ở mục II.

> **Thuật ngữ**: "A/B test" thường chỉ 2 phiên bản (A = đối chứng/control, B = biến thể/treatment). Với nhiều biến thể gọi là A/B/n; kết hợp nhiều yếu tố là thí nghiệm đa biến (multivariate/factorial). Về logic thống kê, tất cả đều là thí nghiệm kiểm soát ngẫu nhiên.

### 1.3. Logic cốt lõi: phản thực (counterfactual) và ngẫu nhiên hóa

**Vấn đề nhân quả cơ bản**: với một khách hàng, ta chỉ quan sát được **một** trong hai kết quả - họ thấy nút đỏ *hoặc* nút xám, không thể thấy cả hai. Hiệu ứng nhân quả của nút đỏ lên *một người* là $Y_i(\text{đỏ}) - Y_i(\text{xám})$, và ta không bao giờ thấy được hiệu này. Đây gọi là "vấn đề cơ bản của suy luận nhân quả" (Holland, 1986, thuật lại mô hình kết quả tiềm năng của Neyman 1923 và Rubin 1974).

**Cách thoát**: không đo hiệu ứng trên từng người mà đo **hiệu ứng trung bình** trên cả nhóm:

$$\text{ATE} = E[Y(B)] - E[Y(A)]$$

- $Y(B)$, $Y(A)$: kết quả tiềm năng của một khách nếu họ thấy phiên bản B hoặc A.
- Nếu **ngẫu nhiên hóa** việc gán A/B, nhóm A là mẫu đại diện cho tất cả khách *nếu họ thấy A*, và nhóm B đại diện cho tất cả khách *nếu họ thấy B*. Khi đó chênh lệch trung bình quan sát được là ước lượng **không chệch** của ATE.

```
        Toàn bộ khách truy cập (đủ điều kiện vào thí nghiệm)
                               │
                  ┌────────────┴────────────┐
                  │  Gán NGẪU NHIÊN (hash)  │   ← bước không thể thay thế
                  └────────────┬────────────┘
                 ┌─────────────┴─────────────┐
                 ▼                           ▼
          Nhóm A (đối chứng)          Nhóm B (biến thể)
          giống nhau TRUNG BÌNH       chỉ khác ở thứ ta thay đổi
          về mọi đặc điểm             (cùng thời gian, cùng kênh)
                 │                           │
                 ▼                           ▼
            đo chỉ số Y_A     ───────►    đo chỉ số Y_B
                       chênh lệch = hiệu ứng nhân quả + nhiễu ngẫu nhiên
                       (kiểm định thống kê tách hai phần này)
```

**Tại sao không tự chọn nhóm?** Nếu bạn cho khách "có vẻ quan tâm hơn" xem phiên bản B, mọi khác biệt sau đó có thể do chính lựa chọn đó (thiên lệch chọn mẫu - selection bias). Ngẫu nhiên hóa là cách duy nhất để **loại bỏ cả các yếu tố nhiễu bạn không biết** (unknown confounders).

### 1.4. A/B test so với phân tích quan sát và trước-sau

| Tiêu chí | A/B test | So sánh trước-sau | So sánh nhóm quan sát (ví dụ khách có dùng tính năng vs không) |
|----------|----------|-------------------|--------------------------------------------------------------|
| Kiểm soát mùa vụ/chiến dịch cùng lúc | Có (chạy song song) | Không | Phần nào |
| Loại bỏ nhiễu chưa biết | Có (ngẫu nhiên hóa) | Không | Không |
| Kết luận nhân quả | Có | Yếu | Yếu (tương quan) |
| Chi phí/độ khó | Cần công cụ, lưu lượng | Rất thấp | Thấp |
| Khi nào dùng | Có thể can thiệp và đo | Không còn cách khác (lịch sử), cần cẩn trọng | Khám phá giả thuyết (xem file 02), sau đó kiểm chứng bằng A/B |

Ví dụ thiên lệch chọn mẫu: "Khách dùng chương trình tích điểm chi nhiều gấp 2 lần khách không dùng". Có thể chương trình tích điểm làm họ chi nhiều hơn, hoặc **khách vốn chi nhiều thì mới đăng ký tích điểm** (nguyên nhân ngược chiều). Chỉ ngẫu nhiên hóa lời mời tham gia mới tách được hai khả năng.

### 1.5. Bảng thuật ngữ nền tảng

| Thuật ngữ | Nghĩa | Ví dụ SME |
|-----------|-------|-----------|
| Đối chứng (Control, A) | Phiên bản hiện tại | Trang sản phẩm cũ |
| Biến thể (Treatment/Variant, B) | Phiên bản thử | Trang có banner "Freeship từ 299k" |
| Đơn vị ngẫu nhiên hóa (Randomization unit) | Thứ được chia ngẫu nhiên | Khách (cookie/user ID), phiên, cửa hàng, ngày |
| Chỉ số chính (Primary metric / OEC) | Chỉ số quyết định thắng thua | Tỷ lệ chuyển đổi mua hàng |
| Chỉ số bảo vệ (Guardrail metric) | Chỉ số không được xấu đi | Tốc độ tải trang, tỷ lệ hoàn đơn, biên lợi nhuận |
| Hiệu ứng tối thiểu phát hiện (MDE) | Hiệu ứng nhỏ nhất đáng phát hiện | +10% tương đối tỷ lệ chuyển đổi |
| Độ mạnh kiểm định (Power, $1-\beta$) | Xác suất phát hiện hiệu ứng thật bằng MDE | 80% |
| Mức ý nghĩa ($\alpha$) | Xác suất báo "có hiệu ứng" khi thật ra không | 5% |
| Uplift (lift) | Chênh lệch tương đối so với đối chứng | $(p_B - p_A)/p_A$ |
| SRM | Tỷ lệ mẫu thực tế lệch tỷ lệ thiết kế | Chia 50/50 mà ra 50.000 vs 48.800 |
| A/A test | Chạy hai nhóm giống hệt để kiểm tra hệ thống | Kiểm tra công cụ chia nhóm |

### 1.6. Quy trình A/B test 8 bước

```
 1 Ý tưởng + dữ liệu nền ──► 2 Giả thuyết cụ thể ──► 3 Thiết kế (đơn vị, chỉ số, MDE)
                                                              │
 8 Ghi nhận bài học + lưu     7 Quyết định (ra mắt /          4 Tính cỡ mẫu + thời lượng
   vào sổ thí nghiệm            dừng / lặp lại)                │
        ▲                          ▲                          ▼
        └───────────── 6 Phân tích (sau khi đủ mẫu) ◄── 5 Chạy + kiểm tra chất lượng
                                                              (SRM, A/A, giám sát guardrail)
```

Quy tắc vàng: **quyết định trước, nhìn sau**. Giả thuyết, chỉ số chính, cỡ mẫu, thời lượng và quy tắc ra quyết định phải được viết **trước khi** thấy dữ liệu (xem mục 2.1, 2.6).

---

## II. Chi tiết từng thành phần

### 2.1. Thiết kế thí nghiệm

#### 2.1.1. Giả thuyết (Hypothesis)

Giả thuyết tốt có **nguyên nhân - thay đổi - kết quả đo được - lý do**:

> *Vì* khảo sát cho thấy 31% người bỏ giỏ nêu "phí ship bất ngờ" (lý do), *nên* nếu hiển thị "Freeship từ 299.000đ" ngay trên trang sản phẩm (thay đổi), *thì* tỷ lệ khách thêm giỏ rồi thanh toán sẽ tăng (kết quả), đo bằng tỷ lệ chuyển đổi từ phiên sang đơn hàng, MDE +20% tương đối (mức đáng kể).

Phân biệt hai loại giả thuyết thống kê trong kiểm định (chi tiết ở file 06): $H_0$: không có chênh lệch ($p_B = p_A$); $H_1$: có chênh lệch. Giả thuyết kinh doanh ở trên là *lý do ta nghĩ $H_1$ đúng*; phần thống kê chỉ quyết định có bác bỏ $H_0$ hay không.

**Tại sao phải viết giả thuyết trước?** Vì nếu không, sau thí nghiệm bạn sẽ "tìm" ra một câu chuyện giải thích bất cứ kết quả nào (HARKing - Hypothesizing After Results are Known). Ghi trước buộc bạn trả lời: "Nếu kết quả là phẳng thì ta học được gì? Nếu xấu đi thì sao?".

#### 2.1.2. Đơn vị ngẫu nhiên hóa và đơn vị phân tích

| Đơn vị | Dùng khi | Ưu | Nhược |
|--------|----------|-----|-------|
| **Người dùng** (user ID/đăng nhập) | Có tài khoản, trải nghiệm xuyên phiên | Nhất quán qua các lần ghé | Cần đăng nhập |
| **Cookie/thiết bị** | Khách vãng lai trên web | Dễ | Một người nhiều thiết bị, xóa cookie => thấy cả A lẫn B |
| **Phiên** (session) | Thay đổi nhỏ, tức thời | Nhiều mẫu hơn | Một người thấy cả A và B, hiệu ứng ghi nhớ gây nhiễu |
| **Cửa hàng/khu vực** | Thí nghiệm offline (giá, bố trí) | Không lộ cho khách thấy hai giá | Rất ít đơn vị => ít sức mạnh (xem 2.10) |
| **Ngày/ca** (switchback) | Không chia được khách cùng lúc | Dùng được khi hiệu ứng mạng | Hiệu ứng tồn dư sang ngày sau |

**Nguyên tắc**: đơn vị ngẫu nhiên hóa phải **đủ thô** để mọi thứ có thể "lan" (lây) từ biến thể sang đối chứng nằm trong cùng đơn vị. Nếu đơn vị phân tích (ví dụ phiên) **nhỏ hơn** đơn vị ngẫu nhiên hóa (ví dụ người dùng), các phiên của cùng một người không độc lập; phải tính sai số chuẩn ở mức đơn vị ngẫu nhiên hóa (delta method hoặc gộp theo người), nếu không p-value sẽ quá lạc quan.

**Điều kiện SUTVA** (Stable Unit Treatment Value Assumption, Rubin): kết quả của một đơn vị chỉ phụ thuộc phương án nó nhận, không bị ảnh hưởng bởi phương án của đơn vị khác. Vi phạm khi có tương tác (mạng xã hội, giới thiệu bạn, tồn kho dùng chung): xem 2.11.

**Cách chia ngẫu nhiên đáng tin cậy**: băm (hash) ID cố định cùng "muối" riêng của thí nghiệm, lấy phần dư để chia nhóm: cùng người luôn rơi cùng nhóm, thí nghiệm khác nhau dùng muối khác nhau để không tương quan với nhau. Không chia theo "ngày chẵn/lẻ" hay "chữ cái đầu tên" vì dễ trùng với thói quen có hệ thống.

#### 2.1.3. Phân loại chỉ số: chính, phụ, guardrail, OEC

| Loại | Vai trò | Quy tắc | Ví dụ (shop online) |
|------|---------|---------|---------------------|
| **Chỉ số chính / OEC** (Overall Evaluation Criterion) | Quyết định ra mắt | Chọn **1** (hoặc 1 chỉ số tổng hợp), nhạy với thay đổi, gắn với giá trị dài hạn | Doanh thu thực/phiên hoặc tỷ lệ chuyển đổi |
| **Chỉ số phụ** (secondary/diagnostic) | Giải thích "tại sao" | Không dùng để tuyên bố thắng | Tỷ lệ thêm giỏ, giá trị đơn trung bình (AOV) |
| **Guardrail** | Phát hiện tác hại | Có ngưỡng "không được xấu hơn X" | Tỷ lệ hoàn/hủy đơn, thời gian tải trang, khiếu nại, biên gộp |

**OEC** (thuật ngữ do nhóm Ronny Kohavi dùng): vì một chỉ số đơn lẻ dễ bị "chơi". Ví dụ tối ưu "tỷ lệ nhấp" thì dùng tiêu đề giật gân; tối ưu "doanh thu quảng cáo" thì nhồi quảng cáo hủy trải nghiệm. Cách xử lý: chọn chỉ số bám sát giá trị dài hạn (ví dụ doanh thu trừ chi phí, hoặc tỷ lệ khách quay lại) cộng guardrail. Với SME, OEC đơn giản và đủ dùng: **lợi nhuận gộp trên mỗi phiên** hoặc **đơn hàng không hoàn trên mỗi phiên**.

**Chỉ số tỷ số** (ví dụ doanh thu/phiên, đơn/người dùng): tử số và mẫu số cùng ngẫu nhiên nên phương sai không phải $p(1-p)/n$ đơn giản; cần delta method (Python/SQL tổng hợp theo người) hoặc bootstrap. Trong file này, ví dụ chính dùng tỷ lệ (nhị phân theo phiên) và giá trị đơn (trung bình trên đơn).

#### 2.1.4. Điều kiện chọn đối tượng và "độ pha loãng"

Chỉ đưa vào phân tích những người **thật sự chạm** vào thay đổi (ví dụ chỉ khách xem trang sản phẩm có banner, không tính khách chỉ vào trang chủ). Nếu đo cả những người không bị ảnh hưởng, hiệu ứng bị **pha loãng**, MDE tương đối nhỏ lại và mẫu cần nhiều hơn. Điều kiện chọn phải xác định *trước* và được áp dụng giống nhau cho cả A và B (kích hoạt - triggering - phải dựa trên điều kiện xảy ra ở cả hai nhóm).

### 2.2. Cỡ mẫu và độ mạnh (power)

#### 2.2.1. Vì sao phải tính cỡ mẫu trước?

Có hai loại sai lầm (chi tiết file 06): sai lầm loại I ($\alpha$, báo "có hiệu ứng" khi không có) và loại II ($\beta$, bỏ sót hiệu ứng thật). Với mẫu nhỏ, phép kiểm định **thiếu sức mạnh**: hiệu ứng thật +20% vẫn có thể cho p-value 0,3 vì nhiễu lớn. Hệ quả kép: bạn bỏ sót ý tưởng tốt, và những kết quả "có ý nghĩa" tìm thấy thường **phóng đại** hiệu ứng (winner's curse, xem 2.7.3). Tính cỡ mẫu trước trả lời: *"Tôi cần bao nhiêu khách và bao nhiêu ngày để biết được điều mình muốn biết?"*. Nếu đáp án là "9 tháng", đừng làm test (xem 2.9).

#### 2.2.2. Công thức cho tỷ lệ

Với hai nhóm cân bằng, mỗi nhóm $n$, tỷ lệ nền $p_1$ và tỷ lệ mong phát hiện $p_2 = p_1(1+\text{MDE})$:

$$n = \frac{\left( z_{1-\alpha/2}\sqrt{2\bar p(1-\bar p)} + z_{1-\beta}\sqrt{p_1(1-p_1)+p_2(1-p_2)} \right)^2}{(p_2-p_1)^2}, \qquad \bar p = \frac{p_1+p_2}{2}$$

- $z_{1-\alpha/2}$: giá trị chuẩn tắc ứng với mức ý nghĩa hai phía (1,96 với $\alpha = 0{,}05$).
- $z_{1-\beta}$: ứng với power (0,8416 với 80%; 1,2816 với 90%).
- $p_2 - p_1$: hiệu ứng tuyệt đối cần phát hiện ($\delta$).

**Logic**: ta cần khoảng cách giữa hai tỷ lệ ($\delta$) lớn hơn "tổng sai số cho phép": một phần để giữ $\alpha$ (nhân $z_{1-\alpha/2}$ với sai số dưới $H_0$), một phần để đạt power (nhân $z_{1-\beta}$ với sai số dưới $H_1$). Cỡ mẫu tỷ lệ nghịch với $\delta^2$: **muốn phát hiện hiệu ứng nhỏ bằng một nửa thì cần mẫu gấp 4 lần**.

Dạng gần đúng thường dùng: $n \approx 16\,\sigma^2/\delta^2$ cho power 80% và $\alpha = 5\%$ (hệ số 16 ≈ $2(1{,}96+0{,}84)^2$), với $\sigma^2 = p_1(1-p_1)$ cho tỷ lệ. Quy tắc nhanh (rule of thumb), sai lệch vài % đến chục %.

#### 2.2.3. Công thức cho trung bình (ví dụ giá trị đơn hàng)

$$n = \frac{2\,(z_{1-\alpha/2}+z_{1-\beta})^2\,\sigma^2}{\delta^2}$$

- $\sigma$: độ lệch chuẩn của chỉ số trên mỗi đơn vị (ước từ dữ liệu lịch sử).
- $\delta$: chênh lệch trung bình tối thiểu cần phát hiện.

Dữ liệu doanh thu thường **lệch phải** (vài đơn rất lớn), nên $\sigma$ lớn (xấp xỉ bằng hoặc hơn trung bình), do đó thí nghiệm trên doanh thu cần nhiều mẫu hơn thí nghiệm trên tỷ lệ chuyển đổi. Cách giảm phương sai: cắt đuôi (winsorize) có quy tắc ghi trước, dùng chỉ số tỷ lệ, hoặc dùng kỹ thuật **CUPED** (Deng, Xu, Kohavi, Walker - Microsoft, 2013): hiệu chỉnh bằng giá trị chỉ số của chính người đó trong giai đoạn trước thí nghiệm để giảm phương sai (giới thiệu ở mức khái niệm, hiệu quả phụ thuộc mức tương quan trước-sau).

#### 2.2.4. MDE, power và các đòn bẩy

| Muốn giảm cỡ mẫu | Đánh đổi |
|------------------|----------|
| Tăng MDE (chấp nhận chỉ phát hiện hiệu ứng lớn) | Bỏ sót cải tiến nhỏ nhưng có giá trị |
| Giảm power (80% => 70%) | Tăng rủi ro bỏ sót |
| Tăng $\alpha$ (5% => 10%) | Nhiều dương tính giả hơn |
| Chọn chỉ số phương sai thấp hơn / CUPED | Cần dữ liệu trước thí nghiệm |
| Dùng chỉ số gần hành vi hơn (nhấp, thêm giỏ) | Có thể không dịch thành doanh thu |
| Chỉ lấy người thật sự bị tác động (triggered) | Phải định nghĩa trước |

#### 2.2.5. Mã Python (đã chạy, numpy/scipy) - cỡ mẫu và kiểm tra bằng mô phỏng

```python
import numpy as np
from math import sqrt, ceil
from scipy import stats

def n_per_arm_prop(p1, p2, alpha=0.05, power=0.80):
    za, zb = stats.norm.ppf(1 - alpha/2), stats.norm.ppf(power)
    pbar = (p1 + p2) / 2
    return (za*sqrt(2*pbar*(1-pbar)) + zb*sqrt(p1*(1-p1) + p2*(1-p2)))**2 / (p2 - p1)**2

def n_per_arm_mean(sd, delta, alpha=0.05, power=0.80):
    return 2*(stats.norm.ppf(1 - alpha/2) + stats.norm.ppf(power))**2 * sd**2 / delta**2

for p1, rel in [(0.03, 0.20), (0.03, 0.10), (0.03, 0.05), (0.10, 0.10), (0.50, 0.05)]:
    p2 = p1*(1 + rel)
    print(p1, rel, round(p2, 4), ceil(n_per_arm_prop(p1, p2)))
print("trung binh:", ceil(n_per_arm_mean(300, 22.5)), ceil(n_per_arm_mean(300, 45)))

# Kiem tra bang mo phong: power ~80%, alpha ~5% (A/A)
rng = np.random.default_rng(2026)
p1, p2 = 0.03, 0.036
n = ceil(n_per_arm_prop(p1, p2)); R = 4000
def reject(pa_true, pb_true):
    a, b = rng.binomial(n, pa_true), rng.binomial(n, pb_true)
    pp = (a + b) / (2*n); se = sqrt(2*pp*(1-pp)/n)
    return abs((b - a)/n / se) > 1.96
print("n =", n,
      "power mo phong =", np.mean([reject(p1, p2) for _ in range(R)]),
      "alpha mo phong (A/A) =", np.mean([reject(p1, p1) for _ in range(R)]))
```

Kết quả khi chạy (seed 2026; số mẫu làm tròn lên): các cặp (tỷ lệ nền, MDE tương đối) cho số mẫu **mỗi nhóm** như bảng dưới; mô phỏng cho power ≈ 0,797 và alpha ≈ 0,048 (xấp xỉ 0,80 và 0,05, sai số mô phỏng ±0,01).

| Tỷ lệ nền $p_1$ | MDE tương đối | $p_2$ | Cỡ mẫu / nhóm | Tổng 2 nhóm |
|----------------|---------------|-------|---------------|-------------|
| 3% | +20% | 3,6% | 13.914 | 27.828 |
| 3% | +10% | 3,3% | 53.211 | 106.422 |
| 3% | +5% | 3,15% | 207.938 | 415.876 |
| 10% | +10% | 11% | 14.751 | 29.502 |
| 50% | +5% | 52,5% | 6.275 | 12.550 |

Ví dụ trung bình: $\sigma = 300$ nghìn đồng, trung bình 450 nghìn, muốn phát hiện +5% (22,5 nghìn) cần **2.791** đơn mỗi nhóm; muốn phát hiện +10% (45 nghìn) cần **698** đơn mỗi nhóm.

Quan sát đáng nhớ: nửa MDE (20% → 10%) làm mẫu tăng **3,8 lần** (53.211/13.914), gần 4 lần đúng như quy luật $1/\delta^2$. Tỷ lệ nền thấp (3%) cần nhiều mẫu hơn tỷ lệ nền 10% cho cùng MDE tương đối vì phương sai tương đối lớn hơn.

**Đường power theo cỡ mẫu** (tỷ lệ 3% → 3,6%, đã tính): mỗi nhóm 2.000 → power 18,5%; 5.000 → 39,0%; 10.000 → 66,1%; 14.000 → 80,3%; 20.000 → 91,9%. Một test chỉ có 5.000 khách mỗi nhóm bỏ sót hiệu ứng +20% thật tới 61% số lần.

### 2.3. Thời lượng thí nghiệm, mùa vụ và hiệu ứng mới lạ

#### 2.3.1. Từ cỡ mẫu sang số ngày

$$\text{Số ngày} \geq \frac{2n}{\text{số đơn vị đủ điều kiện mỗi ngày} \times \text{tỷ lệ lưu lượng đưa vào test}}$$

Sau đó **làm tròn lên thành số tuần nguyên**. Lý do: hành vi khách theo chu kỳ tuần (cuối tuần khác ngày thường, ngày lương khác giữa tháng). Một test 10 ngày chứa 2 cuối tuần + 8 ngày thường sẽ đại diện sai chu kỳ. Mốc tối thiểu thường được khuyến nghị: ít nhất 1 tuần đầy đủ, thường 2 tuần để thấy hiệu ứng thích nghi.

Ví dụ: shop online có 1.500 phiên đủ điều kiện/ngày, chia 50/50 (750 phiên/nhóm/ngày). Cần 13.914 mỗi nhóm => $13.914/750 = 18{,}6$ ngày => làm tròn **21 ngày (3 tuần)**. Nếu muốn MDE +10% (53.211 mỗi nhóm) cần $\approx 71$ ngày, và MDE +5% cần $\approx 277$ ngày: không thực tế => đổi thiết kế (xem 2.9).

#### 2.3.2. Mùa vụ và sự kiện

- Không chạy xuyên các sự kiện làm lệch hành vi bất thường (Tết, 11.11, 12.12, Black Friday, đợt xả kho) trừ khi chính sự kiện là bối cảnh muốn kiểm tra - khi đó kết quả **chỉ áp dụng cho bối cảnh đó**.
- Hiệu ứng có thể khác theo chu kỳ (lương, mùa mưa). Một test ra mắt đúng "tuần lương" cho kết quả ngoại suy kém sang tuần thường.

#### 2.3.3. Hiệu ứng mới lạ (novelty) và hiệu ứng làm quen (primacy)

- **Novelty**: khách thích thử cái mới, nên hiệu ứng ban đầu cao rồi **giảm dần** về mức thật.
- **Primacy / change aversion**: khách quen cái cũ, ban đầu phản ứng tiêu cực rồi thích nghi, hiệu ứng **tăng dần**.

Cách phát hiện: vẽ hiệu ứng theo tuần (hoặc chỉ nhìn khách mới so với khách cũ). Nếu hiệu ứng suy giảm đều, kết quả toàn kỳ là trung bình của giai đoạn "mới lạ" và "thật" và sẽ phóng đại lợi ích dài hạn.

```python
import numpy as np
rng = np.random.default_rng(3)
days, n = 28, 1000
lift = 0.30*np.exp(-np.arange(days)/6) + 0.05   # hieu ung tuong doi: 35% -> ~5% (gia lap)
cA = rng.binomial(n, 0.03, days)
cB = rng.binomial(n, 0.03*(1 + lift))
for w in range(4):
    s = slice(7*w, 7*w + 7); a, b = cA[s].sum(), cB[s].sum()
    print("tuan", w+1, round(a/(7*n), 4), round(b/(7*n), 4), "uplift tuong doi", round(b/a - 1, 3))
print("ca ky:", round(cB.sum()/cA.sum() - 1, 3))
```

Kết quả (seed 3, dữ liệu giả lập): uplift tương đối theo tuần **+25,9%, +12,5%, +6,8%, +0,9%**; cả kỳ +11,1% - con số này che mất việc hiệu ứng đã tắt dần về ~0-5% (hiệu ứng thật đặt trong mô phỏng ở ngày 28 là 5,3%). Chủ shop chỉ nhìn tổng kỳ sẽ kết luận "+11%" rồi kỳ vọng sai.

### 2.4. Phân tích kết quả

Phần lý thuyết kiểm định (z-test, t-test, p-value, khoảng tin cậy) xem file 06. Ở đây là **cách áp dụng vào A/B** và các đại lượng đặc thù: uplift tương đối, lift, khoảng tin cậy của tỷ số.

#### 2.4.1. Kiểm định z cho hai tỷ lệ

Với $x_A, x_B$ là số chuyển đổi, $n_A, n_B$ cỡ mẫu, $\hat p_A = x_A/n_A$, $\hat p_B = x_B/n_B$:

$$z = \frac{\hat p_B - \hat p_A}{\sqrt{\hat p(1-\hat p)\left(\frac{1}{n_A}+\frac{1}{n_B}\right)}}, \qquad \hat p = \frac{x_A+x_B}{n_A+n_B}$$

**Tại sao dùng $\hat p$ gộp ở mẫu số?** Vì kiểm định hỏi "nếu $H_0$ đúng (hai nhóm cùng tỷ lệ) thì chênh lệch này hiếm đến đâu?". Dưới $H_0$, cả hai nhóm cùng một $p$ và ước lượng tốt nhất của $p$ là tỷ lệ gộp. (z-test hai tỷ lệ tương đương kiểm định chi-bình phương 2x2 không hiệu chỉnh liên tục: $z^2 = \chi^2$, đã kiểm tra: 8,056.)

**Khoảng tin cậy cho hiệu** (dùng sai số không gộp vì không còn giả định $H_0$):

$$(\hat p_B - \hat p_A) \pm 1{,}96\sqrt{\frac{\hat p_A(1-\hat p_A)}{n_A}+\frac{\hat p_B(1-\hat p_B)}{n_B}}$$

**Uplift tương đối** $= (\hat p_B-\hat p_A)/\hat p_A$. Khoảng tin cậy cho **tỷ số** $\hat p_B/\hat p_A$ dùng delta method (hoặc log):

$$\operatorname{SE}(\ln r) \approx \sqrt{\frac{1-\hat p_B}{n_B\hat p_B}+\frac{1-\hat p_A}{n_A\hat p_A}}, \qquad r = \hat p_B/\hat p_A$$

Khoảng tin cậy $r$ là $\exp(\ln r \pm 1{,}96\cdot\operatorname{SE})$. Không được lấy khoảng tin cậy của hiệu chia cho $\hat p_A$ một cách ngây thơ vì $\hat p_A$ cũng có sai số.

#### 2.4.2. Kiểm định t (Welch) cho trung bình

Với chỉ số liên tục (giá trị đơn hàng, doanh thu/khách):

$$t = \frac{\bar y_B - \bar y_A}{\sqrt{s_A^2/n_A + s_B^2/n_B}}$$

Dùng phiên bản Welch (không giả định phương sai bằng nhau). Với mẫu lớn (hàng nghìn) và dữ liệu lệch phải, định lý giới hạn trung tâm làm trung bình xấp xỉ chuẩn nên t-test vẫn dùng được; nhưng một vài đơn ngoại cỡ có thể chi phối, nên kiểm tra phân phối và quy tắc cắt đuôi ghi trước.

#### 2.4.3. Mã Python (đã chạy) - phân tích đầy đủ trên dữ liệu giả lập

```python
import numpy as np
from math import sqrt
from scipy import stats

rng = np.random.default_rng(8)            # seed 8
n = 14000
xA = rng.binomial(n, 0.030); xB = rng.binomial(n, 0.0355)   # "su that" gia lap: 3,0% va 3,55%
pA, pB = xA/n, xB/n
pp = (xA + xB)/(2*n); se0 = sqrt(pp*(1-pp)*2/n)
z = (pB - pA)/se0; p_val = 2*stats.norm.sf(abs(z))
se = sqrt(pA*(1-pA)/n + pB*(1-pB)/n); d = pB - pA
r = pB/pA; slog = sqrt((1-pB)/(n*pB) + (1-pA)/(n*pA))
print(xA, xB, round(pA, 5), round(pB, 5))
print("z", round(z, 3), "p", round(p_val, 5))
print("hieu", round(d, 5), "CI", round(d-1.96*se, 5), round(d+1.96*se, 5))
print("uplift", round(d/pA, 4), "CI tuong doi", round(np.exp(np.log(r)-1.96*slog)-1, 4), round(np.exp(np.log(r)+1.96*slog)-1, 4))

# SRM: kiem dinh chi-binh phuong ty le chia nhom
for nA, nB in [(14000, 14000), (14180, 13820), (50000, 48800)]:
    print(nA, nB, "SRM p =", stats.chisquare([nA, nB]).pvalue)

# Gia tri don hang (AOV), seed 81
rng = np.random.default_rng(81); m = 2800
A = rng.lognormal(np.log(380_000) - 0.5*0.6**2, 0.6, m)
B = rng.lognormal(np.log(395_000) - 0.5*0.6**2, 0.6, m)
t = stats.ttest_ind(B, A, equal_var=False)
dd = B.mean() - A.mean(); sed = sqrt(A.var(ddof=1)/m + B.var(ddof=1)/m)
print(round(A.mean()), round(B.mean()), "t", round(t.statistic, 3), "p", round(t.pvalue, 5), "CI", round(dd-1.96*sed), round(dd+1.96*sed))
```

Kết quả: A có **400/14.000 = 2,857%**, B **483/14.000 = 3,450%**; $z = 2{,}838$, $p = 0{,}0045$; hiệu $+0{,}593$ điểm phần trăm, khoảng tin cậy 95% $[0{,}184;\ 1{,}002]$ điểm phần trăm; uplift tương đối **+20,75%** với khoảng tin cậy 95% **[+6,0%; +37,6%]** (theo log). SRM: 14.000/14.000 → p = 1; 14.180/13.820 → p = 0,031; 50.000/48.800 → p = 0,00013. Giá trị đơn hàng: trung bình A 374.254 đ, B 399.095 đ; $t = 3{,}60$, $p = 0{,}0003$; chênh $+24.841$ đ, khoảng tin cậy 95% $[11.321;\ 38.362]$ đ.

#### 2.4.4. Đọc kết quả đúng

1. **p-value không phải xác suất "B tốt hơn A"**. Nó là xác suất thấy chênh lệch lớn như vậy (hoặc hơn) *nếu* không có hiệu ứng thật.
2. **Báo cáo kích thước hiệu ứng + khoảng tin cậy, không chỉ "có ý nghĩa/không"**. Khoảng [+6%; +37,6%] nói rõ: hiệu ứng dương gần chắc chắn nhưng chênh lệch giữa mức thấp nhất và cao nhất rất lớn; kế hoạch tài chính nên dùng mức thấp, không dùng +20,75%.
3. **Ý nghĩa thống kê ≠ ý nghĩa thực tế**. Mẫu quá lớn làm +0,1% cũng "có ý nghĩa". Luôn so với MDE và chi phí triển khai.
4. **Không có ý nghĩa ≠ không có hiệu ứng**. Khi khoảng tin cậy rộng, kết luận đúng là "chưa đủ bằng chứng", không phải "B vô dụng".
5. **Winner's curse**: kết quả được chọn *vì* nổi bật thường phóng đại hiệu ứng thật (xem 2.7.3).

| Kết quả | Khoảng tin cậy của hiệu | Quyết định gợi ý |
|---------|-------------------------|------------------|
| Có ý nghĩa, cận dưới vượt MDE kinh tế | Toàn bộ trên mức hòa vốn | Ra mắt |
| Có ý nghĩa, cận dưới > 0 nhưng dưới MDE | Dương nhưng nhỏ | Ra mắt nếu chi phí thấp; kỳ vọng sát cận dưới |
| Không ý nghĩa, khoảng hẹp quanh 0 | Loại trừ được hiệu ứng ≥ MDE | Dừng ý tưởng, ghi bài học |
| Không ý nghĩa, khoảng rộng | Không loại được cả hiệu ứng lớn lẫn âm | Chưa kết luận: thu thêm dữ liệu hoặc đổi thiết kế |
| Xấu đi ở guardrail | Cận trên chạm ngưỡng | Không ra mắt dù chỉ số chính tốt |

### 2.5. SRM (Sample Ratio Mismatch) và các kiểm tra chất lượng

#### 2.5.1. SRM là gì và vì sao nó nghiêm trọng

Bạn thiết kế chia 50/50 mà thực tế thu được 50.000 khách ở A và 48.800 ở B. Chênh 1.200 trông nhỏ (2,4%) nhưng với mẫu lớn, nếu việc chia thật sự ngẫu nhiên 50/50 thì sai lệch này **gần như không thể do ngẫu nhiên**: chi-bình phương = $(50.000-49.400)^2/49.400 + (48.800-49.400)^2/49.400 = 14{,}57$, $p = 0{,}00013$ (đã tính).

SRM nghĩa là *cơ chế gán hoặc ghi nhận dữ liệu bị lỗi*. Hệ quả: hai nhóm **không còn là mẫu ngẫu nhiên tương đương**, mọi kết luận nhân quả mất hiệu lực, dù chênh lệch chỉ số trông "đẹp". Nguyên tắc: **kiểm tra SRM trước khi nhìn kết quả**; nếu có SRM, dừng, tìm nguyên nhân, không báo kết quả.

Ngưỡng cảnh báo: nhiều tài liệu thực hành (Kohavi và cộng sự) khuyến nghị dùng ngưỡng p rất nhỏ như 0,001 để hạn chế báo động giả khi kiểm tra liên tục (cần đối chiếu sách). Ví dụ 14.180/13.820 (p = 0,031) chưa vượt ngưỡng 0,001 nhưng đáng ghi nhận; 14.210/13.790 (p = 0,012) tương tự.

#### 2.5.2. Nguyên nhân SRM thường gặp

| Nguyên nhân | Cơ chế | Cách phát hiện/khắc phục |
|-------------|--------|--------------------------|
| Biến thể tải chậm hơn | Khách bỏ đi trước khi script ghi nhận được vào B | So sánh tỷ lệ mất theo nhóm; đo thời gian tải |
| Chuyển hướng (redirect) khác nhau | Phiên bản B qua redirect, mất một số lượt | Gán nhóm ở phía máy chủ trước khi trả trang |
| Bot/crawler | Hành vi bot khác giữa hai phiên bản | Lọc bot trước; so sánh theo user agent |
| Lỗi ghi nhận (tracking) | Sự kiện chỉ bắn ở B | Kiểm tra sự kiện từng nhánh; A/A test |
| Gán nhóm không ngẫu nhiên | Hash lệch, lọc điều kiện khác nhau hai nhóm | Xem lại thuật toán; điều kiện lọc áp dụng sau gán |
| Thay đổi tỷ lệ giữa chừng | Tăng lưu lượng B ở ngày 5 (ramp) | Phân tích theo giai đoạn tỷ lệ; không gộp |

#### 2.5.3. Các kiểm tra chất lượng khác

- **A/A test**: chạy hai nhóm giống hệt. Kết quả đúng: p-value phân phối đều, chỉ ~5% "có ý nghĩa" ở $\alpha = 5\%$ (ví dụ mô phỏng ở 2.2.5 cho 4,8%). Nếu thấy ~15% "có ý nghĩa" ở A/A, hệ thống đo/kiểm định có vấn đề (ví dụ phương sai sai vì đơn vị phân tích khác đơn vị ngẫu nhiên).
- **Kiểm tra cân bằng đặc điểm trước thí nghiệm** (khách mới/cũ, thiết bị, kênh): nếu lệch nặng giữa hai nhóm => nghi lỗi chia nhóm.
- **Kiểm tra tính nhất quán**: một người không được thấy cả A và B (trừ khi chủ ý thiết kế); xóa cookie/đổi thiết bị gây lẫn.
- **Giám sát guardrail liên tục** (khác với giám sát chỉ số chính để dừng sớm vì thắng): dừng ngay nếu tác hại nghiêm trọng (lỗi thanh toán, tỷ lệ hủy đơn tăng vọt).
- **Kiểm tra thay đổi ngoài ý muốn**: đảm bảo B chỉ khác A ở đúng điều muốn thử (một lỗi code nhỏ cũng là "biến thể").

### 2.6. Peeking (nhìn kết quả giữa chừng) và kiểm định tuần tự

#### 2.6.1. Vấn đề

Test được thiết kế cho **một lần phân tích ở cuối** với mẫu cố định $n$. Nếu bạn mở bảng điều khiển mỗi ngày, thấy "p < 0,05" thì dừng và tuyên bố thắng, bạn đang chạy **nhiều lần kiểm định** trên cùng dữ liệu tích lũy. Mỗi lần có cơ hội báo nhầm; tổng xác suất báo nhầm vượt xa 5%.

Mô phỏng (A/A: không có hiệu ứng thật, tỷ lệ 3%, 14.000 mỗi nhóm, 5.000 lần chạy, seed 2027):

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(2027)
R, N, K = 5000, 14000, 10
x = rng.random((R, 2, N)) < 0.03
cs = np.cumsum(x, axis=2)

def zstats(K2):
    out = []
    for c in np.linspace(N/K2, N, K2).astype(int):
        a, b = cs[:, 0, c-1], cs[:, 1, c-1]
        pp = (a + b)/(2*c); se = np.sqrt(2*pp*(1-pp)/c)
        out.append((b - a)/c/se)
    return np.array(out)

for K2 in [1, 2, 5, 10, 20]:
    print("so lan nhin", K2, round((np.abs(zstats(K2)) > 1.96).any(axis=0).mean(), 4))
Z = zstats(K)
print("Bonferroni 10 lan:", round((np.abs(Z) > stats.norm.isf(0.05/20)).any(axis=0).mean(), 4))
print("nguong hang so ~2,555:", round((np.abs(Z) > 2.555).any(axis=0).mean(), 4))
obf = 2.04*np.sqrt(K/np.arange(1, K+1))
print("O'Brien-Fleming gan dung:", round((np.abs(Z) > obf[:, None]).any(axis=0).mean(), 4))
```

| Số lần nhìn (đều nhau) | Tỷ lệ báo "thắng" khi **không có hiệu ứng** (ngưỡng 1,96) |
|-----------------------|---------------------------------------------------------|
| 1 (chỉ cuối kỳ) | 5,6% (sai số mô phỏng ±0,3%; lý thuyết 5%) |
| 2 | 8,9% |
| 5 | 14,7% |
| 10 | **19,4%** |
| 20 | 24,8% |

Nhìn 10 lần làm tỷ lệ báo nhầm tăng gần gấp 4. Giải thích nhanh: mỗi lần nhìn là một cơ hội; nhưng các lần không độc lập (dữ liệu tích lũy), nên tăng chậm hơn $1-0{,}95^{10} = 40\%$.

#### 2.6.2. Cách làm đúng

1. **Nhìn có kế hoạch**: chốt cỡ mẫu/thời lượng trước, chỉ phân tích ở cuối. Dashboard giữa kỳ chỉ để giám sát SRM và guardrail, **không** để ra quyết định thắng.
2. **Kiểm định tuần tự theo nhóm (group sequential)**: định trước số lần nhìn và dùng ngưỡng khắt khe hơn ở các lần đầu:
   - Bonferroni (chia $\alpha$ cho số lần nhìn): đơn giản nhưng bảo thủ (mô phỏng: 2,8% báo nhầm, mất power).
   - **Pocock**: ngưỡng gần như hằng số (~2,56 cho 10 lần nhìn với $\alpha = 5\%$; mô phỏng 5,2%).
   - **O'Brien-Fleming**: ngưỡng rất cao ở đầu (6,45 ở lần nhìn 1), hạ dần tới ~2,04 ở cuối (mô phỏng 6,5%, gần đúng vì hằng số 2,04 xấp xỉ), ít tốn power ở cuối. Hai ngưỡng trên là gần đúng minh họa; bảng chính xác cần thư viện chuyên dụng.
3. **Kiểm định tuần tự xác suất (SPRT)** (Abraham Wald, 1945, trong bối cảnh kiểm tra chất lượng thời chiến): thay vì cỡ mẫu cố định, sau **mỗi** quan sát cập nhật tỷ số hợp lý tích lũy $\Lambda_n$, dừng khi vượt biên trên (bác $H_0$) hoặc dưới (chấp nhận $H_0$). Biên: $A = \ln\frac{1-\beta}{\alpha}$, $B = \ln\frac{\beta}{1-\alpha}$. Với $\alpha = 5\%, \beta = 20\%$: $A = 2{,}773$, $B = -1{,}558$ (đã tính).
   Mô phỏng một luồng Bernoulli so tỷ lệ đã biết $p_0 = 3\%$ với $p_1 = 3{,}6\%$ (1.500 lần chạy, seed 5): nếu $p = 3\%$ bác nhầm 5,2%, trung bình dừng sau **2.404** quan sát; nếu $p = 3{,}6\%$ bác đúng 79,6%, trung bình dừng sau **3.398**. So sánh công bằng với cỡ mẫu cố định một mẫu, một phía cho cùng $\alpha, \beta$: **5.314** quan sát. SPRT tiết kiệm mẫu trung bình ~36-55% (lưu ý đây là bài toán so với tỷ lệ đã biết, không phải hai nhóm A/B; minh họa nguyên lý, không thay cho công cụ).
4. **Kiểm định "luôn hợp lệ" (always-valid inference / mSPRT)**: mở rộng SPRT sang so sánh hai nhóm với giả thuyết hỗn hợp (Johari, Pekelis, Walsh, 2015, được dùng ở Optimizely); cho **p-value luôn hợp lệ** và khoảng tin cậy hợp lệ **tại mọi thời điểm dừng**, nên cho phép nhìn liên tục mà không phồng $\alpha$. Đánh đổi: cần nhiều mẫu hơn một chút ở cùng power so với thiết kế cố định. Nhiều nền tảng (xem mục V) cài sẵn cách này; chủ SME chỉ cần hiểu khái niệm và chọn chế độ "tuần tự" nếu muốn nhìn liên tục.
5. **Cách Bayes** (mục 2.9) không "miễn nhiễm" peeking nếu dùng ngưỡng cố định để dừng: tỷ lệ "thắng giả" vẫn tăng khi nhìn liên tục (nhưng diễn giải và hàm tổn thất khác).

### 2.7. Nhiều biến thể và nhiều chỉ số: hiệu chỉnh

#### 2.7.1. Vấn đề dương tính giả khi so sánh nhiều lần

Mỗi lần kiểm định ở $\alpha = 5\%$ có 5% cơ hội báo nhầm khi không có hiệu ứng. Với $k$ so sánh độc lập, xác suất có **ít nhất một** báo nhầm (FWER) là $1-(0{,}95)^k$:

| $k$ | 1 | 3 | 5 | 10 | 20 |
|-----|---|---|---|----|----|
| FWER | 5,0% | 14,3% | 22,6% | 40,1% | 64,2% |

Mô phỏng 5 biến thể đều vô dụng so với đối chứng (20.000 lần): 22,4% lần có ít nhất 1 biến thể "thắng" (lý thuyết 22,6%).

Hai nguồn: **nhiều biến thể** (A/B/C/D/E) và **nhiều chỉ số** (xem 10 chỉ số, chọn chỉ số nào "có ý nghĩa" để kể câu chuyện).

#### 2.7.2. Các cách hiệu chỉnh

| Phương pháp | Kiểm soát | Cách làm | Khi dùng |
|-------------|-----------|----------|----------|
| **Bonferroni** | FWER | $p_{\text{hiệu chỉnh}} = \min(1, k\cdot p)$ | Ít so sánh, cần bảo thủ tối đa |
| **Holm** (Holm 1979) | FWER | Sắp xếp $p_{(1)}\le\dots$; $p^{\text{adj}}_{(i)} = \max_{j\le i}\min\{1,(k-j+1)p_{(j)}\}$ | Luôn tốt hơn Bonferroni, không đòi giả định thêm |
| **Benjamini-Hochberg (BH)** (1995) | FDR (tỷ lệ phát hiện sai) | $p^{\text{adj}}_{(i)} = \min_{j\ge i}\{p_{(j)}\,k/j\}$ | Nhiều chỉ số phụ khám phá, chấp nhận vài dương tính giả |

Ví dụ 5 chỉ số với p thô $0{,}004;\ 0{,}012;\ 0{,}03;\ 0{,}041;\ 0{,}20$ (đã tính):

| Chỉ số | p thô | Bonferroni | Holm | BH |
|--------|-------|------------|------|-----|
| 1 | 0,004 | 0,020 | 0,020 | 0,020 |
| 2 | 0,012 | 0,060 | 0,048 | 0,030 |
| 3 | 0,030 | 0,150 | 0,090 | 0,050 |
| 4 | 0,041 | 0,205 | 0,090 | 0,051 |
| 5 | 0,200 | 1,000 | 0,200 | 0,200 |

Với ngưỡng 0,05: Bonferroni giữ lại 1 chỉ số; Holm giữ 2; BH giữ 3 (chỉ số 3 ở đúng 0,05). Nguyên tắc thực hành: **một chỉ số chính** (không cần hiệu chỉnh vì là câu hỏi duy nhất ra quyết định), **guardrail** (hiệu chỉnh hoặc dùng ngưỡng bảo vệ), **chỉ số phụ** (báo cáo, gắn nhãn thăm dò, dùng BH hoặc không tuyên bố thắng).

#### 2.7.3. Winner's curse (lời nguyền người thắng)

Khi chọn biến thể tốt nhất trong nhiều biến thể, hiệu ứng quan sát của nó **phóng đại** so với thật vì ta chọn đúng cái có nhiễu dương lớn. Mô phỏng 24 biến thể **đều giống nhau** (tỷ lệ thật 8,26%, 12.933 khách mỗi biến thể, 20.000 lần, seed 4): biến thể "thắng nhất" trung bình cao hơn tỷ lệ thật **5,7% tương đối**, và biến thể thắng nhất trong 23 biến thể so với đối chứng cũng ~+5,7% - hoàn toàn do nhiễu. Hệ quả: kết quả của test đa biến cần **kiểm chứng lại** bằng một test A/B riêng giữa biến thể thắng và đối chứng trước khi tin con số.

### 2.8. Phân đoạn, tương tác và nghịch lý Simpson

**Phân đoạn (segmentation)** hỏi: "hiệu ứng có khác nhau giữa khách mới/cũ, mobile/desktop, tỉnh/thành?" (hiệu ứng không đồng nhất - Heterogeneous Treatment Effects, HTE). Hữu ích để hiểu cơ chế và cá nhân hóa, nhưng:

1. **Mỗi đoạn là một phép so sánh mới** => quay lại vấn đề nhiều so sánh (2.7). Chỉ phân tích các đoạn **xác định trước**, hiệu chỉnh khi báo cáo; đoạn tìm thấy sau thường chỉ là giả thuyết cho test sau.
2. **Mỗi đoạn có mẫu nhỏ hơn** => power thấp; "không khác biệt" ở đoạn nhỏ không có nghĩa là không có hiệu ứng.
3. **Nghịch lý Simpson** (Edward Simpson, 1951; xem file 02 mục 2.5): một xu hướng xuất hiện ở từng nhóm con nhưng **đảo ngược** khi gộp lại, do thành phần các nhóm con trong hai nhóm A/B khác nhau.

Ví dụ minh họa (số giả lập, không phải dữ liệu thật) - lưu ý trong thí nghiệm ngẫu nhiên đúng nghĩa, thành phần mobile/desktop của A và B phải giống nhau; ví dụ dưới đây mô tả cái xảy ra khi **gán nhóm bị lỗi hoặc có ramp theo thiết bị**:

| Đoạn | A: chuyển đổi / khách | B: chuyển đổi / khách |
|------|----------------------|----------------------|
| Mobile | 40 / 2.000 = 2,0% | 200 / 8.000 = 2,5% |
| Desktop | 480 / 8.000 = 6,0% | 140 / 2.000 = 7,0% |
| **Gộp** | 520 / 10.000 = **5,2%** | 340 / 10.000 = **3,4%** |

B tốt hơn **ở cả hai đoạn** (2,5% > 2,0% và 7,0% > 6,0%) nhưng **thua khi gộp** (3,4% < 5,2%) vì B nhận 80% lưu lượng mobile (chuyển đổi thấp). Bài học: (1) đây là dấu hiệu lỗi ngẫu nhiên hóa/SRM theo đoạn - hãy kiểm tra tỷ lệ chia theo thiết bị; (2) nếu ngẫu nhiên hóa đúng, số **gộp** là ước lượng hiệu ứng chung hợp lệ; số theo đoạn dùng để hiểu cơ chế; (3) nếu thành phần lệch, dùng phân tầng/chuẩn hóa theo đoạn.

### 2.9. A/B trong bối cảnh SME lưu lượng thấp

#### 2.9.1. Vấn đề

Nhiều SME chỉ có vài trăm phiên mỗi ngày hoặc vài chục đơn mỗi tuần. Với tỷ lệ chuyển đổi 3%, MDE +20% cần 27.828 phiên (tổng); ở 300 phiên/ngày là 93 ngày. Không thể chờ. Có năm cách thực tế:

1. **Tăng hiệu ứng thử**: thay đổi *mạnh* (đổi hẳn đề nghị giá trị, thêm ưu đãi lớn) thay vì tinh chỉnh vi mô; MDE +40% cần mẫu thấp hơn nhiều: tỷ lệ 3% → 4,2% chỉ cần **3.782** mỗi nhóm (đã tính, so với 13.914 cho +20%).
2. **Đo chỉ số cao hơn trong phễu**: tỷ lệ bấm "thêm giỏ" (10-15%) có nhiều sự kiện hơn "mua" (3%) => ít mẫu hơn; nhưng chỉ số gần phễu có thể không chuyển thành doanh thu (xem 2.2.4).
3. **Phân tích Bayes**: cho xác suất B tốt hơn A và tổn thất kỳ vọng, hợp ra quyết định kinh doanh khi không đạt power chuẩn (xem dưới).
4. **Thí nghiệm theo cửa hàng/ngày (geo/switchback)** (mục 2.10) khi khách không phân biệt được từng người.
5. **Kết hợp định tính**: ghi màn hình (session recording), phỏng vấn 5-8 khách, khảo sát sau mua - tìm lý do trước, dùng thí nghiệm để xác nhận.

Và **đừng làm** A/B test nếu: không thể đạt power hợp lý trong thời hạn quyết định, thay đổi có thể đảo ngược rẻ (cứ đổi và theo dõi), hoặc không thể đo chỉ số.

#### 2.9.2. Bayesian A/B với Beta-binomial

**Ý tưởng** (Thomas Bayes, 1763; áp dụng cho tỷ lệ chuyển đổi): coi tỷ lệ chuyển đổi thật $p$ là một đại lượng bất định, mô tả bằng phân phối xác suất. Trước dữ liệu: **phân phối tiên nghiệm** $\text{Beta}(\alpha_0,\beta_0)$. Sau khi thấy $x$ chuyển đổi trong $n$ khách: **phân phối hậu nghiệm** $\text{Beta}(\alpha_0+x,\ \beta_0+n-x)$ (liên hợp - công thức đóng, không cần MCMC). Từ đó lấy mẫu để tính:

- $P(p_B > p_A)$: xác suất B tốt hơn A;
- khoảng tin cậy Bayes (credible interval) cho uplift;
- **tổn thất kỳ vọng** nếu chọn sai: $E[\max(p_A - p_B,\ 0)]$ khi chọn B. Đây là thứ chủ SME dùng được: "nếu chọn B và sai, mất trung bình bao nhiêu điểm phần trăm chuyển đổi?".

Lợi ích: kết quả diễn giải trực tiếp, tận dụng được thông tin có sẵn (tiên nghiệm), cho quyết định trong điều kiện bất định. Hạn chế: **không tạo ra thông tin từ không khí**; mẫu nhỏ thì khoảng tin cậy Bayes vẫn rộng và kết quả phụ thuộc tiên nghiệm; ngưỡng dừng "P(B>A) > 95%" vẫn có tỷ lệ "thắng giả" (xem số liệu dưới).

```python
import numpy as np
from math import sqrt
from scipy import stats
rng = np.random.default_rng(21)
nA = nB = 900; cA, cB = 27, 39
S = 400_000
sA = rng.beta(1 + cA, 1 + nA - cA, S); sB = rng.beta(1 + cB, 1 + nB - cB, S)   # tien nghiem Beta(1,1)
up = sB/sA - 1
print("P(B>A)", round((sB > sA).mean(), 3), "uplift trung vi", round(np.median(up), 3),
      "CrI 95% tuong doi", np.percentile(up, [2.5, 97.5]).round(3))
print("ton that ky vong chon B (diem %):", round(100*np.maximum(sA - sB, 0).mean(), 3),
      " chon A:", round(100*np.maximum(sB - sA, 0).mean(), 3))
print("P(uplift > 10%)", round((up > 0.10).mean(), 3))
pp = (cA + cB)/(nA + nB); z = (cB/nB - cA/nA)/sqrt(pp*(1-pp)*(1/nA + 1/nB))
print("z-test p", round(2*stats.norm.sf(abs(z)), 3), "Fisher p", round(stats.fisher_exact([[cB, nB-cB], [cA, nA-cA]])[1], 3))
for a0, b0 in [(1, 1), (3, 97), (30, 970)]:      # do nhay voi tien nghiem
    s1 = rng.beta(a0 + cA, b0 + nA - cA, S); s2 = rng.beta(a0 + cB, b0 + nB - cB, S)
    print("tien nghiem", a0, b0, "P(B>A)", round((s2 > s1).mean(), 3))
```

Kết quả được dùng ở Case 3.6 (seed 21).

### 2.10. Thí nghiệm offline: giá, khuyến mãi, bố trí cửa hàng

#### 2.10.1. Tại sao khó hơn trực tuyến

- Không chia được từng khách cùng một cửa hàng: khách nhìn thấy giá niêm yết và biển khuyến mãi chung. Hơn nữa, **hiển thị giá khác nhau cho các khách cùng lúc tại cùng một điểm bán** gây vấn đề niềm tin và pháp lý (xem 2.13).
- Ít đơn vị (vài cửa hàng) nên sức mạnh thống kê thấp.
- Có hiệu ứng tồn dư (carryover): khuyến mãi tuần này làm khách mua trước, tuần sau yếu đi.

#### 2.10.2. Thiết kế thường dùng

| Thiết kế | Cách làm | Dùng khi | Lưu ý |
|----------|----------|----------|-------|
| **Ngẫu nhiên theo cửa hàng** | Chia ngẫu nhiên cửa hàng vào nhóm thử/đối chứng | Chuỗi có nhiều cửa hàng (≥ 10) | Dùng giai đoạn trước thí nghiệm để hiệu chỉnh (DiD, xem dưới) |
| **Ghép cặp** (matched pairs) | Ghép cửa hàng giống nhau (doanh số, khu vực), ngẫu nhiên trong từng cặp | Ít cửa hàng, quy mô lệch | Giảm phương sai mạnh |
| **Switchback** (đổi phiên bản theo thời gian) | Luân phiên A/B theo ngày/ca, ngẫu nhiên thứ tự | Một cửa hàng, hoặc hiệu ứng mạng (giao hàng, giá động) | Cần đủ lượt đổi, trộn đều thứ trong tuần, chừa thời gian "xả" (washout) |
| **Geo experiment** | Ngẫu nhiên theo khu vực địa lý (tỉnh/quận) | Quảng cáo ngoài trời, khuyến mãi khu vực | Khu vực không "lây" sang nhau |
| **Khác biệt trong khác biệt (DiD)** | So sánh thay đổi (sau - trước) của nhóm thử với thay đổi của nhóm đối chứng | Khi ngẫu nhiên hóa chưa đủ cân bằng | Cần giả định "xu hướng song song" |

**DiD (Difference-in-Differences)**: với cửa hàng $i$, $d_i = \ln(\text{doanh thu sau}) - \ln(\text{doanh thu trước})$; ước lượng hiệu ứng $\hat\tau = \bar d_{\text{thử}} - \bar d_{\text{đối chứng}}$. Lấy log để hiệu ứng đọc thành phần trăm và trừ đi đặc điểm riêng của từng cửa hàng (cửa hàng lớn vẫn lớn).

#### 2.10.3. Mã Python (đã chạy) - ngẫu nhiên theo cửa hàng, DiD, kiểm định hoán vị chính xác

```python
import numpy as np, itertools
from scipy import stats
rng = np.random.default_rng(88)
S = 12
base = rng.lognormal(np.log(60), 0.35, S)             # doanh thu tuan cua tung quan (trieu dong)
pre = np.array([base*np.exp(rng.normal(0, 0.04, S)) for _ in range(4)]).mean(0)   # 4 tuan truoc
T = np.zeros(S, bool); T[rng.permutation(S)[:6]] = True                         # 6 quan thu combo moi
post = np.array([base*np.where(T, 1.06, 1.0)*np.exp(rng.normal(0, 0.04, S)) for _ in range(4)]).mean(0)  # 4 tuan thu
d = np.log(post) - np.log(pre)
did = d[T].mean() - d[~T].mean()
naive = np.log(post[T]).mean() - np.log(post[~T]).mean()
def perm_p(v, obs):
    vals = []
    for c in itertools.combinations(range(S), 6):
        m = np.zeros(S, bool); m[list(c)] = True; vals.append(v[m].mean() - v[~m].mean())
    return (np.abs(np.array(vals)) >= abs(obs) - 1e-12).mean()
t = stats.ttest_ind(d[T], d[~T], equal_var=False)
se = np.sqrt(d[T].var(ddof=1)/6 + d[~T].var(ddof=1)/6); tc = stats.t.ppf(0.975, 9.245)
print("DiD %", round(np.exp(did) - 1, 4), "p hoan vi", round(perm_p(d, did), 4))
print("CI % (xap xi)", round(np.exp(did - tc*se) - 1, 4), round(np.exp(did + tc*se) - 1, 4))
print("so sanh thuan sau-thu (bo qua truoc) %", round(np.exp(naive) - 1, 4), "p hoan vi", round(perm_p(np.log(post), naive), 4))
```

Kết quả dùng ở Case 3.7. **Kiểm định hoán vị chính xác** (nguyên lý Fisher, mục 1.2): vì chỉ có $\binom{12}{6} = 924$ cách chia 12 cửa hàng thành 2 nhóm 6, ta thử *tất cả* 924 cách, tính hiệu quan sát cho từng cách, và đếm bao nhiêu cách cho hiệu lớn bằng hoặc hơn thực tế. Tỷ lệ đó là p-value, không cần giả định phân phối chuẩn.

### 2.11. Hiệu ứng mạng, nhiễu và tương tác giữa các đơn vị

Khi A và B **ảnh hưởng lẫn nhau**, SUTVA vi phạm và ước lượng bị chệch:

| Tình huống | Cơ chế nhiễu | Hậu quả | Cách xử lý |
|------------|--------------|---------|-----------|
| **Chương trình giới thiệu bạn bè** | Người nhóm B giới thiệu người nhóm A | Đối chứng bị "nhiễm", hiệu ứng thấp hơn thật | Ngẫu nhiên theo cụm (nhóm bạn, khu vực) |
| **Tồn kho/sức chứa hữu hạn** | Khuyến mãi B bán hết hàng, A thiếu hàng | Hiệu ứng B bị phóng đại, A bị phạt | Ngẫu nhiên theo cửa hàng/khu vực; theo dõi tồn kho |
| **Ăn mòn nội bộ** (cannibalization) | Món/ưu đãi B kéo khách khỏi món/chi nhánh khác của chính mình | Tăng B nhưng tổng không tăng | OEC ở cấp tổng thể (toàn quán/chuỗi) |
| **Thị trường hai phía** (giao hàng, sàn) | Giá/khuyến mãi cho khách ảnh hưởng thời gian chờ tài xế | Hiệu ứng lan sang nhóm khác | Switchback, geo |
| **Quảng cáo đấu giá** | Hai nhóm cạnh tranh cùng ngân sách, cùng thị trường | Hiệu ứng nhóm B ăn vào A | Chia ngân sách riêng/theo địa lý |

Nguyên tắc: nếu nghi ngờ nhiễu, **nâng đơn vị ngẫu nhiên hóa lên cấp "chứa" được sự lan truyền** (cụm bạn bè, cửa hàng, quận, ngày) và chấp nhận mất power.

### 2.12. Nhân quả, tính ngoại suy và giới hạn của A/B test

- **ITT so với "đã nhận can thiệp"**: phân tích theo nhóm *được gán* (Intention-To-Treat) giữ nguyên bảo đảm ngẫu nhiên; nếu chỉ phân tích những người *đã bấm/đã dùng* tính năng sẽ tái tạo thiên lệch chọn mẫu (người chủ động khác người thụ động). Với tuân thủ không hoàn toàn, có thể dùng ước lượng kiểu Wald (ITT chia cho tỷ lệ tuân thủ), giả định thêm cần cân nhắc.
- **Tính hợp lệ nội tại vs ngoại suy** (internal vs external validity): A/B test cho kết luận nhân quả đúng *trong quần thể, thời điểm và bối cảnh của thí nghiệm*. Chạy trên khách của kênh Facebook không bảo đảm đúng với khách tìm kiếm Google; chạy mùa thấp điểm không bảo đảm mùa cao điểm.
- **Hiệu ứng ngắn hạn và dài hạn**: tăng chuyển đổi nhờ giảm giá mạnh có thể kéo tụt biên lợi nhuận, tăng hoàn đơn, hạ giá trị khách trọn đời (CLV - xem [`2-marketing-management/03-customer-life-time-value.md`](../2-marketing-management/03-customer-life-time-value.md)). Giải pháp: guardrail, **nhóm giữ lại dài hạn** (holdout) 5-10% khách không bao giờ nhận thay đổi để so sánh nhiều tháng.
- **Chỉ số thay thế** (surrogate): chỉ số ngắn hạn dự đoán chỉ số dài hạn chỉ hữu ích khi mối liên hệ nhân quả đã được kiểm chứng; không tự giả định "nhấp nhiều hơn => mua nhiều hơn".
- **A/B test không nói "tại sao"** và không thay thế hiểu khách hàng; nó trả lời "thay đổi này có tác dụng không". Lý do vẫn cần dữ liệu định tính, phân tích chẩn đoán (file 02), nghiên cứu thị trường (`2-marketing-management/07-marketing-research.md`).
- **A/B test và bandit**: khi chi phí cơ hội của việc để một nửa khách xem phương án kém là lớn (quảng cáo ngắn hạn, tiêu đề email), có thể dùng bandit để chuyển lưu lượng dần sang phương án tốt - xem file 04 mục 2.7. Đánh đổi: suy luận thống kê về hiệu ứng khó hơn, thiên về tối ưu hơn là học.

### 2.13. Đạo đức trong thí nghiệm

Thí nghiệm là can thiệp lên con người thật. Nguyên tắc cho SME:

1. **Không thao túng gây hại**: không thử tạo cảm giác khan hiếm giả ("chỉ còn 2 phòng" khi không đúng), đồng hồ đếm ngược giả, hay phí ẩn lộ ra ở bước cuối (drip pricing) chỉ vì chúng tăng chuyển đổi. Các mẫu thiết kế đánh lừa (**dark patterns**) có thể tăng chỉ số ngắn hạn nhưng gây hoàn đơn, khiếu nại, mất niềm tin và rủi ro pháp lý. Dùng guardrail đo khiếu nại/hoàn đơn để phát hiện.
2. **Không thử trên nhóm dễ tổn thương theo cách có hại**: tránh thử giá/ưu đãi gây thiệt hại tài chính cho người ít thông tin, trẻ em, người đang khủng hoảng.
3. **Minh bạch và đồng ý**: dữ liệu hành vi dùng để chia nhóm và đo lường là **dữ liệu cá nhân** khi gắn với danh tính (số điện thoại, email, ID đăng nhập, ID thiết bị, hành vi mua). Theo hướng pháp luật Việt Nam hiện hành (Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15, Nghị định 356/2025/NĐ-CP hướng dẫn - **cần đối chiếu văn bản hiện hành**; xem [`9-business-law-and-ethics/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md)): xác định mục đích xử lý, cơ sở pháp lý/đồng ý, thông báo, giảm thiểu dữ liệu (chỉ giữ ID đã băm/ẩn danh khi đủ), không dùng dữ liệu nhạy cảm để phân nhóm thử nghiệm nếu không cần.
4. **Thí nghiệm giá và công bằng**: hiển thị **giá khác nhau cho những người tương đương cùng thời điểm** (giá cá nhân hóa) có thể gây bức xúc và rủi ro với quy định bảo vệ người tiêu dùng (Luật Bảo vệ quyền lợi người tiêu dùng 2023; cần đối chiếu điều khoản về niêm yết giá, thông tin gây nhầm lẫn). An toàn hơn: thử giá **theo cửa hàng/khu vực/thời điểm** và niêm yết rõ giá áp dụng tại điểm bán.
5. **Ví dụ công khai gây tranh cãi**: nghiên cứu "lây lan cảm xúc" của Facebook (Kramer, Guillory, Hancock, *PNAS* 2014) thay đổi nội dung bảng tin của hàng trăm nghìn người dùng để đo ảnh hưởng cảm xúc mà không xin đồng ý rõ ràng, gây phản ứng dữ dội về đạo đức nghiên cứu (chi tiết số liệu cần đối chiếu bài gốc). Bài học: ngay cả thí nghiệm "rất nhỏ" cũng cần đánh giá tác hại và minh bạch.
6. **Quy trình duyệt thí nghiệm nhẹ**: mỗi thí nghiệm có một dòng "rủi ro cho khách" trong bản mô tả, người khác ngoài tác giả đọc trước khi chạy.

### 2.14. Văn hóa thí nghiệm

- **Học nhiều hơn thắng**: phần lớn ý tưởng không cải thiện chỉ số; tỷ lệ cụ thể phụ thuộc lĩnh vực và mức trưởng thành sản phẩm (Kohavi và cộng sự nêu phần lớn ý tưởng không cải thiện, khung số liệu cần đối chiếu sách). Văn hóa lành mạnh coi **kết quả âm là thông tin có giá trị** (tránh được một thay đổi tốn kém), không phải thất bại cá nhân.
- **Định luật Twyman** (Kohavi trích dẫn): kết quả nào trông quá tốt để là thật thì thường **không thật** - nghi ngờ trước (bug, SRM, lỗi đo) rồi mới ăn mừng. Xem Case 3.1.
- **Sổ thí nghiệm (experiment log)**: ghi mọi thí nghiệm kể cả thất bại: giả thuyết, thiết kế, kết quả, quyết định, bài học. Booking.com mô tả (Kaufman, Pitchforth, Vermeer, 2017, arXiv:1710.08217) một hạ tầng "dân chủ hóa" thí nghiệm gồm kho lưu trữ tập trung các thành công và thất bại, thư viện mã dùng chung, giám sát chất lượng đường ống dữ liệu và các lan can an toàn để từng nhóm tự chạy thí nghiệm đầu-cuối; họ cũng nhấn mạnh xây dựng niềm tin vào hạ tầng là then chốt.
- **Ghi trước (pre-registration)**: chốt giả thuyết, chỉ số, cỡ mẫu, quy tắc dừng trước khi chạy.
- **Không dùng thí nghiệm thay cho tầm nhìn**: xem giai thoại "41 sắc xanh" (Case 3.3): tối ưu vi mô bằng dữ liệu có chi phí cơ hội và có thể làm mất sự nhất quán thiết kế.
- **Quyết định khi kết quả hòa**: nếu chi phí triển khai thấp và không hại guardrail, chọn phương án phù hợp thương hiệu/dễ bảo trì; ghi rõ rằng đó là quyết định kinh doanh, không phải "thắng" thống kê.

### 2.15. Các sai lầm điển hình

| # | Sai lầm | Hậu quả | Cách tránh |
|---|---------|---------|-----------|
| 1 | Dừng ngay khi p < 0,05 (peeking) | Tỷ lệ báo nhầm lên 19-25% | Chốt cỡ mẫu trước; dùng kiểm định tuần tự (2.6) |
| 2 | Không tính cỡ mẫu | Test thiếu power, bỏ sót ý tưởng tốt | Tính n trước (2.2) |
| 3 | Bỏ qua SRM | Kết luận trên mẫu lệch | Kiểm tra SRM trước khi xem kết quả (2.5) |
| 4 | Chọn chỉ số sau khi thấy dữ liệu | Dương tính giả | Một chỉ số chính ghi trước |
| 5 | Chạy ngắn, không đủ tuần | Chu kỳ tuần/novelty làm lệch | Làm tròn tuần nguyên; xem hiệu ứng theo tuần |
| 6 | Quá nhiều biến thể, không hiệu chỉnh | Winner's curse | Ít biến thể; kiểm chứng lại người thắng (2.7) |
| 7 | Tin kết quả theo đoạn | Mẫu nhỏ, nhiều so sánh | Phân đoạn xác định trước; xem như giả thuyết mới |
| 8 | Không có guardrail | Thắng chỉ số chính nhưng hại dài hạn | Guardrail + nhóm giữ lại |
| 9 | Hai thay đổi trong một biến thể | Không biết điều gì tạo tác dụng | Một giả thuyết một biến thể (hoặc thiết kế đa yếu tố) |
| 10 | Đơn vị ngẫu nhiên hóa ≠ đơn vị phân tích | Sai số chuẩn quá nhỏ, p-value lạc quan | Tính sai số ở mức đơn vị ngẫu nhiên hóa |
| 11 | Ra mắt rồi không đo lại | Không biết hiệu ứng có duy trì | Giữ nhóm holdout, theo dõi sau ra mắt |
| 12 | Thử mãi những tinh chỉnh nhỏ | Tối ưu cục bộ, tốn năng lực | Cân bằng ý tưởng lớn và nhỏ; chấm điểm ưu tiên ICE |

---

## III. Case Studies thực tế

> **Quy ước**: số liệu công khai kèm nguồn và mức kiểm chứng; mọi ví dụ "giả định minh họa" dùng dữ liệu giả lập tạo bằng numpy với seed ghi rõ, tái lập được bằng các đoạn mã ở mục II.

### 3.1. Case study thành công: Bing và thí nghiệm tiêu đề quảng cáo (khoảng 2012)

#### Bối cảnh
Bing (Microsoft) có một ý tưởng nhỏ: kéo dài dòng tiêu đề quảng cáo bằng cách ghép thêm văn bản từ dòng mô tả đầu tiên vào tiêu đề. Theo mô tả của Kohavi và Thomke (*Harvard Business Review*, 9-10/2017, "The Surprising Power of Online Experiments") và sách Kohavi, Tang, Xu (2020), ý tưởng này bị xếp ưu tiên thấp, nằm chờ nhiều tháng; một kỹ sư tự dựng thí nghiệm vì chi phí viết mã nhỏ.

#### Dữ liệu công khai (đã tra)
- Kết quả: tăng doanh thu **khoảng 12%**, tương đương hơn **100 triệu USD mỗi năm** chỉ tính thị trường Mỹ theo HBR và sách; một bài thuyết trình của Kohavi nêu "hơn 120 triệu USD" - tức **số tiền thay đổi theo nguồn**, 12% là con số nhất quán.
- Theo HBR: một cảnh báo hệ thống đánh dấu kết quả đáng ngờ vì biến thể cho doanh thu bất thường **trong vài giờ đầu**; nhóm kiểm tra lỗi trước khi tin.
- Guardrail: theo sách, thay đổi tăng doanh thu "mà không gây hại đáng kể cho các chỉ số trải nghiệm người dùng chủ chốt".

#### Phân tích từng bước (áp dụng khung của file này)
1. **Giả thuyết**: tiêu đề dài hơn chứa nhiều thông tin hơn => tăng nhấp quảng cáo có ích => tăng doanh thu. *Con người xếp ưu tiên thấp*: đây là dẫn chứng cho 1.1 - trực giác về hiệu ứng thật của ý tưởng không đáng tin; chi phí thí nghiệm thấp thì cứ đo.
2. **Chỉ số**: chỉ số chính là doanh thu quảng cáo; guardrail là trải nghiệm người dùng (nhấp vào kết quả tìm kiếm, độ hài lòng). Nếu chỉ nhìn doanh thu, việc nhồi chữ vào quảng cáo có thể "ăn" mất sự chú ý vào kết quả tự nhiên - cần guardrail.
3. **Nghi ngờ trước, ăn mừng sau** (Định luật Twyman, 2.14): hiệu ứng +12% là *cực hiếm* với một thay đổi nhỏ. Quy trình đúng là: kiểm tra SRM (2.5), lỗi ghi nhận, lỗi tính tiền, rồi mới tin. Nhóm làm đúng điều này; kết quả vẫn đứng vững.
4. **Quy đổi quy mô** (suy ra từ số công bố, không phải số báo cáo trực tiếp): nếu +12% ≈ 100 triệu USD/năm thì doanh thu nền của phần ảnh hưởng ≈ 100/0,12 ≈ **833 triệu USD/năm** (tính từ nguồn; chỉ để hiểu quy mô, cần đối chiếu).
5. **Ra mắt** sau khi kiểm chứng, theo dõi sau ra mắt.

#### Diễn giải kinh doanh
- Thay đổi rất rẻ (vài ngày kỹ sư) tạo giá trị hàng chục đến hàng trăm triệu USD: **tỷ suất lợi nhuận của việc thử nghiệm bất đối xứng**. Trong danh mục nhiều ý tưởng, một vài chiến thắng lớn bù cho đa số ý tưởng không có tác dụng.
- Giá trị nằm ở **năng lực thử nhanh, rẻ và đáng tin**, không phải ở khả năng đoán trúng.

#### Bài học và hành động cho SME
1. Đừng loại bỏ ý tưởng chỉ vì "nghe có vẻ nhỏ" nếu đo được rẻ.
2. Luôn có guardrail; khi gặp hiệu ứng "quá đẹp", kiểm tra lỗi trước.
3. Đừng đọc con số tiền của nguồn khác nhau như một con số duy nhất (100 hay 120 triệu USD): ghi rõ nguồn.

### 3.2. Case study thành công có phản biện: trang đăng ký của chiến dịch Obama 2008 (số liệu từ nguồn của nhà cung cấp công cụ)

#### Bối cảnh
Theo bài viết của Dan Siroker (giám đốc phân tích của chiến dịch 2008, sau đó đồng sáng lập Optimizely) đăng trên blog Optimizely, chiến dịch thử trang chào (splash page) thu địa chỉ email: **4 nút kêu gọi hành động × 6 mục media = 24 tổ hợp**, chạy trên Google Website Optimizer (công cụ tiền thân của Google Optimize, nay đã ngừng - xem mục V). Thời điểm thí nghiệm được một nguồn thuật lại là cuối 2007; cần đối chiếu.

#### Dữ liệu (nguồn: Optimizely; bên thứ ba lặp lại, cần đối chiếu)
| Mục | Giá trị |
|-----|---------|
| Tổng khách của trang trong thí nghiệm | 310.382 |
| Tỷ lệ đăng ký trang gốc | 8,26% |
| Tỷ lệ đăng ký tổ hợp thắng | 11,6% |
| Uplift tương đối theo nguồn | 40,6% |
| Số email đăng ký bổ sung nguồn nêu | 2.880.000 (10 triệu thực tế so với 7,12 triệu dự phóng nếu không thí nghiệm) |
| Giá trị quy đổi mỗi email | khoảng 21 USD (trung bình đóng góp suốt chiến dịch) |
| Giá trị quy đổi toàn bộ | khoảng 60 triệu USD |

#### Phân tích từng bước (kiểm tra bằng mã)
1. **Kiểm tra số học**: $11{,}6/8{,}26 - 1 = 40{,}4\%$ (nguồn nêu 40,6%, khác 0,2 điểm do làm tròn tỷ lệ gốc). $2{,}88\text{ triệu} \times 21 = 60{,}48$ triệu USD (khớp "60 triệu"); $10 - 7{,}12 = 2{,}88$ triệu; $7{,}12 \times 1{,}406 \approx 10{,}01$ triệu - **nhất quán nội bộ**.
2. **Cỡ mẫu mỗi tổ hợp**: $310.382/24 \approx 12.933$ (nguồn nêu "khoảng 13.000"). Sai số chuẩn của tỷ lệ gốc: $\sqrt{0{,}0826 \times 0{,}9174/12.933} = 0{,}00242$; khoảng tin cậy 95% $[7{,}79\%;\ 8{,}73\%]$. Tổ hợp thắng: $\sqrt{0{,}116 \times 0{,}884/12.933} = 0{,}00282$, khoảng tin cậy $[11{,}05\%;\ 12{,}15\%]$. **Hai khoảng không giao nhau**: có hiệu ứng thật, kể cả khi thận trọng.
3. **Winner's curse với 24 tổ hợp** (2.7.3): mô phỏng 24 tổ hợp giống hệt nhau (8,26%, 12.933 khách) cho thấy tổ hợp "thắng" trung bình cao hơn thật +5,7% tương đối do nhiễu thuần túy. Uplift báo cáo (+40%) lớn hơn nhiều mức nhiễu này, nên kết luận định tính (có cải thiện đáng kể) vững; nhưng **con số +40% nhiều khả năng hơi phóng đại** và nên được xác nhận lại bằng test đối đầu giữa tổ hợp thắng và trang gốc.
4. **Bước nhảy từ email sang tiền** là **ngoại suy**, không phải đo trực tiếp: giả định email đăng ký thêm quyên góp bằng mức trung bình 21 USD. Nhưng người đăng ký "thêm" nhờ trang đẹp hơn có thể là người ít cam kết hơn người đăng ký sẵn lòng, nên mức 21 USD có thể bị phóng đại. Đây là **chỉ số thay thế** (surrogate, 2.12): tỷ lệ đăng ký không đảm bảo dịch thành tiền.

#### Diễn giải kinh doanh
Kết luận mạnh: tối ưu điểm tiếp xúc đầu phễu (trang đăng ký) với lưu lượng rất lớn tạo giá trị lớn. Kết luận cần thận trọng: con số "60 triệu USD" đến từ nguồn có lợi ích thương mại (nhà cung cấp công cụ) và là quy đổi bằng giả định, không phải kết quả đo từ thí nghiệm.

#### Bài học và hành động
- Với đa biến, ghi rõ số tổ hợp và xác nhận lại người thắng.
- Phân biệt "đo được" (tỷ lệ đăng ký) và "suy ra" (tiền): nêu rõ giả định khi báo cáo cho lãnh đạo.
- Với SME, bài học ngược: bạn không có 310.000 khách; đừng bắt chước thiết kế 24 tổ hợp khi mỗi tổ hợp chỉ nhận vài trăm khách (xem 2.9).

### 3.3. Case study thất bại (giai thoại, chưa kiểm chứng đầy đủ): "41 sắc xanh" của Google

#### Bối cảnh
Tháng 3/2009, **Doug Bowman**, trưởng thiết kế hình ảnh của Google (làm gần 3 năm), rời công ty và đăng bài từ biệt chỉ trích văn hóa dữ liệu: theo ông, mọi quyết định thiết kế đều phải được chứng minh bằng dữ liệu. Ông nhắc lại chuyện (theo một bài báo về Marissa Mayer, lúc đó là phó chủ tịch phụ trách tìm kiếm và trải nghiệm người dùng) một nhóm không chọn được giữa hai sắc xanh nên thử **41 sắc ở giữa** để xem sắc nào có tỷ lệ nhấp tốt nhất; và tranh luận về việc viền nên rộng 3, 4 hay 5 điểm ảnh (nguồn: báo chí và bài viết của Bowman, 2009).

> **Phân loại độ tin cậy**: lời Bowman và việc ông rời Google (3/2009) là sự việc có nguồn báo chí. **Con số "41 sắc" và chi tiết cách chọn/đo cụ thể là giai thoại, chưa kiểm chứng độc lập về kỹ thuật thí nghiệm.** Dùng làm minh họa về lạm dụng dữ liệu, không phải bằng chứng về kết quả thí nghiệm.

#### Phân tích từng bước (lập luận phản biện, không phải số liệu của Google)
1. **Chi phí cơ hội của thí nghiệm tinh chỉnh**: giả sử có 41 biến thể sắc xanh, mỗi biến thể cần cỡ mẫu như tính ở 2.2: với tỷ lệ nhấp 3% và MDE +1% tương đối (rất nhỏ), cỡ mẫu mỗi biến thể cực lớn (xem hệ quả $1/\delta^2$: MDE nhỏ gấp 20 lần so với 20% đòi mẫu gấp khoảng 400 lần). Chỉ nền tảng lưu lượng khổng lồ mới đủ sức, và hiệu ứng thật của các sắc xanh gần nhau nhiều khả năng ~0.
2. **So sánh nhiều lần** (2.7): 40 so sánh với đối chứng ở $\alpha = 5\%$ cho ~2 kết quả "thắng" trung bình dù chỉ là nhiễu (xác suất có ít nhất một: $1 - 0{,}95^{40} = 87\%$). Nếu không hiệu chỉnh, sắc "thắng" có khả năng lớn là dương tính giả.
3. **Tính nhất quán thương hiệu và thiết kế** là giá trị khó đo bằng A/B ngắn hạn; tối ưu từng điểm ảnh bằng dữ liệu cục bộ có thể làm giảm sự mạch lạc tổng thể.
4. **Chi phí con người**: yêu cầu nhà thiết kế "chứng minh" từng quyết định bằng dữ liệu gây tốn thời gian và mất nhân tài (theo lời Bowman).

#### Diễn giải kinh doanh
A/B test là công cụ **trả lời câu hỏi đo được, đủ lớn để có ý nghĩa**, không phải công cụ thay cho thiết kế và tầm nhìn. Cái sai không phải là dữ liệu, mà là *áp dụng thí nghiệm vào quyết định mà hiệu ứng thật nhỏ hơn khả năng đo*.

#### Bài học và hành động
- Lập **danh mục ưu tiên theo giá trị kỳ vọng** (tác động × xác suất ÷ chi phí) và dành thí nghiệm cho thay đổi có thể có hiệu ứng ≥ MDE khả thi.
- Với các quyết định thẩm mỹ nhỏ, chọn theo nguyên tắc thiết kế/thương hiệu và chỉ dùng A/B nếu có giả thuyết hành vi rõ.
- Hiệu chỉnh khi thử nhiều biến thể (2.7).

### 3.4. Case study thất bại (giả định minh họa): ba lỗi gộp trong một quý của một shop online

#### Bối cảnh (giả định minh họa)
Shop mỹ phẩm online "Hoa Sữa" (tên giả định) chạy ba thí nghiệm trong quý, mỗi thí nghiệm mắc một lỗi kinh điển. Tổng hợp để minh họa; số liệu giả lập bằng numpy.

#### Thí nghiệm 1: dừng sớm khi thấy p < 0,05 (peeking)
Đoạn mã sau tạo lại **cùng dữ liệu A/A** của mục 2.6.1 (seed 2027, 5.000 lần chạy, tỷ lệ thật 3% cho cả hai nhóm) và lấy **lần chạy đầu tiên** mà có ít nhất một lần nhìn đạt $|z| > 1{,}96$ nhưng lần nhìn cuối thì không:

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(2027)
R, N, K = 5000, 14000, 10
x = rng.random((R, 2, N)) < 0.03
cs = np.cumsum(x, axis=2)
cuts = np.linspace(N/K, N, K).astype(int)
Z = []
for c in cuts:
    a, b = cs[:, 0, c-1], cs[:, 1, c-1]
    pp = (a + b)/(2*c); se = np.sqrt(2*pp*(1-pp)/c); Z.append((b - a)/c/se)
Z = np.array(Z)
idx = np.where((Z[:-1].max(axis=0) > 1.96) & (np.abs(Z[-1]) < 1.96))[0]
i = idx[0]
print(len(idx), i)
for k, c in enumerate(cuts):
    a, b = cs[i, 0, c-1], cs[i, 1, c-1]
    print(k+1, c, a, b, round(a/c, 4), round(b/c, 4), round(Z[k, i], 3), round(2*stats.norm.sf(abs(Z[k, i])), 4))
```

Kết quả (chạy thật): trong 5.000 lần chạy A/A có **361** lần như vậy (7,2%); lần chạy đầu tiên (chỉ số 2) cho:

| Lần nhìn | Số khách/nhóm | Chuyển đổi A | Chuyển đổi B | $\hat p_A$ | $\hat p_B$ | z | p |
|----------|---------------|--------------|--------------|-------------|-------------|---|---|
| 1 | 1.400 | 31 | 52 | 2,21% | 3,71% | 2,34 | 0,019 |
| 2 | 2.800 | 69 | 103 | 2,46% | 3,68% | 2,63 | 0,009 |
| 4 | 5.600 | 134 | 186 | 2,39% | 3,32% | 2,95 | **0,003** |
| 6 | 8.400 | 208 | 258 | 2,48% | 3,07% | 2,35 | 0,019 |
| 8 | 11.200 | 309 | 338 | 2,76% | 3,02% | 1,16 | 0,247 |
| 10 | 14.000 | 392 | 429 | 2,80% | 3,06% | 1,31 | 0,190 |

Nếu chủ shop dừng ở lần nhìn 4 (p = 0,003, uplift +39%), sẽ ra mắt một thay đổi **vô tác dụng** (hai nhóm thật giống hệt) và báo cáo "+39%". Chờ đến hết kế hoạch: p = 0,19 - không có bằng chứng. Hiệu ứng "biến mất" khi mẫu lớn dần là dấu hiệu quen thuộc của hồi quy về trung bình + nhiễu sớm (mẫu nhỏ biến động mạnh).

#### Thí nghiệm 2: SRM bị bỏ qua
Thiết kế 50/50; kết quả 50.000 (A) và 48.800 (B). $\chi^2 = 14{,}57$, $p = 0{,}00013$ => **SRM** (2.5). Nguyên nhân tìm ra: biến thể B có script nặng hơn nên khách mạng chậm rời trang trước khi sự kiện được ghi - tức B "mất" đúng nhóm khách có chuyển đổi thấp, làm chuyển đổi B trông cao hơn thật. Nếu không kiểm tra SRM, kết luận "B thắng +6%" là vô giá trị. (Cơ chế này là giả định minh họa, thuộc nhóm nguyên nhân điển hình trong 2.5.2.)

#### Thí nghiệm 3: novelty
Một banner "Giảm 30% mừng khai trương" cho uplift tuần 1 là **+25,9%**, tuần 2 +12,5%, tuần 3 +6,8%, tuần 4 +0,9% (mô phỏng 2.3.3, seed 3); gộp cả kỳ +11,1%. Chủ shop dùng +11,1% để dự báo doanh thu cả năm, thực tế hiệu ứng tắt dần về ~0-5%.

#### Diễn giải kinh doanh
Ba lỗi đều tạo ra **kết luận sai nhưng có vẻ khoa học**: có p-value, có con số, có biểu đồ. Chi phí là các thay đổi vô ích hoặc có hại được ra mắt cùng kỳ vọng doanh thu sai.

#### Bài học và hành động
1. Chốt cỡ mẫu/thời lượng; chỉ ra quyết định thắng ở cuối (hoặc dùng kiểm định tuần tự).
2. Chạy kiểm tra SRM tự động trước khi xem kết quả; dừng nếu p < 0,001.
3. Xem hiệu ứng theo tuần; kỳ vọng doanh thu dựa trên hiệu ứng tuần cuối, không phải trung bình cả kỳ.

### 3.5. Case study SME Việt Nam (giả định minh họa): shop mỹ phẩm online thử banner "Freeship từ 299.000đ"

#### Bối cảnh (giả định minh họa)
Shop online "Sen Việt" (tên và số liệu giả định) bán mỹ phẩm thiên nhiên, doanh thu chủ yếu từ website và Facebook Ads. Chính sách freeship cho đơn từ 299.000đ **đã tồn tại** nhưng chỉ ghi ở chân trang. Khảo sát 120 khách bỏ giỏ cho thấy khoảng 31% nêu "phí vận chuyển bất ngờ" (giả định minh họa). Tỷ lệ chuyển đổi phiên → đơn hiện tại ~3%. Lưu lượng đủ điều kiện (phiên xem trang sản phẩm) ~1.333/ngày. Mức dữ liệu: chỉ lưu ID ẩn danh trong cookie, không thu thêm dữ liệu cá nhân (xem 2.13).

#### Thiết kế
1. **Giả thuyết**: hiển thị "Freeship cho đơn từ 299.000đ" ngay dưới giá trên trang sản phẩm làm tăng tỷ lệ chuyển đổi (vì loại bỏ nỗi lo phí ship); không thay đổi chi phí vì chính sách đã có.
2. **Đơn vị ngẫu nhiên hóa**: cookie ẩn danh (hash ngẫu nhiên 50/50), áp dụng cho khách vào trang sản phẩm.
3. **Chỉ số**: chính = tỷ lệ phiên-đơn hàng; phụ = tỷ lệ thêm giỏ, giá trị đơn trung bình; guardrail = tỷ lệ hoàn/hủy đơn (theo dõi 30 ngày sau), thời gian tải trang.
4. **Cỡ mẫu**: $p_1 = 3\%$, MDE +20% ($p_2 = 3{,}6\%$), $\alpha = 5\%$, power 80% => **13.914** mỗi nhóm (mục 2.2.5). Thời lượng: mỗi nhóm 667 phiên/ngày => $13.914/667 = 20{,}9$ => **21 ngày (3 tuần nguyên)**, thu 14.007 phiên mỗi nhóm; phân tích với 14.000 mỗi nhóm.
5. **Kiểm tra chất lượng**: SRM kiểm tra mỗi ngày; không xem kết quả chỉ số chính trước ngày 21.

#### Dữ liệu và phân tích (mã mục 2.4.3, seed 8)
Giả lập "sự thật" là 3,00% (A) và 3,55% (B) - tức uplift thật +18,3%, hơi nhỏ hơn MDE thiết kế. Kết quả:

| Nhóm | Phiên | Đơn | Tỷ lệ chuyển đổi |
|------|-------|-----|-------------------|
| A (đối chứng) | 14.000 | 400 | 2,857% |
| B (banner freeship) | 14.000 | 483 | 3,450% |

1. **SRM**: 14.000 vs 14.000, $p = 1{,}0$ => đạt (dữ liệu giả lập chia đều tuyệt đối; thực tế sẽ có chênh nhỏ ngẫu nhiên và p thường 0,1-0,9).
2. **z-test**: $\hat p = (400+483)/28.000 = 0{,}031536$; $\operatorname{SE}_0 = \sqrt{0{,}031536 \times 0{,}968464 \times 2/14.000} = 0{,}002089$; $z = 0{,}005929/0{,}002089 = 2{,}838$; $p = 0{,}0045$.
3. **Khoảng tin cậy của hiệu**: $\operatorname{SE} = 0{,}002088$ => $0{,}593$ điểm % $\pm 1{,}96 \times 0{,}2088 = [0{,}184;\ 1{,}002]$ điểm %.
4. **Uplift tương đối** = $0{,}005929/0{,}028571 = +20{,}75\%$; khoảng tin cậy 95% theo log của tỷ số: **[+6,0%; +37,6%]**.
5. **Guardrail**: tỷ lệ hủy/hoàn 30 ngày sau không khác biệt đáng kể giữa hai nhóm (giả định, giữ làm điều kiện ra mắt).
6. **Thí nghiệm thứ hai (giả định): gợi ý mua kèm ở bước thanh toán**, đơn vị ngẫu nhiên là đơn hàng đi tới thanh toán, 2.800 đơn mỗi nhóm (seed 81): AOV A 374.254 đ, B 399.095 đ; t-test Welch $t = 3{,}60$, $p = 0{,}0003$; chênh $+24.841$ đ, khoảng tin cậy $[11.321;\ 38.362]$ đ. Kiểm tra power: để phát hiện +15.000 đ với $\sigma = 246.776$ cần 4.249 đơn mỗi nhóm; mẫu 2.800 đơn mỗi nhóm có power 80% với hiệu ứng từ khoảng +18,5 nghìn đ trở lên ($2{,}80 \times \sigma\sqrt{2/n}$), nên kết quả +24.841 đ nằm trong vùng phát hiện được.

#### Diễn giải kinh doanh (kế hoạch tài chính thận trọng, giả định)
Lưu lượng cả năm ≈ $1.333 \times 365 = 486.545$ phiên. Với mức tăng **điểm ước lượng** +0,593 điểm % => khoảng +2.885 đơn/năm; với cận dưới +0,184 điểm % => khoảng +893 đơn/năm. Với AOV 380.000 đ và biên lợi nhuận gộp giả định 35%:

| Kịch bản | Đơn tăng/năm | Doanh thu tăng | Lợi nhuận gộp tăng |
|----------|--------------|----------------|---------------------|
| Điểm ước lượng | 2.885 | 1.096 triệu đ | 383,6 triệu đ |
| **Cận dưới 95% (nên dùng lập kế hoạch)** | 893 | 339 triệu đ | 118,8 triệu đ |

Vì thay đổi chỉ là một dòng chữ, chi phí gần bằng 0, kể cả cận dưới đã đáng ra mắt. Ngoài ra: kết quả được chọn vì nổi bật nên điểm ước lượng có thể hơi cao (winner's curse nhẹ); dùng cận dưới để ngân sách.

#### Bài học và hành động
1. Ra mắt banner cho 100% khách, giữ nhóm holdout 5% trong 2 tháng để kiểm tra hiệu ứng có duy trì.
2. Chuyển sang thí nghiệm kế tiếp theo phễu: thêm đánh giá có ảnh khách thật, hiển thị thời gian giao hàng ước tính.
3. Ghi vào sổ thí nghiệm: giả thuyết, MDE, kết quả, quyết định, điều chưa biết (hiệu ứng trên khách vãng lai vs khách quay lại).

### 3.6. Case study SME Việt Nam (giả định minh họa): lưu lượng thấp, dùng Bayes để quyết định

#### Bối cảnh (giả định minh họa)
"Trà Mộc" (giả định), shop trà thảo mộc đặt hàng qua trang đích (landing page) chạy quảng cáo Facebook, chỉ ~150 khách/ngày. Chủ shop muốn thử trang B (ảnh khách hàng thật + đánh giá) so với trang A (ảnh studio). Sau 6 tuần (900 khách mỗi nhóm): A có 27 đơn (3,00%), B có 39 đơn (4,33%).

#### Phân tích (mã mục 2.9.2, seed 21, 400.000 mẫu hậu nghiệm)
1. **Kiểm định cổ điển**: z-test $z = 1{,}505$, $p = 0{,}132$; Fisher chính xác $p = 0{,}167$ - **không có ý nghĩa thống kê**. Power thiết kế rất thấp: cỡ mẫu cần cho +20% tương đối là 13.914 mỗi nhóm; mẫu thực 900 chỉ bằng 6,5%.
2. **Bayes với tiên nghiệm Beta(1,1)** (phẳng):
   - $P(p_B > p_A) = 0{,}933$.
   - Uplift tương đối trung vị **+43%** (trung bình +48%, bị đuôi phải kéo lên); khoảng tin cậy Bayes 95% **[-10,5%; +133%]**; hiệu tuyệt đối [-0,42; +3,11] điểm %.
   - $P(\text{uplift} > 10\%) = 0{,}864$.
   - **Tổn thất kỳ vọng**: chọn B mà thực ra A tốt hơn: mất trung bình **0,027 điểm %** chuyển đổi; chọn A mà B tốt hơn: mất **1,36 điểm %**.
3. **Độ nhạy với tiên nghiệm**: Beta(1,1) => 0,932; Beta(3,97) (kỳ vọng 3%, độ mạnh 100 khách) => 0,927; Beta(30,970) (độ mạnh 1.000) => 0,863. Kết luận định tính không đổi nhiều khi tiên nghiệm yếu/vừa; thay đổi rõ khi tiên nghiệm rất mạnh.
4. **Đặc tính vận hành của quy tắc "dừng khi $P(B>A) > 95\%$"** (n = 900/nhóm, 3.000 lần mô phỏng): khi không có hiệu ứng, "thắng giả" 4,5%; khi hiệu ứng thật +20% (3% → 3,6%), quy tắc chỉ "thắng" 16,8% số lần. Nghĩa là mẫu 900 không thể phát hiện chắc chắn một hiệu ứng nhỏ nhưng thật; cách phân tích Bayes không thay đổi điều này.

#### Diễn giải kinh doanh
Quyết định không phải "có ý nghĩa hay không" mà là **"chọn B, rủi ro bao nhiêu, chi phí đổi bao nhiêu?"**. Chuyển sang trang B chỉ tốn công đổi ảnh (rẻ, đảo ngược được); xác suất B tốt hơn ~93% và tổn thất kỳ vọng nếu sai nhỏ (0,027 điểm %) so với lợi ích kỳ vọng nếu đúng. Với chi phí đổi thấp và dễ đảo ngược, **chọn B là quyết định hợp lý**, miễn là báo cáo trung thực: "chưa đủ bằng chứng thống kê chuẩn; quyết định dựa trên rủi ro thấp".

#### Bài học và hành động
- Không gọi đây là "đã chứng minh B tốt hơn"; gọi là "B có khả năng cao tốt hơn, quyết định rủi ro thấp".
- Tiếp tục thu thập dữ liệu sau khi chuyển B (nhóm giữ lại 20% xem trang A thêm 4 tuần) để cập nhật hậu nghiệm.
- Nếu thay đổi đắt hoặc khó đảo ngược (đổi mô hình giá), Bayes với mẫu nhỏ **không đủ**: cần thí nghiệm lớn hơn hoặc ngưỡng chặt hơn.

### 3.7. Case study SME Việt Nam (giả định minh họa): chuỗi 12 quán cà phê thử combo sáng mới

#### Bối cảnh (giả định minh họa)
Chuỗi "Cà Phê Sáng" (giả định) có 12 quán ở TP.HCM, doanh thu tuần mỗi quán từ ~35 đến ~100 triệu đồng. Ban lãnh đạo muốn thử combo sáng mới (cà phê + bánh mì, giá ưu đãi) trước khi triển khai toàn chuỗi. Không thể chia từng khách (cùng quán, cùng thực đơn). Phương án: **ngẫu nhiên theo cửa hàng**: 6 quán thử, 6 quán đối chứng, 4 tuần trước (đo nền) và 4 tuần thử.

#### Dữ liệu (giả lập, seed 88; mã mục 2.10.3)
Doanh thu nền của các quán (triệu đ/tuần) khác nhau mạnh: 46,4; 49,7; 41,4; 70,0; 52,2; 82,9; 83,8; 50,2; 101,4; 41,3; 35,4; 43,0. Phân nhóm ngẫu nhiên thử: quán 1-5 và 11 (chỉ số 0,1,2,3,4,10). Hiệu ứng thật đặt trong mô phỏng: **+6%** doanh thu.

#### Phân tích từng bước
1. **So sánh thô giai đoạn thử** (bỏ qua nền): nhóm thử thấp hơn đối chứng **-19,2%** ($p$ hoán vị = 0,292) vì ngẫu nhiên nhóm thử lại gồm nhiều quán nhỏ. Kết luận sai dấu và không có ý nghĩa: sự khác biệt giữa các quán (độ lệch chuẩn của hiệu theo hoán vị 0,192) át hết hiệu ứng thật.
2. **DiD trên log**: $d_i = \ln(\text{sau}) - \ln(\text{trước})$; $\hat\tau = \bar d_{\text{thử}} - \bar d_{\text{đối chứng}} = 0{,}0680$ => hiệu ứng **+7,04%** (thật +6%).
3. **Kiểm định hoán vị chính xác**: thử cả $\binom{12}{6} = 924$ cách chia; độ lệch chuẩn của $\hat\tau$ qua các hoán vị 0,0213; $p = 0{,}0022$ (2 phía): chỉ 2 trong 924 cách chia cho hiệu ≥ |0,068|.
4. **Khoảng tin cậy xấp xỉ** (t-test Welch trên $d_i$, df ≈ 9,2): $t = 10{,}9$; khoảng 95% **[+5,5%; +8,6%]** (xấp xỉ dựa trên t, mẫu nhỏ nên dùng thận trọng).
5. **Vì sao DiD giảm độ lệch chuẩn ~9 lần** (0,192 → 0,0213): trừ đi "mức nền" của từng quán loại bỏ phần chênh lệch ổn định giữa các quán, chỉ giữ phần thay đổi.

#### Diễn giải kinh doanh
Combo mới tăng doanh thu tuần của quán khoảng 5-8% (ước lượng thận trọng 5,5%). Nhưng chỉ mới đo **doanh thu**: phải kiểm tra **biên lợi nhuận** (giá ưu đãi, chi phí nguyên liệu) và **ăn mòn** (khách chuyển từ món lợi nhuận cao sang combo; xem 2.11 - đo OEC ở cấp tổng quán: lợi nhuận gộp tuần, không chỉ doanh thu combo).

#### Bài học và hành động
1. Với ít đơn vị, **luôn dùng giai đoạn nền** (DiD) và ghép cặp/phân tầng theo quy mô trước khi ngẫu nhiên hóa.
2. Kiểm định hoán vị cho p-value hợp lệ không cần giả định chuẩn khi mẫu nhỏ.
3. Ra mắt theo đợt (6 quán còn lại), tiếp tục đo; ghi chú hiệu ứng có thể khác theo khu vực (ngoại suy - 2.12).

---

## IV. Ứng dụng cho SME

### 4.1. Mức độ trưởng thành và bước đi hợp lý

| Giai đoạn | Lưu lượng | Việc nên làm | Công cụ |
|-----------|-----------|---------------|---------|
| **0. Quan sát** | < 100 phiên/ngày | Phỏng vấn khách, ghi màn hình, so sánh trước-sau có cảnh báo, thay đổi lớn dễ đảo ngược | Google Sheets, Google Analytics, form khảo sát |
| **1. Thí nghiệm theo chu kỳ** | 100-500/ngày | A/B theo tuần/chiến dịch email/Zalo/quảng cáo, thay đổi mạnh, Bayes | Google Sheets/Python, công cụ chia quảng cáo của nền tảng |
| **2. A/B trang web chuẩn** | 500-5.000/ngày | A/B web với cỡ mẫu tính trước, guardrail, sổ thí nghiệm | GrowthBook, PostHog, VWO... |
| **3. Chương trình thí nghiệm** | > 5.000/ngày | Nhiều thí nghiệm song song, kiểm tra SRM tự động, tuần tự, nhóm holdout | Nền tảng chuyên dụng, kỹ sư dữ liệu |

#### Khoảng giá trị nào phát hiện được trong 4 tuần? (tính bằng mã, tỷ lệ nền 3%, α = 5%, power 80%, 50/50)

| Phiên đủ điều kiện/ngày | Mỗi nhóm sau 28 ngày | MDE tương đối phát hiện được |
|--------------------------|----------------------|------------------------------|
| 100 | 1.400 | ≈ 69,5% |
| 300 | 4.200 | ≈ 37,8% |
| 1.000 | 14.000 | ≈ 19,9% |
| 3.000 | 42.000 | ≈ 11,3% |
| 10.000 | 140.000 | ≈ 6,1% |

**Cách dùng**: nếu lưu lượng 300 phiên/ngày, chỉ test thay đổi kỳ vọng tăng ít nhất ~38% (đổi đề nghị giá trị, không đổi màu nút). Dưới ngưỡng này, dùng cách 2.9.

### 4.2. Ưu tiên ý tưởng: ICE hoặc PIE

Điểm hóa từng ý tưởng (1-10): **I**mpact (tác động), **C**onfidence (độ tin chắc dựa trên bằng chứng), **E**ase (độ dễ) và xếp hạng theo trung bình hoặc tích. Ví dụ:

| Ý tưởng | Tác động | Tin chắc | Dễ | ICE (TB) |
|---------|----------|----------|-----|-----------|
| Hiển thị freeship (có bằng chứng khảo sát) | 7 | 8 | 10 | 8,3 |
| Đổi màu nút | 2 | 3 | 10 | 5,0 |
| Thêm đánh giá khách thật | 7 | 6 | 6 | 6,3 |
| Viết lại toàn bộ trang chủ | 8 | 3 | 2 | 4,3 |

Điểm chỉ để **xếp hạng thảo luận**, không phải khoa học chính xác; bằng chứng (khảo sát, phễu, phản hồi khách) phải đứng sau điểm "Tin chắc".

### 4.3. Những nơi SME dễ thử

1. **Email/Zalo OA/SMS**: tiêu đề, thời điểm gửi, ưu đãi (đơn vị ngẫu nhiên = người nhận; chia ngẫu nhiên danh sách trước khi gửi; cần cơ sở pháp lý/đồng ý khi dùng dữ liệu cá nhân - 2.13).
2. **Quảng cáo trả phí**: nhiều nền tảng có công cụ chia thử/thí nghiệm sẵn (Meta, Google Ads - tra giao diện hiện hành); ví dụ chia ngân sách đều giữa hai nội dung sáng tạo và để chạy đủ thời lượng; không tắt sớm.
3. **Trang đích và trang sản phẩm**: tiêu đề, ảnh, bố cục, đề nghị giá trị, hiển thị phí ship.
4. **Giá và khuyến mãi**: thử theo cửa hàng/khu vực/thời điểm (mục 2.10), hoặc A/B trên kênh online (cẩn trọng về hiển thị giá khác nhau - 2.13).
5. **Bố trí cửa hàng/thực đơn**: theo cửa hàng, có giai đoạn nền; đo lợi nhuận gộp, không chỉ doanh thu món thử.
6. **Dữ liệu POS/hóa đơn điện tử**: là nguồn dữ liệu kết quả offline (doanh thu theo cửa hàng/giờ/combo); ghi chú SKU và thời điểm áp dụng thay đổi cho từng cửa hàng để phân tích sau (liên quan dữ liệu cá nhân nếu gắn thẻ thành viên - xem 9/07).

### 4.4. Các sai lầm phổ biến ở SME

1. Test ít khách, thấy "thắng" rồi ra mắt (power thấp, dương tính giả).
2. Dùng A/B cho thay đổi đảo ngược rẻ: chỉ cần đổi rồi theo dõi.
3. Gộp nhiều thay đổi cùng lúc (đổi giá + banner + ảnh) rồi không biết cái nào có tác dụng.
4. Chạy chỉ 3-4 ngày hoặc không trọn tuần.
5. Dùng thời gian cao điểm (Tết, 11.11) rồi ngoại suy sang bình thường.
6. Đo tổng số chuyển đổi nhưng quên **lợi nhuận** (giảm giá làm tăng đơn nhưng giảm biên).
7. Không ghi lại thí nghiệm; một năm sau thử lại ý tưởng cũ.
8. Dùng dữ liệu khách hàng (số điện thoại, email) chia nhóm mà không có cơ sở pháp lý/thông báo.

---

## V. Tools & Templates

### 5.1. Nền tảng A/B testing (tra cứu ngày 22/12/2026; giá/tính năng **có thể thay đổi**, cần đối chiếu trang chính thức trước khi mua)

| Công cụ | Ghi chú đã tra | Mức độ kiểm chứng |
|---------|----------------|--------------------|
| **Google Optimize / Optimize 360** | **Đã ngừng hoạt động ngày 30/09/2023**; thí nghiệm đang chạy ngày đó bị kết thúc; Google khuyến nghị dùng giải pháp thứ ba tích hợp với Google Analytics (AB Tasty, Optimizely, VWO...). Firebase A/B Testing vẫn dùng hạ tầng Optimize cho thí nghiệm bắt đầu đến 23/10/2023 | Trang hỗ trợ Google (support.google.com/optimize, "Sunset September 2023") |
| **GrowthBook** | Có phiên bản mã nguồn mở tự lưu trữ; gói Starter miễn phí (tối đa 3 người dùng, số cờ tính năng/thí nghiệm không giới hạn theo nguồn thứ ba); gói Pro tính theo chỗ ngồi, các nguồn thứ ba nêu **khoảng 40 USD/người/tháng** (một nguồn nêu 20 USD, nên coi là ngoại lệ) | **Chưa đọc được trang giá chính thức** (growthbook.io/pricing); số giới hạn người dùng của Pro khác nhau giữa nguồn |
| **PostHog** | Thí nghiệm gộp với cờ tính năng (feature flags); không tính phí riêng cho thí nghiệm; **1 triệu yêu cầu cờ tính năng/tháng miễn phí**; không phí theo chỗ ngồi; đơn giá theo yêu cầu giảm dần khi tăng lượng | Từ trang posthog.com/pricing và trang thí nghiệm; một số bài bên thứ ba nêu đơn giá khác nhau, cần đối chiếu |
| **VWO Testing** | Nguồn thứ ba mâu thuẫn về việc gói Starter miễn phí (50.000 người dùng tháng) còn hay không (có nguồn nói có dùng thử 30 ngày thay thế). Mức trả phí do một đối thủ nêu: gói Growth 100K người dùng/tháng khoảng 665-798 USD/tháng; **số này đến từ nguồn có lợi ích cạnh tranh** | **Chưa kiểm chứng**; liên hệ VWO/xem trang giá chính thức |
| **Statsig** | OpenAI công bố mua lại Statsig (tháng 9/2025; Bloomberg nêu giá 1,1 tỷ USD, thanh toán cổ phiếu); gói Developer miễn phí theo một bài đánh giá (khoảng 2 triệu sự kiện/tháng, không giới hạn người dùng). Rủi ro: định hướng sản phẩm sau khi thuộc OpenAI chưa rõ | Bloomberg, trang Statsig (thông báo mua lại); giá chưa đọc trực tiếp |
| **Optimizely** | Nền tảng thí nghiệm doanh nghiệp; giá thường theo báo giá; hướng đến công ty lớn | Không tra được giá công khai |
| **Công cụ trong nền tảng quảng cáo/email** | Meta, Google Ads, nhiều công cụ email có tính năng chia thử; tên và giới hạn thay đổi thường xuyên | Cần mở giao diện hiện hành |
| **Google Sheets/Excel + Python (numpy/scipy)** | Tính cỡ mẫu, phân tích z/t, Bayes, hoán vị như trong file này; miễn phí | Mã trong file đã chạy (numpy 1.26, scipy 1.17) |

> **Gợi ý lựa chọn cho SME**: lưu lượng thấp và ngân sách nhỏ => bắt đầu bằng bảng tính và mã Python trong file (miễn phí), kèm công cụ chia thử của nền tảng quảng cáo/email. Khi có đội kỹ thuật và lưu lượng > 500 phiên/ngày => cân nhắc GrowthBook (tự lưu trữ hoặc Starter) hoặc PostHog (nếu cần cả phân tích hành vi). Luôn tính chi phí **thời gian kỹ sư** tích hợp công cụ (cài mã theo dõi, định nghĩa sự kiện), thường lớn hơn giá thuê bao.

### 5.2. Mẫu bản mô tả thí nghiệm (Experiment Brief)

```
THÍ NGHIỆM #___   Tên: ______________________   Người phụ trách: ________   Ngày bắt đầu: ____
1. GIẢ THUYẾT   Vì ____ (bằng chứng), nên nếu ____ (thay đổi), thì ____ (chỉ số) sẽ ____ (hướng/mức).
2. RỦI RO CHO KHÁCH HÀNG & ĐẠO ĐỨC (1 dòng; người thứ hai đã đọc: ____)
3. ĐƠN VỊ NGẪU NHIÊN HÓA: ____ ; đối tượng đủ điều kiện (trigger): ____ ; tỷ lệ chia: __/__
4. CHỈ SỐ  Chính (OEC): ____  | Phụ: ____ | Guardrail & ngưỡng: ____
5. CỠ MẪU: p nền = __ ; MDE = __% tương đối ; α = __ ; power = __ => n/nhóm = ____ ; Thời lượng = __ ngày (tuần nguyên)
6. QUY TẮC QUYẾT ĐỊNH (trước khi thấy dữ liệu): Ra mắt nếu ____ ; Dừng nếu ____ ; Lặp lại nếu ____
7. KIỂM TRA CHẤT LƯỢNG: SRM (ngưỡng p<0,001) ✓ ; A/A gần đây ✓ ; ghi nhận sự kiện kiểm tra ✓
8. KẾT QUẢ: n_A, n_B ; chỉ số chính A/B ; hiệu & CI ; uplift & CI ; guardrail ; SRM p
9. QUYẾT ĐỊNH & BÀI HỌC: ____ ; Kỳ vọng sau ra mắt (dùng cận dưới CI): ____ ; Việc tiếp theo: ____
```

### 5.3. Mẫu sổ thí nghiệm (Google Sheets)

| Cột | Mô tả |
|-----|-------|
| ID, Tên, Giai đoạn phễu | Định danh |
| Giả thuyết | Một câu |
| Ngày bắt đầu/kết thúc, thời lượng | Tuần nguyên |
| n_A, n_B, p_SRM | Kiểm tra chất lượng |
| Chỉ số chính A / B | Tỷ lệ hoặc trung bình |
| Hiệu, CI dưới, CI trên, p | Kết quả |
| Uplift tương đối (+ CI) | Kết quả |
| Guardrail | Đạt/không đạt |
| Quyết định | Ra mắt / Dừng / Lặp lại |
| Bài học | Thông tin cho lần sau |
| Người duyệt đạo đức | Tên |

### 5.4. Hàm Python tái dùng (đã chạy) - tính MDE khả thi và cỡ mẫu

```python
from math import sqrt
from scipy import stats

def n_prop(p1, p2, alpha=0.05, power=0.80):
    za, zb = stats.norm.ppf(1 - alpha/2), stats.norm.ppf(power)
    pb = (p1 + p2)/2
    return (za*sqrt(2*pb*(1-pb)) + zb*sqrt(p1*(1-p1) + p2*(1-p2)))**2 / (p2 - p1)**2

def mde_rel(p1, n_per_arm):
    lo, hi = 1e-4, 5.0
    for _ in range(80):                      # chia doi
        mid = (lo + hi)/2
        if n_prop(p1, p1*(1 + mid)) > n_per_arm: lo = mid
        else: hi = mid
    return hi

for s in (100, 300, 1000, 3000, 10000):      # phien/ngay, 28 ngay, chia 50/50
    print(s, s*28/2, round(mde_rel(0.03, s*28/2)*100, 1))
```

### 5.5. Mẫu Excel/Google Sheets: phân tích hai tỷ lệ

| Ô | Công thức (gợi ý, chưa kiểm tra trên mọi phiên bản bảng tính) |
|----|---------------------------------------------------------------|
| `B2`, `B3` | Số phiên A, B |
| `C2`, `C3` | Số đơn A, B |
| `D2 = C2/B2`, `D3 = C3/B3` | Tỷ lệ chuyển đổi |
| `E2 = (C2+C3)/(B2+B3)` | Tỷ lệ gộp |
| `E3 = SQRT(E2*(1-E2)*(1/B2+1/B3))` | Sai số chuẩn dưới H0 |
| `E4 = (D3-D2)/E3` | z |
| `E5 = 2*(1-NORM.S.DIST(ABS(E4),TRUE))` | p-value hai phía |
| `E6 = SQRT(D2*(1-D2)/B2 + D3*(1-D3)/B3)` | SE không gộp |
| `E7 = D3-D2 - 1.96*E6`, `E8 = D3-D2 + 1.96*E6` | CI hiệu |
| `E9 = CHISQ.TEST(...)` hoặc `E9 = 1-CHISQ.DIST(((B2-(B2+B3)/2)^2+(B3-(B2+B3)/2)^2)/((B2+B3)/2),1,TRUE)` | p của SRM |

---

## VI. Bài tập thực hành

> Các đáp án số được tính bằng mã (numpy/scipy) trong phiên soạn.

**Bài 1 (cỡ mẫu).** Tỷ lệ chuyển đổi nền 5%, muốn phát hiện +10% tương đối ($p_2 = 5{,}5\%$). Tính cỡ mẫu mỗi nhóm với (a) $\alpha = 5\%$, power 80%; (b) power 90%; (c) $\alpha = 1\%$, power 80%. Nhận xét.

> **Đáp án**: (a) **31.234**; (b) **41.813**; (c) **46.476** mỗi nhóm (làm tròn lên). Tăng power từ 80% lên 90% tốn thêm ~34% mẫu; siết $\alpha$ từ 5% xuống 1% tốn thêm ~49%. Mỗi lần đòi "chắc chắn hơn" đều phải đổi bằng mẫu hoặc chấp nhận MDE lớn hơn.

**Bài 2 (SRM).** Thiết kế 50/50, thu 5.150 khách ở A và 4.850 ở B. Có SRM không (ngưỡng 0,001)? Nếu dùng ngưỡng 0,05 thì sao? Nên làm gì?

> **Đáp án**: $\chi^2 = (150^2 + 150^2)/5.000 = 9{,}0$, $p = 0{,}0027$. Với ngưỡng 0,001: **chưa** vượt, nhưng với ngưỡng 0,05 thì có. Dù không vượt 0,001, $p = 0{,}0027$ đủ thấp để **điều tra trước khi tin kết quả**: kiểm tra tỷ lệ mất theo nhóm, bot, redirect, tracking. Tùy bối cảnh, ngưỡng nên chọn trước khi chạy và giữ nhất quán.

**Bài 3 (thời lượng và khả thi).** Shop có 400 phiên/ngày đủ điều kiện, tỷ lệ nền 3%. (a) Với MDE +20%, cần bao nhiêu ngày? (b) Nếu chỉ chấp nhận thử thay đổi lớn, MDE +40% thì sao?

> **Đáp án**: (a) cần 13.914 mỗi nhóm, tổng 27.828; $27.828/400 = 69{,}6$ ngày => ≈ 10 tuần (**không khả thi** với quyết định thông thường). (b) MDE +40% ($p_2 = 4{,}2\%$): **3.782** mỗi nhóm, tổng 7.564; $7.564/400 = 18{,}9$ ngày => làm tròn **21 ngày (3 tuần)**: khả thi. Cái giá: chỉ phát hiện thay đổi có tác động rất lớn.

**Bài 4 (phân tích).** A: 120 đơn/4.000 phiên; B: 156 đơn/4.000 phiên. Tính tỷ lệ, z, p, khoảng tin cậy 95% của hiệu. Có ra mắt không nếu chi phí triển khai gần 0?

> **Đáp án**: $\hat p_A = 3{,}0\%$, $\hat p_B = 3{,}9\%$; $z = 2{,}205$, $p = 0{,}027$; hiệu +0,9 điểm %, khoảng tin cậy 95% **[0,10; 1,70] điểm %** (khoảng tin cậy 95% của tỷ số $r = 1{,}30$ theo log: **[+2,9%; +64,3%]**, rất rộng vì mẫu chỉ 4.000). Nếu chi phí gần 0 và guardrail ổn: ra mắt, nhưng lập kế hoạch tài chính theo cận dưới (+0,10 điểm %), không theo +0,9.

**Bài 5 (peeking).** Một nhân viên xem kết quả mỗi ngày trong 10 ngày và dừng khi p < 0,05. Xác suất báo "thắng" khi thực ra không có hiệu ứng khoảng bao nhiêu? Đề xuất 2 cách khắc phục.

> **Đáp án**: Theo mô phỏng 2.6.1 (10 lần nhìn đều nhau) ≈ **19,4%** thay vì 5%. Khắc phục: (1) chốt cỡ mẫu/thời lượng, chỉ phân tích cuối; (2) nếu cần nhìn giữa kỳ, dùng ngưỡng tuần tự (Pocock ~2,56 cho 10 lần nhìn; hoặc O'Brien-Fleming) hoặc công cụ kiểm định luôn hợp lệ.

**Bài 6 (nhiều chỉ số).** Có 5 chỉ số với p thô: 0,004; 0,012; 0,030; 0,041; 0,200. Chỉ số nào còn ý nghĩa ở mức 5% theo Bonferroni, Holm, BH?

> **Đáp án**: p hiệu chỉnh Bonferroni: 0,020; 0,060; 0,150; 0,205; 1,000 => chỉ chỉ số 1. Holm: 0,020; 0,048; 0,090; 0,090; 0,200 => chỉ số 1 và 2. BH: 0,020; 0,030; 0,050; 0,051; 0,200 => chỉ số 1, 2 và 3 (chỉ số 3 đúng ở 0,05, chỉ số 4 sát ngưỡng 0,051 nên không đạt). BH kiểm soát tỷ lệ phát hiện sai (FDR) chứ không phải FWER, nên ít bảo thủ hơn.

**Bài 7 (Bayes).** Mẫu 500/nhóm: A có 20 đơn, B có 30 đơn. Dùng tiên nghiệm Beta(1,1). Tính xác suất B tốt hơn và uplift trung vị; so với z-test. Kết luận?

> **Đáp án** (seed 31, 400.000 mẫu): $P(B>A) = 0{,}926$; uplift trung vị **+48,5%**, khoảng tin cậy Bayes 95% **[-13,0%; +159%]**; z-test $z = 1{,}451$, $p = 0{,}147$. Bayes nói "khoảng 93% khả năng B tốt hơn" nhưng khoảng uplift rất rộng; **không có bằng chứng thống kê chuẩn**. Nếu đổi sang B rẻ và đảo ngược được thì có thể chọn B và tiếp tục theo dõi; nếu đắt, cần thêm dữ liệu.

**Bài 8 (Simpson).** B: mobile 200/8.000 và desktop 140/2.000; A: mobile 40/2.000 và desktop 480/8.000. Tính tỷ lệ theo đoạn và gộp. Vấn đề là gì và phải kiểm tra điều gì?

> **Đáp án**: Mobile A 2,0% < B 2,5%; Desktop A 6,0% < B 7,0%; gộp A 5,2% > B 3,4%. B thắng cả hai đoạn nhưng thua gộp vì B nhận 80% mobile (chuyển đổi thấp). Đây là dấu hiệu **lỗi ngẫu nhiên hóa/SRM theo thiết bị**: phải kiểm tra tỷ lệ mobile/desktop mỗi nhóm; sau khi sửa gán nhóm, chạy lại hoặc phân tích phân tầng theo thiết bị.

**Bài 9 (thiết kế offline).** Chuỗi 8 quán muốn thử giá mới. Nên chọn ngẫu nhiên theo cửa hàng, ghép cặp hay switchback? Vì sao? Nêu rủi ro.

> **Đáp án gợi ý**: Với 8 quán, nên **ghép cặp** theo doanh số/khu vực (4 cặp), ngẫu nhiên trong từng cặp, có giai đoạn nền (DiD) và kiểm định hoán vị (số cách chia $2^4 = 16$ - p nhỏ nhất có thể đạt rất hạn chế: 2/16 = 0,125 hai phía, nên cần hiệu ứng rất lớn hoặc nhiều chu kỳ). Switchback kết hợp (luân phiên theo tuần) tăng số quan sát. Rủi ro: hiệu ứng tồn dư giữa tuần, mùa vụ, khách đi giữa các quán, và vấn đề niêm yết giá khác nhau (cần đối chiếu quy định).

**Bài 10 (đạo đức).** Một đề xuất: hiển thị đồng hồ đếm ngược 15 phút "ưu đãi kết thúc" dù ưu đãi thực tế kéo dài cả ngày, vì thử nghiệm cho thấy tăng chuyển đổi. Đánh giá.

> **Đáp án gợi ý**: Đây là mẫu thiết kế đánh lừa (dark pattern): thông tin sai lệch ép quyết định. Dù chỉ số chính tăng, rủi ro: hoàn đơn/khiếu nại tăng, mất niềm tin, rủi ro pháp lý về thông tin sai lệch cho người tiêu dùng (đối chiếu Luật Bảo vệ quyền lợi người tiêu dùng hiện hành). Không nên thử; thay bằng đồng hồ phản ánh thời hạn thật hoặc ưu đãi thật có giới hạn rõ ràng.

---

## PHỤ LỤC: CHECKLIST A/B TESTING TỔNG HỢP

### Trước khi chạy
- □ Giả thuyết viết đủ: bằng chứng - thay đổi - chỉ số - mức kỳ vọng
- □ Một chỉ số chính (OEC); chỉ số phụ; guardrail có ngưỡng
- □ Đơn vị ngẫu nhiên hóa chọn phù hợp, đủ thô để chứa lây lan; đơn vị phân tích khớp (hoặc tính sai số đúng)
- □ Điều kiện đưa vào thí nghiệm (trigger) xác định trước, giống nhau cho cả hai nhóm
- □ Đã tính cỡ mẫu (p nền, MDE, α, power) và quy ra số ngày làm tròn tuần nguyên
- □ Tránh Tết, 11.11, đợt khuyến mãi lớn (hoặc ghi rõ bối cảnh)
- □ Quy tắc quyết định và quy tắc dừng ghi trước
- □ Đã đánh giá rủi ro cho khách hàng và dữ liệu cá nhân; người thứ hai đã duyệt
- □ Có kế hoạch kiểm tra SRM và A/A (hoặc A/A gần đây của hệ thống)

### Trong khi chạy
- □ Kiểm tra SRM mỗi ngày (ngưỡng p < 0,001)
- □ Chỉ giám sát guardrail; không dừng khi thấy p < 0,05 (trừ khi dùng kiểm định tuần tự)
- □ Không thay đổi thiết kế, tỷ lệ chia hay điều kiện giữa chừng
- □ Ghi chú sự kiện bất thường (sự cố, chiến dịch khác, hết hàng)

### Phân tích
- □ SRM đạt trước khi xem kết quả
- □ Báo cáo hiệu tuyệt đối, uplift tương đối, khoảng tin cậy (không chỉ p-value)
- □ Xem hiệu ứng theo tuần (novelty/primacy)
- □ Hiệu chỉnh nếu nhiều biến thể/chỉ số; gắn nhãn thăm dò cho phân đoạn
- □ Kiểm tra guardrail; xem lợi nhuận, không chỉ doanh thu
- □ Với người thắng của đa biến: dự kiến kiểm chứng lại (winner's curse)

### Sau thí nghiệm
- □ Quyết định + lý do ghi vào sổ thí nghiệm (kể cả kết quả âm)
- □ Kỳ vọng sau ra mắt dùng cận dưới khoảng tin cậy
- □ Giữ nhóm holdout hoặc theo dõi sau ra mắt
- □ Chia sẻ bài học; đề xuất thí nghiệm tiếp theo

### Bảng công thức tổng hợp

| Nội dung | Công thức | Ghi chú |
|----------|-----------|---------|
| Cỡ mẫu tỷ lệ (mỗi nhóm) | $n = \dfrac{\left(z_{1-\alpha/2}\sqrt{2\bar p(1-\bar p)}+z_{1-\beta}\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_2-p_1)^2}$ | $\bar p=(p_1+p_2)/2$ |
| Cỡ mẫu trung bình | $n = \dfrac{2(z_{1-\alpha/2}+z_{1-\beta})^2\sigma^2}{\delta^2}$ | $\delta$ = hiệu cần phát hiện |
| Quy tắc nhanh | $n \approx 16\sigma^2/\delta^2$ | $\alpha=5\%$, power 80%; gần đúng |
| z hai tỷ lệ | $z=\dfrac{\hat p_B-\hat p_A}{\sqrt{\hat p(1-\hat p)(1/n_A+1/n_B)}}$ | $\hat p$ gộp |
| CI hiệu hai tỷ lệ | $(\hat p_B-\hat p_A)\pm 1{,}96\sqrt{\frac{\hat p_A(1-\hat p_A)}{n_A}+\frac{\hat p_B(1-\hat p_B)}{n_B}}$ | SE không gộp |
| Uplift tương đối | $(\hat p_B-\hat p_A)/\hat p_A$ | CI qua $\ln r$ |
| SE của $\ln r$ | $\sqrt{\frac{1-\hat p_B}{n_B\hat p_B}+\frac{1-\hat p_A}{n_A\hat p_A}}$ | $r=\hat p_B/\hat p_A$ |
| t Welch | $t=\dfrac{\bar y_B-\bar y_A}{\sqrt{s_A^2/n_A+s_B^2/n_B}}$ | trung bình |
| SRM | $\chi^2=\sum\dfrac{(O-E)^2}{E}$, 1 bậc tự do | ngưỡng thường p<0,001 |
| FWER | $1-(1-\alpha)^k$ | Bonferroni: $p\cdot k$ |
| Biên SPRT | $A=\ln\frac{1-\beta}{\alpha},\ B=\ln\frac{\beta}{1-\alpha}$ | Wald 1945 |
| Hậu nghiệm Beta-binomial | $\text{Beta}(\alpha_0+x,\ \beta_0+n-x)$ | $P(p_B>p_A)$ bằng lấy mẫu |
| DiD (log) | $\hat\tau=\bar d_{\text{thử}}-\bar d_{\text{chứng}},\ d_i=\ln(y_i^{\text{sau}}/y_i^{\text{trước}})$ | hoán vị chính xác |
| Số ngày | $\lceil 2n/(\text{đơn vị/ngày}\times \text{tỷ lệ lưu lượng})\rceil$ làm tròn tuần | |

---

*Tài liệu tham khảo: Fisher (1925), Statistical Methods for Research Workers; Fisher (1935), The Design of Experiments; Kohavi, Tang, Xu (2020), Trustworthy Online Controlled Experiments, Cambridge University Press; Kohavi, Thomke (2017), "The Surprising Power of Online Experiments", Harvard Business Review 95(5); Kaufman, Pitchforth, Vermeer (2017), "Democratizing online controlled experiments at Booking.com", arXiv:1710.08217; Deng, Xu, Kohavi, Walker (2013), "Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data" (CUPED); Johari, Pekelis, Walsh (2015), "Always Valid Inference"; Wald (1945), Sequential Tests of Statistical Hypotheses; Benjamini, Hochberg (1995); Holm (1979); Rubin (1974); Holland (1986); Simpson (1951); Kramer, Guillory, Hancock (2014), PNAS 111; Siroker (Optimizely blog), "Obama's $60 million dollar experiment"; Google Optimize Sunset (support.google.com/optimize, "Sunset September 2023"); Zeldman (2009), "41 Shades of Blue" và báo chí về việc Doug Bowman rời Google (3/2009); trang giá GrowthBook, PostHog, VWO, Statsig (đã tra 22/12/2026, nhiều số từ nguồn thứ ba, có thể thay đổi); `06-statistical-analysis.md`; `04-prescriptive-analytics.md`; `02-diagnostic-analytics.md`; `8-ECONOMICS/02-elasticity.md`; `2-marketing-management/03-customer-life-time-value.md`; `9-business-law-and-ethics/07-data-privacy.md`. Dữ liệu minh họa trong file là giả lập bằng numpy với seed ghi rõ, không phải số liệu thật của doanh nghiệp.*
