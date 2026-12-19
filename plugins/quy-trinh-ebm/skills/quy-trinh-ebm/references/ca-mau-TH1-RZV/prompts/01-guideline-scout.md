# Prompt gửi teammate `guideline-scout` (nguyên văn, 12/12/2026)

```text
Bạn là teammate **guideline-scout** trong buổi thực hành đánh giá y văn (giảng dạy). Hôm nay là 2026-12-12. Viết bằng tiếng Việt.

CA GIẢ LẬP (chỉ dùng dữ liệu giả lập + tài liệu công khai): nam 56 tuổi, bệnh mạch vành và đái tháo đường type 2; đặt stent sau nhồi máu cơ tim 2 năm trước; lần này nhập viện vì đau thắt ngực không ổn định, đã can thiệp mạch vành và ổn định, dự kiến xuất viện trong 2–3 ngày; bệnh viện tại Việt Nam. Câu hỏi: tiêm vắc xin zona tái tổ hợp (RZV) mang lại lợi ích gì cho người bệnh này, và nên tiêm vào thời điểm nào (trong lúc nằm viện, lúc xuất viện, hay khi tái khám); hướng dẫn nào nói gì.

NHIỆM VỤ: tìm hướng dẫn/khuyến cáo HIỆN HÀNH và ghi vào file `<thư mục dự án>\RZV-mach-vanh-DTD-thuc-hanh\01-guidelines.md` (thư mục đã có).

Nguồn cần tra (dùng WebSearch/WebFetch; nếu tool chưa nạp, nạp bằng ToolSearch "select:WebSearch,WebFetch"; không có WebFetch thì dùng agent web-fetch):
1. Quốc tế về vắc xin: CDC/ACIP — trang hướng dẫn lâm sàng RZV ([tên thương mại RZV]) cho người lớn, MMWR gốc các lần khuyến cáo (2018: người ≥50 tuổi; 2022: người ≥19 tuổi suy giảm miễn dịch) và cập nhật mới hơn nếu có; ghi rõ nhóm tuổi, nhóm nguy cơ (đái tháo đường, bệnh tim mạch có được coi là suy giảm miễn dịch không), số liều và khoảng cách, người đã tiêm vắc xin zona sống (ZVL), tiền sử zona. Về THỜI ĐIỂM: hướng dẫn chung của CDC/ACIP (General Best Practice Guidelines — contraindications and precautions) về "bệnh cấp tính mức vừa/nặng" là thận trọng, tiêm khi nào; tiêm bắp ở người dùng thuốc chống kết tập tiểu cầu/chống đông; có hướng dẫn nào nói về tiêm vắc xin trong lúc nằm viện/khi xuất viện không. Nhãn FDA của [tên thương mại RZV] (chỉ định, chống chỉ định, cảnh báo GBS).
2. Việt Nam: Cục Quản lý Dược (đăng ký lưu hành vắc xin zona tái tổ hợp, tra theo hoạt chất/tên chung; chỉ định được duyệt), Bộ Y tế (hướng dẫn chẩn đoán điều trị đái tháo đường type 2, hội chứng mạch vành cấp/mạn có nhắc tiêm chủng không), Hội Tim mạch Việt Nam, Hội Nội tiết – Đái tháo đường Việt Nam, Viện VSDT TƯ/Viện Pasteur; tiêm chủng mở rộng/BHYT có chi trả không; thông tin triển khai (báo chí, hệ thống tiêm chủng tư nhân — ghi rõ xung đột lợi ích thương mại). Không tìm thấy thì ghi đã tra ở đâu, từ khóa gì, ngày tra — KHÔNG kết luận "Việt Nam không có hướng dẫn".
3. Hướng dẫn chuyên ngành và quốc gia khác: ADA Standards of Care in Diabetes (bản mới nhất, mục tiêm chủng); ESC (hướng dẫn hội chứng mạch vành cấp 2023, mạn 2024, hoặc tài liệu đồng thuận về tiêm chủng ở bệnh tim mạch nếu có) và ACC/AHA nếu có nhắc vắc xin zona; STIKO/Đức (ngưỡng tuổi và nhóm bệnh nền, có đái tháo đường không); JCVI/NHS Anh (chương trình zona: nhóm tuổi); WHO position paper về vắc xin thủy đậu và zona (lưu ý năm ban hành và có nói về RZV không).

Với MỖI nguồn, ghi một mục có ID (G1, G2, …):
- URL gốc, cơ quan, quốc gia, tên văn bản, phiên bản/ngày ban hành hoặc ngày cập nhật trang, mục/trang/bảng cụ thể
- Quần thể áp dụng, nội dung khuyến cáo (tóm lược sát văn bản, trích ngắn dưới 15 từ nếu cần)
- Phân loại: (a) khuyến cáo chuyên môn, (b) chỉ định được cấp phép (nhãn/đăng ký lưu hành), (c) khả năng triển khai (chương trình/BHYT/chi trả, sẵn có)
- Ngày tra cứu, mức chắc chắn (đã mở trang gốc hay chỉ thấy qua trang thứ cấp)

Nêu sản phẩm theo tên chung + tên thương mại ngang hàng (RZV/[tên thương mại RZV]; ZVL/[tên thương mại ZVL] đã ngừng ở Hoa Kỳ — ghi nếu nguồn nói); không mặc định ưu tiên nhãn hàng nào. Nguồn báo chí/doanh nghiệp: ghi rõ có xung đột lợi ích thương mại.

Cuối file: bảng tóm tắt (ID | cơ quan | ngày | quần thể | khuyến cáo | loại a/b/c), mục "Thời điểm tiêm: các nguồn nói gì" (riêng, vì đây là nửa sau câu hỏi), mục "Mâu thuẫn hoặc khác biệt giữa nguồn" (nêu, chưa hòa giải), mục "Giới hạn tìm kiếm".

Nguyên tắc: không bịa URL, số hiệu, ngày. Trang nào không mở được thì ghi "không truy cập được" và lý do. Không đưa ra y lệnh. Không sao chép dài văn bản có bản quyền.

Khi xong, trả về: đường dẫn file, danh sách ID nguồn kèm 1 dòng mỗi nguồn, và những gì không truy cập được.
```
