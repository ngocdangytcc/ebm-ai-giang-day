---
name: quy-trinh-ebm
description: "Quy trình EBM 3 giai đoạn bằng nhóm tác tử thật (Claude Code Agent Teams) để trả lời một câu hỏi lâm sàng từ bằng chứng, dùng cho buổi thực hành/giảng dạy đánh giá y văn: (1) guideline-scout và literature-scout tìm song song khuyến cáo và nghiên cứu (PubMed, Consensus, Europe PMC/Cochrane); (2) evidence-auditor mở lại nguồn gốc, lập bảng kiểm chứng GIỮ/SỬA/LOẠI có câu BẪY DEMO, rồi DỪNG chờ giảng viên gõ 'Duyệt bảng kiểm chứng'; (3) clinical-writer viết câu trả lời 150–200 từ gắn ID và science-visual vẽ hình SVG cho slide, điều phối đối chiếu mọi con số và nêu thông điệp chính. Ra thư mục 01–06 + README + prompts + scripts tái lập. Dùng khi người dùng nói: quy trình EBM, chạy quy trình EBM, thực hành đánh giá y văn, demo agent teams y khoa, câu hỏi lâm sàng có nên tư vấn/điều trị/tiêm không, guideline-scout/literature-scout/evidence-auditor, bảng kiểm chứng, BẪY DEMO, Duyệt bảng kiểm chứng. Dùng cả cho việc tiếp theo: làm bản v2 theo góp ý, sửa hình/câu trả lời, đổi thông điệp chính, chạy lại một giai đoạn, làm ca lâm sàng khác. Không dùng để chấm đề tài NCKH (de-tai-review-orchestrator), phản biện bản thảo (danh-gia-bai-bao-tnd) hay soạn đề xuất xin tài trợ (de-xuat-nghien-cuu-orchestrator)."
---

# Quy trình EBM: câu hỏi lâm sàng → bảng kiểm chứng → câu trả lời và hình

Bản phục vụ giảng dạy. Ca bệnh là dữ liệu giả lập; chỉ dùng tài liệu công khai; không đưa y lệnh; không mặc định ưu tiên nhãn hàng. Mọi sản phẩm ghi dòng "Bản phục vụ giảng dạy, không phải tư vấn cá nhân."

**Ca mẫu kèm gói:** `references/ca-mau-TH1-RZV/` (Tình huống 1: nam 56 tuổi, bệnh mạch vành + ĐTĐ type 2, nằm viện sau can thiệp vì đau thắt ngực không ổn định; câu hỏi: lợi ích và thời điểm tiêm RZV; chạy 12/12/2026, có 01–06, hình 05, prompts/, scripts/). Khi cần hình mẫu cụ thể (định dạng bảng 03, câu trả lời 04, README), mở thư mục này. Tên thương mại trong ca mẫu đã được che.

## Vai trò

Điều phối viên là phiên chính (bạn). Năm tác tử là teammate thật, tạo bằng công cụ Agent với `subagent_type: "general-purpose"`, có `name` riêng, chạy nền. Không mô phỏng nhiều vai trong một câu trả lời.

| name | Giai đoạn | Đầu vào | Đầu ra | Mẫu prompt |
|---|---|---|---|---|
| guideline-scout | 1 (song song) | Ca bệnh | `01-guidelines.md` (G1…) | `references/prompts/01-guideline-scout.md` |
| literature-scout | 1 (song song) | Ca bệnh | `02-studies.md` (PICO, S1…) | `references/prompts/02-literature-scout.md` |
| evidence-auditor | 2 | 01, 02 | `03-audit.md` (C1…, BẪY DEMO) | `references/prompts/03-evidence-auditor.md` |
| clinical-writer | 3 (song song) | **chỉ** 03 đã duyệt | `04-answer.md` | `references/prompts/04-clinical-writer.md` |
| science-visual | 3 (song song) | **chỉ** 03 đã duyệt | `05-figure.svg` + PNG | `references/prompts/05-science-visual.md` |

Mẫu prompt có chỗ trống `{{...}}`; `{{SKILL_DIR}}` là thư mục của skill này (`${CLAUDE_SKILL_DIR}`), thay bằng đường dẫn tuyệt đối trước khi gửi tác tử: điền ca bệnh, câu hỏi, thư mục, ngày, nguồn khuyến cáo phù hợp, câu bẫy. Giữ nguyên các quy tắc trong mẫu.

## Giai đoạn 0 — chuẩn bị

1. **Kiểm Agent Teams:** (Windows PowerShell: `echo $env:CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`) chạy `echo $CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` (Bash). Phải là `1`. Nếu chưa có: tạo/sửa `.claude/settings.json` của thư mục dự án với `{"env": {"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"}}`, báo người dùng mở lại phiên, rồi **dừng**.
2. **Chốt ca và câu hỏi** (giả lập): tuổi, bệnh nền, tình trạng hiện tại, bối cảnh (ngoại trú, quốc gia). Nếu người dùng dán prompt điều phối đầy đủ (như `references/prompts/00-coordinator.md`), dùng nguyên prompt đó.
3. **Chọn câu BẪY DEMO:** một nhận định nghe hợp lý nhưng sai với nguồn hiện hành, thường là khuyến cáo cũ đã bị thay hoặc nói rộng quá nhóm đối tượng (vd. "CDC khuyến cáo tiêm RSV cho mọi người từ 60 tuổi trở lên"). Người dùng đưa câu thì dùng câu đó.
4. **Thư mục đầu ra:** `<thư mục dự án>/<chủ-đề>-thuc-hanh/`. Bản sửa sau tạo thư mục riêng `<chủ-đề>-thuc-hanh-v2/`, giữ nguyên bản trước.
5. Bật kế hoạch (update_plan) theo các giai đoạn dưới.

## Giai đoạn 1 — tìm song song

Gửi guideline-scout và literature-scout **trong cùng một tin nhắn**. Chọn nguồn khuyến cáo theo chủ đề: vắc xin thì CDC/ACIP + MMWR, nhãn FDA, JCVI/NHS, STIKO, WHO position paper; bệnh mạn tính thì hội chuyên ngành (GOLD, GINA, ESC/ADA…), NICE, WHO. Luôn tra phía Việt Nam (Bộ Y tế, Cục Quản lý Dược, TCMR/BHYT, hội chuyên ngành). Không tìm thấy thì ghi phạm vi đã tra, không kết luận "Việt Nam không có".

Khi cả hai trả về: đọc lướt hai file, báo người dùng số nguồn, nguồn không mở được. Kết quả Consensus có thông điệp nâng cấp/giới hạn thì khi trình bày kết quả Consensus trong chat phải chép nguyên văn ở cuối câu trả lời (luật của Consensus).

## Giai đoạn 2 — kiểm chứng, rồi DỪNG

1. Gửi evidence-auditor. Bảng chính 9 cột: ID | nhận định | nguồn | vị trí đối chiếu | mức truy cập (TV / TV-WF / AB / TC / KM) | GIỮ/SỬA/LOẠI | câu đã sửa | lý do | mức áp dụng cho ca. Kèm: kết quả BẪY DEMO, khác biệt giữa nguồn (không tự hòa giải), còn cần xác minh tại Việt Nam, lỗi phát hiện trong 01/02, danh sách đề xuất duyệt.
2. Trình cho giảng viên: bảng rút gọn (ID | nhận định ngắn | kết luận | mức áp dụng), kết quả BẪY DEMO, các lỗi đã bắt.
3. **DỪNG.** Chỉ sang giai đoạn 3 khi người dùng gõ đúng `Duyệt bảng kiểm chứng`. Nếu người dùng hỏi giữa chừng (vd. "bẫy demo là gì", "vậy câu trả lời là gì"), trả lời ngắn từ bảng 03, nói rõ đó là bản nháp chưa qua giai đoạn 3, rồi tiếp tục chờ.

## Giai đoạn 3 — trả lời và minh họa

1. Gửi clinical-writer và science-visual **trong cùng một tin nhắn**. Cả hai chỉ đọc 03; chỉ dùng dòng GIỮ/SỬA (SỬA dùng "câu đã sửa"); không dùng BẪY DEMO và các dòng LOẠI.
2. Nên giao cho science-visual sinh hình **bằng script** (lấy `scripts/make_fig_vi_du_rsv_copd.py` làm khung: đo độ rộng chữ bằng font Arial thật qua Pillow, tự báo tràn khung và vượt chiều cao).
3. **Điều phối đối chiếu** (bắt buộc, tự làm, không giao lại):
   - Chạy `python ${CLAUDE_SKILL_DIR}/scripts/check_numbers.py <thư mục>`: mọi số trong 04 (phần câu trả lời) và trong chữ của SVG phải có trong 03; số từ 04 trong 150–200; dải kết luận không có "một liều"/liều/lịch; không tên thương mại.
   - Đọc lại từng số trong ngữ cảnh: cùng kết cục, cùng nhóm, cùng nghiên cứu như trong 03 (máy chỉ kiểm có mặt).
   - Kiểm 04 và 05 **nhất quán với nhau** (xem `references/quy_uoc_da_kiem_chung.md`, mục B): NNT, kết cục không có ý nghĩa, ngữ cảnh phân nhóm, số an toàn gắn nguồn, kết luận có cùng các yếu tố thực hành.
   - XML hợp lệ; xuất PNG (`python ${CLAUDE_SKILL_DIR}/scripts/render_png.py <thư mục>`; trên Windows dùng được cả `scripts/render_png.ps1 -Dir <thư mục>`); **xem ảnh** để soát chữ tràn, chữ sát viền.
4. **Thông điệp chính** tối đa khoảng 25 từ, không nêu liều/lịch, có điều kiện thực hành (mức nặng bệnh, chi phí, thiếu hướng dẫn trong nước). Người dùng đưa câu riêng thì dùng câu đó; nếu câu đó trái quy ước (vd. nêu liều) thì vẫn làm theo nhưng nói rõ chỗ lệch một câu.
5. Gửi ảnh PNG cho người dùng (SendUserFile) và báo tóm tắt.

## Giai đoạn 4 — đóng gói để tái lập (làm luôn, không chờ hỏi)

Trong thư mục đầu ra, thêm:
- `README.md`: mục tiêu buổi học, sơ đồ điều phối + 5 tác tử + cổng duyệt, cách đọc 01–06, ký hiệu, thông điệp chính, cách tái lập, giới hạn. Khung: `references/readme_khung.md`.
- `06-ghi-chu-giang-day.md`: các điểm học viên dễ hỏi (vd. khuyến cáo nước ngoài vs "cùng quyết định" trong nước; số phân nhóm; NNT khác đơn vị; kết cục không có ý nghĩa; an toàn theo sản phẩm; dữ liệu trong nước) + trình tự 45 phút.
- `prompts/`: prompt thật đã gửi cho điều phối và từng tác tử (chép nguyên văn).
- `scripts/`: script dựng hình đã dùng, `check_numbers.py`, `render_png.ps1`.
- `02-studies.md` không chép dòng quảng cáo/link có `utm_source`; thay bằng ghi chú kỹ thuật (số kết quả, `page_size`).

## Bản sửa (v2, v3…)

Khi người dùng gửi góp ý: tạo thư mục mới, chép 01–03, chỉ sửa những gì góp ý chạm tới; nếu ý sửa cần số không có trong 03 thì báo và hỏi trước khi thêm (03 là bảng đã duyệt). Kiểm từng góp ý với log gốc trước khi làm theo; góp ý sai (vd. hiểu nhầm giới hạn của công cụ) thì làm theo nguồn và nói rõ. README có bảng "Góp ý → sửa → file". Prompt 04/05 thêm mục "Bổ sung vN".

## Tài nguyên

- `references/prompts/00`–`05`: mẫu prompt điều phối và 5 tác tử.
- `references/quy_uoc_da_kiem_chung.md`: bài học từ đợt RSV–COPD (v1 → v2), đọc trước giai đoạn 2 và 3.
- `references/readme_khung.md`: khung README thư mục đầu ra.
- `scripts/check_numbers.py`, `scripts/render_png.py` (mọi hệ điều hành), `scripts/render_png.ps1` (Windows), `scripts/make_fig_vi_du_rsv_copd.py`.
- `references/ca-mau-TH1-RZV/`: ca mẫu đã chạy trọn.
