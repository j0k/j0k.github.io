# 08. Un dossier, un projet

**5 minutes · la règle qui fait gagner des semaines**

---

## La règle

```
~/edu/my-site/        ← site vitrine
~/edu/landing/        ← landing du projet
~/edu/telegram-bot/   ← bot
```

Chaque projet — son propre dossier. Toujours. Sans exception.

---

## Pourquoi ce n'est pas une formalité

L'agent lit les fichiers du dossier courant. Si deux projets y sont posés, il
voit les deux et commence à **mélanger le contexte** :

- les modifications d'un projet atterrissent dans l'autre ;
- le `AGENTS.md` d'un projet s'applique à l'autre ;
- `git` à la racine ne sait pas quoi commiter ;
- « pourquoi ça a cassé » devient une question insoluble.

Ce n'est pas un problème hypothétique. C'est la cause la plus fréquente du fait
que « l'agent devient bête ».

{{fig:folders-graph}}

---

## À quoi ressemble la catastrophe

```
~/Documents/
├── index.html          ← le site de qui ?
├── index-2.html
├── final.html
├── AGENTS.md           ← pour quel projet ?
├── bot.py
└── ancien-site/
```

Dans un tel dossier, on ne peut ni revenir en arrière, ni comprendre ce qui se
passe. L'agent se trompera avec assurance, et vous accuserez le modèle.

---

## Comment faire correctement

```bash
mkdir -p ~/edu/my-site
cd ~/edu/my-site
git init
```

Un dossier. Un `AGENTS.md`. Un dépôt git. Une tâche.

---

## Comment déménager si c'est déjà mélangé

1. Créez un nouveau dossier propre pour le projet concerné.
2. Ne déplacez que les fichiers de ce projet.
3. `git init` dans le nouveau dossier.
4. Dans l'ancien dossier, déposez un fichier `ПЕРЕЕХАЛО.md` avec un lien vers le
   nouvel emplacement — pour ne pas le chercher dans un mois.
5. Ne supprimez pas l'ancien dossier pendant deux semaines.

---

## Checklist

- [ ] Chacun de mes projets a son propre dossier
- [ ] Dans un dossier de projet, il y a un `AGENTS.md` et un dépôt git
- [ ] Je comprends pourquoi mélanger les projets casse l'agent
