# -*- coding: utf-8 -*-
"""Упаковка материалов встречи Go4Future в один zip для передачи целиком.

Запуск (из папки src/):
    python package.py

Результат:
    ../downloads/go4future-ai-course.zip

В архив попадает собранный сайт (RU/EN/FR), стили, архивы для студентов
и исходники Markdown со сборщиками — чтобы получатель мог пересобрать всё сам.
"""
import os
import zipfile

SRC = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(SRC)
OUT = os.path.join(SITE, "downloads")
NAME = "go4future-ai-course.zip"
ARCNAME = "go4future-ai-course"

INCLUDE = ["index.html", "README.md", "assets", "lessons", "en", "fr",
           "downloads", "src"]
SKIP_DIRS = {"__pycache__", ".git"}
SKIP_FILES = {".DS_Store"}
SKIP_EXT = {".pyc"}

README = """Практическая встреча #01: от идеи до своего сайта
Go4Future · 12 декабря 2026 · 16:00-18:00 · Санкт-Петербург

Материалы одной встречи, а не курса. Темы 00-14 — то, что прошли
12 декабря; 15-16 — бонусные задачи.

Что внутри
----------
index.html          обзор встречи и программа
lessons/            темы на русском
en/lessons/         те же темы на английском
fr/lessons/         те же темы на французском
assets/style.css    общий стиль
downloads/          архивы для участников
src/                исходники Markdown и сборщик

Как открыть
-----------
Откройте index.html в браузере. Всё работает офлайн, без сервера.

Как пересобрать
---------------
Нужен Python 3 и модуль markdown:

    pip install markdown
    cd src
    python build.py     # собрать страницы
    python check.py     # проверить ссылки

Встреча и материалы
--------------------
Группа клуба: https://t.me/go4future_club
Встреча:      https://go4future.timepad.ru/event/4350158/
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    target = os.path.join(OUT, NAME)
    target_real = os.path.realpath(target)
    count = 0
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr(ARCNAME + "/README.txt", README)
        for item in INCLUDE:
            root = os.path.join(SITE, item)
            if os.path.isfile(root):
                z.write(root, ARCNAME + "/" + item)
                count += 1
                continue
            if not os.path.isdir(root):
                print("пропущено (нет): %s" % item)
                continue
            for dirpath, dirnames, filenames in os.walk(root):
                dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
                for name in filenames:
                    if name in SKIP_FILES:
                        continue
                    if os.path.splitext(name)[1] in SKIP_EXT:
                        continue
                    full = os.path.join(dirpath, name)
                    # не кладём в архив сам архив: иначе он растёт бесконечно
                    if os.path.realpath(full) == target_real:
                        continue
                    rel = os.path.relpath(full, SITE)
                    z.write(full, ARCNAME + "/" + rel.replace(os.sep, "/"))
                    count += 1

    size = os.path.getsize(target)
    print("готово: downloads/%s (%d КБ, %d файлов)" % (NAME, size // 1024, count))

    # самопроверка: всё, что записали, читается
    with zipfile.ZipFile(target) as z:
        bad = z.testzip()
        if bad:
            raise SystemExit("повреждён файл в архиве: %s" % bad)
        names = z.namelist()
    for must in ("index.html", "README.txt", "assets/style.css",
                 "lessons/00-intro.html", "en/index.html", "fr/index.html",
                 "downloads/training-site.zip", "src/build.py"):
        if ARCNAME + "/" + must not in names:
            raise SystemExit("в архиве нет обязательного файла: %s" % must)
    print("проверено: обязательные файлы на месте, архив читается")


if __name__ == "__main__":
    main()
