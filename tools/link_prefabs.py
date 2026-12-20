"""Link every prefab name in the manual to the section of contents.md that describes it, and every
"Irise > …" menu to its section of editor.md. Run it again after adding prefabs or pages; it skips what is linked.
A prefab is described in the first section of contents.md that names it without a link. Sets go to sets.md.
usage: python -X utf8 tools/link_prefabs.py          (links all pages)
       python -X utf8 tools/link_prefabs.py --check  (fails when a prefab or menu name is not a link)"""
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
PAGES = ["index.md", "purpose.md", "avatar.md", "gettingstart.md", "sets.md", "howtoplay.md", "play-en.md", "contents.md",
         "editor.md", "faq.md", "limitations.md", "glossary.md", "changelog.md"]
SETS = {"IGP_SetBar": "set-bar", "IGP_SetCafe": "set-cafe", "IGP_SetParty": "set-party",
        "IGP_SetIzakaya": "set-izakaya", "IGP_SetHome": "set-home", "IGP_SetGathering": "set-gathering"}
MENUS = [("テーブルコライダー", "editor.md#table"), ("Set Up Table Colliders", "editor.md#table"),
         ("リスポーン設定", "editor.md#respawn"), ("Respawn", "editor.md#respawn"),
         ("ワールド配置 >", "editor.md#placement"), ("World Placement >", "editor.md#placement"),
         ("器と小物 >", "editor.md#vessels"), ("飲み物とカクテル >", "editor.md#original-cocktail"),
         ("アバター >", "avatar.md#set"), ("Language", "gettingstart.md#install")]
NAME = r"(?<![A-Za-z])(IGP_[A-Za-z0-9_]+|HotPitcher|Kyusu|Yunomi)"
TOKEN = re.compile(r"(\*\*|`)?((?:[A-Za-z_]+/)*" + NAME + r"(?:\.prefab)?)(\*\*|`)?")  # folders like _Parts/ too
LINK = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\([^)]*\)|<[^>]+>")
MENU = re.compile(r"(?<!\[)\*\*(Irise >[^*\]]*)\*\*")


def sections(text):
    sec = None
    for line in text.split("\n"):
        h = re.match(r"^#+ .*\{ #([\w-]+) \}", line)
        if h:
            sec = h.group(1)
        yield sec, line


def anchors():
    found = {}
    for sec, line in sections((DOCS / "contents.md").read_text(encoding="utf-8")):
        if sec and not line.startswith("#"):
            for n in re.findall(NAME, LINK.sub("", line)):
                found.setdefault(n, sec)
    return found


def target(name, page, sec, found):
    if name in SETS:
        return ("" if page == "sets.md" else "sets.md") + "#" + SETS[name]
    a = found.get(name)
    if not a or (page == "contents.md" and a == sec):
        return None
    return ("" if page == "contents.md" else "contents.md") + "#" + a


def link_text(seg, page, sec, found):
    def prefab(m):
        open_, text, name, close = m.groups()
        t = target(name, page, sec, found)
        if not t or (open_ and open_ != close):
            return m.group(0)
        if open_ == "`":
            return "[`%s`](%s)" % (text, t)
        if open_ == "**":
            return "**[%s](%s)**" % (text, t)
        return "[%s](%s)%s" % (text, t, close or "")

    def menu(m):
        if page == "editor.md":
            return m.group(0)
        t = next((v for k, v in MENUS if k in m.group(1)), None)
        return "**[%s](%s)**" % (m.group(1), t) if t and not t.startswith(page + "#") else m.group(0)
    return MENU.sub(menu, TOKEN.sub(prefab, seg))


def link_line(line, page, sec, found):
    out, last = [], 0
    for m in LINK.finditer(line):
        out += [link_text(line[last:m.start()], page, sec, found), m.group(0)]
        last = m.end()
    return "".join(out + [link_text(line[last:], page, sec, found)])


found, unlinked = anchors(), []
for page in PAGES:
    p = DOCS / page
    raw = p.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    lines, fence = raw.replace("\r\n", "\n").split("\n"), False
    for i, (sec, line) in enumerate(sections("\n".join(lines))):
        if line.startswith("```"):
            fence = not fence
        if fence or line.startswith("#"):
            continue
        new = link_line(line, page, sec, found)
        if new != line:
            unlinked.append("%s:%d" % (page, i + 1))
            lines[i] = new
    if "--check" not in sys.argv:
        p.write_bytes(nl.join(lines).encode("utf-8"))
print(len(found), "prefab names;", len(unlinked), "lines", "to link" if "--check" in sys.argv else "linked", unlinked[:10])
if "--check" in sys.argv and unlinked:
    sys.exit(1)
