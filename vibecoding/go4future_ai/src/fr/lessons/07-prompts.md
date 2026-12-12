# 07. Deux voies : prompt et AGENTS.md

**15 minutes · la séance clé**

---

## Deux façons de piloter l'agent

| Façon | Quand l'utiliser |
| --- | --- |
| **Prompt dans le terminal** | tâche ponctuelle, modification, question |
| **AGENTS.md** | règles permanentes du projet, exigences récurrentes |

Le prompt est une conversation. `AGENTS.md` est une instruction lue
automatiquement au début de chaque session.

---

## Façon 1 : le prompt dans le terminal

Lancez OpenCode dans le dossier du projet et écrivez simplement la tâche :

```
Ajoute dans le bloc prestations une carte « Consultation » avec une description
en deux lignes et un prix « à partir de 5000 ₽ ». Style : comme les autres cartes.
```

C'est ainsi que se font 80 % des modifications quotidiennes. Vite, sans fichiers
superflus.

---

## Façon 2 : AGENTS.md

Créez à la racine du projet un fichier `AGENTS.md` :

```markdown
# Projet : site vitrine

## Ce que c'est
Un site vitrine d'une page. Un seul fichier index.html, styles intégrés.

## Règles
- Langue de l'interface : français.
- Aucune bibliothèque, police ou CDN externe.
- Version mobile obligatoire : à partir de 320px.
- Pas de Lorem ipsum — uniquement du texte réel.

## Commandes
- Vérifier le site : ouvrir index.html dans le navigateur
- Annuler les modifications : git checkout -- .

## Ce qu'il ne faut pas faire
- Ne pas créer package.json, d'étape de build ni de frameworks.
- Ne pas renommer index.html.
```

Maintenant, l'agent connaît les règles **avant** que vous ne les répétiez. Et il
ne proposera pas React là où un seul fichier HTML suffit.

---

## Pourquoi c'est plus important que les prompts

Un prompt agit une fois. `AGENTS.md` — à chaque session, automatiquement, sans
votre intervention.

Ordre d'influence sur le résultat :

```
contexte et formulation  >  vérification  >  itérations  >  modèle  >  mots du prompt
```

`AGENTS.md`, c'est justement « le contexte et la formulation ». La partie la plus
forte.

---

## Règles d'un bon AGENTS.md

- **Court.** Pas plus de 40 lignes. Un fichier long est moins bien lu par
  l'agent.
- **Vérifiable.** « Écrivez du bon code » n'est pas une règle. « Version mobile
  à partir de 320px » en est une.
- **Sans histoire.** Pas « on a essayé React puis abandonné », mais « on
  n'utilise pas de frameworks ».

---

## Checklist

- [ ] Je comprends la différence entre un prompt et `AGENTS.md`
- [ ] `AGENTS.md` a été créé dans le projet
- [ ] Il ne dépasse pas 40 lignes et toutes les règles sont vérifiables
- [ ] Après la création du fichier, l'agent a cessé de proposer des
      technologies superflues
