#!/usr/bin/env python3
"""톡해부 글로벌 틱톡 9:16 영문 숏폼 2편 렌더러.

1편 tiktok-global-groupchat-roast-15s.mp4 (14.8s) — "3년 치 단톡방을 AI에 넣었더니"
2편 tiktok-global-crush-temp-15s.mp4   (14.9s) — "썸 상대 호감도 84°C"

영문 자막·숫자: PIL + Noto Sans CJK KR 직접 조판 / BGM: music 생성본 구간 /
VO: speech 생성본(atempo 1.08) / 효과음: numpy 합성 / 마스터: -14 LUFS.
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import global_short_common as C
from global_short_common import (
    W, H, FPS, INK, DIM, DARK, YELLOW, PURPLE, RED, GREEN, SR,
    text_layer, grad_layer, shadowed, paste, paste_c, ease_out, ease_io,
    clamp01, make_bg, make_bubbles, draw_bubbles, new_card, card_dest, chip, pill_layer,
    decode, write_wav, duck_env, best_segment, encode_video, place, normalize_wav,
    whoosh, thud, ding, tick, riser,
)

SRC = "promo/talkhaebu/src_global"
OUT = "promo/talkhaebu"


# ------------------------------------------------------------------ helpers
def vo(path, tempo=1.08):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-af", f"atempo={tempo}",
                          "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.float32).copy()
    a /= max(1e-6, np.abs(a).max())
    return a


def build_audio(bgm_path, dur, vo_items, sfx, prefer, out_wav, bgm_gain=0.34):
    bgm = decode(bgm_path)
    seg = best_segment(bgm, dur + 0.3, prefer=prefer).astype(np.float32)
    seg = np.interp(np.linspace(0, 1, int(dur * SR)),
                    np.linspace(0, 1, seg.size), seg).astype(np.float32)
    seg /= max(1e-6, np.abs(seg).max())
    seg *= bgm_gain
    fi = int(0.15 * SR)
    seg[:fi] *= np.linspace(0, 1, fi)
    fo = int(1.1 * SR)
    seg[-fo:] *= np.linspace(1, 0, fo) ** 1.4
    buf = seg.copy()

    spans = []
    for path, at in vo_items:
        a = vo(path)
        place(buf, a, at, 0.95)
        spans.append((at, at + len(a) / SR))

    buf = buf * duck_env(len(buf), spans, floor=0.40)
    for sig, at, gain in sfx:
        place(buf, sig, at, gain)

    buf = buf * (0.89 / max(1e-6, np.abs(buf).max()))
    write_wav(out_wav, buf)
    return normalize_wav(out_wav, out_wav.replace(".wav", "_norm.wav"))


# ------------------------------------------------------------------ video 1
def build_v1():
    DUR = 14.8
    N = int(DUR * FPS)
    bg = make_bg(seed=3, glow_a=(255, 190, 20), glow_b=(120, 80, 255))
    bubbles = make_bubbles(seed=5, n=12)

    kick = text_layer("3 YEARS · 1 GROUP CHAT", 30, YELLOW, weight=1, tracking=4)
    l1 = shadowed(text_layer("We put our", 84, INK, weight=3))
    l2 = shadowed(grad_layer("3-YEAR", 132, (255, 236, 120), (250, 186, 0), weight=4))
    l3 = shadowed(grad_layer("GROUP CHAT", 128, (255, 236, 120), (250, 186, 0), weight=4))
    l4 = shadowed(text_layer("into this AI", 84, INK, weight=3))
    stamp = shadowed(pill_layer("AND IT ROASTED EVERYONE", 38, fg=(255, 244, 240),
                                bg=(232, 54, 36), h=78), blur=22, alpha=190, dy=8)

    # card 1 — numbers
    c1, (c1x, c1y), _ = new_card(520, "CHAPTER 01", "THE NUMBERS",
                                 "3 years of chat · 4 people · 1 file")
    lab = text_layer("MESSAGES READ", 27, (132, 140, 160), weight=1, tracking=4)
    c1.alpha_composite(lab, (c1x + 46, c1y + 38))
    sub = text_layer("Oct 2023 – Dec 2026", 27, (108, 116, 136), weight=1)
    c1.alpha_composite(sub, (c1x + 46, c1y + 318))
    d = ImageDraw.Draw(c1)
    x = c1x + 52
    for t in ("WhatsApp .txt", "LINE .txt", "iMessage .txt"):
        x += chip(d, x, c1y + 368, t, size=24, pad_x=20, h=46) + 12
    d = ImageDraw.Draw(c1)
    d.line([(c1x + 52, c1y + 438), (c1x + 908, c1y + 438)], fill=(230, 233, 241), width=2)
    note = text_layer("No screenshots. No app install. No account.", 27, (104, 112, 132), weight=1)
    c1.alpha_composite(note, (c1x + 46, c1y + 456))
    C1_Y = 320

    # card 2 — cast
    c2, (c2x, c2y), _ = new_card(614, "CHAPTER 02", "THE CAST", "message share, this year")
    people = [("Chris", 41, YELLOW, True), ("Emma", 27, (96, 132, 255), False),
              ("Dan", 19, PURPLE, False), ("Jess", 13, (150, 160, 180), False)]
    d = ImageDraw.Draw(c2)
    for i, (nm, pct, col, hot) in enumerate(people):
        ry = int(c2y + 38 + i * 80)
        nl = text_layer(nm, 40, DARK, weight=2)
        c2.alpha_composite(nl, (c2x + 46, ry - nl.size[1] // 2 + 14))
        d = ImageDraw.Draw(c2)
        d.rounded_rectangle([c2x + 340, ry, c2x + 760, ry + 24], radius=12, fill=(233, 236, 243))
        d.rounded_rectangle([c2x + 340, ry, c2x + 340 + int(400 * pct / 45), ry + 24],
                            radius=12, fill=col)
        d.text((c2x + 908, ry + 13), f"{pct}%", font=C.font(34),
               fill=col if hot else (70, 78, 98), anchor="rm",
               stroke_width=1, stroke_fill=col if hot else (70, 78, 98))
    box_y = c2y + 372
    d = ImageDraw.Draw(c2)
    d.rounded_rectangle([c2x + 52, box_y, c2x + 908, box_y + 168], radius=22,
                        fill=(255, 247, 214), outline=(246, 208, 60), width=3)
    qt = text_layer("“he only talks about food??”", 40, (52, 40, 8), weight=2)
    c2.alpha_composite(qt, (c2x + 80, box_y + 18))
    qs = text_layer("MAIN CHARACTER · 41% OF ALL MESSAGES", 23, (188, 138, 0), weight=1, tracking=2)
    c2.alpha_composite(qs, (c2x + 82, box_y + 96))
    nt = text_layer("Sample report · names and numbers are examples", 22, (150, 157, 174))
    c2.alpha_composite(nt, (c2x + 46, box_y + 184))
    C2_Y = 292

    # CTA
    cta = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(cta)
    d.ellipse([60, 620, 1020, 1480], fill=(255, 214, 10, 12))
    wm = grad_layer("TalkHaebu", 92, (255, 240, 150), (250, 180, 0), weight=3)
    cta.alpha_composite(wm, (int(W / 2 - wm.size[0] / 2), 580))
    t1 = shadowed(text_layer("Spotify Wrapped,", 76, INK, weight=3))
    t2 = shadowed(grad_layer("but for your group chat.", 70, (255, 238, 140), (250, 182, 0), weight=3))
    cta.alpha_composite(t1, (int(W / 2 - t1.size[0] / 2), 760))
    cta.alpha_composite(t2, (int(W / 2 - t2.size[0] / 2), 880))
    d = ImageDraw.Draw(cta)
    url = text_layer("talkhaebu-global.pages.dev", 46, INK, weight=2)
    ux0 = int(W / 2 - url.size[0] / 2) - 40
    d.rounded_rectangle([ux0, 1050, ux0 + url.size[0] + 80, 1152], radius=51,
                        fill=(255, 255, 255, 18), outline=(255, 214, 10, 210), width=3)
    cta.alpha_composite(url, (int(W / 2 - url.size[0] / 2), 1064))
    d = ImageDraw.Draw(cta)
    pr = text_layer("$9.90 — only if it makes you laugh", 33, (206, 212, 228), weight=1)
    cta.alpha_composite(pr, (int(W / 2 - pr.size[0] / 2), 1196))
    link_in = pill_layer("LINK IN BIO", 36, fg=(30, 24, 0), bg=YELLOW, h=78)
    link = shadowed(link_in)
    link_pad = (link.size[0] - link_in.size[0]) // 2
    link_x = int(W / 2 - link.size[0] / 2)
    link_y = 1310
    cta.alpha_composite(link, (link_x, link_y))

    capt_b = shadowed(text_layer("One .txt export — that's the whole input.", 42, INK, weight=2))
    capt_c = shadowed(text_layer("the roast writes itself", 46, YELLOW, weight=2))

    def frames():
        for i in range(N):
            t = i / FPS
            fr = bg.copy()
            draw_bubbles(fr, bubbles, t, DUR)
            if t < 2.70:
                paste_c(fr, kick, ease_out((t - 0.08) / 0.40), cy=548)
                paste_c(fr, l1, ease_out((t - 0.16) / 0.34), cy=650)
                paste_c(fr, l2, ease_out((t - 0.26) / 0.34), cy=784)
                paste_c(fr, l3, ease_out((t - 0.36) / 0.34), cy=920)
                paste_c(fr, l4, ease_out((t - 0.52) / 0.34), cy=1066)
                sa = clamp01((t - 1.72) / 0.16)
                sc = 1.0 + 0.12 * (1 - ease_out((t - 1.72) / 0.26))
                st = stamp if sc == 1.0 else stamp.resize(
                    (int(stamp.size[0] * sc), int(stamp.size[1] * sc)), Image.LANCZOS)
                paste_c(fr, st, sa, cy=1236)
            elif t < 6.60:
                lt = t - 2.70
                kin = ease_out(lt / 0.26)
                img = c1.copy()
                p = ease_out((lt - 0.22) / 1.45)
                num = text_layer(f"{int(94218 * p):,}", 168, DARK, weight=3)
                img.alpha_composite(num, (c1x + 40, c1y + 78))
                d = ImageDraw.Draw(img)
                d.rectangle([c1x + 52, c1y + 116, c1x + 52 + int(120 * p), c1y + 122],
                            fill=(255, 214, 10))
                paste(fr, img, min(1.0, kin), card_dest(img, C1_Y + 90 * (1 - kin)))
                paste_c(fr, capt_b, ease_out((lt - 0.55) / 0.3), cy=1258)
            elif t < 10.30:
                lt = t - 6.60
                kin = ease_out(lt / 0.26)
                img = c2.copy()
                d = ImageDraw.Draw(img)
                grow = ease_out((lt - 0.18) / 0.55)
                for i2, (nm, pct, col, hot) in enumerate(people):
                    ry = int(c2y + 38 + i2 * 80)
                    d.rounded_rectangle([c2x + 340, ry, c2x + 340 + int(400 * pct / 45 * grow),
                                         ry + 24], radius=12, fill=col)
                paste(fr, img, min(1.0, kin), card_dest(img, C2_Y + 90 * (1 - kin)))
                paste_c(fr, capt_c, ease_out((lt - 0.65) / 0.3), cy=1308)
            else:
                lt = t - 10.30
                a = ease_out(lt / 0.34)
                paste(fr, cta, a, (0, 90 * (1 - a)))
                pu = clamp01((lt - 2.45) / 0.32)
                if pu > 0:
                    d = ImageDraw.Draw(fr)
                    rad = int(12 + 40 * pu)
                    rx0 = link_x + link_pad - rad
                    ry0 = link_y + link_pad - rad
                    rw = link_in.size[0] + rad * 2
                    rh = link_in.size[1] + rad * 2
                    d.rounded_rectangle([rx0, ry0, rx0 + rw, ry0 + rh], radius=rh // 2,
                                        outline=(255, 214, 10, int(170 * (1 - pu))), width=5)
            yield fr.convert("RGB")

    sfx = [(whoosh(0.42), 2.54, 0.9), (thud(0.55, 0.50), 2.72, 0.85),
           (tick(0.07, 0.09), 2.96, 1.0), (tick(0.06, 0.07), 3.60, 0.7),
           (ding(1380, 0.30, 0.13), 4.45, 1.0),
           (whoosh(0.40), 6.44, 0.9), (thud(0.55, 0.45), 6.62, 0.8),
           (riser(1.05, 0.17), 9.30, 1.0),
           (whoosh(0.44), 10.14, 0.9), (thud(0.65, 0.34), 10.32, 0.9),
           (ding(1760, 0.5, 0.10), 10.45, 1.0),
           (tick(0.07, 0.10), 12.78, 1.0), (ding(1980, 0.30, 0.07), 12.86, 1.0)]

    audio = build_audio(f"{SRC}/bgm_roast_raw.mp3", DUR,
                        [(f"{SRC}/v1_l1.mp3", 0.35), (f"{SRC}/v1_l2.mp3", 3.05),
                         (f"{SRC}/v1_l3.mp3", 5.20), (f"{SRC}/v1_l4.mp3", 10.45)],
                        sfx, prefer=(138, 168), out_wav=f"{SRC}/v1_mix.wav")
    return frames(), N, audio, DUR


# ------------------------------------------------------------------ video 2
def build_v2():
    DUR = 14.9
    N = int(DUR * FPS)
    bg = make_bg(seed=9, glow_a=(255, 120, 180), glow_b=(110, 90, 255))
    bubbles = make_bubbles(seed=13, n=12)

    kick = text_layer("CHAT AUTOPSY · 2-PERSON REPORT", 27, (255, 200, 220), weight=1, tracking=4)
    h1 = shadowed(text_layer("Finding out who", 78, INK, weight=3))
    h2 = shadowed(grad_layer("SECRETLY LIKES WHO", 72, (255, 236, 160), (255, 150, 40), weight=4))
    h3 = shadowed(text_layer("from chat speed", 64, INK, weight=3))
    h4 = shadowed(text_layer("& 2 a.m. texts", 64, (255, 214, 10), weight=3))

    # card 1 — reply speed
    c1, (c1x, c1y), _ = new_card(500, "2-PERSON REPORT", "REPLY SPEED",
                                 "average reply time, this year")
    d = ImageDraw.Draw(c1)
    for nm, val, ry in (("YOU", "3 min", 0), ("THEM", "47 min", 94)):
        nl = text_layer(nm, 34, DARK, weight=2)
        c1.alpha_composite(nl, (c1x + 46, c1y + 56 + ry - nl.size[1] // 2 + 14))
        d = ImageDraw.Draw(c1)
        d.rounded_rectangle([c1x + 200, c1y + 48 + ry, c1x + 770, c1y + 76 + ry],
                            radius=14, fill=(233, 236, 243))
        d.text((c1x + 908, c1y + 62 + ry), val, font=C.font(36), fill=(70, 78, 98),
               anchor="rm", stroke_width=1, stroke_fill=(70, 78, 98))
    d = ImageDraw.Draw(c1)
    d.line([(c1x + 46, c1y + 214), (c1x + 908, c1y + 214)], fill=(230, 233, 241), width=2)
    tl_ = text_layer("WHO TEXTS FIRST", 26, (132, 140, 160), weight=1, tracking=4)
    c1.alpha_composite(tl_, (c1x + 46, c1y + 238))
    d = ImageDraw.Draw(c1)
    d.rounded_rectangle([c1x + 46, c1y + 296, c1x + 908, c1y + 344], radius=24, fill=(233, 236, 243))
    a1 = text_layer("YOU 68%", 28, (70, 52, 0), weight=1)
    c1.alpha_composite(a1, (c1x + 70, c1y + 360))
    a2 = text_layer("THEM 32%", 28, (100, 70, 200), weight=1)
    c1.alpha_composite(a2, (c1x + 730, c1y + 360))
    nt = text_layer("read 1:47 a.m. · replied 9:12 a.m. · left on read 6h 12m", 24,
                    (104, 112, 132), weight=1)
    c1.alpha_composite(nt, (c1x + 46, c1y + 424))
    C1_Y = 320

    # card 2 — gauge
    c2, (c2x, c2y), _ = new_card(506, "2-PERSON REPORT", "CHEMISTRY",
                                 "from reply speed and 2 a.m. texts")
    gx, gy, gr = c2x + 480, c2y + 236, 176
    d = ImageDraw.Draw(c2)
    d.arc([gx - gr, gy - gr, gx + gr, gy + gr], 180, 360, fill=(230, 233, 241), width=40)
    for k in range(0, 101, 10):
        ang = np.deg2rad(180 + 180 * k / 100)
        x1, y1 = gx + (gr + 26) * np.cos(ang), gy + (gr + 26) * np.sin(ang)
        x2, y2 = gx + (gr + 38) * np.cos(ang), gy + (gr + 38) * np.sin(ang)
        d.line([(x1, y1), (x2, y2)], fill=(188, 194, 208), width=3)
    d.text((gx - gr - 8, gy + 22), "0°", font=C.font(25), fill=(150, 157, 174), anchor="mm")
    d.text((gx + gr + 12, gy + 22), "100°", font=C.font(25), fill=(150, 157, 174), anchor="mm")
    badge = pill_layer("DANGEROUSLY WARM", 30, fg=(255, 245, 240), bg=(235, 64, 52), h=64)
    c2.alpha_composite(badge, (int(c2x + 480 - badge.size[0] / 2), c2y + 318))
    d = ImageDraw.Draw(c2)
    w1 = chip(d, c2x + 60, c2y + 412, "SEEN 1:47 A.M.", size=24, pad_x=20, h=46)
    chip(d, c2x + 60 + w1 + 14, c2y + 412, "LEFT ON READ 6h 12m", size=24, pad_x=20, h=46)
    C2_Y = 320

    # CTA
    cta = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(cta)
    d.ellipse([60, 620, 1020, 1480], fill=(255, 150, 60, 12))
    wm = grad_layer("TalkHaebu", 92, (255, 240, 190), (255, 150, 40), weight=3)
    cta.alpha_composite(wm, (int(W / 2 - wm.size[0] / 2), 580))
    t1 = shadowed(text_layer("Stop guessing.", 84, INK, weight=3))
    t2 = shadowed(grad_layer("Read the data.", 84, (255, 238, 150), (255, 150, 40), weight=3))
    cta.alpha_composite(t1, (int(W / 2 - t1.size[0] / 2), 762))
    cta.alpha_composite(t2, (int(W / 2 - t2.size[0] / 2), 884))
    d = ImageDraw.Draw(cta)
    url = text_layer("talkhaebu-global.pages.dev", 46, INK, weight=2)
    ux0 = int(W / 2 - url.size[0] / 2) - 40
    d.rounded_rectangle([ux0, 1054, ux0 + url.size[0] + 80, 1156], radius=51,
                        fill=(255, 255, 255, 18), outline=(255, 160, 60, 220), width=3)
    cta.alpha_composite(url, (int(W / 2 - url.size[0] / 2), 1068))
    d = ImageDraw.Draw(cta)
    pr = text_layer("$9.90 — only if it makes you laugh", 33, (214, 218, 232), weight=1)
    cta.alpha_composite(pr, (int(W / 2 - pr.size[0] / 2), 1200))
    link_in = pill_layer("LINK IN BIO", 36, fg=(38, 24, 0), bg=YELLOW, h=78)
    link = shadowed(link_in)
    link_pad = (link.size[0] - link_in.size[0]) // 2
    link_x = int(W / 2 - link.size[0] / 2)
    link_y = 1314
    cta.alpha_composite(link, (link_x, link_y))

    capt_b = shadowed(text_layer("their reply time is a personality test", 40, INK, weight=2))
    capt_c = shadowed(text_layer("it never lies", 46, YELLOW, weight=2))

    def frames():
        for i in range(N):
            t = i / FPS
            fr = bg.copy()
            draw_bubbles(fr, bubbles, t, DUR)
            if t < 3.20:
                paste_c(fr, kick, ease_out((t - 0.06) / 0.34), cy=636)
                paste_c(fr, h1, ease_out((t - 0.14) / 0.32), cy=736)
                paste_c(fr, h2, ease_out((t - 0.30) / 0.34), cy=838)
                paste_c(fr, h3, ease_out((t - 0.52) / 0.32), cy=962)
                paste_c(fr, h4, ease_out((t - 0.66) / 0.32), cy=1058)
            elif t < 7.00:
                lt = t - 3.20
                kin = ease_out(lt / 0.26)
                img = c1.copy()
                d = ImageDraw.Draw(img)
                g1 = ease_out((lt - 0.18) / 0.42)
                g2 = ease_out((lt - 0.42) / 0.42)
                g3 = ease_out((lt - 0.85) / 0.50)
                d.rounded_rectangle([c1x + 200, c1y + 48, c1x + 200 + int(46 * g1),
                                     c1y + 76], radius=14, fill=(255, 200, 10))
                d.rounded_rectangle([c1x + 200, c1y + 142, c1x + 200 + int(570 * g2),
                                     c1y + 170], radius=14, fill=PURPLE)
                if g3 > 0:
                    d.rounded_rectangle([c1x + 46 + int(862 * 0.68), c1y + 296, c1x + 908,
                                         c1y + 344], radius=24, fill=(216, 204, 255))
                    d.rounded_rectangle([c1x + 46, c1y + 296, c1x + 46 + int(862 * 0.68 * g3),
                                         c1y + 344], radius=24, fill=(255, 200, 10))
                paste(fr, img, min(1.0, kin), card_dest(img, C1_Y + 90 * (1 - kin)))
                paste_c(fr, capt_b, ease_out((lt - 0.75) / 0.3), cy=1242)
            elif t < 11.90:
                lt = t - 7.00
                kin = ease_out(lt / 0.26)
                img = c2.copy()
                d = ImageDraw.Draw(img)
                g = ease_out((lt - 0.25) / 1.55) * 0.84
                if g > 0.001:
                    for s in range(26):
                        a0 = 180 + 180 * g * s / 26
                        a1 = 180 + 180 * g * (s + 1) / 26 + 0.7
                        tt = s / 26
                        col = (int(255 - 54 * tt), int(200 - 96 * tt), int(10 + 40 * tt))
                        d.arc([gx - gr, gy - gr, gx + gr, gy + gr], a0, a1, fill=col, width=38)
                val = int(round(84 * min(1.0, g / 0.84)))
                num = text_layer(f"{val}°C", 104, (18, 20, 30), weight=3)
                img.alpha_composite(num, (int(gx - num.size[0] / 2), gy - 100))
                paste(fr, img, min(1.0, kin), card_dest(img, C2_Y + 90 * (1 - kin)))
                paste_c(fr, capt_c, ease_out((lt - 1.35) / 0.35), cy=1252)
            else:
                lt = t - 11.90
                a = ease_out(lt / 0.34)
                paste(fr, cta, a, (0, 90 * (1 - a)))
                pu = clamp01((lt - 2.20) / 0.32)
                if pu > 0:
                    d = ImageDraw.Draw(fr)
                    rad = int(12 + 40 * pu)
                    rx0 = link_x + link_pad - rad
                    ry0 = link_y + link_pad - rad
                    rw = link_in.size[0] + rad * 2
                    rh = link_in.size[1] + rad * 2
                    d.rounded_rectangle([rx0, ry0, rx0 + rw, ry0 + rh], radius=rh // 2,
                                        outline=(255, 214, 10, int(170 * (1 - pu))), width=5)
            yield fr.convert("RGB")

    sfx = [(whoosh(0.42), 3.06, 0.9), (thud(0.55, 0.50), 3.22, 0.85),
           (tick(0.06, 0.07), 3.46, 0.8), (ding(1320, 0.28, 0.11), 4.30, 1.0),
           (tick(0.06, 0.07), 4.60, 0.8), (ding(1180, 0.28, 0.11), 5.70, 1.0),
           (whoosh(0.40), 6.86, 0.9), (thud(0.55, 0.45), 7.02, 0.8),
           (riser(1.25, 0.15), 7.30, 1.0), (ding(1560, 0.45, 0.12), 8.72, 1.0),
           (riser(0.90, 0.16), 11.00, 1.0),
           (whoosh(0.44), 11.74, 0.9), (thud(0.65, 0.34), 11.92, 0.9),
           (ding(1860, 0.5, 0.10), 12.02, 1.0)]

    audio = build_audio(f"{SRC}/bgm_crush_raw.mp3", DUR,
                        [(f"{SRC}/v2_l1.mp3", 0.35), (f"{SRC}/v2_l2.mp3", 3.30),
                         (f"{SRC}/v2_l3.mp3", 7.05), (f"{SRC}/v2_l4.mp3", 12.10)],
                        sfx, prefer=(140, 165), out_wav=f"{SRC}/v2_mix.wav")
    return frames(), N, audio, DUR


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    stills = os.environ.get("STILLS")
    if stills:
        times = sorted(float(x) for x in stills.split(","))
        os.makedirs(f"{SRC}/stills", exist_ok=True)
        f, n, a, d = build_v1() if which == "1" else build_v2()
        want = {round(x * FPS): x for x in times}
        last = max(want)
        for i, fr in enumerate(f):
            if i in want:
                fr.save(f"{SRC}/stills/{which}_{want[i]:05.2f}.png")
                print("saved", want[i])
            if i >= last:
                break
        sys.exit(0)
    if which in ("1", "both"):
        f, n, a, d = build_v1()
        encode_video(f, n, f"{OUT}/tiktok-global-groupchat-roast-15s.mp4", a)
        print("v1 done", d)
    if which in ("2", "both"):
        f, n, a, d = build_v2()
        encode_video(f, n, f"{OUT}/tiktok-global-crush-temp-15s.mp4", a)
        print("v2 done", d)
