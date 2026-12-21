# 06. Pháp luật Thuế cho Chủ doanh nghiệp (Tax Law & Tax Compliance)

> **Mục tiêu**: Giúp chủ doanh nghiệp và người học MBA (kể cả người chưa có nền tảng pháp lý) hiểu thuế như một **chi phí có thể quản trị**: biết từng loại thuế sinh ra để làm gì, văn bản nào đang điều chỉnh (đến 12/2026), khoản chi nào được trừ, hóa đơn chứng từ cần gì, sai thì mất bao nhiêu, và đâu là ranh giới giữa **lập kế hoạch thuế hợp pháp** với **trốn thuế**.

> **Cảnh báo pháp lý (quan trọng)**: Tài liệu này phục vụ **học tập và quản trị**, KHÔNG phải tư vấn pháp lý hay tư vấn thuế. Hệ thống thuế Việt Nam đang thay đổi rất nhanh: trong giai đoạn 2025-2026 hầu hết các luật thuế chính (TNDN, GTGT, TNCN, TTĐB, Quản lý thuế) đã được ban hành mới hoặc sửa đổi, kéo theo hàng loạt nghị định, thông tư hướng dẫn có hiệu lực **01/10/2025, 15/12/2025, 01/01/2026, 05/03/2026, 24/04/2026, 01/07/2026** và một số mốc sẽ hết hiệu lực **31/12/2026**. Toàn bộ dẫn chiếu dưới đây được tra cứu **tháng 12/2026** chủ yếu từ cổng tin pháp luật, báo chính thống và bản tin của các hãng tư vấn (EY, PwC, KPMG, Crowe, Forvis Mazars, VCCI, MISA...); **chưa đối chiếu toàn văn trên Công báo**, nhiều trang nguồn mâu thuẫn nhau ở chi tiết. Chỗ nào ghi "cần đối chiếu" là chưa kiểm chứng được. Trước khi kê khai, quyết toán hay xử lý tranh chấp, hãy đối chiếu văn bản hợp nhất và hỏi kế toán trưởng, tư vấn thuế, luật sư hoặc cơ quan thuế.

> **Phân công với file khác**: Kỹ thuật ghi sổ, lập báo cáo tài chính, khấu hao, giá thành xem [../4-accounting/01-financial-accounting.md](../4-accounting/01-financial-accounting.md), [../4-accounting/03-cost-accounting.md](../4-accounting/03-cost-accounting.md); công thức NPV, WACC, lá chắn thuế lãi vay xem [../3-financial/03-cost-of-capital.md](../3-financial/03-cost-of-capital.md) và [../3-financial/04-capital-structure.md](../3-financial/04-capital-structure.md); tiền lương, phụ cấp, thu nhập tổng thể xem [../7-human-resource-management/04-compensation-and-benefits.md](../7-human-resource-management/04-compensation-and-benefits.md); hợp đồng lao động, bảo hiểm bắt buộc, thanh tra lao động xem [04-employment-law.md](04-employment-law.md); hợp đồng, hóa đơn trong giao dịch xem [01-contract-law.md](01-contract-law.md); loại hình doanh nghiệp, giải thể xem [02-corporate-law.md](02-corporate-law.md). File này **không lặp công thức kế toán**; chỉ dùng công thức khi cần để minh họa quy tắc thuế.

> **Quy ước số liệu**: Số ghi "giả định minh họa" là số tự thiết kế (đã kiểm tra bằng Python) để làm rõ cách tính, không phải số liệu thật của doanh nghiệp nào. Vụ việc thật chỉ nêu ở mức công khai; chi tiết chưa kiểm chứng ghi "cần kiểm chứng".

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist tuân thủ thuế tổng hợp

---

## I. Khái niệm & Lý thuyết

### 1.1. Tại sao có thuế? Thuế dưới góc nhìn của người làm kinh doanh

**Thuế (Tax)** là khoản đóng góp bắt buộc, không hoàn trả trực tiếp, mà tổ chức, cá nhân nộp cho Nhà nước theo luật để Nhà nước chi cho hàng hóa công (đường, trường, an ninh, pháp luật). Về kinh tế, đây là hệ quả của vấn đề "người ăn theo" (free-rider) trong hàng hóa công (xem [../8-ECONOMICS/05-externalities-and-public-goods.md](../8-ECONOMICS/05-externalities-and-public-goods.md)): nếu không bắt buộc, ai cũng muốn hưởng mà không đóng.

Với chủ doanh nghiệp, thuế vừa là **nghĩa vụ pháp lý** vừa là **một dòng chi phí lớn nhất không nằm trong tầm kiểm soát giá**. Bốn điều cần nhớ ngay từ đầu:

1. **Thuế là "đối tác thầm lặng" của mọi dòng tiền.** Mỗi lần bán hàng (GTGT), có lãi (TNDN), trả lương (TNCN), nhập khẩu (thuế nhập khẩu) hoặc chia lợi nhuận (TNCN cổ tức) đều có thuế đi kèm. Quyết định kinh doanh không tính thuế giống như tính giá bán mà quên chi phí nguyên liệu.
2. **Thuế có tính "tự khai, tự nộp, hậu kiểm" (self-assessment).** Từ cuối những năm 2000, Việt Nam chuyển dần từ "cơ quan thuế ấn định" sang "doanh nghiệp tự khai, tự tính, tự nộp"; Nhà nước đổi lại bằng **hậu kiểm** (thanh tra, kiểm tra, đối chiếu dữ liệu hóa đơn). Nghĩa là trách nhiệm chứng minh nằm ở doanh nghiệp: sổ sách, hóa đơn, hợp đồng, chứng từ thanh toán.
3. **Rủi ro thuế là rủi ro dài hạn.** Thời hiệu truy thu có thể tới nhiều năm (xem mục 2.12), nên một sai sót năm nay có thể bị đòi lại kèm tiền chậm nộp và tiền phạt khi bán công ty, gọi vốn hoặc IPO (due diligence).
4. **Hệ thống thuế đang chuyển sang "quản lý bằng dữ liệu".** Hóa đơn điện tử, định danh cá nhân, kết nối ngân hàng, dữ liệu sàn thương mại điện tử giúp cơ quan thuế đối chiếu tự động; "kẽ hở nhỏ" ngày càng khó tồn tại.

### 1.2. Bản đồ văn bản pháp luật thuế (tra cứu 12/2026)

Lưu ý: giai đoạn 2025-2026 là giai đoạn "đại thay máu" của luật thuế Việt Nam. Nếu bạn đọc tài liệu cũ hơn 2025 (Luật Quản lý thuế 38/2019, Luật TNDN 14/2008, Luật TNCN 04/2007, nghị định 126/2020, 123/2020, 132/2020...), nhiều nội dung đã bị thay thế.

| Nhóm | Văn bản chính (hiện hành/mới nhất tra được) | Hiệu lực | Ghi chú |
|---|---|---|---|
| **Quản lý thuế** | Luật Quản lý thuế **108/2025/QH15** (10/12/2025) | **01/07/2026** (riêng Điều 13 và Điều 26 về hóa đơn điện tử của hộ kinh doanh: 01/01/2026) | Thay Luật 38/2019/QH14. Thuế phát sinh trước 01/07/2026 vẫn xử lý theo luật cũ (nguồn tra được ghi nhận như vậy, một nguồn ghi mốc khác; cần đối chiếu). Một bản hợp nhất có ghi sửa nhỏ bởi Luật 15/2026/QH16 (23/08/2026) về quyền được bồi thường của người nộp thuế |
| | Nghị định **252/2026/NĐ-CP** (30/06/2026) | 01/07/2026 | Hướng dẫn Luật QLT 108/2025; thay NĐ 126/2020 (và một số nghị định khác) |
| | Thông tư **89/2026/TT-BTC** | 01/07/2026 (theo nguồn thứ cấp) | Hướng dẫn thủ tục khai thuế; cần đối chiếu |
| **Xử phạt thuế, hóa đơn** | Nghị định **125/2020/NĐ-CP**, sửa bởi **102/2021**, **310/2025/NĐ-CP** (hiệu lực 16/01/2026), **291/2026/NĐ-CP** (21/07/2026) | như ghi | Văn bản hợp nhất **27/2026/VBHN-NĐ-BTC** (27/08/2026) theo nguồn thứ cấp, cần đối chiếu |
| **Hóa đơn, chứng từ** | Nghị định **254/2026/NĐ-CP** (30/06/2026), Thông tư **91/2026/TT-BTC** | **01/07/2026** | Thay NĐ 123/2020 (đã sửa bởi NĐ 70/2025) và thay TT 32/2025 (trước đó TT 78/2021) |
| **Thuế TNDN** | Luật **67/2025/QH15** (14/06/2025) | **01/10/2025**, áp dụng từ kỳ tính thuế 2025 | Thay Luật 14/2008. Nghị định hướng dẫn **320/2025/NĐ-CP** (hiệu lực 15/12/2025); sửa bởi **141/2026/NĐ-CP** (29/04/2026, hiệu lực 01/01/2026). Có Thông tư **20/2026/TT-BTC** (cần đối chiếu) |
| **Thuế GTGT** | Luật **48/2024/QH15** (26/11/2024), sửa bởi Luật **149/2025/QH15** (11/12/2025) và Luật **09/2026/QH16** (24/04/2026) | 01/07/2025; sửa đổi từ 01/01/2026 | Hướng dẫn: NĐ 181/2025/NĐ-CP (cần đối chiếu); giảm tạm thời: NQ **204/2025/QH15**, NĐ **174/2025/NĐ-CP** |
| **Thuế TNCN** | Luật **109/2025/QH15** | Nguồn ghi 01/07/2026; **riêng thu nhập tiền lương và kinh doanh áp dụng từ kỳ tính thuế 2026** | Thay Luật 04/2007 và các luật sửa đổi. Hướng dẫn: NĐ **253/2026/NĐ-CP** (30/06/2026, hiệu lực 01/07/2026). Giảm trừ gia cảnh: NQ **110/2025/UBTVQH15** |
| **Thuế TTĐB** | Luật **66/2025/QH15** (14/06/2025) | 01/01/2026 | Thay Luật 2008. Sửa một phần bởi Luật 09/2026/QH16 (xe điện chạy pin) |
| **Hộ kinh doanh** | Nghị định **68/2026/NĐ-CP** (hiệu lực 05/03/2026, theo nguồn thứ cấp), sửa bởi **141/2026/NĐ-CP**; Công văn 1410/CT-CS (10/03/2026) | từ kỳ 2026 | Bỏ thuế khoán; Thông tư **18/2026/TT-BTC** (theo CV 1410, cần đối chiếu) |
| **Giao dịch liên kết** | Nghị định **255/2026/NĐ-CP** (30/06/2026) | 01/07/2026, áp dụng từ kỳ tính thuế TNDN 2026 | **Thay NĐ 132/2020 và NĐ 20/2025**. Kế thừa phần lớn khung của 132; chi tiết chưa đọc toàn văn |
| **Xuất nhập khẩu** | Luật Thuế XK, thuế NK **107/2016/QH13** (văn bản hợp nhất **96/VBHN-VPQH**, 31/03/2026), sửa bởi Luật **90/2025/QH15** (từ 01/07/2025); Biểu thuế: NĐ 26/2023 sửa bởi NĐ 199/2025 | như ghi | Cần đối chiếu biểu thuế cập nhật khi tra mã HS |
| **Nhà thầu nước ngoài** | Thông tư 103/2014/TT-BTC bị thay thế từng phần (nguồn thứ cấp: TT 20/2026 về TNDN, TT 89/2026 về thủ tục) | 2026 | Nguồn mâu thuẫn về mốc, cần đối chiếu |

> **Nguyên tắc đọc bảng này**: (1) luôn hỏi "văn bản này áp dụng cho **kỳ tính thuế nào**" (khác với ngày hiệu lực); (2) luật thường ghi "Chính phủ quy định", nên con số thật nằm ở nghị định; (3) khi hai nguồn mâu thuẫn, tin văn bản gốc trên Công báo, cổng của Bộ Tài chính, Cục Thuế.

### 1.3. Phân loại thuế và "ai nộp, ai chịu"

| Tiêu chí | Thuế trực thu (Direct tax) | Thuế gián thu (Indirect tax) |
|---|---|---|
| Ví dụ | TNDN, TNCN | GTGT, TTĐB, thuế nhập khẩu |
| Người nộp = người chịu? | Có (người nộp chịu thuế trực tiếp) | Không (doanh nghiệp thu hộ từ người mua, nộp cho Nhà nước) |
| Rủi ro với doanh nghiệp | Tính sai lợi nhuận chịu thuế | Quên xuất hóa đơn, khấu trừ sai, mất tiền "thu hộ" |
| Cách quản trị | Kiểm soát chi phí hợp lệ | Kiểm soát hóa đơn đầu vào/đầu ra |

Ví dụ gián thu: quán cà phê bán ly 50.000 đồng (chưa thuế), GTGT 8% (đang giảm) thành 54.000 đồng; 4.000 đồng là **tiền thu hộ**, không phải doanh thu. Nếu không nộp, doanh nghiệp "chiếm dụng" tiền của Nhà nước và gánh rủi ro rất nặng (xem mục 2.12).

### 1.4. Vòng đời nghĩa vụ thuế của một doanh nghiệp

```
 Thành lập ---> Đăng ký thuế (MST, hóa đơn điện tử, chữ ký số)
     |
     v
 Hoạt động hằng ngày: lập hóa đơn --> ghi sổ --> kê khai GTGT (tháng/quý)
     |                                              |
     |  trả lương --> khấu trừ TNCN --> nộp/khai    |
     v                                              v
 Cuối năm: quyết toán TNDN (cuối tháng thứ 3) + quyết toán TNCN (cuối tháng thứ 4/ủy quyền)
     |
     v
 Hậu kiểm: đối chiếu dữ liệu, kiểm tra, thanh tra; nếu sai -> khai bổ sung/nộp phạt
     |
     v
 Tổ chức lại/giải thể: hoàn thành nghĩa vụ thuế, quyết toán, đóng mã số thuế
```

### 1.5. Bốn nguyên tắc nền khi học thuế

1. **Thuế bám sự thật kinh tế và chứng từ** (substance and documentation): khoản chi phải có thật, liên quan kinh doanh, có hóa đơn hợp pháp, thanh toán hợp lệ.
2. **Thời điểm ghi nhận** (timing): GTGT, TNDN, TNCN mỗi loại có "thời điểm phát sinh nghĩa vụ" khác nhau; kế toán và thuế có thể lệch kỳ.
3. **Luật thuế quy định, kế toán chỉ là điểm xuất phát**: lợi nhuận kế toán ≠ thu nhập chịu thuế. Chênh lệch tạm thời/vĩnh viễn là nguồn gốc của "điều chỉnh tăng/giảm" khi quyết toán (xem mục 2.3).
4. **Tuân thủ tự nguyện nhận ưu đãi, vi phạm nhận chế tài**: hệ thống phân loại rủi ro (hạng tuân thủ) quyết định tần suất bị kiểm tra.

### 1.6. Tuân thủ thuế dưới góc nhìn tài chính doanh nghiệp

Thuế làm giảm dòng tiền tự do (FCF) và ảnh hưởng chi phí vốn (lá chắn thuế lãi vay). Nhưng thuế không phải thứ để "giảm bằng mọi giá": **chi phí kỳ vọng của vi phạm** = (xác suất bị phát hiện × (thuế truy thu + phạt + tiền chậm nộp)) + chi phí uy tín + chi phí cơ hội (bị đình chỉ hóa đơn, cấm xuất cảnh người đại diện, mất cơ hội gọi vốn, đấu thầu). Chương này đi theo khung: **hiểu quy tắc để tránh sai (compliance) và tận dụng hợp pháp (planning)**, không để "cái giá của sự sai" vượt xa khoản thuế tiết kiệm.

---

## II. Chi tiết từng thành phần

### 2.1. Thuế GTGT (Value Added Tax - VAT)

#### 2.1.1. Tại sao có GTGT? Logic "đánh thuế trên phần giá trị tăng thêm"

Trước khi có GTGT, nhiều nước dùng thuế doanh thu "tầng nấc": hàng hóa qua 4 khâu bị đánh thuế 4 lần, chồng lên nhau (double taxation, "thuế đánh thuế"). GTGT (do Maurice Lauré, Pháp, đưa vào áp dụng năm 1954) giải quyết bằng cách: mỗi khâu chỉ nộp thuế trên **phần giá trị mình tạo thêm**, bằng cách trừ đi thuế đã trả ở đầu vào:

```
VAT phải nộp = VAT đầu ra - VAT đầu vào được khấu trừ
```

Ví dụ (giả định): nhà máy bán vải 100 (VAT 10 = 10); xưởng may mua vải (đầu vào 10), bán áo 160 (VAT đầu ra 16), nộp 16 - 10 = 6; cửa hàng bán 200 (VAT 20), nộp 20 - 16 = 4. Tổng 10 + 6 + 4 = 20 = 10% × giá bán cuối 200. Ai cũng chỉ nộp phần giá trị tăng thêm, tổng thuế vẫn bằng thuế suất × giá cuối.

#### 2.1.2. Khung hiện hành

| Nội dung | Quy định (tra 12/2026) | Cần lưu ý |
|---|---|---|
| Luật nền | Luật 48/2024/QH15 (hiệu lực 01/07/2025) + Luật 149/2025/QH15 + Luật 09/2026/QH16 | Hai luật sửa đổi chỉnh nhóm không chịu thuế và ngưỡng hộ kinh doanh |
| Thuế suất | 0% (xuất khẩu...), 5%, 10% | Danh mục 5% mở rộng sang một số hàng trước đây không chịu thuế (vd phân bón, máy móc nông nghiệp theo nguồn thứ cấp) |
| Giảm tạm thời | Giảm 2 điểm % (10% xuống 8%) theo NQ 204/2025/QH15 cho nhóm hàng hóa, dịch vụ thuộc khoản 3 Điều 9 Luật 48/2024, trừ một số nhóm loại trừ | **Hiệu lực 01/07/2025 đến hết 31/12/2026**. Tại 12/2026 chưa tra được văn bản gia hạn: **từ 01/01/2027 nếu không có văn bản mới, quay về 10%** |
| Không chịu thuế (hộ, cá nhân kinh doanh) | Doanh thu năm từ ngưỡng do Chính phủ quy định trở xuống | Luật 149/2025 ghi 500 triệu; Luật 09/2026/QH16 giao Chính phủ quy định; **NĐ 141/2026/NĐ-CP nâng lên 1 tỷ đồng/năm**, hiệu lực 01/01/2026 |
| Khấu trừ đầu vào | Cần hóa đơn hợp pháp và chứng từ thanh toán không dùng tiền mặt theo luật | Ngưỡng cụ thể (5 triệu hay 20 triệu) các nguồn tra được **không thống nhất**; đối chiếu NĐ 181/2025 và Luật 48/2024 Điều 14 |
| Hoàn thuế | Có điều kiện; luật bổ sung hành vi bị cấm trong khấu trừ, hoàn thuế (Điều 13 theo nguồn); Luật QLT 108 hướng tới hoàn thuế tự động theo quản lý rủi ro | Doanh nghiệp xuất khẩu chú ý hồ sơ chứng từ thanh toán qua ngân hàng |

#### 2.1.3. Tác động kinh doanh của mốc 31/12/2026

Nếu doanh nghiệp bán hàng nhóm đang được giảm 2%, từ 01/01/2027 (không có gia hạn) VAT đầu ra tăng từ 8% lên 10% trên cùng doanh thu chưa thuế. Với doanh thu 12 tỷ/năm (giả định), VAT đầu ra tăng 240 triệu (xem case 3.3). Bài toán quản trị: tăng giá niêm yết, đổi cơ cấu hợp đồng, rà soát bảng giá, hợp đồng dài hạn có ghi "đã gồm VAT" hay chưa.

### 2.2. Thuế TNDN (Corporate Income Tax - CIT)

#### 2.2.1. Tại sao đánh thuế lợi nhuận doanh nghiệp?

Doanh nghiệp là pháp nhân độc lập, hưởng lợi từ hạ tầng và bảo hộ pháp lý của Nhà nước, nên đóng thuế trên **thu nhập chịu thuế** (không phải trên doanh thu). Chính vì đánh trên lợi nhuận, khái niệm **chi phí được trừ** quyết định số thuế: nhiều chi phí hợp lệ, thu nhập chịu thuế thấp. Đây là lý do phần lớn tranh chấp thuế TNDN nằm ở chi phí (mục 2.3).

#### 2.2.2. Thuế suất và đối tượng (Luật 67/2025/QH15)

| Nhóm | Thuế suất | Cách xác định |
|---|---|---|
| Phổ thông | **20%** | Trừ các trường hợp dưới đây |
| Doanh nghiệp nhỏ | **15%** | Tổng doanh thu năm **không quá 3 tỷ đồng** |
| Doanh nghiệp vừa và nhỏ | **17%** | Tổng doanh thu năm **trên 3 tỷ đến không quá 50 tỷ đồng** |
| Dầu khí | 25% đến 50% | Thủ tướng quyết định theo hợp đồng |
| Tài nguyên quý hiếm | 50% (40% nếu ≥70% diện tích mỏ ở địa bàn đặc biệt khó khăn) | Vàng, bạc, đất hiếm... |

Doanh thu dùng để chọn mức 15%/17% là **tổng doanh thu của kỳ tính thuế liền trước**, xác định theo quy định của Chính phủ (NĐ 320/2025). Một nguồn tư vấn ghi sai ngưỡng 17% ("trên 3 đến 5 tỷ"); đối chiếu nguồn luật gốc cho thấy ngưỡng đúng là 50 tỷ. Doanh nghiệp mới thành lập cần đọc kỹ cách xác định kỳ đầu (nghị định hướng dẫn).

**Miễn thuế TNDN cho doanh nghiệp rất nhỏ**: Luật 09/2026/QH16 bổ sung khoản 14a (theo luật) cho phép miễn thuế với doanh nghiệp có tổng doanh thu năm từ mức Chính phủ quy định trở xuống; **NĐ 141/2026/NĐ-CP** quy định **1 tỷ đồng/năm** (bổ sung khoản 15 Điều 4 NĐ 320/2025), hiệu lực từ 01/01/2026. Điều kiện chính (theo nguồn thứ cấp): doanh nghiệp thành lập theo luật Việt Nam; doanh thu = bán hàng, dịch vụ + doanh thu tài chính + thu nhập khác của năm liền trước; **không áp dụng** nếu là công ty con hoặc có quan hệ liên kết mà bên liên kết không đủ điều kiện miễn; doanh nghiệp mới thành lập nếu dự kiến doanh thu ≤1 tỷ thì không phải tạm nộp. Cần đối chiếu nghị định gốc về cách quy đổi kỳ tính thuế dưới 12 tháng.

#### 2.2.3. Công thức xác định thuế TNDN

```
Thu nhập chịu thuế = Doanh thu - Chi phí được trừ + Thu nhập khác
                   = Lợi nhuận kế toán trước thuế + Điều chỉnh tăng (chi phí không được trừ) - Điều chỉnh giảm
Thuế TNDN phải nộp = Thu nhập tính thuế (sau chuyển lỗ) × Thuế suất
```

- **Chuyển lỗ**: lỗ của năm trước được chuyển để trừ lợi nhuận các năm sau trong thời hạn theo luật (trước đây tối đa 5 năm; cần đối chiếu Luật 67/2025 Điều tương ứng).
- **Tạm nộp quý**: doanh nghiệp tạm nộp theo quý, quyết toán cuối năm; theo nguồn thứ cấp có quy định không phải nộp bù tiền chậm nộp nếu tạm nộp đủ một tỷ lệ tối thiểu của số quyết toán (tỷ lệ cần đối chiếu NĐ 320/2025 và NĐ 252/2026).

### 2.3. Chi phí được trừ và không được trừ (trọng tâm tuân thủ TNDN)

#### 2.3.1. Tại sao có quy định này? Logic "ba điều kiện + chống lạm dụng"

Nếu cho trừ mọi khoản chi, doanh nghiệp có thể "đưa chi tiêu cá nhân vào chi phí" để giảm thuế. Vì vậy luật đặt 3 lớp điều kiện:

```
   Chi phí được trừ = (1) Thực tế phát sinh, liên quan đến sản xuất kinh doanh
                   + (2) Có hóa đơn, chứng từ hợp pháp
                   + (3) Thanh toán không dùng tiền mặt nếu từ 5 triệu đồng trở lên (hóa đơn/lần)
   Và KHÔNG thuộc danh mục chi phí không được trừ (khoản 2 Điều 9 Luật 67/2025)
```

Ngưỡng thanh toán không dùng tiền mặt: **từ 5 triệu đồng** theo điểm c khoản 1 Điều 9 NĐ 320/2025 (nguồn thứ cấp), giảm từ **20 triệu** trước đây. Ngưỡng này áp dụng cho từng hóa đơn mua hàng hóa, dịch vụ; cũng được các nguồn mô tả là áp dụng với chi trả lương, thưởng từng lần từ 5 triệu (một nguồn nói Bộ Tài chính có phản hồi ngày 02/04/2026 nhưng nội dung chưa đọc đủ). Cần đối chiếu.

#### 2.3.2. Bảng tổng hợp các nhóm chi phí thường gặp (theo nguồn thứ cấp MISA, có đối chiếu cảnh báo)

| Nhóm | Điều kiện được trừ | Không được trừ / giới hạn | Mức độ chắc chắn |
|---|---|---|---|
| Chứng từ | Hóa đơn hợp pháp; chứng từ thanh toán không tiền mặt từ 5 triệu | Không hóa đơn (trừ trường hợp bảng kê thu mua 01/TNDN: nông, lâm, thủy sản, phế liệu... mua từ người trực tiếp sản xuất, kèm chứng từ) | Khá chắc |
| Lương, thưởng | Ghi rõ điều kiện, mức hưởng trong hợp đồng/quy chế/thỏa ước; thực chi, có chứng từ; thanh toán đúng hạn nộp quyết toán | Lương không chi thực tế; lương của chủ doanh nghiệp tư nhân, chủ công ty TNHH một thành viên là cá nhân | Khá chắc |
| Phúc lợi | Chi cho người lao động trong phạm vi **1 tháng lương bình quân** (lương thực chi chia 12) | Phần vượt 1 tháng lương bình quân | Khá chắc |
| Bảo hiểm tự nguyện, hưu trí bổ sung, nhân thọ | Trong hạn mức luật | Phần vượt **5 triệu đồng/tháng/người** (nguồn có chỗ ghi 1 triệu, mâu thuẫn, cần đối chiếu) | Chưa chắc |
| Khấu hao ô tô | Ô tô từ 9 chỗ trở xuống: nguyên giá trên mức **1,6 tỷ** không được trích khấu hao vào chi phí | Ngoại lệ: ô tô dùng kinh doanh vận tải hành khách, du lịch, khách sạn, dạy lái | Khá chắc |
| Lãi vay | Có hợp đồng, chứng từ; vay tổ chức tín dụng trong mức lãi suất; đã góp đủ vốn điều lệ | Lãi tương ứng vốn điều lệ còn thiếu, lãi vốn hóa; vay ngoài hệ thống tín dụng vượt trần lãi suất Bộ luật Dân sự; vay bên liên kết vượt trần theo nghị định giao dịch liên kết (mục 2.9) | Khá chắc |
| Tiền phạt | Không | Phạt vi phạm hành chính (giao thông, đăng ký kinh doanh, kế toán, thuế) và tiền chậm nộp thuế | Chắc |
| Tài trợ, từ thiện | Đúng danh mục (giáo dục, y tế, thiên tai, nhà đại đoàn kết...), qua tổ chức có chức năng, đủ hồ sơ | Ngoài danh mục | Khá chắc |
| Dự phòng | Trích lập đúng điều kiện, có hồ sơ | Trích thừa hoặc thiếu chứng từ | Khá chắc |
| Chi không liên quan kinh doanh | Không | Chi sinh hoạt cá nhân, gia đình chủ sở hữu | Chắc |
| Thuế | Không | Thuế TNDN của chính doanh nghiệp; thuế GTGT đầu vào đã khấu trừ hoặc hoàn | Chắc |
| Lỗ tỷ giá | Lỗ tỷ giá do đánh giá lại nợ phải trả: được trừ | Lỗ tỷ giá do đánh giá lại tài sản có gốc ngoại tệ (tiền, phải thu): không được trừ | Theo nguồn thứ cấp |

**Danh mục đầy đủ phải đọc ở Điều 9 Luật 67/2025/QH15 và Điều 9, Điều 10 NĐ 320/2025/NĐ-CP**; bảng trên chỉ là bản đồ định hướng.

#### 2.3.3. Chênh lệch kế toán và thuế (kết nối với kế toán)

Lợi nhuận kế toán (xem [../4-accounting/01-financial-accounting.md](../4-accounting/01-financial-accounting.md)) khác thu nhập chịu thuế vì:

- **Chênh lệch vĩnh viễn**: khoản kế toán ghi nhận là chi phí nhưng luật thuế không cho trừ (tiền phạt, phúc lợi vượt trần, phần khấu hao xe vượt 1,6 tỷ). Gây ra thuế TNDN thực tế cao hơn tính trên lợi nhuận kế toán.
- **Chênh lệch tạm thời**: khác nhau về thời điểm (khấu hao nhanh/chậm, trích trước, dự phòng) làm phát sinh thuế hoãn lại, về sau tự đảo ngược.

Chi tiết bút toán xem file kế toán; ở đây chỉ nhớ: **bảng điều chỉnh từ lợi nhuận kế toán sang thu nhập chịu thuế phải có trong hồ sơ quyết toán và giải trình được từng dòng**.

### 2.4. Thuế thu nhập cá nhân (Personal Income Tax - PIT) và nghĩa vụ của doanh nghiệp

#### 2.4.1. Tại sao có thuế lũy tiến và giảm trừ gia cảnh?

Thuế lũy tiến (progressive tax) đánh thuế suất cao hơn trên **phần thu nhập tăng thêm**: người thu nhập cao đóng tỷ lệ lớn hơn, với giả định "một đồng tăng thêm" của người giàu có độ thỏa dụng biên thấp hơn. Giảm trừ gia cảnh (Family deduction) xác định phần thu nhập tối thiểu để sống và nuôi người phụ thuộc, nên không bị đánh thuế. Công thức "tính trên phần vượt từng bậc" tránh hiện tượng nhảy thuế đột ngột khi chạm ngưỡng.

#### 2.4.2. Khung hiện hành (Luật 109/2025/QH15, NĐ 253/2026/NĐ-CP, NQ 110/2025/UBTVQH15)

| Nội dung | Quy định tra được | Ghi chú |
|---|---|---|
| Hiệu lực | Luật: nguồn ghi 01/07/2026; **tiền lương, tiền công và thu nhập kinh doanh của cá nhân cư trú áp dụng từ kỳ tính thuế 2026** | Nghĩa là quyết toán năm 2026 đã theo luật mới |
| Giảm trừ bản thân | **15,5 triệu đồng/tháng** (186 triệu/năm), trước đây 11 triệu | NQ 110/2025/UBTVQH15 (17/10/2025) |
| Giảm trừ mỗi người phụ thuộc | **6,2 triệu đồng/tháng**, trước đây 4,4 triệu | NĐ 253 mở rộng phụ thuộc: con thành niên mất năng lực hành vi dân sự hoặc không có khả năng lao động (theo nguồn) |
| Biểu thuế lũy tiến (thu nhập tính thuế/tháng) | 5 bậc: đến 10 triệu: 5%; trên 10 đến 30: 10%; trên 30 đến 60: 20%; trên 60 đến 100: 30%; trên 100: 35% | Bảng EY; một nguồn khác ghi thuế suất khác (5%, 15%, 25%...), **mâu thuẫn**; chọn bảng của EY vì nhất quán với các nguồn lặp lại, vẫn cần đối chiếu Điều 9 Luật |
| Khoản miễn thuế mới | Tiền lương làm thêm giờ, làm đêm, tiền nghỉ phép năm chưa nghỉ (theo đúng luật lao động) | NĐ 253 yêu cầu lưu bảng chấm công/bảng lương; phần vượt luật vẫn chịu thuế |
| Ăn giữa ca, ăn trưa | Không tính vào thu nhập chịu thuế tới **1,2 triệu đồng/người/tháng** (phần vượt chịu thuế) | Theo nguồn thứ cấp, áp dụng từ 01/07/2026; hiện vật (bữa ăn, phiếu ăn) không bị tính thuế |
| Trợ cấp thôi việc, mất việc | Miễn thuế (kể cả phần vượt mức tối thiểu theo quy chế nếu theo nguồn thứ cấp) | Cần đối chiếu |
| Giảm trừ chi phí y tế, giáo dục | Tối đa 47 triệu/năm cho bản thân và người phụ thuộc (23 triệu y tế + 24 triệu giáo dục), cần hóa đơn đứng tên | Nguồn einvoice.vn; cần đối chiếu |
| Khấu trừ 10% thu nhập vãng lai | Ngưỡng **5 triệu/lần** (trước đây 2 triệu) cho cá nhân cư trú không ký HĐLĐ hoặc ký dưới 3 tháng; dưới 5 triệu chỉ khấu trừ khi người nhận yêu cầu | Cá nhân có cam kết thu nhập dưới ngưỡng có thể không bị khấu trừ |
| Hộ, cá nhân kinh doanh | Xem mục 2.6 | Ngưỡng miễn thuế |
| Tài sản số, vàng miếng | Thuế suất toàn phần 0,1% trên giá chuyển nhượng (theo EY, cần đối chiếu) | Dành cho cá nhân |

**Điểm tránh nhầm (rất thường gặp)**: "Thu nhập 28,6 triệu/tháng không phải đóng thuế" (nguồn tóm tắt: 15,5 triệu giảm trừ + khoản bảo hiểm bắt buộc) chỉ đúng với người **độc thân, có đóng bảo hiểm bắt buộc tiêu chuẩn**; người có người phụ thuộc, hoặc không đóng bảo hiểm, ngưỡng khác.

#### 2.4.3. Doanh nghiệp là "người khấu trừ thuế hộ Nhà nước"

Doanh nghiệp (người sử dụng lao động, NSDLĐ) có 3 nghĩa vụ: (1) khấu trừ thuế từ lương theo biểu lũy tiến tạm tính hằng tháng; (2) khai, nộp thuế khấu trừ (tháng/quý); (3) cấp chứng từ khấu trừ, hỗ trợ quyết toán (tự quyết toán hoặc ủy quyền). Nếu không khấu trừ khi đáng ra phải khấu trừ, doanh nghiệp bị truy thu và phạt như thể mình là người nộp thuế (rủi ro "trả lương net" mà không nộp thuế thay).

Chi tiết lương, thưởng, phụ cấp, bảo hiểm bắt buộc, hợp đồng lao động xem [04-employment-law.md](04-employment-law.md) (mục 2.4.2 và 2.8) và [../7-human-resource-management/04-compensation-and-benefits.md](../7-human-resource-management/04-compensation-and-benefits.md). Với **hợp đồng khoán việc/dịch vụ cho cá nhân**: phân biệt "quan hệ lao động trá hình" (rủi ro bảo hiểm, như đã nêu ở file lao động) và "thu nhập vãng lai" (khấu trừ 10% khi đạt ngưỡng).

**Thu nhập cổ tức, chuyển nhượng vốn của cá nhân**: Luật 109/2025 có nhóm thuế suất toàn phần; chi tiết mức (như 5% cổ tức, 0,1% giá chuyển nhượng chứng khoán và các mức cho chuyển nhượng vốn) **cần đối chiếu văn bản gốc**, tài liệu này không khẳng định số.

### 2.5. Thuế tiêu thụ đặc biệt (TTĐB - Excise Tax)

**Tại sao có TTĐB?** Để "điều tiết tiêu dùng": đánh thuế cao hơn lên hàng hóa gây tác động ngoại biên tiêu cực (thuốc lá, rượu bia, đồ uống nhiều đường) hoặc xa xỉ (ô tô, du thuyền, karaoke...), vừa tăng thu vừa hạn chế tiêu dùng. Đây là ứng dụng trực tiếp của khái niệm ngoại tác tiêu cực (thuế Pigou, xem [../8-ECONOMICS/05-externalities-and-public-goods.md](../8-ECONOMICS/05-externalities-and-public-goods.md)).

| Nội dung | Thông tin tra được (cần đối chiếu) |
|---|---|
| Luật nền | Luật **66/2025/QH15**, hiệu lực **01/01/2026**, thay Luật 2008; hợp nhất 111/VBHN-VPQH (20/05/2026) |
| Rượu, bia | Thuế suất tăng theo lộ trình đến 2031 (một nguồn: 65% năm 2026 lên 90% năm 2031 với bia và rượu từ 20 độ; rượu dưới 20 độ từ 35% lên 60%). **Đối chiếu Điều 8 Luật** |
| Nước giải khát có đường | Nước giải khát theo tiêu chuẩn với hàm lượng đường trên 5g/100ml; thuế suất **8% từ 01/01/2027, 10% từ 01/01/2028** (theo một nguồn) |
| Ô tô điện chạy pin dưới 24 chỗ | Ưu đãi kéo dài đến hết 2030 theo Luật 09/2026/QH16: xe từ 9 chỗ trở xuống 3% (lên 11% từ 2031), 10 đến dưới 16 chỗ 2% (7%), 16 đến dưới 24 chỗ 1% (4%) |
| Đối tượng nộp | Doanh nghiệp sản xuất, nhập khẩu; **kinh doanh dịch vụ chịu TTĐB** (vũ trường, karaoke, massage, trò chơi điện tử có thưởng...) |
| Khấu trừ | Thuế TTĐB đã nộp ở khâu nguyên liệu được khấu trừ khi sản xuất hàng chịu TTĐB (nguyên tắc; điều kiện cần đối chiếu) |

**Tác động kinh doanh**: Quán ăn, đại lý nước giải khát cần dự báo giá vốn tăng từ 2027 do thuế TTĐB trên đồ uống nhiều đường; doanh nghiệp F&B nên thử nghiệm đồ uống ít đường, thay đổi công thức, điều chỉnh bảng giá (kết nối [../2-marketing/10-pricing-strategies.md](../2-marketing/10-pricing-strategies.md)).

### 2.6. Hộ kinh doanh và cá nhân kinh doanh: từ "thuế khoán" sang "tự kê khai"

#### 2.6.1. Tại sao bỏ thuế khoán?

**Thuế khoán** là cơ quan thuế ấn định một mức thuế cố định theo năm dựa trên ước tính doanh thu. Ưu điểm: đơn giản; nhược điểm: không công bằng (hộ doanh thu thật lớn nhưng được khoán thấp), không khuyến khích minh bạch, khó kết nối dữ liệu hóa đơn. Cải cách 2025-2026 đưa hộ kinh doanh sang **tự khai, tự tính, tự nộp** (self-assessment) như doanh nghiệp, kèm hóa đơn điện tử và dữ liệu thanh toán.

#### 2.6.2. Khung hiện hành (Luật QLT 108/2025, Luật 109/2025, NĐ 68/2026, NĐ 141/2026)

| Nội dung | Quy định tra được | Nguồn/ghi chú |
|---|---|---|
| Ngưỡng không chịu GTGT, không nộp TNCN | **1 tỷ đồng/năm** (NĐ 141/2026, hiệu lực 01/01/2026); NĐ 68 ban đầu ghi 500 triệu | NĐ 141 sửa "500 triệu" thành "1 tỷ" tại nhiều điều khoản |
| Trên ngưỡng: GTGT | Tính trực tiếp trên doanh thu theo tỷ lệ phần trăm theo ngành | Một nguồn nói tính trên **phần vượt ngưỡng**, nguồn khác nói trên **toàn bộ doanh thu**: mâu thuẫn, cần đối chiếu NĐ 68 đã sửa |
| Trên ngưỡng: TNCN | Doanh thu trên ngưỡng đến 3 tỷ: chọn (a) theo tỷ lệ ngành trên doanh thu hoặc (b) thu nhập tính thuế × thuế suất; trên 3 tỷ: chỉ (b). Theo Luật 109 (EY): nhóm (b) có thuế suất 15% (dưới 3 tỷ), 17% (3 đến 50 tỷ), 20% (trên 50 tỷ) trên (doanh thu - chi phí) | Giữ phương pháp thu nhập tối thiểu **2 năm liên tục** (theo nguồn). **Cần đối chiếu**: ngưỡng trừ ban đầu nay 500 triệu hay 1 tỷ |
| Cho thuê bất động sản | (Doanh thu - ngưỡng miễn) × 5% (theo EY) | Không gồm lưu trú |
| Khai thuế | Dưới ngưỡng: thông báo doanh thu trước 31/01 năm sau; trên ngưỡng: khai theo quý (nộp cuối tháng đầu quý sau), trên 50 tỷ khai theo tháng (trước ngày 20) | Theo nguồn thứ cấp NĐ 68 |
| Hóa đơn điện tử | Doanh thu năm **trên 1 tỷ**: bắt buộc hóa đơn điện tử **có mã** của cơ quan thuế hoặc hóa đơn từ máy tính tiền kết nối dữ liệu; từ 1 tỷ trở xuống: tự nguyện | NĐ 141 sửa khoản 5 Điều 8 NĐ 68; đăng ký trong 30 ngày kể từ ngày cuối kỳ tính thuế vượt ngưỡng |
| Sàn thương mại điện tử | Nếu nền tảng có cả chức năng đặt hàng và thanh toán: **nền tảng khấu trừ, khai và nộp thay**; không đủ hai chức năng: hộ tự khai | Luật QLT 108/2025 |
| Chuyển đổi từ khoán | Lập bảng kê hàng tồn kho, máy móc, thiết bị tại **31/12/2025** để làm căn cứ chi phí 2026; gửi cùng hồ sơ khai quý I/2026 | NĐ 68 theo nguồn thứ cấp |
| Chi phí được trừ (hộ dùng phương pháp thu nhập) | Có hóa đơn, chứng từ; từ 5 triệu thanh toán không tiền mặt | Giống logic doanh nghiệp |
| Sổ kế toán, tài khoản ngân hàng | Chế độ kế toán đơn giản hóa cho hộ do Bộ Tài chính hướng dẫn; yêu cầu thanh toán, tài khoản ngân hàng phục vụ quản lý thuế | **Chưa tra được số hiệu thông tư chế độ kế toán hộ kinh doanh; cần đối chiếu** |
| Lệ phí môn bài | Nhiều nguồn ghi bãi bỏ lệ phí môn bài từ 01/01/2026 | Cần đối chiếu (nguồn có nhắc NQ 198/2025/QH15 liên quan môn bài) |

**Hộ kinh doanh hay công ty?** Quyết định chuyển đổi là quyết định quản trị lớn: hộ kinh doanh chịu trách nhiệm vô hạn, nhưng thuế/sổ sách nhẹ hơn; công ty TNHH/cổ phần giới hạn trách nhiệm, hưởng thuế suất 15-17% cho doanh thu nhỏ, minh bạch hơn khi gọi vốn. Với doanh thu năm trên 3 tỷ, so sánh đồng thời: thuế TNCN hộ (17%, doanh thu - chi phí) với TNDN 17% + thuế cổ tức khi chia (xem [02-corporate-law.md](02-corporate-law.md)).

### 2.7. Thuế xuất khẩu, thuế nhập khẩu (Customs Duties)

**Tại sao có thuế nhập khẩu?** Bảo hộ sản xuất trong nước, điều tiết cán cân thương mại, tạo nguồn thu. Với doanh nghiệp, nhập khẩu liên quan **ba lớp thuế**: thuế nhập khẩu, thuế TTĐB (nếu thuộc diện), **VAT nhập khẩu** (được khấu trừ đầu vào nếu đủ điều kiện).

| Yếu tố | Nội dung | Rủi ro thường gặp |
|---|---|---|
| Căn cứ tính thuế | Trị giá hải quan, số lượng, **mã HS (Harmonized System)**, thuế suất, xuất xứ | Sai mã HS, khai thấp trị giá, thiếu chứng từ xuất xứ |
| Ba loại thuế suất | Thông thường, ưu đãi (MFN), ưu đãi đặc biệt theo FTA (cần C/O hợp lệ) | Dùng C/O sai quy tắc xuất xứ -> truy thu |
| Luật nền | Luật 107/2016/QH13, sửa đổi bởi Luật 90/2025/QH15 (01/07/2025); văn bản hợp nhất 96/VBHN-VPQH (31/03/2026) | Biểu thuế thay đổi thường xuyên |
| Biểu thuế | NĐ 26/2023 sửa bởi NĐ 199/2025 (08/07/2025) | **Cần tra mã HS trên biểu hiện hành** |
| Ưu đãi | Hàng nhập để sản xuất xuất khẩu, miễn/hoàn thuế theo điều kiện (hàng hóa thực sự xuất khẩu) | Không theo dõi định mức |

Bài học thực hành: doanh nghiệp SME nhập khẩu nên (1) xin **phân loại trước mã số** khi mặt hàng khó phân loại; (2) lưu hợp đồng, hóa đơn thương mại, vận đơn, chứng từ thanh toán; (3) kiểm tra thuế suất ưu đãi đặc biệt FTA trước khi định giá bán. Chi tiết thương mại quốc tế và tỷ giá xem [../8-ECONOMICS/10-international-trade.md](../8-ECONOMICS/10-international-trade.md) và [../8-ECONOMICS/08-exchange-rates.md](../8-ECONOMICS/08-exchange-rates.md).

### 2.8. Thuế nhà thầu (Foreign Contractor Tax - FCT)

**Tại sao có thuế nhà thầu?** Nhà thầu/cá nhân nước ngoài kiếm thu nhập tại Việt Nam nhưng **không có cơ sở thường trú** hoặc không thực hiện kế toán Việt Nam, khó tự kê khai. Luật bắt **bên Việt Nam thanh toán** khấu trừ và nộp thuế thay: nếu không, Nhà nước mất nguồn thu dễ thất thoát.

- **Đối tượng**: tổ chức, cá nhân nước ngoài kinh doanh tại Việt Nam hoặc có thu nhập phát sinh từ Việt Nam (dịch vụ, bản quyền, lãi vay, thiết kế, quảng cáo trực tuyến...). Hiện nay các dịch vụ số, quảng cáo trên nền tảng nước ngoài (Google, Meta...) là điểm nóng.
- **Hai cách**: kê khai (nhà thầu thực hiện chế độ kế toán Việt Nam) hoặc **nộp thuế theo tỷ lệ % trên doanh thu** (VAT và TNDN theo tỷ lệ theo ngành, tên "phương pháp trực tiếp").
- **Văn bản**: Thông tư 103/2014/TT-BTC lâu nay là nền; theo nguồn thứ cấp phần TNDN đã được thay bởi Thông tư 20/2026/TT-BTC (Điều 7), VAT theo Thông tư 69/2025/TT-BTC từ 01/07/2025, thủ tục khai thuế theo Thông tư 89/2026/TT-BTC từ 01/07/2026. **Các nguồn mâu thuẫn về mốc**; tỷ lệ % cụ thể chưa kiểm chứng, **cần đối chiếu**.
- **Rủi ro kinh doanh**: hợp đồng với nhà cung cấp nước ngoài phải ghi rõ giá **đã gồm hay chưa gồm thuế nhà thầu** ("gross-up"/"net"); nếu hợp đồng thỏa thuận "giá net" mà bên Việt Nam chịu thuế thay, chi phí thuế nhà thầu có thể không được trừ hoặc làm giá thành tăng. Xem thêm [01-contract-law.md](01-contract-law.md) về điều khoản thuế trong hợp đồng.
- **Nhà cung cấp nước ngoài không có cơ sở tại Việt Nam bán hàng cho cá nhân Việt Nam** (nền tảng số): nghĩa vụ đăng ký, khai nộp trực tiếp qua hệ thống thông tin quản lý thuế (theo NĐ 254/2026/Thông tư 91/2026 về hóa đơn, nguồn EY).

### 2.9. Giao dịch liên kết và chuyển giá cơ bản (Transfer Pricing)

#### 2.9.1. Tại sao có quy định chuyển giá?

Hai công ty cùng chủ sở hữu có thể đặt giá nội bộ **thấp/cao hơn giá thị trường** để chuyển lợi nhuận về nơi thuế thấp (ví dụ công ty mẹ ở nước thuế thấp bán đắt cho công ty con ở Việt Nam, làm công ty con "lỗ" trên giấy). Để chống xói mòn cơ sở thuế, luật yêu cầu giao dịch liên kết phải đúng **nguyên tắc giá thị trường** (Arm's Length Principle - ALP): giá như hai bên độc lập, không liên kết sẽ thỏa thuận. Nguyên tắc ALP có nguồn gốc từ Điều 9 Mẫu Hiệp định thuế của OECD và Hướng dẫn chuyển giá OECD.

#### 2.9.2. Văn bản hiện hành: lưu ý quan trọng

Nhiều tài liệu cũ vẫn dẫn **NĐ 132/2020/NĐ-CP** (và NĐ 20/2025 sửa đổi). Theo nguồn tra được 12/2026, **NĐ 255/2026/NĐ-CP (30/06/2026, hiệu lực 01/07/2026, áp dụng từ kỳ tính thuế TNDN 2026) thay thế NĐ 132/2020 và NĐ 20/2025**, kế thừa phần lớn khung cũ nhưng điều chỉnh một số điểm (định nghĩa bên liên kết, nhấn mạnh quản lý rủi ro, tham vấn trước kiểm tra, thứ tự ưu tiên cơ sở dữ liệu so sánh: công khai, rồi thương mại, rồi cơ quan thuế). **Người học cần tra NĐ 255/2026 khi áp dụng; NĐ 132/2020 không còn hiệu lực cho kỳ tính thuế 2026 trở đi** (theo nguồn thứ cấp, cần đối chiếu điều khoản chuyển tiếp).

| Nội dung | Thông tin tra được | Mức chắc chắn |
|---|---|---|
| Bên liên kết (ví dụ) | Sở hữu/góp vốn trực tiếp hoặc gián tiếp từ 25% trở lên; vay/bảo lãnh vay từ 10% vốn góp chủ sở hữu... NĐ 255 bổ sung quan hệ liên kết qua cho vay/mượn từ ít nhất 10% vốn góp với cá nhân điều hành, kiểm soát | Mức 25% từ NĐ 132/2020 (kiến thức nền, cần đối chiếu NĐ 255); phần 10% bổ sung từ nguồn Cục Thuế |
| Phụ lục kê khai | Người nộp thuế có giao dịch liên kết kê khai các phụ lục kèm quyết toán TNDN | Khung kế thừa |
| Hồ sơ xác định giá | Hồ sơ quốc gia (Local file), hồ sơ toàn cầu (Master file), báo cáo lợi nhuận liên quốc gia (CbCR); thời hạn CbCR 12 tháng sau kết thúc năm tài chính của công ty mẹ tối cao (nguồn thứ cấp) | Chi tiết ngưỡng miễn, thời hạn: **chưa tra được**, cần đối chiếu |
| Trần chi phí lãi vay | Chi phí lãi vay vay được trừ không quá **30% EBITDA** (cơ chế từ NĐ 132; các nguồn tra không thấy đổi khi có NĐ 20/2025) | **Chưa xác nhận trong NĐ 255**; cần đối chiếu |

```
EBITDA (theo luật thuế)  = Lợi nhuận thuần từ hoạt động KD + Chi phí lãi vay - Lãi tiền gửi + Khấu hao
Lãi vay được trừ tối đa  = 30% × EBITDA          (cơ chế từ NĐ 132; cần xác nhận NĐ 255)
```

**Ví dụ giả định minh họa**: EBITDA 10 tỷ, lãi vay phát sinh 4 tỷ trong đó có vay công ty mẹ -> mức tối đa 3 tỷ; 1 tỷ không được trừ trong kỳ (có thể chuyển sang kỳ sau trong thời hạn theo nghị định với doanh nghiệp có giao dịch liên kết, theo nguồn thứ cấp). Với SME không có giao dịch liên kết, vấn đề này gần như không phát sinh, nhưng **vay từ cổ đông cá nhân điều hành** có thể bị coi là liên kết (điều khoản mới), nên cần rà soát.

**Bài học thực hành SME**: nếu chủ doanh nghiệp đồng thời sở hữu 2 công ty (ví dụ công ty sản xuất và công ty phân phối), mọi giao dịch giữa hai công ty cần hợp đồng, bảng giá có cơ sở so sánh, hóa đơn; **không tính ưu đãi giá cho nhau mà không có chứng cứ**.

### 2.10. Hóa đơn, chứng từ (Invoices and Documents)

#### 2.10.1. Tại sao hóa đơn là "xương sống" của hệ thống thuế?

Hóa đơn là bằng chứng giao dịch; mọi khấu trừ GTGT đầu vào và chi phí TNDN đều dựa trên hóa đơn. Đưa hóa đơn lên hệ thống điện tử cho phép cơ quan thuế đối chiếu **người bán kê khai đầu ra với người mua kê khai đầu vào**, phát hiện hóa đơn "ma" nhanh hơn. Vì vậy từ 01/07/2022 toàn quốc áp dụng hóa đơn điện tử (từ kiến thức nền theo NĐ 123/2020; cần đối chiếu) và hóa đơn giấy gần như chấm dứt.

#### 2.10.2. Khung hiện hành (từ 01/07/2026)

| Nội dung | Quy định tra được (nguồn EY, MISA, Crowe, TVPL) |
|---|---|
| Văn bản | **NĐ 254/2026/NĐ-CP** (30/06/2026) và **TT 91/2026/TT-BTC**, hiệu lực 01/07/2026, thay NĐ 123/2020 + NĐ 70/2025 và TT 32/2025 |
| Loại hóa đơn | Có mã; không mã; khởi tạo từ máy tính tiền kết nối dữ liệu (không bắt buộc áp dụng hình thức máy tính tiền với đối tượng bán lẻ đã đăng ký hình thức khác) |
| Lập hóa đơn khi nhận tiền đặt cọc | Không bắt buộc lập khi nhận tiền đặt cọc theo Bộ luật Dân sự để bảo đảm thực hiện hợp đồng dịch vụ; mở rộng, phạm vi áp dụng cho cho thuê bất động sản chưa rõ |
| Lập sau đối soát | Mở rộng danh sách ngành được lập hóa đơn sau khi đối soát (quảng cáo báo điện tử, công nghệ số, bảo hiểm, bảo vệ, suất ăn công nghiệp, vận tải hành khách cho tổ chức...) |
| Hóa đơn sai sót | **Bỏ thủ tục "hủy hóa đơn"**; chuyển sang **hóa đơn điều chỉnh hoặc thay thế**; chi tiết cách kê khai giao cho Bộ Tài chính hướng dẫn (cần đối chiếu TT 91) |
| Khuyến mại, biếu tặng, tiêu dùng nội bộ | Vẫn lập hóa đơn (theo nguồn thứ cấp) |
| Mua của cá nhân tiêu dùng | Được ghi "bán cho người tiêu dùng" khi cá nhân không cung cấp thông tin |
| Biên lai giấy cũ | Dùng đến hết 31/12/2026, tiêu hủy từ 01/01/2027 (theo nguồn thứ cấp) |

#### 2.10.3. Hóa đơn bất hợp pháp và rủi ro "hóa đơn đầu vào"

Doanh nghiệp mua hàng nhưng nhận hóa đơn từ công ty "ma" (không có hoạt động thực, bỏ trốn khỏi địa chỉ đăng ký) bị loại khoản khấu trừ VAT đầu vào, loại chi phí TNDN, truy thu, phạt, thậm chí liên quan hình sự nếu có hành vi mua bán hóa đơn. **Phòng ngừa**: (1) tra cứu mã số thuế, tình trạng hoạt động nhà cung cấp; (2) đủ bộ chứng từ (hợp đồng, biên bản giao nhận, thanh toán qua ngân hàng đúng tên người bán); (3) đối chiếu đầu ra đầu vào hằng tháng. Quy tắc quan trọng: **thanh toán tiền cho đúng chủ thể trên hóa đơn**.

Chế tài và thủ tục đình chỉ hóa đơn: NĐ 252/2026 quy định doanh nghiệp bị tạm ngừng sử dụng hóa đơn có thể được cấp hóa đơn từng lần khi nộp trước tối thiểu 18% giá trị hóa đơn vào ngân sách (nguồn MISA); cần đối chiếu.

### 2.11. Đăng ký, kê khai, nộp, quyết toán và thời hạn

#### 2.11.1. Thời hạn nộp hồ sơ khai thuế (từ 01/07/2026, theo NĐ 252/2026 Điều 10, nguồn VOV)

| Loại khai | Hạn chót |
|---|---|
| Theo lần phát sinh | Ngày thứ 10 kể từ ngày tiếp theo ngày phát sinh nghĩa vụ |
| Theo tháng | **Ngày 20** của tháng tiếp theo |
| Theo quý | **Ngày cuối cùng của tháng đầu quý sau** (hạn 30/04, 31/07, 31/10, 31/01) |
| Theo năm | Ngày cuối cùng của tháng đầu tiên của năm dương lịch/tài chính tiếp theo |
| Quyết toán thuế (TNDN) | **Cuối tháng thứ 3** kể từ ngày kết thúc kỳ quyết toán (năm dương lịch: 31/03) |
| Quyết toán TNCN (cá nhân tự quyết toán) | **Cuối tháng thứ 4** kể từ khi kết thúc năm dương lịch (30/04); các trường hợp đặc biệt riêng |
| Quyết toán khi giải thể, chấm dứt hoạt động, sáp nhập | Trong 45 ngày kể từ ngày có quyết định |
| Hộ kinh doanh | Theo NĐ 68/2026 (mục 2.6) |
| Đăng ký thuế | Phần lớn **10 ngày làm việc** kể từ ngày có sự kiện (cấp giấy phép, bắt đầu hoạt động); thay đổi thông tin 10 ngày làm việc; tạm ngừng: thông báo trước ít nhất 1 ngày làm việc, tối đa 12 tháng mỗi lần (nguồn MISA, cần đối chiếu) |

**Chu kỳ kê khai GTGT (tháng hay quý)**: thực tế doanh nghiệp có doanh thu năm trước dưới một ngưỡng (trước đây 50 tỷ đồng) được chọn khai quý; ngưỡng hiện hành chưa tra được, cần đối chiếu NĐ 252/2026 và Thông tư 89/2026.

**Hạn nộp thuế** thông thường bằng hạn nộp hồ sơ khai thuế. Thay đổi quan trọng: Luật QLT 108/2025 và NĐ 252/2026 cho phép/ yêu cầu nộp theo **mã định danh khoản phải nộp** do cơ quan thuế cấp (nộp sai mã không được ghi nhận), khai bổ sung sai sót trong **5 năm** kể từ hạn nộp hồ sơ kỳ sai sót (một nguồn Tiền Phong ghi "rút từ 10 xuống 5 năm"; một nguồn thứ cấp khác nêu thời hạn truy thu 10 năm: hai khái niệm khác nhau, xem mục 2.12).

#### 2.11.2. Lập quy trình đóng thuế hàng tháng cho SME (khung)

```
Ngày 1-5   : chốt doanh thu, hóa đơn đầu ra; kiểm tra hóa đơn điện tử đã lập đủ
Ngày 5-10  : đối chiếu hóa đơn đầu vào (hợp lệ? thanh toán đủ điều kiện?)
Ngày 10-15 : tính GTGT, TNCN khấu trừ; lập tờ khai; duyệt
Trước ngày 20: nộp tờ khai + nộp thuế (theo mã định danh khoản phải nộp)
Cuối quý   : tạm nộp TNDN quý; rà soát chi phí chưa hóa đơn
Cuối năm   : lập bảng điều chỉnh TNDN, quyết toán TNDN (31/03), TNCN (30/04/ủy quyền)
```

### 2.12. Tiền chậm nộp, chế tài, thời hiệu và tránh thuế vs trốn thuế

#### 2.12.1. Tiền chậm nộp (late payment interest)

Tiền chậm nộp không phải "phạt" mà là **chi phí vốn** Nhà nước thu khi doanh nghiệp giữ tiền thuế quá hạn (logic: chiếm dụng ngân sách). Theo nguồn tra được (Luật QLT 108/2025, Điều 16), mức **0,03%/ngày** trên số thuế chậm nộp; người nộp thuế tự xác định và tự nộp; nếu sau 30 ngày kể từ ngày nộp tiền thuế mà chưa xác định, cơ quan thuế xác định và thông báo; không tính trong thời gian khoanh nợ hoặc khi sự cố kỹ thuật của hệ thống thuế. Khoản 6 Điều 16 cho phép điều chỉnh mức theo tình hình kinh tế, xã hội. **Tiền chậm nộp không được trừ khi tính thuế TNDN** (mục 2.3).

Ví dụ: chậm nộp 100 triệu đồng thuế trong 90 ngày: 100 triệu × 0,03% × 90 = 2,7 triệu (tương đương 10,95%/năm).

#### 2.12.2. Hệ thống chế tài

| Hành vi | Chế tài | Nguồn / cần đối chiếu |
|---|---|---|
| Vi phạm thủ tục thuế (chậm nộp hồ sơ khai, không đăng ký...) | Phạt tiền theo khung số ngày chậm | NĐ 125/2020 đã sửa; cần đối chiếu bản hợp nhất 27/2026/VBHN-NĐ-BTC |
| Khai sai dẫn đến thiếu thuế | Phạt **20% số thuế khai thiếu** (nguyên tắc, kiến thức nền, cần đối chiếu) | NĐ 125/2020 |
| Trốn thuế, gian lận thuế (chưa đến mức hình sự) | Phạt **từ 1 đến 3 lần** số thuế trốn (nguyên tắc, cần đối chiếu) | NĐ 125/2020 |
| Giấu thông tin, cản trở xác minh, không cung cấp thông tin trao đổi thông tin thuế quốc tế | 10-100 triệu (NĐ 291/2026 Điều 19a: 10-30 triệu chậm 5 ngày trở lên; 30-50 triệu sai/thiếu; 50-100 triệu không cung cấp sau 15 ngày hoặc thông đồng) | Nguồn MISA, cần đối chiếu |
| Vi phạm hóa đơn (không lập, lập sai) | Mức phạt tăng từ 16/01/2026 (nguồn thứ cấp: tới 80 triệu cho hành vi không lập hóa đơn theo quy định) | NĐ 310/2025; cần đối chiếu |
| Mua bán, sử dụng hóa đơn bất hợp pháp | Truy thu, phạt; có thể truy cứu hình sự | NĐ 125; BLHS |
| Trốn thuế nghiêm trọng | **Trách nhiệm hình sự** (Điều 200 Bộ luật Hình sự 2015 sửa đổi) | Ngưỡng tiền cần đối chiếu |
| Nợ thuế kéo dài | Biện pháp cưỡng chế: trích tài khoản, kê biên, ngừng sử dụng hóa đơn, **tạm hoãn xuất cảnh** (NĐ 252/2026: đại diện doanh nghiệp nợ từ 500 triệu quá 120 ngày đã bị cưỡng chế; cá nhân kinh doanh/hộ từ 50 triệu; thông báo trước 30 ngày) | Nguồn MISA |
| Công khai | Công khai người nộp thuế nợ quá 90 ngày (che số định danh, chỉ hiện 4 số cuối) | Nguồn MISA |

#### 2.12.3. Thời hiệu

| Khái niệm | Thời hạn tra được | Ghi chú |
|---|---|---|
| Thời hiệu xử phạt vi phạm thủ tục thuế | 2 năm | Nguồn Báo Lâm Đồng, cần đối chiếu |
| Thời hiệu xử phạt khai sai, trốn thuế (chưa hình sự) | 5 năm | Như trên |
| Thời hạn truy thu thuế | **10 năm** từ 01/07/2026 theo Luật QLT 108/2025 (khoản 7, 8 Điều 44 theo nguồn thứ cấp); không đăng ký thuế: tính toàn bộ thời gian trước ngày phát hiện | Nguồn TVPL, cần đối chiếu |
| Khai bổ sung | 5 năm kể từ hạn nộp hồ sơ khai thuế kỳ có sai sót | Nguồn bài viết về điểm mới |

#### 2.12.4. Tránh thuế (tax avoidance) và trốn thuế (tax evasion): ranh giới

| Tiêu chí | **Lập kế hoạch/tối ưu thuế hợp pháp** | **Trốn thuế, gian lận** |
|---|---|---|
| Bản chất | Dùng chính sách ưu đãi, lựa chọn mô hình, thời điểm hợp lệ | Che giấu, làm sai bản chất giao dịch, hóa đơn giả |
| Hồ sơ | Công khai, giải trình được | Bí mật, không giải trình được |
| Ví dụ | Chọn doanh nghiệp 15-17% thay vì 20% khi đủ điều kiện; lập quy chế phúc lợi trong trần; đầu tư vào tài sản được khấu hao nhanh; hưởng ưu đãi, miễn thuế đúng điều kiện | Không xuất hóa đơn, chia nhỏ doanh thu để dưới ngưỡng, mua hóa đơn khống, ghi nhận chi phí không có thật |
| Hậu quả nếu sai | Điều chỉnh, ít nhiều phạt khai sai | Truy thu + phạt 1-3 lần + hình sự |
| Vùng xám: **tránh thuế quá mức** | Cấu trúc nhằm mục đích chủ yếu là giảm thuế mà thiếu thực chất kinh tế có thể bị cơ quan thuế **ấn định lại theo bản chất** (Luật QLT cho phép ấn định thuế khi khai không đúng căn cứ, không giao dịch theo nguyên tắc liên kết) | Cần tư vấn chuyên nghiệp |

**Ví dụ vùng xám phổ biến ở SME**: **chia nhỏ doanh nghiệp/hộ để dưới ngưỡng 1 tỷ**. Nếu các hộ/công ty đó thực chất cùng một đơn vị kinh doanh, cùng chủ, cùng mặt bằng, cùng nhân viên, rủi ro bị gộp doanh thu và truy thu; hơn nữa quy định miễn TNDN 1 tỷ loại trừ công ty con/liên kết không đủ điều kiện (mục 2.2.2).

### 2.13. Thanh tra, kiểm tra thuế và quyền của người nộp thuế

#### 2.13.1. Hai công cụ khác nhau

| | **Kiểm tra thuế (Tax audit)** | **Thanh tra thuế (Tax inspection)** |
|---|---|---|
| Bản chất | Hoạt động thường xuyên của cơ quan thuế (tại trụ sở cơ quan thuế hoặc tại doanh nghiệp) | Hoạt động theo luật thanh tra, có quyết định, kế hoạch |
| Cơ sở lựa chọn | **Quản lý rủi ro** (dữ liệu hóa đơn, tờ khai, lịch sử tuân thủ) | Kế hoạch hoặc dấu hiệu vi phạm |
| Điểm mới Luật QLT 108/2025 | Ưu tiên kiểm tra **trực tuyến, từ xa** trên dữ liệu điện tử; không trùng lặp nội dung với Kiểm toán Nhà nước, thanh tra (trừ khi có chứng cứ mới); không cản trở hoạt động bình thường | |

#### 2.13.2. Ấn định thuế

Cơ quan thuế được ấn định thuế khi người nộp thuế **không đăng ký, không khai, khai sai căn cứ tính thuế, không xuất trình sổ sách hóa đơn chứng từ, dùng hóa đơn không hợp pháp, không tuân thủ quy định giao dịch liên kết** (Luật QLT 108/2025, nguồn thứ cấp). Đây là hậu quả nghiêm trọng nhất của "không có hồ sơ".

#### 2.13.3. Quy trình ứng xử khi nhận thông báo kiểm tra

```
 Nhận quyết định/thông báo  ->  Đọc kỹ: ai kiểm tra, kỳ nào, nội dung gì, thời hạn trả lời
      |
      v
 Lập đầu mối (kế toán trưởng + luật sư/tư vấn), tập hợp hồ sơ (hóa đơn, hợp đồng, chứng từ thanh toán)
      |
      v
 Làm việc: cung cấp đúng yêu cầu, ghi biên bản; không chậm trễ (chậm cung cấp thông tin có thể bị phạt)
      |
      v
 Nhận biên bản/kết luận -> nếu đồng ý: khai bổ sung, nộp thuế, tiền chậm nộp, phạt
      |
      v
 Nếu không đồng ý: giải trình bằng văn bản, khiếu nại/khởi kiện theo luật (có thời hạn)
```

Quyền người nộp thuế (Điều 37 Luật QLT 108/2025 theo nguồn): được hướng dẫn, bảo mật thông tin, yêu cầu giải thích, khiếu nại, được bồi thường thiệt hại do hành vi trái pháp luật của cơ quan thuế (theo Luật 15/2026/QH16, nguồn thứ cấp, hiệu lực ghi nhận mâu thuẫn 2026/2027).

### 2.14. Ưu đãi thuế và hỗ trợ cho doanh nghiệp nhỏ và vừa (DNNVV)

| Ưu đãi | Đối tượng | Hiệu lực/ghi chú |
|---|---|---|
| Thuế suất TNDN 15% | Doanh thu năm tới 3 tỷ | Từ kỳ tính thuế 2025 (Luật 67/2025) |
| Thuế suất TNDN 17% | Doanh thu trên 3 đến 50 tỷ | Như trên |
| **Miễn thuế TNDN** | Doanh nghiệp doanh thu năm từ 1 tỷ trở xuống (NĐ 141/2026), trừ liên kết không đủ điều kiện | Hiệu lực 01/01/2026; kỳ 2025 kết thúc sau 01/01/2026: miễn theo tỷ lệ tháng thuộc 2026 (theo nguồn) |
| Không chịu GTGT/không nộp TNCN | Hộ, cá nhân kinh doanh doanh thu tới 1 tỷ | Từ 01/01/2026 |
| Giảm 2% GTGT | Nhóm hàng hóa, dịch vụ (trừ loại trừ) | **Đến hết 31/12/2026** |
| Ưu đãi đầu tư (thuế suất, miễn giảm theo địa bàn/ngành) | Dự án đầu tư mới, công nghệ cao, giáo dục, y tế... | Điều 13 Luật 67/2025 và NĐ 320/2025; điều kiện chi tiết cần đối chiếu |
| Ưu đãi riêng cho DNNVV trong Luật Hỗ trợ DNNVV 04/2017/QH14 | Doanh nghiệp nhỏ/vừa theo tiêu chí | Chưa tra được tình trạng sau luật TNDN mới; cần đối chiếu |
| Khoanh nợ, gia hạn nộp thuế | Khi gặp thiên tai, sự cố, khó khăn | Luật QLT 108/2025 (khoanh nợ không tính tiền chậm nộp) |
| Hoàn thuế tự động theo quản lý rủi ro | Doanh nghiệp tuân thủ tốt, theo lộ trình | Luật QLT 108/2025 |

**Cảnh báo "ưu đãi bẫy"**: ưu đãi dựa vào doanh thu kỳ **trước** hoặc ngưỡng cố định tạo hiệu ứng "cliff": doanh thu vượt ngưỡng 1 tỷ chỉ vài đồng có thể làm mất toàn bộ miễn thuế. Doanh nghiệp cần mô phỏng trước (xem bài tập 6.2).

### 2.15. Lập kế hoạch thuế hợp pháp (Tax Planning)

#### 2.15.1. Tư duy: "chi phí thuế" cần so với giá trị kinh doanh

Mục tiêu của kế hoạch thuế **không phải** là đóng ít nhất, mà là **tối đa giá trị sau thuế, trong khuôn khổ luật, với rủi ro chấp nhận được**. Công thức đánh giá:

```
Lợi ích ròng của biện pháp = Thuế tiết kiệm được - Chi phí thực hiện (tư vấn, hệ thống, hạn chế kinh doanh)
                              - Xác suất bị bác bỏ × (thuế truy thu + phạt + chậm nộp)
```

#### 2.15.2. Danh mục biện pháp hợp pháp thường dùng ở SME

1. **Chọn loại hình đúng**: hộ kinh doanh, công ty TNHH một thành viên, công ty có thể áp dụng thuế suất 15-17%, miễn thuế dưới ngưỡng.
2. **Kiểm soát chi phí hợp lệ**: quy chế lương, thưởng, phúc lợi bằng văn bản; thanh toán qua ngân hàng; hóa đơn đúng tên, đúng mã số thuế.
3. **Tận dụng miễn thuế trong lương** (thuế TNCN): thiết kế cơ cấu lương đúng pháp luật (ăn trưa trong 1,2 triệu, lương làm thêm giờ theo luật lao động, chi phí hợp lý), tránh trả "lương ngoài hợp đồng" (rủi ro bảo hiểm, thuế).
4. **Thời điểm**: lập kế hoạch đầu tư tài sản (khấu hao), thời điểm ghi nhận doanh thu theo hợp đồng (không "dời" doanh thu sai luật).
5. **Tận dụng lỗ chuyển**: theo dõi lỗ được chuyển trong thời hạn luật.
6. **Ưu đãi đầu tư**: đọc kỹ điều kiện dự án, địa bàn, ngành, hồ sơ chứng minh.
7. **Giao dịch liên kết**: chuẩn bị hồ sơ, thỏa thuận giá theo ALP.

**Các biện pháp KHÔNG hợp pháp (không dùng)**: mua hóa đơn, kê khai chi phí không có thật, tách doanh thu thành nhiều hộ giả, dùng tài khoản cá nhân thu tiền bán hàng để tránh hóa đơn, trả lương "chui".

---

## III. Case Studies thực tế

### 3.1. Case thành công (khái quát từ chính sách công khai): Việt Nam triển khai hóa đơn điện tử toàn quốc và con đường "tuân thủ nhờ dữ liệu"

#### Bối cảnh

Trước 2022, hóa đơn giấy, hóa đơn "tự in" và hóa đơn đặt in cùng tồn tại; vụ mua bán hóa đơn khống nhiều. Việt Nam chọn hướng chuyển sang **hóa đơn điện tử có mã/không mã, truyền dữ liệu về cơ quan thuế**: NĐ 123/2020 (bắt buộc áp dụng từ 01/07/2022 theo kiến thức nền, cần đối chiếu), rồi NĐ 70/2025 (01/06/2025), cuối cùng NĐ 254/2026 (01/07/2026). Song song, Luật QLT 108/2025 đưa hộ kinh doanh vào hóa đơn điện tử từ 01/01/2026 và khuyến khích máy tính tiền kết nối.

#### Dữ kiện công khai đã tra được

- Luật QLT 108/2025 quy định hộ, cá nhân kinh doanh dùng hóa đơn điện tử hoặc máy tính tiền kết nối thì **hệ thống tự tạo tờ khai** (giảm việc tự kê khai).
- NĐ 254/2026: bỏ thủ tục "hủy hóa đơn", cho đối soát trước khi lập với nhiều ngành, nới thời điểm lập hóa đơn đặt cọc dịch vụ.
- Số liệu thu ngân sách tăng, số hóa đơn rủi ro bị phát hiện: **chưa tra được số liệu có kiểm chứng**, không nêu.

#### Phân tích (IRAC: vấn đề, quy tắc, áp dụng, kết luận)

- **Vấn đề**: làm thế nào giảm gian lận hóa đơn mà không làm tăng chi phí tuân thủ của SME?
- **Quy tắc**: (1) hóa đơn là căn cứ khấu trừ VAT và chi phí TNDN; (2) dữ liệu hóa đơn được truyền cho cơ quan thuế; (3) tự khai, tự nộp, hậu kiểm bằng dữ liệu (Luật QLT 108/2025).
- **Áp dụng**: khi dữ liệu đầu ra của người bán được đối chiếu tự động với đầu vào người mua, mô hình "mua hóa đơn khống rồi khai chi phí" dễ bị phát hiện vì nhà cung cấp "ma" không có hoạt động thực. Đồng thời, các cải tiến (tờ khai tự tạo từ hóa đơn, hóa đơn từ máy tính tiền, bỏ hủy hóa đơn) giảm chi phí tuân thủ cho đơn vị làm đúng.
- **Kết luận**: tuân thủ thành công khi **cơ chế giảm chi phí cho người làm đúng và tăng xác suất bị phát hiện cho người làm sai**.

#### Diễn giải ý nghĩa kinh doanh

Với SME, hóa đơn điện tử là hạ tầng ghi chép sẵn có: nếu bạn gắn phần mềm hóa đơn với phần mềm bán hàng/kế toán, bạn có đồng thời dữ liệu bán hàng, dữ liệu kê khai, dữ liệu phục vụ quản trị doanh thu. Chi phí hóa đơn điện tử (vài trăm nghìn đến vài triệu đồng/năm, xem mục 5.2) nhỏ hơn rất nhiều so với rủi ro bị loại chi phí.

#### Bài học và hành động

1. Chọn phần mềm hóa đơn kết nối bán hàng; tự động hóa tờ khai.
2. Quy trình lập hóa đơn **đúng thời điểm** (theo NĐ 254/2026), quy trình điều chỉnh/thay thế khi sai.
3. Hộ kinh doanh sắp vượt 1 tỷ cần đăng ký hóa đơn trong 30 ngày kể từ ngày cuối kỳ có doanh thu lũy kế trên 1 tỷ.

### 3.2. Case thất bại (quốc tế, công khai): Apple và khoản thuế truy thu hơn 13 tỷ euro tại Ireland (Tòa án Công lý EU, 10/09/2024)

#### Bối cảnh

Ủy ban châu Âu (2016) kết luận Ireland dành cho Apple **ưu đãi thuế trái phép** (State aid) qua các thỏa thuận thuế (tax rulings) với hai công ty Ireland của Apple, và yêu cầu Ireland thu hồi khoản thuế. Tòa Sơ thẩm EU (General Court) năm 2020 hủy quyết định này; nhưng **ngày 10/09/2024, Tòa án Công lý EU (Case C-465/20 P) hủy phán quyết của Tòa Sơ thẩm và xác nhận quyết định của Ủy ban**, cuối cùng Ireland phải thu khoản thuế khoảng 13 tỷ euro (một số nguồn ghi 14,3 tỷ euro kèm lãi).

#### Dữ kiện công khai (nguồn: thông cáo Tòa án Công lý EU, phân tích Cleary Gottlieb, Irish Times)

- Số tiền khoảng 13 tỷ euro, cộng lãi (một số nguồn: 14,3 tỷ).
- Tòa tự ra phán quyết cuối cùng, không trả hồ sơ.
- Điểm mấu chốt pháp lý: bản chất là **trợ cấp nhà nước** do cơ quan thuế quốc gia, không phải lỗi gian lận của Apple; Tòa không kết luận Apple "trốn thuế".

#### Phân tích (IRAC)

- **Vấn đề**: một cấu trúc thuế dựa trên thỏa thuận ưu đãi với cơ quan thuế có thể bị đảo ngược nhiều năm sau hay không?
- **Quy tắc**: EU cấm trợ cấp nhà nước làm méo mó cạnh tranh; thỏa thuận thuế có thể bị coi là trợ cấp nếu dành lợi thế chọn lọc.
- **Áp dụng**: dù doanh nghiệp tuân thủ thỏa thuận thời điểm đó, rủi ro vẫn nằm ở tính hợp pháp của chính ưu đãi; quyết định sau hàng chục năm tạo nghĩa vụ truy thu lớn.
- **Kết luận**: vị thế thuế dựa trên một ưu đãi hoặc ruling mang tính **ngoại lệ** có rủi ro đảo ngược dài hạn.

#### Diễn giải ý nghĩa kinh doanh và bài học cho SME Việt Nam

SME không có cấu trúc như Apple, nhưng bài học có tính tương tự: (1) **Ưu đãi/đặc quyền phải có cơ sở pháp lý bền vững và được tư vấn độc lập**; (2) khi một "cách làm" dựa trên diễn giải cá biệt của cán bộ thuế hoặc công văn trả lời riêng, hãy lưu hồ sơ, vì thay đổi pháp luật có thể làm tình huống bị xem xét lại; (3) mức truy thu kèm lãi trong thời hiệu dài (Việt Nam: truy thu tới 10 năm theo luật mới, mục 2.12.3) cho thấy **chi phí rủi ro luôn tích lũy theo thời gian**; (4) bán công ty hoặc gọi vốn là lúc thuế "bị lật lên".

(Ghi chú: vụ việc nước ngoài; chỉ dùng thông tin công khai, không kết luận pháp lý về cá nhân hay doanh nghiệp Việt Nam.)

### 3.3. Case SME Việt Nam (giả định minh họa): Công ty TNHH Thương mại "An Phát" rà soát quyết toán TNDN 2026 và chuẩn bị cho mốc 01/01/2027

> Toàn bộ tên, số liệu là **giả định minh họa**, đơn vị triệu đồng, đã kiểm tra bằng Python.

#### Bối cảnh

Công ty TNHH Thương mại "An Phát" (TP. Hồ Chí Minh) phân phối đồ dùng nhà bếp (hàng hóa chịu VAT 10%, hiện giảm còn 8%). Doanh thu năm 2025: 9.000 triệu (nên 2026 áp dụng thuế suất TNDN **17%**, vì doanh thu kỳ liền trước nằm trong khoảng trên 3 đến 50 tỷ). Số liệu 2026 chưa kiểm tra thuế:

| Chỉ tiêu 2026 (giả định) | Số tiền (triệu đồng) |
|---|---|
| Doanh thu thuần (chưa VAT) | 12.000 |
| Tổng chi phí kế toán | 11.200 |
| **Lợi nhuận kế toán trước thuế** | **800** |
| Quỹ lương thực chi cả năm | 1.800 |
| Chi phúc lợi ghi nhận chi phí | 230 |
| Ô tô 7 chỗ (phục vụ giám đốc), nguyên giá 2.000, khấu hao 5 năm | 400 khấu hao/năm |
| Chi mua hàng/dịch vụ có hóa đơn từ 5 triệu trả bằng tiền mặt | 90 |
| Tiền phạt vi phạm hành chính, chậm nộp thuế đã tính vào chi phí | 14 |
| Chi phí không có hóa đơn hợp lệ | 6 |

#### Bước 1: Xác định quy tắc áp dụng (R) và vấn đề (I)

- **Phúc lợi** vượt 1 tháng lương bình quân không được trừ (mục 2.3.2). Lương bình quân tháng = 1.800 / 12 = 150. Chi phúc lợi 230, vượt 80.
- **Khấu hao ô tô** (9 chỗ trở xuống, không thuộc ngành vận tải/du lịch/dạy lái): nguyên giá được tính khấu hao tối đa 1.600. Khấu hao được trừ = 1.600 / 5 = 320; khấu hao kế toán 400; phần vượt 80 không được trừ.
- **Chi trả tiền mặt từ 5 triệu**: 90 không được trừ.
- **Tiền phạt**: 14 không được trừ.
- **Chi không hóa đơn**: 6 không được trừ.

#### Bước 2: Tính (A)

```
Tổng điều chỉnh tăng = 80 (phúc lợi) + 80 (khấu hao) + 90 (tiền mặt) + 14 (phạt) + 6 (không hóa đơn) = 270
Thu nhập chịu thuế    = 800 + 270 = 1.070
Thuế TNDN 17%         = 1.070 × 17% = 181,9
Nếu không điều chỉnh  = 800 × 17% = 136,0
Chênh lệch thiếu      = 45,9
```

#### Bước 3: Hậu quả nếu nộp theo 800 (không điều chỉnh) và bị phát hiện sau 183 ngày (giả định)

```
Phạt khai sai (nguyên tắc 20% số thuế thiếu)  = 45,9 × 20% = 9,18
Tiền chậm nộp 0,03%/ngày × 183 ngày           = 45,9 × 0,03% × 183 = 2,52
Tổng chi phí vi phạm = 45,9 + 9,18 + 2,52 = 57,6 (tăng 25,5% so với thuế thiếu)
```

#### Bước 4: Diễn giải ý nghĩa kinh doanh

- Số thuế thiếu 45,9 triệu **chỉ là phần nhìn thấy**: tổng bị truy thu 57,6 triệu, chưa kể chi phí kiểm tra, uy tín, rủi ro bị xếp hạng rủi ro cao (kiểm tra thường xuyên hơn).
- Hai khoản **có thể phòng ngừa hoàn toàn**: 90 triệu trả tiền mặt (chuyển khoản ngay), 6 triệu không hóa đơn (bảng kê thu mua nếu thuộc diện hoặc từ chối mua). Nếu 2 khoản này đã đúng, thuế thiếu giảm: thu nhập chịu thuế còn 800 + 80 + 80 + 14 = 974; thuế = 165,6; tiết kiệm so với 181,9 là 16,3.
- Khoản **phúc lợi 80 và khấu hao xe 80** là "đặc thù pháp lý" của luật thuế, không sửa được: nhưng có thể **lập kế hoạch**, ví dụ nâng lương hợp đồng chính thức (thay vì chi phúc lợi lớn) khi lao động chấp nhận, kiểm soát nguyên giá xe, xem xét thuê dịch vụ vận chuyển thay vì mua xe có giá trị trên 1,6 tỷ.

#### Bước 5: Tác động VAT khi hết giảm 2% (mốc 31/12/2026)

```
VAT đầu ra 2026 (8%) = 12.000 × 8%  = 960
VAT đầu ra 10%       = 12.000 × 10% = 1.200
Chênh lệch/năm       = 240
```

Nếu giá bán đã niêm yết "đã gồm VAT" và hợp đồng dài hạn không cho điều chỉnh giá, công ty phải **tự chịu thêm tối đa 240 triệu VAT đầu ra mỗi năm** trên cùng doanh thu chưa thuế (VAT là tiền thu hộ, nên thực chất là giá bán sau thuế tăng hoặc biên lợi nhuận giảm). Hành động: rà soát hợp đồng, bảng giá, hóa đơn từ 01/01/2027, thông báo khách hàng.

#### Bài học và hành động

1. Lập **bảng điều chỉnh TNDN** ngay trong năm, rà soát hằng quý.
2. Chuyển khoản mọi khoản từ 5 triệu; cấm trả tiền mặt vượt ngưỡng.
3. Quy chế phúc lợi bằng văn bản, kiểm soát tổng phúc lợi theo trần.
4. Lập kế hoạch VAT 2027 (quay về 10% nếu không có văn bản gia hạn).
5. Theo dõi doanh thu năm 2026 so với ngưỡng 50 tỷ và 3 tỷ để biết thuế suất 2027 (doanh thu 12 tỷ nằm trong dải 17%).

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình tuân thủ thuế theo giai đoạn phát triển

| Giai đoạn | Doanh thu tham chiếu | Nghĩa vụ chính | Ưu tiên |
|---|---|---|---|
| Khởi nghiệp (hộ cá thể) | Dưới 1 tỷ | Thông báo doanh thu; không nộp GTGT/TNCN | Lưu chứng từ, phân biệt tiền cá nhân và kinh doanh |
| Hộ trên 1 tỷ | 1-3 tỷ | Khai quý, hóa đơn điện tử, chọn phương pháp thuế | Sổ sách đơn giản, tài khoản ngân hàng |
| Công ty nhỏ | Tới 3 tỷ | TNDN 15%; GTGT khai quý/tháng | Hóa đơn, kế toán thuê ngoài |
| Công ty vừa | 3-50 tỷ | TNDN 17%; kế toán trưởng | Kiểm soát chi phí, quản trị công nợ |
| Công ty lớn hơn | Trên 50 tỷ | TNDN 20%; khai tháng; có thể giao dịch liên kết | Quy trình nội bộ, kiểm toán |

### 4.2. Ma trận sai lầm thường gặp và cách tránh

| # | Sai lầm | Hậu quả | Cách tránh |
|---|---|---|---|
| 1 | Trả tiền mặt từ 5 triệu cho nhà cung cấp | Loại chi phí TNDN; có thể ảnh hưởng khấu trừ GTGT | Chuyển khoản; quy chế "không trả tiền mặt từ ngưỡng" |
| 2 | Hóa đơn sai tên/MST công ty | Loại hóa đơn | Kiểm tra trước khi nhận; yêu cầu đổi |
| 3 | Chi phúc lợi, tiệc, quà lớn không có quy chế | Vượt trần, bị loại | Quy chế bằng văn bản, ngân sách |
| 4 | Dùng thẻ/tiền cá nhân của chủ chi sinh hoạt rồi đưa vào chi phí | Chi không liên quan kinh doanh | Tách ví; tài khoản công ty |
| 5 | Quên tạm nộp TNDN quý | Chậm nộp, tiền chậm nộp | Lịch thuế, nhắc việc |
| 6 | Không khấu trừ TNCN đúng | Truy thu, phạt | Bảng lương đúng biểu thuế, hồ sơ giảm trừ |
| 7 | Không xuất hóa đơn khi bán | Phạt, truy thu doanh thu | Phần mềm POS xuất hóa đơn tự động |
| 8 | Chia nhỏ hộ để dưới ngưỡng | Bị gộp, truy thu, có thể hình sự | Không làm; chuyển sang công ty |
| 9 | Dùng "tư vấn" miệng, không lưu | Không có căn cứ | Công văn trả lời, hồ sơ giải trình |
| 10 | Không rà văn bản mới (2026) | Áp dụng sai thuế suất, thời hạn | Đăng ký nhận tin Tổng cục Thuế; theo dõi |

### 4.3. Mối quan hệ giữa thuế và quyết định quản trị

| Quyết định | Câu hỏi thuế cần hỏi |
|---|---|
| Mở chi nhánh | Có nghĩa vụ khai riêng? GTGT nội bộ? Thuế phân bổ? |
| Mua ô tô | Giá > 1,6 tỷ có khấu hao đầy đủ? Thuê tài chính? |
| Vay vốn | Lãi vay có được trừ? Vay bên liên kết? |
| Nhập khẩu | Mã HS, ưu đãi FTA, VAT nhập khẩu |
| Thuê nhân sự | Hợp đồng lao động hay khoán? Thuế TNCN, bảo hiểm (xem [04-employment-law.md](04-employment-law.md)) |
| Gọi vốn/bán công ty | Rà soát thuế quá khứ (due diligence), truy thu 10 năm |
| Thương mại điện tử | Sàn khấu trừ thay? Hóa đơn? |
| Chia lợi nhuận | Thuế cổ tức; sử dụng quỹ; thanh toán đúng hồ sơ (xem [../3-financial/07-dividend-policy.md](../3-financial/07-dividend-policy.md)) |

### 4.4. Sổ sách và hồ sơ lưu trữ tối thiểu

- **Hồ sơ giao dịch**: hợp đồng, báo giá, biên bản giao nhận, hóa đơn, chứng từ thanh toán ngân hàng.
- **Hồ sơ nhân sự**: hợp đồng lao động, bảng lương, bảng chấm công (bắt buộc để hưởng miễn thuế làm thêm giờ), cam kết giảm trừ gia cảnh.
- **Hồ sơ tài sản**: hóa đơn mua, hồ sơ khấu hao, giấy đăng ký xe.
- **Hồ sơ thuế**: tờ khai, thông báo, biên lai nộp, công văn trao đổi cơ quan thuế.
- Thời hạn lưu trữ theo luật kế toán (thường 10 năm); khớp với thời hạn truy thu 10 năm (mục 2.12.3).

---

## V. Tools & Templates

### 5.1. Công cụ tra cứu văn bản và cơ quan thuế

| Công cụ | Công dụng | Chi phí (tham khảo, có thể thay đổi) |
|---|---|---|
| thuvienphapluat.vn, luatvietnam.vn, vbpl.vn | Tra cứu văn bản, văn bản hợp nhất, theo dõi hiệu lực | Cơ bản miễn phí; gói trả phí vài triệu đồng/năm |
| Công báo, chinhphu.vn | Nguồn chính thống | Miễn phí |
| Cổng thông tin Tổng cục Thuế (gdt.gov.vn), thuedientu.gdt.gov.vn | Kê khai, nộp thuế, tra cứu nghĩa vụ | Miễn phí (cần chữ ký số cho doanh nghiệp) |
| etax mobile / ứng dụng thuế | Tra cứu, kê khai (cá nhân, hộ) | Miễn phí |

### 5.2. Hóa đơn điện tử và phần mềm kế toán (tham khảo)

| Giải pháp | Dùng cho | Chi phí tham khảo |
|---|---|---|
| Phần mềm hóa đơn điện tử (MISA meInvoice, Viettel S-Invoice, VNPT...) | Lập hóa đơn có mã/không mã | Khoảng vài trăm nghìn đến vài triệu đồng/năm tùy số lượng hóa đơn |
| Phần mềm kế toán (MISA, Fast, Bravo) | Ghi sổ, tờ khai | Vài triệu đến vài chục triệu đồng/năm |
| Chữ ký số | Bắt buộc kê khai điện tử doanh nghiệp | Khoảng vài trăm nghìn đến 1-2 triệu đồng/năm |
| Máy tính tiền kết nối dữ liệu thuế | Hộ, cửa hàng bán lẻ | Thiết bị + phần mềm vài triệu đồng |
| Dịch vụ kế toán thuê ngoài | SME chưa có kế toán trưởng | Khoảng 1-5 triệu đồng/tháng tùy quy mô (tham khảo) |

(Con số trên là mức tham khảo thị trường, không phải báo giá; kiểm tra nhà cung cấp.)

### 5.3. Bảng điều chỉnh từ lợi nhuận kế toán sang thu nhập chịu thuế (mẫu)

| STT | Khoản mục | Số kế toán | Điều chỉnh tăng | Điều chỉnh giảm | Căn cứ pháp lý | Hồ sơ chứng minh |
|---|---|---|---|---|---|---|
| 1 | Lợi nhuận kế toán trước thuế | | | | | Báo cáo KQKD |
| 2 | Chi phúc lợi vượt 1 tháng lương BQ | | | | Điều 9 Luật 67/2025 | Quy chế phúc lợi |
| 3 | Khấu hao xe vượt 1,6 tỷ | | | | Điều 9, NĐ 320 | Hồ sơ tài sản |
| 4 | Chi tiền mặt từ 5 triệu | | | | NĐ 320 | Sao kê ngân hàng |
| 5 | Tiền phạt, chậm nộp | | | | | Quyết định phạt |
| 6 | Chi không hóa đơn | | | | | |
| 7 | Chuyển lỗ | | | | | |
| 8 | **Thu nhập tính thuế** | | | | | |

### 5.4. Quy trình kiểm soát nội bộ về thuế (SOP rút gọn)

```
1. Mua hàng/dịch vụ: kiểm tra nhà cung cấp (MST, tình trạng) -> hợp đồng -> nghiệm thu
2. Thanh toán: chuyển khoản đúng tên người bán trên hóa đơn -> lưu sao kê
3. Nhận hóa đơn: kiểm tra mã cơ quan thuế, tên, MST, ngày, thuế suất -> nhập kế toán trong tuần
4. Bán hàng: xuất hóa đơn đúng thời điểm (NĐ 254/2026) -> không bán ngoài hóa đơn
5. Cuối tháng: đối chiếu hóa đơn đầu vào/đầu ra với tờ khai
6. Cuối quý: bảng điều chỉnh TNDN tạm tính
7. Cuối năm: quyết toán, hồ sơ giảm trừ TNCN, kiểm tra ngưỡng doanh thu cho thuế suất năm sau
```

### 5.5. Mẫu điều khoản thuế trong hợp đồng (chỉ để tham khảo, cần luật sư rà soát)

> "Giá trị hợp đồng nêu tại Điều X là giá **chưa/đã** bao gồm thuế giá trị gia tăng. Bên bán có nghĩa vụ xuất hóa đơn điện tử hợp pháp cho bên mua trong thời hạn theo quy định pháp luật. Bên mua thanh toán vào tài khoản ngân hàng của Bên bán. Trường hợp thuế suất thay đổi theo quy định pháp luật có hiệu lực sau ngày ký, hai bên thỏa thuận điều chỉnh giá theo nguyên tắc: ..."

> "Đối với các khoản thanh toán cho bên cung cấp ở nước ngoài, giá nêu tại hợp đồng là giá **gồm/không gồm** thuế nhà thầu; nghĩa vụ khấu trừ, nộp thuế thay thực hiện theo pháp luật Việt Nam."

### 5.6. Lịch thuế SME (mẫu)

| Thời điểm | Công việc |
|---|---|
| Ngày 20 hàng tháng | Hạn khai GTGT tháng, TNCN khấu trừ tháng |
| 30/04, 31/07, 31/10, 31/01 | Hạn khai quý, hạn tạm nộp TNDN quý (tham khảo theo luật) |
| 31/03 | Quyết toán TNDN năm trước |
| 30/04 | Quyết toán TNCN (cuối tháng thứ 4) |
| 31/12 | Kiểm tra doanh thu so với ngưỡng 1 tỷ/3 tỷ/50 tỷ; chốt giảm VAT 2% |

---

## VI. Bài tập thực hành

### 6.1. Tính thuế TNCN từ lương theo luật mới và so sánh với biểu cũ

**Đề**: Anh Minh, độc thân có 1 người phụ thuộc, lương gộp (gross) 40 triệu/tháng, đóng bảo hiểm bắt buộc 10,5% trên 40 triệu (giả định lương đóng bảo hiểm dưới trần). Tính thuế TNCN hàng tháng theo (a) biểu mới 5 bậc với giảm trừ 15,5 + 6,2 triệu; (b) biểu cũ 7 bậc (5%, 10%, 15%, 20%, 25%, 30%, 35% tại các mốc 5, 10, 18, 32, 52, 80 triệu) với giảm trừ 11 + 4,4 triệu. (Giả định không có khoản miễn thuế khác.)

**Đáp án**:
- Bảo hiểm = 40 × 10,5% = 4,2.
- (a) Thu nhập tính thuế = 40 - 4,2 - 15,5 - 6,2 = 14,1. Thuế = 10 × 5% + (14,1 - 10) × 10% = 0,5 + 0,41 = **0,91 triệu**.
- (b) Thu nhập tính thuế = 40 - 4,2 - 11 - 4,4 = 20,4. Thuế = 5 × 5% + 5 × 10% + 8 × 15% + (20,4 - 18) × 20% = 0,25 + 0,5 + 1,2 + 0,48 = **2,43 triệu**.
- Chênh lệch: 1,52 triệu/tháng (khoảng 18,24 triệu/năm). Ý nghĩa: luật mới tăng lương thực nhận, doanh nghiệp có thể sử dụng để giữ chân nhân tài; nhưng phải khấu trừ đúng.

### 6.2. Mô phỏng "cliff" ngưỡng 1 tỷ cho doanh nghiệp nhỏ

**Đề**: Công ty "Mây" doanh thu năm 2026 (giả định) có thể là 980 triệu hoặc 1.020 triệu, lợi nhuận kế toán bằng 12% doanh thu, không có điều chỉnh. Nếu năm 2027 doanh thu năm 2026 dùng làm căn cứ miễn TNDN (ngưỡng 1 tỷ), thuế TNDN 2027 của công ty ở hai kịch bản là bao nhiêu nếu doanh thu 2027 = 1.200 triệu, lợi nhuận 12% và thuế suất 15%? Nhận xét.

**Đáp án** (tính nhanh): Lợi nhuận 2027 = 1.200 × 12% = 144 triệu. Nếu 2026 = 980 (≤ 1 tỷ): miễn thuế, **thuế = 0** (nếu đủ điều kiện về liên kết, theo nguồn thứ cấp cần đối chiếu cách áp dụng). Nếu 2026 = 1.020 (> 1 tỷ): thuế = 144 × 15% = **21,6 triệu**. Chênh lệch 21,6 triệu chỉ vì 40 triệu doanh thu. Nhận xét: ưu đãi ngưỡng tạo "cliff"; không được tách doanh thu giả tạo (mục 2.12.4), nhưng được **lập kế hoạch thời điểm hợp lý** (ví dụ ghi nhận doanh thu đúng kỳ theo hợp đồng).

### 6.3. Chọn phương pháp thuế cho hộ kinh doanh

**Đề**: Hộ kinh doanh quán ăn doanh thu 2.400 triệu/năm, chi phí hợp lệ có hóa đơn 1.900 triệu. Theo mô tả của EY, nhóm doanh thu trên 500 triệu đến 3 tỷ chọn (a) (doanh thu - 500 triệu) × thuế suất ngành hoặc (b) (doanh thu - chi phí) × 15%. Tính (b). Nhận xét về tính chất không chắc chắn của (a) sau NĐ 141/2026.

**Đáp án**: (b) = (2.400 - 1.900) × 15% = 75 triệu. Với (a), cần tra thuế suất ngành (ví dụ ăn uống) và ngưỡng trừ hiện hành (500 triệu hay 1 tỷ theo NĐ 141); **không tính được khi chưa đối chiếu**, nên bài toán đòi hỏi tra văn bản. Hộ có chi phí hợp lệ lớn và chứng từ đầy đủ thường chọn (b); hộ chi phí thấp, ít chứng từ cân nhắc (a). Lưu ý: giữ phương pháp thu nhập ít nhất 2 năm.

### 6.4. Rà soát hóa đơn và thanh toán

**Đề**: Công ty mua nguyên liệu 48 triệu từ nhà cung cấp A, trả tiền mặt 48 triệu, có hóa đơn hợp lệ. Mua dịch vụ vận chuyển 4,5 triệu trả tiền mặt, có hóa đơn. Mua văn phòng phẩm 3 triệu không hóa đơn. Cho biết khoản nào được trừ khi tính TNDN (theo ngưỡng 5 triệu).

**Đáp án**: (1) 48 triệu tiền mặt: **không được trừ** (từ 5 triệu cần không dùng tiền mặt). (2) 4,5 triệu tiền mặt có hóa đơn: **được trừ** (dưới 5 triệu). (3) 3 triệu không hóa đơn: **không được trừ** (thiếu hóa đơn hợp pháp, trừ trường hợp bảng kê thu mua theo luật). Rút ra: kiểm soát thanh toán ngay từ lúc mua.

### 6.5. Tính tiền chậm nộp và chi phí vi phạm

**Đề**: Doanh nghiệp khai thiếu thuế TNDN 120 triệu, bị phát hiện sau 200 ngày kể từ hạn nộp. Tính tiền chậm nộp (0,03%/ngày), tiền phạt khai sai (giả định 20%), và tổng cộng.

**Đáp án**: Chậm nộp = 120 × 0,03% × 200 = **7,2 triệu**; phạt = 120 × 20% = **24 triệu**; tổng = 120 + 7,2 + 24 = **151,2 triệu** (chi phí vi phạm = 126% số thuế thiếu). Ý nghĩa: sai sót nhỏ không tự phát hiện sẽ tăng dần; nếu **tự khai bổ sung sớm** có thể chỉ còn tiền chậm nộp (tùy quy định về tình tiết giảm nhẹ, cần đối chiếu).

### 6.6. Tình huống: "Tách hộ để dưới ngưỡng" (phân tích IRAC)

**Đề**: Chủ quán A mở 3 điểm bán cùng thương hiệu, cùng nguồn hàng, cùng nhân viên luân chuyển; đăng ký 3 hộ kinh doanh đứng tên 3 người thân, mỗi hộ doanh thu 900 triệu/năm (tổng 2,7 tỷ), để tất cả dưới 1 tỷ. Phân tích rủi ro và đề xuất giải pháp.

**Đáp án gợi ý**: *Vấn đề*: có hay không "tách nhỏ để tránh thuế" (vùng xám đến trốn thuế). *Quy tắc*: thuế dựa trên **bản chất kinh tế**; cơ quan thuế được ấn định thuế khi khai sai căn cứ; trốn thuế có thể bị phạt 1-3 lần và truy cứu hình sự nếu đạt ngưỡng. *Áp dụng*: 3 điểm có cùng người chủ thực tế, cùng quản lý, nguồn hàng -> dễ bị xác định là một đơn vị kinh doanh; doanh thu gộp 2,7 tỷ chịu GTGT/TNCN và hóa đơn điện tử bắt buộc. *Kết luận/Hành động*: không tách giả tạo; đăng ký đúng 1 hộ hoặc chuyển thành công ty (hộ trên 1 tỷ cần hóa đơn điện tử), tính toán thuế hợp pháp (xem mục 2.6), có thể tận dụng thuế suất 15-17% của doanh nghiệp.

### 6.7. Câu hỏi nhanh (đúng/sai, có đáp án)

1. "Từ 01/01/2027 mức giảm VAT 2% tự động được gia hạn." **Sai**; theo nguồn tra được 12/2026 chưa có văn bản gia hạn, nên quay về 10%.
2. "Doanh nghiệp doanh thu 4 tỷ nộp TNDN 15%." **Sai**: 4 tỷ nằm trong dải trên 3 đến 50 tỷ nên 17% (theo Luật 67/2025, căn cứ doanh thu kỳ liền trước).
3. "NĐ 132/2020 vẫn là văn bản chính về chuyển giá cho kỳ 2026." **Sai** (theo nguồn): NĐ 255/2026 thay thế từ 01/07/2026.
4. "Tiền chậm nộp được trừ khi tính TNDN." **Sai**.
5. "Hộ doanh thu 900 triệu bắt buộc dùng hóa đơn điện tử có mã." **Sai**: ngưỡng bắt buộc là trên 1 tỷ (tự nguyện dưới ngưỡng).

---

## PHỤ LỤC: CHECKLIST TUÂN THỦ THUẾ TỔNG HỢP

**A. Văn bản và hiệu lực (kiểm tra mỗi quý)**
- □ Đã tra văn bản **hiện hành** (Luật QLT 108/2025, NĐ 252/2026, Luật TNDN 67/2025, NĐ 320/2025 sửa bởi NĐ 141/2026, Luật GTGT 48/2024 sửa bởi 149/2025 và 09/2026, Luật TNCN 109/2025 và NĐ 253/2026, NĐ 254/2026, NĐ 255/2026, NĐ 68/2026)
- □ Theo dõi mốc hết hiệu lực **31/12/2026** (giảm 2% VAT) và mốc **01/01/2027**
- □ Kiểm tra từng tài liệu tham khảo có đề cập NĐ 132/2020, NĐ 123/2020, NĐ 126/2020 (đã bị thay thế)

**B. Đăng ký, hóa đơn**
- □ Đã đăng ký thuế; chữ ký số còn hạn
- □ Phần mềm hóa đơn điện tử kết nối dữ liệu; quy trình lập đúng thời điểm theo NĐ 254/2026
- □ Quy trình điều chỉnh/thay thế hóa đơn sai sót
- □ Đã tra cứu tình trạng nhà cung cấp (MST, hoạt động) trước khi mua

**C. GTGT**
- □ Hóa đơn đầu vào hợp lệ, thanh toán đủ điều kiện khấu trừ
- □ Đối chiếu đầu ra đầu vào hằng tháng
- □ Rà soát hợp đồng/giá cho thay đổi VAT 2027

**D. TNDN**
- □ Xác định thuế suất (15%/17%/20%/miễn) đúng căn cứ doanh thu kỳ liền trước
- □ Bảng điều chỉnh TNDN; kiểm soát phúc lợi, xe, lãi vay, tiền phạt
- □ Mọi khoản chi từ 5 triệu thanh toán không dùng tiền mặt
- □ Tạm nộp TNDN quý; quyết toán trước cuối tháng thứ 3

**E. TNCN và nhân sự**
- □ Khấu trừ đúng biểu 5 bậc, giảm trừ 15,5 + 6,2 triệu; hồ sơ người phụ thuộc
- □ Lưu bảng chấm công làm thêm giờ, ca đêm (miễn thuế); ăn trưa trong 1,2 triệu
- □ Khấu trừ 10% thu nhập vãng lai theo ngưỡng 5 triệu/lần; cam kết, chứng từ khấu trừ
- □ Quyết toán TNCN/ủy quyền đúng hạn; kết nối [04-employment-law.md](04-employment-law.md)

**F. Hộ kinh doanh**
- □ Xác định doanh thu so với ngưỡng 1 tỷ; kê khai theo quý nếu vượt
- □ Hóa đơn điện tử/máy tính tiền kết nối nếu trên 1 tỷ; đăng ký trong 30 ngày
- □ Bảng kê tồn kho/thiết bị 31/12/2025 đã nộp (nếu từng nộp khoán)

**G. Thuế đặc thù**
- □ TTĐB (nếu sản xuất/nhập khẩu/kinh doanh dịch vụ chịu thuế)
- □ Nhập khẩu: mã HS, xuất xứ, trị giá hải quan
- □ Thuế nhà thầu: hợp đồng ghi rõ gross/net

**H. Giao dịch liên kết**
- □ Danh sách bên liên kết (kể cả vay cổ đông cá nhân); hợp đồng, giá thị trường
- □ Kê khai phụ lục; kiểm tra trần lãi vay (đối chiếu NĐ 255/2026)

**I. Thanh tra, rủi ro**
- □ Hồ sơ lưu 10 năm (phù hợp thời hạn truy thu)
- □ Quy trình khi nhận thông báo kiểm tra; đầu mối
- □ Không chia nhỏ doanh thu giả tạo; không mua bán hóa đơn

**J. Tổng hợp công thức nhanh**
- □ VAT phải nộp = VAT đầu ra - VAT đầu vào được khấu trừ
- □ Thu nhập chịu thuế TNDN = lợi nhuận kế toán + điều chỉnh tăng - điều chỉnh giảm; thuế = thu nhập × thuế suất
- □ Tiền chậm nộp = số thuế chậm nộp × 0,03% × số ngày (đối chiếu Điều 16 Luật QLT)
- □ Thu nhập tính thuế TNCN tháng = thu nhập chịu thuế - miễn thuế - bảo hiểm bắt buộc - giảm trừ gia cảnh (15,5 + 6,2 × số phụ thuộc)

---

*Tài liệu tham khảo (tra cứu 12/2026; nguồn thứ cấp, chưa đối chiếu toàn văn Công báo): thuvienphapluat.vn (Luật QLT 108/2025/QH15; NĐ 252/2026/NĐ-CP; NĐ 254/2026; Luật 09/2026/QH16; NQ 204/2025/QH15), luatvietnam.vn (Luật 67/2025/QH15 Điều 10; Luật 149/2025/QH15; NĐ 291/2026; tóm tắt NĐ 255/2026), EY Vietnam (Luật TNCN 109/2025; NĐ 254/2026), MISA AMIS (NĐ 141/2026; NĐ 252/2026; NĐ 291/2026; chi phí không được trừ), VOH/VCCI/Sapo (NĐ 68/2026), VOV (thời hạn khai thuế), einvoice.vn (NĐ 253/2026), PwC, KPMG, Forvis Mazars, Crowe (giao dịch liên kết, TNCN, nhà thầu), Tòa án Công lý EU (Case C-465/20 P) và Cleary Gottlieb, Irish Times (vụ Apple); Công báo, chinhphu.vn, gdt.gov.vn là nguồn gốc cần đối chiếu.*
