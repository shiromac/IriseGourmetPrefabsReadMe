# 内容物 (Contents)

`IriseGourmetPrefabs.unitypackage` をインポートすると、`Assets/IriseGourmetPrefabs` フォルダができます。
シーンに置くプレハブは `Prefab` フォルダの中にあります。

## 全種類の見本 (ALLInOne) { #allinone }

`Assets/IriseGourmetPrefabs/ALLInOne.prefab` は、全種類を 1 つずつ並べた見本です。シーンに置いて Play を押すと、すべての物を試せます。

## Prefab フォルダ (Prefab Folder)

| フォルダ (Folder) | 中身 (Contents) |
| --- | --- |
| `Sets` | ワールドの用途ごとの一式 6 つ。[ワールドに合う一式](sets.md) をご覧ください |
| `Glasses` | グラス(カクテル、クープ、フルート、ロック、タンブラー、ワイン、酒、盃、ビールジョッキ、コップ、ショット)、白い皿、シャンパンタワー |
| `Bottles` | 瓶(蒸留酒、リキュール、ワイン、ビール、ジュース、シロップ、ビターズ、エッセンスなど) |
| `Pitchers` | ピッチャー(牛乳、オレンジジュース、炭酸水、紅茶、緑茶、コーヒー、クリーム、卵など) |
| `Cans` | 缶(ビール 4 種、コーラ、ジンジャーエール、炭酸水、エナジードリンク、アップルサイダー) |
| `Ice` | アイスバケツ(丸い氷、角氷、クラッシュアイス、空)、アイストング、アイスピック |
| `BarTools` | シェーカー、メジャーカップ、バースプーン、ストレーナー、茶こし、ペストル、ピンセット、ストロー、バーマット、バーナー、粉の振り出し容器、塩と砂糖の皿 |
| `Dispensers` | ビアタップ、樽のビアタップ、壁付けのディスペンサー |
| `Fruits` | 果物のバット(`Trays`)と、グラスに飾る果物・アイス(`Garnish`) |
| `Extras` | レシピブック、カクテルの名前の札、ドリンクカード、温める台・冷やす台、味センサー、ゴミ箱、テーブルの当たり判定 |
| `_Parts` | プレハブの部品(液体、香り、形のデータなど)。直接シーンに置く物ではありません |

## そのほかのフォルダ (Other Folders)

| フォルダ (Folder) | 中身 (Contents) |
| --- | --- |
| `Editor` | エディタ拡張。[エディタ拡張](editor.md) をご覧ください |
| `UdonProgramSources` | Udon のプログラム(UdonSharp) |
| `Shader` | 液体、グラス、炎などのシェーダー |
| `Material`, `Model`, `Texture`, `Sound`, `Animation` | プレハブが使う素材 |

## 名前の付け方 (Naming)

プレハブの名前は「器の形 + 中身」です。

- `BottleGin` は、ジンの瓶です。
- `PitcherGreenTea` は、緑茶のピッチャーです。
- `GlassRocks` は、ロックグラスです。
- `FruitTrayLemonSlice` は、レモンの輪切りのバットです。
