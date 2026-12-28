# Bổ sung lý thuyết và tổng kết (12/2026)

Người đọc góp ý: sách dễ đọc, nhưng khái niệm hàn lâm bị nhắc tên rồi nhảy thẳng vào ví dụ. "PESTEL, Five Forces là gì?" phải được giảng kỹ TRƯỚC khi đưa ví dụ. Và cuối MỖI chương phải có phần tổng kết và đúc rút. Chương mẫu: `chuong/p02c01.md` (đọc trọn trước khi viết).

## 1. Khối `:::theory Tên khái niệm là gì`
Đặt ngay chỗ khái niệm xuất hiện lần đầu trong thân bài, TRƯỚC mọi bảng ví dụ, hình, `example`, `case` minh hoạ nó. Cảnh hay tài liệu mở chương được giữ làm lời dẫn, nhưng ngay sau đó phải tới lý thuyết. Mỗi chương 1 tới 3 khối, cho những khái niệm hoặc mô hình LÕI của chương (cái mà sách giáo khoa dành riêng một mục). Khái niệm phụ giữ chú giải `{{từ|nghĩa}}`.

Mỗi khối 180 tới 450 từ, trả lời đủ, theo thứ tự hợp lý với khái niệm ấy, đừng máy móc lặp cùng bộ nhãn ở mọi chương:
- Là gì: định nghĩa chính xác, đầy đủ, nói bằng lời trước, ký hiệu sau.
- Từ đâu ra: ai, năm nào, để giải bài toán gì. Chỉ viết khi chắc; không chắc thì tra, không tra được thì bỏ.
- Gồm những gì: giảng TỪNG thành phần, mỗi thành phần có nghĩa riêng (đừng chỉ liệt kê tên). Các thành phần hay bị lẫn thì phân biệt rõ.
- Vì sao nó đúng, cơ chế: cái gì dẫn tới cái gì. Giả định nào đứng sau.
- Dùng khi nào, dùng ra sao. Giới hạn, chỗ mô hình im lặng.
- Quan hệ với khái niệm gần nó, dẫn [[pXXcYY]] khi có.

Trong khối này KHÔNG kể chuyện công ty, KHÔNG tính số. Giọng giảng bài: rõ, chính xác, câu trọn ý, dễ hiểu với người chưa học. Bảng và gạch đầu dòng được phép khi thành phần song song nhau. Đọc file nguồn của chương trong kho (đường dẫn ở toc.py, tính từ `../../`) để không sót thành phần, nhưng kho có thể sai: kiểm lại.

Sau khi thêm, dọn phần cũ: định nghĩa đã giảng trong khối thì bỏ chỗ lặp trong thân bài; đoạn cũ chỉ còn việc áp dụng vào ví dụ. Chú giải `{{}}` của khái niệm dời vào khối theory. Đảo thứ tự nếu ví dụ đang đứng trước lý thuyết (guess, bảng mở, hình nêu ví dụ của khái niệm chưa giảng). Câu nối trước và sau khối phải liền mạch.

## 2. Cuối chương: `:::summary` rồi `:::learn`
Thứ tự cuối chương: ... try, answer, (check), (after/card/task/ask nếu có), **summary, learn**, read, chú thích. Mỗi chương đúng một summary và đúng một learn. Kể cả p00 và p16.

- `:::summary` (nhãn "Tổng kết chương"): 4 tới 6 gạch đầu dòng, tóm KIẾN THỨC của chương: khái niệm nào, nghĩa gì, công thức hay điều kiện chính, giới hạn. Đọc riêng khối này phải nhớ lại được bài. In đậm tên khái niệm đầu dòng. Khối summary cũ thì viết lại cho đủ, đừng để hai khối.
- `:::learn` (nhãn "Đúc rút"): 3 tới 5 gạch đầu dòng, BÀI HỌC rút ra để dùng khi quyết định, mỗi dòng mở bằng một câu ngắn in đậm nói thẳng bài học, theo sau là một hai câu nối nó với chuyện thật hoặc con số đã kể trong chương. Không nhắc lại định nghĩa. Không khẩu hiệu chung chung kiểu "hãy luôn lắng nghe khách hàng".
- Khối after/card/task/ask cũ: giữ nếu nói điều khác (kể tiếp chuyện, việc làm trong tuần, bảng kiểm). Trùng với summary hay learn thì cắt chỗ trùng, hoặc bỏ hẳn khối ấy.

## 3. Luật chung
- Không đổi số liệu, nguồn, hình, khối check đang có. Thấy sai kiến thức thì sửa và báo.
- Tên lịch sử, năm, định nghĩa trong khối theory phải đúng. Khái niệm có nhiều phiên bản thì nói đang dùng bản nào.
- Sách đã dài: mỗi chương chỉ nên dài thêm 300 tới 900 từ sau khi đã dọn chỗ lặp.
- Văn: QUY-UOC.md mục 3 (không gạch dài, không "không chỉ... mà còn", không "đóng vai trò quan trọng", không "Tóm lại"). Không dựng nhân vật hư cấu.
- `python3 build.py --check pXX` phải 0 lỗi và KHÔNG còn dòng `văn:`. KHÔNG chạy `--ghep`. Không sửa công cụ, không commit, không giao lại cho agent khác. Chỉ sửa chương được giao, ghi file ngay khi xong từng chương.
- Báo cáo cuối dưới 250 từ: các khái niệm đã giảng theo từng chương (tên thôi), lỗi kiến thức cũ đã sửa, chỗ nào chưa chắc, chương nào yếu nhất.
