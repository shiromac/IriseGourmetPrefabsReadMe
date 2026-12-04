# 困ったとき / Troubleshooting

| 症状 / Symptom | 確認すること / What to check |
|---|---|
| グラスが沈む、浮く、端だけ落ちる / Glass sinks, floats or falls near an edge | シーンの机を選んで自動設定し直し、選んだ高さと実際の天板を見比べます。手動面は Collider が有効、Is Trigger がオフで、上面が天板に一致するか確認。 / Rerun table setup on the scene instance, compare the selected height with the worktop and check that the collider is enabled, solid and flush with the visible surface. |
| マットの代わりに机を使うと「近くに置く所がありません」 / Book cannot find a landing area | 手の届く位置にマットを置くか、前方の水平な Default / Environment 面を確認。グラスが置けても本の机検索が当たらない場合があります。 / Move within reach of a mat, or face a level Default or Environment surface. The book and pickups check different layers. |
| 「材料を呼ぶ」で一部だけ来る / Only some ingredients arrive | レシピに対応する実物をシーンに配置したか確認。使用中なら点線をたどり、元の棚に返したあと再試行します。Play 中に在庫を編集した場合は Play を開始し直します。 / Check that the matching stock exists. Follow the dotted line to items in use, return them to the shelf and retry. Restart Play Mode after editing the scene inventory. |
| クリックしても本を操作できない / Clicking won't select a recipe | デスクトップでは本を読みやすい角度で手放し、左ページの項目をクリックします。 / On desktop release the book with the pages facing you, then click an entry on the left. |
| 「こぼす」と表示される / Desktop prompt says “spill” | ボタンを放し、受ける器の側面から口へ照準を移し、「注ぐ」が出てから押します。VR は閉じた栓を Use で開けます。 / Release the button, move closer and aim at the opening until “pour” appears. In VR open a closed bottle before tilting. |
| 缶がゴミ箱に戻らない / Can misses the bin | 缶の元の位置を覚え、箱の口のすぐ近くで手を放して試します。複数の箱を同じ親に置いたら、Hierarchy 上でそれぞれ別の名前にします。 / Release the can right at the opening and check its original shelf. Give sibling bins distinct Hierarchy names so each has its own path. |
| 置いた物がいつまでも戻らない / Timed return never fires | 対象の行の自動返却と待ち時間を確認。初期位置から動かして放し、持ち主がその場を離れて試します。スタッフ用は30分です。 / Check the object's row in Respawn Settings, move it off its initial position, release it and have its owner walk away. Staff sets use a 30-minute delay. |
| ストローで飲めない / Straw won't draw | 下端が液面より下にあるか確認。 / Check that the lower tip reaches the liquid. |
| SDK や Irise メニューがない / Missing SDK or Irise menu | VCC の Manage Project で Worlds SDK を確認し、Unity Console の最初の赤い C# または UdonSharp エラーを開きます。 / Check the Worlds SDK in VCC's Manage Project. Open the first red C# or UdonSharp error in Unity's Console. |

[標準の設置手順 / Standard setup](gettingstart.md) ・ [プレハブ仕様 / Prefab reference](contents.md)


# 利用・配布 / Use and distribution

[利用条件 / License](license.md)

## α版からβ1に更新できますか？
上書きでは更新できません。β1はα版と互換性がありません。
Assets/IriseGourmetPrefabsフォルダを削除してからβ1をインポートしてください。詳しくは[始め方](gettingstart.md)をご覧ください。

## 改変していいですか？
OK

## ～というサービスにアップロードしてもよいですか？
本モデルの購入者でないものが編集可能な状態でアセットの一部を入手できる手段を用意していないこと、規約によって編集可能な状態で出力することを禁止していればOKです。

## モデルをゲームの素材として使用していいですか？
本モデルの購入者でないものが編集可能な状態でアセットの一部を入手できる手段を用意していないこと、規約によって編集可能な状態で出力することを禁止していればOKです。

## このアセットのモデルをもとにした拡張アセットを販売してもいいですか？
モデルについては販売サイトにおいて本モデル用の拡張アセットであるということを明記して、本モデルの販売が行われているサイトへのリンクを目につくところに掲載すればOKです。

## アセットのデータを改変したものを友人に送信してもいいですか？
本アセットの購入者同士であればOKです。
またはUVLライセンスの範囲であればOKです。

## アセットのデータを変換してもよいですか？
UVLライセンスの範囲であればOKです。

## カクテルのデータをワールドに入れて公開してもいいですか？
OKです。詳しくは[カクテルデータの利用条件](license.md#cocktail-data)をご覧ください。

## このアセットのことをなんて呼べばいいですか
「グルメビール、グルメプレハブ」等と呼んでください。


### English

- **Upgrading from alpha.** Back up first and follow the migration steps in Standard setup.
- **Modification and conversion.** Modification is permitted. Format conversion is permitted within the UVL licence.
- **Games and online services.** Non-purchasers must have no way to obtain editable assets, and the service terms must prohibit editable export.
- **Model expansions.** Identify the expansion as made for this product and prominently link to its original sales page.
- **Sharing files.** Share with another purchaser or as permitted by the UVL licence.
- **Cocktail data.** You may include the data in your world under the [cocktail data terms](license.md#cocktail-data).
- **Product name.** “Gourmet Beer” and “Gourmet Prefabs” are both fine.
