# Yêu cầu gửi điều phối viên (phiên chính), 12/12/2026

Người dùng gọi skill `quy-trinh-ebm` (`~/.claude/skills/quy-trinh-ebm/`) bằng câu:

```text
chạy quy trình EBM cho ca mới: Tình huống 1: Bệnh nhân nam, 56 tuổi, mắc bệnh mạch vành và đái tháo đường type 2. Bệnh nhân từng đặt stent sau nhồi máu cơ tim cách đây 2 năm. Lần này, bệnh nhân nhập viện vì đau thắt ngực không ổn định, đã được can thiệp và điều trị ổn định, dự kiến xuất viện trong 2–3 ngày tới. Tiêm RZV sẽ mang lại lợi ích gì cho bệnh nhân này, và nên tiêm vào thời điểm nào?
```

Điều phối viên áp các quy tắc cố định của skill:
- chỉ dùng dữ liệu giả lập và tài liệu công khai; không đưa y lệnh; không mặc định ưu tiên nhãn hàng;
- năm tác tử là teammate thật (Agent Teams, `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`);
- sau bảng kiểm chứng phải DỪNG chờ giảng viên duyệt.

Câu BẪY DEMO do điều phối chọn: "CDC chỉ khuyến cáo tiêm RZV cho người từ 60 tuổi trở lên, nên người 56 tuổi chưa thuộc diện khuyến cáo." Câu này nghe hợp lý vì trùng ngưỡng của vắc xin zona sống cũ và của STIKO.

Giảng viên duyệt bằng câu "duyệt kiểm chứng".

Prompt gửi từng tác tử: `01-guideline-scout.md` … `05-science-visual.md`. Các file này được chép nguyên văn từ nhật ký phiên.
