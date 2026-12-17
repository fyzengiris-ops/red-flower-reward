# -*- coding: utf-8 -*-
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import math
import random
import shutil

random.seed(7)

# 所有坐标按 1920×1080 设计，输出时整体放大 S 倍
S = 2


def s(v):
    return int(round(v * S))


def sp(*vals):
    return tuple(v * S for v in vals)


W, H = s(1920), s(1080)
PW = W // 2
ASSETS = Path(r"C:\Users\32697\.cursor\projects\d-A-15\assets")
out = Path(__file__).with_name("december-two-goals-wallpaper.png")
desktop = Path.home() / "Desktop" / "12月两个目标.png"

BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
REG = r"C:\Windows\Fonts\msyh.ttc"


def font(path, size):
    return ImageFont.truetype(path, s(size))


# (图片, 橙色前缀, 白色主文案, 说明)；前缀为空时只显示主文案
items = [
    ("goal-row-work2.jpg", "", "W-MS", "周一至周五"),
    ("goal-row-learn2.jpg", "", "L-DDT", "周二"),
    ("goal-row-speak2.jpg", "", "Practice-S", "周六、周日"),
    ("goal-row-memory.jpg", "", "Learn by heart", "周六周日"),
    ("goal-row-think2.jpg", "", "Thinking", "周六周日"),
]

img = Image.new("RGB", (W, H), "#07090c")
draw = ImageDraw.Draw(img)
for x in range(PW):
    t = x / PW
    draw.line([(x, 0), (x, H)], fill=(int(12 + 8 * t), int(22 + 10 * t), int(18 + 6 * t)))

VP = sp(760, 300)

panel = Image.new("RGB", (PW, H), "#060b16")
pd = ImageDraw.Draw(panel)
for y in range(H):
    t = y / H
    pd.line([(0, y), (PW, y)], fill=(int(6 + 18 * t), int(11 + 12 * t), int(24 + 8 * t)))
panel = panel.convert("RGBA")

glow = Image.new("RGBA", (PW, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r, a in ((380, 30), (220, 60), (100, 130), (40, 220)):
    r *= S
    gd.ellipse((VP[0] - r, VP[1] - r * 0.6, VP[0] + r, VP[1] + r * 0.6), fill=(255, 150, 60, a))
panel = Image.alpha_composite(panel, glow.filter(ImageFilter.GaussianBlur(s(30))))

track = Image.new("RGBA", (PW, H), (0, 0, 0, 0))
td = ImageDraw.Draw(track)
td.polygon([(s(200), H), (PW + s(500), H), (VP[0] + s(10), VP[1] + s(6)), (VP[0] - s(10), VP[1] + s(6))], fill=(140, 44, 28, 110))
for bx in (200, 560, 920, 1280, 1460):
    td.line([(s(bx), H), VP], fill=(255, 232, 210, 120), width=s(3))
panel = Image.alpha_composite(panel, track)

streaks = Image.new("RGBA", (PW, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(streaks)
for _ in range(20):
    ang = random.uniform(math.pi * 0.95, math.pi * 1.5)
    r0 = random.uniform(200, 340) * S
    r1 = r0 + random.uniform(220, 420) * S
    x0, y0 = VP[0] + math.cos(ang) * r0, VP[1] + math.sin(ang) * r0 * 0.7
    x1, y1 = VP[0] + math.cos(ang) * r1, VP[1] + math.sin(ang) * r1 * 0.7
    sd.line([(x0, y0), (x1, y1)], fill=(255, 210, 160, random.randint(60, 120)), width=s(2))
panel = Image.alpha_composite(panel, streaks.filter(ImageFilter.GaussianBlur(s(1))))

chev = Image.new("RGBA", (PW, H), (0, 0, 0, 0))
cd = ImageDraw.Draw(chev)
for cx, cy, c, a in ((640, 232, 30, 110), (700, 266, 42, 170), (780, 300, 56, 240)):
    cx, cy, c = cx * S, cy * S, c * S
    cd.polygon([(cx - c, cy - c * 0.9), (cx, cy), (cx - c, cy + c * 0.9), (cx - c * 0.55, cy)], fill=(255, 170, 70, a))
panel = Image.alpha_composite(panel, chev)

col = Image.new("RGBA", (PW, H), (0, 0, 0, 0))
ImageDraw.Draw(col).rectangle((0, 0, s(620), H), fill=(4, 8, 16, 190))
panel = Image.alpha_composite(panel, col.filter(ImageFilter.GaussianBlur(s(60))))

THUMB = 196
ROW = 206
top = 44
x_img = 70


def thumb(path):
    size = s(THUMB)
    src = Image.open(path).convert("RGB").resize((size, size), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=s(24), fill=255)
    src.putalpha(mask)
    return src


for i, (fname, *_rest) in enumerate(items):
    y = top + i * ROW
    halo = Image.new("RGBA", (PW, H), (0, 0, 0, 0))
    ImageDraw.Draw(halo).rounded_rectangle(sp(x_img - 6, y - 6, x_img + THUMB + 6, y + THUMB + 6), radius=s(30), fill=(255, 138, 61, 120))
    panel = Image.alpha_composite(panel, halo.filter(ImageFilter.GaussianBlur(s(10))))
    ring = Image.new("RGBA", (PW, H), (0, 0, 0, 0))
    ImageDraw.Draw(ring).rounded_rectangle(sp(x_img - 3, y - 3, x_img + THUMB + 3, y + THUMB + 3), radius=s(27), fill=(255, 138, 61, 255))
    panel = Image.alpha_composite(panel, ring)
    panel.alpha_composite(thumb(ASSETS / fname), (s(x_img), s(y)))

img.paste(panel.convert("RGB"), (PW, 0))
draw = ImageDraw.Draw(img)

draw.rectangle((0, 0, s(16), H), fill="#f2c14e")
draw.rectangle((W - s(16), 0, W, H), fill="#ff8a3d")

font_kicker = font(BOLD, 34)
font_item = font(BOLD, 50)
font_verb = font(BOLD, 50)
font_note = font(REG, 27)

draw.text((W // 2, s(50)), "12月", font=font_kicker, fill="#f2c14e", anchor="mm")

font_num = font(BOLD, 330)
font_unit = font(BOLD, 120)
base_y = s(430)
num_w = draw.textlength("95", font=font_num)
unit_w = draw.textlength("斤", font=font_unit)
gap = s(16)
x0 = s(480) - (num_w + gap + unit_w) / 2


def slant(m, k=0.14):
    return m.transform(m.size, Image.AFFINE, (1, k, -k * base_y, 0, 1, 0), resample=Image.BICUBIC)


num_mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(num_mask).text((x0, base_y), "95", font=font_num, fill=255, anchor="ls")
num_mask = slant(num_mask)
unit_mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(unit_mask).text((x0 + num_w + gap, base_y), "斤", font=font_unit, fill=255, anchor="ls")
unit_mask = slant(unit_mask)

base = img.convert("RGBA")
glow_rgb = Image.new("RGBA", (W, H), (255, 160, 40, 255))
glow_rgb.putalpha(num_mask.filter(ImageFilter.GaussianBlur(s(40))).point(lambda v: int(v * 0.75)))
base = Image.alpha_composite(base, glow_rgb)

shadow = Image.new("RGBA", (W, H), (0, 0, 0, 255))
shadow.putalpha(num_mask.point(lambda v: int(v * 0.6)))
base = Image.alpha_composite(base, ImageChops.offset(shadow, s(8), s(10)))

grad = Image.new("RGBA", (W, H))
gd = ImageDraw.Draw(grad)
top_y, bot_y = base_y - s(250), base_y
for yy in range(H):
    t = min(max((yy - top_y) / (bot_y - top_y), 0), 1)
    gd.line((0, yy, W, yy), fill=(255, int(236 - 96 * t), int(150 - 120 * t), 255))
grad.putalpha(num_mask)
base = Image.alpha_composite(base, grad)

unit_layer = Image.new("RGBA", (W, H), (255, 255, 255, 255))
unit_layer.putalpha(unit_mask)
base = Image.alpha_composite(base, unit_layer)

img = base.convert("RGB")
draw = ImageDraw.Draw(img)

font_tag = font(BOLD, 28)
font_plan = font(BOLD, 46)
font_days = font(REG, 27)

draw.line(sp(200, 500, 760, 500), fill="#2e4a3e", width=s(2))

plans = [
    ("早上", "Keep + 拉丁", "周一至周日"),
    ("晚上", "上课", "周一、三、四、五"),
]
for i, (tag, plan, days) in enumerate(plans):
    y = 550 + i * 150
    draw.rounded_rectangle(sp(200, y, 300, y + 52), radius=s(14), fill="#f2c14e")
    draw.text(sp(250, y + 26), tag, font=font_tag, fill="#1a1608", anchor="mm")
    draw.text(sp(330, y + 24), plan, font=font_plan, fill="#ffffff", anchor="lm")
    draw.text(sp(330, y + 80), days, font=font_days, fill="#cfe0d6", anchor="lm")

x_text = PW + s(x_img + THUMB + 30)
for i, (_, verb, label, note) in enumerate(items):
    cy = s(top + i * ROW + THUMB / 2)
    x = x_text
    if verb:
        draw.text((x, cy - s(22)), verb, font=font_verb, fill="#ffb14a", anchor="lm")
        x += draw.textlength(verb, font=font_verb) + s(12)
    draw.text((x, cy - s(22)), label, font=font_item, fill="#ffffff", anchor="lm")
    draw.text((x_text, cy + s(34)), note, font=font_note, fill="#c9d6e8", anchor="lm")

img.save(out, "PNG", optimize=True)
shutil.copyfile(out, desktop)
print(out, img.size)
