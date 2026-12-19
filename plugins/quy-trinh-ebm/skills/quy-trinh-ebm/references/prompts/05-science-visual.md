# Mẫu prompt science-visual

Gửi bằng Agent: `subagent_type: "general-purpose"`, `name: "science-visual"`, `run_in_background: true`, cùng tin nhắn với clinical-writer.
Điền: `{{NGAY}}`, `{{CA}}`, `{{CAU_HOI}}`, `{{THU_MUC}}`, `{{ID_DUOC_DUNG}}`, `{{ID_LOAI}}`, `{{NOI_DUNG_COT}}`, `{{DONG_BANG_CHUNG}}`, `{{THONG_DIEP}}`.

```text
Bạn là teammate **science-visual** trong buổi thực hành đánh giá y văn (giảng dạy). Hôm nay {{NGAY}}.

CA GIẢ LẬP: {{CA}}. Câu hỏi: {{CAU_HOI}}

NGUỒN DUY NHẤT: `{{THU_MUC}}\03-audit.md` đã duyệt. Chỉ dùng GIỮ/SỬA ({{ID_DUOC_DUNG}}); SỬA dùng đúng câu đã sửa. KHÔNG dùng BẪY DEMO, {{ID_LOAI}}. Không thêm số/nguồn ngoài bảng.

ĐẦU RA: `{{THU_MUC}}\05-figure.svg` (viewBox 0 0 1600 900, slide 16:9), `{{THU_MUC}}\05-figure-preview.png`, và script sinh hình `{{THU_MUC}}\scripts\make_fig.py`.

THIẾT KẾ MẶC ĐỊNH: sơ đồ 3 cột "Ca bệnh → Khuyến cáo → Áp dụng tại Việt Nam".
{{NOI_DUNG_COT}}
  (mặc định: Cột 1 ca bệnh, ghi "ca giả lập", thêm "Cần hỏi thêm: <yếu tố thực hành>"; Cột 2 khuyến cáo từng cơ quan kèm điều kiện; Cột 3 hướng dẫn BYT, đăng ký lưu hành, chi trả, dữ liệu người châu Á/Việt Nam.)
- Dải bằng chứng bên dưới: mỗi dòng một nghiên cứu; cột Nguồn [ID] | Thiết kế | Kết cục (kèm số ca/mẫu số nếu có) | Hiệu quả % (KTC 95%) | NNT (minh họa, đúng các NNT câu trả lời dùng, kèm đơn vị) | Theo dõi.
{{DONG_BANG_CHUNG}}
  Kết cục KTC chứa giá trị không hiệu quả ghi "KTC chứa 0". Số phân nhóm kèm các số cùng nghiên cứu đã có trong 03. KHÔNG forest plot gộp, KHÔNG đặt các hiệu quả lên cùng một trục, không đổi hiệu quả tương đối thành điểm phần trăm, không tự gộp.
- Dòng an toàn dạng chữ: mỗi số gắn nghiên cứu + sản phẩm (tên chung) + nhóm tuổi nếu có; ghi "không gộp, không xếp hạng sản phẩm".
- Dải kết luận: "{{THONG_DIEP}}" — không nêu liều/lịch; có các yếu tố thực hành giống câu trả lời 04.
- Chân hình: "Nguồn: bảng kiểm chứng 03-audit.md ({{NGAY}}). Bản phục vụ giảng dạy, không phải tư vấn cá nhân."

YÊU CẦU KỸ THUẬT:
- Sinh SVG bằng script Python; lấy khung `{{SKILL_DIR}}/scripts/make_fig_vi_du_rsv_copd.py` (đo độ rộng chữ bằng font Arial thật qua Pillow, ngắt dòng bằng <tspan>, báo tràn khung và vượt chiều cao). Chỉ sửa phần nội dung.
- SVG thuần, mọi chữ và số là <text> (không path, không ảnh nhúng); font-family "Arial, 'Segoe UI', sans-serif"; chữ nội dung ≥18px, tiêu đề ≥34px; màu trung tính, không dùng màu nhận diện hãng dược; không tên thương mại.
- Chừa đệm ≥14 px giữa dòng chữ cuối và viền khung; chân hình không vượt y = 894.
- Kiểm XML: python -c "import xml.dom.minidom,sys; xml.dom.minidom.parse(sys.argv[1])" <file>.
- Xuất PNG: python {{SKILL_DIR}}/scripts/render_png.py "{{THU_MUC}}" ; rồi mở ảnh xem lại. Không cài phần mềm mới.

Khi xong, trả về: đường dẫn file, danh sách mọi con số trong hình kèm ID nguồn, kết quả kiểm XML và tràn khung.
```
