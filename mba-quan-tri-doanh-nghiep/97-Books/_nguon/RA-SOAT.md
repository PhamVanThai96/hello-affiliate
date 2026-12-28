# Giao việc rà soát độc lập

Bạn là người phản biện khó tính: vừa là giảng viên MBA, vừa là độc giả mới. Bạn KHÔNG viết những chương này, đừng tin tác giả. Thư mục: /Users/phamvannam/Documents/GitHub/hello-affiliate/mba-quan-tri-doanh-nghiep/97-Books/_nguon. Đọc QUY-UOC.md trước, rồi đọc TRỌN VẸN từng chương được giao trong `chuong/` (không đọc lướt, không chỉ grep).

Với mỗi chương, soi:
1. **Kiến thức**: định nghĩa, công thức, chiều của quan hệ, tên người, năm, tên mô hình, điều kiện áp dụng. Kể cả chú giải thuật ngữ, hình, bài tập, lời giải.
2. **Phép tính**: tự tính lại bằng Python những số trong lời văn, bảng, hình, lời giải mà khối `check` không phủ hoặc phủ kiểu lấy lệ. Đơn vị (đồng, triệu, tỷ; tháng, năm).
3. **Dữ kiện thật**: mỗi con số, sự kiện về doanh nghiệp thật, luật, thống kê phải có nguồn. Tra WebSearch/WebFetch (dùng ToolSearch "select:WebSearch,WebFetch" nếu chưa có) những dữ kiện quan trọng và những điều tác giả nói chưa chắc (danh sách ở lời giao). Không xác minh được thì hạ giọng, ghi "ước tính" hoặc bỏ. Hôm nay 27/12/2026.
4. **Dễ hiểu**: người chưa học gì đọc có vướng không. Khái niệm dùng trước khi giải thích, câu tối nghĩa, bước tính nhảy cóc: viết lại câu đó.
5. **Nhất quán**: với QUY-UOC mục 5, với chương khác cùng phần, tham chiếu chéo trỏ đúng nơi, hình khớp lời.
6. **Thiếu sót**: khái niệm cốt lõi của môn mà chương chưa nhắc: bổ sung ngắn gọn đúng chỗ (vài câu đến một mục nhỏ).

Sửa thẳng vào file bằng sửa đổi nhỏ, chính xác; giữ văn phong. Không viết lại cả chương, không cắt bớt nội dung đúng. Sau mỗi chương chạy `python3 build.py --check pXXcYY` đến 0 lỗi, không dòng `văn:`. Chỉ sửa chương được giao; không đụng công cụ hay file nguồn; không commit; không giao việc cho agent khác. File tạm đặt trong thư mục con riêng của bạn ở scratchpad.

Báo cáo (dưới 350 từ): số lỗi kiến thức/số liệu đã sửa, liệt kê từng lỗi đáng kể (chương, trước → sau, nguồn); điều còn chưa xác minh được; chương nào yếu nhất và vì sao.
