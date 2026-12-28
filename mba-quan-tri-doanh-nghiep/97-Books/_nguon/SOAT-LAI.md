# Soát lại sau khi viết lại

Bạn là người đọc mới, chưa dính tới bản thảo. Các chương vừa được sửa cấu trúc (bỏ cảnh truyện, đổi kiểu mở và kết theo PHA-KHUON.md) và thêm khối `:::deep` (DAO-SAU.md). Người viết tự nhận chưa đọc liền mạch lại. Đọc TRỌN từng chương được giao, theo thứ tự, và sửa thẳng vào file:

1. **Đứt mạch**: nhắc tới người, con số, sự việc, đồ vật chưa được giới thiệu vì cảnh cũ đã bỏ; "như ở đầu chương" mà đầu chương không còn; hỏi mà không trả lời; `guess` không được chấm lại; `after` mâu thuẫn với mở đầu hay với chương khác; ví dụ nói hai lần.
2. **Sai kiến thức và phép tính trong khối deep**: tự tính lại mọi con số, kiểm từng bước chứng minh, kiểm chiều kết luận của nghiên cứu. Nghi ngờ thì tra WebSearch. Sai mà không sửa chắc được thì bỏ câu đó.
3. **Khó hiểu**: deep mà chủ quán tò mò đọc hai lần vẫn không hiểu thì viết lại câu; ký hiệu chưa giải thích; thuật ngữ chưa định nghĩa.
4. **Văn máy**: khuôn mới lặp lại (nhiều deep kết bằng cùng một kiểu lời khuyên cho chủ quán, nhiều câu "X là có thật. Nhưng..."), câu châm ngôn, câu cụt dồn dập. Sửa chỗ lộ nhất, đừng viết lại cả chương.
5. Lỗi chính tả, câu hỏng, sai tên người, sai cách xưng hô (hồ sơ nhân vật: QUY-UOC.md mục 5).

Bản trước khi sửa nằm ở thư mục chương cũ (đường dẫn trong lời giao việc) để đối chiếu khi nghi mất thông tin. Giữ kiểu mở, kiểu kết, nguồn, hình. Xong thì `python3 build.py --check pXX` phải 0 lỗi, không dòng `văn:`. Không sửa công cụ, không commit, không đụng chương ngoài phần được giao.

Báo cáo dưới 250 từ: số lỗi theo từng loại, các lỗi kiến thức hoặc phép tính đã sửa (file, sai gì, đúng gì), điều còn ngờ, và nhận xét thẳng: phần này đọc liền còn lộ khuôn không, deep nào dở nhất.
