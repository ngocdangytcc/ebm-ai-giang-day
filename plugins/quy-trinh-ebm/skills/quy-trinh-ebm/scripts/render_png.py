# -*- coding: utf-8 -*-
"""Dựng lại hình 05 (SVG) bằng script rồi xuất PNG bằng Chrome/Edge/Chromium không giao diện.
Chạy được trên Windows, macOS, Linux.

  python render_png.py <thư mục bản> [--script <make_fig.py>] [--no-build]

Mặc định script = <thư mục>/scripts/make_fig.py. --no-build: chỉ xuất PNG từ 05-figure.svg có sẵn.
"""
import argparse, os, pathlib, shutil, subprocess, sys, time, xml.dom.minidom

ap = argparse.ArgumentParser()
ap.add_argument("dir"); ap.add_argument("--script", default=""); ap.add_argument("--no-build", action="store_true")
a = ap.parse_args()
d = pathlib.Path(a.dir).resolve(); svg = d / "05-figure.svg"; png = d / "05-figure-preview.png"
script = pathlib.Path(a.script) if a.script else d / "scripts" / "make_fig.py"

if not a.no_build:
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    if subprocess.run([sys.executable, str(script), str(svg)], env=env).returncode != 0:
        sys.exit("Script dựng hình báo lỗi (tràn khung hoặc vượt chiều cao)")
xml.dom.minidom.parse(str(svg)); print("XML OK")

cands = [
    os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
    os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
    os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe"),
    os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
    os.path.expandvars(r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
] + [shutil.which(n) or "" for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge")]
browser = next((c for c in cands if c and os.path.isfile(c)), None)
if not browser:
    sys.exit("Không tìm thấy Chrome/Edge/Chromium để xuất PNG. Mở 05-figure.svg bằng trình duyệt và chụp màn hình thay thế.")

before = png.stat().st_mtime if png.exists() else 0
subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1600,900",
                f"--screenshot={png}", svg.as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for _ in range(30):  # trình duyệt có thể ghi tệp chậm hơn lúc lệnh trả về
    if png.exists() and png.stat().st_mtime > before: break
    time.sleep(0.5)
else:
    sys.exit("Chưa thấy PNG mới sau 15 giây")
print("Đã xuất:", png)
