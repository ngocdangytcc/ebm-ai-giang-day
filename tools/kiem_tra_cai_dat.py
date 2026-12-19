# -*- coding: utf-8 -*-
"""Kiểm tra máy đã sẵn sàng chạy skill quy-trinh-ebm chưa.
Chạy trong thư mục làm việc định dùng:  python kiem_tra_cai_dat.py
"""
import json, os, pathlib, shutil, subprocess, sys
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
OK, BAD, WARN = "[ĐẠT]  ", "[CHƯA] ", "[LƯU Ý]"
home = pathlib.Path.home(); res = []
def line(tag, msg): res.append(tag); print(tag, msg)

# 1. Skill
sk = home / ".claude" / "skills" / "quy-trinh-ebm" / "SKILL.md"
sk_proj = pathlib.Path.cwd() / ".claude" / "skills" / "quy-trinh-ebm" / "SKILL.md"
sk_pl = next((home / ".claude" / "plugins").glob("**/skills/quy-trinh-ebm/SKILL.md"), None) if (home / ".claude" / "plugins").exists() else None
if sk.exists() or sk_proj.exists() or sk_pl:
    line(OK, f"Đã cài skill: {sk_pl or (sk if sk.exists() else sk_proj)}")
else:
    line(BAD, f"Chưa thấy skill. Cài plugin (README mục 2) hoặc chép thư mục quy-trinh-ebm vào {home / '.claude' / 'skills'}")

# 2. Claude Code
cc = shutil.which("claude")
if cc:
    try: v = subprocess.run([cc, "--version"], capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception: v = "(không đọc được phiên bản)"
    line(OK, f"Claude Code dòng lệnh: {v}")
else:
    line(WARN, "Không thấy lệnh 'claude'. Nếu dùng tab Code trong ứng dụng Claude desktop thì bỏ qua dòng này.")

# 3. Agent Teams
def flag_in(p):
    try: return str(json.loads(p.read_text(encoding="utf-8")).get("env", {}).get("CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS", "")) == "1"
    except Exception: return False
places = [pathlib.Path.cwd() / ".claude" / "settings.json", pathlib.Path.cwd() / ".claude" / "settings.local.json", home / ".claude" / "settings.json"]
hit = [str(p) for p in places if p.exists() and flag_in(p)]
if os.environ.get("CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS") == "1": hit.append("biến môi trường")
if hit: line(OK, "Đã bật Agent Teams: " + "; ".join(hit))
else: line(BAD, "Chưa bật Agent Teams. Chép settings-mau/.claude vào thư mục làm việc (xem hướng dẫn mục 4).")

# 4. Python + Pillow
line(OK if sys.version_info >= (3, 9) else BAD, f"Python {sys.version.split()[0]} (cần ≥ 3.9)")
try:
    import PIL; line(OK, f"Pillow {PIL.__version__} (đo chữ khi dựng hình)")
except ImportError:
    line(WARN, "Chưa có Pillow: hình vẫn dựng được nhưng đo chữ kém chính xác. Cài: python -m pip install pillow")

# 5. Trình duyệt để xuất PNG
cands = [os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
         os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
         os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe"),
         os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
         "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
         "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"] + \
        [shutil.which(n) or "" for n in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge")]
b = next((c for c in cands if c and os.path.isfile(c)), None)
line(OK if b else WARN, f"Trình duyệt xuất PNG: {b}" if b else "Không thấy Chrome/Edge: vẫn có SVG, chỉ không tự xuất PNG.")

print()
if BAD in res: print("KẾT LUẬN: còn mục [CHƯA], sửa xong rồi chạy lại.")
else: print("KẾT LUẬN: sẵn sàng. Mở Claude Code trong thư mục này và gõ yêu cầu chạy quy trình EBM.")
print("Kết nối PubMed/Consensus không kiểm được bằng script: xem hướng dẫn mục 5.")
