# -*- coding: utf-8 -*-
"""Проверка собранного курса Go4Future.

Запуск (из папки src/):
    python check.py

Что проверяется:
  1. все страницы собраны (RU/EN/FR, 19 страниц в каждом языке);
  2. нет битых внутренних ссылок и src;
  3. нет незакрытых плейсхолдеров вида {name};
  4. в EN/FR нет русского текста вне `prompt.md` (кроме кода и имён файлов);
  5. архивы из downloads/ существуют и непусты.
"""
import os
import re
import sys

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)

LANGS = ["ru", "en", "fr"]
LESSONS = [
    "00-intro", "01-basics", "02-install", "03-platforms", "04-snaper",
    "05-goal", "06-git", "07-prompts", "08-onefolder", "09-newline",
    "10-tabs", "11-tables", "12-sessions", "13-build", "14-yourproject",
    "15-tgbot", "16-dating", "prompt",
]

errors = []
warnings = []


def out_path(key, lang):
    rel = "index.html" if key == "index" else "lessons/%s.html" % key
    return rel if lang == "ru" else lang + "/" + rel


def page_of(lang):
    return [out_path("index", lang)] + [out_path(s, lang) for s in LESSONS]


# ---------------------------------------------------------------- 1. наличие
for lang in LANGS:
    for rel in page_of(lang):
        path = os.path.join(OUT, rel.replace("/", os.sep))
        if not os.path.exists(path):
            errors.append("нет страницы: %s" % rel)

# ---------------------------------------------------------------- 2. ссылки
link_re = re.compile(r'(?:href|src)="([^"]*)"')
for lang in LANGS:
    for rel in page_of(lang):
        path = os.path.join(OUT, rel.replace("/", os.sep))
        if not os.path.exists(path):
            continue
        page_dir = os.path.dirname(path)
        html = open(path, encoding="utf-8").read()
        # ссылки, склеенные в JS (например LINKS[key]), статическими не являются
        html = re.sub(r"<script.*?</script>", "", html, flags=re.S)
        for url in link_re.findall(html):
            if not url or url.startswith(("http:", "https:", "mailto:", "tel:",
                                          "//", "data:", "#")):
                continue
            clean = url.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            target = os.path.normpath(os.path.join(page_dir, clean))
            if not os.path.exists(target):
                errors.append("битая ссылка: %s → %s" % (rel, url))

# ---------------------------------------------------------------- 3. плейсхолдеры
ph_re = re.compile(r"\{[a-z_]+\}")
for lang in LANGS:
    for rel in page_of(lang):
        path = os.path.join(OUT, rel.replace("/", os.sep))
        if not os.path.exists(path):
            continue
        html = open(path, encoding="utf-8").read()
        for m in set(ph_re.findall(html)):
            errors.append("незакрытый плейсхолдер %s в %s" % (m, rel))

# ---------------------------------------------------------------- 4. русский в EN/FR
cyr = re.compile(r"[А-Яа-яЁё]")
# имена файлов, которые намеренно остаются кириллицей во всех языках
ALLOWED_CYRILLIC = {"ПЕРЕЕХАЛО"}
for lang in ("en", "fr"):
    for rel in page_of(lang):
        if rel.endswith("prompt.html"):
            continue  # промпт намеренно остаётся русским
        path = os.path.join(OUT, rel.replace("/", os.sep))
        if not os.path.exists(path):
            continue
        html = open(path, encoding="utf-8").read()
        body = html.split("<article>", 1)[-1]
        # вырезаем блоки кода — там допустимы команды и имена файлов
        body = re.sub(r"<pre>.*?</pre>", "", body, flags=re.S)
        # и скрипты: комментарии в них не текст страницы
        body = re.sub(r"<script.*?</script>", "", body, flags=re.S)
        if cyr.search(body):
            hits = set(re.findall(r"[А-Яа-яЁё]{3,}", body))
            hits -= ALLOWED_CYRILLIC
            if hits:
                warnings.append("русский текст в %s: %s"
                                % (rel, ", ".join(sorted(hits)[:6])))

# ---------------------------------------------------------------- 5. архивы
dl = os.path.join(OUT, "downloads")
if not os.path.isdir(dl):
    errors.append("нет папки downloads/")
else:
    for name in os.listdir(dl):
        if not name.endswith(".zip"):
            continue
        size = os.path.getsize(os.path.join(dl, name))
        if size < 1024:
            errors.append("подозрительно маленький архив: %s (%d б)" % (name, size))

# ---------------------------------------------------------------- отчёт
print("страниц проверено: %d" % (len(LANGS) * len(page_of("ru"))))
if warnings:
    print("\nпредупреждения (%d):" % len(warnings))
    for w in warnings:
        print("  ! " + w)
if errors:
    print("\nОШИБКИ (%d):" % len(errors))
    for e in errors:
        print("  × " + e)
    sys.exit(1)
print("OK: битых ссылок и незакрытых плейсхолдеров нет")
