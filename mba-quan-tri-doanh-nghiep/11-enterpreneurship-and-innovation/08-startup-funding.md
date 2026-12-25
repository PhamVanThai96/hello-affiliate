# 08. Gọi vốn khởi nghiệp (Startup Funding) - Bán một phần tương lai để mua thời gian, với cái giá phải hiểu cho rõ

> **Mục tiêu**: Hiểu vốn khởi nghiệp là gì, có những nguồn và vòng gọi vốn nào, định giá và pha loãng vận hành ra sao, đọc được các điều khoản then chốt (liquidation preference, anti-dilution, SAFE/convertible note, term sheet), tự tính được cap table, runway và tiền founder nhận khi bán công ty bằng mã Python đã chạy, nắm bối cảnh Việt Nam (hệ sinh thái, chính sách, giới hạn pháp lý cần luật sư đối chiếu) và biết khi nào **không** nên gọi vốn mạo hiểm.

**Liên kết trong thư mục này**: bằng chứng nhu cầu trước khi xin tiền nằm ở [05 Product-Market Fit](./05-product-market-fit.md); khi vốn cạn mà chưa có PMF thì xem [07 Pivot](./07-pivot.md); vòng thử nghiệm rẻ để chứng minh giả thuyết ở [01 Lean Startup](./01-lean-startup.md) và [04 MVP](./04-mvp-minimum-viable-product.md); thực nghiệm tăng trưởng sau PMF ở [06 Growth Hacking](./06-growth-hacking.md). Cổ phần, thỏa thuận cổ đông, chuyển nhượng vốn theo luật: [9/02 Luật Doanh nghiệp](../9-business-law-and-ethics/02-corporate-law.md); bản quyền/IP gắn với tài sản góp vốn: [9/03 Sở hữu trí tuệ](../9-business-law-and-ethics/03-intellectual-property.md). Định giá, NPV, cấu trúc vốn, M&A: thư mục `3-financial-management`. Chỉ số cho nhà đầu tư và dashboard: [10/09 KPI Dashboard](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md). Không chép lại các nội dung đó ở đây.

> **Lưu ý quan trọng**:
> - Mọi con số "giả lập" gắn nhãn *giả định minh họa*; mã Python bên dưới **đã chạy** (interpreter có numpy/pandas/scipy; các ví dụ ở đây chỉ dùng thư viện chuẩn) và kết quả in ra là kết quả thật của mã.
> - Số liệu thị trường/pháp lý lấy từ nguồn công khai tra được (tháng 12/2026), có ghi nguồn; những chỗ chưa mở được văn bản gốc được đánh dấu **"cần đối chiếu"**.
> - Đây là tài liệu học tập, **không phải tư vấn đầu tư, tài chính hay pháp lý**. Trước khi ký bất kỳ văn bản gọi vốn nào, hãy hỏi luật sư có kinh nghiệm về đầu tư mạo hiểm.

---

## MỤC LỤC

- I. Khái niệm & Lý thuyết (vấn đề kinh doanh, lịch sử, nguồn vốn, các vòng, thuật ngữ)
- II. Chi tiết từng thành phần (định giá, cap table & pha loãng, ESOP & vesting, liquidation preference, anti-dilution, convertible note & SAFE, term sheet, quy trình, runway/burn, chỉ số VC, phê bình, bối cảnh Việt Nam & pháp lý)
- III. Case Studies thực tế (Facebook 2004-05; Sky Mavis 2021; WeWork 2019; SME giả định "NôngSố" qua 3 vòng; down round và điều khoản bất lợi)
- IV. Ứng dụng cho SME
- V. Tools & Templates
- VI. Bài tập thực hành (có đáp án)
- PHỤ LỤC: Checklist & bảng công thức tổng hợp

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà gọi vốn giải quyết

Startup là doanh nghiệp được thiết kế để **tăng trưởng rất nhanh trong điều kiện bất định cực lớn**. Hai đặc điểm đó tạo ra một nghịch lý tài chính:

1. **Cần tiền trước khi có doanh thu** (xây sản phẩm, thuê kỹ sư, mua khách hàng), nên không thể chỉ sống bằng dòng tiền tự thân.
2. **Rất khó vay**: ngân hàng cho vay dựa trên dòng tiền và tài sản thế chấp, còn startup chưa có cả hai; lãi suất vay lại là chi phí cố định, rủi ro nếu doanh thu chưa tới.

Giải pháp phổ biến là **vốn chủ sở hữu (equity)**: nhà đầu tư đưa tiền, nhận một phần công ty, và chỉ có lãi nếu công ty thành công. Đổi lại, founder **mất một phần sở hữu, một phần quyền kiểm soát, và chịu áp lực tăng trưởng**. Cho nên câu hỏi đúng không phải "làm sao gọi được vốn?", mà là:

> "Tôi đang bán bao nhiêu phần trăm tương lai của mình, cho ai, với điều khoản nào, để mua được bao nhiêu tháng sống và bao nhiêu bằng chứng (PMF, doanh thu) cho vòng sau?"

Tài liệu này dạy bạn tính được câu trả lời đó bằng con số, không bằng cảm tính.

### 1.2. Nguồn gốc và những điều cần biết về lịch sử

| Mốc | Nội dung | Ghi chú nguồn |
|---|---|---|
| 1946 | Georges Doriot và cộng sự lập American Research and Development Corp. (ARDC), thường được xem là quỹ đầu tư mạo hiểm "hiện đại" đầu tiên, với mô hình quỹ đóng đầu tư vào công ty công nghệ non trẻ | Nhiều tài liệu lịch sử VC; chưa mở nguồn gốc trong lần tra cứu này, coi là kiến thức nền |
| 2013 | Y Combinator giới thiệu **SAFE** (Simple Agreement for Future Equity), do Carolynn Levy tạo ra, nhằm thay thế convertible note vốn nhiều thủ tục và có lãi suất/ngày đáo hạn | YC, [ycombinator.com/safe](https://www.ycombinator.com/safe/); [YC SAFE User Guide](https://bookface-static.ycombinator.com/assets/ycdc/SAFE%20User%20Guide-a47c6588327d73aa2799e61ed7c2cae9f1a0ee9acfa9c43b62039dc06e715832.pdf) |
| 2018 | YC đổi sang **post-money SAFE**: tỷ lệ sở hữu của nhà đầu tư SAFE được cố định tại thời điểm ký (đo sau khi cộng tiền các SAFE nhưng trước tiền vòng giá mới) | YC User Guide, như trên |
| 2021 | YC ngừng mẫu SAFE vừa có cap vừa có discount (một số hợp đồng thực tế vẫn dùng cả hai) | Stripe/YC tóm tắt; cần đối chiếu mẫu hiện hành |
| 2015 | Paul Graham viết "Default Alive or Default Dead?": startup có đạt lợi nhuận trước khi hết tiền không nếu chi phí giữ nguyên và doanh thu tăng theo đà hiện tại | [paulgraham.com/aord.html](https://paulgraham.com/aord.html) (đã đọc trích đoạn, chưa đọc toàn văn) |

**Vì sao phải biết lịch sử?** Vì gần như mọi điều khoản trong term sheet hiện nay là **giải pháp cho một xung đột lợi ích cụ thể** giữa founder và nhà đầu tư: nhà đầu tư lo bị pha loãng khi vòng sau định giá thấp (anti-dilution), lo founder bỏ đi sau khi nhận cổ phần (vesting), lo mất tiền trước khi founder được chia (liquidation preference). Hiểu xung đột thì không cần học thuộc điều khoản.

### 1.3. Bản đồ các nguồn vốn

| Nguồn | Quy mô điển hình | Nhận gì | Ưu | Nhược | Phù hợp khi |
|---|---|---|---|---|---|
| **Bootstrapping** (tự thân) | Doanh thu tự có + tiền tiết kiệm | Không bán cổ phần | Giữ 100% quyền kiểm soát, kỷ luật chi tiêu | Tăng trưởng chậm hơn, rủi ro cá nhân | Mô hình có lãi sớm (dịch vụ, SaaS nhỏ, F&B, thương mại) |
| **F&F** (gia đình, bạn bè) | Vài chục triệu - vài trăm triệu VND (giả định) | Cổ phần hoặc vay | Nhanh, tin cậy cá nhân | Rủi ro quan hệ, hồ sơ pháp lý sơ sài | Giai đoạn ý tưởng/MVP |
| **Angel** | Từ vài trăm triệu đến vài tỷ VND (tùy thị trường) | Cổ phần hoặc SAFE/note | Mentor, mạng lưới | Có thể không có vốn cho vòng sau | Có MVP và dấu hiệu nhu cầu |
| **Quỹ VC** | Seed đến Series A+ | Cổ phần ưu đãi + quyền | Vốn lớn, uy tín, hỗ trợ vòng sau | Điều khoản chặt, kỳ vọng thoát vốn lớn | Thị trường lớn, tăng trưởng nhanh |
| **Accelerator / Incubator** | Vốn nhỏ + chương trình 3-6 tháng | Cổ phần nhỏ (nhiều chương trình lấy vài %) | Mentor, kết nối, demo day | Cạnh tranh để vào, mất cổ phần sớm | Founder lần đầu cần cộng đồng |
| **Crowdfunding** (reward/equity) | Tùy nền tảng | Sản phẩm trước (reward) hoặc cổ phần (equity) | Kiểm chứng nhu cầu, marketing | Phụ thuộc chiến dịch, pháp lý equity crowdfunding phức tạp | Sản phẩm phần cứng/tiêu dùng cần pre-order |
| **Vay ngân hàng / quỹ hỗ trợ DNNVV** | Theo tài sản/ dòng tiền / chương trình | Nợ, không mất cổ phần | Không pha loãng | Cần tài sản đảm bảo hoặc doanh thu, áp lực trả nợ | Có dòng tiền ổn định (SME truyền thống) |
| **Tài trợ / grant** | Tùy chương trình | Thường không cần hoàn trả/không lấy cổ phần | Rẻ nhất nếu đạt điều kiện | Thủ tục, báo cáo, mục tiêu chương trình có thể lệch mục tiêu kinh doanh | Dự án R&D, tác động xã hội, công nghệ |
| **Vốn chiến lược / Corporate VC** | Tùy tập đoàn | Cổ phần, đôi khi kèm hợp đồng thương mại | Kênh phân phối, hạ tầng | Xung đột lợi ích, có thể làm các nhà đầu tư khác ngại, bị ràng buộc đối tác | Công nghệ bổ trợ ngành của tập đoàn |

> Gọi vốn mạo hiểm **không phải** cấp độ "cao hơn" của bootstrapping. Đó là **hai mô hình kinh doanh khác nhau** (xem 1.5).

### 1.4. Các vòng gọi vốn (tên gọi thị trường, không phải luật)

| Vòng | Mục đích | Bằng chứng nhà đầu tư thường cần | Công cụ phổ biến | Kích cỡ, định giá |
|---|---|---|---|---|
| **Pre-seed** | Biến ý tưởng thành MVP, tìm tín hiệu nhu cầu | Đội ngũ, vấn đề rõ, chứng cứ ban đầu từ phỏng vấn/MVP | SAFE, convertible note, cổ phần phổ thông | Rất nhỏ so với vòng sau; khác nhau mạnh theo thị trường |
| **Seed** | Chứng minh PMF sơ bộ, tuyển đội đầu | Doanh thu/người dùng đầu tiên, retention ban đầu | SAFE/note hoặc cổ phần ưu đãi vòng giá | Tùy thị trường |
| **Series A** | Nhân rộng mô hình đã chứng minh | PMF rõ, unit economics có xu hướng tốt, kênh tăng trưởng lặp lại | Cổ phần ưu đãi (preferred), term sheet đầy đủ | Lớn hơn seed nhiều lần |
| **Series B, C, ...** | Mở rộng thị trường/sản phẩm, M&A | Doanh thu lớn, đường tới lợi nhuận | Preferred stock, có thể thêm nợ | Phụ thuộc chu kỳ thị trường |
| **Bridge round** | Nối dài runway giữa 2 vòng | Thường từ nhà đầu tư cũ | Note/SAFE | Nhỏ hơn vòng chính |
| **Pre-IPO / IPO / M&A** | Thanh khoản | Doanh thu, lợi nhuận hoặc vị thế chiến lược | - | - |

Không có chuẩn số tiền "đúng" cho từng vòng; thị trường VN, Đông Nam Á và Mỹ khác nhau, và thay đổi theo chu kỳ. Nên tra dữ liệu mới nhất từ báo cáo thị trường (xem 2.12), đừng dùng bảng cố định.

### 1.5. Khi nào KHÔNG nên gọi vốn mạo hiểm

Quỹ VC kiếm tiền theo **luật lũy thừa (power law)**: phần lớn khoản đầu tư thua hoặc hòa, một vài khoản thắng rất lớn bù lại cả danh mục. Hệ quả logic:

- VC cần mỗi khoản đầu tư **có khả năng** tạo kết quả lớn (thường nghĩ tới bội số rất cao), nên họ chỉ quan tâm thị trường đủ lớn. Một doanh nghiệp tốt, có lãi 3-5 tỷ VND/năm nhưng không thể thành tỷ đô vẫn có thể **không phải khách hàng của VC**, và điều đó không có gì sai.
- Nếu bạn nhận vốn VC rồi chỉ tăng trưởng vừa phải, mô hình của quỹ không lời nhưng bạn vẫn có nghĩa vụ điều khoản (liquidation preference, quyền veto), tức rủi ro **"bị kẹt giữa"**.

Quy tắc kiểm tra nhanh:

| Câu hỏi | Nếu "có" thì nghiêng về VC | Nếu "không" thì cân nhắc |
|---|---|---|
| Thị trường đủ lớn để một công ty chiếm phần đáng kể, tạo doanh thu rất lớn? | Có | Bootstrapping, vay, grant |
| Tốc độ tăng trưởng quyết định ai thắng (hiệu ứng mạng, winner-take-most)? | Có | Tăng trưởng hữu cơ |
| Chi phí lớn trước doanh thu (R&D dài, hạ tầng)? | Có | Doanh thu sớm, tự thân |
| Founder sẵn sàng bán công ty/ IPO sau 5-10 năm? | Có | Doanh nghiệp gia đình/dài hạn |

### 1.6. Bảng thuật ngữ

| Thuật ngữ | Nghĩa |
|---|---|
| Pre-money / Post-money | Định giá công ty **trước / sau** khi nhận tiền vòng này: Post = Pre + tiền đầu tư |
| Cap table (bảng vốn hóa) | Bảng liệt kê ai nắm bao nhiêu cổ phần/quyền chọn/công cụ chuyển đổi |
| Fully diluted | Tổng cổ phần giả định tất cả quyền chọn/công cụ chuyển đổi đã thành cổ phần |
| Pha loãng (dilution) | Tỷ lệ sở hữu giảm khi phát hành cổ phần mới |
| ESOP / Option pool | Quỹ cổ phần/quyền chọn dành cho nhân viên |
| Vesting / Cliff | Lịch "trao dần" cổ phần; cliff là mốc đầu tiên trước đó chưa được gì |
| Preferred / Common | Cổ phần ưu đãi (của nhà đầu tư) / cổ phần phổ thông (founder, nhân viên) |
| Liquidation preference | Quyền được nhận tiền **trước** khi bán/thanh lý công ty |
| Anti-dilution | Cơ chế bù cho nhà đầu tư khi vòng sau (down round) định giá thấp hơn |
| SAFE / Convertible note | Công cụ nhận tiền hôm nay, chuyển thành cổ phần ở vòng giá sau |
| Valuation cap / Discount | Giá trần định giá/ chiết khấu giá khi SAFE hoặc note chuyển đổi |
| Term sheet | Bản thỏa thuận điều khoản sơ bộ (thường không ràng buộc, trừ vài điều khoản như bảo mật, độc quyền) |
| Runway | Số tháng còn sống với tiền hiện có |
| Burn rate | Tốc độ đốt tiền mỗi tháng (gross hoặc net) |
| Down round | Vòng sau định giá thấp hơn vòng trước |
| Drag-along / Tag-along | Quyền "kéo theo" / "đi cùng" khi bán công ty |

---

## II. Chi tiết từng thành phần

### 2.1. Định giá khởi nghiệp

#### 2.1.1. Vì sao định giá startup khó, và công thức nền

Với doanh nghiệp trưởng thành, ta chiết khấu dòng tiền (DCF, xem `3-financial-management`). Với startup chưa có dòng tiền, dự phóng 5 năm vô cùng nhạy với giả định; đổi nhẹ giả định tăng trưởng thì ra con số khác nhau hàng chục lần. Nên thực tế, định giá seed/Series A là **kết quả đàm phán** giữa cung (bao nhiêu vốn quỹ cần đặt) và cầu (founder có lựa chọn nào khác), được "hợp lý hóa" bằng vài phương pháp ước lượng. Hiểu như vậy để không thần thánh hóa con số.

Công thức nền không đổi:

$$\text{Post-money} = \text{Pre-money} + \text{Tiền đầu tư}, \qquad \text{Tỷ lệ nhà đầu tư} = \frac{\text{Tiền đầu tư}}{\text{Post-money}}$$

**Vì sao nhà đầu tư dùng post-money?** Vì phần trăm sở hữu của họ chỉ phụ thuộc post-money: nếu pre-money 40 tỷ và đầu tư 10 tỷ thì post-money 50 tỷ, họ nắm 10/50 = 20%.

#### 2.1.2. Bốn phương pháp phổ biến

| Phương pháp | Cách làm | Dùng khi | Giới hạn |
|---|---|---|---|
| **Berkus** (Dave Berkus) | Cộng điểm giá trị cho 5 yếu tố: ý tưởng, prototype, đội ngũ, quan hệ chiến lược, doanh thu ban đầu; mỗi yếu tố tối đa một mức tiền | Pre-revenue, rất sớm | Mức tối đa là quy ước, không có cơ sở thống kê chặt; con số gốc thiết kế cho thị trường Mỹ, cần hiệu chỉnh |
| **Scorecard** (Bill Payne) | Lấy trung bình định giá pre-money seed của startup tương tự cùng khu vực, nhân hệ số điều chỉnh theo trọng số (đội ngũ, cơ hội, sản phẩm, cạnh tranh...) | Có dữ liệu so sánh | Phụ thuộc chất lượng dữ liệu "trung bình" |
| **VC method** | Ước tính giá trị thoát vốn, chia cho bội số lợi nhuận kỳ vọng, điều chỉnh theo pha loãng các vòng sau | Có kịch bản thoát vốn | Rất nhạy với giả định exit và MOIC |
| **So sánh (comparables)** | Dùng bội số (doanh thu, ARR) của giao dịch tương tự | Có đủ giao dịch công khai | Thị trường thay đổi theo chu kỳ, bội số nóng/lạnh |

Tên gọi Berkus, Scorecard là của người đề xuất (Dave Berkus, Bill Payne); mức số cụ thể bên dưới là **giả định minh họa**, không phải tiêu chuẩn.

#### 2.1.3. Mã Python (đã chạy): pre/post, Berkus, Scorecard, VC method

```python
# Dinh gia khoi nghiep: pre/post, Berkus, Scorecard, VC method (so lieu gia dinh minh hoa)
def post_money(pre, invest): return pre + invest
def stake(invest, post): return invest / post

# 1) pre/post
pre, inv = 40.0, 10.0           # ty VND
post = post_money(pre, inv)
print("post =", post, "| nha dau tu so huu =", f"{stake(inv, post):.1%}")

# 2) Berkus (5 yeu to, moi yeu to toi da 0.5 trieu USD o phien ban goc; o day tinh theo phan tram muc toi da)
berkus_max = 500_000
berkus = {"y_tuong_co_gia_tri": 0.6, "prototype_giam_rui_ro_ky_thuat": 0.8,
          "doi_ngu_chat_luong": 0.7, "quan_he_chien_luoc": 0.3, "doanh_thu_ban_dau": 0.2}
val_berkus = sum(berkus_max * v for v in berkus.values())
print("Berkus =", f"{val_berkus:,.0f} USD")

# 3) Scorecard: trung binh pre-money vong seed cung khu vuc nhan he so
avg_pre = 3_000_000
w = {"doi_ngu": (0.30, 1.10), "quy_mo_co_hoi": (0.25, 1.00), "san_pham": (0.15, 0.90),
     "canh_tranh": (0.10, 0.80), "marketing_ban_hang": (0.10, 0.90), "can_von_them": (0.05, 1.00), "khac": (0.05, 1.00)}
assert abs(sum(a for a, _ in w.values()) - 1) < 1e-9
factor = sum(a*b for a, b in w.values())
print("he so =", round(factor, 4), "| Scorecard =", f"{avg_pre*factor:,.0f} USD")

# 4) VC method
exit_val = 100_000_000   # gia tri thoat von du kien nam 5
target_moic = 10         # boi so loi nhuan ky vong
invest = 1_000_000
post_vc = exit_val / target_moic            # post-money hom nay neu khong bi pha loang
print("post (chua pha loang) =", f"{post_vc:,.0f}")
retention = (1-0.20)*(1-0.15)               # pha loang du kien 2 vong sau: 20%, 15%
post_adj = exit_val*retention / target_moic
print("retention =", retention, "| post dieu chinh =", f"{post_adj:,.0f}", "| pre =", f"{post_adj-invest:,.0f}",
      "| ty le can nhan =", f"{invest/post_adj:.1%}")
# IRR ngam dinh cua MOIC 10x trong 5 nam
print("IRR ngam dinh =", f"{target_moic**(1/5)-1:.1%}")
```

**Kết quả chạy:**

```text
post = 50.0 | nha dau tu so huu = 20.0%
Berkus = 1,300,000 USD
he so = 0.985 | Scorecard = 2,955,000 USD
post (chua pha loang) = 10,000,000
retention = 0.68 | post dieu chinh = 6,800,000 | pre = 5,800,000 | ty le can nhan = 14.7%
IRR ngam dinh = 58.5%
```

**Diễn giải từng bước**:

1. *Pre/post*: pre 40 tỷ + 10 tỷ = post 50 tỷ, nhà đầu tư 20%.
2. *Berkus*: đạt 60% ý tưởng, 80% prototype, 70% đội ngũ, 30% quan hệ, 20% doanh thu của mức tối đa 0,5 triệu USD mỗi yếu tố: 0,5 x (0,6+0,8+0,7+0,3+0,2) = **1,3 triệu USD**.
3. *Scorecard*: trung bình seed khu vực giả định 3 triệu USD x hệ số 0,985 ≈ **2,955 triệu USD**. Hệ số = tổng (trọng số x điểm so sánh); đội ngũ mạnh (1,10) kéo lên, cạnh tranh gay gắt (0,80) kéo xuống.
4. *VC method*: nhà đầu tư muốn 10x trong 5 năm (IRR ngầm định khoảng 58,5%/năm). Nếu exit 100 triệu USD và bị pha loãng thêm 20% rồi 15% (còn lại 68%), post-money hôm nay chỉ nên là 100 x 0,68 / 10 = **6,8 triệu USD**, pre = 5,8 triệu USD; khoản 1 triệu USD tương ứng cần nắm khoảng 14,7%.
5. **Kết luận**: bốn phương pháp cho khoảng 1,3 - 6,8 triệu USD; **chênh lệch lớn là bình thường**. Dùng chúng để đặt khoảng đàm phán và hiểu giả định ẩn, không phải để tìm "con số đúng".

#### 2.1.4. Phê bình và những bẫy

- **Định giá cao không nhất thiết tốt**: nếu vòng sau không đạt mức định giá tăng thêm, bạn rơi vào down round với các điều khoản bù trừ (xem 2.5, case WeWork và case 3.5).
- **Chạy theo "headline valuation"** bỏ qua điều khoản: một định giá thấp hơn nhưng điều khoản sạch có thể tốt hơn định giá cao kèm participating preference và anti-dilution mạnh.
- Dữ liệu định giá công khai ở VN còn mỏng, nên không nên kỳ vọng "trung bình thị trường" chính xác.

### 2.2. Cap table và pha loãng qua các vòng

#### 2.2.1. Vấn đề và logic

Mỗi vòng phát hành cổ phần mới nên tỷ lệ của mọi người cũ giảm theo tỷ lệ $(1 - \text{tỷ lệ nhà đầu tư mới})$. Nếu vòng seed bán 20%, mọi cổ đông cũ giữ 80% so với trước. Nhiều vòng thì nhân dồn lại:

$$\text{Sở hữu cuối} = \text{Sở hữu đầu} \times \prod_{i}(1 - d_i)$$

trong đó $d_i$ là tỷ lệ pha loãng của vòng i (nhà đầu tư mới + phần pool ESOP bổ sung nếu nằm trong pre-money).

**Option pool shuffle (đẩy pool vào pre-money)**: nhà đầu tư thường yêu cầu **top-up ESOP trước vòng**, tính trong pre-money. Hệ quả: định giá "nhìn" cao, nhưng **pha loãng dồn hết lên cổ đông cũ (founder)**, không chia cho nhà đầu tư mới. Đây là điều hay bị bỏ sót khi so sánh term sheet.

#### 2.2.2. Mã Python (đã chạy): cap table 3 vòng, pool ESOP giữ 10% post-money

Giả định minh họa (đơn vị triệu VND): 3 founder chia 10 triệu cổ phần theo 50/30/20; vòng Angel 3.000 triệu ở pre 12.000; vòng Seed 15.000 ở pre 45.000; vòng Series A 60.000 ở pre 200.000; pool ESOP được bổ sung trong pre-money để luôn bằng 10% post-money.

```python
# Cap table qua 3 vong (giả định minh họa, don vi: trieu VND; co phan: chiec)
def issue_round(holders, name, invest, pre, pool_target):
    """Phat hanh co phan moi cho nha dau tu `name`; top-up ESOP len `pool_target` (% post-money), pool nam TRONG pre-money."""
    post = pre + invest
    pct = invest / post
    T = sum(holders.values())
    esop = holders.get("ESOP", 0.0)
    T_new = (T - esop) / (1 - pct - pool_target)   # tong CP sau vong
    holders[name] = holders.get(name, 0.0) + pct * T_new
    holders["ESOP"] = pool_target * T_new
    return post

holders = {"Founder A": 5_000_000, "Founder B": 3_000_000, "Founder C": 2_000_000}
rounds = [("Angel", 3_000, 12_000), ("Quy Seed", 15_000, 45_000), ("Quy Series A", 60_000, 200_000)]
for name, inv, pre in rounds:
    post = issue_round(holders, name, inv, pre, 0.10)
    T = sum(holders.values())
    print(f"{name}: post={post:,} | " + ", ".join(f"{k} {v/T:.2%}" for k, v in holders.items()))
    assert abs(holders[name]/T - inv/post) < 1e-9          # kiem tra: ty le nha dau tu = inv/post
    assert abs(holders["ESOP"]/T - 0.10) < 1e-9
```

**Kết quả chạy:**

```text
Angel: post=15,000 | Founder A 35.00%, Founder B 21.00%, Founder C 14.00%, Angel 20.00%, ESOP 10.00%
Quy Seed: post=60,000 | Founder A 25.28%, Founder B 15.17%, Founder C 10.11%, Angel 14.44%, ESOP 10.00%, Quy Seed 25.00%
Quy Series A: post=260,000 | Founder A 18.80%, Founder B 11.28%, Founder C 7.52%, Angel 10.74%, ESOP 10.00%, Quy Seed 18.59%, Quy Series A 23.08%
```

**Diễn giải**: tổng ba founder từ 100% xuống còn 18,80 + 11,28 + 7,52 = **37,6%** sau Series A, nghĩa là ba vòng lần lượt "lấy đi" 30; 19,4 và 13 điểm phần trăm sở hữu của nhóm founder (vòng Angel nặng nhất vì cộng cả pool ESOP lần đầu). Không có gì bất thường, miễn là giá trị phần còn lại tăng nhanh hơn tốc độ giảm tỷ lệ. Chi tiết case ở 3.4.

### 2.3. ESOP và vesting 4 năm, cliff 1 năm

**Vấn đề giải quyết (ESOP)**: startup không có tiền trả lương thị trường, nên dùng cổ phần để thu hút và giữ người giỏi. Pool thường lập ở vòng seed/Series A với kích cỡ do thương lượng (bài này dùng 10% post-money là *giả định*); không có con số bắt buộc.

**Vấn đề giải quyết (vesting)**: nhà đầu tư không muốn một founder nhận 30% rồi bỏ đi sau 6 tháng nhưng vẫn giữ 30%. Vesting gắn quyền sở hữu với thời gian làm việc. Mẫu phổ biến: **4 năm, cliff 1 năm**: trong 12 tháng đầu chưa được gì; đến tháng 12 được 25%; sau đó trao dần theo tháng.

$$\text{Vested}(m) = \begin{cases} 0 & m < 12 \\ N \times \min(m, 48)/48 & m \ge 12 \end{cases}$$

Mã đã chạy (cùng file với phần anti-dilution và runway ở 2.5, 2.9):

```python
# Vesting, anti-dilution, runway/burn multiple/default alive. Gia dinh minh hoa.
def vested(shares, months, total_months=48, cliff=12):
    return 0 if months < cliff else shares * min(months, total_months) / total_months
for m in (6, 11, 12, 18, 30, 48, 60):
    v = vested(1_000_000, m)
    print(f"roi sau {m:>2} thang: vested {v:>9,.0f} CP ({v/1_000_000:.1%})")

# Anti-dilution: Series A dau tu 2.000.000 USD gia 1,00 USD/CP; down round 0,50 USD/CP, goi 1.000.000 USD
inv_a, p1, FD_before = 2_000_000, 1.00, 10_000_000     # FD_before da gom 2.000.000 CP cua Series A
shares_a = inv_a / p1
new_money, p2 = 1_000_000, 0.50
new_shares = new_money / p2
wa_cp = p1 * (FD_before + new_money / p1) / (FD_before + new_shares)   # broad-based weighted average
for name, cp in (("khong bao ve", p1), ("weighted average", wa_cp), ("full ratchet", p2)):
    conv = inv_a / cp
    total = FD_before - shares_a + conv + new_shares
    print(f"{name:17s}: CP chuyen doi={cp:.4f} | CP Series A quy doi={conv:>10,.0f} | ty le={conv/total:.2%} | tong CP={total:,.0f}")

# Runway / burn multiple / default alive (VND trieu)
cash, rev0, cost = 3_000.0, 300.0, 560.0
def months_until_cash_out(cash, rev, cost, g, horizon=36):
    for m in range(1, horizon + 1):
        cash += rev - cost
        if cash < 0: return m - 1
        rev *= 1 + g
    return None            # khong het tien trong `horizon` thang
print("runway tinh (khong tang truong) =", round(cash / (cost - rev0), 1), "thang")
for g in (0.0, 0.03, 0.05, 0.08, 0.10):
    r = months_until_cash_out(cash, rev0, cost, g)
    print(f"tang truong {g:.0%}/thang:", f"het tien sau {r} thang" if r is not None else "khong het tien trong 36 thang (default alive trong gia dinh nay)")
print("burn multiple =", round(250.0 * 12 / 1_800.0, 2))
```

**Kết quả chạy:**

```text
roi sau  6 thang: vested         0 CP (0.0%)
roi sau 11 thang: vested         0 CP (0.0%)
roi sau 12 thang: vested   250,000 CP (25.0%)
roi sau 18 thang: vested   375,000 CP (37.5%)
roi sau 30 thang: vested   625,000 CP (62.5%)
roi sau 48 thang: vested 1,000,000 CP (100.0%)
roi sau 60 thang: vested 1,000,000 CP (100.0%)
khong bao ve     : CP chuyen doi=1.0000 | CP Series A quy doi= 2,000,000 | ty le=16.67% | tong CP=12,000,000
weighted average : CP chuyen doi=0.9167 | CP Series A quy doi= 2,181,818 | ty le=17.91% | tong CP=12,181,818
full ratchet     : CP chuyen doi=0.5000 | CP Series A quy doi= 4,000,000 | ty le=28.57% | tong CP=14,000,000
runway tinh (khong tang truong) = 11.5 thang
tang truong 0%/thang: het tien sau 11 thang
tang truong 3%/thang: het tien sau 17 thang
tang truong 5%/thang: khong het tien trong 36 thang (default alive trong gia dinh nay)
tang truong 8%/thang: khong het tien trong 36 thang (default alive trong gia dinh nay)
tang truong 10%/thang: khong het tien trong 36 thang (default alive trong gia dinh nay)
burn multiple = 1.67
```

Đọc phần đầu: rời đi ở tháng 11 mất hết; ở tháng 18 giữ 37,5%; ở tháng 30 giữ 62,5%. Các điều khoản đi kèm cần đọc kỹ: **acceleration** (vesting tăng tốc khi bị mua lại: single trigger/double trigger), "good leaver/bad leaver", và quyền công ty mua lại phần chưa vested với giá danh nghĩa. Đối chiếu với Luật Doanh nghiệp về chuyển nhượng, hạn chế chuyển nhượng và mua lại cổ phần (xem 9/02 mục 2.12-2.13), không hứa điều gì ngoài Điều lệ/thỏa thuận cổ đông mà luật không cho phép (**cần đối chiếu luật sư**).

### 2.4. Liquidation preference (ưu tiên thanh lý)

#### 2.4.1. Vì sao có điều khoản này

Nhà đầu tư bỏ tiền mặt vào công ty, còn founder bỏ công sức và nhận cổ phần phổ thông gần như miễn phí. Nếu công ty bán được giá thấp, nhà đầu tư lo "mất cả chì lẫn chài" trong khi founder vẫn được chia theo tỷ lệ. Liquidation preference đặt quy tắc: **nhà đầu tư được lấy lại (nhân bội số) tiền trước, phần còn lại mới chia cho cổ phần phổ thông**.

| Loại | Cách chia |
|---|---|
| **1x non-participating** | Nhà đầu tư chọn **một trong hai**: lấy lại 1x tiền, hoặc chuyển đổi thành cổ phần phổ thông và chia theo tỷ lệ (chọn cái lớn hơn) |
| **1x participating** | Lấy 1x tiền **và** còn tham gia chia phần còn lại theo tỷ lệ cổ phần ("ăn hai lần") |
| **Participating có trần (cap)** | Như trên nhưng tổng nhận bị chặn ở bội số của tiền đầu tư (vd 3x), vượt đó thì chọn chuyển đổi |
| **Bội số > 1x (vd 2x)** | Thu hồi bội số lớn hơn trước khi chia; thường là dấu hiệu điều khoản bất lợi |
| **Seniority** | *Standard/ pari passu/ stacked*: thứ tự ưu tiên giữa các vòng khi tiền không đủ |

#### 2.4.2. Mã Python (đã chạy): một nhà đầu tư, đầu tư 20.000 triệu để lấy 25%

```python
# Liquidation preference: 1x non-participating vs 1x participating (co/khong cap). Don vi: trieu VND. Gia dinh minh hoa.
def payout(exit_value, invest, own_pct, participating=False, cap_multiple=None):
    """Tra ve (nha dau tu, phan con lai cho cac co dong khac) khi chi co 1 nha dau tu uu tien."""
    if not participating:
        pref = min(exit_value, invest)
        convert = own_pct * exit_value
        inv_get = max(pref, convert)
    else:
        pref = min(exit_value, invest)
        inv_get = pref + own_pct * (exit_value - pref)
        if cap_multiple is not None:
            inv_get = max(min(inv_get, cap_multiple * invest), own_pct * exit_value)
    return inv_get, exit_value - inv_get

invest, own = 20_000, 0.25
print(f"{'Exit':>8} | {'1x non-part':>12} | {'1x part':>10} | {'1x part cap3x':>13} | founder(non/part/cap)")
for ev in (10_000, 20_000, 60_000, 80_000, 200_000, 400_000, 1_000_000):
    a = payout(ev, invest, own)
    b = payout(ev, invest, own, participating=True)
    c = payout(ev, invest, own, participating=True, cap_multiple=3)
    print(f"{ev:>8,} | {a[0]:>12,.0f} | {b[0]:>10,.0f} | {c[0]:>13,.0f} | {a[1]:,.0f}/{b[1]:,.0f}/{c[1]:,.0f}")
# diem chuyen doi non-participating: own*exit = invest
print("Diem chuyen doi non-participating:", invest/own)
```

**Kết quả chạy:**

```text
    Exit |  1x non-part |    1x part | 1x part cap3x | founder(non/part/cap)
  10,000 |       10,000 |     10,000 |        10,000 | 0/0/0
  20,000 |       20,000 |     20,000 |        20,000 | 0/0/0
  60,000 |       20,000 |     30,000 |        30,000 | 40,000/30,000/30,000
  80,000 |       20,000 |     35,000 |        35,000 | 60,000/45,000/45,000
 200,000 |       50,000 |     65,000 |        60,000 | 150,000/135,000/140,000
 400,000 |      100,000 |    115,000 |       100,000 | 300,000/285,000/300,000
1,000,000 |      250,000 |    265,000 |       250,000 | 750,000/735,000/750,000
Diem chuyen doi non-participating: 80000.0
```

**Diễn giải từng bước**:

- Exit 10.000 và 20.000 triệu: dưới hoặc bằng số tiền đầu tư, nhà đầu tư lấy hết, founder 0 (cả ba loại giống nhau).
- Exit 60.000: non-participating: 25% x 60.000 = 15.000 < 20.000, nên chọn lấy 20.000; founder chỉ còn 40.000. Participating: 20.000 + 25% x 40.000 = 30.000; founder chỉ 30.000, **ít hơn 10.000** so với non-participating.
- Exit 80.000 là **điểm chuyển đổi** của non-participating (25% x 80.000 = 20.000): từ đây chuyển đổi có lợi hơn lấy lại 1x.
- Exit 1.000.000 triệu: non-participating nhận 250.000 (đúng 25%); participating nhận 265.000: bội thêm chỉ 15.000 trên 1.000.000, nhưng ở exit nhỏ/vừa thì chênh lệch rất lớn.
- **Kết luận**: liquidation preference ảnh hưởng nhiều nhất ở **kịch bản exit thấp/vừa**, đúng kịch bản phổ biến nhất của startup. Founder hay chỉ nhìn kịch bản "thành công lớn" và bỏ qua kịch bản trung bình. Luôn chạy waterfall trước khi ký.

### 2.5. Anti-dilution (chống pha loãng)

**Vấn đề**: Nhà đầu tư Series A mua với giá 1,00 USD/cổ phần. Nếu vòng sau bán 0,50 USD/cổ phần (down round), phần giá trị họ nắm bị rớt mạnh. Họ yêu cầu cơ chế **điều chỉnh giá chuyển đổi** để bù.

| Cơ chế | Giá chuyển đổi mới | Mức bảo vệ |
|---|---|---|
| Không có | Giữ nguyên | Không |
| **Weighted average (broad-based)** | $CP_2 = CP_1 \times \frac{A + B}{A + C}$ với A = cổ phần fully diluted trước vòng, B = số cổ phần mà tiền vòng mới sẽ mua ở giá cũ, C = số cổ phần thực phát hành | Trung bình, phổ biến |
| **Full ratchet** | $CP_2$ = giá vòng mới | Rất mạnh với nhà đầu tư, rất bất lợi cho founder |

Mã đã chạy ở file `c5_misc` (phần giữa), kết quả (nằm trong output ở 2.3): với down round 0,50 USD, Series A 2.000.000 USD ban đầu 16,67% sẽ thành **17,91%** theo weighted average và **28,57%** theo full ratchet. Nghĩa là full ratchet đẩy thêm khoảng 12 điểm phần trăm về phía nhà đầu tư và **toàn bộ chi phí do founder và các cổ đông phổ thông chịu**. Weighted average chỉ nhích 1,24 điểm phần trăm.

### 2.6. Convertible note và SAFE

#### 2.6.1. Vì sao ra đời

Ở vòng rất sớm, **định giá gần như bất khả**, mà cố ép định giá ngay thì cả hai bên đều thiệt: định giá thấp khiến founder mất nhiều, cao quá thì vòng sau dễ down round. Giải pháp là **hoãn định giá**: nhà đầu tư đưa tiền hôm nay, thỏa thuận cách chuyển thành cổ phần ở vòng giá đầu tiên sau đó.

| | **Convertible note** | **SAFE (YC)** |
|---|---|---|
| Bản chất | Khoản nợ chuyển đổi: có lãi suất, ngày đáo hạn | Không phải nợ, không lãi, không đáo hạn; quyền nhận cổ phần tương lai |
| Cơ chế chuyển đổi | Gốc + lãi, theo cap/discount | Tiền đầu tư, theo cap/discount |
| Rủi ro | Đáo hạn có thể bị đòi trả, lãi cộng dồn pha loãng | Đơn giản hơn, nhưng nhiều SAFE chồng nhau gây khó theo dõi pha loãng |
| Pháp luật | Nhiều nước coi là nợ | Phụ thuộc luật từng nước (xem 2.12 về VN) |

#### 2.6.2. Cap và discount

- **Valuation cap**: giá trần định giá dùng để quy đổi, nên nếu vòng giá có định giá cao hơn cap thì nhà đầu tư SAFE được mua rẻ hơn. Ở **post-money SAFE**: tỷ lệ sở hữu ≈ tiền đầu tư / cap (ví dụ 100.000 USD tại cap 1 triệu USD ≈ 10%, theo mô tả của YC).
- **Discount**: chiết khấu so với giá vòng sau (vd 20%).
- SAFE chuyển đổi theo cơ chế **có lợi hơn cho nhà đầu tư** (nhiều cổ phần hơn): cap hoặc discount.

$$\text{Giá chuyển đổi} = \min\bigl((1-d)\,P_{vòng},\ \tfrac{\text{Cap}}{\text{Cổ phần fully diluted}}\bigr)$$

(Công thức đơn giản hóa cho bài giảng; hợp đồng SAFE/note thật định nghĩa "capitalization" chi tiết hơn, cần đọc văn bản gốc.)

#### 2.6.3. Mã Python (đã chạy)

```python
# SAFE (post-money, don gian hoa) va convertible note. Don vi: USD. Gia dinh minh hoa.
def convert_safe(safe_amount, cap, discount, pre_money_round, fd_shares_pre):
    """So CP SAFE nhan duoc theo 2 co che; SAFE se lay co che co LOI HON cho nha dau tu (nhieu CP hon).
    Gia dinh: chi co 1 SAFE; fd_shares_pre = CP hien huu (chua tinh SAFE); pre-money vong moi da gom CP cua SAFE."""
    own_cap = safe_amount / cap                       # post-money SAFE: ty le co dinh = tien / cap
    total_cap = fd_shares_pre / (1 - own_cap)         # tong CP sau khi SAFE chuyen doi theo cap
    shares_cap = total_cap - fd_shares_pre
    # discount: gia SAFE = (1-d) * gia vong ; gia vong P = pre_money / (CP hien huu + CP SAFE)
    # => P*F + safe_amount/(1-d) = pre_money
    price_round = (pre_money_round - safe_amount / (1 - discount)) / fd_shares_pre
    shares_disc = safe_amount / ((1 - discount) * price_round)
    return own_cap, shares_cap, price_round, shares_disc

own_cap, sh_cap, p_round, sh_disc = convert_safe(200_000, 4_000_000, 0.20, 10_000_000, 10_000_000)
print(f"Ty le theo cap = {own_cap:.1%} | CP theo cap = {sh_cap:,.0f} (gia {4_000_000/(10_000_000+sh_cap):.4f}/CP)")
print(f"Gia vong = {p_round:.4f} | CP theo discount = {sh_disc:,.0f} (gia {0.8*p_round:.4f}/CP)")
print("=> SAFE dung co che:", "CAP" if sh_cap > sh_disc else "DISCOUNT")

def convert_note(principal, rate, years, cap, discount, round_price, fd_shares_pre):
    amount = principal * (1 + rate * years)            # lai don (simple interest)
    price_disc = round_price * (1 - discount)
    price_cap = cap / fd_shares_pre
    price = min(price_disc, price_cap)
    return amount, price_disc, price_cap, amount / price

amount, pd, pc, sh = convert_note(200_000, 0.08, 1.5, 4_000_000, 0.20, 1.00, 10_000_000)
print(f"Note: goc+lai={amount:,.0f} | gia discount={pd:.3f} | gia cap={pc:.3f} | CP nhan={sh:,.0f}")
```

**Kết quả chạy:**

```text
Ty le theo cap = 5.0% | CP theo cap = 526,316 (gia 0.3800/CP)
Gia vong = 0.9750 | CP theo discount = 256,410 (gia 0.7800/CP)
=> SAFE dung co che: CAP
Note: goc+lai=224,000 | gia discount=0.800 | gia cap=0.400 | CP nhan=560,000
```

**Diễn giải từng bước**:

1. SAFE 200.000 USD, cap 4 triệu USD: ở post-money SAFE nhà đầu tư nắm 200.000 / 4.000.000 = **5%** sau khi chuyển đổi (trên vốn trước vòng mới). Với 10 triệu cổ phần hiện hữu, họ nhận 526.316 cổ phần, tương ứng giá khoảng 0,38 USD/cổ phần.
2. Vòng giá có pre-money 10 triệu USD: giá vòng khoảng 0,975 USD/cổ phần; discount 20% cho giá 0,78 USD: 256.410 cổ phần.
3. Cap cho nhiều cổ phần hơn ⇒ SAFE dùng cap. Nghĩa là **định giá vòng càng cao so với cap, cap càng "ăn" nhiều**; đó là lý do founder cần mô phỏng pha loãng *trước khi* nhận SAFE (tổng các SAFE chồng nhau có thể làm bất ngờ).
4. Convertible note 200.000 USD, lãi đơn 8%/năm, 1,5 năm: gốc+lãi = **224.000 USD**; giá theo cap 0,40 USD/cổ phần thấp hơn giá theo discount 0,80 USD, nên chuyển đổi **560.000 cổ phần**. Lãi suất làm số cổ phần tăng 12% so với chỉ gốc, một chi phí ẩn của note.

> Mã trên là mô hình đơn giản hóa (một SAFE duy nhất, không có pool ESOP bổ sung khi chuyển đổi); thực tế phải tính theo điều khoản "company capitalization" của hợp đồng.

### 2.7. Term sheet: các điều khoản then chốt

**Vì sao term sheet quan trọng?** Phần lớn term sheet **không ràng buộc** về việc đầu tư, nhưng các điều khoản đã thống nhất thường trở thành khung cho hợp đồng chính thức; nhượng bộ ở đây khó rút lại về sau. Một vài điều khoản (bảo mật, độc quyền đàm phán "no-shop") thường có hiệu lực ràng buộc, cần luật sư xác nhận.

| Nhóm | Điều khoản | Ý nghĩa với founder | Điểm cần thương lượng |
|---|---|---|---|
| Kinh tế | Pre-money, số tiền, pool ESOP, liquidation preference, anti-dilution, dividend | Quyết định % sở hữu và tiền khi exit | Tránh participating, bội số > 1x, full ratchet |
| Kiểm soát | **Ghế HĐQT**, quyền biểu quyết, protective provisions (quyền veto) | Ai quyết định các việc lớn (phát hành cổ phần, bán công ty, vay lớn, đổi Điều lệ) | Cân bằng HĐQT, danh mục veto hẹp, tránh veto quá rộng cho vận hành thường ngày |
| Bảo vệ thiểu số | Quyền thông tin, pre-emptive right (ưu tiên mua), quyền đồng bán (co-sale) | Nhà đầu tư nhỏ không bị bỏ rơi | Cân bằng quyền thông tin vs gánh nặng báo cáo |
| Thoát vốn | **Drag-along** (kéo theo: buộc cổ đông nhỏ bán cùng khi đa số đồng ý), **tag-along** (đi cùng: cổ đông nhỏ được bán cùng với mức giá/điều kiện như người bán lớn) | Drag-along có thể buộc bạn bán công ty; tag-along bảo vệ thiểu số | Ngưỡng kích hoạt drag-along (cần sự đồng ý founder), giá sàn |
| Nhân sự | Vesting founder, non-compete, key-man | Ràng buộc founder | Mức vesting, acceleration, phạm vi cạnh tranh hợp lý theo luật lao động |
| Quy trình | No-shop/độc quyền, thời hạn, chi phí pháp lý, điều kiện tiên quyết | Thời gian bị "khóa" | Giới hạn thời gian no-shop |

Đối chiếu pháp lý Việt Nam: một số quyền (ưu đãi biểu quyết, thông qua nghị quyết, cổ phần ưu đãi) bị giới hạn theo loại hình doanh nghiệp và Điều lệ; **cần đối chiếu luật sư** và 9/02 mục 2.11-2.13.

### 2.8. Quy trình gọi vốn: pitch deck, data room, due diligence

```
Chuẩn bị          Tiếp cận            Đàm phán           Hoàn tất
┌───────────┐   ┌───────────────┐   ┌───────────────┐   ┌──────────────┐
│ Mục tiêu, │──►│ Danh sách NĐT │──►│ Term sheet    │──►│ Due diligence │
│ metric,   │   │ phù hợp,      │   │ so sánh nhiều │   │ Hợp đồng,    │
│ pitch deck│   │ giới thiệu ấm │   │ bên, đàm phán │   │ giải ngân     │
└───────────┘   └───────────────┘   └───────────────┘   └──────────────┘
   2-4 tuần         4-12 tuần           2-4 tuần            4-8 tuần
```

Khoảng thời gian trên là **kinh nghiệm phổ biến, giả định minh họa**, thay đổi mạnh theo thị trường; hãy lập kế hoạch thời gian theo **runway còn lại, ít nhất 6 tháng trước khi cạn tiền**.

**Pitch deck** (khung 10-12 slide phổ biến): vấn đề; giải pháp; sản phẩm/demo; quy mô thị trường (TAM/SAM/SOM); mô hình kinh doanh; traction (bằng chứng); cạnh tranh; chiến lược tăng trưởng; đội ngũ; kế hoạch tài chính; số tiền xin và cách dùng.

**Data room** (kho hồ sơ cho due diligence): hồ sơ pháp lý (giấy phép, điều lệ, cap table, hợp đồng cổ đông), tài chính (BCTC, mô hình, thuế), thương mại (hợp đồng lớn, dữ liệu khách hàng), nhân sự (hợp đồng, ESOP), sở hữu trí tuệ (xem 9/03), tuân thủ dữ liệu cá nhân (9/07; Luật 91/2025/QH15 và NĐ 356/2025: **cần đối chiếu**).

**Due diligence**: nhà đầu tư kiểm tra ba lớp: *pháp lý* (cổ phần sạch, IP thuộc về công ty), *tài chính* (số liệu khớp sổ sách/ thuế), *thương mại* (khách hàng thật, retention thật). Sai khác giữa deck và dữ liệu thật là lý do phổ biến khiến deal đổ vỡ.

### 2.9. Runway, burn rate, default alive

$$\text{Runway (tháng)} = \frac{\text{Tiền mặt}}{\text{Net burn tháng}}, \quad \text{Net burn} = \text{Chi phí} - \text{Doanh thu thu được}$$

**Vì sao cần?** Vì gọi vốn mất nhiều tháng, bạn phải bắt đầu khi còn nhiều thời gian, không phải khi sắp hết tiền (đàm phán lúc sắp cạn tiền thì mất thế).

**Default alive** (Paul Graham): với chi phí không đổi và doanh thu tăng theo đà hiện tại, công ty có đạt hòa vốn trước khi hết tiền không? Nếu **có** thì bạn không bị ép phải gọi vốn; nếu **không** thì phải hoặc tăng doanh thu hoặc cắt chi phí hoặc gọi vốn gấp.

Kết quả đã chạy ở 2.3 (file `c5_misc`, phần cuối): tiền 3.000 triệu, doanh thu 300, chi phí 560 triệu/tháng ⇒ runway tĩnh ≈ 11,5 tháng. Nếu doanh thu không tăng, hết tiền sau 11 tháng; tăng 3%/tháng thì hết sau 17 tháng; từ 5%/tháng trở lên không hết tiền trong 36 tháng (trong mô phỏng này, coi là default alive). Burn multiple ví dụ = (250 x 12) / 1.800 ≈ **1,67**.

**Burn multiple** (David Sacks): net burn chia net new ARR; càng thấp càng hiệu quả. Ngưỡng "tốt/xấu" phổ biến trong cộng đồng đầu tư mạo hiểm (dưới ~1,5 là tốt, trên ~3 đáng lo) là **quy ước tham khảo**, chưa kiểm chứng gốc trong lần tra này.

### 2.10. Những chỉ số nhà đầu tư quan tâm

| Chỉ số | Công thức/ý nghĩa | Vì sao VC xem |
|---|---|---|
| **TAM/SAM/SOM** | Tổng thị trường / phần có thể phục vụ / phần có thể chiếm | Kiểm tra "trần" của công ty (xem `quan-tri-doanh-nghiep-vua-va-nho.md`) |
| **Tăng trưởng** | Tăng trưởng doanh thu/ARR theo tháng/năm (MoM, YoY) | Hiệu ứng lãi kép của startup |
| **Retention** | Tỷ lệ khách giữ lại theo cohort | Chứng cứ PMF (xem [05](./05-product-market-fit.md)) |
| **LTV/CAC, payback** | Giá trị vòng đời / chi phí thu hút | Hiệu quả mua tăng trưởng (xem 2/03) |
| **Gross margin** | (Doanh thu - COGS)/Doanh thu | Tiềm năng lợi nhuận khi mở rộng |
| **Burn multiple** | Net burn / net new ARR | Hiệu quả dùng vốn |
| **Đội ngũ** | Kinh nghiệm, sự bổ trợ, cam kết | Yếu tố số 1 ở giai đoạn sớm theo nhiều nhà đầu tư (quan điểm phổ biến) |

### 2.11. Phê bình và giới hạn của "sách giáo khoa gọi vốn"

- **Thiên lệch người sống sót (survivorship bias)**: chuyện Facebook, Airbnb chọn lọc từ hàng nghìn startup thất bại; đừng suy ra "gọi vốn là nên".
- **Văn hóa "tăng trưởng bằng mọi giá"** do vốn rẻ giai đoạn 2020-2021 cổ vũ; năm 2022 trở đi thị trường đảo chiều, nhà đầu tư nhấn mạnh hiệu quả vốn và lợi nhuận (xem e-Conomy SEA 2025 ở 2.12).
- **Các mẫu hợp đồng (SAFE, NVCA)** thiết kế cho luật Mỹ; mang nguyên sang VN cần xem pháp luật nội địa.
- **Không có "định giá đúng"** (xem 2.1) và **không có bảng kích cỡ vòng đúng** (1.4).
- Thống kê kiểu "90% startup thất bại" hoặc "42% do không có nhu cầu thị trường" thường bị trích sai; tài liệu này **không dùng** các con số đó vì chưa kiểm chứng nguồn gốc/kỳ trong lần tra này.

### 2.12. Bối cảnh Việt Nam: hệ sinh thái, chính sách, pháp lý

> **Cảnh báo**: Mục này tổng hợp từ kết quả tra cứu công khai tháng 12/2026. Nhiều văn bản ra đời 2025-2026; tôi **chưa mở toàn văn từng văn bản gốc**. Mọi số hiệu, mức ưu đãi, điều kiện đều **cần đối chiếu văn bản hiện hành trên Cổng thông tin pháp luật/ Thư viện pháp luật** và hỏi luật sư trước khi áp dụng.

#### 2.12.1. Quy mô vốn đầu tư mạo hiểm: các nguồn đo khác nhau, đừng trộn

Các báo cáo công khai đo **phạm vi khác nhau**, nên con số không so sánh trực tiếp được:

| Nguồn (kỳ) | Nội dung tra được | Ghi chú |
|---|---|---|
| **VinVentures, "Vietnam Tech & Venture Capital Outlook 2025"** (năm 2025), qua [Vietnam News](https://vietnamnews.vn/economy/1763677/venture-capital-falls-for-fifth-straight-year-in-2025.html) (đã đọc) | Tổng vốn khoảng **215 triệu USD**, khoảng **41 giao dịch**; xu hướng giảm kéo dài từ 2021; giao dịch 1-5 triệu USD tăng từ 21% lên 43%; khoảng 60% vốn quỹ vào follow-on/bridge cho danh mục cũ; khoảng 29,5% startup huy động được vốn | Số liệu giao dịch công bố; cần đối chiếu báo cáo gốc |
| **Báo cáo Vietnam Innovation and Private Capital** (Trung tâm Đổi mới sáng tạo Quốc gia, Cục Phát triển doanh nghiệp tư nhân và kinh tế tập thể, Do Ventures), qua [The Star, 2/6/2026](https://www.thestar.com.my/business/business-news/2026/06/02/ai-lure-to-vietnam-private-capital-market-after-prolonged-slowdown) (tóm tắt từ công cụ tra cứu, **chưa mở bài gốc**) | Tổng vốn tư nhân khoảng **4,5 tỷ USD**/149 giao dịch; riêng VC khoảng **509 triệu USD, tăng 28%**; AI khoảng 130 triệu USD/23 giao dịch | Phạm vi rộng hơn nhiều (private capital); **cần đối chiếu** |
| **e-Conomy SEA 2025** (Google, Temasek, Bain, 10th edition; 12 tháng đến 6/2025), qua tóm tắt báo chí [Tuổi Trẻ](https://news.tuoitre.vn/private-funding-in-southeast-asia-digital-economy-lags-global-level-report-says-103251111152800135.htm), [VietnamNet](https://vietnamnet.vn/en/vietnam-s-digital-economy-hits-usd-39-billion-ai-and-e-commerce-drive-growth-2466540.html) | Khu vực: vốn tư nhân cho kinh tế internet ĐNA khoảng **7,7 tỷ USD (+15% so với cùng kỳ)**, vẫn thấp hơn khoảng 70% so với đỉnh 2021; Việt Nam: kinh tế số khoảng 39 tỷ USD GMV năm 2025; startup AI VN (>40) huy động khoảng 123 triệu USD, bằng khoảng 5% đầu tư AI của khu vực | Qua báo chí, **chưa đọc báo cáo gốc** |

**Đọc đúng**: khác biệt 215 triệu vs 509 triệu USD **không phải một bên sai**; có thể do phạm vi giao dịch (công bố/ không công bố, loại nhà đầu tư, định nghĩa startup). Với người học: dùng như **xu hướng** (thu hẹp, tập trung vào vài giao dịch lớn, nhà đầu tư thận trọng, ưu tiên AI/SaaS), không dùng làm "kích cỡ vòng chuẩn". Tôi **chưa tra được** số liệu DealStreetAsia, Cento, Momentum Works cho 2024-2026 nên không nêu.

#### 2.12.2. Chính sách và quỹ hỗ trợ

| Văn bản/ chương trình | Nội dung tra được | Mức chắc chắn |
|---|---|---|
| **Luật Hỗ trợ doanh nghiệp nhỏ và vừa 04/2017/QH14** (hiệu lực 1/1/2018, nguồn cho biết đã sửa đổi 2021, 2024) | Có điều khoản về doanh nghiệp nhỏ và vừa khởi nghiệp sáng tạo, đầu tư cho doanh nghiệp này (Điều 17, 18), nhà đầu tư cho doanh nghiệp khởi nghiệp sáng tạo (cá nhân/ tổ chức, trong và ngoài nước, góp vốn trực tiếp hoặc qua quỹ đầu tư khởi nghiệp sáng tạo); hướng dẫn bởi NĐ 38/2018/NĐ-CP, NĐ 80/2021/NĐ-CP | Từ kết quả tra cứu; **nhắc tới "Luật Hỗ trợ DNNVV mới" nhưng chưa tra được văn bản thay thế; cần đối chiếu** |
| **Nghị định 210/2025/NĐ-CP** (ngày 21/7/2025, hiệu lực 15/9/2025) sửa NĐ 38/2018 | Sửa quy định đầu tư cho DNNVV khởi nghiệp sáng tạo; **cho phép quỹ đầu tư khởi nghiệp sáng tạo đầu tư bằng "công cụ đầu tư chuyển đổi"** và quyền mua cổ phần, ngoài góp vốn/mua cổ phần trực tiếp; mở rộng loại tài sản góp vốn vào quỹ (có thể gồm quyền sở hữu trí tuệ, công nghệ, bí quyết); quỹ gồm 2-30 nhà đầu tư | Tóm tắt từ các bài báo/ trang pháp luật; **một nguồn thứ cấp nêu trần 50% vốn điều lệ sau đầu tư, cần đối chiếu văn bản gốc**. Không khẳng định văn bản dùng tên "SAFE" |
| **Nghị quyết 198/2025/QH15** (Quốc hội, 17/5/2025) về cơ chế, chính sách đặc biệt phát triển kinh tế tư nhân | Theo một nguồn: thu nhập từ hoạt động khởi nghiệp đổi mới sáng tạo được **miễn thuế TNDN 2 năm và giảm 50% trong 4 năm tiếp theo**, áp dụng cho doanh nghiệp khởi nghiệp sáng tạo, công ty quản lý quỹ đầu tư khởi nghiệp sáng tạo, tổ chức trung gian hỗ trợ khởi nghiệp; ngoài ra có chính sách khác (mặt bằng, miễn lệ phí môn bài từ 1/1/2026) | Nguồn khác nhau về chi tiết; hướng dẫn thi hành: nguồn nêu **NĐ 20/2026/NĐ-CP (15/1/2026)**. **Cần đối chiếu điều kiện hưởng, thời điểm tính và định nghĩa**; một bài báo nêu vướng mắc về tiêu chí "tổ chức trung gian hỗ trợ khởi nghiệp" |
| **Quỹ đầu tư mạo hiểm quốc gia** | Một kết quả tra cứu có tên "Nghị định 264/2025/NĐ-CP về quỹ đầu tư mạo hiểm quốc gia" | Chỉ biết **tiêu đề trong kết quả tìm kiếm**, chưa đọc; cần đối chiếu nội dung, đối tượng và điều kiện |

**Thông điệp thực tế cho founder VN**: có thể có ưu đãi thuế/ chương trình hỗ trợ, nhưng **điều kiện hưởng chặt (định nghĩa "khởi nghiệp sáng tạo", chứng nhận, thời hạn)**. Hãy lập hồ sơ sớm và hỏi cơ quan/ luật sư; đừng giả định mình mặc nhiên được hưởng.

#### 2.12.3. Pháp lý của SAFE, convertible note và cấu trúc offshore

Điều đã tra được:

1. **NĐ 210/2025/NĐ-CP** nhắc đến "công cụ đầu tư chuyển đổi" **cho quỹ đầu tư khởi nghiệp sáng tạo** (nguồn thứ cấp, xem 2.12.2). Trước đó nhà đầu tư thường dùng khoản vay chuyển đổi hoặc cổ phần ưu đãi cấu trúc lại theo luật doanh nghiệp (nguồn thứ cấp). **Không đồng nghĩa SAFE kiểu YC được công nhận nguyên trạng** với mọi doanh nghiệp Việt Nam và mọi nhà đầu tư (cần luật sư).
2. Cấu trúc **công ty mẹ (HoldCo) ở nước ngoài**, phổ biến là Singapore, nắm vốn công ty vận hành ở VN (OpCo), nhà đầu tư nước ngoài đầu tư vào HoldCo bằng SAFE hoặc cổ phần ưu đãi, được nhiều nguồn mô tả (e27, Vietnamnet, các bài của hãng luật; kết quả tra cứu). Cayman thường được nhắc ở **cấp quỹ** hơn là cấp startup. Nguồn cảnh báo **thực chất (substance)** quan trọng: chỉ lập công ty ở Singapore là chưa đủ.
3. **Chưa tìm được nguồn xác nhận** cách cơ quan VN xử lý SAFE theo luật nước ngoài do HoldCo phát hành; hoặc tác động lên đăng ký đầu tư nước ngoài, thuế, chuyển nhượng khi "flip" cấu trúc về HoldCo. Đây là **vùng cần luật sư**.
4. Luật Doanh nghiệp 76/2025/QH15 và Luật Đầu tư 143/2025/QH15 (nội dung cổ phần, chuyển nhượng, đăng ký góp vốn/ mua phần vốn của nhà đầu tư nước ngoài): xem [9/02 Luật Doanh nghiệp](../9-business-law-and-ethics/02-corporate-law.md), không lặp ở đây.

#### 2.12.4. Thuế chuyển nhượng vốn (chỉ cảnh báo, không tính số)

- **Luật Thuế thu nhập cá nhân 109/2025/QH15** (thông qua 10/12/2025, hiệu lực chính 1/7/2026 theo kết quả tra cứu): có quy định về thu nhập từ chuyển nhượng vốn/chứng khoán; **mức thuế suất cho chuyển nhượng cổ phần công ty chưa niêm yết/ phần vốn góp** trong bản cuối **tôi chưa xác nhận được**: nguồn tra cứu trộn lẫn bản dự thảo (có đề xuất 2% trên giá bán khi không xác định được giá mua) với bản đã thông qua (0,1% trên giá chuyển nhượng từng lần cho chuyển nhượng chứng khoán).
- Với doanh nghiệp bán vốn (pháp nhân) và nhà đầu tư nước ngoài: thuế khác; **không tính trong tài liệu này**.
- Hệ quả thực hành: số tiền founder "nhận" ở case 3.4 là **trước thuế và chi phí giao dịch**. Khi lập kế hoạch exit, nhờ chuyên gia thuế tính theo văn bản hiện hành.

#### 2.12.5. Dữ liệu cá nhân trong data room

Data room thường chứa dữ liệu khách hàng/ nhân sự. Luật 91/2025/QH15 và Nghị định 356/2025 (xem [9/07](../9-business-law-and-ethics/07-data-privacy.md)): **cần đối chiếu** trước khi chia sẻ; nên ẩn danh/ tổng hợp dữ liệu nếu có thể.

---

## III. Case Studies thực tế

### 3.1. Case thành công (có số liệu công khai): Facebook, vòng angel 2004 và vòng 2005

#### Bối cảnh
Facebook ra mắt đầu 2004; theo các nguồn báo chí, Peter Thiel là **nhà đầu tư bên ngoài đầu tiên** vào giữa năm 2004, sau đó năm 2005 nhận vòng lớn hơn từ Accel. Đây là ví dụ kinh điển nên cần đọc có phản biện (survivorship bias).

#### Số liệu (đã tra, độ chắc chắn thể hiện)
- 2004: Thiel đầu tư **500.000 USD** để nhận **10,2%** (các nguồn thống nhất, lệch nhẹ về tháng và định giá khoảng 4,9-5 triệu USD).
- 2005: **12,7 triệu USD** do Accel và Thiel (theo Fortune timeline), "định giá" **87,5 triệu USD**; nguồn **không nói rõ đây là pre hay post**.
- Nguồn: [Fortune, "Timeline: Where Facebook got its funding" (11/1/2011)](https://fortune.com/2011/01/11/timeline-where-facebook-got-its-funding/); các bài tổng hợp báo chí khác. Chưa mở hồ sơ gốc.

#### Phân tích từng bước
1. **Vòng 2004**: định giá ngầm (post-money) = tiền / tỷ lệ = 500.000 / 0,102 ≈ **4,90 triệu USD**. Trùng với "khoảng 4,9-5 triệu USD" của nguồn, tức kiểm tra chéo hợp lý.
2. **Vòng 2005**: nếu 87,5 triệu USD là post-money thì nhà đầu tư vòng này nắm 12,7 / 87,5 = **14,5%**; nếu là pre-money thì post = 100,2 triệu và tỷ lệ 12,7 / 100,2 = 12,7%. Chênh khoảng 1,8 điểm phần trăm chỉ vì nhãn pre/post; **đây chính là lý do phải hỏi rõ pre hay post**.
3. **Bước nhảy giá trị**: định giá từ ~4,9 triệu đến ~87,5 triệu USD là khoảng **17,9 lần** (87,5 / 4,9) trong khoảng một năm, nhờ tăng trưởng người dùng; phần pha loãng (khoảng 15%) được bù đắp bởi giá trị tăng.
4. **Pha loãng**: người nắm 100% (giả định, bỏ qua ESOP và khoản khác) sau hai vòng còn lại $(1-0{,}102)\times(1-0{,}145) \approx 76{,}8\%$. Lưu ý đây chỉ là phép tính minh họa, không phải cap table thật.

#### Diễn giải
Pha loãng 10-15% mỗi vòng là **cái giá hợp lý** khi định giá tăng gấp nhiều lần. Điều quan trọng không phải "giữ càng nhiều % càng tốt", mà là **giá trị tuyệt đối của phần còn lại** (bài toán $(1-d)\times V_{mới} > V_{cũ}$).

#### Bài học và hành động
- Luôn đặt tiền vào mô hình: nếu bán thêm d% mà giá trị công ty tăng hơn $1/(1-d)$ lần, bạn **được lợi**.
- Hỏi rõ pre hay post; so sánh term sheet theo **cùng một cơ sở**.
- Phản biện: đây là kết quả hiếm; đừng lấy định giá tăng ~18 lần làm kỳ vọng thông thường.

### 3.2. Case Việt Nam công khai: Sky Mavis (Axie Infinity) 2021

#### Bối cảnh
Sky Mavis là studio game blockchain do người Việt sáng lập (Axie Infinity). Năm 2021 công ty huy động hai vòng liên tiếp trong thời kỳ thị trường tiền mã hóa/ NFT rất nóng. Case này minh họa **định giá nhảy vọt khi thị trường nóng** (dữ liệu về diễn biến sau đó **chưa được tra** trong tài liệu này, nên không kết luận thành bại).

#### Số liệu (đã tra)
- Series A **7,5 triệu USD** (đầu 5/2021).
- Series B **152 triệu USD** (công bố 5/10/2021), dẫn đầu bởi Andreessen Horowitz; có Accel, Paradigm và một số nhà đầu tư khác; **định giá khoảng 3 tỷ USD** (The Information đưa tin trước, Sky Mavis xác nhận với Decrypt); đại diện a16z vào HĐQT.
- Nguồn: [The Block](https://www.theblock.co/post/119521/axie-infinity-maker-sky-mavis-raises-152-million-in-round-led-by-a16z), [Decrypt](https://decrypt.co/82656/axie-infinity-creator-raises-152-million-andreessen-series-b), [Blockworks](https://blockworks.co/axie-infinity-developer-scores-152m-in-series-b-funding-nearing-3b-valuation). Nguồn không nêu định giá Series A nên **không tính bước nhảy**.

#### Phân tích từng bước
1. Nếu coi khoảng 3 tỷ USD là post-money và toàn bộ 152 triệu USD là cổ phần mới: tỷ lệ nhà đầu tư vòng B = 152 / 3.000 ≈ **5,07%**; tức founder và cổ đông cũ chỉ bị pha loãng khoảng 5% dù huy động 152 triệu USD. (Giả định; các nguồn không nói rõ pre/post.)
2. So sánh với case SME ở 3.4 (bán 20-25% mỗi vòng): **định giá cao giúp bán ít cổ phần hơn rất nhiều cho cùng một số tiền**. Đó là sức hấp dẫn, và cũng là rủi ro: định giá cao đặt ra kỳ vọng rất cao cho vòng sau (xem WeWork 3.3 và down round 3.5).
3. Ghế HĐQT cho nhà đầu tư dẫn dắt là điều khoản kiểm soát điển hình ở Series B (2.7).

#### Diễn giải
Vốn rẻ và định giá cao ở đỉnh chu kỳ là **điều kiện thị trường**, không phải thước đo chất lượng bền vững. Với founder: thương lượng được định giá cao là một lợi thế, nhưng chỉ khi mô hình kinh doanh có thể "lớn vào" định giá đó.

#### Bài học và hành động
- Kiểm tra bạn gọi vốn trong **pha nóng hay lạnh** của chu kỳ; chuẩn bị kịch bản vòng sau định giá thấp hơn.
- Dùng case này kèm số liệu 2025 (2.12.1): vốn VC VN đã thu hẹp mạnh so với 2021, nên đừng lấy kỳ vọng 2021 làm chuẩn.

### 3.3. Case thất bại: WeWork 2019 - định giá do câu chuyện, điều khoản quản trị bị "định giá lại"

#### Bối cảnh
WeWork (We Company) cho thuê và vận hành không gian làm việc. Tháng 1/2019, SoftBank đầu tư với định giá **47 tỷ USD**. Tháng 8/2019, công ty nộp S-1 để IPO; bản S-1 làm lộ ra cấu trúc quản trị và giao dịch liên quan gây tranh cãi.

#### Số liệu (đã tra)
- 47 tỷ USD (1/2019); sau S-1, mục tiêu định giá báo chí đưa tin giảm xuống khoảng **dưới 20 tỷ rồi 10-15 tỷ USD**; IPO bị hoãn **16/9/2019**.
- S-1: Neumann nắm quyền biểu quyết áp đảo (cấu trúc ba lớp cổ phiếu); sở hữu cá nhân một số tòa nhà mà WeWork thuê; hội đồng quản trị ban đầu toàn nam. Công ty đã cắt bớt quyền của Neumann để cứu IPO nhưng vẫn không kịp.
- Nguồn: [Fortune, 13/9/2019](https://fortune.com/2019/09/13/wework-cuts-power-of-founder-adam-neumann-to-get-its-ipo-back-on-track/), [Fortune, 16/9/2019](https://fortune.com/2019/09/16/wework-ipo-date-postpone-delay/), [Inc.](https://www.inc.com/guadalupe-gonzalez/wework-ipo-explained.html). Con số cuối cùng sau IPO hụt (vd "8 tỷ USD") **không được xác nhận trong lần tra này** nên không nêu.

#### Phân tích từng bước
1. **Mức giảm định giá**: từ 47 xuống 15 tỷ USD = $1 - 15/47 \approx$ **68%**; xuống 10 tỷ USD = $1 - 10/47 \approx$ **79%**. Chỉ trong khoảng 8 tuần từ S-1 đến hoãn IPO, thị trường công khai "định giá lại" công ty.
2. **Vì sao**: định giá 47 tỷ dựa trên **câu chuyện công nghệ/ tăng trưởng**, trong khi thị trường công khai soi **unit economics, nghĩa vụ thuê dài hạn và quản trị**. Điều khoản quản trị (quyền biểu quyết lớn, giao dịch liên quan) là rủi ro có giá: nhà đầu tư đòi chiết khấu.
3. **Liên hệ điều khoản**: cấu trúc ba lớp cổ phiếu khiến founder kiểm soát tách khỏi sở hữu kinh tế, trái logic "kiểm soát cân bằng quyền lợi" ở 2.7.
4. **Liên hệ định giá cao**: định giá tư nhân cao nhờ nhà đầu tư lớn rót vốn nhanh; khi vòng sau phải qua thị trường công khai, "định giá đẹp" không còn được bảo chứng.

#### Diễn giải
Thất bại ở đây không phải "hết tiền" đơn thuần mà là **kết hợp định giá phình + quản trị yếu + dòng tiền chưa chứng minh**. Hậu quả: IPO hoãn, founder mất quyền kiểm soát. Có những nguồn khác về phần phục hồi/ phá sản sau đó nhưng **không tra trong tài liệu này**.

#### Bài học và hành động
- Định giá chỉ là con số trên giấy đến khi có người trả bằng tiền thật; hãy xây **unit economics** trước (xem [05](./05-product-market-fit.md), 2/03).
- Dùng điều khoản quản trị cân bằng, minh bạch giao dịch liên quan (xem 9/10 Corporate Governance).
- Phản biện: WeWork cũng có đối tượng khách hàng thật và doanh thu thật; "thất bại" ở đây là về định giá/ quản trị tại thời điểm IPO, không phải "không có nhu cầu".

### 3.4. Case SME/startup Việt Nam (giả định minh họa): "NôngSố" qua 3 vòng và tiền founder khi exit

> Toàn bộ số liệu dưới đây là **giả định minh họa**, do mã Python tạo ra, không phải doanh nghiệp thật.

#### Bối cảnh
NôngSố là startup SaaS quản lý nông trại/ chuỗi cung ứng nông sản cho hợp tác xã ở ĐBSCL, do 3 founder thành lập (A 50%, B 30%, C 20%, 10 triệu cổ phần). Mỗi vòng đều bổ sung ESOP lên 10% post-money (pool nằm trong pre-money, đúng "option pool shuffle"):

| Vòng | Tiền (triệu VND) | Pre-money | Post-money | Nhà đầu tư nhận |
|---|---|---|---|---|
| Angel | 3.000 | 12.000 | 15.000 | 20,0% |
| Seed | 15.000 | 45.000 | 60.000 | 25,0% |
| Series A | 60.000 | 200.000 | 260.000 | 23,08% |

#### Số liệu: cap table theo mã ở 2.2.2

| Sau vòng | Founder A | Founder B | Founder C | **Tổng founders** | ESOP | Angel | Seed | Series A |
|---|---|---|---|---|---|---|---|---|
| Thành lập | 50,00% | 30,00% | 20,00% | 100% | - | - | - | - |
| Angel | 35,00% | 21,00% | 14,00% | **70,00%** | 10,00% | 20,00% | - | - |
| Seed | 25,28% | 15,17% | 10,11% | **50,56%** | 10,00% | 14,44% | 25,00% | - |
| Series A | 18,80% | 11,28% | 7,52% | **37,60%** | 10,00% | 10,74% | 18,59% | 23,08% |

#### Phân tích từng bước
1. **Vòng Angel**: tỷ lệ nhà đầu tư = 3.000 / 15.000 = 20%. Nhưng founders từ 100% còn **70%** (không phải 80%) vì pool ESOP 10% nằm trong pre-money: tổng pha loãng = 20% + 10% = 30%. Nếu so term sheet theo "pre-money 12.000 triệu (12 tỷ)" mà bỏ qua pool, bạn đánh giá sai chi phí thật. Trong mã có `assert` kiểm tra tỷ lệ nhà đầu tư = tiền/post và pool = 10%.
2. **Vòng Seed**: nhà đầu tư 15.000 / 60.000 = 25%, cộng khoảng 2,8% top-up pool ESOP, nên mọi cổ đông cũ nhân với khoảng 0,722. Founders từ 70% còn 50,56% (70 x 0,722).
3. **Vòng Series A**: 60.000 / 260.000 = 23,08%; founders còn **37,60%**.
4. **Giá trị trên giấy** của founders sau Series A: 37,60% x 260.000 ≈ **97.740 triệu VND** (khoảng 97,7 tỷ VND). Ban đầu họ nắm 100% công ty giá trị 12.000 triệu pre-angel (giả định), nghĩa là giá trị phần founder tăng nhanh hơn nhiều so với tỷ lệ giảm: **giảm tỷ lệ nhưng tăng giá trị**.
5. **Vesting**: nếu Founder C rời ở tháng 30 với 2.000.000 cổ phần (vesting 4 năm, cliff 1 năm): vested = 2.000.000 x 30/48 = **1.250.000 cổ phần (62,5%)**, công ty mua lại 750.000 cổ phần chưa vested (nếu hợp đồng có quyền này), tương đương 750.000/26.600.985 ≈ 2,82% vốn thoát ra, cổ phần của C giảm từ 7,52% còn khoảng 4,70% (**các ước tính này bỏ qua pha loãng khi mua lại; cần đối chiếu luật về mua lại cổ phần**).

#### Waterfall khi bán công ty (mã c6, 1x non-participating, ưu tiên trả Series A > Seed > Angel)

```python
# Chia tien khi exit: 3 nha dau tu uu tien 1x non-participating (Series A > Seed > Angel). Don vi: trieu VND
# Gia dinh minh hoa; ESOP coi nhu da vested/exercised het, bo qua gia thuc hien.
from itertools import product

def issue_round(holders, name, invest, pre, pool_target):
    """Phat hanh co phan moi cho nha dau tu `name`; top-up ESOP len `pool_target` (% post-money), pool nam TRONG pre-money."""
    post = pre + invest
    pct = invest / post
    T = sum(holders.values())
    esop = holders.get("ESOP", 0.0)
    T_new = (T - esop) / (1 - pct - pool_target)   # tong CP sau vong
    holders[name] = holders.get(name, 0.0) + pct * T_new
    holders["ESOP"] = pool_target * T_new
    return post


holders = {"Founder A": 5_000_000, "Founder B": 3_000_000, "Founder C": 2_000_000}
for name, inv, pre in [("Angel", 3_000, 12_000), ("Quy Seed", 15_000, 45_000), ("Quy Series A", 60_000, 200_000)]:
    issue_round(holders, name, inv, pre, 0.10)
T = sum(holders.values())
pref = {"Quy Series A": 60_000, "Quy Seed": 15_000, "Angel": 3_000}          # thu tu uu tien (senior -> junior)
common = {k: v for k, v in holders.items() if k not in pref}

def waterfall(exit_value, convert):
    """convert: dict nha dau tu -> True neu chuyen doi thanh pho thong. Tra ve payout moi ben."""
    left, pay = exit_value, {}
    for k, amt in pref.items():                       # tra uu tien cho nhung ai KHONG chuyen doi
        if not convert[k]:
            pay[k] = min(left, amt); left -= pay[k]
    shares = {k: v for k, v in common.items()}
    shares.update({k: holders[k] for k in pref if convert[k]})
    tot = sum(shares.values())
    for k, s in shares.items(): pay[k] = pay.get(k, 0) + left * s / tot
    return pay

def equilibrium(exit_value):
    # Nash don gian: duyet 8 to hop, chon to hop ma khong ben nao muon doi quyet dinh
    for combo in product([False, True], repeat=3):
        convert = dict(zip(pref, combo)); base = waterfall(exit_value, convert)
        stable = True
        for k in pref:
            alt = dict(convert); alt[k] = not alt[k]
            if waterfall(exit_value, alt)[k] > base[k] + 1e-9: stable = False
        if stable: return convert, base
for ev in (40_000, 100_000, 250_000, 600_000, 1_500_000):
    convert, pay = equilibrium(ev)
    f = sum(pay[k] for k in ("Founder A", "Founder B", "Founder C"))
    print(f"Exit {ev:>9,}: chuyen doi={[k for k,v in convert.items() if v]} | " +
          " | ".join(f"{k} {pay[k]:,.0f}" for k in ("Founder A","Founder B","Founder C","ESOP","Angel","Quy Seed","Quy Series A")) +
          f" | founders {f:,.0f} ({f/ev:.1%}) | tong {sum(pay.values()):,.0f}")
```

**Kết quả chạy:**

```text
Exit    40,000: chuyen doi=[] | Founder A 0 | Founder B 0 | Founder C 0 | ESOP 0 | Angel 0 | Quy Seed 0 | Quy Series A 40,000 | founders 0 (0.0%) | tong 40,000
Exit   100,000: chuyen doi=['Angel'] | Founder A 8,056 | Founder B 4,833 | Founder C 3,222 | ESOP 4,286 | Angel 4,603 | Quy Seed 15,000 | Quy Series A 60,000 | founders 16,111 (16.1%) | tong 100,000
Exit   250,000: chuyen doi=['Quy Seed', 'Angel'] | Founder A 46,427 | Founder B 27,856 | Founder C 18,571 | ESOP 24,700 | Angel 26,530 | Quy Seed 45,917 | Quy Series A 60,000 | founders 92,854 (37.1%) | tong 250,000
Exit   600,000: chuyen doi=['Quy Series A', 'Quy Seed', 'Angel'] | Founder A 112,778 | Founder B 67,667 | Founder C 45,111 | ESOP 60,000 | Angel 64,444 | Quy Seed 111,538 | Quy Series A 138,462 | founders 225,556 (37.6%) | tong 600,000
Exit 1,500,000: chuyen doi=['Quy Series A', 'Quy Seed', 'Angel'] | Founder A 281,944 | Founder B 169,167 | Founder C 112,778 | ESOP 150,000 | Angel 161,111 | Quy Seed 278,846 | Quy Series A 346,154 | founders 563,889 (37.6%) | tong 1,500,000
```

Tóm tắt bảng (triệu VND, **trước thuế và chi phí giao dịch**):

| Giá bán | Founders nhận (tổng) | % so giá bán | Ai chuyển đổi | Ghi chú |
|---|---|---|---|---|
| 40.000 | 0 | 0% | không ai | Series A lấy hết 40.000 vì ưu tiên 60.000 chưa được thanh toán đủ |
| 100.000 | 16.111 | 16,1% | chỉ Angel | Series A (60.000) và Seed (15.000) lấy lại ưu tiên, 25.000 chia cho phổ thông + Angel |
| 250.000 | 92.854 | 37,1% | Seed, Angel | Series A vẫn lấy ưu tiên 60.000 (23,08% x 250.000 = 57.700 < 60.000) |
| 600.000 | 225.556 | 37,6% | cả ba | Mọi nhà đầu tư chuyển đổi; founders = đúng 37,6% |
| 1.500.000 | 563.889 | 37,6% | cả ba | Tỷ lệ không đổi khi mọi người đã chuyển đổi |

Chia nhỏ ở mức 600.000: Founder A 112.778, B 67.667, C 45.111; ESOP 60.000; Angel 64.444; Seed 111.538; Series A 138.462. Tổng = 600.000 (kiểm tra bằng mã).

#### Diễn giải
- Ở exit **từ khoảng post-money Series A (260.000) trở lên**, mọi nhà đầu tư chuyển đổi (mã chạy thêm cho thấy ở 262.000, 270.000, 300.000 ai cũng chuyển đổi, còn ở 255.000 Series A vẫn lấy ưu tiên) và kết quả chỉ phụ thuộc **tỷ lệ sở hữu**; liquidation preference **hết tác dụng**.
- Ở exit **thấp-vừa** (dưới 260.000), founders **nhận ít hơn tỷ lệ sở hữu**: ở 250.000 founders nhận 37,1% thay vì 37,6%, ở 100.000 chỉ 16,1%, và ở 40.000 là 0%. Càng xa định giá vòng gần nhất về phía thấp, ưu tiên thanh lý càng "ăn" nhiều.
- Đó là lý do **kịch bản exit trung bình** quan trọng hơn kịch bản "unicorn".

#### Bài học và hành động
- Tạo bảng cap table bằng mã hoặc bảng tính ngay từ vòng đầu và cập nhật mỗi vòng; kiểm tra tổng = 100%.
- Luôn so sánh term sheet theo **tỷ lệ founder sau vòng** (đã tính pool), không chỉ pre-money.
- Chạy waterfall với 4-5 mức giá exit trước khi ký; tránh participating và bội số > 1x.
- Kế hoạch thuế/ chi phí giao dịch: nhờ chuyên gia (2.12.4).

### 3.5. Case thất bại (giả định minh họa): down round Series B và điều khoản anti-dilution

#### Bối cảnh
18 tháng sau Series A, tăng trưởng của NôngSố chậm lại, thị trường vốn khó. Công ty phải gọi Series B 40.000 triệu ở **pre-money 100.000 triệu** (post 140.000), thấp hơn post-money Series A (260.000): đây là **down round**, với giảm định giá khoảng 46% (140.000 so với 260.000; 1 - 140/260 ≈ 46,2%). Nhà đầu tư Series B đòi giữ đúng 28,57% (40.000/140.000); phần điều chỉnh anti-dilution của Series A do pre-money gánh (tức founder gánh).

#### Số liệu: mã c7 (đã chạy)

```python
# Down round Series B cho case NoongSo (gia dinh minh hoa). Don vi: trieu VND; cap table sau Series A tu c2_captable.
# Gia thiet: NDT Series B nam dung ty le b = tien/post-money; phan dieu chinh anti-dilution nam TRONG pre-money (founder ganh).
def issue_round(holders, name, invest, pre, pool_target):
    post = pre + invest; pct = invest / post
    T = sum(holders.values()); esop = holders.get("ESOP", 0.0)
    T_new = (T - esop) / (1 - pct - pool_target)
    holders[name] = holders.get(name, 0.0) + pct * T_new
    holders["ESOP"] = pool_target * T_new
holders = {"Founder A": 5_000_000, "Founder B": 3_000_000, "Founder C": 2_000_000}
for n, i, p in [("Angel", 3_000, 12_000), ("Quy Seed", 15_000, 45_000), ("Quy Series A", 60_000, 200_000)]:
    issue_round(holders, n, i, p, 0.10)
T0 = sum(holders.values()); A_sh = holders["Quy Series A"]
price_A = 60_000 / A_sh                        # gia/CP cua Series A (trieu VND)
invest_B, pre_B = 40_000, 100_000              # pre-money 100.000 < post-money Series A 260.000 => down round
b = invest_B / (pre_B + invest_B)

def solve(mode):
    adj = A_sh                                  # CP Series A quy doi (ban dau)
    for _ in range(200):                        # lap diem co dinh
        T_new = (T0 - A_sh + adj) / (1 - b)
        new_sh = b * T_new
        if mode == "none":
            cp2 = price_A
        elif mode == "wa":
            Afd = T0; Bq = invest_B / price_A; C = new_sh
            cp2 = price_A * (Afd + Bq) / (Afd + C)
        else:                                   # full ratchet: gia chuyen doi = gia vong moi
            cp2 = invest_B / new_sh
        adj = 60_000 / cp2
    return T_new, adj, new_sh

print(f"Gia Series A = {price_A*1e6:,.0f} VND/CP | Series B ty le = {b:.1%} (pre {pre_B:,}, post {pre_B+invest_B:,})")
for mode, label in (("none", "khong bao ve"), ("wa", "weighted average"), ("fr", "full ratchet")):
    T_new, adj, new_sh = solve(mode)
    f = sum(holders[k] for k in ("Founder A", "Founder B", "Founder C")) / T_new
    print(f"{label:17s}: founders {f:.2%} | Series A {adj/T_new:.2%} | Series B {new_sh/T_new:.2%} | Series A quy doi {adj/A_sh:.3f}x so luong CP goc")
```

**Kết quả chạy:**

```text
Gia Series A = 9,774 VND/CP | Series B ty le = 28.6% (pre 100,000, post 140,000)
khong bao ve     : founders 26.85% | Series A 16.48% | Series B 28.57% | Series A quy doi 1.000x so luong CP goc
weighted average : founders 25.49% | Series A 19.27% | Series B 28.57% | Series A quy doi 1.232x so luong CP goc
full ratchet     : founders 13.96% | Series A 42.86% | Series B 28.57% | Series A quy doi 5.000x so luong CP goc
```

#### Phân tích từng bước
1. **Không bảo vệ chống pha loãng**: founders từ 37,60% (sau Series A) còn **26,85%**; Series A từ 23,08% còn 16,48%; đó là chi phí "bình thường" của một vòng bán 28,57%.
2. **Weighted average**: Series A tăng quy đổi thêm khoảng 23,2% số cổ phần (hệ số 1,232), tỷ lệ 19,27%; founders giảm thêm xuống **25,49%** (mất thêm khoảng 1,4 điểm phần trăm).
3. **Full ratchet**: Series A chuyển đổi **như thể đã mua ở giá Series B**: số cổ phần quy đổi gấp 5 lần; tỷ lệ Series A = 60.000/140.000 = **42,86%**; founders chỉ còn **13,96%** (mất 11,5 điểm phần trăm so với weighted average). Series B vẫn 28,57%. Tổng 13,96 + 42,86 + 28,57 + phần ESOP/ nhà đầu tư cũ = 100%.
4. **Hệ quả kinh doanh**: ở mức 13,96%, ba founders (còn chia nhau) khó còn động lực; nhà đầu tư vòng sau cũng thấy nguy cơ "cap table bị hỏng" và có thể từ chối.

#### Diễn giải
Anti-dilution là **bảo hiểm cho nhà đầu tư và chi phí cho founder**; weighted average là thỏa hiệp phổ biến, full ratchet là điều khoản **nặng**, nên chỉ chấp nhận khi hiểu rõ kịch bản. Điều này cũng giải thích vì sao định giá quá cao ở vòng trước (xem 3.2 và 3.3) nguy hiểm: nó đặt một "sàn" khó đạt, và cấu trúc điều khoản biến sai lầm định giá thành thiệt hại cho founder.

#### Bài học và hành động
- Khi đàm phán Series A, mô phỏng **down round -50%** với từng điều khoản anti-dilution.
- Đề nghị weighted average (broad-based) thay full ratchet; thêm "pay-to-play" (nhà đầu tư phải tham gia vòng sau mới giữ quyền) nếu có thể.
- Nếu đã ở trong down round: xem [07 Pivot](./07-pivot.md) và khả năng giảm chi phí; cân nhắc vòng nội bộ/ bridge thay vì vòng định giá thấp.

---

## IV. Ứng dụng cho SME

### 4.1. Quy trình ra quyết định "có nên gọi vốn mạo hiểm?"

```
Bắt đầu
  │
  ├─► Thị trường đủ lớn + cần tăng trưởng nhanh? ──Không──► Bootstrapping / vay / grant
  │        │Có
  ├─► Có PMF sơ bộ (retention, doanh thu)? ───────Không──► Làm MVP, đo (01, 04, 05)
  │        │Có
  ├─► Runway ≥ 9-12 tháng khi bắt đầu gọi? ──────Không──► Cắt chi phí / bridge từ nhà đầu tư cũ
  │        │Có
  └─► Chuẩn bị data room, cap table sạch ──► Gọi vốn
```

### 4.2. Chọn nguồn vốn theo loại hình SME

| Loại SME | Gợi ý | Lý do |
|---|---|---|
| Quán cà phê/nhà hàng/ cửa hàng | Vay, góp vốn đối tác, F&F; hiếm khi phù hợp VC | Doanh thu và tài sản hữu hình, tăng trưởng tuyến tính |
| Shop online/ thương mại | Bootstrapping, vay vốn lưu động | Biên lợi nhuận thấp, cần vốn lưu động |
| SaaS/ nền tảng/ deep tech | Angel, seed, accelerator, VC | Tăng trưởng lũy thừa, chi phí trước doanh thu |
| Sản phẩm tiêu dùng phần cứng | Crowdfunding (pre-order), grant | Kiểm chứng nhu cầu, vốn sản xuất |

### 4.3. Chuẩn bị trước khi gọi

1. **Cap table sạch**: mỗi người nắm bao nhiêu, giấy tờ góp vốn, thỏa thuận cổ đông (xem 9/02).
2. **Vesting founder** áp dụng từ trước (nhà đầu tư sẽ yêu cầu); nếu không có, thương lượng vesting có ghi nhận thời gian đã làm.
3. **Chọn pháp nhân**: công ty cổ phần thường linh hoạt hơn cho gọi vốn nhiều vòng; nếu cần HoldCo nước ngoài thì hỏi luật sư sớm (2.12.3).
4. **Sở hữu trí tuệ thuộc về công ty** (hợp đồng chuyển giao với founder, xem 9/03).
5. **Tuân thủ**: thuế, bảo hiểm xã hội, dữ liệu cá nhân (9/07, 9/06).

### 4.4. Lỗi thường gặp

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| Chạy theo định giá cao nhất | Down round, điều khoản bất lợi | Mô phỏng vòng sau; chọn nhà đầu tư phù hợp |
| Bỏ qua pool ESOP trong so sánh | Đánh giá sai chi phí thật | So sánh founder % sau vòng |
| Bắt đầu gọi khi còn < 6 tháng runway | Mất thế đàm phán | Bắt đầu sớm |
| SAFE/ note chồng nhau không theo dõi | Pha loãng bất ngờ | Cap table động, mô phỏng |
| Không đọc liquidation preference | Nhận ít/không nhận gì khi exit vừa | Chạy waterfall |
| Giao hẹn miệng với F&F | Tranh chấp | Văn bản và sổ cổ đông |
| Dùng mẫu hợp đồng nước ngoài nguyên bản | Rủi ro pháp lý | Luật sư địa phương |

---

## V. Tools & Templates

> Giá "tham khảo, có thể thay đổi" - kiểm tra trang chính thức; tôi chưa tra giá trong lần này nên **không nêu số**.

| Mục đích | Công cụ | Ghi chú |
|---|---|---|
| Cap table | Google Sheets/ Excel (bảng tự lập); Carta, Pulley, v.v. (dịch vụ quản lý cap table) | Với 3-5 cổ đông, bảng tính + mã Python ở trên đủ dùng |
| Mô hình SAFE/ note | Mẫu YC SAFE ([ycombinator.com/safe](https://www.ycombinator.com/safe/)), mô phỏng bằng bảng tính | Mẫu theo luật Mỹ, VN cần luật sư |
| Pitch deck | Google Slides, Canva, Figma | Mẫu 10-12 slide (2.8) |
| Data room | Google Drive/ thư mục chia sẻ có kiểm soát truy cập | Gắn quyền xem, nhật ký truy cập |
| Runway/ burn | Bảng tính cuối tháng; công thức 2.9 | Cập nhật hàng tháng |
| Dashboard nhà đầu tư | [10/09 KPI Dashboard](../10-data-analytics-and-business-intelligence/09-kpi-dashboard-design.md) | Retention, LTV/CAC, burn multiple |

### Template: bảng cap table tối thiểu (Excel/Google Sheets, chưa chạy thử)

| Cột | Công thức gợi ý |
|---|---|
| Cổ đông | tên |
| Loại cổ phần | Phổ thông / Ưu đãi / ESOP |
| Số cổ phần | số nguyên |
| % fully diluted | `=C2/SUM($C$2:$C$20)` |
| Giá/ cổ phần | `=Tiền đầu tư / Số cổ phần` |
| Vesting đến nay | `=IF(m<12,0,MIN(m,48)/48)` |

### Template: checklist data room (rút gọn)

- □ Điều lệ, đăng ký kinh doanh, cap table, thỏa thuận cổ đông
- □ BCTC và tờ khai thuế 2-3 năm
- □ Hợp đồng khách hàng/ nhà cung cấp lớn
- □ Hợp đồng lao động, ESOP, cam kết bảo mật/ chuyển giao IP
- □ Báo cáo cohort, doanh thu, CAC, retention

---

## VI. Bài tập thực hành

**Bài 1 (pre/post).** Startup nhận 5 tỷ VND ở pre-money 20 tỷ VND. Tính post-money và tỷ lệ nhà đầu tư nắm.

**Bài 2 (SAFE).** Nhà đầu tư đưa 250.000 USD bằng post-money SAFE, cap 5 triệu USD. Tính tỷ lệ sở hữu theo cap.

**Bài 3 (vesting).** Founder có 2.000.000 cổ phần, vesting 48 tháng, cliff 12 tháng, rời công ty tháng 30. Số cổ phần đã vested?

**Bài 4 (liquidation preference).** Nhà đầu tư đầu tư 20.000 triệu để nắm 25%, bán công ty giá 50.000 triệu. So sánh 1x non-participating và 1x participating.

**Bài 5 (runway, burn multiple).** Tiền mặt 4.500 triệu, chi phí 600 triệu/tháng, doanh thu 150 triệu/tháng, net new ARR trong năm là 1.200 triệu. Tính runway tĩnh và burn multiple.

**Bài 6 (pool shuffle).** Founder nắm 100%. Vòng đầu bán 25% cho nhà đầu tư, pool ESOP 10% post-money nằm trong pre-money. Founder còn bao nhiêu?

**Bài 7 (pha loãng).** Sau bài 6, vòng sau bán 20% (không top-up pool). Founder còn bao nhiêu (bỏ qua mua lại)?

**Bài 8 (anti-dilution).** Trước down round có 8.000.000 cổ phần fully diluted, giá chuyển đổi ban đầu 1,00 USD. Vòng mới bán 500.000 USD với giá 0,40 USD/cổ phần. Tính giá chuyển đổi mới theo weighted average.

**Bài 9 (suy luận).** Vì sao founder không nên chỉ nhìn "định giá pre-money" khi so sánh hai term sheet?

**Bài 10 (pháp lý, thảo luận).** Startup VN muốn nhận SAFE từ nhà đầu tư nước ngoài. Liệt kê ba câu hỏi bạn cần hỏi luật sư.

### Đáp án (đã tính bằng mã)

1. Post = 20 + 5 = **25 tỷ**; tỷ lệ = 5/25 = **20%**.
2. 250.000/5.000.000 = **5%**.
3. Vested = 2.000.000 x 30/48 = **1.250.000** (62,5%).
4. Non-participating: max(20.000 lấy lại, 25% x 50.000 = 12.500) = **20.000**; founders/ cổ đông khác nhận 30.000. Participating: 20.000 + 25% x 30.000 = **27.500**; còn lại 22.500. Chênh 7.500 chuyển từ cổ đông khác sang nhà đầu tư.
5. Net burn = 600 - 150 = 450; runway = 4.500/450 = **10 tháng**. Burn multiple = (450 x 12)/1.200 = 5.400/1.200 = **4,5** (dùng net burn, không dùng chi phí gộp). Mức 4,5 cao hơn các ngưỡng tham khảo ở 2.9, cần cải thiện hiệu quả vốn.
6. Tổng pha loãng = 25% + 10% = 35% nên founder còn **65%**.
7. 65% x (1 - 0,20) = **52%**.
8. A = 8.000.000; B = 500.000/1,00 = 500.000; C = 500.000/0,40 = 1.250.000; $CP_2 = 1{,}00\times(8{,}0+0{,}5)/(8{,}0+1{,}25) = 0{,}9189$ USD.
9. Vì pool ESOP, liquidation preference, anti-dilution, quyền veto quyết định phần founder thật sự nhận và quyền kiểm soát; hai term sheet cùng pre-money có thể cho founder % và tiền exit khác nhau nhiều.
10. Gợi ý: (a) công cụ có được công nhận và đăng ký đầu tư thế nào theo luật VN; (b) có cần HoldCo nước ngoài và hệ quả thuế/ chuyển nhượng; (c) điều khoản chuyển đổi, bảo vệ thiểu số tuân thủ Luật Doanh nghiệp/ Đầu tư hiện hành thế nào.

---

## PHỤ LỤC: CHECKLIST GỌI VỐN KHỞI NGHIỆP TỔNG HỢP

### Checklist trước khi gọi vốn

- □ Đã xác định mô hình có hợp với vốn mạo hiểm (1.5) hay nên bootstrapping/ vay.
- □ Có bằng chứng PMF sơ bộ (retention, doanh thu, phỏng vấn) ([05](./05-product-market-fit.md)).
- □ Runway ≥ 9-12 tháng khi bắt đầu gọi; biết mình có default alive hay không (2.9).
- □ Cap table sạch, thỏa thuận cổ đông rõ, vesting founder (2.3).
- □ IP thuộc về công ty (9/03); dữ liệu cá nhân tuân thủ (9/07).
- □ Pitch deck 10-12 slide, data room sẵn sàng (2.8).
- □ Danh sách nhà đầu tư phù hợp giai đoạn/ ngành, ưu tiên giới thiệu ấm.

### Checklist khi nhận term sheet

- □ Đã hỏi rõ pre hay post; so sánh theo % founder sau vòng gồm pool ESOP.
- □ Đã chạy waterfall với ≥ 4 mức exit (2.4, 3.4).
- □ Liquidation preference là 1x non-participating? Không có bội số > 1x?
- □ Anti-dilution là weighted average (broad-based), không phải full ratchet?
- □ HĐQT, quyền veto, drag-along, tag-along cân bằng (2.7).
- □ Vesting, acceleration, good/bad leaver hợp lý.
- □ Đã đối chiếu pháp luật VN và hỏi luật sư; thuế chuyển nhượng vốn (2.12.4).

### Checklist sau khi nhận vốn

- □ Cập nhật cap table và sổ cổ đông theo thủ tục luật định.
- □ Lập ngân sách theo runway; đặt cột mốc cho vòng sau.
- □ Báo cáo nhà đầu tư định kỳ; dashboard KPI.
- □ Giữ kỷ luật chi tiêu; theo dõi burn multiple.

### Bảng công thức/ chỉ số tổng hợp

| Chỉ số | Công thức | Ghi chú |
|---|---|---|
| Post-money | Pre-money + tiền đầu tư | 2.1 |
| Tỷ lệ nhà đầu tư | Tiền đầu tư / Post-money | 2.1 |
| Sở hữu sau nhiều vòng | Sở hữu đầu x tích (1 - d_i) | 2.2 |
| Vested | N x min(m,48)/48 nếu m ≥ 12, ngược lại 0 | 2.3 |
| Điểm chuyển đổi non-participating | Tiền đầu tư / tỷ lệ sở hữu | 2.4 (20.000/25% = 80.000) |
| Participating | Ưu tiên + tỷ lệ x (Giá bán - ưu tiên) | 2.4 |
| Weighted average | CP_2 = CP_1 x (A+B)/(A+C) | 2.5 |
| Full ratchet | CP_2 = giá vòng mới | 2.5 |
| SAFE post-money (theo cap) | Tiền / Cap | 2.6 |
| Giá chuyển đổi | min((1-d) x giá vòng, Cap/CP) | 2.6, đơn giản hóa |
| Runway | Tiền mặt / net burn | 2.9 |
| Burn multiple | Net burn / net new ARR | 2.9 |
| VC method | Post = Exit x Giữ lại / MOIC | 2.1.3 |

---

*Tài liệu tham khảo: YC, "The SAFE" và SAFE User Guide ([ycombinator.com/safe](https://www.ycombinator.com/safe/)); Paul Graham, "Default Alive or Default Dead?" ([paulgraham.com/aord.html](https://paulgraham.com/aord.html)); Fortune, "Timeline: Where Facebook got its funding" (2011) và các bài WeWork 13-16/9/2019 ([1](https://fortune.com/2019/09/13/wework-cuts-power-of-founder-adam-neumann-to-get-its-ipo-back-on-track/), [2](https://fortune.com/2019/09/16/wework-ipo-date-postpone-delay/)); The Block/ Decrypt/ Blockworks về Sky Mavis Series B (10/2021); VinVentures "Vietnam Tech & Venture Capital Outlook 2025" qua [Vietnam News](https://vietnamnews.vn/economy/1763677/venture-capital-falls-for-fifth-straight-year-in-2025.html); e-Conomy SEA 2025 (Google, Temasek, Bain) qua [Tuổi Trẻ](https://news.tuoitre.vn/private-funding-in-southeast-asia-digital-economy-lags-global-level-report-says-103251111152800135.htm) và [VietnamNet](https://vietnamnet.vn/en/vietnam-s-digital-economy-hits-usd-39-billion-ai-and-e-commerce-drive-growth-2466540.html); báo cáo Vietnam Innovation and Private Capital qua [The Star](https://www.thestar.com.my/business/business-news/2026/06/02/ai-lure-to-vietnam-private-capital-market-after-prolonged-slowdown); Luật Hỗ trợ DNNVV 04/2017/QH14, NĐ 38/2018, NĐ 80/2021, NĐ 210/2025/NĐ-CP ([Thư viện Pháp luật](https://thuvienphapluat.vn/van-ban/Doanh-nghiep/Nghi-dinh-210-2025-ND-CP-sua-doi-Nghi-dinh-38-2018-ND-CP-630031.aspx)); Nghị quyết 198/2025/QH15 ([Thư viện Pháp luật](https://thuvienphapluat.vn/van-ban/Doanh-nghiep/Resolution-198-2025-QH15-special-mechanisms-and-policies-for-the-private-sector-development-659738.aspx)); Luật Thuế TNCN 109/2025/QH15; [e27 về HoldCo offshore](https://e27.co/born-in-vietnam-incorporated-elsewhere-why-startups-move-their-holding-companies-offshore-20261202/). Các nguồn pháp lý và báo cáo thị trường chỉ đọc qua tóm tắt tra cứu; cần đối chiếu văn bản gốc. Tài liệu không phải tư vấn đầu tư/ pháp lý.*
