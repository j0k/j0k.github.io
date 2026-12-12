# 02. Installer OpenCode et Snaper

**20 minutes · tous devant les ordinateurs**

---

## Ce qu'on installe

| Outil | À quoi ça sert |
| --- | --- |
| **OpenCode** | un agent dans le terminal : lit les fichiers, les modifie, lance des commandes |
| **Snaper** | la voie de secours si OpenCode ne s'installe pas (snaper.ru) |

Si vous travaillez déjà dans Claude Code, Cursor, Gemini CLI, Codex, Qoder ou
GigaCode — **c'est normal**. Les principes sont les mêmes, la syntaxe diffère.
Restez dans votre outil et transposez les exemples du cours par le sens.

---

## Étape 1. Vérifier ce qui est déjà installé

```bash
opencode --version
git --version
node --version
```

Si `opencode` est introuvable — on l'installe. `git` est indispensable, `node` —
pour l'une des méthodes d'installation.

---

## Étape 2. Installer OpenCode

Choisissez **une** méthode adaptée à votre système.

**macOS / Linux (curl) :**

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

**macOS (Homebrew) :**

```bash
brew install anomalyco/tap/opencode-v2
```

**Via npm (tout système où Node est présent) :**

```bash
npm install -g @opencode/cli
```

> OpenCode pour Windows via les gestionnaires de paquets n'est pas pris en
> charge — utilisez WSL ou le binaire standalone (voir séance 03).

---

## Étape 3. Connecter un modèle

Lancez OpenCode dans n'importe quel dossier :

```bash
opencode
```

À l'intérieur, saisissez :

```
/connect
```

et choisissez un fournisseur — OpenCode Console, Anthropic, OpenAI, Google ou le
vôtre. La clé se colle une fois, ensuite elle est conservée dans la config.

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

---

## Si quelque chose s'est mal passé

| Symptôme | Que faire |
| --- | --- |
| `command not found: opencode` | redémarrer le terminal, vérifier le `PATH` |
| l'installation échoue sur le CPU | il faut un processeur plus récent que 2010, voir séance 03 |
| impossible de connecter le modèle | vérifier la clé, essayer un autre fournisseur |
| rien ne fonctionne | Snaper, séance 04 |

---

## Checklist

- [ ] `opencode --version` affiche une version
- [ ] `/connect` passe, un modèle est choisi
- [ ] L'agent a répondu sur les fichiers de `~/edu/sandbox` sans rien inventer
