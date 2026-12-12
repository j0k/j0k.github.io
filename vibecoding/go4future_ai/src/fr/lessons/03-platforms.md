# 03. Installation sur toute plateforme

**10 minutes · un aide-mémoire, pas une conférence**

---

## D'abord, ouvrir un terminal

Le terminal, c'est la fenêtre où l'on tape des commandes. OpenCode y vit aussi,
donc la première chose à régler, c'est où se trouve cette fenêtre sur votre
machine.

**macOS**

`⌘ + Space`, tapez `Terminal`, Entrée. Ou Finder → Applications → Utilitaires →
Terminal. Celui d'origine suffit ; iTerm2 seulement si vous l'utilisez déjà.

**Windows**

C'est ici que deux fenêtres semblables se confondent — et c'est la première
raison pour laquelle l'installation « ne marche pas »  :

| Fenêtre | À quoi ça ressemble | Pour quoi faire |
| --- | --- | --- |
| **PowerShell** | fond bleu, invite `PS C:\>` | c'est notre fenêtre aujourd'hui |
| **cmd** | fenêtre noire, `C:\>` | ne convient pas  : les commandes de l'atelier n'y marchent pas |

Comment l'ouvrir  :

1. Clic droit sur le bouton Démarrer → **Windows PowerShell**.
2. Ou `Win + X` → **Windows PowerShell** ou **Terminal** (Windows 11).
3. Dans Windows Terminal, ouvrez l'onglet **PowerShell**, pas Ubuntu.

Pour vérifier que la fenêtre est la bonne  : l'invite commence par `PS`, par
exemple `PS C:\Users\Vous>`. Si vous voyez juste `C:\>`, c'est `cmd` —
fermez-le et ouvrez PowerShell.

> **À propos de WSL.** La documentation d'OpenCode donne WSL — Ubuntu dans
> Windows — comme première voie sous Windows. C'est la bonne voie si vous
> comptez travailler sous Windows sérieusement et durablement. À l'atelier, nous
> ne l'utilisons **pas**  : c'est une couche d'installation de plus, son propre
> système de fichiers et une demi-heure d'explication, alors que nous avons deux
> heures. Nous installons le binaire Windows ordinaire, qui fonctionne sans WSL.
> Vous reviendrez à WSL à la maison quand vous voudrez — le bas de cette page
> explique comment.

**Linux**

`Ctrl + Alt + T` dans la plupart des distributions, ou « Terminal » dans le menu.

**Comment coller les commandes**

`Ctrl + V` ne marche pas dans un terminal — il tape `^V`. Collez ainsi  :

| Système | Coller |
| --- | --- |
| macOS | `⌘ + V` |
| PowerShell, Ubuntu | clic droit à la souris ou `Ctrl + Shift + V` |

Pour vérifier que la fenêtre est la bonne, tapez `echo $SHELL` — la réponse
ressemble à `/bin/zsh` ou `/bin/bash`. Dans PowerShell la même commande
n'affiche rien  : si vous vouliez travailler dans Ubuntu, ce n'est pas la bonne
fenêtre.

---

## macOS

**Apple Silicon (M1–M4) :**

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

**Intel :**

Installez le binaire standalone adapté à votre architecture :

```bash
# Intel x64
curl -LO https://opencode.ai/update/api/latest/cli/opencode/opencode-darwin-x64.zip
unzip opencode-darwin-x64.zip
sudo mv opencode /usr/local/bin/
```

**Prérequis :** macOS 12+, Mac Intel — processeur Sandy Bridge ou plus récent
(AVX).

---

## Windows

Les gestionnaires de paquets Windows ne sont pas pris en charge pour OpenCode,
nous installons donc le binaire à la main. Cinq minutes, sans WSL.

1. Téléchargez l'archive adaptée à votre architecture — le plus souvent x64  :
   [opencode-windows-x64.zip](https://opencode.ai/update/api/latest/cli/opencode/opencode-windows-x64.zip).
   Pour un portable ARM — `opencode-windows-arm64.zip`, pour un CPU ancien sans
   AVX2 — `opencode-windows-x64-baseline.zip`.
2. Décompressez dans `C:\tools\opencode` (créez le dossier vous-même).
3. Ajoutez ce dossier au `PATH`  : « Paramètres » → recherchez « Variables
   d'environnement » → « Modifier les variables d'environnement de votre
   compte » → `Path` → « Modifier » → « Nouveau » → `C:\tools\opencode` → OK
   dans toutes les fenêtres.
4. **Fermez PowerShell et rouvrez-le** — sinon le `PATH` n'est pas pris en compte.
5. Vérifiez  :

```powershell
opencode --version
```

Si la commande est introuvable, c'est presque toujours l'un des deux  : la
fenêtre n'a pas été rouverte, ou il y a une faute de frappe dans le `PATH`.
Dites-le à l'intervenant, on règle ça sur place.

### Si vous voulez vraiment WSL

Pas pour l'atelier — pour plus tard, quand vous travaillerez sous Windows en
permanence. WSL, c'est Ubuntu dans Windows  : la même commande d'installation
Linux, `bash`, `grep`, des chemins normaux. Le revers  : ses propres règles,
gardez les fichiers dans Ubuntu (`~/projects`), pas sur le disque `C:`, sinon
tout devient nettement plus lent.

```powershell
wsl --install
```

À lancer **en administrateur**, puis redémarrer. Ubuntu apparaît dans le menu
Démarrer ; le premier lancement demande un identifiant et un mot de passe (le
mot de passe ne s'affiche pas pendant la saisie — c'est normal). Ensuite,
l'installation comme sous Linux  :

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

---

## Linux

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

Pour les systèmes sous musl (Alpine) :

```bash
curl -LO https://opencode.ai/update/api/latest/cli/opencode/opencode-linux-x64-musl.tar.gz
tar -xzf opencode-linux-x64-musl.tar.gz
sudo mv opencode /usr/local/bin/
```

---

## Prérequis matériels

| Paramètre | Minimum |
| --- | --- |
| CPU (x64) | Intel Nehalem ou AMD Bulldozer et plus récent |
| En plus sur Mac Intel | AVX (Sandy Bridge et plus récent) |
| RAM | 8 Go confortable, 4 Go suffisent |
| Disque | ~200 Mo |

Sur les vieux processeurs (Core 2, Athlon II, Phenom II), OpenCode ne démarrera
pas — c'est une limite de compilation, pas de configuration.

---

## Vérification après installation

```bash
opencode --version
opencode debug paths
```

La seconde commande indique où se trouvent la config, la base et les logs — utile
si vous avez besoin d'aide.

---

## Checklist

- [ ] J'ai ouvert un terminal et je sais coller des commandes
- [ ] Sous Windows, je distingue PowerShell de cmd (et nous ne touchons pas à WSL aujourd'hui)
- [ ] Je connais ma plateforme et mon architecture
- [ ] OpenCode est installé et répond à `--version`
- [ ] Je comprends où chercher le problème s'il ne démarre pas
