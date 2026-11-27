# Module 02 — Ingénierie du contexte

**Durée :** 4,5 heures · **Format :** 80 min de théorie + 190 min de pratique

---

# Théorie

## 1. Le contexte est une mémoire de travail, pas un entrepôt

Chaque requête au modèle est assemblée à nouveau à partir de :

```
politique système → instructions du projet → fichiers ouverts → historique → votre question
```

Tout cela est un **budget**. Plus il y a de déchets, moins il reste de place pour l'essentiel.

Modèle mental : l'agent n'a pas de « mémoire du projet », il a un **bureau** sur lequel vous étalez
des papiers à chaque fois. Ce que vous n'y avez pas posé n'y est pas.

## 2. Trois niveaux d'instructions

| Niveau | Fichier | Portée |
| --- | --- | --- |
| Global | `~/.config/opencode/opencode.jsonc` | vos habitudes, vos modèles, vos permissions |
| Projet | `<projet>/AGENTS.md` | stack, commandes, conventions |
| Session | votre requête | la tâche précise |

`AGENTS.md` est le fichier le plus sous-estimé du vibe coding. Il est lu automatiquement
à chaque session, donc 20 lignes y font gagner des heures d'explication.

## 3. Que mettre dans AGENTS.md

Un bon `AGENTS.md` répond aux questions que l'agent chercherait sinon à deviner :

```markdown
# Projet : <nom>
## Stack
Python 3.12, FastAPI, pytest, Ruff
## Commandes
- tests : `pytest -q`
- linter : `ruff check .`
- lancer : `uvicorn app.main:app --reload`
## Conventions
- le typage est obligatoire, `mypy` en mode strict
- aucune nouvelle dépendance sans discussion
- les erreurs passent par `AppError`, pas par `raise ValueError`
## Interdits
- toucher `migrations/` à la main
- modifier `.env`
- faire un commit sur `main`
```

Règles : court, à l'impératif, uniquement ce qui ne peut pas être deviné.

## 4. Hygiène de session

| Signal | Action |
| --- | --- |
| L'agent a oublié une exigence du début | reformulez-la dans la question, ne fouillez pas l'historique |
| 3 tentatives ratées d'affilée | nouvelle session + une description précise |
| Deux tâches se sont mélangées | séparez-les en deux sessions |
| Le contexte est presque plein | compaction ou nouvelle session |

La **compaction** (compression de l'historique) aide, mais elle ne compresse pas tout de manière égale — des détails importants
peuvent se perdre. L'option plus fiable : déplacer le résultat dans un fichier (un plan, `TODO.md`) et repartir de zéro.

## 5. Fork de session : garder l'historique, prendre un autre chemin

Parfois le contexte est encore bon, mais le chemin ne l'est pas. Vous êtes arrivé à l'étape 5,
vous avez compris que l'architecture ne convient pas, et raconter à nouveau tout ce que vous
avez élucidé en une heure coûte cher et ne sert à rien. C'est exactement le cas d'un **fork**.

Un **fork** est une copie de la session à partir d'un message choisi : tout l'historique
jusque-là est conservé, tout ce qui vient après est abandonné. Ensuite, la copie vit sa vie et
l'original la sienne.

Dans OpenCode, un fork est lié à un message précis, pas à la session entière :

- dans le TUI, choisissez un message et lancez **Fork** pour celui-ci ;
- aucune touche ne lui est assignée par défaut — liez `session.fork` dans `cli.json` si vous en voulez une ;
- pour vous, cela se passe comme une session ordinaire : même contexte, même projet.

**`/undo`** et **`/redo`** vivent juste à côté (dans le TUI : `<leader>u` et `<leader>r`).
Ce n'est pas un fork :

| Ce que vous faites | Outil | Ce qui arrive à l'historique |
| --- | --- | --- |
| Annuler une étape et réécrire le prompt | `/undo` | l'étape quitte la conversation, les fichiers reviennent depuis un snapshot |
| Vous changez d'avis sur l'annulation | `/redo` | l'annulation est levée, tout revient |
| **Il faut le même historique mais une autre piste de travail** | **Fork** | **une copie jusqu'au message ; l'original reste intact** |

`/undo` réécrit une ligne, le fork en crée deux. La différence : `/undo` signifie « effacer et
réessayer », un fork signifie « garder et essayer autrement ». Si la variante que vous annulez
peut servir de comparaison, `/undo` la détruit et le fork non.

**Quand forker :**

- vous avez choisi une architecture, trois étapes plus loin vous en voyez une meilleure, et
  vous voulez comparer ;
- il faut deux implémentations différentes pour mesurer le prix et la qualité ;
- l'agent est parti du mauvais côté, mais jusqu'au point de divergence le contexte a été
  difficile à rassembler — le raconter à nouveau coûte plus cher que forker.

**Quand ne pas forker :**

- le contexte est déjà pollué (l'agent s'embrouille et traîne des déchets) — un fork hérite de
  la même saleté ; repartez d'une session propre, comme dans le tableau ci-dessus ;
- la tâche elle-même a changé — c'est une nouvelle session, pas une branche de l'ancienne.

**Un fork ne copie pas les effets de bord.** Les commandes shell, les migrations de base, les
services déployés et les commits déjà faits restent dans le projet — les deux branches en
voient les conséquences. Restaurer des fichiers n'est pas revenir en arrière sur le monde.

## 6. Des liens plutôt que des paraphrases

| Mauvais | Bon |
| --- | --- |
| « On a un module d'auth, c'est comme ça… » | `src/auth/session.py, the refresh_token function` |
| « Je colle le code ici » (500 lignes) | « regarde le fichier, change seulement `parse_date` » |
| « Comment c'est dans notre projet ? » | « comme dans `services/billing.py` » |

Le modèle sait lire les fichiers avec un outil. Donnez-lui un chemin — vous économisez des tokens et obtenez
la version actuelle au lieu de votre paraphrase.

## 7. Une structure de requête qui fonctionne

```
1. Contexte : où on en est, ce qui a déjà été fait (2–3 lignes)
2. Tâche : une phrase
3. Contraintes : ce qui est interdit, ce qui est obligatoire
4. Définition de fini : comment on vérifiera
5. Format de réponse : plan / diff / fichier X uniquement
```

Le point 5 est sous-estimé : « d'abord un plan, pas de code » fait gagner le plus de temps.

## 8. Compaction et mémoire

OpenCode a un réglage `compaction` — la compression automatique de l'historique.
Utile, mais pas gratuit : la compression est un appel de modèle supplémentaire.

Règle pratique : **ne gardez que la tâche en cours dans le contexte**, et rangez la connaissance
de long terme dans des fichiers du dépôt (`AGENTS.md`, `docs/`, `TODO.md`).

---

## Checklist de compréhension

1. Pourquoi « le modèle se souviendra de notre conversation » est-il une idée fausse dangereuse ?
2. Qu'est-ce qui est plus efficace : raconter le module avec des mots ou donner un chemin vers le fichier ? Pourquoi ?
3. Citez trois signes qu'il est temps de fermer la session.
4. Pourquoi « d'abord un plan » économise-t-il du contexte ?
5. En quoi un fork diffère-t-il de `/undo`, et quand le fork est-il le meilleur choix ?

---

# Pratique

Voir [practice.md](practice.md).
