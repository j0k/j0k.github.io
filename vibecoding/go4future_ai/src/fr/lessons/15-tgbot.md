# 15. Bonus : un bot Telegram

**Tâche à part · supports et prompts**

---

> Cette séance ne fait pas partie des deux heures d'atelier. Ici se trouve une
> entrée en matière : ce qu'il faut pour faire un bot, et des prompts pour
> démarrer. Nous ne le ferons pas entièrement pendant la séance.

---

## Ce que fait le bot

Trois fonctions qui donnent l'impression que « ça marche » :

1. **Il parle comme vous** — il répond aux questions sur vous, votre expertise,
   vos prestations.
2. **Il prend les rendez-vous** — il montre les créneaux libres et enregistre le
   choix.
3. **Il transmet au propriétaire** — si la question sort de son domaine, il vous
   envoie une notification.

---

## Ce qu'il faut

| Quoi | Pourquoi |
| --- | --- |
| Un compte Telegram | pour le bot |
| `@BotFather` | créer le bot et obtenir un token |
| Une clé de modèle | la même que pour OpenCode |
| Un dossier de projet | `~/projects/my-bot` |

---

## Prompt : la structure du bot

```
Crée un projet de bot Telegram en Python dans le dossier ~/projects/my-bot.
Bibliothèque : python-telegram-bot. Lire le token depuis le fichier .env.
Fonctions :
1) répond aux questions en utilisant mon profil de profile.md ;
2) propose trois créneaux libres pour un rendez-vous et enregistre le choix dans bookings.json ;
3) s'il ne peut pas répondre — transmet la question au propriétaire dans le chat et
   dit à l'utilisateur qu'il l'a transmise.
Structure : bot.py, profile.md, .env.example, README.md avec les étapes de lancement.
N'ajoute pas de base de données ni de webhooks — uniquement du polling.
```

---

## Prompt : le profil, « comme moi »

```
Remplis profile.md à partir de ce texte sur moi : <insérez le texte>.
Sections : qui je suis, en quoi j'aide, à qui, questions fréquentes et réponses, ce que je ne fais pas.
Écris à la première personne, en phrases courtes. Uniquement des faits tirés du texte.
```

---

## Prompt : la prise de rendez-vous

```
Ajoute au bot la prise de rendez-vous. Stocke les créneaux dans slots.json
(date, heure, occupé/libre). N'affiche que les créneaux libres.
Après le choix — enregistre dans bookings.json et confirme à l'utilisateur.
S'il n'y a pas de créneaux libres — propose d'écrire au propriétaire.
```

---

## Ce qu'il est important de comprendre

- Le bot, c'est le même cycle : étape, vérification, commit.
- Les secrets (tokens) ne sont **jamais** commités : ajoutez `.env` au
  `.gitignore`.
- Le bot tourne en local ; pour un fonctionnement permanent, il faut un
  serveur — c'est l'étape suivante.

---

## Checklist

- [ ] Je comprends les trois fonctions du bot
- [ ] Je sais où prendre le token (`@BotFather`)
- [ ] Je comprends pourquoi `.env` n'arrive pas dans git
