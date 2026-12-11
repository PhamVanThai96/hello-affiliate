# 02. Độ co giãn (Elasticity) - Đo phản ứng của thị trường để ra quyết định giá, sản lượng và thuế

> **Mục tiêu**: Hiểu bản chất độ co giãn của cầu và cung, biết tính đúng, biết ước lượng từ dữ liệu bán hàng của SME, và dùng nó để trả lời: nên tăng hay giảm giá, giá nào cho lợi nhuận cao nhất, ai chịu thuế, nên sản xuất và tích trữ bao nhiêu.

*Phạm vi*: file này tập trung vào **kinh tế học đo lường** của độ co giãn. Các chiến lược giá (skimming, penetration, giá tâm lý, Good-Better-Best...) xem [10-pricing-strategies.md](../2-marketing-management/10-pricing-strategies.md), không nhắc lại ở đây.

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết
- II. Chi tiết từng thành phần
- III. Case Studies thực tế
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành
- PHỤ LỤC: Checklist và công thức tổng hợp

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà độ co giãn giải quyết

Chủ quán trà sữa hỏi: *"Nguyên liệu tăng, tôi tăng giá ly từ 30.000 lên 36.000 được không?"*

Quy luật cầu (giá tăng thì lượng mua giảm) chỉ cho biết **chiều** phản ứng. Quyết định lại phụ thuộc vào **độ mạnh** của phản ứng:

| Nếu tăng giá 20% mà... | Doanh thu thay đổi | Kết luận sơ bộ |
|---|---|---|
| Lượng bán giảm 5% | 1,20 × 0,95 = 1,14 (+14%) | Tăng giá rất có lợi |
| Lượng bán giảm 20% | 1,20 × 0,80 = 0,96 (-4%) | Doanh thu giảm nhẹ, lợi nhuận có thể vẫn tăng |
| Lượng bán giảm 40% | 1,20 × 0,60 = 0,72 (-28%) | Tăng giá là sai lầm |

**Độ co giãn (Elasticity)** là con số đo độ mạnh đó.

### 1.2. Định nghĩa tổng quát và tại sao dùng phần trăm

$$E = \frac{\% \Delta Y}{\% \Delta X}$$

Trong đó $Y$ là biến phản ứng (lượng cầu, lượng cung), $X$ là biến tác động (giá, thu nhập, giá hàng khác). Đọc là: *"X thay đổi 1% thì Y thay đổi khoảng E%"*.

**Tại sao không dùng độ dốc** $\Delta Q / \Delta P$?

| Cách đo | Ví dụ | Vấn đề |
|---|---|---|
| Độ dốc | Tăng 1.000 đồng, mất 20 ly | Đổi đơn vị (nghìn đồng sang đồng, ly sang lít) thì con số đổi; không so được ly trà với xe máy |
| Độ co giãn | Tăng 1% giá, mất 1,5% lượng | Không có đơn vị, so được giữa mọi sản phẩm và thị trường |

1.000 đồng là rất lớn với gói tăm nhưng không đáng kể với chiếc xe máy. Khách hàng cảm nhận thay đổi theo **tỷ lệ**, nên đo bằng tỷ lệ là hợp lý.

### 1.3. Nguồn gốc lý thuyết

| Mốc | Người | Đóng góp |
|---|---|---|
| 1838 | Antoine Augustin Cournot | Mô tả hàm cầu bằng toán và bài toán chọn giá tối đa hóa doanh thu của nhà độc quyền |
| 1890 | Alfred Marshall, *Principles of Economics* | Đặt tên và phổ biến khái niệm "độ co giãn của cầu" |
| 1857 | Ernst Engel | Quan sát: thu nhập càng cao, tỷ trọng chi cho thực phẩm càng giảm (nền tảng của co giãn theo thu nhập) |
| 1934 | R. G. D. Allen | Phân tích khái niệm co giãn theo đoạn (arc elasticity) |
| 1934 | Abba Lerner | Chỉ số Lerner đo sức mạnh định giá qua chênh lệch giá và chi phí biên |

### 1.4. Độ co giãn của cầu theo giá (Price Elasticity of Demand - PED)

$$E_d = \frac{\% \Delta Q_d}{\% \Delta P}$$

$E_d$ thường **âm** (giá và lượng đi ngược chiều). Khi phân loại, người ta xét trị tuyệt đối $\lvert E_d \rvert$.

| Giá trị $\lvert E_d \rvert$ | Tên gọi | Ý nghĩa | Tăng giá thì doanh thu |
|---|---|---|---|
| $= 0$ | Hoàn toàn không co giãn | Giá nào cũng mua đúng lượng đó | Tăng đúng bằng % tăng giá |
| $0 < \lvert E_d \rvert < 1$ | Ít co giãn (inelastic) | Lượng phản ứng yếu hơn giá | Tăng |
| $= 1$ | Co giãn đơn vị (unit elastic) | Lượng và giá đổi cùng tỷ lệ | Gần như không đổi |
| $> 1$ | Co giãn nhiều (elastic) | Lượng phản ứng mạnh hơn giá | Giảm |
| $\to \infty$ | Co giãn hoàn toàn | Chỉ tăng giá chút là mất hết khách | Về 0 |

```
  Giá                           Giá                          Giá
   │ │                           │ \                          │
   │ │                           │  \                         │
   │ │                           │   \                        │──────────────  D
   │ │  D                        │    \  D                    │
   │ │                           │     \                      │
   └─┴──────── Q                 └──────\──── Q               └────────────── Q
   Không co giãn (E = 0)         Trung gian                   Co giãn hoàn toàn
   VD gần đúng: thuốc đặc trị    Đa số hàng hóa               VD gần đúng: nông sản
   không có thuốc thay thế                                    giống hệt nhau ở chợ đầu mối
```

*Lưu ý*: độ dốc của đường vẽ chỉ gợi ý trực quan. Độ co giãn **không phải** độ dốc (xem 2.2).

### 1.5. Yếu tố quyết định cầu co giãn nhiều hay ít (và tại sao)

| Yếu tố | Co giãn **cao** khi | Tại sao | SME làm gì để giảm co giãn |
|---|---|---|---|
| Hàng thay thế | Nhiều lựa chọn tương tự | Khách chuyển đi dễ dàng | Khác biệt hóa: công thức riêng, dịch vụ, thương hiệu |
| Tỷ trọng trong thu nhập | Món chiếm phần lớn ngân sách | Đáng để so giá, cân nhắc | Trả góp, gói nhỏ |
| Tính thiết yếu | Hàng xa xỉ, hoãn được | Có thể không mua | Gắn với nhu cầu định kỳ |
| Thời gian | Dài hạn | Khách có thời gian tìm cách khác | Đừng đánh giá chỉ bằng tuần đầu sau tăng giá |
| Định nghĩa thị trường | Hẹp (một quán) hơn rộng (cà phê nói chung) | Quán khác thay thế được quán mình, nhưng khó bỏ hẳn cà phê | Dùng co giãn của **quán mình**, không dùng số của cả ngành |
| Chi phí chuyển đổi | Thấp | Đổi nhà cung cấp không mất gì | Tích điểm, hợp đồng, dữ liệu khách |
| Ai trả tiền | Người dùng tự trả | Người được công ty thanh toán ít để ý giá | Phân khúc khách doanh nghiệp |
| Minh bạch giá | Dễ so giá trên sàn | Tìm giá rẻ gần như miễn phí | Bán combo khó so sánh trực tiếp |

Dòng "định nghĩa thị trường" là lỗi phổ biến nhất: nghe nói "cầu cà phê ít co giãn" rồi tăng giá quán mình. Cà phê nói chung ít co giãn, nhưng **một quán cụ thể** giữa nhiều quán thường co giãn mạnh.

---

## II. Chi tiết từng thành phần

### 2.1. Co giãn điểm (Point) và co giãn đoạn (Arc / Midpoint)

#### 2.1.1. Vấn đề: tính xuôi và tính ngược ra hai số khác nhau

Quán trà sữa (giả định minh họa): giá 30.000 bán 1.000 ly/tuần; giá 36.000 bán 800 ly/tuần.

| Chiều tính | % lượng | % giá | $E_d$ |
|---|---|---|---|
| Tăng giá 30 → 36 | (800 - 1.000)/1.000 = -20% | +20% | **-1,00** |
| Giảm giá 36 → 30 | (1.000 - 800)/800 = +25% | -16,7% | **-1,50** |

Cùng hai điểm dữ liệu mà một cách kết luận "co giãn đơn vị", cách kia "co giãn nhiều". Nguyên nhân: phần trăm phụ thuộc vào **mốc gốc** được chọn.

#### 2.1.2. Công thức điểm giữa (Midpoint)

Giải pháp là lấy **trung bình của hai điểm** làm gốc:

$$E_{mid} = \frac{(Q_2 - Q_1) / \left( \frac{Q_1 + Q_2}{2} \right)}{(P_2 - P_1) / \left( \frac{P_1 + P_2}{2} \right)}$$

Tính cho ví dụ trên:

1. % lượng = (800 - 1.000) / 900 = -22,22%
2. % giá = (36 - 30) / 33 = +18,18%
3. $E_{mid}$ = -22,22 / 18,18 = **-1,22** (tính chiều nào cũng ra số này)

#### 2.1.3. Co giãn điểm

Khi biết **hàm cầu** $Q = f(P)$, ta đo tại đúng một mức giá:

$$E_{point} = \frac{dQ}{dP} \times \frac{P}{Q}$$

| Phương pháp | Dùng khi | Ưu | Nhược |
|---|---|---|---|
| Phần trăm đơn giản (gốc = điểm đầu) | Đánh giá nhanh "so với hiện tại" | Dễ hiểu | Không đối xứng |
| Midpoint | Chỉ có hai quan sát, thay đổi lớn (trên khoảng 10%) | Đối xứng | Chỉ là co giãn trung bình trên đoạn |
| Điểm (point) | Đã ước lượng được hàm cầu | Chính xác tại mức giá đang xét, dùng cho tối ưu giá | Cần mô hình |
| Log: $\ln(Q_2/Q_1) / \ln(P_2/P_1)$ | Giả định co giãn không đổi trên đoạn | Đối xứng, khớp với hồi quy log-log | Khó giải thích cho người không quen |

Với ví dụ trà sữa, công thức log cho $\ln 0{,}8 / \ln 1{,}2 = -1{,}22$, gần trùng midpoint.

### 2.2. Đường cầu tuyến tính: độ co giãn thay đổi dọc theo đường

Giả sử $Q = 1000 - 20P$ (P tính bằng nghìn đồng, giả định minh họa). Độ dốc **luôn là -20**, nhưng:

$$E_d = -20 \times \frac{P}{Q}$$

| Giá P | Lượng Q | $E_d$ | Vùng | Doanh thu P×Q (nghìn) | Doanh thu biên MR |
|---|---|---|---|---|---|
| 5 | 900 | -0,11 | Ít co giãn | 4.500 | -40 |
| 10 | 800 | -0,25 | Ít co giãn | 8.000 | -30 |
| 20 | 600 | -0,67 | Ít co giãn | 12.000 | -10 |
| 25 | 500 | -1,00 | Đơn vị | **12.500** | 0 |
| 30 | 400 | -1,50 | Co giãn | 12.000 | 10 |
| 40 | 200 | -4,00 | Co giãn | 8.000 | 30 |
| 45 | 100 | -9,00 | Co giãn | 4.500 | 40 |

*(MR ở đây là doanh thu tăng thêm khi bán thêm một đơn vị, tính bằng nghìn đồng.)*

```
 Giá
 50 │*
    │  *          vùng CO GIÃN (|E| > 1): giảm giá -> doanh thu tăng
    │    *
 25 │       *  <- |E| = 1: doanh thu cực đại
    │          *
    │            *     vùng ÍT CO GIÃN (|E| < 1): tăng giá -> doanh thu tăng
    │               *
  0 └─────────┬───────* Q
             500    1000
```

**Tại sao?** Ở giá cao, lượng bán ít: giảm 1.000 đồng là % nhỏ so với giá nhưng lượng tăng thêm là % lớn so với nền thấp. Ở giá thấp thì ngược lại.

**Hàm ý cho SME**: một sản phẩm không có "một độ co giãn" cố định. Con số đo ở giá 20.000 không áp được cho giá 40.000.

### 2.3. Đường cầu co giãn không đổi (log-log)

$$Q = K \cdot P^{E} \quad\Longleftrightarrow\quad \ln Q = \ln K + E \ln P$$

- Hệ số trước $\ln P$ trong hồi quy **chính là** độ co giãn, nên mô hình này rất được ưa dùng khi ước lượng.
- Hạn chế: giả định co giãn như nhau ở mọi mức giá, nên **không được ngoại suy** xa vùng giá đã quan sát.

| Đặc điểm | Cầu tuyến tính $Q = a - bP$ | Cầu co giãn không đổi $Q = KP^{E}$ |
|---|---|---|
| Co giãn | Thay đổi theo giá | Không đổi |
| Có giá "trần" khiến cầu = 0 | Có ($P = a/b$) | Không |
| Giá tối ưu khi chi phí tăng 1 đồng | Tăng khoảng 0,5 đồng | Tăng $E/(E+1)$ đồng, lớn hơn 1 đồng |
| Hợp với | Vùng giá hẹp, dữ liệu ít | Nhiều mức giá, phân tích theo % |

Hai dạng này cho kết luận khác nhau về **chuyển giá** (xem case 3.5). Đó là lý do nên chạy cả hai và xem quyết định nào đứng vững ở cả hai.

### 2.4. Quan hệ giữa co giãn và doanh thu

#### 2.4.1. Quy tắc tổng doanh thu (Total Revenue Test)

| Cầu | Tăng giá | Giảm giá |
|---|---|---|
| $\lvert E \rvert < 1$ | Doanh thu tăng | Doanh thu giảm |
| $\lvert E \rvert = 1$ | Gần như không đổi | Gần như không đổi |
| $\lvert E \rvert > 1$ | Doanh thu giảm | Doanh thu tăng |

#### 2.4.2. Tại sao: công thức doanh thu biên

Doanh thu $TR = P \cdot Q$. Bán thêm một đơn vị phải hạ giá, nên có hai hiệu ứng ngược nhau: được thêm tiền của đơn vị mới và mất một ít trên các đơn vị cũ.

$$MR = \frac{d(PQ)}{dQ} = P + Q\frac{dP}{dQ} = P\left(1 + \frac{1}{E_d}\right) = P\left(1 - \frac{1}{\lvert E_d \rvert}\right)$$

Suy ra: $\lvert E \rvert > 1$ thì $MR > 0$; $\lvert E \rvert < 1$ thì $MR < 0$.

### 2.5. Từ doanh thu sang lợi nhuận: sản lượng hòa vốn khi đổi giá

Doanh thu tăng chưa chắc lợi nhuận tăng, vì lợi nhuận còn trừ chi phí biến đổi $c$ cho từng đơn vị.

Đặt $m = (P - c)/P$ là biên đóng góp hiện tại, $\delta = \Delta P / P$ là tỷ lệ đổi giá. Điều kiện lợi nhuận đóng góp không đổi:

$$(P - c) \cdot Q = (P(1+\delta) - c) \cdot Q(1 + g) \;\Rightarrow\; g^{*} = \frac{-\delta}{m + \delta}$$

$g^{*}$ là mức thay đổi lượng bán **để hòa**.

| Biên đóng góp m | Giảm giá 10%: lượng phải tăng | Giảm giá 5%: lượng phải tăng | Tăng giá 5%: được mất tối đa | Tăng giá 10%: được mất tối đa |
|---|---|---|---|---|
| 20% | +100% | +33,3% | -20,0% | -33,3% |
| 40% | +33,3% | +14,3% | -11,1% | -20,0% |
| 60% | +20,0% | +9,1% | -7,7% | -14,3% |

Đọc bảng: biên 20% mà giảm giá 10% thì phải bán **gấp đôi** mới giữ được lãi, tức cần $\lvert E \rvert$ khoảng 10. Rất ít sản phẩm co giãn đến vậy.

**Quy trình ra quyết định**: tính $g^{*}$ trước, sau đó mới hỏi "khả năng lượng bán thay đổi như thế có thực tế không?". Cách này dùng được ngay cả khi chưa biết chính xác độ co giãn.

### 2.6. Quy tắc Lerner và markup tối ưu

#### 2.6.1. Logic

Lợi nhuận cực đại khi đơn vị bán thêm cuối cùng mang về đúng bằng chi phí của nó: $MR = MC$. Thay công thức MR ở 2.4.2:

$$P\left(1 - \frac{1}{\lvert E \rvert}\right) = MC \;\Rightarrow\; \underbrace{\frac{P - MC}{P}}_{\text{Chỉ số Lerner}} = \frac{1}{\lvert E \rvert} \;\Rightarrow\; P^{*} = MC \cdot \frac{\lvert E \rvert}{\lvert E \rvert - 1}$$

Ý nghĩa: **khách càng ít phản ứng với giá thì biên lợi nhuận tối ưu càng cao**. Chỉ số Lerner gần 0 nghĩa là gần như không có sức mạnh định giá; càng gần 1 thì sức mạnh càng lớn.

Cách chứng minh bằng đạo hàm với cầu co giãn không đổi có trong [Chuyên đề 8 của bộ case marketing](../2-marketing-management/12-comprehensive-marketing-case-studies-manual.md).

#### 2.6.2. Bảng markup tối ưu

| $\lvert E \rvert$ | Giá tối ưu $P^{*}$ | Markup trên chi phí biên | Biên trên giá bán |
|---|---|---|---|
| 1,25 | 5,00 × MC | 400% | 80% |
| 1,5 | 3,00 × MC | 200% | 66,7% |
| 2 | 2,00 × MC | 100% | 50% |
| 3 | 1,50 × MC | 50% | 33,3% |
| 4 | 1,33 × MC | 33,3% | 25% |
| 10 | 1,11 × MC | 11,1% | 10% |

#### 2.6.3. Cầu tuyến tính

Với $Q = a - bP$ và chi phí biến đổi đơn vị $c$:

$$P^{*} = \frac{a/b + c}{2}$$

tức điểm giữa của giá trần (khiến cầu = 0) và chi phí biến đổi.

#### 2.6.4. Những bẫy khi dùng Lerner

| Bẫy | Giải thích |
|---|---|
| Thay $\lvert E \rvert < 1$ vào công thức | Ra giá âm. Ý nghĩa đúng: đang ở vùng ít co giãn thì **nên tăng giá** cho đến khi $\lvert E \rvert > 1$ |
| Dùng co giãn đo ở giá hiện tại cho một giá rất xa | Co giãn thay đổi theo giá; hãy đi từng bước nhỏ rồi đo lại |
| Dùng co giãn của cả ngành cho doanh nghiệp mình | Ngành ít co giãn hơn từng hãng, giá tính ra sẽ quá cao |
| Dùng chi phí đầy đủ (gồm tiền thuê, lương cố định) thay MC | Định giá ngắn hạn dựa trên chi phí biên; chi phí cố định quyết định **có nên tiếp tục kinh doanh** chứ không quyết định giá tối ưu |
| Bỏ qua sản phẩm bán kèm | Cần cộng lợi nhuận bán chéo (xem 2.9 và case 3.4) |
| Bỏ qua phản ứng đối thủ | Co giãn khi đối thủ đứng yên khác với khi đối thủ cùng giảm giá |

### 2.7. Độ co giãn của cung theo giá (Price Elasticity of Supply - PES)

$$E_s = \frac{\% \Delta Q_s}{\% \Delta P}$$

PES thường **dương**. Nó đo: khi giá tăng, doanh nghiệp (hoặc ngành) tăng được sản lượng nhanh đến đâu.

Ví dụ (giả định minh họa): xưởng bánh trung thu, giá sỉ tăng từ 20.000 lên 24.000 (+20%). Trong một tuần chỉ tăng được từ 1.000 lên 1.050 hộp: $E_s = 5\%/20\% = 0{,}25$. Sau sáu tháng thuê thêm lò và người, đạt 1.300 hộp: $E_s = 30\%/20\% = 1{,}5$.

```
 Giá │  S_tức thời    S_ngắn hạn          S_dài hạn
     │      │             /
     │      │           /                      ___---
     │      │         /                 ___---
     │      │       /            ___---
     │      │     /       ___---
     └──────┴───/────---──────────────────────── Sản lượng
     (hàng có sẵn) (tăng ca)        (thêm máy, mặt bằng)
```

| Yếu tố làm cung co giãn hơn | Ví dụ SME | Đòn bẩy quản trị |
|---|---|---|
| Còn công suất dư | Quán còn bàn trống, máy chạy một ca | Hoạch định công suất ([05-capacity-planning.md](../6-operations-management/05-capacity-planning.md)) |
| Hàng dự trữ được | Đồ khô, may mặc cơ bản | Tồn kho đệm ([04-inventory-management.md](../6-operations-management/04-inventory-management.md)) |
| Nguyên liệu dễ mua | Nhiều nhà cung cấp | Đa nguồn |
| Chu kỳ sản xuất ngắn | In ấn, đồ ăn | Rút lead time |
| Vốn tiếp cận được | Hạn mức tín dụng có sẵn | Xin hạn mức trước mùa cao điểm |

**Tại sao SME cần quan tâm**: khi cầu tăng vọt mà cung ngành ít co giãn (nông sản theo vụ, mặt bằng trung tâm), giá tăng mạnh. Ai chuẩn bị công suất, hợp đồng mua trước và vốn thì hưởng chênh lệch; ai không chuẩn bị thì chỉ chịu giá đầu vào đắt hơn.

### 2.8. Độ co giãn theo thu nhập (Income Elasticity of Demand - YED)

$$E_I = \frac{\% \Delta Q_d}{\% \Delta I}$$

**Dấu** quan trọng ở đây, không lấy trị tuyệt đối.

| $E_I$ | Loại hàng | Khi kinh tế tăng trưởng | Khi suy thoái | Ví dụ thường gặp (định tính) |
|---|---|---|---|---|
| $E_I < 0$ | Hàng cấp thấp (inferior) | Cầu giảm | Cầu tăng | Mì gói giá rẻ, xe buýt (tùy thị trường) |
| $0 < E_I < 1$ | Thiết yếu (normal - necessity) | Tăng chậm hơn thu nhập | Giảm ít | Gạo, rau, dịch vụ sửa xe |
| $E_I > 1$ | Xa xỉ / cao cấp | Tăng nhanh hơn thu nhập | Giảm mạnh | Du lịch, nội thất, ăn nhà hàng |

**Định luật Engel** là dạng lâu đời nhất: thực phẩm thiết yếu có $E_I < 1$ nên tỷ trọng chi cho ăn uống trong ngân sách giảm dần khi giàu lên.

#### 2.8.1. Bối cảnh Việt Nam (số liệu công bố)

| Chỉ tiêu | Giá trị | Kỳ dữ liệu | Nguồn |
|---|---|---|---|
| Tăng trưởng GDP | 8,02% | Cả năm 2025 | [Cục Thống kê](https://www.nso.gov.vn/du-lieu-va-so-lieu-thong-ke/2026/01/thong-cao-bao-chi-tinh-hinh-kinh-te-xa-hoi-quy-iv-va-nam-2025/) |
| GDP bình quân đầu người | 5.026 USD (2024: 4.700 USD) | 2025 | [VCCI dẫn Cục Thống kê](https://www.vcci.com.vn/tin-tuc/gdp-nam-2025-tang-truong-8-02-binh-quan-dau-nguoi-dat-5026-usd) |
| Tăng trưởng GDP | 9,01% | 9 tháng 2026 | [CAND](https://cand.vn/gdp-tang-901-tien-gan-den-muc-tieu-tang-truong-hai-con-so-post823880.html) |
| CPI bình quân | +4,44% (lạm phát cơ bản +4,19%) | 11 tháng 2026 so cùng kỳ | [Vietstock dẫn Cục Thống kê](https://vietstock.vn/2026/12/cpi-thang-112026-giam-141-lam-phat-co-ban-giam-011-so-voi-thang-truoc-761-1520198.htm) |

*Cẩn trọng*: GDP bình quân đầu người tính bằng USD tăng khoảng 6,9% là số **danh nghĩa**, chịu ảnh hưởng của giá và tỷ giá. Nó không phải thu nhập khả dụng thực của khách hàng bạn. Khi dự báo, dùng thu nhập thực của **phân khúc mục tiêu**, và coi $E_I$ là giả định cần kiểm tra.

Cách dùng (giả định minh họa): quán ăn gia đình ước $E_I = 1{,}5$; thu nhập thực khu vực dự kiến tăng 5% thì cầu tăng khoảng $1{,}5 \times 5\% = 7{,}5\%$ nếu giá và đối thủ không đổi.

### 2.9. Độ co giãn chéo (Cross-price Elasticity - XED)

$$E_{xy} = \frac{\% \Delta Q_x}{\% \Delta P_y}$$

| Dấu của $E_{xy}$ | Quan hệ | Ví dụ | Quyết định kinh doanh |
|---|---|---|---|
| Dương | Thay thế (substitutes) | Trà sữa quán A và quán B | Theo dõi giá đối thủ có $E_{xy}$ cao |
| Âm | Bổ sung (complements) | Cà phê và bánh ngọt; máy in và mực | Định giá cả giỏ hàng |
| Gần 0 | Độc lập | Cà phê và lốp xe | Quản lý riêng |

**Ăn thịt lẫn nhau (cannibalization)**: ra dòng sản phẩm giá rẻ thì sản phẩm cũ mất khách. Đó là $E_{xy} > 0$ ngay trong danh mục của mình. Lợi nhuận thuần phải tính:

$$\Delta \Pi_{\text{danh mục}} = \Delta \Pi_{\text{sản phẩm mới}} + \sum \Delta Q_{\text{sản phẩm cũ}} \times (P - c)_{\text{cũ}}$$

Ví dụ (giả định minh họa): thêm trà size nhỏ lãi 8.000 đồng/ly, bán 1.000 ly/tháng, nhưng 400 ly trong đó là khách chuyển từ size lớn (lãi 15.000). Lãi thuần $= 1.000 \times 8.000 - 400 \times 15.000 = 2$ triệu, không phải 8 triệu.

### 2.10. Gánh nặng thuế (Tax Incidence): ai thật sự trả thuế?

#### 2.10.1. Nguyên lý

Người **nộp** thuế theo luật (doanh nghiệp) chưa chắc là người **chịu** thuế về kinh tế. Gánh thuế được chia theo ai khó "chạy trốn" hơn, tức ai ít co giãn hơn.

Với thuế nhỏ trên thị trường cạnh tranh:

$$\text{Phần người mua chịu} = \frac{E_s}{E_s + \lvert E_d \rvert}, \qquad \text{Phần người bán chịu} = \frac{\lvert E_d \rvert}{E_s + \lvert E_d \rvert}$$

```
 Giá
     │        D \          / S + thuế
     │           \        /
     │            \      /    / S
 Pm  │·············\····/····/········  giá người mua trả   ┐ người mua chịu
 P0  │··············\··/····/·········  giá trước thuế      ┤
 Pb  │···············\/····/··········  giá người bán nhận  ┘ người bán chịu
     │               /\   /
     └──────────────/──\─/───────────── Q
                      Q1  Q0   (lượng giảm; phần giao dịch mất đi = tổn thất vô ích, DWL)
```

| Tình huống | Ai chịu phần lớn | Lý do |
|---|---|---|
| Cầu ít co giãn, cung co giãn | Người mua | Khách khó bỏ, người bán dễ chuyển sản xuất |
| Cầu co giãn, cung ít co giãn | Người bán | Khách bỏ đi, người bán kẹt vốn và máy móc |
| Hai bên co giãn bằng nhau | Chia đôi | Công thức cho 50/50 |

Ví dụ: $E_s = 3$, $E_d = -1{,}5$ thì người mua chịu $3/4{,}5 = 66{,}7\%$. Thuế tăng thêm 640 đồng/đơn vị thì giá người mua trả tăng khoảng 427 đồng, người bán nhận ít đi khoảng 213 đồng.

*Giới hạn*: công thức này cho cạnh tranh hoàn hảo. Doanh nghiệp có sức định giá phải dùng mô hình giá tối ưu (case 3.5), tỷ lệ chuyển giá có thể thấp hơn hoặc cao hơn.

#### 2.10.2. Hai thay đổi thuế SME cần theo dõi (cần đối chiếu văn bản hiện hành)

| Thay đổi | Nội dung theo nguồn tra cứu | Hàm ý co giãn | Nguồn |
|---|---|---|---|
| Giảm 2% thuế GTGT (10% còn 8%) cho một số hàng hóa, dịch vụ | Theo Nghị quyết 204/2025/QH15 và Nghị định 174/2025/NĐ-CP, áp dụng đến hết 31/12/2026. Tại thời điểm tra cứu (12/2026) chưa tìm thấy văn bản gia hạn sang 2027 | Nếu quay về 10% và chuyển hết vào giá: giá sau thuế tăng $110/108 - 1 = 1{,}85\%$. Cần chuẩn bị cả hai kịch bản | [MISA AMIS](https://amis.misa.vn/184663/nghi-dinh-giam-thue-gtgt-2025/), [KPMG](https://kpmg.com/vn/vi/home/phan-tich-chuyen-sau/2025/07/decree-174-extending-vat-reduction-to-2026.html) |
| Thuế tiêu thụ đặc biệt (TTĐB) với nước giải khát theo TCVN có đường trên 5g/100ml | Luật 66/2025/QH15: 8% từ 01/01/2027, 10% từ 01/01/2028. Luật này đã có sửa đổi bởi Luật 09/2026/QH16; cần đọc văn bản hợp nhất | Đây là phép thử trực tiếp về chuyển giá (case 3.5) | [Thư viện Pháp luật](https://thuvienphapluat.vn/van-ban/Thue-Phi-Le-Phi/Luat-thue-tieu-thu-dac-biet-2025-so-66-2025-QH15-621225.aspx), [Tạp chí Công Thương](https://tapchicongthuong.vn/quoc-hoi-chinh-thuc-thong-qua-luat-thue-tieu-thu-dac-biet--sua-doi-141732.htm) |

Hàng chịu TTĐB không thuộc diện được giảm 2% GTGT theo Nghị định 174 (cần đối chiếu danh mục áp dụng cho từng mặt hàng).

### 2.11. Ước lượng độ co giãn từ dữ liệu của SME

#### 2.11.1. Bốn phương pháp

| Phương pháp | Cách làm | Chi phí | Độ tin cậy | Rủi ro chính |
|---|---|---|---|---|
| Trước - sau đổi giá | So lượng bán trước và sau | Rất thấp | Thấp | Mùa vụ, thời tiết, đối thủ, quảng cáo trộn vào |
| Trước - sau có nhóm đối chứng (Difference-in-Differences) | Một cửa hàng/kênh đổi giá, một giữ nguyên | Thấp | Trung bình đến khá | Hai nơi phải có xu hướng giống nhau trước đó |
| A/B giá và hồi quy | Xoay vòng nhiều mức giá, có kế hoạch | Trung bình | Khá | Khách phát hiện giá khác nhau, mẫu nhỏ |
| Khảo sát (Van Westendorp, conjoint) | Hỏi mức sẵn lòng trả | Trung bình | Thấp đến trung bình | Nói khác với làm. Xem [07-marketing-research.md](../2-marketing-management/07-marketing-research.md) |

#### 2.11.2. Vấn đề nhận dạng (identification problem)

Tại sao không đơn giản hồi quy lượng bán theo giá trong sổ sách? Vì giá trong quá khứ **không được đặt ngẫu nhiên**.

```
 Tết:        cầu cao  -> bạn đặt giá CAO -> bán vẫn nhiều
 Mùa mưa:    cầu thấp -> bạn đặt giá THẤP -> bán vẫn ít
 Kết quả hồi quy: giá cao đi với bán nhiều -> "co giãn dương" (SAI)
```

Điểm dữ liệu là giao của cung và cầu, cả hai cùng dịch chuyển. Cách khắc phục: chủ động thay đổi giá theo lịch định trước, hoặc đưa mùa vụ, khuyến mãi, ngày lễ vào mô hình.

#### 2.11.3. Mô hình hồi quy nên dùng

$$\ln Q_t = \alpha + E \ln P_t + \beta_1 \text{KM}_t + \beta_2 \text{CuốiTuần}_t + \beta_3 \text{Lễ}_t + \varepsilon_t$$

- $E$ là độ co giãn.
- Các biến KM, CuốiTuần, Lễ là biến giả 0/1 để "giữ nguyên các yếu tố khác".
- Đọc kèm **sai số chuẩn**: nếu $E = -1{,}6$ với sai số chuẩn 0,9 thì khoảng tin cậy quá rộng để quyết định.

#### 2.11.4. Quy tắc thiết kế thử nghiệm giá

1. Chỉ đổi **một** thứ (giá), giữ nguyên trưng bày, quảng cáo, định lượng.
2. Mỗi mức giá chạy đủ ít nhất 2-4 tuần, bao trùm cả cuối tuần.
3. Xoay thứ tự mức giá để mùa vụ không dính với một giá.
4. Ghi lại số ngày hết hàng: hết hàng làm lượng bán thấp hơn cầu thật.
5. Biến động giá trong phạm vi khách chấp nhận (khoảng ±15%).
6. Tránh phân biệt giá theo cá nhân một cách khó giải thích; ưu tiên khác nhau theo cửa hàng, khung giờ, tuần và công bố rõ ràng.

### 2.12. Số tham chiếu từ nghiên cứu (chỉ để so sánh, không thay cho đo của bạn)

| Đối tượng | Co giãn theo giá | Loại bằng chứng | Nguồn |
|---|---|---|---|
| Thương hiệu / SKU (trung bình) | -2,62 | Phân tích tổng hợp 1.851 ước lượng từ 81 nghiên cứu | [Bijmolt, van Heerde, Pieters (2005)](https://repository.tilburguniversity.edu/items/813834f9-4626-45f8-ad0a-2920a545e089) |
| Ăn uống ngoài nhà | khoảng -0,81 | Tổng quan 160 nghiên cứu (chủ yếu dữ liệu Mỹ) | [Andreyeva và cộng sự (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2804646) |
| Nước ngọt | khoảng -0,79 | Như trên | Như trên |
| Trứng | khoảng -0,27 | Như trên | Như trên |
| Thuốc lá | trung bình -0,48 | Phân tích tổng hợp 86 nghiên cứu | [Gallet và List (2003), dẫn lại](https://www.tobaccoinaustralia.org.au/13-1-price-elasticity-of-demand-for-tobacco-produc) |

So hai dòng đầu: **một thương hiệu** co giãn mạnh hơn nhiều so với **cả một loại hàng**, đúng với lý thuyết ở 1.5. Các số trên không phải số của Việt Nam.

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Amazon lập luận giá sách điện tử bằng độ co giãn (2014)

#### Bối cảnh

Năm 2014 Amazon tranh chấp với nhà xuất bản Hachette về giá e-book. Amazon công khai lập luận rằng nhiều đầu sách nên bán 9,99 USD thay vì 14,99 USD.

#### Số liệu

Theo công bố của Amazon: cứ 1 bản bán được ở giá 14,99 USD thì sẽ bán được 1,74 bản ở giá 9,99 USD ([Computerworld](https://www.computerworld.com/article/1387538/amazon-says-9-99-e-books-will-boost-revenue-including-for-hachette.html)). Đây là số do một bên có lợi ích đưa ra, không được kiểm chứng độc lập.

#### Phân tích từng bước

**Bước 1 - Tính co giãn theo ba cách**

| Cách tính | Phép tính | $E_d$ |
|---|---|---|
| Phần trăm đơn giản (gốc 14,99) | (+74%) / (9,99/14,99 - 1 = -33,4%) | -2,22 |
| Midpoint | (0,74 / 1,37 = 54,0%) / (-5,00 / 12,49 = -40,0%) | -1,35 |
| Log (co giãn không đổi) | $\ln 1{,}74 / \ln (9{,}99/14{,}99)$ | -1,36 |

Ba số khác nhau đáng kể vì thay đổi giá lớn (một phần ba). Khi trích dẫn độ co giãn, phải nói rõ cách tính.

**Bước 2 - Doanh thu trên 100.000 bản gốc**

- Giá 14,99: $100.000 \times 14{,}99 = 1.499.000$ USD
- Giá 9,99: $174.000 \times 9{,}99 = 1.738.260$ USD
- Chênh lệch: +239.260 USD, tức **+16%**

**Bước 3 - Từ doanh thu sang lợi nhuận**

Chi phí biên của một bản e-book gần bằng 0 (không in, không kho). Khi $MC \approx 0$, quy tắc $MR = MC$ trở thành $MR = 0$, tức tối đa hóa lợi nhuận gộp gần trùng với tối đa hóa doanh thu, đạt ở $\lvert E \rvert = 1$. Vì $\lvert E \rvert \approx 1{,}35 > 1$ nên giảm giá còn có lợi. Nếu mỗi bên (tác giả, nhà xuất bản, nhà bán lẻ) hưởng tỷ lệ cố định trên doanh thu thì phần của từng bên cùng tăng khoảng 16%.

#### Diễn giải kinh doanh

- Vì sao nhà xuất bản vẫn phản đối? Vì bài toán của họ rộng hơn: e-book rẻ có thể kéo khách khỏi sách in ($E_{xy} > 0$), làm yếu kênh nhà sách truyền thống và đẩy quyền lực về một nhà bán lẻ. Con số 16% chỉ xét riêng e-book.
- Kết luận "tối ưu cho tôi" phụ thuộc vào **phạm vi lợi nhuận được tính**.

#### Bài học và hành động

1. Hàng số, chi phí biên gần 0 (khóa học online, phần mềm, tài liệu): hãy tìm vùng $\lvert E \rvert$ gần 1.
2. Luôn cộng tác động lên kênh khác trước khi giảm giá.
3. Đọc số liệu co giãn do đối tác/nền tảng đưa ra với câu hỏi: họ được lợi gì khi mình tin?

### 3.2. Case study thất bại: J.C. Penney bỏ khuyến mãi (2012)

#### Bối cảnh

J.C. Penney là chuỗi bách hóa Mỹ quen bán giá niêm yết cao rồi giảm sâu bằng coupon. Năm 2012, CEO Ron Johnson chuyển sang "Fair and Square": giá thấp ổn định hằng ngày, bỏ phần lớn khuyến mãi. Cùng lúc công ty còn thay đổi bố trí cửa hàng và danh mục thương hiệu.

#### Số liệu từ báo cáo 10-K

Nguồn: [10-K năm tài chính 2012](https://sec.gov/Archives/edgar/data/1166126/000116612613000016/jcp-20130202x10k.htm).

| Chỉ tiêu | 2011 | 2012 |
|---|---|---|
| Doanh thu thuần (triệu USD) | 17.260 | 12.985 |
| Doanh thu cùng cửa hàng | +0,2% | -25,2% |
| Biên lợi nhuận gộp | 36,0% | 31,3% |
| Lỗ ròng hoạt động tiếp diễn (triệu USD) | 152 | 985 |

#### Phân tích từng bước

**Bước 1 - Lợi nhuận gộp**

- 2011: $17.260 \times 36{,}0\% = 6.214$ triệu USD
- 2012: $12.985 \times 31{,}3\% = 4.064$ triệu USD
- Giảm khoảng 2.149 triệu USD, tức **-34,6%**, nặng hơn mức giảm doanh thu (-24,8%).

**Bước 2 - Thử giải thích bằng co giãn dọc đường cầu (giả định minh họa)**

10-K không cho chỉ số giá bình quân. Giả sử giá giao dịch trung bình **giảm** 5%. Khi đó lượng bán thay đổi $= (12.985/17.260) / 0{,}95 - 1 = -20{,}8\%$.

Giá giảm mà lượng cũng giảm: điều này **không thể** là di chuyển dọc một đường cầu bình thường. Đường cầu đã **dịch sang trái**.

**Bước 3 - Vì sao đường cầu dịch chuyển?**

```
 Trước: Giá niêm yết 100  ->  coupon -> trả 60   Cảm nhận: "lời 40"
 Sau:   Giá niêm yết 60   ->  không giảm -> 60   Cảm nhận: "bình thường"
 Cùng số tiền trả, giá trị cảm nhận khác nhau (giá tham chiếu)
```

Khách vốn đến vì "săn được hàng giảm giá". Cơ chế giá tham chiếu được trình bày ở [mục Reference Pricing](../2-marketing-management/10-pricing-strategies.md).

#### Diễn giải kinh doanh

- Độ co giãn giả định **các yếu tố khác không đổi**. Đổi cách trình bày giá là đổi chính đường cầu.
- Nhiều thay đổi cùng lúc khiến không thể tách phần nào do giá, phần nào do cửa hàng hay hàng hóa.
- CEO sau đó tự thừa nhận chính sách "Fair and Square" là sai lầm ([JCK](https://www.jckonline.com/2013/02/28/jc-penney-lost-nearly-1-billion-in-2012)).

#### Bài học và hành động

1. Thử ở vài cửa hàng, có nhóm đối chứng, trước khi áp toàn hệ thống.
2. Mỗi đợt thử đổi một biến.
3. Với khách đã quen khuyến mãi, giảm dần tần suất thay vì cắt đột ngột.

### 3.3. Case study quốc tế: Netflix tăng giá năm 2011 - "ít co giãn" nhưng vẫn đau

#### Bối cảnh

Năm 2011 Netflix tách gói DVD và streaming, khiến khách dùng cả hai trả tăng khoảng 60% (từ 9,99 USD lên khoảng 16 USD), đồng thời công bố tách thương hiệu DVD rồi rút lại.

#### Số liệu

Quý 3/2011 thuê bao tại Mỹ giảm ròng khoảng 0,81 triệu, từ khoảng 24,6 triệu xuống 23,8 triệu ([8-K](https://www.sec.gov/Archives/edgar/data/0001065280/000119312511278716/d246709dex991.htm), [HuffPost](https://www.huffpost.com/entry/netflix-account-losses-q3-2011_n_1029269/amp)). Công ty cho rằng khách hủy do phản ứng với thay đổi giá và việc đổi thương hiệu rồi rút lại ([10-Q/A](https://www.sec.gov/Archives/edgar/data/0001065280/000119312511297992/d253810d10qa.htm)).

#### Phân tích từng bước

1. % thuê bao: $-0{,}81 / 24{,}6 = -3{,}3\%$
2. % giá (với nhóm bị ảnh hưởng): $+60\%$
3. "Co giãn biểu kiến": $-3{,}3\% / 60\% \approx -0{,}055$

Con số này **không phải PED thật**, vì:

| Lý do | Hệ quả |
|---|---|
| Không phải toàn bộ thuê bao bị tăng 60% | Mẫu số % giá bị thổi phồng |
| Thuê bao ròng = khách mới - khách rời | Số khách rời thật lớn hơn 3,3% |
| Có khách chọn gói rẻ hơn thay vì rời | Doanh thu mỗi khách giảm mà số thuê bao không phản ánh |
| Chỉ đo một quý | Co giãn dài hạn thường lớn hơn |
| Đổi thương hiệu diễn ra cùng lúc | Không tách được tác động của giá |

#### Diễn giải kinh doanh

Nhìn theo số khách, cầu có vẻ ít co giãn trong ngắn hạn. Nhưng cổ phiếu giảm mạnh sau báo cáo ([TechSpot](https://www.techspot.com/news/45996-netflix-subscriber-loss-worse-than-expected-shares-plunge.html)) vì thị trường định giá **tăng trưởng tương lai**, không chỉ doanh thu quý này.

#### Bài học và hành động

1. Với mô hình thuê bao, đo riêng: tỷ lệ rời, khách mới, tỷ lệ hạ gói.
2. Tăng giá từng bước, giữ giá cũ một thời gian cho khách lâu năm.
3. Đừng gộp tăng giá với một thay đổi gây khó chịu khác.

### 3.4. Case study SME Việt Nam: chuỗi "Cà phê Ngõ Xanh" thử tăng giá cold brew (giả định minh họa)

#### Bối cảnh

Chuỗi hai quán ở TP.HCM (A và B), khách văn phòng, xu hướng bán trước đó tương đương. Giá vốn tăng, chủ quán muốn nâng cold brew từ 39.000 lên 45.000 đồng. Chi phí biến đổi mỗi ly là 16.000 đồng. Quán A thử giá mới 4 tuần, quán B giữ nguyên làm đối chứng.

#### Số liệu (trung bình mỗi tuần)

| Quán | 4 tuần trước | 4 tuần thử | Giá |
|---|---|---|---|
| A - cold brew (ly) | 600 | 468 | 39.000 → 45.000 |
| B - cold brew (ly) | 500 | 515 | giữ 39.000 |
| A - bánh ngọt (cái) | 150 | 126 | không đổi |
| B - bánh ngọt (cái) | không đổi | không đổi | không đổi |

#### Bước 1 - Cách tính ngây thơ

A giảm $468/600 - 1 = -22\%$, giá tăng $15{,}4\%$, $E = -22/15{,}4 = -1{,}43$.

#### Bước 2 - Loại yếu tố chung bằng nhóm đối chứng

Quán B tăng $515/500 - 1 = +3\%$ dù không đổi giá, tức thị trường đang thuận. Nếu A không tăng giá thì cũng nên tăng 3%.

$$\text{Tác động của giá} = \frac{468/600}{515/500} - 1 = \frac{0{,}78}{1{,}03} - 1 = -24{,}3\%$$

Lượng quy đổi: $600 \times (1 - 0{,}243) \approx 454$ ly.

- $E$ (phần trăm đơn giản) $= -24{,}3 / 15{,}4 = -1{,}58$
- $E$ (midpoint) $= -1{,}93$

Cầu co giãn, mạnh hơn cách tính ngây thơ.

#### Bước 3 - So với ngưỡng hòa vốn

Biên đóng góp hiện tại $= 39 - 16 = 23$ nghìn. Mức giảm lượng tối đa chịu được:

$$g^{*} = \frac{-6}{23 + 6} = -20{,}7\%$$

Thực tế -24,3% vượt ngưỡng.

| Chỉ tiêu (triệu đồng/tuần, quán A) | Giá 39 | Giá 45 (đã chỉnh) | Giá 45 (ngây thơ) |
|---|---|---|---|
| Lượng | 600 | 454 | 468 |
| Lãi đóng góp cold brew | 13,80 | 13,18 | 13,57 |

#### Bước 4 - Co giãn chéo với bánh ngọt

$$E_{\text{bánh, giá cà phê}} = \frac{126/150 - 1}{45/39 - 1} = \frac{-16\%}{15{,}4\%} = -1{,}04$$

Âm nên là hàng bổ sung. Mỗi bánh lãi 18.000 đồng, mất 24 cái là mất 432.000 đồng/tuần.

Tổng thiệt hại: $(13{,}18 - 13{,}80) - 0{,}43 \approx -1{,}06$ **triệu đồng/tuần**.

#### Bước 5 - Ước lượng đường cầu với nhiều mức giá

Chủ quán tiếp tục xoay vòng giá, ghi lượng bán đã chỉnh theo đối chứng:

| Giá (nghìn) | 33 | 36 | 39 | 42 | 45 |
|---|---|---|---|---|---|
| Lượng (ly/tuần) | 722 | 662 | 600 | 529 | 455 |
| Lãi đóng góp cold brew (triệu) | 12,27 | 13,24 | 13,80 | 13,75 | 13,20 |

Hồi quy:

- Tuyến tính: $Q = 1460{,}7 - 22{,}23P$, $R^2 = 0{,}998$, sai số chuẩn của hệ số góc 0,61
- Log-log: $\ln Q = 11{,}75 - 1{,}47 \ln P$, $R^2 = 0{,}975$
- Co giãn tại giá 39 theo mô hình tuyến tính: $-22{,}23 \times 39 / 593{,}6 = -1{,}46$

#### Bước 6 - Giá tối ưu

Chỉ tính cold brew:

$$P^{*} = \frac{1460{,}7/22{,}23 + 16}{2} \approx 40{,}8 \text{ nghìn}$$

Thử dùng Lerner với co giãn không đổi 1,47: $P^{*} = 16 \times 1{,}47/0{,}47 \approx 50$ nghìn. Con số này nằm **ngoài vùng đã thử** (33-45) và mâu thuẫn với quan sát rằng lãi ở 45 đã giảm, nên không dùng.

Tính cả bánh, với giả định số bánh thay đổi tuyến tính 4 cái cho mỗi 1.000 đồng giá cà phê:

| Giá (nghìn) | Cold brew (ly, mô hình) | Bánh (cái) | Tổng lãi đóng góp (triệu/tuần) |
|---|---|---|---|
| 36 | 660 | 162 | 16,12 |
| 39 | 594 | 150 | **16,35** |
| 40 | 571 | 146 | 16,34 |
| 42 | 527 | 138 | 16,18 |
| 45 | 460 | 126 | 15,61 |

Giá tối đa hóa tổng lãi khoảng 39.200 đồng.

#### Diễn giải kinh doanh

- Giá hiện tại đã gần tối ưu. Đỉnh lợi nhuận **khá phẳng** (39-42 chênh nhau khoảng 1%), nên không cần tìm đến từng trăm đồng.
- Nhìn riêng cold brew sẽ chọn gần 41.000; tính cả giỏ hàng thì giữ khoảng 39.000.
- Phải bù giá vốn tăng bằng hướng khác: size lớn giá cao hơn, combo cà phê và bánh, giảm hao hụt, đàm phán nhà cung cấp.

#### Bài học và hành động

1. Luôn có nhóm đối chứng; không có nó, chủ quán đánh giá thấp mức mất khách.
2. Đo cả sản phẩm bán kèm.
3. Hạn chế của thử nghiệm: hai quán, vài tuần, co giãn ngắn hạn. Theo dõi tiếp 2-3 tháng.

### 3.5. Case study SME Việt Nam: xưởng trà thảo mộc đóng chai và thuế TTĐB 2027 (giả định minh họa)

#### Bối cảnh

Xưởng "Trà Nhà Lá" (giả định) bán 100.000 chai/tháng, giá xuất xưởng chưa VAT 8.000 đồng, chi phí biến đổi 5.500 đồng. Sản phẩm được giả định là nước giải khát theo TCVN có đường trên 5g/100ml, nên chịu TTĐB 8% từ 2027 (phải xác nhận phân loại sản phẩm với cơ quan thuế).

Đội bán hàng ước co giãn của sản phẩm tại giá hiện tại $E = -3$. Kiểm tra bằng Lerner: giá tối ưu theo co giãn này là $5.500 \times 3/2 = 8.250$ đồng, gần giá hiện tại, nên giả định không phi lý.

#### Bước 1 - Cơ chế thuế

Với TTĐB theo tỷ lệ, giá chưa VAT mà khách trả là $P = P_{net} \times (1 + t)$, trong đó $P_{net}$ là giá tính thuế xưởng được hưởng. Lãi đóng góp $= (P/(1+t) - 5.500) \times Q(P)$.

Lãi hiện tại: $(8.000 - 5.500) \times 100.000 = 250$ triệu/tháng.

#### Bước 2 - Bốn phương án chuyển giá năm 2027 (cầu co giãn không đổi)

$Q = 100.000 \times (P/8.000)^{-3}$

| Phương án | Giá khách trả (chưa VAT) | Xưởng nhận/chai | Lãi/chai | Lượng (chai) | Lãi đóng góp (triệu) |
|---|---|---|---|---|---|
| Tự chịu hết | 8.000 | 7.407 | 1.907 | 100.000 | 190,7 |
| Chuyển một nửa | 8.320 | 7.704 | 2.204 | 88.900 | 195,9 |
| Chuyển hai phần ba | 8.427 | 7.802 | 2.302 | 85.566 | 197,0 |
| Chuyển hết | 8.640 | 8.000 | 2.500 | 79.383 | 198,5 |

#### Bước 3 - Kiểm tra độ bền bằng cầu tuyến tính cùng co giãn -3 tại giá 8.000

$Q = 100.000 \times (1 - 3 \times (P - 8.000)/8.000)$

| Phương án | Lượng (chai) | Lãi đóng góp (triệu) |
|---|---|---|
| Tự chịu hết | 100.000 | 190,7 |
| Chuyển một nửa | 88.000 | **193,9** |
| Chuyển hai phần ba | 84.000 | 193,4 |
| Chuyển hết | 76.000 | 190,0 |

Giá tối ưu theo mô hình tuyến tính khoảng 8.303 đồng (+3,8%), tức chuyển chừng một nửa thuế.

**So sánh**: mô hình co giãn không đổi ủng hộ chuyển hết; mô hình tuyến tính ủng hộ chuyển một nửa. Phương án **chuyển một nửa (8.320)** gần tốt nhất ở cả hai (195,9 và 193,9), là lựa chọn "bền" khi chưa biết dạng đường cầu.

#### Bước 4 - Phương án giảm đường xuống không quá 5g/100ml

Giả định chi phí biến đổi tăng 200 đồng/chai và giá giữ 8.000. Lãi/chai $= 2.300$.

| Cầu giảm do đổi vị | Lãi đóng góp (triệu) |
|---|---|
| 0% | 230,0 |
| 5% | 218,5 |
| 10% | 207,0 |

Điểm hòa so với phương án chịu thuế tốt nhất (khoảng 194-198 triệu): cầu giảm do đổi vị khoảng **14-16%**. Nếu thử nếm cho thấy mất dưới mức này thì đổi công thức có lợi hơn (chưa tính chi phí R&D, đăng ký lại, bao bì).

#### Bước 5 - Năm 2028 (thuế 10%)

| Phương án | Co giãn không đổi (triệu) | Tuyến tính (triệu) |
|---|---|---|
| Tự chịu hết | 177,3 | 177,3 |
| Chuyển một nửa (8.400) | 184,5 | 181,6 |
| Chuyển hết (8.800) | 187,8 | 175,0 |

#### Diễn giải kinh doanh

- Mọi phương án chịu thuế đều thấp hơn mức 250 triệu hiện tại: lãi giảm khoảng một phần năm đến một phần tư năm 2027. Cần xem lại kế hoạch vay vốn và trả nợ dựa trên dòng tiền mới.
- Sản lượng dự kiến giảm 11-24% với các phương án tăng giá: đặt bao bì, nguyên liệu và ca sản xuất theo lượng mới, không theo lượng 2026.

#### Bài học và hành động

1. Quý trước khi thuế có hiệu lực: thử giá tăng ở một khu vực để đo $E$ thật.
2. Song song thử công thức ít đường với người tiêu dùng.
3. Cập nhật hợp đồng phân phối về cách điều chỉnh giá khi thuế đổi.

### 3.6. Bảng tổng hợp bài học

| Case | Bản chất | Đã đo được gì | Bài học chính |
|---|---|---|---|
| Amazon e-book | Thành công trong lập luận | $E$ khoảng -1,35 (midpoint) | Chi phí biên gần 0 thì nhắm vùng doanh thu cực đại; xét kênh khác |
| J.C. Penney | Thất bại | Đường cầu dịch chuyển | Co giãn không dự báo được khi đổi cả cách định giá |
| Netflix | Phản ứng bất lợi | Co giãn biểu kiến, không phải PED | Số thuê bao ròng che mất khách rời |
| Cà phê Ngõ Xanh | SME, giả định | $E$ khoảng -1,5; XED khoảng -1 | Đối chứng và bán kèm đổi quyết định |
| Trà Nhà Lá | SME, giả định | Chuyển giá phụ thuộc dạng cầu | Chọn phương án bền ở nhiều mô hình |

---

## IV. Ứng dụng cho SME

### 4.1. Quy trình 7 bước

```
 1. Xác định quyết định (tăng giá? khuyến mãi? ra size mới?)
        │
 2. Tính biên đóng góp m và sản lượng hòa vốn g* = -δ/(m+δ)
        │
 3. Đoán định tính co giãn theo bảng 1.5 -> g* có thực tế không?
        │
 4. Thiết kế thử nghiệm có đối chứng, đổi một biến
        │
 5. Ước lượng E (midpoint / log-log), đo cả sản phẩm bán kèm
        │
 6. Tính lợi nhuận cả giỏ hàng ở vài mức giá; chọn vùng đỉnh
        │
 7. Triển khai, theo dõi 3 tháng, đo lại (co giãn dài hạn lớn hơn)
```

### 4.2. Bảng quyết định theo vùng co giãn

| Tình huống đo được | Giá | Sản lượng, tồn kho | Marketing |
|---|---|---|---|
| $\lvert E \rvert < 1$ | Thử tăng từng bước 3-5% | Lượng ổn định, dự trữ dễ hơn | Giữ chất lượng, tránh khuyến mãi tràn lan |
| $\lvert E \rvert$ quanh 1-2 | Chỉ đổi khi $g^{*}$ cho phép | Dự phòng biến động theo giá | Tăng khác biệt hóa |
| $\lvert E \rvert > 2$, biên dày | Khuyến mãi có thể sinh lời | Chuẩn bị đủ hàng trước đợt giảm giá | Phân khúc giá: giờ thấp điểm, sinh viên |
| $\lvert E \rvert > 2$, biên mỏng | Không chạy đua giá | Giảm chi phí biến đổi trước | Chuyển sang phân khúc ít nhạy giá |

### 4.3. Liên kết với các quyết định khác

#### Sản lượng và tồn kho

Mỗi thay đổi giá làm đổi nhu cầu, nên phải cập nhật dự báo ([07-forecasting.md](../6-operations-management/07-forecasting.md)) và điểm đặt hàng lại. Đợt giảm giá 10% với $E = -3$ làm cầu tăng khoảng 30% (xấp xỉ tuyến tính): hết hàng giữa chừng vừa mất doanh thu vừa làm sai số đo co giãn.

#### Vay vốn

- Khuyến mãi tăng sản lượng cần vốn lưu động tạm thời cho hàng tồn và công nợ. Tính lãi vay vào lợi nhuận của đợt khuyến mãi ([06-working-capital-management.md](../3-financial-management/06-working-capital-management.md)).
- Hàng giá trị lớn mua trả góp (xe, nội thất, thiết bị) nhạy với lãi suất: lãi vay tăng giống như giá tăng đối với người mua. Khi lập kịch bản, thử cầu giảm theo nhiều mức, không dùng một con số cố định.

#### Tỷ giá và nhập khẩu

Đo bằng **tỷ lệ chuyển tỷ giá vào giá** (exchange rate pass-through). Ví dụ (giả định minh họa): tỷ giá tăng 4%, hàng nhập chiếm 70% chi phí biến đổi, nên chi phí biến đổi tăng 2,8%.

| Mô hình cầu | Giá tối ưu | Lượng bán |
|---|---|---|
| Co giãn không đổi $E = -2{,}5$ | Tăng 2,8% | Giảm khoảng 6,7% |
| Tuyến tính | Tăng khoảng một nửa mức tăng chi phí tính bằng tiền | Giảm ít hơn, lãi/đơn vị bị ép |

Hành động: ghi điều khoản điều chỉnh giá theo tỷ giá, cân nhắc phòng ngừa rủi ro, tìm nguồn thay thế trong nước.

#### Xuất khẩu

Người mua nước ngoài có nhiều nhà cung cấp thay thế nên cầu với **một** nhà xuất khẩu nhỏ thường rất co giãn: giảm giá ngoại tệ nhờ tỷ giá có thể lấy đơn hàng, nhưng đối thủ cùng nước cũng được lợi. Ở cấp quốc gia, điều kiện Marshall-Lerner nói phá giá cải thiện cán cân thương mại khi tổng trị tuyệt đối co giãn cầu xuất khẩu và nhập khẩu lớn hơn 1.

### 4.4. Phân biệt giá theo co giãn

Một mức giá cho mọi người thường bỏ phí tiền ở nhóm ít nhạy giá và mất khách ở nhóm nhạy giá. Nếu tách được hai nhóm, định giá mỗi nhóm theo Lerner.

Ví dụ (giả định minh họa), chi phí biến đổi 20.000:

| Nhóm | $\lvert E \rvert$ | Giá tối ưu | Cách tách hợp lý |
|---|---|---|---|
| Khách văn phòng giờ cao điểm | 2 | 40.000 | Giá chuẩn |
| Sinh viên giờ thấp điểm | 4 | khoảng 26.700 | Thẻ sinh viên, khung 14-16h |

Điều kiện: nhận diện được nhóm, khó bán lại giữa các nhóm, khách thấy công bằng và phù hợp quy định cạnh tranh, bảo vệ người tiêu dùng hiện hành.

### 4.5. Các sai lầm thường gặp

| Sai lầm | Hậu quả | Cách đúng |
|---|---|---|
| Nhầm co giãn với độ dốc | Kết luận sai khi so sản phẩm | Dùng phần trăm |
| Tối đa hóa doanh thu thay vì lợi nhuận | Giảm giá quá tay | Tính biên đóng góp |
| So trước - sau không đối chứng | Gán mùa vụ cho giá | Dùng nhóm đối chứng |
| Bỏ ngày hết hàng khỏi ghi chép | Ước thấp co giãn | Đánh dấu và loại ngày đó |
| Lấy co giãn ngành áp cho quán mình | Tăng giá quá mức | Đo ở cấp doanh nghiệp |
| Chỉ đo tuần đầu | Đo cả hiệu ứng tích trữ hoặc sốc | Đo đủ chu kỳ mua |
| Ngoại suy ra ngoài vùng giá đã thử | Giá "tối ưu" ảo | Đi từng bước |
| Quên sản phẩm bán kèm | Lãi giỏ hàng giảm | Tính XED |
| Tin con số không có sai số | Tự tin thái quá | Báo cáo khoảng, thử nhiều mô hình |

---

## V. Tools & Templates

### 5.1. Công cụ

| Công cụ | Dùng cho | Ghi chú |
|---|---|---|
| Excel / Google Sheets | Midpoint, LINEST, LOGEST, bảng giá - lợi nhuận | Đủ cho đa số SME |
| Dữ liệu POS (KiotViet, Sapo, iPOS...) | Xuất lượng bán theo ngày, SKU, giá thực thu | Kiểm tra khả năng xuất dữ liệu của gói đang dùng |
| Python (pandas, statsmodels) | Hồi quy nhiều biến, nhiều SKU | Miễn phí |
| R | Phân tích thống kê, mô hình cầu | Miễn phí |
| Google Forms | Khảo sát mức giá chấp nhận | Miễn phí, chỉ tham khảo |

### 5.2. Mẫu sổ thử nghiệm giá

| Ngày | Cửa hàng | Nhóm (thử/đối chứng) | SKU | Giá niêm yết | Giá thực thu | Lượng | Hết hàng? | KM | Lễ/mưa | Giá đối thủ |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

### 5.3. Công thức Excel / Google Sheets

Giả sử cột A là giá, cột B là lượng.

```
Midpoint (P1=A2, Q1=B2, P2=A3, Q2=B3):
  =((B3-B2)/AVERAGE(B2,B3)) / ((A3-A2)/AVERAGE(A2,A3))

Hệ số góc và chặn của cầu tuyến tính:
  =SLOPE(B2:B6, A2:A6)        =INTERCEPT(B2:B6, A2:A6)

Độ co giãn log-log (tạo cột C = LN(A), cột D = LN(B)):
  =SLOPE(D2:D6, C2:C6)

Sai số chuẩn:
  =INDEX(LINEST(D2:D6, C2:C6, TRUE, TRUE), 2, 1)

Giá tối ưu cầu tuyến tính (chi phí biến đổi ở F1, chặn H1, góc H2 âm):
  =(H1/ABS(H2) + F1)/2

Sản lượng hòa vốn khi đổi giá (m ở F2, tỷ lệ đổi giá ở F3):
  =-F3/(F2+F3)
```

### 5.4. Đoạn Python tối thiểu

```python
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

df = pd.read_csv("price_test.csv")        # cột: price, qty, promo, weekend, stockout
df = df[(df.stockout == 0) & (df.qty > 0)]

model = smf.ols("np.log(qty) ~ np.log(price) + promo + weekend", data=df).fit()
print(model.params["np.log(price)"])      # độ co giãn
print(model.conf_int().loc["np.log(price)"])  # khoảng tin cậy 95%
```

### 5.5. Mẫu báo cáo một trang cho chủ doanh nghiệp

| Mục | Nội dung điền |
|---|---|
| Câu hỏi | Ví dụ: tăng giá SKU X thêm 5%? |
| Biên đóng góp, $g^{*}$ | |
| Thiết kế thử nghiệm | Nơi, thời gian, đối chứng |
| $E$ ước lượng và khoảng | |
| Tác động sản phẩm bán kèm | |
| Lợi nhuận 3 kịch bản (thấp/giữa/cao) | |
| Quyết định và ngưỡng đảo ngược | Ví dụ: nếu lượng giảm quá 8% sau 4 tuần thì quay lại giá cũ |

---

## VI. Bài tập thực hành

### 6.1. Đề bài

**Bài 1.** Giá áo thun tăng từ 100.000 lên 120.000 đồng, lượng bán giảm từ 500 xuống 350 áo/tháng. Tính co giãn midpoint và nhận xét doanh thu.

**Bài 2.** Biên đóng góp 30%. Muốn giảm giá 10%. Lượng bán phải tăng bao nhiêu để lãi không đổi?

**Bài 3.** Chi phí biến đổi 50.000 đồng, co giãn ước tính -2,5 (không đổi). Giá tối ưu và chỉ số Lerner là bao nhiêu?

**Bài 4.** Cầu $Q = 800 - 10P$ (P nghìn đồng), chi phí biến đổi 20 nghìn. Tìm giá tối ưu, lượng, lãi đóng góp và co giãn tại đó.

**Bài 5.** $E_s = 0{,}5$, $E_d = -2$. Thuế thêm 1.000 đồng/sản phẩm. Người mua chịu bao nhiêu?

**Bài 6.** Quán A giảm giá bún từ 40.000 còn 36.000: lượng từ 1.000 lên 1.150 tô. Quán đối chứng cùng kỳ tăng 5%. Chi phí biến đổi 18.000. Quán có nên giữ giá mới? (Bỏ qua bán kèm.)

**Bài 7.** Thu nhập khách hàng giảm 4%, sản phẩm có $E_I = 1{,}8$; cùng lúc đối thủ giảm giá 5% và $E_{xy} = 0{,}6$. Ước lượng thay đổi cầu.

### 6.2. Đáp án

**Bài 1.** %Q $= -150/425 = -35{,}3\%$; %P $= 20/110 = 18{,}2\%$; $E = -1{,}94$. Doanh thu từ 50 triệu còn 42 triệu (-16%), đúng quy tắc cầu co giãn.

**Bài 2.** $g^{*} = 0{,}1/(0{,}3 - 0{,}1) = +50\%$. Cần $\lvert E \rvert$ khoảng 5.

**Bài 3.** $P^{*} = 50.000 \times 2{,}5/1{,}5 \approx 83.333$ đồng; Lerner $= 1/2{,}5 = 0{,}4$.

**Bài 4.** $a/b = 80$; $P^{*} = (80 + 20)/2 = 50$; $Q = 300$; lãi $= 30 \times 300 = 9.000$ nghìn (9 triệu); $E = -10 \times 50/300 = -1{,}67$. Kiểm tra Lerner: $(50-20)/50 = 0{,}6 = 1/1{,}67$.

**Bài 5.** Người mua chịu $0{,}5/2{,}5 = 20\%$, tức 200 đồng; người bán chịu 800 đồng.

**Bài 6.** Tác động giá: $(1.150/1.000)/1{,}05 - 1 = +9{,}52\%$. Lượng nếu quy về cùng nền: $1.095$ tô. Lãi cũ: $22.000 \times 1.000 = 22$ triệu. Lãi mới: $18.000 \times 1.095 \approx 19{,}7$ triệu. Cần tăng $22/18 - 1 = 22{,}2\%$ mới hòa. **Không giữ giá mới** (trừ khi bán kèm hoặc giá trị khách dài hạn bù được).

**Bài 7.** Thu nhập: $1{,}8 \times (-4\%) = -7{,}2\%$. Đối thủ: $0{,}6 \times (-5\%) = -3{,}0\%$. Tổng xấp xỉ **-10,2%** (cộng tuyến tính là gần đúng cho thay đổi nhỏ).

---

## PHỤ LỤC: CHECKLIST ĐỘ CO GIÃN TỔNG HỢP

### Trước khi đổi giá

- □ Đã tính chi phí biến đổi đơn vị và biên đóng góp
- □ Đã tính sản lượng hòa vốn $g^{*}$
- □ Đã xét hàng thay thế, tỷ trọng ngân sách, thời gian, chi phí chuyển đổi
- □ Đã phân biệt co giãn của ngành và của doanh nghiệp mình
- □ Đã đặt ngưỡng đảo ngược quyết định

### Khi thử nghiệm và ước lượng

- □ Có nhóm đối chứng, chỉ đổi một biến
- □ Đủ thời gian, bao trùm chu kỳ mua
- □ Ghi ngày hết hàng, khuyến mãi, lễ, giá đối thủ
- □ Dùng midpoint hoặc log khi thay đổi giá lớn
- □ Báo cáo sai số hoặc khoảng tin cậy
- □ Không ngoại suy xa vùng giá đã thử

### Khi quyết định

- □ Tối đa hóa lợi nhuận, không phải doanh thu
- □ Đã tính sản phẩm bán kèm và ăn thịt lẫn nhau
- □ Đã cập nhật dự báo, tồn kho, công suất, vốn lưu động
- □ Đã thử kịch bản thuế, tỷ giá, thu nhập
- □ Đã đối chiếu văn bản thuế hiện hành
- □ Lên lịch đo lại sau 3 tháng

### Bảng công thức tổng hợp

| Chỉ số | Công thức | Diễn giải |
|---|---|---|
| PED | $E_d = \%\Delta Q_d / \%\Delta P$ | Phản ứng của cầu với giá |
| Midpoint | $\dfrac{\Delta Q / \bar{Q}}{\Delta P / \bar{P}}$ | Đối xứng giữa hai điểm |
| Co giãn điểm | $(dQ/dP) \times (P/Q)$ | Tại một mức giá |
| Log | $\ln(Q_2/Q_1) / \ln(P_2/P_1)$ | Co giãn không đổi trên đoạn |
| PES | $E_s = \%\Delta Q_s / \%\Delta P$ | Phản ứng của cung |
| YED | $E_I = \%\Delta Q / \%\Delta I$ | Dấu cho biết loại hàng |
| XED | $E_{xy} = \%\Delta Q_x / \%\Delta P_y$ | Dương: thay thế; âm: bổ sung |
| Doanh thu biên | $MR = P(1 - 1/\lvert E \rvert)$ | Nối co giãn với doanh thu |
| Hòa vốn đổi giá | $g^{*} = -\delta/(m + \delta)$ | Lượng cần đổi để lãi không đổi |
| Lerner | $(P - MC)/P = 1/\lvert E \rvert$ | Sức mạnh định giá |
| Giá tối ưu (co giãn không đổi) | $P^{*} = MC \cdot \lvert E \rvert/(\lvert E \rvert - 1)$ | Chỉ khi $\lvert E \rvert > 1$ |
| Giá tối ưu (tuyến tính) | $P^{*} = (a/b + c)/2$ | $Q = a - bP$ |
| Gánh thuế người mua | $E_s/(E_s + \lvert E_d \rvert)$ | Thị trường cạnh tranh, thuế nhỏ |

---

*Tài liệu tham khảo: Alfred Marshall, Principles of Economics (1890); Abba Lerner, "The Concept of Monopoly and the Measurement of Monopoly Power" (1934); R. G. D. Allen, "The Concept of Arc Elasticity of Demand" (1934); Bijmolt, van Heerde, Pieters, Journal of Marketing Research (2005); Andreyeva, Long, Brownell, American Journal of Public Health (2010); Gallet và List, Health Economics (2003); J.C. Penney Form 10-K (2012); Netflix Form 8-K và 10-Q/A (2011); Luật Thuế tiêu thụ đặc biệt 66/2025/QH15; Nghị quyết 204/2025/QH15; Cục Thống kê Việt Nam. Số liệu tra cứu tháng 12/2026; thuế và quy định cần đối chiếu văn bản hiện hành.*
