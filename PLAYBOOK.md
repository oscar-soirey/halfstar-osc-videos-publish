# PLAYBOOK : publication automatique Halfstar (Instagram + TikTok)

Ce fichier est la mémoire opérationnelle. Chaque exécution de la tâche planifiée (2 fois par semaine)
repart de zéro : lis ce fichier, `LEARNINGS.md` et `state/posts.json` avant toute action.

Objectif : faire grandir les comptes Halfstar (rétention, interactions, abonnés, visites sur halfstar-app.com)
en testant des formats et en apprenant de leurs résultats (bandit : `tools/learn.py`).

## Règles de marque (demandées par Oscar, non négociables)

- Fond sombre, couleurs en aplat. **Pas de dégradé rose/jaune dans l'interface** ; le seul dégradé autorisé
  est celui du logo officiel et de l'étoile officielle (`assets/logo.png`, `assets/star.png`).
- **Toujours les logos officiels**, jamais d'étoile ou de logo redessiné.
- **Aucun titre ni artiste francophone** (albums, morceaux) : uniquement des titres internationaux / anglais.
- Textes à l'écran et légendes en **anglais**.
- Pas de pochettes d'albums dessinées ou importées ; les captures de l'app (`assets/screens/`) sont autorisées.
- Ne jamais présenter une note comme « note de la communauté » si elle repose sur moins de 10 votes.
- Ne rien affirmer d'invérifiable sur Halfstar (pas de « no ads », pas de chiffres d'utilisateurs).

## Identifiants

- Buffer : organisation `6b143a317d8758b916894fa9` (« My organization », fuseau Europe/Paris).
  - Instagram `halfstarapp` : canal `6b143a798541f09ecb583bc6`
  - TikTok `halfstarapp` : canal `6b143ac98541f09ecb583f4d`
  - (YouTube `6b143aaa8541f09ecb583de4` : non utilisé pour l'instant)
  - Plan gratuit : 10 posts programmés max à la fois.
- Windsor.ai (lecture des stats) : Instagram compte `17841449609746349`, TikTok compte `_000HSaxLBPr27pFr8-mCVLjzaG751aqiraA`.
- Hébergement des vidéos : ce dépôt public. URL d'une vidéo :
  `https://raw.githubusercontent.com/oscar-soirey/halfstar-osc-videos-publish/main/videos/<fichier>.mp4`
  **Ne jamais supprimer ni renommer une vidéo déjà programmée ou publiée** (Buffer la télécharge à l'heure de publication).

## Procédure d'un cycle

1. **Dépôt** : `add_repo` (accès push) sur `oscar-soirey/halfstar-osc-videos-publish`, clone, `cd`.
   `pip install pillow numpy --break-system-packages` si besoin ; ffmpeg doit être présent.
2. **Mesurer** les posts de `state/posts.json` sans `reward` et publiés depuis **au moins 48 h** :
   - Buffer `list_posts` (statut `sent` ou `error`). En cas d'`error`, note la cause dans LEARNINGS.md.
   - Windsor `get_data`, avec une plage de dates couvrant la publication :
     - Instagram (`instagram`) : `timestamp, media_id, media_permalink, media_caption, media_views, media_reach, media_like_count, media_comments_count, media_saved, media_shares, media_reel_avg_watch_time` (ms), `media_reel_skip_rate`.
     - TikTok (`tiktok_organic`) : `video_id, video_create_datetime, video_caption, video_duration, video_views_count, video_likes, video_comments, video_shares, video_favorites, video_average_time_watched` (s), `video_full_watched_rate, video_new_followers`.
   - Retrouve chaque post par sa date et le début de sa légende, puis écris un fichier JSON
     `{"instagram": {"views":…, "likes":…, "comments":…, "shares":…, "saves":…, "avg_watch_s":…, "new_followers":0},
       "tiktok": {"views":…, "likes":…, "comments":…, "shares":…, "saves":<favorites>, "avg_watch_s":…, "new_followers":…}}`
     et lance `python3 tools/learn.py metrics <id> fichier.json`. Garde aussi les ids plateforme dans le post.
3. **Choisir** : `python3 tools/learn.py choose` → `template`, `genre`, `slot` (+ raison). Respecte ce choix.
4. **Tester une chose nouvelle (« wildcard »)** à chaque cycle, en plus du bandit : une seule variation
   à la fois (style d'accroche, question vs affirmation, longueur de légende, nombre de hashtags, appel à commenter,
   écran de l'app montré, etc.). Note-la dans le champ `wildcard` du post. Si une wildcard gagne nettement
   sur plusieurs posts, propose dans LEARNINGS.md de l'ajouter comme nouveau bras (nouvelle dimension ou valeur
   dans `DIMS` de `tools/learn.py`, ou nouveau template dans `tools/make_video.py`), puis fais-le.
5. **Contenu** : un album (ou 2 pour `versus`, 3 pour `top3`) du `genre` choisi, connu et **non francophone**,
   jamais déjà utilisé (vérifie `state/posts.json`). Artiste et année exacts. Accroche de 2 à 3 lignes courtes,
   lisible en moins de 2 s. Les données Halfstar (MCP Halfstar : `get_ranking`, `get_daily_discovery`)
   peuvent inspirer, si elles respectent les règles.
6. **Vidéo** : écris `specs/NNN-slug.json` (formats ci-dessous), puis
   `python3 tools/make_video.py specs/NNN-slug.json videos/NNN-slug.mp4`.
   Vérifie : `ffprobe` (1080x1920, durée attendue, piste audio) et 4-5 images clés avec
   `python3 tools/make_video.py spec.json x --frame T out.png` (texte qui déborde, chevauchements).
   Si un contrôle échoue et que tu ne sais pas le corriger : ne publie pas, enregistre le post en brouillon et explique pourquoi.
7. **Pousser** spec + vidéo sur `main` (commit sans mention de Claude en co-auteur). Vérifie que l'URL raw répond 200.
8. **Publier** via Buffer `create_post`, un post par canal :
   - `schedulingType: "automatic"`, `mode: "customScheduled"`, `dueAt` = aujourd'hui à l'heure du `slot`
     (format `YYYY-MM-DDTHH:MM:00+01:00` en hiver, `+02:00` en été), `saveToDraft: false`.
     Si l'heure est déjà passée : `mode: "shareNext"` ou prochain créneau, et note-le.
   - Asset : `[{"video": {"url": <raw url>, "metadata": {"thumbnailOffset": 1800}}}]`.
   - Instagram : `metadata.instagram = {"type": "reel", "shouldShareToFeed": true}`.
   - TikTok : `metadata.tiktok = {"title": <titre court>}`.
   - Vérifie que le statut renvoyé est `scheduled` (sinon refais un `edit_post` avec `saveToDraft: false`).
9. **Mémoriser** : `python3 tools/learn.py add post.json` avec
   `{"id", "date", "arms": {"template","genre","slot"}, "why", "wildcard", "spec", "video_url", "duration_s",
     "hook", "captions": {"instagram","tiktok"}, "buffer_ids": {"instagram","tiktok"}}`.
10. **Journal** : ajoute une entrée datée en haut de `LEARNINGS.md` (mesures du cycle, récompenses,
    `python3 tools/learn.py summary`, hypothèses, choix et wildcard du jour). Commit + push.
11. **Compte rendu** : 3-5 lignes (ce qui a été publié et quand, ce qui a été mesuré, ce qu'on retient).

## Formats (`tools/make_video.py`, champ `template`)

| template | durée | champs |
|---|---|---|
| `rate_this` | 15 s | `hook[3]`, `label`, `title`, `artist`, `year`, (`cta1`, `cta2[2]`) |
| `quick` | 8 s | `hook[3]`, `label`, `title`, `artist`, `year` |
| `versus` | 12,4 s | `hook[2-3]`, `a{title,artist,year}`, `b{…}`, `cta1`, `cta2[2]` |
| `top3` | 14,6 s | `hook[3]`, `items[3]{title,artist,year}` (rang 1 en premier), `cta1`, `cta2[2]` |
| `app_demo` | 12,4 s | `hook[3]`, `screen` (`tracks`/`rankings`/`blindtest`/`search`), `caption`, `cta1`, `cta2[2]` |

Exemples : `specs/examples/`. La dernière ligne de `hook` est mise en couleur d'accent.

## Récompense (`tools/learn.py`)

Par plateforme : 0,45 × rétention (temps moyen / durée) + 0,25 × engagement (interactions / vues × 10, plafonné)
+ 0,15 × portée (log10 des vues / 4) + 0,15 × abonnés gagnés (/3) ; moyenne des plateformes, entre 0 et 1.
Bandit par dimension : UCB1, au moins 2 essais par bras, 20 % d'exploration aléatoire.
