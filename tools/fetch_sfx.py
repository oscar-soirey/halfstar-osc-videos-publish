#!/usr/bin/env python3
"""Télécharge la bibliothèque d'effets sonores CC0 dans assets/sfx/ (sons Freesound, via l'API publique Openverse).

Usage : python3 tools/fetch_sfx.py [--force] [--add "requête" nom]

- Seuls les sons sous licence CC0 sont gardés (filtre license=cc0 ; on revérifie le champ license de chaque résultat).
- Chaque son est enregistré dans assets/sfx/<catégorie>-<n>.mp3 et listé dans assets/sfx/CREDITS.md
  (identifiant Freesound, auteur, licence, lien).
- Cache : un fichier déjà présent n'est pas retéléchargé (sauf --force). La bibliothèque est versionnée dans git.
- Domaines à autoriser dans le réseau : api.openverse.org et cdn.freesound.org.
- Code de sortie 2 si une catégorie reste vide.
"""
import json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SFX = os.path.join(ROOT, 'assets', 'sfx')
UA = {'User-Agent': 'halfstar-video-bot/1.0'}

# catégorie -> (requêtes Openverse, durée min / max en ms, nombre de sons voulus)
WANTED = {
    'whoosh': (['whoosh', 'swoosh transition', 'swish'], 250, 1500, 3),
    'impact': (['impact hit', 'cinematic hit', 'boom'], 300, 2500, 2),
    'riser': (['riser', 'tension riser', 'sweep up'], 1000, 4000, 2),
    'pop': (['pop', 'ui pop', 'bubble pop'], 60, 700, 3),
    'click': (['ui click', 'button click', 'tick'], 30, 400, 2),
    'chime': (['chime success', 'bell chime', 'magic chime'], 400, 2500, 2),
    'tick': (['clock tick', 'ticking'], 40, 500, 1),
}


def get_json(url):
    # Openverse limite le débit (HTTP 429) : pause entre les requêtes et nouvelles tentatives espacées
    for wait in (0, 6, 15, 30, 60):
        time.sleep(wait or 1.5)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
    raise RuntimeError('Openverse : trop de requêtes (429)')


def download(url, path):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r, open(path, 'wb') as f:
        f.write(r.read())


def duration_ok(path):
    try:
        out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                             capture_output=True, text=True, check=True).stdout.strip()
        return float(out) > 0.02
    except Exception:
        return False


def candidates(queries, dmin, dmax):
    seen = set()
    for q in queries:
        url = ('https://api.openverse.org/v1/audio/?' + urllib.parse.urlencode(
            {'q': q, 'license': 'cc0', 'source': 'freesound', 'page_size': 20}))
        try:
            res = get_json(url).get('results', [])
        except Exception as e:
            print('  recherche impossible :', q, e)
            continue
        for r in res:
            if r['id'] in seen or (r.get('license') or '').lower() != 'cc0':
                continue
            d = r.get('duration') or 0
            if not (dmin <= d <= dmax) or not r.get('url'):
                continue
            seen.add(r['id'])
            yield r


def read_credits():
    p = os.path.join(SFX, 'CREDITS.md')
    rows = {}
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            m = re.match(r'\| `([^`]+)` \|', line)
            if m:
                rows[m.group(1)] = line.rstrip('\n')
    return rows


def write_credits(rows):
    head = ['# Effets sonores : crédits', '',
            'Tous les sons sont **CC0** (Creative Commons Zero, domaine public), récupérés sur Freesound via Openverse '
            'par `tools/fetch_sfx.py`. Aucune attribution n\'est requise ; elle est notée ici par transparence.', '',
            '| Fichier | Freesound | Auteur | Titre | Licence |', '|---|---|---|---|---|']
    open(os.path.join(SFX, 'CREDITS.md'), 'w', encoding='utf-8').write('\n'.join(head + [rows[k] for k in sorted(rows)]) + '\n')


def fetch_category(cat, queries, dmin, dmax, count, rows, force):
    got = 0
    for r in candidates(queries, dmin, dmax):
        if got >= count:
            break
        name = f'{cat}-{got + 1}.mp3'
        path = os.path.join(SFX, name)
        if os.path.exists(path) and not force and name in rows:
            got += 1
            continue
        try:
            download(r['url'], path)
        except Exception as e:
            print('  échec', name, e)
            continue
        if not duration_ok(path):
            os.remove(path)
            continue
        fsid = (r.get('foreign_landing_url') or '').rstrip('/').split('/')[-1]
        title = (r.get('title') or '').replace('|', '/')[:60]
        rows[name] = (f"| `{name}` | [{fsid}]({r.get('foreign_landing_url')}) | {(r.get('creator') or '?').replace('|', '/')} "
                      f"| {title} | CC0 |")
        print(f"  ok {name} <- {title} ({r.get('creator')})")
        got += 1
    return got


def main():
    force = '--force' in sys.argv
    os.makedirs(SFX, exist_ok=True)
    rows = read_credits()
    wanted = dict(WANTED)
    if '--add' in sys.argv:                       # ajoute une catégorie : --add "requête" nom
        i = sys.argv.index('--add')
        wanted = {sys.argv[i + 2]: ([sys.argv[i + 1]], 50, 3000, 2)}
    ok = True
    for cat, (queries, dmin, dmax, count) in wanted.items():
        n = fetch_category(cat, queries, dmin, dmax, count, rows, force)
        print(f'{cat}: {n}/{count}')
        ok &= n > 0
    write_credits(rows)
    sys.exit(0 if ok else 2)


if __name__ == '__main__':
    main()
