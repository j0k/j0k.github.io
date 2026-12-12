# -*- coding: utf-8 -*-
"""Сборка курса «Вайбкодинг с ИИ: от идеи до своего сайта» (Go4Future).

Запуск (из папки src/):
    python build.py

Исходники:
    ./index.md                          обзор курса
    ./lessons/NN-slug.md                занятие
    ./en/..., ./fr/...                  те же файлы на других языках

Результат:
    ../index.html, ../lessons/NN-slug.html
    ../en/index.html, ../fr/index.html

Зависимость: markdown  (pip install markdown)
"""
import os
import posixpath
import re

import markdown

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)  # папка go4future_ai/

LANGS = ["ru", "en", "fr"]
DEFAULT_LANG = "ru"

# slug -> {lang: (название, подпись)}
LESSONS = [
    ("00-intro", {
        "ru": ("Знакомство", "кто мы, что строим, как устроена встреча"),
        "en": ("Introduction", "who we are, what we build, how the workshop works"),
        "fr": ("Présentation", "qui nous sommes, ce qu'on construit, comment ça se passe"),
    }),
    ("01-basics", {
        "ru": ("База: модели, контекст, память", "как думает модель и что она помнит"),
        "en": ("Basics: models, context, memory", "how the model thinks and what it remembers"),
        "fr": ("Base : modèles, contexte, mémoire", "comment le modèle pense et ce qu'il retient"),
    }),
    ("02-install", {
        "ru": ("Ставим OpenCode и Snaper", "два инструмента, пять минут"),
        "en": ("Install OpenCode and Snaper", "two tools, five minutes"),
        "fr": ("Installer OpenCode et Snaper", "deux outils, cinq minutes"),
    }),
    ("03-platforms", {
        "ru": ("Установка на любой платформе", "macOS, Windows, Linux"),
        "en": ("Install on any platform", "macOS, Windows, Linux"),
        "fr": ("Installation sur toute plateforme", "macOS, Windows, Linux"),
    }),
    ("04-snaper", {
        "ru": ("Если не ставится: Snaper", "запасной путь через snaper.ru"),
        "en": ("If install fails: Snaper", "fallback via snaper.ru"),
        "fr": ("Si l'installation échoue : Snaper", "solution de repli via snaper.ru"),
    }),
    ("05-goal", {
        "ru": ("Цель: сайт-визитка", "первый проект, который не стыдно показать"),
        "en": ("Goal: a one-page site", "a first project worth showing"),
        "fr": ("Objectif : un site vitrine", "un premier projet présentable"),
    }),
    ("06-git", {
        "ru": ("Git: коммиты и откаты", "страховка на каждый шаг"),
        "en": ("Git: commits and rollbacks", "insurance for every step"),
        "fr": ("Git : commits et retours", "une assurance à chaque étape"),
    }),
    ("07-prompts", {
        "ru": ("Два способа: промпт и AGENTS.md", "разговор и инструкция"),
        "en": ("Two ways: prompt and AGENTS.md", "conversation and instruction"),
        "fr": ("Deux voies : prompt et AGENTS.md", "conversation et instruction"),
    }),
    ("08-onefolder", {
        "ru": ("Одна папка — один проект", "почему это правило экономит недели"),
        "en": ("One folder, one project", "why this rule saves weeks"),
        "fr": ("Un dossier, un projet", "pourquoi cette règle fait gagner des semaines"),
    }),
    ("09-newline", {
        "ru": ("Ctrl-J: перенос строки", "и почему Shift+Enter подводит"),
        "en": ("Ctrl-J: new line", "and why Shift+Enter lets you down"),
        "fr": ("Ctrl-J : nouvelle ligne", "et pourquoi Shift+Entrée déçoit"),
    }),
    ("10-tabs", {
        "ru": ("Shift+Tab и Ctrl+Tab", "агенты, модели, вкладки"),
        "en": ("Shift+Tab and Ctrl+Tab", "agents, models, tabs"),
        "fr": ("Shift+Tab et Ctrl+Tab", "agents, modèles, onglets"),
    }),
    ("11-tables", {
        "ru": ("Таблицы и промпты для них", "структура вместо простыни текста"),
        "en": ("Tables and prompts for them", "structure instead of a wall of text"),
        "fr": ("Tableaux et prompts", "de la structure plutôt qu'un mur de texte"),
    }),
    ("12-sessions", {
        "ru": ("Ctrl+P, session-id, продолжение", "как вернуться к вчерашней работе"),
        "en": ("Ctrl+P, session-id, resume", "how to return to yesterday's work"),
        "fr": ("Ctrl+P, session-id, reprise", "comment reprendre le travail de la veille"),
    }),
    ("13-build", {
        "ru": ("Добавляем элементы и запускаем", "правка, запуск, проверка в браузере"),
        "en": ("Add elements and run locally", "edit, run, check in the browser"),
        "fr": ("Ajouter des éléments et lancer", "modifier, lancer, vérifier dans le navigateur"),
    }),
    ("14-yourproject", {
        "ru": ("От тренировочного сайта к своему", "личный сайт и сайт проекта"),
        "en": ("From the training site to yours", "personal site and project site"),
        "fr": ("Du site d'entraînement au vôtre", "site personnel et site de projet"),
    }),
    ("15-tgbot", {
        "ru": ("Бонус: бот в Telegram", "отвечает как вы и записывает на встречу"),
        "en": ("Bonus: a Telegram bot", "talks like you and books meetings"),
        "fr": ("Bonus : un bot Telegram", "parle comme vous et prend les rendez-vous"),
    }),
    ("16-dating", {
        "ru": ("Бонус: дейтинг-приложение", "анкеты, матчи, переписка"),
        "en": ("Bonus: a dating app", "profiles, matches, messaging"),
        "fr": ("Bonus : une app de rencontre", "profils, matchs, messagerie"),
    }),
]

# отдельная страница — исходный промпт этого занятия
PROMPT_PAGE = ("prompt", {
    "ru": ("Промпт этой встречи", "тот самый текст, который вы видите"),
    "en": ("This workshop's prompt", "the very text you are reading"),
    "fr": ("Le prompt de cet atelier", "le texte que vous lisez"),
})

DOCS = [PROMPT_PAGE]

UI = {
    "ru": {
        "title": "Практическая встреча #01",
        "site": "Вайбкодинг с ИИ",
        "brand_b": "Вайбкодинг с ИИ",
        "brand_span": "Go4Future · встреча #01 · 12.12.2026",
        "ratio": "17 тем · 2 часа · практика с первого дня",
        "group_course": "Встреча",
        "group_modules": "Темы встречи",
        "group_bonus": "Бонусные задачи",
        "group_docs": "Материалы",
        "overview": "Обзор",
        "overview_sub": "Программа и правила",
        "topbar_home": "← Вайбкодинг",
        "share": "Поделиться",
        "copied": "Ссылка скопирована",
        "menu": "Меню",
        "nav_close": "Закрыть меню",
        "foot_back": "← К списку курсов",
        "foot_event": "Анонс на Timepad →",
        "foot_club": "Группа клуба в Telegram →",
        "done": "из",
    },
    "en": {
        "title": "Workshop #01",
        "site": "Vibecoding with AI",
        "brand_b": "Vibecoding with AI",
        "brand_span": "Go4Future · workshop #01 · 12.12.2026",
        "ratio": "17 topics · 2 hours · practice from day one",
        "group_course": "Workshop",
        "group_modules": "Topics",
        "group_bonus": "Bonus tasks",
        "group_docs": "Materials",
        "overview": "Overview",
        "overview_sub": "Program and rules",
        "topbar_home": "← Vibecoding",
        "share": "Share",
        "copied": "Link copied",
        "menu": "Menu",
        "nav_close": "Close menu",
        "foot_back": "← All courses",
        "foot_event": "Event on Timepad →",
        "foot_club": "Club group on Telegram →",
        "done": "of",
    },
    "fr": {
        "title": "Atelier #01",
        "site": "Vibecoding avec l'IA",
        "brand_b": "Vibecoding avec l'IA",
        "brand_span": "Go4Future · atelier #01 · 12.12.2026",
        "ratio": "17 thèmes · 2 heures · pratique dès le premier jour",
        "group_course": "Atelier",
        "group_modules": "Thèmes",
        "group_bonus": "Tâches bonus",
        "group_docs": "Ressources",
        "overview": "Aperçu",
        "overview_sub": "Programme et règles",
        "topbar_home": "← Vibecoding",
        "share": "Partager",
        "copied": "Lien copié",
        "menu": "Menu",
        "nav_close": "Fermer le menu",
        "foot_back": "← Tous les cours",
        "foot_event": "Annonce sur Timepad →",
        "foot_club": "Groupe du club sur Telegram →",
        "done": "sur",
    },
}

LANG_LABEL = {"ru": "RU", "en": "EN", "fr": "FR"}
LANG_TITLE = {"ru": "Русский", "en": "English", "fr": "Français"}

EVENT_URL = "https://go4future.timepad.ru/event/4350158/"
CLUB_URL = "https://t.me/go4future_club"
SHARE_ORIGIN = "https://juri-konoplev.pro/vibecoding/"


# ---------------------------------------------------------------- ключи и пути

def out_path(key, lang):
    rel = "index.html" if key == "index" else "lessons/%s.html" % key
    return rel if lang == "ru" else lang + "/" + rel


def prefix_for(target):
    return "../" * target.count("/")


def src_dir(lang):
    return SRC if lang == "ru" else os.path.join(SRC, lang)


def read(path, lang):
    with open(os.path.join(src_dir(lang), path), encoding="utf-8") as f:
        return f.read()


# ---------------------------------------------------------------- markdown

def escape_placeholders(text):
    """Экранирует < и > в обычном тексте, чтобы <плейсхолдеры> не стали тегами.

    Важно: ведущие ">" в начале строки — это разметка цитаты (blockquote).
    Их экранировать нельзя, иначе цитата превращается в текст "&gt; ...".
    """
    out = []
    in_fence = False
    for line in text.splitlines(keepends=True):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue

        body, nl = line, ""
        if body.endswith("\r\n"):
            body, nl = body[:-2], "\r\n"
        elif body.endswith("\n"):
            body, nl = body[:-1], "\n"

        # отрезаем маркеры цитаты "> ", ">", "> > " и т.п.
        m = re.match(r"^(\s*(?:>\s?)+)", body)
        prefix = m.group(1) if m else ""
        rest = body[len(prefix):]

        if "</" in rest or "<a " in rest or "<code>" in rest:
            out.append(line)
            continue

        parts = re.split(r"(`[^`]*`)", rest)
        for i, part in enumerate(parts):
            if part.startswith("`") and part.endswith("`") and len(part) > 1:
                continue
            parts[i] = part.replace("<", "&lt;").replace(">", "&gt;")
        out.append(prefix + "".join(parts) + nl)
    return "".join(out)


def mark_tasks(html):
    html = re.sub(r"<li>\[ \]\s*", '<li class="task"><span class="cb"></span>', html)
    html = re.sub(r"<li>\[[xX]\]\s*", '<li class="task done"><span class="cb"></span>', html)

    def cell(m):
        parts = re.split(r"(<code>.*?</code>)", m.group(1), flags=re.S)
        for i, part in enumerate(parts):
            if part.startswith("<code>"):
                continue
            part = part.replace("[ ]", '<span class="cb" data-task></span>')
            part = part.replace("[x]", '<span class="cb done" data-task></span>')
            parts[i] = part
        return "<td>%s</td>" % "".join(parts)

    return re.sub(r"<td>(.*?)</td>", cell, html, flags=re.S)


def demote_extra_h1(html):
    seen = []

    def repl(m):
        if not seen:
            seen.append(True)
            return m.group(0)
        return '<h2 class="section"%s>%s</h2>' % (m.group(1), m.group(2))

    return re.sub(r"<h1([^>]*)>(.*?)</h1>", repl, html, flags=re.S)


def md_to_html(text):
    text = escape_placeholders(text)
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "sane_lists", "attr_list"],
        extension_configs={"toc": {"permalink": False}},
    )
    html = md.convert(text)
    html = mark_tasks(html)
    html = demote_extra_h1(html)
    html = html.replace("<table>", '<div class="table-wrap"><table>')
    html = html.replace("</table>", "</table></div>")
    return html


SHARED_DIRS = ("downloads", "assets")


def rebase_links(html, lang, target):
    """Пересчитывает относительные ссылки из markdown под реальное место страницы.

    Автор пишет ссылки как внутри одного языка: `downloads/x.zip` с обзора,
    `../downloads/x.zip` с занятия. Но у en/ и fr/ страницы лежат на уровень
    глубже, поэтому здесь ссылка раскладывается от корня языка и собирается
    заново уже с учётом языковой подпапки.
    """
    if lang == DEFAULT_LANG:
        return html

    page_dir = posixpath.dirname(target) or "."
    # путь страницы внутри языка: убираем префикс "en/" или "fr/"
    inner = target.split("/", 1)[1] if "/" in target else target
    inner_dir = posixpath.dirname(inner) or "."

    def repl(m):
        attr, link = m.group(1), m.group(2)
        if (not link or link.startswith(("#", "http:", "https:", "mailto:",
                                        "tel:", "//", "data:"))):
            return m.group(0)
        clean = link.split("#", 1)[0].split("?", 1)[0]
        absolute = posixpath.normpath(posixpath.join(inner_dir, clean))
        if absolute.startswith(".."):
            return m.group(0)  # выходит за пределы курса — не трогаем
        # общие папки курса (downloads/, assets/) лежат в корне, не в языке
        if absolute.split("/", 1)[0] in SHARED_DIRS:
            new_link = posixpath.relpath(absolute, page_dir)
        else:
            new_link = posixpath.relpath(lang + "/" + absolute, page_dir)
        return '%s="%s"' % (attr, new_link)

    return re.sub(r'(href|src)="([^"]*)"', repl, html)


def first_h1(text, fallback=""):
    m = re.search(r"^#\s+(.+)$", text, re.M)
    return m.group(1).strip() if m else fallback


# ---------------------------------------------------------------- навигация

# занятия, которые не входят в два часа встречи, а вынесены отдельно
BONUS_SLUGS = {"15-tgbot", "16-dating"}


def build_nav(active_key, prefix, lang, target):
    t = UI[lang]
    page_dir = posixpath.dirname(target) or "."
    items = []
    bonus = []
    for slug, names in LESSONS:
        num = slug.split("-")[0]
        link = (
            '<a class="nav%s" href="%s"><span class="num">%s</span>%s'
            "<small>%s</small></a>"
            % (
                " active" if active_key == slug else "",
                posixpath.relpath(out_path(slug, lang), page_dir),
                num, names[lang][0], names[lang][1],
            )
        )
        (bonus if slug in BONUS_SLUGS else items).append(link)
    docs = []
    for key, labels in DOCS:
        docs.append(
            '<a class="nav%s" href="%s">%s<small>%s</small></a>'
            % (
                " active" if active_key == key else "",
                posixpath.relpath(out_path(key, lang), page_dir),
                labels[lang][0], labels[lang][1],
            )
        )
    return "\n    ".join(items), "\n    ".join(bonus), "\n    ".join(docs)


def build_chain(lang):
    chain = [("index", UI[lang]["overview"])]
    for slug, names in LESSONS:
        chain.append((slug, names[lang][0]))
    return chain


def build_pager(chain, index, lang, target):
    page_dir = posixpath.dirname(target) or "."
    parts = []
    if index > 0:
        key, label = chain[index - 1]
        parts.append('<a class="prev" href="%s">← %s</a>'
                     % (posixpath.relpath(out_path(key, lang), page_dir), label))
    if index < len(chain) - 1:
        key, label = chain[index + 1]
        parts.append('<a class="next" href="%s">%s →</a>'
                     % (posixpath.relpath(out_path(key, lang), page_dir), label))
    return "\n      ".join(parts)


def lang_links_html(key, lang, target):
    here = posixpath.dirname(target) or "."
    out = []
    for other in LANGS:
        if other == lang:
            continue
        out.append('<a class="switch" href="%s" title="%s">%s</a>'
                   % (posixpath.relpath(out_path(key, other), here),
                      LANG_TITLE[other], LANG_LABEL[other]))
    return "\n  ".join(out)


# ---------------------------------------------------------------- шаблон

TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · {site}</title>
<meta property="og:title" content="{title} · {site}">
<meta property="og:type" content="article">
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body>
<div class="layout">
  <aside class="side" id="sidenav">
    <button type="button" class="navclose" aria-label="{nav_close}">×</button>
    <a class="brand" href="{prefix}index.html"><b>{brand_b}</b><span>{brand_span}</span></a>
    <div class="ratio">{ratio}</div>
    <div class="group-title">{group_course}</div>
    <a class="nav{cls_index}" href="{prefix}index.html">{overview}<small>{overview_sub}</small></a>
    <div class="group-title">{group_modules}</div>
    {nav_modules}
    <div class="group-title">{group_bonus}</div>
    {nav_bonus}
    <div class="group-title">{group_docs}</div>
    {nav_docs}
    <div class="foot">
      <a href="../../index.html">{foot_back}</a><br>
      <a class="club" href="{club_url}" target="_blank" rel="noopener">{foot_club}</a><br>
      <a href="{event_url}" target="_blank" rel="noopener">{foot_event}</a>
    </div>
  </aside>
  <div class="scrim" id="scrim"></div>
  <main>
<div class="topbar">
  <button type="button" class="navtoggle" id="navtoggle" aria-label="{menu}" aria-controls="sidenav" aria-expanded="false"><span class="bars" aria-hidden="true">☰</span><span class="lbl">{menu}</span></button>
  <a class="home" href="../../index.html">{topbar_home}</a>
  <span class="sep">·</span>
  <span class="here">{site}</span>
  <span class="spacer"></span>
  <button type="button" class="share" data-share="{share_path}" data-copied="{copied}" title="{share}">{share}</button>
  {lang_links}
</div>
    <article>
{body}
    </article>
    <div class="pager">{pager}</div>
  </main>
</div>
{script}
</body>
</html>
"""

SCRIPT = """<script>
(function () {
  var SHARE_ORIGIN = "%SHARE_ORIGIN%";
  document.querySelectorAll(".share").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var path = btn.getAttribute("data-share") || "";
      var url = (location.protocol === "file:")
        ? SHARE_ORIGIN + path
        : location.origin + location.pathname + location.search + location.hash;
      var done = function () {
        var old = btn.textContent;
        btn.textContent = btn.getAttribute("data-copied") || "OK";
        btn.classList.add("copied");
        setTimeout(function () { btn.textContent = old; btn.classList.remove("copied"); }, 1600);
      };
      var fail = function () { window.prompt(btn.getAttribute("data-copied") || "", url); };
      if (navigator.clipboard && (location.protocol !== "file:" || window.isSecureContext)) {
        navigator.clipboard.writeText(url).then(done, fail);
      } else {
        var ta = document.createElement("textarea");
        ta.value = url; ta.style.position = "fixed"; ta.style.opacity = "0";
        document.body.appendChild(ta); ta.select();
        var ok = false;
        try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
        document.body.removeChild(ta);
        ok ? done() : fail();
      }
    });
  });

  var side = document.getElementById("sidenav");
  var toggle = document.getElementById("navtoggle");
  var scrim = document.getElementById("scrim");
  function setNav(open) {
    if (!side || !toggle) return;
    side.classList.toggle("open", open);
    document.body.classList.toggle("nav-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    if (scrim) scrim.classList.toggle("show", open);
  }
  if (toggle && side) toggle.addEventListener("click", function () { setNav(!side.classList.contains("open")); });
  if (scrim) scrim.addEventListener("click", function () { setNav(false); });
  var closeBtn = side && side.querySelector(".navclose");
  if (closeBtn) closeBtn.addEventListener("click", function () { setNav(false); });
  document.querySelectorAll("#sidenav a").forEach(function (a) {
    a.addEventListener("click", function () { setNav(false); });
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") setNav(false); });
  window.addEventListener("resize", function () { if (window.innerWidth > 1024) setNav(false); });

  var boxes = document.querySelectorAll("li.task, .cb[data-task]");
  if (!boxes.length) return;
  var KEY = "g4f-course:" + location.pathname.split("/").slice(-2).join("/");
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { state = {}; }

  var bar = document.createElement("div");
  bar.className = "progress";
  document.querySelector("article").prepend(bar);

  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
  function render() {
    var done = 0;
    boxes.forEach(function (el) { if (el.classList.contains("done")) done++; });
    var pct = Math.round(100 * done / boxes.length);
    bar.innerHTML = "<span><b>" + done + "</b> " + DIST.done + " " + boxes.length +
      " · " + pct + "%</span><i style=\\"width:" + pct + "%\\"></i>";
  }
  boxes.forEach(function (el, i) {
    var id = "t" + i;
    if (state[id]) el.classList.add("done");
    el.addEventListener("click", function (e) {
      if (e.target.tagName === "A") return;
      el.classList.toggle("done");
      state[id] = el.classList.contains("done");
      save(); render();
    });
  });
  render();
})();
</script>"""


def write_page(key, title, body, lang, pager=""):
    t = UI[lang]
    target = out_path(key, lang)
    prefix = prefix_for(target)
    nav_modules, nav_bonus, nav_docs = build_nav(key, prefix, lang, target)

    html = TEMPLATE.format(
        lang=lang,
        title=title,
        site=t["site"],
        prefix=prefix,
        brand_b=t["brand_b"],
        brand_span=t["brand_span"],
        ratio=t["ratio"],
        group_course=t["group_course"],
        group_modules=t["group_modules"],
        group_bonus=t["group_bonus"],
        group_docs=t["group_docs"],
        overview=t["overview"],
        overview_sub=t["overview_sub"],
        cls_index=" active" if key == "index" else "",
        nav_modules=nav_modules,
        nav_bonus=nav_bonus,
        nav_docs=nav_docs,
        menu=t["menu"],
        nav_close=t["nav_close"],
        share=t["share"],
        copied=t["copied"],
        share_path="vibecoding/go4future_ai/" + target,
        lang_links=lang_links_html(key, lang, target),
        topbar_home=t["topbar_home"],
        foot_back=t["foot_back"],
        foot_event=t["foot_event"],
        foot_club=t["foot_club"],
        event_url=EVENT_URL,
        club_url=CLUB_URL,
        body=body,
        pager=pager,
        script='<script>var DIST = { done: "%s" };</script>\n' % t["done"]
               + SCRIPT.replace("%SHARE_ORIGIN%", SHARE_ORIGIN),
    )
    path = os.path.join(OUT, target.replace("/", os.sep))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("ok  %-46s %6d bytes" % (target, len(html)))


def build():
    for lang in LANGS:
        print("--- %s ---" % lang)
        chain = build_chain(lang)
        pager_of = {
            key: build_pager(chain, i, lang, out_path(key, lang))
            for i, (key, _label) in enumerate(chain)
        }
        write_page("index", UI[lang]["title"],
                   rebase_links(md_to_html(read("index.md", lang)), lang,
                                out_path("index", lang)), lang,
                   pager=pager_of["index"])
        for slug, names in LESSONS:
            text = read("lessons/%s.md" % slug, lang)
            write_page(slug, first_h1(text, names[lang][0]),
                       rebase_links(md_to_html(text), lang,
                                    out_path(slug, lang)), lang,
                       pager=pager_of[slug])
        for key, labels in DOCS:
            text = read("lessons/%s.md" % key, lang)
            write_page(key, labels[lang][0],
                       rebase_links(md_to_html(text), lang,
                                    out_path(key, lang)), lang, pager="")


if __name__ == "__main__":
    build()
