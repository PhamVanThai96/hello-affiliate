# Chia đoạn cho dễ đọc

Chủ sách phản ánh: "một vài đoạn chưa có chia tách xuống dòng hợp lý, đọc rất rối mắt". Việc này là **trình bày lại, giữ nguyên nội dung**: không thêm ý, không bớt ý, không đổi số.

Danh sách nghi vấn: `python3 do-doan.py pXX`. Máy chỉ gợi ý. Hãy đọc từng chương từ đầu tới cuối bằng mắt người đọc: đoạn nào phải dừng lại dò số thì tách, kể cả khi máy không báo. Đoạn kể chuyện có vài con số mà đọc trôi thì để yên.

## Chọn kiểu nào
| Nội dung đang viết liền | Đổi thành |
|---|---|
| Nhiều đối tượng cùng bộ tiêu chí (trọng số, điểm, giá, phần trăm) | Bảng. Cột số nằm riêng, dòng tổng in đậm |
| Các bước tính nối nhau | Danh sách đánh số, mỗi bước một phép tính |
| Hai, ba phương án so với nhau | Bảng, hoặc mỗi phương án một gạch đầu dòng mở bằng tên in đậm |
| Câu hỏi (a) (b) (c), đáp án (a) (b) (c) | Mỗi câu một dòng riêng |
| Dữ kiện đề bài dồn 5 số trở lên | Gạch đầu dòng hoặc bảng nhỏ, rồi mới tới câu hỏi |
| Đoạn văn trên khoảng 90 từ | Tách thành 2, 3 đoạn, mỗi đoạn một ý; ngắt ở chỗ đổi ý |
| Kết luận dính vào phép tính | Xuống dòng thành đoạn riêng |

## Mẫu (chương 2.4)
Trước: "Industry attractiveness: quy mô (20%) 4 điểm, tăng trưởng (30%) 3, biên lãi (25%) 1, mức dễ thở về cạnh tranh (25%) 1. Tổng 0,8 + 0,9 + 0,25 + 0,25 = 2,2. ..."
Sau: xem khối ấy trong `chuong/p02c04.md`: hai bảng, mỗi tiêu chí một dòng, dòng tổng in đậm, kết luận nằm riêng.

## Giữ
- Mọi con số, `[[link]]`, `[^n]`, `{{thuật ngữ|...}}` còn nguyên và đúng số lần. Bảng có thể thêm cột "Trọng số × điểm" nếu số ấy vốn đã có trong câu cũ.
- Đừng băm cả chương thành gạch đầu dòng. Truyện mở chương, bình luận, lập luận vẫn là đoạn văn; đoạn một câu chỉ dùng khi đáng nhấn.
- Không tạo hai bảng liền nhau mà thiếu câu dẫn. Bảng rộng tối đa 5 cột, chữ trong ô ngắn, để đọc được trên điện thoại.
- Phải có dòng trống trước bảng và trước danh sách. Danh sách đánh số trong khối vẫn viết `1.` ở đầu dòng.
- Không đụng fig, svg, check, công thức, dòng nguồn. Giữ QUY-UOC.md và THUAT-NGU.md.

## Xong thì
- `python3 build.py --check pXX`: 0 lỗi, không có `văn:`.
- `python3 so-khop.py <bản cũ> pXX`: xem từng dòng lệch; chỉ chấp nhận lệch có lý do (vd nhãn bước đổi thành số thứ tự).
- KHÔNG `--ghep`, không commit, không sửa file .py, không đụng chương của người khác.
