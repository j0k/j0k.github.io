# 12. Ctrl+P, session-id, reprise

**10 minutes · comment revenir au travail**

---

## `Ctrl+P` — tout au même endroit

`Ctrl+P` ouvre la liste des commandes et des sessions. De là, on peut :

- passer à une autre session ;
- retrouver une commande oubliée ;
- consulter les réglages.

C'est votre « carte » d'OpenCode quand quelque chose s'est perdu.

{{shot:sessions}}

---

## Qu'est-ce qu'une session

Une session est un contexte de travail. Nouvelle tâche — nouvelle session.

Bonne habitude : **une tâche — une session.** Mélanger « je fais le site » et
« je répare le bot » dans une même session mène tout droit à la confusion.

---

## session-id : comment retrouver sa session

Chaque session a un identifiant. Il sert à :

- y revenir plus tard ;
- demander de l'aide en nommant une session précise ;
- transmettre le travail à quelqu'un d'autre.

On le trouve via `Ctrl+P` (liste des sessions) ou avec la commande :

```bash
opencode debug paths
```

et le chemin vers la base des sessions indiquera où elles sont stockées.

---

## Comment poursuivre une session précédente

1. `Ctrl+P`.
2. Choisissez une session dans la liste.
3. Continuez là où vous vous êtes arrêté : le contexte a été conservé.

Si la session est devenue trop longue et que l'agent « part à la dérive » — ne
continuez pas héroïquement, mais **ouvrez-en une nouvelle** et reportez
l'essentiel dans `AGENTS.md`.

---

## Quand ouvrir une nouvelle session

Les signes qu'il est temps :

- l'agent répète la même erreur ;
- vous ne vous souvenez plus de quoi on parlait dix messages plus tôt ;
- la tâche a changé (« maintenant, parlons du bot »).

Règle : **nouvel objectif — nouvelle session.**

---

## Checklist

- [ ] Je sais ouvrir `Ctrl+P` et trouver une session
- [ ] Je sais où prendre le session-id
- [ ] Je comprends quand poursuivre une session et quand en ouvrir une nouvelle
