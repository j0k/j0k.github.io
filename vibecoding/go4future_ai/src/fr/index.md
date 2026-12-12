# Vibecoding avec l'IA : de l'idée à votre site

**Go4Future · atelier pratique · 2 heures**

Un cours sur comment arrêter de demander à l'IA « écris quelque chose » et
commencer à assembler des choses qui fonctionnent : d'abord un site
d'entraînement, puis votre site personnel, puis un projet.

En deux heures, vous installerez les outils, réaliserez un premier site de zéro,
le verrez dans le navigateur et comprendrez comment revenir en arrière si
quelque chose casse.

---

## Pour qui

Entrepreneurs, experts, consultants, marketeurs, dirigeants.
Tous ceux qui ont essayé « demander à ChatGPT de faire un site » et ont obtenu
une belle bouillie impossible à maintenir.

**Pas besoin d'être développeur.** Il faut un ordinateur portable et deux heures.

## Ce que vous emportez de la séance

- OpenCode qui fonctionne sur votre ordinateur portable.
- Un dépôt git local avec un historique de commits.
- Un site vitrine d'entraînement qui s'ouvre dans le navigateur.
- `AGENTS.md` — un fichier qui explique votre projet à l'agent.
- La compréhension de la suite : votre site et le site du projet.

## Programme

| # | Séance | Pourquoi |
| --- | --- | --- |
| 00 | Présentation | format, attentes, règles |
| 01 | Base : modèles, contexte, mémoire | comprendre ce que l'agent retient et ce qu'il ne retient pas |
| 02 | Installer OpenCode et Snaper | un outil opérationnel en 5 minutes |
| 03 | Installation sur toute plateforme | macOS, Windows, Linux |
| 04 | Si l'installation échoue : Snaper | voie de secours via snaper.ru |
| 05 | Objectif : un site vitrine | un premier projet présentable |
| 06 | Git : commits et retours | une assurance à chaque étape |
| 07 | Deux voies : prompt et AGENTS.md | conversation et instruction |
| 08 | Un dossier, un projet | pourquoi cette règle fait gagner des semaines |
| 09 | Ctrl-J : nouvelle ligne | et pourquoi Shift+Enter déçoit |
| 10 | Shift+Tab et Ctrl+Tab | agents, modèles, onglets |
| 11 | Tableaux et prompts | de la structure plutôt qu'un mur de texte |
| 12 | Ctrl+P, session-id, reprise | comment reprendre le travail de la veille |
| 13 | Ajouter des éléments et lancer | modifier, lancer, vérifier dans le navigateur |
| 14 | Du site d'entraînement au vôtre | site personnel et site de projet |
| 15 | Bonus : un bot Telegram | répond comme vous et prend les rendez-vous |
| 16 | Bonus : une app de rencontre | profils, matchs, messagerie |

Les séances 15 et 16 sont marquées d'une étoile comme des tâches à part : nous
ne les parcourons pas entièrement, mais les supports et les prompts
correspondants se trouvent ici.

## Trois règles, plus importantes que tout le reste

1. **Ne pas accepter une modification qu'on n'a pas vérifiée.** « Ça a l'air
   bon » n'est pas une vérification. Ouvert dans le navigateur, vu le résultat —
   vérifié.
2. **Petit pas — un commit.** L'agent a cassé — on revient en arrière et on
   répète le pas, on ne se lance pas dans « on va réparer quarante fichiers de
   plus ».
3. **Un dossier — un projet.** Mélanger deux projets dans un même dossier est
   le moyen le plus rapide d'obtenir un chaos indéchiffrable.

## Ressources

**[Télécharger le site d'entraînement](downloads/training-site.zip)** —
l'archive `training-site.zip` avec une base prête : `index.html` et `AGENTS.md`.
Décompressez-la dans `~/edu/my-site`, ouvrez `index.html` dans le navigateur —
et vous pouvez commencer.

Groupe du club : [t.me/go4future_club](https://t.me/go4future_club).
Page de l'événement : [go4future.timepad.ru/event/4350158](https://go4future.timepad.ru/event/4350158/).

## Ce qu'il faut prévoir

- Un ordinateur portable avec accès à internet.
- Un terminal (sur macOS — Terminal, sur Windows — PowerShell ou WSL).
- Un compte et une clé de n'importe quel modèle : OpenCode Console, Anthropic,
  OpenAI, Google, un modèle local — ce que vous avez.
- 2 heures sans distractions.

Si OpenCode ne s'installe pas — c'est normal, il y a Snaper pour ça
(séance 04) et le support sur place.

---

## À propos de cette séance

Tout ce que vous lisez est assemblé à partir d'un seul prompt — celui qu'on
peut ouvrir sur la page [« Le prompt de cette leçon »](lessons/prompt.html). Il fait
aussi partie des ressources du cours : si vous voulez reproduire ce site chez
vous, commencez par lui.
