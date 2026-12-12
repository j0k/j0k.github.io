# 01. Base : modèles, contexte, mémoire

**20 minutes · théorie avec exemples**

---

## 1. Ce qu'est réellement un modèle de langage

Un modèle est une fonction qui, à partir d'un texte, prédit le token suivant :

```
next_token(contexte) → distribution de probabilités
```

Tout le reste en découle. Il ne « pense » pas, ne « se souvient pas de vous »,
ne « connaît pas votre activité ». Il prolonge le texte comme le faisaient des
textes similaires dans les données d'apprentissage.

Ce n'est pas une dévalorisation. C'est une explication de **pourquoi il se
trompe avec tant d'assurance** : une suite plausible et un fait exact sont deux
choses différentes.

---

## 2. Le contexte est une mémoire de travail, pas un entrepôt

Chaque requête est reconstituée à partir de :

```
politique système → instructions du projet → fichiers ouverts → historique → votre question
```

Tout cela est un budget. Plus il y a de déchets dans le contexte, moins il reste
de place pour l'essentiel.

**Modèle mental :** l'agent n'a pas de « mémoire du projet », il a une table sur
laquelle vous posez les documents à chaque fois. Ce que vous n'avez pas posé
n'existe pas.

---

## 3. Ce que le modèle retient entre les sessions

Réponse courte : **rien, si vous ne l'avez pas mis dans des fichiers.**

| Quoi | Où ça vit | Survit au redémarrage ? |
| --- | --- | --- |
| Historique de la session en cours | dans la session | tant que la session est ouverte |
| Vos règles | `AGENTS.md` dans le projet | oui |
| Le code et la structure du projet | fichiers sur le disque | oui |
| « Je te l'avais dit hier » | nulle part | non |

D'où la conclusion pratique principale : **la mémoire du projet, ce sont les
fichiers, pas la conversation.** Tout ce qui doit survivre au redémarrage
s'écrit dans `AGENTS.md` et dans le code.

---

## 4. Ce qu'est un agent et en quoi il diffère d'un chat

Un chat répond par du texte. Un agent **agit** : il lit les fichiers, les
modifie, lance des commandes, demande des autorisations.

| Chat ordinaire | Agent |
| --- | --- |
| produit du texte que vous copiez | crée lui-même les fichiers |
| ne voit pas votre projet | lit votre projet |
| se trompe dans le texte | se trompe dans les fichiers |
| rien pour vérifier | on peut lancer et regarder |

C'est précisément pourquoi le vibecoding fonctionne : le résultat peut être
**lancé** et vu, pas seulement lu.

---

## 5. Ordre d'influence sur le résultat

```
contexte et formulation  >  présence d'une vérification  >  itérativité  >  modèle  >  mots du prompt
```

Traduction : un bon `AGENTS.md` et une vérification qui fonctionne apportent plus
qu'un changement de modèle. Et les « mots magiques » du genre « réfléchis étape
par étape » — le moins.

---

## Checklist de compréhension

- [ ] Je peux expliquer avec mes mots pourquoi le modèle se trompe avec assurance
- [ ] Je comprends que le contexte est un budget, pas une mémoire infinie
- [ ] Je sais où vit la « mémoire du projet » et pourquoi ce sont des fichiers
- [ ] Je distingue un chat d'un agent par trois signes
