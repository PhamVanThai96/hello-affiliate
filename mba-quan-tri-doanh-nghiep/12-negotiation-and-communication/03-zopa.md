# 03. ZOPA (Zone of Possible Agreement) - Vùng thỏa thuận khả dĩ: biết khi nào có thể chốt, chốt ở đâu và làm "chiếc bánh" lớn lên

> **Mục tiêu**: Hiểu **ZOPA** (vùng thỏa thuận khả dĩ) là khoảng giá trị mà cả hai bên cùng thấy tốt hơn việc không thỏa thuận; tính được **ZOPA** và **thặng dư (surplus)** từ giá bảo lưu; dùng **mỏ neo (anchoring)** và **nhượng bộ (concession)** có kỷ luật; đàm phán **nhiều điều khoản cùng lúc** để tạo thêm giá trị. Dành cho người mới, chủ SME và founder Việt Nam. Các số tính toán đã được chạy bằng Python. **Không phải tư vấn pháp lý/đầu tư**.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST ZOPA TỔNG HỢP](#phụ-lục-checklist-zopa-tổng-hợp)

> **Phân vai trong thư mục**: lợi ích và lập trường, 4 nguyên tắc Harvard, chiến thuật khó ở [`01-principled-negotiation.md`](./01-principled-negotiation.md); **BATNA**, giá bảo lưu, cải thiện phương án thay thế, cây quyết định ở [`02-batna.md`](./02-batna.md); thuyết phục ở [`04-persuasion-cialdini.md`](./04-persuasion-cialdini.md); khác biệt văn hóa khi trả giá ở [`05-cross-cultural-communication.md`](./05-cross-cultural-communication.md). Liên quan: [lý thuyết trò chơi](../8-ECONOMICS/04-game-theory.md), [ra quyết định và thiên lệch](../5-organizational-behavior/09-decision-making.md), [hợp đồng](../9-business-law-and-ethics/01-contract-law.md), [đạo đức kinh doanh](../9-business-law-and-ethics/08-business-ethics.md).

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề mà ZOPA giải quyết

Người mới đàm phán hay hỏi "nên đòi bao nhiêu?". Câu hỏi đúng hơn gồm ba phần:

1. **Có thỏa thuận nào khiến cả hai cùng có lợi không?** Nếu không, mọi kỹ thuật ăn nói đều vô ích; nên dừng sớm.
2. **Nếu có, khoảng đó rộng bao nhiêu?** Đây là "chiếc bánh" hai bên chia.
3. **Mình lấy được phần nào, và có làm bánh to thêm được không?**

ZOPA trả lời câu 1 và 2; mỏ neo, nhượng bộ và đàm phán nhiều điều khoản trả lời câu 3.

### 1.2. Định nghĩa

| Thuật ngữ | Ý nghĩa | Ví dụ (bán một máy in cũ) |
|---|---|---|
| **Giá bảo lưu (reservation price)** | Mức tệ nhất mà một bên còn chấp nhận; suy ra từ BATNA | Người bán: không dưới 42 triệu. Người mua: không quá 55 triệu |
| **Giá mục tiêu (target/aspiration)** | Mức mong đạt được, tham vọng nhưng bảo vệ được | Bán 53, mua 45 |
| **Lời đề nghị mở đầu (first offer)** | Con số đầu tiên được đưa ra, thường đóng vai mỏ neo | Bán mở 58 |
| **ZOPA** | Giao của hai vùng chấp nhận được | [42; 55] triệu |
| **Thặng dư (surplus)** | Phần lợi mỗi bên có so với giá bảo lưu của mình | Chốt 50: bán được 8, mua được 5 |

```
Người bán chấp nhận:                42 ├─────────────────────────────▶
Người mua chấp nhận:   ◀────────────────────────────────┤ 55
                                    42 ╞══════ ZOPA ════╡ 55
                                              ▲ chốt 50
                                    |← bán lãi 8 →|← mua lãi 5 →|
```

**ZOPA âm (không có ZOPA)**: nếu người bán cần tối thiểu 60 mà người mua tối đa 55 thì không có mức giá nào làm cả hai tốt hơn việc bỏ đi. Đây là kết quả hợp lệ, không phải thất bại của người đàm phán. Cách duy nhất là **đổi nội dung thỏa thuận** (thêm điều khoản, đổi phạm vi, chia đợt) hoặc rút lui.

### 1.3. Công thức

Gọi $P_s$ là giá bảo lưu người bán, $P_b$ là giá bảo lưu người mua, $P$ là giá chốt.

$$\text{ZOPA} = [P_s,\; P_b] \quad \text{tồn tại khi } P_b \ge P_s$$

$$\text{Tổng thặng dư } S = P_b - P_s$$

$$S_{bán} = P - P_s, \qquad S_{mua} = P_b - P, \qquad S_{bán} + S_{mua} = S$$

Với máy in: $S = 55 - 42 = 13$ triệu. Chốt ở 50 thì người bán lấy $8/13 \approx 61{,}5\%$.

**Tại sao đo bằng khoảng cách tới giá bảo lưu mà không phải tới giá mở đầu?** Giá mở đầu là lời nói, ai cũng có thể thổi lên. Giá bảo lưu gắn với phương án thay thế thật, nên "lãi bao nhiêu" chỉ có ý nghĩa khi so với phương án đó. "Ép được họ giảm từ 58 xuống 50" không chứng minh bạn lãi nếu giá thị trường vốn là 45.

### 1.4. Nguồn gốc

- **Walton và McKersie (1965)**, *A Behavioral Theory of Labor Negotiations*: phân biệt đàm phán phân phối (distributive, chia bánh) và tích hợp (integrative, làm to bánh), mô tả khoảng dàn xếp (settlement range) giữa hai điểm kháng cự.
- **Howard Raiffa (1982)**, *The Art and Science of Negotiation*: hệ thống hóa giá bảo lưu và vùng thỏa thuận (zone of agreement) theo ngôn ngữ phân tích quyết định.
- **Fisher và Ury** (*Getting to Yes*, 1981) đưa ra khái niệm BATNA; nhiều giáo trình MBA sau này ghép BATNA, giá bảo lưu và ZOPA thành một bộ công cụ.

### 1.5. Lý thuyết nền: chia thặng dư như thế nào?

| Mô hình | Ý chính | Bài học thực hành | Giới hạn |
|---|---|---|---|
| **Nash bargaining (1950)** | Nghiệm tối đa hóa tích thặng dư; hai bên ngang sức thì chia đôi $S$ | "Chia đôi phần lãi" có cơ sở lý thuyết, khác với "chia đôi khoảng cách giữa hai lời đề nghị" | Giả định thông tin đầy đủ, hợp tác |
| **Rubinstein (1982)** | Đề nghị luân phiên; ai kiên nhẫn hơn được phần lớn hơn | Áp lực thời gian (hết tiền, hết hạn) làm bạn mất phần | Người thật không tính toán hoàn hảo |
| **Myerson - Satterthwaite (1983)** | Khi mỗi bên giấu giá trị của mình, không cơ chế nào (trong điều kiện chuẩn) bảo đảm mọi thương vụ có lợi đều xảy ra | Đổ vỡ dù có ZOPA là chuyện bình thường; chia sẻ thông tin chọn lọc giúp giảm | Định lý về cơ chế, không phải lời khuyên cá nhân |
| **Trò chơi tối hậu thư (Güth và cộng sự, 1982)** | Người nhận thường từ chối đề nghị quá bất công dù mất tiền | Công bằng cảm nhận là một phần của "giá bảo lưu" | Thí nghiệm phòng lab, mức tiền nhỏ |

Công thức Nash tổng quát, với $\alpha$ là tỷ trọng quyền thương lượng của người bán ($0 \le \alpha \le 1$):

$$P^* = P_s + \alpha\,(P_b - P_s)$$

Với máy in: $\alpha = 0{,}3 \Rightarrow 45{,}9$; $\alpha = 0{,}5 \Rightarrow 48{,}5$; $\alpha = 0{,}7 \Rightarrow 51{,}1$ triệu.

Mô hình Rubinstein cho phần người bán (đề nghị trước) là $\dfrac{1-\delta_2}{1-\delta_1\delta_2}$, trong đó $\delta_1, \delta_2$ là hệ số kiên nhẫn (càng gần 1 càng ít sốt ruột) của bên bán và bên mua:

| $\delta$ bán | $\delta$ mua | Phần người bán | Giá trên ZOPA [42; 55] |
|---|---|---|---|
| 0,95 | 0,95 | 51,3% | 48,67 |
| 0,95 | 0,80 | 83,3% | 52,83 |
| 0,80 | 0,95 | 20,8% | 44,71 |

Đọc bảng: cùng một ZOPA, chỉ riêng việc ai gấp hơn đã làm giá lệch hơn 8 triệu. Vì vậy **đừng để lộ hạn chót không cần thiết**, và chuẩn bị sớm.

---

## II. Chi tiết từng thành phần

### 2.1. Xác định ZOPA khi không biết giá bảo lưu của đối phương

Trong thực tế bạn biết giá bảo lưu của mình, còn của họ chỉ **ước lượng**.

#### 2.1.1. Bốn nguồn ước lượng

1. **Phương án thay thế của họ**: họ còn mua/bán được ở đâu, giá nào, mất bao lâu chuyển (xem [`02-batna.md`](./02-batna.md)).
2. **Cấu trúc chi phí**: nguyên liệu, nhân công, khấu hao, giá thị trường công khai.
3. **Tín hiệu hành vi**: họ sốt ruột ở điều khoản nào, có hạn cuối kỳ kế toán không.
4. **Hỏi trực tiếp đúng cách**: "Để đề xuất phù hợp, anh/chị cho em biết ngân sách dự kiến và điều gì quan trọng nhất với bên mình?"

Ghi ước lượng thành **ba mức** (thấp, cơ sở, cao), không ghi một số.

#### 2.1.2. Khi bất định, giá tối ưu không nằm ở mép ZOPA

Giả định minh họa: chi phí bảo lưu của bạn là 205 (nghìn đồng/kg); bạn đoán giá bảo lưu người mua phân bố đều từ 220 đến 260. Nếu đề nghị giá $P$ theo kiểu "lấy hoặc bỏ", xác suất được nhận là $(260-P)/40$ và lợi nhuận kỳ vọng là:

$$E[\pi] = (P - 205)\times \frac{260 - P}{40}$$

| Giá đề nghị | Xác suất được nhận | Thặng dư kỳ vọng |
|---|---|---|
| 220 | 100% | 15,00 |
| 225 | 87,5% | 17,50 |
| **232,5** | 68,75% | **18,91** (tối ưu) |
| 240 | 50% | 17,50 |
| 250 | 25% | 11,25 |

**Tại sao?** Tăng giá làm mỗi vụ thành công lãi hơn nhưng ít vụ thành công hơn; điểm cân bằng nằm giữa. Mô hình này là một vòng duy nhất; đàm phán thật có nhiều vòng nên giá mở đầu có thể cao hơn, miễn còn chỗ để lùi và có lý lẽ.

#### 2.1.3. ZOPA khi cả hai phía đều bất định: mô phỏng Monte Carlo

**Tại sao cần?** Ước lượng bằng một con số tạo cảm giác chắc chắn giả. Khi mỗi giá bảo lưu là một khoảng (thấp, cơ sở, cao), ta có thể mô phỏng để trả lời hai câu: *xác suất có ZOPA là bao nhiêu*, và *nếu có thì rộng trung bình bao nhiêu*.

Giả định minh họa (nghìn đồng/kg): giá bảo lưu người bán theo phân phối tam giác (200; 215; 235), người mua (220; 232; 250), ghi theo thứ tự (thấp; cơ sở; cao).

```python
import random
random.seed(1); N = 200_000
ok, widths = 0, []
for _ in range(N):
    s = random.triangular(200, 235, 215)   # (thấp, cao, mode)
    b = random.triangular(220, 250, 232)
    if b >= s:
        ok += 1
        widths.append(b - s)
print(ok / N, sum(widths) / len(widths))
# ≈ 0,966 và ≈ 18,0
```

Kết quả: khoảng **96,6%** khả năng có ZOPA, độ rộng trung bình (khi có) khoảng **18 nghìn/kg**, gần với $232 - 215 = 17$ tính từ hai giá trị cơ sở. Khác biệt là giờ ta biết thêm rủi ro: khoảng 3,4% còn lại là kịch bản nên chuẩn bị sẵn phương án rút lui hoặc đổi điều khoản.

**Giới hạn**: mô hình giả định hai giá độc lập. Thực tế chúng thường cùng tăng (ví dụ giá hạt cà phê tăng đẩy cả hai), nên cần thêm kịch bản giá nguyên liệu.

### 2.2. Mỏ neo (Anchoring)

#### 2.2.1. Hiện tượng và bằng chứng

**Mỏ neo** là xu hướng ước lượng bị kéo về con số được thấy đầu tiên, kể cả khi con số đó không liên quan.

| Nghiên cứu | Phát hiện chính | Độ tin cậy |
|---|---|---|
| Tversky và Kahneman (1974) | Con số ngẫu nhiên từ vòng quay làm lệch ước lượng tỷ lệ | Kinh điển |
| Northcraft và Neale (1987) | Môi giới bất động sản chuyên nghiệp cũng bị giá niêm yết kéo lệch khi định giá | Chuyên gia không miễn nhiễm |
| Galinsky và Mussweiler (2001) | Trong đàm phán, bên đưa đề nghị đầu tiên thường đạt kết quả lợi hơn; đối phương giảm được ảnh hưởng nếu chủ động nghĩ về BATNA/mục tiêu của mình | Được trích dẫn rộng rãi, chủ yếu thí nghiệm lab |
| Many Labs (Klein và cộng sự, 2014) | Hiệu ứng mỏ neo tái lập mạnh ở nhiều phòng thí nghiệm | Bằng chứng tái lập tốt cho hiệu ứng mỏ neo nói chung (không riêng đàm phán) |
| Loschelder và cộng sự (2014; 2016) | Con số **lẻ, chính xác** (ví dụ 14.875) có thể neo mạnh hơn, nhưng **quá chính xác** có thể phản tác dụng trước người am hiểu | Chủ yếu cùng một nhóm tác giả; chưa thấy tái lập độc lập quy mô lớn trong phiên tra cứu này |
| Ames và Mason (2015) | Đề nghị dạng **khoảng** (ví dụ "230-240") trong một số điều kiện cho kết quả tốt và bớt bị coi là hung hăng | Kết quả thí nghiệm, phụ thuộc cách đặt khoảng |

#### 2.2.2. Nên mở trước hay chờ?

| Tình huống | Khuyến nghị | Lý do |
|---|---|---|
| Bạn biết rõ thị trường và ước được ZOPA | Mở trước | Neo gần mép có lợi cho bạn |
| Họ biết nhiều hơn bạn hẳn | Hỏi và tìm hiểu trước | Mở bừa dễ neo thấp hơn mức họ sẵn trả ("lời nguyền người thắng") |
| Đối phương đã mở con số cực đoan | Gọi tên, không trả giá quanh con số đó | Kéo cuộc nói chuyện về tiêu chuẩn khách quan |

#### 2.2.3. Mở đầu thế nào cho bảo vệ được?

Công thức thực dụng: **con số tham vọng nhất mà bạn còn nêu được lý do trung thực**. Mở quá cực đoan làm tăng nguy cơ đối phương bỏ bàn (Schweinsberg và cộng sự, 2012, nghiên cứu đề nghị mở đầu cực đoan) và làm hỏng quan hệ.

> **Lời thoại mẫu (bán)**: "Dựa trên giá ba nhà cung cấp cùng cấp chất lượng và chi phí bảo hành 12 tháng bên em chịu, mức em đề xuất là 240 nghìn/kg. Em sẵn lòng đi qua từng phần với anh."

> **Khi bị neo quá thấp**: "Mức 180 cách xa mặt bằng em đang thấy, nên nếu dùng nó làm điểm xuất phát thì mình khó tới được đâu. Mình thống nhất cách tính giá trước nhé: nguyên liệu, rang, giao hàng và công nợ."

**Chống mỏ neo cho chính mình**: viết sẵn giá bảo lưu và mục tiêu **trước** khi nghe số của họ; liệt kê lý do con số của họ sai; nếu cần, xin tạm nghỉ.

#### 2.2.4. Kịch bản xử lý mỏ neo ba bước

| Bước | Việc làm | Lời thoại mẫu |
|---|---|---|
| 1. Gọi tên | Nói thẳng rằng con số xa mặt bằng, không công kích người | "Con số này thấp hơn nhiều so với những gì em khảo sát được." |
| 2. Đặt câu hỏi | Yêu cầu cơ sở của con số | "Anh tính ra mức này dựa trên quy cách và điều khoản nào ạ?" |
| 3. Neo lại | Đưa số của mình kèm tiêu chuẩn | "Theo ba báo giá cùng loại và chi phí giao hàng, em đề xuất 240. Mình cùng so từng khoản nhé." |

Đừng trả giá ngay ở khoảng giữa con số của họ và con số của bạn: làm vậy coi mỏ neo của họ là hợp lệ. Nếu họ không chịu đổi cách tiếp cận, **tạm dừng** ("Em xin nghỉ 15 phút") để không trượt theo đà.

**Mỏ neo ngoài giá**: thời hạn ("phải ký hôm nay"), số lượng ("tối thiểu 1.000 đơn vị") hay mẫu hợp đồng soạn sẵn cũng neo suy nghĩ. Ai soạn bản nháp đầu tiên thường định khung cuộc bàn; SME nên tự soạn nháp khi có thể.

### 2.3. Nhượng bộ (Concession)

#### 2.3.1. Tại sao nhượng bộ có "ngữ pháp"?

Mỗi nhượng bộ vừa mất giá trị vừa **phát tín hiệu** về giá bảo lưu. Bước lùi đều và lớn gợi ý "còn lùi được nữa"; bước **nhỏ dần** gợi ý đang gần đáy.

| Kiểu nhượng bộ (người bán mở 240) | Chuỗi giá | Bước lùi | Đối phương đọc thành |
|---|---|---|---|
| Đều đặn | 240, 235, 230, 225 | 5, 5, 5 | "Cứ ép tiếp" |
| Một cú lớn | 240, 226 | 14 | "Giá đầu là giá ảo" |
| **Giảm dần** | 240, 233, 229, 227, 226 | 7, 4, 2, 1 | "Sắp chạm đáy" |

#### 2.3.2. Năm quy tắc

1. **Có đi có lại**: "Nếu anh nhận công nợ 30 ngày, em giảm được 2 nghìn." Dùng cấu trúc **nếu... thì...**, không cho không.
2. **Giảm dần bước lùi**, và chậm lại khi gần giá bảo lưu.
3. **Đổi thứ rẻ với mình, quý với họ** (xem 2.5).
4. **Gói đề xuất** thay vì chốt từng điều khoản rời.
5. **Không nói dối về đáy** ("em hết quyền rồi" khi không đúng). Nói rõ điều bạn có thể và không thể.

> **Lời thoại mẫu**: "Em không giảm thêm trên giá được, nhưng nếu anh chốt hợp đồng 12 tháng, em giao hằng tuần thay vì hai tuần một lần, không tính thêm phí. Cái nào hữu ích hơn cho anh?"

#### 2.3.3. Bẫy thường gặp

| Bẫy | Biểu hiện | Đối phó |
|---|---|---|
| **Chia đôi khoảng cách** | "Anh 200, em 240, mình gặp nhau ở 220" | Người đưa số cực đoan được lợi; quay về tiêu chuẩn |
| **Gặm thêm (nibble)** | Đã đồng ý, xin thêm "chút nữa thôi" | "Được, nếu mình điều chỉnh lại điều khoản X" |
| **Tự nhượng bộ** | Họ im lặng, bạn tự giảm | Đề nghị xong thì chờ |
| **Leo thang cam kết** | Đàm phán lâu nên chốt cho xong dù dưới bảo lưu | So với giá bảo lưu viết sẵn |

#### 2.3.4. Lập kế hoạch nhượng bộ trước khi gặp

Giả định minh họa: bạn bán, mở 240, mục tiêu 230, giá bảo lưu 218.

| Vòng | Giá | Còn cách giá bảo lưu | Điều kiện đổi lại |
|---|---|---|---|
| Mở | 240 | 22 | Giải thích cách tính |
| 1 | 233 | 15 | Họ cam kết sản lượng tối thiểu |
| 2 | 229 | 11 | Công nợ tối đa 30 ngày |
| 3 | 227 | 9 | Hợp đồng 12 tháng |
| 4 (chót) | 226 | 8 | Ký trong tuần, nếu hạn là thật |

Kế hoạch dừng ở 226, **còn cách bảo lưu 8**, để dành đệm cho biến động chi phí và những việc phát sinh. Nếu đối phương đòi thấp hơn 218, không cần tranh cãi: áp dụng phương án thay thế đã chuẩn bị.

**Tại sao viết ra?** Trong phòng họp, áp lực và cảm xúc khiến người ta lùi theo từng câu nói. Kế hoạch viết trước là "người thứ ba" giữ bạn tỉnh táo.

### 2.4. Phân chia thặng dư và công bằng

"Công bằng" có nhiều tiêu chuẩn: chia đôi thặng dư, tỷ lệ theo đóng góp/rủi ro, hoặc theo giá thị trường. Hãy đề xuất **tiêu chuẩn** trước khi cãi **con số** (xem nguyên tắc tiêu chuẩn khách quan ở [`01-principled-negotiation.md`](./01-principled-negotiation.md)). Với quan hệ lặp lại, lấy hết thặng dư thường là "thắng một lần, mất khách".

### 2.5. Đàm phán nhiều điều khoản (multi-issue)

#### 2.5.1. Tại sao một điều khoản là bánh cố định, nhiều điều khoản thì không?

Nếu chỉ bàn giá, mỗi đồng bên này được là bên kia mất. Khi có thêm kỳ hạn thanh toán, giao hàng, thời hạn hợp đồng, hai bên **định giá khác nhau** cho cùng một điều khoản. Nhường cho bên coi trọng hơn thì tổng giá trị tăng. Nguyên tắc này gọi là **logrolling** (đổi chác ưu tiên).

Người đàm phán thường mắc **thiên lệch "bánh cố định" (fixed-pie bias)**: mặc định lợi ích đối nghịch ở mọi điều khoản (Thompson và Hastie, 1990).

#### 2.5.2. Công thức

Với điều khoản $i$, gọi $\Delta B_i$ là giá trị tăng thêm cho người mua, $\Delta C_i$ là chi phí tăng thêm cho người bán (cùng quy ra tiền trên một đơn vị). Gói tốt nhất chọn các điều khoản làm lớn nhất:

$$ZOPA_{gói} = (P_b + \sum \Delta B_i) - (P_s + \sum \Delta C_i)$$

Một điều khoản nên đưa vào khi $\Delta B_i - \Delta C_i > 0$, bất kể ai "được" nó, vì có thể bù bằng giá.

#### 2.5.3. Đường hiệu quả Pareto

Một gói là **hiệu quả Pareto** khi không thể làm một bên tốt hơn mà không làm bên kia xấu đi. Thỏa thuận "gặp nhau ở giữa" trên mọi điều khoản thường nằm **bên trong** đường này, tức còn tiền để trên bàn.

```
Lợi người mua
   │ ●
   │     ●   ← đường Pareto (hiệu quả)
   │   ○      ●
   │      ○      ●        ○ = thỏa thuận còn lãng phí
   │                ●
   └────────────────────── Lợi người bán
```

#### 2.5.4. MESO - đưa nhiều gói tương đương cùng lúc

**MESO** (Multiple Equivalent Simultaneous Offers) là đưa 2-3 gói có giá trị ngang nhau đối với bạn; lựa chọn của họ cho biết họ ưu tiên gì mà không cần hỏi thẳng. Kỹ thuật này được giới giảng dạy đàm phán (Medvec, Galinsky) phổ biến. Điều kiện: các gói phải là đề xuất thật bạn sẵn sàng thực hiện.

#### 2.5.5. So sánh đề nghị có dòng tiền theo thời gian

Khi điều khoản rơi vào những tháng khác nhau (miễn phí, đặt cọc, tăng giá định kỳ), phải quy về **giá trị hiện tại** (xem [`giá trị thời gian của tiền`](../3-financial-management/01-time-value-of-money.md)). Giá tương đương mỗi tháng:

$$E = \dfrac{PV(\text{mọi khoản trả, gồm cọc được hoàn cuối kỳ})}{\sum_{m=0}^{35} (1+r)^{-m}}$$

Giả định minh họa: thuê mặt bằng 36 tháng, $r = 1\%$/tháng, đơn vị triệu đồng.

| Phương án | Tiền thuê năm 1 | Miễn phí | Tăng/năm | Cọc | Tổng tiền thuê | Giá tương đương/tháng |
|---|---|---|---|---|---|---|
| A (chủ nhà chào) | 45 | 0 | 10% | 6 tháng | 1.787,4 | **51,95** |
| B | 45 | 2 tháng | 7% | 3 tháng | 1.646,0 | 46,36 |
| C | 42 | 0 | 10% | 6 tháng | 1.668,2 | 48,49 |
| D | 43 | 1 tháng | 5% | 3 tháng | 1.583,7 | 44,87 |

**Đọc bảng**: phương án C giảm tiền thuê 3 triệu nghe rất "thắng", nhưng B (giữ nguyên 45) lại rẻ hơn C vì tháng miễn phí, cọc ít và tốc độ tăng chậm. Đàm phán mặt bằng nên bàn **giá tương đương**, không chỉ giá tháng đầu. Cọc được giả định hoàn đủ, không lãi; rủi ro mất cọc chưa được tính.

### 2.6. Khi ZOPA có vẻ không tồn tại

1. Kiểm tra lại giá bảo lưu: có đang tính theo **mong muốn** thay vì BATNA không?
2. Thêm điều khoản (kỳ hạn, số lượng, bảo hành, chia đợt).
3. **Hợp đồng có điều kiện** (contingent): hai bên tin khác nhau về tương lai thì gắn giá với kết quả (ví dụ thưởng theo doanh số). Cần đo được và khó thao túng.
4. Thu hẹp phạm vi, thử nghiệm nhỏ trước.
5. Rút lui lịch sự, để ngỏ cửa.

### 2.7. Khi có hơn hai bên

Với ba bên trở lên (ví dụ chủ nhà, người thuê cũ, người thuê mới; hoặc nhiều đồng sáng lập), ZOPA phải đúng cho **mọi bên cần đồng ý**, và còn xuất hiện **liên minh**: hai bên có thể thỏa thuận riêng và gạt bên còn lại. Thực hành:

1. Liệt kê ai có quyền phủ quyết và giá bảo lưu của từng người.
2. Kiểm tra mỗi liên minh con: có lợi hơn cho họ khi tách ra không? Nếu có, thỏa thuận chung dễ vỡ.
3. Tránh hứa hai bên điều trái ngược nhau; khi chốt, xác nhận chung một văn bản.

### 2.8. Phê bình và giới hạn của khung ZOPA

| Phê bình | Nội dung | Ứng phó |
|---|---|---|
| Giá bảo lưu không cố định | Nó đổi khi có tin mới, cảm xúc, thời hạn | Cập nhật sau mỗi vòng, ghi lý do |
| Khó quy đổi mọi thứ ra tiền | Uy tín, quan hệ, thể diện | Ghi riêng như ràng buộc, đừng bỏ qua |
| Giả định lý trí | Người thật từ chối đề nghị "bất công" dù có lợi (tối hậu thư) | Giải thích cách tính, cho đối phương cơ hội góp ý |
| Chỉ nhìn một thương vụ | Quan hệ lặp lại có giá trị dài hạn | Tính cả giá trị tái hợp tác |
| Văn hóa khác nhau | Trả giá, im lặng, chốt "ngầm" mang nghĩa khác | Xem [`05-cross-cultural-communication.md`](./05-cross-cultural-communication.md) |

### 2.9. Ranh giới đạo đức và pháp lý

- Không bịa báo giá, khách hàng cạnh tranh hay hạn chót. Không tiết lộ giá bảo lưu khác với **nói dối** về sự kiện.
- Bộ luật Dân sự 2015 (số 91/2015/QH13) có quy định về nghĩa vụ cung cấp thông tin khi giao kết hợp đồng (Điều 387) và giao dịch vô hiệu do bị lừa dối, đe dọa, cưỡng ép (Điều 127). **Cần đối chiếu văn bản hiện hành** và hỏi luật sư cho trường hợp cụ thể.
- **Phạt vi phạm** thường là điều khoản được đàm phán: Điều 301 Luật Thương mại 2005 giới hạn 8% giá trị phần nghĩa vụ bị vi phạm (trừ trường hợp luật quy định khác). Theo thông tin tra cứu, **Luật số 27/2026/QH16** (Quốc hội thông qua ngày 13/11/2026) bãi bỏ chương chứa Điều 301 kể từ **01/01/2028**; hợp đồng hợp pháp ký trước đó, về nguyên tắc, vẫn theo luật tại thời điểm ký nếu các bên không thỏa thuận khác ([LuatVietnam](https://luatvietnam.vn/legal-updates/8-cap-on-commercial-contract-penalties-to-end-january-1-2028-892-117101-article.html)). Nguồn là trang thứ cấp, **cần đối chiếu văn bản gốc**.

---

## III. Case Studies thực tế

> **Quy ước**: "dữ liệu công khai" đã tra từ nguồn nêu kèm; "giả định minh họa" là số tự đặt để luyện phân tích; "diễn giải" là cách áp khung của bài, không phải lời hay động cơ của các bên.

### 3.1. Case thành công: Microsoft mua LinkedIn (2016) - mỏ neo, nhượng bộ giảm dần và cạnh tranh giữa các bên mua

#### Bối cảnh

Đầu năm 2016, hội đồng quản trị LinkedIn xem xét đề xuất mua lại. Ngoài Microsoft còn một bên mua khác, hồ sơ gọi là "Party A" (báo chí thường cho là Salesforce; hồ sơ không nêu tên). Giá được tường thuật trong mục "Background of the Merger" của bản công bố thông tin gửi cổ đông nộp SEC.

#### Dữ liệu công khai

Nguồn: [LinkedIn DEFM14A, 7/2016, SEC](https://www.sec.gov/Archives/edgar/data/1271024/000104746916014430/a2229104zdefm14a.htm). Đơn vị USD/cổ phiếu.

| Ngày 2016 | Microsoft | Party A | LinkedIn |
|---|---|---|---|
| 25/04 | | 160-165 (tiền + cổ phiếu) | |
| 04/05 | 160 (tiền mặt) | | |
| 06/05 | | | Sẵn sàng đàm phán độc quyền ở 200 |
| 09/05 | | 171 | |
| 11/05 | 172 | | |
| 13/05 | 182 ("tốt nhất và cuối cùng") | 182 ("tốt nhất và cuối cùng") | Chọn Microsoft, ký độc quyền ngày 14/05 |
| 20/05 và 05/06 | | Nâng lên khoảng 188 rồi 200 (danh nghĩa) | Không trả lời vì đang độc quyền |
| 06-08/06 | | | Nói mức 182 không còn phù hợp, khuyến khích đề nghị 200 |
| 10/06 | 190 | | Ủy quyền nêu mức 196 |
| 11/06 | **196** (tiền mặt), ký hợp đồng | | Chấp thuận |

Giá 196 USD cao hơn khoảng **49,5%** so với giá đóng cửa ngày 10/06/2016.

#### Phân tích từng bước (diễn giải)

**Bước 1 - Mỏ neo của bên bán.** Con số 200 được nêu sớm (06/05), khi các đề nghị mới quanh 160-171. Không bên mua nào nhận mức này, nhưng từ đó mọi cuộc bàn đều so với 200.

**Bước 2 - Chuỗi nhượng bộ của Microsoft.** 160 → 172 → 182 → 190 → 196, các bước tăng **12, 10, 8, 6**. Đây đúng là mẫu "bước nhỏ dần" ở 2.3.1. Tổng tăng 36 USD, tương đương **22,5%** so với đề nghị đầu.

**Bước 3 - "Cuối cùng" chưa chắc cuối cùng.** Mức 182 được gọi là tốt nhất và cuối cùng, nhưng giá ký là 196, cao hơn **14 USD (7,7%)**. Khi đối phương nói "giá chót", hãy xem đó là tín hiệu cần kiểm tra bằng sự thật, không phải định luật.

**Bước 4 - ZOPA suy ra được gì?** Ta chỉ biết chắc: giá bảo lưu của Microsoft **ít nhất** 196 và mức LinkedIn chấp nhận **không cao hơn** 196. Hai giá bảo lưu thật không công khai, nên không thể tính tổng thặng dư. Người phân tích không nên bịa nó.

**Bước 5 - Nguồn quyền lực.** Trước ngày 13/05, hai bên mua cạnh tranh làm phương án thay thế của bên bán mạnh lên. Sau khi ký độc quyền, LinkedIn vẫn nâng được giá. Hồ sơ cho thấy trong thời gian đó có các đề xuất danh nghĩa cao hơn từ Party A; hồ sơ không cho phép ta kết luận chính xác yếu tố nào khiến Microsoft tăng giá.

#### Diễn giải kinh doanh

Đây là "thành công" theo nghĩa hai bên đạt thỏa thuận và bên bán thu thêm đáng kể so với đề nghị đầu. Nó **không** chứng minh thương vụ tạo giá trị cho cổ đông Microsoft; đó là câu hỏi khác.

#### Bài học và hành động

1. Có từ hai phương án thật làm ZOPA "kéo" về phía bạn mạnh hơn mọi lời nói.
2. Nêu mức mong muốn sớm, rồi để đối phương tự leo bằng các bước có lý do.
3. SME: trước khi nhận độc quyền (chỉ mua/bán cho một đối tác), định giá sự độc quyền và đặt **ngày hết hạn**.

### 3.2. Case thất bại: Microsoft đề nghị mua Yahoo (2008) - khoảng cách giá không khép được

#### Bối cảnh

Ngày 01/02/2008 Microsoft công bố đề nghị mua Yahoo giá **31 USD/cổ phiếu** (khoảng 44,6 tỷ USD theo báo chí), phần bù khoảng 62%. Đàm phán kéo dài đến đầu tháng 5.

#### Dữ liệu công khai

| Mốc | Thông tin | Nguồn |
|---|---|---|
| 01/02/2008 | Đề nghị 31 USD | [ITPro timeline](https://www.itpro.com/194529/timeline-how-microsoft-and-yahoo-nearly-got-together) |
| 03/05/2008 | Microsoft rút đề nghị; đã nâng lên 33 USD (thêm khoảng 5 tỷ USD); Yahoo yêu cầu thêm ít nhất khoảng 5 tỷ USD, tức thêm ít nhất 4 USD/cổ phiếu | [Thông cáo Microsoft](https://news.microsoft.com/source/2008/05/03/microsoft-withdraws-proposal-to-acquire-yahoo/) |
| 03/05/2008 | Mức thấp nhất Yahoo nói có thể nhận là 37 USD | [TechCrunch](https://techcrunch.com/2008/05/03/breaking-microsoft-walks/) |
| 06/2017 | Verizon hoàn tất mua **mảng vận hành** của Yahoo khoảng 4,48 tỷ USD (đã giảm 350 triệu sau sự cố rò rỉ dữ liệu) | [RCPmag](https://rcpmag.com/articles/2017/06/14/verizon-yahoo-deal-official.aspx) |

#### Phân tích từng bước (diễn giải)

**Bước 1 - Dựng vùng theo lời công bố.** Microsoft tối đa (đã đưa ra) 33; Yahoo tối thiểu (tuyên bố) 37. Khoảng hở: $37 - 33 = 4$ USD, tức **12,1%** so với 33.

**Bước 2 - ZOPA âm hay chỉ là âm "trên lời nói"?** Nếu hai con số đúng là giá bảo lưu thì không có ZOPA. Nhưng chúng là vị trí công bố; ta không biết giá bảo lưu thật. Đây là khác biệt giữa **lập trường** và **giá bảo lưu**.

**Bước 3 - Có lối thoát nhiều điều khoản không?** Về lý thuyết: trả một phần bằng cổ phiếu, giá có điều kiện theo kết quả, hoặc chỉ liên minh mảng tìm kiếm. Trên thực tế, Microsoft và Yahoo ký thỏa thuận hợp tác tìm kiếm năm 2009. Ta không biết các phương án trên đã được bàn đến đâu năm 2008.

**Bước 4 - Đừng phán xét bằng kết quả.** Con số 4,48 tỷ **không so trực tiếp** được với 44,6 tỷ: Verizon chỉ mua mảng vận hành, không gồm các khoản đầu tư lớn (như cổ phần Alibaba) còn lại ở công ty cũ. Vì vậy không được kết luận "Yahoo mất 40 tỷ". Điều có thể nói: ban lãnh đạo đã từ chối một đề nghị có phần bù lớn để đổi lấy kế hoạch độc lập mang nhiều rủi ro.

#### Bài học và hành động

1. Giá bảo lưu phải dựa trên BATNA đã kiểm chứng (kế hoạch độc lập có số liệu), không dựa trên giá cổ phiếu đỉnh trong quá khứ hay tự trọng.
2. Khi hở vài phần trăm đến chục phần trăm, thử **hợp đồng có điều kiện** hoặc đổi cấu trúc trước khi bỏ bàn.
3. Công bố mức sàn công khai làm khó lùi; giữ linh hoạt khi còn thông tin mới.

### 3.3. Case Việt Nam công khai: giá điện cho dự án năng lượng tái tạo chuyển tiếp - ZOPA có trần do chính sách

#### Bối cảnh

Nhiều dự án điện gió, điện mặt trời hoàn thành sau hạn hưởng giá ưu đãi (FIT) phải **thương lượng giá mua điện** với EVN trong khung giá trần. Đây là ví dụ rõ về ZOPA bị **giới hạn bởi quy định**.

#### Dữ liệu công khai

- [Quyết định 21/QĐ-BCT ngày 07/01/2023](https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Quyet-dinh-21-QD-BCT-2023-khung-gia-phat-dien-nha-may-dien-mat-troi-dien-gio-chuyen-tiep-549601.aspx): giá trần (chưa VAT, đồng/kWh): mặt trời mặt đất 1.184,90; mặt trời nổi 1.508,27; gió trên bờ 1.587,12; gió trên biển 1.815,95. Cần đối chiếu văn bản hiện hành.
- Có khoảng 85 nhà máy hoặc phần nhà máy thuộc diện chuyển tiếp; một cơ chế tạm cho phép thanh toán bằng 50% giá trần trong khi chờ giá chính thức, sau đó quyết toán lại.
- Theo [Dân trí ngày 29/09/2026](https://dantri.com.vn/kinh-doanh/46-du-an-dien-tai-tao-chuyen-tiep-van-chua-chot-duoc-gia-dien-20260929083924571.htm): 39 dự án (2.283 MW) đã thống nhất giá và ký hợp đồng; 46 dự án chưa có giá chính thức, gồm 7 đang hưởng giá tạm, 7 đề nghị dừng đàm phán, 32 chưa nộp hồ sơ. Một số chủ đầu tư cho rằng khung giá 2023 không còn phản ánh chi phí sau khi phải điều chỉnh thủ tục, thiết kế.

#### Phân tích từng bước (khung ZOPA, số dự án là giả định minh họa)

**Bước 1 - Hai giá bảo lưu.** Bên mua không thể trả cao hơn trần: với gió trên bờ, mép trên tối đa là 1.587,12. Bên bán có mức tối thiểu để trả nợ và đạt lợi suất tối thiểu, khác nhau theo dự án.

**Bước 2 - Giả định minh họa**: một nhà máy gió 50 MW, phát 3.000 giờ/năm, tức 150 triệu kWh. Chủ đầu tư cần tối thiểu 1.350 đồng/kWh.

$$ZOPA = [1.350;\; 1.587{,}12] \Rightarrow \text{rộng } 237{,}12 \text{ đồng/kWh} \approx 35{,}6 \text{ tỷ đồng/năm}$$

**Bước 3 - Giá tạm.** 50% trần = 793,56 đồng/kWh, khoảng 119,0 tỷ đồng/năm so với 238,1 tỷ nếu hưởng đủ trần. Giá tạm chỉ bằng khoảng **58,8%** mức tối thiểu 1.350, nên chủ đầu tư chịu áp lực dòng tiền; theo Rubinstein, bên sốt ruột hơn mất thế.

**Bước 4 - Khi nào ZOPA rỗng?** Nếu chi phí tối thiểu của dự án là 1.650 đồng/kWh (lớn hơn trần), không giá nào hợp lệ làm cả hai tốt hơn; lựa chọn còn lại là kiến nghị chính sách, tái cấu trúc nợ hoặc chờ, đúng như một phần dự án chưa nộp hồ sơ. Ta **không** biết lý do cụ thể của từng dự án.

#### Bài học và hành động

1. Xem **quy định** như một bức tường của ZOPA: kiểm tra trước khi đàm phán.
2. Mỗi tháng chờ có chi phí; tính "giá trị của việc chờ" trước khi từ chối.
3. Điều khoản tạm thời cần ghi rõ cơ chế **quyết toán lại** và thời hạn.

### 3.4. Case SME Việt Nam: xưởng rang "Hạt Đỏ" và chuỗi quán "Nhà Sân" (giả định minh họa)

#### Bối cảnh

*Toàn bộ tên và số liệu dưới đây là giả định minh họa.* Xưởng rang **Hạt Đỏ** (Đà Lạt) chào cà phê cho chuỗi **Nhà Sân** (6 quán, TP.HCM), sản lượng khoảng 400 kg/tháng, tức **4.800 kg/năm**. Đơn vị giá: nghìn đồng/kg.

- Hạt Đỏ: giá bảo lưu **205** (chi phí biến đổi cộng lãi tối thiểu so với bán cho khách khác).
- Nhà Sân: giá bảo lưu **240** (nhà cung cấp thay thế cùng chất lượng).
- Điều kiện gốc: trả tiền ngay, giao 2 tuần/lần, hợp đồng 6 tháng, không nhãn riêng.

#### Bước 1 - ZOPA chỉ trên giá

$$ZOPA = [205;\; 240],\quad S = 35 \text{ nghìn/kg} \times 4.800 = 168 \text{ triệu đồng/năm}$$

Chia đôi theo Nash: $P = 222{,}5$, mỗi bên được 17,5 nghìn/kg, tức **84 triệu/năm**.

#### Bước 2 - Hỏi về ưu tiên

Hai bên nói chuyện cởi mở: Nhà Sân đang mở quán mới nên **thiếu tiền mặt** (tự ước chi phí vốn 2,5%/tháng); Hạt Đỏ vay được 1%/tháng. Nhà Sân không có kho lạnh nên thích giao hằng tuần. Hạt Đỏ muốn biết trước sản lượng để mua hạt đúng vụ.

#### Bước 3 - Lượng hóa từng điều khoản (nghìn đồng/kg, giá tham chiếu 222)

| Điều khoản | Giá trị cho Nhà Sân ($\Delta B$) | Chi phí cho Hạt Đỏ ($\Delta C$) | Ròng |
|---|---|---|---|
| Công nợ 30 ngày | $222 \times 2{,}5\% = 5{,}55$ | $222 \times 1\% = 2{,}22$ | +3,33 |
| Công nợ 45 ngày | 8,325 | 3,33 | **+4,995** |
| Giao hằng tuần | +7 | +4 | **+3** |
| Hợp đồng 12 tháng | -2 (bị ràng buộc) | -6 (dễ lên kế hoạch) | **+4** |
| Nhãn riêng | +2 | +3 | -1 |

**Tại sao công nợ tạo giá trị?** Một đồng tiền chậm trả có giá với Nhà Sân (2,5%/tháng) cao hơn chi phí với Hạt Đỏ (1%/tháng). Nên để bên có vốn rẻ hơn "cho vay" rồi bù qua giá. Lưu ý: chỉ đúng nếu Hạt Đỏ thật sự vay được rẻ và **đánh giá được rủi ro không thu được tiền**; bảng trên chưa trừ rủi ro nợ xấu.

#### Bước 4 - Tìm gói tối ưu

Có $3 \times 2 \times 2 \times 2 = 24$ tổ hợp (chạy bằng Python). Ba gói tiêu biểu:

| Gói | $P_b$ gói | $P_s$ gói | ZOPA gói | Tổng thặng dư/năm |
|---|---|---|---|---|
| Gốc (trả ngay, 2 tuần, 6 tháng) | 240 | 205 | 35,0 | 168,0 triệu |
| "Nhân nhượng cho có" (30 ngày, 2 tuần, 6 tháng, nhãn riêng) | 247,55 | 210,22 | 37,33 | 179,2 triệu |
| **Tối ưu (45 ngày, hằng tuần, 12 tháng, không nhãn)** | 253,325 | 206,33 | **46,995** | **225,6 triệu** |

Gói tối ưu làm bánh lớn hơn gói gốc **57,6 triệu đồng/năm** (từ 168,0 lên 225,6).

#### Bước 5 - Chốt giá

Chia đều theo Nash: $P = (206{,}33 + 253{,}325)/2 \approx 229{,}8$. Hai bên làm tròn **230**:

- Hạt Đỏ: $230 - 206{,}33 = 23{,}67$ nghìn/kg, khoảng **113,6 triệu/năm**.
- Nhà Sân: $253{,}325 - 230 = 23{,}33$ nghìn/kg, khoảng **112,0 triệu/năm**.

Cả hai cùng hơn mức 84 triệu của thương lượng chỉ-giá, dù giá niêm yết **cao hơn** (230 so với 222,5).

#### Bước 6 - Lời thoại mẫu

> **Hạt Đỏ**: "Em có ba gói, với em giá trị như nhau. A: 228,7, trả ngay, giao 2 tuần, hợp đồng 6 tháng. B: 234,9, công nợ 30 ngày, giao hằng tuần, hợp đồng 6 tháng. C: 230, công nợ 45 ngày, giao hằng tuần, hợp đồng 12 tháng. Gói nào gần nhu cầu của anh nhất, hoặc điểm nào anh muốn đổi?"
>
> **Nhà Sân**: "Bên anh cần công nợ. Nhưng 12 tháng hơi dài, có điều khoản xem lại sau 6 tháng không?"
>
> **Hạt Đỏ**: "Được. Xem lại giá ở tháng 6 theo chỉ số giá cà phê nhân hai bên thống nhất từ đầu; đổi lại anh giữ sản lượng tối thiểu 350 kg/tháng."

Kiểm tra MESO: cả ba gói cho Hạt Đỏ cùng thặng dư khoảng 23,7 nghìn/kg (giá gói trừ $P_s$ của gói: 205; 211,22; 206,33). Với Nhà Sân, thặng dư lần lượt khoảng 11,3; 17,65; 23,3 nghìn/kg, nên họ tự nghiêng về C và qua đó cho thấy công nợ cùng sản lượng dài hạn phù hợp với họ.

#### Bài học và hành động

1. Đừng mở cuộc đàm phán chỉ bằng giá: liệt kê 4-5 điều khoản và hỏi điều gì quan trọng.
2. Quy mọi thứ về cùng đơn vị (đồng/kg) để so sánh được.
3. Ghi rủi ro của điều khoản có lợi (công nợ dài): hạn mức, cọc, phạt chậm trả, quyền tạm dừng giao.
4. Điều chỉnh giá định kỳ giảm rủi ro cho hợp đồng dài khi giá nguyên liệu biến động.

---

## IV. Ứng dụng cho SME

### 4.1. Quy trình 6 bước (làm trong 60 phút trước khi gặp)

| Bước | Câu hỏi | Kết quả |
|---|---|---|
| 1 | Nếu không chốt, mình làm gì? | BATNA và giá bảo lưu (viết ra) |
| 2 | Họ sẽ làm gì nếu không chốt? | Ước lượng giá bảo lưu họ: thấp/cơ sở/cao |
| 3 | ZOPA ước tính? | Khoảng, kèm độ tin cậy |
| 4 | Ngoài giá còn điều khoản nào? | Bảng $\Delta B$, $\Delta C$ |
| 5 | Mở ở đâu, lùi ra sao? | Giá mở, chuỗi nhượng bộ giảm dần, điều đổi lại |
| 6 | Khi nào dừng? | Ngưỡng rút lui và cách rút lui lịch sự |

### 4.2. Tình huống thường gặp của chủ SME

| Tình huống | ZOPA thường bị chi phối bởi | Điều khoản nên mang vào |
|---|---|---|
| Mua hàng nhập | Giá thị trường, tỷ giá, MOQ | Số lượng, chia đợt giao, bảo hành đổi trả |
| Thuê mặt bằng | Giá quanh khu vực, mức trống | Miễn phí thi công, tăng giá định kỳ, chuyển nhượng |
| Bán B2B cho khách lớn | Công nợ dài, ép giá | Chiết khấu thanh toán sớm, cam kết sản lượng |
| Lương và đãi ngộ | Mặt bằng lương, năng lực | Thử việc, thưởng theo kết quả, linh hoạt giờ (xem [quan hệ lao động](../7-human-resource-management/05-labor-relations.md)) |
| Gọi vốn | Định giá, quyền kiểm soát | Cổ phần, điều kiện bảo vệ, lộ trình giải ngân |

### 4.3. Kịch bản đầy đủ: chủ quán thương lượng thuê mặt bằng (giả định minh họa)

**Chuẩn bị**: giá bảo lưu (giá tương đương) của chủ quán là 48 triệu/tháng; phương án thay thế là một mặt bằng khác khoảng 47 triệu nhưng kém vị trí hơn. Chủ nhà chào phương án A (tương đương 51,95).

> **Chủ nhà**: "45 triệu, tăng 10% mỗi năm, cọc 6 tháng. Mặt bằng này nhiều người hỏi."
>
> **Chủ quán**: "Em hiểu vị trí có giá trị. Điều em lo là vốn những tháng đầu khi đang sửa chữa. Anh quan tâm nhất điều gì: giá cao, hợp đồng dài, hay người thuê trả đúng hạn?"
>
> **Chủ nhà**: "Anh sợ nhất người thuê bỏ giữa chừng, anh phải để trống mấy tháng."
>
> **Chủ quán**: "Vậy em đề xuất hợp đồng 36 tháng, báo trước 3 tháng khi chấm dứt. Đổi lại, anh cho em 2 tháng miễn phí sửa chữa, cọc 3 tháng và tăng 7%/năm."
>
> **Chủ nhà**: "Cọc 3 tháng ít quá."
>
> **Chủ quán**: "Nếu cọc 4 tháng thì anh giữ mức tăng 7% và 2 tháng miễn phí được không?"

**Phân tích**: chủ quán tìm ra lợi ích của chủ nhà (tránh trống) và đưa thứ rẻ với mình (cam kết dài) để đổi thứ quý (miễn phí, tăng chậm). Trước khi ký, tính lại giá tương đương của gói cuối và so với 48; kiểm tra quyền cho thuê của chủ nhà và công chứng/đăng ký theo quy định hiện hành (cần đối chiếu văn bản; nên hỏi luật sư).

### 4.4. Sai lầm phổ biến

1. Lấy **giá mục tiêu** làm giá bảo lưu nên từ chối thương vụ tốt.
2. Tự thuyết phục rằng "chắc họ không trả nổi đâu" rồi tự hạ giá trước.
3. Nói giá bảo lưu quá sớm.
4. Chốt từng điều khoản một, mất cơ hội đổi chác.
5. Không ghi biên bản: mỗi bên nhớ một kiểu.
6. Quên rằng người ngồi bàn có thể **không có quyền quyết**: hỏi quy trình phê duyệt.

---

## V. Tools & Templates

### 5.1. Phiếu chuẩn bị ZOPA (sao chép vào Google Sheets)

| Mục | Mình | Đối phương (ước lượng) |
|---|---|---|
| BATNA | | |
| Giá bảo lưu | | thấp ... / cơ sở ... / cao ... |
| Mục tiêu | | |
| Giá mở và lý do | | |
| Điều khoản rẻ với mình, quý với họ | | |
| Điều khoản quý với mình | | |
| Hạn chót | | |
| Người phê duyệt | | |

### 5.2. Công thức bảng tính

Giả sử `B2` là $P_s$, `B3` là $P_b$, `B4` là giá chốt `P`, `B5` là số lượng.

```
Độ rộng ZOPA    =MAX(0, B3-B2)
Có ZOPA?        =IF(B3>=B2, "Có", "Không - đổi nội dung thỏa thuận")
Thặng dư bán    =(B4-B2)*B5
Thặng dư mua    =(B3-B4)*B5
Giá chia đều    =(B2+B3)/2
```

Bảng nhiều điều khoản: mỗi dòng một điều khoản, cột `ΔB`, `ΔC`, `Ròng = ΔB - ΔC`, cột chọn (0/1); tổng gói = `SUMPRODUCT(chọn, ròng)`. Với điều khoản có nhiều mức (30/45 ngày), chỉ được chọn một mức.

### 5.3. Mã Python (đã chạy) - duyệt mọi tổ hợp gói

```python
from itertools import product
Ps, Pb, q = 205, 240, 4800          # nghìn đồng/kg, kg/năm (giả định minh họa)
term  = {0:(0,0), 30:(5.55,2.22), 45:(8.325,3.33)}   # (giá trị mua, chi phí bán)
deliv = {'2 tuần':(0,0), 'hằng tuần':(7,4)}
dur   = {'6 tháng':(0,0), '12 tháng':(-2,-6)}
label = {'không':(0,0), 'nhãn riêng':(2,3)}
res = []
for (t,a),(d,b),(u,c),(l,e) in product(term.items(), deliv.items(), dur.items(), label.items()):
    B = Pb + a[0] + b[0] + c[0] + e[0]
    S = Ps + a[1] + b[1] + c[1] + e[1]
    res.append((B - S, B, S, t, d, u, l))
best = max(res)
print(best, (best[1]+best[2])/2, best[0]*q/1000)   # ZOPA 46,995; giá ~229,8; 225,6 triệu
```

### 5.4. Mã Python (đã chạy) - giá thuê tương đương

```python
def rent(base, free, esc, dep_m, r=0.01, n=36):
    pays = [0 if m < free else base * (1 + esc) ** (m // 12) for m in range(n)]
    pv = sum(p / (1 + r) ** m for m, p in enumerate(pays))
    dep = dep_m * base
    pv += dep - dep / (1 + r) ** n          # cọc đóng đầu kỳ, hoàn cuối kỳ
    annuity = sum(1 / (1 + r) ** m for m in range(n))
    return round(sum(pays), 1), round(pv / annuity, 2)

for name, args in [("A", (45, 0, .10, 6)), ("B", (45, 2, .07, 3))]:
    print(name, rent(*args))
# A (1787.4, 51.95)
# B (1646.0, 46.36)
```

### 5.5. Sổ ghi nhượng bộ (mẫu một trang)

| Thời điểm | Ai nhượng | Điều khoản | Từ → đến | Đổi lại | Giá trị quy tiền |
|---|---|---|---|---|---|
| | | | | | |

Sau cuộc gặp, cộng cột giá trị của mỗi bên. Nếu chỉ một bên liên tục nhượng, hãy dừng và đặt câu hỏi.

### 5.6. Công cụ

| Công cụ | Dùng để | Chi phí |
|---|---|---|
| Google Sheets / Excel | Phiếu ZOPA, chấm điểm gói | Sheets miễn phí cho cá nhân; Excel theo gói Microsoft 365 (kiểm tra giá hiện hành) |
| Python (`itertools`) | Duyệt tổ hợp khi nhiều điều khoản | Miễn phí |
| Sổ ghi nhượng bộ (một trang) | Theo dõi mỗi bước lùi và điều đổi lại | Miễn phí |
| Vai đóng thử với đồng nghiệp | Luyện phản ứng trước mỏ neo | Thời gian |

---

## VI. Bài tập thực hành

### Bài 1 - Tính ZOPA và thặng dư
Người bán không bán dưới 780 triệu; người mua không trả quá 900 triệu. Chốt ở 850. Tính ZOPA, thặng dư mỗi bên, tỷ lệ người bán.

### Bài 2 - Quyền thương lượng
Cùng số liệu bài 1, người bán có $\alpha = 0{,}5$. Giá Nash là bao nhiêu? Nếu người bán mở ở 1.100, việc đó thay đổi ZOPA không?

### Bài 3 - Công nợ
Một nhà bán lẻ trả chậm 1 tháng cho lô hàng 500 triệu. Chi phí vốn người mua 2%/tháng, người bán 1%/tháng. Kỳ hạn này tạo thêm bao nhiêu giá trị chung?

### Bài 4 - Đề nghị khi bất định
Chi phí của bạn 60; giá bảo lưu của khách phân bố đều từ 70 đến 100. Đề nghị giá nào tối đa lợi nhuận kỳ vọng (một lần)?

### Bài 5 - Tình huống
Khách nói: "Nhà cung cấp khác chào rẻ hơn 15%, em giảm được không?" Bạn chưa thấy báo giá đó. Viết câu trả lời.

### Bài 6 - Gói nhiều điều khoản
Giá bảo lưu bán 100, mua 120. Điều khoản giao nhanh: giá trị người mua +8, chi phí người bán +3. Bảo hành thêm: +4 và +6. Gói nên gồm gì? ZOPA gói là bao nhiêu và giá chia đều?

### Bài 7 - Đóng vai (20 phút, làm theo cặp)
Một người bán thiết bị bếp, một người mua mở quán. Mỗi người tự viết kín giá bảo lưu và ba điều khoản quan trọng (kèm giá trị). Sau đó thương lượng 10 phút, mở bài và so sánh: có ZOPA không, chốt ở đâu, có điều khoản nào bị bỏ sót không.

### Đáp án

**Bài 1**: ZOPA = [780; 900], rộng 120 triệu. Người bán $850-780=70$, người mua $900-850=50$; người bán lấy $70/120 \approx 58{,}3\%$.

**Bài 2**: $780 + 0{,}5 \times 120 = 840$ triệu. Giá mở không đổi ZOPA (ZOPA do giá bảo lưu), chỉ có thể làm lệch điểm chốt trong ZOPA hoặc làm họ bỏ bàn.

**Bài 3**: $500 \times (2\% - 1\%) = 5$ triệu (chưa tính rủi ro không thu được tiền).

**Bài 4**: $E = (P-60)(100-P)/30$. Đạt cực đại tại $P = 80$ (nằm trong khoảng 70-100), lợi kỳ vọng $20 \times 20/30 \approx 13{,}33$.

**Bài 5** (gợi ý): "Em muốn so đúng cùng điều kiện. Anh cho em biết báo giá đó gồm bảo hành, giao hàng, công nợ thế nào ạ? Nếu cùng quy cách, em xem lại được phần nào thì em nói rõ; phần không giảm được em cũng nói thẳng." Không chấp nhận hay phủ nhận vội; kiểm chứng và so theo gói.

**Bài 6**: chỉ thêm giao nhanh (ròng $8-3=+5$); bảo hành thêm ròng $4-6=-2$ nên bỏ. $P_b' = 128$, $P_s' = 103$, ZOPA gói 25 (so với 20 nếu chỉ bàn giá). Giá chia đều $115{,}5$.

**Bài 7**: không có đáp án cố định. Tiêu chí tự chấm: (1) chốt không vượt giá bảo lưu; (2) có hỏi về ưu tiên; (3) có ít nhất một cặp "nếu... thì..."; (4) tổng thặng dư so với tối đa tính được sau khi mở bài.

---

## PHỤ LỤC: CHECKLIST ZOPA TỔNG HỢP

**Trước khi gặp**
□ Đã viết BATNA và giá bảo lưu của mình (dựa trên phương án thật, không phải mong muốn)
□ Đã ước lượng giá bảo lưu của họ theo ba mức
□ Đã kiểm tra trần/sàn pháp lý và quy định liên quan (cần đối chiếu văn bản hiện hành)
□ Đã liệt kê ít nhất 4 điều khoản ngoài giá và quy đổi $\Delta B$, $\Delta C$
□ Đã chuẩn bị giá mở kèm lý do trung thực và chuỗi nhượng bộ giảm dần

**Trong khi đàm phán**
□ Không để mỏ neo của họ làm điểm xuất phát
□ Mỗi nhượng bộ đều đổi lại một thứ (nếu... thì...)
□ Đưa gói/MESO, không chốt lẻ từng điều khoản
□ So mọi đề nghị với giá bảo lưu đã viết sẵn
□ Không bịa báo giá, hạn chót, hay quyền hạn

**Sau khi chốt**
□ Ghi biên bản, gửi xác nhận bằng văn bản
□ Ghi điều kiện xem lại giá, phạt vi phạm, quyền chấm dứt
□ Ghi bài học: ước lượng giá bảo lưu của họ đúng hay sai bao nhiêu

### Bảng công thức tổng hợp

| Nội dung | Công thức | Biến |
|---|---|---|
| ZOPA | $[P_s, P_b]$ khi $P_b \ge P_s$ | $P_s$, $P_b$: giá bảo lưu bán, mua |
| Thặng dư | $S = P_b - P_s$; $S_{bán}=P-P_s$; $S_{mua}=P_b-P$ | $P$: giá chốt |
| Nash tổng quát | $P^* = P_s + \alpha(P_b-P_s)$ | $\alpha$: quyền thương lượng người bán |
| Rubinstein | $\dfrac{1-\delta_2}{1-\delta_1\delta_2}$ | $\delta$: hệ số kiên nhẫn |
| Giá tối ưu khi bất định (đều $[L,H]$) | $\max (P-c)\dfrac{H-P}{H-L}$, $P^*=\max\left(L, \dfrac{H+c}{2}\right)$ | $c$: chi phí bảo lưu; giả định $c < H$ |
| Gói nhiều điều khoản | $(P_b+\sum\Delta B)-(P_s+\sum\Delta C)$ | Chọn điều khoản có $\Delta B-\Delta C>0$ |

---

*Tài liệu tham khảo: Walton & McKersie (1965), A Behavioral Theory of Labor Negotiations; Nash (1950), The Bargaining Problem; Tversky & Kahneman (1974); Fisher & Ury (1981), Getting to Yes; Raiffa (1982), The Art and Science of Negotiation; Rubinstein (1982); Güth, Schmittberger & Schwarze (1982); Myerson & Satterthwaite (1983); Northcraft & Neale (1987); Thompson & Hastie (1990); Galinsky & Mussweiler (2001); Klein et al. (2014), Many Labs; Loschelder et al. (2014, 2016); Ames & Mason (2015); Schweinsberg et al. (2012); hồ sơ LinkedIn DEFM14A (SEC, 2016); thông cáo Microsoft (03/05/2008); Quyết định 21/QĐ-BCT (2023); Bộ luật Dân sự 2015; Luật Thương mại 2005 và Luật số 27/2026/QH16 (cần đối chiếu văn bản hiện hành).*
