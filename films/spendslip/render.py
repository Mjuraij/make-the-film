# SpendSlip promo renderer: colourful animated scenes, PIL + NumPy, piped to ffmpeg.
# usage: python3 render.py <first_frame> <last_frame_exclusive> <out.mp4> [--still t1,t2,...]
import math, random, subprocess, sys
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from timeline import TL, FPS, W, H, TRANS, NFRAMES

FD = "/usr/share/fonts/opentype/inter/"
def font(name, size): return _font(name, size)
@lru_cache(None)
def _font(name, size): return ImageFont.truetype(FD + name + ".otf", size)

def hexrgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in_out(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def ease_back(x, s=1.7):
    x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1

def with_alpha(img, a):
    if a >= 0.999: return img
    im = img.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * max(0, a)))); return im

def paste(canvas, sprite, x, y, a=1.0, scale=1.0, center=False):
    if a <= 0.003: return
    if abs(scale - 1) > 0.004:
        sw, sh = max(1, int(sprite.width * scale)), max(1, int(sprite.height * scale))
        sprite = sprite.resize((sw, sh), Image.BICUBIC)
    if center: x, y = x - sprite.width / 2, y - sprite.height / 2
    sprite = with_alpha(sprite, a)
    x, y = int(round(x)), int(round(y))
    sx0, sy0 = max(0, -x), max(0, -y)
    sx1, sy1 = min(sprite.width, W - x), min(sprite.height, H - y)
    if sx1 <= sx0 or sy1 <= sy0: return
    canvas.alpha_composite(sprite, (x + sx0, y + sy0), (sx0, sy0, sx1, sy1))

# ---------------------------------------------------------------- background
GW, GH = 480, 270
_yy, _xx = np.mgrid[0:GH, 0:GW].astype(np.float32)
_diag = ((_xx / GW) * 0.6 + (_yy / GH) * 0.4)[..., None]
rng0 = np.random.default_rng(7)
GRAIN = rng0.normal(0, 1.6, (H, W, 1)).astype(np.float32)

def lighten(c, k): return tuple(v + (255 - v) * k for v in c)

def background(sc, t):
    c1, c2, ac = (np.array(hexrgb(c), np.float32) for c in sc["colors"])
    img = c1 * (1 - _diag) + c2 * _diag
    blobs = [
        (0.18 + 0.08 * math.sin(t * 0.35), 0.25 + 0.10 * math.cos(t * 0.28), 0.42, np.array(lighten(c2, 0.25)), 0.55),
        (0.85 + 0.06 * math.cos(t * 0.31), 0.80 + 0.08 * math.sin(t * 0.4), 0.45, np.array(lighten(c1, 0.15)), 0.55),
        (0.62 + 0.12 * math.sin(t * 0.22 + 1), 0.15 + 0.07 * math.sin(t * 0.5), 0.30, ac, 0.28),
        (0.30 + 0.10 * math.cos(t * 0.27 + 2), 0.95, 0.35, np.array(lighten(c2, 0.4)), 0.30),
    ]
    for bx, by, r, col, k in blobs:
        d2 = ((_xx / GW - bx) * 1.78) ** 2 + (_yy / GH - by) ** 2
        w = (np.exp(-d2 / (r * r)) * k)[..., None]
        img = img + (col.astype(np.float32) - img) * w
    big = np.asarray(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32)
    big += GRAIN
    return Image.fromarray(np.clip(big, 0, 255).astype(np.uint8)).convert("RGBA")

def decor(canvas, sc, t):
    rnd = random.Random(sc["id"])
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for i in range(16):
        x0 = rnd.uniform(0, W); speed = rnd.uniform(14, 40); size = rnd.uniform(10, 46)
        y = (rnd.uniform(0, H + 200) - t * speed) % (H + 200) - 100
        x = x0 + 30 * math.sin(t * rnd.uniform(0.3, 0.8) + i)
        a = int(rnd.uniform(40, 95)); kind = rnd.randint(0, 2)
        if kind == 0: d.ellipse([x - size, y - size, x + size, y + size], outline=(255, 255, 255, a), width=4)
        elif kind == 1: d.ellipse([x - size / 3, y - size / 3, x + size / 3, y + size / 3], fill=(255, 255, 255, a))
        else:
            s = size * 0.6; d.rounded_rectangle([x - s, y - s, x + s, y + s], radius=s * 0.35, outline=(255, 255, 255, a), width=4)
    canvas.alpha_composite(ov)

# ---------------------------------------------------------------- phone
SCALE = 1.12
SW, SH = int(343 * SCALE), int(738 * SCALE)
BZ = 15; PR = 58
PW, PH = SW + 2 * BZ, SH + 2 * BZ
PHONE_CX, PHONE_TOP = 520, 42

@lru_cache(None)
def screen_img(name):
    return Image.open(f"assets/screens/{name}.png").convert("RGB").resize((SW, SH), Image.LANCZOS)

@lru_cache(None)
def screen_mask():
    m = Image.new("L", (SW * 4, SH * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, SW * 4 - 1, SH * 4 - 1], radius=(PR - BZ) * 4, fill=255)
    return m.resize((SW, SH), Image.LANCZOS)

@lru_cache(None)
def bezel():
    s = 4; b = Image.new("RGBA", (PW * s, PH * s), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.rounded_rectangle([0, 0, PW * s - 1, PH * s - 1], radius=PR * s, fill=(18, 18, 26, 255))
    d.rounded_rectangle([3 * s, 3 * s, PW * s - 3 * s, PH * s - 3 * s], radius=(PR - 3) * s, outline=(70, 70, 90, 255), width=2 * s)
    return b.resize((PW, PH), Image.LANCZOS)

@lru_cache(None)
def shadow():
    pad = 90; im = Image.new("RGBA", (PW + 2 * pad, PH + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([pad, pad, pad + PW, pad + PH], radius=PR, fill=(10, 0, 40, 120))
    return im.filter(ImageFilter.GaussianBlur(34)), pad

_phone_cache = {}
def phone(screens, t, lines):
    """screens: [(name, line_idx)], returns RGBA phone for local time t (with push transitions)."""
    times = [(n, lines[i][0] - 0.25 if i > 0 else -99) for n, i in screens]
    cur = 0
    for k, (_, ts) in enumerate(times):
        if t >= ts: cur = k
    p = 1.0
    if cur > 0: p = ease_in_out((t - times[cur][1]) / 0.5)
    key = (times[cur][0], times[cur - 1][0] if cur > 0 else None, round(p, 3))
    if key in _phone_cache: return _phone_cache[key]
    scr = Image.new("RGB", (SW, SH))
    if p >= 1 or cur == 0: scr.paste(screen_img(times[cur][0]))
    else:
        off = int(SW * p)
        scr.paste(screen_img(times[cur - 1][0]), (-off, 0)); scr.paste(screen_img(times[cur][0]), (SW - off, 0))
    ph = bezel().copy(); ph.paste(scr, (BZ, BZ), screen_mask())
    if len(_phone_cache) > 40: _phone_cache.clear()
    _phone_cache[key] = ph
    return ph

def draw_phone(canvas, screens, t, lines, cx=PHONE_CX, top=PHONE_TOP):
    e = ease_back((t - 0.05) / 0.85, 1.2); a = clamp((t - 0.05) / 0.3)
    if a <= 0: return
    dy = (1 - e) * 760 + 9 * math.sin(t * 1.6)
    ang = (1 - ease_out((t - 0.05) / 0.9)) * -9 + 1.2 * math.sin(t * 0.9)
    ph = phone(screens, t, lines)
    sh, pad = shadow()
    paste(canvas, sh, cx - PW / 2 - pad + 26, top + dy - pad + 34, a)
    if abs(ang) > 0.05: ph = ph.rotate(ang, Image.BICUBIC, expand=True)
    paste(canvas, ph, cx - ph.width / 2, top + dy + PH / 2 - ph.height / 2, a)

# ---------------------------------------------------------------- text sprites
@lru_cache(None)
def text_sprite(text, fname, size, color=(255, 255, 255), shadow_a=90, track=0):
    f = font(fname, size)
    if track:
        widths = [f.getlength(ch) + track for ch in text]; tw = int(sum(widths))
    else: tw = int(f.getlength(text))
    asc, desc = f.getmetrics(); th = asc + desc
    pad = 24
    im = Image.new("RGBA", (tw + 2 * pad, th + 2 * pad), (0, 0, 0, 0))
    def draw(dr, fill):
        if track:
            x = pad
            for ch, w_ in zip(text, widths): dr.text((x, pad), ch, font=f, fill=fill); x += w_
        else: dr.text((pad, pad), text, font=f, fill=fill)
    if shadow_a:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); draw(ImageDraw.Draw(sh), (20, 0, 50, shadow_a))
        sh = sh.filter(ImageFilter.GaussianBlur(max(3, size // 14)))
        im.alpha_composite(sh, (0, max(2, size // 22)))
    draw(ImageDraw.Draw(im), color + (255,))
    return im, pad

@lru_cache(None)
def pill(text, bg, fg, fname="Inter-Bold", size=30, padx=22, h=52):
    f = font(fname, size); tw = f.getlength(text)
    s = 3; w = int(tw + 2 * padx)
    im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * s - 1, h * s - 1], radius=h * s // 2, fill=bg)
    im = im.resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
    asc, desc = f.getmetrics()
    d.text((padx, (h - (asc + desc)) / 2), text, font=f, fill=fg)
    return im

@lru_cache(None)
def bullet_card(text, check_col):
    w, h = 800, 86; s = 3
    im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * s - 1, h * s - 1], radius=26 * s, fill=(255, 255, 255, 246))
    cx, cy, r = 46 * s, h * s // 2, 21 * s
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=check_col)
    d.line([(cx - 9 * s, cy + 1 * s), (cx - 2 * s, cy + 8 * s), (cx + 10 * s, cy - 7 * s)], fill=(255, 255, 255), width=5 * s, joint="curve")
    im = im.resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
    f = font("Inter-SemiBold", 34); asc, desc = f.getmetrics()
    d.text((86, (h - asc - desc) / 2), text, font=f, fill=(28, 24, 58))
    sh = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 36, 30 + w, 36 + h], radius=26, fill=(20, 0, 60, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(14)); sh.alpha_composite(im, (30, 30))
    return sh

def wrap(text, f, maxw):
    words = text.split(); lines = [""]
    for w_ in words:
        trial = (lines[-1] + " " + w_).strip()
        if f.getlength(trial) <= maxw: lines[-1] = trial
        else: lines.append(w_)
    return lines

@lru_cache(None)
def subtitle_sprite(text):
    f = font("Inter-Medium", 38); ls = wrap(text, f, 1500)
    asc, desc = f.getmetrics(); lh = asc + desc + 6
    tw = int(max(f.getlength(l) for l in ls)); w, h = tw + 64, lh * len(ls) + 30
    im = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], radius=36, fill=(12, 8, 32, 150))
    im = im.resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
    for i, l in enumerate(ls):
        d.text(((w - f.getlength(l)) / 2, 14 + i * lh), l, font=f, fill=(255, 255, 255))
    return im

def draw_subtitles(canvas, sc, lines, t):
    for i, (a0, a1) in enumerate(lines):
        if a0 - 0.15 <= t <= a1 + 0.35:
            a = min(clamp((t - a0 + 0.15) / 0.18), clamp((a1 + 0.35 - t) / 0.18))
            sp = subtitle_sprite(sc["lines"][i].replace("  ", " "))
            paste(canvas, sp, W / 2 - sp.width / 2, 1048 - sp.height + (1 - a) * 10, a)

# ---------------------------------------------------------------- feature scene
TX = 960
def feature(canvas, sc, t, lines):
    c1 = hexrgb(sc["colors"][0]); ac = hexrgb(sc["colors"][2])
    draw_phone(canvas, sc["screens"], t, lines)
    # number pill + kicker
    a = ease_out((t - 0.25) / 0.45)
    np_ = pill(sc["num"], ac + (255,), (20, 16, 50), "Inter-ExtraBold", 30, 20, 54)
    paste(canvas, np_, TX - 30 * (1 - a), 150, a)
    ks, kp = text_sprite(sc["kicker"], "Inter-Bold", 28, (255, 255, 255), 70, track=3)
    paste(canvas, ks, TX + np_.width + 18 - kp - 30 * (1 - a), 150 + 27 - ks.height / 2, a * 0.95)
    # title lines
    y = 225
    for k, ln in enumerate(sc["title"].split("\n")):
        e = ease_out((t - 0.35 - 0.12 * k) / 0.55)
        ts, tp = text_sprite(ln, "Inter-ExtraBold", 100, (255, 255, 255), 110)
        paste(canvas, ts, TX - tp, y - tp + (1 - e) * 50, e)
        y += 112
    # underline accent
    e = ease_out((t - 0.7) / 0.6)
    if e > 0:
        d = ImageDraw.Draw(canvas); d.rounded_rectangle([TX, y + 14, TX + 10 + 150 * e, y + 24], radius=5, fill=ac + (255,))
    y += 70
    for k, (txt, li) in enumerate(sc["bullets"]):
        t0 = lines[li][0] + 0.1 + 0.35 * sum(1 for b in sc["bullets"][:k] if b[1] == li)
        e = ease_back((t - t0) / 0.5, 1.4); a = clamp((t - t0) / 0.25)
        bc = bullet_card(txt, c1 + (255,))
        paste(canvas, bc, TX - 30 + (1 - e) * 60, y - 30, a)
        y += 102
    draw_subtitles(canvas, sc, lines, t)

# ---------------------------------------------------------------- intro / outro
@lru_cache(None)
def wordmark(width, color=(255, 255, 255)):
    al = Image.open("assets/wordmark_alpha.png")
    al = al.resize((width, int(al.height * width / al.width)), Image.LANCZOS)
    im = Image.new("RGBA", al.size, color + (0,)); im.putalpha(al)
    pad = 30; out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (30, 0, 60, 0)); sh.putalpha(Image.new("L", out.size, 0))
    sha = Image.new("L", out.size, 0); sha.paste(al.point(lambda v: v * 0.45), (pad, pad + 8))
    sh.putalpha(sha.filter(ImageFilter.GaussianBlur(12)))
    out.alpha_composite(sh); out.alpha_composite(im, (pad, pad))
    return out

CHIPS = [("KFC", "-AED 45.00", "#FF7A59"), ("Lulu Hypermarket", "-AED 64.50", "#2EC4B6"),
         ("Salary", "+AED 8,500", "#3DDC84"), ("Petrol", "-AED 60.00", "#FFB703"),
         ("Rent", "AED 2,500", "#8E7CFF"), ("Dinner split", "AED 80.00", "#FF4FA3")]
CHIP_POS = [(250, 130), (1660, 120), (230, 960), (1690, 965), (1720, 560), (215, 560)]

@lru_cache(None)
def chip(name, amt, col):
    f1 = font("Inter-SemiBold", 30); f2 = font("Inter-Bold", 30)
    w = int(70 + f1.getlength(name) + 30 + f2.getlength(amt) + 30); h = 76; s = 3
    im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * s - 1, h * s - 1], radius=24 * s, fill=(255, 255, 255, 240))
    d.ellipse([18 * s, 20 * s, 54 * s, 56 * s], fill=hexrgb(col) + (255,))
    im = im.resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
    d.text((70, 19), name, font=f1, fill=(30, 26, 60))
    d.text((w - 30 - f2.getlength(amt), 19), amt, font=f2, fill=(30, 26, 60) if amt[0] != "+" else (20, 150, 80))
    sh = Image.new("RGBA", (w + 50, h + 50), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([25, 32, 25 + w, 32 + h], radius=24, fill=(20, 0, 60, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(12)); sh.alpha_composite(im, (25, 25))
    return sh

def floating_chips(canvas, t, t0, fade_out=None):
    for k, ((n, a_, c), (x, y)) in enumerate(zip(CHIPS, CHIP_POS)):
        st = t0 + 0.18 * k
        e = ease_back((t - st) / 0.6, 1.6); a = clamp((t - st) / 0.3)
        if fade_out is not None: a *= clamp((fade_out - t) / 0.4)
        sp = chip(n, a_, c)
        paste(canvas, sp, x + 14 * math.sin(t * 0.8 + k), y + 12 * math.cos(t * 0.7 + k * 1.3), a, 0.6 + 0.4 * e, center=True)

def intro(canvas, sc, t, lines):
    floating_chips(canvas, t, 0.9)
    e = ease_back((t - 0.15) / 0.8, 1.5); a = clamp((t - 0.15) / 0.3)
    paste(canvas, wordmark(980), W / 2, 430, a, 0.55 + 0.45 * e, center=True)
    t1 = lines[1][0]
    ts, tp = text_sprite("Every payment, accounted for.", "Inter-Bold", 64, (255, 255, 255), 100)
    e = ease_out((t - t1 + 0.1) / 0.6)
    paste(canvas, ts, W / 2 - ts.width / 2, 600 + (1 - e) * 40, e)
    e2 = ease_back((t - lines[1][0] - 1.4) / 0.5, 1.6)
    p = pill("AUTOMATICALLY", hexrgb(sc["colors"][2]) + (255,), (25, 15, 60), "Inter-ExtraBold", 32, 30, 62)
    paste(canvas, p, W / 2, 745, clamp((t - lines[1][0] - 1.4) / 0.2), 0.5 + 0.5 * e2, center=True)

def apple_icon(sz):
    s = 8; S = sz * s; m = Image.new("L", (S, S), 0); d = ImageDraw.Draw(m)
    d.ellipse([S * 0.08, S * 0.26, S * 0.56, S * 0.96], fill=255)
    d.ellipse([S * 0.40, S * 0.26, S * 0.88, S * 0.96], fill=255)
    d.ellipse([S * 0.25, S * 0.22, S * 0.75, S * 0.55], fill=255)
    d.ellipse([S * 0.74, S * 0.42, S * 1.06, S * 0.72], fill=0)   # bite
    d.ellipse([S * 0.40, S * 0.88, S * 0.56, S * 1.05], fill=0)   # bottom notch
    leaf = Image.new("L", (S, S), 0); ImageDraw.Draw(leaf).ellipse([S * 0.44, S * 0.0, S * 0.62, S * 0.26], fill=255)
    leaf = leaf.rotate(-35, center=(S * 0.53, S * 0.13))
    m = Image.fromarray(np.maximum(np.asarray(m), np.asarray(leaf)))
    return m.resize((sz, sz), Image.LANCZOS)

def play_icon(sz):
    s = 8; S = sz * s; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    A, B, C = (S * 0.12, S * 0.02), (S * 0.12, S * 0.98), (S * 0.95, S * 0.5); O = (S * 0.58, S * 0.5)
    d.polygon([A, B, O], fill=(0, 200, 255)); d.polygon([A, O, C], fill=(0, 230, 118))
    d.polygon([B, C, O], fill=(255, 61, 80))
    d.polygon([C, (S * 0.62, S * 0.31), O, (S * 0.62, S * 0.69)], fill=(255, 210, 0))
    return im.resize((sz, sz), Image.LANCZOS)

@lru_cache(None)
def store_badge(kind):
    w, h, s = 440, 136, 3
    im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * s - 1, h * s - 1], radius=28 * s, fill=(0, 0, 0, 255), outline=(170, 170, 180, 255), width=3 * s)
    im = im.resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
    if kind == "apple":
        ic = Image.new("RGBA", (70, 70), (255, 255, 255, 255)); ic.putalpha(apple_icon(70)); im.alpha_composite(ic, (34, 30))
        d.text((124, 24), "Download on the", font=font("Inter-Medium", 26), fill=(255, 255, 255))
        d.text((122, 54), "App Store", font=font("Inter-SemiBold", 54), fill=(255, 255, 255))
    else:
        im.alpha_composite(play_icon(72), (34, 32))
        d.text((126, 24), "GET IT ON", font=font("Inter-Medium", 25), fill=(255, 255, 255))
        d.text((124, 54), "Google Play", font=font("Inter-SemiBold", 52), fill=(255, 255, 255))
    sh = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 40, 30 + w, 40 + h], radius=28, fill=(10, 0, 40, 110))
    sh = sh.filter(ImageFilter.GaussianBlur(16)); sh.alpha_composite(im, (30, 30))
    return sh

def outro(canvas, sc, t, lines):
    floating_chips(canvas, t, 0.2)
    e = ease_back((t - 0.1) / 0.8, 1.5); a = clamp((t - 0.1) / 0.3)
    paste(canvas, wordmark(860), W / 2, 285, a, 0.55 + 0.45 * e, center=True)
    ts, tp = text_sprite("Free on iPhone and Android", "Inter-ExtraBold", 66, (255, 255, 255), 100)
    e = ease_out((t - lines[0][0] - 0.6) / 0.6)
    paste(canvas, ts, W / 2 - ts.width / 2, 430 + (1 - e) * 40, e)
    for k, kind in enumerate(("apple", "google")):
        st = lines[0][0] + 1.0 + 0.25 * k
        e = ease_back((t - st) / 0.6, 1.7); a = clamp((t - st) / 0.25)
        b = store_badge(kind)
        paste(canvas, b, W / 2 + (-255 if k == 0 else 255), 660 + 6 * math.sin(t * 2 + k), a, 0.5 + 0.5 * e, center=True)
    ts, tp = text_sprite("Made by Juraij Labs", "Inter-SemiBold", 34, (255, 255, 255), 80)
    paste(canvas, ts, W / 2 - ts.width / 2, 800, ease_out((t - lines[1][0] - 0.3) / 0.6) * 0.9)
    draw_subtitles(canvas, sc, lines, t)

# ---------------------------------------------------------------- compositing
def scene_frame(idx, gt):
    s = TL[idx]; sc = s["scene"]; t = gt - s["start"]
    lines = [(a - s["start"], b - s["start"]) for a, b in s["lines"]]
    cv = background(sc, gt); decor(cv, sc, gt)
    kind = sc.get("kind")
    if kind == "intro": intro(cv, sc, t, lines)
    elif kind == "outro": outro(cv, sc, t, lines)
    else: feature(cv, sc, t, lines)
    return cv

def frame(fi):
    gt = fi / FPS
    idx = max(i for i, s in enumerate(TL) if s["start"] <= gt + 1e-9)
    # transition window: [boundary - TRANS/2, boundary + TRANS/2] wipes from previous to next
    nxt = idx + 1 if idx + 1 < len(TL) and gt > TL[idx + 1]["start"] - TRANS / 2 else None
    prv = idx - 1 if idx > 0 and gt < TL[idx]["start"] + TRANS / 2 else None
    if nxt is not None: a_i, b_i = idx, nxt
    elif prv is not None: a_i, b_i = prv, idx
    else:
        img = scene_frame(idx, gt)
        if idx == 0: img = fade(img, clamp(gt / 0.5))
        if idx == len(TL) - 1: img = fade(img, clamp((TL[-1]["end"] - gt) / 0.8))
        return img.convert("RGB")
    p = ease_in_out((gt - (TL[b_i]["start"] - TRANS / 2)) / TRANS)
    A = scene_frame(a_i, gt); B = scene_frame(b_i, gt)
    # slanted wipe with an accent stripe at the edge
    x = -400 + p * (W + 800); slant = 260
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    d.polygon([(x + slant, 0), (W + 600, 0), (W + 600, H), (x - slant, H)], fill=255)
    A.paste(B, (0, 0), m)
    ac = hexrgb(TL[b_i]["scene"]["colors"][2]); d = ImageDraw.Draw(A)
    d.polygon([(x + slant - 34, 0), (x + slant, 0), (x - slant, H), (x - slant - 34, H)], fill=ac + (255,))
    d.polygon([(x + slant - 64, 0), (x + slant - 44, 0), (x - slant - 44, H), (x - slant - 64, H)], fill=(255, 255, 255, 200))
    return A.convert("RGB")

def fade(img, a):
    if a >= 1: return img
    return Image.blend(Image.new("RGBA", img.size, (0, 0, 0, 255)), img, a)

if __name__ == "__main__":
    if sys.argv[1] == "--still":
        for ts in sys.argv[2].split(","):
            frame(int(float(ts) * FPS)).save(f"build/still_{ts}.png")
        sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        ff.stdin.write(frame(fi).tobytes())
        if fi % 150 == 0: print(out, fi, flush=True)
    ff.stdin.close(); ff.wait()
