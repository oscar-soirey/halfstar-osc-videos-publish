# LEARNINGS : journal d'apprentissage

Entrées les plus récentes en haut. Chaque cycle ajoute : mesures, récompenses, résumé du bandit, hypothèses, choix du jour.

## 2027-01-02 (samedi, période des fêtes : Short 017 + vidéo longue L014)

**Percée du Short 016** (duel Taylor Swift « 1989 or Lover », publié le 01/01 à 21:30), lecture provisoire à +11 h 30, **Instagram seul** :
640 vues, 507 comptes atteints, 32 j'aime, **4 commentaires** (les premiers depuis longtemps), 3 enregistrements, 1 partage, 5,4 s de visionnage
moyen (52 %). Les autres Shorts plafonnaient à ~130 vues. Récompense à calculer au prochain cycle (48 h le 03/01 à 21:30).
Hypothèses à départager : (a) artiste à très grand fandom nommé dès la 1re image, (b) deux albums du même artiste, (c) réponse en un mot.

**Mesures** : aucune récompense calculée ce cycle. 014 (38 h) et 015 (12 h) : trop tôt. Lecture provisoire Instagram : 014 à 67 vues (4,3 s), 015 à 14 vues (1,4 s).
**TikTok via Buffer : toujours 0 vue** (013 à 016). YouTube : L005 à L009 (plus de 72 h) toujours sans ligne Windsor.
Les Shorts YouTube continuent à gagner des vues après la mesure : 010 à 61, 011 à 43 avec **1 commentaire**, 009 à 21.

**Short 017** : `learn.py choose` → `rate_this` / pop / 21:30 / `mesh` / `site` / `fast` / `dark` (UCB partout, style en exploration aléatoire).
HIT ME HARD AND SOFT (Billie Eilish, 2024), extrait BIRDS OF A FEATHER ; absent des œuvres notées sur Halfstar. 12,5 s.
- **Wildcard** : accroche adressée à une communauté de fans (« Billie Eilish fans, this one is yours. »), sans duel : teste l'hypothèse (a).
- **Effets sonores** CC0 (riser, pops, whoosh, chime) : −14,8 dB au rendu → baissé de 5 dB : **−19,8 dB moyen**, max −8,4 dB, pas de silence.
- Programmé aujourd'hui 21:30 sur Instagram (reel) et TikTok (statut scheduled) ; YouTube en **brouillon** : Buffer refuse encore (9h02).

**Vidéo longue L014** : `choose --long` → genre / 10 / Sun 11:00 / `orb` / `site` / timer 10 s / `dark` (thème en exploration aléatoire ; genre retenu : indie).
« 10 Indie Classics, Keep Only One: Rate Them All (0.5 to 5 Stars) » : AM, In the Aeroplane Over the Sea, Hot Fuss, Punisher,
Crooked Rain Crooked Rain, xx, Fever to Tell, Illinois, Teen Dream, Fleet Foxes. 10/10 extraits Deezer, aucun album noté sur Halfstar.
2 min 47, **−19,0 dB moyen**, max −5,4 dB, pas de silence, effets CC0 (riser, whoosh, pops, impact, tic-tac, chime).
- **Wildcard** : n'en garder qu'un sur 10 (titre, mi-parcours, fin, miniature « KEEP / ONLY ONE »), ressort de 016.
- Piège : « xx » (The xx) renvoie sur Deezer « XX » de Fally Ipupa (2026) ; `album_id` 355921 donne le bon.
- Envoyée via Windsor à 9h02 (id `3AKboDW6teM`, privée, publication à 11:00 aujourd'hui). Miniature `thumbnails/L014.jpg` à appliquer au prochain cycle.

**Miniatures** : L013 appliquée à 9h02 (`3Yj8hFKMnes`), du premier coup.

**Ce qu'on retient** : un seul post, mais l'écart est net (5 fois la portée habituelle). Si 017 reste vers 130 vues, le duel compte plus que le fandom :
reproduire alors « un artiste, deux albums » avec un autre grand fandom. Quatre Shorts (014 à 017) attendent en brouillon pour YouTube.

## 2027-01-01 (vendredi, période des fêtes : Short 016 + vidéo longue L013)

**Mesure du Short 013** (top3 rock « One has to go », publié le 29/12 à 19:00, mesuré à +61 h) : récompense **0,354** (Instagram seul).
- Instagram : 131 vues, 114 comptes atteints, 4 j'aime, 1 enregistrement, 0 commentaire, 4,8 s de visionnage moyen (40 %), 60,3 % de skip.
  Répondre par un seul chiffre (1, 2 ou 3) n'a pas suffi à faire commenter.
- YouTube : jamais publié (limite Buffer du 29/12). **TikTok via Buffer : toujours 0 vue** (010, 011, 013 à 015).
- 014 (37 h) et 015 (11 h) : trop tôt. Lecture provisoire Instagram : 014 à 67 vues (4,3 s), 015 à 9 vues (1,4 s, soir du Nouvel An).

**Short 016** : `learn.py choose` → `versus` / pop / 21:30 / `silk` / `site` / `fast` / `dark` (UCB partout, template en exploration aléatoire).
1989 (2014) contre Lover (2019), Taylor Swift ; extraits Blank Space et Cruel Summer ; absents des œuvres notées sur Halfstar. 10,3 s.
- **Wildcard** : duel de deux albums du même artiste, nommé dès la 1re image (« Taylor Swift, two eras. Keep only one. »), réponse en un mot.
- **Effets sonores** CC0 (riser, pops, whoosh, chime) : −16,3 dB au rendu → baissé de 3,5 dB : **−19,8 dB moyen**, max −7,9 dB, pas de silence.
- Fichier ramené de 32 à 12,6 Mo (`silk` est lourd) pour limiter le risque de délai de téléchargement vu sur TikTok avec 012.
- Programmé aujourd'hui 21:30 sur Instagram (reel) et TikTok (statut scheduled) ; YouTube en **brouillon** : Buffer refuse encore (9h02).
- Outils : champ `album_id` dans la spec pour imposer une édition Deezer. Piège : « 1989 » renvoie la réédition « Taylor's Version » (2023).

**Vidéo longue L013** : `choose --long` → genre / 10 / Sun 11:00 / `orb` / `site` / timer 10 s / `dark` (UCB partout ; genre retenu : pop).
« Rate These 10 Pop Classics: What's Your Total Out of 50? » : Ray of Light, Born to Die, Arrival, Good Girl Gone Bad, Pet Sounds,
Short n' Sweet, Faith, Pure Heroine, Tapestry, Emotion. 10/10 extraits Deezer, aucun album noté sur Halfstar.
2 min 47, **−18,9 dB moyen**, max −3,8 dB, pas de silence, effets CC0 (riser, whoosh, pops, impact, tic-tac, chime).
- **Wildcard** : score total sur 50 à poster (titre, mi-parcours, fin, miniature « YOUR SCORE / OUT OF 50 »).
- Envoyée via Windsor à 9h02 (id `3Yj8hFKMnes`, privée, publication à 11:00 aujourd'hui). Miniature `thumbnails/L013.jpg` à appliquer au prochain cycle.

**Miniatures** : L012 appliquée à 9h02 (`-b6nOtvW4BE`), du premier coup.

**YouTube (après 9h)** : L005 à L008 (plus de 72 h) : toujours aucune ligne Windsor, pas de récompense. 012 : 1 vue engagée avec 457 % regardés,
valeur aberrante, exclue de la récompense. Les Shorts continuent à gagner quelques vues après la mesure (010 : 56 au total, 011 : 38).

**Ce qu'on retient** : 013 fait descendre `bars` (0,452) au niveau de `silk` (0,458) et top3 à 0,446 : aucun format ne se détache.
Instagram plafonne autour de 130 vues. 21:30 reste le meilleur créneau (0,460, 3 posts : encore du bruit).
Trois Shorts (014, 015, 016) attendent en brouillon pour YouTube.

## 2026-12-31 (jeudi, période des fêtes : Short 015 + vidéo longue L012)

**Mesure du Short 012** (app_demo « Reminder », publié le 28/12 à 19:00, mesuré à +61 h) : récompense **0,263** (Instagram seul), la plus basse à ce jour.
- Instagram : 20 vues, 21 comptes atteints, 1 j'aime, 0 commentaire, 2,4 s de visionnage moyen (20 %), 80 % de skip.
- TikTok : jamais publié (erreur de média Buffer). **TikTok via Buffer : toujours 0 vue** (009 à 011, 013, 014).
- 013 (37 h) et 014 (13 h) : trop tôt. Lecture provisoire Instagram : 013 à 131 vues (4,9 s, 40 %), 014 à 25 vues (4,9 s, 40 %).

**Short 015** : `learn.py choose` → `top3` / pop / 21:30 / `bars` / `site` / `fast` / `light` (UCB partout, mode en exploration aléatoire).
No. 1 Confessions on a Dance Floor (Madonna, 2005), No. 2 BRAT (Charli xcx, 2024), No. 3 Body Talk (Robyn, 2010) ; extraits Hung Up, Apple, Dancing On My Own.
- **Wildcard** : accroche liée à l'instant (« The last pop countdown of 2026. ») et question d'usage (« Your midnight album? »), pas de note demandée.
- **Effets sonores** CC0 (riser, pops, whoosh, chime) : −15,7 dB au rendu → baissé de 4 dB : **−19,7 dB moyen**, max −7,4 dB, pas de silence.
- Programmé aujourd'hui 21:30 sur Instagram (reel) et TikTok (statut scheduled) ; YouTube en **brouillon** : Buffer refuse toujours
  la publication automatique YouTube sur le plan gratuit.

**Vidéo longue L012** : `choose --long` → decade / 10 / Sun 11:00 / `orb` / `site` / timer 10 s / `dark` (thème et nombre en exploration aléatoire,
UCB pour le reste ; décennie retenue : années 2000).
« Only One Gets a 5/5: Rate These 10 Albums From the 2000s » : In Rainbows, The Eminem Show, Fallen, Oracular Spectacular, The Emancipation of Mimi,
Songs for the Deaf, Kala, Let Go, Speakerboxxx/The Love Below, A Rush of Blood to the Head. 10/10 extraits Deezer, aucun album noté sur Halfstar.
2 min 47, −17,6 dB au rendu → **−19,1 dB moyen**, max −5,2 dB, pas de silence, effets CC0 (riser, whoosh, pops, impact, tic-tac, chime).
- **Wildcard** : contrainte de jeu, un seul 5/5 autorisé (titre, mi-parcours, miniature « ONLY ONE / GETS 5/5 »).
- Outils : champ `halfway_note` dans la spec (phrase de mi-parcours).
- Piège : « The Blueprint » (JAY-Z) renvoie The Blueprint 3 sur Deezer ; remplacé par The Eminem Show.
- Envoyée via Windsor à 9h02 (id `-b6nOtvW4BE`, privée, publication à 11:00 aujourd'hui). Miniature `thumbnails/L012.jpg` à appliquer au prochain cycle.

**Miniatures** : L011 appliquée à 9h02 (`5OEDw061ngM`), du premier coup.

**YouTube (après 9h)** : 012 a 3 vues, 0 engagée, aucun temps de visionnage : exclu de la récompense. L005 à L008 (plus de 72 h) : toujours
aucune ligne Windsor, pas de récompense. Nouvel essai Buffer à 9h02 pour le Short 015 : même refus (plan gratuit).

**Ce qu'on retient** : les deux derniers app_demo sont les récompenses les plus faibles (0,286 puis 0,263) : le format est en queue de classement.
Les Shorts ne sortent plus sur YouTube les jours de vidéo longue tant que Buffer refuse : 014 et 015 attendent en brouillon.

## 2026-12-30 (mercredi, période des fêtes : Short 014 + vidéo longue L011)

**Blocage YouTube pour les Shorts** : à 9h02, Buffer a refusé le Short 014 avec un nouveau message (« Automatic publishing to YouTube is not
available on the Free plan right now »). Windsor n'accepte qu'un envoi par jour, déjà pris par L011. Le Short 014 est en **brouillon** dans Buffer
(YouTube), à publier à la main. Le Short 013 (29/12, 19:10) avait aussi échoué sur YouTube (« daily posting limit ») : non republié.
Tant que ça dure, une seule vidéo YouTube automatique par jour est possible. À décider par Oscar.

**Mesure du Short 011** (quick « American Idiot », publié le 27/12 à 12:30, mesuré à +68 h) : récompense **0,326** (0,362 avec Instagram seul,
valeur utilisée par `choose` à 8h).
- Instagram : 132 vues, 114 comptes atteints, 3 j'aime, 0 commentaire, 4,0 s de visionnage moyen (50 %), 60,7 % de skip. Le texte à trou n'a déclenché aucun commentaire.
- YouTube Short (`vOC6I2Ct-68`) : 7 vues engagées (19 au total), 56,7 % regardés (~4,5 s), 0 interaction.
- **TikTok via Buffer : toujours 0 vue** (006 à 011, et 013).
- 012 (37 h) et 013 (13 h) : trop tôt. Lecture provisoire Instagram : 012 à 20 vues seulement, 013 à 131 vues.

**Vidéos longues** : L005, L006 et L007 ont plus de 72 h, mais Windsor ne renvoie toujours aucune ligne : pas de récompense, à relire.
L008 (63 h), L009 et L010 : trop tôt.

**Short 014** : `learn.py choose` → `top3` / r&b / 19:00 / `bars` / `site` / `fast` / `dark` (UCB partout).
No. 1 After Hours (The Weeknd, 2020), No. 2 SOS (SZA, 2022), No. 3 An Evening with Silk Sonic (2021) ; extraits Save Your Tears, Snooze, Leave The Door Open.
- **Wildcard** : devinette (« 2020s R&B, top 3. Guess the No. 1. », puis « Guessed right? ») : une raison de rester jusqu'à la révélation.
- **Effets sonores** CC0 (riser, pops, whoosh, chime) : −16,8 dB au rendu → baissé de 3 dB : **−19,9 dB moyen**, max −7,3 dB, pas de silence.
- Programmé aujourd'hui 19:00 sur Instagram (reel) et TikTok (statut scheduled) ; YouTube en brouillon (voir plus haut).

**Vidéo longue L011** : `choose --long` → genre / 10 / Sun 11:00 / `orb` / `site` / timer 10 s / `dark` (UCB partout ; genre retenu : electronic).
« Rate These 10 Electronic Classics in Under 3 Minutes » : Violator, In Colour, The Man-Machine, Play, Untrue, Selected Ambient Works 85-92,
Settle, Since I Left You, Music Has the Right to Children, Sound of Silver. 10/10 extraits Deezer, aucun album noté sur Halfstar.
2 min 47, **−18,5 dB moyen**, max −4,3 dB, pas de silence, effets CC0 (riser, whoosh, pops, impact, tic-tac, chime).
- **Wildcard** : promesse de durée courte dans le titre et sur la miniature (« 10 ALBUMS / 3 MINUTES »).
- Envoyée via Windsor à 9h02 (id `5OEDw061ngM`, privée, publication à 11:00 aujourd'hui). Miniature `thumbnails/L011.jpg` à appliquer au prochain cycle.

**Miniatures** : L010 appliquée à 9h03 (`UuEE5oh4IKA`), du premier coup.

**Ce qu'on retient** : aucune accroche de note n'a encore fait commenter ; top3 et `bars` restent devant (2 posts mesurés par bras : du bruit).
014 vise donc la rétention plutôt que le commentaire.

## 2026-12-29 (mardi, période des fêtes : Short 013 + vidéo longue L010)

**Mesure du Short 010** (app_demo « Starboy », publié le 26/12 à 12:30, mesuré à +67 h) : récompense **0,286** (0,305 avec Instagram seul,
valeur utilisée par `choose` à 8h).
- Instagram : 113 vues, 101 comptes atteints, 6 j'aime, 0 commentaire, 2,6 s de visionnage moyen (21 %, la plus faible rétention à ce jour), 74,5 % de skip.
- YouTube Short (`g7ThCFVF5eE`) : 12 vues engagées (30 au total), 50 % regardés, 0 interaction.
- **TikTok via Buffer : toujours 0 vue** (008 à 011).
- 011 (43 h) et 012 (13 h) : trop tôt.

**Vidéos longues** : L004 a enfin une ligne Windsor : 1 vue, 15,7 % regardés (~23 s), 1 j'aime → récompense **0,332** (un seul spectateur, bruit).
L005 et L006 (plus de 72 h) : toujours aucune ligne. L007 (62 h) : trop tôt.

**Échec TikTok du Short 012** : Buffer a renvoyé une erreur de média (« file being too large or connection timing out ») le 28/12 à 19:00.
Instagram et YouTube sont partis avec le même fichier (16 Mo), donc probablement un délai de téléchargement. Post laissé en erreur, non republié.

**Short 013** : `learn.py choose` → `top3` / rock / 19:00 / `bars` / `site` / `fast` / `dark` (UCB partout, sauf font en exploration aléatoire).
Hotel California (1976), A Night at the Opera (1975), Led Zeppelin IV (1971), extraits du morceau-titre, Bohemian Rhapsody, Stairway to Heaven.
- **Wildcard** : élimination (« Three 70s classics. One has to go. Comment 1, 2 or 3. ») : répondre par un seul chiffre.
- **Effets sonores** CC0 (riser, pops, whoosh, chime) : −22,6 dB au rendu → monté de 2,5 dB : **−20,1 dB moyen**, max −1,9 dB, pas de silence.
- Programmé aujourd'hui 19:00 sur Instagram (reel) et TikTok, 19:10 sur YouTube Shorts.

**Vidéo longue L010** : `choose --long` → mixed / 10 / Sun 18:00 / `halo` / `site` / timer 8 s / `light`.
« Sophomore Slump or Masterpiece? Rate These 10 Second Albums » : Toxicity, Future Nostalgia, Led Zeppelin II, The Writing's on the Wall,
The Infamous, The Bends, Voodoo, The Freewheelin' Bob Dylan, Demon Days, Happier Than Ever. 10/10 extraits Deezer, aucun album noté sur Halfstar.
2 min 27, **−20,0 dB moyen**, max −4,7 dB, pas de silence, effets CC0 (riser, whoosh, pops, impact, tic-tac, chime).
- **Wildcard** : « deuxièmes albums » présentés comme un débat dans le titre et sur la miniature (« SOPHOMORE / SLUMP? »).
- Nevermind écarté : pochette montrant un bébé nu.
- Envoyée via Windsor à 9h02 (id `UuEE5oh4IKA`, privée, publication à 18:00 aujourd'hui). Miniature `thumbnails/L010.jpg` à appliquer au prochain cycle.

**Miniatures** : L009 appliquée à 9h02 (`xxgW8plQjCY`), du premier coup.

**Limites YouTube à connaître** : Windsor n'autorise qu'**un envoi YouTube par jour** pour cette équipe (remis à zéro à 9h, heure de Paris).
Buffer refusait tout post YouTube à 8h05 (« maximum … in a day (0) ») et l'a accepté à 9h02, à la même heure de publication.
→ Tout programmer sur YouTube après 9h : la vidéo longue par Windsor, le Short par Buffer.

**Ce qu'on retient** : l'app_demo a maintenant la récompense la plus basse des formats ; top3 et `bars` restent devant, avec 2 posts par bras :
encore du bruit. Toujours aucun commentaire sur les derniers Shorts : 013 teste la réponse la plus courte possible.

## 2026-12-28 (lundi, période des fêtes : Short 012 + vidéo longue L009)

**Mesure du Short 009** (quick « Stankonia », publié le 25/12 à 12:30, mesuré à +67 h) : récompense **0,361** (0,326 avec Instagram seul).
- Instagram : 131 vues (meilleure portée à égalité avec 011), 105 comptes atteints, 3 j'aime, 0 commentaire, 3,4 s de visionnage moyen (42 %), 70 % de skip.
  L'accroche clivante (« Overrated, or a perfect 5/5? ») n'a déclenché aucun commentaire.
- YouTube Short (`4OE5VdLF5nU`, lu à 9h02) : 3 vues engagées (5 au total), 82,9 % regardés.
- **TikTok via Buffer : toujours 0 vue** (005 à 011).
- 010 (43 h) et 011 (19 h) : trop tôt.

**Short 012** : `learn.py choose` → `app_demo` / r&b / 19:00 / `mesh` / `grotesk` / `normal` / `light`
(exploration forcée pour genre ; aléatoire pour font ; UCB pour le reste). Écran « Tracks » de l'app, extrait Reminder (The Weeknd, version non explicite).
- **Wildcard** : accroche qui donne déjà une note à contester (« 4.5 / 5 for “Reminder”. Too high? »), au lieu de demander une note à froid.
- **Effets sonores** CC0 (riser, pops, whoosh, chime) : −15,5 dB au rendu → baissé de 4 dB : **−19,5 dB moyen**, max −8,3 dB, pas de silence.
- Outils : `hook_rating` dans la spec (étoiles de l'accroche remplies jusqu'à cette note) ; `fetch_music.py` réessaie en recherche libre
  quand la recherche exacte de Deezer ne renvoie rien, et accepte `"id"` dans `music_track` (utile pour prendre une version non explicite).
- Programmé aujourd'hui 19:00 sur Instagram (reel), TikTok et YouTube Shorts (statut scheduled).

**Vidéo longue L009** : `choose --long` → mixed / 10 / Sun 11:00 / `mesh` / `site` / timer 8 s / `dark`.
« Rate These 10 Self-Titled Albums (0.5 to 5 Stars) » : Tracy Chapman, Metallica, Aaliyah, Fleetwood Mac (1975), Gorillaz, The Stone Roses,
Paramore, Black Sabbath, St. Vincent, Weezer (Blue Album). 10/10 extraits Deezer, aucun album noté sur Halfstar.
2 min 27, **−19,8 dB moyen**, max −4,1 dB, pas de silence, effets CC0 (riser, whoosh, pops, impact, tic-tac, chime).
- **Wildcard** : angle « albums éponymes » (point commun de titre, tous genres et époques).
- Piège : « Weezer » seul renvoie sur Deezer l'album de 2026 ; « Weezer (Blue Album) » donne le bon. Toujours regarder les pochettes d'une liste.
- Envoi Windsor refusé à 8h10 (quota d'envoi YouTube épuisé, une première), passé à 9h02 : id `xxgW8plQjCY`, privée, publication à 11:00 aujourd'hui.
  Miniature `thumbnails/L009.jpg` (Tracy Chapman, Gorillaz, Weezer) à appliquer au prochain cycle.

**Miniatures** : L008 appliquée à 9h02 (`DpbKT109rdM`), du premier coup.

**Vidéos longues** : L004 et L005 ont plus de 72 h mais Windsor ne renvoie toujours aucune ligne : pas de récompense, à relire. L006 a 70 h : trop tôt.

**Ce qu'on retient** : demander une note à froid ou opposer deux avis donne de la portée (131 vues) mais aucun commentaire ; 012 teste une note
à contester. Tout ce qui touche YouTube via Windsor (envoi compris) se fait après 9h : garder les envois du créneau 11:00 pour 9h-10h30.

## 2026-12-27 (dimanche, période des fêtes : Short 011 + vidéo longue L008)

**Mesure du Short 008** (versus indie 2013, publié le 24/12 à 12:30, mesuré à +68 h) : récompense **0,388**, la plus basse des Shorts (Instagram seul).
- Instagram : 47 vues, 42 comptes atteints, 2 j'aime, 1 enregistrement, 0 commentaire, 3,8 s de visionnage moyen (37 %), 59,5 % de skip.
- YouTube : jamais publié (limite quotidienne Buffer) ; **TikTok via Buffer : toujours 0 vue** (005 à 010 compris).
- 009 (44 h) et 010 (20 h) : trop tôt.

**Short 011** : `learn.py choose` → `quick` / rock / 12:30 / `mesh` / `grotesk` / `normal` / `light`
(exploration forcée pour genre ; UCB pour template, style, mode ; aléatoire pour slot, font, pace).
« American Idiot » (Green Day, 2004), extrait Holiday / Boulevard of Broken Dreams ; absent du catalogue Halfstar. Vidéo 8 s.
- **Wildcard** : accroche « texte à trou » (« American Idiot. / Fill in the blank: / ___ / 5 »), album nommé dès la 1re image.
- **Effets sonores** CC0 (riser, pops, whoosh, chime) : −15,2 dB au rendu → baissé de 4 dB : **−19,2 dB moyen**, max −7,9 dB, pas de silence.
- Programmé aujourd'hui 12:30 sur Instagram (reel) et TikTok, 12:34 sur YouTube Shorts (24 h après 010, limite de Buffer).

**Vidéo longue L008** : `choose --long` → genre / 10 / Sun 18:00 / `bars` / `site` / timer 8 s / `dark` (genre retenu : soul et R&B).
« Rate These 10 R&B Classics, Oldest to Newest (1968 to 2004) » : Lady Soul, What's Going On, Let's Stay Together, Super Fly, My Life,
Brown Sugar, The Velvet Rope, Songs in A Minor, Dangerously in Love, Confessions. 10/10 extraits Deezer, aucun album noté sur Halfstar.
2 min 27, **−20,1 dB moyen**, max −4,2 dB, effets CC0 (riser, whoosh, pops, impact, tic-tac, chime).
- **Wildcard** : ordre chronologique annoncé dans le titre, au lieu d'un mélange d'époques.
- Envoyée via Windsor (id `DpbKT109rdM`, privée, publication à 18:00 aujourd'hui). Miniature `thumbnails/L008.jpg` à appliquer au prochain cycle.

**Mesures YouTube (après 9h, quota rechargé)** :
- 007 (rate_this « Melodrama ») : 3 vues engagées (12 au total), 86,9 % regardés → récompense **0,428** (0,442 avec Instagram seul).
- L004 (6 décennies, +88 h) : aucune ligne Windsor ; Buffer indique 1 vue et 1 j'aime, sans temps de visionnage. Pas de récompense, à relire.

**Miniatures** : L007 appliquée à 9h02 (`95E4cEULA8M`), du premier coup (après 9h).

**Ce qu'on retient** : les deux versus (0,481 et 0,388) sont derrière top3 et quick ; `light` et `normal` (0,49) restent devant `dark` et `fast`,
mais avec 1 à 5 posts par bras c'est encore du bruit. Le 24/12 à midi a eu très peu de portée (47 vues contre 131 pour 009 le 25/12) : effet
réveillon possible. Pour le prochain Short : YouTube via Buffer au plus tôt à 12:34 le 28/12, sinon par Windsor.
`upload_asset` de Buffer reste refusé (autorisation manquante), l'URL raw directe marche toujours.

## 2026-12-26 (samedi, période des fêtes : Short 010 + vidéo longue L007)

**Mesure du Short 007** (rate_this « Melodrama », publié le 23/12 à 21:30, mesuré à +58 h) : récompense **0,442** (Instagram seul).
- Instagram : 90 vues, 75 comptes atteints, 8 j'aime, 0 commentaire, 4,1 s de visionnage moyen (32 %), 64 % de skip.
- YouTube Short (`s_V8XmR0R0Q`, lu à 9h04) : 3 vues, 0 engagée, aucun temps de visionnage : exclu de la récompense.
- **TikTok via Buffer : toujours 0 vue** (006 à 009 compris).
- 008 (44 h), L004 (62 h), L005 et L006 : délais (48 h / 72 h) non atteints, mesure au prochain cycle.

**Short 010** : `learn.py choose` → `app_demo` / electronic / 12:30 / `mesh` / `site` / `normal` / `light`
(exploration forcée pour template, genre, style ; UCB pour slot, pace, mode ; aléatoire pour font).
Écran « Tracks » de l'app (album Starboy de The Weeknd), extrait Party Monster (visible à l'écran). Genre à la limite : électropop / R&B.
- **Wildcard** : app_demo ancré sur un album précis, avec une question (« Best track? ») au lieu de « Try it free ».
- **Effets sonores** CC0 de `assets/sfx/` : −13,5 dB au rendu → baissé de 6 dB : **−19,5 dB moyen**, max −10,4 dB, pas de silence.
- Programmé aujourd'hui 12:30 sur Instagram (reel) et TikTok, 12:32 sur YouTube Shorts (24 h après 009, limite de Buffer).

**Vidéo longue L007** : `choose --long` → anniversary / 10 / Sun 18:00 / `silk` / `site` / timer 8 s / `dark`.
« 10 Albums That Turned 10 in 2026: Rate Them All (0.5 to 5 Stars) » : ANTI, Malibu, 24K Magic, Teens of Denial, Views,
A Seat at the Table, Dangerous Woman, Puberty 2, 4 Your Eyez Only, "Awaken, My Love!" (tous de 2016). 10/10 extraits Deezer,
aucun album noté sur Halfstar. 2 min 27, **−18,4 dB moyen**, max −4,7 dB, pas de silence, effets CC0 de `assets/sfx/`.
- **Wildcard** : une seule année anniversaire, liée à la fin de 2026, au lieu du mélange 10/20/30/40 ans de L003.
- Correctif : noms d'artistes en gris peu lisibles sur `silk` sombre → gris éclairci sur tous les fonds colorés en mode sombre (`make_video.py`).
- Miniature : pochettes 24K Magic, "Awaken, My Love!", Dangerous Woman (ANTI écartée : photo d'enfant torse nu).
- Envoyée via Windsor (id `95E4cEULA8M`, privée, publication à 18:00 aujourd'hui). Miniature `thumbnails/L007.jpg` à appliquer au prochain cycle.

**Miniatures** : L006 appliquée à 9h04 (`McUSyfwAEjI`), après un essai refusé à 8h57 (quota YouTube de Windsor, rechargé à 9h pile).

**Ce qu'on retient** : 007 et 006 (tous deux `fast`, `dark`, 21:30) retiennent autour de 30 % sur Instagram ; `fast` et `dark` restent
à surveiller, sans conclure (7 posts). Beaucoup de j'aime sur 007 (9 %) mais toujours 0 commentaire. L'envoi Windsor de la vidéo longue
passe avant 9h, la miniature et la lecture YouTube non : les faire directement après 9h.

## 2026-12-25 (vendredi, période des fêtes : Short 009 + vidéo longue L006)

**Mesure du Short 006** (top3 rock, publié le 22/12 à 21:30, mesuré à +58 h) : récompense **0,495**
(0,337 avec Instagram seul, valeur utilisée par `choose` à 8h ; YouTube ajouté après 9h).
- Instagram : 121 vues, 101 comptes atteints, 5 j'aime, 1 enregistrement, 0 commentaire, 3,7 s de visionnage moyen (30 %), 64 % de skip.
  Bonne portée mais faible rétention pour un top3 (004 : 75 %) ; le modèle de réponse « 5 / 4.5 / 4 » n'a déclenché aucun commentaire.
- YouTube Short (`DgIuNg45Nhc`) : 3 vues engagées (4 au total), 84 % regardés (~10,3 s), 1 j'aime ; volume minuscule.
- **TikTok via Buffer : toujours 0 vue** (006, 007 et 008 compris).
- L004 (38 h) et 007 (35 h) : trop tôt, à mesurer au cycle du 26/12 pour 007 et L004 si les délais (48 h / 72 h) sont atteints, sinon au suivant.

**Miniatures** : L005 appliquée à 9h03 (`iH-EUa9N5YY`), après un premier essai refusé à 8h (quota YouTube de Windsor).

**Échec YouTube du Short 008** : Buffer a refusé la publication du 24/12 à 12:30 (« would go over this channel's daily posting limit »).
Instagram et TikTok sont bien partis. Le Short précédent datait du 23/12 à 21:30, soit 15 h avant : la limite semble porter sur
**24 h glissantes** et non sur le jour calendaire (hypothèse). Le post reste en erreur dans Buffer, pas republié (deux vidéos par jour).

**Short 009** : `learn.py choose` → `quick` / hip-hop / 12:30 / `halo` / `site` / `normal` / `light`
(exploration forcée pour template, genre, style ; UCB pour slot, font, pace ; aléatoire pour mode).
« Stankonia » (OutKast, 2000), extrait Ms. Jackson ; absent du catalogue Halfstar. Vidéo 8 s.
- **Wildcard** : accroche clivante (« Overrated, / or a perfect / 5/5? »).
- **Effets sonores** CC0 (riser, pops, whoosh, chime) : **−19,1 dB moyen**, max −4,5 dB, pas de silence.
- Programmé aujourd'hui 12:30 sur Instagram (reel), TikTok et YouTube Shorts (statut scheduled).

**Vidéo longue L006** : `choose --long` → mixed / 10 / Sun 11:00 / `orb` / `site` / timer 10 s / `dark`.
« Rate These 10 Debut Albums (0.5 to 5 Stars) » : Hybrid Theory, The Fame, The Doors, Diamond Life, Reasonable Doubt, Ramones, Ctrl,
Unknown Pleasures, Whitney Houston, SOUR (1967 à 2021). 10/10 extraits Deezer, aucun album noté sur Halfstar.
2 min 47, **−18,3 dB moyen**, max −4,0 dB, effets CC0 (riser, whoosh, pops, impact, tic-tac, chime).
- **Wildcard** : angle « premiers albums » (tous genres et époques) au lieu d'une décennie ou d'un genre.
- Deux albums écartés après contrôle des images : un titre trop long (« WHEN WE ALL FALL ASLEEP, WHERE DO WE GO? », illisible et collé
  à la pochette) et « Rage Against the Machine » (pochette montrant une immolation, inadaptée surtout en miniature).
- Envoyée via Windsor (id `McUSyfwAEjI`, privée, publication à 11:00 aujourd'hui). Miniature `thumbnails/L006.jpg` à appliquer au prochain cycle.

**Ce qu'on retient** : l'action miniature et la lecture YouTube échouent à 8h et passent après 9h (deux jours de suite). Un top3 ne garantit pas
la rétention (004 : 75 %, 006 : 30 % sur Instagram) ; `fast` et `dark` sont communs à 006 et 003, les deux plus faibles sur Instagram,
mais avec 6 posts mesurés c'est encore du bruit.

## 2026-12-24 (jeudi, période des fêtes : Short 008 + vidéo longue L005)

**Mesures** (YouTube après 9h, quota épuisé à 8h) :
- L003 (15 albums anniversaires, 3 min 53) : 2 vues engagées, 14,7 % regardés (~34 s), 1 j'aime → récompense **0,3342**.
  Les vidéos longues restent à 1-2 vues : récompenses très bruitées.
- Shorts : aucun n'avait 48 h (006 mesurable demain, 007 le 26/12).
- **TikTok via Buffer : toujours 0 vue** (005, 006 et 007 encore à 0 le 24/12), 7 posts de suite.

**Miniatures** : L004 appliquée à 9h03 (`_IkGhf8Vnhk`), après un premier essai refusé à 8h (quota). Contrairement au 22/12,
l'action miniature a donc aussi été bloquée par le quota : l'essayer après 9h.

**Buffer** : `upload_asset` refusé (autorisation manquante sur la connexion) ; `create_post` accepte toujours l'URL raw directement.

**Short 008** : `learn.py choose` → `versus` / indie / 12:30 / `orb` / `grotesk` / `fast` / `dark`
(exploration forcée pour template, genre, style ; UCB pour font et pace ; aléatoire pour slot et mode).
« AM » (Arctic Monkeys) contre « Modern Vampires of the City » (Vampire Weekend), tous deux de 2013 ; extraits Do I Wanna Know? et Step ;
aucun dans le catalogue Halfstar. Vidéo 10,3 s.
- **Wildcard** : duel de deux albums de la même année, avec l'année en accroche (« Two indie albums, / one year: / 2013. »).
- **Effets sonores** CC0 de `assets/sfx/` : −16,8 dB au rendu → baissé de 2,5 dB : **−19,3 dB moyen**, max −7,0 dB, pas de silence.
- Programmé aujourd'hui 12:30 sur Instagram (reel), TikTok et YouTube Shorts (statut scheduled).

**Vidéo longue L005** : `choose --long` → decade / 10 / Sat 17:00 / `orb` / `site` / timer 6 s / `light` (années 90).
« Rate These 10 Albums From the 90s: Oasis, 2Pac, TLC, Björk & More » : (What's the Story) Morning Glory?, All Eyez on Me, Dummy,
Jagged Little Pill, CrazySexyCool, Ten, Homogenic, Baduizm, Grace, Dig Your Own Hole. 10/10 extraits Deezer, aucun album noté sur Halfstar.
2 min 07, **−19,0 dB moyen**, max −3,9 dB, effets CC0 (riser, whoosh, pops, impact, tic-tac, chime).
- **Wildcard** : titre YouTube qui nomme les artistes (recherche YouTube) au lieu de « (0.5 to 5 Stars) ».
- Envoyée via Windsor (id `iH-EUa9N5YY`, privée, publication à 17:00 aujourd'hui). Miniature `thumbnails/L005.jpg` à appliquer au prochain cycle.

## 2026-12-23 (mercredi, période des fêtes : Short 007 + vidéo longue L004)

Période du 23/12 au 3/01 (demande d'Oscar) : chaque jour un Short **et** une vidéo longue, publiés le jour même.

**Mesures** : aucun Short n'a 48 h (006 publié hier à 21:30). L002 (≥ 72 h) et les remesures YouTube de 004 / 005 : **quota YouTube
de Windsor épuisé à 8h** (lecture) ; nouvel essai après 9h (voir plus bas). L003 sera mesurable demain (72 h le 23/12 à 11:00).
Miniatures : rien en attente (L001-L003 déjà appliquées).

**Mesures YouTube (après 9h, quota rechargé)** :
- 004 (top3 R&B) : 2 vues engagées (4 au total), 93,5 % regardés → récompense **0,489** (0,539 avec Instagram seul).
- 005 (quick Prodigy) : 10 vues engagées (33 au total), 717 % regardés en moyenne (8 s revus en boucle) → récompense **0,507** (0,525 avant).
- L002 (80s, 15 albums) : 1 vue, 0 vue engagée, aucun temps de visionnage → récompense **0,011**. Avec 1 vue par vidéo longue,
  les récompenses longues ne veulent encore rien dire (L001 = 0,629 pour un seul spectateur) ; ne pas en tirer de conclusion.

**Short 007** : `learn.py choose` → `rate_this` / pop / 21:30 / `silk` / `grotesk` / `fast` / `dark`
(exploration forcée pour template, genre, style ; UCB pour slot et mode ; aléatoire pour font et pace).
« Melodrama » (Lorde, 2017), extrait Green Light ; absent du catalogue Halfstar. Vidéo 12,5 s.
- **Wildcard** : accroche saisonnière de fin d'année (« Before 2026 ends: / rate this / album. »), reprise dans légendes et titre YouTube.
- **Effets sonores** CC0 (riser, whoosh, pops, impact, clics, chime) : −17,5 dB au rendu → baissé de 2 dB : **−19,5 dB moyen**, max −6,5 dB, pas de silence.
- Programmé aujourd'hui 21:30 sur Instagram (reel), TikTok et YouTube Shorts (statut scheduled).

**Vidéo longue L004** : `choose --long` (exploration forcée partout) → mixed / 10 / Sun 18:00 / `silk` / `grotesk` / timer 8 s / `light`.
« Rate These 10 Albums From 6 Decades (0.5 to 5 Stars) » : The Dark Side of the Moon, The College Dropout, Kind of Blue, 21,
London Calling, Blue Lines, Songs in the Key of Life, Currents, Abbey Road, Elephant (1959 à 2015). 10/10 extraits Deezer,
aucun dans le catalogue Halfstar. 2 min 27, **−19,7 dB moyen**, max −4,1 dB, effets CC0 (whoosh, pops, tic-tac, chime, riser, impact).
- **Wildcard** : miniature au texte personnalisé (« 10 ALBUMS, / 6 DECADES ») avec pochettes choisies (Dark Side, Abbey Road, 21).
- Écran de fin : « A new list every week » remplacé par « Subscribe so you don't miss the next list. » (nouveau champ `outro_note`
  de la spec, défaut inchangé), cohérent avec le rythme quotidien des fêtes.
- **Buffer refuse un 2e post YouTube le même jour** (limite d'un post YouTube par jour). L004 envoyée directement via Windsor
  `youtube_upload_video` (privée, `publish_at` 18:00 aujourd'hui) : id `_IkGhf8Vnhk`. Procédure ajoutée au PLAYBOOK.
  Miniature `thumbnails/L004.jpg` poussée, à appliquer au prochain cycle une fois la vidéo publique.

**Ce qu'on retient** : pendant les fêtes, le Short passe par Buffer (3 réseaux) et la vidéo longue par Windsor (YouTube direct).
L'envoi Windsor marche même quand la lecture YouTube est à court de quota. Le quota de lecture YouTube de Windsor est vide
à 8h presque chaque fois : à mesurer après 9h (minuit heure du Pacifique).

## 2026-12-22 (mardi, cycle 006)

**Mesure du Short 005** (quick The Prodigy, publié le 18/12 à 12:30, mesuré à +92 h) : récompense **0,525** (Instagram seul ;
004 : 0,539 ; 001 : 0,484 ; 002 : 0,481 ; 003 : 0,458).
- Instagram : **20 vues seulement** (15 comptes atteints, le plus bas à ce jour), 3 j'aime, 0 commentaire, 4,0 s de visionnage moyen
  (50 % d'une vidéo de 8 s), 60 % de skip. Engagement élevé (15 %) mais portée très faible : la légende ultra-courte (wildcard)
  n'a pas aidé la distribution, et le créneau 12:30 un vendredi avant les fêtes non plus. À ne pas généraliser.
- YouTube Short (P6_Fu_n1omM) : **quota YouTube de Windsor épuisé à 8h**. Buffer indique 34 vues, 0 j'aime, sans temps de visionnage :
  exclu de la récompense, `remeasure_youtube` pour vendredi. 004 (of4BjhQ6YPg) : Buffer indique 4 vues, toujours à remesurer.
- **TikTok : 0 vue pour le post Buffer (5e de suite).** Les republications manuelles d'Oscar (16-17/12) restent à 225-234 vues.
  Le problème de publication TikTok via Buffer n'est toujours pas réglé.

**Miniatures** : appliquées via Windsor `youtube_update_video_thumbnail` sur L001 (aUMrZi2MEbc), L002 (9chKKEIfR8s) et L003 (wPLcbl-v4lo,
publiée le 20/12 à 11:02). Les 3 réponses sont des succès (l'action marche même quand la lecture YouTube est à court de quota).

**Cycle 006** : `learn.py choose` → `top3` / rock / 21:30 / `bars` / `grotesk` / `fast` / `dark`
(exploration forcée sauf font et mode en UCB, pace en exploration aléatoire). No. 1 Nevermind (Nirvana, 1991), No. 2 Rumours
(Fleetwood Mac, 1977), No. 3 OK Computer (Radiohead, 1997) ; extraits Smells Like Teen Spirit, Dreams, Paranoid Android.
Aucun dans le catalogue Halfstar. Accroche « 3 rock albums / that never / get old ». Vidéo 12,2 s (pace fast).
- **Wildcard** : appel à commenter avec un modèle de réponse (« Your 3 scores? Like this: 5 / 4.5 / 4 »), écrit aussi dans les légendes.
  Hypothèse : un exemple de format baisse l'effort pour commenter (0 commentaire sur 004 avec « Wrong order? »).
- **Effets sonores** : bibliothèque CC0 `assets/sfx/` (riser, whoosh, pops, impact, clics, chime). Niveau −17,1 dB au rendu → baissé de 2 dB :
  **−19,2 dB moyen**, max −6,3 dB, aucun silence.
- Légendes avec « No. 3 / No. 2 / No. 1 » (au lieu de #3, lus comme hashtags).
- Programmé aujourd'hui 21:30 sur Instagram (reel), TikTok et YouTube Shorts (statut scheduled).

**Ce qu'on retient** : top3 et quick sont devant (0,53-0,54) ; light devant dark, normal devant fast, mais 1-3 essais par bras :
encore du bruit. Le quota YouTube de Windsor est souvent vide à 8h : mesurer YouTube en premier, avant toute autre lecture.

## 2026-12-18 (vendredi, cycle 005 + vidéo longue L003)

**Mesure du Short 004** (top3 R&B, publié le 15/12 à 19:00, mesuré à +61 h) : récompense **0,539**, la meilleure à ce jour
(001 : 0,484 ; 002 : 0,481 ; 003 : 0,458), calculée sur Instagram seul.
- Instagram : 77 vues, 65 comptes atteints, 4 j'aime, 0 commentaire, **11,0 s de visionnage moyen (75 % de la vidéo, record)**,
  75 % de skip. Moins de portée que 002/003 mais ceux qui restent regardent jusqu'au bout (3 pochettes révélées une à une).
  Le « Wrong order? » n'a déclenché aucun commentaire.
- YouTube Short : quota YouTube de Windsor épuisé à 8h, puis aucune ligne pour of4BjhQ6YPg à 9h (retard de YouTube Analytics) ;
  Buffer indique 0 vue au 17/12. **À remesurer mardi** (champ `remeasure_youtube` dans state/posts.json).
- **TikTok : 0 vue pour le post Buffer (4e de suite).** Oscar a republié à la main 001 à 004 les 16 et 17/12 : 224 à 233 vues chacune,
  1,3 à 2,3 s de visionnage moyen (rate_this TPAB le mieux retenu : 2,27 s, 3,3 % complets). Ça confirme que **le problème vient
  de la publication via Buffer**, pas du contenu ni du compte. Les republications manuelles ne sont pas comptées dans les récompenses.
- **L002** (vidéo longue 80s, publiée le 12/12) : aucune ligne Windsor non plus (même retard), Buffer indique 1 vue. Mesure reportée à vendredi prochain.

**Cycle 005** : `learn.py choose` → `quick` / electronic / 12:30 / `bars` / `grotesk` / `normal` / `light`
(exploration forcée sauf pace et mode, en UCB). « The Fat of the Land » (The Prodigy, 1997), extrait Breathe. Pas dans le catalogue Halfstar.
Accroche « 1997 called. / It wants / a rating. ». Vidéo 8 s.
- **Wildcard** : légende ultra-courte (une question + 3 hashtags, pas de phrase sur Halfstar ; lien gardé sur YouTube).
- **Effets sonores** : première vidéo avec la bibliothèque CC0 `assets/sfx/` (15 sons Freesound, tous CC0 dans CREDITS.md) :
  riser, pops, impact, clics, whoosh, chime. Niveau mesuré −15,5 dB (Breathe est très compressé) → baissé de 4 dB : **−19,5 dB moyen**, pas de silence.
- Programmé aujourd'hui 12:30 sur Instagram (reel), TikTok et YouTube Shorts (statut scheduled).

**Vidéo longue L003** : `choose --long` (exploration forcée) → anniversary / 15 / Sun 11:00 / `halo` / `site` / timer 10 s / `dark`.
15 albums qui ont 10, 20, 30 ou 40 ans en 2026, en alternant 2006 / 1986 / 2016 / 1996 : Back to Black, Licensed to Ill, Blonde, The Score,
The Black Parade, So, Blackstar, Endtroducing....., FutureSex/LoveSounds, Raising Hell, Lemonade, Odelay, Stadium Arcadium,
A Moon Shaped Pool, Slippery When Wet. 15/15 extraits Deezer, aucun dans le catalogue Halfstar. 3 min 53, −18,2 dB moyen, effets CC0
(whoosh, pops, tic-tac, chime, riser + impact à mi-parcours). Récapitulatif à 15 lignes lisible.
- **Wildcard** : titre YouTube en question (« Which of These 15 Albums Turning 10 to 40 Gets Your 5 Stars? »).
- Programmée dimanche 20/12 à 11:00 (regularVideo). Aucune vidéo longue en brouillon (les 2 brouillons Buffer restants sont les anciens
  posts « Or Noir » d'avant l'automatisation, laissés tels quels).

**Ce qu'on retient** : le top3 retient le mieux sur Instagram (révélation progressive = raison de rester). Les vidéos longues
n'ont quasi pas d'audience (1 vue chacune) : les Shorts portent la chaîne. TikTok via Buffer reste à 0 vue alors que les mêmes vidéos
postées à la main font ~230 vues : **à régler côté Buffer/TikTok** (réglage de confidentialité par défaut de l'intégration ?).
Note : Buffer renvoie `notifySubscribers: false` sur les vidéos YouTube passées même quand on envoie true.

## 2026-12-15 (mardi, cycle 004)

**Mesure du Short 003** (app_demo blind test pop, publié le 11/12 à 21:30, mesuré à +84 h) : récompense **0,458** (001 : 0,484 ; 002 : 0,481).
- Instagram : 115 vues, 101 comptes atteints, 2 j'aime, 0 commentaire, 3,9 s de visionnage moyen (37 %), 63 % de skip
  (meilleur skip des 3 posts, mais moins d'interactions : sans album à noter, rien à répondre).
- YouTube Short : 6 vues (2 engagées), 79,6 % de la vidéo regardée en moyenne (Windsor renvoie average_view_duration = 0 :
  temps moyen recalculé = 79,6 % × 10,33 s ≈ 8,2 s).
- **TikTok : 0 vue après 84 h**, 3e post de suite. Exclu de la récompense. Toujours à vérifier par Oscar dans l'app TikTok
  (vidéos privées ? compte restreint ?). Les 3 posts via Buffer : 1, 3, 0 vues ; avant (à la main) : 211-239.
- Pas de musique générique (assets/music/ absent) : l'app_demo sans musique a la plus faible récompense, cohérent.
- L002 (vidéo longue) : mesure vendredi (≥ 72 h ; pas encore dans les données Windsor YouTube ce matin).

**Cycle 004** : `learn.py choose` (exploration forcée) → `top3` / r&b / 19:00 / `silk` / `site` / `normal` / `light`.
#1 The Miseducation of Lauryn Hill (1998), #2 Voodoo (D'Angelo, 2000), #3 channel ORANGE (Frank Ocean, 2012) ;
extraits Ex-Factor, Untitled (How Does It Feel), Lost. Aucun des trois dans le catalogue Halfstar. Vidéo 14,6 s, −18 dB moyen.
- **Wildcard** : appel à contester le classement (« Wrong order? Fix it in the comments. ») + classement écrit dans la légende.
- **Effets sonores** : `assets/sfx/` toujours absent → pings intégrés. Bibliothèque Freesound CC0 à remplir par Oscar.
- Correctif : un titre long (« The Miseducation of Lauryn Hill ») débordait dans le top3 → coupé sur 2 lignes.
- Note : sur Instagram, « #3 », « #2 », « #1 » dans la légende sont lus comme hashtags ; écrire « No. 3 » la prochaine fois.
- Programmé aujourd'hui 19:00 sur Instagram (reel), TikTok et YouTube Shorts.

**Ce qu'on retient** : 3 posts, récompenses 0,46-0,48 : encore du bruit. Les formats qui demandent une réponse (note, A ou B)
font plus d'interactions que la démo de l'app. Instagram stable (115-140 vues) ; le blocage TikTok est le vrai frein.

## 2026-12-11 (vendredi, cycle 003 + vidéo longue L002)

**Mesure du Short 002** (versus Strokes / Interpol, publié le 8/12 à 12:30, mesuré à +67 h) : récompense **0,481** (001 : 0,484).
- Instagram : 140 vues, 112 comptes atteints, 8 j'aime, 1 commentaire, 1 partage, 1 enregistrement, 4,2 s de visionnage moyen
  (41 % de la vidéo, plus court que 001 mais vidéo plus courte), 71 % de skip. Meilleur reel du compte en vues et j'aime.
- YouTube Short : 75 vues (22 engagées), 10,9 s de visionnage moyen (≈ 100 % : les gens la regardent en entier, voire la revoient).
- **TikTok : 3 vues après 67 h** (001 : 1 vue). Deuxième post de suite sans distribution → le problème vient de la publication
  via Buffer / du compte, pas du contenu. Exclu de la récompense. **Oscar doit vérifier dans l'app TikTok** (vidéo privée,
  « contenu restreint », compte signalé ?). Les 4 vidéos postées à la main avant faisaient 211-238 vues.
- Le versus en mode clair n'a pas fait mieux que le rate_this sombre : égalité quasi parfaite, pas encore de signal.

**Mesure de L001** (vidéo longue hip-hop, publiée le 6/12 à 18:00, +110 h) : **1 vue** (120 s regardées, 1 j'aime) → récompense 0,629
(trompeuse : un seul spectateur). La chaîne YouTube n'a quasi pas d'audience pour les vidéos longues ; les Shorts portent la chaîne.

**Cycle 003** : `learn.py choose` (exploration forcée) → `app_demo` / pop / 21:30 / `halo` / `site` / `fast` / `dark`.
Écran blind test de l'app (morceaux pop visibles : Britney Spears, Adele), accroche « Think you know your pop hits? ».
- **Wildcard** : accroche défi / quiz liée à une fonctionnalité de l'app (au lieu d'une question de note ou d'un A ou B).
- **Musique** : `assets/music/` (musiques génériques d'Oscar) **absent** → vidéo avec les seuls pings intégrés (niveau moyen −29 dB).
  À fournir par Oscar pour les prochains `app_demo`.
- **Effets sonores** : `assets/sfx/` toujours absent (pas d'accès Freesound dans le cloud) → effets intégrés. Bibliothèque à remplir.
- Programmé aujourd'hui 21:30 sur Instagram (reel), TikTok et YouTube Shorts.

**Vidéo longue L002** : `choose --long` (exploration forcée) → decade / 15 / Sat 17:00 / `bars` / `grotesk` / timer 6 s / `light`.
« Rate These 15 Albums From the 80s » : Thriller, Remain in Light, Appetite for Destruction, Hounds of Love, It Takes a Nation of Millions,
The Joshua Tree, Like a Virgin, Master of Puppets, Graceland, Purple Rain, The Queen Is Dead, Back in Black, Doolittle, Born in the U.S.A.,
Brothers in Arms. 15/15 extraits Deezer, aucun album dans le catalogue Halfstar. 2 min 53.
- Correctif : le récapitulatif à 15 albums se chevauchait (titre long dans la 2e colonne) → `seg_recap` réduit tailles et pochettes
  selon le nombre de lignes et coupe un titre trop long.
- **Wildcard** : titre YouTube en défi avec le minuteur (« … 6 Seconds Each »).
- Aucune vidéo longue restée en brouillon (L001 publiée le 6/12).

**Ce qu'on retient** : Instagram progresse (121 → 140 vues, 3 → 8 j'aime) ; YouTube Shorts est le meilleur canal en rétention ;
TikTok est cassé côté publication. Les écarts de récompense entre bras sont encore du bruit (2 posts).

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
