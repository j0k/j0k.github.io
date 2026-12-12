# 03. Установка на любой платформе

**10 минут · справочник, а не лекция**

---

## macOS

**Apple Silicon (M1–M4):**

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

**Intel:**

Поставьте standalone-бинарник под свою архитектуру:

```bash
# Intel x64
curl -LO https://opencode.ai/update/api/latest/cli/opencode/opencode-darwin-x64.zip
unzip opencode-darwin-x64.zip
sudo mv opencode /usr/local/bin/
```

**Требования:** macOS 12+, Intel Mac — процессор Sandy Bridge или новее (AVX).

---

## Windows

Пакетные менеджеры Windows для OpenCode не поддерживаются. Два рабочих пути:

**Путь 1 — WSL (рекомендуется):**

```powershell
wsl --install
```

Перезагрузитесь, откройте Ubuntu и выполните установку как на Linux:

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

**Путь 2 — standalone-бинарник:**

1. Скачайте `opencode-windows-x64.zip` со страницы загрузки.
2. Распакуйте в `C:\tools\opencode`.
3. Добавьте эту папку в `PATH` (Параметры → Переменные среды).
4. Откройте PowerShell и проверьте: `opencode --version`.

---

## Linux

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

Для систем на musl (Alpine):

```bash
curl -LO https://opencode.ai/update/api/latest/cli/opencode/opencode-linux-x64-musl.tar.gz
tar -xzf opencode-linux-x64-musl.tar.gz
sudo mv opencode /usr/local/bin/
```

---

## Требования к железу

| Параметр | Минимум |
| --- | --- |
| CPU (x64) | Intel Nehalem или AMD Bulldozer и новее |
| Дополнительно на Intel Mac | AVX (Sandy Bridge и новее) |
| ОЗУ | 8 ГБ комфортно, 4 ГБ хватит |
| Диск | ~200 МБ |

На старых процессорах (Core 2, Athlon II, Phenom II) OpenCode не запустится —
это ограничение сборки, а не настройки.

---

## Проверка после установки

```bash
opencode --version
opencode debug paths
```

Вторая команда покажет, где лежат конфиг, база и логи — пригодится, если
понадобится помощь.

---

## Чек-лист

- [ ] Знаю свою платформу и архитектуру
- [ ] OpenCode установлен и отвечает на `--version`
- [ ] Понимаю, где искать проблему, если не запускается
