# -*- coding: utf-8 -*-
"""Nghiệm thu tự động Sách Trí Tuệ bằng Playwright (PC 1366x900 + điện thoại 390x844)."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8099/index.html"
SHOT = ROOT / "BanDongGoi" / "_nghiem_thu"
SHOT.mkdir(parents=True, exist_ok=True)
errors = []

SAMPLE = ("Chương 1: Sức mạnh của thói quen\n" + "Thói quen nhỏ mỗi ngày tạo nên con người chúng ta. Hãy bắt đầu bằng một việc nhỏ và lặp lại đều đặn. " * 12 +
          "\nChương 2: Bình an nội tâm\n" + "Bình an nội tâm đến từ việc chấp nhận hiện tại và sống tỉnh thức. Khi tâm an, thói quen tốt dễ dàng bén rễ. " * 12)

with sync_playwright() as p:
    br = p.chromium.launch()
    for name, vp, mobile in [("pc", {"width": 1366, "height": 900}, False), ("mobile", {"width": 390, "height": 844}, True)]:
        ctx = br.new_context(viewport=vp, is_mobile=mobile, has_touch=mobile, device_scale_factor=2 if mobile else 1)
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errors.append(f"[{name}] {e}"))
        pg.on("console", lambda m: m.type == "error" and errors.append(f"[{name}] console: {m.text}"))
        pg.goto(TARGET, wait_until="networkidle")
        assert pg.locator(".book").count() >= 6, "Thiếu sách tích hợp"
        # Kiểm tra nút Làm mới Tủ Sách & Modal Quản trị Đồng bộ GitHub
        if TARGET.startswith("http"):
            pg.locator("#btnRefreshCloud").click()
            pg.wait_for_timeout(500)
        pg.locator("#btnAdminSync").click()
        pg.wait_for_selector("#mAdmin.on")
        pg.screenshot(path=str(SHOT / f"{name}_0_quantri_dongbo.png"), full_page=False)
        pg.locator("#mAdmin button:has-text('Đóng')").click()
        pg.screenshot(path=str(SHOT / f"{name}_1_tusach.png"), full_page=False)
        pg.locator(".book").first.click()
        for m in (1, 2, 3, 4):
            pg.locator(f".tab[data-m='{m}']").click()
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(SHOT / f"{name}_2_chedo{m}.png"))
        if name == "pc":
            pg.locator(".tab[data-m='2']").click()
            pg.locator("#lv0 input").check()
            pg.locator(".tab[data-m='3']").click()
            pg.locator("textarea[data-i='0']").fill("Nhật ký thử nghiệm tiếng Việt có dấu.")
            pg.wait_for_timeout(600)
            pg.locator(".tab[data-m='4']").click()
            pg.get_by_role("button", name="Bắt đầu lịch ôn").click()
            assert pg.locator(".rv").count() == 4
            # dark mode + cỡ chữ
            pg.locator("#btnDark").click()
            pg.locator("#fsRange").fill("26")
            pg.screenshot(path=str(SHOT / "pc_3_dark_26px.png"))
            pg.locator("#btnDark").click()
            pg.locator("#fsRange").fill("20")
            # nạp sách mới
            pg.locator(".brand").click()
            pg.locator(".add-card").click()
            pg.fill("#inTitle", "Sách Thử Nghiệm")
            pg.fill("#inAuthor", "Jenifer_DoNa")
            pg.fill("#inText", SAMPLE)
            pg.locator("#btnBuild").click()
            pg.wait_for_selector("#vBook:not(.hidden)")
            chaps = pg.locator("details.chap").count()
            assert chaps == 2, f"Chia chương sai: {chaps}"
            pg.screenshot(path=str(SHOT / "pc_4_sach_tu_nap.png"), full_page=True)
            data = pg.evaluate("localStorage.getItem('sachTriTue_v1')")
            assert "Nhật ký thử nghiệm" in data and "Sách Thử Nghiệm" in data
            pg.locator("#btnDelBook").click() if False else None
        else:
            pg.locator(".brand").click()
            pg.locator("button:has-text('Hướng Dẫn')").click()
            pg.screenshot(path=str(SHOT / "mobile_3_huongdan.png"))
            overflow = pg.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1")
            assert not overflow, "Tràn ngang trên điện thoại"
        ctx.close()
    br.close()

print("LOI_JS:", errors if errors else "KHÔNG CÓ")
print("ANH_NGHIEM_THU:", SHOT)
sys.exit(1 if errors else 0)
