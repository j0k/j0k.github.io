# 13. Ajouter des éléments et lancer

**25 minutes · la pratique principale**

---

## Le cycle de travail

```
ai demandé → j'ai regardé les fichiers → j'ai ouvert dans le navigateur → ça m'a plu ?
  oui → commit
  non → retour en arrière ou précision
```

Ce cycle se répète autant de fois que nécessaire. Aucune magie.

---

## Étape 1. Ouvrir le site en local

Le plus simple : un double clic sur `index.html`. Le navigateur ouvrira le
fichier depuis le disque.

Si vous voulez « comme un vrai serveur » :

```bash
cd ~/edu/my-site
python3 -m http.server 8000
```

puis ouvrez `http://localhost:8000`. Pour arrêter — `Ctrl+C`.

---

## Étape 2. Ajouter un bloc

Prompt :

```
Ajoute après le bloc prestations un bloc « Comment je travaille » : trois étapes
avec de courtes descriptions. Style : comme les autres blocs, sans nouvelles couleurs.
```

Ensuite :

1. Regardez `git diff` — ce qui a changé.
2. Ouvrez dans le navigateur — l'allure.
3. Ça plaît — commit. Ça ne plaît pas — `git checkout -- .`.

---

## Étape 3. Vérifier sur le téléphone

Réduisez la fenêtre du navigateur à une largeur étroite. Si le texte se casse —
c'est un bug, pas « c'est normal sur grand écran ».

Prompt pour réparer :

```
Sur une largeur de 320px, le bloc prestations casse : les cartes se chevauchent.
Fais en sorte qu'elles passent sur une seule colonne. Ne change pas la version bureau.
```

---

## Étape 4. Commit final

```bash
git add .
git commit -m "ajouté le bloc « Comment je travaille », version mobile vérifiée"
```

---

## Ce qu'on considère comme un résultat prêt

- [ ] Le site s'ouvre sans erreurs
- [ ] Tous les blocs sont visibles et lisibles
- [ ] Sur un écran étroit, rien ne se casse
- [ ] L'historique git contient des commits sensés
- [ ] Vous pouvez annuler la dernière étape en une seule commande

---

## Checklist

- [ ] J'ai lancé le site en local (double clic ou serveur)
- [ ] J'ai ajouté au moins un bloc via l'agent
- [ ] J'ai vérifié la largeur mobile
- [ ] J'ai fait un commit après vérification
