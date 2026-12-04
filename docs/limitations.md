# 配置数・互換性・確認環境 / Performance, compatibility and testing

**置く数を決める。** グラスや道具ごとに Udon が動き、果物のトレーには複数の実物が入ります。ALLInOne は品選びに使い、本番では使うセットと人数に合わせてグラス・果物・氷の数を決めてください。セットから減らすときは完成した品ごとに外します。材料を外すと、本やカードで呼び出せる在庫も減ります。

**Choose stock for the expected number of visitors.** Each vessel and tool includes behaviours. Trays contain individual pickups. Use ALLInOne to choose items and stock the live world for its expected service capacity. Remove whole unused items from a set. Removing an ingredient also removes that copy from the supply available to books and cards.

**PC と Quest。** ClientSim で設置を確認した後、Windows の実クライアントで2人分の操作と返却を試してください。Quest 単体では Android ビルドで、両眼の文字・液面、手で届く高さ、複数の器や炎が見える場面の負荷を確認します。すべての道具の同時操作・実機負荷は未確認です。手順は[標準の設置手順](gettingstart.md)を参照してください。

**PC and standalone Quest.** After the ClientSim placement check, use two Windows clients to test simultaneous use and returns. On Quest, test the Android build for text and liquid in both eyes, reach and frame rate with the expected load of glasses and effects. Device performance and concurrent use of every tool have yet to be verified. See [platform test steps](gettingstart.md).

**α版との互換性。** β1では構成と名前が変わりました。α版の配置や Variant を使っている場合はプロジェクトのコピーで移行してください。 / **Alpha compatibility.** Beta 1 changed prefab names and structure. Migrate alpha scenes and variants in a backup copy. [移行手順 / Migration](gettingstart.md)
