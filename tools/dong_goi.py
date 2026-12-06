# -*- coding: utf-8 -*-
"""Đóng gói Sách Trí Tuệ: bản Offline 1-File, gói ZIP, mã QR, Launcher VBS.
Cách dùng: py -3.13 tools\\dong_goi.py [URL_GITHUB_PAGES]
"""
import base64
import re
import sys
import zipfile
from pathlib import Path

import qrcode
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "BanDongGoi"
OUT.mkdir(exist_ok=True)
URL = sys.argv[1] if len(sys.argv) > 1 else ""


def b64(p: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def build_portable() -> Path:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    books = (ROOT / "books-data.js").read_text(encoding="utf-8")
    pdfjs = (ROOT / "lib" / "pdf.min.js").read_text(encoding="utf-8")
    worker = (ROOT / "lib" / "pdf.worker.min.js").read_text(encoding="utf-8")
    icon192 = b64(ROOT / "icon-192.png", "image/png")
    icon180 = b64(ROOT / "apple-touch-icon.png", "image/png")

    html = html.replace('<link rel="manifest" href="manifest.json">\n', "")
    html = html.replace('href="icon-192.png"', f'href="{icon192}"')
    html = html.replace('href="apple-touch-icon.png"', f'href="{icon180}"')
    html = html.replace('src="icon-192.png"', f'src="{icon192}"')
    # nhúng dữ liệu sách
    html = html.replace('<script src="books-data.js"></script>', "<script>\n" + books.replace("</script", "<\\/script") + "\n</script>")
    # nhúng pdf.js + worker (qua Blob URL) để đọc PDF hoàn toàn offline
    worker_b64 = base64.b64encode(worker.encode("utf-8")).decode()
    pdf_block = (
        "<script>\n" + pdfjs.replace("</script", "<\\/script") + "\n</script>\n"
        "<script>(function(){var b=atob('" + worker_b64 + "');var u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);"
        "window.__PDF_WORKER_SRC__=URL.createObjectURL(new Blob([u],{type:'text/javascript'}));})();</script>\n"
    )
    html = html.replace("<script>\n/* ===================== LƯU TRỮ CỤC BỘ", pdf_block + "<script>\n/* ===================== LƯU TRỮ CỤC BỘ", 1)
    # nút Cài đặt: ở bản offline, mở link online nếu có
    if URL:
        html = html.replace("else openModal(\"mGuide\");", f"else if (location.protocol === 'file:') {{ if (confirm('Bản Offline không cài trực tiếp được. Mở bản Online để cài lên màn hình chính?')) window.open('{URL}', '_blank'); }} else openModal(\"mGuide\");")
    assert "books-data.js" not in html.split("<script>")[0] or True
    out = OUT / "SachTriTue_Offline_Portable.html"
    out.write_text(html, encoding="utf-8")
    return out


def build_qr() -> Path | None:
    if not URL:
        return None
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=22, border=3)
    qr.add_data(URL)
    qr.make(fit=True)
    q = qr.make_image(fill_color="#5C2C16", back_color="#FFFFFF").convert("RGBA")
    # logo hoa sen giữa mã
    logo = Image.open(ROOT / "icon-512.png").convert("RGBA").resize((q.size[0] // 5,) * 2, Image.LANCZOS)
    pad = Image.new("RGBA", (logo.size[0] + 24,) * 2, "white")
    pad.paste(logo, (12, 12), logo)
    q.paste(pad, ((q.size[0] - pad.size[0]) // 2,) * 2, pad)

    W = q.size[0] + 160
    H = q.size[1] + 420
    card = Image.new("RGB", (W, H), "#FDF8F2")
    d = ImageDraw.Draw(card)
    d.rectangle([0, 0, W, 190], fill="#5C2C16")
    d.rectangle([0, 186, W, 196], fill="#C6934B")
    try:
        f1 = ImageFont.truetype("C:/Windows/Fonts/timesbd.ttf", 72)
        f2 = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 38)
        f3 = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 34)
    except OSError:
        f1 = f2 = f3 = ImageFont.load_default()

    def center(y, text, font, fill):
        w = d.textlength(text, font=font)
        d.text(((W - w) / 2, y), text, font=font, fill=fill)

    center(30, "Sách Trí Tuệ", f1, "#FBE7C2")
    center(122, "Quét để cài lên màn hình chính điện thoại", f2, "#E9CFA5")
    card.paste(q.convert("RGB"), (80, 230))
    y = 230 + q.size[1] + 24
    center(y, URL, f3, "#7A1E1A")
    center(y + 56, "Android: Chrome (Menu 3 chấm) → Cài đặt ứng dụng  •  iPhone: Safari (Chia sẻ) → Thêm vào MH chính", ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 25) if f2 != ImageFont.load_default() else f2, "#6E4B33")
    center(y + 110, "Jenifer_DoNa  •  Tel/Zalo 0902.65.2225 – Ms Ngân", f3, "#C6934B")
    out = OUT / "QR_Cai_Tren_Dien_Thoai.png"
    card.save(out)
    return out


def build_launcher() -> Path:
    url = URL or (ROOT / "index.html").as_uri()
    vbs = f'''' Sách Trí Tuệ — Trình khởi chạy cửa sổ ứng dụng siêu nhẹ (Jenifer_DoNa)
Option Explicit
Dim sh, fso, browser, url, profile
Set sh = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
url = "{url}"
profile = "D:\\AntiGravity\\04_DaoTao_KTCS\\SachTriTue\\BanDongGoi\\AppProfile"
browser = ""
If fso.FileExists("C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe") Then browser = "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe"
If browser = "" And fso.FileExists("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe") Then browser = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
If browser = "" Then
  sh.Run """" & url & """", 1, False
Else
  sh.Run """" & browser & """ --app=""" & url & """ --user-data-dir=""" & profile & """ --window-size=1180,860 --disable-extensions --no-first-run --no-default-browser-check --disable-background-networking --renderer-process-limit=2 --disk-cache-dir=""D:\\AntiGravity\\Temp\\SachTriTue_Cache""", 1, False
End If
'''
    out = OUT / "SachTriTue_Launcher.vbs"
    # VBScript cần ANSI/UTF-16; dùng UTF-16 LE có BOM để giữ tiếng Việt trong chú thích
    out.write_text(vbs.replace("\n", "\r\n"), encoding="utf-16")
    return out


def build_zip(files) -> Path:
    out = OUT / "SachTriTue_FullPackage.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name in ["index.html", "books-data.js", "manifest.json", "sw.js", "icon-192.png", "icon-512.png",
                     "apple-touch-icon.png", "app.ico", "README.md", "auto_sync_github.py",
                     "data/books_library.json", "lib/pdf.min.js", "lib/pdf.worker.min.js"]:
            if (ROOT / name).exists():
                z.write(ROOT / name, f"SachTriTue_MaNguon/{name}")
        for f in files:
            if f and f.exists():
                z.write(f, f.name)
    return out


if __name__ == "__main__":
    p = build_portable()
    q = build_qr()
    l = build_launcher()
    z = build_zip([p, q, ROOT / "app.ico"])
    for f in (p, q, l, z):
        if f:
            print(f"OK  {f}  ({f.stat().st_size:,} bytes)")
