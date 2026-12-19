# Thực hành đánh giá y văn bằng nhóm tác tử AI: vắc xin zona tái tổ hợp (RZV) cho người có bệnh mạch vành và đái tháo đường sắp ra viện sau hội chứng mạch vành cấp

Bản phục vụ giảng dạy, không phải tư vấn cá nhân. Ca bệnh là dữ liệu giả lập. Bài chỉ dùng tài liệu công khai, không đưa y lệnh và không mặc định ưu tiên nhãn hàng.

- Ngày chạy: 12/12/2026, theo skill `quy-trinh-ebm`.
- Ca chạy trước theo cùng quy trình: `../RSV-COPD-thuc-hanh-v2/`.

## 1. Mục tiêu buổi học

1. Chia việc trả lời câu hỏi lâm sàng thành ba bước: tìm, kiểm, viết. Mỗi bước giao cho một tác tử riêng; giảng viên duyệt trước khi sang bước viết.
2. Phân biệt các cặp khái niệm hay bị lẫn:
   - hiệu quả tương đối (VE) và NNT có đơn vị thời gian;
   - phân nhóm hậu kiểm và kết cục chính;
   - dữ liệu về **bệnh zona** và dữ liệu về **vắc xin**;
   - so với không tiêm và so với ZVL;
   - bằng chứng trực tiếp và gián tiếp (vắc xin cúm);
   - khuyến cáo chuyên môn, chỉ định cấp phép và khả năng triển khai tại Việt Nam.
3. Hiểu vì sao phải mở lại nguồn gốc. Câu BẪY DEMO ("CDC chỉ khuyến cáo RZV từ 60 tuổi") nghe hợp lý nhưng sai.
4. Truy được mỗi con số trong câu trả lời và trong hình về một ID trong bảng kiểm chứng.

**Ca giả lập:** nam 56 tuổi, có bệnh mạch vành và đái tháo đường típ 2, đặt stent sau nhồi máu cơ tim 2 năm trước. Lần này người bệnh nhập viện vì đau thắt ngực không ổn định, đã được can thiệp và đang ổn định, dự kiến ra viện sau 2–3 ngày.

**Câu hỏi:** tiêm RZV mang lại lợi ích gì, và nên tiêm vào thời điểm nào?

## 2. Kiến trúc: một điều phối viên và năm tác tử

```
Giai đoạn 1 (song song)   guideline-scout ──► 01-guidelines.md (G1–G23)
                          literature-scout ─► 02-studies.md   (PICO, S1–S6)
Giai đoạn 2               evidence-auditor ─► 03-audit.md     (BẪY + C1–C28: 15 GIỮ, 11 SỬA, 2 LOẠI + BẪY LOẠI)
                          ══ CỔNG DUYỆT: giảng viên duyệt bảng kiểm chứng ══
Giai đoạn 3 (song song)   clinical-writer ──► 04-answer.md    (chỉ đọc 03)
                          science-visual ───► 05-figure.svg/png (chỉ đọc 03)
Điều phối                 kiểm số 04/05 ↔ 03, xem hình, đóng gói 06 + README + prompts + scripts
```

| Tác tử | Đầu vào | Đầu ra | Công cụ | Không được làm |
|---|---|---|---|---|
| guideline-scout | ca bệnh | 01 | WebSearch/WebFetch | bịa URL, số văn bản, ngày; kết luận "Việt Nam không có" |
| literature-scout | ca bệnh | 02 | PubMed MCP, Consensus, Europe PMC | bịa PMID hay số liệu; chép quảng cáo vào file |
| evidence-auditor | 01, 02 | 03 | mở lại nguồn gốc, PubMed, ClinicalTrials.gov | dựa vào tóm tắt của tác tử khác; tự hòa giải khác biệt giữa nguồn |
| clinical-writer | chỉ 03 | 04 | — | dùng dòng LOẠI; thêm số ngoài 03; nêu tên thương mại |
| science-visual | chỉ 03 | 05 | Python + Pillow, Chrome headless | gộp ước lượng lên một trục; nêu liều trong dải kết luận |

## 3. Cách đọc bộ tài liệu

| File | Nội dung |
|---|---|
| `01-guidelines.md` | 23 nguồn khuyến cáo, nhãn và triển khai (G1–G23). Có mục riêng về thời điểm tiêm. |
| `02-studies.md` | PICO, chuỗi tìm kiếm, PRISMA giản lược, 6 nghiên cứu chọn (S1–S6), các bài bổ sung. |
| `03-audit.md` | Bảng kiểm chứng 9 cột. Gồm: kết quả BẪY, căn cứ cho thời điểm tiêm, khác biệt giữa nguồn, việc còn cần xác minh tại Việt Nam, 14 lỗi bắt được trong 01/02. |
| `04-answer.md` | Câu trả lời 199 từ, mỗi ý gắn ID; bảng truy vết. |
| `05-figure.svg`, `05-figure-preview.png` | Hình slide 16:9: bốn khối (ca bệnh → ai được tiêm → thời điểm → Việt Nam), dải "Lợi ích" 7 dòng, dòng an toàn, dải kết luận. |
| `06-ghi-chu-giang-day.md` | Các điểm học viên hay hỏi và trình tự giảng 45 phút. |
| `prompts/` | Prompt thật đã gửi điều phối và năm tác tử, chép nguyên văn. |
| `scripts/` | `make_fig.py` (dựng hình), `check_numbers.py` (kiểm số), `render_png.ps1` (xuất PNG). |

**Ký hiệu**
- Mã nguồn: G = hướng dẫn; S = nghiên cứu; C = nhận định đã kiểm chứng.
- Mức truy cập: TV = toàn văn; TV-WF = toàn văn qua WebFetch; AB = tóm tắt; TC = nguồn thứ cấp; KM = không mở được.

**Thông điệp chính (dải kết luận trên hình):**
> Người 56 tuổi có bệnh mạch vành và đái tháo đường thuộc diện tiêm RZV theo tuổi để phòng zona; lợi ích tim mạch chưa có RCT. Tiêm khi đã ổn định và cùng người bệnh quyết định, vì tại Việt Nam chưa thấy hướng dẫn và chi phí do người bệnh tự trả.

Dải kết luận không nêu liều hay lịch tiêm. Chữ "theo tuổi" được giữ để người đọc không hiểu bệnh nền là chỉ định.

## 4. Cách tái lập

**Điều kiện cần:**
- Claude Code với Agent Teams (`.claude/settings.json` của thư mục dự án đặt `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`).
- MCP PubMed và Consensus.
- Python có Pillow và font Arial.
- Chrome hoặc Edge, dùng để xuất PNG.

**Các bước:**
1. Gọi skill `quy-trinh-ebm` với ca bệnh; nội dung xem `prompts/00-coordinator.md`.
2. Sau giai đoạn 2, giảng viên duyệt bảng 03.
3. Dựng hình và kiểm số bằng các lệnh dưới đây.

Dựng lại hình và xuất PNG (chạy trong thư mục này):

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\render_png.ps1 -Dir .
```

Kiểm mọi con số trong 04/05 có trong 03, số từ và tên thương mại:

```powershell
python scripts\check_numbers.py . --brands "[tên thương mại RZV],[tên thương mại ZVL],GSK"
```

**Kết quả kiểm lần cuối (12/12/2026):**
- 04: 16 số, 05: 102 số; tất cả có trong 03.
- 04 dài 199 từ (179 từ nếu bỏ thẻ ID).
- Dải kết luận không nêu liều hay lịch.
- 04/05 không có tên thương mại.
- SVG hợp lệ XML; không tràn khung; dòng chân ở y = 889.

## 5. Giới hạn

- **Ngày tra:** mọi tra cứu làm ngày 12/12/2026. Chạy lại sẽ không ra đúng từng chữ, vì kết quả tìm kiếm và trang web thay đổi.
- **Trang không mở trực tiếp được:** who.int, jacc.org, rki.de, nhathuoclongchau.com.vn, cổng tra cứu của Cục Quản lý Dược.
  - WHO và STIKO đã đọc qua bản lưu ở NITAG.
  - ACC 2025 chỉ đọc được bản tóm tắt.
- **Chỉ đọc tóm tắt:** S5 (Goud 2021), S6 (IAMI) và Cochrane 2023.
- **Còn mở, cần xác minh tại Việt Nam:**
  - số đăng ký lưu hành;
  - văn bản gốc đồng thuận của Hội Tim mạch;
  - các bảng dạng ảnh trong QĐ 2248;
  - Điều 23 Luật BHYT.
- **Tài trợ:** chỉ có một RZV trên thị trường. Các RCT và nhiều phân tích do nhà sản xuất tài trợ; đây là đặc điểm của y văn, bài không suy luận thêm từ điểm này.
- **Hai giới hạn của bằng chứng cho ca này:**
  - Không có nghiên cứu nào về tiêm RZV trong hoặc ngay sau hội chứng mạch vành cấp.
  - Lợi ích tim mạch của RZV mới chỉ có dữ liệu quan sát.
