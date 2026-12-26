"""The Frost look: dark glass in Frost red. The words are in content.py; build.py writes the files."""
import content as C
from frost_svg import (BG, DIM, FG, HOT, OK, RED, SOFT, STYLE, TEXT, b64, card, chip_w, chips, esc,
                       font_faces, text_lines, wrap)

# ------------------------------------------------------------------ banner

def bars(x0, y0, n=5, w=3, gap=3, h=14):
    out = []
    for i in range(n):
        lo, hi = 3 + (i * 5) % 4, h - (i * 3) % 6
        dur = 0.7 + 0.13 * i
        vals = f"{lo};{hi};{lo + 2};{hi - 3};{lo}"
        ys = ";".join(str(y0 + h - int(v)) for v in vals.split(";"))
        out.append(
            f'<rect x="{x0 + i * (w + gap)}" y="{y0 + h - lo}" width="{w}" height="{lo}" rx="1.5" fill="{RED}">'
            f'<animate attributeName="height" values="{vals}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{ys}" dur="{dur:.2f}s" repeatCount="indefinite"/></rect>')
    return "".join(out)


def banner():
    W, H = 1200, 300
    pill = f"building {C.BUILDING}"
    pw = int(len(pill) * 7.8) + 96
    chip_svg, _ = chips(60, 232, [C.CITY, C.SITE, C.LANGS_SHORT], size=12.5)
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <style>
{font_faces()}
{STYLE}
    </style>
    <clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>
    <linearGradient id="shade" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0" stop-color="#050507" stop-opacity="0.92"/>
      <stop offset="0.45" stop-color="#050507" stop-opacity="0.55"/>
      <stop offset="0.72" stop-color="#050507" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" x2="0" y1="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.16"/><stop offset="1" stop-color="#ffffff" stop-opacity="0.04"/>
    </linearGradient>
  </defs>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" fill="#050507"/>
    <image x="-100" y="-50" width="1600" height="400" preserveAspectRatio="xMidYMid slice"
      xlink:href="data:image/jpeg;base64,{b64("assets/nebula-strip.jpg")}"/>
    <rect width="{W}" height="{H}" fill="url(#shade)"/>
    <g transform="translate({(W - pw) // 2}, 14)">
      <rect width="{pw}" height="34" rx="17" fill="#000"/>
      <rect x="0.5" y="0.5" width="{pw - 1}" height="33" rx="16.5" fill="none" stroke="#fff" stroke-opacity="0.08"/>
      <circle cx="19" cy="17" r="5" fill="{RED}"><animate attributeName="opacity" values="1;0.35;1" dur="2s" repeatCount="indefinite"/></circle>
      <text x="33" y="22" class="mono" font-size="13" font-weight="500" fill="{FG}">{pill}</text>
      {bars(pw - 44, 10)}
    </g>
    <text x="56" y="140" class="script" font-size="68" fill="{FG}">Ganesh Angadi</text>
    <text x="60" y="176" class="mono" font-size="15" font-weight="500" letter-spacing="4" fill="{RED}">{C.ROLE.upper()}</text>
    <text x="60" y="206" class="mono" font-size="14" fill="{SOFT}">{C.LEDE}</text>
    {chip_svg}
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="21.5" fill="none" stroke="url(#edge)"/>
</svg>
'''


# ------------------------------------------------------------------ section headers

def header(index, cmd, title):
    W, H = 1000, 64
    body = f'''
  <circle cx="30" cy="32" r="5" fill="{RED}"/>
  <text x="48" y="37" class="mono" font-size="13" fill="{DIM}">{index} <tspan fill="{RED}">$</tspan> {esc(cmd)}</text>
  <text x="{48 + len(f"{index} $ {cmd}") * 7.8 + 22:.0f}" y="42" class="script" font-size="30" fill="{FG}">{esc(title)}</text>
  <line x1="{W - 300}" y1="32" x2="{W - 30}" y2="32" stroke="url(#fade)" stroke-width="1.5"/>'''
    fade = (f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{RED}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{RED}" stop-opacity="0.7"/></linearGradient>')
    return card(W, H, body, glow=(1.0, 0.5), rx=16, extra_defs=fade)


# ------------------------------------------------------------------ Fortis

def fortis():
    F = C.FORTIS
    W, P = 1000, 44                       # width, padding on every side
    b = []
    b.append(f'<text x="{P}" y="{P + 6}" class="cap">{F["kicker"].upper()}</text>')
    b.append(f'<text x="{W - P}" y="{P + 6}" class="mono" font-size="12" fill="{DIM}" text-anchor="end">{F["repo"]}</text>')
    b.append(f'<text x="{W - P}" y="{P + 26}" class="mono" font-size="12" fill="{DIM}" text-anchor="end">{F["size"]}</text>')
    b.append(f'<text x="{P}" y="{P + 62}" class="script" font-size="44" fill="{FG}">{F["title"]}</text>')
    ll = wrap(F["lede"], W - 2 * P, 14)
    y = P + 106
    b.append(text_lines(P, y, ll, 14, SOFT, lh=23))
    y += 23 * (len(ll) - 1) + 32

    # architecture band: three nodes, equal gaps, inset from the band like the band is from the card
    band_h, inset, node_h = 124, 22, 80
    b.append(f'<rect x="{P}" y="{y}" width="{W - 2 * P}" height="{band_h}" rx="18" fill="#fff" fill-opacity="0.03" stroke="#fff" stroke-opacity="0.07"/>')
    widths = [236, 244, 212]
    inner = W - 2 * P - 2 * inset
    gap = (inner - sum(widths)) // 2
    xs = [P + inset, P + inset + widths[0] + gap, P + inset + widths[0] + widths[1] + 2 * gap]
    ny = y + (band_h - node_h) // 2

    def node(x, w, name, sub, hub=False):
        stroke = f'stroke="{RED}" stroke-opacity="0.8"' if hub else 'stroke="#fff" stroke-opacity="0.12"'
        fill = f'fill="{RED}" fill-opacity="0.12"' if hub else 'fill="#fff" fill-opacity="0.04"'
        sub_l = wrap(sub, w - 36, 11)[:2]
        return (f'<rect x="{x}" y="{ny}" width="{w}" height="{node_h}" rx="14" {fill} {stroke}/>'
                f'<text x="{x + 18}" y="{ny + 30}" class="mono" font-size="14" font-weight="500" fill="{FG}">{esc(name)}</text>'
                + text_lines(x + 18, ny + 52, sub_l, 11, DIM, lh=16))

    for i, (name, sub) in enumerate(F["nodes"]):
        b.append(node(xs[i], widths[i], name, sub, hub=i == 1))
    mid = ny + node_h // 2
    for (x1, x2), lab in (((xs[0] + widths[0], xs[1]), F["links"][0]), ((xs[1] + widths[1], xs[2]), F["links"][1])):
        b.append(f'<line x1="{x1 + 8}" y1="{mid}" x2="{x2 - 8}" y2="{mid}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="4 5">'
                 f'<animate attributeName="stroke-dashoffset" values="18;0" dur="1.2s" repeatCount="indefinite"/></line>')
        b.append(f'<text x="{(x1 + x2) // 2}" y="{mid - 10}" class="mono" font-size="10" fill="{DIM}" text-anchor="middle">{lab}</text>')
    y += band_h + 44

    cgap = 40
    colw = (W - 2 * P - cgap) // 2
    row_h = 84
    for i, (t, d) in enumerate(F["features"]):
        x = P + (i % 2) * (colw + cgap)
        yy = y + (i // 2) * row_h
        b.append(f'<rect x="{x}" y="{yy - 15}" width="3" height="56" rx="1.5" fill="{RED}"/>')
        b.append(f'<text x="{x + 18}" y="{yy}" class="mono" font-size="14" font-weight="500" fill="{FG}">{esc(t)}</text>')
        b.append(text_lines(x + 18, yy + 22, wrap(d, colw - 24, 12)[:2], 12, DIM, lh=18))
    y += 3 * row_h - 18 + 32

    b.append(f'<text x="{P}" y="{y}" class="cap">ONLY THESE PRIMITIVES</text>')
    c, bottom = chips(P, y + 14, F["primitives"], accent=True, gap=10)
    b.append(c)
    return card(W, bottom + P, "\n  ".join(b), glow=(0.95, 0.0), glow2=(0.0, 1.0))


# ------------------------------------------------------------------ experience

def experience():
    W = 1000
    items = C.EXPERIENCE
    b, y = [], 60
    for i, (badge, title, org, desc, tags, quote) in enumerate(items):
        top = y
        bw = chip_w(badge, 10.5) + len(badge)
        solid = i < 2
        b.append(f'<rect x="76" y="{y - 16}" width="{bw}" height="22" rx="11" fill="{RED}" fill-opacity="{0.9 if solid else 0.15}" stroke="{RED}" stroke-opacity="0.6"/>'
                 f'<text x="{76 + 11}" y="{y - 1}" class="mono" font-size="10.5" letter-spacing="1" font-weight="500" fill="{FG}">{badge}</text>')
        b.append(f'<text x="{76 + bw + 12}" y="{y - 0}" class="mono" font-size="12" fill="{DIM}">{esc(org)}</text>')
        y += 32
        b.append(f'<text x="76" y="{y}" class="mono" font-size="17" font-weight="500" fill="{FG}">{esc(title)}</text>')
        y += 26
        lines = wrap(desc, W - 120, 12.5)
        b.append(text_lines(76, y, lines, 12.5, SOFT, lh=19))
        y += 19 * (len(lines) - 1) + 22
        if quote:
            ql = wrap(f"“{quote[0]}”", W - 150, 15)
            b.append(f'<rect x="76" y="{y}" width="3" height="{len(ql) * 22 + 22}" rx="1.5" fill="{RED}"/>')
            b.append(f'<text x="94" y="{y + 18}" class="script" font-size="17" fill="{TEXT}">' +
                     "".join(f'<tspan x="94" dy="{0 if k == 0 else 22}">{esc(l)}</tspan>' for k, l in enumerate(ql)) + '</text>')
            b.append(f'<text x="94" y="{y + 18 + len(ql) * 22}" class="mono" font-size="11.5" fill="{DIM}">— {esc(quote[1])}</text>')
            y += len(ql) * 22 + 42
        c, y2 = chips(76, y, tags, size=11)
        b.append(c)
        y = y2 + 56
        # timeline
        b.append(f'<circle cx="44" cy="{top - 5}" r="7" fill="{BG}" stroke="{RED}" stroke-width="2"/>'
                 f'<circle cx="44" cy="{top - 5}" r="3" fill="{RED}"/>')
        if i < len(items) - 1:
            b.append(f'<line x1="44" y1="{top + 4}" x2="44" y2="{y - 30}" stroke="{RED}" stroke-opacity="0.35" stroke-width="1.5"/>')
    H = y - 12
    return card(W, H, "\n  ".join(b), glow=(1.0, 0.0))


# ------------------------------------------------------------------ projects

STATE = {"done": OK, "going": HOT, "hobby": RED}


def project(name, status, state, tagline, points, stack, side="L"):
    W, H = 480, 262
    b = [f'<circle cx="34" cy="36" r="4.5" fill="{STATE[state]}"/>',
         f'<text x="46" y="40" class="cap" fill="{DIM}">{esc(status.upper())}</text>',
         f'<text x="30" y="88" class="script" font-size="32" fill="{FG}">{esc(name)}</text>',
         text_lines(30, 118, wrap(tagline, W - 60, 13)[:2], 13, TEXT, lh=19)]
    y = 118 + 19 * (len(wrap(tagline, W - 60, 13)[:2]) - 1) + 28
    for p in points:
        b.append(f'<text x="30" y="{y}" class="mono" font-size="11.5" fill="{DIM}"><tspan fill="{RED}">›</tspan> {esc(p)}</text>')
        y += 19
    c, _ = chips(30, H - 54, stack, size=11)
    b.append(c)
    b.append(f'<text x="{W - 30}" y="42" class="mono" font-size="14" fill="{DIM}" text-anchor="end">↗</text>')
    gut = 8
    return card(W, H, "\n  ".join(b), glow=(1.0, 0.0), rx=18, margin=(0, gut, 2 * gut) if side == "L" else (gut, 0, 2 * gut))


# ------------------------------------------------------------------ stack

def stack():
    W = 1000
    b, y = [], 44
    for label, items in C.STACK:
        b.append(f'<text x="44" y="{y + 16}" class="cap">{esc(label)}</text>')
        c, bot = chips(254, y, items, size=12, max_w=W - 298, accent=(label == "LANGUAGES"))
        b.append(c)
        y = bot + 22
    return card(W, y + 22, "\n  ".join(b), glow=(0.0, 0.0))


# ------------------------------------------------------------------ footer

def footer():
    W, H = 1000, 236
    status = C.FOOTER["status"]
    sw = 14 + len(status) * 0.6 * 13           # dot + gap + text
    sx = (W - sw) / 2
    b = [f'<text x="{W // 2}" y="84" class="script" font-size="40" fill="{FG}" text-anchor="middle">{C.FOOTER["title"]}</text>',
         f'<text x="{W // 2}" y="118" class="mono" font-size="14" fill="{SOFT}" text-anchor="middle">{C.FOOTER["line"]}</text>',
         f'<circle cx="{sx + 5:.0f}" cy="164" r="5" fill="{OK}"><animate attributeName="opacity" values="1;0.4;1" dur="2.4s" repeatCount="indefinite"/></circle>',
         f'<text x="{sx + 18:.0f}" y="169" class="mono" font-size="13" fill="{TEXT}">{status}</text>',
         f'<text x="{W // 2}" y="198" class="mono" font-size="12" fill="{DIM}" text-anchor="middle">{C.FOOTER["note"]}</text>']
    return card(W, H, "\n  ".join(b), glow=(0.5, 1.1))


# ------------------------------------------------------------------ terminal

def terminal(uptime, stats):
    """The Frost terminal card: a dark glass window in Frost red, with the same fonts as the desktop."""
    years, months, days, hours, minutes, _ = uptime
    uptime_str = f"{years}y {months}m {days}d {hours}h {minutes}m"

    specs = [(k, v.format(theme="Frost", uptime=uptime_str)) for k, v in C.SPECS]
    rows = []
    for i, (key, val) in enumerate(specs):
        y = 132 + i * 24
        rows.append(f'<text x="500" y="{y}" class="mono key">{key}</text>'
                    f'<text x="612" y="{y}" class="mono val">{val}</text>')
    specs_block = "\n    ".join(rows)

    tiles = [("COMMITS", stats["commits"]), ("STARS", stats["stars"]),
             ("REPOS", stats["repos"]), ("FOLLOWERS", stats["followers"])]
    tile_svg = []
    for i, (label, value) in enumerate(tiles):
        x = 500 + i * 106
        tile_svg.append(
            f'<rect x="{x}" y="372" width="96" height="74" rx="14" class="glass"/>'
            f'<text x="{x + 14}" y="396" class="mono cap">{label}</text>'
            f'<text x="{x + 14}" y="428" class="mono big">{value:,}</text>')
    tiles_block = "\n    ".join(tile_svg)

    ascii_rows = [
        "  ██████╗  █████╗ ███╗   ██╗███████╗███████╗██╗  ██╗",
        " ██╔════╝ ██╔══██╗████╗  ██║██╔════╝██╔════╝██║  ██║",
        " ██║  ███╗███████║██╔██╗ ██║█████╗  ███████╗███████║",
        " ██║   ██║██╔══██║██║╚██╗██║██╔══╝  ╚════██║██╔══██║",
        " ╚██████╔╝██║  ██║██║ ╚████║███████╗███████║██║  ██║",
        "  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝  ╚═╝",
    ]
    ascii_block = "".join(f'<tspan x="44" dy="{0 if i == 0 else 14}">{r}</tspan>' for i, r in enumerate(ascii_rows))

    def kv(x, y, key, val, cls="val", dot=False):
        d = f'<circle cx="{x + 248}" cy="{y - 4}" r="3.5" fill="#F21D43"/>' if dot else ""
        return (f'<text x="{x}" y="{y}" class="mono key2">{key}</text>'
                f'<text x="{x + 360}" y="{y}" class="mono {cls}" text-anchor="end">{val}</text>{d}')

    status = "\n    ".join([
        kv(60, 252 + 24 * i, k, v, "val" if i else "hot") for i, (k, v) in enumerate(C.STATUS)
    ])
    infra = "\n    ".join([
        kv(60, 400 + 24 * i, k, v, "hot") for i, (k, v) in enumerate(C.INFRA)
    ])

    return f"""<svg width="100%" height="100%" viewBox="0 0 960 540" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <style>
{font_faces()}
      .mono  {{ font-family: "Frost Mono", "JetBrains Mono", ui-monospace, monospace; font-size: 13px; }}
      .ascii {{ font-family: "Frost Mono", "JetBrains Mono", ui-monospace, monospace; font-size: 11.5px; white-space: pre; font-weight: 500; }}
      .script {{ font-family: "Rufscript", cursive; }}
      .title {{ font-size: 13px; fill: #8a8a94; }}
      .key   {{ fill: #F21D43; font-weight: 500; }}
      .key2  {{ fill: #8a8a94; }}
      .val   {{ fill: #e8e8ee; }}
      .hot   {{ fill: #ff5a76; font-weight: 500; }}
      .cap   {{ font-size: 10px; letter-spacing: 2px; fill: #8a8a94; }}
      .big   {{ font-size: 22px; fill: #f4f4f6; font-weight: 500; }}
      .label {{ font-size: 10.5px; letter-spacing: 3px; fill: #8a8a94; }}
      .glass {{ fill: #ffffff; fill-opacity: 0.035; stroke: #ffffff; stroke-opacity: 0.08; }}
      .cursor {{ fill: #F21D43; animation: blink 1s step-end infinite; }}
      @keyframes blink {{ 50% {{ fill: transparent; }} }}
    </style>
    <radialGradient id="glowA" cx="0.88" cy="0.05" r="0.6">
      <stop offset="0" stop-color="#F21D43" stop-opacity="0.30"/>
      <stop offset="1" stop-color="#F21D43" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowB" cx="0.05" cy="1" r="0.55">
      <stop offset="0" stop-color="#F21D43" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#F21D43" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ink" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0" stop-color="#ff5a76"/>
      <stop offset="1" stop-color="#F21D43"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" x2="0" y1="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0.04"/>
    </linearGradient>
    <clipPath id="win"><rect x="8" y="8" width="944" height="524" rx="20"/></clipPath>
    <clipPath id="type-clip">
      <rect x="632" y="482" width="0" height="24">
        <animate attributeName="width" values="0.0;7.8;15.6;23.4;31.2;39.0;46.8;54.6;62.4;70.2;70.2" dur="4s" repeatCount="indefinite" keyTimes="0;0.04;0.08;0.12;0.16;0.2;0.24;0.28;0.32;0.36;1"/>
      </rect>
    </clipPath>
  </defs>

  <g clip-path="url(#win)">
    <rect x="8" y="8" width="944" height="524" fill="#0a0a0d"/>
    <rect x="8" y="8" width="944" height="524" fill="url(#glowA)"/>
    <rect x="8" y="8" width="944" height="524" fill="url(#glowB)"/>
    <rect x="8" y="8" width="944" height="40" fill="#ffffff" fill-opacity="0.03"/>
    <line x1="8" y1="48" x2="952" y2="48" stroke="#ffffff" stroke-opacity="0.07"/>
  </g>
  <rect x="8.5" y="8.5" width="943" height="523" rx="19.5" stroke="url(#edge)"/>

  <!-- title bar: Frost window buttons -->
  <circle cx="32" cy="28" r="6" fill="#F21D43"/>
  <circle cx="52" cy="28" r="6" fill="#ffffff" fill-opacity="0.14"/>
  <circle cx="72" cy="28" r="6" fill="#ffffff" fill-opacity="0.14"/>
  <text x="480" y="32" class="mono title" text-anchor="middle">ganesh@frost: ~</text>

  <!-- left: name and status cards -->
  <text x="44" y="92" class="ascii" fill="url(#ink)" xml:space="preserve">{ascii_block}</text>

  <rect x="40" y="208" width="400" height="136" rx="16" class="glass"/>
  <text x="60" y="230" class="mono label">SYSTEM</text>
    {status}

  <rect x="40" y="358" width="400" height="108" rx="16" class="glass"/>
  <text x="60" y="380" class="mono label">INFRASTRUCTURE</text>
    {infra}

  <text x="44" y="504" class="script" font-size="17" fill="#8a8a94">{C.MOTTO}</text>

  <!-- right: prompt, specs, metrics -->
  <text x="500" y="92" class="mono" font-size="15"><tspan class="key">ganesh</tspan><tspan fill="#8a8a94">@</tspan><tspan class="val" font-weight="500">frost</tspan></text>
  <line x1="500" y1="106" x2="920" y2="106" stroke="#ffffff" stroke-opacity="0.08"/>
    {specs_block}

  <text x="500" y="358" class="mono label">GITHUB</text>
    {tiles_block}

  <text x="500" y="500" class="mono"><tspan class="key">ganesh</tspan><tspan fill="#8a8a94">@</tspan><tspan class="val">frost</tspan><tspan fill="#8a8a94">:~$ </tspan></text>
  <text x="632" y="500" class="mono val" clip-path="url(#type-clip)">fastfetch</text>
  <rect x="632" y="489" width="8" height="15" rx="1" class="cursor">
    <animate attributeName="x" values="632.0;639.8;647.6;655.4;663.2;671.0;678.8;686.6;694.4;702.2;702.2" dur="4s" repeatCount="indefinite" keyTimes="0;0.04;0.08;0.12;0.16;0.2;0.24;0.28;0.32;0.36;1"/>
  </rect>
</svg>
"""


# ------------------------------------------------------------------ what build.py asks for

def cards():
    out = {"banner.svg": banner(), "fortis.svg": fortis(), "experience.svg": experience(), "stack.svg": stack(), "footer.svg": footer()}
    out |= {f"head-{h[0]}.svg": header(*h) for h in C.HEADERS}
    out |= {f"project-{key}.svg": project(*rest, side="LR"[i % 2]) for i, (key, *rest) in enumerate(C.PROJECTS)}
    return out


README = {                                   # the {{words}} in README.template.md
    "badge": "F21D43", "badge_logo": "white", "views": "F21D43", "label": "111114", "logo": "F21D43",
    "bg": "0A0A0D", "title": "F21D43", "text": "E8E8EE", "border": "26262C",
    "terminal_alt": "ganesh@frost: system, specs and GitHub numbers, updated every six hours",
    "graph_alt": "3D contribution graph in Frost red",
    "dressed": "On the side I made my own KDE theme,\n[Frost](https://github.com/ganeshak11/frost), which this page is dressed in.",
}
