# 03. Установка на любой платформе

**10 минут · справочник, а не лекция**

---

## Сначала — открыть терминал

Терминал — это окно, в котором вы печатаете команды. OpenCode живёт там же,
поэтому первым делом надо понять, где это окно на вашей машине.

**macOS**

`⌘ + Space`, наберите `Terminal`, Enter. Или Finder → Программы → Утилиты →
Терминал. Стандартного достаточно; iTerm2 — если привычка уже есть.

**Windows**

Здесь легко перепутать три разных окна — и это главная причина, почему
установка «не идёт»:

| Окно | Как выглядит | Для чего |
| --- | --- | --- |
| **Windows Terminal** | современное, со вкладками | рекомендуем: в нём открывается и PowerShell, и Ubuntu |
| **PowerShell** | синий фон, приглашение `PS C:\>` | в нём выполняется `wsl --install` |
| **cmd** | чёрное окно, `C:\>` | не подходит: команды из этой встречи в нём не работают |

Как открыть:

1. Правый клик по кнопке «Пуск» → **Терминал** (Windows 11) или
   **Windows PowerShell (администратор)**.
2. Либо `Win + X` — тот же список.
3. Если Windows Terminal нет — Microsoft Store → «Windows Terminal», бесплатно,
   ставится в один клик.

Два шага, которые чаще всего пропускают:

- `wsl --install` запускается **от имени администратора**, иначе откажет.
- После перезагрузки в «Пуске» появится **Ubuntu**. Открывайте её, а не
  PowerShell: OpenCode мы ставим linux-командой, и в Ubuntu она работает как
  есть. Первый запуск попросит придумать логин и пароль — пароль при вводе не
  виден, это нормально, просто печатайте и жмите Enter.

**Linux**

`Ctrl + Alt + T` в большинстве дистрибутивов, либо «Терминал» в меню.

**Как вставлять команды**

`Ctrl + V` в терминале не работает — он печатает `^V`. Вставляйте так:

| Система | Вставить |
| --- | --- |
| macOS | `⌘ + V` |
| Windows Terminal, Ubuntu | правый клик мышью или `Ctrl + Shift + V` |

Проверка, что окно то самое: наберите `echo $SHELL` — ответ вида `/bin/zsh`
или `/bin/bash`. В PowerShell та же команда ничего не выведет: если вы
собирались работать в Ubuntu, значит окно не то.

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

- [ ] Открыл терминал и знаю, как вставлять команды
- [ ] Знаю свою платформу и архитектуру
- [ ] OpenCode установлен и отвечает на `--version`
- [ ] Понимаю, где искать проблему, если не запускается
