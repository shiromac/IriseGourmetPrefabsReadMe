# Unity の設定ツール / Unity editor tools

メニューは Unity 上部の **Irise** にあります。ツール上部の Language で日英を切り替え、再コンパイルを待つとメニュー名も切り替わります。通常の設置に使うのは次の2か所です。 / Open **Irise** in Unity's menu bar. Use the Language toolbar to switch languages and let Unity recompile the menus.

## テーブルコライダー / Set Up Table Colliders

**Irise > ワールド配置 > テーブルコライダー自動設定**。Hierarchy の机を選び、対象台数を確認して設定します。複数の棚がある場合の選択、手動設定、置けるかの試し方は[標準の設置手順](gettingstart.md)にあります。

**Irise > World Placement > Set Up Table Colliders**. Select the table in the Hierarchy and check the number of selected tables before applying. [Choosing a surface, manual setup and testing](gettingstart.md)

## リスポーン設定 / Respawn Settings { #respawn }

**Irise > シーン配置物の管理 > リスポーン設定**。対象の名前・場所・待ち秒数で一覧を絞ります。行の名前を押すとシーン内の実物を選択できます。缶だけを変更する例では CanCola を検索し、場所が目的の棚か確認してその行の秒数を変えます。行単位の下限は20秒。一括設定のスライダーは20～1800秒で、適用時に表示中の対象の有効・延長・秒数をすべて書き込みます。

**Irise > Scene Object Management > Respawn Settings**. Filter by name, path or delay. Click a row name to select its scene object. For a single can, search for CanCola, check the shelf path and edit the delay in its row. Individual rows accept 20 seconds or more. The bulk slider spans 20–1,800 seconds. Applying the bulk settings writes the enable flag, near-owner extension and delay to every visible row.

## ワールド配置 / World Placement

| メニュー / Menu | 選ぶものと結果 / Input and result |
|---|---|
| プレハブを配置 / Place Prefabs | シーンに追加したい完成品を選ぶ。配置後は天板や棚に高さを合わせる。 / Select the finished item to place, then align its base to the surface. |
| シャンパンタワー / Champagne Tower | 元にするグラスと段数を選び「タワーをシーンに配置」。最上段に注いで確認。 / Choose a source glass and tier count, place the tower and pour into its top glass. |
| 果物のバット / Fruit Tray | 果物、個数、並べ方を選んでトレーを作成。 / Select a garnish, quantity and arrangement to create a stocked tray. |
| ディスペンサー / Dispensers | 飲み物と1回量、または満杯を選び、壁面などをドラッグして列を配置。注ぎ口の下に器を持てる空間を残す。 / Choose a drink and a measure or fill-to-full, then drag along a mounting surface to place a row. Leave clearance below each nozzle. |

## 器と小物 / Vessels and Items

| メニュー / Menu | 用途 / Use |
|---|---|
| グラスを作る / Create Glass | 断面を指定して液体を受けるグラスを作る。 / Draw the profile of a new serving glass. |
| ボトルモデルを作る / Create Bottle Model | 瓶の外形を作る。 / Create a bottle shape. |
| 飲み物ラベル / Drink Label | 瓶や缶のラベルを編集。Hierarchy の対象の右クリックからも開ける。 / Edit a bottle or can label, also available from the object's context menu. |
| 模様のスプレー / Pattern Sprays | 器に付ける表面模様を作る。 / Create surface patterns for vessels. |
| 作者のドリンクカード / Author's Drink Card | 飲み物の保存データを入れ、客に配る読取専用カードを作成。 / Supply saved drink data to create a read-only card for guests. |
| 氷や果物の大きさ / Ice and Fruit Size | 選択した氷・果物を調整。 / Resize the selected ice or garnish. |
| 選んだ果物を飾りにする / Make Selected Fruit a Garnish | 選んだ果物モデルを器に載せられる飾りにする。 / Configure a selected fruit model as a garnish. |

Hierarchy の **右クリック > Irise > 瓶の口** はポアラーまたは開いた口を選ぶ操作です。 / In the Hierarchy context menu, **Irise > Bottle Opening** selects a pourer or an open mouth.

## 飲み物とカクテル / Drinks and Cocktails { #original-cocktail }

オリジナルレシピは **カクテルを作る** を開き、名前、使用する器、材料と注ぐ順を設定して **レシピ帳に登録** を押します。追加した処方が名前判定の候補になります。 / In **Create Cocktails**, enter the name, choose the vessel and ingredients in pouring order, then register the recipe in the book. It becomes a candidate for cocktail naming.

| メニュー / Menu | 用途 / Use |
|---|---|
| 飲み物を作る / Create Drinks | 色、味、香り、炭酸、アルコールなどを設定して材料を作る。 / Create an ingredient with its colour, taste, aroma, carbonation and alcohol. |
| 飲み物・フレーバー管理 / Drink and Flavor Library | 作成済みの材料と香りを一覧で確認。 / Inspect the library of drinks and flavours. |
| カクテル名の優先度 / Cocktail Name Priority | 似た処方にどの名前を優先するか設定。 / Choose which name takes priority when recipes resemble one another. |
| JSON からプレハブを作る / Create Prefabs from JSON | 飲料の定義ファイルからプレハブを作成。 / Generate drink prefabs from a JSON definition. |

作成ツールのユーザー用アセットは **Assets/IriseGourmetUser/** で確認できます。「シーン配置物の管理 > 選択した配置物から古い液体部品を削除」は旧部品の整理用です。 / Look under **Assets/IriseGourmetUser/** for user-authored assets. **Scene Object Management > Remove Legacy Liquid Components from Selection** is a cleanup command for old liquid components.
