# halfstar-osc-videos-publish

Vidéos verticales Halfstar générées automatiquement (Python + ffmpeg) et publiées via Buffer sur Instagram et TikTok,
deux fois par semaine, avec apprentissage par renforcement (bandit) sur les formats, genres et horaires.

- `PLAYBOOK.md` : procédure complète d'un cycle et règles de marque (à lire en premier)
- `LEARNINGS.md` : journal des résultats et enseignements
- `state/posts.json` : historique des posts, métriques et récompenses
- `tools/make_video.py` : générateur (spec JSON -> mp4 1080x1920) ; formats rate_this, quick, versus, top3, app_demo
- `tools/learn.py` : bandit (choose / add / metrics / summary)
- `assets/` : logos officiels et captures de l'app
- `specs/`, `videos/` : une spec et un mp4 par post (le dépôt sert d'hébergement public pour Buffer)
