#!/usr/bin/env python3
"""Embed the product screenshot into index.html (base64, no external assets).
Usage: python3 add-screenshot.py            # downloads the Arabic dashboard from staging
       python3 add-screenshot.py file.png   # or use a local PNG/JPG/WebP"""
import base64, pathlib, re, sys, urllib.request

URL = ("https://stg.calaixai.com/_next/image/?url=%2F_next%2Fstatic%2Fmedia%2F"
       "dashboard-preview-ar.e759ab5b.png&w=1920&q=75")
if len(sys.argv) > 1:
    data = pathlib.Path(sys.argv[1]).read_bytes()
else:
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0", "Accept": "image/png"})
    data = urllib.request.urlopen(req, timeout=30).read()

if data.startswith(b"\x89PNG"): mime = "image/png"
elif data.startswith(b"\xff\xd8"): mime = "image/jpeg"
elif data[8:12] == b"WEBP": mime = "image/webp"
else: sys.exit("Not a PNG, JPG or WebP image. index.html was not changed.")

page = pathlib.Path(__file__).with_name("index.html")
img = f'<img alt="لوحة التحكم في Clinova" src="data:{mime};base64,{base64.b64encode(data).decode()}">'
html, n = re.subn(r"<!--SHOT-->.*?<!--/SHOT-->", lambda m: f"<!--SHOT-->{img}<!--/SHOT-->", page.read_text("utf-8"), flags=re.S)
if not n: sys.exit("Screenshot slot not found.")
page.write_text(html.replace('class="shot"', 'class="shot full"'), "utf-8")
print("Screenshot embedded.")
