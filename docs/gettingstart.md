# 設置のしかた

## 導入 { #install }

VRChat Creator Companion（VCC）で Worlds プロジェクトを開きます。UdonSharp は Worlds SDK に含まれています。ZIP を展開し、Unity の **Assets > Import Package > Custom Package…** で IriseGourmetPrefabs.unitypackage を全項目インポートします。Console に赤いエラーが出たときは、最初のエラーから解消します。

Unity の Irise > Language／言語 で日本語と英語を切り替えられます。

導入や更新のあと、初めてワールドをビルドするときに、プレハブの取り込みが数分かかることがあります。2 回目からは起きません。

α v1〜v7・旧β1から移るときは、元のプロジェクトを残し、新しい Worlds プロジェクトで設置と Variant を作り直してください。

## 前の版からの更新 { #update }

**元のプロジェクトを残し、コピーで作業してください。** 自作カードやバットは製品フォルダーの中にもあるため、フォルダーを削除すると作品が失われます。

1. 作業を保存して空のシーンに切り替え、Unity を閉じます。プロジェクト全体を複製し、以後はコピーだけを使います。Assets/IriseGourmetUser はそのまま残します。
2. コピーの Assets/IriseGourmetPrefabs と、その隣の IriseGourmetPrefabs.meta を一緒にプロジェクトの外へ退避します。下記の自作ファイルや編集した設定があるか確認します。
3. コピーを開き、**Assets > Import Package > Custom Package…** で同梱の IriseGourmetPrefabs.unitypackage を全項目読み込みます。元のワールドを開いたり保存したりせず、Unity を閉じます。
4. **同名のファイルがある場合、.meta がない場合、変更した設定がある場合は、上書きせずに止めてください。** 特にバットの設定 Editor/IGP_FruitTraySpecs.asset は配布ファイルと同じ場所です。旧版の内容を保管し、変更箇所を照合してから新しいツールで設定を引き継ぎます。
5. 退避したフォルダーから、自作ファイルとそれぞれの .meta を元と同じ相対位置へコピーします。カードは Prefab/Extras/DrinkCard/Authored の .prefab、バットは Prefab/Garnish/Trays の .prefab と対応する _Mesh.asset が一組です。自作の素材や参照先も確認します。旧フォルダー全体や旧スクリプトは戻しません。
6. コピーを開き、Console のエラー、Missing Prefab、Missing Script がないか確認します。カードの記録とバットの形・果物・個数を元の状態と比べます。欠落や違いがあれば、シーンを保存せずに閉じて元のプロジェクトに戻ります。

[更新履歴](changelog.md)で、変更・統合された瓶も確認してください。

## 机にコライダーを設定する { #table }

グラスや瓶は机の既存の当たり判定をすり抜けるため、グラスを置く机の天板に専用のコライダーを設定します。

1. Play と Prefab モードを止め、Hierarchy で机を選びます。複数のカウンターはまとめて選べます。
2. **[Irise > ワールド配置 > テーブルコライダー自動設定](editor.md#table)** で **選択した天板にコライダーを設置** を押します。面の候補が複数出たときは、高さと面積で天板の行を選び、**この面に設置** を押します。
3. シーンを保存します。「すでにグラスを置ける天板です。」と出た机は、そのままで使えます。

![Hierarchy で机を1台選んだ状態](photos/table-tool.webp)

![緑線は生成した接地面の外周](photos/table-surface.webp)

**手動で四角い天板を設定する場合**　固定の机の子に Box Collider を付け、Is Trigger をオフにして、上面と外周を天板に合わせます。レイヤーは PickupNoEnvironment（14）にします。レイヤーが見つからないときは SDK の Builder でレイヤーと Collision Matrix を設定します。[VRChat のレイヤー](https://creators.vrchat.com/worlds/layers/)

**天板が見つからない場合**　表示中の水平な天板メッシュを選びます。机を固定するか Rigidbody の Is Kinematic を有効にします。親を含めスケールが0の軸を直します。IGP_Table が見つからない場合はパッケージの物理マテリアルを再インポートします。

## プレハブを置く { #place }

[セット](sets.md)か、Assets/IriseGourmetPrefabs/Prefab/ の単品をシーンに置きます。置いた位置が、それぞれの戻り先です。

## レシピ本とバーマット { #recipe-station }

レシピ本（**[Extras/IGP_RecipeBook](contents.md#book)**）を使うと、選んだレシピの材料と道具が棚からバーマット（**[CocktailTools/IGP_BarMat](contents.md#mat)**、60 × 30 cm）に並びます。セットの **[IGP_SetBar](sets.md#set-bar)** には本とマットが、**[IGP_SetHome](sets.md#set-home)** には本が入っています。

- 本には、シーンにある材料と道具で作れるレシピだけが載ります。探しているレシピがないときは、材料と飾りの個数、道具（シェーカーなど）が足りているかを見てください。
- マットがないときは、材料は目の前の机に並びます。
- マットの片付けボタンは、誰が呼んだかにかかわらず、マットの上の品を元に戻します。シェーカーの中身も空になります。
- マットを運べるようにするには、BarMatGrip の **プレイヤーが移動できる** をオンにします。

![マットの平らな面に材料が並びます](photos/mat.webp)

## 缶とゴミ箱 { #cans }

ゴミ箱（**[Cans/IGP_TrashBoxPlastic](contents.md#bins)**、**[IGP_TrashBoxSteel](contents.md#bins)**、**[IGP_TrashBoxWood](contents.md#bins)**）を置くと、開けた缶を捨てたときに、缶が元の棚に未開封で戻ります。缶とゴミ箱を結び付ける設定はありません。缶の操作は[操作ガイド](howtoplay.md)にあります。

![缶をゴミ箱の投入口で放す](photos/bin.webp)

## 戻るまでの時間 { #returns }

手放した物は、待ち時間が過ぎると、約 12 秒の予告のあと元の場所に戻ります。初期値は、単品の缶とセルフサービス用のセットが 60 秒、スタッフ用のセットが 1800 秒です。変えるときは **[Irise > シーン配置物の管理 > リスポーン設定](editor.md#respawn)** で、物ごとに **リスポーン**、**持ち主が近い間は延長**、**待ち時間（秒）** を決め、シーンを保存します。

ワールドの外に落ちた物の扱いは、VRC Scene Descriptor の **Respawn Height – Y** と **Object Behaviour At Respawn** で決まります。 [VRC Scene Descriptor](https://creators.vrchat.com/worlds/components/vrc_scenedescriptor/)

## Installation and updates (English) { #setup-en }

### Updating from an earlier version

**Keep the original project intact. Work in a copy.** The product folder can contain your own cards and trays. Deleting it can destroy your work. Importing over it can leave obsolete scripts that prevent compilation.

1. Save your work, switch to an empty scene and close Unity. Duplicate the whole project. Use only the copy from now on. Keep Assets/IriseGourmetUser in place.
2. In the copy, move Assets/IriseGourmetPrefabs and its adjacent IriseGourmetPrefabs.meta together to a safe place outside the project. Check for your own assets and edited settings as listed below.
3. Open the copy. Use **Assets > Import Package > Custom Package…** to import all items from IriseGourmetPrefabs.unitypackage. Close Unity without opening or saving your world scene.
4. **Stop if a file would be overwritten, a .meta file is missing or you edited shared settings.** In particular, Editor/IGP_FruitTraySpecs.asset also ships with the package. Keep your original settings, compare the changes and reapply them in the new tool.
5. Copy your custom assets and their matching .meta files back to the same relative paths. Check Prefab/Extras/DrinkCard/Authored for card prefabs and Prefab/Garnish/Trays for each tray prefab and its matching _Mesh.asset. Include your custom dependencies. Do not restore the whole old folder or old scripts.
6. Open the copy. Check the Console, Missing Prefab and Missing Script warnings, recorded card data, tray shapes, fruit and counts. If anything is missing or different, close without saving the scene and return to the original project.

The four citrus peel essences now use Citrus Peel Essence. Use Flower Essence for orange blossom, Hard Cider for apple cider, Berry Liqueur for sloe, Herbal Liqueur plus 1 mL of Citrus Peel Essence for amaro, and red or white wine for the corresponding fortified wine.

### First installation

1. Open a Worlds project in VRChat Creator Companion (VCC) using the Unity version it recommends. The Worlds SDK includes UdonSharp. Open a scene with a VRC Scene Descriptor and spawn point.
2. Extract the ZIP. Use **Assets > Import Package > Custom Package…** and import all items in IriseGourmetPrefabs.unitypackage. Resolve the first red Console error before continuing.
3. Choose **Irise > Language／言語 > English** and wait for recompilation. For α v1–v7 or older β1 projects, keep the original and recreate placements and variants in a fresh project. Do not import over the old version.

### Set up the table

Glasses and bottles pass through the table's existing colliders, so the tabletop needs its own collider.

1. Exit Play and Prefab mode. Select the table in the Hierarchy. Open **[Irise > World Placement > Set Up Table Colliders](editor.md#table)** and click **Add collider to selected tabletop**. If several surfaces appear, choose the tabletop by its height and area and click **Add collider here**.
2. Save the scene. A tabletop the tool reports as already supporting glasses needs nothing more.

Then place a set or single prefabs. Where you place each item is where it returns.

[How to use the drinks and tools](play-en.md)
