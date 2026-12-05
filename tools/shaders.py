"""Fonds animés procéduraux (« shaders » calculés en numpy) aux couleurs de Halfstar.

Identité Halfstar (site et app) : fond encre très sombre #0c0c11, cartes #15151d, accent violet #a855f7,
dégradé signature ambre #fbbf24 -> corail #fb7a55 -> rose #ec4899 -> violet #a855f7, utilisé en touches
lumineuses (orbe du blind test, petits titres). Le noir domine, le dégradé fait la lumière.
Mise en scène inspirée des bilans musicaux annuels (grandes formes liquides, barres, grain), sans élément de marque d'un tiers.

render(style, t, W, H) -> PIL.Image RGB. Styles (dimension « style » du bandit) :
  mesh   : encre sombre avec deux lueurs violettes très douces (référence sobre)
  orb    : grand orbe au dégradé Halfstar, ombré comme une sphère, halo, qui dérive lentement (clin d'œil au blind test)
  silk   : soie liquide (bruit fractal déformé en deux passes), reflets du dégradé Halfstar sur fond encre
  bars   : barres horizontales en escalier, chacune portant le dégradé Halfstar, qui glissent ; bas de l'écran dans le noir
  halo   : grande étoile Halfstar floue et lumineuse qui tourne lentement derrière le contenu

Qualité : bruit fractal périodique précalculé (5 octaves, interpolation quintique) échantillonné en bilinéaire,
calcul en 1/3 de résolution puis agrandissement bicubique, halo (bloom) sur les hautes lumières, grain fin, vignette.
"""
import math
import os
from functools import lru_cache

import numpy as np
from PIL import Image, ImageFilter

STYLES = ['mesh', 'orb', 'silk', 'bars', 'halo']

INK = np.array([12, 12, 17], np.float32)          # #0c0c11
CARD = np.array([21, 21, 29], np.float32)          # #15151d
GRAD = [(0.00, (251, 191, 36)), (0.32, (251, 122, 85)), (0.62, (236, 72, 153)), (1.00, (168, 85, 247))]
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')


def _pal(stops, v):
    v = np.clip(v, 0, 1)
    pos = np.array([s[0] for s in stops], np.float32)
    cols = np.array([s[1] for s in stops], np.float32)
    out = np.empty(np.shape(v) + (3,), np.float32)
    for c in range(3):
        out[..., c] = np.interp(v, pos, cols[:, c])
    return out


def _grad(v):
    """Dégradé signature Halfstar, v 0..1."""
    return _pal(GRAD, v)


# ---------- bruit fractal périodique (texture précalculée) ----------
@lru_cache(maxsize=2)
def _noise_tex(n=256, octaves=5, seed=3):
    rng = np.random.default_rng(seed)
    tex = np.zeros((n, n), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        cells = 4 * 2 ** o
        lat = rng.random((cells, cells)).astype(np.float32)
        c = np.arange(n, dtype=np.float32) * cells / n
        i0 = np.floor(c).astype(int)
        f = c - i0
        f = f * f * f * (f * (f * 6 - 15) + 10)          # interpolation quintique (pas d'artefacts de grille)
        i1 = (i0 + 1) % cells
        a = lat[i0][:, i0]; b = lat[i0][:, i1]; cc = lat[i1][:, i0]; d = lat[i1][:, i1]
        fx, fy = f[None, :], f[:, None]
        tex += amp * ((a * (1 - fx) + b * fx) * (1 - fy) + (cc * (1 - fx) + d * fx) * fy)
        tot += amp
        amp *= .5
    tex /= tot
    return (tex - tex.min()) / (tex.max() - tex.min())


def _sample(tex, u, v):
    """Échantillonnage bilinéaire périodique ; u, v en « tuiles » (1.0 = une texture)."""
    n = tex.shape[0]
    x = (u * n) % n; y = (v * n) % n
    x0 = np.floor(x).astype(np.int32); y0 = np.floor(y).astype(np.int32)
    fx = x - x0; fy = y - y0
    x0 %= n; y0 %= n                                   # arrondi flottant : x peut valoir exactement n
    x1 = (x0 + 1) % n; y1 = (y0 + 1) % n
    return ((tex[y0, x0] * (1 - fx) + tex[y0, x1] * fx) * (1 - fy) + (tex[y1, x0] * (1 - fx) + tex[y1, x1] * fx) * fy)


@lru_cache(maxsize=8)
def _grid(w, h):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    return x / w, y / h


# ---------- styles (renvoient une image float 0..255) ----------
def _mesh(t, w, h):
    x, y = _grid(w, h)
    ar = w / h
    img = np.broadcast_to(INK, (h, w, 3)).copy()
    for cx, cy, s, col, al, sp in [(.5, .3, .5, (88, 50, 140), .35, .05), (.9, 1.0, .45, (60, 34, 96), .30, .04)]:
        cx2 = cx + .05 * math.sin(t * sp * 6.28); cy2 = cy + .04 * math.cos(t * sp * 5.1)
        g = np.exp(-(((x - cx2) * ar) ** 2 + (y - cy2) ** 2) / (2 * s * s))[..., None] * al
        img = img * (1 - g) + np.array(col, np.float32) * g
    return img


def _orb(t, w, h):
    x, y = _grid(w, h)
    ar = w / h
    X, Y = x * ar, y
    port = ar < 1
    R = .32 if port else .28
    cx = (.70 if port else .97) * ar + .03 * math.sin(t * .35)       # 16:9 : coin haut droit, hors du texte
    cy = (.26 if port else .10) + .025 * math.cos(t * .28)
    dx, dy = X - cx, Y - cy
    d = np.sqrt(dx * dx + dy * dy) / R
    tex = _noise_tex()
    wob = (_sample(tex, X * .8 + t * .02, Y * .8 - t * .015) - .5) * .25
    g = np.clip((dx - dy) / (2 * R) * .9 + .5 + wob + .08 * math.sin(t * .4), 0, 1)
    col = _grad(g)
    nz = np.sqrt(np.clip(1 - d * d, 0, 1))                     # normale z de la sphère
    light = .55 + .45 * np.clip((-dx * .5 - dy * .7) / R + nz * .6, 0, 1.2)
    sphere = col * light[..., None]
    edge = np.clip((1 - d) / .012, 0, 1)[..., None]           # bord net et lisse
    img = INK * (1 - edge) + sphere * edge
    halo = np.exp(-np.clip(d - 1, 0, None) * 3.2)[..., None] * (1 - edge) * .55
    img = img + _grad(np.clip(g, .4, 1)) * halo * .55
    c2x, c2y, r2 = (.12 if port else .06) * ar, (.95 if port else .88), R * .14
    d2 = np.sqrt((X - c2x - .02 * math.sin(t * .5)) ** 2 + (Y - c2y) ** 2) / r2
    e2 = np.clip((1 - d2) / .05, 0, 1)[..., None] * (.8 if port else 0.0)   # petit orbe : vertical seulement
    img = img * (1 - e2) + _grad(np.full_like(d2, .75)) * (.6 + .4 * np.sqrt(np.clip(1 - d2 * d2, 0, 1)))[..., None] * e2
    return img


def _silk(t, w, h):
    x, y = _grid(w, h)
    ar = w / h
    tex = _noise_tex(256, 3, 7)                      # bruit doux : grands plis de soie
    k = .32 if ar < 1 else .18                  # même taille de plis en vertical et en 16:9
    X, Y = x * ar * k, y * k
    s = t * .012
    qx = _sample(tex, X + s, Y - s * .7)
    qy = _sample(tex, X + 5.2 - s * .5, Y + 1.3 + s)
    rx = _sample(tex, X + .9 * qx + 1.7 + s * .6, Y + .9 * qy + 9.2)
    ry = _sample(tex, X + .9 * qx + 8.3, Y + .9 * qy + 2.8 - s * .4)
    f = _sample(tex, X + .8 * rx, Y + .8 * ry)
    f = np.clip((f - .3) / .4, 0, 1)
    f = f * f * (3 - 2 * f)                                    # adoucit les transitions
    gy, gx = np.gradient(f)
    sheen = np.clip(.45 + (gx * w - gy * h) * .35, 0, 1)
    band = np.clip((f - .35) / .5, 0, 1) ** 1.4
    col = _grad(np.clip(rx * 1.2 - .1, 0, 1))
    img = INK + (col * (.35 + .65 * sheen[..., None]) - INK) * band[..., None]
    img += (CARD - INK) * (1 - band[..., None]) * f[..., None]
    return img


def _bars(t, W, H):
    """Pleine résolution (bords nets) : une ligne calculée par barre."""
    nb = 7
    bh = H / nb
    out = np.broadcast_to(INK, (H, W, 3)).copy()
    xs = np.arange(W, dtype=np.float32) / W
    for i in range(nb):
        end = .30 + .09 * i + .035 * math.sin(t * .8 + i * .9)
        k = np.clip(xs / end, 0, 1)
        lo = i / (nb - 1)                                      # barres hautes : ambre -> rose ; basses : rose -> violet
        row = _grad(np.clip(lo * .55 + (1 - k) * .45, 0, 1))
        fade = np.clip((end - xs) / (end * .35), 0, 1) ** .5
        row = INK + (row - INK) * fade[:, None]
        dim = (1.0 - i / (nb - 1)) ** 1.1 * .85 + .12
        y0, y1 = int(i * bh), int((i + 1) * bh)
        gap = max(2, int(bh * .06))
        out[y0:y1 - gap] = INK + (row - INK) * dim
    return out


@lru_cache(maxsize=4)
def _star_mask(size):
    im = Image.open(os.path.join(ASSETS, 'star.png')).convert('RGBA')
    a = im.getchannel('A')
    a = a.crop(a.getbbox()).resize((size, size), Image.LANCZOS)
    return a


def _halo(t, w, h):
    ar = w / h
    img = np.broadcast_to(INK, (h, w, 3)).copy().astype(np.float32)
    S0 = int(min(w, h) * (.8 if ar < 1 else .7))
    S = int(S0 * 1.5)
    m = Image.new('L', (S, S), 0)
    m.paste(_star_mask(S0), ((S - S0) // 2, (S - S0) // 2))
    m = m.rotate(t * 4.0, resample=Image.BICUBIC)
    a = np.asarray(m.filter(ImageFilter.GaussianBlur(S * .06)), np.float32) / 255
    a2 = np.asarray(m.filter(ImageFilter.GaussianBlur(S * .012)), np.float32) / 255
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32) / S
    col = _grad(np.clip((xx + (1 - yy)) * .5 + .1 * math.sin(t * .3), 0, 1))
    star = col * (a[..., None] * .45 + a2[..., None] * .35)
    cx = int(w * (.62 if ar < 1 else .93) - S / 2); cy = int(h * (.28 if ar < 1 else .12) - S / 2)
    x0, y0 = max(cx, 0), max(cy, 0)
    x1, y1 = min(cx + S, w), min(cy + S, h)
    img[y0:y1, x0:x1] += star[y0 - cy:y1 - cy, x0 - cx:x1 - cx]
    return img


SHADERS = {'mesh': (_mesh, 4), 'orb': (_orb, 3), 'silk': (_silk, 3), 'bars': (_bars, 1), 'halo': (_halo, 3)}
BRIGHT = {'mesh': 1.0, 'orb': .9, 'silk': 1.0, 'bars': .85, 'halo': 1.0}


@lru_cache(maxsize=4)
def _grain(W, H, k):
    rng = np.random.default_rng(100 + k)
    return rng.normal(0, 3.2, (H, W, 1)).astype(np.float32)


@lru_cache(maxsize=4)
def _vignette(W, H):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W / 2) / (W * .8)) ** 2 + ((y - H / 2) / (H * .8)) ** 2)
    return np.clip(1.04 - .38 * d ** 2, .55, 1)[..., None]


def _bloom(arr):
    """Halo doux sur les hautes lumières."""
    lum = arr.mean(axis=2, keepdims=True)
    hi = np.clip((lum - 110) / 120, 0, 1) * arr
    im = Image.fromarray(np.clip(hi, 0, 255).astype(np.uint8), 'RGB')
    r = max(2, min(arr.shape[:2]) // 18)
    b = np.asarray(im.filter(ImageFilter.GaussianBlur(r)), np.float32)
    return arr + b * .6


PAPER = np.array([246, 246, 249], np.float32)     # #f6f6f9, fond du site en mode clair


def _to_light(arr):
    """Passe une image sombre en version claire : le noir devient papier, les lumières deviennent des couleurs
    posées sur le papier (même dessin, même dégradé Halfstar, en plus doux)."""
    glow = np.clip((arr - INK).max(axis=2, keepdims=True) / 170.0, 0, 1)
    col = np.clip(arr * (1.0 / np.maximum(arr.max(axis=2, keepdims=True), 1)) * 255, 0, 255)   # teinte pleine
    return PAPER * (1 - glow * .62) + col * glow * .62


def render(style, t, W, H, mode='dark'):
    fn, div = SHADERS.get(style, SHADERS['mesh'])
    if div == 1:
        base = fn(t, W, H)
    else:
        w, h = max(16, W // div), max(16, H // div)
        low = _bloom(fn(t, w, h))
        base = np.asarray(Image.fromarray(np.clip(low, 0, 255).astype(np.uint8), 'RGB').resize((W, H), Image.BICUBIC), np.float32)
    if mode == 'light':
        out = _to_light(base * BRIGHT.get(style, 1.0)) * (.97 + .03 * _vignette(W, H)) + _grain(W, H, int(t * 12) % 4) * .6
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGB')
    out = base * BRIGHT.get(style, 1.0) * _vignette(W, H) + _grain(W, H, int(t * 12) % 4)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGB')


if __name__ == '__main__':
    import sys, time
    W, H = (1920, 1080) if '--long' in sys.argv else (1080, 1920)
    for st in STYLES:
        t0 = time.time()
        for k in range(4):
            im = render(st, 2.0 + k * .25, W, H)
        print(st, f'{(time.time() - t0) / 4 * 1000:.0f} ms/frame')
        im.save(f'/tmp/shader_{st}{"_long" if "--long" in sys.argv else ""}.png')
        render(st, 2.5, W, H, 'light').save(f'/tmp/shader_{st}_light{"_long" if "--long" in sys.argv else ""}.png')
