# 05. An ninh mạng (Cybersecurity) - Quản trị rủi ro số và phòng thủ cho SME

> **Mục tiêu**: Hiểu an ninh mạng là **bài toán quản trị rủi ro kinh doanh**, không phải chuyện riêng của "anh IT". Nắm **tam giác CIA**, **NIST CSF 2.0** (6 chức năng), cách **định lượng rủi ro bằng tiền** (ALE, ROSI, mô phỏng Monte Carlo), bộ **biện pháp phòng thủ tối thiểu** cho SME (xác thực đa yếu tố, sao lưu, vá lỗi, phân quyền, quy trình xác minh thanh toán) và **kế hoạch ứng cứu sự cố**. Tài liệu **chỉ nói về phòng thủ**, không hướng dẫn tấn công; **không phải tư vấn pháp lý**, các văn bản pháp luật cần đối chiếu bản hiện hành.
>
> Số liệu và giá tra cứu tháng 12/2026, **giá tham khảo, có thể thay đổi**. Số liệu gắn "giả định minh họa" là số tự thiết kế để học cách tính.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST AN NINH MẠNG TỔNG HỢP](#phụ-lục-checklist-an-ninh-mạng-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà an ninh mạng giải quyết

Doanh nghiệp số hóa càng sâu thì **tiền, khách hàng và vận hành càng nằm trong vài tài khoản và vài máy chủ**. Một quán cà phê có thể mất doanh thu khi máy POS bị khóa; một shop online có thể "biến mất" khi fanpage bị chiếm; một công ty thương mại có thể chuyển nhầm cả tỷ đồng vì một email giả giống hệt nhà cung cấp.

Điểm khác biệt so với rủi ro truyền thống (cháy, trộm):

| Đặc điểm | Vì sao quan trọng với quản lý |
|----------|------------------------------|
| **Đối thủ có chủ đích** | Kẻ tấn công thích nghi: bạn khóa cửa này, họ thử cửa khác. Rủi ro không "đứng yên" như thiên tai |
| **Lây lan và đồng thời** | Một mật khẩu dùng chung có thể mở cả email, ngân hàng, quảng cáo |
| **Bất đối xứng** | Phòng thủ phải đúng ở mọi chỗ; tấn công chỉ cần một chỗ sai |
| **Đuôi dày (fat tail)** | Đa số năm không sao; một năm xấu có thể mất nhiều năm lợi nhuận |
| **Ngoại tác** | Lộ dữ liệu khách thì khách chịu lừa đảo, doanh nghiệp không tự gánh hết chi phí, nên luật phải ép (xem [07-data-privacy](../9-business-law-and-ethics/07-data-privacy.md)) |

**Nói ngắn gọn**: an ninh mạng không nhằm "không bao giờ bị tấn công" (không ai hứa được), mà nhằm **giảm xác suất, giảm thiệt hại và hồi phục nhanh** với chi phí hợp lý.

### 1.2. Tam giác CIA: ba thứ cần bảo vệ

```
              CONFIDENTIALITY (Bí mật)
              Chỉ người được phép mới xem
                        /\
                       /  \
                      /    \
                     /  DỮ  \
                    /  LIỆU  \
                   /  & HỆ    \
                  /   THỐNG    \
                 /______________\
   INTEGRITY (Toàn vẹn)        AVAILABILITY (Sẵn sàng)
   Không bị sửa trái phép      Dùng được khi cần
```

| Trụ | Sự cố điển hình ở SME | Biện pháp chính |
|-----|----------------------|-----------------|
| **Bí mật** | Lộ danh sách khách, bảng lương, giá vốn | Phân quyền, mã hóa, MFA |
| **Toàn vẹn** | Số tài khoản nhà cung cấp bị sửa trong email/hóa đơn; dữ liệu kế toán bị chỉnh | Xác minh kênh thứ hai, nhật ký thay đổi, phân tách nhiệm vụ |
| **Sẵn sàng** | Mã độc tống tiền khóa dữ liệu; website sập ngày sale | Sao lưu cô lập, kế hoạch khôi phục, dự phòng |

**Tại sao cần mô hình này?** Vì người không chuyên thường chỉ nghĩ đến "bị lộ". Trong thực tế, **mất khả năng hoạt động (A)** và **bị sửa dữ liệu (I)** nhiều khi gây thiệt hại tiền trực tiếp lớn hơn. CIA là khái niệm kinh điển của ngành, không gắn với một tác giả duy nhất; nó thiếu vài khía cạnh (tính xác thực, không chối bỏ), nên một số khung bổ sung thêm, nhưng vẫn là điểm khởi đầu tốt.

### 1.3. Bốn từ cần phân biệt: tài sản, mối đe dọa, lỗ hổng, rủi ro

| Thuật ngữ | Nghĩa | Ví dụ |
|-----------|------|------|
| **Tài sản (Asset)** | Thứ có giá trị cần bảo vệ | Tài khoản quảng cáo, database khách |
| **Mối đe dọa (Threat)** | Tác nhân/sự kiện có thể gây hại | Kẻ lừa đảo, mã độc, nhân viên nghỉ việc còn quyền truy cập |
| **Lỗ hổng (Vulnerability)** | Điểm yếu bị khai thác | Không bật MFA, phần mềm chưa vá |
| **Rủi ro (Risk)** | Khả năng mối đe dọa khai thác lỗ hổng và gây thiệt hại | "Kẻ tấn công dùng mật khẩu rò rỉ vào email kế toán và sửa thông tin thanh toán" |

Công thức định tính: **Rủi ro = Khả năng xảy ra x Mức tác động**. Muốn giảm rủi ro thì giảm khả năng (đóng lỗ hổng) hoặc giảm tác động (sao lưu, bảo hiểm, quy trình ứng cứu).

### 1.4. Nguồn gốc NIST CSF và phiên bản 2.0

NIST (Viện Tiêu chuẩn và Công nghệ Hoa Kỳ) công bố **Cybersecurity Framework** bản 1.0 năm 2014, ban đầu cho hạ tầng trọng yếu; **CSF 2.0** công bố tháng 02/2024, mở rộng cho mọi tổ chức (kể cả SME) và thêm chức năng **Govern (Quản trị)**.

**Tại sao thêm Govern?** Vì kinh nghiệm cho thấy nhiều chương trình bảo mật thất bại không do thiếu công cụ mà do **không ai chịu trách nhiệm**: ban lãnh đạo không định ra mức rủi ro chấp nhận được, không cấp ngân sách, không xem xét định kỳ.

```
                 ┌───────────────────────┐
                 │   GOVERN (Quản trị)   │  <- bao trùm: ai chịu trách nhiệm,
                 └───────────┬───────────┘     ngân sách, khẩu vị rủi ro
        ┌───────────┬────────┼─────────┬────────────┐
        ▼           ▼        ▼         ▼            ▼
   IDENTIFY     PROTECT    DETECT    RESPOND     RECOVER
   (Nhận diện)  (Bảo vệ)   (Phát     (Ứng phó)   (Khôi phục)
                           hiện)
```

**Giới hạn và phê bình**: CSF là khung **mô tả kết quả cần đạt**, không chỉ cụ thể "cài phần mềm gì"; không phải chứng chỉ; dễ biến thành tờ checklist đẹp mà không giảm rủi ro thật. Với SME, nên dùng cùng **CIS Controls v8.1 - nhóm triển khai IG1** (56 biện pháp nền tảng, do Center for Internet Security đề xuất), cụ thể hơn nhiều.

### 1.5. Bằng chứng thực nghiệm: cái gì hiệu quả, cái gì bị thổi phồng

| Biện pháp | Bằng chứng | Mức tin cậy |
|-----------|-----------|-------------|
| **Xác thực đa yếu tố (MFA)** | Nghiên cứu của Microsoft (Meyer và cộng sự, 2023) trên tài khoản doanh nghiệp ghi nhận MFA giảm khoảng 99% nguy cơ bị chiếm tài khoản | Cao nhưng do chính nhà cung cấp nghiên cứu; MFA bằng SMS và thông báo đẩy vẫn có thể bị lừa; khóa bảo mật/passkey chống lừa đảo tốt hơn |
| **Đào tạo chống phishing** | Thử nghiệm ngẫu nhiên hơn 19.500 nhân viên UC San Diego Health, khoảng 8 tháng (Ho và cộng sự, IEEE S&P 2025): đào tạo phổ biến hiện nay giảm rủi ro **rất ít**; phần lớn người xem tài liệu nhúng chưa đến 1 phút. Nghiên cứu ETH Zurich (Lain và cộng sự, 2022, hơn 14.000 người, 15 tháng) cũng không thấy đào tạo nhúng giúp bền hơn, nhưng thấy **cơ chế báo cáo của nhân viên** có ích | Đã lặp lại ở nhiều nơi; không có nghĩa là bỏ đào tạo, mà là **đừng coi đào tạo là lá chắn chính** |
| **Đổi mật khẩu định kỳ** | NIST SP 800-63B-4 (2025) khuyến nghị **không ép đổi định kỳ** nếu không có dấu hiệu lộ; ưu tiên mật khẩu dài, chặn mật khẩu đã bị lộ | Cao (hướng dẫn chính thức) |
| **Sao lưu** | Không có sao lưu khôi phục được thì chỉ còn trả tiền hoặc mất dữ liệu; điểm yếu phổ biến là **chưa bao giờ thử khôi phục** | Logic vận hành, ít thử nghiệm có đối chứng |

> **Bài học cho quản lý**: ưu tiên **biện pháp kỹ thuật mặc định** (MFA, cập nhật tự động, phân quyền) hơn là trông chờ con người luôn cảnh giác.

### 1.6. Bối cảnh số liệu (để định hướng, không để hù dọa)

- **Verizon Data Breach Investigations Report 2026** (trang công bố của Verizon): khai thác lỗ hổng phần mềm trở thành đường xâm nhập đầu tiên hàng đầu (31% vụ), vượt mật khẩu bị đánh cắp; mã độc tống tiền có mặt trong 48% vụ, nhưng ngày càng nhiều nạn nhân không trả tiền.
- **IBM Cost of a Data Breach 2026**: chi phí trung bình toàn cầu khoảng **4,99 triệu USD** mỗi vụ. **Cảnh báo**: mẫu khảo sát chủ yếu là tổ chức lớn, **không được** lấy con số này làm thiệt hại kỳ vọng cho SME Việt Nam.
- **Việt Nam**: Hiệp hội An ninh mạng quốc gia (NCA), khảo sát hơn 5.300 tổ chức, doanh nghiệp cuối 2025: khoảng **52,3%** cho biết chịu thiệt hại do tấn công mạng; ước khoảng **552.000** cuộc tấn công trong năm; **51,87%** chưa có phần mềm chống mã độc quản lý tập trung (theo báo chí dẫn báo cáo NCA; khảo sát tự khai nên có thể lệch).

---

## II. Chi tiết từng thành phần

### 2.1. Sáu chức năng CSF 2.0 dịch sang việc làm của SME

| Chức năng | Câu hỏi quản lý | Việc cụ thể (SME 10-50 người) | Sản phẩm đầu ra |
|-----------|----------------|-------------------------------|-----------------|
| **Govern** | Ai chịu trách nhiệm? Chấp nhận rủi ro đến đâu? | Chỉ định 1 người phụ trách; lãnh đạo xem sổ rủi ro mỗi quý; ngân sách năm | Chính sách 2-3 trang |
| **Identify** | Mình có gì, ở đâu, ai vào được? | Kiểm kê thiết bị, tài khoản, dữ liệu, nhà cung cấp | Danh sách tài sản, sổ rủi ro |
| **Protect** | Làm sao khó bị xâm nhập? | MFA, quản lý mật khẩu, vá lỗi, phân quyền, mã hóa máy, sao lưu | Chuẩn cấu hình máy/tài khoản |
| **Detect** | Làm sao biết sớm? | Bật cảnh báo đăng nhập lạ, phần mềm bảo vệ đầu cuối (EDR), kiểm tra sao kê | Danh sách cảnh báo cần theo dõi |
| **Respond** | Khi có chuyện, ai làm gì trong giờ đầu? | Kế hoạch ứng cứu 1 trang, danh bạ khẩn, diễn tập | Playbook |
| **Recover** | Bao lâu chạy lại? Mất bao nhiêu dữ liệu? | Đặt RPO/RTO, diễn tập khôi phục, truyền thông khách hàng | Kế hoạch khôi phục |

### 2.2. Định lượng rủi ro bằng tiền: ALE, ROSI và giới hạn của chúng

#### 2.2.1. Vì sao phải quy ra tiền?

Chủ doanh nghiệp không quyết định bằng màu "đỏ/vàng/xanh" được: giữa **mua thiết bị 60 triệu** hay **chạy quảng cáo 60 triệu**, phải so cùng đơn vị. Cách truyền thống: **Thiệt hại kỳ vọng hằng năm (Annualized Loss Expectancy - ALE)**, đã dùng trong quản trị rủi ro CNTT từ thập niên 1970 (tài liệu chính phủ Mỹ về quản lý rủi ro máy tính).

$$\text{ALE} = \text{SLE} \times \text{ARO}$$

- **SLE (Single Loss Expectancy)**: thiệt hại một lần nếu xảy ra.
- **ARO (Annualized Rate of Occurrence)**: số lần kỳ vọng mỗi năm (0,2 = khoảng 5 năm một lần).

$$\text{ROSI} = \frac{(\text{ALE}_{trước} - \text{ALE}_{sau}) - \text{Chi phí kiểm soát}}{\text{Chi phí kiểm soát}}$$

**Logic**: kiểm soát an ninh không tạo doanh thu, giá trị của nó là **thiệt hại tránh được**. Chia cho chi phí để biết mỗi đồng bỏ ra "mua" được bao nhiêu đồng tránh thiệt hại.

#### 2.2.2. SLE gồm những gì (lỗi hay gặp: chỉ tính tiền chuộc)

| Cấu phần | Cách ước lượng | Lỗi thường gặp |
|----------|----------------|----------------|
| Doanh thu mất | Số ngày ngừng x doanh thu ngày x % ảnh hưởng | Tính **doanh thu** thay vì **lãi gộp**; quên khách mua bù sau |
| Nhân công nhàn rỗi | Số người x ngày x lương ngày x % nhàn | Bỏ qua |
| Ứng cứu, chuyên gia, dựng lại hệ thống | Báo giá dịch vụ | Đánh giá quá thấp |
| Tiền bị chiếm đoạt | Giá trị giao dịch lớn nhất có thể bị lừa | Quên trần này |
| Pháp lý, phạt, thông báo | Xem 2.8 | Bỏ qua |
| Mất niềm tin khách | Ước qua tỷ lệ rời bỏ x giá trị vòng đời khách | Khó đo, ghi riêng dạng kịch bản |

**Chi phí một giờ ngừng bán** (giả định minh họa): shop doanh thu 60 tỷ/năm, 70% online → 115,1 triệu doanh thu online/ngày, khoảng 8,2 triệu/giờ (tính 14 giờ bán), ở biên gộp 45% là khoảng 3,7 triệu lãi gộp/giờ. Biết con số này giúp đặt mục tiêu RTO đúng mức.

#### 2.2.3. Mô hình Gordon-Loeb: trần chi tiêu hợp lý

Gordon và Loeb (2002, *ACM Transactions on Information and System Security*) dùng mô hình kinh tế chứng minh: với một lớp hàm xác suất vi phạm giảm dần theo đầu tư, **mức đầu tư tối ưu không vượt quá khoảng 1/e (≈ 37%) thiệt hại kỳ vọng**.

**Tại sao hữu ích?** Nó nhắc hai điều: (1) lợi ích của mỗi đồng bảo mật **giảm dần**; (2) không nên chi gần bằng cái mình sợ mất.

**Phê bình**: kết quả phụ thuộc giả định về hàm xác suất; nghiên cứu sau đó cho thấy với hàm khác trần có thể khác, và mô hình một phía không tính kẻ tấn công phản ứng. Coi 37% là **mốc kiểm tra**, không phải định luật; nghĩa vụ pháp lý vẫn phải làm dù ROSI âm.

#### 2.2.4. Vì sao ALE chưa đủ: rủi ro đuôi

ALE là **trung bình**. Trung bình che giấu việc đa số năm không sao còn một vài năm cực xấu. Hai công ty cùng ALE 400 triệu có thể rất khác nhau về khả năng phá sản. Cách khắc phục: **mô phỏng Monte Carlo** và đọc **P95/P99** (mức thiệt hại chỉ bị vượt trong 5%/1% số năm mô phỏng), đối chiếu với tiền mặt dự phòng. Mã đã chạy ở mục 5.3; phương pháp tương tự nằm trong cách tiếp cận FAIR (Factor Analysis of Information Risk). Cảnh báo: **đầu vào đoán mò thì đầu ra đẹp cũng vô nghĩa**; hãy đưa khoảng giá trị và phân tích độ nhạy.

### 2.3. Nhận diện mối đe dọa phổ biến ở mức phòng thủ

| Loại rủi ro | Diễn biến điển hình (để nhận biết) | Phòng thủ chính |
|-------------|------------------------------------|-----------------|
| **Lừa đảo (phishing) / giả mạo** | Tin nhắn, email, cuộc gọi, video giả thúc giục đăng nhập hoặc chuyển tiền | MFA chống lừa đảo, quy trình xác minh, nút báo cáo |
| **Lừa đảo đổi tài khoản thanh toán (BEC)** | Email giống nhà cung cấp/lãnh đạo yêu cầu đổi số tài khoản | Gọi lại theo số đã lưu trước, hai người duyệt |
| **Mã độc tống tiền (ransomware)** | Dữ liệu bị mã hóa, kèm yêu cầu tiền; thường đã lấy cắp dữ liệu trước | Vá lỗi, phân đoạn mạng, sao lưu cô lập, EDR |
| **Chiếm tài khoản mạng xã hội/quảng cáo** | Fanpage đổi chủ, chi quảng cáo lạ | MFA, hạn mức thẻ, tách tài khoản quản trị |
| **Nội bộ** | Nhân viên nghỉ việc còn quyền, sao chép khách | Offboarding trong ngày, nhật ký truy cập |
| **Chuỗi cung ứng** | Phần mềm, đơn vị thuê ngoài bị xâm nhập kéo theo bạn | Đánh giá nhà cung cấp, giới hạn quyền của họ |
| **Mất/trộm thiết bị** | Laptop, điện thoại chứa dữ liệu | Mã hóa ổ đĩa, khóa/xóa từ xa |

**Về AI**: AI tạo sinh làm email lừa đảo mượt hơn và cho phép **giả giọng, giả video**. Hệ quả quản trị: **không còn được tin vào "nghe đúng giọng sếp"**; mọi giao dịch bất thường phải xác minh qua kênh đã thiết lập trước. Xem thêm quản trị AI trong [03-ai-ml-for-business](03-ai-ml-for-business.md).

### 2.4. Bộ phòng thủ tối thiểu theo tầng (defense in depth)

**Tại sao nhiều tầng?** Vì biện pháp nào cũng có lúc thủng. Mô hình "lát phô mai" (Swiss cheese, James Reason, 1990, nguồn gốc từ an toàn công nghiệp): tai nạn xảy ra khi các lỗ trên nhiều lát trùng nhau.

```
Con người: báo cáo nghi ngờ, không dùng chung mật khẩu
  └─ Danh tính: MFA / passkey, quản lý mật khẩu, phân quyền tối thiểu
       └─ Thiết bị: cập nhật tự động, mã hóa ổ, EDR, khóa màn hình
            └─ Mạng: tách Wi-Fi khách, không mở quản trị từ xa ra Internet
                 └─ Dữ liệu: phân loại, mã hóa, hạn chế xuất
                      └─ Khôi phục: sao lưu 3-2-1-1-0, diễn tập
```

#### 2.4.1. Sao lưu 3-2-1 (và mở rộng 3-2-1-1-0)

**3** bản dữ liệu, trên **2** loại phương tiện, **1** bản ngoài địa điểm; mở rộng: thêm **1** bản **không sửa/xóa được hoặc tách mạng** (immutable/offline), và **0** lỗi khi **thử khôi phục**. **Tại sao bản cô lập?** Mã độc tống tiền thường tìm và phá sao lưu đang nối mạng trước khi mã hóa.

Hai chỉ số phải quyết định bằng kinh doanh, không để IT tự chọn:

| Chỉ số | Câu hỏi | Ví dụ shop online |
|--------|---------|------------------|
| **RPO (Recovery Point Objective)** | Chấp nhận mất tối đa bao nhiêu dữ liệu? | 4 giờ → sao lưu đơn hàng mỗi 4 giờ |
| **RTO (Recovery Time Objective)** | Phải chạy lại trong bao lâu? | 24 giờ cho bán hàng; 72 giờ cho kế toán |

```
         <---- dữ liệu mất (RPO) ----->|<------ thời gian ngừng (RTO) ------>
  ──●─────────────────────────────────✖──────────────────────────────────●──
  bản sao lưu cuối               sự cố xảy ra                     chạy lại được
```

#### 2.4.2. Quyền tối thiểu và Zero Trust

**Quyền tối thiểu (least privilege)**: mỗi người chỉ có quyền cần cho việc đang làm. **Zero Trust** (thuật ngữ do John Kindervag đề xuất ở Forrester khoảng 2010; NIST SP 800-207, 2020): không tin mặc định chỉ vì "đang ở trong mạng công ty", luôn xác thực và kiểm tra. SME không cần mua nền tảng Zero Trust đắt tiền: **MFA + tài khoản riêng + tài khoản quản trị tách biệt + rà quyền hằng quý** đã đi được một đoạn dài.

### 2.5. Ứng cứu sự cố (Incident Response)

#### 2.5.1. Vì sao viết trước?

Trong sự cố, con người hoảng và quyết định tệ: tắt máy làm mất bằng chứng, xóa email nghi ngờ, giấu khách. Kế hoạch viết lúc bình tĩnh là "bộ não dự phòng". NIST SP 800-61 Rev. 3 (04/2025) không còn coi ứng cứu là vòng 4 bước rời rạc mà gắn vào toàn bộ CSF 2.0.

#### 2.5.2. Quy trình sáu bước cho SME

```
[1 Phát hiện] → [2 Phân loại] → [3 Ngăn chặn] → [4 Loại bỏ] → [5 Khôi phục] → [6 Rút kinh nghiệm]
                       │              │
                       └─ Thông báo lãnh đạo, pháp lý, đơn vị hỗ trợ ─┘
```

| Mức | Ví dụ | Ai được gọi | Thời gian phản hồi |
|-----|-------|-------------|--------------------|
| **S1 - Nghiêm trọng** | Mã hóa dữ liệu, tiền bị chuyển đi, lộ dữ liệu khách | Chủ DN, IT/đơn vị ứng cứu, pháp lý, ngân hàng | Ngay lập tức |
| **S2 - Cao** | Chiếm tài khoản quảng cáo, máy nhiễm mã độc | Người phụ trách bảo mật, IT | Trong 1 giờ |
| **S3 - Thấp** | Email phishing được báo, chưa ai bấm | IT | Trong ngày |

#### 2.5.3. Một giờ đầu tiên (nguyên tắc phòng thủ)

1. **Cô lập** máy bị ảnh hưởng khỏi mạng (rút dây, tắt Wi-Fi). Không tắt nguồn vội nếu cần giữ bằng chứng; làm theo đơn vị ứng cứu.
2. Dùng **kênh liên lạc ngoài hệ thống bị nghi ngờ** (gọi điện, nhóm chat riêng).
3. Nghi mất tiền: **gọi ngay ngân hàng** đề nghị phong tỏa/tra soát, báo công an.
4. Từ một máy sạch: đổi mật khẩu, thu hồi phiên đăng nhập, bật MFA.
5. **Ghi nhật ký** (giờ, việc, người) - phục vụ báo cáo, bảo hiểm, pháp lý.
6. Giữ bằng chứng: không xóa log, email.

#### 2.5.4. Có nên trả tiền chuộc?

Không có đáp án "đúng cho mọi trường hợp", nhưng cơ quan an ninh nhiều nước (ví dụ CISA của Mỹ) **khuyến nghị không trả**: không bảo đảm lấy lại dữ liệu, dữ liệu đã bị sao chép vẫn có thể bị phát tán, tạo động cơ cho vụ sau, và có thể vướng quy định trừng phạt. Cách tốt nhất để **không phải chọn** là có sao lưu khôi phục được. Nếu cân nhắc, cần pháp lý và chuyên gia ứng cứu, không quyết một mình.

### 2.6. Quản trị nhà cung cấp và chia sẻ trách nhiệm

Thuê SaaS, cloud hay đơn vị marketing **không chuyển được trách nhiệm** với khách hàng. Với cloud, nhà cung cấp lo hạ tầng, còn **cấu hình, tài khoản, dữ liệu thường là việc của bạn** (xem [02-cloud-computing](02-cloud-computing.md)). Trước khi ký, hỏi:

| Câu hỏi | Vì sao hỏi |
|---------|-----------|
| Có MFA, nhật ký truy cập, phân quyền không? | Nếu không, bạn không tự bảo vệ được |
| Sao lưu thế nào, khôi phục bao lâu? | Đối chiếu RPO/RTO của bạn |
| Báo sự cố cho tôi trong bao lâu? | Bạn còn hạn thông báo theo luật |
| Kết thúc hợp đồng: dữ liệu trả/xóa thế nào? | Tránh khóa chân và dữ liệu "mồ côi" |
| Có chứng nhận (ISO/IEC 27001, SOC 2)? | Tín hiệu tốt, **không thay cho** kiểm tra phạm vi chứng nhận |

Thiết bị IoT (camera, cảm biến) cũng là cửa vào; đổi mật khẩu mặc định, tách mạng riêng (xem [07-iot-internet-of-things](07-iot-internet-of-things.md)). Bot tự động hóa cần tài khoản riêng, quyền hạn chế (xem [08-automation-and-rpa](08-automation-and-rpa.md)).

### 2.7. Bảo hiểm an ninh mạng và chuyển giao rủi ro

Bốn cách xử lý rủi ro: **Tránh** (không lưu dữ liệu không cần), **Giảm** (kiểm soát), **Chuyển** (bảo hiểm, hợp đồng), **Chấp nhận** (có ghi rõ, có người ký). Bảo hiểm an ninh mạng giúp chịu cú sốc dòng tiền nhưng có **điều khoản loại trừ** (ví dụ hành vi chiến tranh, không duy trì biện pháp đã khai). Norsk Hydro (case 3.1) là ví dụ bảo hiểm chỉ bù một phần. Đọc kỹ định nghĩa "sự cố", mức khấu trừ, yêu cầu báo trước.

### 2.8. Khung pháp lý Việt Nam cần biết (cần đối chiếu văn bản hiện hành)

| Văn bản | Hiệu lực | Liên quan gì tới doanh nghiệp |
|---------|----------|-------------------------------|
| **Luật An ninh mạng 116/2025/QH15** (10/12/2025) | 01/07/2026 | Thay Luật An toàn thông tin mạng 2015 và Luật An ninh mạng 2018; nghĩa vụ bảo vệ hệ thống, phối hợp với lực lượng chuyên trách |
| **Nghị định 333/2026/NĐ-CP** (19/08/2026) | Theo nguồn tổng hợp, cần đối chiếu | Quy định chi tiết; gồm thời hạn xử lý yêu cầu gỡ nội dung/dịch vụ vi phạm (nguồn thứ cấp nêu 24 giờ) |
| **Nghị định 330/2026/NĐ-CP** | 19/08/2026 | Xử phạt vi phạm về an ninh mạng và dữ liệu cá nhân; nguồn thứ cấp nêu mức phạt tối đa lĩnh vực an ninh mạng với tổ chức là 200 triệu đồng |
| **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, NĐ 356/2025** | 01/01/2026 | Lộ dữ liệu cá nhân gây hại: thông báo cơ quan chuyên trách **trong 72 giờ** kể từ khi phát hiện (chi tiết ở [07-data-privacy](../9-business-law-and-ethics/07-data-privacy.md)) |

**Việc nên làm ngay**: ghi trong playbook ai đánh giá nghĩa vụ thông báo, mẫu thông báo, và **đồng hồ 72 giờ**. Nghĩa vụ báo cáo sự cố theo từng loại hệ thống/lĩnh vực (tài chính, viễn thông...) có thể khác; hỏi luật sư, đừng suy từ tài liệu này.

---

## III. Case Studies thực tế

### 3.1. Case study thành công trong hồi phục: Norsk Hydro (Na Uy, 2019)

#### Bối cảnh
Norsk Hydro là tập đoàn nhôm và năng lượng tái tạo, khoảng 35.000 nhân viên. Tháng 3/2019 công ty công bố bị mã độc tống tiền (được xác định là LockerGoga), ảnh hưởng nhiều nhà máy và hệ thống CNTT. Đây **không phải "thành công" theo nghĩa không bị tấn công**, mà thành công trong **ứng phó**.

#### Số liệu công bố
- Công ty **không trả tiền chuộc**, khôi phục từ sao lưu; nhiều bộ phận chuyển sang làm thủ công trong thời gian dài.
- Ước tính tác động tài chính cả năm 2019 (công bố kèm kết quả quý 4/2019): khoảng **650-750 triệu NOK** (khoảng 70-81 triệu USD), phần lớn ở mảng ép đùn (Extruded Solutions).
- Bảo hiểm ghi nhận trong 2019: 33 triệu NOK (quý 3) và 187 triệu NOK (quý 4), tổng **220 triệu NOK**.

#### Phân tích từng bước
1. **Tỷ lệ bảo hiểm bù trong 2019** = 220 / 750 đến 220 / 650 = khoảng **29%-34%** ước tính tác động (các khoản bồi thường sau có thể được ghi nhận thêm, nên đây không phải tỷ lệ cuối cùng).
2. **CSF áp vào**: Recover (sao lưu dùng được), Respond (chuyển chế độ thủ công, giao tiếp công khai thường xuyên), Govern (lãnh đạo quyết định không trả).
3. **Chi phí của "không trả"**: tốn thời gian, nhân lực, sản lượng; đổi lại không tài trợ tội phạm và không phụ thuộc lời hứa của kẻ tấn công.

#### Diễn giải
Ngay cả doanh nghiệp được đánh giá cao về ứng phó vẫn mất hàng trăm triệu NOK. **Sao lưu quyết định bạn có lựa chọn**; bảo hiểm chỉ là một phần.

#### Bài học / hành động
- Lập phương án **làm việc thủ công** cho quy trình sống còn (bán hàng, giao hàng, thu tiền).
- Giao tiếp sớm, trung thực với khách và nhân viên.
- Mua bảo hiểm thì kèm giả định **chỉ được bù một phần, chậm**.

Nguồn: [Reinsurance News - H1/2019](https://www.reinsurancene.ws/norsk-hydro-puts-h1-cyber-attack-impact-at-up-to-75-million/), [Reinsurance News - Q4/2019](https://www.reinsurancene.ws/norsk-hydro-claims-a-further-20-2mn-from-its-cyber-insurance-in-q4/), [Computing](https://www.computing.co.uk/news/3083156/norsk-hydro-receives-first-cyber-insurance-payout-of-usd36-million-for-breach-related-losses). Nên đối chiếu báo cáo thường niên 2019 của Hydro.

### 3.2. Case study thất bại: Change Healthcare (Mỹ, 2024) - một cổng không có MFA

#### Bối cảnh
Change Healthcare (thuộc UnitedHealth Group) xử lý một lượng rất lớn giao dịch y tế và thanh toán bảo hiểm ở Mỹ. Tháng 2/2024 bị mã độc tống tiền của nhóm ALPHV/BlackCat, làm gián đoạn thanh toán, nhà thuốc trên diện rộng.

#### Sự kiện đã công bố
Theo lời điều trần của CEO UnitedHealth trước Quốc hội Mỹ (05/2024):
- Ngày 12/02/2024 kẻ tấn công dùng **thông tin đăng nhập bị lộ** vào một **cổng truy cập từ xa (Citrix) không bật MFA**, dù chính sách công ty yêu cầu MFA cho hệ thống hướng ra ngoài.
- Khoảng **9 ngày sau** mã độc được triển khai.
- Công ty **trả 22 triệu USD** tiền chuộc.

Về quy mô: Bộ Y tế Mỹ (HHS) công bố khoảng **192,7 triệu người** bị ảnh hưởng (số cuối do Change Healthcare báo cáo 2025). UnitedHealth công bố chi phí **872 triệu USD riêng quý 1/2024**; các kỳ sau cao hơn nhiều (nguồn thứ cấp nêu khoảng 2,46 tỷ USD đến hết quý 3/2024).

#### Phân tích từng bước
1. **Chuỗi thủng**: mật khẩu lộ → không MFA → không phát hiện suốt 9 ngày → di chuyển ngang → mã hóa → dừng dịch vụ. Mỗi mắt là một cơ hội chặn đã bỏ lỡ.
2. **Chính sách khác thực thi**: có quy định MFA nhưng một hệ thống lọt. Bài học Govern/Identify: phải **kiểm kê và kiểm tra** xem mọi cổng đã có MFA chưa.
3. **So chi phí**: chi phí bật MFA cho một cổng là không đáng kể so với hàng tỷ USD thiệt hại. Đây là bất đối xứng điển hình của kiểm soát nền tảng.
4. **Tập trung rủi ro**: một nhà cung cấp trung gian ngừng thì cả hệ sinh thái khách hàng ngừng. Khách của nó (phòng khám, nhà thuốc) cũng là "SME bị vạ lây".

#### Diễn giải
Trả tiền chuộc không chấm dứt thiệt hại. Kiểm toán "đã có chính sách" không bằng kiểm tra cấu hình thực tế. Lưu ý: bài này chỉ nêu sự kiện đã công bố, không kết luận trách nhiệm pháp lý (nhiều thủ tục điều tra, kiện tụng liên quan).

#### Bài học / hành động
- Rà **mọi** cổng đăng nhập từ Internet: email, VPN, Remote Desktop, trang quản trị, ngân hàng.
- Đặt cảnh báo đăng nhập bất thường.
- Với nhà cung cấp quan trọng: lập phương án dự phòng nếu họ ngừng 1-2 tuần.

Nguồn: [BleepingComputer](https://www.bleepingcomputer.com/news/security/change-healthcare-hacked-using-stolen-citrix-account-with-no-mfa/), [Cybersecurity Dive](https://www.cybersecuritydive.com/news/unitedhealth-change-attack-tech-takeaways/715200/), [Becker's - 192,7 triệu](https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/change-healthcare-data-breach-toll-reaches-192-7-million).

### 3.3. Case study lừa đảo có AI: Arup (Hồng Kông, 2024)

#### Bối cảnh
Arup là công ty thiết kế, kỹ thuật toàn cầu trụ sở London. Đầu 2024, cảnh sát Hồng Kông thông báo một vụ nhân viên bị lừa; tháng 5/2024 Arup xác nhận chính mình là nạn nhân.

#### Số liệu công bố
Nhân viên nhận thông điệp về "giao dịch bí mật", sau đó dự cuộc gọi video có hình ảnh và giọng giả của CFO và đồng nghiệp; chuyển khoảng **200 triệu HKD** (khoảng 25,6 triệu USD) qua **15 lần** tới 5 tài khoản. Arup xác nhận đã dùng **giọng và hình giả**.

#### Phân tích từng bước
1. Số tiền bình quân mỗi lần = 200 / 15 ≈ **13,3 triệu HKD**: chia nhỏ nhiều lần mà không bị chặn.
2. **Công nghệ lừa mới nhưng lỗ hổng là quy trình**: giao dịch "bí mật", "khẩn", ngoài kênh thông thường.
3. Kiểm soát có thể chặn: hạn mức cộng dồn theo ngày, hai người duyệt độc lập, **xác minh ngược qua số điện thoại đã lưu**, quyền được hỏi lại sếp mà không sợ bị trách.

#### Diễn giải
Với SME Việt Nam, kịch bản giả giọng "sếp nhờ chuyển gấp" rẻ để thực hiện hơn nhiều so với tấn công máy chủ. Phòng thủ hữu hiệu chủ yếu là **quy tắc tiền**, gần như không tốn tiền.

#### Bài học / hành động
Ban hành quy tắc: *mọi yêu cầu chuyển tiền mới hoặc đổi tài khoản phải xác minh bằng kênh thứ hai do người nhận tự khởi tạo, bất kể người yêu cầu là ai.*

Nguồn: [SCMP](https://scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe), [CFO Dive](https://www.cfodive.com/news/scammers-siphon-25m-engineering-firm-arup-via-ai-deepfake-cfo/716501/).

### 3.4. Case study Việt Nam: VNDirect (03/2024)

#### Bối cảnh
VNDirect là công ty chứng khoán lớn tại Việt Nam. Sáng Chủ nhật **24/03/2024** hệ thống bị tấn công mạng, công ty cho biết dữ liệu bị mã hóa; khách hàng tạm không truy cập được nền tảng giao dịch. Từ 25/03 các Sở giao dịch ngắt kết nối giao dịch.

#### Diễn biến đã công bố
- Công ty công bố lộ trình khôi phục **4 giai đoạn**: tra cứu tài khoản; giao dịch tiền, cổ phiếu cơ sở và phái sinh; sản phẩm tài chính khác; các tính năng còn lại.
- **01/04/2024** HOSE và HNX cho kết nối giao dịch trở lại.
- Công ty công bố hỗ trợ khách: miễn phí giao dịch chứng khoán cơ sở trong tháng 4/2024 (chưa gồm phí Sở và thuế), miễn lãi ký quỹ từ 25/03 đến khi hoạt động lại.
- Cơ quan công an được mời điều tra.

#### Phân tích từng bước
1. **Thời gian gián đoạn giao dịch**: 24/03 → 01/04 = **8 ngày lịch** (khoảng một tuần giao dịch).
2. **Chi phí thiệt hại không chỉ là IT**: mất phí giao dịch trong lúc ngừng, **miễn phí một tháng** sau đó, miễn lãi ký quỹ, rủi ro khách chuyển sang đối thủ. Tài liệu này **không ước số tiền** vì không có số công bố đã kiểm chứng.
3. **Khôi phục theo giai đoạn**: ưu tiên chức năng khách cần nhất (xem số dư) trước, đây là cách làm đúng tinh thần Recover.
4. **Điều chưa biết**: nguyên nhân kỹ thuật cụ thể và việc có trả tiền hay không không được xác nhận công khai; không suy đoán.

#### Diễn giải
Với dịch vụ mà khách không chờ được, **RTO tính bằng giờ** chứ không phải tuần. Chi phí giữ chân khách sau sự cố là một cấu phần SLE mà nhiều bảng tính bỏ sót.

#### Bài học / hành động
- Xác định chức năng tối thiểu phải chạy lại đầu tiên.
- Soạn sẵn chính sách bù đắp và thông điệp khách hàng.
- Diễn tập khôi phục toàn phần, không chỉ khôi phục một file.

Nguồn: [Đầu tư - kết nối lại](https://baodautu.vn/so-giao-dich-chung-khoan-cho-phep-vndirect-ket-noi-giao-dich-tro-lai-d212043.html), [Tạp chí Công Thương - hỗ trợ khách hàng](https://tapchicongthuong.vn/ngung-giao-dich-nhieu-ngay--chung-khoan-vndirect--vnd--se-tri-an-khach-hang-118899.htm), [VietnamPlus](https://www.vietnamplus.vn/vu-vndirect-bi-tan-cong-phai-ra-soat-he-thong-giao-dich-chung-khoan-truoc-15-4-post936949.vnp).

### 3.5. Case study SME Việt Nam (giả định minh họa): "An Nhiên Cosmetics" - một mật khẩu dùng chung

> Doanh nghiệp, sự kiện và **toàn bộ số liệu là giả định** để minh họa phương pháp.

#### Bối cảnh
An Nhiên Cosmetics (TP.HCM): 35 nhân viên, doanh thu 60 tỷ đồng/năm (70% online), biên lãi gộp 45%. Tài khoản quảng cáo và một ổ lưu trữ mạng (NAS) dùng **mật khẩu chung** cho nhóm marketing; NAS có truy cập từ xa mở ra Internet; sao lưu nằm trên chính mạng nội bộ; bản sao ngoài gần nhất cách 9 ngày.

#### Diễn biến
- Tối thứ Sáu: tài khoản quảng cáo bị chiếm, chi quảng cáo lạ.
- Sáng thứ Hai: nhiều tệp trên NAS và 6 máy bị mã hóa. Kế toán không có dữ liệu đơn 9 ngày gần nhất trên bản sao ngoài.
- Công ty ngắt mạng, thuê đơn vị ứng cứu, **không trả tiền chuộc**, khôi phục từ bản sao cũ và nhập lại từ sàn/ngân hàng. Bán online giảm khoảng 60% trong 6 ngày.

#### Bước 1 - Tính thiệt hại thực tế (SLE của lần này)

| Cấu phần | Phép tính | Triệu đồng |
|----------|-----------|-----------|
| Lãi gộp mất | 115,07 triệu doanh thu online/ngày x 6 ngày x 60% = 414,2 doanh thu; x 45% biên gộp x (1 - 30% khách mua bù) | 130,5 |
| Quảng cáo bị chi trộm | Sao kê thẻ | 120,0 |
| Nhân công nhàn rỗi | 20 người x 5 ngày x 0,45 triệu x 50% | 22,5 |
| Nhập lại dữ liệu | 40 ngày công x 0,6 triệu | 24,0 |
| Ứng cứu thuê ngoài | Báo giá | 180,0 |
| Dựng lại máy và máy chủ | Báo giá | 90,0 |
| Voucher bồi hoàn khách | | 60,0 |
| Làm thêm giờ | | 30,0 |
| **Tổng** | | **657,0** |

**Quan sát**: nếu lấy "doanh thu mất" 414 triệu thay vì lãi gộp 130,5 triệu thì thổi phồng khoản này hơn 3 lần. Ngược lại, chỉ tính quảng cáo (120) thì bỏ sót hơn 80% thiệt hại.

#### Bước 2 - Truy nguyên (không đổ lỗi cá nhân)
Năm "tại sao": mật khẩu dùng chung → vì sao? → không có công cụ quản lý mật khẩu → vì sao? → không ai phụ trách bảo mật (Govern) → mọi thứ còn lại (mở truy cập từ xa, sao lưu cùng mạng, chưa thử khôi phục) đều từ đó.

#### Bước 3 - Sổ rủi ro trước và sau khi đầu tư

| Rủi ro | SLE trước | ARO trước | ALE trước | SLE sau | ARO sau | ALE sau |
|--------|----------|----------|----------|---------|---------|---------|
| R1 Mã độc tống tiền | 900 | 0,20 | 180 | 315 | 0,07 | 22,05 |
| R2 Lừa đảo đổi tài khoản thanh toán | 600 | 0,15 | 90 | 600 | 0,045 | 27,0 |
| R3 Chiếm fanpage/quảng cáo | 250 | 0,30 | 75 | 175 | 0,045 | 7,9 |
| R4 Lộ dữ liệu khách | 500 | 0,10 | 50 | 400 | 0,05 | 20,0 |
| R5 Mất laptop/điện thoại | 40 | 0,50 | 20 | 14 | 0,50 | 7,0 |
| **Tổng** | | | **415** | | | **≈ 83,9** |

(Đơn vị triệu đồng. SLE của R1 đặt 900, cao hơn 657 thực tế, để tính cả kịch bản ngừng lâu hơn. MFA/quy trình chủ yếu giảm **ARO**; sao lưu và EDR giảm thêm **SLE**.)

Lợi ích kỳ vọng = 415 - 83,9 ≈ **331,1 triệu/năm**.

#### Bước 4 - Chi phí gói kiểm soát

| Hạng mục | Cách tính | Một lần | Hằng năm |
|----------|-----------|---------|---------|
| Quản lý mật khẩu | 35 người x 4 USD x 12 tháng x 26.000 đ (tỷ giá giả định) | | 43,7 |
| Khóa bảo mật cho 10 quản trị | 10 x 2 khóa x 29 USD x 26.000 | 15,1 | |
| EDR | 35 máy x 1,2 triệu (giả định) | | 42,0 |
| Sao lưu cô lập/bất biến | Giả định | | 36,0 |
| Đào tạo và diễn tập | Giả định | | 15,0 |
| Đơn vị giám sát thuê ngoài | 4 triệu x 12 | | 48,0 |
| Thiết lập (MFA, đóng truy cập từ xa, phân quyền) | Giả định | 60,0 | |
| **Tổng** | | **75,1** | **184,7** |

#### Bước 5 - Hiệu quả tài chính

- ROSI năm đầu = (331,1 - (184,7 + 75,1)) / (184,7 + 75,1) ≈ **27%**.
- ROSI ở trạng thái ổn định = (331,1 - 184,7) / 184,7 ≈ **79%**.
- Payback phần đầu tư một lần = 75,1 / ((331,1 - 184,7)/12) ≈ **6,2 tháng**.
- NPV 3 năm (chiết khấu 14%) = -75,1 + tổng của 146,4/1,14^t ≈ **+264,8 triệu**.
- So mốc Gordon-Loeb: 415/e ≈ 152,7 triệu; gói 184,7 triệu/năm **cao hơn mốc**, nên cần cân nhắc cắt đơn vị giám sát hoặc thương lượng, trừ khi có nghĩa vụ hợp đồng/pháp lý.

#### Bước 6 - Phân tích độ nhạy (phần quan trọng nhất)

| Lợi ích thực tế so với ước tính | Lợi ích/năm | NPV 3 năm (triệu) |
|--------------------------------|-------------|-------------------|
| 50% | 165,5 | **-119,6** |
| 75% | 248,3 | +72,6 |
| 100% | 331,1 | +264,8 |
| 150% | 496,6 | +649,1 |

Gói chỉ hòa vốn khi lợi ích thực đạt khoảng **66%** ước tính (217 triệu/năm). Vì ARO là số đoán, lãnh đạo phải thấy bảng này, không chỉ con số +264,8.

#### Bước 7 - Đọc rủi ro đuôi (mô phỏng 200.000 năm, mã ở 5.3)

| Chỉ tiêu (triệu đồng) | Trước | Sau |
|-----------------------|-------|-----|
| Trung bình | 413 | 83 |
| Trung vị | 119 | 2 |
| P95 | 1.741 | 494 |
| P99 | 3.253 | 1.171 |
| Xác suất thiệt hại > 1 tỷ/năm | 12,9% | 1,4% |

Với công ty dự phòng tiền mặt khoảng 1 tỷ, con số **12,9% mỗi năm** vượt 1 tỷ là lý do mạnh hơn ALE để đầu tư.

#### Bài học / hành động
1. Tuần 1: tắt truy cập từ xa mở ra Internet, bật MFA, đổi mật khẩu chung.
2. Tuần 2-4: trình quản lý mật khẩu, sao lưu cô lập, **thử khôi phục**.
3. Tháng 2: quy trình xác minh thanh toán, playbook, diễn tập trên bàn (tabletop).
4. Mỗi quý: rà quyền, xem sổ rủi ro, cập nhật ARO theo sự cố thực.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 30-90-180 ngày

| Giai đoạn | Việc làm | Chi phí điển hình | Chỉ số hoàn thành |
|-----------|---------|-------------------|-------------------|
| **0-30 ngày: chặn thất bại dễ nhất** | MFA cho email, ngân hàng, quảng cáo, mạng xã hội, quản trị; bật tự cập nhật; bỏ tài khoản chung; quy tắc xác minh chuyển tiền; thu quyền người đã nghỉ | Gần như 0 đồng, tốn thời gian | 100% tài khoản quan trọng có MFA |
| **31-90 ngày: nền tảng** | Quản lý mật khẩu; sao lưu 3-2-1-1-0 và thử khôi phục; mã hóa laptop; phần mềm bảo vệ đầu cuối; kiểm kê tài sản | Vài triệu đến vài chục triệu/năm | Khôi phục thử đạt RTO |
| **91-180 ngày: trưởng thành** | Playbook và diễn tập; rà nhà cung cấp; chính sách ngắn; đánh giá dữ liệu cá nhân; cân nhắc bảo hiểm, đơn vị giám sát | Tùy quy mô | Diễn tập mỗi 6 tháng |

### 4.2. Theo quy mô

| Quy mô | Ưu tiên | Không nên làm sớm |
|--------|---------|-------------------|
| **1-10 người** (quán, shop) | MFA, mật khẩu riêng, sao lưu đám mây + bản offline, quy tắc tiền | Mua SIEM/SOC |
| **10-50 người** | Thêm quản lý thiết bị, EDR, người phụ trách kiêm nhiệm, playbook | Tự xây hệ thống giám sát phức tạp |
| **50-250 người** | CSF/CIS IG1 có đo lường, đơn vị MSSP, tách mạng, đánh giá định kỳ | Chạy theo chứng chỉ khi chưa làm nền tảng |

Công cụ kế toán, POS, HRM phổ biến tại Việt Nam và cách chọn: xem [cong-cu-quan-tri-doanh-nghiep-sme](../cong-cu-quan-tri-doanh-nghiep-sme.md); khi chọn, hỏi 5 câu ở mục 2.6.

### 4.3. Văn hóa và thay đổi: vì sao nhân viên "không tuân thủ"?

Người ta lách quy định khi quy định gây phiền mà không hiểu lý do. Áp dụng quản trị thay đổi (xem [07-change-management](../5-organizational-behavior/07-change-management.md)):

- **Làm việc đúng thành việc dễ**: đăng nhập một lần, trình quản lý mật khẩu tự điền.
- **Văn hóa không đổ lỗi**: người lỡ bấm link phải dám báo ngay; phạt người báo thì lần sau họ giấu.
- **Lãnh đạo làm trước**: chủ DN bật MFA và không yêu cầu "chuyển gấp, đừng hỏi".
- Đo **tỷ lệ báo cáo** và thời gian báo cáo, không chỉ tỷ lệ bấm link.

### 4.4. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách sửa |
|---------|---------|----------|
| "DN mình nhỏ, không ai nhắm tới" | Rất nhiều tấn công được tự động hóa, không chọn lọc quy mô | Làm bộ tối thiểu |
| Mua công cụ trước, không ai vận hành | Cảnh báo không ai đọc | Chỉ định người trước, mua sau |
| Sao lưu nhưng chưa khôi phục thử | Phát hiện hỏng lúc khủng hoảng | Diễn tập định kỳ |
| Tài khoản dùng chung | Không truy được ai, khó thu hồi | Tài khoản cá nhân |
| Giữ dữ liệu khách "cho chắc" | Tăng thiệt hại khi lộ, tăng nghĩa vụ pháp lý | Thu tối thiểu, xóa đúng hạn |
| Phụ thuộc đào tạo để chống phishing | Bằng chứng cho thấy hiệu quả hạn chế | Kiểm soát kỹ thuật + quy trình |

---

## V. Tools & Templates

### 5.1. Công cụ (giá tham khảo tháng 12/2026, có thể thay đổi)

| Nhóm | Lựa chọn | Giá tham khảo | Ghi chú |
|------|----------|---------------|---------|
| Quản lý mật khẩu | Bitwarden Teams | 4 USD/người/tháng (trả năm); Enterprise 6 USD | [bitwarden.com/pricing/business](https://bitwarden.com/pricing/business/) |
| Khóa bảo mật vật lý | Yubico Security Key NFC (FIDO) | khoảng 29 USD/khóa | Mỗi người quan trọng nên có 2 khóa (1 dự phòng) |
| Passkey/MFA ứng dụng | Có sẵn trong Google, Microsoft, ngân hàng | 0 đồng | Ưu tiên passkey hơn SMS |
| Bộ văn phòng kèm bảo mật | Microsoft 365 Business Premium (gồm quản lý thiết bị và bảo vệ đầu cuối) | khoảng 22 USD/người/tháng trả năm | Giá gốc không đổi trong đợt tăng 07/2026; kiểm tra bảng giá Việt Nam |
| Phần mềm đầu cuối (EDR) | Nhiều hãng, có nhà cung cấp Việt Nam | Theo báo giá | Chọn loại có quản lý tập trung |
| Khung/tự đánh giá | NIST CSF 2.0 ([nist.gov/cyberframework](https://www.nist.gov/cyberframework)), CIS Controls IG1 | Miễn phí | CSF 2.0 có tài liệu cho DN nhỏ |

### 5.2. Mẫu sổ rủi ro (Google Sheets)

| Cột | Nội dung | Công thức ví dụ |
|-----|----------|----------------|
| A | Mã rủi ro | |
| B | Mô tả (mối đe dọa + lỗ hổng + tài sản) | |
| C | SLE (triệu) | tổng các cấu phần |
| D | ARO | |
| E | ALE hiện tại | `=C2*D2` |
| F-G | SLE, ARO sau kiểm soát | |
| H | ALE sau | `=F2*G2` |
| I | Chi phí kiểm soát/năm | |
| J | ROSI | `=(E2-H2-I2)/I2` |
| K-L | Người chịu trách nhiệm, hạn | |

Lưu ý: nếu một kiểm soát giảm nhiều rủi ro cùng lúc, đừng chia ROSI từng dòng rồi cộng; tính **gói** như ở case 3.5.

### 5.3. Mã Python mô phỏng rủi ro (đã chạy)

```python
import numpy as np

# Gia dinh minh hoa: (ton that trung binh 1 lan - trieu dong, so lan ky vong/nam)
truoc = [(900, .20), (600, .15), (250, .30), (500, .10), (40, .50)]
sau   = [(315, .07), (600, .045), (175, .045), (400, .05), (14, .50)]
SIGMA = 0.8          # do phan tan log-normal cua muc thiet hai
N = 200_000          # so "nam" mo phong

def mo_phong(kich_ban, seed=42):
    rng = np.random.default_rng(seed)
    tong = np.zeros(N)
    for sle, tan_suat in kich_ban:
        mu = np.log(sle) - SIGMA**2 / 2      # de trung binh 1 lan = sle
        so_lan = rng.poisson(tan_suat, N)
        nam = np.repeat(np.arange(N), so_lan)
        muc = rng.lognormal(mu, SIGMA, so_lan.sum())
        tong += np.bincount(nam, weights=muc, minlength=N)
    return tong

for ten, kb in (("Truoc", truoc), ("Sau", sau)):
    x = mo_phong(kb)
    print(f"{ten}: TB={x.mean():.0f}  trung vi={np.median(x):.0f}  "
          f"P90={np.percentile(x,90):.0f}  P95={np.percentile(x,95):.0f}  "
          f"P99={np.percentile(x,99):.0f}  P(>1 ty)={np.mean(x>1000):.1%}")
```

Kết quả đã chạy:

```
Truoc: TB=413  trung vi=119  P90=1188  P95=1741  P99=3253  P(>1 ty)=12.9%
Sau: TB=83  trung vi=2  P90=261  P95=494  P99=1171  P(>1 ty)=1.4%
```

Trung bình mô phỏng khớp ALE (415 và 83,9), chênh nhỏ do ngẫu nhiên. Mô hình giả định các rủi ro **độc lập**; thực tế chúng có thể xảy ra cùng nhau, khiến đuôi dày hơn.

### 5.4. Mẫu quy tắc xác minh thanh toán (dán cạnh bàn kế toán)

```
TRUOC KHI CHUYEN TIEN MOI / DOI SO TAI KHOAN:
1. Khong dung so dien thoai, link trong email/tin nhan yeu cau.
2. Goi lai nguoi nhan bang so DA LUU TU TRUOC (hop dong, danh ba cong ty).
3. Khoan >= nguong ____ trieu: 2 nguoi duyet, 2 thiet bi khac nhau.
4. "Gap", "bi mat", "sep dang hop" -> CANG PHAI XAC MINH.
5. Nghi ngo: dung lai. Khong ai bi phat vi dung lai.
6. Lo chuyen roi: goi ngay ngan hang + cong an, ghi lai gio.
```

### 5.5. Mẫu kế hoạch ứng cứu một trang

| Mục | Điền |
|-----|------|
| Người chỉ huy sự cố và người thay | |
| Số điện thoại: IT/đơn vị ứng cứu, ngân hàng, bảo hiểm, pháp lý | |
| Kênh liên lạc dự phòng (ngoài email công ty) | |
| Nơi để bản sao lưu cô lập và ai có quyền | |
| Thứ tự khôi phục: (1) ... (2) ... (3) ... | |
| Ai đánh giá nghĩa vụ thông báo (đồng hồ 72 giờ) | |
| Người phát ngôn và mẫu tin nhắn khách hàng | |
| Nhật ký sự cố (giờ, việc, người) | |

In ra giấy: khi hệ thống bị khóa thì tệp trên máy không mở được.

### 5.6. Checklist offboarding (trong ngày nhân viên nghỉ)

Khóa email và đăng nhập một lần; thu hồi quyền quảng cáo, fanpage, sàn, ngân hàng, kế toán, CRM; đổi mật khẩu kho chung; thu thiết bị, khóa bảo mật; chuyển quyền sở hữu tệp và tên miền; ghi biên bản.

---

## VI. Bài tập thực hành

### Bài 1: ALE và trần Gordon-Loeb
Rủi ro lộ dữ liệu: thiệt hại 1.200 triệu mỗi lần, 10 năm một lần. Tính ALE và mốc chi tiêu Gordon-Loeb.

**Đáp án**: ARO = 0,1; ALE = 1.200 x 0,1 = **120 triệu/năm**; mốc ≈ 120/e = **44,1 triệu**. Chi phí tuân thủ bắt buộc theo luật vẫn phải chi dù vượt mốc.

### Bài 2: ROSI
Với ALE 120 triệu ở Bài 1, một gói giá 50 triệu/năm giảm 70% khả năng xảy ra. Tính ROSI. Nếu chỉ giảm 40% thì sao?

**Đáp án**: lợi ích = 120 x 70% = 84; ROSI = (84 - 50)/50 = **68%**. Giảm 40%: lợi ích 48, ROSI = **-4%** (không tự trả vốn theo ALE; xét thêm đuôi rủi ro và nghĩa vụ pháp lý).

### Bài 3: Chi phí ngừng hoạt động
Shop doanh thu online 18 tỷ/năm, biên gộp 40%, ngừng hoàn toàn 4 ngày (không tính mua bù); nhân công nhàn rỗi 3 triệu/ngày; ứng cứu 70 triệu. Tính thiệt hại.

**Đáp án**: doanh thu/ngày = 18.000/365 = 49,3; lãi gộp/ngày = 19,7; 4 ngày = 78,9; nhàn rỗi = 12; tổng ≈ **160,9 triệu** (nếu lấy doanh thu thay lãi gộp sẽ thành 279,3 triệu, sai).

### Bài 4: RPO/RTO
Hệ thống sao lưu lúc 23:00 mỗi đêm. Sự cố lúc 17:00. (a) Mất tối đa bao nhiêu giờ dữ liệu trong ca này? (b) Yêu cầu RPO 4 giờ thì làm gì? (c) Dữ liệu 500 GB, tốc độ khôi phục 50 MB/s thì chép mất bao lâu?

**Đáp án**: (a) **18 giờ**. (b) Sao lưu tăng dần ít nhất 4 giờ một lần. (c) 500.000 MB / 50 = 10.000 giây ≈ **2,8 giờ**, chưa tính dựng máy, kiểm tra; RTO thực dài hơn đáng kể.

### Bài 5: Tình huống
Kế toán nhận email đúng chữ ký nhà cung cấp: "Ngân hàng cũ đang kiểm toán, chuyển 380 triệu vào tài khoản mới hôm nay". Email đến đúng luồng trao đổi cũ. Xử lý?

**Đáp án gợi ý**: coi đây là dấu hiệu đổi tài khoản thanh toán, kể cả khi đúng luồng (hộp thư đối tác có thể đã bị chiếm). Không trả lời bằng email đó; gọi số đã lưu; hai người duyệt; nếu xác nhận giả, báo đối tác, lưu email làm bằng chứng, kiểm tra hộp thư của mình; nếu đã chuyển, gọi ngân hàng ngay.

### Bài 6: Đọc phân phối rủi ro
Theo bảng 3.5, vì sao trung vị "sau" chỉ 2 triệu mà trung bình 83 triệu? Lãnh đạo nên quan tâm số nào khi chọn mức dự phòng tiền mặt?

**Đáp án**: đa số năm gần như không có sự cố (trung vị thấp), một số ít năm thiệt hại lớn kéo trung bình lên (phân phối lệch phải). Dự phòng tiền nên theo **P95/P99** cộng khả năng vay/bảo hiểm, không theo trung bình.

---

## PHỤ LỤC: CHECKLIST AN NINH MẠNG TỔNG HỢP

### Quản trị (Govern, Identify)
□ Có một người chịu trách nhiệm an ninh mạng và người thay thế
□ Lãnh đạo xem sổ rủi ro mỗi quý, có ngân sách năm
□ Có danh sách thiết bị, tài khoản quản trị, dữ liệu quan trọng, nhà cung cấp
□ Rủi ro được quy ra tiền (SLE, ARO) và có phân tích độ nhạy

### Bảo vệ (Protect)
□ MFA/passkey cho email, ngân hàng, quảng cáo, mạng xã hội, truy cập từ xa, quản trị
□ Trình quản lý mật khẩu, không tài khoản dùng chung
□ Cập nhật tự động; không mở quản trị từ xa ra Internet
□ Laptop/điện thoại mã hóa, khóa màn hình, xóa từ xa
□ Phân quyền tối thiểu, rà hằng quý; offboarding trong ngày
□ Wi-Fi khách và thiết bị IoT tách mạng

### Phát hiện, ứng phó, khôi phục (Detect, Respond, Recover)
□ Bật cảnh báo đăng nhập lạ và giao dịch bất thường
□ Sao lưu 3-2-1-1-0, có bản cô lập
□ Đã **khôi phục thử** trong 6 tháng qua, đạt RPO/RTO
□ Playbook một trang đã in, danh bạ khẩn cập nhật
□ Diễn tập trên bàn ít nhất mỗi 6 tháng

### Con người và tiền
□ Quy tắc xác minh thanh toán qua kênh thứ hai
□ Văn hóa báo cáo không đổ lỗi

### Pháp lý và chuyển giao rủi ro (cần đối chiếu văn bản hiện hành)
□ Biết nghĩa vụ theo Luật An ninh mạng 116/2025 và Luật BVDLCN 91/2025 (đồng hồ 72 giờ)
□ Hợp đồng nhà cung cấp có điều khoản báo sự cố, sao lưu, xóa dữ liệu
□ Đã đọc điều khoản loại trừ nếu mua bảo hiểm

### Bảng công thức và khung tổng hợp

| Nội dung | Công thức/khung |
|----------|----------------|
| Thiệt hại kỳ vọng năm | $\text{ALE} = \text{SLE} \times \text{ARO}$ |
| Hiệu quả đầu tư bảo mật | $\text{ROSI} = \dfrac{\Delta\text{ALE} - C}{C}$ |
| Mốc Gordon-Loeb | $z^* \le \dfrac{1}{e}\,v L \approx 0{,}37\,vL$ ($v$: xác suất bị vi phạm, $L$: thiệt hại; $vL$ là thiệt hại kỳ vọng) |
| NPV gói kiểm soát | $\text{NPV} = -I_0 + \sum_{t=1}^{n}\dfrac{B_t - C_t}{(1+r)^t}$ |
| CIA | Bí mật - Toàn vẹn - Sẵn sàng |
| CSF 2.0 | Govern, Identify, Protect, Detect, Respond, Recover |
| Sao lưu | 3-2-1-1-0 |
| Ứng cứu | Phát hiện → Phân loại → Ngăn chặn → Loại bỏ → Khôi phục → Rút kinh nghiệm |

### Đọc tiếp trong bộ tài liệu
- [01-digital-transformation-strategy](01-digital-transformation-strategy.md) - đưa bảo mật vào lộ trình chuyển đổi số
- [02-cloud-computing](02-cloud-computing.md) - chia sẻ trách nhiệm trên đám mây
- [04-ecommerce-and-platform-business](04-ecommerce-and-platform-business.md) - rủi ro kênh sàn
- [07-data-privacy](../9-business-law-and-ethics/07-data-privacy.md) - nghĩa vụ dữ liệu cá nhân
- [06-project-management](../6-operations-management/06-project-management.md) - triển khai lộ trình 30-90-180

---

*Tài liệu tham khảo: NIST (2024), Cybersecurity Framework 2.0 (NIST CSWP 29); NIST SP 800-61 Rev. 3 (2025); NIST SP 800-63B-4 (2025); NIST SP 800-207 (2020); CIS Controls v8.1, IG1 ([cisecurity.org](https://www.cisecurity.org/controls/implementation-groups/ig1)); Gordon, L. & Loeb, M. (2002), "The Economics of Information Security Investment", ACM TISSEC 5(4); Reason, J. (1990), Human Error; Meyer, L. và cộng sự (2023), "How effective is multifactor authentication at deterring cyberattacks?" (Microsoft); Ho, G. và cộng sự (2025), "Understanding the Efficacy of Phishing Training in Practice", IEEE S&P ([bản PDF](https://sysnet.ucsd.edu/~voelker/pubs/phishtrain-oakland25.pdf)); Lain, D., Kostiainen, K. & Čapkun, S. (2022), "Phishing in Organizations", IEEE S&P; Verizon, [2026 DBIR](https://www.verizon.com/business/resources/reports/dbir/); IBM, [Cost of a Data Breach 2026](https://www.ibm.com/reports/data-breach); NCA, [Báo cáo an ninh mạng 2025](https://www.nca.org.vn/news/detail/bao-cao-tong-ket-an-ninh-mang-nam-2025-khu-vuc-to-chuc-doanh-nghiep--1769392766125) (số liệu đọc qua báo chí); Luật An ninh mạng 116/2025/QH15, Nghị định 330/2026/NĐ-CP, Nghị định 333/2026/NĐ-CP, Luật 91/2025/QH15, Nghị định 356/2025/NĐ-CP (đọc qua nguồn tóm tắt, cần đối chiếu toàn văn); nguồn từng case ghi tại mục III. Tra cứu tháng 12/2026.*
