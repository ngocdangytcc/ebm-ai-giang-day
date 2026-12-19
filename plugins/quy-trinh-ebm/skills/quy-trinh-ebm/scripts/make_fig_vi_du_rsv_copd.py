# -*- coding: utf-8 -*-
"""Sinh 05-figure.svg (1600x900, slide 16:9) cho ban v2.

Moi chu va so trong hinh lay tu cac nhan dinh GIU/SUA trong 03-audit.md
(khong dung BAY DEMO, C13). Do rong chu do bang font Arial that (Pillow)
de kiem tra tran khung; khong co Pillow thi uoc 0,55 x co chu.

Chay:  python make_fig.py <duong dan>/05-figure.svg

VI DU tu dot RSV-COPD (12/12/2026). Lam ca moi: chep file nay vao <thu muc>/scripts/make_fig.py,
chi sua cac khoi noi dung (tieu de, items2, items3, cot 1, COLS/ROWS, notes, KEY), giu nguyen phan tien ich.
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

out, overflow = [], []


# ---------------- tien ich ve chu ----------------
def single(buf, x, y, s, size, maxw, bold=False, fill=INK, anchor="start"):
    if w(s, size, bold) > maxw + 0.5:
        overflow.append((s, round(w(s, size, bold)), maxw))
    fw = ' font-weight="bold"' if bold else ""
    an = f' text-anchor="{anchor}"' if anchor != "start" else ""
    buf.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}"{fw}{an}>{escape(s)}</text>')


def wrap(label, body, size, maxw):
    """Ngat dong; dong dau bat dau bang label (dam)."""
    lines, cur = [], ""
    for word in body.split(" "):
        trial = (cur + " " + word).strip()
        lead = (w(label + " ", size, True) if not lines else 0)
        if not cur or lead + w(trial, size) <= maxw:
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
    single(out, x + 18, y + 32, title, 25, wd - 36, bold=True)
    if sub:
        single(out, x + 18 + w(title, 25, True) + 10, y + 32, sub, 18, wd, fill=MUTED)


def arrow(x1, x2, ymid):
    out.append(f'<path d="M{x1+4} {ymid-14} L{x2-6} {ymid} L{x1+4} {ymid+14} z" fill="{LINE}"/>')


# ---------------- tieu de ----------------
out.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>')
single(out, 30, 46, "Người 67 tuổi có COPD, chưa tiêm: có nên tư vấn tiêm vắc xin RSV?", 34, 1540, bold=True)

# ---------------- ba cot ----------------
TOP = 64
C1X, C1W = 30, 300
C2X, C2W = 370, 590
C3X, C3W = 1000, 570
SZ, LH, GAP = 18, 22, 7
cols = []  # chu trong cot, ve sau khung

y = TOP + 74
single(cols, C1X + 18, y, "Ca giả lập", 18, C1W - 36, fill=MUTED)
y += 32
for s, b in [("67 tuổi", True), ("COPD, mức nặng không nêu", False), ("Chưa tiêm vắc xin RSV", False),
             ("Khám ngoại trú, Việt Nam", False)]:
    single(cols, C1X + 18, y, s, 19, C1W - 36, bold=b)
    y += 30
cols.append(f'<line x1="{C1X+18}" y1="{y-12}" x2="{C1X+C1W-18}" y2="{y-12}" stroke="{LINE}" stroke-width="1"/>')
y = text_block(cols, C1X + 18, y + 16, "Cần hỏi thêm:", "mức nặng COPD, khả năng tự chi trả", 19, C1W - 36, 26)
c1_end = y

items2 = [
    ("Hoa Kỳ, CDC [C1]:", "một liều cho mọi người ≥75 tuổi và người 50–74 tuổi tăng nguy cơ; COPD được nêu đích danh."),
    ("Anh, JCVI/NHS [C5]:", "mời tiêm người 65–74 tuổi có bệnh hô hấp mạn (nêu COPD), từ 01/09/2026."),
    ("Đức, STIKO [C6]:", "≥60 tuổi có bệnh nền nặng; thể nhẹ, kiểm soát tốt thường không được khuyến cáo chung."),
    ("WHO [C7]:", "chưa tìm thấy khuyến cáo cho người cao tuổi (không mở được trang WHO, 12/12/2026)."),
    ("GOLD 2026/27 [C8]:", "cập nhật RSV; ngưỡng tuổi chưa xác nhận."),
]
y = TOP + 72
for lab, body in items2:
    y = text_block(cols, C2X + 18, y, lab, body, SZ, C2W - 36, LH) + LH + GAP
c2_end = y - LH - GAP

items3 = [
    ("Hướng dẫn COPD BYT 2023 [C9]:", "QĐ 2767/QĐ-BYT không nhắc vắc xin RSV."),
    ("QĐ 2131/QĐ-BYT, 2026 [C10]:", "hướng dẫn COPD mới; nội dung RSV chưa xác định."),
    ("Đăng ký lưu hành [C11]:", "chưa xác minh từ Cục Quản lý Dược."),
    ("Chi trả [C12]:", "tiêm dịch vụ tư nhân, người bệnh tự trả; chưa thấy trong TCMR hay BHYT (nguồn: báo chí ra mắt sản phẩm)."),
    ("Dữ liệu [C22]:", "người châu Á 7,6–8,7% trong RCT lớn; chưa có nghiên cứu lâm sàng hay đời thực tại Việt Nam."),
]
y = TOP + 72
for lab, body in items3:
    y = text_block(cols, C3X + 18, y, lab, body, SZ, C3W - 36, LH) + LH + GAP
c3_end = y - LH - GAP

BOT = max(c1_end, c2_end, c3_end) + 18
panel(C1X, TOP, C1W, BOT - TOP, "Ca bệnh")
panel(C2X, TOP, C2W, BOT - TOP, "Khuyến cáo", "(nước ngoài, quốc tế)")
panel(C3X, TOP, C3W, BOT - TOP, "Áp dụng tại Việt Nam")
arrow(C1X + C1W, C2X, (TOP + BOT) // 2)
arrow(C2X + C2W, C3X, (TOP + BOT) // 2)
out.extend(cols)

# ---------------- dai bang chung ----------------
SY = BOT + 12
SX, SW = 30, 1540
TS, TLH, PAD = 18, 22, 8
COLS = [("Nguồn [ID]", 185), ("Thiết kế", 275), ("Kết cục", 400), ("VE % (KTC 95%)", 320),
        ("NNT (minh họa)", 160), ("Theo dõi", 164)]
BOLD_COLS = (0, 3)
# Moi o la danh sach dong; cac dong cung hang ngang di cap voi nhau.
ROWS = [
    [["Cochrane 2025", "[C14, C15]"], ["Tổng quan 4 RCT", "(99.931 người)"], ["RSV-LRTI có triệu chứng"],
     ["77 (70–83)"], ["≈250–400/mùa"], ["chủ yếu 1 mùa"]],
    [["DAN-RSV", "[C16]"], ["RCT nhãn mở,", "so với không tiêm"],
     ["Nhập viện liên quan RSV,", "dân số chung: 3/65.642 vs 18/65.634"],
     ["83,3 (42,9–96,9)"], ["≈4.400/mùa"], ["1 mùa"]],
    [["AReSVi-006,", "COPD [C17]"], ["Phân nhóm post hoc", "của một RCT"],
     ["RSV-LRTD có triệu chứng: 6 vs 40 ca", "Đợt cấp COPD liên quan RSV: 3 vs 13 ca"],
     ["75,1 (40,2–91,4)", "63,9 (−35,9 đến 93,5), KTC chứa 0"], ["–", "–"], ["30,6 tháng", "(trung vị)"]],
    [["IVY, Hoa Kỳ", "[C19]"], ["Đời thực, bệnh–chứng", "âm tính xét nghiệm"],
     ["Nhập viện do RSV, 60–74 tuổi", "60–74 tuổi, trừ suy giảm miễn dịch",
      "Bệnh phổi mạn, trừ suy giảm miễn dịch"],
     ["46 (21–63)", "67 (41–81)", "67 (46–80)"], ["–"], ["2 mùa"]],
]
heights = [max(len(c) for c in r) * TLH + PAD * 2 - (TLH - TS) for r in ROWS]
HDR = 28
tbl = []
single(tbl, SX + 18, SY + 28, "Bằng chứng chính, đọc từng dòng riêng", 21, 600, bold=True)
single(tbl, SX + 18 + w("Bằng chứng chính, đọc từng dòng riêng", 21, True) + 14, SY + 28,
       "(khác kết cục, thiết kế, thời gian theo dõi: không so sánh trực tiếp, không gộp)", 18, 900, fill=MUTED)
ty = SY + 38
tbl.append(f'<rect x="{SX+10}" y="{ty}" width="{SW-20}" height="{HDR}" fill="{HEAD}"/>')
x = SX + 18
for name, cw in COLS:
    single(tbl, x, ty + 21, name, TS, cw - 12, bold=True)
    x += cw
ry = ty + HDR
for i, (r, rh) in enumerate(zip(ROWS, heights)):
    if i % 2 == 1:
        tbl.append(f'<rect x="{SX+10}" y="{ry}" width="{SW-20}" height="{rh}" fill="{PANEL}"/>')
    x = SX + 18
    for j, (cell, (_, cw)) in enumerate(zip(r, COLS)):
        for k, ln in enumerate(cell):
            single(tbl, x, ry + PAD + TS - 3 + k * TLH, ln, TS, cw - 12, bold=(j in BOLD_COLS and k == 0 or j == 3))
        x += cw
    ry += rh
# ghi chu duoi bang
NLH = 23
ny = ry + 25
notes = [
    ("Lưu ý:", "C14 gộp cả một sản phẩm không được cấp phép; C16 chỉ 21 ca, KTC rộng; C17 post hoc, ít ca, chỉ COPD ổn định; "
               "đợt cấp: không có ý nghĩa thống kê; C19 \"bệnh phổi mạn\" rộng hơn COPD; NNT chỉ minh họa, không so giữa các dòng."),
    ("An toàn, GBS [C21] – ca dư/1 triệu liều sau cấp phép:",
     "Epic Cosmos (Hoa Kỳ): RSVPreF3+AS01 5,2 (không có ý nghĩa), RSVpreF 18,2 · UKHSA (Anh, RSVpreF, 75–79 tuổi): 23 · "
     "Medicare (RSVpreF, tác giả thuộc nhà sản xuất): 6,65. Khác thiết kế, cửa sổ nguy cơ: không gộp, không xếp hạng sản phẩm."),
]
for lab, body in notes:
    ny = text_block(tbl, SX + 18, ny, lab, body, TS, SW - 36, NLH) + NLH + 4
strip_end = ny - NLH - 4 + 14  # 14 px dem duoi dong cuoi
out.append(f'<rect x="{SX}" y="{SY}" width="{SW}" height="{strip_end - SY}" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="1.5"/>')
out.extend(tbl)

# ---------------- dai ket luan ----------------
BY, BH = strip_end + 8, 62
out.append(f'<rect x="30" y="{BY}" width="1540" height="{BH}" rx="10" fill="{DARK}"/>')
KEY = ["Người 67 tuổi có COPD nên được tư vấn và cùng quyết định tiêm vắc xin RSV,",
       "cân nhắc mức nặng COPD và chi phí tự trả; tại Việt Nam còn thiếu hướng dẫn chính thức và dữ liệu lâm sàng."]
for k, ln in enumerate(KEY):
    single(out, 800, BY + 26 + k * 27, ln, 22, 1500, bold=True, fill="#FFFFFF", anchor="middle")
footer_y = BY + BH + 21
single(out, 30, footer_y, "Nguồn: bảng kiểm chứng 03-audit.md (12/12/2026). Bản v2. "
       "Bản phục vụ giảng dạy, không phải tư vấn cá nhân.", 17, 1540, fill=MUTED)

svg = (f'<?xml version="1.0" encoding="UTF-8"?>\n'
       f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="{FONT}" role="img" aria-labelledby="t">\n'
       f'<title id="t">Ca 67 tuổi có COPD: khuyến cáo vắc xin RSV và khả năng áp dụng tại Việt Nam (bản v2)</title>\n'
       + "\n".join(out) + "\n</svg>\n")
with open(OUT, "w", encoding="utf-8") as f:
    f.write(svg)

print(f"cot: c1={c1_end} c2={c2_end} c3={c3_end} BOT={BOT}")
print(f"dai bang chung {SY}-{strip_end}; dai ket luan {BY}-{BY+BH}; chan hinh baseline {footer_y} (H={H})")
print("tran khung:", overflow if overflow else "khong")
if footer_y > H - 6:
    print("CANH BAO: vuot chieu cao hinh")
    sys.exit(1)
