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

C'est ici que trois fenêtres différentes se confondent — et c'est la première
raison pour laquelle l'installation « ne marche pas »  :

| Fenêtre | À quoi ça ressemble | Pour quoi faire |
| --- | --- | --- |
| **Windows Terminal** | moderne, avec des onglets | recommandé  : y ouvrent PowerShell et Ubuntu |
| **PowerShell** | fond bleu, invite `PS C:\>` | c'est là que tourne `wsl --install` |
| **cmd** | fenêtre noire, `C:\>` | ne convient pas  : les commandes de l'atelier n'y marchent pas |

Comment l'ouvrir  :

1. Clic droit sur le bouton Démarrer → **Terminal** (Windows 11) ou
   **Windows PowerShell (administrateur)**.
2. Ou `Win + X` — la même liste.
3. Pas de Windows Terminal  ? Microsoft Store → « Windows Terminal », gratuit,
   en un clic.

Deux étapes que l'on saute le plus souvent  :

- `wsl --install` se lance **en administrateur**, sinon il refuse.
- Après le redémarrage, **Ubuntu** apparaît dans le menu Démarrer. Ouvrez-le,
  pas PowerShell  : on installe OpenCode par la commande Linux, et dans Ubuntu
  elle fonctionne telle quelle. Le premier lancement demande un identifiant et un
  mot de passe — le mot de passe ne s'affiche pas pendant la saisie, c'est
  normal, tapez et appuyez sur Entrée.

**Linux**

`Ctrl + Alt + T` dans la plupart des distributions, ou « Terminal » dans le menu.

**Comment coller les commandes**

`Ctrl + V` ne marche pas dans un terminal — il tape `^V`. Collez ainsi  :

| Système | Coller |
| --- | --- |
| macOS | `⌘ + V` |
| Windows Terminal, Ubuntu | clic droit à la souris ou `Ctrl + Shift + V` |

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

Les gestionnaires de paquets Windows ne sont pas pris en charge pour OpenCode.
Deux voies qui fonctionnent :

**Voie 1 — WSL (recommandée) :**

```powershell
wsl --install
```

Redémarrez, ouvrez Ubuntu et faites l'installation comme sous Linux :

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

**Voie 2 — binaire standalone :**

1. Téléchargez `opencode-windows-x64.zip` depuis la page de téléchargement.
2. Décompressez dans `C:\tools\opencode`.
3. Ajoutez ce dossier au `PATH` (Paramètres → Variables d'environnement).
4. Ouvrez PowerShell et vérifiez : `opencode --version`.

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
- [ ] Je connais ma plateforme et mon architecture
- [ ] OpenCode est installé et répond à `--version`
- [ ] Je comprends où chercher le problème s'il ne démarre pas
