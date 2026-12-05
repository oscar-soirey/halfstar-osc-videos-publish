# halfstar-osc-videos-publish

Vidéos Halfstar générées automatiquement (Python + ffmpeg) et publiées via Buffer : une vidéo courte verticale
deux fois par semaine sur Instagram, TikTok et YouTube Shorts, plus une vidéo longue YouTube par semaine,
avec apprentissage par renforcement (bandit) sur les formats, genres, thèmes et horaires.

- `PLAYBOOK.md` : procédure complète d'un cycle et règles de marque (à lire en premier)
- `LEARNINGS.md` : journal des résultats et enseignements
- `state/posts.json` : historique des posts, métriques et récompenses
- `tools/make_video.py` : générateur (spec JSON -> mp4 1080x1920) ; formats rate_this, quick, versus, top3, app_demo
- `tools/make_long.py` : vidéo longue YouTube (spec JSON -> mp4 1920x1080) ; format rate_along
- `tools/fetch_music.py` : extraits audio et pochettes Deezer des albums présentés ; `assets/fonts/` : polices du site (équivalents libres) ; `assets/music/` : musiques génériques (vidéos sans album)
- `tools/learn.py` : bandit (choose [--long] / add / metrics / summary)
- `assets/` : logos officiels et captures de l'app
- `specs/`, `videos/` : une spec et un mp4 par post (le dépôt sert d'hébergement public pour Buffer)
