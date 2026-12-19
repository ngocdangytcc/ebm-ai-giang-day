# -*- coding: utf-8 -*-
"""Sinh 05-figure.svg (1600x900, slide 16:9): ca nam 56 tuoi, benh mach vanh + DTD typ 2,
sap ra vien sau HCMVC: tiem RZV co loi gi, tiem khi nao?

Moi chu va so trong hinh lay tu cac nhan dinh GIU/SUA trong 03-audit.md (C1-C10, C12-C26, C28;
SUA dung cau da sua). Khong dung BAY DEMO, C11, C27. Do rong chu do bang font Arial that (Pillow)
de kiem tra tran khung; khong co Pillow thi uoc 0,55 x co chu.

Chay:  python make_fig.py <duong dan>/05-figure.svg

Phan tien ich chep tu skill quy-trinh-ebm (make_fig_vi_du_rsv_copd.py); chi viet lai noi dung va bo cuc.
"""
import sys
from xml.sax.saxutils import escape

try:
    from PIL import ImageFont
    import os as _os
    _CAND = {False: ["C:/Windows/Fonts/arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf", "/Library/Fonts/Arial.ttf", "/usr/share/fonts/truetype/msttcorefonts/Arial.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"],
             True: ["C:/Windows/Fonts/arialbd.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/Library/Fonts/Arial Bold.ttf", "/usr/share/fonts/truetype/msttcorefonts/Arial_Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]}
    _FONTS = {k: next(p for p in v if _os.path.exists(p)) for k, v in _CAND.items()}  # Windows / macOS / Linux
    _cache = {}

    def w(text, size, bold=False):
        key = (size, bold)
        if key not in _cache:
            _cache[key] = ImageFont.truetype(_FONTS[bold], size)
        return _cache[key].getlength(text) * 1.03  # bien an toan 3%
except Exception:  # khong co Pillow hoac khong co font
    def w(text, size, bold=False):
        return len(text) * size * (0.60 if bold else 0.55)

OUT = sys.argv[1] if len(sys.argv) > 1 else "05-figure.svg"
FONT = "Arial, 'Segoe UI', sans-serif"
INK, MUTED, LINE = "#1F2933", "#4A5560", "#6B7682"
PANEL, HEAD, DARK = "#F3F4F6", "#E3E6EA", "#2E3A46"
W, H = 1600, 900
FOOT_MAX = 894  # chan hinh khong vuot
MIN_PAD = 14    # dem toi thieu giua dong chu cuoi va vien khung

out, overflow, pad_issues = [], [], []


# ---------------- tien ich ve chu ----------------
def single(buf, x, y, s, size, maxw, bold=False, fill=INK, anchor="start", italic=False):
    if w(s, size, bold) > maxw + 0.5:
        overflow.append((s, round(w(s, size, bold)), maxw))
    fw = (' font-weight="bold"' if bold else "") + (' font-style="italic"' if italic else "")
    an = f' text-anchor="{anchor}"' if anchor != "start" else ""
    buf.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}"{fw}{an}>{escape(s)}</text>')


def wrap(label, body, size, maxw):
    """Ngat dong; dong dau bat dau bang label (dam)."""
    lines, cur = [], ""
    for word in body.split(" "):
        trial = (cur + " " + word).strip()
        lead = (w(label + " ", size, True) if not lines else 0)
        if not cur and not lines and label and lead + w(word, size) > maxw:
            lines.append("")  # nhan dai: than chu xuong dong
            cur = word
        elif not cur or lead + w(trial, size) <= maxw:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    return lines


def text_block(buf, x, y, label, body, size, maxw, lh, fill=INK):
    """Doan chu co nhan dam; tra ve baseline dong cuoi."""
    lines = wrap(label, body, size, maxw)
    parts = [f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}">']
    for i, ln in enumerate(lines):
        if i == 0 and label:
            parts.append(f'<tspan x="{x}" dy="0" font-weight="bold">{escape(label)}</tspan>'
                         f'<tspan> {escape(ln)}</tspan>')
            width = w(label + " ", size, True) + w(ln, size)
        else:
            parts.append(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{escape(ln)}</tspan>')
            width = w(ln, size)
        if width > maxw + 0.5:
            overflow.append((ln, round(width), maxw))
    parts.append("</text>")
    buf.append("".join(parts))
    return y + lh * (len(lines) - 1)


def panel(x, y, wd, ht, title, sub=None):
    out.append(f'<rect x="{x}" y="{y}" width="{wd}" height="{ht}" rx="10" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>')
    out.append(f'<path d="M{x} {y+10} a10 10 0 0 1 10 -10 h{wd-20} a10 10 0 0 1 10 10 v36 h-{wd} z" fill="{HEAD}"/>')
    out.append(f'<line x1="{x}" y1="{y+46}" x2="{x+wd}" y2="{y+46}" stroke="{LINE}" stroke-width="1"/>')
    single(out, x + 16, y + 32, title, 25, wd - 32, bold=True)
    if sub:
        single(out, x + 16 + w(title, 25, True) + 8, y + 32, sub, 18, wd - 40 - w(title, 25, True), fill=MUTED)


def arrow(x1, x2, ymid):
    out.append(f'<path d="M{x1+5} {ymid-14} L{x2-5} {ymid} L{x1+5} {ymid+14} z" fill="{LINE}"/>')


def check_pad(name, last_baseline, box_bottom):
    """Khoang tu baseline dong cuoi (cong phan chan chu ~0,22 em) toi vien duoi."""
    gap = box_bottom - last_baseline
    if gap < MIN_PAD:
        pad_issues.append((name, gap))


# ---------------- tieu de ----------------
out.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>')
single(out, 30, 42, "56 tuổi, bệnh mạch vành và ĐTĐ típ 2, sắp ra viện sau HCMVC: tiêm RZV có lợi gì, khi nào?",
       34, 1540, bold=True)

# ---------------- hang tren: bon cot ----------------
TOP = 56
GAPX = 26
C1X, C1W = 30, 292
C2X, C2W = C1X + C1W + GAPX, 372
C3X, C3W = C2X + C2W + GAPX, 474
C4X = C3X + C3W + GAPX
C4W = 1570 - C4X
SZ, LH, GAP = 18, 21, 6
PADX = 16
cols = []  # chu trong cot, ve sau khung
Y0 = TOP + 68

# Cot 1: ca benh
y = Y0
single(cols, C1X + PADX, y, "Nam 56 tuổi, Việt Nam", 19, C1W - 2 * PADX, bold=True)
for s in ["Bệnh mạch vành (stent sau NMCT 2 năm), ĐTĐ típ 2.",
          "Lần này: đau thắt ngực không ổn định, đã can thiệp, ổn định, ra viện sau 2–3 ngày."]:
    y = text_block(cols, C1X + PADX, y + LH + GAP, "", s, SZ, C1W - 2 * PADX, LH)
y += LH + GAP - 6
cols.append(f'<line x1="{C1X+PADX}" y1="{y-6}" x2="{C1X+C1W-PADX}" y2="{y-6}" stroke="{LINE}" stroke-width="1"/>')
y = text_block(cols, C1X + PADX, y + 16, "Cần hỏi thêm:",
               "đang có zona? thuốc chống đông, kháng tiểu cầu? khả năng tự chi trả?",
               SZ, C1W - 2 * PADX, LH)
c1_end = y

# Cot 2: khuyen cao
items2 = [
    ("CDC [C1, C2]:", "≥50 tuổi, theo tuổi, không cần lý do bệnh nền; ĐTĐ, bệnh tim không được nêu là suy giảm miễn dịch."),
    ("ADA 2026, ACC 2025 [C5]:", "≥50 tuổi."),
    ("WHO 2025 [C9]:", "từ 50 tuổi; tuổi đích do mỗi nước chọn."),
    ("STIKO, NHS [C8]:", "ngưỡng khác: ≥60; 65 và 70–79 tuổi."),
    ("ESC [C6, C7]:", "HCMVC 2023 chỉ nói vắc xin cúm; zona \u201cđang đánh giá\u201d, cần RCT."),
]
y = Y0
for lab, body in items2:
    y = text_block(cols, C2X + PADX, y, lab, body, SZ, C2W - 2 * PADX, LH) + LH + GAP
c2_end = y - LH - GAP

# Cot 3: thoi diem (ba nhan ro, moi nhom co vach trai)
items3 = [
    ("Có căn cứ (nguyên tắc chung) [C10, C12, C13]:",
     "bệnh cấp vừa/nặng thì tiêm khi cải thiện; nằm viện là cơ hội tiêm; không tiêm khi đang có zona cấp; "
     "chống đông: kim ≤23G, ép ≥2 phút; không có hướng dẫn riêng cho kháng tiểu cầu kép."),
    ("Gián tiếp (vắc xin cúm) [C15]:",
     "IAMI tiêm khi nằm viện vì NMCT, HR 0,72 (0,52–0,99); VIP-ACS tiêm trước ra viện không tốt hơn ngoại trú sau 30 ngày."),
    ("Chưa có dữ liệu cho RZV sau HCMVC [C14]:", "không tìm thấy nghiên cứu nào."),
]
y = Y0
for lab, body in items3:
    y_top = y - 16
    y = text_block(cols, C3X + PADX + 10, y, lab, body, SZ, C3W - 2 * PADX - 10, LH)
    cols.append(f'<rect x="{C3X+PADX-2}" y="{y_top}" width="4" height="{y - y_top + 6}" fill="{LINE}"/>')
    y += LH + GAP + 4
c3_end = y - LH - GAP - 4

# Cot 4: Viet Nam
items4 = [
    ("Cấp phép [C25]:", "15/05/2024 theo báo; chưa đối chiếu Cục Quản lý Dược."),
    ("Hướng dẫn [C26]:", "QĐ BYT về ĐTĐ, HCMVC không nhắc zona."),
    ("Chi trả [C28]:", "ngoài TCMR, chưa thấy BHYT chi trả; 3,7–3,9 triệu đ/mũi (bệnh viện tư, 10/2024)."),
    ("Dữ liệu [C20]:", "chưa có tại Việt Nam; người Đông Á 13,7% (ZOE-50/70), 14,9% (ZOE-LTFU)."),
]
y = Y0
for lab, body in items4:
    y = text_block(cols, C4X + PADX, y, lab, body, SZ, C4W - 2 * PADX, LH) + LH + GAP
c4_end = y - LH - GAP

BOT = max(c1_end, c2_end, c3_end, c4_end) + 20
panel(C1X, TOP, C1W, BOT - TOP, "Ca bệnh", "(giả lập)")
panel(C2X, TOP, C2W, BOT - TOP, "Khuyến cáo: ai được tiêm")
panel(C3X, TOP, C3W, BOT - TOP, "Thời điểm tiêm")
panel(C4X, TOP, C4W, BOT - TOP, "Áp dụng tại Việt Nam")
for xa, xb in [(C1X + C1W, C2X), (C2X + C2W, C3X), (C3X + C3W, C4X)]:
    arrow(xa, xb, (TOP + BOT) // 2)
out.extend(cols)
for nm, e in [("cot1", c1_end), ("cot2", c2_end), ("cot3", c3_end), ("cot4", c4_end)]:
    check_pad(nm, e, BOT)

# ---------------- dai bang chung: loi ich ----------------
SY = BOT + 8
SX, SW = 30, 1540
TS, TLH, PAD = 17, 20, 5
COLS = [("Nguồn [ID]", 205), ("Thiết kế", 290), ("Kết cục (RZV vs chứng)", 345),
        ("Hiệu quả/ước lượng (KTC 95%)", 352), ("NNT (minh họa)", 182), ("Theo dõi", 130)]
BOLD_COLS = (0, 3)
# Moi o la danh sach dong; cac dong cung hang ngang di cap voi nhau. None = gop vao o ben trai.
ROWS = [
    [["C16 bệnh mạch vành"], ["Hậu kiểm 2 RCT (ZOE-50/70)"], ["Zona: 1/1.003 vs 35/1.055"],
     ["VE 97,0% (82,3–99,9)"], ["≈32 trong 3,7 năm"], ["≈3,7 năm"]],
    [["C16 ĐTĐ"], ["Hậu kiểm 2 RCT (ZOE-50/70)"], ["Zona: 7/2.350 vs 80/2.372"],
     ["VE 91,2% (81,1–96,6)"], ["≈33 trong 3,7 năm"], ["≈3,7 năm"]],
    [["C16 50–59 tuổi"], ["RCT ZOE-50, theo tuổi (nhãn FDA)"], ["Zona: 3/3.492 vs 87/3.525"],
     ["VE 96,6% (89,6–99,3)"], ["≈42 trong 3,2 năm"], ["≈3,2 năm"]],
    [["C18 ZOE-LTFU"], ["Theo dõi dài hạn, so với", "chứng lịch sử (mô hình)"],
     ["Zona năm 5,6–11,4: mọi tuổi · 50–59 tuổi", "Đau sau zona (PHN), năm 5,6–11,4"],
     ["VE 79,8% (73,7–84,6) · 86,7% (75,6–93,4)", "VE 87,5% (64,8–96,8)"], ["–"], ["đến năm 11,4"]],
    [["C19 đời thực, ĐTĐ"], ["Tổng quan, gộp quan sát"], ["Zona ở người ĐTĐ (phân nhóm thăm dò)"],
     ["VE 66,6% (41,8–80,9)"], ["I² ≥75% ở 59% phân tích gộp"], None],
    [["C21 zona → tim", "mạch (Kawai 2025)"], ["Gộp: tự đối chứng", "Gộp: cohort"],
     ["Zona → đột quỵ, tuần 1–3", "Zona → bệnh mạch vành"],
     ["IRR 1,61 (1,41–1,84)", "RR 1,12 (1,08–1,15)"], ["Dữ liệu về bệnh zona,", "không về vắc xin"], None],
    [["C22 RZV vs ZVL"], ["Quan sát, ≥60 tuổi,", "36.460 người mỗi nhóm"],
     ["Tổ hợp tim mạch", "Đột quỵ thiếu máu · STEMI"],
     ["RMTL ratio 0,91 (0,88–0,95)", "0,95 (0,87–1,03) · 0,88 (0,75–1,04): NS"],
     ["Không so với không tiêm;", "tác giả không suy nhân quả"], None],
]
heights = [max(len(c) for c in r if c) * TLH + PAD * 2 - (TLH - TS) + 1 for r in ROWS]
HDR = 26
tbl = []
STITLE = "Lợi ích: bằng chứng chính, đọc từng dòng riêng"
single(tbl, SX + 16, SY + 26, STITLE, 21, 600, bold=True)
single(tbl, SX + 16 + w(STITLE, 21, True) + 12, SY + 26,
       "(khác thiết kế, kết cục, nhóm so sánh: không gộp, không so trực tiếp; NNT thô, không so giữa các dòng)",
       18, SW - 44 - w(STITLE, 21, True), fill=MUTED)
ty = SY + 34
tbl.append(f'<rect x="{SX+10}" y="{ty}" width="{SW-20}" height="{HDR}" fill="{HEAD}"/>')
x = SX + 16
for name, cw in COLS:
    single(tbl, x, ty + 19, name, TS, cw - 10, bold=True)
    x += cw
ry = ty + HDR
for i, (r, rh) in enumerate(zip(ROWS, heights)):
    if i % 2 == 1:
        tbl.append(f'<rect x="{SX+10}" y="{ry}" width="{SW-20}" height="{rh}" fill="{PANEL}"/>')
    x = SX + 16
    for j, (cell, (_, cw)) in enumerate(zip(r, COLS)):
        if cell is None:
            x += cw
            continue
        span = cw
        k2 = j + 1
        while k2 < len(r) and r[k2] is None:
            span += COLS[k2][1]
            k2 += 1
        for k, ln in enumerate(cell):
            single(tbl, x, ry + PAD + TS - 2 + k * TLH, ln, TS, span - 10,
                   bold=(j == 0 and k == 0) or j == 3, fill=MUTED if j == 4 and span > cw else INK,
                   italic=(j == 4 and span > cw))
        x += cw
    ry += rh
tbl.append(f'<line x1="{SX+10}" y1="{ry}" x2="{SX+SW-10}" y2="{ry}" stroke="{LINE}" stroke-width="1"/>')

# ghi chu duoi bang: C23 + an toan
NLH = 21
ny = ry + 22
notes = [
    ("Kết cục tim mạch [C23]:",
     "chưa có RCT hoàn tất về RZV; ít nhất 2 RCT đang tiến hành (NCT07872046, NCT07485283). "
     "Mọi ước lượng tim mạch hiện có là quan sát."),
    ("An toàn, mỗi số một nghiên cứu, không gộp:",
     "GBS, ca dư/1 triệu liều, 42 ngày, người ≥65 tuổi [C3]: Medicare, SCCS có hiệu chỉnh 3 (0,6–5,6), "
     "sau liều 1: 6 (3,4–9,6); SCRI, không hiệu chỉnh 7 (4,4–8,0), sau liều 1: 12 (8,9–13,4); không tăng sau liều 2. "
     "Goud 2021, SCCS [C4]: RR 2,84 (1,53–5,27). "
     "SAE đến 1 năm sau liều 2, hậu kiểm [C17]: bệnh mạch vành 20,4% vs 20,3%, ĐTĐ 15,2% vs 15,4% (RZV vs giả dược). "
     "Phản ứng [C24]: Cochrane (RCT so với giả dược) toàn thân RR 2,23, tại chỗ RR 6,89; hậu mãi (WHO dẫn) 1,17 và 2,75."),
]
for lab, body in notes:
    ny = text_block(tbl, SX + 16, ny, lab, body, TS, SW - 32, NLH) + NLH + 3
last_note = ny - NLH - 3
strip_end = last_note + MIN_PAD + 2
out.append(f'<rect x="{SX}" y="{SY}" width="{SW}" height="{strip_end - SY}" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="1.5"/>')
out.extend(tbl)
check_pad("dai bang chung", last_note, strip_end)

# ---------------- dai ket luan ----------------
BY, BH = strip_end + 6, 64
out.append(f'<rect x="30" y="{BY}" width="1540" height="{BH}" rx="10" fill="{DARK}"/>')
KEY = ["Người 56 tuổi có bệnh mạch vành và đái tháo đường thuộc diện tiêm RZV theo tuổi để phòng zona; lợi ích tim mạch chưa có RCT.",
       "Tiêm khi đã ổn định và cùng người bệnh quyết định, vì tại Việt Nam chưa thấy hướng dẫn và chi phí do người bệnh tự trả."]
for k, ln in enumerate(KEY):
    single(out, 800, BY + 25 + k * 24, ln, 20, 1500, bold=True, fill="#FFFFFF", anchor="middle")
check_pad("dai ket luan", BY + 25 + 24, BY + BH)
footer_y = BY + BH + 19
single(out, 30, footer_y, "Nguồn: bảng kiểm chứng 03-audit.md (12/12/2026). "
       "Bản phục vụ giảng dạy, không phải tư vấn cá nhân.", 17, 1540, fill=MUTED)

svg = (f'<?xml version="1.0" encoding="UTF-8"?>\n'
       f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="{FONT}" role="img" aria-labelledby="t">\n'
       f'<title id="t">Ca nam 56 tuổi có bệnh mạch vành và ĐTĐ típ 2: lợi ích và thời điểm tiêm RZV</title>\n'
       + "\n".join(out) + "\n</svg>\n")
with open(OUT, "w", encoding="utf-8") as f:
    f.write(svg)

print(f"cot: c1={c1_end} c2={c2_end} c3={c3_end} c4={c4_end} BOT={BOT}")
print(f"dai bang chung {SY}-{strip_end}; dai ket luan {BY}-{BY+BH}; chan hinh baseline {footer_y} (H={H})")
print("dem sat vien:", pad_issues if pad_issues else "khong")
print("tran khung:", overflow if overflow else "khong")
if footer_y > FOOT_MAX or overflow or pad_issues:
    print("CANH BAO: vuot chieu cao, tran khung hoac thieu dem")
    sys.exit(1)
