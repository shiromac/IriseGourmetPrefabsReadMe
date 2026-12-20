"""Make docs/ReadMe.txt (the text version shipped in the zip) from the manual pages, so the two never drift apart.
usage: python -X utf8 tools/make_readme_txt.py"""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
SITE = "https://shiromac.github.io/IriseGourmetPrefabsReadMe/"
# every page of the nav, in its order, except those that only make sense with links or photos
SKIP = {"index.md", "purpose.md", "gallery.md", "CocktailRecipeSources.md"}
NAV = (DOCS.parent / "mkdocs.yml").read_text(encoding="utf-8")
PAGES = [p for p in re.findall(r":\s*([\w.-]+\.md)\s*$", NAV, re.M) if p not in SKIP]


def inline(s):
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)                                   # images
    s = re.sub(r"\[([^\]]*)\]\((https?://[^)]+)\)", r"\1（\2）", s)               # outside links keep the address
    s = re.sub(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\([^)]*\)", r"\1", s)               # links inside the manual: the text
    s = re.sub(r"\{[^}]*\}", "", s)                                                # attribute lists
    s = s.replace("<br>", " ")
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\*\*([^*。.]{1,40})\*\*", r"「\1」", s)                         # buttons and menus
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"(?<=[^\x00-\x7f]) 「|」 (?=[^\x00-\x7f])", lambda m: m.group(0).strip(), s)  # Japanese has no spaces around quotes
    return s.strip()


def page(text):
    out, header, title = [], None, None
    for line in text.replace("\r\n", "\n").split("\n"):
        if line.startswith("# ") and title is None:
            title = inline(line[2:]); continue
        if re.match(r"^#+ ", line):
            out += ["", "■ " + inline(line.lstrip("#")), ""]; header = None; continue
        if line.startswith("|"):
            cells = [inline(c) for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c.replace(" ", "")) for c in cells if c):
                continue
            if header is None:
                header = cells; continue
            out.append("　".join((h + "＝" if h else "") + c for h, c in zip(header, cells) if c)); continue
        header = None
        m = re.match(r'^!!! \w+(?: "(.*)")?', line)
        if m:
            out.append("◆ " + (m.group(1) or "")); continue
        if line.startswith("    ") and out and (out[-1].startswith("◆") or out[-1].startswith("  ")):
            out.append("  " + inline(line.strip())); continue
        if re.fullmatch(r"\s*\*[^*].*\*\s*", line):                                  # italic photo captions
            continue
        bare = re.sub(r"\[(?:[^\[\]]|\[[^\]]*\])*\]\((?!https?:)[^)]*\)", "", line)
        if "](" in line and not re.sub(r"[\s·・|,、]", "", re.sub(r"^\S*?　", "", bare)):  # a row of links to other pages
            continue
        s = inline(line)
        if s or (out and out[-1]):
            out.append(s if not re.match(r"^\s*[-*] ", line) else "- " + inline(re.sub(r"^\s*[-*] ", "", line)))
    while out and not out[-1]:
        out.pop()
    return title, re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip("\n")


index = (DOCS / "index.md").read_text(encoding="utf-8")
name = inline(index.split("\n", 1)[0][2:])
lead = inline(next(l for l in index.split("\n")[1:] if l.strip() and not l.startswith(("[", "#", "!"))))
chapters = [page((DOCS / p).read_text(encoding="utf-8")) for p in PAGES]
head = [name, "", lead, "", "写真付きの説明書は同梱の ReadMe/index.html で開けます。", SITE, "",
        "目次", "章番号を隅付き括弧で囲んで検索すると本文に移動できます。"]
head += ["%02d　%s" % (i + 1, t) for i, (t, _) in enumerate(chapters)]
body = ["", ""]
for i, (t, b) in enumerate(chapters):
    body += ["【%02d】 %s" % (i + 1, t), "", b, "", ""]
(DOCS / "ReadMe.txt").write_text("\n".join(head + body).rstrip("\n") + "\n", encoding="utf-8", newline="\r\n")
print("ReadMe.txt:", len(chapters), "chapters")
