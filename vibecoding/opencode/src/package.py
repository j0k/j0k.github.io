# -*- coding: utf-8 -*-
"""Упаковка курса «Вайбкодинг с OpenCode» в zip для раздачи студентам.

Запуск (из папки src/):
    python package.py

Что делает:
    1. Копирует собранный сайт (../) во временную папку архива.
    2. Ссылки, ведущие за пределы курса (марафон, курс 30/70), переписывает
       на адрес сайта в интернете — чтобы в архиве не было битых ссылок.
    3. Кладёт README.txt с инструкцией «как открыть».
    4. Собирает ../downloads/vibecoding-opencode-course.zip
    5. Проверяет, что внутри архива все локальные ссылки разрешаются.

Сайт должен быть собран заранее (python build.py).
"""
import os
import posixpath
import re
import shutil
import sys
import zipfile

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)          # папка opencode/
SITE = os.path.dirname(ROOT)         # папка vibecoding/
OUT = os.path.join(SITE, "downloads", "archive")

ARCHIVE_DIR = "vibecoding-opencode-course"
ZIP_NAME = "vibecoding-opencode-course.zip"
LIVE = "https://j0k.github.io/vibecoding/"

SKIP_DIRS = {"downloads", ".git", "__pycache__"}

LINK_RE = re.compile(r'((?:href|src)=")([^"]+)(")')

README = u"""Вайбкодинг с OpenCode — материалы курса
========================================

Как открыть
-----------

Распакуйте архив в любое место и откройте index.html двойным кликом
(или правой кнопкой → «Открыть с помощью» → браузер).

Интернет не нужен: все страницы, стили и скрипты лежат внутри архива.
Прогресс по чек-листам сохраняется в браузере (localStorage) для каждой
страницы отдельно.

Что внутри
----------

  index.html            обзор курса: программа, правила, оценки
  modules/              11 модулей: теория и практика к каждому
  templates/            шаблоны: спека, AGENTS.md, чек-лист ревью, ретро
  rubric.html           критерии оценки
  progress.html         трекер прогресса (заполняется руками или в браузере)
  glossary.html         глоссарий
  resources.html        что читать дальше
  labs.html             куда сдавать артефакты
  assets/style.css      общий стиль
  en/  fr/              те же материалы на английском и французском
  src/                  Markdown-исходники и сборщик сайта

Пересборка из исходников (необязательно)
-----------------------------------------

    cd src
    pip install markdown
    python build.py

Ссылки на другие курсы (марафон, курс 30/70) ведут на сайт в интернете.

Печать
------

Ctrl+P (Cmd+P) даёт чистую версию страницы: без меню и лишних панелей —
удобно, если нужна бумажная копия модуля.
"""


def is_inside(path):
    return not path.startswith("..")


def rewrite_links(html, page_dir_rel):
    """Переписывает ссылки за пределы курса на адрес сайта в интернете."""
    def repl(match):
        head, href, tail = match.group(1), match.group(2), match.group(3)
        if href.startswith(("http://", "https://", "mailto:", "#", "data:", "javascript:")):
            return match.group(0)
        target, _, frag = href.partition("#")
        if not target:
            return match.group(0)

        resolved = posixpath.normpath(posixpath.join(page_dir_rel, target))
        if is_inside(resolved):
            return match.group(0)

        # путь относительно папки vibecoding/
        outside = posixpath.normpath(posixpath.join("opencode", resolved))
        url = LIVE + outside
        if frag:
            url += "#" + frag
        return head + url + tail

    return LINK_RE.sub(repl, html)


def collect_files():
    files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if name.endswith((".zip", ".pyc")):
                continue
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
            files.append(rel)
    return files


def build():
    files = collect_files()
    if "index.html" not in files:
        print("Сайт не собран: нет index.html. Сначала python build.py")
        return 1

    out_zip = os.path.join(OUT, ZIP_NAME)
    if not os.path.isdir(OUT):
        os.makedirs(OUT)

    rewritten = 0
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(ARCHIVE_DIR + "/README.txt", README)

        for rel in files:
            full = os.path.join(ROOT, rel)
            with open(full, "rb") as f:
                data = f.read()

            if rel.endswith(".html"):
                page_dir = posixpath.dirname(rel) or "."
                text = data.decode("utf-8")
                new_text = rewrite_links(text, page_dir)
                if new_text != text:
                    rewritten += 1
                data = new_text.encode("utf-8")

            zf.writestr(ARCHIVE_DIR + "/" + rel, data)

    size = os.path.getsize(out_zip) / 1024.0
    print("файлов в архиве: %d (ссылок переписано на сайт: %d)" % (len(files) + 1, rewritten))
    print("готово: %s (%.0f КБ)" % (os.path.relpath(out_zip, SITE), size))
    return 0


def verify():
    """Проверяет локальные ссылки внутри архива."""
    problems = []
    checked = 0
    base = os.path.join(OUT, ARCHIVE_DIR)
    if not os.path.isdir(base):
        # архив ещё не распакован — проверяем прямо из zip
        with zipfile.ZipFile(os.path.join(OUT, ZIP_NAME)) as zf:
            names = set(zf.namelist())
            for name in sorted(names):
                if not name.endswith(".html"):
                    continue
                page_dir = posixpath.dirname(name)
                html = zf.read(name).decode("utf-8")
                for href in re.findall(r'(?:href|src)="([^"]+)"', html):
                    if href.startswith(("http://", "https://", "mailto:", "#", "data:")):
                        continue
                    target = href.split("#", 1)[0].split("?", 1)[0]
                    if not target:
                        continue
                    resolved = posixpath.normpath(posixpath.join(page_dir, target))
                    checked += 1
                    if resolved.startswith("..") or resolved not in names:
                        problems.append("%s: %s" % (name, href))
        print("проверено ссылок в архиве: %d" % checked)
        if problems:
            print("ПРОБЛЕМЫ (%d):" % len(problems))
            for p in problems[:20]:
                print("  -", p)
            return 1
        print("OK: битых ссылок в архиве нет")
    return 0


def main():
    code = build()
    if code:
        return code
    return verify()


if __name__ == "__main__":
    sys.exit(main())
