# 05. Quản trị Quan hệ Nhà cung cấp (Supplier Relationship Management - SRM)

> **Mục tiêu**: Giúp người mới hiểu vì sao phải *quản trị* quan hệ với nhà cung cấp chứ không chỉ *mua hàng*, biết phân khúc nhà cung cấp, đo hiệu suất bằng scorecard, thiết kế hợp đồng tạo đúng động cơ, phát triển nhà cung cấp, kiểm soát rủi ro phụ thuộc, hợp tác VMI/CPFR và chấm dứt quan hệ có trật tự - kèm lộ trình làm được ở SME.

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist SRM tổng hợp

Liên quan: [02. Procurement & Sourcing](02-procurement-and-sourcing.md) (ma trận Kraljic, TCO, đấu thầu), [09. Bullwhip](09-bullwhip-effect.md), [11. Rủi ro & phục hồi](11-supply-chain-risk-and-resilience.md), [nền tảng SCM](../6-operations-management/03-supply-chain-management.md).

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà SRM giải quyết

Mua hàng trả lời câu hỏi "mua của ai, giá bao nhiêu" tại **một thời điểm**. Nhưng hợp đồng ký xong mới là lúc giá trị được tạo ra hoặc mất đi:

- Hàng giao trễ làm dừng dây chuyền.
- Tỷ lệ lỗi âm thầm tăng, tốn công kiểm và làm lại.
- Nhà cung cấp chủ chốt gặp khó tài chính mà bên mua biết sau cùng.
- Bên mua ép giá quá mức, nhà cung cấp chuyển năng lực sang khách khác khi thị trường khan hàng.

**SRM** là cách làm có hệ thống để (1) quyết định nhà cung cấp nào đáng đầu tư thời gian, (2) đo và phản hồi hiệu suất, (3) thiết kế luật chơi để hai bên có lý do làm đúng, (4) cùng cải thiện, (5) phòng rủi ro và (6) rút ra khi cần.

Lý do SRM có giá trị: ở nhiều ngành sản xuất và thương mại, chi mua ngoài chiếm phần lớn giá thành. Một cải thiện nhỏ ở đầu vào đi thẳng vào lợi nhuận, còn một sự cố ở đầu vào có thể chặn cả doanh thu chứ không chỉ phần giá trị linh kiện.

### 1.2. Nguồn gốc: từ "ép giá" đến "quan hệ"

| Mốc | Đóng góp | Ý nghĩa cho SRM |
|---|---|---|
| Emerson (1962) | Lý thuyết quyền lực - phụ thuộc | Quyền lực của A lên B bằng mức B phụ thuộc vào A |
| Williamson (1975, 1985) | Kinh tế học chi phí giao dịch (TCE) | Đầu tư chuyên biệt tạo rủi ro bị "khóa", cần hợp đồng và cơ chế quản trị |
| Kraljic (1983) | Phân nhóm hàng mua theo giá trị và rủi ro | Nguồn của tư duy phân khúc (chi tiết ở [02](02-procurement-and-sourcing.md)) |
| Dwyer, Schurr & Oh (1987) | Quan hệ mua - bán phát triển theo giai đoạn | Nhận biết - khám phá - mở rộng - cam kết - tan rã |
| Dyer & Singh (1998) | "Quan điểm quan hệ" (relational view) | Lợi thế cạnh tranh có thể nằm ở *cặp* doanh nghiệp: tài sản chuyên biệt, chia sẻ tri thức, năng lực bổ sung, quản trị hiệu quả |
| VICS (1998, 2004) | Khung CPFR | Chuẩn hóa hợp tác dự báo và bổ sung hàng |

Nhiều nghiên cứu về ngành ô tô Nhật (Dyer và cộng sự) cho thấy các hãng như Toyota dùng hiệp hội nhà cung cấp, chuyên gia tại chỗ và cam kết dài hạn để hạ chi phí giao dịch và tăng học hỏi. Đây là bằng chứng từ một bối cảnh cụ thể; không nên suy ra rằng "hợp tác" luôn thắng "cạnh tranh" ở mọi ngành.

### 1.3. Logic cốt lõi: giao dịch hay hợp tác?

| Tiêu chí | Quan hệ giao dịch (arm's-length) | Quan hệ hợp tác |
|---|---|---|
| Phù hợp khi | Hàng chuẩn, nhiều người bán, đổi dễ | Hàng đặc thù, ít người bán, đổi tốn kém |
| Thông tin chia sẻ | Đơn hàng | Dự báo, kế hoạch, chi phí, chất lượng |
| Đầu tư riêng | Gần như không | Khuôn, IT, con người |
| Rủi ro chính | Giá và giao hàng bất ổn | Bị khóa (lock-in), mất khách quan |
| Chi phí quản lý | Thấp | Cao |

**Tại sao không hợp tác với tất cả?** Hợp tác tốn thời gian người giỏi. Một SME có 40 nhà cung cấp mà họp chiến lược với cả 40 thì không sâu được với ai.

### 1.4. Bằng chứng, giới hạn và phê bình

- **Quan hệ gắn bó có mặt tối.** Villena, Revilla và Choi (2011, *Journal of Operations Management* 29(6)) tìm thấy quan hệ phi tuyến giữa vốn xã hội và hiệu quả: quá ít hoặc quá nhiều đều có thể kém. Khi quá thân, người mua giảm khách quan và nhà cung cấp dễ cơ hội hơn.
- **Khảo sát tự báo cáo.** Nhiều nghiên cứu SRM dựa trên bảng hỏi một phía; quan hệ nhân quả (hợp tác tạo hiệu quả, hay công ty vốn mạnh mới hợp tác được) khó tách bạch.
- **Số liệu "thành công" từ nhà tư vấn/nhà cung cấp phần mềm** thường không kiểm chứng độc lập.
- **Chuyển giao mô hình Nhật** cần thời gian, khối lượng mua đủ lớn và tính liên tục của nhân sự; SME thường thiếu cả ba.

**Điểm hay nhầm**: "SRM" không phải là tên một phần mềm. Phần mềm chỉ lưu dữ liệu; SRM là quy trình và hành vi ra quyết định.

---

## II. Chi tiết từng thành phần

### 2.1. Phân khúc nhà cung cấp (Supplier Segmentation)

#### 2.1.1. Khác gì với Kraljic?

Kraljic phân **mặt hàng mua** (giá trị, rủi ro nguồn cung). SRM cần thêm góc nhìn **nhà cung cấp**: cùng một mặt hàng, hai nhà cung cấp có thể đáng đối xử khác nhau. Hai câu hỏi:

1. **Tầm quan trọng với ta**: chi tiêu, ảnh hưởng tới khách hàng, khả năng thay thế.
2. **Tiềm năng quan hệ**: năng lực cải tiến, chất lượng quản trị, thiện chí, và *ta có quan trọng với họ không*.

#### 2.1.2. Ma trận 4 nhóm

```
Tầm quan trọng với DN
   CAO  | CHỦ CHỐT CẦN CHẤN CHỈNH |  ĐỐI TÁC CHIẾN LƯỢC
        | (sửa/phát triển/thay)   |  (cùng kế hoạch, cải tiến)
   ----------------------------------------------------------
   THẤP | GIAO DỊCH               |  ƯU TIÊN / NUÔI DƯỠNG
        | (tự động hóa, đấu giá)  |  (thử thêm việc, theo dõi)
                THẤP                        CAO
                     Năng lực & thiện chí hợp tác
```

| Nhóm | Số lượng gợi ý ở SME | Ai phụ trách | Nhịp làm việc |
|---|---|---|---|
| Đối tác chiến lược | 2-5 | Chủ DN/giám đốc | Họp tháng, review quý |
| Chủ chốt cần chấn chỉnh | 1-4 | Trưởng mua hàng + QA | Kế hoạch hành động 90 ngày |
| Ưu tiên/nuôi dưỡng | 5-10 | Nhân viên mua hàng | Review quý |
| Giao dịch | Phần còn lại | Theo quy trình chuẩn | Review năm, tự động hóa |

#### 2.1.3. Ta có phải "khách hàng được ưu tiên"?

Khi khan hàng, nhà cung cấp chia năng lực theo mức họ coi trọng khách. Nghiên cứu về *preferred customer status* (ví dụ Schiele, Calvi và Gibbert, 2012) đặt lại câu hỏi: không chỉ "chọn ai" mà còn "làm sao để họ muốn chọn mình". SME mua ít vẫn có thể được ưu tiên nhờ: trả tiền đúng hạn, dự báo trung thực, đơn hàng đều, phản hồi nhanh, không đổi yêu cầu sát giờ.

**Chỉ số cần biết**: tỷ trọng của ta trong doanh thu nhà cung cấp.

$$s = \frac{\text{Giá trị ta mua trong năm}}{\text{Doanh thu năm của nhà cung cấp}}$$

$s$ nhỏ: ta ít sức ảnh hưởng. $s$ rất lớn (ví dụ trên 30-40%, ngưỡng kinh nghiệm, không phải quy tắc): họ phụ thuộc ta, ta có ảnh hưởng nhưng cũng mang trách nhiệm và rủi ro kéo nhau xuống.

### 2.2. Scorecard nhà cung cấp

#### 2.2.1. Tại sao phải có scorecard?

Không đo thì đánh giá theo trí nhớ: sự cố gần nhất và người bán dễ mến được cho điểm cao. Scorecard tạo **ngôn ngữ chung** giữa mua hàng, sản xuất, QA, kế toán và giữa hai công ty.

#### 2.2.2. Chọn chỉ số

| Nhóm | Chỉ số | Công thức | Lưu ý |
|---|---|---|---|
| Giao hàng | OTD / OTIF | Số dòng đúng hạn (và đủ) / tổng số dòng | Chốt "đúng hạn" theo ngày nào, dung sai bao nhiêu; OTIF chi tiết ở [12](12-performance-measurement-and-sop.md) |
| Chất lượng | PPM lỗi | Số đơn vị lỗi / số đơn vị nhận × 1.000.000 | Định nghĩa "lỗi" kèm ảnh mẫu |
| Chi phí | Giá, chi phí kém chất lượng | Giá + phí do lỗi/trễ | Đừng chỉ đo giá mua |
| Đáp ứng | Thời gian phản hồi sự cố | Giờ từ báo đến phương án | |
| Linh hoạt | Số ngày đáp ứng đơn tăng 20% | Ngày | |
| Tuân thủ/bền vững | Chứng nhận, an toàn, môi trường | Đạt/không đạt | Xem [08](08-sustainable-supply-chain.md) |

Quy tắc: 5-7 chỉ số, mỗi chỉ số có nguồn dữ liệu, người nhập, tần suất. Chỉ số không ai thu thập được thì bỏ.

#### 2.2.3. Chuẩn hóa và chấm điểm

Đơn vị khác nhau (%, PPM, VNĐ, giờ) nên phải quy về thang 0-100:

$$s_{\text{cao tốt}} = \min\left(100, \max\left(0, \frac{x - x_{\min}}{x_{\max} - x_{\min}} \times 100\right)\right), \qquad s_{\text{giá}} = \frac{P_{\min}}{P} \times 100$$

$$S = \sum_i w_i s_i, \quad \sum_i w_i = 1$$

Với chỉ số "thấp tốt" (PPM, giờ, ngày) đảo dấu: $s = \frac{x_{\max}-x}{x_{\max}-x_{\min}}\times 100$.

**Vì sao phải ghi ngưỡng $x_{\min}, x_{\max}$ trước?** Đổi ngưỡng sau khi thấy số là cách dễ nhất để "nắn" thứ hạng.

#### 2.2.4. Ví dụ tính (giả định minh họa, đã kiểm tra bằng Python)

Ba nhà cung cấp chai thủy tinh. Ngưỡng: OTD 70-98%; PPM 5.000 (tốt) - 40.000 (tệ); phản hồi 4-72 giờ; linh hoạt 3-14 ngày.

| Chỉ số | A | B | C |
|---|---|---|---|
| OTD | 96% | 88% | 78% |
| PPM lỗi | 8.000 | 32.000 | 21.000 |
| Giá (VNĐ/chai) | 4.200 | 3.950 | 3.800 |
| Phản hồi sự cố (giờ) | 8 | 24 | 72 |
| Đáp ứng đơn tăng (ngày) | 4 | 7 | 14 |

Bộ trọng số W1 (OTD 30, chất lượng 30, giá 25, phản hồi 10, linh hoạt 5) và W2 "nặng giá" (15, 15, 60, 5, 5):

| Nhà cung cấp | Điểm W1 | Điểm W2 |
|---|---|---|
| A | 91,9 | 91,2 |
| B | 60,4 | 77,5 |
| C | 49,9 | 72,4 |

**Diễn giải**: A dẫn đầu ở cả hai bộ. Nhưng khoảng cách co lại rõ khi tăng trọng số giá: C từ cách A 42 điểm còn 18,8 điểm. Trọng số **là quyết định chiến lược**, không phải kỹ thuật; nên thử 2-3 bộ (phân tích độ nhạy) trước khi kết luận.

#### 2.2.5. Scorecard không thay được chi phí bằng tiền

Cộng chi phí do lỗi và trễ vào giá, giả định mỗi chai lỗi làm mất thêm 12.000 VNĐ (nước sốt trong chai, công làm lại) và mỗi chai thuộc lô trễ gây thêm 2.000 VNĐ (đổi ca, gom hàng gấp):

$$C_{\text{hiệu dụng}} = P + \frac{\text{PPM}}{10^6}(P + 12{.}000) + (1-\text{OTD}) \times 2{.}000$$

| NCC | Giá | Phí lỗi/chai | Phí trễ/chai | Chi phí hiệu dụng |
|---|---|---|---|---|
| A | 4.200 | 129,6 | 80 | 4.409,6 |
| B | 3.950 | 510,4 | 240 | 4.700,4 |
| C | 3.800 | 331,8 | 440 | 4.571,8 |

**Nhà cung cấp đắt nhất trên báo giá (A) lại rẻ nhất khi tính đủ.** Thứ hạng này phụ thuộc hai giả định 12.000 và 2.000; hãy đo thật bằng sổ sự cố. Khung đầy đủ là TCO ở [02](02-procurement-and-sourcing.md).

#### 2.2.6. Bẫy của đo lường

- **Đo gì được nấy** (Kerr, 1975, "thưởng A mà mong B"): thưởng OTD thuần túy khiến nhà cung cấp giao thiếu cho kịp hạn. Phải ghép OTD với độ đủ (in-full).
- **Đa nhiệm** (Holmström & Milgrom, 1991): khi chỉ đo được một phần việc, người bị đo dồn sức vào phần đó và bỏ phần khó đo (hợp tác, cảnh báo sớm).
- **Lỗi từ phía mua**: trễ do ta đổi đơn hoặc duyệt mẫu chậm không được tính cho họ. Scorecard công bằng thì mới được tin.

### 2.3. Hợp đồng và khuyến khích

#### 2.3.1. Tại sao hợp đồng cần thiết kế động cơ?

Mỗi bên tối đa hóa lợi nhuận riêng. Với hàng khó bán lại, người mua chịu toàn bộ rủi ro tồn kho nên đặt ít hơn mức tối ưu cho *cả chuỗi*. Đây là **biên lợi nhuận kép** (double marginalization): cả chuỗi mất lợi nhuận dù không ai làm sai. (Mô hình newsvendor cơ bản ở [quản trị tồn kho](../6-operations-management/04-inventory-management.md).)

#### 2.3.2. Ví dụ: hợp đồng giá sỉ, mua lại và chia doanh thu

Giả định minh họa: sản phẩm theo mùa, giá bán lẻ $p = 100.000$, chi phí sản xuất $c = 40.000$, hàng ế bỏ (giá trị 0), cầu chuẩn $N(1.000; 200)$.

Tỷ số tới hạn của cả chuỗi: $(p-c)/p = 0{,}6$. Nếu bán sỉ $w = 70.000$, nhà bán lẻ chỉ thấy $(p-w)/p = 0{,}3$.

**Hợp đồng mua lại (buyback)**: nhà sản xuất mua lại mỗi đơn vị ế giá $b$. Chuỗi được phối hợp khi $\frac{p-w}{p-b} = \frac{p-c}{p}$. Đặt tham số chia phần $\phi$:

$$w = p - \phi(p-c), \qquad b = p(1-\phi)$$

**Hợp đồng chia doanh thu (revenue sharing)**: bán sỉ $w = \phi c$, nhà bán lẻ giữ tỷ lệ $\phi$ doanh thu.

Với $\phi = 0{,}465$ (đã chạy Python):

| Phương án | Đặt hàng | LN bán lẻ (triệu) | LN nhà SX (triệu) | Cả chuỗi (triệu) |
|---|---|---|---|---|
| Giá sỉ $w=70.000$ | 895 | 23,05 | 26,85 | 49,90 |
| Buyback $w=72.100$, $b=53.500$ | 1.051 | 24,31 | 27,97 | 52,27 |
| Chia doanh thu $w=18.600$, giữ 46,5% | 1.051 | 24,31 | 27,97 | 52,27 |

**Phân tích từng bước**:
1. Cả chuỗi tăng 2,37 triệu nhờ đặt đúng lượng tối ưu.
2. Để **cả hai** cùng lợi, $\phi$ phải nằm trong khoảng 0,441-0,486. Chọn $\phi = 0{,}5$ thì nhà sản xuất chỉ còn 26,14 triệu, thấp hơn hợp đồng cũ và họ sẽ từ chối.
3. Hai loại hợp đồng cho cùng kết quả trên giấy, khác ở vận hành: buyback cần kiểm đếm hàng trả; chia doanh thu cần dữ liệu bán hàng đáng tin.

Nguồn lý thuyết: Pasternack (1985) về chính sách mua lại cho hàng ngắn ngày; Cachon & Lariviere (2005) về chia doanh thu. Giới hạn: giả định hai bên biết phân phối cầu, không có chi phí giám sát; thực tế nhà bán lẻ có thể giảm nỗ lực bán khi biết được trả hàng.

#### 2.3.3. Các điều khoản SME nên có

| Điều khoản | Mục đích | Câu hỏi kiểm tra |
|---|---|---|
| Đặc tả, mẫu chuẩn, tiêu chí nghiệm thu | Tránh tranh cãi "lỗi hay không" | Có ảnh/mẫu lưu hai bên? |
| Lead time, dung sai giao hàng, cách tính trễ | Đo OTD được | Tính theo ngày nhận hay ngày xuất? |
| Giá và cơ chế điều chỉnh (chỉ số nguyên liệu, tỷ giá) | Chia rủi ro biến động | Công thức có nguồn số liệu công khai? |
| Dự báo: ràng buộc hay tham khảo; vùng đóng băng | Tránh đơn đổi sát giờ | Ai chịu hàng tồn đã đặt? |
| Thưởng/phạt, bồi thường | Tạo động cơ | Phạt có tương xứng và thực thi được? |
| Sở hữu khuôn mẫu, bản vẽ, dữ liệu | Không bị giữ làm con tin | Khuôn ghi tên ai, lấy về thế nào? |
| Thông báo thay đổi (nguyên liệu, nhà máy, nhà cung cấp phụ) | Không bị bất ngờ | Báo trước bao nhiêu ngày? |
| Quyền kiểm tra, bảo mật, tuân thủ | Kiểm soát | |
| Chấm dứt và hỗ trợ chuyển giao | Rút ra được | Giao hàng nốt, bàn giao khuôn, tồn kho |

**Lưu ý pháp lý Việt Nam (cần đối chiếu văn bản hiện hành)**: theo Điều 301 Luật Thương mại 2005, mức phạt vi phạm không quá 8% giá trị phần nghĩa vụ bị vi phạm (trừ trường hợp Điều 266). Theo các bài tổng hợp (LuatVietnam, tra 12/2026), Luật số 27/2026/QH16 thông qua ngày 13/11/2026 bãi bỏ Chương VII Luật Thương mại 2005 (gồm Điều 301) từ **01/01/2028**; hợp đồng mua bán, cung ứng dịch vụ ký từ ngày đó theo Bộ luật Dân sự 2015, còn hợp đồng ký trước nhìn chung vẫn theo luật tại thời điểm ký trừ khi thỏa thuận khác. Hãy hỏi luật sư trước khi soạn hợp đồng dài hạn vắt qua mốc này. Tài liệu này không phải tư vấn pháp lý.

### 2.4. Phát triển nhà cung cấp (Supplier Development)

#### 2.4.1. Tại sao bỏ tiền nâng năng lực người khác?

Khi không có nguồn thay thế tốt, hoặc chi phí đổi cao hơn chi phí sửa, việc nâng năng lực nhà cung cấp rẻ hơn đi tìm người mới. Rủi ro: nhà cung cấp mang năng lực đó phục vụ đối thủ (free-riding).

| Mức | Ví dụ | Chi phí/cam kết |
|---|---|---|
| Phản hồi | Gửi scorecard, nêu lỗi | Rất thấp |
| Khuyến khích | Tăng tỷ trọng đơn khi đạt mục tiêu | Thấp |
| Hỗ trợ trực tiếp | Đào tạo, kỹ sư tới xưởng, cải tiến quy trình | Trung bình - cao |
| Đầu tư | Tạm ứng mua thiết bị, góp vốn | Cao, rủi ro cao |

#### 2.4.2. Quy trình (diễn giải theo Handfield, Krause, Scannell & Monczka, 2000)

1. Chọn mặt hàng quan trọng.
2. Chọn nhà cung cấp cần phát triển (điểm thấp nhưng đáng cứu).
3. Lập nhóm liên chức năng (mua hàng, QA, sản xuất).
4. Họp cấp quản lý, nói thẳng vấn đề và lợi ích hai bên.
5. Chốt dự án cụ thể, chỉ số, mốc, phân chia chi phí - lợi ích.
6. Triển khai, chuyển giao kiến thức.
7. Theo dõi, điều chỉnh, ghi nhận thành quả.

#### 2.4.3. Bằng chứng

Krause, Handfield và Tyler (2007, *Journal of Operations Management* 25) gắn cam kết của bên mua và vốn xã hội với cải thiện hiệu suất; đây là khảo sát doanh nghiệp Mỹ, không phải thử nghiệm ngẫu nhiên. Lưu ý chung: chương trình chỉ có "đánh giá + yêu cầu" mà không đầu tư thời gian hay chia lợi ích thường không bền.

### 2.5. Rủi ro phụ thuộc và sức mạnh hai chiều

#### 2.5.1. Hai chiều phụ thuộc

| | Họ ít cần ta | Họ rất cần ta |
|---|---|---|
| **Ta ít cần họ** | Thị trường tự do, đấu giá được | Ta có ưu thế; đừng vắt kiệt |
| **Ta rất cần họ** | **Vùng nguy hiểm** | Phụ thuộc lẫn nhau: đối tác |

Vùng nguy hiểm cần một trong các hướng: tìm nguồn dự phòng, giữ tồn kho chiến lược, chuẩn hóa thiết kế để thay được, ký cam kết dài hạn đổi lấy năng lực đảm bảo, hoặc làm mình hấp dẫn hơn (mục 2.1.3). Đây chính là tăng BATNA (xem [BATNA](../12-negotiation-and-communication/02-batna.md)).

#### 2.5.2. Đo mức tập trung

$$\text{HHI} = \sum_i (\text{tỷ trọng}_i \times 100)^2$$

Chia 70-20-10 cho HHI = 5.400; chia 40-40-20 cho HHI = 3.600. HHI thấp chưa chắc an toàn: ba nhà cung cấp cùng mua từ một lò nấu thủy tinh hoặc cùng một khu công nghiệp vẫn đổ cùng lúc. Phải hỏi **tầng 2** (tier-2). Khung đầy đủ về rủi ro, TTR/TTS ở [11](11-supply-chain-risk-and-resilience.md).

#### 2.5.3. Dấu hiệu sớm cần theo dõi

Giao trễ tăng dần; đòi thanh toán trước; đổi người liên hệ liên tục; lỗi mới xuất hiện; nợ lương/nợ thuế trên thông tin công khai; từ chối cho kiểm tra xưởng.

### 2.6. Hợp tác VMI và CPFR

#### 2.6.1. Tại sao chia sẻ dữ liệu?

Nhà cung cấp chỉ thấy đơn đặt hàng thì đang đoán cầu qua một "bộ lọc méo" (lô đặt, khuyến mãi, tâm lý dự trữ). Thấy dữ liệu bán hàng và tồn kho, họ lập kế hoạch sát hơn - một trong các cách giảm [bullwhip](09-bullwhip-effect.md).

#### 2.6.2. So sánh

| | VMI (Vendor Managed Inventory) | CPFR |
|---|---|---|
| Ai quyết định bổ sung | Nhà cung cấp, trong khoảng min-max thỏa thuận | Hai bên đồng thuận |
| Dữ liệu cần | Tồn kho, xuất bán | Thêm kế hoạch khuyến mãi, dự báo hai phía |
| Độ phức tạp | Trung bình | Cao |
| Rủi ro | Nhà cung cấp dồn hàng; ai sở hữu tồn kho? | Tốn người, dễ chết khi đổi nhân sự |

**CPFR** do VICS công bố hướng dẫn từ 1998; bản sửa 2004 tổ chức thành 4 nhóm hoạt động: chiến lược & kế hoạch, quản lý cầu & cung, thực thi, phân tích.

#### 2.6.3. Điều kiện làm VMI

- Dữ liệu tồn kho khớp thực tế (nếu sai, VMI khuếch đại cái sai).
- Thỏa thuận min-max, quyền sở hữu hàng, hàng cận hạn, phí thiếu/thừa.
- KPI chung: fill rate, ngày tồn kho, số lần giao khẩn.
- Thử trên 3-5 mã bán đều trước, không làm ngay với hàng mới hay hàng theo mùa.

### 2.7. Vòng đời quan hệ và chấm dứt

#### 2.7.1. Khi nào chấm dứt?

Lỗi an toàn/tuân thủ nghiêm trọng, gian lận, không cải thiện sau kế hoạch hành động, mất khả năng cung ứng, hoặc chiến lược của ta đổi. **Không** chấm dứt chỉ vì có người chào rẻ hơn 3% nếu chi phí chuyển đổi lớn hơn lợi ích.

#### 2.7.2. Chi phí chuyển đổi

$$\text{Hòa vốn (tháng)} = \frac{\text{Đánh giá mẫu} + \text{khuôn} + \text{tồn kho đệm} + \text{phế phẩm giai đoạn đầu}}{\text{Tiết kiệm mỗi tháng}}$$

#### 2.7.3. Rút ra có trật tự

1. Tìm và đánh giá nguồn mới **trước** khi báo.
2. Xác định tài sản của ta ở chỗ họ (khuôn, bản vẽ, nguyên liệu, dữ liệu).
3. Tích tồn kho đệm cho giai đoạn chuyển.
4. Thông báo bằng văn bản đúng thời hạn hợp đồng; nêu lý do sự kiện, không xúc phạm.
5. Thanh toán đúng phần đã nhận, giải quyết hàng dở dang.
6. Họp rút kinh nghiệm nội bộ.

Về pháp lý, đơn phương chấm dứt và hủy bỏ hợp đồng có điều kiện riêng (Bộ luật Dân sự 2015 Điều 423, 428; Luật Thương mại cho hợp đồng còn áp dụng). Cắt đơn đột ngột trái hợp đồng có thể phải bồi thường - cần luật sư.

### 2.8. Xử lý sự cố và thang leo thang (Escalation)

#### 2.8.1. Tại sao cần quy trình viết sẵn?

Khi lô hàng lỗi đang chặn dây chuyền, mọi người phản ứng theo cảm xúc: đổ lỗi, giữ tiền, dọa cắt đơn. Quy trình thống nhất trước tách hai việc: **chặn thiệt hại** ngay và **sửa nguyên nhân** sau đó. Nó cũng giữ tranh chấp khỏi biến thành ngừng giao hàng như ở case 3.2.

#### 2.8.2. Khung sáu bước (rút gọn từ cách giải quyết vấn đề kiểu 8D của ngành ô tô)

| Bước | Việc làm | Thời hạn gợi ý | Bằng chứng cần có |
|---|---|---|---|
| 1. Báo | Gửi ảnh, số lô, số lượng, ảnh hưởng | Trong ngày | Phiếu sự cố |
| 2. Cô lập | Khoanh lô nghi ngờ ở cả hai kho | 24 giờ | Biên bản khóa lô |
| 3. Tạm khắc phục | Kiểm 100%, giao bù, đổi ca | 48 giờ | Số lượng bù |
| 4. Nguyên nhân gốc | Hỏi "tại sao" đến mức hệ thống | 7 ngày | Sơ đồ nguyên nhân |
| 5. Hành động lâu dài | Đổi quy trình, khuôn, tiêu chí kiểm | 30 ngày | Tài liệu cập nhật |
| 6. Xác nhận | Theo dõi 3 lô liên tiếp không tái diễn | 60 ngày | Số PPM |

Xem thêm công cụ nguyên nhân gốc ở [quản trị chất lượng](../6-operations-management/02-quality-management.md).

#### 2.8.3. Thang leo thang

```
Cấp 1: Nhân viên mua hàng <-> Sales/KCS của NCC        (xử lý trong 2 ngày)
Cấp 2: Trưởng mua hàng <-> Trưởng bộ phận của NCC       (chưa xong sau 2 ngày)
Cấp 3: Chủ DN <-> Chủ/Giám đốc NCC                      (chưa xong sau 7 ngày, hoặc dừng máy)
Cấp 4: Hòa giải, trọng tài hoặc tòa án theo hợp đồng
```

Hai nguyên tắc: **vẫn giao hàng và vẫn thanh toán phần không tranh chấp** trong lúc leo thang (nếu hợp đồng cho phép); và ghi biên bản mọi cuộc họp.

#### 2.8.4. Nói chuyện khó mà giữ quan hệ

- Tách người khỏi vấn đề; nêu dữ liệu trước, nhận định sau.
- Hỏi ràng buộc của họ (nguyên liệu, nhân công, dòng tiền) trước khi đòi.
- Đề xuất ít nhất hai phương án cùng có lợi (xem [ZOPA](../12-negotiation-and-communication/03-zopa.md)).

---

## III. Case Studies thực tế

### 3.1. Case thành công: Hỏa hoạn Aisin Seiki và mạng lưới Toyota (1997)

#### Bối cảnh

Ngày 01/02/1997, một nhà máy của Aisin Seiki tại Kariya (Nhật) cháy. Theo các nguồn thứ cấp (Wikipedia; Nishiguchi & Beaudet, *MIT Sloan Management Review*, 1998), nhà máy này cung cấp khoảng 99% van điều chỉnh áp suất phanh (P-valve) cho Toyota, phần còn lại của Nissin Kogyo; do sản xuất đúng lúc (JIT), tồn kho ở Toyota chỉ tính bằng giờ (được nêu khoảng 4 giờ).

#### Số liệu công khai

| Mốc | Sự kiện (nguồn thứ cấp) |
|---|---|
| 01/02 | Cháy trước rạng sáng |
| 05/02 | Các van dùng được đầu tiên từ nguồn thay thế được giao |
| Khoảng 07/02 | Dây chuyền lắp ráp Toyota chạy lại |
| Sau đó | Aisin và Toyota hoàn chi phí cho nhà cung cấp hỗ trợ, kèm khoản thưởng khoảng 100 triệu USD (theo Wikipedia) |

Nhiều doanh nghiệp trong và ngoài nhóm Toyota cùng nhận sản xuất thay, kể cả đơn vị chưa từng làm loại van này.

#### Phân tích từng bước

1. **Tại sao một đám cháy dừng cả tập đoàn?** Nguồn tập trung + tồn kho rất mỏng. Đây là cái giá của hiệu quả.
2. **Tại sao phục hồi nhanh?** Nhà cung cấp đã có quan hệ lâu dài, chia sẻ phương pháp sản xuất và tin rằng nỗ lực sẽ được ghi nhận; Aisin chia sẻ bản vẽ và kỹ thuật cho bên làm thay.
3. **Vai trò của "trả sau công bằng"**: nhiều bên hành động trước khi có hợp đồng chi tiết; việc hoàn chi phí và thưởng củng cố niềm tin cho lần sau.
4. **Giới hạn**: phục hồi nhờ quan hệ không xóa đi lỗi thiết kế là nguồn đơn. Sau sự cố, theo các nguồn, Toyota giảm số biến thể linh kiện và nhà cung cấp tăng dự phòng.

#### Diễn giải kinh doanh

Vốn quan hệ là một dạng "bảo hiểm" không nằm trên bảng cân đối, chỉ tích lũy được trong thời bình.

#### Bài học và hành động

- Liệt kê linh kiện một nguồn kèm số ngày tồn còn dùng được.
- Chia sẻ thông tin và đối xử công bằng khi yên ổn để được giúp khi có sự cố.
- Không coi tinh thần hợp tác là thay thế cho kế hoạch dự phòng.

### 3.2. Case thất bại: Volkswagen và hai nhà cung cấp thuộc Prevent (08/2016)

#### Bối cảnh

Tháng 8/2016, hai nhà cung cấp Car Trim (bọc ghế) và ES Automobilguss (chi tiết gang cho hộp số), thuộc nhóm Prevent, ngừng giao hàng sau tranh chấp liên quan việc Volkswagen hủy một hợp đồng. Phía nhà cung cấp đòi bồi thường cho doanh thu mất đi. (Theo Fortune/AP; bài này không kết luận bên nào đúng.)

#### Số liệu công khai

| Hạng mục | Con số (báo chí) |
|---|---|
| Nhà máy bị ảnh hưởng | 6 trên 10 nhà máy của VW ở Đức |
| Lao động bị ảnh hưởng | Khoảng 27.700-28.000 |
| Mẫu xe | Golf, Passat và một số dây chuyền động cơ, hộp số |
| Thiệt hại ước tính | UBS ước khoảng 100 triệu EUR lãi gộp nếu Wolfsburg dừng một tuần (ước tính của bên phân tích) |
| Kết thúc | Thỏa thuận ngày 23/08 sau hơn 20 giờ đàm phán; điều khoản không công bố đầy đủ |

#### Phân tích từng bước

1. **Phụ thuộc**: với những chi tiết này VW không thể đổi nguồn trong vài ngày, nên một nhà cung cấp nhỏ hơn VW rất nhiều vẫn dừng được sản xuất.
2. **Quyền lực không chỉ theo quy mô**: theo Emerson, quyền lực đến từ mức độ *không thay thế được*.
3. **Tranh chấp hợp đồng lan sang giao hàng**: khi không còn cơ chế xử lý bất đồng được hai bên chấp nhận, việc giao hàng trở thành đòn bẩy.
4. **Lan truyền**: theo báo chí, khoảng 500 nhà cung cấp chi tiết cho Golf phải xử lý tồn kho dư.

#### Diễn giải kinh doanh

Tiết kiệm từ đơn nguồn có thể bị xóa sạch bởi vài ngày dừng máy. Sau đó CEO VW cho biết sẽ rà soát chiến lược nhà cung cấp và mua hàng.

#### Bài học và hành động

- Trước khi hủy/đổi hợp đồng, rà xem đối tác đang giữ mặt hàng nào không thay được.
- Có thủ tục leo thang tranh chấp và điều khoản tiếp tục giao hàng trong lúc thương lượng (mức thực thi tùy luật).
- Tạo nguồn dự phòng **trước** khi cần đối đầu.

### 3.3. Case Việt Nam công khai: Samsung và Bộ Công Thương phát triển nhà cung cấp

#### Bối cảnh

Doanh nghiệp công nghiệp hỗ trợ Việt Nam muốn vào chuỗi cung ứng điện tử toàn cầu nhưng thường thiếu chuẩn chất lượng và quản trị sản xuất. Từ 2015, Bộ Công Thương và Samsung triển khai chương trình tư vấn cải tiến, sau mở rộng sang đào tạo chuyên gia, khuôn mẫu và nhà máy thông minh.

#### Số liệu (do các bên tham gia công bố, chưa có đánh giá độc lập mà chúng tôi tìm được)

| Chỉ số | Giá trị | Ghi chú |
|---|---|---|
| Doanh nghiệp được tư vấn cải tiến | 379 (báo chí, 11/2025) | Cộng dồn từ 2015 |
| Chuyên gia tư vấn được đào tạo | 406 (cùng nguồn) | |
| Nhà cung cấp cấp 1 người Việt | 4 (2014) → 29 (cuối 2017) → 51 (cuối 2021) | Thông cáo Samsung Việt Nam |
| Giai đoạn tiếp theo | Nhà máy/khuôn mẫu thông minh; Bắc Ninh ký hợp tác 2026-2030 (07/2026) | |

Các nguồn khác ghi số nhà cung cấp theo định nghĩa khác (gộp cấp 1 và cấp 2, hoặc không ghi mốc), nên không ghép thành một chuỗi số.

#### Phân tích từng bước

1. **Vấn đề của bên mua**: muốn nội địa hóa để rút ngắn lead time và giảm rủi ro nhập khẩu.
2. **Cơ chế**: chuyên gia xuống xưởng cải tiến quy trình (mức "hỗ trợ trực tiếp" ở 2.4.1), có cơ quan nhà nước đồng tổ chức.
3. **Lợi ích nhà cung cấp**: học phương pháp quản trị, tăng cơ hội nhận đơn.
4. **Giới hạn khi đọc số**: được tư vấn **không** đồng nghĩa trở thành nhà cung cấp (379 so với vài chục cấp 1); có thể có chọn lọc (doanh nghiệp vốn mạnh mới được chọn); số liệu tự công bố.

#### Diễn giải và bài học

- SME cung ứng: coi chương trình kiểu này là cơ hội học và phải tự duy trì cải tiến sau khi chuyên gia rút.
- Tránh phụ thuộc một khách: đo tỷ trọng khách lớn nhất trong doanh thu của mình (mục 2.1.3, đảo vai).
- SME bên mua: bản thu nhỏ là "1 ngày/tháng cử QA tới xưởng nhà cung cấp chủ chốt".

### 3.4. Case bổ sung: thử nghiệm CPFR Walmart - Warner-Lambert (giữa thập niên 1990)

#### Bối cảnh và số liệu

Walmart và Warner-Lambert thử cùng dự báo cho dòng nước súc miệng Listerine, dùng dữ liệu bán hàng từ hệ thống Retail Link của Walmart. Theo Supermarket News (số liệu chủ yếu do phía nhà cung cấp công bố): tỷ lệ có hàng tại điểm được đo tăng từ 87% lên 98%, tồn kho nhóm 12 SKU giảm khoảng 20% trong đợt thử kéo dài vài tháng.

#### Phân tích và bài học

1. **Tại sao cả hai chỉ số cùng tốt?** Tồn kho cao thường là cách bù cho thông tin kém; thêm thông tin thì giữ ít hơn mà vẫn đủ hàng.
2. **Vì sao không nên suy rộng ngay**: phạm vi nhỏ (một dòng sản phẩm), hai doanh nghiệp lớn, được chú ý đặc biệt (dễ có hiệu ứng thử nghiệm), số liệu do bên có lợi ích công bố.
3. **Hành động**: thử trên vài mã, đo trước và sau, giữ nhóm mã đối chứng không đổi cách làm.

### 3.5. Case SME Việt Nam: Xưởng nước sốt "Vị Quê" tái cấu trúc nhà cung cấp chai *(giả định minh họa)*

#### Bối cảnh

Công ty TNHH Vị Quê (tên giả định), Long An, sản xuất nước sốt đóng chai, mua 1.200.000 chai thủy tinh mỗi năm: A 70% (4.200 VNĐ), B 20% (3.950), C 10% (3.800). Số liệu hiệu suất như mục 2.2.4. Doanh thu nhà cung cấp A khoảng 45 tỷ, B khoảng 6 tỷ (ước đoán của bên mua). Lãi góp mỗi chai thành phẩm là 14.000 VNĐ. Thời gian đưa nguồn khác vào thay: 6 tuần; tồn chai dự trữ: 2 tuần.

#### Bước 1 - Phân khúc và sức ảnh hưởng

Giá trị ta mua ở A: $0{,}7 \times 1{,}2 \text{ triệu} \times 4.200 = 3{,}53$ tỷ, tức $s \approx 7{,}8\%$ doanh thu A. Với B nếu nâng lên 40%: $s \approx 31{,}6\%$. Kết luận: ta ít quan trọng với A nhưng sẽ khá quan trọng với B. A là đối tác tốt nhưng khó "ép"; B là nơi đầu tư phát triển có đòn bẩy (và có trách nhiệm không để B sống nhờ mỗi mình ta).

#### Bước 2 - Rủi ro nếu A dừng

Sản lượng mất: $100.000 \text{ chai/tháng} \times \frac{6-2 \text{ tuần}}{52/12} \times 70\% \approx 64.615$ chai. Lãi góp mất:

$$64.615 \times 14.000 \approx 905 \text{ triệu VNĐ}$$

Giả định xác suất xảy ra 10%/năm: tổn thất kỳ vọng khoảng 90,5 triệu/năm.

#### Bước 3 - Phương án 40-40-20

A 40%, B 40% (phải cải tiến), thêm D 20% (4.100 VNĐ; giả định PPM 10.000, OTD 95%). HHI giảm từ 5.400 (70/20/10) còn 3.600. Nếu A dừng, tổn thất còn khoảng 517 triệu; tổn thất kỳ vọng còn 51,7 triệu, **giảm 38,8 triệu/năm**. Với xác suất 5% mức giảm là 19,4 triệu, với 20% là 77,5 triệu.

#### Bước 4 - Phát triển B

Mục tiêu 9 tháng: PPM 32.000 → 12.000, OTD 88% → 95%. Chi phí: 60 triệu một lần (kỹ thuật, khuôn kiểm, đào tạo) + 2 triệu/tháng (ngày công QA).

Chi phí kém chất lượng mỗi chai của B: trước 750,4 VNĐ, sau 291,4 VNĐ; tính trên 480.000 chai/năm (40% sản lượng), so với mua cùng lượng đó từ B chưa cải tiến:

$$(750{,}4 - 291{,}4) \times 480.000 = 220{,}3 \text{ triệu/năm}$$

Trừ 24 triệu vận hành còn 196,3 triệu; năm đầu sau khi trừ 60 triệu đầu tư còn 136,3 triệu; hòa vốn đầu tư khoảng 3,7 tháng (tính khi đã đạt mục tiêu). Cần đạt ít nhất khoảng 38% mức tiết kiệm kỳ vọng thì năm đầu mới không lỗ; đạt 50% thì năm đầu lãi khoảng 26 triệu.

#### Bước 5 - Tổng chi phí mua và kém chất lượng

| | Hiện tại 70/20/10 | Mục tiêu 40/40/20 |
|---|---|---|
| Tiền mua chai | 4.932 triệu | 4.896 triệu |
| Chi phí lỗi và trễ | 448,8 triệu | 303,1 triệu |
| **Tổng** | **5.380,8 triệu** | **5.199,1 triệu** |

Chênh lệch khoảng 181,7 triệu/năm (chưa trừ 24 triệu vận hành chương trình và chi phí đánh giá D). **Nhưng nếu B không cải thiện**, chuyển lượng sang B làm tổng chi phí tăng khoảng 38,7 triệu/năm so với hiện tại. Vậy lợi ích đến từ việc phát triển B, không phải từ chia lại đơn.

#### Bước 6 - Quyết định và triển khai

1. Giữ A 70% trong khi B cải tiến; chuyển dần 10% mỗi quý **chỉ khi** B đạt mốc PPM và OTD.
2. Mở hồ sơ đánh giá D (mẫu, thử 3 lô).
3. Nói rõ với A lý do chia nguồn, giữ cam kết khối lượng tối thiểu để A không coi mình bị bỏ.
4. Với C: rút dần, hoàn trả khuôn, thanh toán đủ (mục 2.7.3).
5. Scorecard hằng tháng; họp quý; điểm dừng: sau 6 tháng B chưa đạt PPM dưới 20.000 thì dừng đầu tư.

#### Diễn giải và bài học

Quyết định không dựa vào giá báo mà vào tổng chi phí cộng rủi ro. Điều kiện hóa việc chuyển đơn theo kết quả giúp tránh đổ tiền vào một nguồn chưa chứng minh được.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

```
Ngày 1-15    Xuất dữ liệu mua 12 tháng; xếp theo chi tiêu; đánh dấu mặt hàng một nguồn
Ngày 16-30   Phân khúc (2.1); chọn 5-10 nhà cung cấp quan trọng
Ngày 31-45   Chốt 5 chỉ số; lập sổ sự cố (ngày, lỗi, số lượng, tiền)
Ngày 46-60   Chấm thử, gửi scorecard cho nhà cung cấp, nghe phản hồi
Ngày 61-75   Kế hoạch hành động cho 1-2 nhà cung cấp yếu; rà hợp đồng
Ngày 76-90   Họp review quý đầu; quyết định giữ/phát triển/thay
```

### 4.2. Họp review quý (60 phút)

| Phút | Nội dung |
|---|---|
| 0-10 | Số liệu scorecard và xu hướng |
| 10-25 | Sự cố lớn: nguyên nhân gốc, không đổ lỗi |
| 25-40 | Dự báo nhu cầu 3-6 tháng, thay đổi sản phẩm |
| 40-50 | Đề xuất cải tiến của nhà cung cấp; **ta** cần sửa gì |
| 50-60 | Hành động, người chịu trách nhiệm, hạn |

### 4.3. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Chỉ ép giá mỗi năm | Chất lượng giảm ngầm, mất ưu tiên khi khan hàng | Đàm phán theo chi phí và dữ liệu |
| Scorecard 20 chỉ số | Không ai nhập, bỏ dở | 5 chỉ số có nguồn dữ liệu |
| Chấm điểm mà không phản hồi | Nhà cung cấp không biết sửa gì | Gửi điểm, họp, lập hành động |
| Đa nguồn hình thức | Cùng chung tier-2, rủi ro y nguyên | Hỏi nguồn nguyên liệu |
| Quan hệ cá nhân thay hợp đồng | Người nghỉ việc là mất thỏa thuận | Ghi văn bản |
| Trả chậm kéo dài | Mất thiện chí; hại nhà cung cấp nhỏ | Cân đối vốn lưu động ([working capital](../3-financial-management/06-working-capital-management.md)) |
| Nhận quà, "hoa hồng" | Xung đột lợi ích, giá bị đội | Quy định liêm chính (xem [02](02-procurement-and-sourcing.md)) |

### 4.4. Khi SME là bên cung cấp nhỏ

- Theo dõi tỷ trọng khách lớn nhất; đặt trần nội bộ (ví dụ 30-40%).
- Đàm phán điều khoản thời hạn báo trước khi cắt đơn.
- Không đầu tư khuôn chuyên biệt nếu không có cam kết khối lượng hoặc chia sẻ chi phí.
- Giữ scorecard về chính mình để đối chiếu với khách (xem [đàm phán nguyên tắc](../12-negotiation-and-communication/01-principled-negotiation.md)).
- Nhà cung cấp nước ngoài/khác văn hóa: xem [giao tiếp liên văn hóa](../12-negotiation-and-communication/05-cross-cultural-communication.md) và [chuỗi cung ứng toàn cầu](../15-international-business/07-global-supply-chain.md).

---

## V. Tools & Templates

### 5.1. Công cụ

| Công cụ | Dùng cho | Chi phí |
|---|---|---|
| Google Sheets / Excel | Scorecard, sổ sự cố | Sheets miễn phí cho cá nhân; Excel theo gói Microsoft 365 |
| Odoo (Purchase, Inventory) | Đơn mua, lịch sử giao hàng | Trang giá Odoo (tra 12/2026): một ứng dụng miễn phí; gói Standard khoảng 31,10 USD/người dùng/tháng nếu trả năm. Giá theo khu vực/đối tác có thể khác - kiểm tra lại |
| Phần mềm kế toán/kho đang dùng | Ngày đặt, ngày nhận, số lượng | Đã trả |
| Cổng nhà cung cấp/SRM chuyên dụng | Khi có hàng trăm nhà cung cấp | Báo giá riêng |

Bắt đầu bằng bảng tính. Chỉ mua phần mềm khi quy trình đã chạy ổn 2-3 quý.

### 5.2. Template scorecard (một dòng một nhà cung cấp, mỗi tháng)

```
Cột: Tháng | NCC | Số dòng đặt | Dòng đúng hạn & đủ | Số nhận | Số lỗi |
     Giá TB | Giờ phản hồi | Ghi chú lỗi do ta
Công thức:
  OTIF  = Dòng đúng hạn & đủ / Số dòng đặt
  PPM   = Số lỗi / Số nhận * 1000000
  Điểm  = MAX(0, MIN(100, (OTIF - 0.70) / (0.98 - 0.70) * 100))
Lưu ý: ngưỡng 70%-98% là ngưỡng đặt cho OTD ở mục 2.2.4; OTIF khắt khe hơn OTD nên hãy chốt ngưỡng riêng.
```

### 5.3. Template kế hoạch hành động 90 ngày

| Vấn đề | Dữ liệu gốc | Nguyên nhân | Hành động | Ai (NCC/ta) | Mốc | Chỉ số đóng |
|---|---|---|---|---|---|---|
| Ví dụ: chai nứt miệng | 3,2% lỗi | Lò ủ không ổn định (giả thuyết) | Kiểm soát nhiệt, kiểm lô đầu | NCC + QA ta | 60 ngày | PPM < 12.000 |

### 5.4. Template hồ sơ một trang cho nhà cung cấp chiến lược

```
Tên / tầng 2 quan trọng:        Chi tiêu năm:        s (tỷ trọng doanh thu họ):
Mặt hàng một nguồn?             Ngày tồn còn dùng:   Thời gian thay thế:
Người liên hệ (2 cấp):          Khuôn/bản vẽ ta sở hữu:
Điểm 3 quý gần nhất:            Rủi ro chính:        Phương án B:
Điều khoản hết hạn ngày:        Người chịu trách nhiệm:
```

### 5.5. Mã Python: chấm điểm và thử độ nhạy trọng số (đã chạy)

Số liệu là giả định minh họa ở mục 2.2.4; chỉ cần Python chuẩn.

```python
W1 = dict(otd=.30, q=.30, price=.25, resp=.10, flex=.05)
W2 = dict(otd=.15, q=.15, price=.60, resp=.05, flex=.05)
data = {
    "A": dict(otd=96, ppm=8000,  price=4200, resp=8,  flex=4),
    "B": dict(otd=88, ppm=32000, price=3950, resp=24, flex=7),
    "C": dict(otd=78, ppm=21000, price=3800, resp=72, flex=14),
}

def clip(x):
    return max(0.0, min(100.0, x))

p_min = min(d["price"] for d in data.values())
for name, d in data.items():
    s = dict(
        otd=clip((d["otd"] - 70) / 28 * 100),
        q=clip((40000 - d["ppm"]) / 35000 * 100),
        price=p_min / d["price"] * 100,
        resp=clip((72 - d["resp"]) / 68 * 100),
        flex=clip((14 - d["flex"]) / 11 * 100),
    )
    print(name,
          round(sum(W1[k] * s[k] for k in W1), 1),
          round(sum(W2[k] * s[k] for k in W2), 1))
```

Kết quả:

```
A 91.9 91.2
B 60.4 77.5
C 49.9 72.4
```

Cách dùng: thay `data` bằng số liệu 3 tháng gần nhất; nếu thứ hạng đổi khi đổi trọng số trong khoảng hợp lý, **đừng** quyết định bằng điểm, hãy xem lại chi phí bằng tiền.

### 5.6. Thuật ngữ

| Thuật ngữ | Nghĩa ngắn |
|---|---|
| OTD / OTIF | Đúng hạn / đúng hạn và đủ số lượng |
| PPM | Số đơn vị lỗi trên một triệu đơn vị |
| Lock-in | Bị khóa vào đối tác do chi phí đổi cao |
| Tier-2 | Nhà cung cấp của nhà cung cấp |
| Free-riding | Người khác hưởng khoản đầu tư ta bỏ ra |
| Double marginalization | Mỗi tầng cộng lãi riêng làm cả chuỗi bán ít hơn mức tối ưu |

---

## VI. Bài tập thực hành

### A. Tính toán

**Bài 1.** Nhà cung cấp E có OTD 91%, PPM 12.000, giá 4.000 (giá thấp nhất trong nhóm là 3.800), phản hồi 24 giờ, linh hoạt 7 ngày. Dùng ngưỡng và trọng số W1 của mục 2.2.4. Tính điểm.

**Đáp án**: OTD $=(91-70)/28\times100 = 75$; chất lượng $=(40.000-12.000)/35.000\times100 = 80$; giá $=3.800/4.000\times100 = 95$; phản hồi $=(72-24)/68\times100 = 70{,}6$; linh hoạt $=(14-7)/11\times100 = 63{,}6$. $S = 0{,}30\times75 + 0{,}30\times80 + 0{,}25\times95 + 0{,}10\times70{,}6 + 0{,}05\times63{,}6 = 22{,}5 + 24 + 23{,}75 + 7{,}06 + 3{,}18 = 80{,}5$.

**Bài 2.** Với $p=100.000$, $c=40.000$, $\phi=0{,}46$, tính $w$, $b$ của buyback và lợi nhuận mỗi bên biết cả chuỗi phối hợp đạt 52,27 triệu.

**Đáp án**: $w = 100.000 - 0{,}46\times60.000 = 72.400$; $b = 100.000\times0{,}54 = 54.000$. Bán lẻ $0{,}46\times52{,}27 \approx 24{,}0$ triệu, nhà sản xuất $\approx 28{,}2$ triệu. Cả hai hơn hợp đồng giá sỉ (23,05 và 26,85).

**Bài 3.** Đổi nhà cung cấp tốn 90 triệu, tiết kiệm 6 triệu/tháng. Hợp đồng sản phẩm còn 12 tháng. Có nên đổi?

**Đáp án**: hòa vốn 15 tháng > 12 tháng còn lại nên không đổi vì giá, trừ khi có lý do chất lượng/rủi ro được định lượng.

**Bài 4.** Chi tiêu một mặt hàng chia 50-30-20 cho ba nhà cung cấp. Tính HHI. Nếu chuyển thành 34-33-33 thì HHI bao nhiêu, và đã chắc an toàn hơn chưa?

**Đáp án**: $50^2+30^2+20^2 = 3.800$; $34^2+33^2+33^2 = 3.334$. Mức tập trung giảm, nhưng chỉ an toàn hơn nếu ba nguồn không chung nguyên liệu, vùng hoặc nhà vận chuyển; đồng thời khối lượng nhỏ hơn có thể làm mất ưu tiên và tăng giá.

**Bài 5.** Một gián đoạn làm mất 300 triệu lãi góp, xác suất 8%/năm. Nguồn dự phòng tốn thêm 30 triệu/năm và giảm thiệt hại còn 100 triệu. Có nên lập?

**Đáp án**: tổn thất kỳ vọng giảm $(300-100)\times 8\% = 16$ triệu < 30 triệu. Theo kỳ vọng thì không. Nhưng nếu 300 triệu đủ làm doanh nghiệp mất khả năng thanh toán hoặc mất khách lớn, có thể vẫn mua "bảo hiểm" - hãy ghi rõ lý do đó.

### B. Tình huống

**Bài 6.** Nhà cung cấp duy nhất báo tăng giá 12% sau khi bạn đã trả tiền khuôn nhưng hợp đồng không ghi quyền sở hữu khuôn. Bạn làm gì?

**Gợi ý**: thu thập chứng từ trả tiền khuôn; hỏi cơ sở chi phí; tính chi phí làm khuôn mới và thời gian; đàm phán tăng theo chỉ số công khai kèm xác nhận sở hữu khuôn bằng phụ lục; song song tìm nguồn hai; tham vấn luật sư.

**Bài 7.** Scorecard cho nhà cung cấp 62 điểm, nhưng nhân viên mua hàng nói "họ giúp ta rất nhiều lúc gấp". Xử lý thế nào?

**Gợi ý**: ghi nhận thành chỉ số (số lần giao khẩn đáp ứng, thời gian); kiểm tra đơn gấp có do dự báo kém của ta; không nâng điểm bằng cảm tính; quyết định theo cả điểm và ma trận phân khúc.

---

## PHỤ LỤC: CHECKLIST SRM TỔNG HỢP

### Phân khúc và đo lường
□ Đã có danh sách nhà cung cấp kèm chi tiêu 12 tháng
□ Đã đánh dấu mặt hàng một nguồn và ngày tồn còn dùng được
□ Đã chia 4 nhóm và gán người phụ trách
□ Scorecard 5-7 chỉ số, ngưỡng chốt trước, đã thử độ nhạy trọng số
□ Đã tính chi phí hiệu dụng (không chỉ giá mua)
□ Đã tách lỗi do bên mua gây ra

### Hợp đồng và phát triển
□ Đặc tả, mẫu chuẩn, cách tính trễ rõ ràng
□ Quyền sở hữu khuôn, bản vẽ, dữ liệu đã ghi
□ Điều khoản chấm dứt và chuyển giao
□ Đã đối chiếu quy định phạt vi phạm hiện hành (mốc 01/01/2028)
□ Chương trình phát triển có mục tiêu, chi phí, điểm dừng

### Rủi ro và hợp tác
□ Đã hỏi nguồn tầng 2
□ Có phương án dự phòng cho nhà cung cấp chiến lược
□ VMI/CPFR chỉ làm khi dữ liệu tồn kho đủ chính xác
□ Quy định liêm chính, xung đột lợi ích

### Sự cố và chấm dứt
□ Có phiếu sự cố và thang leo thang với người cụ thể ở cả hai bên
□ Phần không tranh chấp vẫn giao và trả trong lúc leo thang (nếu hợp đồng cho phép)
□ Trước khi cắt: nguồn thay thế đã thử lô, khuôn/bản vẽ đã thu hồi, tồn đệm đã tính

### Bảng công thức và khung tổng hợp

| Nội dung | Công thức/khung |
|---|---|
| Điểm có trọng số | $S = \sum w_i s_i$, $\sum w_i = 1$ |
| Chi phí hiệu dụng | $P + \frac{PPM}{10^6}(P+L_{lỗi}) + (1-OTD)L_{trễ}$ |
| Tỷ trọng ta trong doanh thu NCC | $s$ = giá trị mua / doanh thu NCC |
| Tập trung nguồn | HHI $=\sum(\text{tỷ trọng}\times100)^2$ |
| Buyback phối hợp | $w=p-\phi(p-c)$, $b=p(1-\phi)$ |
| Chia doanh thu | $w=\phi c$, bên bán lẻ giữ $\phi$ |
| Tổn thất gián đoạn | sản lượng mất × lãi góp × xác suất |
| Hòa vốn đổi nguồn | chi phí chuyển đổi / tiết kiệm mỗi tháng |

*Tài liệu tham khảo: Kraljic, P. (1983), HBR; Emerson, R. (1962), American Sociological Review; Williamson, O. (1985), The Economic Institutions of Capitalism; Dwyer, Schurr & Oh (1987), Journal of Marketing; Dyer & Singh (1998), Academy of Management Review; Pasternack (1985), Marketing Science; Cachon & Lariviere (2005), Management Science; Kerr (1975); Holmström & Milgrom (1991); Handfield et al. (2000), Sloan Management Review; Krause, Handfield & Tyler (2007) và Villena, Revilla & Choi (2011), Journal of Operations Management; Schiele, Calvi & Gibbert (2012), Industrial Marketing Management; Nishiguchi & Beaudet (1998), Sloan Management Review, "The Toyota Group and the Aisin Fire"; Wikipedia "1997 Aisin fire"; Fortune (08/2016) về tranh chấp VW; Supermarket News về CPFR Walmart - Warner-Lambert; thông cáo Samsung Việt Nam, VBF/diendandoanhnghiep (11/2025); LuatVietnam về Luật 27/2026/QH16; odoo.com/pricing (tra 12/2026).*
