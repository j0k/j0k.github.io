# 02. Installer OpenCode et Snaper

**20 minutes · tous devant les ordinateurs**

---

## Ce qu'on installe

| Outil | À quoi ça sert |
| --- | --- |
| **OpenCode** | un agent dans le terminal : lit les fichiers, les modifie, lance des commandes |
| **Snaper** | la voie de secours si OpenCode ne s'installe pas — et un moyen de l'installer pour vous (snaper.ru) |

Si vous travaillez déjà dans Claude Code, Cursor, Gemini CLI, Codex, Qoder ou
GigaCode — **c'est normal**. Les principes sont les mêmes, la syntaxe diffère.
Restez dans votre outil et transposez les exemples du cours par le sens.

{{fig:install-flow}}

---

## Étape 1. Vérifier ce qui est déjà installé

```bash
opencode --version
git --version
node --version
```

Si `opencode` est introuvable — on l'installe. `git` est indispensable, `node` —
pour l'une des méthodes d'installation.

{{shot:versions}}

---

## Étape 2. Installer OpenCode

Choisissez **une** méthode adaptée à votre système. La ligne de commande est une
voie parfaitement normale  : une commande et c'est fini.

**macOS / Linux (curl) :**

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

**macOS (Homebrew) :**

```bash
brew install anomalyco/tap/opencode-v2
```

**Via npm / bun / pnpm / yarn (tout système où Node est présent) :**

```bash
npm install -g @opencode/cli
```

**Windows  :** les gestionnaires de paquets ne sont pas pris en charge —
utilisez le binaire standalone, voir le thème 03. Dans PowerShell les commandes
`curl` / `npm` fonctionnent aussi, si l'outil lui-même est installé.

> **Pas envie de commandes — laissez un agent le faire.** Snaper en accès
> complet exécutera l'installation pour vous, et vous verrez chaque étape.
> Le prompt prêt se trouve au thème 04.

---

## Étape 3. Connecter un modèle

Un modèle, ce n'est pas « plus c'est cher, mieux c'est ». À l'atelier nous
prenons **DeepSeek V4.1 Flash : rapide, bon marché (environ 22 ₽ le million de
tokens d'entrée), contexte de 1M, sait appeler des outils. Pour un site vitrine,
c'est largement suffisant.

Clé et solde — par l'une des deux voies. Les deux fonctionnent, choisissez la
vôtre.

### Voie A. Par Snaper (le plus simple)

Snaper a déjà des modèles et un solde — aucune clé séparée n'est nécessaire.

1. « Réglages » → « Réseaux de neurones » → choisissez **DeepSeek V4.1 Flash**
   (dans la liste, cela peut être `deepseek/deepseek-v4.1-flash`).
2. Travaillez dans le chat Snaper : dossier du projet, tâche en mots, résultat
   dans le navigateur. Tout ce qui suit se fait avec les mêmes mots.
3. Un inconvénient : OpenCode est un programme séparé, la clé Snaper ne lui
   convient pas. Si vous voulez OpenCode précisément — voie B.

### Voie B. Votre propre clé RouterAI

[routerai.ru](https://routerai.ru) est une passerelle russe vers les modèles :
une clé pour tous, paiement en roubles par carte, SBP ou facture, sans VPN et
sans cartes étrangères.

1. Inscrivez-vous : [routerai.ru/users/sign_up](https://routerai.ru/users/sign_up).
2. Rechargez le solde : [routerai.ru/settings/billing](https://routerai.ru/settings/billing).
   200–300 ₽ suffisent pour l'atelier et les premières expériences à la maison.
3. Créez une clé : [routerai.ru/settings/keys](https://routerai.ru/settings/keys) →
   « Créer ». Copiez `sk-...` — elle ne s'affiche qu'une fois.
4. Connectez-la à OpenCode. Lancez dans n'importe quel dossier :

```bash
opencode
```

et à l'intérieur saisissez :

```
/connect
```

Dans la liste, tapez `routerai`, choisissez RouterAI, collez la clé et appuyez
sur Submit. La clé est conservée dans OpenCode, inutile de l'écrire dans la
config.

5. Choisissez le modèle : `/models` → **DeepSeek V4.1 Flash**.

{{shot:models}}

   Ou fixez-le par défaut dans `~/.config/opencode/opencode.json` :

```json
{
  "$schema": "https://opencode.ai/config.json",
  "model": "routerai/deepseek/deepseek-v4.1-flash"
}
```

> **Si vous n'êtes pas en Russie.** La même clé et le même OpenCode
> fonctionnent avec [openrouter.ai](https://openrouter.ai) — mêmes
> identifiants de modèles (`deepseek/deepseek-v4.1-flash`), paiement par
> carte étrangère.

> **Encore plus vite : l'installateur RouterAI.** Une commande installe OpenCode
> et le connecte aussitôt à RouterAI :
>
> ```bash
> curl -fsSL https://routerai.ru/agent-install/install.sh | sh
> ```
>
> Ensuite un menu, choisissez `opencode`, collez la clé. L'installateur écrit
> lui-même le fournisseur et choisit le modèle. Utile si OpenCode n'est pas
> encore installé.

### Si la clé existe mais le modèle ne répond pas

`401 Unauthorized` — OpenCode n'a pas trouvé la clé. Vérifiez d'où il la prend :

```bash
opencode auth list
```

`RouterAI ... stored` — la clé a été enregistrée via `/connect`.
`RouterAI ... ROUTERAI_API_KEY environment` — elle vient d'une variable
d'environnement. Après modification de la variable, relancez OpenCode.

---

## Étape 4. Premier lancement

```bash
mkdir -p ~/edu/sandbox && cd ~/edu/sandbox
opencode
```

Posez une question simple :

```
Quel est le projet dans ce dossier ? Quels fichiers y a-t-il, et que font-ils ?
```

**Critère d'acceptation :** l'agent a énuméré des fichiers réellement présents
et n'a rien inventé.

{{shot:welcome}}

---

## Si quelque chose s'est mal passé

| Symptôme | Que faire |
| --- | --- |
| `command not found: opencode` | redémarrer le terminal, vérifier le `PATH` |
| l'installation échoue sur le CPU | il faut un processeur plus récent que 2010, voir thème 03 |
| impossible de connecter le modèle | `opencode auth list`, régénérer la clé sur routerai.ru |
| `401 Unauthorized` | clé introuvable : `/connect` ou la variable `ROUTERAI_API_KEY` |
| rien ne fonctionne | Snaper en accès complet — il installera pour vous, thème 04 |

---

## Checklist

- [ ] `opencode --version` affiche une version
- [ ] Le modèle est connecté : DeepSeek V4.1 Flash (Snaper ou RouterAI)
- [ ] `/models` affiche le modèle choisi
- [ ] L'agent a répondu sur les fichiers de `~/edu/sandbox` sans rien inventer
