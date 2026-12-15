"""Outils audio communs : lecture des extraits (ffmpeg) et placement avec fondus. Aucune musique générée."""
import os, subprocess
import numpy as np

SR = 44100
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def load(rel):
    """Extrait audio -> numpy float32 mono 44,1 kHz, ou None s'il manque."""
    if not rel:
        return None
    p = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
    if not os.path.exists(p):
        return None
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def place(buf, clip, t0, t1, offset=0.0, vol=.6, fade_in=.4, fade_out=.7):
    """Copie clip[offset : offset + (t1-t0)] dans buf entre t0 et t1, avec fondus (boucle si l'extrait est trop court)."""
    if clip is None or len(clip) == 0 or t1 <= t0:
        return
    a, b = int(t0 * SR), min(len(buf), int(t1 * SR))
    n = b - a
    if n <= 0:
        return
    o = int(offset * SR) % len(clip)
    idx = (np.arange(n) + o) % len(clip)
    seg = clip[idx].astype(np.float32)
    env = np.ones(n, np.float32)
    fi, fo = int(fade_in * SR), int(fade_out * SR)
    k = min(fi, n)
    if k:
        env[:k] = np.linspace(0, 1, k)
    if fo and fo < n:
        env[-fo:] *= np.linspace(1, 0, fo)
    peak = np.max(np.abs(seg)) or 1.0
    buf[a:b] += seg / max(peak, .3) * vol * env


# ---------- effets sonores CC0 (assets/sfx/, téléchargés par tools/fetch_sfx.py) ----------
SFX_DIR = os.path.join(ROOT, 'assets', 'sfx')
_SFX_CACHE = {}


def sfx(prefix, k=0):
    """Effet sonore <prefix>-<n>.mp3 (le k-ième, en boucle), normalisé à 1,0 de crête ; None si la bibliothèque est absente."""
    try:
        files = sorted(f for f in os.listdir(SFX_DIR) if f.startswith(prefix + '-') and f.endswith('.mp3'))
    except OSError:
        return None
    if not files:
        return None
    f = files[k % len(files)]
    if f not in _SFX_CACHE:
        clip = load(os.path.join(SFX_DIR, f))
        if clip is not None and len(clip):
            clip = clip / (np.max(np.abs(clip)) or 1.0)
        _SFX_CACHE[f] = clip
    return _SFX_CACHE[f]


def have_sfx():
    return sfx('whoosh') is not None and sfx('pop') is not None


def hit(buf, clip, t, vol=.2, maxdur=1.6, lead=0.0):
    """Mixe l'effet dans buf à t secondes. lead > 0 : l'effet se termine à t (riser qui monte jusqu'à la coupe)."""
    if clip is None or t < -2:
        return
    clip = clip[:int(maxdur * SR)].copy()
    fo = min(len(clip) // 3, int(.12 * SR))
    if fo:
        clip[-fo:] *= np.linspace(1, 0, fo)
    start = t - len(clip) / SR if lead else t
    i = int(start * SR)
    if i < 0:
        clip = clip[-i:]
        i = 0
    n = min(len(clip), len(buf) - i)
    if n > 0:
        buf[i:i + n] += clip[:n] * vol
