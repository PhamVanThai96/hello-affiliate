# 07. Bảo mật Dữ liệu Cá nhân (Data Privacy)

> **Mục tiêu**: Hiểu vì sao dữ liệu cá nhân của khách hàng, nhân viên trở thành "tài sản có nghĩa vụ đi kèm"; nắm đúng khung pháp luật Việt Nam đang hiệu lực từ 01/01/2026 (Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 và Nghị định 356/2025/NĐ-CP, thay Nghị định 13/2023/NĐ-CP) trong tương quan với GDPR (EU), PDPA Singapore, PDPA Thái Lan; và dựng được chương trình tuân thủ đủ nhẹ cho SME, đủ chặt cho thương mại điện tử và ứng dụng AI.

> **CẢNH BÁO PHÁP LÝ**
> - Đây là tài liệu học tập, **không phải tư vấn pháp lý**. Mọi mẫu biểu, bảng kiểm, tình huống chỉ để tham khảo; trước khi áp dụng vào vụ việc thật phải đối chiếu văn bản hiện hành và nhờ luật sư rà soát.
> - Pháp luật dữ liệu Việt Nam thay đổi rất nhanh trong 2024-2026. **Nghị định 13/2023/NĐ-CP đã bị thay thế** bởi Nghị định 356/2025/NĐ-CP kể từ 01/01/2026; chỗ nào tài liệu, bài viết, mẫu biểu cũ còn dẫn "Nghị định 13" thì phải coi là đã lạc hậu (trừ phần chuyển tiếp nêu ở mục 2.12).
> - Ngày tra cứu: 21/12/2026. Nguồn đã đọc: các bản tóm tắt/phân tích của EY Vietnam, PwC Vietnam, Allen & Gledhill, Tilleke & Gibbins, Luatvietnam.vn, thuvienphapluat.vn, hatinh.gov.vn, VCCI, Bộ Tư pháp (moj.gov.vn). **Chưa đọc được toàn văn gốc** của Luật 91/2025, Nghị định 356/2025 và Nghị định 330/2026 (cổng thuvienphapluat.vn chặn truy cập tự động). Vì vậy: (1) số điều chỉ nêu khi có ít nhất một nguồn ghi rõ và đều gắn "theo nguồn thứ cấp, cần đối chiếu"; (2) mức phạt lấy từ bản tóm tắt của hãng luật, **phải đối chiếu Nghị định 330/2026/NĐ-CP** trước khi dùng cho vụ việc thật.
> - Vụ việc thật chỉ dùng thông tin công khai; số liệu đánh dấu "giả định minh họa" là do tác giả tự đặt. Kiến thức về GDPR, PDPA Singapore, PDPA Thái Lan ở mức nguyên tắc từ hiểu biết nền chung, **chưa tra lại trong phiên này**, cần đối chiếu EUR-Lex, PDPC Singapore, PDPC Thái Lan.
> - Liên kết chéo: dữ liệu và quản trị nhân sự (tuyển dụng, kỷ luật, giám sát) xem `7-human-resource-management/05-labor-relations.md` và `9-business-law-and-ethics/04-employment-law.md`; hợp đồng xử lý dữ liệu xem `9-business-law-and-ethics/01-contract-law.md`; quảng cáo, thương hiệu xem `2-marketing/04-brand-management.md` và `2-marketing/05-digital-marketing-growth-hacking.md`; hành vi lợi dụng dữ liệu để loại đối thủ xem `9-business-law-and-ethics/05-competition-law.md`; giá trị kinh tế của dữ liệu xem `8-ECONOMICS/03-market-structures.md`.

---

## I. Khái niệm & Lý thuyết

### 1.1. Tại sao phải có luật bảo vệ dữ liệu cá nhân?

**Vấn đề kinh doanh nó giải quyết.** Mỗi lần khách đặt hàng online, bạn nhận được họ tên, số điện thoại, địa chỉ, lịch sử mua. Mỗi nhân viên mới là hồ sơ có căn cước, tài khoản ngân hàng, lương, đôi khi cả bệnh sử. Những thứ này có giá trị thương mại (chạy quảng cáo, chăm sóc khách), nhưng đồng thời là thứ **người ta không thể "đổi" khi bị lộ**: bạn đổi được mật khẩu, không đổi được ngày sinh, vân tay hay căn cước. Lộ một lần là lộ vĩnh viễn, và nạn nhân chịu hậu quả (lừa đảo, giả danh, quấy rối) trong khi doanh nghiệp (DN) chịu ít hậu quả hơn. Kinh tế học gọi đây là **ngoại tác tiêu cực (negative externality)**: người gây ra rủi ro không tự gánh toàn bộ chi phí. Luật bảo vệ dữ liệu cá nhân ép chi phí đó quay về DN: phải xin phép trước khi dùng, phải bảo vệ trong khi giữ, phải báo khi mất, và bị phạt nặng nếu bỏ qua.

**Hệ quả với chủ SME.** Dữ liệu khách hàng là tài sản (danh sách khách quen, lịch sử mua), nhưng cũng là **nợ tiềm tàng**: càng giữ nhiều, càng lâu, càng không kiểm soát, rủi ro càng lớn. Nguyên tắc quản trị: **chỉ thu thập cái cần, giữ vừa đủ lâu, bảo vệ tương xứng giá trị.**

**Nguồn gốc lịch sử (tóm tắt):**

| Mốc | Sự kiện | Ý nghĩa |
|---|---|---|
| 1970 | Bang Hessen (Đức) ban hành luật bảo vệ dữ liệu đầu tiên trên thế giới | Phản ứng với máy tính lưu hồ sơ công dân |
| 1980 | Hướng dẫn của OECD về bảo vệ quyền riêng tư | Đặt ra các nguyên tắc cốt lõi (hạn chế thu thập, mục đích rõ ràng, an toàn) |
| 1995 | Chỉ thị 95/46/EC của EU | Tiền thân của GDPR |
| 25/05/2018 | GDPR có hiệu lực (Quy định (EU) 2016/679) | Chuẩn mực toàn cầu: phạt tới 4% doanh thu toàn cầu, áp dụng ngoài lãnh thổ |
| 2012, 2019 | PDPA Singapore (2012, sửa 2020); PDPA Thái Lan (2019, hiệu lực đầy đủ 01/06/2022) | Khu vực ASEAN theo mô hình giống GDPR ở mức độ khác nhau |
| 01/07/2023 | Nghị định 13/2023/NĐ-CP (VN) | Văn bản đầu tiên quy định toàn diện về dữ liệu cá nhân (cấp nghị định) |
| 26/06/2025 | Quốc hội thông qua Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 | Nâng lên cấp luật |
| 01/01/2026 | Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP có hiệu lực; Nghị định 13/2023 hết hiệu lực | Khung hiện hành |
| 19/08/2026 | Nghị định 330/2026/NĐ-CP về xử phạt an ninh mạng và dữ liệu cá nhân có hiệu lực | Có mức phạt chi tiết, bắt đầu "răn đe thật" |

### 1.2. Bốn nguyên tắc nền tảng (xương sống mọi luật)

Dù GDPR, PDPA hay luật Việt Nam, đều xoay quanh các nguyên tắc sau (diễn đạt theo nguyên tắc chung, cách đặt tên có khác nhau):

| Nguyên tắc | Câu hỏi tự kiểm tra | Hệ quả vận hành |
|---|---|---|
| **Hợp pháp, minh bạch (Lawfulness, Transparency)** | Tôi có căn cứ xử lý hợp lệ không? Chủ thể biết tôi làm gì không? | Chính sách quyền riêng tư, thông báo rõ ràng, có căn cứ/đồng ý |
| **Giới hạn mục đích (Purpose limitation)** | Tôi dùng dữ liệu đúng mục đích đã nói không? | Không lấy số điện thoại giao hàng để bán danh sách cho bên thứ ba |
| **Tối thiểu hóa dữ liệu (Data minimisation)** | Có thực sự cần trường thông tin này không? | Bớt ô "ngày sinh, CCCD" nếu không cần |
| **Giới hạn lưu trữ & an toàn (Storage limitation, Security)** | Giữ bao lâu? Bảo vệ thế nào? | Lịch xóa dữ liệu, mã hóa, phân quyền, sao lưu |

Điểm cộng thêm của luật Việt Nam: **chính xác của dữ liệu** và **trách nhiệm giải trình** (người xử lý phải chứng minh được mình đã tuân thủ). Nghị định 330/2026 có mức phạt riêng cho hành vi xử lý quá mục đích, dữ liệu không chính xác hoặc lưu giữ quá mức (theo Allen & Gledhill: 20-40 triệu đồng, cần đối chiếu).

### 1.3. Dữ liệu cá nhân: cơ bản và nhạy cảm

**Tại sao phải chia hai loại?** Vì tác hại khi lộ không như nhau. Lộ tên và số điện thoại gây phiền (tin nhắn rác); lộ hồ sơ bệnh án hay vị trí thời gian thực gây nguy hiểm tính mạng, danh dự. Luật chia hai tầng để **bảo vệ nặng đúng chỗ nặng**: dữ liệu nhạy cảm bị ràng buộc chặt hơn (đồng ý rõ ràng, biện pháp bảo mật cao hơn, thường kéo theo nghĩa vụ đánh giá tác động và chỉ định bộ phận bảo vệ dữ liệu).

**Dữ liệu cá nhân (Personal data)**: thông tin dưới dạng ký hiệu, chữ, số, hình ảnh, âm thanh... gắn với một người cụ thể hoặc giúp xác định một người (theo Luật 91/2025, bao gồm cả bản giấy lẫn điện tử).

**Nghị định 356/2025 thay đổi danh mục so với Nghị định 13/2023 (theo EY Vietnam và Luatvietnam, cần đối chiếu Điều 3, Điều 4 của Nghị định):**

| Nhóm | Nội dung điển hình (rút gọn) | Thay đổi đáng chú ý so với Nghị định 13/2023 |
|---|---|---|
| **Dữ liệu cơ bản** (Điều 3) | Họ tên, ngày sinh, giới tính, nơi sinh/nơi cư trú, quốc tịch, hình ảnh, số điện thoại, số định danh cá nhân, tình trạng hôn nhân, quan hệ gia đình (nay có cả vợ/chồng), tài khoản số... | Gộp các số giấy tờ định danh thành "số định danh cá nhân"; **đưa ra khỏi danh mục cơ bản**: dữ liệu hoạt động/lịch sử hoạt động trên không gian mạng, mã số thuế cá nhân, số sổ bảo hiểm xã hội, số thẻ bảo hiểm y tế (theo EY) |
| **Dữ liệu nhạy cảm** (Điều 4) | Quan điểm chính trị, tôn giáo; tình trạng sức khỏe; dân tộc, chủng tộc; đặc điểm di truyền, sinh trắc học; đời sống tình dục; dữ liệu vị trí; thông tin tài chính, ngân hàng; dữ liệu về tội phạm | **Mở rộng**: dữ liệu theo dõi hành vi, dữ liệu sử dụng dịch vụ viễn thông/mạng xã hội/truyền thông trực tuyến; thông tin sức khỏe hiểu rộng hơn; tên đăng nhập và mật khẩu tài khoản định danh điện tử; hình ảnh căn cước/CCCD; thông tin tài khoản và thẻ ngân hàng; lịch sử giao dịch tài chính, chứng khoán, bảo hiểm (theo EY, Luatvietnam) |

> **Điểm thực tế cho SME:** hình ảnh CCCD, thông tin thẻ/tài khoản ngân hàng, lịch sử giao dịch và dữ liệu hành vi (cookie quảng cáo, theo dõi hành vi) **đều thuộc nhóm nhạy cảm** theo bản tóm tắt này. Shop online chụp CCCD khách cọc đơn, quán cà phê lưu số tài khoản đối tác, app đọc hành vi duyệt web, đều bước vào vùng nghĩa vụ nặng hơn.

**Dữ liệu đã khử nhận dạng (De-identification)** và **ẩn danh hóa**: Luật 91/2025 có khái niệm khử nhận dạng; dữ liệu đã khử nhận dạng đúng chuẩn có thể được dùng cho thống kê, giao dịch trên sàn dữ liệu (Nghị định 356 yêu cầu khử nhận dạng trước khi giao dịch qua sàn dữ liệu, theo Luatvietnam). Nhưng nếu còn **khả năng tái xác định** thì vẫn bị coi là dữ liệu cá nhân (nguyên tắc chung; GDPR cũng vậy).

### 1.4. Các bên trong quan hệ dữ liệu

```
 CHỦ THỂ DỮ LIỆU  (người có dữ liệu: khách hàng, nhân viên, ứng viên)
        |  đồng ý / có quyền
        v
 BÊN KIỂM SOÁT DỮ LIỆU  (Controller): quyết định MỤC ĐÍCH và PHƯƠNG TIỆN xử lý
        |  hợp đồng xử lý dữ liệu (có điều khoản bắt buộc)
        v
 BÊN XỬ LÝ DỮ LIỆU  (Processor): xử lý THAY MẶT bên kiểm soát
   (cloud, phần mềm kế toán/CRM, agency chạy quảng cáo, công ty gửi SMS)
        |
        v
 BÊN THỨ BA  (Third party): được nhận dữ liệu nhưng không phải controller/processor ban đầu

 Một chủ thể vừa quyết định mục đích vừa xử lý = "Bên kiểm soát và xử lý dữ liệu" (Controller-Processor)
```

**Ví dụ.** Quán cà phê dùng phần mềm POS và CRM của một nhà cung cấp, thu số điện thoại khách tích điểm. **Quán là bên kiểm soát** (quyết định thu số điện thoại để làm gì); **nhà cung cấp phần mềm là bên xử lý**. Nếu nhà cung cấp tự dùng danh sách đó để bán quảng cáo cho mình, họ bước ra khỏi vai trò xử lý và trở thành bên kiểm soát riêng, phải tự có căn cứ pháp lý. Tại sao phân biệt? Vì **trách nhiệm trước chủ thể thuộc về bên kiểm soát**, còn nghĩa vụ bảo mật, thông báo vi phạm cho bên kiểm soát thuộc về bên xử lý (Nghị định 330 có mức phạt riêng khi bên xử lý chậm thông báo cho bên kiểm soát, theo Allen & Gledhill).

### 1.5. Bản đồ văn bản pháp luật Việt Nam (tra 21/12/2026)

| Văn bản | Số hiệu | Hiệu lực | Vai trò | Tình trạng |
|---|---|---|---|---|
| Luật Bảo vệ dữ liệu cá nhân | 91/2025/QH15 (thông qua 26/06/2025) | 01/01/2026 | Luật nền về dữ liệu cá nhân (5 chương, 39 điều theo nguồn thứ cấp) | Hiệu lực |
| Nghị định hướng dẫn Luật | 356/2025/NĐ-CP (31/12/2025) | 01/01/2026 | Chi tiết hóa: danh mục dữ liệu, đồng ý, quyền, DPO, đánh giá tác động, chuyển dữ liệu, ưu đãi DN nhỏ | Hiệu lực |
| Nghị định về dữ liệu cá nhân | 13/2023/NĐ-CP | 01/07/2023 | Văn bản cũ | **Đã bị thay thế** từ 01/01/2026 (theo PwC, EY, VCCI; phần chuyển tiếp ở 2.12) |
| Nghị định xử phạt | 330/2026/NĐ-CP (19/08/2026) | 19/08/2026 | Xử phạt vi phạm hành chính về an ninh mạng và dữ liệu cá nhân | Hiệu lực. Lưu ý: một trang thuvienphapluat.vn niêm yết Nghị định **363/2026/NĐ-CP** về xử phạt trong lĩnh vực dữ liệu (hiệu lực 11/11/2026): nhiều khả năng là văn bản riêng về Luật Dữ liệu, chưa kiểm chứng, cần đối chiếu |
| Luật Dữ liệu | 60/2024/QH15 (30/11/2024) | 01/07/2025 | Quản trị dữ liệu nói chung; dữ liệu cốt lõi, dữ liệu quan trọng | Hiệu lực; Nghị định hướng dẫn 165/2025/NĐ-CP (30/06/2025) |
| Luật An ninh mạng | 116/2025/QH15 (10/12/2025) | 01/07/2026 | An ninh mạng, "an ninh dữ liệu" | Hiệu lực; **thay Luật An ninh mạng 24/2018/QH14** (Điều 44) |
| Luật Giao dịch điện tử | 20/2023/QH15 | 01/07/2024 | Chứng từ, hợp đồng điện tử, dữ liệu trong giao dịch điện tử | Hiệu lực |
| Luật Bảo vệ quyền lợi người tiêu dùng | 19/2023/QH15 (20/06/2023) | 01/07/2024 | Có mục bảo vệ thông tin người tiêu dùng (nguồn cho thấy các điều 16-20: quy tắc, thông báo khi thu thập, sử dụng, an toàn, quyền kiểm tra/chỉnh sửa/hủy) | Hiệu lực; có văn bản hợp nhất sau khi được sửa bởi Luật 116/2025/QH15, cần đối chiếu |
| Luật Thương mại điện tử | 122/2025/QH15 (10/12/2025) | 01/07/2026 | Quy tắc cho sàn, người bán, livestream (định danh người bán) | Hiệu lực |
| Nghị định chống tin nhắn rác, thư rác, cuộc gọi rác | 91/2020/NĐ-CP | 01/10/2020 | Quy tắc quảng cáo bằng SMS, email, cuộc gọi | Được ghi nhận còn hiệu lực; **có dự thảo thay thế của Bộ Công an (nguồn tháng 09/2026)**, chưa xác định đã ban hành hay chưa, cần đối chiếu |

> **Cách đọc sơ đồ:** Luật 91/2025 là "luật mẹ" cho dữ liệu cá nhân; Luật Dữ liệu và Luật An ninh mạng quản trị lớp dữ liệu và an ninh rộng hơn; Luật BVQLNTD và Luật TMĐT áp ở khâu bán hàng. Khi một hoạt động chạm nhiều luật (vd sàn TMĐT xử lý dữ liệu khách), phải xem **từng luật áp ở góc nào**, không chọn một.

### 1.6. Quan hệ giữa Luật BVDLCN, Luật Dữ liệu và Luật An ninh mạng

| Câu hỏi | Luật dữ liệu cá nhân | Luật Dữ liệu 2024 | Luật An ninh mạng 2025 |
|---|---|---|---|
| Đối tượng | Dữ liệu gắn với **con người** | **Mọi** dữ liệu số (cả không cá nhân) | **An toàn** hệ thống thông tin, nội dung, an ninh dữ liệu |
| Mối quan tâm chính | Quyền riêng tư của cá nhân | Hạ tầng dữ liệu quốc gia, dữ liệu cốt lõi/quan trọng, luân chuyển | Chủ quyền số, tấn công mạng, nội dung độc hại |
| Chuyển ra nước ngoài | Phải đánh giá tác động chuyển dữ liệu (CTIA) | Hạn chế với dữ liệu cốt lõi, quan trọng | Có thể kèm yêu cầu về lưu trữ (cần đối chiếu) |
| Quan hệ | Nếu dữ liệu cốt lõi/quan trọng chứa dữ liệu cá nhân, Nghị định 356 cho phép dùng hồ sơ đánh giá theo luật dữ liệu cá nhân thay cho đánh giá rủi ro theo Luật Dữ liệu (theo EY) | | |

Nguyên tắc nhớ: **cùng một cái database khách hàng có thể chịu cả ba luật** (dữ liệu cá nhân, dữ liệu số, an ninh mạng); SME nên bắt đầu từ Luật 91/2025 vì đó là luật có nghĩa vụ trực tiếp và mức phạt cao nhất cho DN nhỏ.

---

## II. Chi tiết từng thành phần

### 2.1. Phạm vi áp dụng và nguyên tắc "ngoài lãnh thổ"

- Áp dụng cho cơ quan, tổ chức, cá nhân Việt Nam; và cho **tổ chức nước ngoài xử lý dữ liệu của công dân Việt Nam** (và một số nhóm người gốc Việt có giấy tờ Việt Nam, theo EY). Nghị định 330/2026 cũng áp cho DN nước ngoài cung cấp dịch vụ viễn thông, Internet, nội dung số, an ninh mạng xuyên biên giới có xử lý dữ liệu của người Việt (theo Tilleke).
- **Tại sao quan trọng với SME?** Bạn bán hàng qua nền tảng nước ngoài (Shopify, Meta, Google), thuê freelancer nước ngoài, lưu trữ trên cloud nước ngoài: ngay lúc đó đã có chuyển dữ liệu ra nước ngoài (xem 2.8). Và nếu bạn bán cho khách nước ngoài (EU, Singapore), có thể phát sinh nghĩa vụ ở nước họ (xem 2.10).

### 2.2. Cơ sở xử lý và sự đồng ý

#### 2.2.1. Tại sao "đồng ý" là trung tâm của luật Việt Nam?

Luật dữ liệu châu Âu có sáu căn cứ pháp lý ngang nhau cho xử lý (đồng ý, hợp đồng, nghĩa vụ pháp lý, lợi ích sống còn, nhiệm vụ công, **lợi ích chính đáng**). Luật Việt Nam theo hướng **lấy đồng ý làm quy tắc**, các căn cứ khác là ngoại lệ có giới hạn. Lý do chính sách: bảo vệ người dân trước tình trạng thu thập dữ liệu "mặc định" của DN. Nhược điểm: DN không thể nói "tôi có lợi ích chính đáng" để thay cho xin phép. Theo Tilleke, khái niệm "lợi ích chính đáng" của luật Việt Nam **hẹp hơn GDPR** (chủ yếu để ngăn chặn xâm phạm của bên thứ ba).

#### 2.2.2. Điều kiện để sự đồng ý hợp lệ

Theo các nguồn (Luật 91/2025, Nghị định 356/2025 Điều 6, EY, Luatvietnam; cần đối chiếu):

| Yêu cầu | Ý nghĩa thực tế |
|---|---|
| **Tự nguyện, rõ ràng, cụ thể** | Không "bó buộc" đồng ý bằng cách ép mua hàng; nêu rõ mục đích |
| **Biết trước (informed)** | Đã được thông báo loại dữ liệu, mục đích, bên nhận, thời gian, quyền của mình |
| **Có thể kiểm chứng** | Bên kiểm soát phải **lưu bằng chứng** (log, ảnh chụp màn hình, bản xác nhận); trong tranh chấp, **nghĩa vụ chứng minh thuộc về DN** (Điều 6 khoản 2, theo Luatvietnam) |
| **Không đặt mặc định** | Cấm ô tích sẵn (pre-ticked box), cấm cách trình bày mơ hồ làm lẫn "đồng ý" và "không đồng ý" (Điều 6 khoản 3, theo Luatvietnam) |
| **Tách theo từng mục đích** | Muốn dùng số điện thoại cho "giao hàng" và "quảng cáo" phải có hai lựa chọn riêng; Nghị định 330 phạt hành vi gộp mục đích (theo Allen & Gledhill) |
| **Im lặng không phải đồng ý** | Không coi "không phản hồi" là chấp thuận (phạt 50-70 triệu đồng, theo Allen & Gledhill) |
| **Có thể rút lại** | Người dùng rút lại dễ như lúc cho phép (xem 2.3) |

> **Kênh đồng ý hợp lệ** (theo EY): điện thoại, email, website, nền tảng, ứng dụng có thiết lập đồng ý kỹ thuật. Với dữ liệu nhạy cảm cần thông báo rõ rằng đây là dữ liệu nhạy cảm.

#### 2.2.3. Các trường hợp xử lý **không cần** đồng ý (nguyên tắc, cần đối chiếu điều luật)

Theo hiểu biết nền kế thừa Nghị định 13 và các bản tóm tắt Luật 91/2025 (Tilleke, EY, luatvietnam; cần đối chiếu điều khoản):

- Bảo vệ tính mạng, sức khỏe của chủ thể hoặc người khác trong tình huống khẩn cấp.
- Theo yêu cầu của cơ quan nhà nước có thẩm quyền theo luật (điều tra, thanh tra, thuế...).
- Thực hiện nghĩa vụ **theo hợp đồng** giữa chủ thể và bên kiểm soát (ví dụ lấy địa chỉ để giao đơn mà khách đã đặt); Luật 91/2025 mở rộng thành "thực hiện thỏa thuận của chủ thể với cơ quan, tổ chức theo quy định của pháp luật" (theo EY), **kèm cơ chế giám sát** (đánh giá rủi ro, kiểm tra tuân thủ).
- Bảo vệ quyền và lợi ích hợp pháp của mình hoặc người khác, kể cả phòng vệ pháp lý (theo Tilleke).
- Ghi âm, ghi hình tại sự kiện công cộng (hội nghị, thể thao, biểu diễn) nếu không xâm phạm danh dự, nhân phẩm, uy tín (theo EY).

> **Bẫy thường gặp:** "Có hợp đồng mua hàng" chỉ cho phép dùng dữ liệu **cần để thực hiện hợp đồng**, không tự động cho phép **dùng số điện thoại đó để gửi quảng cáo**. Hai mục đích khác nhau, cần hai căn cứ.

#### 2.2.4. Nhóm yếu thế: trẻ em, người mất/hạn chế năng lực hành vi

- **Trẻ em:** nhìn chung cần sự đồng ý của người đại diện hợp pháp; với trẻ **từ đủ 7 tuổi** mà dữ liệu thuộc đời sống riêng tư/bí mật cá nhân thì cần đồng ý **của cả trẻ và người đại diện** (theo EY, Tilleke).
- Luật 91/2025 mở rộng nhóm bảo vệ sang người mất hoặc hạn chế năng lực hành vi dân sự, người gặp khó khăn trong nhận thức, làm chủ hành vi (theo EY).
- **Quảng cáo nhắm vào trẻ dưới 16 tuổi** mà không có đồng ý của người đại diện bị phạt 50-70 triệu đồng và có thể bị tạm ngưng dịch vụ quảng cáo 1-6 tháng (theo Allen & Gledhill, Nghị định 330/2026, cần đối chiếu).

### 2.3. Quyền của chủ thể dữ liệu (Data Subject Rights)

**Tại sao liệt kê quyền?** Vì quyền chỉ có ý nghĩa khi DN có nghĩa vụ **trả lời trong thời hạn**. Nếu chủ thể gửi yêu cầu xóa mà DN im lặng, quyền ấy vô nghĩa. Nghị định 356 vì vậy đặt ra các **mốc thời gian cụ thể**.

**Các quyền cốt lõi** (hệ thống quyền quen thuộc, kế thừa Nghị định 13 và tương tự GDPR; cần đối chiếu Luật 91/2025): quyền được biết; quyền đồng ý/không đồng ý; quyền xem, chỉnh sửa, yêu cầu cung cấp; quyền rút lại đồng ý; quyền xóa; quyền hạn chế xử lý; quyền phản đối; quyền khiếu nại, tố cáo, khởi kiện, yêu cầu bồi thường; quyền tự bảo vệ.

**Thời hạn xử lý yêu cầu theo Nghị định 356/2025 (Điều 5, theo EY và Luatvietnam; cần đối chiếu):**

| Loại yêu cầu | Phản hồi | Thực hiện | Nếu có bên xử lý/bên thứ ba tham gia | Gia hạn |
|---|---|---|---|---|
| Rút lại đồng ý, hạn chế, phản đối | 2 ngày làm việc | 15 ngày | 20 ngày | 1 lần, tối đa 15 ngày |
| Xem, chỉnh sửa, cung cấp dữ liệu | 2 ngày làm việc | 10 ngày | 15 ngày | 1 lần, tối đa 10 ngày |
| Xóa dữ liệu | 2 ngày làm việc | 20 ngày | 30 ngày | 1 lần, tối đa 20 ngày |
| Áp dụng biện pháp bảo vệ | 2 ngày làm việc | 15 ngày | Không áp dụng | 1 lần, tối đa 15 ngày |

```
 Yêu cầu của khách hàng  --->  Xác minh danh tính  --->  Phản hồi <= 2 ngày làm việc
        |                                                         |
        |                                         Thực hiện trong 10-20 ngày (tùy loại)
        v                                                         |
  Ghi vào sổ yêu cầu (log)  <---  Thông báo kết quả cho chủ thể  <--+
        |
  Nếu có bên xử lý: chuyển yêu cầu, theo dõi thời hạn 15-30 ngày
```

> **Hệ quả vận hành:** đặt **một email/biểu mẫu chuyên trách** (vd privacy@...), một người chịu trách nhiệm, một **sổ yêu cầu** có ngày nhận/ngày trả lời/ngày xong. Nghị định 330 phạt tiếp tục xử lý sau khi nhận yêu cầu dừng (50-70 triệu đồng, theo Allen & Gledhill).

### 2.4. Nghĩa vụ của bên kiểm soát và bên xử lý

#### 2.4.1. Nghĩa vụ chung

| Nghĩa vụ | Nội dung | Rủi ro nếu bỏ qua |
|---|---|---|
| Thông báo xử lý (privacy notice) | Mục đích, loại dữ liệu, bên nhận, quyền | Phạt vi phạm minh bạch |
| Có căn cứ/đồng ý hợp lệ và lưu bằng chứng | Mục 2.2 | Phạt 30-70 triệu đồng tùy hành vi (theo Allen & Gledhill) |
| Biện pháp bảo vệ kỹ thuật, tổ chức | Mục 2.9 | Phạt khi vi phạm gây lộ lọt |
| Hợp đồng/thỏa thuận với bên xử lý, bên thứ ba | Mục đích, loại dữ liệu, thời hạn, xóa/trả lại, trách nhiệm (theo Nghị định 356 Điều 7 và EY) | Mất kiểm soát dữ liệu giao cho đối tác |
| Hồ sơ đánh giá tác động (DPIA) | Mục 2.6 | Phạt 20-100 triệu đồng, có thể tạm dừng xử lý |
| Thông báo vi phạm | Mục 2.7 | Phạt 10-80 triệu đồng |
| Chỉ định bộ phận/nhân sự bảo vệ dữ liệu (DPO) | Mục 2.5 | Phạt (mức tối đa theo Tilleke: khoảng 30 triệu đồng) |
| Đáp ứng quyền của chủ thể | Mục 2.3 | Phạt khi chậm, bỏ qua |
| Xóa dữ liệu khi hết mục đích | Chính sách lưu trữ | Phạt lưu quá mức |

#### 2.4.2. Điều khoản bắt buộc khi giao dữ liệu cho bên xử lý (gợi ý checklist)

Nghị định 356 yêu cầu thỏa thuận bằng văn bản khi chuyển dữ liệu cho bên xử lý hoặc bên thứ ba, nội dung gồm: mục đích, chủ thể dữ liệu, loại dữ liệu, thời gian xử lý, xóa/trả lại, cơ sở pháp lý, trách nhiệm từng bên (Điều 7, theo EY và Luatvietnam). Với dữ liệu nhạy cảm: thêm biện pháp bảo vệ vật lý và mã hóa/ẩn danh khi chuyển. Mẫu điều khoản tham khảo ở mục V.

**Trường hợp bên xử lý** (agency quảng cáo, nhà cung cấp CRM): phải **lập và lưu hồ sơ đánh giá tác động thay mặt bên kiểm soát** nếu xử lý dữ liệu; khi có vi phạm phải **thông báo ngay cho bên kiểm soát** (theo EY, Allen & Gledhill).

### 2.5. Bộ phận và nhân sự bảo vệ dữ liệu (DPO)

**Tại sao cần DPO?** Vì tuân thủ không thể là "việc của ai đó rảnh". GDPR (Điều 37) đã tạo vai trò DPO (Data Protection Officer) để có **một người chịu trách nhiệm theo dõi, tư vấn, làm đầu mối với cơ quan quản lý**. Luật Việt Nam theo tinh thần đó nhưng có **ân hạn cho DN nhỏ**.

| Nội dung | Quy định tóm tắt (theo EY, Luatvietnam; cần đối chiếu Điều 13 Nghị định 356) |
|---|---|
| Hình thức | Thành lập **bộ phận** bảo vệ dữ liệu, chỉ định **nhân sự phụ trách**, hoặc **thuê dịch vụ** bên ngoài; có thể kết hợp |
| DPO nội bộ | Tối thiểu cao đẳng; có ít nhất 2 năm kinh nghiệm trong lĩnh vực pháp lý, CNTT, an ninh mạng, an toàn dữ liệu, quản trị rủi ro, tuân thủ hoặc nhân sự; được đào tạo về bảo vệ dữ liệu cá nhân |
| Cá nhân cung cấp dịch vụ bên ngoài | Tối thiểu cao đẳng; kinh nghiệm 3 năm; đào tạo chuyên sâu |
| Tổ chức cung cấp dịch vụ bên ngoài | Hoạt động trong lĩnh vực công nghệ, pháp lý hoặc tư vấn liên quan; có tối thiểu 3 nhân sự đủ điều kiện; hồ sơ năng lực |
| Nhiệm vụ | Đánh giá tuân thủ định kỳ, tham mưu chính sách và biện pháp kỹ thuật, đầu mối thực hiện quyền của chủ thể, xử lý sự cố, lập hồ sơ đánh giá tác động, đào tạo |

#### 2.5.1. Ân hạn cho doanh nghiệp nhỏ, khởi nghiệp, hộ kinh doanh

Đây là điểm SME phải hiểu chính xác. Theo EY Vietnam (alert tháng 03/2026), Tilleke, và các bản tóm tắt khác của Điều 41-42 Nghị định 356 (**cần đối chiếu nguyên văn**):

| Đối tượng | Chế độ |
|---|---|
| **Hộ kinh doanh, doanh nghiệp siêu nhỏ** | **Miễn** chỉ định DPO/bộ phận, miễn thuê dịch vụ bảo vệ dữ liệu bên ngoài, miễn lập/cập nhật/nộp hồ sơ đánh giá tác động (DPIA, CTIA) |
| **Doanh nghiệp nhỏ, khởi nghiệp sáng tạo** | Được **lựa chọn áp dụng hoặc không áp dụng** các yêu cầu trên trong **5 năm kể từ 01/01/2026** (tức đến khoảng 01/01/2031) |
| **Doanh nghiệp vừa** | **Không còn** trong nhóm ưu đãi (khác Nghị định 13/2023, vốn gồm cả DN vừa; theo EY) |
| **Ngoại lệ (không được hưởng)** | Hộ kinh doanh/DN **cung cấp dịch vụ xử lý dữ liệu cá nhân**, **trực tiếp xử lý dữ liệu nhạy cảm**, hoặc đạt **100.000 chủ thể dữ liệu cộng dồn** (theo EY; Tilleke chỉ ghi "số lượng lớn"; cần đối chiếu ngưỡng chính xác) |

> **Rất quan trọng:** ân hạn này **chỉ** miễn/hoãn các nghĩa vụ **tổ chức** (DPO, hồ sơ đánh giá tác động). **Các nghĩa vụ cốt lõi vẫn áp dụng cho mọi DN**: xin đồng ý hợp lệ, tôn trọng quyền chủ thể, bảo mật, thông báo vi phạm, không mua bán dữ liệu. Nghị định 330 vẫn phạt các hành vi này bình thường.
>
> Cách xác định "doanh nghiệp siêu nhỏ/nhỏ/vừa": theo pháp luật hỗ trợ DNNVV (Luật Hỗ trợ DNNVV 04/2017/QH14 và nghị định hướng dẫn, cần đối chiếu văn bản hiện hành và tiêu chí lao động, doanh thu/nguồn vốn từng lĩnh vực). Ngưỡng cụ thể không nêu ở đây vì chưa tra lại trong phiên này.

### 2.6. Đánh giá tác động xử lý dữ liệu (DPIA) và đánh giá tác động chuyển dữ liệu (CTIA)

**Tại sao có DPIA?** Ý tưởng "xây dựng bảo vệ từ khâu thiết kế": trước khi triển khai một hoạt động xử lý rủi ro (thu thập sinh trắc học, theo dõi hành vi), DN phải **tự đánh giá** hoạt động ấy có gây hại không và đã có biện pháp giảm thiểu chưa. Giống như ngành xây dựng phải thẩm định trước khi cấp phép, thay vì chờ sập nhà rồi mới kiểm tra.

| Nội dung | DPIA (Hồ sơ đánh giá tác động xử lý) | CTIA (Hồ sơ đánh giá tác động chuyển dữ liệu ra nước ngoài) |
|---|---|---|
| Khi nào | Khi xử lý dữ liệu cá nhân (theo luật, trừ trường hợp được miễn) | Khi chuyển dữ liệu cá nhân của công dân Việt Nam ra nước ngoài, **kể cả dùng cloud/máy chủ ở nước ngoài** (theo EY) |
| Nộp cho ai | Cơ quan chuyên trách về bảo vệ dữ liệu cá nhân thuộc Bộ Công an (A05) | A05, **trong 60 ngày** kể từ ngày chuyển (theo nguồn thứ cấp, Allen & Gledhill) |
| Thời hạn thẩm định | A05 có 15 ngày; DN có 30 ngày bổ sung nếu hồ sơ chưa đạt (theo EY) | Tương tự |
| Cập nhật | **Mỗi 6 tháng** nếu có mục đích mới, thay đổi bên kiểm soát/xử lý; **10 ngày** nếu tổ chức lại, giải thể, phá sản, đổi nhà cung cấp dịch vụ bảo vệ, đổi ngành nghề | Tương tự |
| Biểu mẫu | Mẫu số 09 (theo EY) | Mẫu số 10 (theo EY) |
| Miễn CTIA | Dữ liệu nhân sự lưu trên cloud để quản lý nhân sự theo quy chế lao động; cá nhân tự chuyển dữ liệu của mình ra nước ngoài (theo PwC, EY) | |

> **Điểm thay đổi so với Nghị định 13:** EY cho rằng Nghị định 356 chuyển sang cơ chế **thẩm định/xem xét trước** của A05 thay vì chỉ nộp lưu hồ sơ; DN cần theo dõi hướng dẫn chi tiết (cần đối chiếu Nghị định 356 khoản liên quan).

**Quan hệ với Luật Dữ liệu:** nếu cùng một dữ liệu thuộc "dữ liệu cốt lõi/dữ liệu quan trọng" và có chứa dữ liệu cá nhân, chỉ cần nộp hồ sơ theo luật dữ liệu cá nhân, không phải làm thêm đánh giá rủi ro theo Luật Dữ liệu 2024 và Nghị định 165/2025 (theo EY, Điều 5.4 theo EY).

### 2.7. Thông báo vi phạm dữ liệu (Data Breach Notification)

**Tại sao quy định thời hạn rất ngắn?** Vì khoảng 72 giờ đầu quyết định thiệt hại: nếu danh sách số điện thoại/CCCD bị rao bán, kẻ xấu bắt đầu lừa đảo trong vài giờ. Thông báo sớm giúp cơ quan nhà nước và người dân tự bảo vệ (đổi mật khẩu, khóa thẻ, cảnh giác).

| Nội dung | Quy định (theo EY, Tilleke, Allen & Gledhill; cần đối chiếu Luật 91/2025 và Nghị định 356) |
|---|---|
| Ai thông báo | Bên kiểm soát, bên kiểm soát-xử lý, bên thứ ba; **bên xử lý phải báo ngay cho bên kiểm soát** |
| Báo cho ai | Cơ quan chuyên trách của Bộ Công an (A05) |
| Khi nào | **Trong 72 giờ kể từ khi phát hiện** (Luật 91/2025 tính từ lúc **phát hiện**, không phải lúc xảy ra) |
| Điều kiện | Vi phạm có khả năng gây hại cho quốc phòng, an ninh, trật tự an toàn xã hội, hoặc tính mạng, sức khỏe, danh dự, nhân phẩm, tài sản của chủ thể |
| Thêm với dữ liệu vị trí, sinh trắc học | Phải thông báo cho chủ thể trong 72 giờ hoặc công khai và thông báo càng sớm càng tốt (theo EY) |
| Lưu hồ sơ | Biên bản xác nhận sự việc, lưu **tối thiểu 5 năm** sau khi khắc phục (theo EY) |
| Lĩnh vực tài chính, ngân hàng | Có quy định riêng: thông báo cơ quan chuyên trách và chủ thể trong 72 giờ khi lộ dữ liệu nhạy cảm (theo Luatvietnam) |

**Mức phạt tham khảo (Nghị định 330/2026, theo Allen & Gledhill, cần đối chiếu):** bên xử lý báo chậm cho bên kiểm soát, bên kiểm soát không lập biên bản vi phạm, che giấu hoặc báo sai: 10-20 triệu đồng; không báo cơ quan: 20-40 triệu đồng; báo quá 72 giờ khi gây hại nghiêm trọng: 40-60 triệu đồng; không khắc phục hoặc không phối hợp: 60-80 triệu đồng.

```
 Phát hiện sự cố (T0) ---> Cô lập, ngăn lan rộng ---> Đánh giá: có khả năng gây hại?
                                                            |
                                    Có  <-------------------+-------------------> Không
                                    |                                         (vẫn ghi biên bản nội bộ)
          Báo A05 trong <= 72 giờ kể từ T0  (+ báo chủ thể nếu dữ liệu vị trí/sinh trắc học)
                                    |
              Khắc phục, bổ sung báo cáo, lưu hồ sơ >= 5 năm
```

### 2.8. Chuyển dữ liệu cá nhân ra nước ngoài

**Tại sao phải kiểm soát?** Khi dữ liệu rời Việt Nam, cơ quan nhà nước khó điều tra, chủ thể khó khiếu nại, và mức bảo vệ ở nước nhận có thể thấp hơn. Vì thế luật coi **việc dùng cloud/máy chủ ở nước ngoài** cũng là "chuyển".

Các điểm cần nhớ (theo EY, PwC, Allen & Gledhill; cần đối chiếu):

1. Bên chuyển phải lập **CTIA** và gửi A05 trong **60 ngày** kể từ ngày chuyển (xem 2.6). SME được ân hạn (2.5.1) có thể được miễn nộp, nhưng **chỉ khi đủ điều kiện**.
2. Hợp đồng/thỏa thuận chuyển phải đủ nội dung (mục đích, loại dữ liệu, thời hạn, xóa, trách nhiệm).
3. Dữ liệu nhạy cảm: thêm biện pháp bảo mật khi chuyển; giao dịch có thu phí: chủ thể phải đồng ý rõ ràng cho từng lần.
4. **Mức phạt cao nhất của chế độ xử phạt nằm ở đây**: tối đa **5% doanh thu năm liền trước** (hoặc 3 tỷ đồng nếu doanh thu thấp hơn/không có), có thể **tạm ngưng chuyển dữ liệu 6-12 tháng** (theo Allen & Gledhill, Tilleke, KPMG; cần đối chiếu cách xác định "doanh thu": các hãng luật ghi nhận cách tính theo doanh thu tại Việt Nam của năm tài chính liền trước, còn một số nguồn bình luận chưa chắc chắn là toàn cầu hay Việt Nam).

**Bảng mức phạt chuyển dữ liệu (Nghị định 330/2026, theo Allen & Gledhill):**

| Hành vi/hậu quả | Mức phạt |
|---|---|
| Thiếu/ nộp trễ hồ sơ CTIA (quá 60 ngày), chuyển tiếp không kiểm soát | 30-50 triệu đồng |
| Thiếu hợp đồng chuyển, thiếu đồng ý/thông báo, bảo mật chưa đủ, cản trở thanh tra, tiếp tục chuyển sau lệnh dừng | 50-100 triệu đồng |
| Gây lộ/mất dữ liệu từ 10.000 đến dưới 100.000 công dân | 1-2% doanh thu |
| Từ 100.000 đến dưới 1 triệu công dân | 2-3% doanh thu |
| Từ 1 triệu công dân trở lên, hoặc tiếp tục chuyển sau khi bị đình chỉ gây hại quốc phòng, an ninh | 3-5% doanh thu |
| Không có doanh thu tại Việt Nam, hoặc số tiền tính ra thấp | 200 triệu đồng đến 3 tỷ đồng tùy mức độ |
| Trường hợp nghiêm trọng | Đình chỉ chuyển dữ liệu 6-12 tháng |

### 2.9. Bảo mật kỹ thuật và tổ chức (Security Measures)

**Tại sao luật không liệt kê "mua phần mềm X"?** Vì công nghệ đổi nhanh; luật yêu cầu biện pháp **"tương xứng với rủi ro"**. Với SME, nghĩa là bắt đầu từ các biện pháp có tỷ lệ chi phí/hiệu quả cao nhất.

| Lớp | Biện pháp tối thiểu hợp lý cho SME | Chi phí tham khảo (có thể thay đổi) |
|---|---|---|
| **Truy cập** | Phân quyền theo vai trò (nhân viên bán hàng không xem dữ liệu lương); xác thực hai lớp (2FA/MFA) cho email, POS, CRM, sàn | Thường miễn phí hoặc đã gồm trong gói dịch vụ |
| **Mật khẩu & tài khoản** | Trình quản lý mật khẩu; khóa tài khoản nhân viên nghỉ việc trong ngày | Khoảng 0-60.000 đồng/người/tháng (ước tính) |
| **Dữ liệu** | Mã hóa thiết bị (BitLocker/FileVault), ổ đĩa sao lưu mã hóa; hạn chế xuất file Excel khách hàng | Phần lớn miễn phí trong hệ điều hành |
| **Sao lưu** | Quy tắc 3-2-1 (3 bản, 2 loại phương tiện, 1 bản tách biệt); thử khôi phục định kỳ | 0,5-3 triệu đồng/năm cho dung lượng nhỏ (ước tính) |
| **Mạng & thiết bị** | Cập nhật bản vá; tường lửa; wifi khách tách wifi nội bộ; phần mềm chống mã độc | 0-3 triệu đồng/máy/năm (ước tính) |
| **Con người** | Đào tạo chống lừa đảo (phishing), quy tắc không gửi dữ liệu khách qua Zalo cá nhân | Chủ yếu là thời gian |
| **Vật lý** | Khóa tủ hồ sơ giấy; hủy hồ sơ giấy bằng máy hủy | 0,5-3 triệu đồng/máy (ước tính) |
| **Nhà cung cấp** | Chọn nhà cung cấp có chứng nhận bảo mật (ISO 27001, SOC 2), có điều khoản bảo vệ dữ liệu | Ảnh hưởng giá dịch vụ |
| **Ứng phó sự cố** | Kế hoạch sự cố 1 trang (ai quyết, ai báo, mẫu thông báo) | Chủ yếu là thời gian |

Với dữ liệu **vị trí và sinh trắc học**, Luật 91/2025 đòi hỏi biện pháp bảo mật mạnh hơn và cơ chế **thông báo rõ ràng** (sinh trắc học: thông báo rõ; vị trí: thông báo và cho phép từ chối, theo EY).

### 2.10. So sánh quốc tế: GDPR, PDPA Singapore, PDPA Thái Lan

*(Phần này là kiến thức nền, chưa tra lại trong phiên này; cần đối chiếu nguồn chính thống trước khi dùng cho vụ việc thật.)*

| Tiêu chí | Việt Nam (Luật 91/2025) | EU GDPR (2016/679) | Singapore PDPA (2012, sửa 2020) | Thái Lan PDPA (2019, hiệu lực đầy đủ 06/2022) |
|---|---|---|---|---|
| **Cơ quan** | Bộ Công an (A05) | Cơ quan bảo vệ dữ liệu từng nước + EDPB | PDPC | PDPC Thái Lan (Office of the PDPC) |
| **Phạm vi lãnh thổ** | Có hiệu lực ngoài lãnh thổ với dữ liệu người Việt | Có (Điều 3) | Cho tổ chức xử lý dữ liệu tại Singapore | Có, với dữ liệu người ở Thái Lan |
| **Căn cứ xử lý** | Đồng ý là chính, ngoại lệ hẹp; "lợi ích chính đáng" hẹp | 6 căn cứ ngang nhau (Điều 6) | Đồng ý (kể cả đồng ý mặc nhiên có điều kiện), các ngoại lệ, "lợi ích chính đáng" | 7 căn cứ, gồm đồng ý và lợi ích chính đáng |
| **Dữ liệu nhạy cảm** | Danh mục riêng theo Nghị định 356 | "Dữ liệu đặc biệt" (Điều 9) | Không có hạng mục "nhạy cảm" riêng trong luật chung, có hướng dẫn | Có hạng mục dữ liệu nhạy cảm |
| **Thông báo vi phạm** | 72 giờ báo cơ quan, kể từ khi phát hiện, khi có khả năng gây hại | 72 giờ báo cơ quan (Điều 33) | Báo khi vi phạm "đáng kể" (khoảng 3 ngày theo lịch) | 72 giờ báo cơ quan khi có rủi ro |
| **DPO** | Bắt buộc chung có ân hạn DN nhỏ | Bắt buộc trong các trường hợp nhất định (Điều 37) | Bắt buộc phải chỉ định người phụ trách | Bắt buộc trong một số trường hợp |
| **Đánh giá tác động** | DPIA + CTIA nộp A05 | DPIA khi rủi ro cao (Điều 35); không nộp trước, chỉ tham vấn khi rủi ro còn cao | Khuyến khích; bắt buộc đánh giá khi thu thập thêm mục đích | Không bắt buộc DPIA đầy đủ như GDPR |
| **Chuyển ra nước ngoài** | CTIA nộp A05 | Quyết định tương thích, SCC, BCR (Chương V) | Cần bảo đảm mức bảo vệ tương đương | Cần mức bảo vệ tương đương hoặc ngoại lệ |
| **Mức phạt hành chính tối đa** | 3 tỷ đồng, hoặc 5% doanh thu (chuyển dữ liệu), hoặc 10 lần thu lợi bất hợp pháp (mua bán dữ liệu) | 20 triệu euro hoặc 4% doanh thu toàn cầu (Điều 83) | Cao hơn trong 1 triệu SGD hoặc 10% doanh thu hằng năm tại Singapore (từ 10/2022) | Hành chính tới khoảng 5 triệu baht; có hình sự và bồi thường |
| **Điểm khác biệt chính** | Đồng ý là trung tâm; A05 xem xét hồ sơ; ân hạn DN nhỏ | Cách tiếp cận rủi ro, nhiều căn cứ pháp lý, "bảo vệ từ thiết kế" | Linh hoạt hơn, trọng tâm "mục đích hợp lý" | Tương đồng GDPR nhưng hình sự nặng |

> **Ba bài học từ so sánh:** (1) Việt Nam **ít linh hoạt hơn** về căn cứ xử lý (đồng ý là chủ đạo), nên SME phải ưu tiên thiết kế quy trình đồng ý. (2) Việt Nam **bắt buộc nộp hồ sơ cho cơ quan** (A05) cho DPIA/CTIA, khác GDPR chỉ yêu cầu lưu nội bộ, nên chi phí tuân thủ hành chính có thể cao với DN lớn. (3) Mức phạt tính theo **% doanh thu** là xu hướng chung, đặc biệt cho chuyển dữ liệu.

**Khi nào SME Việt Nam bị GDPR?** Nếu bán sản phẩm/dịch vụ cho người ở EU (đặt hàng từ EU, có phiên bản tiếng Anh nhắm khách EU, theo dõi hành vi người dùng EU), thì GDPR có thể áp dụng (Điều 3(2)). Thực tế SME bán B2C xuất khẩu qua sàn (Amazon, Etsy) chủ yếu bị ràng buộc qua điều khoản sàn; nhưng website riêng thu email từ EU là trường hợp rủi ro cần tư vấn.

### 2.11. Các mức phạt tổng hợp và nguyên tắc áp dụng (Nghị định 330/2026/NĐ-CP)

**Cấu trúc khung phạt** (theo Allen & Gledhill, Tilleke; **cần đối chiếu văn bản gốc**):

| Loại | Quy tắc |
|---|---|
| Vi phạm về dữ liệu cá nhân | Mức quy định áp cho **tổ chức**; **cá nhân bằng một nửa** |
| Vi phạm về an ninh mạng | Mức quy định áp cho **cá nhân**; **tổ chức gấp đôi** (tối đa tổ chức 200 triệu đồng) |
| Trần chung (dữ liệu cá nhân) | Tối đa 3 tỷ đồng (tổ chức) |
| Chuyển dữ liệu ra nước ngoài | Tối đa 5% doanh thu năm liền trước (hoặc 3 tỷ đồng nếu mức tính ra thấp hơn/không có doanh thu) |
| Mua bán dữ liệu cá nhân trái phép | Tối đa 10 lần khoản thu có được từ hành vi vi phạm (hoặc 3 tỷ đồng nếu mức tính ra thấp hơn/không xác định) |
| Hình thức bổ sung | Tạm đình chỉ hoạt động/giấy phép 1-24 tháng; xóa dữ liệu thu thập trái phép; tịch thu lợi bất hợp pháp; tạm ngừng quảng cáo 1-6 tháng; tạm ngừng dịch vụ AI 3-6 tháng; tạm dừng mạng xã hội/nền tảng tối đa 6 tháng (theo Allen & Gledhill) |

**Bảng mức phạt theo hành vi (rút gọn, theo Allen & Gledhill; cần đối chiếu):**

| Nhóm hành vi | Mức phạt (đồng) |
|---|---|
| Xử lý quá mục đích; dữ liệu sai; lưu quá mức | 20-40 triệu |
| Đồng ý mặc định; mục đích không rõ; không tách đồng ý theo mục đích; không lưu bằng chứng đồng ý | 30-50 triệu |
| Tiếp tục xử lý sau khi chủ thể dừng/rút; coi im lặng là đồng ý | 50-70 triệu |
| Không lập DPIA; nộp muộn; không cập nhật | 20-30 triệu (và có thể dừng xử lý) |
| Giả mạo/khai sai thông tin trong hồ sơ DPIA; từ chối sửa khi bị yêu cầu | 50-100 triệu |
| Vi phạm thông báo/ghi biên bản sự cố | 10-80 triệu (xem 2.7) |
| Tuyển dụng: thu dữ liệu ứng viên không liên quan; dùng sai mục đích; không xóa dữ liệu ứng viên không trúng tuyển | 20-50 triệu |
| Lao động: giữ dữ liệu quá hạn; **giám sát không thông báo đầy đủ** | 50-70 triệu |
| Xử lý trái phép dữ liệu nhân viên thu qua biện pháp kỹ thuật | 70-100 triệu |
| Quảng cáo: dùng dữ liệu cơ bản không đồng ý; thiếu cơ chế từ chối/rút; chia sẻ hồ sơ sau khi từ chối | 30-50 triệu |
| Quảng cáo: dữ liệu nhạy cảm, quảng cáo theo hành vi/nhắm mục tiêu không đồng ý; nhắm trẻ dưới 16 tuổi không có người đại diện đồng ý | 50-70 triệu; có thể tạm ngưng quảng cáo 1-6 tháng |
| Mạng xã hội, nền tảng trực tuyến, nội dung số: thiếu minh bạch, kiểm soát của người dùng, thu thập trái phép | 50-150 triệu; có thể tạm ngừng tại Việt Nam tới 6 tháng |
| Cloud: hợp đồng không rõ trách nhiệm xử lý, bên thầu phụ, chính sách lưu/xóa | 20-50 triệu; thiếu mã hóa/kiểm soát truy cập: 50-70 triệu |
| Hệ thống AI: không đánh giá tuân thủ hàng năm, thiếu minh bạch, phân loại rủi ro, quyền chủ thể, bảo mật | 20-100 triệu; vi phạm nghiêm trọng: tạm ngừng hệ thống 3-6 tháng |
| Mua bán dữ liệu cá nhân | Tối đa 10 lần khoản thu (hoặc 3 tỷ đồng) |
| Chuyển dữ liệu ra nước ngoài | Xem 2.8 (tới 5% doanh thu) |

**Quy tắc chuyển tiếp** (theo Tilleke): vi phạm xảy ra trước 19/08/2026 nhưng bị phát hiện sau đó, nhìn chung áp dụng chế độ xử phạt có hiệu lực tại thời điểm vi phạm; nếu Nghị định 330 không quy định trách nhiệm hoặc nhẹ hơn thì có thể viện dẫn quy định có lợi hơn (nguyên tắc chung của xử lý vi phạm hành chính, cần đối chiếu).

**Trách nhiệm hình sự và dân sự.** Ngoài xử phạt hành chính, hành vi nghiêm trọng (bán dữ liệu hàng loạt, truy cập trái phép) có thể bị truy cứu trách nhiệm hình sự theo Bộ luật Hình sự 2015 (các tội phạm về công nghệ thông tin, mạng viễn thông; cần đối chiếu điều khoản và ngưỡng định tội); và chủ thể có thể khởi kiện đòi bồi thường thiệt hại theo Bộ luật Dân sự. Nghị định 330 cho phép chuyển cơ quan điều tra khi có dấu hiệu tội phạm (theo nguồn tóm tắt).

### 2.12. Chuyển tiếp từ Nghị định 13/2023 sang Luật 91/2025 và Nghị định 356/2025

**Nghị định 13/2023/NĐ-CP đã bị thay thế** từ 01/01/2026. Những gì cần biết (theo EY, PwC, Tilleke; cần đối chiếu điều khoản chuyển tiếp):

| Nội dung | Tình trạng |
|---|---|
| Sự đồng ý đã thu thập hợp lệ trước 01/01/2026 | **Vẫn có giá trị**, không cần xin lại |
| Hồ sơ DPIA/CTIA đã nộp A05 theo Nghị định 13 | Có thể tiếp tục sử dụng; việc cập nhật sau đó phải theo quy định mới |
| Biểu mẫu cũ của Nghị định 13 | Cần thay bằng mẫu mới (Mẫu 09, 10 của Nghị định 356, theo EY) |
| Ưu đãi DN nhỏ | Bản cũ: 2 năm kể từ khi thành lập, gồm cả DN vừa; **bản mới: 5 năm từ 01/01/2026, bỏ DN vừa** (theo EY) |
| Cơ chế thẩm định hồ sơ | Từ "hậu kiểm" sang xem xét trước (theo EY) |
| Chính sách quyền riêng tư cũ | Phải rà soát: nhiều thông báo cũ dẫn "Nghị định 13" cần cập nhật căn cứ pháp lý |

### 2.13. Quản trị dữ liệu theo nhóm chủ thể và kênh

#### 2.13.1. Dữ liệu nhân sự và ứng viên

**Tại sao nhạy cảm?** Quan hệ lao động có **bất cân xứng quyền lực**: nhân viên khó từ chối "đồng ý" khi sếp yêu cầu. Luật vì thế chú ý các điểm riêng (liên kết với `7-human-resource-management/05-labor-relations.md` và `9-business-law-and-ethics/04-employment-law.md`):

- **Ứng viên:** thu thập chỉ thông tin liên quan vị trí; **xóa hoặc hủy dữ liệu ứng viên không trúng tuyển**, trừ khi có thỏa thuận khác (theo EY; Nghị định 330 phạt không xóa, 20-50 triệu đồng).
- **Nhân viên:** khi chấm dứt hợp đồng, **xóa/hủy dữ liệu** trừ khi có thỏa thuận khác hoặc pháp luật yêu cầu giữ (hồ sơ lao động, thuế, bảo hiểm phải giữ theo thời hạn riêng).
- **Giám sát nhân viên** (camera, phần mềm theo dõi máy tính, định vị xe, chấm công vân tay/khuôn mặt): phải **thông báo trước**, có mục đích hợp lý, tỷ lệ tương xứng. Giám sát không thông báo đầy đủ bị phạt 50-70 triệu đồng; xử lý trái phép dữ liệu thu qua biện pháp kỹ thuật bị phạt 70-100 triệu đồng (theo Allen & Gledhill).
- **Dữ liệu sinh trắc học chấm công** (vân tay, khuôn mặt) là dữ liệu nhạy cảm: cần thông báo, biện pháp bảo mật mạnh; cân nhắc phương án thay thế ít xâm phạm hơn (thẻ).
- **Lưu nhân sự trên cloud nước ngoài** (vd Google Workspace, phần mềm nhân sự): có miễn CTIA cho dữ liệu nhân sự theo quy chế lao động (theo EY), nhưng vẫn cần thỏa thuận xử lý với nhà cung cấp.

#### 2.13.2. Dữ liệu khách hàng

- Xây **sơ đồ dữ liệu**: dữ liệu vào từ đâu (website, POS, sàn, Zalo), lưu ở đâu, ai xem, chia sẻ cho ai, xóa khi nào.
- Tách **dữ liệu để thực hiện đơn hàng** (không cần đồng ý riêng) khỏi **dữ liệu dùng quảng cáo** (cần đồng ý riêng).
- **Chương trình tích điểm/thành viên:** thu thêm sinh nhật, sở thích phải có lý do hợp lý, lưu ý quy tắc tối thiểu hóa; không thu CCCD nếu không cần.
- **Mua bán danh sách khách hàng:** luật **cấm mua bán dữ liệu cá nhân** (Điều 7, nằm trong 07 hành vi bị nghiêm cấm; theo nguồn thứ cấp); phạt tới 10 lần khoản thu. Một số chuyển giao **không bị coi là mua bán** (có đồng ý, chia sẻ nội bộ đúng mục đích, theo yêu cầu cơ quan nhà nước; theo Tilleke). Ví dụ: **bán lại thương hiệu và danh sách khách đi kèm** trong sáp nhập cần có thông báo và cơ sở rõ ràng (xem `9-business-law-and-ethics/02-corporate-law.md`).

#### 2.13.3. Marketing: SMS, email, cuộc gọi, cookie, quảng cáo hành vi

**Tại sao luật siết marketing?** Vì marketing là nơi dữ liệu cá nhân bị "tiêu dùng" nhiều nhất và người dân phàn nàn nhiều nhất (tin nhắn rác, cuộc gọi làm phiền).

| Kênh | Quy tắc chính (nguyên tắc, cần đối chiếu) |
|---|---|
| **SMS, email, cuộc gọi quảng cáo** | Nghị định 91/2020/NĐ-CP (chống tin nhắn, thư điện tử, cuộc gọi rác) là cơ sở ban đầu: có đồng ý hoặc cơ chế từ chối rõ ràng, kèm nghĩa vụ đăng ký; luôn có cách hủy đăng ký dễ dàng. Hiện có dự thảo thay thế (Bộ Công an, 09/2026): cần kiểm tra tình trạng. Kết hợp với **Luật 91/2025**: không dùng dữ liệu cơ bản để quảng cáo nếu không có đồng ý (phạt 30-50 triệu đồng) |
| **Cookie, pixel, theo dõi hành vi** | Pháp luật Việt Nam không có luật "cookie" riêng; áp dụng nguyên tắc chung: **dữ liệu theo dõi hành vi và dữ liệu sử dụng dịch vụ số nay thuộc nhóm nhạy cảm** (Nghị định 356, theo EY), nên cần banner/thông báo, tách mục đích (cần thiết kỹ thuật so với quảng cáo), cho phép từ chối. Với khách EU, thêm yêu cầu của GDPR/ePrivacy |
| **Quảng cáo theo hành vi/nhắm mục tiêu** | Cần đồng ý; phạt 50-70 triệu đồng nếu thiếu (theo Allen & Gledhill) |
| **Remarketing trên Facebook/Google (tải danh sách khách lên làm custom audience)** | Là **chuyển dữ liệu cho bên xử lý/bên thứ ba và có thể ra nước ngoài**: cần đồng ý/căn cứ và thỏa thuận xử lý; rà soát điều khoản của nền tảng |
| **Quảng cáo nhắm trẻ em dưới 16 tuổi** | Cần đồng ý của người đại diện; có thể bị tạm ngưng quảng cáo |
| **Mời đánh giá/khảo sát** | Dùng email giao dịch để mời đánh giá nên nêu mục đích ở bước thu thập |

#### 2.13.4. Camera và ghi hình

- Hình ảnh nhận dạng được là dữ liệu cá nhân (hình ảnh nằm trong dữ liệu cơ bản). Camera an ninh cửa hàng: mục đích **an ninh, phòng chống mất cắp**; **thông báo bằng biển** ở lối vào (ghi mục đích, thời gian lưu, liên hệ); hạn chế lắp ở nơi riêng tư (nhà vệ sinh, phòng thay đồ); hạn chế người truy cập; thời gian lưu hợp lý (phổ biến 30-90 ngày, **ước tính tham khảo**).
- Camera có **nhận diện khuôn mặt**, đếm khách/phân tích hành vi: thuộc dữ liệu sinh trắc học/hành vi: cần đồng ý/thông báo mạnh hơn và cân nhắc DPIA.
- Chia sẻ video lên mạng xã hội để "bêu" người trộm: rủi ro xâm phạm danh dự, nhân phẩm và vi phạm luật dữ liệu; chuyển cho cơ quan công an thay vì tự đăng.
- Ghi hình tại sự kiện công cộng có ngoại lệ (xem 2.2.3).

#### 2.13.5. Thương mại điện tử và nền tảng

- **Luật TMĐT 122/2025/QH15** (hiệu lực 01/07/2026) siết định danh người bán và trách nhiệm sàn, livestream (theo luatvietnam, doanhnghiephoinhap); SME bán hàng online phải **công khai thông tin người bán** nhưng đồng thời **không để lộ dữ liệu khách**.
- **Luật BVQLNTD 2023** (Điều 16-20 theo mục lục): xây dựng quy tắc bảo vệ thông tin người tiêu dùng, **thông báo khi thu thập**, sử dụng đúng mục đích, an toàn, và quyền kiểm tra/chỉnh sửa/hủy bỏ. Đây là lớp bảo vệ **thêm** cho khách mua hàng, cộng hưởng với Luật 91/2025.
- **Sàn TMĐT**: bên kiểm soát với dữ liệu người mua/bán; **người bán trên sàn** thường nhận tên, số điện thoại, địa chỉ để giao hàng: dùng **chỉ để giao hàng/chăm sóc đơn**, không dùng quảng cáo ngoài sàn nếu không có đồng ý riêng (rủi ro bị chặn và bị phạt).

#### 2.13.6. Trí tuệ nhân tạo (AI), dữ liệu lớn, đám mây

- Luật 91/2025 có quy định riêng cho big data, AI, blockchain, metaverse, cloud (Nghị định 356 Điều 9-12, theo Luatvietnam; chưa rõ chi tiết). Điểm chính: xác thực nhiều lớp, quyền sửa/ẩn danh/xóa hồ sơ định danh trong môi trường AI/metaverse (Điều 10, theo Luatvietnam).
- **Nghị định 330 phạt hệ thống AI** thiếu đánh giá tuân thủ hàng năm, thiếu minh bạch, thiếu phân loại rủi ro, thiếu bảo đảm quyền chủ thể: 20-100 triệu đồng, có thể đình chỉ 3-6 tháng (theo Allen & Gledhill; cần đối chiếu **và đối chiếu thêm các luật về AI** nếu có, vì chưa tra lại trong phiên này).
- **Đưa dữ liệu khách vào công cụ AI công cộng (ChatGPT, v.v.)**: là chuyển dữ liệu cho bên thứ ba và có thể ra nước ngoài; cần chính sách nội bộ "không nhập dữ liệu cá nhân vào AI công cộng", dùng gói doanh nghiệp có cam kết không huấn luyện bằng dữ liệu, ẩn danh trước khi đưa vào.
- **Ra quyết định tự động** (chấm điểm tín dụng, lọc CV bằng AI): cần minh bạch, quyền phản đối, kiểm soát thiên lệch (nguyên tắc chung, cần đối chiếu).

### 2.14. Tuân thủ cho SME: lộ trình ưu tiên

**Nguyên tắc "10-20-30":** làm trước 10 việc cốt lõi, rồi 20 việc nâng cao, rồi 30 việc hoàn thiện, theo mức rủi ro/chi phí.

| Giai đoạn | Việc cần làm | Ai làm | Thời gian |
|---|---|---|---|
| **Tháng 1: Nền tảng** | Lập **sơ đồ dữ liệu** (data map); xác định mình là bên kiểm soát hay bên xử lý; cập nhật **chính sách quyền riêng tư** và **biểu mẫu đồng ý** (không tích sẵn, tách mục đích); lập email tiếp nhận yêu cầu | Chủ DN + 1 nhân sự | 2-4 tuần |
| **Tháng 2: Bảo mật cơ bản** | 2FA cho mọi tài khoản trọng yếu; phân quyền; sao lưu 3-2-1; chính sách thiết bị cá nhân; hủy tài khoản người nghỉ | IT/ngoài thuê | 2-4 tuần |
| **Tháng 3: Hợp đồng và nhà cung cấp** | Rà soát hợp đồng với CRM, cloud, agency, đơn vị SMS: có điều khoản xử lý dữ liệu; kiểm tra có chuyển ra nước ngoài | Luật sư/ chủ DN | 2-4 tuần |
| **Tháng 4: Quy trình sự cố** | Kế hoạch ứng phó (72 giờ); mẫu báo cáo; diễn tập 1 lần | Chủ DN + IT | 1-2 tuần |
| **Tháng 5-6: Marketing và nhân sự** | Cơ chế hủy đăng ký; chính sách camera; chính sách giám sát nhân viên; chính sách lưu và xóa ứng viên/nhân viên | HR + Marketing | 4 tuần |
| **Liên tục** | Đào tạo hàng năm; rà soát hằng quý; ghi log yêu cầu; cập nhật theo văn bản mới | Người phụ trách | Quanh năm |

**Câu hỏi quyết định "có cần làm hồ sơ DPIA/CTIA và DPO ngay không?"**

```
 Bạn là hộ kinh doanh / DN siêu nhỏ?  --Có--> Miễn (nếu không thuộc ngoại lệ). Vẫn tuân thủ nghĩa vụ cốt lõi.
        | Không
 Là DN nhỏ / khởi nghiệp sáng tạo?  --Có--> Được chọn áp dụng/không trong 5 năm từ 01/01/2026 (nếu không thuộc ngoại lệ)
        | Không (DN vừa, lớn)
 Phải có DPO/bộ phận + DPIA + CTIA (nếu chuyển ra nước ngoài)
 
 Ngoại lệ (mất ưu đãi): cung cấp dịch vụ xử lý dữ liệu; trực tiếp xử lý dữ liệu nhạy cảm; đạt >= 100.000 chủ thể (theo EY; cần đối chiếu)
```

---

## III. Case Studies thực tế

> Cách đọc: mỗi case đi theo **IRAC** (Issue - Rule - Application - Conclusion: vấn đề, quy tắc, áp dụng, kết luận), rồi diễn giải kinh doanh và bài học. Với case quốc tế, phần "quy tắc" ở nước sở tại chỉ nêu ở mức nguyên tắc; phần áp dụng sang Việt Nam là **phân tích giả định minh họa** chứ không phải kết luận pháp lý về doanh nghiệp (DN) cụ thể.

### 1. Case Study Thành công: Apple "App Tracking Transparency" (iOS 14.5, 2021): đồng ý rõ ràng như lợi thế cạnh tranh

#### Bối cảnh

Tháng 04/2021, Apple phát hành iOS 14.5 với tính năng **App Tracking Transparency (ATT)**: mỗi ứng dụng muốn theo dõi người dùng xuyên ứng dụng và website phải hiện hộp thoại hỏi xin phép theo cơ chế **chọn tham gia (opt-in)**, thay vì mặc định theo dõi. Khẩu hiệu thương mại của Apple xoay quanh quyền riêng tư như một đặc điểm sản phẩm. Các công ty sống bằng quảng cáo theo hành vi bị ảnh hưởng lớn.

#### Số liệu công khai (ước tính, cần kiểm chứng)

| Dữ kiện | Nội dung | Mức tin cậy |
|---|---|---|
| Thời điểm ra mắt | Tháng 04/2021 (iOS 14.5) | Công khai |
| Tác động lên Meta | Meta công bố trong báo cáo kết quả tài chính đầu 2022 rằng thay đổi này có thể gây tác động khoảng **10 tỷ USD** lên doanh thu năm 2022 | Do công ty tự nêu, ước tính; số thực tế khó tách khỏi yếu tố khác |
| Phản ứng của cơ quan cạnh tranh một số nước | Có điều tra/khiếu nại về việc Apple có tự ưu ái quảng cáo của mình hay không | Vụ việc còn tranh luận, không kết luận ở đây |

#### Phân tích theo IRAC (áp vào luật Việt Nam, giả định minh họa)

- **Vấn đề:** Một ứng dụng của SME Việt Nam (app đặt đồ ăn) muốn theo dõi hành vi người dùng để chạy quảng cáo có được làm "mặc định, tích sẵn" không?
- **Quy tắc:** Theo Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP: đồng ý phải **tự nguyện, rõ ràng, cụ thể, tách theo mục đích, không đặt mặc định, có bằng chứng, không coi im lặng là đồng ý** (mục 2.2). Dữ liệu theo dõi hành vi và dữ liệu sử dụng dịch vụ số thuộc nhóm nhạy cảm (mục 1.3). Quảng cáo theo hành vi không đồng ý bị phạt 50-70 triệu đồng (mục 2.11).
- **Áp dụng:** Mô hình opt-in của ATT **trùng gần như hoàn toàn** với chuẩn Việt Nam. Hộp thoại ATT: (1) hỏi riêng cho mục đích theo dõi; (2) không tích sẵn; (3) từ chối cũng dùng được ứng dụng; (4) rút lại được trong cài đặt. App đặt đồ ăn của SME nếu thiết kế "đồng ý một lần cho tất cả" thì **không đạt** chuẩn Việt Nam, bất kể nền tảng thiết bị có chặn hay không.
- **Kết luận:** Thiết kế đồng ý đúng chuẩn không chỉ để tránh phạt, mà còn buộc DN chuyển từ "theo dõi mọi thứ" sang **dữ liệu của chính mình (first-party data)**: email, lịch sử mua hàng, chương trình thành viên, có sự đồng ý rõ ràng.

#### Diễn giải kinh doanh

1. **Quyền riêng tư là thuộc tính sản phẩm**, có thể định giá và marketing. Với SME, câu "Chúng tôi không bán dữ liệu của bạn" là lời hứa thương hiệu có sức nặng nếu thật sự thực hiện.
2. **Rủi ro phụ thuộc nền tảng:** ai sống nhờ dữ liệu theo dõi của bên thứ ba sẽ mất doanh thu khi nền tảng đổi luật chơi. Tài sản bền vững hơn là **danh sách khách có đồng ý**.
3. **Trade-off thật:** tỷ lệ đồng ý thường thấp hơn kỳ vọng; vì vậy đo lại **chi phí thu hút khách (CAC)** khi thay đổi mô hình quảng cáo (xem `2-marketing/05-digital-marketing-growth-hacking.md`).

#### Bài học và hành động

- Thiết kế hộp thoại đồng ý **tách mục đích**, không dùng "dark pattern" (nút đồng ý to, nút từ chối ẩn).
- Xây **first-party data**: thu có chủ đích, giải thích lợi ích cho khách (điểm thưởng, ưu đãi đúng sở thích).
- Đo ba chỉ số: tỷ lệ đồng ý, tỷ lệ hủy đăng ký, CAC theo kênh.

### 2. Case Study Thất bại: Meta bị phạt 1,2 tỷ euro vì chuyển dữ liệu sang Mỹ (Ireland, 05/2023)

#### Bối cảnh

Ngày **12/05/2023**, Ủy ban Bảo vệ dữ liệu Ireland (Data Protection Commission, DPC) ban hành quyết định xử phạt **Meta Platforms Ireland 1,2 tỷ euro**, mức phạt GDPR lớn nhất tính đến thời điểm đó (theo thông tin công khai của DPC và báo chí). Căn cứ: Meta tiếp tục chuyển dữ liệu người dùng ở EU sang Mỹ dựa trên **điều khoản hợp đồng chuẩn (Standard Contractual Clauses, SCC)** mà không có biện pháp bổ sung đủ bảo vệ khỏi quyền truy cập của cơ quan tình báo Mỹ; vấn đề bắt nguồn từ phán quyết **Schrems II** (Tòa án Công lý EU, 07/2020) hủy cơ chế "Privacy Shield". DPC cũng yêu cầu **ngừng chuyển dữ liệu** trong 5 tháng và đưa hoạt động xử lý về đúng GDPR trong 6 tháng. Về sau EU thông qua khung **EU-US Data Privacy Framework** (quyết định tương thích 07/2023), làm giảm tính cấp bách thực tế. (Các chi tiết trên là thông tin công khai, nên đối chiếu thông cáo của DPC.)

#### Số liệu công khai

| Dữ kiện | Nội dung |
|---|---|
| Cơ quan | DPC Ireland, theo quyết định ràng buộc của Hội đồng Bảo vệ dữ liệu châu Âu (EDPB) |
| Mức phạt | 1,2 tỷ euro |
| Hành vi | Chuyển dữ liệu EU sang Mỹ bằng SCC thiếu biện pháp bổ sung |
| Biện pháp kèm | Dừng chuyển trong 5 tháng; đưa xử lý về tuân thủ trong 6 tháng |
| Trần phạt GDPR | 20 triệu euro hoặc 4% doanh thu toàn cầu (Điều 83) |

#### Phân tích theo IRAC (áp vào khung Việt Nam, giả định minh họa)

- **Vấn đề:** Nếu một nền tảng (hoặc SME) chuyển dữ liệu của người Việt sang máy chủ ở nước ngoài mà không làm đánh giá tác động chuyển dữ liệu và không có thỏa thuận đầy đủ, hậu quả là gì?
- **Quy tắc:** Dữ liệu ra nước ngoài (kể cả dùng cloud/server nước ngoài) cần lập hồ sơ đánh giá tác động chuyển dữ liệu (CTIA) gửi A05 trong 60 ngày; hợp đồng chuyển đủ nội dung; **trần phạt chuyển dữ liệu là 5% doanh thu năm liền trước hoặc 3 tỷ đồng** (nếu thấp hơn), có thể **đình chỉ chuyển 6-12 tháng** (mục 2.8; Nghị định 330/2026, theo Allen & Gledhill).
- **Áp dụng:** Điểm đáng học từ vụ việc là **cấu trúc rủi ro**: (1) phạt tiền tính theo doanh thu, không theo "số tiền cố định"; (2) **lệnh dừng chuyển dữ liệu** đe dọa trực tiếp mô hình kinh doanh hơn cả tiền phạt; (3) rủi ro bắt nguồn từ **cơ chế pháp lý của đối tác nước ngoài**, nên DN nhỏ dùng nền tảng nước ngoài cũng phải biết dữ liệu đang đi đâu. Khung Việt Nam tương tự về cấu trúc (phạt theo doanh thu, đình chỉ chuyển), dù chi tiết khác.
- **Kết luận:** Với SME, bài học không phải "đừng dùng dịch vụ nước ngoài" mà là **biết dữ liệu chảy đi đâu, có hợp đồng và có hồ sơ** trước khi chuyển; và **không giả định** nhà cung cấp lớn đã tuân thủ thay cho mình.

#### Diễn giải kinh doanh

- Chi phí tuân thủ nhỏ so với **chi phí gián đoạn**: lệnh dừng chuyển dữ liệu có thể làm tê liệt dịch vụ cloud, CRM, email marketing đặt ở nước ngoài.
- Mức phạt tính theo doanh thu khiến rủi ro **tăng theo tăng trưởng**; DN tăng trưởng nhanh phải nâng cấp tuân thủ trước khi qua ngưỡng 100.000 chủ thể dữ liệu (mất ưu đãi, mục 2.5.1).

#### Bài học và hành động

- Lập **danh mục nhà cung cấp** có xử lý dữ liệu khách và đánh dấu nhà cung cấp đặt máy chủ nước ngoài.
- Ưu tiên nhà cung cấp có **vùng dữ liệu tại khu vực/Việt Nam** hoặc cam kết hợp đồng rõ ràng.
- Có phương án B (di chuyển dữ liệu) nếu bị lệnh dừng.

### 3. Case Study SME Việt Nam (giả định minh họa): "Mỹ phẩm Lụa Việt" lộ file khách hàng và gửi SMS không xin phép

> Toàn bộ tên, số liệu dưới đây là **giả định minh họa** do tác giả tự đặt; mức phạt lấy khung từ mục 2.11 (theo Allen & Gledhill về Nghị định 330/2026, **cần đối chiếu**).

#### Bối cảnh

**Lụa Việt** là shop mỹ phẩm online ở TP.HCM, 12 nhân viên, doanh thu năm liền trước **24 tỷ đồng**, lợi nhuận ròng khoảng 6% (**1,44 tỷ đồng**). Có **48.000 khách hàng** trong cơ sở dữ liệu (tên, số điện thoại, địa chỉ, lịch sử mua, một số khách có ảnh CCCD đã gửi để cọc COD). Hiện trạng:

1. Form đặt hàng có **ô tích sẵn** "Tôi đồng ý nhận tin khuyến mãi", gộp chung với đồng ý giao hàng.
2. Gửi SMS khuyến mãi hằng tuần qua nhà cung cấp SMS, **không có cách hủy đăng ký**.
3. Nhân viên chia sẻ file Google Sheets "Danh sách khách VIP" cho agency quảng cáo, đặt quyền **"ai có đường dẫn đều xem được"**.
4. Ngày thứ Hai 07/12/2026, 08:00, chủ shop phát hiện file bị lộ **12.000 bản ghi** (tên, số điện thoại, địa chỉ); biết lúc 08:00 nhưng **đến thứ Bảy mới báo ai** và không lập biên bản.

Lụa Việt có 12 nhân viên, doanh thu 24 tỷ, kinh doanh thương mại: khả năng cao thuộc diện doanh nghiệp nhỏ (**cần đối chiếu tiêu chí DNNVV**), nên có thể được hưởng ân hạn DPO/DPIA, **nhưng ân hạn không miễn các lỗi trên**.

#### Phân tích theo IRAC

**Vấn đề 1: Đồng ý và marketing.**
- **Quy tắc:** Không được đặt đồng ý mặc định; tách mục đích; có cơ chế từ chối/rút; dùng dữ liệu cơ bản để quảng cáo cần đồng ý (mục 2.2, 2.13.3).
- **Áp dụng:** ô tích sẵn gộp mục đích → vi phạm "đồng ý mặc định, không tách mục đích" (30-50 triệu); SMS không có cách hủy → vi phạm "không có cơ chế từ chối/rút" khi quảng cáo (30-50 triệu).
- **Kết luận:** hai nhóm vi phạm riêng: nhóm đồng ý (30-50 triệu) và nhóm quảng cáo (30-50 triệu); cả hai được tính ở bảng bên dưới.

**Vấn đề 2: Lộ dữ liệu và thông báo.**
- **Quy tắc:** Báo A05 trong **72 giờ kể từ khi phát hiện** nếu có khả năng gây hại; lập biên bản; khắc phục (mục 2.7).
- **Áp dụng:** Phát hiện 07/12/2026 08:00 thì hạn là **10/12/2026 08:00**. Báo muộn (thứ Bảy 12/12) là quá hạn; không lập biên bản là vi phạm riêng. Việc lộ tên, số điện thoại, địa chỉ của 12.000 người có khả năng gây hại (lừa đảo, giả danh giao hàng) nên điều kiện báo cáo coi như thỏa.
- **Kết luận:** báo quá 72 giờ khi gây hại: **40-60 triệu đồng**; không lập biên bản: **10-20 triệu đồng**.

**Vấn đề 3: Giao dữ liệu cho agency.**
- **Quy tắc:** cần thỏa thuận xử lý bằng văn bản (mục đích, thời hạn, xóa/trả lại, trách nhiệm); đồng ý/căn cứ để chia sẻ (mục 2.4.2).
- **Áp dụng:** Giao file cho agency không có hợp đồng xử lý dữ liệu; cấp quyền "ai có link cũng xem" là lỗi bảo mật cơ bản.
- **Kết luận:** rủi ro phạt bảo mật và xử lý thêm; trong bài không tính tiền cụ thể vì chưa có mức riêng từ nguồn đã tra (cần đối chiếu Nghị định 330).

#### Bước tính mức phơi nhiễm phạt (đã kiểm tra bằng Python)

| Bước | Khoản mục | Thấp (triệu đồng) | Cao (triệu đồng) |
|---|---|---|---|
| 1 | Đồng ý mặc định, không tách mục đích | 30 | 50 |
| 2 | Báo vi phạm quá 72 giờ (gây hại nghiêm trọng) | 40 | 60 |
| 3 | Không lập biên bản vi phạm | 10 | 20 |
| 4 | Quảng cáo dùng dữ liệu cơ bản không đồng ý/không có cơ chế từ chối | 30 | 50 |
| | **Tổng** | **110** | **180** |

Phép tính: thấp = 30 + 40 + 10 + 30 = **110 triệu**; cao = 50 + 60 + 20 + 50 = **180 triệu**.

So với lợi nhuận ròng 1,44 tỷ đồng = 1.440 triệu: phạt chiếm **110 / 1.440 = 7,6%** đến **180 / 1.440 = 12,5%** lợi nhuận một năm.

**Thiệt hại ngoài phạt (giả định):** 12.000 khách bị lộ, giả sử **10% bỏ không mua nữa** = **1.200 khách**, mỗi khách mang lại doanh thu trọn đời trung bình **1,2 triệu đồng** => mất doanh thu **1.200 × 1,2 = 1.440 triệu đồng**. Tức thiệt hại doanh thu **gấp khoảng 8 đến 13 lần** mức phạt (1.440 / 180 = 8; 1.440 / 110 ≈ 13,1).

**Chi phí tuân thủ phòng ngừa (giả định, năm đầu):**

| Hạng mục | Triệu đồng |
|---|---|
| Quản lý đồng ý (form, banner, nhật ký) | 10 |
| Luật sư rà soát chính sách và hợp đồng xử lý | 15 |
| Đào tạo nhân viên | 5 |
| Bảo mật: 2FA, quản lý quyền, sao lưu | 12 |
| Kế hoạch sự cố và diễn tập | 8 |
| **Tổng** | **50** |

Chi phí phòng ngừa chỉ **50 triệu đồng**, thấp hơn cả mức phạt thấp nhất (110 triệu) và chưa bằng 4% thiệt hại doanh thu ước tính (50 / 1.440 ≈ 3,5%).

#### Diễn giải kinh doanh

- **Lỗi không nằm ở công nghệ mà ở quy trình:** một người nhân viên chia sẻ file sai quyền là đủ gây sự cố; tuân thủ phải "đo" bằng đào tạo, kiểm tra, nhật ký.
- **Phạt chỉ là phần nổi:** doanh thu mất do mất niềm tin lớn gấp nhiều lần. Dữ liệu khách là một phần **tài sản thương hiệu** (xem `2-marketing/04-brand-management.md`).
- **Ân hạn DN nhỏ không phải "giấy phép lười":** mọi lỗi trên không thuộc nhóm được miễn.

#### Bài học và hành động (30-60-90 ngày)

1. **Tuần 1:** khóa file chia sẻ, đổi quyền "chỉ người được mời", thu hồi link; báo A05 ngay nếu còn trong thời hạn; lập biên bản.
2. **Ngày 30:** sửa form đồng ý (không tích sẵn, tách mục đích), thêm "Hủy đăng ký" trong mọi SMS/email.
3. **Ngày 60:** ký thỏa thuận xử lý dữ liệu với agency và nhà cung cấp SMS; bật 2FA; phân quyền.
4. **Ngày 90:** diễn tập sự cố 72 giờ; cập nhật chính sách; báo cáo cho chủ DN.

### 4. Case Study SME Việt Nam (giả định minh họa): Startup edtech "Học Nhanh" dùng đám mây nước ngoài và bẫy ngưỡng 100.000 người dùng

> Giả định minh họa. Mức phạt theo khung Nghị định 330/2026 (theo Allen & Gledhill), ngưỡng ân hạn theo EY; **cần đối chiếu văn bản gốc**.

#### Bối cảnh

**Học Nhanh** là startup edtech (ứng dụng luyện thi cho học sinh cấp 3), thành lập 2024, doanh thu năm liền trước **18 tỷ đồng** (chủ yếu từ gói thành viên). Ứng dụng có **150.000 tài khoản** (đa số là học sinh dưới 18, một phần dưới 16), lưu trên **cloud ở nước ngoài**; có phân tích hành vi học, ghi chú bài làm. Ban điều hành tin rằng "startup được ân hạn 5 năm" nên chưa làm DPO, DPIA hay CTIA. Một sự cố cấu hình làm lộ dữ liệu **120.000 tài khoản**.

#### Phân tích theo IRAC

**Vấn đề 1: Có còn được hưởng ân hạn không?**
- **Quy tắc:** doanh nghiệp nhỏ/khởi nghiệp được ân hạn 5 năm từ 01/01/2026 nhưng **mất ân hạn** nếu trực tiếp xử lý **dữ liệu nhạy cảm** hoặc đạt ngưỡng **100.000 chủ thể dữ liệu cộng dồn** (theo EY; Tilleke ghi "số lượng lớn"; cần đối chiếu) (mục 2.5.1).
- **Áp dụng:** 150.000 tài khoản đã vượt 100.000; dữ liệu hành vi học tập và dữ liệu trẻ em có thể thuộc nhóm nhạy cảm/nhóm yếu thế (mục 1.3, 2.2.4).
- **Kết luận:** nhiều khả năng **không còn ân hạn**; phải có DPO/bộ phận (hoặc thuê ngoài), DPIA và CTIA.

**Vấn đề 2: Dùng cloud nước ngoài.**
- **Quy tắc:** dùng cloud nước ngoài là chuyển dữ liệu ra nước ngoài, cần CTIA trong 60 ngày (mục 2.8).
- **Áp dụng:** không làm CTIA, không có thỏa thuận chuyển đủ nội dung.
- **Kết luận:** vi phạm hồ sơ CTIA (30-50 triệu) và thiếu hợp đồng chuyển (50-100 triệu) là mức nền.

**Vấn đề 3: Hậu quả khi lộ 120.000 người.**
- **Quy tắc:** vi phạm gây lộ/mất dữ liệu từ **100.000 đến dưới 1 triệu** công dân bị phạt **2-3% doanh thu** năm liền trước (theo Allen & Gledhill).

#### Bước tính (đã kiểm tra bằng Python)

- Doanh thu năm liền trước: 18.000 triệu đồng.
- Phạt theo tỷ lệ 2%: **18.000 × 0,02 = 360 triệu đồng**.
- Phạt theo tỷ lệ 3%: **18.000 × 0,03 = 540 triệu đồng**.
- Biên độ: **360 đến 540 triệu đồng** cho riêng phần hậu quả; cộng mức nền hồ sơ/hợp đồng (30-50 triệu và 50-100 triệu), tổng khoảng **440 đến 690 triệu đồng** (360 + 30 + 50 = 440; 540 + 50 + 100 = 690).
- Tham chiếu: nếu mức tính ra thấp hơn ngưỡng, khung dự phòng là 200 triệu đến 3 tỷ đồng (theo nguồn thứ cấp).

Với gói thành viên giả định 600.000 đồng/năm: 440 triệu tương đương khoảng **733 gói thành viên** (440.000.000 / 600.000 ≈ 733); 690 triệu tương đương **1.150 gói**.

#### Diễn giải kinh doanh

- Ngưỡng 100.000 chủ thể là một **"cột mốc tuân thủ"**: vượt qua thì chi phí pháp lý nhảy vọt. Startup cần đưa "kế hoạch tuân thủ" vào lộ trình tăng trưởng, giống như kế hoạch vốn.
- Dữ liệu trẻ em là **vùng rủi ro cao nhất** về danh tiếng và pháp lý: quảng cáo nhắm trẻ dưới 16 tuổi cần đồng ý của người đại diện (mục 2.2.4).
- Nhà đầu tư/đối tác (due diligence) sẽ hỏi hồ sơ tuân thủ dữ liệu: thiếu là điểm trừ khi gọi vốn.

#### Bài học và hành động

1. **Đừng dựa vào cụm "startup được miễn 5 năm"**: kiểm tra từng ngoại lệ, đặc biệt ngưỡng chủ thể và dữ liệu nhạy cảm.
2. Làm **CTIA** trước khi dùng cloud nước ngoài; tìm vùng lưu trữ trong khu vực/Việt Nam nếu có.
3. Thiết kế **xác minh người đại diện hợp pháp** cho học sinh dưới 16 tuổi; tối thiểu hóa dữ liệu hành vi.
4. Chỉ định DPO (nội bộ hoặc thuê ngoài, tiêu chuẩn mục 2.5) khi sắp qua ngưỡng 100.000.

---

## IV. Ứng dụng cho SME

### 4.1. Ba câu hỏi đầu tiên mọi SME nên trả lời

| Câu hỏi | Gợi ý trả lời |
|---|---|
| **1. Tôi giữ dữ liệu cá nhân nào, của ai, ở đâu?** | Lập bảng: khách hàng (POS, sàn, Zalo), nhân viên (hợp đồng, lương, CCCD), ứng viên (CV), đối tác; nơi lưu (phần mềm, ổ cứng, giấy, cloud nước ngoài) |
| **2. Tôi có căn cứ hợp pháp để dùng nó cho mục đích đang làm không?** | Giao hàng: hợp đồng; quảng cáo: đồng ý riêng; chia sẻ cho bên thứ ba: thỏa thuận xử lý và đồng ý |
| **3. Nếu mất dữ liệu ngày mai, tôi làm gì trong 72 giờ?** | Có kế hoạch sự cố 1 trang, danh bạ (IT, luật sư, A05), mẫu thông báo |

### 4.2. Ma trận rủi ro theo loại hình SME

| Loại hình | Dữ liệu chính | Rủi ro lớn nhất | Ưu tiên |
|---|---|---|---|
| **Quán cà phê/nhà hàng** | Số điện thoại tích điểm, camera, wifi, đặt bàn | Camera quay khách, SMS khuyến mãi, danh sách khách VIP | Biển thông báo camera, đồng ý khi tích điểm, giới hạn truy cập camera |
| **Shop online/TMĐT** | Tên, số điện thoại, địa chỉ, lịch sử mua, CCCD cọc | Lộ file đơn hàng, quảng cáo lại không đồng ý, agency | Phân quyền, đồng ý tách mục đích, hợp đồng xử lý với agency, không giữ CCCD khi không cần |
| **Phòng khám/spa/gym** | Sức khỏe (nhạy cảm), ảnh trước-sau | Hồ sơ y tế/ảnh lộ; dùng ảnh khách làm quảng cáo | Đồng ý rõ ràng bằng văn bản, mã hóa, không đăng ảnh không có đồng ý |
| **Dịch vụ B2B/phần mềm** | Dữ liệu khách của khách (vai trò bên xử lý) | Hợp đồng xử lý, sự cố ảnh hưởng nhiều khách | Điều khoản xử lý dữ liệu, chứng chỉ bảo mật, DPO sớm |
| **Giáo dục/trung tâm** | Dữ liệu học viên, trẻ em | Dữ liệu trẻ em, quảng cáo nhắm trẻ | Đồng ý phụ huynh, tối thiểu hóa dữ liệu |
| **Tuyển dụng/nhân sự thuê ngoài** | CV, CCCD, lương | Lưu CV vô thời hạn, chuyển CV ra nước ngoài | Chính sách xóa ứng viên, hợp đồng với bên đối tác |

### 4.3. Những sai lầm thường gặp (Common mistakes)

1. **Dùng mẫu Nghị định 13/2023** cũ trong chính sách quyền riêng tư (đã bị thay).
2. **Tích sẵn ô đồng ý** hoặc gộp "đồng ý điều khoản" và "đồng ý nhận quảng cáo".
3. **Gửi dữ liệu khách qua Zalo/Messenger cá nhân**, không kiểm soát.
4. **Thu CCCD "cho chắc"**, giữ vô thời hạn.
5. **Không có sổ yêu cầu** của chủ thể; không biết ai nhận yêu cầu xóa.
6. **Nhờ agency chạy quảng cáo** mà không có thỏa thuận xử lý dữ liệu.
7. **Tin rằng nhỏ thì không bị kiểm tra**: ân hạn chỉ cho nghĩa vụ tổ chức, không cho các lỗi cốt lõi.
8. **Không báo sự cố trong 72 giờ** vì "sợ mất mặt".
9. **Đưa dữ liệu khách vào công cụ AI công cộng** không kiểm soát.
10. **Camera không biển báo**, truy cập đoạn ghi tùy tiện.

### 4.4. Cân nhắc chi phí - lợi ích (giả định minh họa)

Dùng số liệu case 3: phòng ngừa 50 triệu/năm so với phơi nhiễm phạt 110-180 triệu và thiệt hại doanh thu 1.440 triệu nếu có sự cố.

Giả sử xác suất xảy ra một sự cố lộ dữ liệu có hậu quả trong năm là **p = 5%** (giả định minh họa), thì thiệt hại kỳ vọng ≈ 0,05 × (180 + 1.440) = **81 triệu đồng** (0,05 × 1.620 = 81) mỗi năm, so với chi phí phòng ngừa 50 triệu và **giảm đáng kể p** (không chỉ giảm số tiền). Nếu phòng ngừa giảm p từ 5% xuống 1%, thiệt hại kỳ vọng còn 16,2 triệu, tiết kiệm khoảng 64,8 triệu, **lớn hơn 50 triệu chi phí** (đã kiểm tra). Đây chỉ là khung tư duy: các con số p tự đặt, **nên dùng số liệu doanh nghiệp mình**.

### 4.5. Quan hệ với hợp đồng, lao động, thương hiệu, cạnh tranh

- **Hợp đồng:** điều khoản dữ liệu cá nhân trong hợp đồng với nhà cung cấp, đại lý, khách B2B (xem `9-business-law-and-ethics/01-contract-law.md`).
- **Lao động:** quy chế giám sát, thỏa thuận bảo mật, quy chế xóa dữ liệu khi nghỉ việc (xem `04-employment-law.md`).
- **Thương hiệu:** niềm tin là nền của thương hiệu; một vụ lộ dữ liệu làm xói mòn (xem `2-marketing/04-brand-management.md`).
- **Cạnh tranh:** dùng dữ liệu để loại đối thủ, tự ưu tiên trên nền tảng có thể chạm luật cạnh tranh (xem `05-competition-law.md`).

---

## V. Tools & Templates

### 5.1. Công cụ tra cứu và theo dõi pháp luật (Việt Nam)

| Công cụ | Dùng để | Chi phí tham khảo (có thể thay đổi) |
|---|---|---|
| **thuvienphapluat.vn** | Tra văn bản, tình trạng hiệu lực, văn bản hợp nhất | Cơ bản miễn phí; gói LuatVietnam/TVPL trả phí khoảng vài trăm nghìn đến vài triệu đồng/năm |
| **vbpl.moj.gov.vn** | Cơ sở dữ liệu văn bản của Bộ Tư pháp | Miễn phí |
| **chinhphu.vn, congbao.chinhphu.vn** | Công báo, văn bản gốc, văn bản hợp nhất | Miễn phí |
| **Cổng thông tin của cơ quan chuyên trách bảo vệ dữ liệu cá nhân (Bộ Công an, A05)** | Biểu mẫu, hướng dẫn nộp hồ sơ (cần kiểm tra địa chỉ chính thức) | Miễn phí |
| **VCCI, các hãng luật (EY, PwC, KPMG, Tilleke, A&G)** | Bản tin pháp lý tóm tắt | Miễn phí (bản tin) |
| **Cơ quan thuế, cổng dịch vụ công** | Quy định hóa đơn điện tử/thuế (liên quan lưu trữ dữ liệu giao dịch) | Miễn phí |

### 5.2. Công cụ vận hành tuân thủ

| Nhu cầu | Lựa chọn | Chi phí tham khảo (có thể thay đổi) |
|---|---|---|
| **Quản lý đồng ý (consent management), banner cookie** | Plugin/dịch vụ banner (Cookiebot, OneTrust, các giải pháp trong nước), hoặc tự làm checkbox + log | 0 - vài triệu đồng/tháng tùy lượng truy cập |
| **Sổ yêu cầu chủ thể (DSAR log)** | Google Sheets/Notion có cột: ngày nhận, loại, hạn, người xử lý, ngày xong | Miễn phí |
| **Sơ đồ dữ liệu (data map)** | Bảng tính hoặc công cụ vẽ sơ đồ | Miễn phí |
| **Quản lý mật khẩu và 2FA** | Trình quản lý mật khẩu doanh nghiệp, ứng dụng xác thực | 0 - 60.000 đồng/người/tháng (ước tính) |
| **Sao lưu và mã hóa** | BitLocker/FileVault; sao lưu đám mây có mã hóa | 0,5 - 3 triệu đồng/năm (ước tính) |
| **Gửi email/SMS có hủy đăng ký** | Dịch vụ email marketing, nhà cung cấp SMS brandname hợp chuẩn | Theo gói |
| **DPO thuê ngoài** | Hãng luật/công ty tư vấn (đáp ứng tiêu chuẩn tổ chức ở 2.5) | Báo giá theo quy mô; ước tính vài triệu đến vài chục triệu đồng/tháng, rất dao động |
| **Hóa đơn điện tử** | Nhà cung cấp hóa đơn điện tử (MISA meInvoice, Viettel S-Invoice, VNPT, v.v.) | Khoảng vài trăm nghìn đến vài triệu đồng/năm (ước tính) |

### 5.3. Mẫu 1: Thông báo xử lý dữ liệu cá nhân (tham khảo, cần luật sư rà soát)

```
THÔNG BÁO VỀ XỬ LÝ DỮ LIỆU CÁ NHÂN

1. Chúng tôi là: [Tên DN, MST, địa chỉ, email liên hệ về dữ liệu].
2. Dữ liệu chúng tôi thu thập: [họ tên, số điện thoại, địa chỉ giao hàng, lịch sử mua...].
3. Mục đích: 
   (a) Giao hàng và chăm sóc đơn hàng (căn cứ: thực hiện giao dịch với bạn).
   (b) Gửi thông tin khuyến mãi [CHỈ KHI bạn tích chọn đồng ý riêng].
4. Bên nhận dữ liệu: [đơn vị vận chuyển, phần mềm kế toán/POS, ...]; 
   Dữ liệu có thể được lưu trên hệ thống đặt tại [Việt Nam / nước ngoài: tên nước].
5. Thời gian lưu: [vd 5 năm đối với chứng từ; 24 tháng đối với dữ liệu khuyến mãi không tương tác].
6. Quyền của bạn: xem, chỉnh sửa, rút đồng ý, hạn chế, phản đối, xóa, khiếu nại. 
   Gửi yêu cầu tới [email]. Chúng tôi phản hồi trong 02 ngày làm việc.
7. Bạn có thể từ chối mục (b) mà vẫn mua hàng bình thường.
[Ô đồng ý (b) để TRỐNG, không tích sẵn]
```

### 5.4. Mẫu 2: Điều khoản xử lý dữ liệu trong hợp đồng với bên xử lý (tham khảo)

```
ĐIỀU [..]. XỬ LÝ DỮ LIỆU CÁ NHÂN
1. Bên A là bên kiểm soát; Bên B là bên xử lý dữ liệu theo chỉ dẫn bằng văn bản của Bên A.
2. Mục đích xử lý: [..]. Loại dữ liệu: [..]. Chủ thể: [..]. Thời hạn xử lý: [..].
3. Bên B không sử dụng dữ liệu cho mục đích khác; không chuyển giao cho bên thứ ba 
   hoặc ra nước ngoài khi chưa có chấp thuận bằng văn bản của Bên A.
4. Bên B áp dụng biện pháp bảo mật [mã hóa, phân quyền, 2FA, ...].
5. Bên B thông báo cho Bên A NGAY (không quá [24] giờ) khi phát hiện vi phạm dữ liệu.
6. Bên B hỗ trợ Bên A đáp ứng yêu cầu của chủ thể trong thời hạn [..].
7. Khi chấm dứt hợp đồng, Bên B xóa hoặc trả lại dữ liệu trong [..] ngày và xác nhận bằng văn bản.
8. Quyền kiểm tra/đánh giá của Bên A; trách nhiệm bồi thường: [..].
```

### 5.5. Mẫu 3: Biển báo camera (tham khảo)

```
KHU VỰC ĐANG ĐƯỢC GHI HÌNH
Mục đích: bảo vệ an ninh, phòng chống mất cắp.
Thời gian lưu: [30] ngày. Đơn vị quản lý: [Tên DN]. Liên hệ: [email/điện thoại].
```

### 5.6. Mẫu 4: Sổ ghi nhận yêu cầu của chủ thể dữ liệu

| STT | Ngày nhận | Họ tên/liên hệ | Loại yêu cầu | Xác minh danh tính | Hạn phản hồi (2 ngày làm việc) | Hạn thực hiện (10-30 ngày) | Người xử lý | Ngày xong | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| 001 | | | Xóa/Xem/Sửa/Rút đồng ý | Có/Không | | | | | |

### 5.7. Mẫu 5: Quy trình ứng phó sự cố lộ dữ liệu (1 trang)

```
GIỜ 0   Phát hiện (ghi giờ chính xác) -> báo ngay người phụ trách dữ liệu
GIỜ 0-4 Cô lập: khóa tài khoản/đổi quyền/ngắt kết nối; bảo toàn chứng cứ (log, ảnh chụp)
GIỜ 4-24 Đánh giá: loại dữ liệu? bao nhiêu người? có dữ liệu nhạy cảm/vị trí/sinh trắc học? có gây hại?
GIỜ 24-48 Quyết định thông báo; soạn thông báo cơ quan chuyên trách (A05) và chủ thể nếu cần
GIỜ <= 72 Gửi thông báo cơ quan (từ lúc phát hiện)
SAU ĐÓ  Khắc phục, rút kinh nghiệm, lưu hồ sơ >= 5 năm
```

### 5.8. Bảng kiểm nhà cung cấp (Vendor checklist)

| Câu hỏi | Đạt/Không |
|---|---|
| Có hợp đồng xử lý dữ liệu với điều khoản mục 5.4? | |
| Dữ liệu lưu ở đâu (nước nào)? Có chuyển ra nước ngoài không? | |
| Có chứng chỉ bảo mật (ISO 27001/SOC 2)? | |
| Có thông báo sự cố cho chúng tôi trong bao lâu? | |
| Khi chấm dứt, có xóa/trả dữ liệu và xác nhận? | |
| Có dùng thầu phụ? Điều khoản thầu phụ? | |

### 5.9. Quy trình tuân thủ hằng năm (compliance calendar)

| Quý | Việc |
|---|---|
| Q1 | Rà soát sơ đồ dữ liệu; cập nhật chính sách; đào tạo nhân viên mới |
| Q2 | Kiểm tra quyền truy cập; kiểm tra nhà cung cấp; diễn tập sự cố |
| Q3 | Rà soát DPIA/CTIA (cập nhật 6 tháng một lần nếu có thay đổi); kiểm tra chiến dịch marketing |
| Q4 | Báo cáo tuân thủ cho chủ DN; lập kế hoạch năm sau; theo dõi văn bản mới |

---

## VI. Bài tập thực hành

> Mọi số liệu trong bài tập là **giả định minh họa**; đáp án dùng khung phạt ở mục 2.11 (cần đối chiếu Nghị định 330/2026).

### Bài 1. Xác định văn bản còn hiệu lực
Một đồng nghiệp đưa bạn bản chính sách quyền riêng tư dẫn chiếu "Nghị định 13/2023/NĐ-CP". Bạn xử lý thế nào?

**Đáp án.** Nghị định 13/2023 đã bị Nghị định 356/2025/NĐ-CP thay thế từ 01/01/2026. Cần cập nhật căn cứ pháp lý sang **Luật 91/2025/QH15 và Nghị định 356/2025**, rà soát danh mục dữ liệu nhạy cảm (mở rộng), điều khoản đồng ý (cấm mặc định), thời hạn đáp ứng yêu cầu, và biểu mẫu mới. Sự đồng ý đã thu hợp lệ trước 01/01/2026 vẫn có giá trị (mục 2.12).

### Bài 2. Phân loại dữ liệu
Phân loại: (a) họ tên và số điện thoại; (b) ảnh CCCD khách gửi để cọc đơn; (c) lịch sử giao dịch thẻ ngân hàng; (d) dữ liệu theo dõi hành vi duyệt web phục vụ quảng cáo; (e) vị trí GPS giao hàng.

**Đáp án.** (a) cơ bản. (b), (c), (d) nhạy cảm theo danh mục mở rộng của Nghị định 356 (theo EY, Luatvietnam). (e) dữ liệu vị trí là nhạy cảm; cần thông báo và cho từ chối (cần đối chiếu Điều 3, 4).

### Bài 3. Tính thời hạn thông báo vi phạm
Phát hiện lộ dữ liệu lúc 08:00 thứ Hai 07/12/2026. Hạn báo cơ quan chuyên trách là khi nào?

**Đáp án.** 72 giờ kể từ khi phát hiện: **08:00 thứ Năm 10/12/2026** (đã tính bằng Python: 07/12 08:00 + 72 giờ = 10/12 08:00). Nếu báo sau mốc đó khi gây hại nghiêm trọng, thuộc nhóm phạt 40-60 triệu đồng.

### Bài 4. Tính thời hạn xử lý yêu cầu xóa
Khách yêu cầu xóa dữ liệu ngày 07/12/2026. (a) Nếu chỉ DN xử lý; (b) nếu có bên xử lý tham gia, hạn thực hiện là khi nào? Hạn phản hồi?

**Đáp án.** Phản hồi trong **2 ngày làm việc** (đến thứ Tư 09/12/2026). (a) Thực hiện trong **20 ngày**: 07/12 + 20 = **27/12/2026**. (b) Có bên xử lý: **30 ngày**: 07/12 + 30 = **06/01/2027**. Gia hạn một lần, tối đa 20 ngày, nếu có lý do (theo EY, Luatvietnam; cần đối chiếu Điều 5).

### Bài 5. Mức phạt chuyển dữ liệu
Công ty A có doanh thu năm liền trước 50 tỷ đồng, gây lộ dữ liệu của 1,2 triệu công dân khi chuyển ra nước ngoài trái quy định. Tính biên độ phạt theo tỷ lệ.

**Đáp án.** Từ 1 triệu công dân trở lên: **3-5% doanh thu**: 50.000 × 3% = **1.500 triệu đồng**; 50.000 × 5% = **2.500 triệu đồng**. Tức 1,5 đến 2,5 tỷ đồng (đã kiểm tra). Cần đối chiếu cách xác định "doanh thu".

### Bài 6. Mua bán dữ liệu
Công ty B bán danh sách 20.000 khách hàng thu về 400 triệu đồng và không có đồng ý của chủ thể. Mức phạt tối đa?

**Đáp án.** Trần là **10 lần khoản thu**: 400 × 10 = **4.000 triệu đồng**, lớn hơn mốc 3 tỷ nên áp trần 4 tỷ đồng (đã kiểm tra); nếu mức tính ra thấp hơn 3 tỷ thì áp mốc 3 tỷ đồng (theo Allen & Gledhill, Tilleke; cần đối chiếu). Ngoài ra có thể bị tịch thu khoản thu bất hợp pháp và truy cứu trách nhiệm hình sự nếu đủ yếu tố.

### Bài 7. Ân hạn của SME
Công ty C có 40 nhân viên, doanh thu 30 tỷ đồng (giả định thuộc diện doanh nghiệp nhỏ), là startup bán phần mềm quản lý khách hàng cho 800 doanh nghiệp, **xử lý dữ liệu cá nhân thay mặt khách hàng**. C có được ân hạn DPO không?

**Đáp án.** Nhiều khả năng **không**: ân hạn không áp dụng cho DN **cung cấp dịch vụ xử lý dữ liệu cá nhân** (theo EY; cần đối chiếu Điều 41-42). C là bên xử lý; cần DPO/bộ phận (có thể thuê ngoài), và hồ sơ đánh giá theo quy định.

### Bài 8. Camera quán cà phê (case mini)
Quán lắp 6 camera, một camera hướng vào quầy nhân viên, một vào khu để đồ nhân viên, đoạn ghi lưu 1 năm, chủ quán gửi đoạn ghi vào nhóm Zalo để "nhắc nhân viên". Chỉ ra vấn đề.

**Đáp án.** (1) Không có biển thông báo mục đích, thời hạn. (2) Camera ở khu để đồ gây xâm phạm riêng tư, mục đích không tương xứng. (3) Lưu 1 năm có thể quá mức cần thiết (tối thiểu hóa lưu trữ). (4) Gửi đoạn ghi vào nhóm Zalo là xử lý ngoài mục đích an ninh, rủi ro danh dự nhân viên và giám sát không thông báo (phạt 50-70 triệu đồng theo Allen & Gledhill). Khuyến nghị: biển báo, bỏ camera khu riêng tư, rút thời gian lưu (ví dụ 30-90 ngày, ước tính), quy chế truy cập, văn bản thông báo cho nhân viên.

### Bài 9. Thiết kế đồng ý
Thiết kế lại form đặt hàng để tuân thủ.

**Đáp án.** Hai ô tích **riêng, để trống**: (1) "Tôi đồng ý cho [DN] dùng thông tin để xử lý đơn hàng" (bắt buộc cho giao dịch, căn cứ thực hiện hợp đồng nên không phải ô đồng ý) và (2) "Tôi muốn nhận tin khuyến mãi qua SMS/email" (tùy chọn, **không tích sẵn**). Đường dẫn "Chính sách quyền riêng tư". Cách hủy đăng ký trong mỗi tin. Lưu log thời điểm, phiên bản chính sách, nội dung hiển thị.

### Bài 10. Phân tích tổng hợp (tình huống)
Một công ty thương mại điện tử có doanh thu 80 tỷ đồng muốn đưa toàn bộ danh sách 200.000 khách lên một nền tảng quảng cáo nước ngoài để tạo tệp khách tương tự (lookalike). Liệt kê các bước tuân thủ.

**Đáp án.** (1) Xác định căn cứ: quảng cáo cần đồng ý; kiểm tra khách đã đồng ý dùng cho quảng cáo chưa; lọc người không đồng ý. (2) Là chuyển dữ liệu cho bên xử lý/bên thứ ba ra nước ngoài: lập CTIA, nộp A05 trong 60 ngày; thỏa thuận xử lý dữ liệu. (3) 200.000 chủ thể vượt ngưỡng 100.000, nếu từng nghĩ là DN nhỏ thì **không còn ân hạn** (theo EY). (4) Khử nhận dạng/băm (hash) dữ liệu trước khi tải, hạn chế trường dữ liệu. (5) DPO/bộ phận, DPIA. (6) Cơ chế từ chối/rút dễ dàng. Rủi ro: phạt theo nhóm quảng cáo và chuyển dữ liệu (tới 5% doanh thu = 4 tỷ đồng nếu tính trên 80 tỷ, theo trần lý thuyết; 80.000 × 5% = 4.000 triệu, đã kiểm tra).

---

## PHỤ LỤC: CHECKLIST BẢO MẬT DỮ LIỆU CÁ NHÂN TỔNG HỢP

### A. Nhận diện và pháp lý
□ Đã xác định mình là bên kiểm soát, bên xử lý hay cả hai cho từng quy trình
□ Đã lập sơ đồ dữ liệu: nguồn, nơi lưu, người truy cập, bên nhận, thời gian lưu
□ Đã phân loại dữ liệu cơ bản và nhạy cảm theo Nghị định 356/2025 (không còn dùng danh mục Nghị định 13/2023)
□ Chính sách quyền riêng tư dẫn chiếu Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP
□ Đã xác định mình có thuộc diện ân hạn (hộ kinh doanh/siêu nhỏ/nhỏ/khởi nghiệp) và không rơi vào ngoại lệ (dịch vụ xử lý dữ liệu, dữ liệu nhạy cảm trực tiếp, ngưỡng 100.000 chủ thể)

### B. Đồng ý và căn cứ
□ Mọi mục đích có căn cứ hợp pháp hoặc đồng ý hợp lệ
□ Ô đồng ý không tích sẵn; tách mục đích; không coi im lặng là đồng ý
□ Có bằng chứng đồng ý (thời điểm, phiên bản, nội dung)
□ Có cơ chế rút đồng ý dễ như lúc cho
□ Dữ liệu trẻ em: có đồng ý người đại diện; quảng cáo nhắm trẻ dưới 16 tuổi có đồng ý
□ Không mua bán dữ liệu cá nhân; chuyển giao hợp lệ có thỏa thuận

### C. Quyền chủ thể
□ Có kênh tiếp nhận yêu cầu và người phụ trách
□ Có sổ yêu cầu; phản hồi trong 2 ngày làm việc; thực hiện trong 10-30 ngày tùy loại
□ Có quy trình xác minh danh tính người yêu cầu

### D. Bảo mật kỹ thuật và tổ chức
□ 2FA cho tài khoản trọng yếu; phân quyền theo vai trò; thu hồi quyền khi nghỉ việc
□ Mã hóa thiết bị và sao lưu 3-2-1; thử khôi phục
□ Cập nhật bản vá; chống mã độc; tách mạng khách/nội bộ
□ Đào tạo nhân viên hằng năm; quy định không chia sẻ dữ liệu khách qua kênh cá nhân
□ Kế hoạch ứng phó sự cố 72 giờ; mẫu thông báo; diễn tập

### E. Nhà cung cấp, chuyển dữ liệu
□ Danh mục nhà cung cấp có xử lý dữ liệu; hợp đồng xử lý đủ điều khoản
□ Đã xác định dữ liệu có ra nước ngoài (kể cả cloud, công cụ quảng cáo, AI)
□ Đã làm hoặc xác định được miễn hồ sơ đánh giá tác động chuyển dữ liệu (CTIA, hạn 60 ngày)
□ Có phương án nếu bị đình chỉ chuyển dữ liệu

### F. Hồ sơ đánh giá tác động và DPO
□ Đã xác định cần/miễn DPIA và CTIA; nếu cần, đã nộp đúng mẫu và cập nhật định kỳ 6 tháng
□ Đã chỉ định DPO/bộ phận hoặc thuê dịch vụ đáp ứng tiêu chuẩn (hoặc ghi nhận ân hạn, có kế hoạch trước khi hết ân hạn/vượt ngưỡng)

### G. Nhân sự, khách hàng, marketing
□ Chính sách tuyển dụng: xóa CV không trúng tuyển; không thu dữ liệu không liên quan
□ Chính sách nhân viên: giám sát có thông báo; xóa/lưu theo thời hạn khi nghỉ việc
□ SMS/email/cuộc gọi quảng cáo có đồng ý hoặc cơ chế từ chối; có hủy đăng ký
□ Cookie/theo dõi hành vi: banner, tách mục đích, cho từ chối
□ Camera: biển báo, mục đích, thời gian lưu, hạn chế truy cập, tránh khu riêng tư
□ Công cụ AI: chính sách không đưa dữ liệu cá nhân vào AI công cộng; hệ thống AI có đánh giá tuân thủ

### H. Duy trì
□ Theo dõi văn bản mới (Nghị định 91/2020 thay thế? Luật An ninh mạng 2025? hướng dẫn mới) và Công báo
□ Rà soát tuân thủ hằng quý; báo cáo cho chủ DN
□ Biết rõ mức phạt tham khảo: 20-100 triệu (nhiều hành vi), tới 5% doanh thu (chuyển dữ liệu), tới 10 lần khoản thu (mua bán dữ liệu), trần 3 tỷ (cần đối chiếu Nghị định 330/2026)

### I. Bảng tổng hợp mốc thời gian và số liệu cần nhớ

| Mục | Số liệu |
|---|---|
| Luật 91/2025/QH15 | Thông qua 26/06/2025; hiệu lực 01/01/2026 |
| Nghị định 356/2025/NĐ-CP | 31/12/2025; hiệu lực 01/01/2026; thay Nghị định 13/2023 |
| Nghị định 330/2026/NĐ-CP | 19/08/2026; xử phạt |
| Luật Dữ liệu 60/2024/QH15 | Hiệu lực 01/07/2025 |
| Luật An ninh mạng 116/2025/QH15 | Hiệu lực 01/07/2026; thay Luật 24/2018 |
| Thông báo vi phạm | 72 giờ kể từ khi phát hiện |
| Phản hồi yêu cầu chủ thể | 2 ngày làm việc; thực hiện 10-30 ngày |
| CTIA | Nộp A05 trong 60 ngày kể từ ngày chuyển |
| Cập nhật hồ sơ | Mỗi 6 tháng hoặc 10 ngày khi có thay đổi lớn |
| Ân hạn DN nhỏ/khởi nghiệp | 5 năm từ 01/01/2026 (cần đối chiếu ngoại lệ) |
| Ngưỡng ngoại lệ ân hạn | 100.000 chủ thể (theo EY; cần đối chiếu) |
| Trẻ em | Quảng cáo nhắm dưới 16 tuổi cần đồng ý người đại diện; từ 7 tuổi: cần cả trẻ và người đại diện cho dữ liệu riêng tư |

---

*Tài liệu tham khảo: Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 (26/06/2025, hiệu lực 01/01/2026); Nghị định 356/2025/NĐ-CP (31/12/2025, thay Nghị định 13/2023/NĐ-CP); Nghị định 330/2026/NĐ-CP (19/08/2026, xử phạt vi phạm hành chính về an ninh mạng và bảo vệ dữ liệu cá nhân; số hiệu theo EY, PwC, Tilleke, Allen & Gledhill; một trang thuvienphapluat.vn niêm yết Nghị định 363/2026/NĐ-CP về xử phạt lĩnh vực dữ liệu, chưa kiểm chứng); Luật Dữ liệu 60/2024/QH15 và Nghị định 165/2025/NĐ-CP; Luật An ninh mạng 116/2025/QH15; Luật Giao dịch điện tử 20/2023/QH15; Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15; Luật Thương mại điện tử 122/2025/QH15; Nghị định 91/2020/NĐ-CP (chống tin nhắn rác; có dự thảo thay thế 09/2026, cần đối chiếu); Bộ luật Hình sự 2015 (cần đối chiếu điều khoản); EY Vietnam (Legal alert 07/2025 và 03/2026), PwC Vietnam (01/2026, 09/2026), KPMG Vietnam (2025), Tilleke & Gibbins, Allen & Gledhill, Luatvietnam.vn, VCCI, hatinh.gov.vn, moj.gov.vn (tra 21/12/2026; chưa đọc được toàn văn gốc); GDPR - Quy định (EU) 2016/679 (Điều 3, 6, 9, 33, 35, 37, 83; Chương V), phán quyết Schrems II (CJEU, 07/2020), quyết định của DPC Ireland đối với Meta (12/05/2023), Apple iOS 14.5 App Tracking Transparency (04/2021), PDPA Singapore 2012 (sửa 2020), PDPA Thái Lan B.E. 2562 (2019) (kiến thức nền, cần đối chiếu EUR-Lex, PDPC); xem thêm `7-human-resource-management/05-labor-relations.md`, `9-business-law-and-ethics/01-contract-law.md`, `04-employment-law.md`, `05-competition-law.md`, `2-marketing/04-brand-management.md` (đây là tài liệu học tập, không phải tư vấn pháp lý; cần đối chiếu văn bản hiện hành và hỏi luật sư).*
