# PLAYBOOK : publication automatique Halfstar (Instagram, TikTok, YouTube)

Ce fichier est la mémoire opérationnelle. Chaque exécution de la tâche planifiée (mardi et vendredi)
repart de zéro : lis ce fichier, `LEARNINGS.md` et `state/posts.json` avant toute action.

Objectif : faire grandir les comptes Halfstar (rétention, interactions, abonnés, visites sur halfstar-app.com)
en testant des formats et en apprenant de leurs résultats (bandit : `tools/learn.py`).

## Règles de marque (demandées par Oscar, non négociables)

- **Polices du site (rendu Windows)** : titres en Palatino Linotype gras → `assets/fonts/title-pagella-bold.otf`
  (TeX Gyre Pagella, clone libre) ; texte en Segoe UI → `assets/fonts/body-selawik-bold.ttf` (Selawik, équivalent libre
  publié par Microsoft). Dans le code : `draw_text(..., kind='title')` pour les titres, `kind='body'` (défaut) pour le reste.
- **Pochettes d'albums** : récupérées sur Deezer par `tools/fetch_music.py` (champ `cover`, cache `covers/` ignoré par git)
  et affichées dans tous les formats qui présentent un album (grande pochette dans rate_this/quick, vignettes dans versus/top3,
  pochette à gauche + rangée de pochettes sur l'écran titre + vignettes du récapitulatif dans la vidéo longue).
- Vidéo longue : rappeler halfstar-app.com (en bas à droite pendant les albums, après chaque minuteur, à mi-parcours,
  au récapitulatif et à la fin).
- Fond sombre, couleurs en aplat. **Pas de dégradé rose/jaune dans l'interface** ; le seul dégradé autorisé
  est celui du logo officiel et de l'étoile officielle (`assets/logo.png`, `assets/star.png`).
- **Toujours les logos officiels**, jamais d'étoile ou de logo redessiné.
- **Aucun titre ni artiste francophone** (albums, morceaux) : uniquement des titres internationaux / anglais.
- Textes à l'écran et légendes en **anglais**.
- Pas de pochette redessinée : uniquement les vraies pochettes (Deezer). Les captures de l'app (`assets/screens/`) sont autorisées.
- **Catalogue Halfstar (MCP Halfstar)** : il sert uniquement à **préciser** les albums choisis, pas à les sélectionner
  (pas encore assez d'œuvres notées). Pour chaque album : `find_works` (query titre ou artiste, `min_votes: 0`) puis `get_work`.
  S'il existe et a au moins 1 vote : ajoute `"halfstar": {"average", "votes", "url"}` à l'album dans la spec (affiché dans la vidéo
  longue après le minuteur : « Halfstar users: 4.5 / 5 · 2 ratings ») et `"halfstar_best_track"` = son morceau le mieux noté
  (avec des votes), qui servira d'extrait. Toujours afficher le nombre de notes ; jamais « la communauté pense que… ».
  Sans vote : rien n'est affiché.

## Design : identité Halfstar, mise en scène inspirée des bilans musicaux annuels (sans élément de marque d'un tiers)

Identité Halfstar (site/app) : fond encre #0c0c11, cartes #15151d, accent violet #a855f7, dégradé signature
ambre #fbbf24 → corail #fb7a55 → rose #ec4899 → violet #a855f7 **en touches lumineuses** (jamais en aplat plein écran),
titres en serif. Le noir domine, le dégradé fait la lumière.
Tous les éléments visuels sont des **bras du bandit** : l'apprentissage choisit, mesure et garde ce qui marche.
- `style` (fond animé, `tools/shaders.py`, calculé image par image : bruit fractal, déformation, bloom, grain) :
  `mesh` (encre + lueurs violettes discrètes, référence), `orb` (grand orbe au dégradé Halfstar, comme le blind test),
  `silk` (soie liquide satinée aux reflets du dégradé), `bars` (barres en escalier au dégradé Halfstar),
  `halo` (grande étoile Halfstar floue et lumineuse qui tourne).
  Sur les fonds colorés, le texte reçoit une ombre portée et les étoiles vides deviennent blanches translucides.
  `python3 tools/shaders.py` (ou `--long`) génère un aperçu de chaque style dans /tmp et mesure le temps de calcul.
- `mode` : `dark` ou `light`, **un seul mode pour toute la vidéo**. Couleurs du site : sombre = fond #0c0c11, texte #f2f2f6,
  mots en avant en or ; clair = fond #f6f6f9, texte #131318, gris #686876, mots en avant en violet #8b2ee6, logo officiel noir
  (`assets/logo-dark.png`), fonds animés en version pastel (mêmes formes, dégradé Halfstar posé sur le papier).
- `font` : `site` (Palatino/Segoe, rendu Windows du site, équivalents libres) ou `grotesk` (Inter Display ExtraBold, style affiche).
- `pace` (vidéos courtes) : `normal` ou `fast` (toute la vidéo accélérée de 20 %).
- `timer` (vidéo longue) : 6, 8 ou 10 s par album.
Ces valeurs vont **telles quelles dans la spec** (`"style"`, `"font"`, `"pace"`, `"timer"`, `"mode"`) et dans `arms` du post.
Pour ajouter un nouveau style : une fonction dans `tools/shaders.py` (+ entrée dans `SHADERS` et la luminosité),
puis le nom dans `DIMS['style']` et `DIMS_LONG['style']` de `tools/learn.py` ; teste-le d'abord en wildcard.
Garde le fond assez sombre pour que le texte blanc reste lisible (vérifie toujours des images clés).

## Musique (règle d'Oscar : le code ne génère jamais de musique)

- **Vidéo qui présente un ou plusieurs albums** (rate_this, quick, versus, top3, vidéo longue) : la musique de fond est
  **un extrait de l'album présenté** (preview Deezer de 30 s). Après avoir écrit la spec :
  `python3 tools/fetch_music.py specs/<spec>.json` → ajoute `audio`, `track`, `deezer_album_id`, `cover` à chaque album
  (cache dans `music/`, ignoré par git). Les générateurs placent l'extrait sous le passage de l'album (vidéo longue : chaque album
  a son extrait, l'ouverture reprend le 1er, la fin le dernier ; « Now playing: <morceau> » est affiché en bas à gauche).
  - Si Deezer renvoie une mauvaise édition (réenregistrement, réédition), impose la bonne avec `"album_id": "<id Deezer>"` dans l'album.
  - Si `fetch_music.py` échoue (code 2 : domaine bloqué, album introuvable) : remplace l'album introuvable par un autre ;
    si c'est le réseau qui bloque, vidéo courte publiée avec les effets sonores seuls (note-le dans LEARNINGS.md),
    **vidéo longue laissée en brouillon** dans Buffer et signalée dans le compte rendu.
- **Vidéo sans album** (`app_demo`, annonces) : extrait Deezer d'un morceau connu, non francophone, lié au contenu de l'écran
  (ex. morceau pop affiché dans le blind test). Ajoute à la spec `"music_track": {"artist": "...", "track": "..."}` :
  `fetch_music.py` le télécharge (champ `audio`). Si Oscar a mis des musiques génériques dans `assets/music/`
  (`confident-celebration`, `launchpad`, `bright-launch`, `euphoric-groove`, `main-groove`), le champ `"music"` de la spec
  les utilise à la place. Sans rien de tout ça, la vidéo n'aurait que des effets : ne publie pas sans musique, prends un `music_track`.
- **Effets sonores** : bibliothèque CC0 dans `assets/sfx/` (versionnée dans git, crédits dans `assets/sfx/CREDITS.md`),
  remplie par `python3 tools/fetch_sfx.py` (Openverse -> Freesound, CC0 uniquement, domaines api.openverse.org et cdn.freesound.org).
  Si le dossier est vide ou incomplet, lance `fetch_sfx.py` avant de générer la vidéo (Openverse limite le débit : le script attend
  et réessaie tout seul). `make_video.py` / `make_long.py` les mixent automatiquement (~15 dB sous la musique) : riser avant l'ouverture,
  whoosh sur chaque coupe, pops à l'apparition, impact à la révélation, tic-tac du minuteur, carillon final. Les pings intégrés ne servent
  plus que de secours si `assets/sfx/` est absent. Pour ajouter une catégorie : `python3 tools/fetch_sfx.py --add "requête" nom`
  puis l'utiliser avec `audio.sfx('nom', k)` / `audio.hit(...)`.
- Droits : les extraits d'albums peuvent être repérés par Content ID (YouTube) ou coupés (Instagram/TikTok).
  Note dans LEARNINGS.md toute revendication, vidéo bloquée ou son coupé vus dans Buffer ou les stats.
- Ne rien affirmer d'invérifiable sur Halfstar (pas de « no ads », pas de chiffres d'utilisateurs).

## Identifiants

- Buffer : organisation `6b143a317d8758b916894fa9` (« My organization », fuseau Europe/Paris).
  - Instagram `halfstarapp` : canal `6b143a798541f09ecb583bc6`
  - TikTok `halfstarapp` : canal `6b143ac98541f09ecb583f4d`
  - YouTube : canal `6b143aaa8541f09ecb583de4` (chaque vidéo courte en Short + 1 vidéo longue par semaine)
  - Plan gratuit : 10 posts programmés max à la fois.
  - **Buffer n'accepte qu'un seul post YouTube par jour** (erreur « maximum number of posts YouTube allows in a day (1) »).
    Si une 2e vidéo YouTube doit sortir le même jour (Short + vidéo longue), la vidéo longue passe par Windsor
    `youtube_upload_video` (`account` 157594, `privacy_status` private, `publish_at` = heure du créneau avec fuseau, `category_id` 10,
    `made_for_kids` false, description avec chapitres) : YouTube la rend publique à l'heure dite. Note l'id dans `platform_ids.youtube`
    et `publish_via` dans le post. Coûte ~1600 unités du quota YouTube de Windsor (souvent vide avant 9h, heure de Paris).
    Si l'envoi est refusé pour quota avant 9h (vu le 28/12), attends 9h02 et recommence : le créneau de 11:00 reste tenable.
  - **Tout ce qui va sur YouTube se programme après 9h02 (heure de Paris)** (vu le 29/12) : Windsor n'accepte qu'**un envoi YouTube par jour**
    (compteur remis à zéro à 9h), et Buffer peut refuser un Short avant 9h (« maximum … in a day (0) ») puis l'accepter après 9h.
    Avec deux vidéos le même jour : la longue par Windsor, le Short par Buffer (pas de 2e envoi Windsor possible en secours).
  - **Avant de programmer un Short YouTube dans Buffer**, vérifie que le dernier post YouTube envoyé par Buffer date d'au moins 24 h
    à l'heure prévue : le 24/12, 008 (12:30) a été refusé 15 h après 007 (23/12 21:30), alors que 24 h pile passaient (hypothèse : limite
    sur 24 h glissantes). Sinon, envoie le Short par Windsor `youtube_upload_video` avec `publish_at`. Contrôle au cycle suivant qu'aucun
    post n'est en `error`.
  - **Vu le 30/12 à 9h02, le 31/12 à 8h06 et 9h02, le 01/01 et le 02/01 à 9h02** : Buffer refuse la publication automatique YouTube sur le plan gratuit (« not available on the Free plan right now »).
    Réessaie à chaque cycle. Si le refus persiste, il ne reste que l'envoi Windsor du jour : le garder pour la vidéo longue quand il y en a une,
    laisser alors le Short YouTube en brouillon dans Buffer et le signaler ; sans vidéo longue ce jour-là, envoyer le Short par Windsor.
- Windsor.ai (lecture des stats) : Instagram compte `17841449609746349`, TikTok compte `_000HSaxLBPr27pFr8-mCVLjzaG751aqiraA`,
  YouTube compte `157594` (connecteur `youtube`).
- Hébergement des vidéos : ce dépôt public. URL d'une vidéo :
  `https://raw.githubusercontent.com/oscar-soirey/halfstar-osc-videos-publish/main/videos/<fichier>.mp4`
  **Ne jamais supprimer ni renommer une vidéo déjà programmée ou publiée** (Buffer la télécharge à l'heure de publication).

## Rythme

- **Chaque cycle (mardi et vendredi)** : une vidéo courte verticale, publiée sur Instagram (reel), TikTok **et YouTube Shorts**.
- **Une fois par semaine (cycle du vendredi uniquement)** : en plus, une vidéo longue YouTube 16:9 (voir « Vidéo longue hebdo »),
  programmée pour le samedi ou le dimanche selon le créneau choisi par le bandit.
- Budget Buffer (plan gratuit, 10 posts programmés à la fois) : 3 posts par cycle court + 1 long, ça passe ; vérifie quand même
  avec `list_posts` (statut `scheduled`) avant de programmer.

## Procédure d'un cycle

La tâche planifiée tourne à 8h (heure de Paris) le mardi et le vendredi.

1. **Dépôt** : `add_repo` (accès push) sur `oscar-soirey/halfstar-osc-videos-publish`, clone, `cd`.
   `pip install pillow numpy --break-system-packages` si besoin ; ffmpeg doit être présent.
2. **Mesurer** les posts de `state/posts.json` sans `reward` et publiés depuis **au moins 48 h** :
   - Buffer `list_posts` (statut `sent` ou `error`). En cas d'`error`, note la cause dans LEARNINGS.md.
   - Windsor `get_data`, avec une plage de dates couvrant la publication :
     - Instagram (`instagram`) : `timestamp, media_id, media_permalink, media_caption, media_views, media_reach, media_like_count, media_comments_count, media_saved, media_shares, media_reel_avg_watch_time` (ms), `media_reel_skip_rate`.
     - TikTok (`tiktok_organic`) : `video_id, video_create_datetime, video_caption, video_duration, video_views_count, video_likes, video_comments, video_shares, video_favorites, video_average_time_watched` (s), `video_full_watched_rate, video_new_followers`.
     - YouTube (`youtube`, compte `157594`) : `video, video_title, published_at, creator_content_type, views, engaged_views, average_view_duration` (s), `average_view_percentage, likes, comments, shares, subscribers_gained`.
       Retrouve la vidéo par son titre et sa date. Pour un Short, prends `engaged_views` comme vues s'il est renseigné.
   - Retrouve chaque post par sa date et le début de sa légende, puis écris un fichier JSON
     `{"instagram": {"views":…, "likes":…, "comments":…, "shares":…, "saves":…, "avg_watch_s":…, "new_followers":0},
       "tiktok": {"views":…, "likes":…, "comments":…, "shares":…, "saves":<favorites>, "avg_watch_s":…, "new_followers":…},
       "youtube": {"views":…, "likes":…, "comments":…, "shares":…, "saves":0, "avg_watch_s":<average_view_duration>, "new_followers":<subscribers_gained>}}`
     et lance `python3 tools/learn.py metrics <id> fichier.json`. Garde aussi les ids plateforme dans le post.
3. **Choisir** : `python3 tools/learn.py choose` → `template`, `genre`, `slot`, `style`, `font`, `pace` (+ raison). Respecte ce choix
   et recopie `style`, `font`, `pace`, `mode` dans la spec.
4. **Tester une chose nouvelle (« wildcard »)** à chaque cycle, en plus du bandit : une seule variation
   à la fois (style d'accroche, question vs affirmation, longueur de légende, nombre de hashtags, appel à commenter,
   écran de l'app montré, etc.). Note-la dans le champ `wildcard` du post. Si une wildcard gagne nettement
   sur plusieurs posts, propose dans LEARNINGS.md de l'ajouter comme nouveau bras (nouvelle dimension ou valeur
   dans `DIMS` de `tools/learn.py`, ou nouveau template dans `tools/make_video.py`), puis fais-le.
5. **Contenu** (puis catalogue Halfstar et `fetch_music.py`, voir plus haut) : un album (ou 2 pour `versus`, 3 pour `top3`) du `genre` choisi, connu et **non francophone**,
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
   - YouTube Shorts : `metadata.youtube = {"type": "short", "title": <titre anglais ≤ 90 caractères finissant par " #shorts">,
     "categoryId": "10", "privacy": "public", "madeForKids": false, "notifySubscribers": true}` ; légende avec le lien
     `https://halfstar-app.com` en clair (les liens sont cliquables dans la description YouTube).
   - Vérifie que le statut renvoyé est `scheduled` (sinon refais un `edit_post` avec `saveToDraft: false`).
9. **Mémoriser** : `python3 tools/learn.py add post.json` avec
   `{"id", "date", "arms": {"template","genre","slot","style","font","pace","mode"}, "why", "wildcard", "spec", "video_url", "duration_s",
     "hook", "captions": {"instagram","tiktok","youtube"}, "buffer_ids": {"instagram","tiktok","youtube"}}`.
10. **Journal** : ajoute une entrée datée en haut de `LEARNINGS.md` (mesures du cycle, récompenses,
    `python3 tools/learn.py summary`, hypothèses, choix et wildcard du jour). Commit + push.
11. **Compte rendu** : 3-5 lignes (ce qui a été publié et quand, ce qui a été mesuré, ce qu'on retient).

## Vidéo longue hebdo (YouTube, cycle du vendredi)

1. **Mesurer** les vidéos longues (`"kind": "long"`) sans `reward` publiées depuis au moins **72 h** : mêmes champs YouTube que
   ci-dessus, fichier `{"youtube": {...}}`, puis `python3 tools/learn.py metrics L00N fichier.json`.
2. **Choisir** : `python3 tools/learn.py choose --long` → `theme`, `count`, `slot`, `style`, `font`, `timer`. Respecte ce choix
   (recopie `style`, `font`, `timer`, `mode` dans la spec). Le rendu prend 6 à 10 min avec un fond animé : lance-le en arrière-plan et attends-le.
   - `genre` : « Rate these N <genre> classics » (genre différent de la dernière vidéo longue) ;
   - `decade` : « Rate these N albums from the 90s » (ou 70s, 80s, 2000s, 2010s) ;
   - `anniversary` : albums qui ont 10, 20, 30 ou 40 ans l'année en cours (année de sortie exacte, vérifiée) ;
   - `mixed` : N albums cultes de genres variés.
   `count` = nombre d'albums (10 ou 15) ; le titre à l'écran et sur YouTube doit annoncer ce nombre.
3. **Contenu** : albums célèbres, **non francophones**, titre / artiste / année exacts (en cas de doute sur une année, prends un autre album),
   aucun album déjà utilisé dans une vidéo longue précédente. Ordre : alterne époques et styles pour garder du rythme.
   Une seule wildcard par vidéo longue (titre en question vs affirmation, ordre chronologique, nouveau style de fond, etc.).
4. **Vidéo** : `specs/L00N-slug.json` (format ci-dessous), données Halfstar et extraits (`fetch_music.py`), puis `python3 tools/make_long.py specs/L00N-slug.json videos/L00N-slug.mp4`
   (≈ 3 min de rendu pour 10 albums). Vérifie `ffprobe` (1920x1080, piste audio) et des images clés
   (`--frame 3`, un album au milieu, le récapitulatif, la fin) : titres qui débordent, chevauchements dans le récapitulatif.
   `python3 tools/make_long.py spec.json x --chapters` donne les chapitres à coller dans la description.
5. **Publier** via Buffer sur le canal YouTube : `metadata.youtube = {"type": "regularVideo", "title": <titre anglais, ≤ 70 caractères>,
   "categoryId": "10", "privacy": "public", "madeForKids": false, "notifySubscribers": true}`, asset avec `thumbnailOffset: 3000`
   (écran titre), `mode: "customScheduled"`, `dueAt` au prochain samedi/dimanche à l'heure du `slot`, `saveToDraft: false`.
   Description : 1-2 phrases (comment jouer), chapitres, lien halfstar-app.com, « A new list every week. », 3-4 hashtags.
6. **Miniature** (vidéos longues uniquement, jamais pour les Shorts) : après `fetch_music.py` (il faut les pochettes),
   `python3 tools/make_long.py specs/L00N-slug.json x --thumbnail thumbnails/L00N.jpg` → JPEG 1280x720 de moins de 2 Mo :
   logo officiel, « RATE THESE / N ALBUMS » (ou `thumb_lines` de la spec, 2 lignes courtes en anglais, 3 mots max chacune),
   4,5 étoiles, éventail de 3 pochettes (`thumb_covers` = indices dans `items` pour choisir les plus reconnaissables, sinon les 3 premières).
   Regarde l'image (texte lisible, rien qui déborde, pas de chevauchement texte/pochettes), pousse-la sur `main` avec la vidéo
   et vérifie que `https://raw.githubusercontent.com/oscar-soirey/halfstar-osc-videos-publish/main/thumbnails/L00N.jpg` répond 200.
   Buffer ne sait pas poser une miniature personnalisée : elle est appliquée **après la publication** (voir « Miniatures en attente »).
   Une variation de miniature (texte, pochettes) peut servir de wildcard de la vidéo longue ; note-la dans `wildcard`.
7. **Mémoriser** : `learn.py add` avec `{"id": "L00N", "kind": "long", "date", "arms": {"theme","count","slot","style","font","timer","mode"}, "why", "wildcard",
   "spec", "video_url", "duration_s", "title", "buffer_ids": {"youtube"}, "scheduled_for", "thumbnail": "thumbnails/L00N.jpg"}`, et une ligne dans LEARNINGS.md.

### Miniatures en attente (à chaque cycle, mardi et vendredi)

Pour chaque post `"kind": "long"` de `state/posts.json` qui a un champ `thumbnail` mais pas `thumbnail_applied` :
1. S'il n'est pas encore publié (Buffer `list_posts` : statut `scheduled`), ne fais rien, ce sera pour le cycle suivant.
2. Sinon retrouve l'id de la vidéo YouTube (`platform_ids.youtube`, `metrics.youtube.video`, ou Windsor `get_data` connecteur `youtube`,
   compte `157594`, champs `video, video_title, published_at`, par titre et date) et enregistre-le dans `platform_ids.youtube`.
3. Applique la miniature avec Windsor `youtube_update_video_thumbnail` (`account` `157594`, `video_id`, `image_url` = URL raw de la miniature).
4. Si ça marche : `"thumbnail_applied": "<date ISO>"`. Si ça échoue (chaîne non vérifiée pour les miniatures personnalisées, quota, image refusée) :
   `"thumbnail_error": "<cause>"`, réessaie au cycle suivant (3 essais max, compteur `thumbnail_attempts`), et signale-le dans le compte rendu.
   Ne touche jamais au reste de la vidéo (titre, description, confidentialité).
5. Commit `state/posts.json` avec le reste du cycle.

## Formats (`tools/make_video.py`, champ `template`)

| template | durée | champs |
|---|---|---|
| `rate_this` | 15 s | `hook[3]`, `label`, `title`, `artist`, `year`, (`cta1`, `cta2[2]`) |
| `quick` | 8 s | `hook[3]`, `label`, `title`, `artist`, `year` |
| `versus` | 12,4 s | `hook[2-3]`, `a{title,artist,year}`, `b{…}`, `cta1`, `cta2[2]` |
| `top3` | 14,6 s | `hook[3]`, `items[3]{title,artist,year}` (rang 1 en premier), `cta1`, `cta2[2]` |
| `app_demo` | 12,4 s | `hook[3]`, `screen` (`tracks`/`rankings`/`blindtest`/`search`), `caption`, `cta1`, `cta2[2]` |

Exemples : `specs/examples/`. La dernière ligne de `hook` est mise en couleur d'accent.

Vidéo longue (`tools/make_long.py`, `"kind": "long"`, `"template": "rate_along"`) :
`title_lines[2]` (la 2e ligne en couleur d'accent), `theme` (étiquette en majuscules), `timer` (secondes par album, 8 par défaut),
`thumb_lines[2]?`, `thumb_covers[3]?` (miniature, voir étape 6 de la vidéo longue),
`items[10-15]{title,artist,year, audio?, track?, halfstar?{average,votes,url}, halfstar_best_track?}`. Structure : titre (6 s), règles (6,5 s), un écran par album avec minuteur,
« Halfway there » au milieu, récapitulatif, écran de fin. Exemple : `specs/L001-rate-10-hiphop-classics.json`.

## Récompense (`tools/learn.py`)

Par plateforme : 0,45 × rétention (temps moyen / durée) + 0,25 × engagement (interactions / vues × 10, plafonné)
+ 0,15 × portée (log10 des vues / 4) + 0,15 × abonnés gagnés (/3) ; moyenne des plateformes, entre 0 et 1.
Bandit par dimension : UCB1, au moins 2 essais par bras, 20 % d'exploration aléatoire.
Les vidéos courtes et longues ont des bandits séparés (`choose` / `choose --long`). Pour une vidéo longue, la rétention
(temps moyen / durée) pèse lourd : une baisse attendue avec la durée, compare donc les vidéos longues entre elles seulement.
