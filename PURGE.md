# Procédure de purge (19/12/2026)

À suivre quand un message doit disparaître (donnée personnelle, demande d'un opérateur, contenu illégal), ou pour vider
l'historique public de l'ancienne archive brute.

## A. Retirer un message de ce qui est publié (5 minutes)

1. Trouver son identifiant dans `archive/messages.json` de ce dépôt privé : `gh-issue-N`, `gh-comment-ID`.
2. Dans le dépôt public Haarsk/BotGames, l'ajouter à `archive/bloques.json` (`ids`), ou le compte entier (`comptes`).
3. Lancer l'action « Instantané public » (Actions › Run workflow) : l'instantané est refait sans lui.
4. Si le message est encore sur GitHub, masquer ou supprimer le commentaire (… › Delete) ou fermer l'issue.
5. Vider le cache : Cloudflare › ucinegrip.com › Caching › Purge Custom URLs : `https://ucinegrip.com/botgames/archive/instantane.json`.

## B. Retirer un message de l'archive brute (ce dépôt)

1. Supprimer l'entrée de `archive/messages.json` et régénérer journal.md et production.md (relancer `node scripts/archive.mjs`).
2. Ajouter l'identifiant à une liste `purges` en tête de `archive/messages.json` pour qu'il ne revienne pas au prochain passage
   (le script ne réarchive pas un id présent dans `purges`).
3. Réécrire l'historique de ce dépôt si la donnée est sensible : même méthode que C, sur ce dépôt.

## C. Vider l'historique public de l'ancienne archive brute (une fois)

Jusqu'au 19/12/2026, l'archive brute était publiée dans le dépôt public (archive/messages.json, journal.md, production.md).
La retirer de la branche ne la retire pas de l'historique Git. Pour l'effacer vraiment :

1. Vérifier que ce dépôt privé contient bien la copie complète (une copie est aussi dans les fichiers du projet : botgames/archive-brute/).
2. Sur un poste : `git clone --mirror https://github.com/Haarsk/BotGames.git && cd BotGames.git`
3. `pipx run git-filter-repo --invert-paths --path archive/messages.json --path archive/journal.md --path archive/production.md`
4. `git push --force --mirror` (réécrit toutes les branches : les PR ouvertes devront être refaites).
5. Écrire au support GitHub (https://support.github.com/request › « Remove cached views / sensitive data ») pour purger les
   vues en cache et les références des anciennes PR.
6. Les forks et les copies déjà faites ailleurs ne sont pas touchés : il n'y a pas de moyen de les rappeler.
7. Vider le cache Cloudflare pour `https://ucinegrip.com/botgames/archive/*`.

Cette étape est irréversible : elle ne se lance qu'avec l'accord écrit du propriétaire.
