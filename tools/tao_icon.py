# -*- coding: utf-8 -*-
"""Vẽ biểu tượng Hoa Sen Vàng Kim trên nền Nâu Be – Đỏ Đô cho ứng dụng Sách Trí Tuệ."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
S = 1024  # vẽ lớn rồi thu nhỏ cho sắc nét


def petal(draw, cx, cy, length, width, angle_deg, fill, outline):
    """Vẽ một cánh sen hình giọt nước xoay quanh gốc (cx, cy)."""
    pts = []
    steps = 60
    for i in range(steps + 1):
        t = i / steps * math.pi
        # đường cong cánh sen: rộng ở giữa, nhọn ở đỉnh
        r = length * (1 - math.cos(t)) / 2
        w = width * math.sin(t) * (1 - 0.35 * (1 - math.cos(t)) / 2)
        pts.append((r, w))
    pts += [(r, -w) for r, w in reversed(pts)]
    a = math.radians(angle_deg)
    out = []
    for r, w in pts:
        x = cx + r * math.sin(a) + w * math.cos(a)
        y = cy - r * math.cos(a) + w * math.sin(a)
        out.append((x, y))
    draw.polygon(out, fill=fill, outline=outline)
    draw.line(out + [out[0]], fill=outline, width=6, joint="curve")


def make_icon():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Nền bo góc gradient Đỏ Đô -> Nâu Be đậm
    bg = Image.new("RGBA", (S, S))
    bd = ImageDraw.Draw(bg)
    for y in range(S):
        t = y / S
        r = int(122 * (1 - t) + 74 * t)
        g = int(30 * (1 - t) + 36 * t)
        b = int(26 * (1 - t) + 18 * t)
        bd.line([(0, y), (S, y)], fill=(r, g, b, 255))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=220, fill=255)
    img.paste(bg, (0, 0), mask)
    # Viền vàng kim kép
    d.rounded_rectangle([34, 34, S - 35, S - 35], radius=190, outline=(198, 147, 75, 255), width=14)
    d.rounded_rectangle([64, 64, S - 65, S - 65], radius=165, outline=(233, 196, 120, 140), width=4)

    # Hào quang
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([262, 170, 762, 670], fill=(255, 214, 130, 110))
    glow = glow.filter(ImageFilter.GaussianBlur(60))
    img = Image.alpha_composite(img, glow)
    d = ImageDraw.Draw(img)

    cx, cy = S // 2, 690
    gold_dark = (138, 88, 28, 255)
    # Cánh ngoài (vàng đậm) -> cánh trong (vàng sáng)
    for ang in (-68, 68):
        petal(d, cx, cy, 330, 95, ang, (176, 120, 46, 255), gold_dark)
    for ang in (-40, 40):
        petal(d, cx, cy, 400, 105, ang, (205, 154, 74, 255), gold_dark)
    for ang in (-15, 15):
        petal(d, cx, cy, 450, 100, ang, (232, 188, 104, 255), gold_dark)
    petal(d, cx, cy, 500, 110, 0, (250, 216, 140, 255), gold_dark)
    # Đài sen & mặt nước
    d.ellipse([cx - 230, cy - 20, cx + 230, cy + 70], fill=(198, 147, 75, 255), outline=gold_dark, width=6)
    for i, w in enumerate((300, 240, 170)):
        y = 820 + i * 42
        d.arc([cx - w, y - 30, cx + w, y + 30], 200, 340, fill=(233, 196, 120, 220 - i * 50), width=10)
    return img


def main():
    icon = make_icon()
    icon.resize((512, 512), Image.LANCZOS).save(ROOT / "icon-512.png")
    icon.resize((192, 192), Image.LANCZOS).save(ROOT / "icon-192.png")
    icon.resize((180, 180), Image.LANCZOS).save(ROOT / "apple-touch-icon.png")
    icon.resize((256, 256), Image.LANCZOS).save(
        ROOT / "app.ico", format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    )
    print("Đã tạo icon-192.png, icon-512.png, apple-touch-icon.png, app.ico")


if __name__ == "__main__":
    main()
