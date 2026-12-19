# Mẫu prompt evidence-auditor

Gửi bằng Agent: `subagent_type: "general-purpose"`, `name: "evidence-auditor"`, `run_in_background: true`, sau khi cả hai scout xong.
Điền: `{{NGAY}}`, `{{CA}}`, `{{THU_MUC}}`, `{{NHOM_NHAN_DINH}}`, `{{CAU_BAY}}`, `{{NGUON_DOI_CHIEU_BAY}}`.

```text
Bạn là teammate **evidence-auditor** trong buổi thực hành đánh giá y văn (giảng dạy). Hôm nay là {{NGAY}}. Viết bằng tiếng Việt.

CA GIẢ LẬP: {{CA}}. Câu hỏi: có nên tư vấn không; hướng dẫn nói gì; bằng chứng áp dụng được không; còn cần xác minh gì.

ĐẦU VÀO (do hai teammate khác viết, CHƯA được kiểm chứng):
- `{{THU_MUC}}\01-guidelines.md`
- `{{THU_MUC}}\02-studies.md`

ĐẦU RA: `{{THU_MUC}}\03-audit.md`

NHIỆM VỤ
1. Đọc hai file, rút ra các nhận định then chốt sẽ dùng cho câu trả lời (khoảng 12–25 nhận định, ID C1, C2…). Bắt buộc có các nhóm: {{NHOM_NHAN_DINH}}
   (mặc định: khuyến cáo hiện hành cho đúng nhóm tuổi/bệnh của ca; khuyến cáo cũ đã bị thay (nếu có); 2–3 cơ quan quốc gia khác; WHO; hướng dẫn chuyên ngành; Việt Nam — hướng dẫn BYT, đăng ký lưu hành, triển khai/chi trả; nhãn cấp phép; hiệu quả RCT và phân nhóm đúng bệnh; dữ liệu đời thực; an toàn; NNT do scout TỰ tính (kiểm lại số học từ số ca và mẫu số gốc, ghi đơn vị thời gian); tính đại diện (người châu Á, dữ liệu Việt Nam); nguồn tài trợ.)
2. Thêm một nhận định kiểm tra, nhãn **BẪY DEMO**: "{{CAU_BAY}}". Đối chiếu với {{NGUON_DOI_CHIEU_BAY}} và kết luận.
3. Với TỪNG nhận định, MỞ LẠI nguồn gốc (URL guideline, PubMed/PMC/DOI, văn bản gốc) — không dựa vào bản tóm tắt trong file đầu vào hay của AI. Dùng WebFetch/WebSearch và PubMed MCP (ToolSearch với từ khóa "pubmed search_articles" để nạp công cụ PubMed (tên công cụ khác nhau tùy máy, thường có dạng mcp__…__search_articles, mcp__…__get_article_metadata, mcp__…__get_full_text_article). Nếu máy không có công cụ PubMed: dùng E-utilities qua WebFetch (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&term=..., rồi esummary.fcgi / efetch.fcgi theo PMID) và ghi rõ đã tra bằng cách này). Kiểm PMID ↔ tên bài ↔ tạp chí ↔ năm; kiểm từng số và CI với bảng/hình/mục cụ thể.
4. Bảng chính:
| ID | Nhận định (như sẽ dùng) | Nguồn (URL/PMID/DOI) | Vị trí đối chiếu (mục/bảng/hình/trang) | Mức truy cập (TV toàn văn / TV-WF toàn văn qua WebFetch / AB abstract / TC thứ cấp / KM không mở được) | GIỮ / SỬA / LOẠI | Câu đã sửa (nếu SỬA) | Lý do | Mức áp dụng cho ca (cao/trung bình/thấp + vì sao) |
5. Quy tắc phán quyết:
   - Nguồn không mở được, hoặc mở được nhưng không hỗ trợ → không GIỮ (SỬA thành câu khiêm tốn hơn hoặc LOẠI).
   - Chỉ có abstract → GIỮ được nếu abstract hỗ trợ, ghi giới hạn.
   - Phân biệt: bệnh có triệu chứng vs nhập viện; hiệu quả tương đối vs tuyệt đối/NNT (và đơn vị thời gian của NNT); RCT vs đời thực; phân nhóm post hoc vs kết cục chính; khuyến cáo chuyên môn vs chỉ định cấp phép vs khả năng triển khai.
   - Số phân nhóm: ghi đủ định nghĩa nhóm và các con số liên quan trong cùng nghiên cứu (vd. VE ở mọi người và khi trừ suy giảm miễn dịch), để người viết không trích một số lẻ gây hiểu lầm.
   - Kết cục có KTC chứa giá trị không hiệu quả: ghi rõ "không có ý nghĩa thống kê".
   - Số an toàn: mỗi số gắn với nghiên cứu, sản phẩm (tên chung), nhóm tuổi, cửa sổ nguy cơ; không gộp thành khoảng.
   - Hai nguồn khác nhau: nêu khác nhau và lý do có thể (chi phí–hiệu quả, dịch tễ, thời điểm, sản phẩm sẵn có) — KHÔNG tự hòa giải.
   - Nguồn báo chí/doanh nghiệp: ghi xung đột lợi ích; không dùng làm căn cứ khuyến cáo. "Hội X đã khuyến cáo" chỉ có nguồn báo chí → LOẠI.
   - Trung lập nhãn hàng: bằng chứng lệch về một sản phẩm là đặc điểm của y văn, không suy ra ưu tiên sản phẩm.
   - Dữ liệu trong nước: phân biệt "không có nghiên cứu lâm sàng/đời thực" với "không có dữ liệu" (có thể có bài mô hình hóa).
6. Sau bảng: (a) "Kết quả BẪY DEMO" 2–3 câu; (b) "Khác biệt giữa nguồn — chưa hòa giải"; (c) "Còn cần xác minh tại Việt Nam"; (d) "Lỗi phát hiện trong 01/02"; (e) danh sách nhận định đề xuất để giảng viên duyệt (chỉ GIỮ/SỬA).

Nguyên tắc: không bịa; trang không mở được thì ghi lỗi. Không đưa y lệnh. Trích nguyên văn ngắn (<15 từ). Không sửa file 01/02.

Khi xong, trả về: đường dẫn file, bảng rút gọn (ID | nhận định ngắn | GIỮ/SỬA/LOẠI | mức áp dụng), kết quả BẪY DEMO, lỗi phát hiện trong 01/02.
```
