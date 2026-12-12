# 03. Installation sur toute plateforme

**10 minutes · un aide-mémoire, pas une conférence**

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

- [ ] Je connais ma plateforme et mon architecture
- [ ] OpenCode est installé et répond à `--version`
- [ ] Je comprends où chercher le problème s'il ne démarre pas
