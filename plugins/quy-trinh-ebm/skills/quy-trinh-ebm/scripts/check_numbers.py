# -*- coding: utf-8 -*-
"""Doi chieu moi con so trong 04-answer.md (phan cau tra loi) va chu trong
05-figure.svg voi 03-audit.md; dem so tu; kiem dai ket luan khong neu lieu va
khong co ten thuong mai.

Chay:  python check_numbers.py <thu muc ban>  [--brands Ten1,Ten2,...]
       [--banner "Chu dau cua dai ket luan"]
Mac dinh phan cau tra loi nam giua "## 1. Câu trả lời" va "*Số từ".
Thoat ma 1 neu co so khong thay trong 03 hoac so tu ngoai 150-200.
Kiem tra may chi bao "co mat"; dieu phoi van phai doc lai ngu canh tung so.
"""
import argparse
import os
import re
import sys
import xml.dom.minidom

ap = argparse.ArgumentParser()
ap.add_argument("dir", nargs="?", default=".")
ap.add_argument("--brands", default="[tên thương mại RSVPreF3+AS01E],[tên thương mại RSVpreF],[tên thương mại vắc xin RSV mRNA]",
                help="ten thuong mai can tranh, cach nhau dau phay")
ap.add_argument("--banner", default="",
                help="vai chu dau cua dai ket luan trong SVG (mac dinh: dong chu trang dam dau tien)")
ap.add_argument("--min", type=int, default=150)
ap.add_argument("--max", type=int, default=200)
a = ap.parse_args()

p = lambda f: os.path.join(a.dir, f)
AUDIT = open(p("03-audit.md"), encoding="utf-8").read()
ANSWER = open(p("04-answer.md"), encoding="utf-8").read()
doc = xml.dom.minidom.parse(p("05-figure.svg"))


def node_text(n):
    if n.nodeType == n.TEXT_NODE:
        return n.data
    return "".join(node_text(c) for c in n.childNodes)


texts = doc.getElementsByTagName("text")
FIG = "\n".join(node_text(t) for t in texts)
try:
    body = ANSWER.split("## 1. Câu trả lời")[1].split("*Số từ")[0]
except IndexError:
    sys.exit("Khong tim thay muc '## 1. Câu trả lời' ... '*Số từ' trong 04-answer.md")

NUM = re.compile(r"\d+(?:[.,]\d+)*")


def numbers(text):
    text = re.sub(r"\[C[\d, C]+\]", " ", text)
    text = re.sub(r"\bC\d+\b", " ", text)
    return sorted(set(NUM.findall(text)), key=lambda s: (len(s), s))


def check(name, text):
    nums = numbers(text)
    missing = [n for n in nums if n not in AUDIT]
    print(f"{name}: {len(nums)} so khac nhau; khong thay trong 03: {missing or 'khong'}")
    return missing


m1 = check("04-answer (cau tra loi)", body)
m2 = check("05-figure (chu trong SVG)", FIG)

toks = body.replace("**", "").split()
ids = [t for t in toks if re.search(r"C\d", t)]
print(f"So tu 04: {len(toks)} (khong tinh the ID: {len(toks) - len(ids)}); yeu cau {a.min}-{a.max}")

if a.banner:
    banner = FIG[FIG.find(a.banner):] if a.banner in FIG else ""
else:
    white = [node_text(t) for t in texts if t.getAttribute("fill").upper() in ("#FFFFFF", "#FFF", "WHITE")]
    banner = " ".join(white)
dose = [k for k in ("một liều", "hai liều", "liều nhắc", "mũi") if k in banner]
print("Dai ket luan:", banner[:160] + ("..." if len(banner) > 160 else ""))
print("Dai ket luan neu lieu/lich:", dose or "khong")
brands = [b for b in a.brands.split(",") if b and (b in FIG or b in body)]
print("Ten thuong mai trong 04/05:", brands or "khong")

bad = m1 or m2 or not (a.min <= len(toks) <= a.max)
sys.exit(1 if bad else 0)
