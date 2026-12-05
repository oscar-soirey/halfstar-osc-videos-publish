#!/usr/bin/env python3
"""Moteur d'apprentissage par renforcement (bandit) pour les vidéos Halfstar.

  python3 tools/learn.py choose            -> JSON des choix du prochain post court (template, genre, créneau)
  python3 tools/learn.py choose --long     -> JSON des choix de la prochaine vidéo longue YouTube (thème, nombre, créneau)
  python3 tools/learn.py add POST.json     -> ajoute un post dans state/posts.json
  python3 tools/learn.py metrics ID FILE   -> enregistre les métriques (JSON) d'un post, calcule la récompense
  python3 tools/learn.py summary           -> tableau des bras (n, récompense moyenne) + posts en attente de mesure

Les vidéos courtes (Instagram, TikTok, YouTube Shorts) et les vidéos longues (YouTube, 1 par semaine, champ
"kind": "long") ont chacune leurs propres bras. Chaque dimension est un bandit indépendant : UCB1 avec exploration forcée
(au moins 2 essais par bras) et 20 % d'exploration aléatoire pour continuer à tester des choses nouvelles.
"""
import json, math, os, random, sys, datetime

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
STATE = os.path.join(ROOT, 'state', 'posts.json')
DIMS = {
    'template': ['rate_this', 'quick', 'versus', 'top3', 'app_demo'],
    'genre': ['hip-hop', 'pop', 'rock', 'electronic', 'r&b', 'indie'],
    'slot': ['12:30', '19:00', '21:30'],            # heure de Paris
    # éléments visuels (voir tools/shaders.py et tools/make_video.py) : la spec reçoit ces valeurs telles quelles
    'style': ['mesh', 'orb', 'silk', 'bars', 'halo'],   # fond animé aux couleurs Halfstar (tools/shaders.py)
    'font': ['site', 'grotesk'],                    # site = Palatino/Segoe (rendu Windows du site) ; grotesk = Inter Display
    'pace': ['normal', 'fast'],                     # fast = toute la vidéo accélérée de 20 %
    'mode': ['dark', 'light'],                      # mode sombre ou clair, pour toute la vidéo
}
DIMS_LONG = {
    'theme': ['genre', 'decade', 'anniversary', 'mixed'],   # genre: 10 classiques d'un genre ; decade: une décennie ;
                                                         # anniversary: albums qui ont 10/20/30 ans cette année ; mixed: tous genres
    'count': ['10', '15'],                                # nombre d'albums dans la liste
    'slot': ['Sat 17:00', 'Sun 11:00', 'Sun 18:00'],      # heure de Paris
    'style': ['mesh', 'orb', 'silk', 'bars', 'halo'],
    'font': ['site', 'grotesk'],
    'timer': ['6', '8', '10'],                            # secondes pour noter chaque album
    'mode': ['dark', 'light'],
}
EPSILON, UCB_C, MIN_TRIES = 0.20, 0.5, 2


def load():
    if not os.path.exists(STATE):
        return {'dims': DIMS, 'posts': []}
    d = json.load(open(STATE, encoding='utf-8'))
    d['dims'] = DIMS            # les bras connus viennent du code
    d['dims_long'] = DIMS_LONG
    return d


def dims_for(kind):
    return DIMS_LONG if kind == 'long' else DIMS


def kind_of(p):
    return p.get('kind', 'short')


def save(d):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(d, open(STATE, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


def c01(x):
    return max(0.0, min(1.0, x))


def reward(m, duration):
    """Récompense 0..1, moyenne des plateformes mesurées.
    0.45 rétention (temps moyen / durée) + 0.25 engagement (interactions / vues)
    + 0.15 portée (log des vues) + 0.15 abonnés gagnés."""
    rs = []
    for plat, x in m.items():
        views = float(x.get('views') or 0)
        if views <= 0:
            continue
        watch = c01(float(x.get('avg_watch_s') or 0) / max(1.0, duration))
        inter = float(x.get('likes') or 0) + float(x.get('comments') or 0) + float(x.get('shares') or 0) + float(x.get('saves') or 0)
        eng = c01((inter / views) * 10)
        reach = c01(math.log10(1 + views) / 4)
        fol = c01(float(x.get('new_followers') or 0) / 3)
        rs.append(.45 * watch + .25 * eng + .15 * reach + .15 * fol)
    return round(sum(rs) / len(rs), 4) if rs else None


def stats(d, kind='short'):
    D = dims_for(kind)
    out = {k: {a: [0, 0.0] for a in v} for k, v in D.items()}
    for p in d['posts']:
        r = p.get('reward')
        if r is None or kind_of(p) != kind:
            continue
        for k in D:
            a = p.get('arms', {}).get(k)
            if a in out[k]:
                out[k][a][0] += 1
                out[k][a][1] += r
    return out


def choose(d, kind='short', rng=random):
    st = stats(d, kind)
    pick, why = {}, {}
    posts = [p for p in d['posts'] if kind_of(p) == kind]
    for k, arms in dims_for(kind).items():
        s = st[k]
        scheduled = {a: sum(1 for p in posts if p.get('arms', {}).get(k) == a) for a in arms}
        under = [a for a in arms if scheduled[a] < MIN_TRIES]
        if under:
            m = min(scheduled[a] for a in under)
            pick[k] = rng.choice([a for a in under if scheduled[a] == m]); why[k] = 'exploration forcée'
        elif rng.random() < EPSILON:
            pick[k] = rng.choice(arms); why[k] = 'exploration aléatoire'
        else:
            N = sum(n for n, _ in s.values()) or 1
            def score(a):
                n, tot = s[a]
                return (tot / n + UCB_C * math.sqrt(math.log(N + 1) / n)) if n else 9
            pick[k] = max(arms, key=score); why[k] = 'UCB (exploitation + incertitude)'
    return {'kind': kind, 'choice': pick, 'why': why}


def summary(d):
    lines = []
    for kind in ('short', 'long'):
      for k, arms in stats(d, kind).items():
        lines.append(f'[{kind} / {k}]')
        for a, (n, tot) in arms.items():
          lines.append(f'  {a:12s} n={n}  récompense moyenne={(tot / n if n else float("nan")):.3f}')
    pend = [p['id'] for p in d['posts'] if p.get('reward') is None]
    lines.append('en attente de mesure: ' + (', '.join(pend) or 'aucun'))
    return '\n'.join(lines)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'summary'
    d = load()
    if cmd == 'choose':
        print(json.dumps(choose(d, 'long' if '--long' in sys.argv else 'short'), indent=1, ensure_ascii=False))
    elif cmd == 'add':
        post = json.load(open(sys.argv[2], encoding='utf-8'))
        d['posts'] = [p for p in d['posts'] if p['id'] != post['id']] + [post]
        save(d); print('ajouté', post['id'])
    elif cmd == 'metrics':
        pid, m = sys.argv[2], json.load(open(sys.argv[3], encoding='utf-8'))
        for p in d['posts']:
            if p['id'] == pid:
                p['metrics'] = m
                p['reward'] = reward(m, float(p.get('duration_s', 15)))
                p['measured_at'] = datetime.datetime.utcnow().isoformat(timespec='seconds') + 'Z'
                save(d); print(pid, 'récompense =', p['reward']); break
        else:
            sys.exit('post inconnu: ' + pid)
    else:
        print(summary(d))
