# Thuật ngữ: nguyên bản trước, tiếng Việt trong ngoặc

Yêu cầu của chủ sách: "một số thuật ngữ đang bị việt hóa ví dụ như Năm lực lượng, để tiện tra cứu tôi muốn để nguyên bản thuật ngữ". Mẫu: `Porter's Five Forces (Năm lực lượng)`.

Máy đã đổi mọi chỗ chú giải `{{...}}` sang dạng `{{English (tiếng Việt)|...}}`. Phần còn lại sửa tay:

1. **Tiêu đề chương, tiêu đề khối `:::theory`, `:::formula`, tiêu đề mục `##`** nêu tên một thuật ngữ: đổi sang `English (tiếng Việt)`. Tiêu đề kể chuyện thì giữ.
2. **Tên mô hình, khung, phương pháp, chỉ số, tên định luật** (Five Forces, Value chain, Balanced Scorecard, Customer lifetime value/CLV, Break-even point, WACC, Hierarchy of needs, BATNA...): dùng tên gốc trong toàn chương, kể cả tổng kết, đúc rút, hình, bảng, câu hỏi, đáp án. Lần đầu trong chương kèm tiếng Việt trong ngoặc, các lần sau dùng tên gốc hoặc viết tắt quen dùng. Thành phần của mô hình (bốn viễn cảnh, sáu nhóm PESTEL, bốn ô BCG) cũng ghi `English (tiếng Việt)` ở lần đầu.
3. **Khái niệm đời thường** (cung, cầu, doanh thu, lãi suất, hàng tồn kho, giá thành, khách hàng, nhà cung cấp): lần đầu và trong tổng kết ghi `English (tiếng Việt)`; các câu văn sau đó giữ tiếng Việt cho dễ đọc. Đừng biến câu văn thành nửa Anh nửa Việt.
4. **Thuật ngữ của luật Việt Nam** (vị trí thống lĩnh, tập trung kinh tế, thử việc...): bản gốc là tiếng Việt, để `tiếng Việt (English)`.
5. Từ khoá in đậm đầu dòng ở khối `summary`: `**English (tiếng Việt)**`, trừ nhóm 4.
6. Thuật ngữ trong câu văn viết thường, tên riêng viết hoa. Không để hai cặp ngoặc liền nhau hay lặp nghĩa hai lần (`X (Y) (diversification)`): gộp lại.
7. Hình: tên mô hình và nhãn trục chuyên môn dùng tên gốc nếu còn vừa chỗ. Không để chữ tràn khung.
8. Tên gốc phải là tên giới chuyên môn thật sự dùng. Không tự dịch ngược. Khái niệm gốc Nhật giữ tên Nhật (gemba, nemawashi).
9. Không đụng số liệu, chú thích nguồn, link `[[pXXcYY]]`, câu trong ngoặc kép trích lời người khác.
10. Xong: `python3 build.py --check pXX` phải 0 lỗi, không có dòng `văn:`. Không chạy `--ghep`. Không commit.
