#!/usr/bin/env python3
"""Récupère l'extrait audio (preview Deezer de 30 s) et la pochette de chaque album d'une spec, et les ajoute à la spec.

Usage : python3 tools/fetch_music.py specs/NNN-slug.json [--force]

Pour chaque album de la spec (champ racine title/artist, a/b de "versus", ou items[]) :
  1. cherche l'album sur l'API publique Deezer (api.deezer.com) ;
  2. choisit un morceau : celui du champ "track" s'il existe, sinon le morceau le mieux noté
     par les utilisateurs Halfstar s'il est fourni dans "halfstar_best_track", sinon le plus écouté (rank Deezer) ;
  3. télécharge l'extrait dans music/<album deezer>-<morceau>.mp3 (cache : pas de retéléchargement) ;
  4. télécharge la pochette (1000x1000) dans covers/<album deezer>.jpg (cache, ignoré par git) ;
  5. écrit dans la spec : "audio", "track", "deezer_album_id", "cover".
Vidéo sans album : champ "music_track" {artist, track} -> extrait Deezer de ce morceau (champ "audio").
Aucune musique n'est jamais générée par le code : sans extrait, la vidéo n'a que les effets sonores.
Les domaines api.deezer.com et *.dzcdn.net doivent être autorisés dans le réseau de la session.
Code de sortie 2 si au moins un extrait manque.
"""
import json, os, re, sys, urllib.parse, urllib.request, unicodedata

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
MUSIC = os.path.join(ROOT, 'music')
COVERS = os.path.join(ROOT, 'covers')
UA = {'User-Agent': 'halfstar-video-bot/1.0'}


def get_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
        return json.load(r)


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def find_album(title, artist):
    for q in (f'artist:"{artist}" album:"{title}"', f'{artist} {title}'):
        res = get_json('https://api.deezer.com/search/album?limit=10&q=' + urllib.parse.quote(q)).get('data', [])
        best, score = None, -1
        for a in res:
            s = (norm(a['title']) == norm(title)) * 2 + (norm(title) in norm(a['title'])) + (norm(a['artist']['name']) == norm(artist)) * 2
            s += a.get('nb_tracks', 0) > 4          # préfère l'album à un single du même nom
            if s > score:
                best, score = a, s
        if best and score >= 3:
            return best
    return None


def pick_track(album_id, wanted=None):
    tracks = get_json(f'https://api.deezer.com/album/{album_id}/tracks?limit=100').get('data', [])
    tracks = [t for t in tracks if t.get('preview')]
    if not tracks:
        return None
    if wanted:
        for t in tracks:
            if norm(t['title']).startswith(norm(wanted)):
                return t
    return max(tracks, key=lambda t: t.get('rank', 0))


def download(url, path):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r, open(path, 'wb') as f:
        f.write(r.read())


def fetch(item, force=False):
    if (item.get('audio') and os.path.exists(os.path.join(ROOT, item['audio'])) and item.get('cover')
            and os.path.exists(os.path.join(ROOT, item['cover'])) and not force):
        return True
    if item.get('album_id'):            # id Deezer imposé (ex. édition d'origine plutôt qu'un réenregistrement)
        alb = get_json(f'https://api.deezer.com/album/{item["album_id"]}')
        alb = alb if alb.get('id') else None
    else:
        alb = find_album(item['title'], item['artist'])
    if not alb:
        print('  album introuvable sur Deezer :', item['title'], '-', item['artist']); return False
    t = pick_track(alb['id'], item.get('track') or item.get('halfstar_best_track'))
    if not t:
        print('  pas d\'extrait pour', item['title']); return False
    os.makedirs(MUSIC, exist_ok=True)
    rel = f"music/{alb['id']}-{t['id']}.mp3"
    path = os.path.join(ROOT, rel)
    if force or not os.path.exists(path):
        download(t['preview'], path)
    item.update({'audio': rel, 'track': t['title'], 'deezer_album_id': str(alb['id'])})
    cov = alb.get('cover_xl') or alb.get('cover_big')
    if cov:
        os.makedirs(COVERS, exist_ok=True)
        crel = f"covers/{alb['id']}.jpg"
        if force or not os.path.exists(os.path.join(ROOT, crel)):
            download(cov, os.path.join(ROOT, crel))
        item['cover'] = crel
    print(f"  ok {item['title']} -> {t['title']} ({rel})")
    return True


def albums(spec):
    if spec.get('items'):
        return spec['items']
    if spec.get('a'):
        return [spec['a'], spec['b']]
    return [spec] if spec.get('title') else []


def fetch_track(spec, force=False):
    """Vidéo sans album (app_demo...) : spec["music_track"] = {"artist": ..., "track": ...} -> extrait Deezer du morceau, écrit "audio"."""
    mt = spec.get('music_track')
    if not mt:
        return True
    if spec.get('audio') and os.path.exists(os.path.join(ROOT, spec['audio'])) and not force:
        return True
    if mt.get('id'):                    # id Deezer imposé (ex. version non explicite d'un morceau)
        t = get_json(f'https://api.deezer.com/track/{mt["id"]}')
        res = [t] if t.get('preview') else []
    else:
        for q in (f'artist:"{mt["artist"]}" track:"{mt["track"]}"', f'{mt["artist"]} {mt["track"]}'):
            res = get_json('https://api.deezer.com/search/track?limit=10&q=' + urllib.parse.quote(q)).get('data', [])
            res = [t for t in res if t.get('preview') and norm(t['title']).startswith(norm(mt['track']))
                   and norm(mt['artist']) in norm(t['artist']['name'])]
            if res:
                break
    if not res:
        print('  morceau introuvable sur Deezer :', mt); return False
    t = max(res, key=lambda t: t.get('rank', 0))
    os.makedirs(MUSIC, exist_ok=True)
    rel = f"music/track-{t['id']}.mp3"
    if force or not os.path.exists(os.path.join(ROOT, rel)):
        download(t['preview'], os.path.join(ROOT, rel))
    spec.update({'audio': rel, 'track': t['title']})
    print(f"  ok musique {mt['artist']} - {t['title']} ({rel})")
    return True


if __name__ == '__main__':
    p = sys.argv[1]
    spec = json.load(open(p, encoding='utf-8'))
    ok = True
    for it in albums(spec):
        try:
            ok &= fetch(it, '--force' in sys.argv)
        except Exception as e:          # réseau refusé, API indisponible...
            print('  échec', it.get('title'), ':', e); ok = False
    try:
        ok &= fetch_track(spec, '--force' in sys.argv)
    except Exception as e:
        print('  échec musique :', e); ok = False
    json.dump(spec, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    sys.exit(0 if ok else 2)
