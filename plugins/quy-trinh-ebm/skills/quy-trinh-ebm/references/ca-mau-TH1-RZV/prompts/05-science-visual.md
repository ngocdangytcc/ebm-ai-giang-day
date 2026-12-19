# Prompt gửi teammate `science-visual` (nguyên văn, 12/12/2026)

```text
Bạn là teammate **science-visual** trong buổi thực hành đánh giá y văn (giảng dạy). Hôm nay 2026-12-12.

CA GIẢ LẬP: nam 56 tuổi, bệnh mạch vành và đái tháo đường type 2; đặt stent sau nhồi máu cơ tim 2 năm trước; lần này nhập viện vì đau thắt ngực không ổn định, đã can thiệp và ổn định, dự kiến xuất viện trong 2–3 ngày; Việt Nam. Câu hỏi: tiêm RZV mang lại lợi ích gì, và nên tiêm vào thời điểm nào?

NGUỒN DUY NHẤT: `<thư mục dự án>\RZV-mach-vanh-DTD-thuc-hanh\03-audit.md` đã duyệt. Chỉ dùng GIỮ/SỬA (C1–C10, C12–C26, C28); SỬA dùng đúng câu đã sửa. KHÔNG dùng BẪY DEMO, C11, C27. Không thêm số/nguồn ngoài bảng. Không mở 01/02.

ĐẦU RA (thư mục `<thư mục dự án>\RZV-mach-vanh-DTD-thuc-hanh\`): `05-figure.svg` (viewBox 0 0 1600 900, slide 16:9), `05-figure-preview.png`, và script sinh hình `scripts\make_fig.py`.

THIẾT KẾ (câu hỏi có hai nửa: lợi ích và thời điểm):
- Hàng trên, 4 cột nối mũi tên: "Ca bệnh" → "Khuyến cáo: ai được tiêm" → "Thời điểm tiêm" → "Áp dụng tại Việt Nam". (Có thể gộp còn 3 cột nếu không đủ chỗ, nhưng phần thời điểm phải là một khối riêng, dễ thấy.)
  - Ca bệnh: ghi "ca giả lập", các đặc điểm chính, và "Cần hỏi thêm: …" (lấy từ các điều kiện trong 03, vd. đang có zona không, thuốc chống đông/kháng tiểu cầu, khả năng tự chi trả).
  - Khuyến cáo: CDC [C1, C2] (≥50 tuổi theo tuổi, không cần lý do bệnh nền), ADA/ACC [C5], WHO [C9], STIKO/NHS khác ngưỡng [C8], ESC chỉ nói cúm / zona đang đánh giá [C6, C7].
  - Thời điểm: dùng ba nhãn rõ: "Có căn cứ (nguyên tắc chung)" [C10, C12, C13], "Gián tiếp (vắc xin cúm)" [C15], "Chưa có dữ liệu cho RZV sau HCMVC" [C14].
  - Việt Nam: [C25, C26, C28, C20].
- Dải bằng chứng "Lợi ích" bên dưới: mỗi dòng một nghiên cứu/phân nhóm; cột Nguồn [ID] | Thiết kế | Kết cục (kèm số ca/mẫu số nếu có) | Hiệu quả/ước lượng (KTC 95%) | NNT (minh họa, kèm đơn vị thời gian) | Theo dõi. Gợi ý dòng: C16 bệnh mạch vành; C16 đái tháo đường; C16 nhóm 50–59 tuổi (ZOE-50); C18 theo dõi dài hạn/PHN nếu có trong 03; C19 đời thực ở người đái tháo đường; C21 zona → nguy cơ tim mạch (ghi rõ "dữ liệu về bệnh zona, không về vắc xin"); C22 RZV so với ZVL (quan sát; ghi kết cục không có ý nghĩa). Ghi C23 (chưa có RCT kết cục tim mạch). KHÔNG đặt các ước lượng lên cùng một trục, không forest plot gộp, không đổi tương đối thành điểm phần trăm, không tự gộp.
- Dòng an toàn dạng chữ: mỗi số gắn nghiên cứu + thiết kế (C3, C4, C17, C24); GBS ghi riêng từng nguồn, không viết khoảng; ghi "không gộp".
- Dải kết luận (2 dòng, không nêu liều/lịch), nháp do điều phối đề xuất, được rút gọn cho vừa nếu cần nhưng giữ đủ ý: "Người 56 tuổi có bệnh mạch vành và đái tháo đường thuộc diện tiêm RZV để phòng zona; lợi ích tim mạch chưa có RCT. Tiêm khi đã ổn định và cùng người bệnh quyết định, vì tại Việt Nam chưa có hướng dẫn và phải tự chi trả." Mọi ý trong câu phải truy được về 03; nếu ý nào không có căn cứ trong 03 thì bỏ và báo lại.
- Chân hình: "Nguồn: bảng kiểm chứng 03-audit.md (12/12/2026). Bản phục vụ giảng dạy, không phải tư vấn cá nhân."

YÊU CẦU KỸ THUẬT:
- Sinh SVG bằng script Python: chép `~/.claude/skills/quy-trinh-ebm/scripts/make_fig_vi_du_rsv_copd.py` thành `scripts\make_fig.py` trong thư mục đầu ra, giữ phần tiện ích (đo độ rộng chữ bằng font Arial thật qua Pillow, ngắt dòng bằng <tspan>, báo tràn khung và vượt chiều cao), chỉ viết lại phần nội dung và bố cục. Đọc trước `~/.claude/skills/quy-trinh-ebm/references\quy_uoc_da_kiem_chung.md`, mục B và C.
- SVG thuần, mọi chữ và số là <text>; font-family "Arial, 'Segoe UI', sans-serif"; chữ nội dung ≥18px (bảng có thể 17px nếu thật cần, báo lại), tiêu đề ≥34px; màu trung tính, không dùng màu nhận diện hãng dược; không tên thương mại.
- Chừa đệm ≥14 px giữa dòng chữ cuối và viền khung; chân hình không vượt y = 894. Script phải in "tran khung: khong".
- Kiểm XML: python -c "import xml.dom.minidom,sys; xml.dom.minidom.parse(sys.argv[1])" <file>. In tiếng Việt trong Bash cần PYTHONIOENCODING=utf-8.
- Xuất PNG: powershell -NoProfile -ExecutionPolicy Bypass -File "%USERPROFILE%\.claude\skills\quy-trinh-ebm\scripts\render_png.ps1" -Dir "<thư mục dự án>\RZV-mach-vanh-DTD-thuc-hanh" ; rồi MỞ ảnh PNG (Read) để tự soát chữ tràn/chồng/sát viền và sửa tới khi sạch. Không cài phần mềm mới.

Khi xong, trả về: đường dẫn file, danh sách mọi con số trong hình kèm ID nguồn, câu dải kết luận cuối cùng, kết quả kiểm XML và tràn khung.
```
