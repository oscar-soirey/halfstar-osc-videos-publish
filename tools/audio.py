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
