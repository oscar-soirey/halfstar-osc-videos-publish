# LEARNINGS : journal d'apprentissage

Entrées les plus récentes en haut. Chaque cycle ajoute : mesures, récompenses, résumé du bandit, hypothèses, choix du jour.

## 2026-12-08 (mardi, cycle 002)

**Mesure du Short 001** (To Pimp a Butterfly, publié le 5/12 à 19:00, mesuré à +61 h) : récompense **0,484**.
- Instagram : 121 vues, 102 comptes atteints, 3 j'aime, 1 commentaire, 1 enregistrement, 4,9 s de visionnage moyen (33 %),
  66 % de skip (contre 83-93 % avant l'automatisation) → récompense plateforme ≈ 0,33. Meilleur reel du compte en portée.
- YouTube Short : 8 vues (5 engagées), 12 s de visionnage moyen (74 %), 1 j'aime → ≈ 0,64 (petit volume).
- **TikTok : 0 vue après 62 h** (les 4 vidéos précédentes faisaient 211-238 vues). Buffer indique « sent », sans erreur.
  Plateforme ignorée dans la récompense (0 vue). Hypothèses : vidéo bloquée en revue / restreinte, ou publiée en privé par l'API.
  **À vérifier par Oscar dans l'app TikTok.** Si 002 fait aussi 0 vue, le problème vient de la publication via Buffer, pas du contenu.
- L001 (vidéo longue) : mesure vendredi (≥ 72 h). Aucune revendication Content ID visible dans Buffer.

**Cycle 002** : `learn.py choose` (exploration forcée partout) → `versus` / indie / 12:30 / `orb` / `grotesk` / `fast` / `light`.
« Is This It » (The Strokes, 2001) contre « Turn On the Bright Lights » (Interpol, 2002), extraits Last Nite et Obstacle 1.
Aucun des deux albums n'est dans le catalogue Halfstar. Vidéo 10,3 s (rythme rapide), programmée aujourd'hui 12:30 sur les 3 plateformes.
- **Wildcard** : accroche en affirmation (« Only one stays in your library. ») au lieu d'une question.
- **Effets sonores** : `assets/sfx/` (bibliothèque Freesound CC0) **absent du dépôt** et pas de clé API Freesound dans le cloud
  (freesound.org répond 401) → effets intégrés de make_video.py (pings aux transitions). Bibliothèque à remplir par Oscar
  (sons CC0 + `assets/sfx/CREDITS.md`). `assets/music/` est absent aussi (sans impact tant qu'on ne fait pas d'`app_demo`).
- Premier test du mode clair : images clés lisibles (texte noir sur pastel, accent violet).

## 2026-12-05 (21h30) : design et éléments visuels dans le bandit

Oscar a fourni 4 références de bilans musicaux annuels (grands dégradés, grain, formes liquides, barres, damier).
Premier essai (palette des références) rejeté : « ça s'éloigne trop du style de Halfstar » et « shaders pas assez qualitatifs ».
Refait dans l'identité Halfstar (encre sombre + dégradé signature en touches) avec des shaders plus soignés
(bruit fractal précalculé, déformation en 2 passes, bloom, grain fin) : `mesh`, `orb`, `silk`, `bars`, `halo`.
Le bandit choisit aussi `style`, `font` (site / grotesk), `pace` (normal / fast) pour les vidéos courtes,
et `style`, `font`, `timer` pour les longues. L001 reste en `mesh` (déjà programmée).
Ajout d'un mode clair / sombre (dimension `mode`, un seul mode par vidéo) aux couleurs du site.
- Hypothèses : un fond animé au dégradé Halfstar retient mieux dans les premières secondes ; `grotesk` lit mieux sur mobile ;
  `fast` aide sur TikTok mais peut réduire le temps de visionnage sur YouTube.

## 2026-12-05 (19h) : musique et catalogue

Oscar : le code ne doit **jamais générer de musique**. Vidéo qui présente un album → extrait de cet album (preview Deezer,
`tools/fetch_music.py`) ; vidéo sans album → ses musiques génériques (`assets/music/`). Le catalogue Halfstar sert à préciser
(note des utilisateurs s'il y en a, meilleur morceau), pas à choisir (30 œuvres notées seulement, surtout du rap français).
- Oscar a autorisé api.deezer.com et dzcdn.net : `fetch_music.py` fonctionne (10/10 extraits pour L001).
  L001 refaite avec l'extrait de chaque album (morceau le plus écouté sur Deezer) et reprogrammée le 6/12 à 18:00. Aucun album de L001 n'est dans le catalogue Halfstar.
- Short 001 : publié avec les seuls effets sonores (programmé avant ce changement).

## 2026-12-05 (soir) : ajout de YouTube

Oscar a demandé YouTube en plus : chaque vidéo courte part aussi en **Short**, et **une vidéo longue par semaine** (cycle du vendredi).
- Short 001 programmé sur YouTube le 5/12 à 19:00 (même vidéo que Instagram/TikTok).
- **L001** (vidéo longue, 2 min 27) : « Rate These 10 Hip-Hop Classics », format participatif `rate_along` (minuteur de 8 s par album,
  le spectateur note puis commente ses notes). Programmée le dimanche 6/12 à 18:00. Bras : theme=genre, count=10, slot=Sun 18:00 (choix manuel).
- Pourquoi ce format : les données de la communauté Halfstar sont encore trop maigres (32 votes) pour un classement hebdo crédible ;
  un format participatif provoque des commentaires (signal fort pour YouTube) sans affirmation invérifiable.
- Hypothèses à tester : 10 vs 15 albums (durée vs rétention), thèmes genre / décennie / anniversaire, créneau du week-end.

## 2026-12-05 : point de départ

**Référence avant automatisation** (4 vidéos par plateforme, novembre-décembre 2026, contenu « annonce / lancement Product Hunt ») :
- TikTok : 211 à 238 vues par vidéo, temps moyen regardé de 1,4 à 1,9 s pour des vidéos de 15 à 51 s,
  moins de 1 % de visionnages complets, 0 nouvel abonné.
  → La distribution existe ; c'est l'accroche qui échoue (décrochage avant 2 s).
- Instagram : 14 à 28 vues par reel, 83 à 93 % de skip dans les 3 premières secondes (3 reels sur 4).
  Seule exception, « Meet Halfstar » (14/11) : 40 % de skip et 10 s de visionnage moyen, mais 4 comptes atteints seulement.

**Hypothèses de départ**
1. Des vidéos courtes (8 à 15 s) avec une question visible dès la 1re image retiendront mieux que des annonces.
2. Les formats qui demandent une réponse (note, A ou B, classement) feront plus de commentaires.
3. Montrer la vraie app (`app_demo`) peut mieux convertir en abonnés, mais retenir moins.

**Décisions de marque (Oscar)** : fond sombre, aplats, logos officiels, pas de titres français, textes en anglais.

**Cycle 001** : `rate_this` / hip-hop / 19:00, « To Pimp a Butterfly » (Kendrick Lamar, 2015).
Choisi à la main pour le lancement (pas encore de données). Wildcard : aucune (référence).
