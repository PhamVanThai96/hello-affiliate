# Đào sâu

Biên tập viên chấm: "chiều sâu chỉ ở mức nhập môn". Lượt này thêm chiều sâu mà không làm người mới nản. Làm SAU khi xong PHA-KHUON.md. QUY-UOC.md vẫn áp dụng.

## 1. Mỗi chương thêm một khối `:::deep Tiêu đề`
Khối gập lại được, 300 đến 550 từ, đặt sau mục mà nó đào sâu (đừng chương nào cũng đặt cùng một chỗ). Tiêu đề là một câu hỏi hoặc nhận định cụ thể: "CAPM sai ở đâu mà người ta vẫn dùng". Bỏ qua khối này, người mới vẫn hiểu trọn chương.

Chọn MỘT hướng hợp nhất với chương, các chương liền nhau chọn khác hướng:
- **Giả định và giới hạn**: mô hình đứng trên giả định nào, giả định gãy thì kết luận đổi ra sao, tính lại một ví dụ khi nó gãy.
- **Chứng minh hoặc dựng công thức**: đi từng bước từ nguyên lý đầu, nói rõ bước nào là chỗ khó.
- **Bằng chứng thực nghiệm**: nghiên cứu gốc làm gì, mẫu nào, cỡ tác động bao nhiêu, đã được lặp lại chưa, áp dụng cho Việt Nam được tới đâu.
- **Tranh luận**: hai phía mạnh nhất cãi nhau điều gì, bằng chứng nghiêng về đâu, còn gì chưa ngã ngũ.
- **Bước tiếp theo**: phiên bản nâng cao mà người làm nghề thật dùng, có một ví dụ số chạy trọn.
- **Đánh đổi khi làm thật**: quyết định khó mà sách giáo khoa né, với cách cân, ngưỡng, và lúc nào nên làm ngược lời khuyên chuẩn.

Tiêu chuẩn: một giảng viên đọc phải thấy có điều đáng dạy, không phải nhắc lại thân bài bằng chữ khó hơn. Có ít nhất một trong các thứ: phép tính mới, kết quả nghiên cứu cụ thể, phản ví dụ, phép suy luận nhiều bước. Khối liền mạch, văn xuôi là chính; được dùng công thức, bảng nhỏ. Không lồng khối khác, không `[^1]` bên trong: ghi nguồn bằng chữ ngay trong câu (tác giả, năm, tên công trình).

## 2. Làm dày thân bài đúng chỗ mỏng
Đọc lại chương, tìm tối đa hai chỗ lướt quá nhanh: khẳng định không có lý do, khuyên mà không nói khi nào sai, ví dụ quá sạch. Sửa tại chỗ, cộng lại không quá 150 từ. Chương nào đã ổn thì thôi.

## 3. Đọc tiếp
Cuối chương, sau khối cuối cùng và trước các dòng `[^n]:`, thêm `:::read` với 2 đến 3 tài liệu thật (sách, bài báo, văn bản luật), mỗi dòng: tác giả, tên, năm, rồi một câu nói nó giúp gì và nên đọc phần nào nếu biết chắc. Không dùng tài liệu mà bạn không chắc tồn tại.

## 4. Sự thật
Mọi nghiên cứu, con số, trích dẫn mới phải tra WebSearch/WebFetch trước khi viết: đúng tác giả, năm, tạp chí, cỡ tác động, chiều kết luận. Không tra được thì bỏ hoặc chọn hướng khác. Đừng trộn kết quả của hai nghiên cứu. Nghiên cứu từng thất bại khi lặp lại thì phải nói. Phép tính mới thêm `assert`/`near` vào `:::check` (chương chưa có thì tạo). Luật và số liệu theo thời gian: ghi mốc.

Người trong truyện không giảng bài trong khối deep; dùng số Gió Lành để tính thì được, phải khớp hồ sơ.

## 5. Trước khi báo xong
`python3 build.py --check pXX`: 0 lỗi, không dòng `văn:`. Ghi file từng chương ngay khi xong. Chỉ sửa chương được giao, không sửa công cụ, không commit.

Báo cáo gộp cho cả hai lượt, dưới 400 từ: việc phá khuôn như PHA-KHUON.md yêu cầu; danh sách tiêu đề khối deep mỗi chương; điều gì không kiểm chứng được nên bỏ; lỗi kiến thức trong thân bài đã sửa nhân dịp này.
