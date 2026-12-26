"""Generate 1280x640 GitHub Social Preview banner for GPT Dragon Cursors."""

import math
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW_DIR = os.path.join(ROOT, "build", "frames_preview")
ASSETS_DIR = os.path.join(ROOT, "build", "assets")
OUT_PNG = os.path.join(ROOT, "docs", "social_preview.png")


def load_font(size: int, bold: bool = False):
    for p in [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\simhei.ttf",
    ]:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def add_glow(base, cx, cy, r, col):
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    return Image.alpha_composite(base, lay.filter(ImageFilter.GaussianBlur(r * 0.65)))


def main() -> None:
    W, H = 1280, 640
    canvas = Image.new("RGBA", (W, H), (22, 18, 46, 255))
    draw = ImageDraw.Draw(canvas)
    for y in range(H):
        t = y / float(H)
        draw.line([(0, y), (W, y)], fill=(int(22 + t * 24), int(18 + t * 20), int(46 + t * 48), 255))

    canvas = add_glow(canvas, 220, 120, 240, (196, 178, 255, 52))
    canvas = add_glow(canvas, 1080, 180, 260, (154, 134, 246, 48))
    canvas = add_glow(canvas, 760, 560, 260, (132, 206, 255, 36))
    canvas = add_glow(canvas, 240, 550, 180, (230, 224, 255, 30))
    draw = ImageDraw.Draw(canvas)

    draw.rounded_rectangle((18, 18, W - 18, H - 18), radius=24, outline=(204, 192, 252, 120), width=2)
    for x in range(18, W - 18):
        t = (x - 18) / float(W - 36)
        r = int(236 - t * 62)
        g = int(230 - t * 50)
        b = int(255)
        draw.line([(x, 18), (x, 22)], fill=(r, g, b, 220))

    def star(cx, cy, rad, fill):
        pts = [(cx + (rad if i % 2 == 0 else rad * 0.28) * math.sin(i * math.pi / 4),
                cy - (rad if i % 2 == 0 else rad * 0.28) * math.cos(i * math.pi / 4)) for i in range(8)]
        draw.polygon(pts, fill=fill)

    star(608, 92, 15, (232, 224, 255, 220))
    star(645, 558, 12, (194, 176, 255, 215))
    star(86, 542, 10, (164, 222, 255, 200))
    star(1206, 74, 11, (242, 238, 255, 210))

    f_title = load_font(54, bold=True)
    f_ver = load_font(20, bold=True)
    f_sub = load_font(24)
    f_sub2 = load_font(19)
    f_chip = load_font(17, bold=True)
    f_url = load_font(18)

    mp = os.path.join(ASSETS_DIR, "busy_happy_idle.png")
    if os.path.exists(mp):
        canvas = add_glow(canvas, 134, 138, 78, (206, 190, 255, 72))
        canvas.alpha_composite(Image.open(mp).convert("RGBA").resize((132, 132), Image.Resampling.LANCZOS), (68, 72))
        draw = ImageDraw.Draw(canvas)

    draw.rounded_rectangle((222, 108, 326, 144), radius=18, fill=(214, 202, 255, 255))
    draw.text((242, 112), "v1.2.1", font=f_ver, fill=(32, 24, 64, 255))
    draw.rounded_rectangle((340, 108, 548, 144), radius=18, fill=(42, 32, 78, 220), outline=(214, 202, 255, 180), width=1)
    draw.text((362, 112), "Windows 11 / 10", font=f_ver, fill=(244, 240, 255, 255))

    draw.text((70, 224), "GPT Dragon", font=f_title, fill=(255, 255, 255, 255))
    draw.text((70, 290), "Cursors", font=f_title, fill=(196, 178, 255, 255))
    draw.text((72, 372), "圣白龙娘 · 全 17 状态 4K 鼠标指针套装", font=f_sub, fill=(238, 232, 255, 255))
    draw.text((72, 408), "Pearl White Dragon HiDPI Cursor Pack (32–128px)", font=f_sub2, fill=(198, 188, 238, 255))

    chips = [
        ("17 全状态 · 4K 超清", (74, 466, 290, 508), (44, 34, 82, 235), (214, 202, 255, 190)),
        ("圣白龙晶 + 星雾紫晶", (306, 466, 548, 508), (54, 40, 98, 235), (186, 166, 255, 190)),
        ("三套尺寸自由切换", (74, 520, 290, 562), (44, 34, 82, 235), (206, 196, 255, 190)),
        ("在线试玩 · 复制 CSS", (306, 520, 548, 562), (44, 34, 82, 235), (162, 214, 255, 190)),
    ]
    for lbl, box, bg, bd in chips:
        draw.rounded_rectangle(box, radius=12, fill=bg, outline=bd, width=2)
        draw.text((box[0] + 18, box[1] + 9), lbl, font=f_chip, fill=(250, 248, 255, 255))

    draw.text((74, 584), "github.com/xxwl12122/gpt-dragon-cursors", font=f_url, fill=(214, 204, 248, 220))

    draw.rounded_rectangle((608, 108, 1212, 542), radius=24, fill=(36, 28, 70, 220), outline=(188, 172, 246, 135), width=2)
    draw.text((642, 132), "Sacred Pearl & Amethyst  ·  Dark / Light High Contrast", font=f_sub2, fill=(236, 230, 255, 230))

    featured = [
        ("01_normal.png", "常规", False), ("02_help.png", "帮助", False),
        ("03_working_f03.png", "后台", False), ("04_busy_f10.png", "加载", True),
        ("06_text.png", "文本", True), ("08_unavailable.png", "不可用", False),
        ("15_link_f00.png", "链接", False), ("16_pin.png", "位置", True),
    ]
    tw, th, gx, gy, sx, sy = 122, 146, 18, 20, 640, 178
    f_tile = load_font(15, bold=True)
    for i, (fn, lbl, is_light) in enumerate(featured):
        r, c = divmod(i, 4)
        x0, y0 = sx + c * (tw + gx), sy + r * (th + gy)
        bg = (248, 246, 255, 255) if is_light else (22, 16, 44, 255)
        bd = (208, 198, 240, 255) if is_light else (96, 82, 158, 255)
        tc = (44, 34, 84, 255) if is_light else (238, 232, 255, 255)
        draw.rounded_rectangle((x0, y0, x0 + tw, y0 + th), radius=16, fill=bg, outline=bd, width=2)
        p = os.path.join(PREVIEW_DIR, fn)
        if os.path.exists(p):
            canvas.alpha_composite(Image.open(p).convert("RGBA").resize((96, 96), Image.Resampling.LANCZOS), (x0 + 13, y0 + 10))
        lw = draw.textbbox((0, 0), lbl, font=f_tile)[2]
        draw.text((x0 + (tw - lw) // 2, y0 + 114), lbl, font=f_tile, fill=tc)

    pill_box = (660, 558, 1162, 598)
    draw.rounded_rectangle(pill_box, radius=20, fill=(44, 34, 82, 220), outline=(214, 202, 255, 140), width=1)
    pt = "14 Static .cur  +  4 Animated .ani  ·  CC BY-NC-SA 4.0"
    pw = draw.textbbox((0, 0), pt, font=f_chip)[2]
    draw.text((pill_box[0] + (pill_box[2] - pill_box[0] - pw) // 2, 567), pt, font=f_chip, fill=(246, 242, 255, 255))

    canvas.convert("RGB").save(OUT_PNG, quality=95)
    print(f"Saved Social Preview: {OUT_PNG} ({os.path.getsize(OUT_PNG)/1024:.1f} KB)")


if __name__ == "__main__":
    main()
