# 10. Thao tác Xuất nhập khẩu: Incoterms 2020, Thanh toán, Chứng từ, Hải quan, Xuất xứ và FTA

> **Mục tiêu**: Biến một đơn hàng quốc tế thành một chuỗi việc làm được: chọn điều kiện giao hàng, chọn cách được trả tiền, lập bộ chứng từ khớp nhau, thông quan, chứng minh xuất xứ để hưởng thuế FTA, và biết mình đang chịu rủi ro gì ở từng điểm.

Bài này là phần **thao tác**. Lý thuyết thương mại, bảng tóm tắt FTA và thuế Hoa Kỳ đã có ở [8-ECONOMICS/10](../8-ECONOMICS/10-international-trade.md). Ngoại hối xem [05](05-foreign-exchange-management.md), chuỗi cung ứng xem [07](07-global-supply-chain.md), hợp đồng, CISG, thuế quốc tế và kiểm soát xuất khẩu xem [11](11-international-tax-legal-and-compliance.md).

> **Lưu ý pháp lý**: số liệu và văn bản tra cứu đến **tháng 12/2026**, chủ yếu qua báo chí và trang tổng hợp. Mọi quy định Việt Nam **cần đối chiếu văn bản hiện hành**. Đây là tài liệu học tập, không phải tư vấn pháp lý, thuế hay hải quan.

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST](#phụ-lục-checklist-thao-tác-xuất-nhập-khẩu-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề phải giải quyết

Bán hàng trong nước, hai bên cùng luật, cùng ngôn ngữ, giao xong đòi tiền được. Bán qua biên giới phát sinh bốn khoảng trống:

| Khoảng trống | Câu hỏi | Công cụ lấp |
|---|---|---|
| Khoảng cách vật lý | Ai trả cước, ai chịu nếu hàng hỏng giữa đường? | Incoterms 2020 |
| Khoảng cách niềm tin | Giao hàng trước hay trả tiền trước? | Phương thức thanh toán, L/C, bảo hiểm tín dụng |
| Khoảng cách thủ tục | Hai cơ quan hải quan cần gì? | Bộ chứng từ, tờ khai |
| Khoảng cách chính sách | Thuế bao nhiêu, ai được ưu đãi? | Mã HS, FTA, quy tắc xuất xứ |

Bốn thứ này **móc vào nhau**. Ví dụ: điều kiện Incoterms quyết định ai cầm vận đơn; vận đơn quyết định phương thức thanh toán có an toàn không; dữ liệu trên vận đơn phải khớp L/C và C/O. Sai ở một mắt xích thì cả chuỗi đứng.

### 1.2. Nguồn gốc các bộ quy tắc

| Bộ quy tắc | Do ai, khi nào | Giải quyết gì | Là luật không? |
|---|---|---|---|
| Incoterms | ICC (Phòng Thương mại Quốc tế), lần đầu 1936; bản hiện hành 2020 | Chia nghĩa vụ, chi phí, rủi ro giao hàng | Không; chỉ ràng buộc khi hợp đồng dẫn chiếu |
| UCP 600 | ICC, hiệu lực 2007 | Vận hành tín dụng chứng từ (L/C) | Không; áp dụng khi L/C ghi rõ |
| ISBP 821 | ICC, 2023 | Thực hành kiểm tra chứng từ theo UCP | Hướng dẫn |
| URC 522 | ICC, 1996 | Nhờ thu (D/P, D/A) | Không; dẫn chiếu trong lệnh nhờ thu |
| Công ước Kyoto, HS | Tổ chức Hải quan Thế giới (WCO) | Phân loại và thủ tục hải quan | HS là công ước; thuế suất do từng nước đặt |
| Công ước Vienna (CISG) | Liên Hợp Quốc, 1980 | Hợp đồng mua bán hàng quốc tế | Có; xem [11](11-international-tax-legal-and-compliance.md) |

**Vì sao cần chuẩn hóa?** Nếu mỗi hợp đồng tự định nghĩa "FOB", tranh chấp sẽ là tranh cãi về từ ngữ. Một mã ba chữ cái kèm phiên bản giúp hai bên ở hai nước hiểu cùng một điều. Đổi lại, người dùng hay **tưởng mã đó giải quyết nhiều hơn thực tế**: Incoterms không quy định quyền sở hữu, thời điểm trả tiền, luật áp dụng, hay hậu quả vi phạm.

### 1.3. Ba dòng chảy của một lô hàng

```
DÒNG HÀNG    Xưởng --> Cảng đi --> Tàu/Máy bay --> Cảng đến --> Kho khách
DÒNG CHỨNG TỪ Invoice, P/L, B/L, C/O ... --> Ngân hàng/khách --> Hải quan nước nhập
DÒNG TIỀN     Khách --> Ngân hàng của khách --> Ngân hàng của bạn --> Bạn
```

Rủi ro lớn nhất xảy ra khi **ba dòng lệch nhau**: hàng đã ra khỏi tầm kiểm soát, chứng từ đã vào tay khách, còn tiền chưa về.

### 1.4. Những hiểu nhầm phổ biến cần sửa ngay

| Hiểu nhầm | Đúng ra |
|---|---|
| "Incoterms mới nhất là Incoterms 2025/2026" | Bản hiện hành là **Incoterms 2020**; ICC đã đưa việc soạn bản kế tiếp (dự kiến gọi là Incoterms 2030) vào kế hoạch công việc 2026 |
| "DAT" | Đã đổi thành **DPU** từ bản 2020 |
| "CIF là tôi chịu trách nhiệm tới cảng đến" | Bạn trả cước và bảo hiểm tới cảng đến, nhưng **rủi ro đã chuyển khi hàng lên tàu ở cảng đi** |
| "FOB dùng cho mọi lô" | FOB, FAS, CFR, CIF chỉ cho đường biển/thủy; hàng container nên cân nhắc FCA/CPT/CIP |
| "Có FTA là tự động được 0%" | Phải đúng mã HS, đạt quy tắc xuất xứ, có chứng từ, đúng vận chuyển trực tiếp, và thuế FTA phải thấp hơn MFN |
| "L/C là chắc chắn được tiền" | Ngân hàng trả theo **chứng từ phù hợp**; chứng từ sai thì mất cam kết; ngân hàng phát hành cũng có thể rủi ro |
| "Ngân hàng nhờ thu sẽ bảo đảm khách trả tiền" | Nhờ thu (D/P, D/A) ngân hàng **không cam kết trả** |

---

## II. Chi tiết từng thành phần

### 2.1. Incoterms 2020 dưới góc thao tác

#### 2.1.1. Logic bốn nhóm

Chữ cái đầu cho biết **mức nghĩa vụ của người bán tăng dần**:

```
E (EXW)         F (FCA, FAS, FOB)          C (CPT, CIP, CFR, CIF)        D (DAP, DPU, DDP)
Người bán       Người bán giao cho         Người bán trả cước đến        Người bán chịu rủi ro
để hàng tại     người chuyên chở do        đích, nhưng rủi ro chuyển     tới tận nơi đến
xưởng           người mua chọn             tại điểm giao ở nước đi
```

Điểm dễ mất tiền nhất là **nhóm C**: điểm chia **chi phí** và điểm chia **rủi ro** không trùng nhau.

#### 2.1.2. Bảng 11 điều kiện

| Mã | Phương thức | Điểm chuyển rủi ro | Cước chính | Bảo hiểm bắt buộc | Thông quan xuất / nhập |
|---|---|---|---|---|---|
| EXW | Mọi | Đặt hàng dưới quyền người mua tại xưởng | Mua | Không | Mua / Mua |
| FCA | Mọi | Giao cho người chuyên chở (tại xưởng: đã xếp lên xe) | Mua | Không | Bán / Mua |
| CPT | Mọi | Giao người chuyên chở đầu tiên | Bán | Không | Bán / Mua |
| CIP | Mọi | Như CPT | Bán | Bán, mức rộng (Institute Cargo Clauses A) | Bán / Mua |
| DAP | Mọi | Sẵn sàng dỡ tại nơi đến | Bán | Không | Bán / Mua |
| DPU | Mọi | Đã dỡ tại nơi đến | Bán | Không | Bán / Mua |
| DDP | Mọi | Sẵn sàng dỡ tại nơi đến, đã thông quan nhập | Bán | Không | Bán / **Bán** |
| FAS | Biển | Dọc mạn tàu | Mua | Không | Bán / Mua |
| FOB | Biển | Trên tàu | Mua | Không | Bán / Mua |
| CFR | Biển | Trên tàu | Bán | Không | Bán / Mua |
| CIF | Biển | Trên tàu | Bán | Bán, mức tối thiểu (Clauses C) | Bán / Mua |

Bảo hiểm CIF/CIP theo Incoterms tối thiểu bằng **110% giá hợp đồng**. Bên còn lại nên tự mua thêm nếu cần: "không bắt buộc" không có nghĩa là "không cần".

#### 2.1.3. Bốn điểm kỹ thuật hay bị bỏ qua

1. **FCA và vận đơn "on board"**: khi dùng L/C đòi vận đơn đã xếp hàng, bản 2020 cho phép hai bên thỏa thuận người mua chỉ thị hãng tàu cấp vận đơn có ghi on board cho người bán sau khi hàng lên tàu.
2. **Ghi địa điểm chính xác**: "FCA Vietnam" vô nghĩa. Viết "FCA kho ICD Phước Long, TP. Hồ Chí Minh, Incoterms 2020".
3. **EXW khi xuất khẩu**: người mua nước ngoài khó làm thủ tục xuất khẩu tại Việt Nam, còn bạn mất chứng từ để chứng minh xuất khẩu (ảnh hưởng hoàn thuế GTGT). Thường dùng **FCA** thay EXW.
4. **DDP**: bạn trở thành người chịu trách nhiệm nhập khẩu ở nước đến, gồm thuế và thường cả thuế tiêu thụ/GTGT. Nhiều nước không cho công ty nước ngoài đứng tên nhập. Kiểm tra trước khi báo giá.

#### 2.1.4. Chọn điều kiện theo tình huống

| Tình huống | Gợi ý | Lý do |
|---|---|---|
| Xuất container, khách có hãng tàu quen | FCA tại bãi/kho | Rủi ro chuyển lúc bạn còn kiểm soát được |
| Bạn muốn kiểm soát lịch tàu và có giá cước tốt | CPT/CIP (hoặc CFR/CIF hàng rời) | Chủ động, nhưng cộng rủi ro biến động cước |
| Hàng rời (gạo, than) xếp thẳng lên tàu | FOB/CFR/CIF | Đúng bản chất đường biển |
| Gửi hàng không | FCA/CPT/CIP | FOB không dùng cho máy bay |
| Khách lẻ, B2B nhỏ muốn "giá tận cửa" | DAP (tránh DDP khi chưa nắm luật nước nhập) | Khách tự lo thuế nhập |
| SME mới xuất khẩu | FCA/FOB, chưa dùng D | Ít biến số ngoài tầm kiểm soát |

#### 2.1.5. Thang giá (price ladder): từ EXW đến DDP

**Vì sao phải dựng thang giá?** Khách hỏi "giá CIF Busan" và "giá DDP Seoul" là hai con số khác nhau, chênh cả chục phần trăm. Nếu dựng từng nấc một, bạn biết chi phí nào chưa tính, chỗ nào phụ thuộc biến động (cước, thuế).

Công thức bảo hiểm khi phí tính trên 110% giá CIF:

$$CIF = \frac{CFR}{1 - 1{,}1 \times r_{bh}}$$

trong đó $r_{bh}$ là tỷ lệ phí bảo hiểm. Ví dụ (giả định minh họa): 12 tấn quế, EXW 3.000 USD/tấn, tức 36.000 USD; chi phí nội địa, thông quan xuất, xếp dỡ 900 USD; cước biển 1.200 USD; $r_{bh}$ = 0,15%; chi phí đến kho ở nước nhập 800 USD; phí đại lý hải quan nước nhập 200 USD; giả định thuế nhập MFN 8% trên CIF, thuế GTGT 10%.

| Nấc | Cách tính | USD |
|---|---|---|
| EXW | 12 × 3.000 | 36.000 |
| FCA | EXW + 900 | 36.900 |
| CFR | FCA + 1.200 | 38.100 |
| CIF | 38.100 / (1 − 1,1 × 0,0015) | 38.163 (phí bảo hiểm ≈ 63) |
| DAP | CIF + 800 | 38.963 |
| DDP, thuế MFN 8% | DAP + 200 + thuế 3.053 + GTGT 4.122 | 46.338 |
| DDP, thuế FTA 0% | DAP + 200 + thuế 0 + GTGT 3.816 | 42.979 |

**Diễn giải**: chênh DDP giữa MFN và FTA là 3.359 USD (≈ 8,8% giá CIF), gồm thuế nhập và phần GTGT đánh trên thuế nhập. Phần GTGT đầu vào người nhập thường được khấu trừ, nên lợi thế kinh tế thực của FTA chủ yếu là **3.053 USD thuế nhập**. Mức thuế và cách tính trị giá tính thuế từng nước khác nhau: tra biểu thuế nước nhập.

### 2.2. Thanh toán quốc tế: thao tác

#### 2.2.1. Thang rủi ro

| Phương thức | Ai rủi ro | Ngân hàng cam kết? | Chi phí | Hợp với |
|---|---|---|---|---|
| T/T trả trước | Người mua | Không | Thấp | Đơn nhỏ, hàng đặt riêng |
| T/T cọc + trả theo bản sao B/L | Chia đôi | Không | Thấp | SME, khách đã quen một phần |
| L/C (tín dụng chứng từ) | Thấp cho cả hai nếu chứng từ đúng | **Có** | Cao | Đơn lớn, khách mới, nước rủi ro |
| D/P (đổi chứng từ lấy tiền) | Người bán | Không | Thấp-vừa | Khách quen, nước ổn định |
| D/A (chấp nhận hối phiếu trả sau) | Người bán, cao | Không | Thấp | Chỉ khách tin cậy |
| Ghi sổ (open account) | Người bán, rất cao | Không | Thấp | Khách chiến lược + bảo hiểm tín dụng |

#### 2.2.2. L/C: trình tự và nguyên tắc

```
(1) Ký hợp đồng    (2) Người mua yêu cầu mở L/C   (3) Ngân hàng phát hành gửi MT700
(4) Ngân hàng thông báo chuyển cho người bán       (5) Người bán KIỂM TRA L/C, xin sửa nếu cần
(6) Giao hàng      (7) Xuất trình chứng từ         (8) Ngân hàng kiểm tra tối đa 5 ngày làm việc
(9) Trả tiền hoặc từ chối (một thông báo, nêu rõ sai biệt)
```

Hai nguyên tắc của UCP 600 giải thích hầu hết rắc rối:

- **Độc lập**: L/C tách khỏi hợp đồng mua bán. Ngân hàng không xử tranh chấp chất lượng.
- **Theo chứng từ**: ngân hàng chỉ nhìn giấy. Hàng đúng mà giấy sai: có thể bị từ chối. Hàng sai mà giấy đúng: vẫn phải trả (ngoại lệ gian lận do tòa án xử lý theo luật quốc gia).

Lịch L/C cần đọc ngay khi nhận:

| Mốc | Ý nghĩa | Quy tắc UCP 600 mặc định |
|---|---|---|
| Latest shipment date | Hạn giao hàng | Theo L/C |
| Presentation period | Số ngày nộp chứng từ sau giao | Tối đa **21 ngày** dương lịch sau ngày giao nếu L/C không ghi khác, và trong hạn L/C |
| Expiry date | L/C hết hiệu lực | Nộp muộn mất quyền |
| Dung sai số tiền/số lượng | "about/approximately" cho phép ±10%; hàng rời không đếm chiếc có ±5% trong một số điều kiện | Đọc Điều 30 |

Biến thể: **L/C xác nhận** (ngân hàng thứ hai cũng cam kết, chống rủi ro ngân hàng và quốc gia), **L/C trả chậm**, **UPAS L/C** (người bán nhận ngay, người mua trả sau), **Standby L/C** (bảo lãnh dự phòng, chỉ đòi khi vi phạm).

#### 2.2.3. Sai biệt chứng từ (discrepancy)

| Lỗi hay gặp | Phòng tránh |
|---|---|
| Mô tả hàng trên hóa đơn không tương ứng L/C | Chép đúng mô tả trong L/C |
| Tên người thụ hưởng sai một chữ | Kiểm tra L/C ngay khi nhận, yêu cầu sửa |
| Giao trễ, nộp chứng từ quá hạn | Trừ ngày lùi khi lập kế hoạch |
| L/C đòi giấy do người mua ký ("inspection certificate signed by applicant") | Đây là "công tắc" để người mua giữ tiền: yêu cầu bỏ |
| Vận đơn không ghi "on board" hoặc sai consignee | Gửi hãng tàu mẫu chỉ dẫn (SI) trước khi giao |
| Bảo hiểm thiếu (dưới 110% CIF/CIP), ngày hiệu lực sau ngày giao | Mua bảo hiểm trước ngày giao |
| Số liệu mâu thuẫn giữa các chứng từ | Một bảng dữ liệu gốc duy nhất sinh ra mọi chứng từ |

**Chi phí của sai biệt** không chỉ là phí ngân hàng. Ngân hàng phát hành thường hỏi người mua có chấp nhận không, và người mua được thêm thế mặc cả giá. Ví dụ: lô 38.000 USD bị trả chậm 15 ngày, chi phí vốn 9%/năm ≈ 38.000 × 9% × 15/360 = 142,5 USD, chưa kể phí lưu container và nguy cơ bị ép giảm giá.

#### 2.2.4. Nhờ thu và T/T: ai cầm vận đơn?

Trong D/P, tiền chỉ an toàn khi **bộ chứng từ gốc đến đúng ngân hàng** và chỉ được giao khi đã thu tiền. Kiểm soát cần có:

1. Lấy địa chỉ, SWIFT và người nhận của ngân hàng thu từ **kênh độc lập** (ngân hàng của bạn), không từ email của người mua.
2. Theo dõi chuyển phát đến tay **người có thẩm quyền**; ngân hàng xác nhận bằng SWIFT.
3. Cân nhắc vận đơn "to order" của ngân hàng thu (cần ngân hàng đồng ý trước), để người mua không nhận hàng nếu ngân hàng chưa ký hậu.
4. **Không** dùng telex release hay seaway bill cho lô chưa thu đủ tiền: hàng được giao mà không cần vận đơn gốc.

Với T/T, mối đe dọa phổ biến là **lừa đảo đổi tài khoản qua email** (business email compromise): đổi số tài khoản phải xác nhận bằng điện thoại đã biết trước.

#### 2.2.5. So sánh bằng chi phí toàn phần (giả định minh họa)

So sánh phí ngân hàng thôi là thiếu. Công thức:

$$TC = \text{Phí} + A_{f} \times r \times \frac{d}{360} + E \times p \times LGD$$

$A_f$ là số tiền bị chôn vốn, $r$ lãi vốn (giả định 9%/năm), $d$ số ngày chờ tiền, $E$ số tiền còn rủi ro, $p$ xác suất không thu được, $LGD$ tỷ lệ mất khi xảy ra. Lô CIF 38.163 USD:

| Phương án | Phí | Chi phí vốn (ngày) | Tổn thất kỳ vọng ($p$, $LGD$) | Tổng | Mất tệ nhất |
|---|---|---|---|---|---|
| T/T 30% cọc + 70% | 40 | 400,7 (60) | 320,6 (3%, 40%) | **761,3** | 10.686 |
| L/C trả ngay (0,4% + 200) | 352,7 | 620,1 (65) | 45,8 (0,3%, 40%) | **1.018,6** | 15.265 |
| D/P | 80 | 667,9 (70) | 458,0 (4%, 30%) | **1.205,8** | 11.449 |
| D/A 60 ngày | 100 | 1.144,9 (120) | 1.908,1 (5%, 100%) | **3.153,0** | 38.163 |
| Ghi sổ 60 ngày + bảo hiểm tín dụng 0,6% | 269,0 (229 phí bảo hiểm + 40 phí ngân hàng) | 1.049,5 (110) | 190,8 (5%, 10%) | **1.509,3** | 3.816 |

Ngưỡng cân bằng L/C so với T/T 30/70: $p^* \approx 5{,}4\%$. Nghĩa là nếu bạn tin xác suất vỡ của T/T trên 5,4% thì L/C rẻ hơn. So với D/P, ngưỡng là khoảng 2,4%. Các giả định $p$, $LGD$ là tự đặt; hãy chạy với số của bạn.

**Giới hạn**: giá trị kỳ vọng không đủ cho công ty nhỏ. Mất 10.686 USD một lần có thể làm SME cạn vốn, dù kỳ vọng nhỏ. Cách ra quyết định: (1) loại phương án có "mất tệ nhất" vượt mức chịu được; (2) trong số còn lại chọn TC thấp nhất. Xem thêm [quản trị vốn lưu động](../3-financial-management/06-working-capital-management.md).

#### 2.2.6. Công cụ tài trợ và phòng rủi ro

- **Chiết khấu L/C / bộ chứng từ**: ngân hàng ứng trước khi đã nộp chứng từ.
- **Bao thanh toán (factoring)**: bán khoản phải thu, thường cho ghi sổ.
- **Bảo hiểm tín dụng thương mại**: doanh nghiệp bảo hiểm trong nước, có thể được hãng quốc tế tái bảo hiểm (Allianz Trade đã mở văn phòng tại Việt Nam nhưng không phát hành hợp đồng trực tiếp, theo [trang công bố của hãng](https://www.allianz-trade.com/en_HK/resources/news/allianz-trade-in-asia-pacific-sets-foot-in-vietnam.html) và báo ngành; cần xác minh nhà phát hành).
- **Forward/option tỷ giá**: xem [05](05-foreign-exchange-management.md).

### 2.3. Bộ chứng từ

#### 2.3.1. Danh sách và "nguồn gốc dữ liệu"

| Chứng từ | Ai lập | Dùng để | Lỗi hay gặp |
|---|---|---|---|
| Hợp đồng/PO (Sales Contract) | Hai bên | Gốc của mọi dữ liệu | Thiếu Incoterms, luật áp dụng, điều kiện thanh toán |
| Commercial Invoice | Người bán | Trị giá, khai hải quan | Sai đồng tiền, điều kiện giao |
| Packing List | Người bán | Kiểm đếm, soi container | Lệch trọng lượng với B/L |
| Bill of Lading / Air Waybill | Hãng vận chuyển/forwarder | Hợp đồng vận chuyển; B/L gốc còn là chứng từ sở hữu | Sai consignee, shipper |
| Insurance Policy/Certificate | Bảo hiểm | Bảo vệ rủi ro | Mua sau ngày giao |
| Certificate of Origin (C/O) hoặc tự chứng nhận | Cơ quan cấp/nhà xuất khẩu | Hưởng thuế FTA | Sai mã HS, tiêu chí xuất xứ |
| Chứng thư kiểm dịch, hun trùng, chất lượng | Cơ quan/tổ chức giám định | Đáp ứng rào cản kỹ thuật | Làm sau khi hàng đã rời cảng |
| Hối phiếu (Draft) | Người bán | L/C, nhờ thu | Sai kỳ hạn, số tiền |

**Nguyên tắc một nguồn dữ liệu**: tên công ty, mô tả hàng, mã HS, số lượng, trọng lượng, Incoterms, cảng phải lấy từ một bảng gốc; đối chiếu chéo trước khi gửi.

#### 2.3.2. Chứng từ điện tử

Vận đơn điện tử (eB/L) và chứng từ chuyển giao điện tử đang được thúc đẩy; UNCITRAL có Luật mẫu về chứng từ chuyển giao điện tử (MLETR, 2017). Một số hãng tàu đã cung cấp nền tảng eB/L cho khách Việt Nam. Khi dùng, phải bảo đảm **cả ngân hàng, người mua và hải quan** chấp nhận cùng một nền tảng; nếu không, giao dịch sẽ quay về giấy và chậm hơn.

### 2.4. Thủ tục hải quan Việt Nam

#### 2.4.1. Quy trình khung

```
Đăng ký chữ ký số, tài khoản hải quan
   --> Xác định mã HS, chính sách mặt hàng (cấm, giấy phép, kiểm tra chuyên ngành)
   --> Khai tờ khai điện tử + nộp hồ sơ
   --> Phân luồng: XANH (thông quan theo hệ thống) | VÀNG (kiểm tra hồ sơ) | ĐỎ (kiểm tra thực tế)
   --> Nộp thuế/bảo lãnh --> Thông quan --> Lấy hàng/xuất hàng
   --> Sau thông quan: lưu hồ sơ, sẵn sàng kiểm tra sau thông quan
```

#### 2.4.2. Mốc pháp lý cần theo dõi (cần đối chiếu văn bản hiện hành)

| Văn bản/sự kiện | Nội dung liên quan | Nguồn |
|---|---|---|
| Luật Hải quan 2014 và nghị định, thông tư sửa đổi (gồm Nghị định 167/2025/NĐ-CP) | Khung thủ tục đang áp dụng | Cổng Hải quan |
| Thông tư 121/2025/TT-BTC, hiệu lực 1/2/2026 | Sửa Thông tư 38/2015 và 39/2018, gồm hồ sơ hải quan | [PwC](https://www.pwc.com/vn/vn/publications/news-brief/251223-new-customs-procedures-effective-from-1-february-2026.html) |
| Luật 11/2026/QH16 sửa đổi Luật Hải quan (thông qua 23/8/2026), **hiệu lực 1/3/2027** | Hải quan số, dữ liệu một cửa, kiểm tra hàng thương mại điện tử | [Bộ Tư pháp](https://moj.gov.vn/portal/tin-tuc/chi-tiet/luat-sua-oi-bo-sung-mot-so-ieu-cua-luat-hai-quan-luat-hoa-nguyen-tac-kiem-tra-hang-hoa-qua-thuong-mai-ien-tu-tkazzi7c9b.html), [Thời báo Tài chính](https://thoibaotaichinhvietnam.vn/tu-1-3-2027-dien-mao-moi-cua-nganh-hai-quan-theo-luat-hai-quan-sua-doi-203680.html) |
| Chuyển từ VNACCS/VCIS sang hệ thống hải quan số (báo chí nêu mốc từ 31/12/2026) | Doanh nghiệp phải **làm sạch dữ liệu tài khoản trước 31/12/2026**, nếu không có thể bị khóa từ 1/1/2027; cập nhật phần mềm khai | [VCCI](https://vcci.com.vn/tin-tuc/doanh-nghiep-phai-hoan-tat-lam-sach-du-lieu-vnaccs-truoc-nam-2027) |

**Việc gấp tại thời điểm viết (12/2026)**: kiểm tra tài khoản hải quan, hỏi nhà cung cấp phần mềm khai báo, tránh dồn lô hàng gấp vào ngày chuyển hệ thống.

#### 2.4.3. Mã HS

HS 6 chữ số dùng chung toàn cầu (WCO); Việt Nam mở rộng 8 chữ số; nước nhập có thể dùng 10 chữ số. **Mã HS quyết định**: thuế suất, FTA ưu đãi, quy tắc xuất xứ (PSR), giấy phép. Chọn sai mã có thể bị truy thu và phạt. Khi nghi ngờ, xin **xác định trước mã số** (advance ruling) từ cơ quan hải quan. Không sao mã HS của đối thủ mà không phân tích.

#### 2.4.4. Ví dụ tính thuế nhập khẩu (giả định minh họa)

Nhập lô CIF 20.000 USD, tỷ giá tính thuế giả định 25.800, thuế GTGT giả định 10%. Với hàng không chịu thuế tiêu thụ đặc biệt, bảo vệ môi trường:

$$\text{Thuế NK} = CIF_{VND} \times t_{NK}; \qquad GTGT = (CIF_{VND} + \text{Thuế NK}) \times t_{GTGT}$$

| Khoản (VND) | Thuế MFN 15% | Thuế FTA 0% (có C/O hợp lệ) |
|---|---|---|
| CIF quy đổi | 516.000.000 | 516.000.000 |
| Thuế nhập khẩu | 77.400.000 | 0 |
| GTGT nhập khẩu | 59.340.000 | 51.600.000 |
| Tiền phải nộp khi thông quan | 136.740.000 | 51.600.000 |

Chênh 85,14 triệu tiền mặt lúc thông quan; trong đó 77,4 triệu là chi phí thật (thuế nhập), 7,74 triệu GTGT thường được khấu trừ sau nhưng vẫn chiếm vốn. Thuế suất thực tế tra Biểu thuế hiện hành theo mã HS và FTA.

### 2.5. Quy tắc xuất xứ (Rules of Origin)

#### 2.5.1. Vì sao tồn tại

FTA chỉ giảm thuế cho hàng **có xuất xứ** trong khu vực FTA. Nếu không, hàng nước thứ ba chỉ cần đi vòng, dán nhãn mới. Quy tắc xuất xứ đòi **chế biến đáng kể**. Cái giá: chi phí chứng minh, nên SME thường bỏ qua ưu đãi khi chênh lệch thuế nhỏ.

#### 2.5.2. Các tiêu chí

| Tiêu chí | Nghĩa | Ví dụ |
|---|---|---|
| WO | Toàn bộ thu được tại nước thành viên | Cà phê trồng tại Tây Nguyên, hải sản đánh bắt đúng điều kiện |
| CC / CTH / CTSH | Nguyên liệu không xuất xứ đổi mã HS ở cấp 2/4/6 số | Vải thành áo (đổi chương) |
| RVC / VNM | Hàm lượng giá trị khu vực đạt ngưỡng | RVC ≥ 40% (tùy FTA và mặt hàng) |
| SP | Công đoạn cụ thể | "Sợi trở đi", "vải trở đi" trong dệt may |

Hai công thức RVC phổ biến (mỗi FTA quy định riêng):

$$RVC_{\text{trực tiếp}} = \frac{VOM}{FOB} \times 100\% \qquad RVC_{\text{gián tiếp}} = \frac{FOB - VNM}{FOB} \times 100\%$$

$VOM$: trị giá nguyên liệu có xuất xứ cùng chi phí được tính; $VNM$: trị giá nguyên liệu không có xuất xứ. **Luôn đọc Quy tắc cụ thể mặt hàng (PSR)** của đúng FTA và đúng mã HS; ngưỡng 40% không phải mặc định cho mọi nơi.

**Ví dụ (giả định minh họa)**: hàng FOB 50.000 USD, nguyên liệu không xuất xứ 31.000 USD:

| Phương án | VNM | RVC gián tiếp | Đạt ngưỡng 40%? |
|---|---|---|---|
| Hiện tại | 31.000 | 38,0% | Không |
| Thay 4.000 USD nguyên liệu bằng nguồn ASEAN được cộng gộp | 27.000 | 46,0% | Đạt |
| Giảm giá còn FOB 46.000 (VNM 27.000) | 27.000 | 41,3% | Đạt, biên mỏng |

**Cộng gộp (cumulation)** cho phép tính nguyên liệu từ nước thành viên khác là có xuất xứ. **De minimis xuất xứ** (khác de minimis thuế lô nhỏ) cho phép một phần nhỏ nguyên liệu không đổi mã (mức tùy FTA). **Công đoạn đơn giản** (đóng gói, pha loãng, dán nhãn) thường không tạo xuất xứ.

#### 2.5.3. Vận chuyển trực tiếp và hóa đơn bên thứ ba

Hàng quá cảnh qua nước thứ ba thường vẫn hợp lệ nếu chỉ lưu kho trung chuyển, không chế biến thêm, có chứng từ chứng minh. Hóa đơn do công ty nước thứ ba phát hành được phép theo nhiều FTA khi khai đúng trên C/O. Kiểm tra điều khoản của FTA áp dụng.

#### 2.5.4. Chứng nhận xuất xứ tại Việt Nam (12/2026)

| Mốc | Nội dung | Nguồn |
|---|---|---|
| Từ 1/8/2026 | Theo Thông tư 26/2026/TT-BCT, Bộ Công Thương chỉ cấp 12 mẫu C/O, phần còn lại do cơ quan được phân cấp tại địa phương; doanh nghiệp đăng ký lại nơi cấp trên co.moit.gov.vn | [VOV](https://vov.vn/kinh-te/doanh-nghiep-luu-y-quy-dinh-moi-ve-cap-co-tu-18-post1320522.vov) |
| 22/12/2026 | Chính phủ ban hành **Nghị định 449/2026/NĐ-CP**, thay Nghị định 31/2018; hiệu lực chung từ **1/7/2027**, riêng khoản 3, 4 Điều 26 có hiệu lực ngay (cho phép tiếp tục xin cấp một số loại C/O) | [TTWTO VCCI](https://trungtamwto.vn/chuyen-de/34299-quy-dinh-moi-ve-giay-chung-nhan-xuat-xu-hang-hoa), [VnEconomy](https://vneconomy.vn/nghi-dinh-4492026nd-cp-thao-go-vuong-mac-co-thuc-day-xuat-khau-ben-vung.htm) |
| Tự chứng nhận EVFTA | Lô trị giá không quá 6.000 EUR có thể tự phát hành chứng từ, theo Thông tư 14/2026/TT-BCT (hiệu lực 10/5/2026) | [Toàn văn](https://moit.gov.vn/upload/2005517/20260428/Thong_tu_14_2026_TT_BCT_final_88aa1.pdf) |

Vì Nghị định 449 mới ban hành, **hỏi cơ quan cấp C/O** về điều khoản chuyển tiếp và thời hạn lưu hồ sơ trước khi áp dụng. Một số báo ghi lưu tối thiểu 5 năm; hãy đối chiếu toàn văn.

Mẫu C/O hay gặp: **D** (ATIGA), **E** (ACFTA), **AK/VK** (Hàn Quốc), **AJ/VJ** (Nhật), **EUR.1** (EVFTA/UKVFTA), cùng mẫu CPTPP, RCEP, EAEU, Ấn Độ, Chile, Israel, UAE. Đừng suy luận mẫu từ trí nhớ; tra thông tư quy tắc xuất xứ tương ứng.

**Tự chứng nhận = tự chịu trách nhiệm**: hải quan nước nhập có thể xác minh nhiều năm sau. Lưu định mức nguyên liệu, hóa đơn đầu vào, quy trình sản xuất theo lô.

### 2.6. FTA của Việt Nam: dùng như công cụ, không phải danh sách

#### 2.6.1. Tình trạng đến 12/2026

Theo [bảng tổng hợp của TTWTO-VCCI](https://trungtamwto.vn/chuyen-de/12065-tong-hop-cac-fta-cua-viet-nam-tinh-den-thang-112018) (đến tháng 10/2026): **17 FTA đang hiệu lực** (ATIGA, ACFTA, AKFTA, AJCEP, VJEPA, AIFTA, AANZFTA, VCFTA, VKFTA, EAEU, CPTPP, AHKFTA, EVFTA, UKVFTA, RCEP, VIFTA, FTA Việt Nam - UAE hiệu lực 3/2/2026) và **1 đã ký chưa hiệu lực** (Việt Nam - EFTA, ký 18/10/2026, đang phê chuẩn). Bảng đầy đủ và thời điểm xem [8-ECONOMICS/10, mục 2.5](../8-ECONOMICS/10-international-trade.md).

**Hoa Kỳ không có FTA với Việt Nam.** Ngày 14/12/2026 hai bên ra [Tuyên bố chung](https://www.whitehouse.gov/briefings-statements/2026/12/joint-statement-on-an-agreement-between-the-united-states-of-america-and-the-socialist-republic-of-viet-nam-on-reciprocal-fair-and-balanced-trade/) về việc đàm phán Hiệp định đối ứng đã hoàn tất về cơ bản; tuyên bố **chưa** phải hiệp định đã ký và không công bố mức thuế. Mức thuế Mục 301 và đề xuất thêm xem [8-ECONOMICS/10, mục 2.9](../8-ECONOMICS/10-international-trade.md); kiểm tra lại USTR/CBP trước khi báo giá.

#### 2.6.2. Quy trình chọn FTA cho một lô

```
1. Mã HS đúng
2. Tra thuế MFN của nước nhập
3. Tra thuế theo TỪNG FTA áp dụng (có khi RCEP cao hơn VKFTA, VJEPA khác AJCEP)
4. Tra quy tắc xuất xứ của từng FTA; loại cái không đạt
5. Biên độ ưu đãi = thuế MFN - thuế FTA; trừ chi phí chứng minh
6. Chọn FTA có lợi ròng dương, ghi vào hợp đồng và C/O
```

$$\text{Lợi ròng} = \text{Trị giá tính thuế} \times (t_{MFN} - t_{FTA}) - C_{\text{chứng minh}}$$

Nếu biên độ 0 (MFN đã 0%), đừng tốn công xin C/O trừ khi khách yêu cầu. Người được lợi trực tiếp thường là **người nhập**: hãy đưa lợi ích này vào đàm phán giá.

---

## III. Case Studies thực tế

> Ghi chú độ tin cậy: case 3.1, 3.2, 3.3 dựa trên sự kiện công khai; các phép tính dán nhãn "giả định minh họa" là tự thiết kế để minh họa. Case 3.4 hoàn toàn là giả định. Một vụ lớn khác (hạt điều xuất sang Italy, 2022) đã phân tích ở [8-ECONOMICS/10, mục 3.2](../8-ECONOMICS/10-international-trade.md).

### 3.1. Case thành công (Việt Nam, công khai): lô gạo thơm đầu tiên theo EVFTA (2020)

#### Bối cảnh

EVFTA hiệu lực 1/8/2020, EU mở hạn ngạch gạo cho Việt Nam 80.000 tấn/năm với thuế 0% trong hạn ngạch (gồm 30.000 tấn gạo thơm). Công ty CP Nông nghiệp Công nghệ cao Trung An (Cần Thơ) là một trong những đơn vị xuất các lô đầu tiên theo cơ chế này (Lộc Trời cũng công bố lô tương tự). Nguồn: [SGGP](https://www.sggp.org.vn/nhung-lo-gao-thom-dau-tien-theo-evfta-vao-eu-post567086.html), [Tạp chí Công Thương](https://tapchicongthuong.vn/can-tho-dong-lo-gao-dau-tien-xuat-khau-vao-eu-voi-thue-suat-0-74539.htm), [Vietnam News](https://vietnamnews.vn/economy/771748/can-tho-to-export-first-batch-of-rice-to-eu-with-zero-tariff.html).

#### Số liệu công bố

| Chỉ tiêu | Theo báo chí 9/2020 |
|---|---|
| Lô đầu | 5 container, khoảng 150 tấn gạo thơm sang Đức |
| Hợp đồng khung | 3.000 tấn ST20 và Jasmine |
| Giá bán | ST20 trên 1.000 USD/tấn; Jasmine khoảng 600 USD/tấn |

#### Phân tích từng bước

1. **Sản phẩm đúng danh mục**: gạo thơm thuộc các giống được liệt kê trong hạn ngạch ưu đãi; lô phải có chứng nhận chủng loại theo yêu cầu.
2. **Xuất xứ**: gạo trồng tại Việt Nam đạt tiêu chí "thu được toàn bộ".
3. **Truy xuất**: công ty có vùng nguyên liệu, giúp kiểm soát dư lượng và giống (rào cản kỹ thuật SPS của EU là phần khó thật sự).
4. **Định giá (giả định minh họa)**: giả sử 75 tấn mỗi loại: doanh thu 75 × 1.000 + 75 × 600 = 120.000 USD. Giả sử thuế ngoài hạn ngạch 175 EUR/tấn cho phần này (**giả định, tra TARIC theo mã và thời điểm**): tiết kiệm thuế của người mua ≈ 150 × 175 = 26.250 EUR.
5. **Ý nghĩa**: thuế ưu đãi là lợi thế giá, nhưng có điều kiện (hạn ngạch, chứng từ, SPS). Lợi ích đến được người bán khi giá hợp đồng phản ánh nó.

#### Diễn giải

Thành công không đến từ "có FTA" mà từ việc **chuẩn bị trước ngày hiệu lực**: khách hàng sẵn, vùng nguyên liệu, giống được công nhận, bộ chứng từ. Các con số giá là theo lô công bố, không đại diện cho giá thị trường bền vững; tôi không tìm được kết quả toàn hợp đồng 3.000 tấn.

#### Bài học và hành động

1. Đọc **điều kiện hưởng** (hạn ngạch, giống, giấy xác nhận) trước khi hứa giá 0% thuế cho khách.
2. Chuẩn bị chứng từ xuất xứ và truy xuất theo vùng trồng.
3. Ghi rõ trong hợp đồng ai chịu nếu hạn ngạch hết.

### 3.2. Case thất bại (Việt Nam, công khai): 5 container nông sản đi Dubai (2023)

#### Bối cảnh

Một nhóm 4 doanh nghiệp Việt Nam xuất 5 container hồ tiêu, quế, hạt điều, hoa hồi trị giá khoảng 516.761 USD cho một công ty mua tại Dubai, thanh toán **nhờ thu D/P**, ngân hàng thu hộ tại UAE (theo [Tạp chí Công Thương](https://tapchicongthuong.vn/bai-viet/vu-nghi-lua-dao-hang-xuat-khau-sang-uae-quyet-liet-bao-ho-quyen-loi-va-giam-ton-that-cho-doanh-nghiep-108027.htm), [Vietnam News](https://vietnamnews.vn/economy/1595184/payment-for-4-out-of-5-containers-recovered-in-alleged-scam-of-export-to-uae.html)). Chứng từ gốc gửi qua chuyển phát tới ngân hàng thu.

#### Diễn biến công bố

- 4 container bị lấy khỏi cảng Jebel Ali mà người bán chưa nhận tiền.
- Ngày 10-12/10/2023, ngân hàng thu hộ hoàn trả 354.990,42 USD trên 355.232 USD giá trị 4 lô ([VnEconomy](https://vneconomy.vn/doanh-nghiep-ho-tieu-dieu-bi-lua-dao-tai-dubai-duoc-hoan-tra-gan-355-000-usd.htm)).
- Container hoa hồi còn nằm tại cảng từ 26/7/2023; tại thời điểm báo đưa, doanh nghiệp còn đàm phán phí lưu bãi, luật sư, đưa hàng về. Tôi không tìm được kết quả cuối cùng.
- Lưu ý: các nguồn lệch nhau về giá trị từng phần (355.232 + ước khoảng 126.300 của lô hoa hồi = 481.532, nhỏ hơn 516.761). Hãy coi các số là gần đúng.

#### Phân tích từng bước

| Bước | Điểm kiểm soát | Điều đã xảy ra theo nguồn công khai |
|---|---|---|
| 1. Thẩm định khách | Đăng ký kinh doanh, lịch sử, quan hệ ngân hàng | Nguồn công khai không đủ để kết luận mức thẩm định |
| 2. Chọn phương thức | D/P: ngân hàng không cam kết trả | Người bán phụ thuộc chuỗi giao nhận chứng từ |
| 3. Gửi chứng từ | Đến đúng người có thẩm quyền | Theo giải thích được Bộ Công Thương nêu, điểm yếu nằm ở khâu chuyển phát/giao nhận chứng từ tại phía ngân hàng mua |
| 4. Phát hiện | Theo dõi tình trạng container | Phát hiện khi hàng đã rời cảng |
| 5. Cứu hộ | Thương vụ, hiệp hội, ngân hàng | Thu hồi được gần hết 4 lô (99,93% giá trị 4 lô) |

#### Diễn giải

Thu hồi 354.990,42 / 355.232 ≈ 99,93% là kết quả **hiếm và không nên xem là bình thường**: nó đến từ việc can thiệp nhanh của nhiều bên. Cái học được là D/P chỉ an toàn bằng **mắt xích yếu nhất của việc giao chứng từ**. Không nên quy kết cá nhân hay tổ chức nào: kết luận điều tra cuối cùng tôi không tìm thấy.

#### Chi phí ẩn (giả định minh họa)

Giả sử lô 126.300 USD nằm cảng 90 ngày, lưu container và lưu bãi 100 USD/ngày, chi phí vốn 9%/năm, bán lại giảm 10%:

| Khoản | Tính | USD |
|---|---|---|
| Lưu bãi | 90 × 100 | 9.000 |
| Chi phí vốn | 126.300 × 9% × 90/360 | 2.842 |
| Giảm giá bán lại | 126.300 × 10% | 12.630 |
| Tổng | 9.000 + 2.842 + 12.630 | **24.472 (≈ 19,4%)** |

#### Bài học và hành động

1. Đơn mới, thị trường mới: cọc cao hoặc L/C xác nhận; D/P chỉ sau khi đã có lịch sử.
2. Xác minh SWIFT, địa chỉ ngân hàng thu **độc lập**; yêu cầu ngân hàng xác nhận đã nhận bản gốc.
3. Theo dõi container hằng ngày; có phương án báo cảng, Thương vụ ngay khi bất thường.
4. Không dồn nhiều container vào một đợt với khách mới.

### 3.3. Case quốc tế (thất bại về chứng từ): Hanil Bank v. PT Bank Negara Indonesia (Mỹ, 2000)

#### Bối cảnh

Tranh chấp L/C tại Tòa quận liên bang phía Nam New York (số 96 Civ. 3201). L/C đáng lẽ mở cho người thụ hưởng tên **"Sung Jun"** (theo yêu cầu của người mua) nhưng phát hành ghi **"Sung Jin"**. Chứng từ ghi đúng "Sung Jun". Ngân hàng phát hành từ chối trả sau khi người yêu cầu mở L/C không chấp nhận bỏ qua sai biệt ([tóm tắt Quimbee](https://www.quimbee.com/cases/hanil-bank-v-perseroan-terbatas-bank-negara-indonesia), [thư viện ICC](https://library.iccwbo.org/content/tfb/legalcases/legalcase_2001_Hanil_Bank_v_PT_Bank_Negara_Indonesia.htm)).

#### Phân tích từng bước

1. Lỗi xuất phát từ khâu phát hành L/C, không phải người thụ hưởng tự viết sai.
2. Người thụ hưởng không yêu cầu sửa L/C trước khi giao hàng.
3. Bên xuất trình lập luận sai một chữ không gây nhầm lẫn; tòa không chấp nhận, dựa trên tiền lệ coi sai tên là sai biệt đáng kể.
4. Theo tóm tắt, tòa cũng nhấn mạnh **người thụ hưởng có trách nhiệm kiểm tra L/C**: họ chịu hệ quả nếu không phát hiện L/C không đạt mục đích thương mại, dù lỗi gốc ở ngân hàng.

#### Diễn giải

Chi phí kiểm tra L/C là vài chục phút; chi phí bỏ qua là mất cả cam kết ngân hàng. Luật và thực hành ở mỗi tòa, mỗi giai đoạn có thể khác (ví dụ UCP 600 nới hơn về dữ liệu "không cần giống hệt nhưng không được mâu thuẫn"), nhưng đừng đặt cược vào sự khoan dung. Tóm tắt trên dựa vào nguồn thứ cấp; cần đọc bản án gốc nếu trích dẫn chính thức.

#### Bài học và hành động

1. Đối chiếu **từng ký tự** tên, địa chỉ, mô tả hàng ngay khi nhận MT700; yêu cầu sửa trước khi giao.
2. Người chịu trách nhiệm L/C phải là một người cụ thể, có checklist.
3. Lập "lịch ngày lùi": ngày giao, ngày nộp chứng từ, ngày hết hạn.

### 3.4. Case SME Việt Nam: "Quế Hương Trà Bồng" xuất 1 container quế đi Hàn Quốc (giả định minh họa)

#### Bối cảnh

Công ty TNHH Quế Hương Trà Bồng (tên giả định, 25 người, Quảng Ngãi) nhận đề nghị mua 12 tấn quế (1 container 20'), khách Hàn Quốc lần đầu. Khách hỏi giá **CIF Busan**, muốn **D/P**. Chi phí theo thang giá ở mục 2.1.5. Chi phí sản xuất và thu mua mỗi tấn giả định 2.500 USD (đã gồm quy đổi). Mọi số thuế, phí trong case là giả định.

#### Bước 1 - Lợi nhuận theo điều kiện giao

Doanh thu CIF = 38.163 USD (tương ứng EXW 36.000 sau khi trừ cộng thêm). Chi phí sản xuất và thu mua 12 × 2.500 = 30.000 USD. Chi phí đến lên tàu 900; cước 1.200; bảo hiểm 63.

Lãi góp = 38.163 − 30.000 − 900 − 1.200 − 63 = **6.000 USD (≈ 15,7% doanh thu CIF)**, khớp với EXW 36.000 − 30.000. Ở đây các khoản cộng thêm được chuyển nguyên cho khách, nên lãi không đổi theo Incoterms; rủi ro thì đổi: nếu báo CIF mà cước tăng 500 USD sau khi ký, lãi còn 5.500 USD (giảm 8,3%). Vì vậy báo giá CIF cần **hạn hiệu lực cước**.

#### Bước 2 - Chọn FTA

Ba FTA áp cho Hàn Quốc: VKFTA, AKFTA, RCEP. Việc làm: tra mã HS 09.06 trên biểu thuế Hàn Quốc theo từng FTA; quế Việt Nam trồng và chế biến trong nước thường đạt "thu được toàn bộ". Chọn FTA có thuế thấp nhất, C/O tương ứng (VK, AK, hoặc mẫu RCEP). Giả sử MFN 8% và một FTA 0% (giả định): tiết kiệm cho khách 38.163 × 8% ≈ **3.053 USD**. Đây là con số để đàm phán: "tôi giúp anh tiết kiệm 3.053 USD, giá tôi giữ nguyên".

#### Bước 3 - Phương thức thanh toán

Khách muốn D/P. Theo bảng 2.2.5: D/P có tổng chi phí 1.205,8 USD với mất tệ nhất 11.449 USD (≈ 1,9 lần lãi góp lô này); L/C 1.018,6 USD, mất tệ nhất 15.265 USD nhưng xác suất xảy ra giả định chỉ bằng 1/10 so với T/T (0,3% so với 3%); T/T 30/70 761,3 USD, mất tệ nhất 10.686 USD.

Công ty chỉ chịu được mất khoảng một lô lãi góp (6.000 USD). Cả ba phương án vượt ngưỡng nếu xảy ra, nên cần **giảm rủi ro** chứ không chỉ chọn mã:

| Cấu trúc đề xuất | Lý do |
|---|---|
| Đề nghị L/C trả ngay, ngân hàng phát hành hạng tốt; nếu ngân hàng yếu thì xác nhận | Rủi ro vỡ nhỏ nhất |
| Nếu khách không chịu: cọc 65% + 35% trước khi giao bản gốc B/L | Phần rủi ro còn 13.357 USD, $LGD$ 40% ≈ 5.343 USD, dưới ngưỡng |
| Đơn thử nhỏ hơn (nửa container) nếu khách không đồng ý cả hai | Giảm quy mô mất |

(13.357 USD là 35% của 38.163. Cọc tối thiểu để về dưới ngưỡng là khoảng 61%: 38.163 × (1 − 0,61) × 40% ≈ 5.953 USD; cọc 50% chưa đủ vì còn mất 7.633 USD. L/C theo giả định LGD 40% vẫn có mức mất tệ nhất 15.265 USD; được chọn vì xác suất rất thấp, nên L/C phải từ ngân hàng tốt hoặc được xác nhận.)

#### Bước 4 - Hợp đồng và chứng từ

Điều khoản mẫu: "CIF Busan, Incoterms 2020; L/C không hủy ngang trả ngay theo UCP 600; mô tả hàng, dung sai ±5%; chứng thư kiểm định độ ẩm và kim loại nặng do tổ chức A cấp, không do người mua ký; C/O theo FTA đã chọn; tranh chấp tại trọng tài (nêu trung tâm)". Lập bảng dữ liệu gốc: tên công ty, mã HS, trọng lượng tịnh/cả bì, số container, cảng.

#### Bước 5 - Lịch ngày lùi

| Mốc | Ngày |
|---|---|
| L/C về, kiểm tra và xin sửa | T+0 đến T+3 |
| Thu mua, sơ chế, lấy mẫu kiểm định | T+3 đến T+25 |
| Giao hàng muộn nhất | T+30 |
| Nộp C/O và chứng từ | trong 10 ngày sau giao (đặt trước hạn UCP 21 ngày) |
| L/C hết hạn | T+55 |

#### Bước 6 - Quyết định

Nhận đơn khi khách mở L/C hoặc chấp nhận cọc từ 65%; nếu không thì giảm quy mô đơn thử; từ chối D/P cho lô đầu. Sau 3 lô trả đúng hạn, xem lại và cân nhắc bảo hiểm tín dụng để chuyển điều kiện nới hơn.

#### Bài học

Một đơn hàng tốt cần khớp **đồng thời** giá, Incoterms, thanh toán, xuất xứ, chứng từ. Tối ưu một cái mà bỏ cái kia là đánh đổi mù.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày cho lô xuất khẩu đầu tiên

| Giai đoạn | Việc | Đầu ra |
|---|---|---|
| Ngày 1-15 | Đăng ký tài khoản hải quan, chữ ký số, ngân hàng hỗ trợ L/C; xác định mã HS | Hồ sơ doanh nghiệp xuất khẩu |
| Ngày 16-30 | Tra giấy phép, kiểm tra chuyên ngành, yêu cầu nước nhập, FTA và quy tắc xuất xứ | Bảng yêu cầu thị trường |
| Ngày 31-45 | Dựng thang giá, mẫu hợp đồng, mẫu chứng từ; chọn forwarder | Báo giá chuẩn |
| Ngày 46-60 | Thẩm định khách, chốt thanh toán, đơn mẫu | Hợp đồng có điều khoản an toàn |
| Ngày 61-90 | Sản xuất, khai hải quan, C/O, nộp chứng từ, thu tiền; rút kinh nghiệm | Lô đầu hoàn tất |

### 4.2. Phân công vai trò khi công ty chỉ có vài người

| Việc | Người chịu trách nhiệm | Kiểm tra chéo |
|---|---|---|
| Báo giá, Incoterms | Kinh doanh | Chủ doanh nghiệp duyệt giá D |
| L/C, chứng từ | 1 nhân viên XNK | Kế toán đối chiếu L/C |
| Hải quan | Đại lý hải quan thuê ngoài | Nội bộ duyệt tờ khai, mã HS |
| Xác nhận đổi tài khoản | Kế toán trưởng | Gọi điện số đã lưu |

Thuê đại lý hải quan **không** chuyển trách nhiệm khai đúng: doanh nghiệp là người chịu trách nhiệm về dữ liệu.

### 4.3. Khi là người nhập khẩu

1. Yêu cầu C/O/tự chứng nhận **trong hợp đồng**; ghi ai chịu thuế chênh nếu C/O bị bác.
2. Ưu tiên CIF/CIP nếu bạn không quản nổi cước; FCA nếu muốn chủ động.
3. Trả trước lớn cho nhà cung cấp mới: dùng L/C, thanh toán theo mốc, hoặc bảo lãnh.
4. Kiểm tra cấm, giấy phép, kiểm tra chuyên ngành **trước khi** đặt hàng.

### 4.4. Sai lầm điển hình

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Báo giá DDP theo thuế hôm nay | Thuế đổi, bạn chịu lỗ | Dùng FCA/DAP, điều khoản thuế đổi |
| Dùng FOB cho container mà không kiểm soát bãi | Hàng hỏng ở bãi, tranh cãi rủi ro | Dùng FCA |
| Xin C/O sau khi hàng đến | Mất thời gian, có thể mất ưu đãi | Xác nhận xuất xứ trước sản xuất |
| Để khách giữ bản gốc hoặc telex release | Mất hàng và tiền | Chỉ release khi tiền về |
| Ghi mã HS theo lời khách | Truy thu, phạt | Tự phân loại, xin xác định trước |
| Không đọc L/C | Bị từ chối | Checklist L/C trong 48 giờ |

---

## V. Tools & Templates

### 5.1. Công cụ

| Công cụ | Dùng để | Chi phí |
|---|---|---|
| Trade Map, Market Access Map (ITC) | Dữ liệu thị trường, thuế | Một phần miễn phí |
| TARIC (EU), HTSUS (Mỹ), biểu thuế Hải quan nước nhập | Tra thuế theo mã | Miễn phí |
| Cổng [trungtamwto.vn](https://trungtamwto.vn), [fta.moit.gov.vn](https://fta.moit.gov.vn) | Cam kết thuế và quy tắc xuất xứ | Miễn phí |
| co.moit.gov.vn (eCoSys) | Khai và cấp C/O | Lệ phí theo quy định |
| Cổng Hải quan và phần mềm khai báo | Tờ khai điện tử | Phần mềm thuê trả phí theo nhà cung cấp (tra giá thực tế) |
| Ấn phẩm ICC (Incoterms 2020, UCP 600, ISBP) | Văn bản gốc | Mua từ ICC/VCCI |

### 5.2. Mẫu bảng thang giá (Google Sheets)

```
Ô nhập: EXW, phí nội địa xuất, cước, r_bh, phí đích, thuế%, VAT%, tỷ giá
FCA  = EXW + phí nội địa
CFR  = FCA + cước
CIF  = CFR / (1 - 1.1 * r_bh)
DAP  = CIF + phí đích
DDP  = DAP + phí đại lý + CIF*thuế% + (CIF + CIF*thuế%)*VAT%
Biên = (Giá báo - chi phí sản xuất - chi phí người bán chịu) / Giá báo
```

### 5.3. Checklist L/C trong 48 giờ (bản rút gọn)

| # | Kiểm tra |
|---|---|
| 1 | Tên, địa chỉ người thụ hưởng và người mở đúng từng ký tự |
| 2 | Số tiền, đồng tiền, dung sai |
| 3 | Mô tả hàng khớp hợp đồng |
| 4 | Hạn giao, hạn nộp, hạn hiệu lực và nơi hết hạn |
| 5 | Chứng từ yêu cầu: có lấy được không, ai ký |
| 6 | Cảng đi/đến, chuyển tải, giao từng phần |
| 7 | Dẫn chiếu UCP 600; ngân hàng xác nhận nếu cần |
| 8 | Không có điều kiện phi chứng từ hoặc phụ thuộc ý người mua |

---

## VI. Bài tập thực hành

### Bài 1. Điểm chuyển rủi ro

Hàng quế CIF Busan bị ướt trên biển. Ai chịu rủi ro, ai mua bảo hiểm, bảo hiểm ở mức nào theo Incoterms?

**Đáp án**: người mua chịu rủi ro (đã chuyển khi hàng lên tàu ở cảng đi). Người bán mua bảo hiểm tối thiểu theo Clauses C, 110% giá hợp đồng, và người mua được quyền đòi. Mức C hẹp; nếu lo ướt nên thỏa thuận mức rộng hơn hoặc mua thêm.

### Bài 2. Thang giá

EXW 20.000 USD, chi phí đến FCA 500 USD, cước 1.000 USD, phí bảo hiểm 0,2% trên 110% CIF. Tính CIF.

**Đáp án**: CFR = 20.000 + 500 + 1.000 = 21.500. CIF = 21.500 / (1 − 1,1 × 0,002) = 21.500 / 0,9978 ≈ **21.547,4 USD** (phí bảo hiểm ≈ 47,4).

### Bài 3. Xuất xứ

FOB 30.000 USD, nguyên liệu không xuất xứ 19.500 USD, ngưỡng RVC 40% (theo FTA giả định). Đạt không? Cần giảm VNM bao nhiêu?

**Đáp án**: RVC = (30.000 − 19.500)/30.000 = 35%, không đạt. Cần $VNM \le 60\% \times 30.000 = 18.000$, tức giảm **1.500 USD** (hoặc dùng quy tắc chuyển đổi mã nếu PSR cho phép chọn).

### Bài 4. Thuế nhập khẩu

CIF 10.000 USD, tỷ giá tính thuế 25.800, thuế NK 10%, GTGT 10% (giả định). Tính tổng nộp khi thông quan và phần tiết kiệm nếu FTA còn 0%.

**Đáp án**: CIF = 258 triệu; thuế NK = 25,8 triệu; GTGT = (258 + 25,8) × 10% = 28,38 triệu; tổng **54,18 triệu**. FTA: GTGT = 25,8 triệu, tổng 25,8 triệu. Tiết kiệm tiền mặt 28,38 triệu, trong đó 25,8 triệu là chi phí thật.

### Bài 5. L/C

L/C không ghi thời hạn xuất trình. Giao hàng ngày 1/3, L/C hết hạn 15/4. Hạn nộp muộn nhất là ngày nào?

**Đáp án**: 21 ngày dương lịch sau ngày giao là **22/3**; sớm hơn ngày hết hạn 15/4 nên hạn là 22/3 (nếu ngày cuối rơi vào ngày ngân hàng nghỉ, xem Điều 29 UCP 600).

### Bài 6. Tình huống

Khách gửi email "đã đổi tài khoản nhận tiền" ngay trước khi bạn chuyển tiền cọc cho nhà cung cấp nước ngoài. Làm gì?

**Đáp án**: dừng thanh toán; gọi số điện thoại đã lưu từ trước (không lấy số trong email); xác minh bằng ít nhất hai người; báo ngân hàng nếu đã chuyển.

### Bài 7. Tư duy

Một lô hàng có MFN nước nhập 0%. Có nên xin C/O FTA không?

**Đáp án**: không vì lợi thuế (biên độ 0). Chỉ làm khi khách yêu cầu vì lý do khác (chính sách mua sắm, hạn ngạch, chứng minh nguồn gốc), và phải cân chi phí.

---

## PHỤ LỤC: CHECKLIST THAO TÁC XUẤT NHẬP KHẨU TỔNG HỢP

### Trước khi báo giá
- □ Đã xác định mã HS và chính sách mặt hàng (cấm, giấy phép, kiểm tra chuyên ngành)
- □ Đã tra thuế MFN và từng FTA, tính lợi ròng
- □ Đã đọc quy tắc xuất xứ (PSR) và đánh giá khả năng đạt
- □ Đã dựng thang giá, ghi hạn hiệu lực cước, nêu điểm Incoterms cụ thể và "Incoterms 2020"

### Trước khi ký
- □ Đã thẩm định khách qua nguồn độc lập
- □ Đã chọn phương thức thanh toán theo mất tệ nhất và tổng chi phí
- □ Hợp đồng có luật áp dụng, giải quyết tranh chấp, điều khoản thuế đổi
- □ Với L/C: bản nháp L/C đã được hai bên thống nhất

### Khi thực hiện
- □ L/C được kiểm tra trong 48 giờ, sửa trước khi giao
- □ Một bảng dữ liệu gốc cho mọi chứng từ; đã đối chiếu chéo
- □ Đã mua bảo hiểm trước ngày giao (nếu cần)
- □ Tài khoản hải quan đã làm sạch; phần mềm khai cập nhật
- □ C/O hoặc tự chứng nhận đúng mẫu, đúng tiêu chí

### Sau khi giao
- □ Nộp chứng từ trong hạn; theo dõi vận đơn gốc và container
- □ Đối chiếu tiền về; không release khi chưa thu đủ
- □ Lưu hồ sơ xuất xứ, định mức, hóa đơn theo thời hạn quy định
- □ Ghi nhận sai sót cho lô sau

### Bảng công thức tổng hợp

| Nội dung | Công thức |
|---|---|
| CIF (phí trên 110%) | $CIF = \dfrac{CFR}{1 - 1{,}1 r_{bh}}$ |
| Thuế nhập khẩu | $T_{NK} = CIF \times t_{NK}$ |
| GTGT nhập khẩu (không có TTĐB, BVMT) | $(CIF + T_{NK}) \times t_{GTGT}$ |
| RVC gián tiếp | $(FOB - VNM)/FOB \times 100\%$ |
| RVC trực tiếp | $VOM/FOB \times 100\%$ |
| Tổng chi phí thanh toán | $Phí + A_f r d/360 + E \, p \, LGD$ |
| Lợi ròng FTA | $\text{Trị giá} \times (t_{MFN} - t_{FTA}) - C$ |

---

*Tài liệu tham khảo: ICC, Incoterms 2020; ICC, UCP 600, ISBP 821, URC 522; WCO, Công ước HS; TTWTO-VCCI, tổng hợp FTA của Việt Nam (đến 10/2026); Nghị định 449/2026/NĐ-CP, Thông tư 26/2026/TT-BCT, Thông tư 14/2026/TT-BCT, Luật 11/2026/QH16, Thông tư 121/2025/TT-BTC (cần đối chiếu văn bản hiện hành); Nhà Trắng, Tuyên bố chung Mỹ - Việt ngày 14/12/2026; Báo Công Thương, VnEconomy, Vietnam News, SGGP, Tạp chí Công Thương; Hanil Bank v. PT Bank Negara Indonesia (S.D.N.Y. 2000).*
