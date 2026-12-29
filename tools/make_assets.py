#!/usr/bin/env python3
"""Generate assets/print.png, assets/demo.gif and assets/logo.svg (PIL)."""
import json, math, os
from PIL import Image, ImageDraw, ImageFont
CFG = json.loads(open(os.path.join(os.path.dirname(__file__), "config.json")).read())
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
ACC, BG, CARD, MUT, TXT = hx(CFG["palette"]), (11, 15, 20), (24, 30, 38), (167, 179, 192), (244, 246, 248)
def fmt(v): return ("%.2f" % v).rstrip("0").rstrip(".")
def scene(d, W, frac):
    lay, x0, y0, x1, y1 = CFG["layout"], 36, 172, W - 36, 330
    d.rounded_rectangle([x0, y0, x1, y1], 26, fill=CARD)
    vals, outs = CFG["result"], CFG["outputs"]
    if lay == "gauge":
        cx, cy, R = W // 2, 242, 56
        d.ellipse([cx-R, cy-R, cx+R, cy+R], outline=(60, 70, 84), width=12)
        d.arc([cx-R, cy-R, cx+R, cy+R], -90, -90 + 320 * frac, fill=ACC, width=12)
        d.text((cx, cy), fmt(vals[0] * frac), font=font(44, True), fill=ACC, anchor="mm")
        d.text((cx, y1 - 24), outs[0][:44], font=font(17), fill=MUT, anchor="mm")
        return
    d.text((x0 + 28, y0 + 22), outs[0][:52], font=font(20), fill=MUT)
    d.text((x0 + 28, y0 + 54), fmt(vals[0] * frac), font=font(72, True), fill=ACC)
    gx = W - 430
    if lay == "mapgrid":
        for i in range(6):
            d.line([gx + i * 68, y0 + 18, gx + i * 68, y1 - 18], fill=(52, 62, 76))
            d.line([gx, y0 + 18 + i * 24, W - 64, y0 + 18 + i * 24], fill=(52, 62, 76))
        for i, (px, py) in enumerate([(0, 30), (90, 80), (180, 40), (260, 105), (330, 60)]):
            if frac * 5 > i: d.ellipse([gx+px-9, y0+py-9, gx+px+9, y0+py+9], fill=ACC)
    elif lay in ("ledger", "journal"):
        for i in range(5):
            yy = y0 + 30 + i * 26
            d.line([gx, yy, W - 80, yy], fill=(52, 62, 76), width=2)
            if frac * 5 > i: d.line([gx, yy - 6, gx + 150 + i * 34, yy - 6], fill=ACC, width=5)
    elif lay == "checklist":
        for i in range(4):
            yy = y0 + 34 + i * 32
            d.rounded_rectangle([gx, yy - 12, gx + 24, yy + 12], 6, outline=ACC, width=3)
            if frac * 4 > i: d.line([gx+5, yy, gx+11, yy+7], fill=ACC, width=4); d.line([gx+11, yy+7, gx+20, yy-8], fill=ACC, width=4)
            d.line([gx + 40, yy, W - 90 - i * 36, yy], fill=MUT, width=5)
    elif lay == "kitgrid":
        for r in range(2):
            for c in range(4):
                tx, ty = gx + c * 92, y0 + 24 + r * 66
                on = frac * 8 > r * 4 + c
                d.rounded_rectangle([tx, ty, tx + 76, ty + 52], 12, fill=ACC if on else (40, 48, 60))
    elif lay == "timetable":
        for r in range(4):
            for c in range(5):
                tx, ty = gx + c * 74, y0 + 20 + r * 32
                on = frac * 20 > r * 5 + c
                d.rounded_rectangle([tx, ty, tx + 62, ty + 24], 6, fill=ACC if on else (40, 48, 60))
    elif lay == "deadline":
        for i in range(6):
            bx = gx + i * 62; bh = (34 + i * 16) * frac
            bh = int(max(bh, 4.0))
            d.rectangle([bx, y1 - 26 - bh, bx + 42, y1 - 26], fill=ACC)
    elif lay == "library":
        for i in range(9):
            bx = gx + i * 42; bh = 74 + (i % 3) * 18
            d.rounded_rectangle([bx, y1 - 30 - bh * frac, bx + 30, y1 - 30], 4, fill=ACC if i % 2 else (90, 110, 140))
        d.line([gx - 8, y1 - 26, W - 56, y1 - 26], fill=MUT, width=4)
    elif lay == "route":
        pts = [(gx, y1 - 40), (gx + 110, y0 + 60), (gx + 220, y1 - 70), (W - 80, y0 + 44)]
        for i in range(3):
            d.line([pts[i], pts[i+1]], fill=ACC, width=5)
        for px, py in pts: d.ellipse([px-11, py-11, px+11, py+11], fill=BG, outline=ACC, width=5)
def frame(W, H, frac):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im, "RGBA")
    for k in range(22):
        r = 34 + k * 30
        d.ellipse([W - r, -r // 2, W + r, r], outline=ACC + (24,))
    d.rounded_rectangle([36, 32, W - 36, 150], 26, fill=CARD)
    d.text((60, 48), "ARA %d - CRYSTAL" % CFG["n"], font=font(20, True), fill=ACC)
    name = CFG["name"]; sz = 38 if len(name) <= 36 else (32 if len(name) <= 44 else 27)
    d.text((60, 78), name, font=font(sz, True), fill=TXT)
    d.text((60, 124), CFG["function"][:82], font=font(19), fill=MUT)
    scene(d, W, frac)
    vals, outs = CFG["result"], CFG["outputs"]; mx = max(abs(v) for v in vals) or 1
    cw = (W - 72 - 36) // 4
    for j in range(4):
        x = 36 + j * (cw + 12)
        d.rounded_rectangle([x, 356, x + cw, 484], 20, fill=CARD)
        d.text((x + 16, 370), outs[j][:26], font=font(16), fill=MUT)
        d.text((x + 16, 404), fmt(vals[j] * frac), font=font(32, True), fill=TXT)
        d.rounded_rectangle([x + 16, 452, x + cw - 16, 462], 5, fill=(50, 58, 68))
        w = int((cw - 32) * min(abs(vals[j]) / mx, 1) * frac)
        d.rounded_rectangle([x + 16, 452, x + 16 + max(w, 4), 462], 5, fill=ACC)
    d.text((36, H - 38), "127.0.0.1:%d - EN/PT/ES - local-first" % CFG["port"], font=font(17), fill=MUT)
    return im
os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
frame(1200, 675, 1.0).resize((820, 460)).save(os.path.join(ROOT, "assets/print.png"))
frames = [frame(1200, 675, 0.15 + 0.85 * k / 7).resize((640, 360)) for k in range(8)]
frames[0].save(os.path.join(ROOT, "assets/demo.gif"), save_all=True, append_images=frames[1:], duration=180, loop=0)
open(os.path.join(ROOT, "assets/logo.svg"), "w").write(CFG["logo_svg"])
print("assets ok", CFG["n"])
