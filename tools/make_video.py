#!/usr/bin/env python3
"""Générateur de vidéos verticales Halfstar (1080x1920, 30 i/s, ~15 s).

Usage : python3 tools/make_video.py spec.json sortie.mp4 [--frame T sortie.png]

spec.json : {"template": "rate_this|quick|versus|top3|app_demo", "hook": ["Is this", "a perfect", "5/5 album?"], "label": "ALBUM OF THE DAY",
             "title": "Or Noir", "artist": "Kaaris", "year": "2013",
             "rating": 5.0, "mention": "Masterpiece", "votes": 2}
Chaque image est dessinée par du Python (PIL + numpy) puis encodée avec ffmpeg.
"""
import json, math, os, subprocess, sys, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shaders
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
ACCENT = (255, 196, 61)            # or uni (pas de dégradé)
DARK = (14, 14, 18)
INK, BG, GREY, LIGHT = (245, 245, 247), (11, 11, 15), (150, 150, 163), (46, 46, 56)
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
# polices du site sur Windows : titres en Palatino Linotype gras, texte en Segoe UI.
# Équivalents libres et publiables : TeX Gyre Pagella Bold (clone de Palatino) et Selawik (équivalent de Segoe UI par Microsoft).
FONT_SETS = {
    # « site » : polices du site sous Windows (Palatino Linotype gras / Segoe UI), équivalents libres
    'site': {'title': os.path.join(ASSETS, 'fonts', 'title-pagella-bold.otf'),
             'body': os.path.join(ASSETS, 'fonts', 'body-selawik-bold.ttf')},
    # « grotesk » : grotesque géométrique très grasse (Inter Display, police d'interface du site), look affiche musicale
    'grotesk': {'title': os.path.join(ASSETS, 'fonts', 'grotesk-interdisplay-extrabold.otf'),
                'body': os.path.join(ASSETS, 'fonts', 'grotesk-inter-semibold.otf')},
}
FONTS = dict(FONT_SETS['site'])
STYLE = 'mesh'          # fond animé (tools/shaders.py)
MODE = 'dark'           # mode clair / sombre, le même pour toute la vidéo (dimension « mode » du bandit)
LOGO = 'logo.png'       # logo officiel blanc (mode sombre) ou noir (mode clair : logo-dark.png)
TEXT_ACCENT = (255, 196, 61)   # couleur des mots mis en avant (or en sombre, violet du site en clair)
# couleurs des deux modes, reprises du site (variables CSS --bg, --ink, --mute, --accent)
PALETTES = {
    'dark': dict(ACCENT=(255, 196, 61), DARK=(14, 14, 18), INK=(245, 245, 247), BG=(11, 11, 15),
                 GREY=(150, 150, 163), LIGHT=(46, 46, 56), TEXT_ACCENT=(255, 196, 61)),
    'light': dict(ACCENT=(232, 168, 20), DARK=(246, 246, 249), INK=(19, 19, 24), BG=(246, 246, 249),
                  GREY=(104, 104, 118), LIGHT=(214, 214, 222), TEXT_ACCENT=(139, 46, 230)),
}
SHADOW = 0.0            # ombre portée du texte (0 = aucune), activée sur les fonds colorés
SPEED = 1.0             # rythme : 1.0 normal, 1.2 rapide (dimension « pace »)


def set_look(spec):
    """Applique les choix visuels de la spec (style, font, pace) — ce sont des bras du bandit."""
    global STYLE, SHADOW, SPEED, MODE, LOGO
    STYLE = spec.get('style', 'mesh')
    MODE = spec.get('mode', 'dark') if spec.get('mode', 'dark') in PALETTES else 'dark'
    globals().update(PALETTES[MODE])
    LOGO = 'logo-dark.png' if MODE == 'light' else 'logo.png'
    SHADOW = 0.0 if (STYLE == 'mesh' or MODE == 'light') else .6
    if SHADOW > 0:          # fond coloré en sombre : gris éclairci, sinon l'artiste est illisible sur les reflets
        globals()['GREY'] = (208, 208, 218)
    FONTS.clear(); FONTS.update(FONT_SETS.get(spec.get('font', 'site'), FONT_SETS['site']))
    font.cache_clear()
    SPEED = {'normal': 1.0, 'fast': 1.2}.get(spec.get('pace', 'normal'), 1.0)
DUR = 15.0
SCENES = [(0.0, 2.6), (2.6, 6.0), (6.0, 10.0), (10.0, 12.4), (12.4, DUR)]
FUNCS = []


# ---------- utilitaires d'animation ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def prog(t, a, b):
    return clamp((t - a) / (b - a))


def ease_out(x):
    return 1 - (1 - x) ** 3


def back_out(x, s=1.7):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


# ---------- couleurs / dégradé ----------
def grad_color(x):
    return ACCENT


def grad_image(w, h):
    return Image.new('RGB', (w, h), TEXT_ACCENT)
    return Image.fromarray(np.ascontiguousarray(np.tile(grad_row(w)[None, :, :], (h, 1, 1))), 'RGB')


# ---------- fond ----------
def make_backdrop():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.ones((H, W, 3), np.float32) * np.array(BG, np.float32)
    for (cx, cy, s, col, al) in [(540, 760, 760, (70, 70, 96), .30), (540, 1900, 700, (40, 40, 60), .22)]:
        g = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * s * s))[..., None] * al
        img = img * (1 - g) + np.array(col, np.float32) * g
    rng = np.random.default_rng(7)  # trame statique (pas de grain temporel)
    img += rng.uniform(-.5, .5, (H, W, 1)).astype(np.float32)
    return Image.fromarray(np.ascontiguousarray(np.clip(np.rint(img), 0, 255).astype(np.uint8)), 'RGB')


BACKDROP = None


# ---------- texte ----------
@lru_cache(maxsize=None)
def font(size, kind='body'):
    return ImageFont.truetype(FONTS[kind], size)


def text_w(txt, size, kind='body'):
    l, t, r, b = font(size, kind).getbbox(txt)
    return r - l


def draw_text(img, txt, cx, cy, size, fill=None, grad=False, alpha=1.0, scale=1.0, kind='body'):
    if alpha <= .01 or scale <= .01:
        return
    fill = INK if fill is None else fill
    f = font(size, kind)
    l, t, r, b = f.getbbox(txt)
    w, h = r - l + 8, b - t + 8
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).text((4 - l, 4 - t), txt, font=f, fill=255)
    if scale != 1.0:
        w, h = max(1, int(w * scale)), max(1, int(h * scale))
        m = m.resize((w, h), Image.LANCZOS)
    if alpha < 1:
        m = m.point(lambda v: int(v * alpha))
    src = grad_image(w, h) if grad else Image.new('RGB', (w, h), fill)
    if SHADOW > 0:
        pad = max(6, size // 6)
        sm = Image.new('L', (w + 2 * pad, h + 2 * pad), 0)
        sm.paste(m, (pad, pad + max(2, size // 30)))
        sm = sm.filter(ImageFilter.GaussianBlur(max(3, size // 10))).point(lambda v: int(v * SHADOW))
        img.paste(Image.new('RGB', sm.size, (0, 0, 0)), (int(cx - w / 2) - pad, int(cy - h / 2) - pad), sm)
    img.paste(src, (int(cx - w / 2), int(cy - h / 2)), m)


def fit_size(txt, size, maxw, kind='body'):
    while size > 40 and text_w(txt, size, kind) > maxw:
        size -= 4
    return size


# ---------- formes ----------
@lru_cache(maxsize=None)
def rr_mask(w, h, r):
    S = 3
    m = Image.new('L', (w * S, h * S), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * S - 1, h * S - 1), r * S, fill=255)
    return m.resize((w, h), Image.LANCZOS)


@lru_cache(maxsize=None)
def shadow_img(w, h, r):
    pad = 90
    m = Image.new('L', (w + 2 * pad, h + 2 * pad), 0)
    ImageDraw.Draw(m).rounded_rectangle((pad, pad + 24, pad + w, pad + h + 24), r, fill=255)
    return m.filter(ImageFilter.GaussianBlur(34)).point(lambda v: int(v * .22))


def card(img, cx, cy, w, h, r=64, alpha=1.0):
    sh = shadow_img(w, h, r)
    pad = 90
    m = sh.point(lambda v: int(v * alpha))
    img.paste(Image.new('RGB', sh.size, (60, 40, 90)), (int(cx - w / 2 - pad), int(cy - h / 2 - pad)), m)
    mk = rr_mask(w, h, r).point(lambda v: int(v * alpha))
    img.paste(Image.new('RGB', (w, h), (255, 255, 255)), (int(cx - w / 2), int(cy - h / 2)), mk)


def pill(img, cx, cy, w, h, label, size, alpha=1.0, scale=1.0, fill_grad=True):
    if alpha <= .01 or scale <= .01:
        return
    W2, H2 = max(2, int(w * scale)), max(2, int(h * scale))
    mk = rr_mask(W2, H2, H2 // 2).point(lambda v: int(v * alpha))
    src = Image.new('RGB', (W2, H2), INK)
    img.paste(src, (int(cx - W2 / 2), int(cy - H2 / 2)), mk)
    draw_text(img, label, cx, cy, max(10, int(size * scale)), fill=DARK, alpha=alpha)


def star_mask(R, half=False, rot=0.0):
    S = 4
    size = int(2 * R + 8)
    big = Image.new('L', (size * S, size * S), 0)
    c = size * S / 2
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5 + rot
        rr = R * S * (1 if i % 2 == 0 else .46)
        pts.append((c + rr * math.cos(ang), c + rr * math.sin(ang) + R * S * .06))
    ImageDraw.Draw(big).polygon(pts, fill=255)
    # coins arrondis nets : léger flou puis seuil dur sur la version suréchantillonnée
    big = big.filter(ImageFilter.GaussianBlur(S * R * .03)).point(lambda v: 255 if v > 127 else 0)
    m = big.resize((size, size), Image.LANCZOS)
    if half:
        a = np.array(m)
        a[:, size // 2:] = 0
        m = Image.fromarray(a)
    return m


@lru_cache(maxsize=512)
def star_mask_c(R, half):
    return star_mask(R, half)


@lru_cache(maxsize=256)
def brand_star(h, half, empty, glass=False):
    im = Image.open(os.path.join(ASSETS, 'star.png')).convert('RGBA')
    im = im.crop(im.getchannel('A').getbbox())
    w = max(2, int(im.width * h / im.height))
    im = im.resize((w, h), Image.LANCZOS)
    if empty:
        a = im.getchannel('A')
        if glass:   # sur fond coloré : étoile vide en blanc translucide (visible sur toutes les couleurs)
            im = Image.new('RGBA', im.size, (255, 255, 255, 255))
            im.putalpha(a.point(lambda v: int(v * .30)))
        else:
            im = Image.new('RGBA', im.size, LIGHT + (255,))
            im.putalpha(a)
    if half:
        arr = np.array(im)
        arr[:, w // 2:, 3] = 0
        im = Image.fromarray(np.ascontiguousarray(arr), 'RGBA')
    return im


def star(img, cx, cy, R, amount, color, scale=1.0, empty=True, alpha=1.0):
    Rs = max(4, int(R * scale))
    if os.path.exists(os.path.join(ASSETS, 'star.png')):
        h = int(Rs * 1.45)
        layers = ([brand_star(h, False, True, SHADOW > 0)] if empty else []) + ([brand_star(h, amount < 1, False)] if amount > 0 else [])
        for im in layers:
            if alpha < 1:
                im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
            img.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
        return
    if empty:
        m = star_mask_c(Rs, False)
        if alpha < 1:
            m = m.point(lambda v: int(v * alpha))
        img.paste(Image.new('RGB', m.size, LIGHT), (int(cx - m.size[0] / 2), int(cy - m.size[1] / 2)), m)
    if amount > 0:
        m = star_mask_c(Rs, amount < 1)
        if alpha < 1:
            m = m.point(lambda v: int(v * alpha))
        img.paste(Image.new('RGB', m.size, color), (int(cx - m.size[0] / 2), int(cy - m.size[1] / 2)), m)


def grad_star(img, cx, cy, R, rot=0.0, scale=1.0, alpha=1.0):
    m = star_mask(max(4, int(R * scale)), False, rot)
    if alpha < 1:
        m = m.point(lambda v: int(v * alpha))
    img.paste(grad_image(*m.size), (int(cx - m.size[0] / 2), int(cy - m.size[1] / 2)), m)


# ---------- audio ----------
def ping_times(spec):
    out = [(1.0 + .22 * k, k) for k in range(5)]
    for i, (a0, _b) in enumerate(SCENES):
        if i == 0:
            continue
        if FUNCS[i] is scene3:
            out += [(a0 + .4 + .2 * j, 2 + j) for j in range(9)]
        else:
            out.append((a0 + .1, 3 + i))
    out.append((SCENES[-1][0] + .55, 7))
    return out


def music_plan(spec):
    """(fichier audio, début, fin) : l'extrait de l'album à l'écran. Jamais de musique générée."""
    tpl = spec.get('template', 'rate_this')
    if tpl in ('rate_this', 'quick'):
        return [(spec.get('audio'), 0.0, DUR)]
    if tpl == 'versus':
        cut = SCENES[1][0] + 2.5
        return [(spec['a'].get('audio'), 0.0, cut), (spec['b'].get('audio'), cut, DUR)]
    if tpl == 'top3':
        it = spec['items'][:3]
        s0 = SCENES[1][0]
        t1, t2 = s0 + .2 + 2.4, s0 + .2 + 4.8
        return [(it[2].get('audio'), 0.0, t1), (it[1].get('audio'), t1, t2), (it[0].get('audio'), t2, DUR)]
    # vidéo sans album présenté (app_demo...) : extrait Deezer d'un morceau (music_track) ou musique générique d'Oscar (assets/music/)
    return [(spec.get('audio') or spec.get('music') or GENERIC_MUSIC[0], 0.0, DUR)]


GENERIC_MUSIC = ['assets/music/confident-celebration.mp3', 'assets/music/launchpad.mp3', 'assets/music/bright-launch.mp3',
                 'assets/music/euphoric-groove.mp3', 'assets/music/main-groove.mp3']


def sfx_mix(buf, spec, have_music):
    """Effets CC0 de assets/sfx/ : riser avant l'ouverture, whoosh sur chaque coupe, pops sur les apparitions, impact à la
    révélation, carillon final. Niveau d'environ -15 dB sous la musique (plus fort s'il n'y a pas de musique)."""
    import audio as au
    v = .16 if have_music else .45
    k = 0
    au.hit(buf, au.sfx('riser', 0), 1.0 / SPEED + .1, vol=v * .8, lead=1)
    for t, j in ping_times(spec)[:5]:
        au.hit(buf, au.sfx('pop', j), t / SPEED, vol=v * .7, maxdur=.5)
    for i, (a0, _b) in enumerate(SCENES):
        if i == 0:
            continue
        t = a0 / SPEED
        if FUNCS[i] is scene3:
            au.hit(buf, au.sfx('impact', 0), t, vol=v * 1.1, maxdur=1.4)
            for j in range(9):
                au.hit(buf, au.sfx('click', j), (a0 + .4 + .2 * j) / SPEED, vol=v * .5, maxdur=.4)
        else:
            au.hit(buf, au.sfx('whoosh', k), max(0, t - .12), vol=v, maxdur=.9)
            au.hit(buf, au.sfx('pop', k + 2), t + .1, vol=v * .7, maxdur=.5)
            k += 1
    au.hit(buf, au.sfx('chime', 0), (SCENES[-1][0] + .55) / SPEED, vol=v * 1.1, maxdur=1.8)


def build_audio(path, spec):
    import audio as au
    sr = 44100
    buf = np.zeros(int(sr * (DUR + .5)), np.float32)
    have = False
    for rel, a, b in music_plan(spec):
        clip = au.load(rel)
        if clip is not None:
            have = True
            off = 0.0 if 'assets/music/' in (rel or '') else 6.0     # générique : depuis le début ; extrait : on saute l'intro
            au.place(buf, clip, a / SPEED, (b + (.3 if b < DUR else 0)) / SPEED, offset=off, vol=.6, fade_in=.25, fade_out=.6)
    if au.have_sfx():
        sfx_mix(buf, spec, have)
    else:                                           # bibliothèque assets/sfx/ absente : pings intégrés
        scale = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21]
        fxv = .45 if have else 1.0
        for t, k in ping_times(spec):
            f = 523.25 * 2 ** (scale[k % len(scale)] / 12)
            n = int(sr * .35)
            tt = np.arange(n) / sr
            s_ = (np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * 2 * f * tt)) * np.exp(-tt * 9) * .22 * fxv
            i = int(t / SPEED * sr)
            buf[i:i + n] += s_[:max(0, len(buf) - i)][:n]
    pcm = (np.clip(buf, -1, 1) * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())


# ---------- logo officiel (assets/logo.png = logo complet, assets/star.png = étoile seule) ----------
def asset(name):
    p = os.path.join(ASSETS, name)
    return Image.open(p).convert('RGBA') if os.path.exists(p) else None


def paste_asset(img, im, cx, cy, height, alpha=1.0, scale=1.0):
    h = max(2, int(height * scale))
    w = max(2, int(im.width * h / im.height))
    r = im.resize((w, h), Image.LANCZOS)
    if alpha < 1:
        r.putalpha(r.getchannel('A').point(lambda v: int(v * alpha)))
    img.paste(r, (int(cx - w / 2), int(cy - h / 2)), r)


# ---------- pochettes (Deezer, via tools/fetch_music.py) ----------
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


@lru_cache(maxsize=64)
def cover_img(rel, size, radius):
    p = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
    if not rel or not os.path.exists(p):
        return None
    im = Image.open(p).convert('RGB').resize((size, size), Image.LANCZOS)
    out = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    out.paste(im, (0, 0), rr_mask(size, size, radius))
    return out


def paste_cover(img, rel, cx, cy, size, alpha=1.0, scale=1.0, radius=None):
    """Colle la pochette (coins arrondis, ombre douce). Renvoie False si elle manque."""
    if not rel or alpha <= .01:
        return bool(rel)
    s_ = max(8, int(size * scale))
    im = cover_img(rel, s_, radius if radius is not None else max(6, s_ // 22))
    if im is None:
        return False
    sh = shadow_img(s_, s_, max(6, s_ // 22))
    img.paste(Image.new('RGB', sh.size, (0, 0, 0)), (int(cx - s_ / 2 - 90), int(cy - s_ / 2 - 90)), sh.point(lambda v: int(v * 2.2 * alpha)))
    if alpha < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    img.paste(im, (int(cx - s_ / 2), int(cy - s_ / 2)), im)
    return True


def has_cover(rel):
    return bool(rel) and os.path.exists(rel if os.path.isabs(rel) else os.path.join(ROOT, rel))


# ---------- scènes (fond sombre, aplats, étoiles dorées) ----------
def scene1(img, t, sp):
    lines = sp['hook']
    ys = [640, 810, 980]
    for i, line in enumerate(lines[:3]):
        a = 1.0 if i == 0 else prog(t, .12 * i, .12 * i + .22)
        sc = .9 + .1 * back_out(prog(t, .12 * i, .12 * i + .35))
        g = (i == len(lines[:3]) - 1)
        draw_text(img, line, W / 2, ys[i] + (1 - a) * 30, fit_size(line, 136, 940, 'title'), grad=g, alpha=a, scale=sc, kind='title')
    for k in range(5):
        tk = 1.0 + .22 * k
        pop = 1 + .28 * math.sin(math.pi * prog(t, tk, tk + .3))
        amt = clamp(sp.get('hook_rating', 5) - k)       # note annoncée dans l'accroche (5 par défaut)
        star(img, W / 2 + (k - 2) * 170, 1250, 72, amt if t >= tk else 0.0, ACCENT, scale=pop)


def scene2(img, t, sp):
    if has_cover(sp.get('cover')):
        return scene2_cover(img, t, sp)
    a = prog(t, 0, .3)
    pill(img, W / 2, 640 + (1 - ease_out(a)) * 40, 600, 100, sp['label'], 40, alpha=a, scale=.9 + .1 * back_out(prog(t, 0, .4)))
    title = sp['title']
    size = fit_size(title, 156, 940, 'title')
    p = ease_out(prog(t, .1, .6))
    draw_text(img, title, W / 2, 900 + (1 - p) * 80, size, alpha=p, kind='title')
    sub = f"{sp['artist']}  \u00b7  {sp['year']}"
    p2 = ease_out(prog(t, .45, .9))
    draw_text(img, sub, W / 2, 1060 + (1 - p2) * 40, fit_size(sub, 64, 940), fill=GREY, alpha=p2)
    p3 = prog(t, 1.0, 1.5)
    for k in range(5):
        star(img, W / 2 + (k - 2) * 150, 1280, 60, 0.0, ACCENT, alpha=p3)


def scene2_cover(img, t, sp):
    a = prog(t, 0, .3)
    pill(img, W / 2, 400 + (1 - ease_out(a)) * 40, 600, 100, sp['label'], 40, alpha=a, scale=.9 + .1 * back_out(prog(t, 0, .4)))
    pc = ease_out(prog(t, .05, .55))
    paste_cover(img, sp['cover'], W / 2, 830 + (1 - pc) * 60, 620, alpha=pc, scale=.94 + .06 * back_out(prog(t, .05, .6)))
    title = sp['title']
    p = ease_out(prog(t, .3, .8))
    draw_text(img, title, W / 2, 1250 + (1 - p) * 60, fit_size(title, 120, 960, 'title'), alpha=p, kind='title')
    sub = f"{sp['artist']}  \u00b7  {sp['year']}"
    p2 = ease_out(prog(t, .55, 1.0))
    draw_text(img, sub, W / 2, 1370 + (1 - p2) * 40, fit_size(sub, 58, 940), fill=GREY, alpha=p2)
    p3 = prog(t, 1.0, 1.5)
    for k in range(5):
        star(img, W / 2 + (k - 2) * 150, 1540, 58, 0.0, ACCENT, alpha=p3)


def scene3(img, t, sp):
    q = prog(t, .4, 2.4)
    val = math.floor(q * 9 + 1e-6) / 2 + (0.5 if q > 0 else 0)
    val = min(val, 4.5)
    p_in = ease_out(prog(t, 0, .4))
    draw_text(img, 'Half stars count.', W / 2, 700 + (1 - p_in) * 40, 92, alpha=p_in, kind='title')
    draw_text(img, f'{val:.1f}', W / 2, 930, 300, grad=True, alpha=p_in, kind='title')
    for k in range(5):
        amt = clamp(val - k, 0, 1)
        amt = 1.0 if amt >= 1 else (.5 if amt >= .5 else 0.0)
        star(img, W / 2 + (k - 2) * 150, 1180, 62, amt, ACCENT, alpha=p_in)
    draw_text(img, 'from 0.5 to 5', W / 2, 1330, 50, fill=GREY, alpha=prog(t, 2.2, 2.7))


def scene4(img, t, sp):
    p = ease_out(prog(t, 0, .45))
    draw_text(img, sp.get('cta1', 'Your rating?'), W / 2, 740 + (1 - p) * 60, fit_size(sp.get('cta1', 'Your rating?'), 156, 940, 'title'), grad=True, alpha=p, kind='title')
    p2 = ease_out(prog(t, .3, .75))
    l1, l2 = sp.get('cta2', ['Drop it in the', 'comments.'])
    draw_text(img, l1, W / 2, 950 + (1 - p2) * 40, 78, alpha=p2)
    draw_text(img, l2, W / 2, 1050 + (1 - p2) * 40, 78, alpha=p2)
    pb = back_out(prog(t, .6, 1.1))
    star(img, W / 2, 1330, 150, 0.5, ACCENT, scale=pb * (1 + .05 * math.sin(t * 6)))


def scene5(img, t, sp):
    s = prog(t, 0, .7)
    star_img, logo_img = asset('star.png'), asset(LOGO)
    if logo_img is not None:
        paste_asset(img, logo_img, W / 2, 900, 230, alpha=clamp(s * 3), scale=.85 + .15 * back_out(s))
        ytag = 1110
    else:
        if star_img is not None:
            paste_asset(img, star_img, W / 2, 700, 300, alpha=clamp(s * 3), scale=back_out(s))
        p = ease_out(prog(t, .45, .95))
        draw_text(img, 'Halfstar', W / 2, 1005 + (1 - p) * 40, 160, alpha=p)
        ytag = 1135
    p2 = ease_out(prog(t, .8, 1.25))
    draw_text(img, 'Rate albums. Share your taste.', W / 2, ytag, 50, fill=GREY, alpha=p2)
    pb = prog(t, 1.2, 1.7)
    pill(img, W / 2, 1320, 720, 124, 'Sign up for free', 54, alpha=clamp(pb * 2), scale=back_out(pb))
    draw_text(img, 'halfstar-app.com', W / 2, 1480, 56, alpha=prog(t, 1.5, 1.9))


def scene_versus(img, t, sp):
    items = [(sp['a'], 'A', 760, .1), (sp['b'], 'B', 1250, 1.0)]
    covers = all(has_cover(it.get('cover')) for it, _t, _y, _s in items)
    for it, tag, y, t0 in items:
        p = ease_out(prog(t, t0, t0 + .5))
        if covers:
            paste_cover(img, it['cover'], 250, y + (1 - p) * 40, 330, alpha=p)
            tx, tw = 740, 580
            draw_text(img, tag, tx, y - 130 + (1 - p) * 40, 70, grad=True, alpha=p, kind='title')
        else:
            draw_text(img, tag, 150, y + (1 - p) * 40, 120, grad=True, alpha=p, kind='title')
            tx, tw = 620, 760
        size = fit_size(it['title'], 92, tw, 'title')
        draw_text(img, it['title'], tx, y - 30 + (1 - p) * 40, size, alpha=p, kind='title')
        sub = f"{it['artist']}  \u00b7  {it['year']}"
        draw_text(img, sub, tx, y + 60 + (1 - p) * 40, fit_size(sub, 48, tw), fill=GREY, alpha=p)
    pv = prog(t, .6, 1.0)
    draw_text(img, 'VS', 250 if covers else W / 2, 1005, 100 if covers else 120, fill=GREY, alpha=clamp(pv * 2), scale=back_out(pv), kind='title')


def scene_top3(img, t, sp):
    items = sp['items'][:3]           # rang 1, 2, 3 ; révélés de 3 vers 1
    for step, idx in enumerate([2, 1, 0]):
        t0 = .2 + 2.4 * step
        p = ease_out(prog(t, t0, t0 + .5))
        y = 640 + 300 * step
        it = items[idx]
        cov = has_cover(it.get('cover'))
        draw_text(img, f'#{idx + 1}', 120 if cov else 170, y + (1 - p) * 40, 110 if cov else 130, grad=True, alpha=p, kind='title')
        if cov:
            paste_cover(img, it['cover'], 340, y + (1 - p) * 40, 230, alpha=p)
        tx, tw = (790, 500) if cov else (650, 780)
        title, dy = it['title'], (1 - p) * 40
        ts = fit_size(title, 84, tw, 'title')
        sub_y = y + 52
        if text_w(title, ts, 'title') > tw and ' ' in title:
            # titre trop long m\u00eame en petit : coup\u00e9 en 2 lignes au mot le plus proche du milieu
            words = title.split()
            cut = min(range(1, len(words)), key=lambda k: abs(len(' '.join(words[:k])) - len(title) / 2))
            l1, l2 = ' '.join(words[:cut]), ' '.join(words[cut:])
            ts = min(fit_size(l1, 64, tw, 'title'), fit_size(l2, 64, tw, 'title'))
            draw_text(img, l1, tx, y - 62 + dy, ts, alpha=p, kind='title')
            draw_text(img, l2, tx, y - 62 + ts + 4 + dy, ts, alpha=p, kind='title')
            sub_y = y - 62 + 2 * ts + 34
        else:
            draw_text(img, title, tx, y - 34 + dy, ts, alpha=p, kind='title')
        sub = f"{it['artist']}  \u00b7  {it['year']}"
        draw_text(img, sub, tx, sub_y + dy, fit_size(sub, 46, tw), fill=GREY, alpha=p)


@lru_cache(maxsize=8)
def phone_img(name, h):
    scr = Image.open(os.path.join(ASSETS, 'screens', name + '.jpg')).convert('RGB')
    bez = 18
    sw = int(scr.width * (h - 2 * bez) / scr.height)
    sh = h - 2 * bez
    scr = scr.resize((sw, sh), Image.LANCZOS)
    w = sw + 2 * bez
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    body = rr_mask(w, h, 70)
    out.paste(Image.new('RGBA', (w, h), (34, 34, 42, 255)), (0, 0), body)
    out.paste(scr, (bez, bez), rr_mask(sw, sh, 54))
    return out


def scene_phone(img, t, sp):
    p = ease_out(prog(t, 0, .6))
    cap = sp.get('caption', 'Rate every track.')
    draw_text(img, cap, W / 2, 360 + (1 - p) * 30, fit_size(cap, 92, 940, 'title'), grad=True, alpha=p, kind='title')
    ph = phone_img(sp.get('screen', 'tracks'), 1240)
    sc = .94 + .06 * ease_out(prog(t, 0, 4.5))
    im = ph.resize((int(ph.width * sc), int(ph.height * sc)), Image.LANCZOS)
    if p < 1:
        im.putalpha(im.getchannel('A').point(lambda v: int(v * p)))
    sh = shadow_img(im.width, im.height, 70)
    img.paste(Image.new('RGB', sh.size, (0, 0, 0)), (int(W / 2 - im.width / 2 - 90), int(1120 + (1 - p) * 120 - im.height / 2 - 90)), sh.point(lambda v: int(v * 2 * p)))
    img.paste(im, (int(W / 2 - im.width / 2), int(1120 + (1 - p) * 120 - im.height / 2)), im)


FUNCS_DEF = {
    'rate_this': ([(0, 2.6), (2.6, 6), (6, 10), (10, 12.4), (12.4, 15)], [scene1, scene2, scene3, scene4, scene5]),
    'quick': ([(0, 2.4), (2.4, 5.4), (5.4, 8.0)], [scene1, scene2, scene5]),
    'versus': ([(0, 2.4), (2.4, 7.4), (7.4, 9.8), (9.8, 12.4)], [scene1, scene_versus, scene4, scene5]),
    'top3': ([(0, 2.4), (2.4, 9.8), (9.8, 12.0), (12.0, 14.6)], [scene1, scene_top3, scene4, scene5]),
    'app_demo': ([(0, 2.4), (2.4, 7.4), (7.4, 9.8), (9.8, 12.4)], [scene1, scene_phone, scene4, scene5]),
}


def set_template(name):
    global SCENES, FUNCS, DUR
    SCENES, FUNCS = FUNCS_DEF[name]
    SCENES = [(float(a), float(b)) for a, b in SCENES]
    DUR = SCENES[-1][1]





def render_scene(i, t, sp, base=None):
    img = (base if base is not None else BACKDROP).copy()
    FUNCS[i](img, t, sp)
    return img


def wordmark(img, t):
    a = 1.0 - prog(t, SCENES[-1][0] - .2, SCENES[-1][0] + .2)
    if a <= .01:
        return
    logo = asset(LOGO)
    if logo is not None:
        h = 78
        w = int(logo.width * h / logo.height)
        paste_asset(img, logo, 70 + w / 2, 214, h, alpha=a)
        return
    wd = text_w('Halfstar', 54)
    draw_text(img, 'Halfstar', 84 + wd / 2, 214, 54, alpha=a)


def frame(t, sp):
    idx = max(i for i, (a, b) in enumerate(SCENES) if t >= a) if t < DUR else len(SCENES) - 1
    a0, _ = SCENES[idx]
    tl = t - a0
    base = shaders.render(STYLE, t, W, H, MODE) if (STYLE != 'mesh' or MODE == 'light') else BACKDROP
    cur = render_scene(idx, tl, sp, base)
    if idx > 0 and tl < .25:
        pa, pb_ = SCENES[idx - 1]
        prev = render_scene(idx - 1, pb_ - pa + tl, sp, base)
        k = ease_out(tl / .25)
        cur = Image.blend(prev, cur, k)
    wordmark(cur, t)
    return cur


def main():
    global BACKDROP
    spec = json.load(open(sys.argv[1]))
    set_template(spec.get('template', 'rate_this'))
    set_look(spec)
    BACKDROP = make_backdrop()
    if '--frame' in sys.argv:
        i = sys.argv.index('--frame')
        frame(float(sys.argv[i + 1]), spec).save(sys.argv[i + 2])
        return
    out = sys.argv[2]
    wav = out + '.wav'
    build_audio(wav, spec)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
           '-c:a', 'aac', '-b:a', '128k', '-t', f'{DUR / SPEED:.2f}', '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(DUR / SPEED * FPS)):
        p.stdin.write(np.ascontiguousarray(np.asarray(frame(f / FPS * SPEED, spec).convert('RGB'))).tobytes())
    p.stdin.close()
    p.wait()
    os.remove(wav)


if __name__ == '__main__':
    main()
