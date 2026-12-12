# 09. Ctrl-J : nouvelle ligne

**5 minutes · pratique sur chaque ordinateur**

---

## Le problème

Vous écrivez à l'agent une tâche sur plusieurs lignes. Vous appuyez sur
`Enter` — le message part au milieu de la pensée. Agaçant, non ?

Dans le champ de saisie :

- `Enter` — **envoyer** le message ;
- le retour à la ligne — une **autre** touche.

---

## La solution

| Touche | Fonctionne |
| --- | --- |
| **`Ctrl+J`** | presque toujours, dans n'importe quel terminal |
| `Shift+Enter` | seulement si le terminal transmet Shift |
| `Ctrl+Enter` | dépend du terminal |
| `Option+Enter` | sur macOS, si « Option comme Meta » est activé |

**Adoptez `Ctrl+J`.** Il ne déçoit pas.

---

## Pourquoi Shift+Enter déçoit

Le classique `Terminal.app` sur macOS ne prend pas en charge le protocole
clavier étendu. Pour lui, `Shift+Enter` est identique à un simple `Enter`.
L'application reçoit « envoyer » et envoie honnêtement.

C'est une limite du terminal, pas d'OpenCode. `Ctrl+J` est transmis comme un
caractère de contrôle distinct — c'est pourquoi il fonctionne partout.

---

## Vérifions tout de suite

1. Ouvrez OpenCode dans le dossier du projet.
2. Écrivez la première ligne de la tâche.
3. Appuyez sur `Ctrl+J`.
4. Écrivez la seconde ligne.
5. Vérifiez que le curseur est passé à la ligne et que le message n'est pas
   parti.

**Critère d'acceptation :** deux lignes dans le champ de saisie, le message n'est
pas envoyé.

{{shot:ctrlj}}

---

## Si vous tenez à Shift+Enter

On peut le configurer, mais ce n'est pas obligatoire :

- **iTerm2 / Ghostty / Kitty / WezTerm** — `Shift+Enter` fonctionne
  nativement ;
- **Terminal.app** — activez « Use Option as Meta key » et utilisez
  `Option+Enter`.

---

## Checklist

- [ ] Je sais que `Enter` envoie et que `Ctrl+J` fait un retour à la ligne
- [ ] J'ai testé `Ctrl+J` dans mon OpenCode
- [ ] Je comprends pourquoi `Shift+Enter` ne fonctionne pas partout
