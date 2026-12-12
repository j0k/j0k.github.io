# 11. Tableaux et prompts

**10 minutes · de la structure plutôt qu'un mur de texte**

---

## Pourquoi des tableaux

L'agent aime produire de longs textes. Les lire est inconfortable, les comparer —
impossible. Un tableau résout les deux : on voit la structure et on compare
facilement.

Les tableaux sont utiles quand il faut :

- comparer des options (modèles, prix, approches) ;
- présenter un plan étape par étape ;
- rassembler des exigences en checklist ;
- décomposer des prestations ou des tarifs.

{{shot:table}}

---

## Prompt : comparer des options

```
Compare dans un tableau trois façons de faire un site :
HTML statique, générateur en Python, constructeur prêt à l'emploi.
Colonnes : méthode, rapidité de mise en ligne, difficulté de maintenance, quand choisir.
Pas plus de 4 lignes et 4 colonnes. Sans introduction ni conclusion.
```

---

## Prompt : plan de travail

```
Fais un tableau de plan : étape, ce qu'on fait, résultat, comment on vérifie.
Cinq étapes, chacune en 15 minutes maximum. Sans explications après le tableau.
```

---

## Prompt : prestations et prix

```
Fais un tableau des prestations : intitulé, ce qui est inclus, délai, prix.
Trois prestations. Laisse le prix en remplacement « ___ ₽ », je le remplirai moi-même.
```

---

## Pourquoi cela fonctionne

Vous fixez à l'avance les **colonnes**. L'agent ne peut pas « se répandre en
considérations » — la structure limite la forme de la réponse.

Règle : **si la réponse devra être comparée — demandez tout de suite un
tableau.**

---

## Comment le tableau arrive dans le markdown

En markdown, un tableau s'écrit ainsi :

```markdown
| Approche | Rapidité | Quand choisir |
| --- | --- | --- |
| HTML | immédiat | site vitrine, landing |
| Générateur | une soirée | beaucoup de pages |
```

L'agent le générera lui-même si vous écrivez « fais un tableau ».

---

## Checklist

- [ ] Je comprends quand un tableau vaut mieux qu'un texte
- [ ] Je sais fixer les colonnes dans un prompt
- [ ] J'ai obtenu au moins un tableau de l'agent et l'ai inséré dans le projet
- [ ] J'ai vérifié le tableau dans le navigateur : tri et filtre fonctionnent
