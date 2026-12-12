# 06. Git : commits et retours

**15 minutes · une assurance à chaque étape**

---

## Pourquoi c'est nécessaire tout de suite

L'agent modifie les fichiers vite. Parfois — pas ce que vous avez demandé. Sans
historique des changements, le seul moyen de réparer est de tout refaire.

Git donne un bouton « retour ». Configuré une fois — une assurance pour tout le
projet.

---

## Étape 1. Initialisation

```bash
cd ~/edu/my-site
git init
git add .
git commit -m "premier commit : ébauche vide"
```

À partir de ce moment, chaque modification sensée est un commit séparé.

{{shot:git}}

---

## Étape 2. Rituel à chaque étape

```
ai demandé à l'agent → j'ai regardé le résultat dans le navigateur → satisfait ?
oui → git add . && git commit -m "ce que j'ai fait"
non → git checkout -- .
```

{{fig:git-cycle}}

La dernière commande annule les modifications **non commitées**. C'est votre
outil principal quand l'agent a « amélioré » ce qu'il ne fallait pas.

{{shot:rollback}}

---

## Étape 3. Que mettre dans le message de commit

Mauvais : `update`, `fix`, `changes`.
Bon : ce qui a changé et pourquoi.

```
ajouté le bloc contacts et les liens vers telegram
```

Dans une semaine, vous vous remercierez.

---

## Commandes utiles

```bash
git status                 # ce qui a changé
git diff                   # ce qui a changé exactement
git log --oneline          # l'historique
git checkout -- .          # annuler les modifications non commitées
git reset --hard HEAD      # tout ramener au dernier commit
```

`git reset --hard` — l'artillerie lourde : il supprime aussi ce que vous n'avez
pas commité. À utiliser en connaissance de cause.

---

## Ce que nous ne faisons PAS aujourd'hui

Nous ne configurons pas GitHub, nous ne poussons pas vers le cloud, nous ne
travaillons pas avec des branches. C'est l'étape suivante, après le thème.
Aujourd'hui, un historique local suffit.

---

## Checklist

- [ ] `git init` a été exécuté dans le dossier du projet
- [ ] Il y a au moins un commit
- [ ] J'ai testé le retour : modifié un fichier, fait `git checkout -- .`, la
      modification a disparu
- [ ] Je comprends la différence entre `checkout -- .` et `reset --hard`
