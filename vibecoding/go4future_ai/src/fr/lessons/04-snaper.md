# 04. Si l'installation échoue : Snaper

**5 minutes · la voie de secours**

---

## Quand c'est nécessaire

OpenCode ne s'installe pas ou ne démarre pas, et le temps de l'atelier file. Ce
n'est pas un échec — c'est une situation prévue, et elle a deux issues.

**Snaper** — un agent IA avec une interface graphique : il travaille avec les
fichiers, lance des commandes, installe des programmes. Il s'installe en double
clic, sans terminal.

Site : [snaper.ru](https://snaper.ru)

---

## Issue 1. Laissez Snaper installer OpenCode pour vous

Le chemin le plus rapide : ne renoncez pas à OpenCode, confiez l'installation à
un agent dont l'installation fonctionne à coup sûr. Pas besoin de terminal —
Snaper exécute les commandes.

**Étape 1. Installer Snaper.** Téléchargez la version pour votre système et
lancez-la :

- **Windows :** `Snaper-...-amd64-installer.exe`. SmartScreen dira « Windows a
  protégé votre ordinateur » — c'est normal, l'installateur n'a pas de
  certificat payant : « Informations complémentaires » → « Exécuter quand même ».
  Aucun droit administrateur nécessaire.
- **macOS :** `Snaper-...-universal.dmg`, glissez-le dans Applications, puis
  **clic droit → « Ouvrir »** (un double clic simple refusera). Si le bouton
  « Ouvrir » manque : Réglages Système → Confidentialité et sécurité →
  « Ouvrir quand même ».
- **Linux :** `.AppImage` — `chmod +x Snaper-*.AppImage` puis lancez-le.

Connexion avec le code reçu par email.

**Étape 2. Donner l'accès aux commandes.** « Réglages » → « Accès » → **« Accès
complet »** : fichiers, commandes, installation de programmes. Sans cela Snaper
ne peut rien installer — il écrira seulement des instructions.

Laissez la case **« Demander confirmation »** cochée : vous verrez chaque
commande avant son exécution. C'est pratique et sûr — et cela montre aussi ce qui
se passe réellement pendant l'installation.

{{shot:snaper}}

**Étape 3. Ouvrir un dossier.** Dans la barre latérale « ouvrir un dossier » →
choisissez `~/edu` (ou créez-en un vide). L'agent travaille dans le dossier
sélectionné.

**Étape 4. Le prompt.** Copiez-le en entier, en remplaçant par votre système :

```text
Installe OpenCode CLI sur cet ordinateur.
Système : macOS (Apple Silicon) / macOS (Intel) / Windows / Linux — choisis.

Ordre du travail :
1. Montre d'abord la commande que tu vas utiliser et explique-la en une ligne.
2. Exécute-la.
3. Vérifie le résultat avec : opencode --version
4. S'il manque quelque chose (Node.js, Homebrew, PATH, droits) — dis quoi
   exactement, et installe-le aussi.
5. Si l'installation par script échoue, utilise le binaire standalone depuis
   https://opencode.ai/update/api/latest/cli/opencode/ pour mon système.

À la fin, montre la sortie de opencode --version.
```

**Étape 5. Vérifier.** Snaper affiche la sortie de la commande. Si une version
s'imprime, OpenCode est installé — revenez au thème 02 : lancement, `/connect`,
choix du modèle.

> **Pourquoi cela marche.** Installer OpenCode, ce sont les trois mêmes
> commandes que vous taperiez à la main. La seule différence, c'est qui les tape.
> Snaper en accès complet le fait pour vous, et vous voyez chaque étape dans les
> cartes.

---

## Issue 2. Travailler simplement dans Snaper

Si cela n'a pas marché non plus — ne perdez pas de temps, travaillez directement
dans Snaper. Il sait faire tout ce qu'il faut pour l'atelier : lire les fichiers
d'un dossier, les modifier, lancer un serveur local, ouvrir le résultat.

1. « Réglages » → « Accès » → **« Accès complet »** (ou « Internet et
   fichiers », si les commandes ne sont pas nécessaires).
2. « Réglages » → « Réseaux de neurones » → choisissez un modèle.
3. « Ouvrir un dossier » → le même dossier de projet que pour OpenCode.
4. Posez la tâche en mots simples — comme au thème 07.

Tout le reste coïncide : dossier, git, `AGENTS.md`, vérification dans le
navigateur. D'autres boutons — la même méthode.

---

## Ce qui reste identique

L'essentiel : **changer d'outil ne change pas la méthode.**

| Reste | Change |
| --- | --- |
| un dossier — un projet | où l'on clique sur les boutons |
| git et un commit à chaque étape | la syntaxe d'appel de l'agent |
| `AGENTS.md` comme mémoire du projet | l'apparence de l'interface |
| la vérification du résultat dans le navigateur | — |

C'est pourquoi tous les thèmes de 05 à 13 fonctionnent dans OpenCode, dans
Snaper, dans Claude Code et dans Cursor. La différence est dans les boutons, pas
dans l'approche.

---

## Si cela ne marche pas non plus

Trois options, par effort croissant :

1. **Travailler en binôme.** Asseyez-vous à côté d'un voisin qui a déjà installé
   et faites les étapes ensemble. La méthode compte plus que votre terminal
   personnel.
2. **Un agent dans le navigateur.** [web.snaper.ru](https://web.snaper.ru/) — la
   même logique sans installation, mais les fichiers vivent dans un bac à sable
   sur le serveur, pas sur votre disque. Suffisant pour pratiquer à l'atelier,
   pas pour votre propre dossier.
3. **À la maison.** Tous les supports de l'atelier sont ici, vous ferez les
   étapes après l'atelier — rien ne se perdra.

---

## Checklist

- [ ] Snaper est installé, le code reçu par email a fonctionné
- [ ] Dans « Réglages → Accès » il y a « Accès complet », la confirmation reste active
- [ ] Je connais le prompt pour demander à Snaper d'installer OpenCode
- [ ] Il est clair que Snaper n'est pas un « remplacement définitif » mais une voie de secours
