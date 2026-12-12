# -*- coding: utf-8 -*-
"""Инфографика курса «Вайбкодинг с ИИ».

Каждая схема — инлайновый SVG: не нужен ни сервер, ни интернет, работает
в скачанной версии и на печати. В темах ставится строкой-маркером:

    {{fig:context-pie}}

build.py подставляет готовый SVG на трёх языках. Подписи внутри схем
короткие: длинный текст в SVG на телефоне читается плохо.
"""
import math

INK = "#1a1a1a"
MUTED = "#6b6b6b"
LINE = "#e6e2da"
ACCENT = "#2f5d50"
ACCENT_D = "#24493e"
ACCENT_M = "#4d7f6f"
ACCENT_L = "#8fb0a4"
SOFT = "#eaf1ee"
PANEL = "#ffffff"
WARM = "#8a4b2f"
WARM_S = "#f7ece5"
GOLD = "#b6873f"
GOLD_S = "#f8f1e3"
PAGE = "#fbfaf7"


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def arrow(name):
    return ('<defs><marker id="arw-%s" viewBox="0 0 10 10" refX="9" refY="5" '
            'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path d="M0,1 L9,5 L0,9 z" fill="%s"/></marker></defs>' % (name, MUTED))


def arrow_c(name, color):
    return ('<marker id="arw-%s" viewBox="0 0 10 10" refX="9" refY="5" '
            'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path d="M0,1 L9,5 L0,9 z" fill="%s"/>' % (color, color) + '</marker>')


def svg(w, h, body, label, name, defs=""):
    return ('<svg viewBox="0 0 %d %d" role="img" aria-labelledby="ttl-%s" '
            'xmlns="http://www.w3.org/2000/svg"><title id="ttl-%s">%s</title>%s%s</svg>'
            % (w, h, name, name, esc(label), defs, body))


def txt(x, y, s, size=13, fill=INK, anchor="start", weight="400", extra=""):
    return ('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" '
            'font-weight="%s"%s>%s</text>'
            % (x, y, size, fill, anchor, weight, extra, esc(s)))


def box(x, y, w, h, fill=PANEL, stroke=LINE, r=9, sw=1.2, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" '
            'stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, r, fill, stroke, sw, d))


def polar(cx, cy, r, deg):
    a = math.radians(deg - 90)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def donut_slice(cx, cy, ro, ri, a0, a1):
    x0o, y0o = polar(cx, cy, ro, a0)
    x1o, y1o = polar(cx, cy, ro, a1)
    x1i, y1i = polar(cx, cy, ri, a1)
    x0i, y0i = polar(cx, cy, ri, a0)
    large = 1 if (a1 - a0) > 180 else 0
    return ("M%.2f,%.2f A%.2f,%.2f 0 %d 1 %.2f,%.2f L%.2f,%.2f A%.2f,%.2f 0 %d 0 %.2f,%.2f Z"
            % (x0o, y0o, ro, ro, large, x1o, y1o,
               x1i, y1i, ri, ri, large, x0i, y0i))


# ------------------------------------------------------------------ 01: контекст

def fig_context(t):
    W, H = 660, 336
    cx, cy, ro, ri = 182, 162, 104, 61
    body = []
    ang = 0.0
    cols = [ACCENT_D, ACCENT, ACCENT_M, ACCENT_L, GOLD]
    for i, (_label, pct) in enumerate(t["slices"]):
        a1 = ang + 3.6 * pct
        body.append('<path d="%s" fill="%s" stroke="%s" stroke-width="2"/>'
                    % (donut_slice(cx, cy, ro, ri, ang, a1), cols[i], PAGE))
        ang = a1
    body.append(txt(cx, cy - 4, t["center1"], 12, MUTED, "middle", "650"))
    body.append(txt(cx, cy + 14, t["center2"], 10.5, MUTED, "middle"))
    y = 44
    for i, (label, pct) in enumerate(t["slices"]):
        body.append('<rect x="330" y="%d" width="11" height="11" rx="2.5" fill="%s"/>'
                    % (y - 9, cols[i]))
        body.append(txt(351, y, label, 12.5))
        body.append(txt(648, y, "%d%%" % pct, 12.5, MUTED, "end", "650"))
        y += 34
    body.append(txt(330, 306, t["note"], 11, MUTED))
    return svg(W, H, "".join(body), t["alt"], "context")


# ------------------------------------------------------------------ 01: Venn

def fig_venn_chat(t):
    W, H = 660, 352
    cy, r = 152, 130
    lx, rx = 232, 428
    body = [
        '<circle cx="%d" cy="%d" r="%d" fill="#f5f2ea" stroke="#d8d2c6" stroke-width="1.4"/>'
        % (lx, cy, r),
        '<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity="0.85" '
        'stroke="#bcd2c9" stroke-width="1.4"/>' % (rx, cy, r, SOFT),
        txt(lx - 34, cy - 40, t["left"], 15.5, INK, "middle", "700"),
        txt(lx - 34, cy + 44, t["left1"], 11, MUTED, "middle"),
        txt(lx - 34, cy + 59, t["left2"], 11, MUTED, "middle"),
        txt(rx + 34, cy - 40, t["right"], 15.5, INK, "middle", "700"),
        txt(rx + 34, cy + 44, t["right1"], 11, MUTED, "middle"),
        txt(rx + 34, cy + 59, t["right2"], 11, MUTED, "middle"),
        txt(330, cy - 7, t["mid1"], 11.5, ACCENT, "middle", "650"),
        txt(330, cy + 10, t["mid2"], 11.5, ACCENT, "middle", "650"),
    ]
    body.append('<line x1="36" y1="308" x2="624" y2="308" stroke="%s"/>' % LINE)
    body.append(txt(36, 332, t["footL"], 11, MUTED))
    body.append(txt(624, 332, t["footR"], 11, MUTED, "end"))
    return svg(W, H, "".join(body), t["alt"], "venn-chat")


# ------------------------------------------------------------------ 01: влияние

def fig_influence(t):
    W = 660
    rows = t["rows"]
    H = 34 + len(rows) * 46
    body = []
    y = 34
    for label, val in rows:
        w = int(3.9 * val)
        body.append(txt(196, y + 13, label, 12.5, INK, "end"))
        body.append(box(208, y, 396, 19, "#f2efe8", "#fff", 4, 0))
        body.append('<rect x="208" y="%d" width="%d" height="19" rx="4" fill="%s"/>'
                    % (y, max(w, 6), ACCENT if val > 45 else ACCENT_L))
        body.append(txt(614, y + 13, "%d" % val, 11.5, MUTED, "start", "650"))
        y += 46
    return svg(W, H, "".join(body), t["alt"], "influence")


# ------------------------------------------------------------------ 02: установка

def fig_install(t):
    W, H = 680, 446
    b = [arrow("inst")]
    cx, bw, bh = 230, 316, 46
    x = cx - bw // 2

    def step(y, n, text, mono=False):
        out = [box(x, y, bw, bh, PANEL, LINE, 9)]
        out.append(txt(x + 12, y + 29, n, 11.5, ACCENT, "start", "700"))
        out.append(txt(x + 34, y + 29, text, 12.5 if not mono else 12, INK,
                       "start", "400", ' font-family="ui-monospace,Menlo,monospace"'
                       if mono else ""))
        return "".join(out)

    b.append(step(12, "1", t["s1"]))
    b.append('<line x1="%d" y1="58" x2="%d" y2="84" stroke="%s" stroke-width="1.4" '
             'marker-end="url(#arw-inst)"/>' % (cx, cx, MUTED))
    b.append(step(86, "2", t["s2"]))
    b.append('<line x1="%d" y1="132" x2="%d" y2="158" stroke="%s" stroke-width="1.4" '
             'marker-end="url(#arw-inst)"/>' % (cx, cx, MUTED))
    b.append(step(160, "3", t["s3"], mono=True))
    b.append('<line x1="%d" y1="206" x2="%d" y2="228" stroke="%s" stroke-width="1.4" '
             'marker-end="url(#arw-inst)"/>' % (cx, cx, MUTED))

    # ромб «работает?»
    dy, dh = 230, 54
    b.append('<path d="M%d,%d L%d,%d L%d,%d L%d,%d Z" fill="%s" stroke="%s" '
             'stroke-width="1.4"/>' % (cx, dy, cx + 118, dy + dh, cx, dy + 2 * dh,
                                       cx - 118, dy + dh, SOFT, ACCENT_L))
    b.append(txt(cx, dy + dh + 5, t["q"], 12.5, ACCENT_D, "middle", "650"))

    # «да» — вниз
    b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.4" '
             'marker-end="url(#arw-inst)"/>' % (cx, dy + 2 * dh, cx, dy + 2 * dh + 22, MUTED))
    b.append(txt(cx + 10, dy + 2 * dh + 18, t["yes"], 11.5, ACCENT, "start", "650"))
    b.append(box(x, dy + 2 * dh + 24, bw, bh, ACCENT, ACCENT, 9))
    b.append(txt(cx, dy + 2 * dh + 53, t["done"], 12.5, "#ffffff", "middle", "650"))

    # «нет» — направо в Snaper и обратно
    b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.4" '
             'marker-end="url(#arw-inst)"/>' % (cx + 118, dy + dh, 424, dy + dh, MUTED))
    b.append(txt(390, dy + dh - 10, t["no"], 11.5, WARM, "middle", "650"))
    b.append(box(428, dy + dh - 30, 224, 60, WARM_S, "#dfc6b4", 9))
    b.append(txt(540, dy + dh - 9, t["fallback"], 12.5, WARM, "middle", "650"))
    b.append(txt(540, dy + dh + 9, t["fallback2"], 11, MUTED, "middle"))
    b.append('<path d="M540,%d L540,%d L%d,%d" fill="none" stroke="%s" '
             'stroke-width="1.4" stroke-dasharray="4 4" marker-end="url(#arw-inst)"/>'
             % (dy + dh + 30, 404, x + bw + 2, 404, MUTED))
    return svg(W, H, "".join(b), t["alt"], "install")


# ------------------------------------------------------------------ 06: коммит

def fig_git(t):
    W, H = 660, 232
    b = [arrow("git")]
    bw, bh, y = 176, 56, 44
    xs = [20, 242, 464]
    titles = [t["a"], t["b"], t["c"]]
    subs = [t["a2"], t["b2"], t["c2"]]
    for x, ti, su in zip(xs, titles, subs):
        b.append(box(x, y, bw, bh, PANEL, LINE, 9))
        b.append(txt(x + bw // 2, y + 24, ti, 13.5, INK, "middle", "650"))
        b.append(txt(x + bw // 2, y + 42, su, 11, MUTED, "middle"))
    b.append('<line x1="200" y1="%d" x2="234" y2="%d" stroke="%s" stroke-width="1.4" '
             'marker-end="url(#arw-git)"/>' % (y + 28, y + 28, MUTED))
    b.append('<line x1="422" y1="%d" x2="456" y2="%d" stroke="%s" stroke-width="1.4" '
             'marker-end="url(#arw-git)"/>' % (y + 28, y + 28, MUTED))
    # откат: от «Проверки» назад к «Шагу»
    b.append('<path d="M330,104 C330,196 108,196 108,110" fill="none" stroke="%s" '
             'stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arw-git)"/>' % WARM)
    b.append(txt(219, 205, t["back"], 11.5, WARM, "middle", "650"))
    return svg(W, H, "".join(b), t["alt"], "git")


# ------------------------------------------------------------------ 07: промпт vs AGENTS.md

def fig_agents(t):
    W, H = 660, 330
    b = [arrow("ag")]
    b.append(box(24, 26, 186, 58, SOFT, "#bcd2c9", 9))
    b.append(txt(117, 49, t["file"], 13.5, ACCENT_D, "middle", "700"))
    b.append(txt(117, 68, t["file2"], 10.5, MUTED, "middle"))
    ys = [24, 96, 168]
    for i, y in enumerate(ys):
        b.append('<path d="M212,%d C262,%d 272,%d 322,%d" fill="none" stroke="%s" '
                 'stroke-width="1.4" marker-end="url(#arw-ag)"/>'
                 % (55, 55, y + 19, y + 19, ACCENT_L))
        b.append(box(326, y, 168, 38, PANEL, LINE, 8))
        b.append(txt(410, y + 24, t["sess"] % (i + 1), 12, INK, "middle"))
    b.append(txt(516, 55, t["always"], 11.5, ACCENT, "start", "650"))
    b.append(txt(516, 127, t["always"], 11.5, ACCENT, "start", "650"))
    b.append(txt(516, 199, t["always"], 11.5, ACCENT, "start", "650"))

    b.append('<line x1="24" y1="228" x2="636" y2="228" stroke="%s" stroke-dasharray="4 4"/>'
             % LINE)
    b.append(box(24, 250, 186, 54, "#f4f1e9", "#d8d2c6", 9))
    b.append(txt(117, 282, t["prompt"], 13.5, INK, "middle", "700"))
    b.append('<line x1="212" y1="277" x2="318" y2="277" stroke="%s" stroke-width="1.4" '
             'stroke-dasharray="4 4" marker-end="url(#arw-ag)"/>' % WARM)
    b.append(box(326, 258, 168, 38, "#fbf7f4", "#e2d3c9", 8))
    b.append(txt(410, 282, t["thisone"], 12, WARM, "middle", "650"))
    b.append(txt(516, 282, t["once"], 11.5, MUTED, "start"))
    return svg(W, H, "".join(b), t["alt"], "agents")


# ------------------------------------------------------------------ 08: одна папка

def fig_folders(t):
    W, H = 660, 300
    b = []
    panels = [(12, t["bad"], WARM_S, "#dfc6b4"), (338, t["good"], "#f3f7f5", "#bcd2c9")]
    nodes_bad = [(78, 128), (140, 104), (120, 182), (222, 140), (250, 200), (196, 214)]
    nodes_good = [(404, 128), (466, 104), (446, 182), (548, 140), (576, 200), (522, 214)]
    edges_bad = [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5),
                 (1, 3), (0, 4), (2, 5), (1, 5)]
    edges_good = [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)]
    for px, title, fill, stroke in panels:
        b.append(box(px, 22, 310, 252, fill, stroke, 12))
        b.append(txt(px + 155, 52, title, 12.5, INK, "middle", "650"))
    for (i, j) in edges_bad:
        x1, y1 = nodes_bad[i]
        x2, y2 = nodes_bad[j]
        b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2" '
                 'opacity="0.75"/>' % (x1, y1, x2, y2, "#b08968"))
    for k, (x, y) in enumerate(nodes_bad):
        b.append('<circle cx="%d" cy="%d" r="10" fill="%s" stroke="#fff" stroke-width="2"/>'
                 % (x, y, WARM if k < 3 else GOLD))
    for (i, j) in edges_good:
        x1, y1 = nodes_good[i]
        x2, y2 = nodes_good[j]
        b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2"/>'
                 % (x1, y1, x2, y2, "#9ab8ab"))
    for k, (x, y) in enumerate(nodes_good):
        b.append('<circle cx="%d" cy="%d" r="10" fill="%s" stroke="#fff" stroke-width="2"/>'
                 % (x, y, ACCENT if k < 3 else ACCENT_L))
    b.append(txt(167, 262, t["bad2"], 11, MUTED, "middle"))
    b.append(txt(493, 262, t["good2"], 11, MUTED, "middle"))
    return svg(W, H, "".join(b), t["alt"], "folders")


# ------------------------------------------------------------------ 13: цикл работы

def fig_loop(t):
    W, H = 660, 322
    b = [arrow("loop")]
    bw, bh = 216, 60
    tl, tr = (66, 30), (378, 30)
    br, bl = (378, 218), (66, 218)
    for (x, y), title, sub in ((tl, t["a"], t["a2"]), (tr, t["b"], t["b2"]),
                               (br, t["c"], t["c2"]), (bl, t["d"], t["d2"])):
        b.append(box(x, y, bw, bh, PANEL, LINE, 10))
        b.append(txt(x + bw // 2, y + 26, title, 13.5, INK, "middle", "650"))
        b.append(txt(x + bw // 2, y + 45, sub, 11, MUTED, "middle"))
    b.append('<line x1="286" y1="60" x2="370" y2="60" stroke="%s" stroke-width="1.5" '
             'marker-end="url(#arw-loop)"/>' % MUTED)
    b.append('<line x1="486" y1="94" x2="486" y2="210" stroke="%s" stroke-width="1.5" '
             'marker-end="url(#arw-loop)"/>' % MUTED)
    b.append('<line x1="374" y1="248" x2="290" y2="248" stroke="%s" stroke-width="1.5" '
             'marker-end="url(#arw-loop)"/>' % MUTED)
    b.append('<line x1="174" y1="214" x2="174" y2="98" stroke="%s" stroke-width="1.5" '
             'marker-end="url(#arw-loop)"/>' % MUTED)
    b.append(box(258, 120, 132, 68, SOFT, "#bcd2c9", 12, 1))
    b.append(txt(324, 148, t["mid1"], 11.5, ACCENT_D, "middle", "700"))
    b.append(txt(324, 166, t["mid2"], 11, MUTED, "middle"))
    return svg(W, H, "".join(b), t["alt"], "loop")


# ------------------------------------------------------------------ 14: план

def fig_roadmap(t):
    W, H = 660, 268
    b = [arrow("road")]
    b.append('<line x1="60" y1="96" x2="612" y2="96" stroke="%s" stroke-width="2"/>' % LINE)
    b.append('<line x1="170" y1="96" x2="600" y2="96" stroke="%s" stroke-width="2" '
             'stroke-dasharray="6 5" marker-end="url(#arw-road)"/>' % "#bcd2c9")
    b.append('<circle cx="170" cy="96" r="9" fill="%s" stroke="%s" stroke-width="3"/>'
             % (ACCENT, PAGE))
    b.append('<circle cx="450" cy="96" r="9" fill="%s" stroke="%s" stroke-width="3"/>'
             % (GOLD, PAGE))
    b.append(txt(170, 66, t["d1"], 13, ACCENT, "middle", "700"))
    b.append(txt(450, 66, t["d2"], 13, GOLD, "middle", "700"))
    for x, title, l1, l2, fill, stroke in (
            (50, t["t1"], t["t1a"], t["t1b"], "#f4f7f6", "#bcd2c9"),
            (330, t["t2"], t["t2a"], t["t2b"], GOLD_S, "#e0cfa9")):
        b.append(box(x, 124, 280, 74, fill, stroke, 10))
        b.append(txt(x + 140, 148, title, 12.5, INK, "middle", "650"))
        b.append(txt(x + 140, 169, l1, 11, MUTED, "middle"))
        b.append(txt(x + 140, 185, l2, 11, MUTED, "middle"))
    b.append('<line x1="170" y1="106" x2="170" y2="120" stroke="%s" stroke-width="1.4"/>'
             % LINE)
    b.append('<line x1="450" y1="106" x2="450" y2="120" stroke="%s" stroke-width="1.4"/>'
             % LINE)
    b.append(txt(330, 236, t["foot"], 11.5, MUTED, "middle"))
    return svg(W, H, "".join(b), t["alt"], "road")


FIGURES = {
    "context-pie": fig_context,
    "venn-chat": fig_venn_chat,
    "influence": fig_influence,
    "install-flow": fig_install,
    "git-cycle": fig_git,
    "agents-graph": fig_agents,
    "folders-graph": fig_folders,
    "work-loop": fig_loop,
    "roadmap": fig_roadmap,
}


# ------------------------------------------------------------------ подписи

TXT = {
    "context-pie": {
        "ru": {
            "alt": "Круговая схема: из чего собирается контекст одного запроса",
            "center1": "один", "center2": "запрос",
            "note": "Схема, а не замер: важно соотношение.",
            "slices": [("системная политика", 8), ("инструкции проекта", 17),
                       ("открытые файлы", 35), ("история сессии", 25),
                       ("ваш вопрос", 15)],
        },
        "en": {
            "alt": "Pie chart: what one request's context is made of",
            "center1": "one", "center2": "request",
            "note": "A diagram, not a measurement: the ratio matters.",
            "slices": [("system policy", 8), ("project instructions", 17),
                       ("open files", 35), ("session history", 25),
                       ("your question", 15)],
        },
        "fr": {
            "alt": "Diagramme circulaire : de quoi est fait le contexte d'une requête",
            "center1": "une", "center2": "requête",
            "note": "Un schéma, pas une mesure : le rapport compte.",
            "slices": [("politique système", 8), ("instructions du projet", 17),
                       ("fichiers ouverts", 35), ("historique de session", 25),
                       ("votre question", 15)],
        },
    },
    "venn-chat": {
        "ru": {
            "alt": "Диаграмма Венна: чат и агент — общая часть языковая модель",
            "left": "Чат", "right": "Агент",
            "mid1": "языковая", "mid2": "модель",
            "left1": "отвечает", "left2": "текстом",
            "right1": "действует", "right2": "в файлах",
            "footL": "Результат: текст, который надо скопировать",
            "footR": "Результат: файлы, которые можно запустить",
        },
        "en": {
            "alt": "Venn diagram: a chat and an agent share the language model",
            "left": "Chat", "right": "Agent",
            "mid1": "language", "mid2": "model",
            "left1": "answers", "left2": "with text",
            "right1": "acts", "right2": "in files",
            "footL": "Result: text you have to copy",
            "footR": "Result: files you can run",
        },
        "fr": {
            "alt": "Diagramme de Venn : le chat et l'agent partagent le modèle de langue",
            "left": "Chat", "right": "Agent",
            "mid1": "modèle", "mid2": "de langue",
            "left1": "répond", "left2": "par du texte",
            "right1": "agit", "right2": "dans les fichiers",
            "footL": "Résultat : du texte à copier",
            "footR": "Résultat : des fichiers à lancer",
        },
    },
    "influence": {
        "ru": {
            "alt": "Столбчатая диаграмма: что сильнее влияет на результат",
            "rows": [("контекст и постановка", 100), ("наличие проверки", 78),
                     ("итеративность", 62), ("модель", 38), ("слова промпта", 16)],
        },
        "en": {
            "alt": "Bar chart: what influences the result most",
            "rows": [("context and framing", 100), ("having a check", 78),
                     ("iteration", 62), ("the model", 38), ("prompt wording", 16)],
        },
        "fr": {
            "alt": "Diagramme en barres : ce qui influence le plus le résultat",
            "rows": [("contexte et cadrage", 100), ("avoir une vérification", 78),
                     ("itération", 62), ("le modèle", 38), ("mots du prompt", 16)],
        },
    },
    "install-flow": {
        "ru": {
            "alt": "Схема: путь установки OpenCode и запасной выход через Snaper",
            "s1": "определили систему", "s2": "поставили OpenCode",
            "s3": "opencode --version", "q": "работает?",
            "yes": "да", "no": "нет",
            "done": "Готово → тема 05",
            "fallback": "Тема 04 · Snaper",
            "fallback2": "если не ставится",
        },
        "en": {
            "alt": "Flow: installing OpenCode, with Snaper as the fallback",
            "s1": "identified the system", "s2": "installed OpenCode",
            "s3": "opencode --version", "q": "does it work?",
            "yes": "yes", "no": "no",
            "done": "Done → topic 05",
            "fallback": "Topic 04 · Snaper",
            "fallback2": "if it won't install",
        },
        "fr": {
            "alt": "Schéma : installer OpenCode, avec Snaper en secours",
            "s1": "système identifié", "s2": "OpenCode installé",
            "s3": "opencode --version", "q": "ça marche ?",
            "yes": "oui", "no": "non",
            "done": "Prêt → thème 05",
            "fallback": "Thème 04 · Snaper",
            "fallback2": "si ça ne s'installe pas",
        },
    },
    "git-cycle": {
        "ru": {
            "alt": "Схема процесса: шаг, проверка, коммит и откат при поломке",
            "a": "Шаг", "a2": "одна правка",
            "b": "Проверка", "b2": "запуск и просмотр",
            "c": "Коммит", "c2": "git commit",
            "back": "сломалось — откат и повтор шага",
        },
        "en": {
            "alt": "Process: step, check, commit, and roll back when it breaks",
            "a": "Step", "a2": "one change",
            "b": "Check", "b2": "run and look",
            "c": "Commit", "c2": "git commit",
            "back": "it broke — roll back and repeat",
        },
        "fr": {
            "alt": "Processus : pas, vérification, commit, et retour arrière en cas de casse",
            "a": "Pas", "a2": "une modification",
            "b": "Vérification", "b2": "lancer et regarder",
            "c": "Commit", "c2": "git commit",
            "back": "cassé — on revient et on répète",
        },
    },
    "agents-graph": {
        "ru": {
            "alt": "Граф: AGENTS.md действует в каждой сессии, промпт — только в текущей",
            "file": "AGENTS.md", "file2": "лежит в папке проекта",
            "sess": "сессия %d", "always": "действует всегда",
            "prompt": "Промпт", "thisone": "только эта сессия",
            "once": "действует один раз",
        },
        "en": {
            "alt": "Graph: AGENTS.md acts in every session, a prompt only in the current one",
            "file": "AGENTS.md", "file2": "lives in the project folder",
            "sess": "session %d", "always": "always in force",
            "prompt": "Prompt", "thisone": "this session only",
            "once": "acts once",
        },
        "fr": {
            "alt": "Graphe : AGENTS.md agit dans chaque session, le prompt seulement dans la courante",
            "file": "AGENTS.md", "file2": "posé dans le dossier du projet",
            "sess": "session %d", "always": "toujours actif",
            "prompt": "Prompt", "thisone": "cette session seule",
            "once": "agit une fois",
        },
    },
    "folders-graph": {
        "ru": {
            "alt": "Граф: два проекта в одной папке дают клубок связей, в разных — чистые связи",
            "bad": "Одна папка на два проекта",
            "good": "Две папки — два проекта",
            "bad2": "агент правит чужие файлы",
            "good2": "каждый проект замкнут на себя",
        },
        "en": {
            "alt": "Graph: two projects in one folder get tangled, in separate folders stay clean",
            "bad": "One folder, two projects",
            "good": "Two folders, two projects",
            "bad2": "the agent edits the other project",
            "good2": "each project is self-contained",
        },
        "fr": {
            "alt": "Graphe : deux projets dans un dossier s'emmêlent, séparés ils restent propres",
            "bad": "Un dossier, deux projets",
            "good": "Deux dossiers, deux projets",
            "bad2": "l'agent touche les fichiers de l'autre",
            "good2": "chaque projet reste chez lui",
        },
    },
    "work-loop": {
        "ru": {
            "alt": "Схема цикла работы: правка, запуск, проверка в браузере, коммит",
            "a": "Правка", "a2": "просим агента",
            "b": "Запуск", "b2": "открываем сайт",
            "c": "Проверка", "c2": "смотрим глазами",
            "d": "Коммит", "d2": "сохраняем шаг",
            "mid1": "один шаг", "mid2": "один коммит",
        },
        "en": {
            "alt": "Work loop: edit, run, check in the browser, commit",
            "a": "Edit", "a2": "ask the agent",
            "b": "Run", "b2": "open the site",
            "c": "Check", "c2": "look with your eyes",
            "d": "Commit", "d2": "save the step",
            "mid1": "one step", "mid2": "one commit",
        },
        "fr": {
            "alt": "Boucle de travail : modifier, lancer, vérifier dans le navigateur, committer",
            "a": "Modifier", "a2": "demander à l'agent",
            "b": "Lancer", "b2": "ouvrir le site",
            "c": "Vérifier", "c2": "regarder de ses yeux",
            "d": "Commit", "d2": "garder le pas",
            "mid1": "un pas", "mid2": "un commit",
        },
    },
    "roadmap": {
        "ru": {
            "alt": "План: встреча #01 в декабре 2026 и встреча #02 в январе 2027",
            "d1": "12 декабря 2026", "d2": "январь 2027",
            "t1": "Встреча #01", "t1a": "инструменты, git, первый сайт",
            "t1b": "сайт живёт на ноутбуке",
            "t2": "Встреча #02", "t2a": "GitHub Pages, свой домен",
            "t2b": "AI-команда с ролями",
            "foot": "Точная дата — в группе клуба",
        },
        "en": {
            "alt": "Roadmap: workshop #01 in December 2026 and #02 in January 2027",
            "d1": "12 December 2026", "d2": "January 2027",
            "t1": "Workshop #01", "t1a": "tools, git, first site",
            "t1b": "the site lives on your laptop",
            "t2": "Workshop #02", "t2a": "GitHub Pages, your domain",
            "t2b": "an AI team with roles",
            "foot": "Exact date — in the club group",
        },
        "fr": {
            "alt": "Feuille de route : atelier #01 en décembre 2026 et #02 en janvier 2027",
            "d1": "12 décembre 2026", "d2": "janvier 2027",
            "t1": "Atelier #01", "t1a": "outils, git, premier site",
            "t1b": "le site vit sur votre portable",
            "t2": "Atelier #02", "t2a": "GitHub Pages, votre domaine",
            "t2b": "une équipe IA avec des rôles",
            "foot": "Date exacte — dans le groupe du club",
        },
    },
}


# ------------------------------------------------------------------ скриншоты

# Настоящие снимки OpenCode: сняты в терминале и приведены к единому виду.
# Файлы лежат в assets/shots/, поэтому работают и в скачанном архиве.
SHOTS = {
    "welcome": {
        "ru": ("Первый запуск в папке проекта: строка ввода, активный агент и модель.",
               "OpenCode в папке проекта: поле ввода, агент Build, модель DeepSeek V4 Flash через RouterAI"),
        "en": ("First launch in the project folder: the input line, the active agent and the model.",
               "OpenCode in the project folder: input line, Build agent, DeepSeek V4 Flash model via RouterAI"),
        "fr": ("Premier lancement dans le dossier du projet : ligne de saisie, agent actif et modèle.",
               "OpenCode dans le dossier du projet : ligne de saisie, agent Build, modèle DeepSeek V4 Flash via RouterAI"),
    },
    "versions": {
        "ru": ("Проверка перед установкой: три команды, три версии. Пустая строка в ответ — инструмента нет.",
               "Terminal: opencode, git and node versions printed by --version"),
        "en": ("The pre-install check: three commands, three versions. A blank line means the tool is missing.",
               "Terminal: opencode, git and node versions printed by --version"),
        "fr": ("La vérification avant installation : trois commandes, trois versions. Une ligne vide = l'outil manque.",
               "Terminal : versions d'opencode, git et node affichées par --version"),
    },
    "models": {
        "ru": ("Список моделей: выбранная помечена точкой, ниже — бесплатные варианты.",
               "OpenCode model picker with DeepSeek V4 Flash selected"),
        "en": ("The model list: the chosen one is marked with a dot, free options below.",
               "OpenCode model picker with DeepSeek V4 Flash selected"),
        "fr": ("La liste des modèles : celui qui est choisi porte un point, les gratuits en dessous.",
               "Sélecteur de modèle OpenCode avec DeepSeek V4 Flash sélectionné"),
    },
    "build": {
        "ru": ("Что возвращает агент на хороший промпт: не «готово», а перечень того, что сделано и как проверено.",
               "OpenCode answer listing what was built and how it was checked"),
        "en": ("What the agent returns for a good prompt: not \u201cdone\u201d, but a list of what it built and how it checked.",
               "OpenCode answer listing what was built and how it was checked"),
        "fr": ("Ce que l'agent renvoie pour un bon prompt : pas « c'est fait », mais la liste de ce qui a été construit et vérifié.",
               "Réponse d'OpenCode listant ce qui a été fait et comment c'était vérifié"),
    },
    "ctrlj": {
        "ru": ("Ctrl+J: в поле ввода три строки, сообщение ещё не отправлено.",
               "OpenCode input with a three-line prompt not yet sent"),
        "en": ("Ctrl+J: three lines in the input, the message is not sent yet.",
               "OpenCode input with a three-line prompt not yet sent"),
        "fr": ("Ctrl+J : trois lignes dans le champ, le message n'est pas encore envoyé.",
               "Champ OpenCode avec un prompt de trois lignes non envoyé"),
    },
    "local": {
        "ru": ("Агент предлагает открыть файл напрямую — и второй путь, через локальный сервер.",
               "OpenCode suggesting open index.html and python3 -m http.server"),
        "en": ("The agent offers to open the file directly — and a second route through a local server.",
               "OpenCode suggesting open index.html and python3 -m http.server"),
        "fr": ("L'agent propose d'ouvrir le fichier directement — et une seconde voie via un serveur local.",
               "OpenCode proposant open index.html et python3 -m http.server"),
    },
    "sessions": {
        "ru": ("Ctrl+P → список сессий. Одна задача — одна сессия, и её видно по названию.",
               "OpenCode session list opened with Ctrl+P"),
        "en": ("Ctrl+P → the session list. One task, one session, recognisable by its name.",
               "OpenCode session list opened with Ctrl+P"),
        "fr": ("Ctrl+P → la liste des sessions. Une tâche, une session, reconnaissable à son nom.",
               "Liste des sessions OpenCode ouverte avec Ctrl+P"),
    },
    "git": {
        "ru": ("История коммитов: по сообщению понятно, что и зачем менялось.",
               "Terminal: git log --oneline with two meaningful commit messages"),
        "en": ("Commit history: the message says what changed and why.",
               "Terminal: git log --oneline with two meaningful commit messages"),
        "fr": ("L'historique des commits : le message dit quoi et pourquoi.",
               "Terminal : git log --oneline avec deux messages explicites"),
    },
    "rollback": {
        "ru": ("Откат: файл changed → `git checkout -- .` → статус снова чистый, правка исчезла.",
               "Terminal: git checkout -- . after a bad edit, status clean again"),
        "en": ("Rollback: file changed → `git checkout -- .` → status clean, the bad edit is gone.",
               "Terminal: git checkout -- . after a bad edit, status clean again"),
        "fr": ("Retour arrière : fichier modifié → `git checkout -- .` → statut propre, la mauvaise modification a disparu.",
               "Terminal : git checkout -- . après une mauvaise modification"),
    },
    "snaper": {
        "ru": ("Snaper: «Настройки» → «Доступ» → «Полный доступ». Переключатель «Спрашивать подтверждение действий» — под ним.",
               "Snaper settings, Access tab, Full access selected"),
        "en": ("Snaper: Settings → Access → Full access. The \u201cask for confirmation\u201d switch sits below it.",
               "Snaper settings, Access tab, Full access selected"),
        "fr": ("Snaper : Réglages → Accès → Accès complet. L'interrupteur de confirmation est juste en dessous.",
               "Réglages de Snaper, onglet Accès, accès complet sélectionné"),
    },
    "table": {
        "ru": ("Таблица от агента: три колонки по промпту, без лишних вступлений.",
               "OpenCode answer rendered as a three-column table"),
        "en": ("A table from the agent: the three columns the prompt asked for, no extra prose.",
               "OpenCode answer rendered as a three-column table"),
        "fr": ("Un tableau de l'agent : les trois colonnes demandées, sans bavardage.",
               "Réponse d'OpenCode rendue en tableau à trois colonnes"),
    },
}


def render_shot(name, lang):
    """Собирает <figure> со скриншотом терминала. lang: ru / en / fr."""
    caption, alt = SHOTS[name][lang]
    src = "assets/shots/%s.png" % name
    return ('<figure class="shot"><a class="shotwrap" href="%s">'
            '<img src="%s" alt="%s" loading="lazy" decoding="async"></a>'
            "<figcaption>%s</figcaption></figure>"
            % (src, src, esc(alt), esc(caption)))


def render(name, lang):
    """Собирает <figure> с SVG для темы. lang: ru / en / fr."""
    fig = FIGURES[name]
    t = TXT[name][lang]
    return ('<figure class="fig"><div class="figwrap">%s</div></figure>' % fig(t))
