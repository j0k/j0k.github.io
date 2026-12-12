# 16. Bonus : une app de rencontre

**Tâche à part · supports et prompts**

---

> Comme la séance 15, ce n'est pas une partie de l'atelier de deux heures.
> C'est une entrée en matière : ce qu'il faut pour une application de rencontre et par où commencer.

---

## Pourquoi c'est un bon exemple pédagogique

Une application de rencontre semble complexe, mais elle se décompose en parties
compréhensibles :

| Partie | Ce qu'elle fait |
| --- | --- |
| Profils | profil, photos, centres d'intérêt |
| Recherche | filtres par centres d'intérêt et par ville |
| Matchs | attirance mutuelle |
| Messagerie | messages entre matchs |

Chaque partie est une petite étape séparée. C'est exactement ainsi que
fonctionne le vibecoding : le grand se découpe en morceaux vérifiables.

---

## Prompt : la structure des profils

```
Crée un projet dans le dossier ~/projects/dating.
Stack : Python + Flask, SQLite, templates Jinja, styles dans un seul fichier.
Pages : liste des profils, fiche d'un profil, formulaire de création de profil.
Champs du profil : nom, âge, ville, centres d'intérêt (liste), à propos de moi.
Style : minimaliste, mobile.
Sans inscription ni authentification à la première étape.
```

---

## Prompt : les matchs

```
Ajoute un bouton « J'aime » sur la fiche de profil.
Stocke les sympathies dans une table likes (qui, qui).
Si la sympathie est réciproque — affiche un badge « Match » dans la liste des profils.
N'ajoute pas la messagerie à cette étape.
```

---

## Prompt : la messagerie

```
Ajoute une messagerie simple pour les matchs : liste des messages et champ de saisie.
Stocke les messages dans une table messages (from, to, text, created_at).
Sans temps réel — actualisation par bouton.
```

---

## Ce que cela enseigne

1. **La décomposition.** Une grande idée se découpe en étapes de 15 minutes.
2. **La vérification à chaque étape.** Les profils fonctionnent — on passe aux
   matchs.
3. **Les limites.** « Sans authentification à la première étape » est aussi une
   règle, et elle épargne une semaine de travail inutile.

La même approche que pour le site vitrine, mais avec plus de parties.

---

## Checklist

- [ ] Je comprends de quelles quatre parties se compose l'application
- [ ] Je sais découper une grande idée en étapes vérifiables
- [ ] Je comprends pourquoi renoncer à l'authentification à la première étape
