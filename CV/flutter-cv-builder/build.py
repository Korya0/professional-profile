#!/usr/bin/env python3
"""Usage: python3 build.py <cv.tex> <output_dir>
Compiles the CV with XeLaTeX and saves it as Mahmoud_Mohamed_Flutter_Developer_CV_DD-MM-YYYY.pdf"""
import os, sys, shutil, subprocess, tempfile
from datetime import datetime
from zoneinfo import ZoneInfo

try:
    import fontawesomefree
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "fontawesomefree"], check=True)
    import fontawesomefree

fa = os.path.join(os.path.dirname(fontawesomefree.__file__), "static", "fontawesomefree", "otfs")
src, out = sys.argv[1], sys.argv[2]
name = "Mahmoud_Mohamed_Flutter_Developer_CV_" + datetime.now(ZoneInfo("Africa/Cairo")).strftime("%d-%m-%Y")
with tempfile.TemporaryDirectory() as tmp:
    tex = os.path.join(tmp, name + ".tex")
    open(tex, "w", encoding="utf-8").write(open(src, encoding="utf-8").read().replace("FAPATH", fa.replace("\\", "/")))
    r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", name + ".tex"], cwd=tmp, capture_output=True, text=True, errors="replace")
    if r.returncode:
        sys.exit(r.stdout[-3000:])
    os.makedirs(out, exist_ok=True)
    pdf = os.path.join(out, name + ".pdf")
    shutil.copy(os.path.join(tmp, name + ".pdf"), pdf)
info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
pages = [l for l in info.splitlines() if l.startswith("Pages")]
print(pdf)
print(pages[0] if pages else "Pages: unknown")
