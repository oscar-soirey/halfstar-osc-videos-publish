#!/usr/bin/env python3
"""Générateur de vidéos longues YouTube Halfstar (1920x1080, 30 i/s, ~3 à 4 min).

Usage : python3 tools/make_long.py spec.json sortie.mp4 [--frame T sortie.png]
        python3 tools/make_long.py spec.json x --duration | --chapters
        python3 tools/make_long.py spec.json x --thumbnail thumbnails/L00N.jpg   (miniature YouTube 1280x720)

Template "rate_along" : le spectateur note une liste d'albums avec un minuteur.
spec.json :
  {"kind": "long", "template": "rate_along",
   "title_lines": ["Rate these", "10 hip-hop albums"], "theme": "HIP-HOP CLASSICS",
   "timer": 8, "items": [{"title": "Illmatic", "artist": "Nas", "year": "1994"}, ...]}
Même charte que tools/make_video.py (fond sombre, aplats, logos officiels de assets/).
"""
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import re
import make_video as mv
import audio as au
import shaders
from make_video import (ACCENT, DARK, INK, GREY, LIGHT, clamp, prog, ease_out, back_out,
                        draw_text, fit_size, text_w, pill, star, asset, paste_asset, rr_mask,
                        paste_cover, has_cover)

W, H, FPS = 1920, 1080, 30
mv.W, mv.H = W, H
BG = (11, 11, 15)
XF = .35            # durée des fondus entre segments


def make_backdrop():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.ones((H, W, 3), np.float32) * np.array(BG, np.float32)
    for (cx, cy, s, col, al) in [(960, 420, 820, (70, 70, 96), .28), (1700, 1080, 600, (40, 40, 60), .20)]:
        g = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * s * s))[..., None] * al
        img = img * (1 - g) + np.array(col, np.float32) * g
    rng = np.random.default_rng(7)
    img += rng.uniform(-.5, .5, (H, W, 1)).astype(np.float32)
    return Image.fromarray(np.ascontiguousarray(np.clip(np.rint(img), 0, 255).astype(np.uint8)), 'RGB')


BACKDROP = None


def rect(img, x0, y0, w, h, col, alpha=1.0, r=None):
    w, h = max(2, int(w)), max(2, int(h))
    m = rr_mask(w, h, r if r is not None else h // 2)
    if alpha < 1:
        m = m.point(lambda v: int(v * alpha))
    img.paste(Image.new('RGB', (w, h), col), (int(x0), int(y0)), m)


def stars_row(img, cy, R, gap, amount=0.0, alpha=1.0, fill_t=None, cx=None):
    cx = W / 2 if cx is None else cx
    for k in range(5):
        amt = clamp(amount - k, 0, 1)
        amt = 1.0 if amt >= 1 else (.5 if amt >= .5 else 0.0)
        sc = 1.0
        if fill_t is not None:
            tk = fill_t[0] + fill_t[1] * k
            amt = 1.0 if fill_t[2] >= tk else 0.0
            sc = 1 + .25 * math.sin(math.pi * prog(fill_t[2], tk, tk + .3))
        star(img, cx + (k - 2) * gap, cy, R, amt, ACCENT, scale=sc, alpha=alpha)


def clean_track(t):
    """Enlève les mentions techniques des titres Deezer (« (2005 Remaster) », « (Extended Version) »...)."""
    t = re.sub(r'\s*[\(\[][^\)\]]*(remaster|version|edit|mix|explicit)[^\)\]]*[\)\]]', '', t, flags=re.I)
    t = re.sub(r'\s*-\s*(\d{4}\s*)?remaster(ed)?.*$', '', t, flags=re.I)
    return t.strip()


# ---------- segments ----------
def seg_intro(img, t, sp):
    l1, l2 = sp['title_lines'][:2]
    p1 = ease_out(prog(t, 0, .5))
    draw_text(img, l1, W / 2, 330 + (1 - p1) * 30, fit_size(l1, 160, 1700, 'title'), kind='title', alpha=p1, scale=.92 + .08 * back_out(prog(t, 0, .5)))
    p2 = ease_out(prog(t, .2, .7))
    draw_text(img, l2, W / 2, 500 + (1 - p2) * 30, fit_size(l2, 160, 1700, 'title'), kind='title', grad=True, alpha=p2, scale=.92 + .08 * back_out(prog(t, .2, .7)))
    covs = [it['cover'] for it in sp['items'] if has_cover(it.get('cover'))][:5]
    if len(covs) >= 3:
        k_ = len(covs)
        for j, c in enumerate(covs):
            tj = .5 + .12 * j
            q = ease_out(prog(t, tj, tj + .45))
            paste_cover(img, c, W / 2 + (j - (k_ - 1) / 2) * 300, 720 + (1 - q) * 50, 260, alpha=q, scale=.9 + .1 * back_out(prog(t, tj, tj + .5)))
        ypill = 940
    else:
        stars_row(img, 700, 70, 170, fill_t=(.8, .2, t))
        ypill = 880
    pb = prog(t, 1.9, 2.4)
    theme = sp.get('theme', '')
    if theme:
        pill(img, W / 2, ypill, text_w(theme, 40) + 110, 92, theme, 40, alpha=clamp(pb * 2), scale=back_out(pb))


def seg_how(img, t, sp):
    p = ease_out(prog(t, 0, .4))
    pill(img, W / 2, 210, 420, 92, 'HOW IT WORKS', 40, alpha=p, scale=.9 + .1 * back_out(prog(t, 0, .4)))
    n = len(sp['items'])
    rows = ['An album appears on screen.',
            f"Rate it before the {sp.get('timer', 8)}-second timer ends.",
            'Half stars count: from 0.5 to 5.',
            'Post your scores in the comments.']
    x0 = (W - (100 + max(text_w(r, 62) for r in rows))) / 2
    for i, txt in enumerate(rows):
        t0 = .4 + .7 * i
        q = ease_out(prog(t, t0, t0 + .45))
        y = 400 + 150 * i
        draw_text(img, str(i + 1), x0 + 25, y + (1 - q) * 30, 100, grad=True, alpha=q, kind='title')
        tw = text_w(txt, 62)
        draw_text(img, txt, x0 + 100 + tw / 2, y + (1 - q) * 30, 62, alpha=q)


def seg_item(img, t, sp, i):
    it = sp['items'][i]
    n = len(sp['items'])
    T = float(sp.get('timer', 8))
    p = ease_out(prog(t, 0, .45))
    cov = has_cover(it.get('cover'))
    cx, colw = (1330, 880) if cov else (W / 2, 1720)
    if cov:
        pc = ease_out(prog(t, 0, .5))
        paste_cover(img, it['cover'], 520, 500 + (1 - pc) * 40, 660, alpha=pc, scale=.95 + .05 * back_out(prog(t, 0, .55)))
    lab = f'ALBUM {i + 1} OF {n}'
    pill(img, cx, 190, text_w(lab, 36) + 100, 84, lab, 36, alpha=p, scale=.9 + .1 * back_out(prog(t, 0, .4)))
    title = it['title']
    pt = ease_out(prog(t, .1, .6))
    draw_text(img, title, cx, 380 + (1 - pt) * 50, fit_size(title, 124, colw, 'title'), alpha=pt, kind='title')
    sub = f"{it['artist']}  \u00b7  {it['year']}"
    ps = ease_out(prog(t, .35, .8))
    draw_text(img, sub, cx, 510 + (1 - ps) * 30, fit_size(sub, 60, colw), fill=GREY, alpha=ps)
    t0 = 1.2
    pst = prog(t, .7, 1.1)
    hs = it.get('halfstar') or {}
    reveal = hs.get('votes') and t >= t0 + T
    stars_row(img, 690, 60 if cov else 66, 150 if cov else 165, amount=float(hs['average']) if reveal else 0.0, alpha=pst, cx=cx)
    if it.get('track'):
        tr = f"Now playing from this album: {clean_track(it['track'])}"
        s_ = fit_size(tr, 30, 640)
        draw_text(img, tr, 60 + text_w(tr, s_) / 2, 1040, s_, fill=GREY, alpha=p)
    url = 'halfstar-app.com'
    draw_text(img, url, W - 60 - text_w(url, 34) / 2, 1040, 34, alpha=p)
    bw = 640 if cov else 800
    # minuteur
    left = T - (t - t0)
    if t >= t0 - .3:
        a = prog(t, t0 - .3, t0)
        if left > 0:
            sec = int(math.ceil(left - 1e-6))
            draw_text(img, 'Your rating?', cx - 90, 870, 64, alpha=a)
            pulse = 1 + .12 * (1 - prog((t - t0) % 1.0, 0, .25))
            draw_text(img, str(sec), cx + 230, 866, 100, grad=True, alpha=a, scale=pulse, kind='title')
            frac = clamp(left / T)
            rect(img, cx - bw / 2, 950, bw, 14, LIGHT, alpha=a)
            rect(img, cx - bw / 2, 950, max(14, bw * frac), 14, ACCENT, alpha=a)
        else:
            q = ease_out(prog(t, t0 + T, t0 + T + .35))
            hs = it.get('halfstar') or {}
            if hs.get('votes'):
                n_ = int(hs['votes'])
                txt = f"Halfstar users: {float(hs['average']):.1f} / 5  \u00b7  {n_} rating{'s' if n_ > 1 else ''}"
                draw_text(img, txt, cx, 880, fit_size(txt, 56, colw), alpha=q)
            else:
                msg = 'Locked in. Rate it for real on halfstar-app.com'
                draw_text(img, msg, cx, 880, fit_size(msg, 52, colw), fill=GREY, alpha=q)
    # progression en bas
    for k in range(n):
        x = cx + (k - (n - 1) / 2) * 44
        col = ACCENT if k <= i else LIGHT
        rect(img, x - 9, 995, 18, 18, col, alpha=p)


def seg_half(img, t, sp):
    p = ease_out(prog(t, 0, .45))
    draw_text(img, 'Halfway there.', W / 2, 450 + (1 - p) * 40, 150, grad=True, alpha=p, kind='title')
    q = ease_out(prog(t, .5, 1.0))
    draw_text(img, sp.get('halfway_note', 'How many 5-star albums so far?'), W / 2, 640 + (1 - q) * 30, 70, alpha=q)
    r = ease_out(prog(t, 1.0, 1.5))
    draw_text(img, 'Write your scores in the comments.', W / 2, 750 + (1 - r) * 30, 56, fill=GREY, alpha=r)
    u = ease_out(prog(t, 1.6, 2.1))
    pill(img, W / 2, 900 + (1 - u) * 20, 900, 100, 'Keep them all on halfstar-app.com', 44, alpha=u)


def seg_recap(img, t, sp):
    p = ease_out(prog(t, 0, .45))
    draw_text(img, 'Which one gets your 5 stars?', W / 2, 150 + (1 - p) * 30, 90, grad=True, alpha=p, kind='title')
    items = sp['items']
    n = len(items)
    half = (n + 1) // 2
    gap = 620 / max(1, half - 1) if half > 1 else 120
    sc = min(1.0, gap / 118)          # 15 albums (8 lignes) : tout est réduit pour que les lignes ne se chevauchent pas

    def fit(txt, size, maxw, kind):
        size = int(size)
        while size > 22 and text_w(txt, size, kind) > maxw:
            size -= 2
        while text_w(txt, size, kind) > maxw and len(txt) > 4:   # en dernier recours : coupe avec points de suspension
            txt = txt[:-2].rstrip() + '…'
        return txt, size

    for k, it in enumerate(items):
        col, row = (0, k) if k < half else (1, k - half)
        x0 = 140 + col * 860
        y = 320 + row * (gap if half > 1 else 0)
        q = ease_out(prog(t, .5 + .18 * k, .9 + .18 * k))
        num = f'{k + 1}'
        draw_text(img, num, x0 + 30, y + (1 - q) * 20, int(64 * sc), grad=True, alpha=q, kind='title')
        tx = x0 + 100
        if has_cover(it.get('cover')):
            cs = int(100 * sc)
            paste_cover(img, it['cover'], x0 + 98 + cs / 2, y + 8 * sc + (1 - q) * 20, cs, alpha=q)
            tx = x0 + 120 + cs
        maxw = x0 + 790 - tx
        txt, s = fit(f"{it['title']}", 52 * sc, maxw, 'title')
        draw_text(img, txt, tx + text_w(txt, s, 'title') / 2, y - 18 * sc + (1 - q) * 20, s, alpha=q, kind='title')
        sub, s2 = fit(it['artist'], 34 * sc, maxw, 'body')
        draw_text(img, sub, tx + text_w(sub, s2) / 2, y + 30 * sc + (1 - q) * 20, s2, fill=GREY, alpha=q)
    f_ = prog(t, .8 + .18 * n, 1.2 + .18 * n)
    draw_text(img, f'Rate all {n} on halfstar-app.com, it\u2019s free.', W / 2, 1035, 40, fill=mv.TEXT_ACCENT, alpha=f_)


def seg_outro(img, t, sp):
    s = prog(t, 0, .7)
    logo = asset(mv.LOGO)
    if logo is not None:
        paste_asset(img, logo, W / 2, 330, 200, alpha=clamp(s * 3), scale=.85 + .15 * back_out(s))
    p2 = ease_out(prog(t, .6, 1.1))
    draw_text(img, 'Rate every album you listen to.', W / 2, 520 + (1 - p2) * 30, 64, alpha=p2)
    pb = prog(t, 1.1, 1.6)
    pill(img, W / 2, 680, 640, 116, 'Sign up for free', 52, alpha=clamp(pb * 2), scale=back_out(pb))
    draw_text(img, 'halfstar-app.com', W / 2, 820, 56, alpha=prog(t, 1.4, 1.8))
    draw_text(img, sp.get('outro_note', 'A new list every week. Subscribe so you don’t miss it.'), W / 2, 960, 44, fill=GREY, alpha=prog(t, 2.2, 2.7))


def build_timeline(sp):
    T = float(sp.get('timer', 8))
    item_d = 1.2 + T + 1.8
    segs = [(seg_intro, 6.0, None), (seg_how, 6.5, None)]
    n = len(sp['items'])
    for i in range(n):
        segs.append((seg_item, item_d, i))
        if i == (n // 2) - 1 and n >= 8:
            segs.append((seg_half, 5.0, None))
    segs.append((seg_recap, 1.5 + .18 * n + 7.0, None))
    segs.append((seg_outro, 9.0, None))
    out, t = [], 0.0
    for f, d, arg in segs:
        out.append((t, t + d, f, arg))
        t += d
    return out, t


TL, DUR = [], 0.0


def render_seg(k, tl, sp, base=None):
    a, b, f, arg = TL[k]
    img = (base if base is not None else BACKDROP).copy()
    if arg is None:
        f(img, tl, sp)
    else:
        f(img, tl, sp, arg)
    return img


def wordmark(img, t):
    a = 1.0 - prog(t, TL[-1][0] - .2, TL[-1][0] + .2)
    logo = asset(mv.LOGO)
    if a > .01 and logo is not None:
        h = 56
        w = int(logo.width * h / logo.height)
        paste_asset(img, logo, 60 + w / 2, 70, h, alpha=a)


def frame(t, sp):
    k = max(i for i, s in enumerate(TL) if t >= s[0]) if t < DUR else len(TL) - 1
    a0 = TL[k][0]
    tl = t - a0
    base = shaders.render(mv.STYLE, t, W, H, mv.MODE) if (mv.STYLE != 'mesh' or mv.MODE == 'light') else BACKDROP
    cur = render_seg(k, tl, sp, base)
    if k > 0 and tl < XF:
        pa, pb_ = TL[k - 1][0], TL[k - 1][1]
        prev = render_seg(k - 1, pb_ - pa + tl, sp, base)
        cur = Image.blend(prev, cur, ease_out(tl / XF))
    wordmark(cur, t)
    return cur


# ---------- audio : extrait de l'album présenté (aucune musique générée) + petits effets ----------
def thumbnail(sp, out):
    """Miniature YouTube 1280x720 (JPEG < 2 Mo) : titre court à gauche, éventail de pochettes à droite, logo officiel.
    Texte : sp["thumb_lines"] (2 lignes courtes, la 2e en accent) sinon ["RATE THESE", "<N> ALBUMS"].
    Pochettes : sp["thumb_covers"] (indices dans items, 3 max) sinon les 3 premières disponibles."""
    n = len(sp['items'])
    base = shaders.render(mv.STYLE, 4.0, W, H, mv.MODE) if (mv.STYLE != 'mesh' or mv.MODE == 'light') else BACKDROP
    img = base.copy().convert('RGB')
    # pochettes : la 1re au premier plan, au centre de l'éventail
    idx = sp.get('thumb_covers') or [k for k, it in enumerate(sp['items']) if has_cover(it.get('cover'))][:3]
    covs = [sp['items'][k]['cover'] for k in idx if has_cover(sp['items'][k].get('cover'))][:3]
    if len(covs) < 1:
        raise SystemExit('miniature : aucune pochette disponible (lance tools/fetch_music.py sur la spec)')
    spots = [(1430, 560, 580)] if len(covs) == 1 else \
            [(1400, 590, 520), (1620, 480, 440)] if len(covs) == 2 else \
            [(1430, 590, 520), (1230, 470, 400), (1660, 470, 400)]
    for c, (cx, cy, s) in reversed(list(zip(covs, spots))):
        paste_cover(img, c, cx, cy, s)
    # texte à gauche (gros, lisible en petit)
    l1, l2 = (sp.get('thumb_lines') or ['RATE THESE', f'{n} ALBUMS'])[:2]
    cx, maxw = 500, 860
    s1 = fit_size(l1, 150, maxw, 'title')
    s2 = fit_size(l2, 210, maxw, 'title')
    y1 = 470
    draw_text(img, l1, cx, y1, s1, kind='title')
    draw_text(img, l2, cx, y1 + s1 * .55 + s2 * .62, s2, kind='title', grad=True)
    stars_row(img, y1 + s1 * .55 + s2 * 1.2 + 90, 62, 150, amount=4.5, cx=cx)
    logo = asset(mv.LOGO)
    if logo is not None:
        paste_asset(img, logo, cx, 230, 90)
    img = img.resize((1280, 720), Image.LANCZOS)
    q = 92
    while True:
        img.save(out, 'JPEG', quality=q, optimize=True)
        if os.path.getsize(out) < 1_900_000 or q <= 60:
            break
        q -= 8


def build_audio(path, sp):
    sr = au.SR
    n = int(sr * (DUR + .5))
    music = np.zeros(n, np.float32)
    fx = np.zeros(n, np.float32)
    items = sp['items']
    clips = [au.load(it.get('audio')) for it in items]
    have = any(c is not None for c in clips)
    # extrait joué sous chaque segment : l'album lui-même, le 1er album en ouverture, le dernier pour la fin
    last_item = 0
    for k, (a, b, f, arg) in enumerate(TL):
        if f is seg_item:
            last_item = arg
            ci, off, vol = arg, 6.0, .55
        elif f in (seg_intro, seg_how):
            ci, off, vol = 0, 0.0 if f is seg_intro else 6.0, .35
        else:
            ci, off, vol = last_item, 17.0, .35
        nxt = TL[k + 1][0] if k + 1 < len(TL) else DUR
        au.place(music, clips[ci], a, min(nxt + .3, DUR), offset=off, vol=vol, fade_in=.5, fade_out=.8)
    def ping(t, fr, vol, dec):
        m = int(sr * .4)
        x = np.arange(m) / sr
        s_ = (np.sin(2 * np.pi * fr * x) + .3 * np.sin(2 * np.pi * 2 * fr * x)) * np.exp(-x * dec) * vol
        i = int(t * sr)
        if i < n:
            fx[i:i + m] += s_[:n - i]
    T = float(sp.get('timer', 8))
    if au.have_sfx():                    # effets CC0 de assets/sfx/ (tools/fetch_sfx.py), ~15 dB sous la musique
        v = .16 if have else .45
        kw = 0
        for a, b, f, arg in TL:
            if f is seg_item:
                au.hit(fx, au.sfx('whoosh', kw), max(0, a - .12), vol=v, maxdur=.9)
                au.hit(fx, au.sfx('pop', kw), a + .1, vol=v * .7, maxdur=.5)
                for s_ in range(int(T)):
                    au.hit(fx, au.sfx('tick', 0), a + 1.2 + s_, vol=v * (.5 if s_ < T - 1 else .9), maxdur=.3)
                au.hit(fx, au.sfx('chime', kw), a + 1.2 + T, vol=v, maxdur=1.5)
                kw += 1
            elif f is seg_intro:
                au.hit(fx, au.sfx('riser', 0), a + 1.4, vol=v * .8, lead=1)
                au.hit(fx, au.sfx('impact', 0), a + 1.4, vol=v, maxdur=1.4)
            else:
                au.hit(fx, au.sfx('whoosh', kw), max(0, a - .12), vol=v, maxdur=.9)
                au.hit(fx, au.sfx('pop', kw + 1), a + .1, vol=v * .7, maxdur=.5)
                kw += 1
        buf = music + fx
        pcm = (np.clip(buf, -1, 1) * 32767).astype('<i2')
        with wave.open(path, 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())
        return
    for a, b, f, arg in TL:
        if f is seg_item:
            ping(a + .1, 783.99, .16, 9)
            for s_ in range(int(T)):
                ping(a + 1.2 + s_, 1318.5 if s_ < T - 1 else 1760.0, .06, 30)
            ping(a + 1.2 + T, 1046.5, .14, 8)
        elif f is seg_intro:
            for k in range(5):
                ping(a + .8 + .2 * k, 523.25 * 2 ** ([0, 2, 4, 7, 9][k] / 12), .16, 9)
        else:
            ping(a + .1, 659.25, .12, 9)
    buf = music + fx * (1.2 if have else 2.5)
    pcm = (np.clip(buf, -1, 1) * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())


def main():
    global BACKDROP, TL, DUR
    sp = json.load(open(sys.argv[1], encoding='utf-8'))
    mv.set_look(sp)
    # les couleurs importées par nom suivent le mode choisi
    globals().update({k: getattr(mv, k) for k in ('ACCENT', 'DARK', 'INK', 'GREY', 'LIGHT')})
    TL, DUR = build_timeline(sp)
    BACKDROP = make_backdrop()
    mv.BACKDROP = BACKDROP
    if '--frame' in sys.argv:
        i = sys.argv.index('--frame')
        frame(float(sys.argv[i + 1]), sp).save(sys.argv[i + 2])
        return
    if '--thumbnail' in sys.argv:     # miniature YouTube : make_long.py spec.json x --thumbnail thumbnails/L00N.jpg
        thumbnail(sp, sys.argv[sys.argv.index('--thumbnail') + 1])
        return
    if '--duration' in sys.argv:
        print(round(DUR, 2)); return
    if '--chapters' in sys.argv:      # chapitres YouTube prêts à coller dans la description
        names = {seg_intro: 'How it works', seg_recap: 'Recap: which one gets your 5 stars?'}
        for a, b, f, arg in TL:
            if f is seg_how or f is seg_half or f is seg_outro:
                continue
            lab = names.get(f) or f"{sp['items'][arg]['title']}, {sp['items'][arg]['artist']} ({sp['items'][arg]['year']})"
            print(f'{int(a // 60):02d}:{int(a % 60):02d} {lab}')
        return
    out = sys.argv[2]
    wav = out + '.wav'
    build_audio(wav, sp)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-tune', 'animation',
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-t', f'{DUR:.2f}', '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        p.stdin.write(np.ascontiguousarray(np.asarray(frame(f / FPS, sp).convert('RGB'))).tobytes())
    p.stdin.close()
    p.wait()
    os.remove(wav)


if __name__ == '__main__':
    main()
