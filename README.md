# ebm-ai-giang-day — Plugin Claude Code cho giảng dạy EBM có AI hỗ trợ

Bản phục vụ giảng dạy, không phải tư vấn cá nhân. Chỉ dùng ca bệnh giả lập và tài liệu công khai; không đưa y lệnh; không mặc định ưu tiên nhãn hàng.

## Plugin `quy-trinh-ebm`

Quy trình EBM 3 giai đoạn bằng nhóm 5 tác tử (Agent Teams) cho buổi thực hành đánh giá y văn: tìm khuyến cáo + nghiên cứu (PubMed, Consensus, Europe PMC), bảng kiểm chứng GIỮ/SỬA/LOẠI có câu BẪY và cổng duyệt của giảng viên, câu trả lời 150–200 từ gắn ID nguồn, hình tóm tắt cho slide. Ca giả lập; bản phục vụ giảng dạy.

Đầu ra trong thư mục làm việc: `01-guidelines.md`, `02-studies.md`, `03-audit.md` (dừng chờ gõ `Duyệt bảng kiểm chứng`), `04-answer.md`, `05-figure.svg/.png`, `06-ghi-chu-giang-day.md`, `README.md`, `prompts/`, `scripts/`. Ca mẫu đã chạy trọn: `plugins/quy-trinh-ebm/skills/quy-trinh-ebm/references/ca-mau-TH1-RZV/`.

## 1. Cần có

- Claude Code (dòng lệnh hoặc tab Code trong ứng dụng Claude desktop), tài khoản Claude trả phí hoặc khóa API.
- Python ≥ 3.9 (khuyến nghị `python -m pip install pillow`); Chrome hoặc Edge để xuất PNG.
- Khuyến nghị: kết nối PubMed và Consensus (claude.ai → Settings → Connectors). Không có thì quy trình tra PubMed qua E-utilities.

## 2. Cài plugin

Trong Claude Code gõ:

```
/plugin marketplace add ngocdangytcc/ebm-ai-giang-day
/plugin install quy-trinh-ebm@ebm-ai-giang-day
```

Mở phiên mới sau khi cài. Cập nhật bản mới: `/plugin marketplace update ebm-ai-giang-day`.

## 3. Bật Agent Teams (bắt buộc)

Trong thư mục làm việc tạo `.claude/settings.json` (mẫu: `tools/settings-mau/.claude/settings.json`):

```json
{ "env": { "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1" } }
```

Kiểm tra máy: tải `tools/kiem_tra_cai_dat.py`, chạy `python kiem_tra_cai_dat.py` trong thư mục làm việc.

## 4. Chạy

```
Chạy quy trình EBM cho ca giả lập: nam 62 tuổi, COPD, từng nhập viện vì đợt cấp. Người bệnh hỏi: tiêm vắc xin RSV có bảo vệ như người khỏe không, bảo vệ bao lâu, có tác dụng phụ gì? Bối cảnh: ngoại trú tại Việt Nam.
```

Claude dừng sau bảng kiểm chứng 03; đọc bảng rồi gõ đúng `Duyệt bảng kiểm chứng` để sang bước viết câu trả lời và vẽ hình.

## 5. Kiểm kết quả

Số trong 04 → mã C trong 03 → mã nguồn G/S → link trong 01 (G) hoặc 02 (S: PMID, DOI, PMC) → mở toàn văn. Dữ kiện Việt Nam: báo chí chỉ là manh mối; tra đến tài liệu gốc, chưa tới thì ghi "chưa xác minh từ nguồn gốc". Kết quả AI là bản nháp; người duyệt cuối là bác sĩ.

---
Tác giả: PGS.TS. Trần Ngọc Đăng, Đại học Y Dược TP. Hồ Chí Minh. Phiên bản 1.0.0.
