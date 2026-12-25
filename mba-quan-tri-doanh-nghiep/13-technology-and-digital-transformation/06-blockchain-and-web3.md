# 06. Blockchain & Web3 - Khi nào cần, khi nào không, và ứng dụng trong doanh nghiệp

> **Mục tiêu**: Giúp chủ SME hiểu blockchain giải quyết đúng vấn đề gì, tự kiểm tra xem dự án của mình có cần nó hay chỉ cần cơ sở dữ liệu thường, tính chi phí - lợi ích bằng tiền, và nắm rủi ro, pháp lý tài sản số tại Việt Nam. File này **không tư vấn đầu tư** vào tiền mã hóa hay token, và **không tư vấn pháp lý**.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST BLOCKCHAIN & WEB3 TỔNG HỢP](#phụ-lục-checklist-blockchain--web3-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà blockchain được thiết kế để giải quyết

Hãy tưởng tượng 4 bên cùng làm một lô cà phê xuất khẩu: nông hộ, nhà thu mua, nhà xuất khẩu, nhà nhập khẩu. Mỗi bên giữ một cuốn sổ riêng. Khi số liệu lệch (khối lượng, ngày thu hoạch, vườn nào), câu hỏi là: **sổ của ai đúng, và ai được quyền sửa sổ?**

Có hai cách giải:

| Cách | Ai giữ sổ | Điểm mạnh | Điểm yếu |
|------|-----------|-----------|----------|
| **Một bên trung gian tin cậy** (ngân hàng, sàn, hiệp hội, phần mềm của bên mạnh nhất) | Một tổ chức | Rẻ, nhanh, dễ sửa lỗi, rõ trách nhiệm | Phải tin bên đó; họ có thể sửa, khóa, tăng phí |
| **Sổ cái dùng chung nhiều bên cùng giữ** (blockchain / distributed ledger) | Nhiều bên, mỗi bên một bản sao | Khó một bên lén sửa; không cần một "ông chủ sổ" | Chậm hơn, đắt hơn, khó sửa sai, cần thỏa thuận quản trị |

**Tại sao blockchain tồn tại?** Bối cảnh gốc là tiền điện tử ngang hàng: năm **2008**, một người (hoặc nhóm) dùng bút danh **Satoshi Nakamoto** công bố bản mô tả Bitcoin, giải bài toán "chi tiêu hai lần" (double spending) mà không cần ngân hàng. Trước đó đã có các mảnh ghép: Haber và Stornetta (1991) nêu chuỗi dấu thời gian bằng hàm băm; Merkle đề xuất cây băm (cuối thập niên 1970). Bitcoin ghép chúng với cơ chế đồng thuận chống gian lận. Ethereum (mạng chạy từ 2015, do Vitalik Buterin đề xuất) thêm **hợp đồng thông minh** (smart contract) để chạy mã trên sổ cái.

**Bản chất cần nhớ**: blockchain chủ yếu bảo đảm *"dữ liệu đã ghi khó bị sửa lén và các bên thống nhất về thứ tự ghi"*. Nó **không** bảo đảm dữ liệu ghi vào là **đúng sự thật**.

### 1.2. Định nghĩa các khái niệm nền tảng

| Thuật ngữ | Giải thích cho người mới |
|-----------|--------------------------|
| **Sổ cái phân tán (DLT)** | Cơ sở dữ liệu được nhiều nút (node) cùng giữ bản sao; blockchain là một loại DLT |
| **Hàm băm (hash)** | "Dấu vân tay" của dữ liệu: đổi một ký tự thì dấu vân tay đổi hoàn toàn |
| **Khối (block) và chuỗi** | Mỗi khối chứa nhiều giao dịch và hash của khối trước |
| **Đồng thuận (consensus)** | Quy tắc để các nút đồng ý khối nào hợp lệ |
| **Khóa riêng (private key)** | Chuỗi bí mật để ký giao dịch; mất là mất quyền, lộ là mất tài sản |
| **Token** | Đơn vị ghi nhận trên chuỗi (đại diện tiền, quyền, điểm thưởng, tài sản...) |
| **Smart contract** | Chương trình chạy trên chuỗi, tự thực thi khi đủ điều kiện |
| **Oracle** | Cầu nối đưa dữ liệu ngoài đời (giá, nhiệt độ, kết quả giao hàng) vào smart contract |
| **Web3** | Cách gọi chung cho ứng dụng dựa trên blockchain, người dùng tự giữ khóa và tài sản số; là khẩu hiệu hơn là chuẩn kỹ thuật |
| **DeFi, NFT, DAO, Stablecoin** | Dịch vụ tài chính phi tập trung; token không thay thế được; tổ chức quản trị bằng token; token neo giá theo tiền pháp định hoặc tài sản |

### 1.3. Ba "thế hệ" kỳ vọng và thực tế

```
  2009-2015          2015-2019                    2020-2026
  Bitcoin            "Blockchain cho              Tập trung vào:
  (tiền số)          doanh nghiệp" bùng nổ        - thanh toán/stablecoin
                     (nhiều dự án thí điểm        - token hóa tài sản
                     lớn, nhiều dự án dừng)       - tuân thủ (truy xuất, chứng chỉ)
                                                  + khung pháp lý dần hình thành
```

Giai đoạn 2017-2019, nhiều doanh nghiệp thử blockchain vì "sợ tụt hậu". Bài học phần III: công nghệ **chạy được** chưa có nghĩa **mạng lưới được chấp nhận** và có lãi.

### 1.4. Bằng chứng và phê bình (đọc trước khi tin quảng cáo)

- **Nhóm MERL Tech (Burg, Murphy, Pétraud, 2018)** rà 43 trường hợp ứng dụng blockchain trong phát triển quốc tế được quảng bá mạnh, và **không tìm thấy tài liệu chứng minh kết quả** như tuyên bố; các công ty được hỏi không chia sẻ dữ liệu. Lưu ý: đó là **thiếu bằng chứng**, không phải "tỷ lệ thất bại 100%" (chính nhóm tác giả đã đính chính cách báo chí diễn giải). Xem [ICTworks](https://www.ictworks.org/blockchain-impact-failure/).
- **NIST IR 8202** (Yaga, Mell, Roby, Scarfone, 2018) là tài liệu tổng quan trung lập của Viện Tiêu chuẩn Mỹ, nêu cả giới hạn và các ngộ nhận. Xem [NIST](https://csrc.nist.gov/pubs/ir/8202/final).
- **Wüst và Gervais (2018), "Do you need a Blockchain?"** đề xuất cây quyết định: chỉ hợp lý khi nhiều bên không tin nhau cùng ghi dữ liệu và không có bên thứ ba tin cậy. Bài này cũng bị phê bình là còn lạc quan với blockchain (ví dụ blog của David Rosenthal). Xem [IACR ePrint 2017/375](https://eprint.iacr.org/2017/375).

> **Thông điệp cho người mới**: câu hỏi đúng không phải "làm sao dùng blockchain?" mà là "vấn đề tin cậy nào đang làm tôi mất tiền, và cách rẻ nhất để giải nó là gì?".

---

## II. Chi tiết từng thành phần

### 2.1. Blockchain hoạt động thế nào

#### 2.1.1. Chuỗi hash - vì sao sửa lén bị phát hiện

```
 Khối 1                  Khối 2                  Khối 3
+----------------+      +----------------+      +----------------+
| dữ liệu: lô 1  |      | dữ liệu: lô 2  |      | dữ liệu: lô 3  |
| hash trước: 0  |<-----| hash trước: H1 |<-----| hash trước: H2 |
| hash: H1       |      | hash: H2       |      | hash: H3       |
+----------------+      +----------------+      +----------------+
 Sửa "lô 2" -> H2 đổi -> Khối 3 (đang lưu H2 cũ) không khớp -> bị phát hiện
```

#### 2.1.2. Mã Python minh họa (đã chạy) - và điểm yếu của nó

```python
import hashlib, json

def h(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

def build(records):
    prev, chain = "0" * 64, []
    for d in records:
        hh = h({"prev": prev, "data": d})
        chain.append({"prev": prev, "data": d, "hash": hh})
        prev = hh
    return chain

def verify(chain):                      # trả None nếu hợp lệ, hoặc vị trí khối lỗi
    prev = "0" * 64
    for i, b in enumerate(chain):
        if b["prev"] != prev or b["hash"] != h({"prev": b["prev"], "data": b["data"]}):
            return i
        prev = b["hash"]
    return None

ch = build([{"lo": "CF-001", "kg": 1200}, {"lo": "CF-002", "kg": 950}, {"lo": "CF-003", "kg": 1100}])
print(verify(ch), ch[-1]["hash"][:16])          # None cf8f95d783b23a5f
ch[1]["data"]["kg"] = 1950                      # sửa lén
print(verify(ch))                               # 1
ch2 = build([b["data"] for b in ch])            # kẻ giữ sổ tính lại TOÀN BỘ chuỗi
print(verify(ch2), ch2[-1]["hash"][:16])        # None ac1be54b30676ff7
```

**Diễn giải (quan trọng)**: nếu chỉ **một** bên giữ sổ, họ có thể tính lại cả chuỗi và vẫn "hợp lệ". Muốn phát hiện, phải có người **khác** giữ hash cuối (`cf8f95...`) để so. Đó là lý do: (1) blockchain cần **nhiều bên giữ bản sao và đồng thuận**; (2) một SME đôi khi chỉ cần **"neo hash"** (anchoring): định kỳ gửi hash cuối cho đối tác, hiệp hội, công chứng điện tử hoặc đóng dấu thời gian, thay vì dựng cả blockchain.

### 2.2. Đồng thuận và các loại chuỗi

#### 2.2.1. Cơ chế đồng thuận

| Cơ chế | Cách chống gian lận | Đánh đổi |
|--------|--------------------|----------|
| **Proof of Work (PoW)** | Phải tốn điện tính toán mới được thêm khối (Bitcoin) | Tốn năng lượng, chậm |
| **Proof of Stake (PoS)** | Đặt cọc token, gian lận bị phạt (Ethereum từ 9/2022) | Tập trung về người nhiều vốn; phức tạp. Ethereum công bố giảm tiêu thụ điện khoảng 99,95% sau chuyển đổi ([ước tính trước chuyển đổi của Ethereum Foundation](https://blog.ethereum.org/2021/05/18/country-power-no-more/)) |
| **Đồng thuận kiểu bỏ phiếu (BFT, PBFT, Raft...)** | Các nút đã được cấp phép biểu quyết | Nhanh, rẻ nhưng phải biết và quản lý người tham gia |

#### 2.2.2. Public, consortium, private

| Tiêu chí | **Public** (Bitcoin, Ethereum) | **Consortium / permissioned** (Hyperledger Fabric...) | **Private** (một tổ chức) |
|----------|--------------------------------|-------------------------------------------------------|---------------------------|
| Ai tham gia | Ai cũng được | Các tổ chức được mời | Một tổ chức |
| Tốc độ, chi phí | Phí biến động, công khai | Nhanh, chi phí hạ tầng | Nhanh, rẻ nhất trong ba |
| Riêng tư | Dữ liệu công khai | Có kênh riêng, phân quyền | Kín |
| Có đáng gọi là "phi tập trung"? | Cao (tùy mạng) | Trung bình | Thấp: thường **cơ sở dữ liệu + log bất biến** là đủ |

**Tại sao private blockchain hay bị hỏi "để làm gì?"** Vì khi một tổ chức nắm hết quyền, lợi ích "không ai sửa lén được" gần như mất (xem 2.1.2), còn chi phí và độ phức tạp vẫn còn.

### 2.3. Smart contract và bài toán oracle

- **Smart contract**: ví dụ "khi nhà nhập khẩu xác nhận đã nhận hàng, tự giải ngân 30% còn lại". Lợi: không cần đối chiếu thủ công. Hại: **mã có lỗi thì lỗi cũng tự thực thi**; sửa khó; tranh chấp ngoài đời (hàng ẩm, mốc) mã không tự xử được.
- **Oracle**: chuỗi không biết nhiệt độ kho hay hàng đã đến cảng. Nguồn dữ liệu đó (cảm biến IoT, người nhập, API) là **điểm yếu nhất**. Công thức ngắn: *rác vào, rác bất biến*. Với cảm biến, xem [`07-iot-internet-of-things.md`](./07-iot-internet-of-things.md).
- **Giá trị pháp lý**: Luật Giao dịch điện tử 20/2023/QH15 (hiệu lực 01/7/2024) công nhận thông điệp dữ liệu và hợp đồng điện tử, nhưng việc một đoạn mã tự thực thi trên chuỗi có tạo thành hợp đồng hợp lệ trong tình huống cụ thể hay không **cần luật sư đối chiếu văn bản hiện hành** (Bộ luật Dân sự, luật chuyên ngành).

### 2.4. Phép thử "có cần blockchain không?"

#### 2.4.1. Cây quyết định (ý tưởng dựa trên Wüst-Gervais, viết lại cho SME)

```
Có dữ liệu cần lưu và chia sẻ?  --không--> KHÔNG CẦN
            | có
Từ 2 tổ chức độc lập cùng GHI?  --không--> Cơ sở dữ liệu thường
            | có
Có bên trung gian mà mọi người tin & chấp nhận phí?  --có--> Dùng họ (SaaS/sàn/hiệp hội)
            | không
Các bên có lợi ích trái nhau, sợ bị bên khác sửa?  --không--> DB dùng chung + phân quyền
            | có
Người tham gia cố định, đã biết danh tính?  --có--> Cân nhắc permissioned
            | không
Cần ai cũng kiểm tra được, chấp nhận phí/công khai?  --có--> Cân nhắc public chain
            | không
                         -> Xem lại thiết kế
```

#### 2.4.2. Bảng chấm điểm nhanh (mỗi ý "có" được 1 điểm)

| # | Câu hỏi | Vì sao hỏi |
|---|---------|-----------|
| 1 | Nhiều bên độc lập cùng ghi? | Nếu chỉ một bên, không cần đồng thuận |
| 2 | Họ không hoàn toàn tin nhau? | Nếu tin, DB chung là đủ |
| 3 | Không ai được/muốn làm chủ sổ? | Đây là điểm blockchain tạo khác biệt |
| 4 | Lịch sử bị sửa lén gây thiệt hại đáng kể? | Đo bằng tiền (ALE, mục 2.6) |
| 5 | Dữ liệu đầu vào xác minh được ngoài đời? | Nếu không, blockchain chỉ lưu lời khai |
| 6 | Các bên chủ chốt cam kết tham gia? | Mạng không người dùng = chi phí chết |

**Diễn giải**: 0-3 điểm: dùng công cụ thường. 4-5 điểm: thử nghiệm nhỏ, so sánh với phương án DB dùng chung. 6 điểm: đáng làm nghiên cứu khả thi nghiêm túc. Đây là **công cụ sàng lọc do người viết đề xuất**, không phải chuẩn khoa học.

### 2.5. Ứng dụng doanh nghiệp

| Ứng dụng | Vấn đề giải quyết | Phương án thay thế rẻ hơn | Lưu ý cho SME Việt |
|----------|-------------------|---------------------------|--------------------|
| **Truy xuất nguồn gốc** | Chứng minh xuất xứ, thu hồi nhanh | DB + QR + chữ ký số | Theo một nguồn nghiên cứu, hệ thống truy xuất nông sản quốc gia vận hành từ 1/7/2026 ([nguồn](https://nghiencuu.tapchikinhtetaichinh.vn/ung-dung-blockchain-vao-chuoi-cung-ung-trong-nganh-thuc-pham-tai-viet-nam-168705.html)); cần đối chiếu với cơ quan quản lý ngành |
| **Chứng chỉ, hồ sơ, bằng cấp** | Chống giả mạo | Chữ ký số công cộng, mã tra cứu | Neo hash thường đủ |
| **Thanh toán quốc tế bằng stablecoin** | Chuyển tiền xuyên biên giới nhanh | Ngân hàng, cổng thanh toán | **Ở VN không coi tài sản mã hóa là phương tiện thanh toán hợp pháp** (cần đối chiếu Nghị định 52/2024/NĐ-CP và văn bản Ngân hàng Nhà nước) |
| **Token hóa tài sản** (hàng, bất động sản, trái phiếu) | Chia nhỏ, chuyển nhượng | Cổ phần, trái phiếu truyền thống | Chịu khung thí điểm và luật chứng khoán; đừng tự phát hành |
| **Điểm thưởng liên minh** | Nhiều shop dùng chung điểm | Nền tảng loyalty tập trung | Hiếm khi cần chuỗi |
| **Tự động hóa đối soát** | Giảm đối chiếu thủ công | API, workflow ([`08-automation-and-rpa.md`](./08-automation-and-rpa.md)) | Chuỗi chỉ đáng khi nhiều bên không chung hệ thống |

**Web3 cho marketing** (NFT, token cộng đồng): rủi ro uy tín cao (giá token sụp, khách nghĩ là đầu tư). Nếu mục tiêu chỉ là khách quay lại, chương trình thành viên thường hiệu quả hơn (xem [`11-enterpreneurship-and-innovation/03-business-model-innovation.md`](../11-enterpreneurship-and-innovation/03-business-model-innovation.md) để xem mô hình doanh thu).

### 2.6. Chi phí và cách tính bằng tiền

#### 2.6.1. Tại sao phải tính TCO, không chỉ giá phát triển?

Chi phí lớn thường nằm **ngoài mã**: thu thập dữ liệu, đào tạo, vận hành nút, kiểm toán mã, hỗ trợ đối tác, sửa lỗi, rời bỏ nền tảng.

$$TCO_n = I_0 + \sum_{t=1}^{n} \frac{O_t}{(1+r)^t}$$

- $I_0$: chi phí ban đầu (phát triển, khảo sát dữ liệu, đào tạo); $O_t$: chi phí vận hành năm $t$; $r$: suất chiết khấu.

$$NPV = -I_0 + \sum_{t=1}^{n} \frac{B_t - O_t}{(1+r)^t}$$

- $B_t$: lợi ích năm $t$ (thiệt hại kỳ vọng tránh được + tiết kiệm + giá bán tăng thêm).

**Rủi ro kỳ vọng (Annualized Loss Expectancy)**: $ALE = P \times L$ (xác suất xảy ra trong năm nhân thiệt hại). Lợi ích một biện pháp bằng $ALE_{trước} - ALE_{sau} - C$ (chi phí biện pháp mỗi năm). Vì sao dùng nó: blockchain thường được bán bằng lời "an toàn hơn", còn ALE bắt bạn nói **an toàn hơn bao nhiêu tiền**.

#### 2.6.2. Hạn chế của phép tính

$P$ hầu như luôn là ước đoán. Cách làm đúng: tính **ngưỡng hòa vốn** ($P$ tối thiểu để NPV = 0) và phân tích độ nhạy, thay vì tin một con số (làm ở case 3.5).

### 2.7. Rủi ro

| Nhóm | Ví dụ | Giảm thiểu |
|------|-------|-----------|
| **Khóa và quyền ký** | Lộ, mất khóa; ủy quyền cũ quên thu hồi | Đa chữ ký, phần cứng giữ khóa, thu hồi quyền định kỳ, tách người |
| **Lỗi mã, cầu nối (bridge)** | Lỗ hổng smart contract, bridge bị chiếm | Kiểm toán độc lập, giới hạn hạn mức, giám sát bất thường |
| **Dữ liệu đầu vào** | Khai sai vườn, sai khối lượng | Đối chiếu ngoài đời, kiểm tra ngẫu nhiên |
| **Riêng tư** | Ghi dữ liệu cá nhân lên chuỗi rồi **không xóa được** | Chỉ ghi hash; dữ liệu gốc để ngoài chuỗi ([`9-business-law-and-ethics/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md)) |
| **Quản trị mạng** | Ai quyết khi tranh chấp, ai trả phí, ai rời đi | Quy chế bằng văn bản **trước** khi viết mã |
| **Lừa đảo** | "Lãi cố định", "sàn" giả, đa cấp token | Cam kết lợi nhuận cao là cờ đỏ; kiểm tra danh sách được cấp phép |
| **Pháp lý** | Giao dịch, phát hành ngoài khung | Hỏi luật sư, đối chiếu văn bản hiện hành |

Về phòng thủ khóa, tài khoản và ứng cứu sự cố: [`05-cybersecurity.md`](./05-cybersecurity.md).

### 2.8. Pháp lý tài sản số tại Việt Nam (tra tháng 12/2026 - cần đối chiếu văn bản hiện hành)

| Văn bản | Nội dung chính (theo nguồn tra được) |
|---------|--------------------------------------|
| **Luật Công nghiệp công nghệ số 71/2025/QH15** (thông qua 14/6/2025, hiệu lực 01/01/2026) | Lần đầu có khung luật cho tài sản số; đã được sửa đổi một phần bởi văn bản sau (xem văn bản hợp nhất). [Thư viện Pháp luật](https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Luat-Cong-nghiep-cong-nghe-so-2025-so-71-2025-QH15-621341.aspx) |
| **Nghị quyết 05/2025/NQ-CP** (9/9/2025, thí điểm 5 năm) | Tài sản mã hóa **không** gồm chứng khoán và dạng số của tiền pháp định; tổ chức phát hành phải là công ty TNHH/cổ phần VN, tài sản cơ sở là tài sản thực; theo tóm tắt, chỉ chào bán cho nhà đầu tư nước ngoài; giao dịch bằng VND; tổ chức thị trường giao dịch cần vốn điều lệ tối thiểu 10.000 tỷ đồng, sở hữu nước ngoài tối đa 49%. [LuatVietnam](https://luatvietnam.vn/linh-vuc-khac/nghi-quyet-05-ve-tai-san-so-tong-hop-6-noi-dung-dang-chu-y-883-104054-article.html) |
| **Thông tư 32/2026/TT-BTC** (27/3/2026) | Không chịu GTGT; cá nhân chuyển nhượng qua tổ chức cung cấp dịch vụ tại VN chịu TNCN 0,1% trên giá chuyển nhượng mỗi lần; tổ chức trong nước chịu TNDN 20% trên thu nhập. [LuatVietnam](https://luatvietnam.vn/thue/thong-tu-32-2026-tt-btc-huong-dan-thue-gtgt-thue-tndn-thue-tncn-cho-tai-san-ma-hoa-430176-d1.html) |
| **Nghị định 284/2026/NĐ-CP** (16/7/2026, hiệu lực 1/9/2026) | Xử phạt vi phạm hành chính; tối đa 200 triệu đồng (tổ chức), 100 triệu đồng (cá nhân). [LuatVietnam](https://luatvietnam.vn/tin-van-ban-moi/da-co-nghi-dinh-284-2026-nd-cp-quy-dinh-xu-phat-vi-pham-hanh-chinh-ve-tai-san-ma-hoa-186-110570-article.html). Một bài báo nêu cá nhân trong nước giao dịch ngoài tổ chức được cấp phép bị phạt 30-50 triệu đồng ([nguồn](https://doanhnhan.baophapluat.vn/phat-toi-50-trieu-dong-neu-nha-dau-tu-giao-dich-tai-san-ma-hoa-trai-phep.html)) - chưa đối chiếu điều khoản gốc |
| **Thông tư 165/2026/TT-BTC** (31/10/2026, hiệu lực 18/12/2026) | Chế độ báo cáo, công bố thông tin trên thị trường tài sản mã hóa |

**Trạng thái cấp phép**: theo [FireAnt](https://fireant.vn/bai-viet/cuoc-dua-san-tai-san-ma-hoa-10000-ty-dong-buoc-sang-giai-doan-moi/43199627), tính đến **17/12/2026 chưa có thông báo công khai** nào cho thấy Bộ Tài chính đã cấp giấy phép sàn đầu tiên (5 hồ sơ qua vòng thẩm định ban đầu). Trước khi giao dịch, **kiểm tra trên trang Bộ Tài chính**. Lưu ý thêm: nghĩa vụ giao dịch qua tổ chức được cấp phép được cho là gắn với mốc sau giấy phép đầu tiên một khoảng thời gian; người viết **chưa kiểm chứng lại trên văn bản gốc**, cần đọc Nghị quyết 05 và Nghị định 284 cùng nhau.

> **Hệ quả thực tế cho SME**: đừng nhận thanh toán bằng tiền mã hóa; đừng phát hành token gọi vốn khi chưa có tư vấn pháp lý; nếu công ty nắm giữ tài sản số, hỏi kế toán cách ghi sổ và thuế trước.

### 2.9. Các mảnh ghép Web3: hiểu để không bị dẫn dắt

#### 2.9.1. Stablecoin

- **Vấn đề giải quyết**: tiền mã hóa biến động quá mạnh để định giá hàng; stablecoin cố giữ giá 1:1 với một đồng tiền bằng tài sản dự trữ (hoặc thuật toán).
- **Giới hạn**: giữ neo hay không phụ thuộc **chất lượng dự trữ và quyền quy đổi**. Loại neo bằng thuật toán từng sụp đổ (TerraUSD, 5/2022).
- **Pháp lý quốc tế**: Mỹ ký đạo luật GENIUS (7/2025) và EU áp dụng khung MiCA (2024) cho stablecoin; đây là kiến thức nền, hãy đối chiếu tình trạng hiện hành. Việc nước khác cho phép **không** làm nó hợp pháp ở Việt Nam.

#### 2.9.2. Token hóa tài sản

Token hóa là tạo token đại diện quyền đối với một tài sản ngoài đời (hàng trong kho, khoản phải thu, trái phiếu). Logic: chia nhỏ và chuyển nhượng dễ hơn. Câu hỏi quyết định không nằm ở kỹ thuật:

| Câu hỏi | Vì sao quan trọng |
|---------|-------------------|
| Token cho quyền **pháp lý** gì? | Nếu không có hợp đồng ràng buộc, token chỉ là bản ghi |
| Ai giữ tài sản thật, ai kiểm đếm? | Lại là bài toán oracle và trung gian tin cậy |
| Người mua được thanh lý thế nào khi tổ chức phát hành phá sản? | Quyết định rủi ro thật |
| Có phải chứng khoán không? | Nếu có, chịu luật chứng khoán, không phải khung tài sản mã hóa |

#### 2.9.3. DeFi, NFT, DAO

| Khái niệm | Ý tưởng | Rủi ro chính với SME |
|-----------|---------|---------------------|
| **DeFi** | Vay, cho vay, đổi tài sản bằng smart contract | Lỗi mã, thanh lý tự động, không có nơi khiếu nại |
| **NFT** | Token duy nhất gắn với một đối tượng | Mua token **không** đương nhiên là mua bản quyền; thanh khoản thấp |
| **DAO** | Biểu quyết bằng token | Người nhiều token chi phối; tư cách pháp nhân không rõ |

#### 2.9.4. Kiến trúc on-chain / off-chain khuyến nghị

```
 [Nguồn dữ liệu]        [Ngoài chuỗi]                 [Trên chuỗi / điểm neo]
 nông hộ, cảm biến ---> CSDL: dữ liệu chi tiết, ----> chỉ hash + dấu thời gian
 cân điện tử            ảnh, dữ liệu cá nhân          + mã lô
                        (phân quyền, sửa/xóa được)    (không chứa thông tin cá nhân)
```

**Tại sao chia như vậy?** Dữ liệu cá nhân cần sửa và xóa được, còn chuỗi thì không; dung lượng lớn đẩy phí lên cao; đối tác vẫn kiểm chứng được file bằng cách băm lại và so hash. Lưu ý: hash của dữ liệu cá nhân ít biến thể (số điện thoại, số căn cước) có thể bị đoán ngược, nên không coi việc băm là ẩn danh.

---

## III. Case Studies thực tế

### 3.1. Case study thành công: Walmart truy xuất xoài bằng Hyperledger Fabric (2016-2018)

#### Bối cảnh

Khi có nghi ngờ nhiễm khuẩn thực phẩm, nhà bán lẻ cần biết **lô nào, từ trang trại nào**. Walmart cùng IBM thử ghi dữ liệu truy xuất trên Hyperledger Fabric (chuỗi permissioned, thuộc Linux Foundation).

#### Số liệu công khai

Theo [LF Decentralized Trust](https://lfdecentralizedtrust.org/case-studies/walmart-case-study): truy nguồn gốc xoài bán tại cửa hàng Mỹ mất **gần 7 ngày** theo cách cũ, còn **khoảng 2,2 giây** với hệ thống mới; hệ thống truy được hơn 25 sản phẩm từ 5 nhà cung cấp; có thử nghiệm với thịt heo tại Trung Quốc. Walmart thông báo yêu cầu nhà cung cấp rau lá tươi truy xuất bằng hệ thống (mốc 9/2019 theo báo chí thời đó; tình trạng hiện tại chưa tra lại được). Lưu ý: nguồn là tổ chức thúc đẩy công nghệ này, không phải kiểm toán độc lập.

#### Phân tích từng bước

1. **Đo trước, đo sau**: 7 ngày = 604.800 giây; chia 2,2 giây được khoảng **275.000 lần** (nếu dùng "hơn 6 ngày" thì khoảng 236.000 lần).
2. **Cái gì tạo ra tốc độ?** Chủ yếu là **dữ liệu được chuẩn hóa và nhập sẵn** (mã sản phẩm, lô, ngày thu hoạch, vận chuyển). Một cơ sở dữ liệu tập trung có cùng dữ liệu cũng có thể trả lời rất nhanh; con số trên **không** so blockchain với DB hiện đại.
3. **Blockchain thêm gì?** Nhiều nhà cung cấp và nhà phân phối dùng chung một lịch sử, khó một bên tự sửa.
4. **Vì sao mạng được dùng?** Walmart là người mua rất lớn, **có thể yêu cầu** nhà cung cấp tham gia. Đây là điều kiện mà đa số SME không có.

#### Diễn giải kinh doanh

Lợi ích truy xuất nhanh là thật: thu hồi đúng lô thay vì đổ bỏ cả ngành hàng. Ví dụ **giả định minh họa**: nếu một đợt thu hồi phải hủy 100 tấn khi không truy được lô và chỉ 5 tấn khi truy được, giá trị tránh được bằng 95 tấn × giá vốn, chưa kể uy tín.

#### Bài học và hành động

- Chuẩn hóa dữ liệu lô **trước**, chọn công nghệ sau.
- Nếu bạn là nhà cung cấp cho một chuỗi lớn, họ đặt chuẩn; hãy sẵn sàng xuất dữ liệu theo định dạng của họ.
- Nếu bạn là bên nhỏ muốn dẫn dắt mạng, tìm "người mua neo" (anchor) trước khi viết mã.

### 3.2. Case study thất bại: TradeLens (Maersk và IBM, công bố 2018 - dừng 2022-2023)

#### Bối cảnh

Vận tải container có rất nhiều bên (hãng tàu, cảng, hải quan, chủ hàng) và giấy tờ rời rạc. TradeLens là nền tảng chia sẻ dữ liệu vận chuyển trên blockchain do Maersk (qua đơn vị GTD Solution) và IBM phát triển.

#### Sự kiện công khai

Ngày 29/11/2022, Maersk và IBM công bố rút TradeLens, dự kiến ngừng nền tảng cuối quý I/2023. Theo [thông báo của Maersk](https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens), nền tảng được phát triển thành công nhưng **sự hợp tác toàn ngành cần thiết đã không đạt được**, và chưa đạt khả năng thương mại để tiếp tục như một doanh nghiệp độc lập. Một số nhà phân tích gắn việc này với việc các bên ngại chia sẻ dữ liệu cho nền tảng do đối thủ đồng sáng lập - đây là **diễn giải của bên ngoài**, công ty không nói như vậy.

#### Phân tích từng bước

| Phép thử (2.4.2) | Đánh giá sau sự kiện (diễn giải) |
|------------------|----------------------------------|
| Nhiều bên cùng ghi? | Có |
| Không tin nhau hoàn toàn? | Có |
| Không ai làm chủ sổ? | **Yếu**: một hãng tàu lớn đồng sở hữu nền tảng |
| Dữ liệu xác minh được? | Một phần |
| Các bên chủ chốt cam kết? | **Không đủ** - lý do công ty nêu |

#### Diễn giải kinh doanh

Đây là **bài toán hiệu ứng mạng và quản trị**, không chỉ kỹ thuật. Giá trị của nền tảng tăng theo số bên tham gia, nhưng mỗi bên chỉ vào khi (lợi ích > chi phí + rủi ro lộ dữ liệu). Khi chủ nền tảng là đối thủ của người được mời, rủi ro đó cao.

#### Bài học và hành động

- Trước khi đầu tư, có **thư cam kết tham gia** của các bên chủ chốt.
- Thiết kế quản trị trung lập (hiệp hội, liên minh, quy chế dữ liệu) thay vì "nền tảng của tôi, mời bạn vào".
- Đặt ngưỡng dừng (số bên tham gia, giao dịch mỗi tháng) và ngày đánh giá.

### 3.3. Case study thất bại: ASX và dự án thay hệ thống CHESS bằng sổ cái phân tán

#### Bối cảnh

Sàn chứng khoán Úc (ASX) dự định thay hệ thống thanh toán bù trừ CHESS bằng nền tảng dựa trên công nghệ sổ cái phân tán.

#### Sự kiện công khai

- **11/2022**: ASX tạm dừng dự án, đánh giá lại và ghi giảm khoảng **245-255 triệu AUD** (trước thuế) chi phí đã vốn hóa.
- **8/2024**: cơ quan giám sát ASIC khởi kiện vì tuyên bố tháng 2/2022 rằng dự án "tiến triển tốt".
- **6/2026**: ASX thừa nhận hành vi gây hiểu lầm; tòa ra phán quyết phạt **20,5 triệu AUD** cộng 3 triệu AUD chi phí cho ASIC ([ASIC 26-143MR](https://asic.gov.au/about-asic/news-centre/find-a-media-release/2026-releases/26-143mr-asx-ordered-to-pay-20-5-million-penalty-for-misleading-conduct-relating-to-chess-replacement-project/); một số bài báo quy đổi sang USD, đối chiếu thông cáo ASIC).

#### Phân tích từng bước

1. Hệ thống CHESS có **một đơn vị vận hành** (ASX): phép thử "không ai làm chủ sổ" không đạt rõ.
2. Hạ tầng thị trường đòi hỏi độ tin cậy và hiệu năng rất cao; thay mới là dự án rủi ro lớn **dù dùng công nghệ nào**.
3. Phán quyết liên quan đến **công bố tiến độ gây hiểu lầm**, không phải kết luận rằng DLT "không dùng được". Không nên quy nguyên nhân kỹ thuật khi thiếu nguồn.

#### Diễn giải kinh doanh

Thiệt hại của một dự án công nghệ gồm cả chi phí ghi giảm và **rủi ro công bố thông tin** (nói tốt hơn thực tế). Với SME: đừng hứa với khách hay nhà đầu tư tính năng blockchain chưa chạy.

#### Bài học và hành động

- Chọn công nghệ sau khi có yêu cầu đo được.
- Đặt cổng kiểm soát (stage gate): mỗi cổng có tiêu chí dừng.
- Báo cáo tiến độ kèm rủi ro thật, không chỉ "đúng kế hoạch".

### 3.4. Case study Việt Nam công khai: Sky Mavis và vụ tấn công Ronin Bridge (2022)

#### Bối cảnh

Sky Mavis, công ty khởi nghiệp do người Việt đồng sáng lập, phát triển game Axie Infinity và chuỗi phụ (sidechain) **Ronin**, kết nối Ethereum qua một **cầu nối (bridge)**.

#### Số liệu công khai

- Kẻ tấn công kiểm soát **5 trong 9** khóa trình xác thực (validator): 4 của Sky Mavis và 1 của Axie DAO. Axie DAO đã tạm cho Sky Mavis quyền ký hộ từ 11/2021; quyền đã hết nhưng địa chỉ vẫn còn trong danh sách cho phép ([The Block](https://www.theblock.co/post/139761/axie-infinitys-ethereum-sidechain-ronin-hit-by-600-million-exploit)).
- Vụ việc xảy ra 23/3/2022, **phát hiện 29/3/2022** khi một người dùng không rút được tiền.
- Mất khoảng **173.600 ETH và 25,5 triệu USDC** (khoảng 600 triệu USD theo giá lúc đó).
- Sky Mavis huy động 150 triệu USD (vòng do Binance dẫn đầu) và bồi hoàn người dùng: 117.600 ETH và 25,5 triệu USDC; 56.000 ETH thuộc quỹ Axie DAO chưa được bảo đảm (173.600 - 117.600 = 56.000). Sau đó nâng ngưỡng ký thành 8/9 theo thông báo lúc bấy giờ.

#### Phân tích từng bước

1. "Phi tập trung" trên giấy là 9 khóa, nhưng 4 khóa **cùng một tổ chức** (tương quan cao).
2. Mô hình **giả định minh họa**: mỗi khóa/tổ chức bị chiếm với xác suất 5% (con số tùy ý để thấy cấu trúc).

```python
from math import comb
def tail(n, k, p):   # P(ít nhất k trên n khóa bị chiếm)
    return sum(comb(n, i) * p**i * (1-p)**(n-i) for i in range(k, n+1))
def clustered(k, q, p):   # 1 tổ chức giữ 4 khóa; 5 khóa còn lại độc lập
    return q * tail(5, max(k-4, 0), p) + (1-q) * tail(5, k, p)
print(tail(9, 5, 0.05), clustered(5, 0.05, 0.05))   # ~0,000033 và ~0,0113
print(tail(9, 8, 0.05), clustered(8, 0.05, 0.05))   # ~3,4e-10 và ~1,5e-06
```

3. Khi 4 khóa cùng một tổ chức, rủi ro 5/9 cao hơn giả định độc lập khoảng **340 lần** (0,0113 so 0,000033). Nâng ngưỡng 8/9 giảm mạnh, nhưng đổi lại khó vận hành nếu vài validator ngừng.
4. Phát hiện chậm **6 ngày**: thiếu giám sát dòng tiền bất thường.

#### Diễn giải kinh doanh

Blockchain không tự bảo vệ quản trị khóa và quyền. Điểm yếu nằm ở **con người, ủy quyền và giám sát** - những vấn đề SME gặp với tài khoản ngân hàng, fanpage, sàn TMĐT.

#### Bài học và hành động

- Ủy quyền tạm thời phải có **ngày hết hạn** và người thu hồi.
- Đếm số "khóa độc lập thật", không đếm số khóa trên giấy.
- Cảnh báo tự động khi giao dịch vượt ngưỡng; hạn mức rút theo ngày.
- Chuẩn bị sẵn kế hoạch bồi hoàn và liên lạc khủng hoảng ([`05-cybersecurity.md`](./05-cybersecurity.md)).

### 3.5. Case study SME Việt Nam (giả định minh họa): "Cà phê Cao Nguyên Xanh" và yêu cầu truy xuất cho thị trường EU

> Toàn bộ doanh nghiệp, số liệu, xác suất dưới đây là **giả định minh họa** để dạy cách tính, không phải dữ liệu thị trường.

#### Bối cảnh

Công ty xuất khẩu cà phê nhân ở Tây Nguyên: 1.200 tấn/năm, trong đó **400 tấn đi EU**; thu mua từ khoảng 600 hộ, 900 lô vườn. Khách EU yêu cầu dữ liệu vị trí vườn để thực hiện nghĩa vụ theo **Quy định chống phá rừng EU (EUDR)**: theo lịch hiện hành tra được, áp dụng từ **30/12/2026** cho doanh nghiệp lớn và vừa, **30/6/2027** cho doanh nghiệp nhỏ và siêu nhỏ (sửa đổi theo Quy định (EU) 2025/2650; [EY](https://taxnews.ey.com/news/2026-0237-eu-deforestation-regulation-application-postponed-to-30-december-2026), [Ủy ban châu Âu](https://trade.ec.europa.eu/access-to-markets/en/news/delay-until-december-2026-and-other-developments-implementation-eudr-regulation)). Nghĩa vụ pháp lý trực tiếp thuộc bên đưa hàng vào EU; cần đối chiếu phạm vi hàng và phân loại với khách hàng và luật sư. **EUDR không bắt buộc dùng blockchain.**

Một nhà cung cấp chào "giải pháp blockchain truy xuất" và nói "EU tin hơn".

#### Số liệu giả định

| Khoản | Phương án B: DB dùng chung + GPS + chữ ký số + kiểm toán mẫu | Phương án C: Blockchain liên minh |
|-------|--------------------------------------------------------------|-----------------------------------|
| Chi phí xây dựng ban đầu | 420 triệu | 1.150 triệu |
| Khảo sát GPS 900 lô (dùng chung cho cả hai; 150.000đ/lô) | 135 triệu | 135 triệu |
| **Tổng ban đầu $I_0$** | **555 triệu** | **1.285 triệu** |
| Vận hành mỗi năm | 260 triệu | 480 triệu |
| Xác suất mất đơn EU trong năm sau khi áp dụng | 8% | 7% |

Không làm gì: xác suất mất phần lãi gộp EU mỗi năm **40%**. Doanh thu EU: 400 tấn × 110 triệu = 44 tỷ; lãi đóng góp 6% = **2.640 triệu**. Cả B và C tiết kiệm thêm 180 triệu/năm công giấy tờ. Chiết khấu 14%, thời hạn 5 năm.

#### Phân tích từng bước

**Bước 1 - Lợi ích năm**: $B = (0{,}40 - p_{sau}) \times 2.640 + 180$.
- B: $0{,}32 \times 2.640 + 180 = 1.024{,}8$ triệu.
- C: $0{,}33 \times 2.640 + 180 = 1.051{,}2$ triệu.

**Bước 2 - Lợi ích ròng**: B = 1.024,8 - 260 = **764,8**; C = 1.051,2 - 480 = **571,2** triệu/năm.

**Bước 3 - NPV** (hệ số niên kim 14%, 5 năm = 3,433):
- B: $-555 + 764{,}8 \times 3{,}433 \approx$ **+2.071 triệu**.
- C: $-1.285 + 571{,}2 \times 3{,}433 \approx$ **+676 triệu**.

**Bước 4 - Hoàn vốn giản đơn**: B khoảng 8,7 tháng; C khoảng 27 tháng.

**Bước 5 - TCO 5 năm**: danh nghĩa B = 555 + 5×260 = 1.855; C = 1.285 + 5×480 = 3.685 triệu. Chiết khấu: B ≈ 1.448, C ≈ 2.933 triệu.

**Bước 6 - C phải mang thêm bao nhiêu mới ngang B?** Chênh NPV 1.394,6 triệu, chia 3,433 được khoảng **406 triệu/năm**, tức khoảng **1,02 triệu/tấn EU** (khoảng 0,9% giá giả định 110 triệu/tấn). Hỏi khách EU: "Anh/chị có trả thêm mức này vì blockchain không?" Nếu không có thư xác nhận, đừng tính vào.

**Bước 7 - Độ nhạy theo xác suất mất đơn khi không làm gì** (NPV, triệu):

| $P$ không làm gì | NPV B | NPV C |
|------------------|-------|-------|
| 10% | -648 | -2.043 |
| 20% | +258 | -1.137 |
| 40% (cơ sở) | +2.071 | +676 |
| 60% | +3.883 | +2.489 |

Ngưỡng hòa vốn: B cần $P$ không làm gì ≥ khoảng **17%**; C cần ≥ khoảng **33%**.

#### Diễn giải

Trong giả định này, **cả hai đều có giá trị** nếu rủi ro mất đơn đủ lớn, nhưng B hơn C rõ rệt vì lợi thế rủi ro giảm thêm của C nhỏ (1 điểm %) so với chi phí thêm. C chỉ đáng xét khi: khách hoặc liên minh yêu cầu sổ cái dùng chung, có nhiều nhà xuất khẩu và nhà nhập khẩu cùng ghi, và các bên không chấp nhận một bên làm chủ sổ. Với dữ liệu đầu vào từ 600 hộ, rủi ro lớn nhất là **khai sai vị trí/khối lượng**, điều mà cả hai phương án đều phải xử lý bằng đối chiếu thực địa.

#### Bài học và hành động

1. Làm B trước, **thiết kế xuất dữ liệu chuẩn** (GeoJSON, mã lô) để sau này nối vào mạng liên minh hoặc hệ thống quốc gia.
2. Neo hash hàng tuần cho khách (mục 2.1.2) để tăng khả năng kiểm chứng với chi phí gần như không.
3. Kiểm tra thực địa ngẫu nhiên 5-10% lô mỗi vụ.
4. Đặt điều kiện xem lại: nếu từ 3 đối tác trở lên đòi sổ cái chung và cam kết chia phí, đánh giá lại C.
5. Xin đối tác xác nhận bằng văn bản về định dạng dữ liệu yêu cầu; không giả định EU "thích blockchain".

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình 90 ngày

```
Tuần 1-2   Viết 1 câu vấn đề: "Mất ___ đồng/năm vì không chứng minh được ___"
Tuần 3-4   Chấm điểm 6 câu (2.4.2); vẽ luồng dữ liệu, ai ghi, ai đọc
Tuần 5-6   So 3 phương án: (A) quy trình + Sheets, (B) phần mềm/SaaS, (C) chuỗi
Tuần 7-10  Pilot 1 sản phẩm, 1 nhà cung cấp; đo thời gian truy xuất, lỗi nhập
Tuần 11-12 Họp quyết định: mở rộng / sửa / dừng (tiêu chí đặt trước)
```

Quản trị thay đổi khi đưa nông dân, công nhân vào nhập dữ liệu: xem [`5-organizational-behavior/07-change-management.md`](../5-organizational-behavior/07-change-management.md). Quy trình chuỗi cung ứng: [`6-operations-management/03-supply-chain-management.md`](../6-operations-management/03-supply-chain-management.md). Lộ trình chuyển đổi số tổng thể: [`01-digital-transformation-strategy.md`](./01-digital-transformation-strategy.md).

#### KPI và ngưỡng cho pilot (đặt trước khi chạy; số dưới đây là ví dụ, tự điều chỉnh)

| KPI | Cách đo | Ngưỡng ví dụ | Nếu không đạt |
|-----|---------|--------------|---------------|
| Thời gian truy một lô về vườn | Diễn tập thu hồi, bấm giờ | Dưới 2 giờ | Sửa chuẩn mã lô |
| Tỷ lệ lô đủ dữ liệu bắt buộc | Số lô đủ / tổng lô | Từ 95% | Đào tạo lại, đơn giản hóa biểu mẫu |
| Tỷ lệ sai khi kiểm tra thực địa | Mẫu ngẫu nhiên | Dưới 3% | Tăng kiểm tra, xem lại động cơ khai sai |
| Đối tác thực sự đăng nhập/đối chiếu | Nhật ký truy cập | Từ 2 đối tác | Hỏi lại họ cần gì; cân nhắc dừng |
| Chi phí mỗi tấn có hồ sơ | Tổng chi phí / tấn | Trong ngân sách | Xem lại phạm vi |

### 4.2. Ma trận khuyến nghị theo loại SME

| Loại SME | Nhu cầu phổ biến | Khuyến nghị mặc định |
|----------|------------------|----------------------|
| Quán ăn, cà phê | Điểm thưởng, nguồn nguyên liệu | POS + CRM ([công cụ SME](../cong-cu-quan-tri-doanh-nghiep-sme.md)); **không cần** blockchain |
| Xuất khẩu nông sản | Truy xuất, chứng chỉ | DB + QR + neo hash; theo chuẩn khách hàng và hệ thống quốc gia |
| Hàng cao cấp, chống giả | Xác thực | Tem số + đăng ký tập trung; chuỗi nếu nhiều nhà phân phối không tin nhau |
| Phần mềm/khởi nghiệp Web3 | Sản phẩm trên chuỗi | Kiểm toán mã, quản lý khóa, tư vấn pháp lý từ đầu |
| Xuất nhập khẩu thanh toán quốc tế | Chi phí chuyển tiền | So phí ngân hàng/fintech được cấp phép; **không** dùng stablecoin khi chưa được phép |

### 4.3. Câu hỏi bắt buộc hỏi nhà cung cấp

1. Ai chạy các nút? Nếu chỉ anh chạy, khác gì cơ sở dữ liệu của anh?
2. Dữ liệu được xác minh ngoài đời ra sao trước khi ghi?
3. Dữ liệu cá nhân nằm ở đâu? Có xóa/sửa được theo yêu cầu chủ thể không?
4. Chi phí năm 2, năm 3, phí giao dịch, phí rời bỏ?
5. Tôi xuất toàn bộ dữ liệu theo định dạng nào?
6. Kiểm toán mã do ai, ngày nào, công khai phần nào?
7. Khách nào đang dùng thật (không phải pilot), cho tôi liên hệ?

#### Điều khoản nên có trong hợp đồng (trao đổi với luật sư)

| Điều khoản | Mục đích |
|-----------|----------|
| Quyền sở hữu và xuất dữ liệu theo định dạng mở | Tránh khóa nhà cung cấp |
| Thời gian lưu trữ, vị trí lưu, bảo vệ dữ liệu cá nhân | Tuân thủ và trách nhiệm khi lộ lọt |
| Ai giữ khóa, quy trình khôi phục và bàn giao | Không phụ thuộc một cá nhân |
| Kiểm toán mã, sửa lỗ hổng trong bao lâu | Phân định trách nhiệm |
| Điều kiện chấm dứt và hỗ trợ chuyển đổi | Thoát được khi dự án dừng |

### 4.4. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách tránh |
|---------|---------|-----------|
| "Có blockchain là chống giả" | Hàng giả vẫn dán mã thật | Xác minh vật lý, tem chống sao chép, kiểm tra ngẫu nhiên |
| Ghi dữ liệu cá nhân lên chuỗi | Vi phạm quyền dữ liệu, không xóa được | Chỉ ghi hash |
| Bỏ qua quản trị | Mạng không ai dùng, tranh chấp | Quy chế trước, mã sau |
| Một người giữ khóa | Mất tất cả khi người đó nghỉ | Đa chữ ký, quy trình bàn giao |
| Phát hành token để gọi vốn | Rủi ro pháp lý, mất uy tín | Tư vấn luật, đối chiếu NQ 05 |
| Tin "lãi cố định" | Mất vốn | Cờ đỏ; kiểm tra giấy phép |

---

## V. Tools & Templates

### 5.1. Công cụ (tham khảo, có thể thay đổi; kiểm tra giá và hỗ trợ tại trang nhà cung cấp)

| Nhóm | Công cụ | Dùng để |
|------|---------|---------|
| Bảng tính, biểu mẫu | Google Sheets, Forms, AppSheet | Pilot thu thập dữ liệu lô |
| Permissioned chain | [Hyperledger Fabric](https://www.hyperledger.org/) | Mạng liên minh (mã nguồn mở; chi phí ở triển khai và vận hành) |
| Public chain, smart contract | Ethereum và mạng tương thích; thư viện hợp đồng OpenZeppelin | Thử nghiệm trên testnet, không dùng tiền thật |
| Chữ ký số, dấu thời gian | Nhà cung cấp chữ ký số công cộng được cấp phép tại VN | Neo hash, xác thực hồ sơ |
| Bản đồ lô vườn | Ứng dụng GPS xuất GeoJSON | Dữ liệu EUDR |

Người viết không nêu giá cụ thể vì chi phí phụ thuộc quy mô và thay đổi nhanh; lấy **ít nhất 2 báo giá** và quy về TCO 5 năm.

#### Mẫu quy chế dữ liệu cho mạng nhiều bên (viết trước khi viết mã)

```
1. Thành viên: ai được vào, ai duyệt, ai bị loại và khi nào
2. Quyền: ai ghi trường nào, ai đọc trường nào
3. Sửa sai: ghi bản đính chính (không xóa lịch sử), thời hạn, người duyệt
4. Tranh chấp: hòa giải ở đâu, dữ liệu nào làm chứng cứ
5. Chi phí: công thức chia phí, khi một bên rút
6. Dữ liệu cá nhân: cơ sở xử lý, lưu ngoài chuỗi, cách đáp ứng yêu cầu chủ thể
7. Thoát và giải thể: xuất dữ liệu, ai giữ bản lưu
```

### 5.2. Mẫu hồ sơ quyết định (1 trang)

```
Vấn đề (đo bằng tiền): ______________________
Các bên ghi dữ liệu: ________________________
Điểm phép thử 6 câu: ___/6
Phương án A/B/C: I0 = ___  O/năm = ___  P trước/sau = ___
NPV 5 năm (r = ___%): ______   Ngưỡng P hòa vốn: ____
Rủi ro chính và người chịu trách nhiệm: ______
Tiêu chí dừng pilot (đặt trước) và ngày họp: __
Pháp lý đã đối chiếu (văn bản, ngày): _________
```

### 5.3. Công thức bảng tính (ô ví dụ)

Với `B1` = I0, `B2` = lợi ích/năm, `B3` = vận hành/năm, `B4` = r:

- NPV 5 năm: `=-B1+PV(B4;5;-(B2-B3))`
- Hoàn vốn (tháng): `=B1/(B2-B3)*12`
- ALE: `=P*L`

Dấu phân tách tham số (`;` hay `,`) tùy cài đặt vùng của bảng tính.

### 5.4. Mã neo hash (dùng được ngay)

Tính hash của file xuất dữ liệu mỗi tuần và gửi email cho đối tác:

```python
import hashlib, pathlib
def file_hash(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()
# print(file_hash("truy_xuat_tuan_52.csv"))
```

Lưu cả file gốc; hash chỉ chứng minh file **không đổi kể từ lúc gửi**, không chứng minh nội dung đúng.

---

## VI. Bài tập thực hành

### Bài 1. Có cần blockchain?

Một chuỗi 5 quán cà phê muốn "blockchain hóa" điểm thưởng nội bộ. Chấm điểm 6 câu và đề xuất.

### Bài 2. NPV

Dự án: đầu tư 600 triệu, tiết kiệm 150 triệu/năm, vận hành 120 triệu/năm, 4 năm, r = 12%. Nên làm không?

### Bài 3. ALE

Thiệt hại khi hồ sơ xuất xứ bị làm giả: 2.000 triệu; xác suất 5%/năm, giảm còn 1% nếu triển khai kiểm soát tốn 50 triệu/năm. Lợi ích ròng?

### Bài 4. Hash chain

Vì sao đoạn mã ở 2.1.2 vẫn trả `None` cho `ch2` dù số liệu đã bị sửa? Cách khắc phục?

### Bài 5. Khóa đa chữ ký

Công ty đặt quy tắc ký 2/3, nhưng cả 3 khóa lưu trên cùng một máy tính của kế toán. Đánh giá.

### Bài 6. Pháp lý

Khách nước ngoài đề nghị trả tiền hàng bằng stablecoin. Bạn làm gì?

### Bài 7. Ngưỡng hòa vốn

Phương án có $I_0 = 300$ triệu, vận hành 100 triệu/năm, 5 năm, r = 14%. Nó giảm xác suất mất một khoản lãi 1.000 triệu từ $P$ xuống $P/4$. Tìm $P$ tối thiểu để NPV ≥ 0.

### ĐÁP ÁN

**Bài 1**: 1 bên làm chủ (cùng chuỗi), tin nhau, có chủ sổ tự nhiên: điểm 0-2. Dùng CRM/loyalty tập trung.

**Bài 2**: Ròng = 150 - 120 = 30 triệu/năm; hệ số niên kim 12%, 4 năm = 3,037; NPV = -600 + 30 × 3,037 ≈ **-509 triệu**. Không làm, trừ khi có lợi ích khác đo được.

**Bài 3**: ALE trước = 5% × 2.000 = 100; sau = 1% × 2.000 = 20; lợi ích ròng = 100 - 20 - 50 = **+30 triệu/năm**. Cần kiểm tra lại độ tin cậy của xác suất (độ nhạy).

**Bài 4**: Người giữ toàn bộ sổ tính lại mọi hash nên chuỗi tự nhất quán. Khắc phục: nhiều bên giữ bản sao và đồng thuận, hoặc neo hash cuối ở bên ngoài.

**Bài 5**: Đa chữ ký chỉ trên giấy: một máy bị nhiễm mã độc hoặc mất là mất cả 3. Phân tách thiết bị, người, nơi lưu; có quy trình khôi phục.

**Bài 6**: Không nhận cho đến khi có tư vấn pháp lý xác nhận được phép (tài sản mã hóa không phải phương tiện thanh toán hợp pháp tại VN, cần đối chiếu văn bản); đề nghị chuyển khoản ngân hàng hợp pháp.


**Bài 7**: Lợi ích năm = $0{,}75P \times 1.000$. Hòa vốn khi $-300 + (750P - 100) \times 3{,}433 = 0$, nên $750P = 300/3{,}433 + 100 \approx 187{,}4$, $P \approx$ **25%**.

---

## PHỤ LỤC: CHECKLIST BLOCKCHAIN & WEB3 TỔNG HỢP

### Trước khi quyết định

□ Viết được vấn đề bằng **tiền** (mất bao nhiêu mỗi năm)
□ Đã chấm 6 câu (2.4.2) và đi qua cây quyết định
□ Đã so với phương án DB dùng chung/SaaS rẻ hơn
□ Biết ai ghi, ai đọc, ai làm chủ, ai trả phí
□ Đã có cam kết tham gia của bên chủ chốt
□ Tính TCO, NPV, ngưỡng hòa vốn, độ nhạy

### Thiết kế và triển khai

□ Không ghi dữ liệu cá nhân trực tiếp lên chuỗi
□ Dữ liệu đầu vào có quy trình xác minh ngoài đời
□ Khóa: đa chữ ký thật, tách người/thiết bị, có kế hoạch khôi phục
□ Ủy quyền tạm thời có ngày hết hạn và người thu hồi
□ Kiểm toán mã độc lập trước khi dùng tài sản thật
□ Cảnh báo giao dịch bất thường, hạn mức, kế hoạch ứng cứu
□ Xuất được dữ liệu theo định dạng mở (tránh khóa nhà cung cấp)

### Pháp lý và truyền thông

□ Đối chiếu văn bản hiện hành về tài sản số, giao dịch điện tử, dữ liệu cá nhân, thuế
□ Kiểm tra danh sách tổ chức được cấp phép trước khi giao dịch
□ Không hứa lợi nhuận; không công bố tính năng chưa chạy
□ Đặt ngày đánh giá và tiêu chí dừng

### Bảng công thức và khung tổng hợp

| Công thức / khung | Nội dung | Dùng khi |
|-------------------|----------|----------|
| $TCO_n = I_0 + \sum O_t/(1+r)^t$ | Tổng chi phí sở hữu | So phương án |
| $NPV = -I_0 + \sum (B_t-O_t)/(1+r)^t$ | Giá trị hiện tại ròng | Quyết định đầu tư |
| $ALE = P \times L$ | Rủi ro kỳ vọng năm | Định giá lợi ích giảm rủi ro |
| Ngưỡng $P$ hòa vốn | $P$ tại NPV = 0 | Khi $P$ không chắc |
| Phép thử 6 câu | Nhiều bên, thiếu tin cậy, không chủ sổ, thiệt hại, xác minh được, cam kết | Sàng lọc |
| Đa chữ ký $k/n$ | Đếm số khóa **độc lập thật** | Quản trị khóa |

---

*Tài liệu tham khảo: S. Nakamoto, "Bitcoin: A Peer-to-Peer Electronic Cash System" (2008); Yaga, Mell, Roby, Scarfone, NIST IR 8202 (2018); Wüst và Gervais, "Do you need a Blockchain?" (IACR ePrint 2017/375); Burg, Murphy, Pétraud, nghiên cứu MERL Tech (2018); LF Decentralized Trust, Walmart case study; Maersk, thông báo dừng TradeLens (29/11/2022); ASIC 26-143MR (2026); The Block về Ronin (2022); EY và Ủy ban châu Âu về EUDR (2025-2026); Luật 71/2025/QH15, Nghị quyết 05/2025/NQ-CP, Nghị định 284/2026/NĐ-CP, Thông tư 32/2026/TT-BTC, Thông tư 165/2026/TT-BTC (qua các trang tra cứu; cần đối chiếu Công báo). Tra cứu tháng 12/2026; thông tin có thể thay đổi.*
