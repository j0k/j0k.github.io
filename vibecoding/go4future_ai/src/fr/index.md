# Atelier #01 : de l'idée à votre site

**Go4Future · 12 décembre 2026 · 16h00–18h00 · Saint-Pétersbourg**

Ceci est le contenu du **premier atelier pratique**, pas du cours entier.
Deux heures, avec votre ordinateur, sans diapositives  : on installe les outils,
on construit le premier site, on apprend à revenir en arrière quand ça casse.

D'autres ateliers suivront — votre site personnel, le site d'un projet, un bot.
Ici se trouve ce que nous avons vu le 12 décembre, et les pistes pour la suite.
---

## Pour qui

Entrepreneurs, experts, consultants, marketeurs, dirigeants.
Tous ceux qui ont essayé « demander à ChatGPT de faire un site » et ont obtenu
une belle bouillie impossible à maintenir.

**Pas besoin d'être développeur.** Il faut un ordinateur portable et deux heures.

## Ce que vous avez emporté de l'atelier

- OpenCode qui fonctionne sur votre ordinateur portable.
- Un dépôt git local avec un historique de commits.
- Un site vitrine d'entraînement qui s'ouvre dans le navigateur.
- `AGENTS.md` — un fichier qui explique votre projet à l'agent.
- La compréhension de la suite : votre site et le site du projet.

## Programme

| # | Thème | Pourquoi |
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

Les thèmes 00–14 sont les deux heures de l'atelier, dans l'ordre. Les thèmes 15
et 16 sont marqués d'une étoile dans l'annonce  : ce sont des tâches à part,
que nous ne parcourons pas entièrement. Leurs supports et prompts sont ici —
au cas où vous voudriez commencer.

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

L'atelier a eu lieu le 12 décembre 2026, de 16h00 à 18h00, à Saint-Pétersbourg,
51 av. Rimski-Korsakov, café « Mamin bazar ».

<figure class="mapfig">
<a href="https://www.openstreetmap.org/?mlat=59.9225605&mlon=30.2940847#map=17/59.9225605/30.2940847"><img src="assets/map-venue.jpg" alt="Café « Mamin bazar », 51 av. Rimski-Korsakov — carte OpenStreetMap"></a>
<figcaption>« Mamin bazar », 51 av. Rimski-Korsakov · <a href="https://www.openstreetmap.org/?mlat=59.9225605&mlon=30.2940847#map=17/59.9225605/30.2940847">ouvrir la carte</a> · <a href="https://www.openstreetmap.org/copyright">© OpenStreetMap</a></figcaption>
</figure>

Le café occupe le rez-de-chaussée du 51, entrée côté avenue Rimski-Korsakov.

**[Télécharger le site d'entraînement](downloads/training-site.zip)** —
l'archive `training-site.zip` avec une base prête : `index.html` et `AGENTS.md`.
Décompressez-la dans `~/edu/my-site`, ouvrez `index.html` dans le navigateur —
et vous pouvez refaire les étapes de l'atelier.

**[Télécharger tout l'atelier](downloads/go4future-ai-course.zip)** — ce site
en entier  : tous les thèmes, trois langues, les sources Markdown et le
générateur. Fonctionne hors ligne, sans serveur.

Groupe du club : [t.me/go4future_club](https://t.me/go4future_club).
Page de l'atelier : [go4future.timepad.ru/event/4350158](https://go4future.timepad.ru/event/4350158/).

## Ce qu'il faut prévoir

- Un ordinateur portable avec accès à internet.
- Un terminal (sur macOS — Terminal, sur Windows — PowerShell ou Windows Terminal).
- Un compte et une clé de n'importe quel modèle : OpenCode Console, Anthropic,
  OpenAI, Google, un modèle local — ce que vous avez.
- 2 heures sans distractions.

Si OpenCode ne s'installe pas — c'est normal, il y a Snaper pour ça
(thème 04) et le support sur place.

---

## À propos de cet atelier

Tout ce que vous lisez est assemblé à partir d'un seul prompt — celui qu'on
peut ouvrir sur la page [« Le prompt de ce thème »](lessons/prompt.html). Il fait
aussi partie des ressources de l'atelier : si vous voulez reproduire ce site chez
vous, commencez par lui.
