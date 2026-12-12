# 14. Du site d'entraînement au vôtre

**10 minutes · que faire ensuite**

---

## Deux sites différents

| D'entraînement | Le vôtre |
| --- | --- |
| sert à maîtriser le processus | sert à travailler |
| peut être jeté | ne peut pas être jeté |
| texte de remplissage | votre texte réel et votre expérience |
| se fait pendant le thème | se fait après |

Le site d'aujourd'hui est un brouillon du processus, pas votre vitrine. La
vitrine, vous la construirez vous-même, en sachant déjà comment cela marche.

---

## Comment transférer la compétence

1. Créez un **nouveau** dossier : `~/projects/my-name`.
2. `git init` dedans.
3. Copiez `AGENTS.md` du projet d'entraînement et réécrivez-le pour vous.
4. Donnez à l'agent une première tâche — la description de vous, pas « un beau
   site ».
5. Ensuite — le cycle : étape, vérification, commit.

Ne copiez pas le `index.html` d'entraînement et ne le modifiez pas. Partez d'un
fichier vierge : ainsi vous n'hériterez pas des décisions d'autrui.

La base du site d'entraînement se trouve dans l'archive
[`training-site.zip`](../downloads/training-site.zip) : `index.html` avec les
blocs et `AGENTS.md` avec les règles. Ne prenez que `AGENTS.md` — et réécrivez-le
pour vous.

---

## Le site du projet — à part

Si vous avez un produit, il doit avoir **son** site et **son** dossier :

```
~/projects/my-name/        ← site personnel
~/projects/my-product/     ← site du produit
```

Pourquoi à part : autre contexte, autre audience, autre `AGENTS.md`. Les
mélanger, c'est la même erreur qu'avec les dossiers (thème 08).

---

## Que mettre dans l'AGENTS.md du site personnel

```markdown
# Projet : site personnel de <Nom>

## Ce que c'est
Une page sur moi et mes services.

## Public
<qui sont ces personnes et ce qui compte pour elles>

## Règles
- Vouvoiement, sans jargon administratif.
- Uniquement des faits et des chiffres que j'ai confirmés.
- Aucun témoignage ni étude de cas inventé.
- Version mobile obligatoire.

## Ton
<trois mots sur votre façon de parler : calme, direct, avec humour>
```

Le bloc « ton » est plus important qu'il n'y paraît : c'est lui qui rend le site
semblable à vous, et non à tous les autres.

---

## Où aller ensuite

- Votre domaine et la publication du site.
- Un second projet : le site du produit ou un bot.
- Les thèmes bonus 15 et 16 — si vous en voulez davantage.

Les ressources restent avec vous. Rien ne disparaît après l'atelier.

---

## Prochain atelier — janvier 2027

Aujourd'hui, votre site vit sur votre ordinateur portable. En janvier, nous le
mettons en ligne et nous construisons une équipe autour de lui.

{{fig:roadmap}}

**Ce que nous faisons à l'atelier #02 :**

1. **Publier le site.** GitHub Pages (`github.io`) — gratuit et en une étape,
   ou votre propre hébergement et votre dossier sur le serveur.
2. **Brancher un nom de domaine.** Acheter un domaine, renseigner les
   enregistrements `A` et `CNAME`, attendre la propagation du DNS et vérifier
   le HTTPS.
3. **Constituer une équipe IA avec des rôles.** Pas un seul agent pour tout,
   mais plusieurs : un chercheur, un rédacteur, un développeur, un vérificateur.
   Chacun a ses instructions, ses limites et son domaine de responsabilité.

C'est déjà un système multi-agents : les mêmes principes qu'aujourd'hui, avec
plusieurs exécutants qui se passent le travail.

La date exacte et l'inscription sont dans le [groupe du club](https://t.me/go4future_club).

---

## Checklist

- [ ] J'ai créé un dossier pour mon site personnel
- [ ] J'ai écrit mon `AGENTS.md` avec l'audience et le ton
- [ ] Je comprends pourquoi le site personnel et le site du projet sont deux
      dossiers différents
