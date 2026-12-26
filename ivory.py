"""The Ivory look: matte graphite cards, ivory ink, no accent colour. The words are in content.py; build.py
writes the files. Colours are those of the desktop theme (palette/ivory.toml there)."""
import json
import os
import re

import content as C
from frost_svg import b64, esc

HERE = os.path.dirname(os.path.abspath(__file__))

PAPER, CARD, RAISED, RULE = "#101010", "#1C1C1C", "#262626", "#2E2E2E"
FAINT, MUTED, WEEKDAY, LABEL, INK, ON_INK = "#5E5C58", "#8E8B85", "#9A968F", "#E2DED6", "#F4F1EA", "#141414"

FACES = {"medium": ("Ivory Sans", 500, "poppins-medium"), "semibold": ("Ivory Sans", 600, "poppins-semibold"),
         "clock": ("Ivory Clock", 800, "archivo"), "hand": ("Ivory Hand", 400, "hurricane"), "serif": ("Ivory Serif", 400, "cardo")}

with open(os.path.join(HERE, "assets", "fonts", "widths.json"), encoding="utf-8") as f:
    WIDTHS = json.load(f)
with open(os.path.join(HERE, "assets", "ivory-glyphs.json"), encoding="utf-8") as f:
    GLYPHS = json.load(f)


# ------------------------------------------------------------------ type and shapes

def width(s, size, face="medium", spacing=0.0):
    w = WIDTHS[FACES[face][2]]
    return sum(w.get(c, 0.6) + spacing for c in s) * size


def wrap(s, px, size, face="medium"):
    lines, cur = [], ""
    for word in s.split():
        new = f"{cur} {word}" if cur else word
        if cur and width(new, size, face) > px:
            lines.append(cur)
            new = word
        cur = new
    return lines + [cur] if cur else lines


def text(x, y, s, size, fill=INK, face="medium", spacing=0.0, anchor="start"):
    if spacing and anchor != "start":            # the space after the last letter doesn't count
        x += size * spacing * (1 if anchor == "end" else 0.5)
    sp = f' letter-spacing="{size * spacing:.2f}"' if spacing else ""
    an = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text x="{x:g}" y="{y:g}" class="{face}" font-size="{size}" fill="{fill}"{sp}{an}>{esc(s)}</text>'


def caps(x, y, s, size=11, fill=WEEKDAY, spacing=0.28, **k):
    return text(x, y, s.upper(), size, fill, spacing=spacing, **k)


def lines(x, y, ls, size, fill, lh, face="medium"):
    return "".join(text(x, y + i * lh, l, size, fill, face) for i, l in enumerate(ls))


def glyph(name, cx, cy, size, fill):
    k = size / 64
    return f'<path transform="translate({cx - size / 2:g} {cy - size / 2:g}) scale({k:g})" fill="{fill}" d="{GLYPHS[name]}"/>'


def disc(cx, cy, r, icon, ink=False):
    """a round icon: quiet grey, and in ink only on the section headers"""
    return f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="{INK if ink else RULE}"/>' + glyph(icon, cx, cy, r * 1.08, ON_INK if ink else LABEL)


def rule(x1, y, x2):
    return f'<rect x="{x1:g}" y="{y:g}" width="{x2 - x1:g}" height="1.5" fill="{RULE}"/>'


def sheet(x, y, w, h, r=27, fill=CARD):
    """a card: matte, with a hairline that is brighter at the top, as if lit from above"""
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="url(#edge)"/>'
            f'<rect x="{x + 1:g}" y="{y + 1:g}" width="{w - 2:g}" height="{h - 2:g}" rx="{r - 1:g}" fill="{fill}"/>')


def pill(x, y, w, h, icon, label, value="", strong=False):
    """one of the desktop's rows: a disc, the label, the value (no chevron: nothing here can be clicked)"""
    r, cy = h / 2 - 8, y + h / 2
    s = h * 0.245
    vs = s * 0.88
    return (sheet(x, y, w, h, h / 2) + disc(x + 8 + r, cy, r, icon)
            + text(x + 2 * r + 20, cy + s * 0.36, label, round(s, 1), LABEL)
            + text(x + w - h * 0.4, cy + vs * 0.36, value, round(vs, 1), INK if strong else MUTED, "semibold" if strong else "medium", anchor="end"))


def chips(x, y, labels, size=11.5, gap=8, max_w=None, ink=False, h=26):
    out, cx, cy = [], x, y
    for lab in labels:
        w = round(width(lab, size) + 24)
        if max_w and cx + w > x + max_w:
            cx, cy = x, cy + h + gap
        out.append(f'<rect x="{cx}" y="{cy}" width="{w}" height="{h}" rx="{h / 2:g}" fill="{INK if ink else RAISED}"/>'
                   + text(cx + w / 2, cy + h / 2 + size * 0.35, lab, size, ON_INK if ink else LABEL, anchor="middle"))
        cx += w + gap
    return "".join(out), cy + h


def svg(w, h, body, margin=(0, 0, 0), defs=""):
    """The document around a picture, with only the fonts that are in it."""
    used = [f for f in FACES if f'class="{f}"' in body]
    faces = "\n".join(f'@font-face {{ font-family: "{FACES[f][0]}"; font-weight: {FACES[f][1]}; '
                      f'src: url(data:font/woff;base64,{b64(f"assets/fonts/{FACES[f][2]}.woff")}) format("woff"); }}' for f in used)
    fallback = {"hand": "cursive", "serif": "serif"}
    styles = "\n".join(f'.{f} {{ font-family: "{FACES[f][0]}", {fallback.get(f, "system-ui, sans-serif")}; font-weight: {FACES[f][1]}; }}' for f in used)
    ml, mr, mb = margin                          # transparent, so cards in a grid line up with full-width ones
    W, H = w + ml + mr, h + mb
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <style>
{faces}
{styles}
    </style>
    <linearGradient id="edge" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3A3A39"/><stop offset="1" stop-color="#232323"/></linearGradient>
    {defs}
  </defs>
  <g transform="translate({ml}, 0)">
  {body}
  </g>
</svg>
'''


def card(w, h, b, margin=(0, 0, 0)):
    return svg(w, h, "\n  ".join([sheet(0, 0, w, h), *b]), margin)


# ------------------------------------------------------------------ banner

def banner():
    """The desktop in short: the clock card, the brush with the signature where the portrait is, and the rows."""
    W, H = 1200, 300
    x, w = 24, 384
    m = x + w / 2
    role, *fields = C.ROLE.split(" · ")
    b = [f'<rect width="{W}" height="{H}" rx="27" fill="{PAPER}"/>',
         sheet(x, 24, w, 252),
         caps(m, 66, role, 13, INK, 0.46, anchor="middle"),
         text(m, 127, "Ganesh Angadi", 49, face="clock", anchor="middle"),
         rule(x + 34, 156, x + w - 34),
         text(m, 182.5, " - ".join(["Linux", *fields]), 16, INK, spacing=0.1, anchor="middle"),
         rule(x + 34, 199, x + w - 34),
         *(text(m, 226 + i * 21, l, 13, WEEKDAY, anchor="middle") for i, l in enumerate(wrap(C.LEDE, w - 60, 13)))]
    b += [f'<image x="416" y="10" width="424" height="280" preserveAspectRatio="none" xlink:href="data:image/webp;base64,{b64("assets/ivory-brush.webp")}"/>',
          text(622, 184, "Ganesh", 146, face="hand", anchor="middle")]
    rows = [("hammer", "Building", C.BUILDING), ("code", "Mostly", C.LANGS_SHORT), ("marker", "From", C.CITY)]
    for i, (icon, label, value) in enumerate(rows):
        b.append(pill(848, 24 + i * 92, 328, 68, icon, label, value, strong=i == 0))
    return svg(W, H, "\n  ".join(b))


# ------------------------------------------------------------------ section headers

HEAD_ICONS = ["account", "shieldlock", "briefcase", "folder", "layers", "pen", "github", "mail"]


def header(index, cmd, title):
    W, H = 1000, 64
    b = [f'<rect width="{W}" height="{H}" rx="32" fill="url(#edge)"/><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="31" fill="{CARD}"/>',
         disc(32, 32, 23, HEAD_ICONS[int(index) - 1], ink=True),
         text(72, 39, title, 20, INK, "semibold"),
         text(W - 32, 37, cmd, 13, MUTED, anchor="end")]
    return svg(W, H, "\n  ".join(b))


# ------------------------------------------------------------------ Fortis

FEATURE_ICONS = ["lock", "fingerprint", "key", "laptop", "webcam", "cloudup"]


def fortis():
    F, W, P = C.FORTIS, 1000, 44
    b = [caps(P, P + 8, F["kicker"]),
         text(W - P, P + 8, F["repo"], 12, MUTED, anchor="end"), text(W - P, P + 28, F["size"], 12, MUTED, anchor="end"),
         text(P - 2, P + 66, F["title"], 46, face="clock")]
    y = P + 102
    ll = wrap(F["lede"], W - 2 * P, 14.5)
    b.append(lines(P, y, ll, 14.5, LABEL, 24))
    y += 24 * (len(ll) - 1) + 30

    # three nodes; the one that is "on" is ink, like everything that is on in Ivory
    ws, nh = [262, 262, 220], 88
    gap = (W - 2 * P - sum(ws)) / 2
    x = P
    for i, (name, sub) in enumerate(F["nodes"]):
        hub = i == 1
        b.append(f'<rect x="{x:g}" y="{y}" width="{ws[i]}" height="{nh}" rx="20" fill="{INK if hub else RAISED}"/>')
        b.append(text(x + 20, y + 31, name, 15, ON_INK if hub else INK, "semibold"))
        b.append(lines(x + 20, y + 53, wrap(sub, ws[i] - 36, 11.5)[:2], 11.5, "#4C4B49" if hub else MUTED, 17))
        if i < 2:
            x1, x2, mid = x + ws[i] + 10, x + ws[i] + gap - 10, y + nh / 2
            b.append(f'<line x1="{x1:g}" y1="{mid}" x2="{x2:g}" y2="{mid}" stroke="{WEEKDAY}" stroke-width="2" stroke-linecap="round" stroke-dasharray="0.1 7">'
                     f'<animate attributeName="stroke-dashoffset" values="14.2;0" dur="1.6s" repeatCount="indefinite"/></line>')
            b.append(text((x1 + x2) / 2, mid - 12, F["links"][i], 10.5, MUTED, anchor="middle"))
        x += ws[i] + gap
    y += nh + 44

    cgap = 40
    colw, row_h = (W - 2 * P - cgap) / 2, 80
    for i, (t, d) in enumerate(F["features"]):
        x, yy = P + (i % 2) * (colw + cgap), y + (i // 2) * row_h
        b.append(disc(x + 21, yy + 10, 21, FEATURE_ICONS[i]))
        b.append(text(x + 58, yy, t, 14.5, INK, "semibold"))
        b.append(lines(x + 58, yy + 21, wrap(d, colw - 60, 12)[:2], 12, MUTED, 18))
    y += 3 * row_h + 2
    b += [rule(P, y - 14, W - P), caps(P, y + 18, "Only these primitives")]
    c, bottom = chips(P, y + 34, F["primitives"], 12, gap=10)
    return card(W, bottom + P - 8, b + [c])


# ------------------------------------------------------------------ experience

def experience():
    W, X = 1000, 88
    b, y = [], 60
    for i, (badge, title, org, desc, tags, quote) in enumerate(C.EXPERIENCE):
        top = y
        bw = round(width(badge, 10.5, "semibold", 0.12) + 24)
        on = i < 2
        b.append(f'<rect x="{X}" y="{y - 17}" width="{bw}" height="24" rx="12" fill="{INK if on else RAISED}"/>'
                 + text(X + bw / 2, y - 1.2, badge, 10.5, ON_INK if on else LABEL, "semibold", 0.12, "middle"))
        b.append(text(X + bw + 14, y - 0.6, org, 12.5, MUTED))
        y += 36
        b.append(text(X, y, title, 18, INK, "semibold"))
        y += 27
        ll = wrap(desc, W - X - 48, 13)
        b.append(lines(X, y, ll, 13, LABEL, 21))
        y += 21 * (len(ll) - 1) + 24
        if quote:
            ql = wrap(f"“{quote[0]}”", W - X - 100, 18, "serif")
            h = len(ql) * 26 + 54
            b.append(f'<rect x="{X}" y="{y - 4}" width="{W - X - 44}" height="{h}" rx="20" fill="{RAISED}"/>')
            b.append(lines(X + 24, y + 28, ql, 18, INK, 26, "serif"))
            b.append(text(X + 24, y + 28 + len(ql) * 26, quote[1], 12, MUTED))
            y += h + 14
        c, y2 = chips(X, y, tags, 11.5)
        b.append(c)
        y = y2 + 60
        b.append(disc(46, top - 2, 19, ["briefcase", "trophy", "brain"][i]))
        if i < len(C.EXPERIENCE) - 1:
            b.append(f'<rect x="45.2" y="{top + 27}" width="1.6" height="{y - top - 58}" rx="0.8" fill="{RULE}"/>')
    return card(W, y - 20, b)


# ------------------------------------------------------------------ projects

PROJECT_ICONS = {"frost": "palette", "fortisos": "layers", "fortis-tools": "console", "mysurubus": "bus", "mechkeys": "keyboard",
                 "devcard": "card", "fortis-observe": "eye", "fortis-ci": "graph"}


def project(key, name, status, state, tagline, points, stack, side="L"):
    W, H = 480, 262
    sw = round(width(status, 11, "semibold") + 24)
    done = state == "done"
    b = [disc(50, 50, 22, PROJECT_ICONS[key]),
         text(86, 60, name, 28, face="clock"),
         f'<rect x="{W - 28 - sw}" y="37" width="{sw}" height="25" rx="12.5" fill="{INK if done else RAISED}"/>'
         + text(W - 28 - sw / 2, 53.6, status, 11, ON_INK if done else LABEL, "semibold", anchor="middle")]
    tl = wrap(tagline, W - 56, 13.5)[:2]
    b.append(lines(28, 104, tl, 13.5, LABEL, 20))
    y = 104 + 20 * (len(tl) - 1) + 28
    for p in points:
        b.append(f'<circle cx="31" cy="{y - 4}" r="2" fill="{MUTED}"/>' + text(42, y, p, 12, MUTED))
        y += 20
    c, _ = chips(28, H - 52, stack, 11.5)
    gut = 8
    return card(W, H, b + [c], (0, gut, 2 * gut) if side == "L" else (gut, 0, 2 * gut))


# ------------------------------------------------------------------ stack

STACK_ICONS = ["shieldlock", "cloud", "rocket", "server", "phone", "code"]


def stack():
    W = 1000
    b, y = [], 40
    for i, (label, items) in enumerate(C.STACK):
        if i:
            b.append(rule(44, y - 14, W - 44))
        c, bot = chips(286, y + 4, items, 12, max_w=W - 330, ink=label == "LANGUAGES")
        b += [disc(63, y + 17, 18, STACK_ICONS[i]), caps(94, y + 21, label, 10.5, spacing=0.16), c]
        y = max(bot, y + 34) + 30
    return card(W, y - 2, b)


# ------------------------------------------------------------------ footer

def footer():
    W, H, F = 1000, 256, C.FOOTER
    sw = width(F["status"], 13, "semibold") + 44
    b = [text(W / 2, 86, F["title"], 68, face="hand", anchor="middle"),
         text(W / 2, 142, F["line"], 14.5, LABEL, anchor="middle"),
         f'<rect x="{W / 2 - sw / 2:g}" y="164" width="{sw:g}" height="34" rx="17" fill="{INK}"/>',
         text(W / 2, 185.8, F["status"], 13, ON_INK, "semibold", anchor="middle"),
         text(W / 2, 225, F["note"], 12, MUTED, anchor="middle")]
    return card(W, H, b)


# ------------------------------------------------------------------ the desktop: uptime, rows, numbers, specs

ROW_ICONS = ["pulse", "chip", "disk", "phone", "sync", "docker", "cloud"]


def terminal(uptime, stats):
    years, months, days, hours, minutes, _ = uptime
    W, H = 960, 540
    b = [f'<rect width="{W}" height="{H}" rx="27" fill="{PAPER}"/>']

    # the clock card, telling my uptime
    x, w = 20, 300
    m = x + w / 2
    b += [sheet(x, 20, w, 264), caps(m, 54, "Uptime", 12.5, INK, 0.51, anchor="middle"),
          text(m, 121, f"{years}y {months}m", 76, face="clock", anchor="middle"),
          rule(x + 34, 147, x + w - 34),
          text(m, 170.5, f"{days} d - {hours} h - {minutes} min", 14.5, INK, spacing=0.08, anchor="middle"),
          rule(x + 34, 184, x + w - 34),
          text(m, 242, "Ganesh", 72, face="hand", anchor="middle"),
          caps(m, 266, "Systems engineer", 9.5, INK, 0.5, anchor="middle")]

    tiles = [("Commits", stats["commits"]), ("Stars", stats["stars"]), ("Repos", stats["repos"]), ("Followers", stats["followers"])]
    for i, (label, value) in enumerate(tiles):
        tx, ty = x + (i % 2) * 156, 300 + (i // 2) * 116
        b += [sheet(tx, ty, 144, 104, 24), text(tx + 20, ty + 56, f"{value:,}", 38, face="clock"), text(tx + 20, ty + 80, label, 12.5, MUTED)]

    x, w = 336, 296
    for i, (label, value) in enumerate(C.STATUS + C.INFRA):
        b.append(pill(x, 20 + i * 74, w, 56, ROW_ICONS[i], label, value, strong=i in (0, 4, 5, 6)))

    x, w = 648, 292
    b += [sheet(x, 20, w, 500), caps(x + 26, 56, "ganesh@ivory", 12, INK, 0.3)]
    up = f"{years}y {months}m {days}d {hours}h {minutes}m"
    rows = [(k, v.format(theme="Ivory", uptime=up)) for k, v in C.SPECS if k != "Uptime"]
    for i, (k, v) in enumerate(rows):
        y = 92 + i * 54
        b += [text(x + 26, y, k, 11.5, MUTED), text(x + 26, y + 20, v, 13, LABEL)]
        if i < len(rows) - 1:
            b.append(rule(x + 26, y + 33, x + w - 26))
    return svg(W, H, "\n  ".join(b))


# ------------------------------------------------------------------ what build.py asks for

def cards():
    out = {"banner.svg": banner(), "fortis.svg": fortis(), "experience.svg": experience(), "stack.svg": stack(), "footer.svg": footer()}
    out |= {f"head-{h[0]}.svg": header(*h) for h in C.HEADERS}
    out |= {f"project-{p[0]}.svg": project(*p, side="LR"[i % 2]) for i, p in enumerate(C.PROJECTS)}
    return out


SHADES = ["#F4F1EA", "#C4C0B8", "#97938C", "#6E6B66", "#4C4B49", "#363533"]


def graph(svg):
    """The 3D graph's languages in shades of ivory, the biggest one brightest."""
    langs = list(dict.fromkeys(re.findall(r'fill="(#[0-9A-Fa-f]{6})" class="stroke-bg"', svg)))
    new = {c: SHADES[min(i, len(SHADES) - 1)] for i, c in enumerate(langs)}
    return re.sub(r'(fill(?:="|: ))(#[0-9A-Fa-f]{6})(?=["; ]+(?:class="stroke-bg"|"? ?class="stroke-bg"))', lambda m: m[1] + new.get(m[2], m[2]), svg)


README = {                                   # the {{words}} in README.template.md
    "badge": "F4F1EA", "badge_logo": "F4F1EA", "views": "4C4B49", "label": "1C1C1C", "logo": "F4F1EA",
    "bg": "1C1C1C", "title": "F4F1EA", "text": "E2DED6", "border": "2E2E2E",
    "terminal_alt": "ganesh@ivory: uptime, status, specs and GitHub numbers, updated every six hours",
    "graph_alt": "3D contribution graph in ivory",
    "dressed": "On the side I make my own KDE themes:\n[Frost](https://github.com/ganeshak11/frost) and Ivory, which this page is dressed in.",
}
