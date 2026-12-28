# Tra nguồn cho phần lý thuyết

Việc: mọi câu trong khối `:::theory` của các chương được giao có nêu người khởi xướng, năm ra đời, nơi ra đời, tên sách hay bài báo, hoặc số liệu lịch sử phải được đối chiếu với nguồn thật trên mạng, rồi gắn chú thích.

Danh sách gợi ý ở scratchpad `tra-pXX.txt` (máy lọc, có thể sót câu chỉ có họ như "Little" hay "Kotter"). Hãy tự đọc lại mọi khối theory của chương.

## Cách tra
1. Ưu tiên nguồn gốc: bài báo hay sách gốc (trang tạp chí, DOI, JSTOR, nhà xuất bản, thư viện), trang Nobel, trang của trường hoặc tổ chức. Sau đó mới tới Britannica, sách giáo khoa. Wikipedia chỉ dùng để tìm đường tới nguồn gốc, không dùng làm chú thích nếu còn nguồn khác.
2. Kết quả tìm kiếm phải nêu đúng dữ kiện (tên, năm, tên bài). Không chép đường dẫn từ trí nhớ: chỉ ghi URL đã thấy trong kết quả tìm kiếm hoặc đã mở được.
3. Sai thì sửa câu ngắn gọn. Có tranh cãi về người đầu tiên thì viết đúng mức ("thường được gắn với...").
4. Không tìm được nguồn: nói nhẹ đi hoặc bỏ chi tiết ấy, và ghi vào bảng. Không giữ một năm mà không ai xác nhận.
5. Trang chặn công cụ thì bỏ qua, dùng nguồn khác. Không thử vòng qua.

## Cách gắn
- `[^n]` đặt ngay sau dấu chấm câu; n là số lớn nhất đang có trong chương cộng 1. Dòng nguồn `[^n]: ...` thêm vào cuối danh sách chú thích của chương. Trang tự đánh số lại khi ghép.
- Đã có chú thích đúng nguồn thì dùng lại số ấy. Nhiều câu chung một nguồn thì một chú thích cho câu cuối là đủ. Gộp vài nguồn gần nhau vào một chú thích cũng được.
- Mẫu: `[^9]: Michael Porter, "How Competitive Forces Shape Strategy", Harvard Business Review, 3/1979. https://... .` (có dấu cách trước dấu chấm sau URL).
- Chỉ sửa câu cần sửa. Không viết lại khối, không đụng phần khác, không động vào `build.py` hay chương của người khác.
- Văn: theo QUY-UOC.md. Không gạch dài, không "không chỉ... mà còn", không "Tóm lại".
- Nếu phần tổng kết, đúc rút, khối check hay glossary cùng chương lặp lại dữ kiện vừa sửa thì sửa luôn cho khớp.

## Xong thì
- `python3 build.py --check pXX` phải 0 lỗi và không có dòng `văn:`. KHÔNG chạy `--ghep`.
- Ghi `SOAT-NGUON-LT-<nhóm>.md`: bảng | Chương | Câu cũ | Câu mới | Nguồn | chỉ gồm chỗ SỬA hoặc NÓI NHẸ, rồi một dòng đếm: số câu đã tra, số giữ nguyên, số sửa, số nói nhẹ, số không tìm được nguồn.
- Báo cáo cuối dưới 200 từ: các con số ấy và những chỗ sửa đáng kể nhất, cùng chỗ còn chưa chắc.
- Không đưa tên người dùng, email hay tên dự án vào câu tìm kiếm. Không commit.
