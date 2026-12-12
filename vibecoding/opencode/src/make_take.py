# -*- coding: utf-8 -*-
"""Сборка учебных архивов по одному модулю: take_<NN>/.

Запуск (из папки src/):
    python make_take.py                # все модули
    python make_take.py --only 00      # только модуль 00
    python make_take.py --keep /tmp/x  # оставить распакованные папки

Результат:
    ../downloads/00-orientation.zip
    ../downloads/01-llm-basics.zip
    ...

Внутри каждого архива:

    take_00/
    ├── about.md      короткая справка по уроку
    ├── index.html    весь урок одной страницей: теория + практика
    └── assets/
        └── style.css

Ссылки на другие модули и материалы ведут на сайт курса в интернете:
архив получается самодостаточным, но не отрывает студента от остального курса.

Зависимость: markdown  (pip install markdown)
"""
import argparse
import os
import posixpath
import re
import shutil
import sys
import tempfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

SITE = os.path.dirname(B.OUT)                      # папка vibecoding/
OUT = os.path.join(SITE, "downloads", "modules")
LANG = "ru"
LIVE_BASE = "https://juri-konoplev.pro/vibecoding/opencode/"
LIVE_ROOT = "https://juri-konoplev.pro/vibecoding/"
SHARE_ORIGIN = "https://juri-konoplev.pro/vibecoding/"

ABOUT_HEAD = u"""# Модуль {num} — {name}

{time}
{artifact}
**Онлайн-версия:** {url}

## Что в архиве

| Файл | Зачем |
| --- | --- |
| `index.html` | весь урок одной страницей: теория и практика |
| `about.md` | эта справка |
| `assets/style.css` | оформление страницы |

## Как открыть

Распакуйте архив и откройте `index.html` двойным кликом. Интернет не нужен:
страница, стили и скрипты лежат внутри. Отметки в чек-листах сохраняются
в браузере, для каждой страницы отдельно.

Ссылки на другие модули и материалы ведут на сайт курса.

## Артефакт

Практика сдаётся в `labs/` рабочего проекта: `{artifact_path}`

## О чём урок

{summary}

## Что разбираем

{outline_outline}
"""

OPEN_HINT = (
    "<p class=\"take-hint\">Автономная версия урока «%s». "
    "Остальные модули и материалы — в полном курсе: "
    "<a href=\"%s\">juri-konoplev.pro/vibecoding</a></p>"
)

TAKE_STYLE = """<style>
.take-hint{margin:0 0 22px;padding:12px 14px;border-left:3px solid var(--accent);
  background:var(--accent-soft);border-radius:0 6px 6px 0;font-size:13.5px;color:var(--ink)}
.take-hint a{color:var(--accent)}
</style>
"""


# ---------------------------------------------------------------- разбор .md

RE_TIME = re.compile(r"\*\*Время:\*\*\s*([^·\n]+)")
RE_FORMAT = re.compile(r"\*\*Формат:\*\*\s*([^\n]+)")
RE_ARTIFACT = re.compile(r"\*\*Артефакт:\*\*\s*`([^`\n]+)`")
RE_PRACTICE_TAIL = re.compile(r"\n*---\s*\n+#\s+Практика\s*\n+См\.\s*\[practice\.md\]\(practice\.md\)\.\s*$")
RE_MARKUP = re.compile(r"[*_`]+")


def strip_practice_pointer(text):
    """Убирает хвост «# Практика · См. practice.md» — практика идёт следом."""
    return RE_PRACTICE_TAIL.sub("\n", text)


def about_md(slug, names, theory_text, practice_text):
    num = slug.split("-")[0]
    name = names[LANG][0]

    m_time = RE_TIME.search(theory_text) or RE_TIME.search(practice_text)
    m_fmt = RE_FORMAT.search(theory_text)
    # артефакт обычно в practice.md, но в капстоуне объявлен в теории
    m_art = RE_ARTIFACT.search(practice_text) or RE_ARTIFACT.search(theory_text)

    time_line = u"**Время:** %s" % (m_time.group(1).strip() if m_time else "—")
    if m_fmt:
        time_line += u" · " + m_fmt.group(1).strip()
    time_line += u"\n"

    artifact_path = m_art.group(1).strip() if m_art else "—"
    artifact_line = u"**Артефакт:** `%s`\n" % artifact_path if m_art else u""

    # короткое описание урока берём из курированного списка модулей в build.py:
    # names[LANG][1] — «роли, границы, первая сессия»; выдёргивать абзац
    # из markdown ненадёжно, он рвётся на таблицах и блоках кода
    summary_text = names[LANG][1]

    body = strip_practice_pointer(theory_text)
    outline = []
    in_fence = False
    for s in body.splitlines():
        s = s.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and s.startswith("## "):
            title = re.sub(r"^\d+\.\s*", "", s[3:].strip())
            outline.append(title)
    outline_text = "\n".join("- " + item for item in outline[:12]) if outline else u""

    return ABOUT_HEAD.format(
        num=num,
        name=name,
        time=time_line,
        artifact=artifact_line,
        url=LIVE_BASE + B.out_path("mod-%s" % slug, LANG),
        artifact_path=artifact_path,
        summary=summary_text,
        outline_outline=outline_text,
    )


# ---------------------------------------------------------------- html

def absolutize(html):
    """page:KEY -> абсолютный адрес страницы на сайте курса."""
    return re.sub(
        r"page:([A-Za-z0-9_-]+)",
        lambda m: LIVE_BASE + B.out_path(m.group(1), LANG),
        html,
    )


def live_nav(active_key):
    t = B.UI[LANG]
    mods = []
    for slug, names in B.MODULES:
        num, label = slug.split("-")[0], names[LANG][0]
        theory = "mod-%s" % slug
        practice = "%s-practice" % theory
        mods.append(
            '<div class="mod">'
            '<a class="mod-theory%s" href="%s"><span class="num">%s</span>%s</a>'
            '<a class="mod-practice%s" href="%s">%s</a>'
            "</div>"
            % (
                " active" if active_key == theory else "",
                LIVE_BASE + B.out_path(theory, LANG), num, label,
                " active" if active_key == practice else "",
                LIVE_BASE + B.out_path(practice, LANG), t["practice"],
            )
        )
    docs = [
        '<a class="nav%s" href="%s">%s</a>'
        % (
            " active" if active_key == key else "",
            LIVE_BASE + B.out_path(key, LANG),
            labels[LANG],
        )
        for key, labels, _src in B.DOCS
    ]
    return "\n    ".join(mods), "\n    ".join(docs)


def take_script():
    """Скрипт сайта с каноническим адресом для кнопки «Поделиться»."""
    return B.SCRIPT.replace(
        'var SHARE_ORIGIN = "https://j0k.github.io/vibecoding/";',
        'var SHARE_ORIGIN = "%s";' % SHARE_ORIGIN,
    )


def render(slug, names, theory_text, practice_text):
    t = B.UI[LANG]
    theory_key = "mod-%s" % slug
    practice_key = "%s-practice" % theory_key

    body = B.md_to_html(strip_practice_pointer(theory_text), LANG, module_slug=slug)
    practice = B.md_to_html(practice_text, LANG, module_slug=slug)
    body = absolutize(body) + "\n" + absolutize(practice)
    body = (OPEN_HINT % (names[LANG][0],
                         LIVE_BASE + B.out_path("index", LANG))) + body

    nav_modules, nav_docs = live_nav(practice_key)
    html = B.TEMPLATE.format(
        lang=LANG,
        title=names[LANG][0],
        site=t["site"],
        prefix="",
        sibling=LIVE_BASE,
        brand_b=t["brand_b"],
        brand_span=t["brand_span"],
        ratio=t["ratio"],
        group_course=t["group_course"],
        group_modules=t["group_modules"],
        group_docs=t["group_docs"],
        overview=t["overview"],
        overview_sub=t["overview_sub"],
        cls_index="",
        nav_modules=nav_modules,
        nav_docs=nav_docs,
        here=t["site"],
        share=t["share"],
        copied=t["copied"],
        menu=t["menu"],
        nav_close=t["nav_close"],
        share_path="opencode/" + B.out_path(theory_key, LANG),
        lang_links="",
        topbar_home=t["topbar_home"],
        topbar_switch=t["topbar_switch"],
        foot_marathon=t["foot_marathon"],
        foot_other=t["foot_other"],
        cross="",
        body=body,
        pager="",
        script="<script>" + B.COUNT_LABEL[LANG] + "</script>\n" + take_script(),
    )
    # внутри архива нет index.html курса — «Обзор» и бренд ведут на сайт;
    # «Курс 30/70» лежит не в opencode/, а в корне vibecoding/
    live_index = LIVE_BASE + B.out_path("index", LANG)
    html = html.replace('href="index.html"', 'href="%s"' % live_index)
    html = html.replace(LIVE_BASE + "course-30-70/index.html",
                        LIVE_ROOT + "course-30-70/index.html")
    html = html.replace("</head>", TAKE_STYLE + "</head>")
    return html


# ---------------------------------------------------------------- сборка

def build_take(slug, names, workdir, zip_out):
    num = slug.split("-")[0]
    take_dir = "take_%s" % num
    root = os.path.join(workdir, take_dir)

    theory_text = B.read("modules/%s/README.md" % slug, LANG)
    practice_text = B.read("modules/%s/practice.md" % slug, LANG)

    os.makedirs(os.path.join(root, "assets"), exist_ok=True)

    with open(os.path.join(root, "about.md"), "w", encoding="utf-8") as f:
        f.write(about_md(slug, names, theory_text, practice_text))

    with open(os.path.join(root, "index.html"), "w", encoding="utf-8") as f:
        f.write(render(slug, names, theory_text, practice_text))

    shutil.copyfile(
        os.path.join(B.OUT, "assets", "style.css"),
        os.path.join(root, "assets", "style.css"),
    )

    with zipfile.ZipFile(zip_out, "w", zipfile.ZIP_DEFLATED) as zf:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames.sort()
            for name in sorted(filenames):
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, workdir).replace(os.sep, "/")
                zf.write(full, rel)

    return os.path.getsize(zip_out) / 1024.0


def verify(zip_path):
    """Все локальные ссылки внутри архива должны существовать."""
    problems = []
    with zipfile.ZipFile(zip_path) as zf:
        names = set(zf.namelist())
        for name in sorted(names):
            if not name.endswith(".html"):
                continue
            html = zf.read(name).decode("utf-8")
            page_dir = posixpath.dirname(name)
            for href in re.findall(r'(?:href|src)="([^"]+)"', html):
                if href.startswith(("http://", "https://", "mailto:", "#", "data:")):
                    continue
                target = href.split("#", 1)[0].split("?", 1)[0]
                if not target:
                    continue
                resolved = posixpath.normpath(posixpath.join(page_dir, target))
                if resolved not in names:
                    problems.append("%s: %s" % (name, href))
    return problems


def main():
    ap = argparse.ArgumentParser(description="Учебные архивы по модулям")
    ap.add_argument("--only", help="номер модуля, например 00")
    ap.add_argument("--keep", help="оставить распакованные папки в этой директории")
    args = ap.parse_args()

    if not os.path.isdir(OUT):
        os.makedirs(OUT)

    mods = B.MODULES
    if args.only:
        mods = [(s, n) for s, n in B.MODULES if s.split("-")[0] == args.only.zfill(2)]
        if not mods:
            print("нет модуля с номером %s" % args.only)
            return 1

    workdir = args.keep or tempfile.mkdtemp(prefix="takes-")
    if args.keep:
        os.makedirs(workdir, exist_ok=True)

    failed = 0
    for slug, names in mods:
        zip_out = os.path.join(OUT, "%s.zip" % slug)
        size = build_take(slug, names, workdir, zip_out)
        problems = verify(zip_out)
        if problems:
            failed += 1
            print("!! %s (%.0f КБ) — битых ссылок: %d" % (os.path.basename(zip_out), size, len(problems)))
            for p in problems[:10]:
                print("   -", p)
        else:
            print("ok %s (%.0f КБ)" % (os.path.basename(zip_out), size))

    if not args.keep:
        shutil.rmtree(workdir, ignore_errors=True)

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
