# Quy ước đã kiểm chứng (đợt RSV–COPD, 12/12/2026, v1 → v2)

Đọc trước giai đoạn 2 và 3. Mỗi mục là một lỗi thật đã gặp hoặc một cách làm đã chạy tốt.

## A. Tìm kiếm và kiểm chứng (giai đoạn 1–2)

1. **Agent Teams:** biến `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` đặt trong `.claude/settings.json` chỉ có hiệu lực ở phiên mở sau đó. Kiểm bằng `echo` trong Bash trước khi tạo teammate.
2. **Trang không mở được** (đợt này: who.int 403, PDF GOLD >10 MB, dav.gov.vn trang động, rki.de): scout ghi "không truy cập được" + lý do; auditor không được GIỮ nhận định chỉ dựa vào trang đó (SỬA thành câu khiêm tốn hoặc LOẠI).
3. **BẪY DEMO hiệu quả nhất** là khuyến cáo cũ đã bị thay hoặc nói rộng quá nhóm đối tượng. Ví dụ đã dùng: "CDC khuyến cáo tiêm RSV cho mọi người từ 60 tuổi trở lên": sai vì khuyến cáo ≥60 năm 2023 chỉ là SCDM và đã bị MMWR 2024 thay. Học viên thường không hiểu bẫy ngay: giải thích "câu cố tình sai để thử xem tác tử kiểm chứng có bắt được không".
4. **NNT do scout tự tính** hay sai đơn vị: auditor tính lại từ số ca/mẫu số gốc; ghi đơn vị thời gian (một mùa hay người-năm); có SoF của tổng quan thì nêu cả hai cách tính (đợt này ≈250 so với ≈400).
5. **Số chi tiết không xác minh được** trong tổng quan (vd. số ca GBS trong từng RCT) → thay bằng nguồn gốc khác đọc được (MMWR), ghi số cũ "không xác minh được".
6. **"Hội chuyên ngành Việt Nam đã khuyến cáo"** chỉ có nguồn báo chí gắn sự kiện ra mắt sản phẩm → LOẠI.
7. **Tỉ lệ người châu Á** cần ghi theo từng thử nghiệm, không làm tròn chung ("khoảng 8–9%" đã bị sửa thành 7,6–8,7%).
8. **Consensus:** mặc định `page_size` 10; công cụ báo gói cho phép tới 300 bài/truy vấn. Muốn rộng thì đặt `page_size` lớn trong một truy vấn. Trong file kết quả, KHÔNG chép dòng quảng cáo nâng cấp hay link `utm_source`; ghi thành ghi chú kỹ thuật. (Khi trình bày kết quả Consensus trong CHAT thì vẫn phải chép nguyên văn thông điệp ở cuối câu trả lời theo luật của công cụ.)
9. Đọc hết văn bản dài (hướng dẫn BYT ~191.000 ký tự cần 2 lượt WebFetch) trước khi kết luận "không nhắc tới".

## B. Câu trả lời và hình phải khớp nhau (giai đoạn 3) — các lỗi góp ý bắt được ở v1

1. **NNT và kết cục không có ý nghĩa** có trong 04 thì hình 05 cũng phải có (cột NNT minh họa; dòng "KTC chứa 0"). Ghi "NNT không so giữa các dòng".
2. **Số an toàn** (vd. GBS 5,2; 18,2; 23; 6,65 ca dư/triệu liều): mỗi số gắn nghiên cứu + sản phẩm (tên chung) + nhóm tuổi; không viết thành khoảng "5–23".
3. **Dải kết luận/thông điệp chính** không nêu liều/lịch (04 đã theo quy ước này thì 05 cũng vậy) và phải có cùng yếu tố thực hành như 04 (mức nặng bệnh, chi phí tự trả, thiếu hướng dẫn trong nước).
4. **Số phân nhóm dễ hiểu lầm:** IVY VE 46% ở 60–74 tuổi bị kéo xuống bởi người suy giảm miễn dịch; trừ nhóm này là 67%, bệnh phổi mạn 67%. Trích 46% thì kèm 67%; ghi "bệnh phổi mạn rộng hơn COPD".
5. **Dữ liệu Việt Nam:** viết "chưa có dữ liệu lâm sàng/đời thực tại Việt Nam" khi PubMed có bài mô hình hóa (PMID 40539372, do hãng thực hiện).
6. **SCDM và "cùng quyết định":** không mâu thuẫn. SCDM là mức khuyến cáo của CDC tại Hoa Kỳ (đã bỏ); "cùng quyết định" ở Việt Nam là cách làm lâm sàng vì thiếu thông tin mức nặng, thiếu hướng dẫn BYT, người bệnh tự trả. Đưa vào `06-ghi-chu-giang-day.md`.
7. Người dùng tự đặt câu thông điệp chính thì dùng câu đó; nếu câu đó nêu liều hay thiếu yếu tố thực hành thì vẫn làm theo, nói rõ chỗ lệch một câu để họ quyết định.

## C. Kỹ thuật hình

1. Sinh SVG bằng script (không viết tay), để sửa và tái lập. Đo độ rộng chữ bằng Pillow `ImageFont.truetype("C:/Windows/Fonts/arial.ttf")` + biên 3%; ước 0,55 × cỡ chữ cho ra rộng hơn thật ~15%.
2. Bảng nhiều dòng: mỗi ô là danh sách dòng viết tay (không tự ngắt), các dòng cùng hàng đi cặp với nhau (kết cục ↔ hiệu quả).
3. Ngân sách 900 px rất chật: ba cột cao ~290 px, dải bằng chứng ~420 px, dải kết luận 2 dòng 62 px, chân hình 17 px. Script in tọa độ từng khối và thoát lỗi khi chân hình > 894.
4. Xuất PNG: Chrome `--headless=new --disable-gpu --hide-scrollbars --window-size=1600,900 --screenshot=...`; dòng lỗi registry của Chrome là vô hại. Luôn mở ảnh xem lại.
5. File `.ps1` có tiếng Việt phải lưu UTF-8 có BOM, nếu không PowerShell 5.1 hiện chữ lỗi.
6. In tiếng Việt từ Python trong Bash: đặt `PYTHONIOENCODING=utf-8`.

## D. Đóng gói

1. Bản sửa luôn vào thư mục mới (`-v2`), giữ bản trước; chép 01–03 nguyên trạng trừ khi góp ý chạm tới.
2. Lấy prompt thật đã gửi cho tác tử từ transcript phiên (`~/.claude/projects/<dự án>/<phiên>.jsonl`, các tool_use `Agent` có `name`) để chép vào `prompts/`.
3. Mọi số mới ở bản sửa phải có sẵn trong 03; không có thì hỏi trước khi thêm (03 là bảng đã duyệt).

## D. Dữ kiện Việt Nam: tra đến tài liệu gốc (bài học 16/12/2026, ca RZV và RSV)
- Lần chạy 12–14/12 ghi "cấp phép: chỉ nguồn báo" (RZV C25) và "đăng ký lưu hành chưa xác minh" (RSV C11). Tra lại 16/12 trên cổng Cục QLD theo hoạt chất (dichvucong.dav.gov.vn) thì thấy số đăng ký + quyết định cấp phép. Kết luận lần 1 đúng với phạm vi đã tra, nhưng sai với trạng thái thật.
- Quy ước: báo chí chỉ là manh mối. Với cấp phép, quyết định BYT, hướng dẫn hội, phải tra đến khi mở được tài liệu gốc (quyết định, số đăng ký, tờ hướng dẫn sử dụng được duyệt, toàn văn hướng dẫn), bằng AI (tra cổng theo hoạt chất, mở trình duyệt) hoặc bằng tay. Mỗi dòng ghi ngày tra, URL, mức nguồn. Chưa tới được tài liệu gốc thì ghi "chưa xác minh từ nguồn gốc" (không ghi "không có") và đưa vào mục "còn cần xác minh tại Việt Nam".
- Cổng Cục QLD không hiện nhóm tuổi được duyệt: nhóm tuổi phải lấy từ tờ hướng dẫn sử dụng; chỉ có báo thì ghi rõ là nguồn thứ cấp.
- Bản đã duyệt không sửa lại; khi tra lại có kết quả khác thì thêm khối "Ghi chú đối chiếu hai lần tra" (lần, ngày, cách tra, kết quả, mức nguồn, còn thiếu, kết luận phương pháp) ngoài phần câu trả lời.
