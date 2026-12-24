"""Make docs/gallery.md: one photo per kind of thing. Every spec section of contents.md is in exactly one entry
(or in NOT_PHOTO), and every section of an entry is a link under its photo. Fails when contents.md gains a section.
usage: python -X utf8 tools/make_gallery.py"""
import re
from pathlib import Path

G = [
    ("作業台と片付け", [
        ("レシピ本", "item-book.webp", ["book"]),
        ("バーマット", "item-mat.webp", ["mat"]),
        ("ゴミ箱", "item-bins.webp", ["bins"]),
    ]),
    ("グラスと器", [
        ("グラスと器", "item-glasses.webp", ["glasses"]),
        ("シャンパンタワー", "item-tower.webp", ["tower"]),
    ]),
    ("瓶・缶・ピッチャー・ポット", [
        ("ビール・ワイン・日本酒の瓶", "item-beer-wine.webp", ["beer", "generated-wine"]),
        ("缶", "item-cans.webp", ["cans"]),
        ("蒸留酒・リキュール・ベルモットの瓶", "item-spirits.webp", ["spirits", "liqueurs", "fortified"]),
        ("割り材・果汁・ビターズ・シロップの瓶", "item-juices.webp", ["juices", "syrups", "generated-juice"]),
        ("風味を加える瓶", "item-essences.webp", ["essences"]),
        ("ピッチャー", "item-pitchers.webp", ["pitchers"]),
        ("急須とティーポット", "item-teaset.webp", ["teapots"]),
    ]),
    ("ディスペンサー", [
        ("ビアタップ", "item-taps.webp", ["taps"]),
        ("壁付けディスペンサー", "item-dispenser.webp", ["dispenser"]),
    ]),
    ("氷・果物・飾り", [
        ("氷のバケツ", "item-ice-buckets.webp", ["round-ice", "ice-buckets"]),
        ("アイストング", "item-tongs.webp", ["tongs"]),
        ("アイスピック", "item-ice-pick.webp", ["pick"]),
        ("果物とミント", "item-garnishes.webp", ["garnishes", "fruit-models"]),
        ("果物のトレー", "item-trays.webp", ["trays"]),
        ("フルーツ盛り合わせの皿", "item-fruit-plate.webp", ["fruit-plate"]),
        ("ソフトクリームとアイス", "item-ice-cream.webp", ["ice-cream"]),
    ]),
    ("調製・仕上げの道具", [
        ("ジガー", "item-jigger.webp", ["jigger"]),
        ("計量カップ", "item-measuring-cup.webp", ["measuring-cup"]),
        ("シェーカー", "item-shakers.webp", ["shaker", "shaker-parts", "cobbler", "cobbler-body"]),
        ("バースプーン", "item-bar-spoon.webp", ["spoon"]),
        ("スプーンとお玉", "item-scoops.webp", ["scoops"]),
        ("ミニ泡立て器", "item-whisk.webp", ["whisk"]),
        ("カクテルストレーナー", "item-strainer.webp", ["strainer"]),
        ("茶こし", "item-tea-strainer.webp", ["sieve"]),
        ("ペストル", "item-pestle.webp", ["pestle"]),
        ("ピンセット・箸・フォーク", "item-pickers.webp", ["tweezers"]),
        ("ストロー", "item-straws.webp", ["straws"]),
        ("バーナー", "item-burner.webp", ["burner"]),
        ("冷却エリアと加熱エリア", "item-plates.webp", ["plates"]),
        ("粉の振り出し容器", "item-powders.webp", ["powders"]),
        ("粉を入れたシャーレ", "item-dish.webp", ["dishes"]),
        ("模様のスプレー", "item-spray.webp", ["surface-patterns"]),
    ]),
    ("提供・記録・計測", [
        ("ドリンクカード", "item-cards.webp", ["card", "author-cards"]),
        ("配膳トレー", "item-tray.webp", ["serving-tray"]),
        ("味センサー", "item-sensor.webp", ["sensor"]),
    ]),
]
# spec sections that are not a thing to find by its look
NOT_PHOTO = {"surfaces", "respawn", "nameplate", "allinone", "components", "liquid-presets", "flavour-components", "coating-models", "prefab-components"}

D = Path(__file__).resolve().parent.parent / "docs"
titles = {i: h.strip() for h, i in re.findall(r"^#+ (.*?)\s*\{ #([\w-]+) \}", (D / "contents.md").read_text(encoding="utf-8"), re.M)}
spec = list(titles)
used = [a for _, items in G for _, _, ids in items for a in ids]
assert len(used) == len(set(used)), "an id in two entries"
missing = [a for a in spec if a not in used and a not in NOT_PHOTO]
extra = [a for a in used if a not in spec]
assert not missing and not extra, (missing, extra)

out = ["# 写真から道具を探す", "", "写真か名前を押すと、その物の仕様に移ります。セットごとの中身は[セットを選ぶ](sets.md)にあります。", ""]
for head, items in G:
    out += ["## " + head, "", '<div class="photo-index"></div>', ""]
    for name, photo, ids in items:
        names = " · ".join("**[%s](contents.md#%s)**" % (titles[i], i) for i in ids)  # every section of the entry is reachable
        out.append("- [![%s](photos/%s)](contents.md#%s)%s" % (name, photo, ids[0], names))
    out.append("")
(D / "gallery.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
print(len(used), "spec sections in", sum(len(i) for _, i in G), "entries; not photographed:", sorted(NOT_PHOTO & set(spec)))
