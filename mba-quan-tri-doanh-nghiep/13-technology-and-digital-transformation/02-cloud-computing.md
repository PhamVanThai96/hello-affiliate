# 02. Điện toán đám mây (Cloud Computing) - Mô hình dịch vụ, chi phí, rủi ro và lộ trình cho doanh nghiệp vừa và nhỏ

> **Mục tiêu**: Hiểu **điện toán đám mây** là gì và giải quyết vấn đề kinh doanh nào; phân biệt **IaaS, PaaS, SaaS**; biết **AWS, Azure, Google Cloud** và nhà cung cấp trong nước khác nhau ở đâu; đọc được **hóa đơn cloud**, quản lý chi phí theo **FinOps**; so sánh **TCO** (tổng chi phí sở hữu) giữa mua máy chủ và thuê; nắm **mô hình chia sẻ trách nhiệm**, **phụ thuộc nhà cung cấp (vendor lock-in)** và lộ trình **di chuyển (migration)**. Số liệu về giá, thị phần, luật ghi theo thời điểm tra cứu (**12/2026**) và **có thể thay đổi**. Nội dung mang tính giáo dục, **không phải tư vấn pháp lý/đầu tư**.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST CLOUD COMPUTING TỔNG HỢP](#phụ-lục-checklist-cloud-computing-tổng-hợp)

> **Phân vai trong thư mục** (chỉ liên kết, không chép lại): quyết định *có chuyển đổi số hay không*, mức trưởng thành, ROI chương trình và quản trị thay đổi ở [`01-digital-transformation-strategy.md`](./01-digital-transformation-strategy.md); ứng dụng AI ở [`03-ai-ml-for-business.md`](./03-ai-ml-for-business.md); thương mại điện tử và nền tảng ở [`04-ecommerce-and-platform-business.md`](./04-ecommerce-and-platform-business.md); phòng thủ và ứng cứu sự cố ở [`05-cybersecurity.md`](./05-cybersecurity.md); blockchain ở [`06-blockchain-and-web3.md`](./06-blockchain-and-web3.md); IoT ở [`07-iot-internet-of-things.md`](./07-iot-internet-of-things.md); tự động hóa ở [`08-automation-and-rpa.md`](./08-automation-and-rpa.md). Nền liên quan: quyết định đầu tư [`3-financial-management/02-capital-budgeting.md`](../3-financial-management/02-capital-budgeting.md); hoạch định công suất [`6-operations-management/05-capacity-planning.md`](../6-operations-management/05-capacity-planning.md); đổi mô hình kinh doanh [`11-enterpreneurship-and-innovation/03-business-model-innovation.md`](../11-enterpreneurship-and-innovation/03-business-model-innovation.md); dữ liệu cá nhân [`9-business-law-and-ethics/07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md); quản trị thay đổi [`5-organizational-behavior/07-change-management.md`](../5-organizational-behavior/07-change-management.md); công cụ cho SME [`cong-cu-quan-tri-doanh-nghiep-sme.md`](../cong-cu-quan-tri-doanh-nghiep-sme.md).

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà cloud giải quyết

Một doanh nghiệp muốn chạy phần mềm thì cần máy chủ, ổ lưu trữ, mạng, điện, phòng máy và người trông. Cách truyền thống (**on-premises**, "đặt tại chỗ") buộc bạn **mua trước** năng lực cho mức tải cao nhất mà bạn *dự đoán* trong 3-5 năm. Vì dự báo gần như luôn sai, kết quả rơi vào một trong hai phía:

```
Năng lực
  ^           ____ mua thừa: tiền nằm chết ____
  |  ________/_________________________________   <- công suất đã mua
  |          /\                    /\
  |   /\    /  \       /\         /  \
  |__/  \__/    \_____/  \_______/    \_______   <- nhu cầu thật
  |                                  ^ đỉnh vượt công suất: sập, mất đơn
  +------------------------------------------------> Thời gian
```

Cloud đổi bài toán từ **"mua bao nhiêu?"** sang **"dùng bao nhiêu trả bấy nhiêu, thêm bớt khi cần"**. Về tài chính, đó là chuyển từ **CapEx** (chi đầu tư, trả một lần, khấu hao) sang **OpEx** (chi vận hành, trả theo kỳ). Điều này có lợi khi nhu cầu **không chắc chắn** hoặc **biến động**; ít lợi (hoặc bất lợi) khi tải **rất ổn định, lớn và dự báo được** - vì lúc đó bạn đang trả phí cho sự linh hoạt mà không dùng.

### 1.2. Định nghĩa chuẩn (NIST)

**NIST** (Viện Tiêu chuẩn và Công nghệ Hoa Kỳ) công bố **SP 800-145** (tháng 9/2011, tác giả Peter Mell và Tim Grance), định nghĩa cloud là mô hình cho phép truy cập qua mạng, theo nhu cầu, vào một kho tài nguyên tính toán dùng chung có thể cấu hình, cấp phát và thu hồi nhanh với rất ít công quản lý (diễn giải). Định nghĩa gồm:

| 5 đặc tính thiết yếu | Nghĩa đơn giản | Kiểm tra nhanh "cloud thật" |
|---|---|---|
| On-demand self-service | Tự bật/tắt, không cần gọi nhân viên bán hàng | Có tạo được máy trong vài phút không? |
| Broad network access | Truy cập qua mạng từ nhiều thiết bị | Dùng được từ điện thoại, trình duyệt? |
| Resource pooling | Nhà cung cấp gộp tài nguyên, nhiều khách dùng chung | Bạn không biết chính xác máy vật lý nào |
| Rapid elasticity | Co giãn nhanh theo tải | Tăng 5 lần cho ngày sale được không? |
| Measured service | Đo đếm và tính tiền theo mức dùng | Hóa đơn có tách theo dịch vụ, giờ, GB? |

Một máy chủ thuê cố định theo năm tại trung tâm dữ liệu (hosting/colocation) thường **thiếu** tính co giãn và tự phục vụ, nên không hẳn là cloud dù người bán gọi vậy.

### 1.3. Lịch sử ngắn

| Mốc | Sự kiện | Ý nghĩa |
|---|---|---|
| 1960s | Ý tưởng "tính toán như tiện ích công cộng", chia sẻ thời gian máy lớn | Nền tảng khái niệm |
| 1999 | Salesforce bán CRM qua web | SaaS phổ biến dần |
| 2006 | Amazon Web Services mở S3 (lưu trữ) và EC2 (máy ảo) | IaaS công cộng đại trà |
| 2008-2010 | Google App Engine, Microsoft Azure ra mắt | PaaS và cạnh tranh ba bên |
| 2011 | NIST SP 800-145 | Định nghĩa chuẩn |
| 2019 về sau | FinOps Foundation hình thành (hiện thuộc Linux Foundation) | Quản trị chi phí cloud thành chuyên môn |
| 2023-2026 | Bùng nổ GPU và dịch vụ AI trên cloud | Chi phí và độ phức tạp tăng |

### 1.4. Bằng chứng, lợi ích và phê bình

**Lợi ích được ghi nhận**: rút ngắn thời gian dựng hạ tầng từ hàng tuần xuống hàng phút; mở thị trường mới không cần dựng phòng máy; công cụ sao lưu, dự phòng nhiều vùng có sẵn.

**Phê bình và giới hạn** (cần biết trước khi tin lời quảng cáo):

- **Cloud không tự động rẻ hơn.** Theo báo cáo *State of the Cloud 2026* của Flexera (công bố 18/3/2026, khảo sát hơn 750 người ra quyết định), người trả lời **tự ước tính** khoảng **29%** chi tiêu IaaS/PaaS là lãng phí, cao hơn 27% năm 2025. Đây là tự khai, không phải đo kiểm toán.
- **Trả về sau có thể đắt.** Công ty phần mềm 37signals công khai kế hoạch rời cloud công cộng vì tải ổn định (xem mục III).
- **Tập trung rủi ro.** Ngày 19-20/10/2025, sự cố DNS của dịch vụ DynamoDB ở vùng AWS us-east-1 kéo theo gián đoạn rộng trong khoảng 14-15 giờ (theo các phân tích thứ cấp; xem [AWS Post-Event Summaries](https://aws.amazon.com/premiumsupport/technology/pes/)). Đám mây lớn vẫn có lúc hỏng.
- **Phụ thuộc và đổi giá.** Càng dùng dịch vụ riêng của một hãng, chi phí rời đi càng cao.

**Kết luận thực tế**: cloud là **công cụ đổi rủi ro đầu tư thành rủi ro vận hành và quản trị chi phí**. Doanh nghiệp không quản được hóa đơn thì chỉ đổi một kiểu lãng phí lấy một kiểu khác.

---

## II. Chi tiết từng thành phần

### 2.1. Ba mô hình dịch vụ: IaaS - PaaS - SaaS

Phân biệt bằng câu hỏi: **ai quản lớp nào?**

```
Lớp               On-prem    IaaS       PaaS       SaaS
Ứng dụng          Bạn        Bạn        Bạn        NCC
Dữ liệu           Bạn        Bạn        Bạn        Bạn (vẫn chịu trách nhiệm)
Runtime           Bạn        Bạn        NCC        NCC
Hệ điều hành      Bạn        Bạn        NCC        NCC
Ảo hóa            Bạn        NCC        NCC        NCC
Máy, mạng, điện   Bạn        NCC        NCC        NCC
(NCC = nhà cung cấp)
```

| Mô hình | Ví dụ | Khi nào chọn | Cái giá phải trả |
|---|---|---|---|
| **IaaS** (hạ tầng) | Máy ảo EC2, Azure VM, Compute Engine | Có đội kỹ thuật, cần tùy biến, chuyển hệ thống cũ sang | Tự vá lỗi, tự cấu hình, dễ quên tắt |
| **PaaS** (nền tảng) | Cơ sở dữ liệu quản lý (RDS, Cloud SQL), App Service | Đội nhỏ viết ứng dụng, muốn bớt việc vận hành | Ít tự do, dễ phụ thuộc hơn |
| **SaaS** (phần mềm) | Google Workspace, Microsoft 365, phần mềm kế toán/POS thuê bao | **Mặc định cho SME**: việc không phải lợi thế riêng | Ít tùy chỉnh; dữ liệu nằm ở NCC |

**Tại sao SME nên ưu tiên SaaS?** Vì lợi thế cạnh tranh của quán ăn hay nhà phân phối không nằm ở việc tự vận hành máy chủ kế toán. Mua sẵn ở tầng cao nhất đủ dùng, chỉ xuống tầng thấp khi thật sự cần khác biệt.

**Ví dụ giá SaaS tham khảo**: Microsoft công bố giá Microsoft 365 Business Basic (gói kèm Teams) tăng từ 6 lên **7 USD/người/tháng từ 01/7/2026** ([trang Microsoft Licensing](https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates)). Giá tại Việt Nam, qua đại lý, có thể khác - **tham khảo, có thể thay đổi**.

### 2.2. Mô hình triển khai: public, private, hybrid, multi-cloud

| Mô hình | Mô tả | Hợp với | Lưu ý |
|---|---|---|---|
| Public | Tài nguyên dùng chung của hãng lớn | Phần lớn SME, startup | Cấu hình sai là rủi ro chính |
| Private | Hạ tầng riêng cho một tổ chức | Ngân hàng, dữ liệu rất nhạy cảm, tải ổn định | Chi phí cố định cao |
| Hybrid | Kết hợp on-prem/private với public | Di chuyển từng phần, yêu cầu lưu trữ trong nước | Mạng và vận hành phức tạp |
| Multi-cloud | Dùng từ hai hãng public trở lên | Tránh phụ thuộc, yêu cầu đặc thù | Gấp đôi kỹ năng cần có; SME hiếm khi cần |
| Community | Chung cho nhóm tổ chức cùng yêu cầu | Khối công, ngành | Ít gặp ở SME |

Flexera 2026 ghi nhận khoảng 73% tổ chức khảo sát dùng mô hình hybrid (mẫu khảo sát thiên về doanh nghiệp lớn - không đại diện cho SME Việt Nam).

### 2.3. Nhà cung cấp: toàn cầu và trong nước

#### 2.3.1. Thị phần toàn cầu

Theo Synergy Research (số liệu quý III/2026, công bố cuối tháng 10/2026, dẫn qua [TechInsights](https://techinsights.com/blog/global-cloud-market-q3-2026-growth) và báo chí): chi tiêu hạ tầng cloud doanh nghiệp toàn cầu khoảng **167,7 tỷ USD/quý**, tăng khoảng 55% so cùng kỳ; **AWS 26%, Microsoft 19%, Google 16%**. Dịch vụ AI chiếm phần ngày càng lớn. Thị phần thay đổi theo quý, hãy tra lại khi dùng.

#### 2.3.2. So sánh định hướng (không phải xếp hạng)

| Tiêu chí | AWS | Microsoft Azure | Google Cloud | NCC trong nước (Viettel, VNPT, FPT, CMC, VNG...) |
|---|---|---|---|---|
| Thế mạnh thường được nhắc | Danh mục dịch vụ rộng, cộng đồng lớn | Gắn với Windows, Microsoft 365, doanh nghiệp đã dùng AD | Dữ liệu, phân tích, Kubernetes, AI | Hỗ trợ tiếng Việt, thanh toán VND, dữ liệu trong nước |
| Hạ tầng tại VN | **Local Zone Hà Nội** (công bố khả dụng 19/6/2026), quản lý từ vùng Singapore; chưa phải vùng đầy đủ | Chưa thấy công bố vùng tại VN trong phiên tra cứu | Chưa thấy công bố vùng tại VN trong phiên tra cứu | Trung tâm dữ liệu trong nước |
| Cần kiểm tra | Dịch vụ nào có ở Local Zone | Giá và độ trễ từ VN | Giá và độ trễ từ VN | SLA, chứng nhận, độ trưởng thành dịch vụ quản lý |

*Số liệu thị phần nội địa giữa các nguồn mâu thuẫn nhau (cách tính khác nhau) nên tài liệu này không đưa con số.* Nguồn Local Zone: [About Amazon](https://www.aboutamazon.sg/news/aws/amazon-web-services-launches-local-zone-in-hanoi-vietnam), [Data Center Dynamics](https://www.datacenterdynamics.com/en/news/aws-launches-local-zone-cloud-location-in-hanoi-vietnam/).

#### 2.3.3. Cách chọn theo trọng số (khung tự chấm)

| Tiêu chí | Trọng số ví dụ | Câu hỏi |
|---|---|---|
| Phù hợp kỹ năng đội ngũ/đối tác | 25% | Ai sẽ vận hành? Thuê được ở VN không? |
| Yêu cầu pháp lý, nơi lưu dữ liệu | 20% | Dữ liệu nào phải ở VN? |
| Tổng chi phí 3-5 năm | 20% | Tính cả egress, hỗ trợ, di chuyển |
| Dịch vụ cần thiết | 15% | Có cơ sở dữ liệu quản lý, sao lưu, giám sát? |
| Hỗ trợ và SLA | 10% | Kênh hỗ trợ, ngôn ngữ, thời gian phản hồi |
| Khả năng rời đi | 10% | Xuất dữ liệu định dạng chuẩn được không? |

### 2.4. Cấu phần hóa đơn và cách tính tiền

| Khoản | Đơn vị tính | Bẫy hay gặp |
|---|---|---|
| Compute (máy ảo, container, serverless) | giờ/giây, số lần gọi | Máy dev chạy 24/7; máy quá lớn |
| Lưu trữ | GB-tháng, theo lớp nóng/lạnh | Ổ đĩa và snapshot mồ côi sau khi xóa máy |
| Cơ sở dữ liệu quản lý | giờ + GB + IOPS | Chọn dự phòng cao cho môi trường thử |
| **Truyền ra ngoài (egress)** | GB | Ảnh/video phục vụ trực tiếp; sao chép liên vùng |
| IP công cộng, cân bằng tải, NAT | giờ + GB | Quên xóa |
| Log, giám sát | GB nạp và lưu | Bật log "debug" toàn hệ thống |
| Hỗ trợ kỹ thuật | % hóa đơn hoặc phí cố định | Chỉ phát hiện khi cần gấp |

**Giá tham khảo (vùng Singapore `ap-southeast-1`, có thể thay đổi)**:

| Hạng mục | Giá | Nguồn, độ tin cậy |
|---|---|---|
| Máy ảo AWS `m6i.large` (2 vCPU, 8 GiB), Linux, on-demand | khoảng **0,12 USD/giờ** | Bảng giá JSON công khai của AWS, tra 12/2026 |
| S3 Standard | khoảng 0,025 USD/GB-tháng | Nguồn bên thứ ba, cần đối chiếu trang giá AWS |
| Egress ra Internet (bậc đầu, sau phần miễn phí 100 GB/tháng) | khoảng 0,12 USD/GB | Nguồn bên thứ ba; mức miễn phí 100 GB theo blog AWS 2021, cần đối chiếu |

**Các kiểu mua (ý tưởng chung, tên gọi mỗi hãng khác nhau)**:

| Kiểu | Logic | Dùng khi |
|---|---|---|
| On-demand | Giá niêm yết, không cam kết | Tải chưa biết, thử nghiệm |
| Cam kết 1-3 năm (Savings Plans, Reserved, Committed use) | Giảm giá đổi lấy cam kết chi | Tải nền ổn định đã đo vài tháng |
| Spot/preemptible | Tận dụng công suất dư, có thể bị thu hồi | Xử lý lô chịu được gián đoạn |

AWS công bố Compute Savings Plans giảm **tối đa 66%** và EC2 Instance Savings Plans **tối đa 72%** so với on-demand ([AWS](https://aws.amazon.com/savingsplans/compute-pricing/)). "Tối đa" là trường hợp tốt nhất (thường kỳ hạn dài, trả trước) - đừng đưa con số này vào kế hoạch của bạn.

#### 2.4.1. Điểm hòa vốn khi cam kết

Cam kết nghĩa là trả tiền **cả khi máy rảnh**. Nếu mức giảm giá là $d$ và máy chỉ cần chạy tỷ lệ thời gian $u$:

$$\text{Cam kết có lợi khi } u > 1 - d$$

Giải thích: on-demand tốn $p \cdot u \cdot H$, cam kết tốn $p(1-d)H$ (với $p$ giá giờ, $H$ số giờ kỳ). Cho hai vế bằng nhau được $u^* = 1-d$.

*Ví dụ* (giá minh họa một máy 0,096 USD/giờ on-demand, 0,064 cam kết 1 năm): $d = 33{,}3\%$, $u^* = 66{,}7\%$. Máy chạy 30% thời gian: on-demand 21,02 USD/tháng so với cam kết 46,72 USD → **đừng cam kết**. Máy chạy 100%: 70,08 so với 46,72 USD → nên cam kết.

#### 2.4.2. Tắt ngoài giờ: khoản tiết kiệm dễ nhất

Môi trường phát triển/thử chỉ cần 12 giờ × 5 ngày = 60/168 giờ = **35,7%** thời gian. Tắt phần còn lại tiết kiệm khoảng **64%** tiền compute của môi trường đó (ổ đĩa vẫn tính tiền khi máy tắt).

### 2.5. FinOps - quản trị chi phí cloud

**Vấn đề**: trước đây mua máy phải qua phòng tài chính; với cloud, một lập trình viên bấm vài nút là phát sinh chi phí hằng tháng, tài chính chỉ biết khi hóa đơn đến. **FinOps** là cách làm để kỹ thuật, tài chính và kinh doanh **cùng chịu trách nhiệm** về chi tiêu, ra quyết định theo giá trị chứ không chỉ theo cắt giảm. FinOps Foundation mô tả ba pha lặp liên tục ([finops.org](https://www.finops.org/framework/lifecycle/)):

```
   +--> INFORM (nhìn thấy: ai tiêu, tiêu vào đâu, so với giá trị nào)
   |        |
   |        v
   |    OPTIMIZE (chọn việc: đúng cỡ, tắt, cam kết, đổi kiến trúc)
   |        |
   |        v
   +--- OPERATE (đưa vào quy trình: ngân sách, cảnh báo, chính sách, rà soát)
```

| Pha | Việc cụ thể của SME | Đầu ra |
|---|---|---|
| Inform | Gắn nhãn (tag) theo sản phẩm/bộ phận/môi trường; xem hóa đơn theo nhãn | Bảng chi phí theo trung tâm |
| Optimize | Tìm máy rảnh, đĩa mồ côi, lớp lưu trữ sai, cơ hội cam kết | Danh sách hành động có người chịu trách nhiệm |
| Operate | Đặt ngân sách + cảnh báo 50/80/100%; họp 30 phút/tháng | Chi phí trên đơn vị kinh doanh giảm hoặc được giải thích |

**Chỉ số đơn vị (unit economics)** - quan trọng hơn tổng hóa đơn:

$$\text{Chi phí cloud trên đơn hàng} = \frac{\text{Chi phí cloud tháng}}{\text{Số đơn hàng tháng}}$$

Hóa đơn tăng 20% mà đơn tăng 50% là tốt; hóa đơn đứng yên mà đơn giảm 30% là xấu.

**FOCUS** (FinOps Open Cost and Usage Specification) là đặc tả mở để chuẩn hóa dữ liệu hóa đơn giữa các hãng; bản 1.4 được phê chuẩn ngày 04/6/2026 ([focus.finops.org](https://focus.finops.org/focus-specification/)). Hữu ích khi bạn dùng nhiều nhà cung cấp.

### 2.6. TCO - tổng chi phí sở hữu

**Tại sao cần TCO?** So sánh "giá máy chủ 300 triệu" với "cloud 18 triệu/tháng" là so táo với cam: máy chủ còn kéo theo điện, bảo trì, nhân sự, phòng máy, nâng cấp; cloud còn kéo theo di chuyển, egress, hỗ trợ, người quản chi phí. TCO cộng **mọi dòng tiền trong cùng kỳ**, rồi quy về hiện tại vì tiền trả sớm đắt hơn tiền trả muộn (xem [`02-capital-budgeting.md`](../3-financial-management/02-capital-budgeting.md)):

$$PV_{TCO} = C_0 + \sum_{t=1}^{n} \frac{C_t}{(1+r)^t}$$

$C_0$: chi ban đầu; $C_t$: chi vận hành năm $t$; $r$: suất chiết khấu; $n$: số năm. Vì chỉ có chi phí, phương án có $PV_{TCO}$ **nhỏ hơn** tốt hơn (nếu lợi ích ngang nhau).

**Bảng hạng mục đủ để không bỏ sót**:

| On-premises | Cloud |
|---|---|
| Máy chủ, lưu trữ, mạng, UPS | Compute, lưu trữ, CSDL, egress |
| Bản quyền, lắp đặt | Phí di chuyển một lần, chạy song song |
| Điện, làm mát, chỗ đặt | Gói hỗ trợ |
| Bảo trì/bảo hành phần cứng | Công cụ giám sát, bảo mật |
| Nhân sự vận hành | Nhân sự cloud + quản trị chi phí |
| Dự phòng thảm họa | Dự phòng vùng khác |
| Nâng cấp giữa kỳ, thanh lý | Tăng giá, phí rời đi |

Ví dụ số đầy đủ xem case 3.4.

### 2.7. Mô hình chia sẻ trách nhiệm (Shared Responsibility)

Đây là chỗ SME hiểu sai nhiều nhất: *"lên cloud thì hãng lo bảo mật"*. AWS phân chia: hãng chịu **bảo mật CỦA cloud** (phần cứng, phần mềm nền, mạng, cơ sở vật chất); khách chịu **bảo mật TRONG cloud** ([AWS](https://aws.amazon.com/compliance/shared-responsibility-model/)). Phần của bạn **thay đổi theo dịch vụ**: với máy ảo (IaaS) bạn tự vá hệ điều hành, cài ứng dụng, cấu hình tường lửa; với dịch vụ trừu tượng hơn (S3, DynamoDB) bạn vẫn quản **dữ liệu, mã hóa, phân quyền**.

| Việc | IaaS | PaaS | SaaS |
|---|---|---|---|
| Trung tâm dữ liệu, phần cứng | NCC | NCC | NCC |
| Vá hệ điều hành | **Bạn** | NCC | NCC |
| Cấu hình mạng, ai truy cập được | **Bạn** | **Chia sẻ** | **Bạn** (cấu hình tài khoản) |
| Tài khoản, mật khẩu, MFA | **Bạn** | **Bạn** | **Bạn** |
| Phân loại và quyền truy cập dữ liệu | **Bạn** | **Bạn** | **Bạn** |
| Sao lưu và kiểm thử khôi phục | **Bạn** | Chia sẻ | Chia sẻ (đọc kỹ hợp đồng) |

**Ba việc bắt buộc tối thiểu**: (1) bật xác thực đa yếu tố (MFA) cho mọi tài khoản quản trị; (2) không dùng tài khoản root hằng ngày, cấp quyền tối thiểu; (3) có bản sao lưu **tách tài khoản/nhà cung cấp**, đã thử khôi phục. Chi tiết phòng thủ xem [`05-cybersecurity.md`](./05-cybersecurity.md).

### 2.8. Độ sẵn sàng: SLA, RTO, RPO

**SLA** (cam kết mức dịch vụ) là lời hứa về tỷ lệ thời gian hoạt động, kèm **tín dụng dịch vụ** nếu vi phạm - không phải bồi thường doanh thu bạn mất.

| Độ sẵn sàng | Thời gian ngừng tối đa/tháng (730 giờ) | Tối đa/năm |
|---|---|---|
| 99% | 438 phút | 87,6 giờ |
| 99,5% | 219 phút | 43,8 giờ |
| 99,9% | 43,8 phút | 8,76 giờ |
| 99,95% | 21,9 phút | 4,38 giờ |
| 99,99% | 4,4 phút | 0,88 giờ |

AWS công bố cam kết EC2 cấp vùng 99,99% khi triển khai trên nhiều Availability Zone, và cam kết thấp hơn cho một máy đơn lẻ ([SLA AWS](https://aws.amazon.com/ec2-sla/); đọc bản hiện hành).

**Chuỗi phụ thuộc nối tiếp** nhân xác suất: ba thành phần 99,95%, 99,95%, 99,9% cho $0{,}9995 \times 0{,}9995 \times 0{,}999 \approx 99{,}80\%$ (khoảng 87,5 phút/tháng). **Dự phòng song song** hai máy 99,5% cho lý thuyết $1-(0{,}005)^2 = 99{,}9975\%$ - nhưng chỉ đúng nếu hai máy hỏng **độc lập**; cùng vùng, cùng cấu hình sai, cùng mã lỗi thì không độc lập.

| Thuật ngữ | Câu hỏi | Ví dụ |
|---|---|---|
| **RTO** (Recovery Time Objective) | Được ngừng bao lâu? | 4 giờ |
| **RPO** (Recovery Point Objective) | Được mất bao nhiêu dữ liệu? | 15 phút |

Chi phí dự phòng nên so với **thiệt hại kỳ vọng**. *Ví dụ giả định minh họa*: lợi nhuận gộp bị mất 45 triệu/giờ ngừng.

| Phương án | Giờ ngừng kỳ vọng/năm | Thiệt hại kỳ vọng | Chi phí dự phòng/năm | Tổng |
|---|---|---|---|---|
| A: một vùng, sao lưu | 16 | 720 triệu | 0 | 720 triệu |
| B: hai AZ cùng vùng | 4 | 180 triệu | 96 triệu | **276 triệu** |
| C: đa vùng | 1 | 45 triệu | 330 triệu | 375 triệu |

B tối ưu trong giả định này. Kết luận đổi nếu giá trị một giờ ngừng khác - hãy thay số của bạn, và nhớ rằng giờ ngừng kỳ vọng là ước đoán có sai số lớn (đuôi hiếm gặp nhưng rất dài).

### 2.9. Di chuyển lên cloud (Migration)

AWS phân 7 chiến lược ("7 R") cho từng ứng dụng ([AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html)):

| Chiến lược | Nghĩa | Ví dụ SME | Công sức |
|---|---|---|---|
| Retire | Bỏ | Phần mềm không ai dùng | Thấp |
| Retain | Giữ nguyên tại chỗ | Máy điều khiển xưởng đời cũ | Thấp |
| Rehost | "Bê nguyên" lên máy ảo | Máy chủ kế toán cũ | Thấp-vừa |
| Relocate | Chuyển cả lớp ảo hóa sang cloud | Môi trường VMware | Vừa |
| Repurchase | Đổi sang SaaS | Email tự vận hành → Workspace/M365 | Vừa |
| Replatform | Chỉnh nhẹ để tận dụng dịch vụ quản lý | CSDL tự cài → CSDL quản lý | Vừa |
| Refactor | Viết lại kiểu cloud-native | Tách ứng dụng thành dịch vụ nhỏ | Cao nhất |

**Tại sao không refactor hết?** Vừa di chuyển vừa viết lại làm tăng rủi ro và kéo dài; chính tài liệu AWS khuyên tránh refactor hàng loạt trong di chuyển lớn. Di chuyển trước, hiện đại hóa sau phần nào đáng tiền.

```
Lộ trình 5 bước
[1 Kiểm kê] -> [2 Phân loại 7R + rủi ro dữ liệu] -> [3 Thí điểm 1 hệ thống ít rủi ro]
      -> [4 Di chuyển theo đợt, chạy song song, có đường lui] -> [5 Tối ưu FinOps + tắt hệ cũ]
```

Quên bước "tắt hệ cũ" là lỗi phổ biến: trả hai lần trong nhiều tháng.

### 2.10. Vendor lock-in (phụ thuộc nhà cung cấp)

**Bản chất**: chi phí chuyển đổi (switching cost) làm bạn khó rời đi dù có lựa chọn tốt hơn. Nguồn phụ thuộc:

| Nguồn | Ví dụ | Giảm bằng |
|---|---|---|
| Dữ liệu | Khối lượng lớn, định dạng riêng, phí egress | Xuất định kỳ sang định dạng mở |
| Dịch vụ độc quyền | Hàm, hàng đợi, CSDL riêng của hãng | Dùng chuẩn mở (PostgreSQL, container) ở phần lõi |
| Kỹ năng | Đội chỉ biết một hãng | Tài liệu hóa, hạ tầng dạng mã (IaC) |
| Hợp đồng | Cam kết 3 năm, mức chi tối thiểu | Cam kết ngắn, bậc thang |

**Ước tính chi phí rời đi** (giả định minh họa, 20 TB dữ liệu): egress $(20.000-100)\times 0{,}12 = 2.388$ USD (khoảng 62,7 triệu VND, tỷ giá 26.270); 3 kỹ sư × 4 tháng × 60 triệu = 720 triệu; 2 tháng chạy song song × 40 triệu = 80 triệu; **tổng khoảng 863 triệu**. Nhân công lớn hơn egress rất nhiều.

**Quy định và chính sách đáng theo dõi**: Đạo luật Dữ liệu EU (Data Act) cấm phí chuyển đổi nhà cung cấp từ **12/01/2027** ([DLA Piper](https://www.dlapiper.com/en/insights/publications/law-in-tech/2026/cloud-exit-under-the-eu-data-act)); Google, AWS, Microsoft đã công bố miễn egress khi khách rời đi từ 2024 (điều kiện riêng từng hãng). Áp dụng EU không đồng nghĩa áp dụng cho khách Việt Nam - đọc hợp đồng. Miễn egress **không** làm việc di chuyển thành miễn phí.

**Đừng quá đà**: tránh lock-in bằng mọi giá (chỉ dùng máy ảo trần, tự dựng mọi thứ) làm mất chính lợi ích của cloud. Mục tiêu là **biết giá của phụ thuộc** và chấp nhận có chủ đích.

### 2.11. Pháp lý Việt Nam liên quan (cần đối chiếu văn bản hiện hành)

| Văn bản | Điểm đáng chú ý với người dùng cloud |
|---|---|
| **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15** và **Nghị định 356/2025/NĐ-CP** | Dùng cloud của nhà cung cấp nước ngoài/máy chủ ngoài VN có thể là **chuyển dữ liệu cá nhân xuyên biên giới**: lập hồ sơ đánh giá tác động, gửi cơ quan chuyên trách trong 60 ngày từ lần chuyển đầu (theo luật); có trường hợp được miễn (ví dụ lưu dữ liệu người lao động của chính tổ chức trên cloud) |
| **Luật An ninh mạng 116/2025/QH15** và **Nghị định 333/2026/NĐ-CP** | Doanh nghiệp trong nước cung cấp một số dịch vụ trên mạng/Internet thuộc diện nghĩa vụ lưu dữ liệu người dùng tại VN; doanh nghiệp nước ngoài chỉ khi đủ điều kiện (theo tóm tắt của [EY](https://www.ey.com/vi_vn/technical/tax/tax-and-law-updates/tin-nhanh-phap-ly-nghi-dinh-so-333-2026-nd-cp-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-an-ninh-mang)); log hệ thống lưu tối thiểu 12 tháng. Phạm vi áp dụng và quan hệ với Nghị định 53/2022 cần luật sư đọc bản gốc |
| **Luật Chuyển đổi số 148/2025/QH15** (hiệu lực 01/7/2026) | Khung chung về hạ tầng số, dữ liệu số |
| **Luật Công nghiệp công nghệ số 71/2025/QH15** (hiệu lực 01/01/2026) | Khung cho công nghiệp công nghệ số, gồm AI, bán dẫn, tài sản số |

Ngành ngân hàng, y tế, viễn thông có quy định riêng. **Hành động**: lập bảng "loại dữ liệu → nơi lưu → cơ sở pháp lý → hồ sơ cần" trước khi chọn vùng cloud. Xem [`07-data-privacy.md`](../9-business-law-and-ethics/07-data-privacy.md).

---

## III. Case Studies thực tế

> **Quy ước**: "dữ liệu công khai" kèm nguồn; "giả định minh họa" là số tự đặt; "diễn giải" là cách tài liệu áp khung, không phải phát biểu của doanh nghiệp.

### 3.1. Case thành công: Netflix di chuyển hạ tầng phát trực tuyến lên AWS (2008-2016)

#### Bối cảnh

Theo [bài công bố của Netflix](https://about.netflix.com/en/news/completing-the-netflix-cloud-migration): tháng 8/2008, một lỗi hỏng cơ sở dữ liệu lớn khiến công ty không gửi được DVD trong ba ngày. Sự cố phơi bày rủi ro phụ thuộc vào các cơ sở dữ liệu quan hệ lớn, đơn lẻ trong trung tâm dữ liệu riêng.

#### Số liệu công khai

| Mốc / chỉ số | Giá trị |
|---|---|
| Bắt đầu | 8/2008 |
| Hoàn tất (tắt phần trung tâm dữ liệu cuối cùng cho dịch vụ streaming) | đầu tháng 1/2016, tức hơn 7 năm kể từ 8/2008 |
| Thành viên streaming | gấp 8 lần so với 2008 |
| Tổng thời lượng xem | tăng khoảng ba bậc độ lớn (khoảng 1.000 lần) |
| Mục tiêu sẵn sàng | tiến gần "bốn số 9" (99,99%) |

#### Phân tích từng bước (diễn giải)

**Bước 1 - Vấn đề thật**: không phải "máy chủ đắt" mà là **điểm hỏng đơn** (single point of failure) và khó mở rộng theo tăng trưởng.

**Bước 2 - Chọn chiến lược**: không "bê nguyên". Netflix xây lại theo cloud-native: tách ứng dụng nguyên khối thành hàng trăm dịch vụ nhỏ, dùng cơ sở dữ liệu NoSQL, thay quy trình phát hành tập trung bằng phát hành liên tục và đội tự phục vụ. Theo bảng 2.9 đây là **Refactor** - chiến lược tốn nhất.

**Bước 3 - Vì sao refactor hợp lý với họ?** Quy mô lớn, công nghệ là lõi kinh doanh, có đội kỹ sư mạnh, và mở rộng quốc tế (ngày 06/01/2016 vào hơn 130 nước) cần co giãn toàn cầu.

**Bước 4 - Chi phí**: theo Netflix, tiết kiệm **không** phải mục tiêu chính; chi phí cloud trên mỗi lượt bắt đầu xem thấp hơn nhiều so với trung tâm dữ liệu là "lợi ích phụ". Đây là chỉ số **đơn vị** đúng kiểu FinOps.

**Bước 5 - Điều chưa biết**: số tiền đầu tư tổng, chi phí đội ngũ, chi phí chạy song song suốt nhiều năm. Công ty công bố thành công nên có thiên lệch trình bày.

#### Diễn giải kinh doanh

Netflix đổi hạ tầng kèm đổi **cách tổ chức và phát hành phần mềm**. Cloud khuếch đại một tổ chức đã sẵn sàng đổi cách làm; không thay thế được việc đó (xem [`07-change-management.md`](../5-organizational-behavior/07-change-management.md)).

#### Bài học và hành động

1. Nêu rõ vấn đề kinh doanh (độ tin cậy, tốc độ, mở thị trường) trước khi nói "lên cloud".
2. Đo **chi phí trên đơn vị** chứ không chỉ tổng hóa đơn.
3. SME không nên bắt chước mức refactor của Netflix; dùng SaaS hoặc replatform có chọn lọc.

### 3.2. Case thất bại: Code Spaces đóng cửa sau khi mất tài khoản quản trị (6/2014)

#### Bối cảnh

Code Spaces là dịch vụ lưu trữ mã nguồn chạy trên AWS. Ngày 17/6/2014, công ty bị tấn công từ chối dịch vụ rồi phát hiện kẻ tấn công đã vào được bảng điều khiển AWS và đòi tiền chuộc (theo [The Register](https://www.theregister.com/2014/06/18/code_spaces_destroyed/), [CSO Online](https://www.csoonline.com/article/547518/disaster-recovery-code-spaces-forced-to-close-its-doors-after-security-incident.html)).

#### Số liệu và sự kiện công khai

| Điểm | Nội dung |
|---|---|
| Phạm vi xóa | snapshot ổ đĩa (EBS), kho S3, ảnh máy (AMI), một số máy và ổ đĩa |
| Vị trí bản sao lưu | có nhân bản và sao lưu nhưng đều điều khiển được từ cùng bảng điều khiển |
| Xác thực | theo thông tin công ty sau đó, chưa bật xác thực hai bước; nghi lộ tên đăng nhập/mật khẩu (một số chi tiết chưa rõ) |
| Kết cục | công ty ngừng hoạt động |

#### Phân tích từng bước (diễn giải, chỉ ở góc phòng thủ)

**Bước 1 - Lớp trách nhiệm nào?** Theo mô hình 2.7, quản lý tài khoản và quyền truy cập, cấu hình sao lưu thuộc **khách hàng**, không phải hạ tầng của hãng cloud.

**Bước 2 - Vì sao sao lưu không cứu được?** Bản sao chung "quyền lực" với bản gốc. Một tài khoản bị chiếm thì cả hai mất cùng lúc: đây là **tương quan hỏng** - đúng cái làm công thức dự phòng song song ở 2.8 sai.

**Bước 3 - Điều gì có thể đã giảm thiệt hại** (khuyến nghị chung, không kết luận về nguyên nhân duy nhất): MFA; phân quyền tối thiểu; bản sao ở **tài khoản riêng** với khóa bất biến (object lock); kịch bản ứng cứu đã diễn tập.

**Bước 4 - Tính rủi ro (giả định minh họa)**: xác suất bị chiếm tài khoản quản trị 3%/năm, thiệt hại 5 tỷ → thiệt hại kỳ vọng $0{,}03 \times 5.000 = 150$ triệu/năm; một tài khoản sao lưu riêng + công cụ MFA tốn vài triệu đến vài chục triệu/năm. Chi phí phòng thủ nhỏ hơn nhiều so với rủi ro kỳ vọng, chưa kể rủi ro tồn vong.

#### Đối chiếu: hai sự cố khác cùng bài học

| Sự cố | Điều xảy ra | Bài học |
|---|---|---|
| Quỹ hưu trí UniSuper (Úc), 5/2024 | Google Cloud và UniSuper công bố: cấu hình sai khi cấp phát dẫn tới xóa đăng ký đám mây riêng, mất cả hai vùng; khôi phục được nhờ **bản sao ở nhà cung cấp khác**, gián đoạn khoảng hai tuần ([iTnews](https://www.itnews.com.au/news/unisupers-google-cloud-environment-was-deleted-607786), [InfoQ](https://www.infoq.com/news/2024/05/google-cloud-unisuper-outage/)) | Nhiều vùng cùng một tài khoản/hãng chưa đủ |
| Cháy trung tâm dữ liệu OVHcloud Strasbourg, 3/2021 | Một số khách mất dữ liệu; năm 2023 tòa thương mại Lille buộc OVHcloud bồi thường cho một số khách đã mua dịch vụ sao lưu, có kháng cáo; đơn kiện của khách không triển khai sao lưu bị bác ([DCD](https://datacenterdynamics.com/en/news/ovhcloud-ordered-to-pay-250k-to-two-customers-who-lost-data-in-strasbourg-data-center-fire); trạng thái kháng cáo chưa kiểm tra) | "Đã mua sao lưu" chưa đủ: hỏi bản sao nằm **ở đâu**, và tự sao lưu |

#### Bài học và hành động

1. Quy tắc 3-2-1: ba bản, hai loại phương tiện/dịch vụ, một bản tách biệt (ngoại tuyến hoặc tài khoản khác).
2. **Thử khôi phục** hằng quý; bản sao chưa thử là giả thuyết.
3. MFA cho tài khoản quản trị là việc làm ngay hôm nay.

### 3.3. Case Việt Nam công khai: Techcombank hiện đại hóa ngân hàng số trên AWS

#### Bối cảnh

Theo [case study do AWS công bố](https://aws.amazon.com/solutions/case-studies/techcombank-case-study/) (trang không ghi ngày đăng): hạ tầng tại chỗ dựa trên giải pháp bên thứ ba phải mở rộng thủ công, cấp phát chậm, trong khi giao dịch số tăng khoảng 30% mỗi quý. Đây là **tài liệu do nhà cung cấp viết**, nên đọc như thông tin tiếp thị có số liệu, không phải đánh giá độc lập.

#### Số liệu công khai (tách đã đạt và dự kiến)

| Loại | Chỉ số |
|---|---|
| Đã đạt (theo case) | hơn 8 triệu giao dịch/ngày; phản hồi nhanh hơn tới 35% (đo tuần đầu sau di chuyển); giảm 30% thời gian đưa tính năng mới; giảm 10% thời gian ngừng so năm trước; hơn 50% tải compute chạy trên AWS |
| Di chuyển | khoảng 6 tháng cho đợt triển khai; khoảng 2 PB dữ liệu, không gián đoạn dịch vụ (theo case) |
| **Dự kiến** (chưa phải kết quả) | tiết kiệm chi phí tới **10,4 triệu USD trong 5 năm** |

#### Phân tích từng bước (diễn giải)

**Bước 1 - Động lực**: tăng trưởng làm hạ tầng cố định thành nút thắt. Đây là dạng nhu cầu mà co giãn có giá trị cao.

**Bước 2 - Chiến lược**: dùng dịch vụ quản lý (Aurora, ElastiCache, MSK, EKS, OpenSearch, DMS) và hạ tầng dạng mã. Đây là hỗn hợp **replatform/refactor**, đánh đổi phụ thuộc dịch vụ riêng lấy tốc độ.

**Bước 3 - Đọc con số dự kiến**: $10{,}4/5 \approx 2{,}08$ triệu USD/năm, khoảng 273 tỷ VND cả 5 năm theo tỷ giá 26.270. Để tin được cần biết: so với phương án cơ sở nào, gồm chi phí di chuyển chưa, giả định tăng trưởng nào. Case không công bố các điểm này.

**Bước 4 - Chỉ số nào so sánh được?** "Nhanh hơn tới 35% trong tuần đầu" là giá trị **tốt nhất, ngắn hạn**; "giảm 10% thời gian ngừng" cần biết gốc so sánh.

**Bước 5 - Pháp lý**: với ngân hàng, việc đặt dữ liệu ở đâu chịu quy định riêng; tài liệu công khai không nêu chi tiết và ta **không suy đoán**.

#### Bài học và hành động

1. Khi đọc case của nhà cung cấp, đánh dấu từng số là "đã đạt", "dự kiến" hay "mục tiêu".
2. Ghi **đường cơ sở** (baseline) trước di chuyển, nếu không sẽ không chứng minh được lợi ích.
3. Dịch vụ quản lý giúp đội nhỏ đi nhanh, hãy ghi rõ phụ thuộc đã chấp nhận.

#### Ví dụ đối chiếu ngược chiều: 37signals rời cloud công cộng

Công ty 37signals (Basecamp, HEY) công khai rằng hóa đơn cloud khoảng 3,2 triệu USD/năm, sau khi mua khoảng 700 nghìn USD phần cứng giảm còn khoảng 1,3 triệu USD/năm; kế hoạch chuyển tiếp lưu trữ năm 2025 đã công bố ([The Register](https://www.theregister.com/2025/05/09/37signals_cloud_repatriation_storage_savings), [DHH](https://world.hey.com/dhh/our-cloud-exit-savings-will-now-top-ten-million-over-five-years-c7d9b5bd); việc hoàn tất chưa kiểm chứng ở đây). Chênh lệch $3{,}2 - 1{,}3 = 1{,}9$ triệu USD/năm so với 700 nghìn mua máy cho payback xấp xỉ 4,4 tháng **theo số tự công bố** (chưa tính đủ nhân công). Họ có tải ổn định và đội vận hành mạnh - hai điều kiện đa số SME **không** có.

### 3.4. Case SME Việt Nam (giả định minh họa): Phân phối thực phẩm Minh An - chuyển lên cloud rồi quản hóa đơn

> Tên doanh nghiệp, số liệu, giá và tỷ giá áp dụng đều là **giả định minh họa** (trừ giá máy ảo và tỷ giá tham khảo đã nêu nguồn).

#### Bối cảnh

Minh An phân phối thực phẩm cho 600 điểm bán. Máy chủ kế toán - đặt hàng đặt tại kho đã 6 năm, hỏng nguồn một lần làm ngừng đơn hàng nửa ngày. Lãnh đạo cân nhắc: **A.** mua hệ máy mới tại chỗ; **B.** chuyển lên cloud (replatform: ứng dụng trên máy ảo, CSDL quản lý).

#### Số liệu giả định

- Chiết khấu $r = 12\%$, kỳ 5 năm, tỷ giá 26.270 VND/USD.
- **A (on-prem)**: máy chủ 2 × 140, lưu trữ + sao lưu 110, mạng/tường lửa/UPS 70, lắp đặt + bản quyền 60 → $C_0 = 520$ triệu. Hằng năm: điện 36, bảo trì 12% của 520 = 62,4; nhân sự 0,4 người × 360 = 144; thuê chỗ 24; dự phòng 30 → 296,4 triệu. Nâng cấp năm 3: thêm 60.
- **B (cloud)**: 3 máy `m6i.large` on-demand $3 \times 0{,}12 \times 730 = 262{,}8$ USD; CSDL quản lý 260 USD (giả định); lưu trữ 1.024 GB × 0,025 = 25,6 USD; egress $(500-100) \times 0{,}12 = 48$ USD; sao lưu + giám sát 90 USD. Cộng **686,4 USD/tháng** ≈ 18,03 triệu/tháng ≈ 216,4 triệu/năm. Thêm nhân sự 0,2 người × 360 = 72 và hỗ trợ 24 → 312,4 triệu/năm; di chuyển một lần 180 triệu.

#### Phân tích từng bước

**Bước 1 - Tổng danh nghĩa 5 năm**: A = $520 + 5 \times 296{,}4 + 60 = 2.062$ triệu; B = $180 + 5 \times 312{,}4 \approx 1.742$ triệu.

**Bước 2 - Quy về hiện tại (12%)**: $PV_A \approx 1.631$ triệu; $PV_B \approx 1.306$ triệu. B rẻ hơn khoảng **325 triệu** hiện giá.

**Bước 3 - Độ nhạy**: điểm hòa vốn là khi phần hạ tầng cloud đắt hơn khoảng **42%** so giả định. Nếu chi phí hạ tầng tăng 15%/năm, $PV_B \approx 1.545$ (vẫn rẻ hơn); tăng 30%/năm, $PV_B \approx 1.857$ (đắt hơn A). *Lưu ý công bằng*: tải tăng 30%/năm cũng buộc A mua thêm máy, mà mô hình này chưa tính - nên đây là ngưỡng cảnh báo, không phải kết luận.

**Bước 4 - Yếu tố phi tài chính**: B cắt được điểm hỏng đơn (nguồn, ổ đĩa tại kho), nhưng phụ thuộc đường truyền kho (cần đường dự phòng 4G/5G) và cần kiểm tra nghĩa vụ dữ liệu khách hàng (2.11). Quyết định: **chọn B** kèm đường Internet dự phòng và sao lưu tách tài khoản.

#### Sau 9 tháng: hóa đơn phình

Đội thêm môi trường thử, máy lớn "cho chắc", log bật tối đa. Hóa đơn hạ tầng và dịch vụ thực tế lên **92 triệu/tháng** (cao hơn nhiều kế hoạch 18 triệu do thêm ứng dụng bán hàng cho đại lý, phân tích và môi trường thử - giả định): compute 46 (sản xuất 26, thử 20), CSDL 21, lưu trữ 11, egress 8, khác 6.

#### FinOps từng bước (triệu/tháng)

| Hành động | Cách tính | Tiết kiệm |
|---|---|---|
| Tắt môi trường thử ngoài giờ | $20 \times (1 - 60/168)$ | 12,86 |
| Đúng cỡ máy sản xuất (rightsizing) | 26 × 25% | 6,50 |
| Cam kết 1 năm cho 70% tải nền còn lại | $(26-6{,}5) \times 70\% \times 33{,}3\%$ | 4,55 |
| Chuyển 60% lưu trữ sang lớp lạnh, rẻ hơn 50% | 11 × 60% × 50% | 3,30 |
| Xóa đĩa, IP, snapshot mồ côi | kiểm kê | 4,00 |
| Thu nhỏ CSDL | 21 × 20% | 4,20 |
| **Tổng** | | **35,41** (38,5%) |

Hóa đơn còn **56,59 triệu/tháng**. Chi phí làm FinOps: 90 triệu một lần + 6 triệu/tháng (giả định). Lợi ích ròng tháng 29,41 → payback khoảng **3,1 tháng**; ròng năm đầu khoảng **263 triệu**. Chi phí cloud trên đơn (38.000 đơn/tháng): **2.421 → 1.489 đồng**.

#### Diễn giải và bài học

1. Quyết định di chuyển dựa trên TCO đúng **tại thời điểm đó**; hóa đơn phải được quản tiếp, nếu không kế hoạch sai.
2. Tắt ngoài giờ và đúng cỡ trước, **cam kết sau cùng** (cam kết trên máy quá lớn là khóa lãng phí 1-3 năm).
3. Gắn nhãn chi phí từ ngày đầu; đặt ngân sách và cảnh báo.
4. So thực tế với giả định mỗi quý, công khai chênh lệch với lãnh đạo.

---

## IV. Ứng dụng cho SME

### 4.1. Cây quyết định nhanh

```
Việc này có phải lợi thế cạnh tranh riêng?
 |-- Không --> có SaaS đáp ứng và luật cho phép? --> Có: DÙNG SaaS
 |                                              --> Không: PaaS/NCC trong nước
 |-- Có ----> tải biến động hoặc chưa biết? --> Có: PaaS/serverless trên public cloud
                                         --> Không, ổn định, lớn: so TCO cloud (có cam kết) vs tại chỗ
```

### 4.2. Lộ trình 90 ngày

| Giai đoạn | Việc | Sản phẩm |
|---|---|---|
| Ngày 1-30 | Kiểm kê hệ thống, dữ liệu, chi phí hiện tại; bật MFA; sao lưu tách biệt | Bảng kiểm kê, baseline chi phí và thời gian ngừng |
| Ngày 31-60 | Thí điểm một hệ thống ít rủi ro; gắn nhãn; đặt cảnh báo ngân sách | Kết quả thí điểm, TCO cập nhật |
| Ngày 61-90 | Quyết định mở rộng; diễn tập khôi phục; lịch họp FinOps hằng tháng | Kế hoạch đợt, RTO/RPO đã kiểm chứng |

### 4.3. Phân quyền tối thiểu trong tổ chức nhỏ

| Vai trò | Trách nhiệm cloud |
|---|---|
| Chủ/CEO | Phê duyệt ngân sách, ngưỡng cảnh báo, mức RTO/RPO chấp nhận |
| Kế toán | Nhận hóa đơn, đối soát theo nhãn, theo dõi ngân sách |
| Kỹ thuật/đối tác | Cấu hình, tối ưu, sao lưu, báo cáo tháng |
| Người phụ trách dữ liệu | Hồ sơ dữ liệu cá nhân, nơi lưu, hợp đồng |

Thuê ngoài: ghi rõ **tài khoản cloud đứng tên doanh nghiệp bạn**, quyền root do bạn giữ, có điều khoản bàn giao.

### 4.4. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| "Bê nguyên" rồi mong rẻ hơn | Hóa đơn cao hơn máy cũ | Đúng cỡ, tắt ngoài giờ, chọn SaaS/PaaS |
| Không gắn nhãn | Không biết ai tiêu | Bắt buộc nhãn khi tạo tài nguyên |
| Cam kết 3 năm ngay | Khóa lãng phí | Đo 2-3 tháng rồi mới cam kết |
| Sao lưu cùng tài khoản | Mất cùng lúc | Tài khoản/nhà cung cấp tách biệt |
| Đối tác giữ tài khoản root | Mất quyền kiểm soát | Tài khoản đứng tên mình |
| Bỏ qua pháp lý dữ liệu | Rủi ro tuân thủ | Bảng dữ liệu - nơi lưu - cơ sở pháp lý |
| Không tắt hệ cũ | Trả hai lần | Đặt ngày tắt trong kế hoạch |
| Chỉ tin SLA | Tín dụng nhỏ, thiệt hại lớn | Tự thiết kế dự phòng theo giá trị giờ ngừng |

### 4.5. Câu hỏi hỏi nhà cung cấp/đối tác

1. Dữ liệu lưu ở vùng nào, sao lưu ở đâu, có sao chép ra ngoài VN không?
2. SLA cấp nào, đo thế nào, bồi hoàn là gì?
3. Xuất toàn bộ dữ liệu bằng cách nào, định dạng gì, phí bao nhiêu?
4. Chính sách tăng giá và thời hạn báo trước?
5. Ai chịu trách nhiệm vá lỗi, sao lưu, khôi phục - ghi ở đâu trong hợp đồng?
6. Kênh hỗ trợ, thời gian phản hồi sự cố nghiêm trọng?

---

## V. Tools & Templates

### 5.1. Công cụ

| Nhóm | Công cụ | Chi phí (tham khảo) | Dùng để |
|---|---|---|---|
| Ước tính giá | AWS Pricing Calculator, Azure Pricing Calculator, Google Cloud Pricing Calculator | Miễn phí | Lập TCO ban đầu |
| Theo dõi chi phí | AWS Cost Explorer và Budgets; Azure Cost Management; Google Cloud Billing reports và budgets | Phần lớn tính năng cơ bản miễn phí, xem điều khoản từng hãng | Cảnh báo, phân tích |
| Tối ưu | AWS Compute Optimizer, Azure Advisor, Google Cloud Recommender | Kiểm tra trang giá | Gợi ý đúng cỡ |
| Hạ tầng dạng mã | Terraform/OpenTofu, AWS CloudFormation, Bicep | Công cụ lõi có bản miễn phí | Tái lập, giảm lỗi tay, hỗ trợ rời đi |
| Chuẩn chi phí | FOCUS | Đặc tả mở | Gộp hóa đơn nhiều hãng |
| Năng suất SaaS | Google Workspace, Microsoft 365 | Theo người/tháng | Email, tài liệu, lưu trữ |

### 5.2. Template: phiếu quyết định di chuyển (1 trang/hệ thống)

```
Hệ thống: ______________   Người sở hữu: ______________
Vấn đề đang gặp: ______________________________________
Chiến lược 7R: [Retire/Retain/Rehost/Relocate/Repurchase/Replatform/Refactor]
Dữ liệu cá nhân: [Có/Không]  Nơi lưu: ____  Hồ sơ cần: ____
RTO: ____ giờ   RPO: ____ phút   Giá trị 1 giờ ngừng: ____ triệu
TCO 5 năm (PV): hiện tại ____  |  đề xuất ____
Giả định nhạy nhất: _________________  Điểm hòa vốn: _________
Kế hoạch rời đi: xuất dữ liệu bằng ________ , ước tính ____ triệu
Đường lui nếu lỗi: ____________________   Ngày tắt hệ cũ: ______
Phê duyệt: ______   Ngày rà soát lại: ______
```

### 5.3. Template: bảng TCO (Google Sheets/Excel)

| Dòng | Năm 0 | Năm 1 | Năm 2 | Năm 3 | Năm 4 | Năm 5 |
|---|---|---|---|---|---|---|
| Phần cứng/di chuyển | | | | | | |
| Compute, lưu trữ, CSDL, egress | | | | | | |
| Bản quyền, hỗ trợ | | | | | | |
| Điện, chỗ đặt, bảo trì | | | | | | |
| Nhân sự | | | | | | |
| Dự phòng, sao lưu | | | | | | |
| **Tổng** | | | | | | |

Công thức Excel: `=B8 + NPV(12%, C8:G8)` (hàng 8 là Tổng; `NPV` của Excel chiết khấu từ năm 1 nên cộng riêng năm 0). Thêm ô "tăng trưởng hạ tầng cloud %" để chạy độ nhạy.

### 5.4. Template: biên bản họp FinOps (30 phút/tháng)

| Mục | Ghi |
|---|---|
| Chi phí tháng / ngân sách / chênh lệch | |
| Chi phí trên đơn hàng (và xu hướng 3 tháng) | |
| 3 khoản tăng mạnh nhất và lý do | |
| Hành động, người phụ trách, hạn | |
| Cam kết sắp hết hạn | |
| Sao lưu/khôi phục đã thử? | |

---

## VI. Bài tập thực hành

### Bài 1 - Phân loại mô hình

Xác định IaaS, PaaS hay SaaS: (a) thuê máy ảo tự cài hệ điều hành và ứng dụng; (b) dùng phần mềm kế toán qua trình duyệt trả theo tháng; (c) cơ sở dữ liệu do hãng vá lỗi và sao lưu, bạn chỉ tạo bảng.

**Đáp án**: (a) IaaS; (b) SaaS; (c) PaaS. Trong cả ba, **dữ liệu và phân quyền** vẫn do bạn chịu trách nhiệm.

### Bài 2 - Có nên cam kết?

Máy 0,096 USD/giờ on-demand, cam kết 1 năm 0,064 USD/giờ. Máy chỉ cần chạy 40% thời gian.

**Đáp án**: $d = 1 - 0{,}064/0{,}096 = 33{,}3\%$, ngưỡng $u^* = 66{,}7\%$. $40\% < 66{,}7\%$ nên on-demand: $0{,}096 \times 730 \times 0{,}4 \approx 28{,}03$ USD so với cam kết $0{,}064 \times 730 = 46{,}72$ USD.

### Bài 3 - Độ sẵn sàng chuỗi

Ứng dụng phụ thuộc nối tiếp dịch vụ 99,9% và CSDL 99,8%. Độ sẵn sàng và phút ngừng/tháng (730 giờ)?

**Đáp án**: $0{,}999 \times 0{,}998 = 99{,}70\%$; ngừng $(1 - 0{,}997002) \times 43.800 \approx 131$ phút.

### Bài 4 - Chọn theo TCO

Chiết khấu 10%, 3 năm. X: chi ban đầu 200 triệu, sau đó 96/năm. Y: chi ban đầu 30, sau đó 150/năm. Chọn phương án nào?

**Đáp án**: $PV_X = 200 + 96/1{,}1 + 96/1{,}1^2 + 96/1{,}1^3 \approx 438{,}7$; $PV_Y = 30 + 150/1{,}1 + 150/1{,}1^2 + 150/1{,}1^3 \approx 403{,}0$. Chọn **Y** về chi phí, sau đó xét thêm rủi ro, dịch vụ và khả năng rời đi. Lưu ý kỳ dài hơn có thể đảo kết luận vì Y có chi phí năm cao hơn.

### Bài 5 - Tình huống

Một đối tác đề nghị giữ tài khoản root AWS của bạn, sao lưu vào cùng tài khoản, và "bật MFA sau". Nêu ba yêu cầu sửa.

**Đáp án gợi ý**: (1) tài khoản đứng tên doanh nghiệp, root do bạn giữ, đối tác dùng quyền tối thiểu; (2) bản sao lưu ở tài khoản tách biệt, khóa không cho xóa, thử khôi phục; (3) bật MFA trước khi đưa dữ liệu thật lên. Liên hệ case 3.2.

### Bài 6 - Tự làm

Lập phiếu 5.2 và bảng TCO cho một hệ thống của doanh nghiệp bạn, nêu giả định nhạy nhất và điểm hòa vốn. (Không có đáp án duy nhất; tự kiểm tra bằng checklist dưới đây.)

---

## PHỤ LỤC: CHECKLIST CLOUD COMPUTING TỔNG HỢP

### A. Trước khi chuyển

□ Đã nêu vấn đề kinh doanh cụ thể (tin cậy, tốc độ, chi phí, mở thị trường)
□ Đã kiểm kê hệ thống, dữ liệu, chi phí và thời gian ngừng hiện tại (baseline)
□ Đã phân loại từng hệ thống theo 7R; ưu tiên SaaS khi phù hợp
□ Đã lập bảng dữ liệu - nơi lưu - cơ sở pháp lý, rà soát chuyển dữ liệu xuyên biên giới
□ TCO 3-5 năm có đủ di chuyển, egress, hỗ trợ, nhân sự; có độ nhạy
□ Đã ước tính chi phí và cách rời đi

### B. Khi triển khai

□ Tài khoản đứng tên doanh nghiệp, MFA bật, quyền tối thiểu
□ Sao lưu tách biệt và **đã thử khôi phục**; RTO/RPO ghi rõ
□ Gắn nhãn chi phí bắt buộc; ngân sách và cảnh báo 50/80/100%
□ Có đường lui và đường Internet dự phòng nếu vận hành phụ thuộc mạng
□ Có ngày tắt hệ cũ

### C. Vận hành hằng tháng/quý

□ Họp FinOps, xem chi phí trên đơn vị kinh doanh
□ Tắt ngoài giờ, đúng cỡ, dọn tài nguyên mồ côi
□ Chỉ cam kết sau khi đo tải ổn định; theo dõi ngày hết hạn
□ Rà quyền truy cập, tài khoản nhân viên đã nghỉ
□ So thực tế với giả định TCO; cập nhật giá, SLA, quy định

### D. Công thức và khung tổng hợp

| Nội dung | Công thức / quy tắc |
|---|---|
| Hiện giá TCO | $PV = C_0 + \sum C_t/(1+r)^t$ |
| Hòa vốn cam kết | có lợi khi $u > 1 - d$ |
| Tắt ngoài giờ | tiết kiệm $= 1 - h/168$ (h: số giờ chạy/tuần) |
| Sẵn sàng nối tiếp | $A = \prod A_i$ |
| Sẵn sàng song song (độc lập) | $A = 1 - \prod (1-A_i)$ |
| Ngừng cho phép/tháng | $(1-A) \times 730$ giờ |
| Thiệt hại kỳ vọng | xác suất × tổn thất; hoặc giờ ngừng kỳ vọng × giá trị 1 giờ |
| Chi phí đơn vị | chi phí cloud / số đơn (khách, giao dịch) |
| Payback | chi phí một lần / lợi ích ròng mỗi tháng |
| 7R | Retire, Retain, Rehost, Relocate, Repurchase, Replatform, Refactor |
| FinOps | Inform → Optimize → Operate (lặp) |
| Sao lưu | 3-2-1, tách tài khoản, thử khôi phục |

*Tài liệu tham khảo: NIST SP 800-145 (Mell & Grance, 2011); AWS Shared Responsibility Model, Prescriptive Guidance (7 R), Savings Plans, EC2 SLA; FinOps Foundation (framework, FOCUS 1.4); Flexera State of the Cloud 2026; Synergy Research/TechInsights (quý III/2026); About Netflix (2016); AWS case study Techcombank; The Register, CSO Online, iTnews, InfoQ, DCD (Code Spaces, UniSuper, OVHcloud, 37signals); DLA Piper (EU Data Act); EY Việt Nam (Nghị định 333/2026) và các văn bản Luật 91/2025/QH15, Nghị định 356/2025/NĐ-CP, Luật 116/2025/QH15, Luật 71/2025/QH15, Luật 148/2025/QH15. Số liệu, giá, thị phần và pháp lý tra cứu tháng 12/2026, có thể đã thay đổi; cần đối chiếu nguồn gốc và văn bản hiện hành.*
