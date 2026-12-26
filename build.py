#!/usr/bin/env python3
"""Builds the profile in both themes and puts one of them on.

  python3 build.py all             every card of both themes, and README.md
  python3 build.py terminal        the terminal card of both themes, with fresh numbers from GitHub
  python3 build.py graph           Ivory's 3D graph without the language colours, after it was drawn
  python3 build.py readme          README.md, from README.template.md and the theme in the file `theme`
  python3 build.py switch ivory    put a theme on: writes `theme` and README.md, nothing else

The words are in content.py and README.template.md; the looks are in frost.py and ivory.py.
Pushing is enough to rebuild: GitHub runs `all` and `terminal` itself (.github/workflows/update-profile.yml).
"""
import datetime
import re
import sys
from pathlib import Path

import frost
import ivory

HERE = Path(__file__).resolve().parent
THEMES = {"frost": frost, "ivory": ivory}
NOTE = "<!-- Made by build.py from README.template.md: edit that one, changes here are overwritten. -->\n"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return
    path.write_text(text, encoding="utf-8")
    print(f"{path.relative_to(HERE)}  {len(text) // 1024} KiB")


def cards():
    for name, look in THEMES.items():
        for file, svg in look.cards().items():
            write(HERE / "themes" / name / file, svg)


def terminal():
    import stats
    numbers = stats.fetch_github_stats("ganeshak11")
    if numbers is None:
        print("GitHub didn't answer in full: the terminal cards keep their last numbers.")
        return
    uptime = stats.get_uptime(stats.BIRTHDATE, datetime.datetime.now(datetime.timezone.utc))
    for name, look in THEMES.items():
        write(HERE / "themes" / name / "terminal.svg", look.terminal(uptime, numbers))


def graph():
    path = HERE / "profile-3d-contrib" / "profile-ivory.svg"
    write(path, ivory.graph(path.read_text(encoding="utf-8")))


def readme():
    name = (HERE / "theme").read_text().strip()
    if name not in THEMES:
        sys.exit(f"The file `theme` says {name!r}; it can be: {', '.join(THEMES)}")
    words = {"theme": name, "dir": f"themes/{name}", **THEMES[name].README}
    text = (HERE / "README.template.md").read_text(encoding="utf-8")
    write(HERE / "README.md", NOTE + re.sub(r"\{\{(\w+)\}\}", lambda m: words[m[1]], text))


def main():
    match sys.argv[1:]:
        case ["all"]:
            cards()
            readme()
        case ["terminal"]:
            terminal()
        case ["graph"]:
            graph()
        case ["readme"]:
            readme()
        case ["switch", name] if name in THEMES:
            write(HERE / "theme", name + "\n")
            readme()
        case _:
            sys.exit(__doc__)


if __name__ == "__main__":
    main()
