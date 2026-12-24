Irise Gourmet Prefabs β7

Irise Gourmet Prefabs は PC と Quest 単体の VRChat ワールドで使える飲み物とバーの道具のプレハブ集です。βテスト期間中はアップデートにより内容・仕様・価格が変わることがあります。

写真付きの説明書は同梱の ReadMe/index.html で開けます。
https://shiromac.github.io/IriseGourmetPrefabsReadMe/

目次
章番号を隅付き括弧で囲んで検索すると本文に移動できます。
01　設置のしかた
02　セットを選ぶ
03　ワールドでの操作ガイド
04　How to use the drinks and tools
05　プレハブ仕様
06　Unity の設定ツール
07　配置数・互換性・未確認の範囲
08　ライセンス
09　困ったとき
10　クレジット
11　用語
12　更新履歴


【01】 設置のしかた

■ 導入

VRChat Creator Companion（VCC）で Worlds プロジェクトを開きます。UdonSharp は Worlds SDK に含まれています。ZIP を展開し、Unity の Assets > Import Package > Custom Package… で IriseGourmetPrefabs.unitypackage を全項目インポートします。Console に赤いエラーが出たときは、最初のエラーから解消します。

Unity の Irise > Language／言語 で日本語と英語を切り替えられます。

導入や更新のあと、初めてワールドをビルドするときに、プレハブの取り込みが数分かかることがあります。2 回目からは起きません。

■ 前のバージョンからの更新

α v1〜v7・旧β1からは更新できません。元のプロジェクトを残し、新しい Worlds プロジェクトで設置と Variant を作り直してください。

元のプロジェクトを残し、コピーで作業してください。 自作カードやバットは製品フォルダーの中にもあるため、フォルダーを削除すると作品が失われます。上書きすると古いスクリプトが残り、コンパイルに失敗します。

1. 作業を保存して空のシーンに切り替え、Unity を閉じます。プロジェクト全体を複製し、以後はコピーだけを使います。Assets/IriseGourmetUser はそのまま残します。
2. コピーの Assets/IriseGourmetPrefabs と、その隣の IriseGourmetPrefabs.meta を一緒にプロジェクトの外へ退避します。下記の自作ファイルや編集した設定があるか確認します。
3. コピーを開き、Assets > Import Package > Custom Package… で同梱の IriseGourmetPrefabs.unitypackage を全項目読み込みます。元のワールドを開いたり保存したりせず、Unity を閉じます。
4. 同名のファイルがある場合、.meta がない場合、変更した設定がある場合は、上書きせずに止めてください。 特にバットの設定 Editor/IGP_FruitTraySpecs.asset は配布ファイルと同じ場所です。旧版の内容を保管し、変更箇所を照合してから新しいツールで設定を引き継ぎます。
5. 退避したフォルダーから、自作ファイルとそれぞれの .meta を元と同じ相対位置へコピーします。カードは Prefab/Extras/DrinkCard/Authored の .prefab です。バットは Prefab/Garnish/Trays の .prefab と、対応する _Mesh.asset の一組です。自作の素材や参照先も確認します。旧フォルダー全体や旧スクリプトは戻しません。
6. コピーを開き、Console のエラー、Missing Prefab、Missing Script がないか確認します。カードの記録とバットの形・果物・個数を元の状態と比べます。欠落や違いがあれば、シーンを保存せずに閉じて元のプロジェクトに戻ります。

更新履歴で、変更・統合された瓶も確認してください。

■ 机にコライダーを設定する

グラスや瓶は机の既存の当たり判定をすり抜けるため、グラスを置く机の天板に専用のコライダーを設定します。

1. Play と Prefab モードを止め、Hierarchy で机を選びます。
2. 「Irise > テーブルコライダー自動設定」で「選択した天板にコライダーを設置」を押します。候補が複数出たときは、高さと面積で天板を選び、「この面に設置」を押します。
3. シーンを保存します。「すでにグラスを置ける天板です。」と出た机は、そのままで使えます。

「手動で四角い天板を設定する場合」　固定の机の子に Box Collider を付け、Is Trigger をオフにして、上面と外周を天板に合わせます。レイヤーは PickupNoEnvironment（14）にします。レイヤーが見つからないときは SDK の Builder でレイヤーと Collision Matrix を設定します。VRChat のレイヤー（https://creators.vrchat.com/worlds/layers/）

「天板が見つからない場合」　表示中の水平な天板メッシュを選びます。机を固定するか Rigidbody の Is Kinematic を有効にします。親を含めて、スケールが 0 になっている軸を直します。IGP_Table が見つからない場合はパッケージの物理マテリアルを再インポートします。

■ プレハブを置く

セットか、Assets/IriseGourmetPrefabs/Prefab/ の単品をシーンに置きます。置いた位置がそれぞれの戻り先です。

■ レシピ本で材料を呼ぶ

レシピ本（「Extras/IGP_RecipeBook」）を使うと、選んだレシピの材料と道具が棚からバーマット（「CocktailTools/IGP_BarMat」、60 × 30 cm）に並びます。セットの「IGP_SetBar」には本とマットが、「IGP_SetHome」には本が入っています。

- 本には、シーンにある材料と道具で作れるレシピだけが載ります。探しているレシピがないときは、材料と飾りの個数、道具（シェーカーなど）が足りているかを見てください。
- マットがないときは、材料は目の前の机に並びます。
- マットの片付けボタンは、誰が呼んだかにかかわらず、マットの上の品を元に戻します。シェーカーの中身も空になります。
- マットを運べるようにするには、BarMatGrip の「プレイヤーが移動できる」をオンにします。

■ 開けた缶をゴミ箱から棚に戻す

ゴミ箱（「Cans/IGP_TrashBoxPlastic」、「IGP_TrashBoxSteel」、「IGP_TrashBoxWood」）を置くと、開けた缶を捨てたときに、缶が元の棚に未開封で戻ります。缶とゴミ箱を結び付ける作業は要りません。ワールドでの操作

■ 戻るまでの時間を変える

手放した物は、待ち時間が過ぎると、約 12 秒の予告のあと元の場所に戻ります。初期値は、単品の缶とセルフサービス用のセットが 60 秒、スタッフ用のセットが 1800 秒です。変えるときは「Irise > シーン配置物の管理 > リスポーン設定」で、物ごとに「リスポーン」、「持ち主が近い間は延長」、「待ち時間（秒）」を決め、シーンを保存します。

ワールドの外に落ちた物の扱いは、VRC Scene Descriptor の「Respawn Height – Y」と「Object Behaviour At Respawn」で決まります。 VRC Scene Descriptor（https://creators.vrchat.com/worlds/components/vrc_scenedescriptor/）

■ Installation and updates (English)

■ Updating from an earlier version

Keep the original project intact. Work in a copy. The product folder can contain your own cards and trays. Deleting it can destroy your work. Importing over it can leave obsolete scripts that prevent compilation.

1. Save your work, switch to an empty scene and close Unity. Duplicate the whole project. Use only the copy from now on. Keep Assets/IriseGourmetUser in place.
2. In the copy, move Assets/IriseGourmetPrefabs and its adjacent IriseGourmetPrefabs.meta together to a safe place outside the project. Check for your own assets and edited settings as listed below.
3. Open the copy. Use Assets > Import Package > Custom Package… to import all items from IriseGourmetPrefabs.unitypackage. Close Unity without opening or saving your world scene.
4. Stop if a file would be overwritten, a .meta file is missing or you edited shared settings. In particular, Editor/IGP_FruitTraySpecs.asset also ships with the package. Keep your original settings, compare the changes and reapply them in the new tool.
5. Copy your custom assets and their matching .meta files back to the same relative paths. Check Prefab/Extras/DrinkCard/Authored for card prefabs and Prefab/Garnish/Trays for each tray prefab and its matching _Mesh.asset. Include your custom dependencies. Do not restore the whole old folder or old scripts.
6. Open the copy. Check the Console, Missing Prefab and Missing Script warnings, recorded card data, tray shapes, fruit and counts. If anything is missing or different, close without saving the scene and return to the original project.

■ First installation

1. Open a Worlds project in VRChat Creator Companion (VCC) using the Unity version it recommends. The Worlds SDK includes UdonSharp. Open a scene with a VRC Scene Descriptor and spawn point.
2. Extract the ZIP. Use Assets > Import Package > Custom Package… and import all items in IriseGourmetPrefabs.unitypackage. Resolve the first red Console error before continuing.
3. Choose 「Irise > Language／言語 > English」 and wait for recompilation. For α v1–v7 or older β1 projects, keep the original and recreate placements and variants in a fresh project. Do not import over the old version.

■ Set up the table

Glasses and bottles pass through the table's existing colliders, so the tabletop needs its own collider.

1. Exit Play and Prefab mode. Select the table in the Hierarchy. Open 「Irise > Set Up Table Colliders」 and click 「Add collider to selected tabletop」. If several surfaces appear, choose the tabletop by its height and area and click 「Add collider here」.
2. Save the scene. A tabletop the tool reports as already supporting glasses needs nothing more.

Then place a set or single prefabs. Where you place each item is where it returns.


【02】 セットを選ぶ

セットの底を机の天板に合わせ、壁付けディスペンサーは背面を壁に合わせます。配置した位置がそれぞれの品の戻り先です。 設置のしかた

セットの Hierarchy で果物のトレー（IGP_FruitTray…）の隣にある「… Items」は、そのトレーに盛った果物です。トレーと一緒に動かしてください。トレーを単品で置いたときの盛り方は果物のトレーにあります。

セット＝IGP_SetBar　用途＝バー　自動返却＝1800秒　本＝1　マット＝2（固定・持ち運び用）　ゴミ箱＝—
セット＝IGP_SetCafe　用途＝カフェ　自動返却＝1800秒　本＝—　マット＝—　ゴミ箱＝—
セット＝IGP_SetParty　用途＝パーティー　自動返却＝1800秒　本＝—　マット＝—　ゴミ箱＝—
セット＝IGP_SetIzakaya　用途＝居酒屋　自動返却＝60秒　本＝—　マット＝—　ゴミ箱＝樹脂
セット＝IGP_SetHome　用途＝自宅　自動返却＝60秒　本＝1　マット＝—　ゴミ箱＝木製
セット＝IGP_SetGathering　用途＝集会　自動返却＝60秒　本＝—　マット＝—　ゴミ箱＝金属

■ IGP_SetBar — バー

- 「CocktailTools」　IGP_BarMat × 2 · IGP_BarSpoon · IGP_Chopsticks · IGP_CocktailPestle · IGP_CocktailStrainer · IGP_CocktailTweezers · IGP_DessertFork · IGP_FireBurner · IGP_IceBucketCrushed · IGP_IceBucketCube · IGP_IceBucketRound · IGP_IcePick · IGP_IceTongs · IGP_Jigger30_45 · IGP_Jigger30_60 · IGP_MeasuringCup · IGP_PowderShakerMatcha · IGP_PowderShakerSalt · IGP_PowderShakerSugar · IGP_Shaker · IGP_ShakerCobbler · IGP_StrawCharcoal · IGP_StrawJade · IGP_StrawPink · IGP_StrawWhite · IGP_TeaStrainer
- 「Dispensers」　IGP_TapSparklingWater
- 「DrinkSupply」　IGP_BottleAbsinthe · IGP_BottleAppleJuice · IGP_BottleApricotLiqueur · IGP_BottleAromaticBitters · IGP_BottleBerryLiqueur · IGP_BottleBitterAperitif · IGP_BottleBrandy · IGP_BottleCidre · IGP_BottleCitrusPeelEssence · IGP_BottleCoffeeLiqueur · IGP_BottleCranberryJuice · IGP_BottleCreamLiqueur · IGP_BottleDryVermouth · IGP_BottleFalernum · IGP_BottleFlowerEssence · IGP_BottleGin · IGP_BottleGingerAle · IGP_BottleGrenadine · IGP_BottleHerbalLiqueur · IGP_BottleHoneySyrup · IGP_BottleLimeJuice · IGP_BottleLovePotion · IGP_BottleLycheeLiqueur · IGP_BottleMaraschinoLiqueur · IGP_BottleOrangeBitters · IGP_BottleOrangeLiqueur · IGP_BottleOrgeat · IGP_BottlePassionFruitSyrup · IGP_BottlePeachLiqueur · IGP_BottlePineappleJuice · IGP_BottleRaspberrySyrup · IGP_BottleRedWine · IGP_BottleRoseEssence · IGP_BottleSake · IGP_BottleSimpleSyrup · IGP_BottleSparklingWine · IGP_BottleSpiceEssence · IGP_BottleSweetVermouth · IGP_BottleTequila · IGP_BottleTomatoJuice · IGP_BottleUmeshu · IGP_BottleVodka · IGP_BottleWhiskey · IGP_BottleWhiteRum · IGP_PitcherBarleyTea · IGP_PitcherBlackTea · IGP_PitcherCoconutMilk · IGP_PitcherCoffee · IGP_PitcherCream · IGP_PitcherEggWhite · IGP_PitcherEggYolk · IGP_PitcherGingerJuice · IGP_PitcherGreenTea · IGP_PitcherHotCoffee · IGP_PitcherHotMilk · IGP_PitcherMilk · IGP_PitcherOolongTea · IGP_PitcherWater · IGP_PitcherWholeEgg
- 「Extras」　IGP_CocktailNamePlate · IGP_DrinkCard × 3 · IGP_RecipeBook · IGP_StabilizedTray · IGP_StabilizedTrayWood
- 「Garnish」　IGP_FruitTrayCherry · IGP_FruitTrayCucumberSlice · IGP_FruitTrayGrapefruitPeel · IGP_FruitTrayLemonHalfSlice · IGP_FruitTrayLemonPeel · IGP_FruitTrayLemonSlice · IGP_FruitTrayLimeHalfSlice · IGP_FruitTrayLimePeel · IGP_FruitTrayLimeSlice · IGP_FruitTrayMintSprig · IGP_FruitTrayOlive · IGP_FruitTrayOrangeHalfSlice · IGP_FruitTrayOrangePeel · IGP_FruitTrayOrangeSlice · IGP_FruitTrayPinkGrapefruitHalfSlice · IGP_FruitTrayPinkGrapefruitSlice · IGP_FruitTrayStrawberryHalf
- 「Glasses」　IGP_GlassCocktail · IGP_GlassCoupe · IGP_GlassFlute · IGP_GlassRocks × 3 · IGP_GlassShot × 2 · IGP_GlassTumbler · IGP_GlassWine

■ IGP_SetCafe — カフェ

- 「CocktailTools」　IGP_Chopsticks · IGP_CoupleStraw · IGP_DessertFork · IGP_IceBucketCube · IGP_IceTongs · IGP_MiniWhisk · IGP_PowderShakerCinnamon · IGP_PowderShakerCocoa · IGP_PowderShakerMatcha · IGP_PowderShakerNutmeg · IGP_PowderShakerSalt · IGP_PowderShakerSugar · IGP_StrawCharcoal · IGP_StrawCoralSpiral · IGP_StrawGrapeSpiral · IGP_StrawIvory · IGP_StrawJade · IGP_StrawLightBlue · IGP_StrawMintPinstripe · IGP_StrawPink · IGP_StrawRaspberrySpiral · IGP_StrawSodaSpiral · IGP_StrawWhite · IGP_StrawYellow
- 「DrinkSupply」　IGP_BlackTeaPot · IGP_BottleAppleJuice · IGP_BottleCoffeeLiqueur · IGP_BottleCranberryJuice · IGP_BottleCreamLiqueur · IGP_BottleHoneySyrup · IGP_BottlePassionFruitSyrup · IGP_BottlePeachLiqueur · IGP_BottlePineappleJuice · IGP_BottleRaspberrySyrup · IGP_BottleRedWine · IGP_BottleSake · IGP_BottleSimpleSyrup · IGP_BottleUmeshu · IGP_BottleWhiskey · IGP_BottleWhiteWine · IGP_KyusuGreenTea · IGP_OolongPot · IGP_PitcherBarleyTea · IGP_PitcherBlackTea · IGP_PitcherCoffee · IGP_PitcherCream · IGP_PitcherGreenTea · IGP_PitcherHotCoffee · IGP_PitcherHotMilk · IGP_PitcherMilk · IGP_PitcherOolongTea · IGP_PitcherOrangeJuice · IGP_PitcherSparklingWater
- 「Extras」　IGP_DrinkCard × 3 · IGP_PlateCool · IGP_PlateHeat · IGP_StabilizedTray · IGP_StabilizedTrayWood
- 「Garnish」　IGP_FruitTrayLemonHalfSlice · IGP_FruitTrayMintSprig · IGP_FruitTrayOrangeSlice · IGP_FruitTraySoftServe · IGP_FruitTrayStrawberry · IGP_FruitTrayStrawberryHalf · IGP_FruitTrayVanillaIceCream
- 「Glasses」　IGP_GlassCup × 3 · IGP_GlassMug × 3 · IGP_GlassParfait × 3 · IGP_GlassTumbler × 3 · IGP_GlassWine × 2 · IGP_GlassYunomi × 2
- 「_Parts/SurfacePatterns」　IGP_PatternSpray0 · IGP_PatternSpray2 · IGP_PatternSpray4 · IGP_PatternSpray8 · IGP_PatternSpray9

■ IGP_SetParty — パーティー

- 「CocktailTools」　IGP_IceBucketCube · IGP_IceTongs
- 「Dispensers」　IGP_BeerBarrelTap
- 「DrinkSupply」　IGP_BottleAppleJuice · IGP_BottleGingerAle · IGP_BottleRedWine × 2 · IGP_BottleSake · IGP_BottleSparklingWine × 2 · IGP_BottleUmeshu · IGP_BottleWhiteWine × 2 · IGP_PitcherBarleyTea · IGP_PitcherOolongTea · IGP_PitcherOrangeJuice · IGP_PitcherSparklingWater
- 「Extras」　IGP_DrinkCard × 3 · IGP_StabilizedTray · IGP_StabilizedTrayWood
- 「Garnish」　IGP_FruitTrayCherry · IGP_FruitTrayOrangeSlice · IGP_FruitTrayPineappleSlice · IGP_FruitTrayPinkGrapefruitSlice · IGP_FruitTrayStrawberry · IGP_FruitTrayStrawberryHalf
- 「Glasses」　IGP_ChampagneTower · IGP_GlassBeerMug × 6 · IGP_GlassTumbler × 6 · IGP_GlassWine × 6

■ IGP_SetIzakaya — 居酒屋

1卓4人分です。

- 「Cans」　IGP_CanCola × 2 · IGP_CanGingerAle × 2 · IGP_CanSparklingWater × 2 · IGP_TrashBoxPlastic
- 「CocktailTools」　IGP_IceBucketCube · IGP_IceTongs
- 「Dispensers」　IGP_BeerTap
- 「DrinkSupply」　IGP_BlackTeaPot · IGP_BottleBeerDry · IGP_BottleBeerIPA · IGP_BottleBeerKuro · IGP_BottleBeerNama · IGP_BottleSake · IGP_BottleUmeshu · IGP_BottleWhiskey · IGP_KyusuGreenTea · IGP_OolongPot · IGP_PitcherBarleyTea · IGP_PitcherGreenTea · IGP_PitcherOolongTea · IGP_PitcherOrangeJuice · IGP_PitcherWater
- 「Extras」　IGP_DrinkCard × 3 · IGP_StabilizedTray · IGP_StabilizedTrayWood
- 「Garnish」　IGP_FruitTrayLemonSlice · IGP_LemonPeel
- 「Glasses」　IGP_GlassBeerMug × 4 · IGP_GlassTumbler × 4 · IGP_GlassYunomi × 2

■ IGP_SetHome — 自宅

マットは入っていません。使うときは単品で追加します。

- 「Cans」　IGP_CanBeerDry · IGP_CanBeerIPA · IGP_CanBeerKuro · IGP_CanBeerNama × 2 · IGP_CanCola × 2 · IGP_CanEnergyDrink · IGP_CanGingerAle · IGP_CanSparklingWater · IGP_TrashBoxWood
- 「CocktailTools」　IGP_BarSpoon · IGP_Chopsticks · IGP_CoupleStraw · IGP_DessertFork · IGP_IceBucketCube · IGP_IceTongs · IGP_Jigger30_60 · IGP_MeasuringCup · IGP_MiniWhisk · IGP_PowderShakerMatcha · IGP_PowderShakerSalt · IGP_PowderShakerSugar · IGP_Shaker · IGP_StrawCharcoal · IGP_StrawJade · IGP_StrawPink · IGP_StrawWhite
- 「DrinkSupply」　IGP_BlackTeaPot · IGP_BottleAppleJuice · IGP_BottleBeerDry · IGP_BottleBeerIPA · IGP_BottleBeerKuro · IGP_BottleBeerNama · IGP_BottleCidre · IGP_BottleCranberryJuice · IGP_BottleGin · IGP_BottleLemonJuice · IGP_BottleLiqueurBlue · IGP_BottleLiqueurGreen · IGP_BottleLiqueurRed · IGP_BottlePineappleJuice · IGP_BottleRedWine · IGP_BottleSake · IGP_BottleSimpleSyrup · IGP_BottleSparklingWine · IGP_BottleTequila · IGP_BottleUmeshu · IGP_BottleVodka · IGP_BottleWhiskey · IGP_BottleWhiteRum · IGP_BottleWhiteWine · IGP_KyusuGreenTea · IGP_OolongPot · IGP_PitcherBarleyTea · IGP_PitcherBlackTea · IGP_PitcherCoffee · IGP_PitcherGreenTea · IGP_PitcherHotCoffee · IGP_PitcherHotMilk · IGP_PitcherMilk · IGP_PitcherOolongTea · IGP_PitcherOrangeJuice · IGP_PitcherSparklingWater · IGP_PitcherWater
- 「Extras」　IGP_DrinkCard × 3 · IGP_PlateCool · IGP_PlateHeat · IGP_RecipeBook · IGP_StabilizedTray · IGP_StabilizedTrayWood
- 「Garnish」　IGP_FruitPlate · IGP_LemonPeel
- 「Glasses」　IGP_GlassBeerMug × 4 · IGP_GlassCup × 4 · IGP_GlassMug × 4 · IGP_GlassRocks × 2 · IGP_GlassTumbler × 4 · IGP_GlassWine × 4 · IGP_GlassYunomi × 2

■ IGP_SetGathering — 集会

壁付けディスペンサー8台の中身と注ぐ量です。

中身＝緑茶・炭酸水・ジンジャーエール・オレンジジュース・コーラ　手に持ったグラスで受ける量＝それぞれグラスの8割まで　グラスを置き、手ぶらでレバーを操作したときの吐出量＝各30 mL
中身＝ウイスキー　手に持ったグラスで受ける量＝45 mL　グラスを置き、手ぶらでレバーを操作したときの吐出量＝45 mL
中身＝赤ワイン・白ワイン　手に持ったグラスで受ける量＝各120 mL　グラスを置き、手ぶらでレバーを操作したときの吐出量＝各120 mL

- 「Cans」　IGP_TrashBoxSteel
- 「CocktailTools」　IGP_IceBucketCube · IGP_IceTongs · IGP_StrawCharcoal · IGP_StrawJade · IGP_StrawPink · IGP_StrawWhite
- 「Dispensers」　IGP_BeerTap · IGP_LiquorDispenser × 8
- 「DrinkSupply」　IGP_BottleSake · IGP_BottleUmeshu · IGP_PitcherBarleyTea · IGP_PitcherOolongTea
- 「Extras」　IGP_DrinkCard × 3 · IGP_StabilizedTray · IGP_StabilizedTrayWood
- 「Glasses」　IGP_GlassBeerMug × 4 · IGP_GlassTumbler × 10 · IGP_GlassWine × 4


【03】 ワールドでの操作ガイド

VRの「Grab」はつかむ操作、「Use」は持った道具を使う操作、「Interact」はレバーなどを動かす操作です。

手元の操作表示やレシピ本、カードは各プレイヤーの VRChat の言語設定に合わせて表示されます。日本語を選ぶと日本語、それ以外では英語です。

- 道具を持つ・使う・置く
- 注ぐ・こぼす・飲む
- ビアタップ・ディスペンサー・シャンパンタワーで注ぐ
- 分量を量る
- 層を混ぜる・シェイクする
- 果肉を濾す・氷や果物を残す
- 氷を入れる・削る
- 飾る・つぶす・食べる
- 粉を振る・グラスの縁に粉を付ける
- 味見する・味を測る
- 温める・冷やす・火を付ける
- レシピを調べる・材料を呼ぶ
- カクテル名を表示する・飲み物をカードに記録する・再現する
- アバターでオリジナルレシピを使う
- 投げてキャッチする
- 片付ける・元の位置に戻す

■ 道具を持つ・使う・置く

■ VR

道具の状態＝持ちたい道具　操作方法＝Grab でつかむ　操作結果＝道具を手に持つ。
道具の状態＝手に持った道具　操作方法＝手放す（Drop）　操作結果＝手から離れる。机に置くときは天板の上で放す。
道具の状態＝手に持った道具の機能　操作方法＝Use　操作結果＝道具に表示された操作を行う。
道具の状態＝レバー・ワールド内のボタン　操作方法＝Interact またはUIボタンを押す　操作結果＝狙ったスイッチや画面の項目が反応する。

■ デスクトップ

道具の状態＝持ちたい道具　操作方法＝道具を狙って左クリックし、ボタンを離す　操作結果＝道具を手に持つ。
道具の状態＝手に持った道具　操作方法＝右クリック　操作結果＝手から離れる。机に置くときは天板の上で放す。
道具の状態＝手に持った道具の機能　操作方法＝左クリック　操作結果＝道具に表示された操作を行う。
道具の状態＝レバー・ワールド内のボタン　操作方法＝対象を狙って左クリック　操作結果＝狙ったスイッチや画面の項目が反応する。
道具の状態＝手に持った道具　操作方法＝ホイールで前後に動かす。I/K、J/L、U/O で各軸を回す　操作結果＝机に置く前に距離と向きを合わせられる。
道具の状態＝シェーカー本体、粉・エッセンスの振り出し瓶、スプーン、トング、ピック、ペストル　操作方法＝マウスの中央ボタンを押し続ける　操作結果＝道具の操作補助を一時停止して、手元の位置や向きを調節できる。

VRChat 公式のキーボード・マウス操作（https://docs.vrchat.com/docs/keyboard-and-mouse）

■ 注ぐ・こぼす・飲む

■ VR

道具・条件＝閉じた瓶・未開封の缶を持つ　操作方法＝Use を押す　操作結果＝栓やタブが開く。閉められる瓶はもう一度操作すると閉じる。
道具・条件＝瓶・ピッチャー・開いた缶　操作方法＝グラスの口の上で注ぎ口を傾ける　操作結果＝液がグラスに入る。注ぎ口がグラスの口から外れると、液がこぼれる。
道具・条件＝注いでいる器　操作方法＝傾けた器を起こす　操作結果＝液の流れが止まる。
道具・条件＝飲み物の入ったグラス・開封した缶を持つ　操作方法＝開いた飲み口を自分の口元で手前へ傾ける　操作結果＝飲んだ分だけ残量が減る。
道具・条件＝未開封の炭酸缶　操作方法＝振ってから Use で開ける　操作結果＝泡が十分にたまっていると開封時に噴き出す。
道具・条件＝ストローを飲み物入りのグラスへ入れる　操作方法＝下端を液に浸して手放す　操作結果＝ストローが器に残る。下端が液面より上なら深く入れ直す。
道具・条件＝液に浸かったストロー　操作方法＝上端に口を近づけて保つ　操作結果＝グラスを立てたまま少しずつ飲める。
道具・条件＝エッセンス瓶・ラブポーションと開いた器　操作方法＝瓶の穴を下に向け、器の上でひと振りする　操作結果＝風味液が少量入る。振るたびに追加できる。
道具・条件＝飲み物の入ったグラスと相手の口元　操作方法＝開いた飲み口を相手の口元に運び、飲む向きに傾ける　操作結果＝相手が口元で飲み物を受けられる。
道具・条件＝スプーン・お玉と開いた器　操作方法＝中身に入れてすくい、水平のまま持ち上げる　操作結果＝液体・粉・氷や果物をすくえる。口元へ運ぶと食べられ、傾けると別の器に移る。
道具・条件＝乾杯の音が設定された器　操作方法＝持った器を別の器に軽く当てる　操作結果＝器が触れた音が鳴る。
道具・条件＝グラスの中に立てたバースプーンやストロー　操作方法＝棒に沿う位置で瓶を傾ける　操作結果＝液が棒に沿って流れると、注いだときの混ざり方や泡立ちが穏やかになる。

■ デスクトップ

道具・条件＝閉じた瓶・未開封の缶を持つ　操作方法＝開封だけするときは E を押す。飲む・注ぐ操作でも自動で開く　操作結果＝栓やタブが開く。閉められる瓶はもう一度操作すると閉じる。
道具・条件＝瓶・ピッチャーでグラスの口を狙い「注ぐ」と表示されたとき　操作方法＝左クリックを長押しする　操作結果＝グラスに液が入る。「こぼす」のまま押すと、液はグラスの外にこぼれる。
道具・条件＝飲む操作が優先されるグラス・缶　操作方法＝別の器の口を狙い、「Q 長押しで注ぐ」が出たら Q を長押しする　操作結果＝手に持ったグラスや缶から、狙った器に液が入る。
道具・条件＝注ぎ終えるとき、または「こぼす」が出たとき　操作方法＝押している左ボタンまたは Q を離す　操作結果＝注ぐ動作が止まり、別の開口部を狙い直せる。
道具・条件＝飲み物の入ったグラス・開封した缶を持つ　操作方法＝「飲む」の表示で左クリック　操作結果＝飲んだ分だけ残量が減る。
道具・条件＝「Q で飲む」が表示された注ぐ道具　操作方法＝Q を押す　操作結果＝道具の中の飲み物を飲む。
道具・条件＝ストローを飲み物入りのグラスへ入れる　操作方法＝器の口を狙って左クリック　操作結果＝ストローが器に残る。下端が液面より上なら深く入れ直す。
道具・条件＝液に浸かったストロー　操作方法＝上端までアバターの頭を近づける　操作結果＝グラスを立てたまま少しずつ飲める。
道具・条件＝エッセンス瓶・ラブポーションと開いた器　操作方法＝器の口を狙って左クリックする　操作結果＝風味液が少量入る。クリックするたびに追加できる。
道具・条件＝スプーン・お玉と開いた器　操作方法＝器の口を狙って左クリック。深くすくうときは G 長押し　操作結果＝液体・粉・氷や果物をすくえる。器から外して左クリックで食べ、Q で別の器に注ぐ。
道具・条件＝乾杯の音が設定された器　操作方法＝持った器を別の器に近づけて触れ合わせる　操作結果＝器が触れた音が鳴る。
道具・条件＝グラスの中に立てたバースプーンやストロー　操作方法＝棒に沿って液が入るように配置し、瓶で開口部を狙って左クリック長押し　操作結果＝液が棒に沿って流れると、注いだときの混ざり方や泡立ちが穏やかになる。

ビール瓶・ピッチャーは繰り返し注げます。缶はどの種類も飲んだ分・注いだ分だけ残量が減ります。

■ ビアタップ・ディスペンサー・シャンパンタワーで注ぐ

■ VR

グラスの位置＝壁付けディスペンサーと手に持ったグラス　操作方法＝器の口を注ぎ口の真下へ入れる　注がれる量・液の流れ＝決まった量か、グラスの8割まで注いで止まる。どちらになるかはワールドの設定による。
グラスの位置＝注ぎ口の下にグラスを置き、手に器を持っていないとき　操作方法＝ディスペンサーを Interact　注がれる量・液の流れ＝決まった量を注いで止まる。注ぐ量はワールドの設定によって変わる。
グラスの位置＝固定タップの注ぎ口の下にグラスを置く　操作方法＝レバーを Interact　注がれる量・液の流れ＝一定時間流れる。途中で同じレバーを操作すると止まる。
グラスの位置＝ビアタップと手に持ったグラス　操作方法＝器の口を注ぎ口の真下へ入れる　注がれる量・液の流れ＝標準設定では器の8割まで注ぐ。
グラスの位置＝シャンパンタワー最上段の杯　操作方法＝瓶の口を合わせて傾ける　注がれる量・液の流れ＝頂上の杯が満ちると、あふれた液が下の段へ流れる。

■ デスクトップ

グラスの位置＝壁付けディスペンサーと手に持ったグラス　操作方法＝グラスを持って注ぎ口を狙い、左クリック　注がれる量・液の流れ＝決まった量か、グラスの8割まで注いで止まる。どちらになるかはワールドの設定による。
グラスの位置＝注ぎ口の下にグラスを置き、手に器を持っていないとき　操作方法＝ディスペンサーを左クリックする　注がれる量・液の流れ＝決まった量を注いで止まる。注ぐ量はワールドの設定によって変わる。
グラスの位置＝固定タップの注ぎ口の下にグラスを置く　操作方法＝レバーを狙って左クリック　注がれる量・液の流れ＝一定時間流れる。途中で同じレバーを操作すると止まる。
グラスの位置＝ビアタップと手に持ったグラス　操作方法＝グラスを持って注ぎ口を狙い、左クリック　注がれる量・液の流れ＝標準設定では器の8割まで注ぐ。
グラスの位置＝シャンパンタワー最上段の杯　操作方法＝瓶で杯の口を狙い、左クリック長押し　注がれる量・液の流れ＝頂上の杯が満ちると、あふれた液が下の段へ流れる。

■ 分量を量る

■ VR

ジガーの状態＝ジガーの大小のカップ　操作方法＝使いたい側を上にして置く　計量・注ぎ分けの結果＝上を向いたカップで量れる。
ジガーの状態＝机に立てたジガーと瓶　操作方法＝瓶を傾け、液面が目盛りに達したら起こす　計量・注ぎ分けの結果＝必要な量がジガーに残る。透明な液は内壁の濡れた境目で読む。
ジガーの状態＝量り終えたジガーとグラス・シェーカー　操作方法＝ジガーを持って受ける器へ傾ける　計量・注ぎ分けの結果＝量った液が受ける器へ移る。

■ デスクトップ

ジガーの状態＝ジガーの大小のカップ　操作方法＝ジガーを持って E で上下反転し、右クリックで置く　計量・注ぎ分けの結果＝上を向いたカップで量れる。
ジガーの状態＝机に立てたジガーと瓶　操作方法＝ジガーの口を狙い、左クリック長押し。液面が目盛りに達したら離す　計量・注ぎ分けの結果＝必要な量がジガーに残る。透明な液は内壁の濡れた境目で読む。
ジガーの状態＝量り終えたジガーとグラス・シェーカー　操作方法＝ジガーを持ち、受ける器の口を狙って「注ぐ」で左クリック長押し　計量・注ぎ分けの結果＝量った液が受ける器へ移る。

■ 層を混ぜる・シェイクする

■ VR

道具・条件＝バースプーンまたはストローと、開いたグラス　操作方法＝道具の先を液に入れ、内壁に沿って円を描く　器と中身の変化＝液の層の境目が薄れ、色と味が混ざる。
道具・条件＝泡立て器と、開いたグラス　操作方法＝先を液に入れ、素早く往復させる　器と中身の変化＝泡が立つ。ゆっくり回すと泡を立てずに混ざる。
道具・条件＝バースプーンを器内に残す　操作方法＝器の中で手放す　器と中身の変化＝スプーンが器内に残る。
道具・条件＝2ピース式の本体とふた　操作方法＝逆さにしたふたの口を本体の口に合わせて放す　器と中身の変化＝部品がつながり、密閉して振れる。
道具・条件＝密閉したシェーカー　操作方法＝手に持って振る　器と中身の変化＝中の材料が混ざる。
道具・条件＝2ピース式を開く　操作方法＝左右の手で部品を持ち、引き離す　器と中身の変化＝本体の広い口から注げる。
道具・条件＝3ピース式の本体・ストレーナー・キャップ　操作方法＝本体の広い口で材料を受け、ストレーナー、キャップの順に合わせる　器と中身の変化＝密閉して振れる。
道具・条件＝3ピースシェーカーのキャップまたはストレーナー　操作方法＝外す部品を持って Use。戻すときは合わせ目に近づけて手放す　器と中身の変化＝キャップだけ外すと細い口から注げる。ストレーナーを外すと本体に氷や材料を入れられる。

■ デスクトップ

道具・条件＝バースプーンと、開いたグラス　操作方法＝道具で器の口を狙い、左クリック長押し　器と中身の変化＝液の層の境目が薄れ、色と味が混ざる。
道具・条件＝ストローと、開いたグラス　操作方法＝器の口を狙い、Q 長押し　器と中身の変化＝液の層の境目が薄れ、色と味が混ざる。
道具・条件＝泡立て器と、開いたグラス　操作方法＝飲み物を狙い、左クリック長押し　器と中身の変化＝泡が立つ。短いクリックでは軽く混ざる。
道具・条件＝バースプーンを器内に残す　操作方法＝「Q で置く」で Q　器と中身の変化＝スプーンが器内に残る。
道具・条件＝2ピース式の本体とふた　操作方法＝本体を持ち、ふたを近くに置き、開閉表示で E　器と中身の変化＝部品がつながり、密閉して振れる。
道具・条件＝密閉したシェーカー　操作方法＝「Q 長押しで振る」で Q 長押し。離すと停止　器と中身の変化＝中の材料が混ざる。
道具・条件＝2ピース式を開く　操作方法＝本体を持ち、開閉表示で E　器と中身の変化＝本体の広い口から注げる。
道具・条件＝ストレーナー装着済みの3ピース本体　操作方法＝本体を持ち、キャップが近くにある状態で E　器と中身の変化＝キャップが開閉する。外すとストレーナーの細い口から注げる。
道具・条件＝本体を手動で回す　操作方法＝マウス中央ボタンを押しながら動かす　器と中身の変化＝手動回転中は自動の注ぎ・シェイクが止まる。
道具・条件＝密閉した3ピースシェーカーに材料を足す　操作方法＝本体を持って E でキャップを開け、本体を置く。ストレーナーを左クリックで持ち、ボタンを離してからもう一度左クリックして離す　器と中身の変化＝本体の広い口が開き、液や氷を追加できる。

■ 果肉を濾す・氷や果物を残す

■ VR

道具の位置＝カクテルストレーナーと「注ぐ側」の器　操作方法＝穴あき板を器の口に載せて放す　操作結果＝注いでも氷や果物は元の器に残り、果肉が濾される。
道具の位置＝ストレーナーを付けた3ピースシェーカー　操作方法＝キャップだけ外して注ぐ　操作結果＝氷や果物は本体に残る。
道具の位置＝茶こしと「受ける側」のグラス　操作方法＝網を縁で放すか、注ぐ間は開口部の上に保持する　操作結果＝網を通った液の果肉が減る。
道具の位置＝グラスに載せた茶こし・カクテルストレーナー　操作方法＝道具の柄をつかんで持ち上げる　操作結果＝道具がグラスから外れ、別の器へ移せる。

■ デスクトップ

道具の位置＝カクテルストレーナーと「注ぐ側」の器　操作方法＝ストレーナーで器の口を狙い、取り付け表示で左クリック　操作結果＝注いでも氷や果物は元の器に残り、果肉が濾される。
道具の位置＝ストレーナーを付けた3ピースシェーカー　操作方法＝キャップだけ外し、受ける器を狙って「Q 長押しで注ぐ」で Q を長押し　操作結果＝氷や果物は本体に残る。
道具の位置＝茶こしと「受ける側」のグラス　操作方法＝茶こしで開いたグラスの口を狙い、取り付け表示で左クリック　操作結果＝網を通った液の果肉が減る。
道具の位置＝グラスに載せた茶こし・カクテルストレーナー　操作方法＝道具の柄を狙い、左クリックで持つ　操作結果＝道具がグラスから外れ、別の器へ移せる。

■ 氷を入れる・削る

■ VR

氷と道具＝丸氷・角氷・クラッシュアイスにトングの先を向ける　操作方法＝氷に先端を当てて Use　氷と飲み物の変化＝トングが氷をつかむ。
氷と道具＝氷をつかんだトングとグラス　操作方法＝先端を器の中に入れ、もう一度 Use　氷と飲み物の変化＝氷が器に入る。
氷と道具＝手に持った氷　操作方法＝器の中で手放す　氷と飲み物の変化＝トングを使わずに氷を入れられる。
氷と道具＝アイスピックと氷　操作方法＝爪で突く、または先端を当てて Use　氷と飲み物の変化＝突くたびに氷が少しずつ小さくなる。
氷と道具＝氷や果物の浮いたグラスと空いた器　操作方法＝茶こしやストレーナーを外し、受ける器の口に向けてグラスを傾ける　氷と飲み物の変化＝両方の口を通る氷や果物が液と一緒に移る。

■ デスクトップ

氷と道具＝丸氷・角氷・クラッシュアイスにトングの先を向ける　操作方法＝氷を狙って左クリック　氷と飲み物の変化＝トングが氷をつかむ。
氷と道具＝氷をつかんだトングとグラス　操作方法＝グラスの口を狙い「氷を入れる」で左クリック　氷と飲み物の変化＝氷が器に入る。
氷と道具＝手に持った氷　操作方法＝置き先の目印を器内に合わせ、左クリック　氷と飲み物の変化＝トングを使わずに氷を入れられる。
氷と道具＝アイスピックと氷　操作方法＝氷にひし形を合わせて左クリック　氷と飲み物の変化＝突くたびに氷が少しずつ小さくなる。
氷と道具＝氷や果物の浮いたグラスと空いた器　操作方法＝茶こしやストレーナーを外し、受ける器を狙って「Q 長押しで注ぐ」で Q を長押し　氷と飲み物の変化＝両方の口を通る氷や果物が液と一緒に移る。

■ 飾る・つぶす・食べる

■ VR

素材・条件＝果物・ミントとピンセット　操作方法＝先端を素材に当てて Use　素材の位置・味の変化＝ピンセットが素材をつかむ。手で直接持つこともできる。
素材・条件＝ピンセットで持った素材とグラス　操作方法＝器の中または対応する縁で Use　素材の位置・味の変化＝器に素材が入るか、縁に飾りが付く。
素材・条件＝手で持った飾り　操作方法＝取り付けたい位置で放す　素材の位置・味の変化＝狙った位置に飾りが付く。
素材・条件＝器内の果物・ミントとペストル　操作方法＝ペストルで素材を底や内壁に押し付ける。先端を素材に当てて Use でもよい　素材の位置・味の変化＝押した素材が果汁またはミント液に変わり、器に加わる。
素材・条件＝手で持った食用の果物　操作方法＝果物を自分の口に運ぶ　素材の位置・味の変化＝食べた素材の味が口に残る。素材は設定時間後に戻る。
素材・条件＝持ち上げたグラスの縁に付けた果物　操作方法＝グラスを動かし、飾りを自分または相手の口元に当てる　素材の位置・味の変化＝縁から果物が消え、食べた人の口に味が残る。

■ デスクトップ

素材・条件＝果物・ミントとピンセット　操作方法＝素材を狙って左クリック　素材の位置・味の変化＝ピンセットが素材をつかむ。手で直接持つこともできる。
素材・条件＝ピンセットで持った素材とグラス　操作方法＝器内の丸、または縁のひし形を狙って左クリック　素材の位置・味の変化＝器に素材が入るか、縁に飾りが付く。
素材・条件＝手で持った飾り　操作方法＝器内または縁の目印に合わせて左クリック　素材の位置・味の変化＝狙った位置に飾りが付く。
素材・条件＝器内の果物・ミントとペストル　操作方法＝器内の素材にひし形を合わせ、「つぶす」で左クリック　素材の位置・味の変化＝押した素材が果汁またはミント液に変わる。
素材・条件＝手で持った食用の果物　操作方法＝置き先の目印がない所で左クリック長押し　素材の位置・味の変化＝食べた素材の味が口に残る。素材は設定時間後に戻る。
素材・条件＝ほかの人が手に持つ果物、またはその人が持つグラスの縁の果物　操作方法＝アバターの口を果物に近づける　素材の位置・味の変化＝果物を受け取る操作をせずに食べられ、口に味が残る。

■ 粉を振る・グラスの縁に粉を付ける

■ VR

道具・条件＝塩・砂糖・ココア・シナモン・ナツメグの振り出し容器　操作方法＝穴を水平より下に向け、受ける器の上で振る　見た目と味の変化＝粉が器に入り、中身に素材の味や風味が加わる。
道具・条件＝縁に粉を付けられる空のグラスと粉を入れたシャーレ　操作方法＝グラスを逆さにし、縁を粉に当てて回す　見た目と味の変化＝皿に当てた部分にだけ粉が付く。
道具・条件＝粉が付いたグラスの縁　操作方法＝粉の付いた側を自分の口元に当てる　見た目と味の変化＝口に触れた位置の粉が減り、塩なら塩味、砂糖なら甘味が口に残る。
道具・条件＝模様スプレーがあるワールド　操作方法＝対応する器の表面から40 cm以内でノズルを向け、持ったスプレーを Use　見た目と味の変化＝霧と音が出て、器の表面に設定された模様が付く。

■ デスクトップ

道具・条件＝塩・砂糖・ココア・シナモン・ナツメグの振り出し容器　操作方法＝器の口を狙い、左クリックで少量振り入れる。連続で振るには長押し　見た目と味の変化＝粉が器に入り、中身に素材の味や風味が加わる。
道具・条件＝縁に粉を付けられる空のグラスと粉を入れたシャーレ　操作方法＝空のグラスを持って皿を狙い、左クリックする。グラスを回すには長押しする　見た目と味の変化＝皿に当てた部分にだけ粉が付く。
道具・条件＝粉が付いたグラスの縁　操作方法＝グラスを持ち「飲む」で左クリック　見た目と味の変化＝口に触れた位置の粉が減り、塩なら塩味、砂糖なら甘味が口に残る。
道具・条件＝模様スプレーがあるワールド　操作方法＝対応する器の表面から40 cm以内でノズルを向け、左クリック　見た目と味の変化＝霧と音が出て、器の表面に設定された模様が付く。

■ 味見する・味を測る

■ VR

測る場所・条件＝バースプーンと開いた器の液面　操作方法＝スプーンを浸して引き上げ、滴を空いている手の甲に移す　味見・測定の結果＝液面付近の飲み物を味見用に取る。
測る場所・条件＝滴が付いた手　操作方法＝手の甲を自分の口元に運ぶ　味見・測定の結果＝試料の味と風味が表示される。
測る場所・条件＝味センサーの先端　操作方法＝液の層・グラスの縁・自分の口元へ近づける　味見・測定の結果＝液では味・風味・温度など、縁では粉、口元では飲食後に残った味を読める。「—」は測れない項目を示す。
測る場所・条件＝センサーが LIVE のとき　操作方法＝Use　味見・測定の結果＝HOLD で表示を固定する。もう一度押すと LIVE に戻る。
測る場所・条件＝容器に入った粉　操作方法＝センサーを持ち、先端を粉に向ける　味見・測定の結果＝表示が「粉」に切り替わり、風味を確認できる。
測る場所・条件＝開いた器と自分の口元　操作方法＝飲み口を口元に運び、液がこぼれない角度でしばらく保つ　味見・測定の結果＝香りの演出が出る。液が流れ出さなければ飲み物は減らない。

■ デスクトップ

測る場所・条件＝バースプーンで、ふたや茶こしが液面を覆っていない器を狙う　操作方法＝「E で味見」で E　味見・測定の結果＝液面付近の味と風味が表示される。
測る場所・条件＝味センサー　操作方法＝測りたい位置を画面のまん中に合わせる　味見・測定の結果＝液では味・風味・温度など、縁では粉を読める。「—」は測れない項目を示す。
測る場所・条件＝センサーが LIVE のとき　操作方法＝左クリック　味見・測定の結果＝HOLD で表示を固定する。もう一度押すと LIVE に戻る。
測る場所・条件＝容器に入った粉　操作方法＝粉を画面のまん中に合わせる　味見・測定の結果＝表示が「粉」に切り替わり、風味を確認できる。

■ 温める・冷やす・火を付ける

■ VR

器と道具＝飲み物の入った対応容器と、冷却・加熱エリア　操作方法＝エリアの中で手放す　温度と炎の変化＝加熱エリアでは温まり、冷却エリアでは冷える。
器と道具＝バーナーと開いた器の液面　操作方法＝Use 長押しで先端を液面へ近づける　温度と炎の変化＝先端に炎が出る。表面層のアルコール度数が20%以上なら飲み物に火が付く。
器と道具＝点火中のバーナー　操作方法＝Use を離す　温度と炎の変化＝バーナーの火が消える。
器と道具＝燃えている飲み物と閉められるふた　操作方法＝ふたを閉じる　温度と炎の変化＝飲み物の火が消える。
器と道具＝中身を温めたいグラス・閉じたビール缶　操作方法＝バーナーを持って Use を押し続け、炎を容器の側面に当てる　温度と炎の変化＝中身の温度が上がる。
器と道具＝液面の炎を消す　操作方法＝空いた手か指先を液面の炎に触れさせる　温度と炎の変化＝液面の炎が消え、燃焼が止まる。

■ デスクトップ

器と道具＝飲み物の入った対応容器と、冷却・加熱エリア　操作方法＝エリアの中で右クリックして置く　温度と炎の変化＝加熱エリアでは温まり、冷却エリアでは冷える。
器と道具＝バーナーと開いた器の液面　操作方法＝左クリック長押しで先端を液面へ近づける　温度と炎の変化＝先端に炎が出る。表面層のアルコール度数が20%以上なら飲み物に火が付く。
器と道具＝点火中のバーナー　操作方法＝左ボタンを離す　温度と炎の変化＝バーナーの火が消える。
器と道具＝燃えている飲み物と閉められるふた　操作方法＝開閉表示で E　温度と炎の変化＝飲み物の火が消える。
器と道具＝中身を温めたいグラス・閉じたビール缶　操作方法＝バーナーを持って左クリックを長押しし、炎を容器の側面に当てる　温度と炎の変化＝中身の温度が上がる。

■ レシピを調べる・材料を呼ぶ

■ VR

道具・条件＝レシピ本の左ページ　操作方法＝名前・材料のタブや候補を指して選ぶ　操作結果＝名前・材料で候補を探せる。選んだレシピの分量と作り方が右ページに出る。
道具・条件＝本の検索欄・材料フィルター・ページ送り　操作方法＝検索語を入力、または画面の項目を押す　操作結果＝検索条件が変わる。解除で絞り込みを戻し、前後のページや別のレシピを選べる。
道具・条件＝選んだレシピの「材料を呼ぶ」　操作方法＝本のボタンを押す　操作結果＝空いている実物の材料と道具が近くのマットに届く。
道具・条件＝移動が許可されたマットの端の取っ手　操作方法＝取っ手を Grab して持ち上げる　操作結果＝対応する器や小物がマットに載ったまま移動する。標準のマットは固定されている。
道具・条件＝開いたレシピ本と白紙のドリンクカード　操作方法＝本とカードを別々の手で持ち、本を持つ手で Use　操作結果＝表示中のレシピがもう片方の手のカードに写る。

■ デスクトップ

道具・条件＝レシピ本の左ページ　操作方法＝本を机に置き、タブや候補を左クリック　操作結果＝名前・材料で候補を探せる。選んだレシピの分量と作り方が右ページに出る。
道具・条件＝本の検索欄・材料フィルター・ページ送り　操作方法＝検索語を入力、または項目を左クリック　操作結果＝検索条件が変わる。解除で絞り込みを戻し、前後のページや別のレシピを選べる。
道具・条件＝選んだレシピの「材料を呼ぶ」　操作方法＝置いた本のボタンを左クリック　操作結果＝空いている実物の材料と道具が近くのマットに届く。
道具・条件＝移動が許可されたマットの端の取っ手　操作方法＝取っ手を左クリックして運ぶ　操作結果＝対応する器や小物がマットに載ったまま移動する。標準のマットは固定されている。

■ カクテル名を表示する・飲み物をカードに記録する・再現する

■ VR

道具・条件＝飲み物の入った対応グラス　操作方法＝グラスを立てて手放す　操作結果＝材料の比率と飾りがレシピに合うと、足元にカクテル名と星が出る。
道具・条件＝白紙のカードと飲み物入りの器　操作方法＝カードを器に当てて Use　操作結果＝器の飲み物をドリンクカードに記録する。
道具・条件＝白紙のカードとレシピ本　操作方法＝表示中の本にカードを当てて Use　操作結果＝表示中のレシピをカードに写す。
道具・条件＝カードを持っていないときのレシピ本　操作方法＝本の「カードに写す」を押す　操作結果＝棚の白紙のカードが目の前に来て、表示中のレシピが写る。
道具・条件＝記録済みカードのモード切り替え　操作方法＝グラスから離し、手に持ったカードを見ながら裏返す　操作結果＝作成と再現を切り替える。
道具・条件＝作成モードのカードと対応する空のグラス　操作方法＝カードをグラスに当てて Use　操作結果＝記録した飲み物を作成する。ふたを開け、液や縁の粉が残っていないグラスを使う。
道具・条件＝再現モードのカードとグラス　操作方法＝対象のグラスに当てて Use　操作結果＝再現の開始・終了を切り替える。材料を自分で加えると、ヒントの下に完成までの割合や不足する風味が表示される。
道具・条件＝カードの「ドリンクのパスワード」　操作方法＝背面のボタンを押す　操作結果＝記録済みなら飲み物を表す文字列を表示する。書き込み可能な白紙カードでは文字列を読み込める。
道具・条件＝パスワード画面の入力欄　操作方法＝VRChat キーボードでコピー・貼り付け。読み込むときは「カードに入れる」を押す　操作結果＝コピーした文字列はメモなどに残せる。白紙カードに読み込むと、その飲み物を作成・再現できる。
道具・条件＝アバター用パッケージの送信機能を持つ自分のアバターと白紙カード　操作方法＝アバターメニューでドリンクを選び、持ったカードを送信部にかざす　操作結果＝受信表示の後、選んだ飲み物が書き込まれる。読取専用カードと記録済みカードには上書きできない。

■ デスクトップ

道具・条件＝飲み物の入った対応グラス　操作方法＝グラスを立て、右クリックで置く　操作結果＝材料の比率と飾りがレシピに合うと、足元にカクテル名と星が出る。
道具・条件＝白紙のカードと飲み物入りの器　操作方法＝カードを持ち、器を狙って左クリック　操作結果＝器の飲み物をドリンクカードに記録する。
道具・条件＝白紙のカードとレシピ本　操作方法＝カードで本を狙って左クリック　操作結果＝表示中のレシピをカードに写す。
道具・条件＝カードを持っていないときのレシピ本　操作方法＝本の「カードに写す」を押す　操作結果＝棚の白紙のカードが目の前に来て、表示中のレシピが写る。
道具・条件＝記録済みカードのモード切り替え　操作方法＝カードを持って Q　操作結果＝作成と再現を切り替える。
道具・条件＝作成モードのカードと対応する空のグラス　操作方法＝空のグラスを狙い左クリック　操作結果＝記録した飲み物を作成する。ふたを開け、液や縁の粉が残っていないグラスを使う。
道具・条件＝再現モードのカードとグラス　操作方法＝グラスを狙って左クリック　操作結果＝再現の開始・終了を切り替える。材料を自分で加えると、ヒントの下に完成までの割合や不足する風味が表示される。
道具・条件＝カードの「ドリンクのパスワード」　操作方法＝カードを持って E　操作結果＝記録済みなら飲み物を表す文字列を表示する。書き込み可能な白紙カードでは文字列を読み込める。
道具・条件＝パスワード画面の入力欄　操作方法＝Ctrl+C でコピー、Ctrl+V で貼り付け。読み込むときは「カードに入れる」を左クリック　操作結果＝コピーした文字列はメモなどに残せる。白紙カードに読み込むと、その飲み物を作成・再現できる。
道具・条件＝アバター用パッケージの送信機能を持つ自分のアバターと白紙カード　操作方法＝アバターメニューでドリンクを選び、手に持ったカードと送信部を接触させる　操作結果＝受信表示の後、選んだ飲み物が書き込まれる。読取専用カードと記録済みカードには上書きできない。

■ アバターでオリジナルレシピを使う

同梱の IriseDrinkCardSender.unitypackage を自分のアバターに入れると、アバターのメニューから白紙のドリンクカードにオリジナルレシピを書き込めます。ワールド用の IriseGourmetPrefabs.unitypackage とは別のパッケージで、ワールドではなくアバターのプロジェクトに読み込みます。

■ 導入

Modular Avatar 1.12 以上が必要です。アバターのプロジェクトで、Unity の Assets > Import Package > Custom Package… から IriseDrinkCardSender.unitypackage を全項目インポートします。

■ オリジナルレシピを設定する

1. ワールドで飲み物をドリンクカードに記録し、カードの背面から「ドリンクのパスワード」を開いて、文字列をコピーします。
2. アバターのプロジェクトで「Irise > アバター > ドリンクカードをアバターに付ける」を開き、アバターを選びます。
3. 名前（日本語・英語）を入れ、パスワードを貼り付けて「サークルメニューに追加」を押します。
4. アバターをアップロードします。

■ ワールドで呼び出す

白紙のカードを右手に持ち、サークルメニューで飲み物を選ぶと、カードに書き込まれます。読取専用カードと記録済みカードには書き込めません。

■ 投げてキャッチする

■ VR

対象・条件＝フレア対応の器（グラス・瓶・缶・シェーカーなど）　操作方法＝上に放り、離す瞬間に手首をひねる　道具の動き＝道具が回転する。高く放ると反対の手でも受けられる。
対象・条件＝戻ってきた道具　操作方法＝軌道上で Grab し、近くのグラスに注ぐ　道具の動き＝キャッチ後は注ぐ向きが補正される。
対象・条件＝コライダーのある天板と対応する器　操作方法＝器を立て、底を天板につけた位置から横へ滑らせるように手放す　道具の動き＝器が天板に沿って滑る。手に取るとその場で受け取れる。

■ デスクトップ

対象・条件＝持っている Pickup を投げる　操作方法＝VRChat 標準の右クリック＋F長押し　道具の動き＝持っている道具を投げられる。
対象・条件＝手の届く範囲に来た道具　操作方法＝道具を狙って左クリック　道具の動き＝道具を手に取る。

■ 片付ける・元の位置に戻す

■ VR

対象・条件＝レシピ本の「片付ける」　操作方法＝ボタンを押す　回収・返却時の動作＝その呼び出しで移動した品が元の棚に戻る。
対象・条件＝マット上の材料や道具　操作方法＝マットの片付けボタンを押す　回収・返却時の動作＝誰が呼んだ品でも、対象物を返す。シェーカーの中身も初期状態に戻る。
対象・条件＝ゴミ箱の投入口と使用済みの缶・カード　操作方法＝投入口で手放すか投げ入れる　回収・返却時の動作＝元の位置へ戻る。飲み残した缶も未開封に戻る。書き込み用カードは白紙、作者カードは設定済みの内容に戻る。
対象・条件＝自動返却が有効な道具　操作方法＝移動した道具を机で手放す　回収・返却時の動作＝ワールドで設定された時間の終盤に予告が出て、元の位置に戻る。
対象・条件＝返却予告中の道具　操作方法＝Grab　回収・返却時の動作＝予告が中断し、道具を使い続けられる。
対象・条件＝逆さ返却に対応する器　操作方法＝初期位置から移し、逆さにして手放す　回収・返却時の動作＝返却予告が始まる。
対象・条件＝IGP_ALLInOne のタワー用・全体用返却ボタン　操作方法＝ボタンを Interact　回収・返却時の動作＝ボタンの対象範囲で返却予告が始まる。
対象・条件＝シャンパンタワーの頂上のグラス　操作方法＝持ち上げてから、机やほかの面に載せず、逆さにして空中で手放す　回収・返却時の動作＝タワーの返却可能なグラスに予告が出て、元の段に戻る。
対象・条件＝ゴミ箱へ飛んでいる缶　操作方法＝投入口に着く前に、軌道上で Grab　回収・返却時の動作＝回収を中断し、開封状態と残量を保った缶を受け取る。

■ デスクトップ

対象・条件＝レシピ本の「片付ける」　操作方法＝ボタンを左クリック　回収・返却時の動作＝その呼び出しで移動した品が元の棚に戻る。
対象・条件＝マット上の材料や道具　操作方法＝マットの片付けボタンを左クリック　回収・返却時の動作＝誰が呼んだ品でも、対象物を返す。シェーカーの中身も初期状態に戻る。
対象・条件＝ゴミ箱の投入口と使用済みの缶・カード　操作方法＝缶やカードを口まで運び、右クリックで放す　回収・返却時の動作＝元の位置へ戻る。飲み残した缶も未開封に戻る。書き込み用カードは白紙、作者カードは設定済みの内容に戻る。
対象・条件＝自動返却が有効な道具　操作方法＝移動した道具を右クリックで置く　回収・返却時の動作＝ワールドで設定された時間の終盤に予告が出て、元の位置に戻る。
対象・条件＝返却予告中の道具　操作方法＝道具を狙って左クリック　回収・返却時の動作＝予告が中断し、道具を使い続けられる。
対象・条件＝逆さ返却に対応する器　操作方法＝器を初期位置から移し、逆さで右クリックして放す　回収・返却時の動作＝返却予告が始まる。
対象・条件＝IGP_ALLInOne のタワー用・全体用返却ボタン　操作方法＝ボタンを左クリック　回収・返却時の動作＝ボタンの対象範囲で返却予告が始まる。
対象・条件＝ゴミ箱へ飛んでいる缶　操作方法＝手の届く位置に来た缶を狙い、投入口に着く前に左クリック　回収・返却時の動作＝回収を中断して受け取る。


【04】 How to use the drinks and tools

---
template: howto-en.html
---

In-world text follows your VRChat language setting. It uses Japanese when Japanese is selected and English for other languages.

- Pick up, use and put down a tool
- Pour, spill and sip
- Use a tap, dispenser or champagne tower
- Measure a pour
- Stir layers or shake
- Strain pulp and retain ice or fruit
- Add, shave and melt ice
- Garnish, muddle and eat
- Sprinkle powder or coat a rim
- Taste a sample or inspect a flavour
- Warm, cool or ignite a drink
- Look up recipes and bring ingredients
- Identify, record or reproduce a drink
- Toss and catch
- Clear the mat, use a bin or return an item

■ Pick up, use and put down a tool

■ VR

Target or condition＝A loose tool　Button or motion＝Grab　Result＝You are holding the tool.
Target or condition＝A held tool　Button or motion＝Drop　Result＝The tool leaves your hand. Release it above the tabletop to set it down.
Target or condition＝A held tool’s action　Button or motion＝Use　Result＝Activates the held tool’s prompt.
Target or condition＝A lever or world button　Button or motion＝Interact or press the UI button　Result＝Activates the targeted control.

■ Desktop

Target or condition＝A loose tool　Button or motion＝Aim at the tool, left-click, then release the button　Result＝You are holding the tool.
Target or condition＝A held tool　Button or motion＝Right-click　Result＝The tool leaves your hand. Release it above the tabletop to set it down.
Target or condition＝A held tool’s action　Button or motion＝Left-click　Result＝Activates the held tool’s prompt.
Target or condition＝A lever or world button　Button or motion＝Aim and left-click　Result＝Activates the targeted control.
Target or condition＝A held pickup　Button or motion＝Roll the mouse wheel to move it closer or farther away. I/K, J/L and U/O rotate it on three axes.　Result＝Adjusts the position and angle for placing a tool.
Target or condition＝A shaker body, powder or essence shaker, spoon, tongs, ice pick or muddler　Button or motion＝Hold the middle mouse button　Result＝Temporarily suspends the tool’s assisted motion while you position it.

VRChat keyboard and mouse controls（https://docs.vrchat.com/docs/keyboard-and-mouse）

■ Pour, spill and sip

■ VR

Target or condition＝Hold a closed bottle or sealed can　Button or motion＝Press Use　Result＝Opens the cap or tab. Repeat to close a resealable bottle. A can stays open until returned.
Target or condition＝Hold a bottle, pitcher or open can above a glass　Button or motion＝Tilt the outlet towards the opening　Result＝Liquid enters the glass. Turn the vessel upright to stop.
Target or condition＝Hold a filled glass or an open can　Button or motion＝Bring the open rim to your mouth and tilt it towards you　Result＝You take a sip.
Target or condition＝A sealed carbonated can　Button or motion＝Shake, then press Use　Result＝Built-up foam can spray out as the tab opens.
Target or condition＝A straw and a filled glass　Button or motion＝Lower the tip into the drink and release　Result＝The straw stays in the vessel. Lower it if the tip sits above the liquid.
Target or condition＝A straw with its lower tip submerged　Button or motion＝Keep your mouth near its upper end　Result＝You sip gradually with the glass upright.
Target or condition＝An essence bottle or Love Potion over an open vessel　Button or motion＝Point the holes down over the vessel and shake once　Result＝Adds a small dose of flavoured liquid. Shake again for another dose.
Target or condition＝A filled glass and another player's mouth　Button or motion＝Bring the open rim to their mouth and tilt the glass towards them　Result＝The other player can sip from the glass.
Target or condition＝A spoon or ladle and an open vessel　Button or motion＝Dip it in and lift it level　Result＝Scoops up liquid, powder, ice or fruit. Bring it to your mouth to eat, or tilt it over another vessel.
Target or condition＝Vessels with a clink sound　Button or motion＝Tap the held vessel against another　Result＝The vessels clink.
Target or condition＝A spoon or straw standing in the receiving glass　Button or motion＝Tilt the bottle so the stream runs along the stick　Result＝A stream that runs along the stick mixes more gently and produces less foam.

■ Desktop

Target or condition＝Hold a closed bottle or sealed can　Button or motion＝Press E to open separately, or start drinking or pouring to open automatically　Result＝Opens the cap or tab. Repeat to close a resealable bottle. A can stays open until returned.
Target or condition＝Aim a bottle or pitcher at the opening until “pour” appears　Button or motion＝Hold left-click　Result＝Fills the glass. At the “spill” prompt the stream misses it.
Target or condition＝Aim a glass or can at another opening until the Q pour prompt appears　Button or motion＝Hold Q　Result＝Pours from the held glass or can into the targeted vessel.
Target or condition＝Finish pouring or correct a spill　Button or motion＝Release the left button or Q　Result＝Stops the flow so you can aim again.
Target or condition＝Hold a filled glass or an open can　Button or motion＝Left-click at “drink”　Result＝You take a sip.
Target or condition＝A pour-first pickup showing “Press Q to drink”　Button or motion＝Press Q　Result＝Takes a sip from that pickup.
Target or condition＝A straw and a filled glass　Button or motion＝Aim at the opening and left-click　Result＝The straw stays in the vessel. Lower it if the tip sits above the liquid.
Target or condition＝A straw with its lower tip submerged　Button or motion＝Move your avatar’s head near the upper end　Result＝You sip gradually with the glass upright.
Target or condition＝An essence bottle or Love Potion over an open vessel　Button or motion＝Aim at the opening and left-click　Result＝Adds a small dose of flavoured liquid. Click again for another dose.
Target or condition＝A spoon or ladle and an open vessel　Button or motion＝Aim at the opening and left-click. Hold G to scoop deeper　Result＝Scoops up liquid, powder, ice or fruit. Aim away and left-click to eat, or press Q to pour into another vessel.
Target or condition＝Vessels with a clink sound　Button or motion＝Move the held vessel into contact with another　Result＝The vessels clink.
Target or condition＝A spoon or straw standing in the receiving glass　Button or motion＝Position the stick in the stream, aim the bottle at the opening and hold left-click　Result＝A stream that runs along the stick mixes more gently and produces less foam.

Beer bottles and pitchers can supply repeated pours, but a can runs out.

Prefab reference　Glasses · Beer and wine · Cans · Straws · Spoons and ladles

■ Use a tap, dispenser or champagne tower

■ VR

Target or condition＝A wall dispenser and a held glass　Button or motion＝Move the opening directly below the spout　Result＝Depending on its mode, the dispenser pours a fixed measure or fills the glass, then stops automatically.
Target or condition＝A glass below a wall dispenser, with your hands free　Button or motion＝Interact with the dispenser　Result＝The dispenser pours a fixed measure and stops.
Target or condition＝A glass resting below a fixed tap　Button or motion＝Interact with the lever　Result＝The tap runs for a few seconds. Operate the lever again to stop it early.
Target or condition＝A beer tap and a held glass　Button or motion＝Move the opening directly below the spout　Result＝The tap fills the glass.
Target or condition＝The top cup of a champagne tower　Button or motion＝Tilt the bottle over the cup　Result＝Once the top cup fills, the overflow runs into the tier below.

■ Desktop

Target or condition＝A wall dispenser and a held glass　Button or motion＝Hold the glass, aim at the spout and left-click　Result＝Depending on its mode, the dispenser pours a fixed measure or fills the glass, then stops automatically.
Target or condition＝A glass below a wall dispenser, with your hands free　Button or motion＝Left-click the dispenser　Result＝The dispenser pours a fixed measure and stops.
Target or condition＝A glass resting below a fixed tap　Button or motion＝Aim at the lever and left-click　Result＝The tap runs for a few seconds. Operate the lever again to stop it early.
Target or condition＝A beer tap and a held glass　Button or motion＝Hold the glass, aim at the spout and left-click　Result＝The tap fills the glass.
Target or condition＝The top cup of a champagne tower　Button or motion＝Aim a bottle at the top opening and hold left-click　Result＝Once the top cup fills, the overflow runs into the tier below.

Prefab reference　Beer and soda taps · Wall-mounted dispenser · Champagne tower

■ Measure a pour

For a recipe calling for whole egg, use five parts egg white to three parts yolk by volume.

■ VR

Target or condition＝The two ends of a jigger　Button or motion＝Turn the desired end upwards and set it down　Result＝The upper cup is ready to measure.
Target or condition＝A bottle and a jigger standing on the counter　Button or motion＝Tilt the bottle, then straighten it when the level reaches the mark　Result＝For clear liquid, read the wet boundary on the wall.
Target or condition＝A measured portion and a serving glass or shaker　Button or motion＝Pick up the jigger and tip it into the receiving vessel　Result＝Transfers the measured portion.

■ Desktop

Target or condition＝The two ends of a jigger　Button or motion＝Hold the jigger, press E to flip and right-click to set down　Result＝The upper cup is ready to measure.
Target or condition＝A bottle and a jigger standing on the counter　Button or motion＝Aim at the jigger and hold left-click. Release at the mark　Result＝For clear liquid, read the wet boundary on the wall.
Target or condition＝A measured portion and a serving glass or shaker　Button or motion＝Hold the jigger, aim at the receiving opening and hold left-click at “pour”　Result＝Transfers the measured portion.

The two models pair 30 mL with 45 or 60 mL. Intermediate marks are 10 and 20 on the 30 mL end, 15 and 30 on the 45 mL end, and 15, 30 and 45 on the 60 mL end. The rim marks full capacity.

Prefab reference　Measuring jiggers

■ Stir layers or shake

■ VR

Target or condition＝A bar spoon or straw and an open glass　Button or motion＝Immerse the tip and trace circles along the inside wall　Result＝The boundaries between layers fade as colour and flavour mix.
Target or condition＝A mini whisk and an open glass　Button or motion＝Immerse the tip and move it back and forth quickly　Result＝Whips up foam. Slow circles mix without foam.
Target or condition＝Leave the bar spoon in the vessel　Button or motion＝Release it inside the vessel　Result＝The spoon stays in the vessel.
Target or condition＝The body and lid of a two-piece shaker　Button or motion＝Invert the lid, align the two openings and release　Result＝Joins the two pieces for shaking.
Target or condition＝A sealed shaker　Button or motion＝Shake by hand　Result＝Mixes the ingredients.
Target or condition＝Open a two-piece shaker　Button or motion＝Hold a piece in each hand and pull apart　Result＝Opens the wide mouth for pouring.
Target or condition＝The body, strainer and cap of a three-piece shaker　Button or motion＝Fill the open body, then fit the strainer and cap　Result＝Seals the assembly for shaking.
Target or condition＝The cap or strainer of a three-piece shaker　Button or motion＝Grab the part and press Use. Release it at its seat to reattach it.　Result＝Removing the cap opens the narrow outlet. Removing the strainer opens the body for ingredients and ice.

■ Desktop

Target or condition＝A bar spoon and an open glass　Button or motion＝Aim the tool at the opening and hold left-click　Result＝The boundaries between layers fade as colour and flavour mix.
Target or condition＝A straw and an open glass　Button or motion＝Aim at the opening and hold Q　Result＝The boundaries between layers fade as colour and flavour mix.
Target or condition＝A mini whisk and an open glass　Button or motion＝Aim at the drink and hold left-click　Result＝Whips up foam. A short click mixes gently.
Target or condition＝Leave the bar spoon in the vessel　Button or motion＝Press Q at the placement prompt　Result＝The spoon stays in the vessel.
Target or condition＝The body and lid of a two-piece shaker　Button or motion＝Hold the body near its matching lid and press E at the lid prompt　Result＝Joins the two pieces for shaking.
Target or condition＝A sealed shaker　Button or motion＝Hold Q at the shake prompt. Release to stop　Result＝Mixes the ingredients.
Target or condition＝Open a two-piece shaker　Button or motion＝Hold the body and press E at the lid prompt　Result＝Opens the wide mouth for pouring.
Target or condition＝A three-piece body with its strainer fitted　Button or motion＝Hold the body near the matching cap and press E at the lid prompt　Result＝Toggles the cap. With the cap open, pour through the strainer’s neck.
Target or condition＝Rotate the shaker body manually　Button or motion＝Hold the middle mouse button and move the mouse　Result＝Manual rotation suspends assisted pouring and shaking.
Target or condition＝A closed three-piece shaker that needs more ingredients　Button or motion＝Hold the body, press E to open the cap, then put the body down. Left-click to pick up the strainer, release the button, then click again and move the strainer away.　Result＝The wide opening is exposed so you can add liquid and ice.

Prefab reference　Two-piece shaker · Three-piece shaker · Bar spoon · Mini whisk

■ Strain pulp and retain ice or fruit

■ VR

Target or condition＝Cocktail strainer and 「pouring vessel」　Button or motion＝Seat the perforated plate in the opening and release　Result＝When you pour, ice and fruit stay behind and pulp is filtered out.
Target or condition＝A three-piece shaker with its strainer fitted　Button or motion＝Remove only the cap and pour　Result＝Ice and fruit stay in the body.
Target or condition＝Tea strainer and 「receiving glass」　Button or motion＝Release the basket at the rim or hold it above the opening while pouring　Result＝Liquid passing through the mesh loses pulp and some of its thickness.
Target or condition＝A tea or cocktail strainer seated on a vessel　Button or motion＝Pick up the handle and lift it away.　Result＝The strainer detaches and can be moved to another vessel.

■ Desktop

Target or condition＝Cocktail strainer and 「pouring vessel」　Button or motion＝Aim the strainer at the opening and left-click at the attachment prompt　Result＝When you pour, ice and fruit stay behind and pulp is filtered out.
Target or condition＝A three-piece shaker with its strainer fitted　Button or motion＝Remove only the cap, aim at the receiving vessel and hold Q at the pour prompt　Result＝Ice and fruit stay in the body.
Target or condition＝Tea strainer and 「receiving glass」　Button or motion＝Aim the tea strainer at the open glass and left-click to attach　Result＝Liquid passing through the mesh loses pulp and some of its thickness.
Target or condition＝A tea or cocktail strainer seated on a vessel　Button or motion＝Aim at the handle and left-click to pick it up.　Result＝The strainer detaches and can be moved to another vessel.

Prefab reference　Cocktail strainer · Tea strainer

■ Add, shave and melt ice

■ VR

Target or condition＝Point the ice tongs at round ice, a cube or crushed ice　Button or motion＝Touch the ice with the tips and press Use　Result＝The tongs grip a piece.
Target or condition＝Loaded tongs and a glass　Button or motion＝Move the tips into the glass and press Use again　Result＝Places the ice in the vessel.
Target or condition＝A piece of ice held directly　Button or motion＝Release inside the vessel　Result＝Places the ice directly into the vessel.
Target or condition＝An ice pick and a piece of ice　Button or motion＝Strike with the prongs or touch and press Use　Result＝Each hit makes the ice a little smaller.
Target or condition＝A glass with floating ice or fruit and a receiving vessel　Button or motion＝Remove any strainer and tilt the glass over the receiving opening　Result＝Ice or fruit that fits through both openings can travel with the liquid.

■ Desktop

Target or condition＝Point the ice tongs at round ice, a cube or crushed ice　Button or motion＝Aim at the ice and left-click　Result＝The tongs grip a piece.
Target or condition＝Loaded tongs and a glass　Button or motion＝Aim at the opening and left-click at “add ice”　Result＝Places the ice in the vessel.
Target or condition＝A piece of ice held directly　Button or motion＝Aim the placement marker inside the vessel and left-click　Result＝Places the ice directly into the vessel.
Target or condition＝An ice pick and a piece of ice　Button or motion＝Aim the diamond at the ice and left-click　Result＝Each hit makes the ice a little smaller.
Target or condition＝A glass with floating ice or fruit and a receiving vessel　Button or motion＝Remove any strainer, aim at the opening and hold Q at the pour prompt　Result＝Ice or fruit that fits through both openings can travel with the liquid.

Ice melts in the drink and cools it.

Prefab reference　Round ice · Ice buckets · Ice tongs · Ice pick

■ Garnish, muddle and eat

■ VR

Target or condition＝Fruit or mint and garnish tweezers　Button or motion＝Touch the garnish with the tips and press Use　Result＝Grips the garnish.
Target or condition＝Garnish held in the tweezers and a glass　Button or motion＝Press Use inside the vessel or at a compatible rim　Result＝Places it inside or attaches it to the rim.
Target or condition＝A garnish held directly　Button or motion＝Release at the desired placement　Result＝Places the garnish at the selected position.
Target or condition＝Fruit or mint inside a vessel and a muddler　Button or motion＝Press the ingredient against the bottom or inner wall, or touch it with the flat end and press Use　Result＝The ingredient turns into juice or mint liquid in the vessel.
Target or condition＝An edible garnish in your hand　Button or motion＝Bring it to your mouth　Result＝Leaves the garnish’s taste in your mouth.
Target or condition＝Fruit on the rim of a held glass　Button or motion＝Bring the garnish to your mouth or another player’s mouth.　Result＝The person who ate the fruit tastes it.

■ Desktop

Target or condition＝Fruit or mint and garnish tweezers　Button or motion＝Aim at the garnish and left-click　Result＝Grips the garnish.
Target or condition＝Garnish held in the tweezers and a glass　Button or motion＝Aim at the circle inside or the diamond at the rim, then left-click　Result＝Places it inside or attaches it to the rim.
Target or condition＝A garnish held directly　Button or motion＝Aim at the inside or rim marker and left-click　Result＝Places the garnish at the selected position.
Target or condition＝Fruit or mint inside a vessel and a muddler　Button or motion＝Aim the diamond at the ingredient and left-click at “crush”　Result＝The ingredient turns into juice or mint liquid in the vessel.
Target or condition＝An edible garnish in your hand　Button or motion＝Aim away from placement targets and hold left-click　Result＝Leaves the garnish’s taste in your mouth.
Target or condition＝Fruit another player is holding or serving on the rim of a held glass　Button or motion＝Move your avatar’s mouth to the fruit.　Result＝You can eat the fruit directly and taste it.

Prefab reference　Fruit and mint · Garnish tweezers · Muddler · Garnish trays

■ Sprinkle powder or coat a rim

■ VR

Target or condition＝A salt, sugar, cocoa, cinnamon or nutmeg shaker　Button or motion＝Point the holes down and shake over the receiving vessel　Result＝Adds powder to the vessel.
Target or condition＝An eligible empty glass and a dish filled with salt or sugar. For sugar, empty the dish and refill from IGP_PowderShakerSugar　Button or motion＝Invert the glass and roll its rim through the powder　Result＝Coats the part of the rim that touches the powder.
Target or condition＝A coated rim　Button or motion＝Touch the coated side to your mouth　Result＝Powder is consumed where the rim meets the mouth.
Target or condition＝A world with a pattern spray　Button or motion＝Point the held nozzle at a compatible surface within 40 cm and press Use　Result＝The spray applies its pattern to the vessel.

■ Desktop

Target or condition＝A salt, sugar, cocoa, cinnamon or nutmeg shaker　Button or motion＝Aim at the opening and left-click once or hold to repeat　Result＝Adds powder to the vessel.
Target or condition＝An eligible empty glass and a dish filled with salt or sugar　Button or motion＝Aim the empty glass at the dish. Left-click to coat or hold to roll　Result＝Coats the part of the rim that touches the powder.
Target or condition＝A coated rim　Button or motion＝Hold the glass and left-click at “drink”　Result＝Powder is consumed where the rim meets the mouth.
Target or condition＝A world with a pattern spray　Button or motion＝Hold the spray, aim its nozzle at a compatible surface within 40 cm and left-click　Result＝The spray applies its pattern to the vessel.

Prefab reference　Powder shakers · Rimming dishes

■ Taste a sample or inspect a flavour

In LIVE mode, a gold dot shows you where the probe hits the drink or rim.

■ VR

Target or condition＝A bar spoon and an exposed liquid surface　Button or motion＝Dip the bowl, lift it and transfer the droplet to the back of your free hand　Result＝Takes a sample from near the surface without reducing the drink volume.
Target or condition＝The hand carrying the sample　Button or motion＝Bring the back of that hand to your mouth　Result＝Displays the sample’s taste and aroma.
Target or condition＝The probe on the taste sensor　Button or motion＝Move the probe towards a liquid layer, the rim or your own mouth　Result＝Reads the layer’s flavour, aroma and temperature, the coating on the rim, or the taste left in your mouth. A dash means no reading.
Target or condition＝A live sensor reading　Button or motion＝Press Use　Result＝Switches to HOLD to freeze the reading. Repeat to return to LIVE.
Target or condition＝Powder in a container　Button or motion＝Hold the sensor and point its tip at the powder.　Result＝The display reads POWDER and shows its taste and aroma.
Target or condition＝An open vessel containing a drink　Button or motion＝Bring the opening to your mouth and keep it at a non-pouring angle for a moment　Result＝An aroma effect appears without consuming liquid.

■ Desktop

Target or condition＝Aim a bar spoon at a drink with its lid or strainer removed　Button or motion＝Press E at the taste prompt　Result＝Displays surface taste and aroma without reducing the drink volume.
Target or condition＝The taste sensor　Button or motion＝Put the sample point at the centre of the screen　Result＝Reads the layer’s flavour, aroma and temperature, or the coating on the rim. A dash means no reading.
Target or condition＝A live sensor reading　Button or motion＝Left-click　Result＝Switches to HOLD to freeze the reading. Repeat to return to LIVE.
Target or condition＝Powder in a container　Button or motion＝Put the powder at the centre of the screen　Result＝The display reads POWDER and shows its taste and aroma.

Prefab reference　Bar spoon · Taste sensor

■ Warm, cool or ignite a drink

■ VR

Target or condition＝A compatible filled vessel and a heating or cooling area　Button or motion＝Release the vessel inside the area　Result＝The drink warms or cools.
Target or condition＝A burner and an exposed drink surface　Button or motion＝Hold Use and bring the tip to the surface　Result＝Produces a flame at the tip. A surface layer of at least 20% alcohol can ignite.
Target or condition＝A lit burner　Button or motion＝Release Use　Result＝Extinguishes the burner.
Target or condition＝A lit drink with a closable lid　Button or motion＝Close the lid　Result＝Extinguishes the drink.
Target or condition＝A filled glass or a closed beer can　Button or motion＝Hold Use and direct the burner flame at the side of the container.　Result＝The drink warms up.
Target or condition＝A virtual flame on a drink　Button or motion＝Touch the surface flame with an empty avatar hand or fingertip　Result＝The flame goes out and the drink stops burning.

■ Desktop

Target or condition＝A compatible filled vessel and a heating or cooling area　Button or motion＝Right-click to set the vessel inside the area　Result＝The drink warms or cools.
Target or condition＝A burner and an exposed drink surface　Button or motion＝Hold left-click and bring the tip to the surface　Result＝Produces a flame at the tip. A surface layer of at least 20% alcohol can ignite.
Target or condition＝A lit burner　Button or motion＝Release the left button　Result＝Extinguishes the burner.
Target or condition＝A lit drink with a closable lid　Button or motion＝Press E at the open/close prompt to close the lid　Result＝Extinguishes the drink.
Target or condition＝A filled glass or a closed beer can　Button or motion＝Hold the left mouse button with the burner aimed at the side of the container.　Result＝The drink warms up.

Prefab reference　Heating and cooling areas · Burner

■ Look up recipes and bring ingredients

■ VR

Target or condition＝The left page of the recipe book　Button or motion＝Point to a name or ingredient tab and select an entry　Result＝Filters the list by name or ingredients. The selected recipe’s amounts and method appear on the right.
Target or condition＝The book’s search field, ingredient filters and page controls　Button or motion＝Enter text or press a page control　Result＝Changes the results.
Target or condition＝Bring Ingredients on the selected recipe　Button or motion＝Press the book button　Result＝Free stock and tools move to the nearby mat. A dotted line marks items in use.
Target or condition＝The edge grip of a movable mat　Button or motion＝Grab and lift the grip　Result＝Carries eligible items resting on the mat. The stock mat is fixed.
Target or condition＝Open recipe book and a blank drink card　Button or motion＝Hold the book and the card in separate hands. Press Use with the hand holding the book.　Result＝The recipe on the open page is copied to the card in your other hand.

■ Desktop

Target or condition＝The left page of the recipe book　Button or motion＝Set the book down and left-click a tab or result　Result＝Filters the list by name or ingredients. The selected recipe’s amounts and method appear on the right.
Target or condition＝The book’s search field, ingredient filters and page controls　Button or motion＝Enter text or left-click a control　Result＝Changes the results.
Target or condition＝Bring Ingredients on the selected recipe　Button or motion＝Left-click the button on the resting book　Result＝Free stock and tools move to the nearby mat. A dotted line marks items in use.
Target or condition＝The edge grip of a movable mat　Button or motion＝Left-click the grip and carry the mat　Result＝Carries eligible items resting on the mat. The stock mat is fixed.

When the author enters Play Mode or builds the world, the book lists the recipes that can be made with the ingredients in the scene. Each garnish needs the quantity the recipe calls for, and shaken recipes need a shaker.

If the mat is out of reach, the ingredients are placed on the tabletop in front of you.

Prefab reference　Recipe book · Bar mat

■ Identify, record or reproduce a drink

■ VR

Target or condition＝A filled serving glass that supports a nameplate　Button or motion＝Stand the glass upright and release　Result＝Shows the cocktail name and stars at its base when the proportions and garnish match a recipe.
Target or condition＝A blank card and a filled vessel　Button or motion＝Touch the card to the vessel and press Use　Result＝Records the drink on the card.
Target or condition＝A blank card and the recipe book　Button or motion＝Touch the card to the open book and press Use　Result＝Copies the displayed recipe to the card.
Target or condition＝A recorded card’s mode switch　Button or motion＝Hold the card away from the glass, look at it and flip it over　Result＝Switches between Make and Reproduce.
Target or condition＝A card in Make mode and an eligible empty glass　Button or motion＝Touch the card to the glass and press Use　Result＝Makes the saved drink. Use an open glass free of liquid and rim coating.
Target or condition＝A card in Reproduce mode and a glass　Button or motion＝Touch the target glass and press Use　Result＝Starts or ends reproduction. As you add ingredients yourself, the display below the hints shows how far you are from the target and which flavours are missing.
Target or condition＝The card’s drink password　Button or motion＝Press the button on the back　Result＝Shows a recorded drink as text.
Target or condition＝The password text field　Button or motion＝Use Copy or Paste on the VRChat keyboard. Press the import button to load　Result＝A valid string loads the drink onto the blank card for making or reproducing.
Target or condition＝Your own avatar with the drink Contact Sender and a blank card　Button or motion＝Choose the drink in the avatar menu and bring the held card to the sender　Result＝The card stores the selected drink.

■ Desktop

Target or condition＝A filled serving glass that supports a nameplate　Button or motion＝Stand the glass upright and right-click to set it down　Result＝Shows the cocktail name and stars at its base when the proportions and garnish match a recipe.
Target or condition＝A blank card and a filled vessel　Button or motion＝Hold the card, aim at the vessel and left-click　Result＝Records the drink on the card.
Target or condition＝A blank card and the recipe book　Button or motion＝Aim the card at the book and left-click　Result＝Copies the displayed recipe to the card.
Target or condition＝A recorded card’s mode switch　Button or motion＝Hold the card and press Q　Result＝Switches between Make and Reproduce.
Target or condition＝A card in Make mode and an eligible empty glass　Button or motion＝Aim at the empty glass and left-click　Result＝Makes the saved drink. Use an open glass free of liquid and rim coating.
Target or condition＝A card in Reproduce mode and a glass　Button or motion＝Aim at the glass and left-click　Result＝Starts or ends reproduction. As you add ingredients yourself, the display below the hints shows how far you are from the target and which flavours are missing.
Target or condition＝The card’s drink password　Button or motion＝Hold the card and press E　Result＝Shows a recorded drink as text.
Target or condition＝The password text field　Button or motion＝Copy with Ctrl+C or paste with Ctrl+V. Click the import button to load　Result＝A valid string loads the drink onto the blank card for making or reproducing.
Target or condition＝Your own avatar with the drink Contact Sender and a blank card　Button or motion＝Select the drink in the avatar menu and bring the sender and held card into contact　Result＝The card stores the selected drink.

Prefab reference　Drink card · Authored cards · Cocktail nameplate

■ Toss and catch

■ VR

Target or condition＝A flair-enabled vessel, such as a glass, bottle, can or shaker　Button or motion＝Release with a quick wrist spin for a low flip, or toss upwards more strongly for a cross throw　Result＝A low spin stays near the releasing hand. A high toss arcs to the other side of your body so you can catch it with the other hand.
Target or condition＝The returning pickup　Button or motion＝Grab it on its path and pour towards a nearby glass　Result＝The pour gets aim assistance after a flair catch.
Target or condition＝A compatible vessel on a supported countertop　Button or motion＝Keep the vessel upright and release it with a sideways motion along the surface　Result＝The vessel slides across the counter and can be caught.

■ Desktop

Target or condition＝Throw a held pickup　Button or motion＝Use VRChat’s standard right-click + hold F throw control　Result＝Throws the held pickup.
Target or condition＝A pickup within reach　Button or motion＝Aim at the pickup and left-click　Result＝Catches the pickup.

Prefab reference　Spirits · Two-piece shaker

■ Clear the mat, use a bin or return an item

■ VR

Target or condition＝Put Away on the recipe book　Button or motion＝Press the button　Result＝Returns items from that call to their original shelves. Held items stay in their player’s hand.
Target or condition＝Stock and tools resting on the mat　Button or motion＝Press the mat’s return button　Result＝Returns the items on the mat, whoever called them. A returned shaker’s contents reset too.
Target or condition＝A used can or card at a bin opening　Button or motion＝Release at the opening or throw it in　Result＝The item returns home. A can returns sealed, and a writable card is cleared.
Target or condition＝A pickup with timed return enabled　Button or motion＝Move it and release it on the table　Result＝A warning appears before the item returns.
Target or condition＝A pickup showing its return warning　Button or motion＝Grab　Result＝Cancels the warning so you can keep using the pickup.
Target or condition＝A vessel configured for upside-down return　Button or motion＝Move it from home, invert it and release　Result＝Starts the return warning.
Target or condition＝The tower or whole-display return button on IGP_ALLInOne　Button or motion＝Interact with the button　Result＝Starts return warnings for that group.
Target or condition＝Top glass of the supplied champagne tower　Button or motion＝Hold it for more than half a second, turn it upside down and release it clear of any supporting surface.　Result＝Eligible tower glasses show a return warning and go back to their places in the tower.
Target or condition＝A can flying towards a bin　Button or motion＝Grab it along its flight path before it reaches the bin.　Result＝Catching it cancels the return.

■ Desktop

Target or condition＝Put Away on the recipe book　Button or motion＝Left-click the button　Result＝Returns items from that call to their original shelves. Held items stay in their player’s hand.
Target or condition＝Stock and tools resting on the mat　Button or motion＝Left-click the mat’s return button　Result＝Returns the items on the mat, whoever called them. A returned shaker’s contents reset too.
Target or condition＝A used can or card at a bin opening　Button or motion＝Carry it to the opening and right-click to drop　Result＝The item returns home. A can returns sealed, and a writable card is cleared.
Target or condition＝A pickup with timed return enabled　Button or motion＝Move it, then right-click to set it down　Result＝A warning appears before the item returns.
Target or condition＝A pickup showing its return warning　Button or motion＝Aim at the item and left-click　Result＝Cancels the warning so you can keep using the pickup.
Target or condition＝A vessel configured for upside-down return　Button or motion＝Move it away from home, turn it upside down and right-click to drop　Result＝Starts the return warning.
Target or condition＝The tower or whole-display return button on IGP_ALLInOne　Button or motion＝Left-click the button　Result＝Starts return warnings for that group.
Target or condition＝A can in flight towards a bin　Button or motion＝Aim at the can within reach and left-click before it reaches the opening.　Result＝Catching it cancels the return.

Prefab reference　Return bins · Bar mat · Finite cans


【05】 プレハブ仕様

以下のプレハブ名は Unity の Project ウィンドウにある Assets/IriseGourmetPrefabs/Prefab/ からの相対パスです。拡張子は .prefab です。IGP_ALLInOne とセット(IGP_Set…)だけは一つ上の Assets/IriseGourmetPrefabs/ にあります。

■ 作業台と片付け

■ 天板の接地面

机の見た目を作るメッシュとは別に、缶やグラスの底を支える当たり判定が必要です。まず Hierarchy で机を選び、「Irise > テーブルコライダー自動設定」を開きます。配膳面の高さを選んで設定し、シーンを保存します。

当たり判定を手動で置くときは、天板と一緒に動く子にし、上面の高さと外周を合わせます。四角い机なら「Box Collider」の「Is Trigger」をオフにした接地面も使えます。レイヤーは PickupNoEnvironment（14）にします。

■ レシピ本

「Extras/」　IGP_RecipeBook

レシピ本は開いたページを読める高さに置きます。材料を呼び出すには、瓶・ピッチャー・飾り・道具を棚に置き、手の届く天板にバーマットを敷きます。本と材料とマットは自動で関連付けられます。

Play 開始時またはビルド時に、シーンの材料で作れるレシピが本に載ります。飾りを使うレシピは必要な個数の飾りがあるとき、シェイクするレシピはシェーカーもあるときに載ります。果物とペストルがあれば、その果汁を使うレシピと搾り方も載ります。

「材料を呼ぶ」を押すと、棚の材料がマットに並びます。シェイクするレシピではシェーカーとジガー、ステアや層を重ねるレシピではバースプーンも呼び出せます。

■ バーマット

「CocktailTools/」　IGP_BarMat

標準サイズは幅60 cm、奥行き30 cmです。コライダーを設定した机に水平に置き、マット上を空けます。レシピ本は使う人に最も近いマットへ材料と道具を運びます。マットが複数あっても、本と関連付ける作業は要りません。近くにマットがないと、材料は目の前の机に並びます。

「片付け」ボタンは誰が呼んだ品でも、マット上の品を元の場所・初期状態へ戻します。シェーカーの中身も戻るので、調製中の飲み物を残したいときはシェーカーをマットから移します。

マットは標準で固定です。IGP_SetBar と IGP_ALLInOne には、固定のマットと持って運べるマットが1枚ずつ入っています。「BarMatGrip > プレイヤーが移動できる」をオンにすると、端の取っ手が有効になります。取っ手で持ち上げると、載っていた対応の器・飾りも一緒に運べます。

■ ゴミ箱

「Cans/」　IGP_TrashBoxPlastic · IGP_TrashBoxSteel · IGP_TrashBoxWood

樹脂、金属、木の箱は外観違いです。投入口を手の届く高さに置き、上を空けます。缶やカードと結び付ける作業は要りません。

缶を投入口で放すか投げ入れると回収され、最初に配置した棚へ未開封の状態で戻ります。

■ リスポーンの設定と予告

缶や器が戻る位置はシーンに最初に置いた位置です。Unity の「Irise > シーン配置物の管理 > リスポーン設定」で名前または Hierarchy の場所を絞り、対象の行で有効・無効、待ち時間（秒）、持ち主が近い間の延長を選びます。まとめて適用すると、表示中の対象すべてにこの3項目が書き込まれます。

初期設定の対象＝単品の缶、IGP_SetHome・IGP_SetIzakaya・IGP_SetGathering の自動返却対象　棚へ戻るまで＝60秒
初期設定の対象＝IGP_SetBar・IGP_SetCafe・IGP_SetParty の自動返却対象　棚へ戻るまで＝1800秒（30分）

待ち時間の最後の約12秒に予告が出て、予告中につかむと返却を中断できます。「持ち主が近い間の延長」をオンにすると、持ち主が品の近くでそちらを向いている間は返却が延びます。逆さでの返却・返却ボタンの操作

■ グラスと器

プレハブ＝Glasses/IGP_GlassBeerMug　形＝ジョッキ　容量＝320 mL
プレハブ＝Glasses/IGP_GlassCocktail　形＝逆三角形　容量＝90 mL
プレハブ＝Glasses/IGP_GlassCoupe　形＝浅い丸杯　容量＝120 mL
プレハブ＝Glasses/IGP_GlassCup　形＝コップ　容量＝200 mL
プレハブ＝Glasses/IGP_GlassFlute　形＝細長い脚付き　容量＝180 mL
プレハブ＝Glasses/IGP_GlassRocks　形＝背の低い広口　容量＝200 mL
プレハブ＝Glasses/IGP_GlassSake　形＝酒器　容量＝91 mL
プレハブ＝Glasses/IGP_GlassShot　形＝ショット　容量＝30 mL
プレハブ＝Glasses/IGP_GlassTumbler　形＝背の高いグラス　容量＝365 mL
プレハブ＝Glasses/IGP_GlassWine　形＝ワイングラス　容量＝475 mL
プレハブ＝Glasses/IGP_GlassYunomi　形＝湯呑　容量＝170 mL
プレハブ＝Glasses/IGP_PlateWhite　形＝白い浅皿　容量＝304 mL
プレハブ＝Glasses/IGP_GlassMug　形＝マグカップ　容量＝404 mL
プレハブ＝Glasses/IGP_GlassParfait　形＝パフェグラス　容量＝300 mL
プレハブ＝Glasses/IGP_GlassSakazukiLarge　形＝大盃　容量＝1800 mL

表の容量は満杯までの液量です。平らな天板に底を合わせ、飲み口の上に瓶を傾けられる空間を空けます。

湯呑を置くときは Glasses/IGP_GlassYunomi を使います。DrinkSupply/TeaSet/Yunomi は Variant の元になる部品です。

表のどの器にも、縁に粉を付けたり、液面に模様を付けたり、カードに記録した飲み物を再現したりできます。

■ シャンパンタワー

「Glasses/」　IGP_ChampagneTower

五段のタワーです。水平な台に底を合わせ、最上段より上に瓶の口を運べる高さを確保します。

別の大きさで組むときは「Irise > ワールド配置 > シャンパンタワー」で元のグラスを選び、段数を1〜10段から選びます。横幅と段の高さはグラスから自動測定でき、それぞれ個別に手入力もできます。シーン上のグラスをコピー元にすると、そのグラスが頂上に残ります。

■ 缶

フォルダーは Cans/ です。

どの缶も容量350 mL、初期量320 mLです。

中身とプレハブ名＝ドライビール IGP_CanBeerDry　初期温度＝0 °C　アルコール度数＝5.5%　風味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で炭酸が最も強く、苦味は最も弱い
中身とプレハブ名＝IPA IGP_CanBeerIPA　初期温度＝0 °C　アルコール度数＝6.5%　風味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種でホップの風味と苦味が最も強い
中身とプレハブ名＝黒ビール IGP_CanBeerKuro　初期温度＝0 °C　アルコール度数＝8%　風味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で麦芽の風味が最も強く、炭酸は最も弱い
中身とプレハブ名＝生ビール IGP_CanBeerNama　初期温度＝0 °C　アルコール度数＝5%　風味・成分の特徴＝炭酸、ホップ、麦芽。ホップと麦芽の風味が同じ強さ
中身とプレハブ名＝コーラ IGP_CanCola　初期温度＝8 °C　アルコール度数＝0%　風味・成分の特徴＝スパイス、カフェイン、炭酸
中身とプレハブ名＝エナジードリンク IGP_CanEnergyDrink　初期温度＝8 °C　アルコール度数＝0%　風味・成分の特徴＝パイナップル、さくらんぼ、カフェイン、炭酸
中身とプレハブ名＝ジンジャーエール IGP_CanGingerAle　初期温度＝8 °C　アルコール度数＝0%　風味・成分の特徴＝しょうが、炭酸
中身とプレハブ名＝炭酸水 IGP_CanSparklingWater　初期温度＝10 °C　アルコール度数＝0%　風味・成分の特徴＝炭酸

■ 瓶・ピッチャー・ポット

瓶・ピッチャー・ポットは棚の定位置から何度でも使える材料です。下の表の温度・度数・風味は初期値です。

■ ビール・ワイン

フォルダーは DrinkSupply/BeerBottle/ と DrinkSupply/WineBottle/ です。

中身とプレハブ名＝ドライビール IGP_BottleBeerDry　初期温度＝0 °C　アルコール度数＝5.5%　風味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で炭酸が最も強く、苦味は最も弱い
中身とプレハブ名＝IPA IGP_BottleBeerIPA　初期温度＝0 °C　アルコール度数＝6.5%　風味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種でホップの風味と苦味が最も強い
中身とプレハブ名＝黒ビール IGP_BottleBeerKuro　初期温度＝0 °C　アルコール度数＝8%　風味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で麦芽の風味が最も強く、炭酸は最も弱い
中身とプレハブ名＝生ビール IGP_BottleBeerNama　初期温度＝0 °C　アルコール度数＝5%　風味・成分の特徴＝炭酸、ホップ、麦芽。ホップと麦芽の風味が同じ強さ
中身とプレハブ名＝シードル IGP_BottleCidre　初期温度＝20 °C　アルコール度数＝5.5%　風味・成分の特徴＝りんご、炭酸
中身とプレハブ名＝赤ワイン IGP_BottleRedWine　初期温度＝17 °C　アルコール度数＝12.5%　風味・成分の特徴＝ブドウ、ミックスベリー、樽
中身とプレハブ名＝白ワイン IGP_BottleWhiteWine　初期温度＝10 °C　アルコール度数＝12.5%　風味・成分の特徴＝ブドウ、りんご
中身とプレハブ名＝スパークリングワイン IGP_BottleSparklingWine　初期温度＝5 °C　アルコール度数＝12%　風味・成分の特徴＝ブドウ、炭酸
中身とプレハブ名＝梅酒 IGP_BottleUmeshu　初期温度＝20 °C　アルコール度数＝14%　風味・成分の特徴＝アーモンド
中身とプレハブ名＝日本酒 IGP_BottleSake　初期温度＝15 °C　アルコール度数＝15%　風味・成分の特徴＝米

■ 蒸留酒

フォルダーは DrinkSupply/SpiritBottle/ です。

注ぎ口は初めから開いています。

中身とプレハブ名＝アブサン IGP_BottleAbsinthe　初期温度＝20 °C　アルコール度数＝65%　風味・成分の特徴＝ニガヨモギ、スパイス
中身とプレハブ名＝ブランデー IGP_BottleBrandy　初期温度＝20 °C　アルコール度数＝40%　風味・成分の特徴＝ブドウ
中身とプレハブ名＝ジン IGP_BottleGin　初期温度＝20 °C　アルコール度数＝40%　風味・成分の特徴＝ジュニパー
中身とプレハブ名＝ニュートラルスピリッツ IGP_BottleNeutralSpirit　初期温度＝20 °C　アルコール度数＝96%　風味・成分の特徴＝アルコール
中身とプレハブ名＝テキーラ IGP_BottleTequila　初期温度＝20 °C　アルコール度数＝40%　風味・成分の特徴＝アガベ
中身とプレハブ名＝ウォッカ IGP_BottleVodka　初期温度＝20 °C　アルコール度数＝40%　風味・成分の特徴＝アルコール。基本味には苦味と甘味を含む
中身とプレハブ名＝ウイスキー IGP_BottleWhiskey　初期温度＝20 °C　アルコール度数＝40%　風味・成分の特徴＝樽
中身とプレハブ名＝ホワイトラム IGP_BottleWhiteRum　初期温度＝20 °C　アルコール度数＝40%　風味・成分の特徴＝サトウキビ

■ リキュール

フォルダーは DrinkSupply/LiqueurBottle/ です。アプリコットリキュールだけは DrinkSupply/WineBottle/ にあります。

中身とプレハブ名＝アプリコットリキュール IGP_BottleApricotLiqueur　初期温度＝20 °C　アルコール度数＝18%　風味・成分の特徴＝アプリコット
中身とプレハブ名＝ベリーリキュール IGP_BottleBerryLiqueur　初期温度＝20 °C　アルコール度数＝17%　風味・成分の特徴＝ミックスベリー
中身とプレハブ名＝ビターアペリティフ IGP_BottleBitterAperitif　初期温度＝20 °C　アルコール度数＝25%　風味・成分の特徴＝オレンジ
中身とプレハブ名＝コーヒーリキュール IGP_BottleCoffeeLiqueur　初期温度＝20 °C　アルコール度数＝20%　風味・成分の特徴＝コーヒー、カフェイン
中身とプレハブ名＝クリームリキュール IGP_BottleCreamLiqueur　初期温度＝8 °C　アルコール度数＝17%　風味・成分の特徴＝ミルク、ココア
中身とプレハブ名＝ファレルナム IGP_BottleFalernum　初期温度＝20 °C　アルコール度数＝11%　風味・成分の特徴＝ライムピール、アーモンド、しょうが、スパイス
中身とプレハブ名＝ハーブリキュール IGP_BottleHerbalLiqueur　初期温度＝20 °C　アルコール度数＝40%　風味・成分の特徴＝ハーブ
中身とプレハブ名＝ブルーキュラソー IGP_BottleLiqueurBlue　初期温度＝0 °C　アルコール度数＝21%　風味・成分の特徴＝オレンジ
中身とプレハブ名＝メロンリキュール IGP_BottleLiqueurGreen　初期温度＝0 °C　アルコール度数＝25%　風味・成分の特徴＝メロン
中身とプレハブ名＝赤いビターリキュール IGP_BottleLiqueurRed　初期温度＝0 °C　アルコール度数＝20%　風味・成分の特徴＝コリアンダー、キャラウェイシード
中身とプレハブ名＝ライチリキュール IGP_BottleLycheeLiqueur　初期温度＝20 °C　アルコール度数＝18%　風味・成分の特徴＝ライチ
中身とプレハブ名＝マラスキーノリキュール IGP_BottleMaraschinoLiqueur　初期温度＝20 °C　アルコール度数＝30%　風味・成分の特徴＝さくらんぼ、アーモンド
中身とプレハブ名＝オレンジリキュール IGP_BottleOrangeLiqueur　初期温度＝20 °C　アルコール度数＝40%　風味・成分の特徴＝オレンジ
中身とプレハブ名＝ピーチリキュール IGP_BottlePeachLiqueur　初期温度＝20 °C　アルコール度数＝18%　風味・成分の特徴＝桃

■ ベルモット

フォルダーは DrinkSupply/LiqueurBottle/ です。

中身とプレハブ名＝ドライベルモット IGP_BottleDryVermouth　初期温度＝5 °C　アルコール度数＝18%　風味・成分の特徴＝ニガヨモギ
中身とプレハブ名＝スイートベルモット IGP_BottleSweetVermouth　初期温度＝5 °C　アルコール度数＝16%　風味・成分の特徴＝ニガヨモギ

■ 割り材・果汁

フォルダーは DrinkSupply/JuiceBottle/・DrinkSupply/LiqueurBottle/・DrinkSupply/SmallBottle/ です。

中身とプレハブ名＝りんごジュース IGP_BottleAppleJuice　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝りんご
中身とプレハブ名＝クランベリージュース IGP_BottleCranberryJuice　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝クランベリー
中身とプレハブ名＝ジンジャーエール IGP_BottleGingerAle　初期温度＝8 °C　アルコール度数＝0%　風味・成分の特徴＝しょうが、炭酸
中身とプレハブ名＝レモン果汁 IGP_BottleLemonJuice　初期温度＝25 °C　アルコール度数＝0%　風味・成分の特徴＝レモン
中身とプレハブ名＝ライム果汁 IGP_BottleLimeJuice　初期温度＝5 °C　アルコール度数＝0%　風味・成分の特徴＝ライム
中身とプレハブ名＝パイナップルジュース IGP_BottlePineappleJuice　初期温度＝5 °C　アルコール度数＝0%　風味・成分の特徴＝パイナップル
中身とプレハブ名＝トマトジュース IGP_BottleTomatoJuice　初期温度＝10 °C　アルコール度数＝0%　風味・成分の特徴＝トマト

■ ビターズ・シロップ

フォルダーは DrinkSupply/SmallBottle/ です。

中身とプレハブ名＝アロマチックビターズ IGP_BottleAromaticBitters　初期温度＝20 °C　アルコール度数＝45%　風味・成分の特徴＝スパイス
中身とプレハブ名＝オレンジビターズ IGP_BottleOrangeBitters　初期温度＝20 °C　アルコール度数＝45%　風味・成分の特徴＝オレンジピール
中身とプレハブ名＝グレナデンシロップ IGP_BottleGrenadine　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝ザクロ
中身とプレハブ名＝はちみつシロップ IGP_BottleHoneySyrup　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝はちみつ
中身とプレハブ名＝オルジャーシロップ IGP_BottleOrgeat　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝アーモンド
中身とプレハブ名＝パッションフルーツシロップ IGP_BottlePassionFruitSyrup　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝パッションフルーツ
中身とプレハブ名＝ラズベリーシロップ IGP_BottleRaspberrySyrup　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝ミックスベリー
中身とプレハブ名＝シュガーシロップ IGP_BottleSimpleSyrup　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝砂糖の甘味

■ 風味を加える瓶

フォルダーは DrinkSupply/EssenceBottle/ です。

果皮・花・スパイスの風味やラブポーションの効果を少量ずつ加える振り出し瓶です。

中身とプレハブ名＝シトラスピールエッセンス IGP_BottleCitrusPeelEssence　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝シトラスピール
中身とプレハブ名＝フラワーエッセンス IGP_BottleFlowerEssence　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝花
中身とプレハブ名＝バラのエッセンス IGP_BottleRoseEssence　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝バラ
中身とプレハブ名＝スパイスのエッセンス IGP_BottleSpiceEssence　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝スパイス
中身とプレハブ名＝ラブポーション IGP_BottleLovePotion　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝ラブ

■ ワインの瓶モデル

フォルダーは _Parts/GeneratedBottles/ です。

白ワインと赤ワインを繰り返し供給できる完成品です。外観だけを配置する果汁瓶・エッセンス瓶のモデルとは異なり、棚から手に取って使用できます。

中身とプレハブ名＝白ワイン IGP_WhiteWineBottle　初期温度＝10 °C　アルコール度数＝12.5%　風味・成分の特徴＝ブドウ、りんご
中身とプレハブ名＝赤ワイン IGP_WineBottle　初期温度＝17 °C　アルコール度数＝12.5%　風味・成分の特徴＝ブドウ、ミックスベリー、樽

■ エッセンス・果汁の瓶モデル

「_Parts/GeneratedBottles/」　IGP_EssenceBottle · IGP_FruitsJuiceBottle

外観を作るためのモデルです。成分や操作を含む供給瓶をシーンに置くには、材料名の付いた完成品（例：BottleLemonJuice、BottleRoseEssence）を選びます。

■ ピッチャー

フォルダーは DrinkSupply/Pitcher/ です。

レシピで全卵を使うときは、指定量を卵白5：卵黄3に分けます。DrinkSupply/HotPitcher/HotPitcher は中身の入っていない温かい飲み物用ピッチャーです。

中身とプレハブ名＝紅茶 IGP_PitcherBlackTea　初期温度＝60 °C　アルコール度数＝0%　風味・成分の特徴＝紅茶、カフェイン
中身とプレハブ名＝ココナッツミルク IGP_PitcherCoconutMilk　初期温度＝8 °C　アルコール度数＝0%　風味・成分の特徴＝ココナッツ
中身とプレハブ名＝コーヒー IGP_PitcherCoffee　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝コーヒー、カフェイン
中身とプレハブ名＝クリーム IGP_PitcherCream　初期温度＝8 °C　アルコール度数＝0%　風味・成分の特徴＝ミルク
中身とプレハブ名＝卵白 IGP_PitcherEggWhite　初期温度＝8 °C　アルコール度数＝0%　風味・成分の特徴＝卵
中身とプレハブ名＝卵黄 IGP_PitcherEggYolk　初期温度＝8 °C　アルコール度数＝0%　風味・成分の特徴＝卵
中身とプレハブ名＝しょうが汁 IGP_PitcherGingerJuice　初期温度＝20 °C　アルコール度数＝0%　風味・成分の特徴＝しょうが
中身とプレハブ名＝緑茶 IGP_PitcherGreenTea　初期温度＝90 °C　アルコール度数＝0%　風味・成分の特徴＝緑茶、カフェイン
中身とプレハブ名＝烏龍茶 IGP_PitcherOolongTea　初期温度＝8 °C　アルコール度数＝0%　風味・成分の特徴＝紅茶、香ばしさ、カフェイン
中身とプレハブ名＝麦茶 IGP_PitcherBarleyTea　初期温度＝10 °C　アルコール度数＝0%　風味・成分の特徴＝麦芽
中身とプレハブ名＝牛乳 IGP_PitcherMilk　初期温度＝10 °C　アルコール度数＝0%　風味・成分の特徴＝ミルク
中身とプレハブ名＝オレンジジュース IGP_PitcherOrangeJuice　初期温度＝10 °C　アルコール度数＝0%　風味・成分の特徴＝オレンジ
中身とプレハブ名＝炭酸水 IGP_PitcherSparklingWater　初期温度＝10 °C　アルコール度数＝0%　風味・成分の特徴＝炭酸
中身とプレハブ名＝ホットコーヒー IGP_PitcherHotCoffee　初期温度＝80 °C　アルコール度数＝0%　風味・成分の特徴＝コーヒー、カフェイン
中身とプレハブ名＝ホットミルク IGP_PitcherHotMilk　初期温度＝60 °C　アルコール度数＝0%　風味・成分の特徴＝ミルク
中身とプレハブ名＝お湯 IGP_PitcherHotWater　初期温度＝100 °C　アルコール度数＝0%　風味・成分の特徴＝風味なし
中身とプレハブ名＝水 IGP_PitcherWater　初期温度＝0 °C　アルコール度数＝0%　風味・成分の特徴＝風味なし
中身とプレハブ名＝全卵 IGP_PitcherWholeEgg　初期温度＝8 °C　アルコール度数＝0%　風味・成分の特徴＝卵

■ 急須とティーポット

フォルダーは DrinkSupply/TeaSet/ と DrinkSupply/TeaSet/TeaPots/ です。

中身とプレハブ名＝緑茶の急須 IGP_KyusuGreenTea　初期温度＝90 °C　アルコール度数＝0%　風味・成分の特徴＝緑茶、カフェイン
中身とプレハブ名＝紅茶のティーポット IGP_BlackTeaPot　初期温度＝60 °C　アルコール度数＝0%　風味・成分の特徴＝紅茶、カフェイン
中身とプレハブ名＝烏龍茶のティーポット IGP_OolongPot　初期温度＝90 °C　アルコール度数＝0%　風味・成分の特徴＝紅茶、香ばしさ、カフェイン

DrinkSupply/TeaSet/Kyusu は中身の入っていない急須です。

■ ディスペンサー

■ ビアタップ

「Dispensers/」　IGP_BeerTap · IGP_BeerBarrelTap · IGP_TapSparklingWater

卓上のサーバーと樽型のサーバーはどちらも、単品の初期設定では生ビールを出します。IGP_TapSparklingWater は炭酸水を出す卓上のサーバーです。注ぎ口の下にグラスが入る高さで固定します。IGP_SetBar の卓上タップは炭酸水、IGP_SetParty の樽付きタップと IGP_SetIzakaya・IGP_SetGathering の卓上タップは生ビールです。

■ 壁付けディスペンサー

「Dispensers/」　IGP_LiquorDispenser

単品の壁付けディスペンサーには炭酸水が入っています。グラスを手に持って受けるとグラスの8割まで注ぎます。グラスを注ぎ口の下に置き、手ぶらでレバーを操作すると30 mLで止まります。

「Irise > ワールド配置 > ディスペンサー」で中身・定量を選べます。「8割まで」に設定すると、手持ちの対応グラスの8割まで注ぎます。定量を選ぶと、器の空き容量にかかわらず指定量を吐出します。器を手に持たずレバーを押したときは、「8割まで」の装置も登録された定量を出します。設置時は壁または天井に固定し、使うグラスを注ぎ口の下へ差し込める高さにします。

配置ツールでは壁付けと天井吊りを選び、各台の中身、吐出量、列の順を設定できます。シーンビューでは1台なら設置面をクリックし、複数台なら列の両端をドラッグします。天井吊りでは床から注ぎ口までの高さも指定できます。配置済みの装置を選ぶと、中身・吐出量の変更、左右の入れ替え、列への追加ができます。

■ 氷・果物・飾り

■ 丸氷のバケツ

「CocktailTools/Ice/」　IGP_IceBucketRound

丸氷の直径は5.8 cmで、バケツには丸氷が13個入っています。氷がグラスの口を通らないときは口の広い器を選ぶか、アイスピックで削って小さくできます。

■ 角氷・クラッシュアイス・空のバケツ

「CocktailTools/Ice/」　IGP_IceBucketCube · IGP_IceBucketCrushed · IGP_IceBucketEmpty

角氷のバケツには氷が13個、クラッシュアイスのバケツにはトングで取れる氷が16すくい分入っています。クラッシュアイスは口の狭いグラスにも入れられます。空のバケツは別のバケツから移した氷をまとめるのに使えます。

■ アイストング

「CocktailTools/Ice/」　IGP_IceTongs

丸氷、角氷、クラッシュアイスをバケツからグラスへ移せます。

■ アイスピック

「CocktailTools/Ice/」　IGP_IcePick

氷の直径を少しずつ削る道具です。削れる下限は元の体積の10%です。氷がリスポーンすると、配置時の大きさに戻ります。

■ 果物のトレー

「Garnish/Trays/」　IGP_FruitTrayCherry · IGP_FruitTrayLemonHalfSlice · IGP_FruitTrayLemonSlice · IGP_FruitTrayLimeHalfSlice · IGP_FruitTrayLimeSlice · IGP_FruitTrayMintSprig · IGP_FruitTrayOrangeHalfSlice · IGP_FruitTrayOrangeSlice · IGP_FruitTrayPineappleSlice · IGP_FruitTrayPinkGrapefruitHalfSlice · IGP_FruitTrayPinkGrapefruitSlice · IGP_FruitTrayStrawberry · IGP_FruitTrayStrawberryHalf · IGP_FruitTrayCucumberSlice · IGP_FruitTrayGrapefruitPeel · IGP_FruitTrayLemonPeel · IGP_FruitTrayLimePeel · IGP_FruitTrayOlive · IGP_FruitTrayOrangePeel · IGP_FruitTraySoftServe · IGP_FruitTrayVanillaIceCream

単体で置いたトレーは空です。作成ツールでトレーに並べる果物の初期個数は10個で、1〜200個の範囲で選べます。最初から果物を並べておくには「Irise > ワールド配置 > 果物のバット」で果物の種類・個数・大きさ・並べ方を選び、「バットを作って配置」を押します。並べ方は果物の山、リング、らせんなどから選べます。

■ 果物とミント

「Garnish/」　IGP_Cherry · IGP_LemonHalfSlice · IGP_LemonSlice · IGP_LimeHalfSlice · IGP_LimeSlice · IGP_MintSprig · IGP_OrangeHalfSlice · IGP_OrangeSlice · IGP_PineappleSlice · IGP_PinkGrapefruitHalfSlice · IGP_PinkGrapefruitSlice · IGP_Strawberry · IGP_StrawberryHalf · IGP_CucumberSlice · IGP_GrapefruitPeel · IGP_LemonPeel · IGP_LimePeel · IGP_OrangePeel · IGP_Olive

Slice は輪切り、HalfSlice は半月形、StrawberryHalf は半分のいちご、Peel は果皮です。CucumberSlice はきゅうりの輪切り、Olive はピックに刺したオリーブです。食べた素材は標準で5秒後に元の位置に戻ります。

「標準サイズの素材をペストルでつぶしたときに加わる液量」

素材＝レモン・ライム　形と果汁・ミント液の量＝輪切り20 mL、半月切り10 mL
素材＝オレンジ　形と果汁・ミント液の量＝輪切り60 mL、半月切り30 mL
素材＝ピンクグレープフルーツ　形と果汁・ミント液の量＝輪切り40 mL、半月切り20 mL
素材＝いちご　形と果汁・ミント液の量＝丸ごと15 mL、半分8 mL
素材＝チェリー、パイナップル、ミント　形と果汁・ミント液の量＝チェリー10 mL、パイナップル15 mL、ミント5 mL

配置ツールで素材のサイズを変えると、体積に合わせて得られる量も変わります。

■ ソフトクリームとアイス

「Garnish/」　IGP_SoftServe · IGP_VanillaIceCream

ソフトクリームとバニラアイスは手に取れる食用の飾りです。グラスに載せると液面に浮き、皿にも飾れます。

■ フルーツ盛り合わせの皿

「Garnish/FruitPlates/」　IGP_FruitPlate · IGP_FruitPlateDish

IGP_FruitPlate は、いちご・オレンジ・パイナップルを盛った深皿の見本です。IGP_FruitPlateDish は何も盛っていない皿です。盛り合わせは「Irise > 器と小物 > フルーツ盛り合わせの皿」で作れます。

■ 飾りの表示モデル

「_Parts/Garnish/」　IGP_Cherry_Visual · IGP_LemonHalfSlice_Visual · IGP_LemonSlice_Visual · IGP_MintSprig_Visual · IGP_OrangeHalfSlice_Visual · IGP_OrangeSlice_Visual · IGP_PineappleSlice_Visual · IGP_PinkGrapefruitHalfSlice_Visual · IGP_PinkGrapefruitSlice_Visual · IGP_SoftServe_Visual · IGP_StrawberryHalf_Visual · IGP_Strawberry_Visual · IGP_VanillaIceCream_Visual

名前の末尾が「_Visual」のファイルは、形と色だけを表示する部品です。手に取る、食べる、グラスに取り付ける動作を使う場合は、同じ素材名で「_Visual」の付かないプレハブを配置します。

■ 調製・仕上げの道具

■ ジガー

「CocktailTools/」　IGP_Jigger30_60 · IGP_Jigger30_45

上下が独立した計量カップです。標準の Jigger30_60 は30 mL側と60 mL側、Jigger30_45 は30 mL側と45 mL側を備えます。内側の目盛りは、30 mL側が10・20 mL、45 mL側が15・30 mL、60 mL側が15・30・45 mLです。

■ 計量カップ

「CocktailTools/」　IGP_MeasuringCup

50・100・150・200 mL の数字を付けた目盛りがあるカップです。レシピ本の「材料を呼ぶ」でも呼び出されます。

■ 2ピースシェーカー

「CocktailTools/」　IGP_Shaker

本体と小さいふたを対にしたプレハブです。

■ 2ピースの本体とふた

「CocktailTools/」　IGP_ShakerTin · IGP_ShakerLid

ShakerTin は容量728 mLの本体、ShakerLid は容量424 mLの小さい器です。両方とも初期状態は空で、開いた器として液を受けられます。本体とふたを接合して振る動作を使う標準配置には、部品の組み合わせが設定された「CocktailTools/IGP_Shaker」を選びます。

■ 3ピースシェーカー

「CocktailTools/」　IGP_ShakerCobbler

本体、穴あきのストレーナー、キャップの組です。初めは組み上がっており、飲み物は容量500 mLの本体に入ります。

■ 3ピースの本体

「_Parts/ShakerCobbler/」　IGP_Body

容量500 mL、初期状態は空の本体です。組としてのふたの接合・ストレーナー越しの注ぎ・密閉中のシェイクは、3部品とその接合が設定された「ShakerCobbler」で使えます。

■ バースプーン

「CocktailTools/」　IGP_BarSpoon

液に入れてグラスの内壁に沿って回すと、層が混ざります。液面をすくって味見もでき、味見では器の液量は減りません。

■ スプーンとお玉

「CocktailTools/」　IGP_Teaspoon · IGP_DessertSpoon · IGP_Ladle · IGP_SlottedLadle

道具＝ティースプーン　一度にすくえる液体・粉＝5 mL
道具＝デザートスプーン　一度にすくえる液体・粉＝10 mL
道具＝お玉　一度にすくえる液体・粉＝90 mL
道具＝穴あきお玉　一度にすくえる液体・粉＝すくわない（氷や果物だけが残る）

液体や粉と一緒に、氷や果物もすくえます。すくった物は、そのまま口へ運ぶか、傾けて別の器に移せます。

■ ミニ泡立て器

「CocktailTools/」　IGP_MiniWhisk

器の中の果物をつぶし、そのまま飲み物と混ぜて泡立てられます。牛乳の入った飲み物は、泡が多く立ちます。

■ カクテルストレーナー

「CocktailTools/」　IGP_CocktailStrainer

「注ぐ側」のシェーカーやグラスの口に穴あき板を掛けてから傾けます。液は通り、氷や果物は注ぐ側に残ります。果肉を含む液はこされ、果肉に由来する粘りも減ります。

穴あき板は受ける側のグラスにも載せられます。

■ 茶こし

「CocktailTools/」　IGP_TeaStrainer

「受ける側」のグラスの開口部に網を載せるか、その少し上に持って注ぎます。果肉の入った果汁が網を通ると、受けた液の果肉とそれに由来するとろみが減ります。茶こしを注ぐ側の口に載せても濾せます。

■ ペストル

「CocktailTools/」　IGP_CocktailPestle

先に、開いた器の中に適した果物やミントを入れます。ペストルの平らな先端で器の底や内壁に押し付けると、押された素材が果汁またはミント液に変わり、器に加わります。

■ ピンセット

「CocktailTools/」　IGP_CocktailTweezers · IGP_Chopsticks · IGP_DessertFork

手の代わりに先端で果物やミントをつかみ、飾りの向きと位置を決められます。箸の IGP_Chopsticks とデザートフォークの IGP_DessertFork も、ピンセットと同じように使えます。

■ ストロー

CocktailTools/IGP_Straw · CocktailTools/Straws/IGP_StrawCharcoal · CocktailTools/Straws/IGP_StrawCoralSpiral · CocktailTools/Straws/IGP_StrawGrapeSpiral · CocktailTools/Straws/IGP_StrawIvory · CocktailTools/Straws/IGP_StrawJade · CocktailTools/Straws/IGP_StrawLightBlue · CocktailTools/Straws/IGP_StrawMintPinstripe · CocktailTools/Straws/IGP_StrawPink · CocktailTools/Straws/IGP_StrawRaspberrySpiral · CocktailTools/Straws/IGP_StrawSodaSpiral · CocktailTools/Straws/IGP_StrawWhite · CocktailTools/Straws/IGP_StrawYellow · CocktailTools/Straws/IGP_CoupleStraw

どのストローでも飲んだり混ぜたりできます。IGP_CoupleStraw はハート形の2人用ストローで、2人同時にも飲めます。

■ バーナー

「CocktailTools/」　IGP_FireBurner

手に持って Use を押している間だけ先端に炎が出ます。開いた器の表面に近づけると、上層のアルコール度数が20%以上の飲み物に着火できます。炎を容器の側面や閉じた缶に当てると、中身を温められます。

■ 冷却エリアと加熱エリア

「Extras/TemperaturePlate/」　IGP_PlateHeat · IGP_PlateCool

PlateHeat は60 °C、PlateCool は4 °Cに向けて、中に置いた器の飲み物の温度を徐々に変えます。形はなく、熱と冷気の演出だけが見えます。棚やコンロの置く面に合わせて重ねてください。範囲は 24 × 24 cm、高さ 15 cm で、拡大縮小すると演出も一緒に変わります。

演出を隠すときは、DrinkControllersStayEvent の「Effect Mode」を変えます（0 いつも出す、1 器がある間だけ、2 出さない）。

■ 粉の振り出し容器

「CocktailTools/PowderShakers/」　IGP_PowderShakerCinnamon · IGP_PowderShakerCocoa · IGP_PowderShakerNutmeg · IGP_PowderShakerSalt · IGP_PowderShakerSugar · IGP_PowderShakerMatcha

穴から塩・砂糖・ココア・シナモン・ナツメグ・抹茶を少しずつ振り出す道具です。飲み物へ加えると中身の味・風味が変わります。塩や砂糖でグラスの縁を飾るときは、粉の入った皿を使います。粉皿の中身が減ったときは、振り出し容器から補充できます。

■ 粉を入れたシャーレ

「CocktailTools/」　IGP_DishSalt

シャーレには最初に約14.7 mLの塩が入っています。砂糖を使うときは皿を空にし、砂糖の振り出し容器（IGP_PowderShakerSugar）から補充します。机に水平に置き、上を空けます。

■ 提供・記録・計測

■ カクテルの名前札

「Extras/」　IGP_CocktailNamePlate

対応するグラスには名前札が組み込まれています。飲み物を入れ、グラスを立てて手放すと、材料の比率や飾りに合うカクテル名と星が底の周囲に現れます。標準ではグラスから4 m以内で読めます。

別の器に組み込むときは、中身と液量が変わる対応グラスの子に名前札を置きます。単体で机に並べても、隣のグラスは判定の対象になりません。

■ ドリンクカード

「Extras/DrinkCard/」　IGP_DrinkCard

白紙のカードを飲み物の入ったグラスに使うと、その飲み物の層や飾りを記録できます。レシピ本に使うと、表示中のレシピを写せます。記録済みカードは上書きされません。ただし、レシピ本が呼んだカードは、触らずに置いてあれば、押し直したときに表示中のレシピへ書き直されます。

「作成」では、液や縁の粉が残っていない、口の開いたグラスにカードを使います。「再現」ではカードを器に使って開始し、自分で材料を加えると、ヒントの下に完成までの割合や不足する風味が表示されます。「作成」では、器の中にない氷や果物をワールド内の在庫から補います。

カードの背面から「ドリンクのパスワード」を開くと、記録した飲み物を文字列としてコピーできます。文字列をメモなどに残しておけば、別の日に白紙カードへ貼り付けて読み込めます。対応する送信機能を組み込んだ自分のアバターからは、手に持った白紙カードへ飲み物を受け取れます。

四角いカードは「作成」用です。色帯が液の層を、mL表示が総液量を表します。◇は氷、●は果物などの個数、◎は縁の粉、✿は模様、≋は泡です。「再現」に切り替えると丸くなり、色帯の代わりに材料と分量の目安が出ます。

■ 記入済みカード

Extras/DrinkCard/IGP_DrinkCardAuthor · Extras/DrinkCard/Authored/IGP_DrinkCardMojito · Extras/DrinkCard/Authored/IGP_DrinkCardShandy · Extras/DrinkCard/Authored/IGP_DrinkCardVodkaCollins

DrinkCardAuthor はワールド作者が内容を設定する読取専用カードの元です。Authored のモヒート、シャンディ、ウォッカコリンズには飲み物があらかじめ記録されています。口の開いた空のグラスと一緒に置くと、すぐに作成または再現できます。

自作の飲み物を記入済みカードとして配布するには、Unity の「Irise > 器と小物 > 作者のドリンクカード」を開きます。ドリンクのパスワードを貼り付けるか、中身のあるグラスを Hierarchy で選んで「グラスから読み込む」を押します。日本語名または英語名を入力し、「カードを作成」から「シーンに置く」を選びます。同じ名前のカードを選んだ場合は「カードを上書き…」で内容を確認してから置き換えます。

■ 配膳トレー

「Extras/」　IGP_StabilizedTray · IGP_StabilizedTrayWood

器や飾りを載せて運ぶ丸いお盆です。金属と木の 2 種類があります。面の上で放した器は面に立って留まり、運んでも中身はこぼれません。

■ 味センサー

「Extras/TasteSensor/」　IGP_TasteSensor

持ったセンサーの上端を、測りたい「液の層・グラスの縁・自分の口元」へ近づけます。液では先端位置の味や風味のほか、器内の量、温度、粘度などを表示します。縁ではその位置に付いた粉、口元では直前に飲食して口に残った味・風味を読めます。デスクトップでは画面のまん中の物を測り、自分の口元は測れません。

■ 全部入りとセット

IGP_ALLInOne

IGP_ALLInOne は製品の見本を広い場所に並べた配置です。机の高さに底を合わせて置きます。

用途別に器や材料を並べたセットです。内容、回収時間、本・マット・箱の有無はセット別の一覧で確認できます。

IGP_ALLInOne にはシャンパンタワーの対応品をまとめて戻す RespawnButtonTower と、見本全体の対応品を戻す RespawnButtonAll が入っています。

■ 組み込み部品と制作見本

■ 飲み物の量・温度・風味の初期設定

「_Parts/Property/」

器・瓶・ディスペンサーに使う飲み物の設定です。下表は中身のプレハブ自体の初期値です。ワールドにそのまま置く瓶・缶・ピッチャーの設定は、各完成品の表にまとめています。

中身のプレハブ＝アブサン IGP_PropertyAbsinthe　初期温度・液量＝20 °C・320 mL　風味・成分＝ニガヨモギ、スパイス（アルコール65%）
中身のプレハブ＝シードル IGP_PropertyAppleCider　初期温度・液量＝20 °C・320 mL　風味・成分＝りんご、炭酸（アルコール5.5%）
中身のプレハブ＝りんごジュース IGP_PropertyAppleJuice　初期温度・液量＝20 °C・320 mL　風味・成分＝りんご
中身のプレハブ＝アロマチックビターズ IGP_PropertyAromaticBitters　初期温度・液量＝20 °C・200 mL　風味・成分＝スパイス（アルコール45%）
中身のプレハブ＝ドライビール IGP_PropertyBeerDry　初期温度・液量＝0 °C・320 mL　風味・成分＝炭酸、ホップ、麦芽（アルコール5.5%）
中身のプレハブ＝IPA IGP_PropertyBeerIPA　初期温度・液量＝0 °C・320 mL　風味・成分＝炭酸、ホップ、麦芽（アルコール6.5%）
中身のプレハブ＝黒ビール IGP_PropertyBeerKuro　初期温度・液量＝0 °C・320 mL　風味・成分＝炭酸、ホップ、麦芽（アルコール8%）
中身のプレハブ＝生ビール IGP_PropertyBeerNama　初期温度・液量＝0 °C・320 mL　風味・成分＝炭酸、ホップ、麦芽（アルコール5%）
中身のプレハブ＝ベリーリキュール IGP_PropertyBerryLiqueur　初期温度・液量＝20 °C・320 mL　風味・成分＝ミックスベリー（アルコール17%）
中身のプレハブ＝ビターアペリティフ IGP_PropertyBitterAperitif　初期温度・液量＝20 °C・200 mL　風味・成分＝オレンジ（アルコール25%）
中身のプレハブ＝紅茶 IGP_PropertyBlackTea　初期温度・液量＝60 °C・320 mL　風味・成分＝紅茶、カフェイン
中身のプレハブ＝ブルーキュラソー IGP_PropertyBlueCuracao　初期温度・液量＝0 °C・320 mL　風味・成分＝オレンジ（アルコール21%）
中身のプレハブ＝ブランデー IGP_PropertyBrandy　初期温度・液量＝20 °C・200 mL　風味・成分＝ブドウ（アルコール40%）
中身のプレハブ＝チェリー果汁 IGP_PropertyCherryJuice　初期温度・液量＝20 °C・200 mL　風味・成分＝さくらんぼ、果肉
中身のプレハブ＝ココナッツミルク IGP_PropertyCoconutMilk　初期温度・液量＝8 °C・320 mL　風味・成分＝ココナッツ
中身のプレハブ＝コーヒー IGP_PropertyCoffee　初期温度・液量＝20 °C・200 mL　風味・成分＝コーヒー、カフェイン
中身のプレハブ＝コーヒーリキュール IGP_PropertyCoffeeLiqueur　初期温度・液量＝20 °C・200 mL　風味・成分＝コーヒー、カフェイン（アルコール20%）
中身のプレハブ＝コーラ IGP_PropertyCola　初期温度・液量＝8 °C・320 mL　風味・成分＝スパイス、カフェイン、炭酸
中身のプレハブ＝クランベリージュース IGP_PropertyCranberryJuice　初期温度・液量＝20 °C・320 mL　風味・成分＝クランベリー
中身のプレハブ＝クリーム IGP_PropertyCream　初期温度・液量＝8 °C・320 mL　風味・成分＝ミルク
中身のプレハブ＝クリームリキュール IGP_PropertyCreamLiqueur　初期温度・液量＝8 °C・320 mL　風味・成分＝ミルク、ココア（アルコール17%）
中身のプレハブ＝ドライベルモット IGP_PropertyDryVermouth　初期温度・液量＝5 °C・200 mL　風味・成分＝ニガヨモギ（アルコール18%）
中身のプレハブ＝卵白 IGP_PropertyEggWhite　初期温度・液量＝8 °C・320 mL　風味・成分＝卵
中身のプレハブ＝卵黄 IGP_PropertyEggYolk　初期温度・液量＝8 °C・320 mL　風味・成分＝卵
中身のプレハブ＝エナジードリンク IGP_PropertyEnergyDrink　初期温度・液量＝8 °C・320 mL　風味・成分＝パイナップル、さくらんぼ、カフェイン、炭酸
中身のプレハブ＝ファレルナム IGP_PropertyFalernum　初期温度・液量＝20 °C・320 mL　風味・成分＝ライムピール、アーモンド、しょうが、スパイス（アルコール11%）
中身のプレハブ＝ジン IGP_PropertyGin　初期温度・液量＝20 °C・200 mL　風味・成分＝ジュニパー（アルコール40%）
中身のプレハブ＝ジンジャーエール IGP_PropertyGingerAle　初期温度・液量＝8 °C・160 mL　風味・成分＝しょうが、炭酸
中身のプレハブ＝しょうが汁 IGP_PropertyGingerJuice　初期温度・液量＝20 °C・320 mL　風味・成分＝しょうが
中身のプレハブ＝シトラスピールエッセンス IGP_PropertyCitrusPeelEssence　初期温度・液量＝20 °C・320 mL　風味・成分＝シトラスピール
中身のプレハブ＝緑茶 IGP_PropertyGreenTea　初期温度・液量＝60 °C・320 mL　風味・成分＝緑茶、カフェイン
中身のプレハブ＝グレナデンシロップ IGP_PropertyGrenadine　初期温度・液量＝20 °C・200 mL　風味・成分＝ザクロ
中身のプレハブ＝ハーブリキュール IGP_PropertyHerbalLiqueur　初期温度・液量＝20 °C・200 mL　風味・成分＝ハーブ（アルコール40%）
中身のプレハブ＝はちみつシロップ IGP_PropertyHoneySyrup　初期温度・液量＝20 °C・200 mL　風味・成分＝はちみつ
中身のプレハブ＝レモン果汁 IGP_PropertyLemon　初期温度・液量＝25 °C・200 mL　風味・成分＝レモン
中身のプレハブ＝果肉入りレモン果汁 IGP_PropertyLemonPulpJuice　初期温度・液量＝20 °C・200 mL　風味・成分＝レモン、果肉
中身のプレハブ＝ライム果汁 IGP_PropertyLimeJuice　初期温度・液量＝5 °C・200 mL　風味・成分＝ライム
中身のプレハブ＝ラブポーション IGP_PropertyLovePotion　初期温度・液量＝20 °C・320 mL　風味・成分＝ラブ
中身のプレハブ＝ライチリキュール IGP_PropertyLycheeLiqueur　初期温度・液量＝20 °C・320 mL　風味・成分＝ライチ（アルコール18%）
中身のプレハブ＝マラスキーノリキュール IGP_PropertyMaraschinoLiqueur　初期温度・液量＝20 °C・320 mL　風味・成分＝さくらんぼ、アーモンド（アルコール30%）
中身のプレハブ＝メロンリキュール IGP_PropertyMelonLiqueur　初期温度・液量＝0 °C・320 mL　風味・成分＝メロン（アルコール25%）
中身のプレハブ＝牛乳 IGP_PropertyMilk　初期温度・液量＝10 °C・170 mL　風味・成分＝ミルク
中身のプレハブ＝ミント液 IGP_PropertyMintJuice　初期温度・液量＝20 °C・200 mL　風味・成分＝ミント
中身のプレハブ＝オレンジビターズ IGP_PropertyOrangeBitters　初期温度・液量＝20 °C・200 mL　風味・成分＝オレンジピール（アルコール45%）
中身のプレハブ＝フラワーエッセンス IGP_PropertyFlowerEssence　初期温度・液量＝20 °C・320 mL　風味・成分＝花
中身のプレハブ＝オレンジジュース IGP_PropertyOrangeJuice　初期温度・液量＝10 °C・160 mL　風味・成分＝オレンジ
中身のプレハブ＝オレンジリキュール IGP_PropertyOrangeLiqueur　初期温度・液量＝20 °C・200 mL　風味・成分＝オレンジ（アルコール40%）
中身のプレハブ＝果肉入りオレンジ果汁 IGP_PropertyOrangePulpJuice　初期温度・液量＝20 °C・200 mL　風味・成分＝オレンジ、果肉
中身のプレハブ＝オルジャーシロップ IGP_PropertyOrgeat　初期温度・液量＝20 °C・320 mL　風味・成分＝アーモンド
中身のプレハブ＝パッションフルーツシロップ IGP_PropertyPassionFruitSyrup　初期温度・液量＝20 °C・320 mL　風味・成分＝パッションフルーツ
中身のプレハブ＝ピーチリキュール IGP_PropertyPeachLiqueur　初期温度・液量＝20 °C・320 mL　風味・成分＝桃（アルコール18%）
中身のプレハブ＝パイナップルジュース IGP_PropertyPineappleJuice　初期温度・液量＝5 °C・200 mL　風味・成分＝パイナップル
中身のプレハブ＝ピンクグレープフルーツ果汁 IGP_PropertyPinkGrapefruitJuice　初期温度・液量＝20 °C・200 mL　風味・成分＝グレープフルーツ、果肉
中身のプレハブ＝ラズベリーシロップ IGP_PropertyRaspberrySyrup　初期温度・液量＝20 °C・320 mL　風味・成分＝ミックスベリー
中身のプレハブ＝赤いビターリキュール IGP_PropertyRedBitterLiqueur　初期温度・液量＝0 °C・320 mL　風味・成分＝コリアンダー、キャラウェイシード（アルコール20%）
中身のプレハブ＝赤ワイン IGP_PropertyRedWine　初期温度・液量＝17 °C・320 mL　風味・成分＝ブドウ、ミックスベリー、樽（アルコール12.5%）
中身のプレハブ＝バラのエッセンス IGP_PropertyRoseEssence　初期温度・液量＝20 °C・320 mL　風味・成分＝バラ
中身のプレハブ＝シュガーシロップ IGP_PropertySimpleSyrup　初期温度・液量＝20 °C・200 mL　風味・成分＝砂糖の甘味
中身のプレハブ＝炭酸水 IGP_PropertySparklingWater　初期温度・液量＝10 °C・160 mL　風味・成分＝炭酸
中身のプレハブ＝スパークリングワイン IGP_PropertySparklingWine　初期温度・液量＝5 °C・200 mL　風味・成分＝ブドウ、炭酸（アルコール12%）
中身のプレハブ＝スパイスのエッセンス IGP_PropertySpiceEssence　初期温度・液量＝20 °C・320 mL　風味・成分＝スパイス
中身のプレハブ＝いちご果汁 IGP_PropertyStrawberryJuice　初期温度・液量＝20 °C・200 mL　風味・成分＝いちご、果肉
中身のプレハブ＝スイートベルモット IGP_PropertySweetVermouth　初期温度・液量＝5 °C・200 mL　風味・成分＝ニガヨモギ（アルコール16%）
中身のプレハブ＝テキーラ IGP_PropertyTequila　初期温度・液量＝20 °C・200 mL　風味・成分＝アガベ（アルコール40%）
中身のプレハブ＝ウォッカ IGP_PropertyVodka　初期温度・液量＝20 °C・200 mL　風味・成分＝アルコール（アルコール40%）
中身のプレハブ＝水 IGP_PropertyWater　初期温度・液量＝0 °C・1000 mL　風味・成分＝味や風味を加えずに冷やし、薄める
中身のプレハブ＝ウイスキー IGP_PropertyWhiskey　初期温度・液量＝20 °C・200 mL　風味・成分＝樽（アルコール40%）
中身のプレハブ＝ホワイトラム IGP_PropertyWhiteRum　初期温度・液量＝20 °C・200 mL　風味・成分＝サトウキビ（アルコール40%）
中身のプレハブ＝白ワイン IGP_PropertyWhiteWine　初期温度・液量＝10 °C・320 mL　風味・成分＝ブドウ、りんご（アルコール12.5%）
中身のプレハブ＝全卵 IGP_PropertyWholeEgg　初期温度・液量＝8 °C・320 mL　風味・成分＝卵

「液量と注ぎ足し」　ビール用の中身4種は使った分だけ液量が減り、ほかの飲み物を受けて味が変わります。コーラ・エナジードリンクの中身は液量が減り、味は固定です。チェリー・ピンクグレープフルーツ・いちご・果肉入りレモン・果肉入りオレンジ・ミントは、ペストルで素材をつぶしたときに移す液の設定です。移る量は素材ごとに決まり、表の初期量とは別です。

■ 風味成分とプレハブ名の対応

「_Parts/Flavor/」

分類＝口当たり・演出　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorAlcohol（アルコール） IGP_DrinkFlavorCaffeine（カフェイン） IGP_DrinkFlavorSparkling（炭酸） IGP_DrinkFlavorPulp（果肉） IGP_DrinkFlavorMellow（まろやかさ）
分類＝柑橘　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorLemon（レモン） IGP_DrinkFlavorLime（ライム） IGP_DrinkFlavorOrange（オレンジ） IGP_DrinkFlavorGrapefruit（グレープフルーツ） IGP_DrinkFlavorBitterOrange（ビターオレンジ）
分類＝皮・花　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorCitrusPeel（シトラスピール） IGP_DrinkFlavorLemonPeel（レモンピール） IGP_DrinkFlavorLimePeel（ライムピール） IGP_DrinkFlavorOrangePeel（オレンジピール） IGP_DrinkFlavorGrapefruitPeel（グレープフルーツ皮） IGP_DrinkFlavorOrangeBlossom（オレンジピール） IGP_DrinkFlavorSakura（桜） IGP_DrinkFlavorRose（バラ）
分類＝果物　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorApple（りんご） IGP_DrinkFlavorCider（りんご） IGP_DrinkFlavorGrape（ブドウ） IGP_DrinkFlavorWine（ワイン） IGP_DrinkFlavorPeach（桃） IGP_DrinkFlavorCherry（さくらんぼ） IGP_DrinkFlavorMelon（メロン）
分類＝ベリー類　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorBerry（ミックスベリー） IGP_DrinkFlavorCranberry（クランベリー） IGP_DrinkFlavorRaspberry（ミックスベリー） IGP_DrinkFlavorStrawberry（いちご）
分類＝熱帯果実など　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorLychee（ライチ） IGP_DrinkFlavorPassionFruit（パッションフルーツ） IGP_DrinkFlavorPineapple（パイナップル） IGP_DrinkFlavorPomegranate（ザクロ） IGP_DrinkFlavorCoconut（ココナッツ）
分類＝茶・乳製品など　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorBlackTea（紅茶） IGP_DrinkFlavorGreenTea（緑茶） IGP_DrinkFlavorCoffee（コーヒー） IGP_DrinkFlavorCocoa（ココア） IGP_DrinkFlavorMilk（ミルク） IGP_DrinkFlavorCream（ミルク） IGP_DrinkFlavorEgg（卵）
分類＝香草・スパイス　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorHerb（ハーブ） IGP_DrinkFlavorMint（ミント） IGP_DrinkFlavorJuniper（ジュニパー） IGP_DrinkFlavorWormwood（ニガヨモギ） IGP_DrinkFlavorGinger（しょうが） IGP_DrinkFlavorCinnamon（シナモン） IGP_DrinkFlavorSpice（スパイス） IGP_DrinkFlavorNutmeg（ナツメグ） IGP_DrinkFlavorCoriander（コリアンダー） IGP_DrinkFlavorCarawaySeed（キャラウェイシード）
分類＝酒の原料・樽など　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorMalt（麦芽） IGP_DrinkFlavorHop（ホップ） IGP_DrinkFlavorAgave（アガベ） IGP_DrinkFlavorSugarcane（サトウキビ） IGP_DrinkFlavorOak（樽）
分類＝その他の風味　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorAlmond（アーモンド） IGP_DrinkFlavorHoney（はちみつ） IGP_DrinkFlavorRoasted（香ばしさ） IGP_DrinkFlavorLove（ラブ）

中身に組み込む風味成分です。果実や香草の成分は風味を表し、甘味・酸味・苦味などは中身側の値で調整します。ひとつの液の層には通常の風味を5種類まで保持できます。

成分＝柑橘の皮　味・見た目への影響と設定方法＝飲み物の作成ツールはレモン・ライム・オレンジ・グレープフルーツの各ピールを、シトラスピールとその果実の風味の組み合わせで登録します。
成分＝以前の素材名からの読み替え　味・見た目への影響と設定方法＝作成ツールでビターオレンジはシトラスピールとオレンジを組み合わせ、苦味を別に設定します。ワインの風味をブドウ、ラズベリーをベリー、オレンジの花をオレンジピール、クリームを牛乳、サイダーをりんごの風味に読み替えます。飲み物の甘味・酸味・苦味・度数はそれぞれの中身で決まります。

■ 模様を付けるグラス・クリーム・スプレー

「_Parts/SurfacePatterns/」

液体や器の表面に表示する模様のプリセットです。模様スプレーを対応する器へ向けて使うと模様が付きます。固定ボタンに割り当てた場合はボタンで付けられます。器は模様を最大4個まで保持します。

IGP_PatternGlass は模様の見本用のグラスで、容量200 mL、最初からコーヒー色の液が140 mL入っています。IGP_PatternCream は手に取ってグラスに浮かべるクリームです。

プレハブ＝IGP_PatternSpray0　噴き付ける模様＝ラテアートのハート　模様が加える味＝甘味
プレハブ＝IGP_PatternSpray1　噴き付ける模様＝フルーツソース　模様が加える味＝甘味・酸味
プレハブ＝IGP_PatternSpray2　噴き付ける模様＝チョコソース　模様が加える味＝甘味・苦味
プレハブ＝IGP_PatternSpray3　噴き付ける模様＝ビターズの星　模様が加える味＝苦味・甘味
プレハブ＝IGP_PatternSpray4　噴き付ける模様＝コーヒーの三日月　模様が加える味＝苦味
プレハブ＝IGP_PatternSpray5　噴き付ける模様＝バタフライピーの雪の結晶　模様が加える味＝追加の味なし
プレハブ＝IGP_PatternSpray6　噴き付ける模様＝ビターズのコウモリ　模様が加える味＝苦味・甘味
プレハブ＝IGP_PatternSpray7　噴き付ける模様＝ビターズの Cheers　模様が加える味＝苦味・甘味
プレハブ＝IGP_PatternSpray8　噴き付ける模様＝コーヒーの音符　模様が加える味＝苦味
プレハブ＝IGP_PatternSpray9　噴き付ける模様＝カラーチョコスプレー　模様が加える味＝甘味
プレハブ＝IGP_PatternSpray10　噴き付ける模様＝食用ラメ　模様が加える味＝追加の味なし

器がリスポーンすると、模様はワールド作者が器に設定した初期状態に戻ります。

Unity の「Irise > 器と小物 > 模様のスプレー」で柄を選び、「シーンに置く」を押すと、その柄のスプレーを追加できます。

■ 粉を付けられるグラスのモデル

「_Parts/PowderSystem/GeneratedGlasses/」

飲み口の形に合わせた縁取り用の器です。来場者に提供するときは Glasses 内から使いたい形の完成品を選べます。

下表はこのフォルダーの器の容量です。Glasses フォルダーにある同じ形の完成品とは容量が異なります。

縁取り用プレハブ＝IGP_PowderCocktailGlass　形＝カクテルグラス　容量＝157 mL
縁取り用プレハブ＝IGP_PowderCoupeGlass　形＝クープ　容量＝160 mL
縁取り用プレハブ＝IGP_PowderFluteGlass　形＝フルート　容量＝208 mL
縁取り用プレハブ＝IGP_PowderRocksGlass　形＝ロックグラス　容量＝302 mL
縁取り用プレハブ＝IGP_PowderSakeDish　形＝平盃　容量＝64 mL
縁取り用プレハブ＝IGP_PowderTumblerGlass　形＝タンブラー　容量＝387 mL
縁取り用プレハブ＝IGP_PowderWineGlass　形＝ワイングラス　容量＝433 mL

■ 器に組み込む演出・操作・返却用の部品

「_Parts/PowderSystem/」　IGP_PowderEmitEffecter

振り出し容器から粉が落ちるときに粒を表示する部品です。

「_Parts/」　IGP_PowderShakerBase

粉穴の向きと振る動きを判定する共通の容器です。ワールドに塩・砂糖・香辛料を置くときは、粉の振り出し容器の完成品を選びます。

「_Parts/」　IGP_FloatingIce · IGP_FloatingIceCubes · IGP_FloatingCrushedIce

各バケツに入る丸氷・角氷・クラッシュアイスです。

「_Parts/」　IGP_GlassOnTheRock

背の低い広口グラスを構成する器部品です。ワールドに飲み物を受ける完成品を置くときは Glasses/IGP_GlassRocks を使います。

「_Parts/BasicPrefab/」　IGP_DrinkPickup · IGP_DrinkController · IGP_DrinkFixing

DrinkPickup は持つ・使う・放す操作と状態、DrinkController は飲む・注ぐ・混合などの液体処理、DrinkFixing は固定サーバーの時間式・定量式の吐出を担当します。これらは完成品の中に設定されています。

「_Parts/BasicPrefab/」　IGP_DesktopPourGuide · IGP_FloatingItemDesktopGuide

DesktopPourGuide は注ぐ器の開口部や操作内容を表示します。FloatingItemDesktopGuide は氷や飾りを置ける場所を示します。対象の道具をデスクトップで持つと使用されます。

「_Parts/BasicPrefab/」　IGP_EmitDirectionPlacer · IGP_LiquidVolumePlacer

EmitDirectionPlacer は Unity の編集時に注ぎ口の位置と向きを合わせます。固定式では噴出の強さと太さも設定できます。LiquidVolumePlacer は旧プレハブとの互換用です。現在の器の寸法はコンテナ作成ツールで指定します。

「_Parts/BasicPrefab/」　IGP_RespawnButton · IGP_RespawnFeature · IGP_RespawnIndicator · IGP_RespawnTrashBox

RespawnButton は対象の返却予告の開始、RespawnFeature は返却の待ち時間と初期位置への移動、RespawnIndicator は返却前の予告を受け持ちます。RespawnTrashBox は品が投入口に届いたときの音と回収演出に使われます。これらは缶やゴミ箱などに組み込まれています。

「_Parts/BasicPrefab/」　IGP_TowerNode

シャンパンタワーの一つ一つの器です。タワー配置ツールが器を並べて組み合わせます。

「_Parts/BasicPrefab/」　IGP_GourmetSticker · GourmetSticker Mono

瓶・タップなどに貼る製品ステッカーです。GourmetSticker はカラー、GourmetSticker Mono は単色で表示します。

「Assets/IriseGourmetPrefabs/Model/Ice/」　IGP_IceTongsTemp

アイストングの外観を作るモデルです。氷をつかむ判定と操作を備えた完成品は CocktailTools/Ice/IGP_IceTongs です。

■ ファイル名が違う場合

左は配布済みβ1、右は同じアセットの整理後の名前です。使用中の Project にある方を選びます。

名前が同じでフォルダーだけ変わったものは表に載せていません。Bottles/ は DrinkSupply/ の下の瓶の形ごとのフォルダー、Pitchers/ は DrinkSupply/Pitcher/、BarTools/ は CocktailTools/、Ice/ は CocktailTools/Ice/、Fruits/Garnish/ は Garnish/、Fruits/Trays/ は Garnish/Trays/、ゴミ箱は Cans/ です。

β1＝BarTools/Jigger　整理後＝CocktailTools/IGP_Jigger30_60
β1＝BarTools/PowderShakers/CinnamonDispenser　整理後＝CocktailTools/PowderShakers/IGP_PowderShakerCinnamon
β1＝BarTools/PowderShakers/CocoaDispenser　整理後＝CocktailTools/PowderShakers/IGP_PowderShakerCocoa
β1＝BarTools/PowderShakers/NutmegDispenser　整理後＝CocktailTools/PowderShakers/IGP_PowderShakerNutmeg
β1＝BarTools/PowderShakers/PowderDispenserBase　整理後＝_Parts/IGP_PowderShakerBase
β1＝BarTools/PowderShakers/SaltDispenser　整理後＝CocktailTools/PowderShakers/IGP_PowderShakerSalt
β1＝BarTools/PowderShakers/SugarDispenser　整理後＝CocktailTools/PowderShakers/IGP_PowderShakerSugar
β1＝BarTools/SaltDish　整理後＝CocktailTools/IGP_DishSalt
β1＝BarTools/SugarDish　整理後＝CocktailTools/IGP_DishSalt
β1＝BarTools/ThreePieceShaker/IGP_Body　整理後＝_Parts/ShakerCobbler/IGP_Body
β1＝BarTools/ThreePieceShaker/ThreePieceShaker　整理後＝CocktailTools/IGP_ShakerCobbler
β1＝Extras/DrinkCard/Authored/DrinkCard_Mojito　整理後＝Extras/DrinkCard/Authored/IGP_DrinkCardMojito
β1＝Extras/DrinkCard/Authored/DrinkCard_Shandy　整理後＝Extras/DrinkCard/Authored/IGP_DrinkCardShandy
β1＝Extras/DrinkCard/Authored/DrinkCard_Vodka_Collins　整理後＝Extras/DrinkCard/Authored/IGP_DrinkCardVodkaCollins
β1＝Extras/TemperaturePlate/CoolPlate　整理後＝Extras/TemperaturePlate/IGP_PlateCool
β1＝Extras/TemperaturePlate/HeatPlate　整理後＝Extras/TemperaturePlate/IGP_PlateHeat
β1＝Fruits/Garnish/IGP_Cherry_Visual　整理後＝_Parts/Garnish/IGP_Cherry_Visual
β1＝Fruits/Garnish/IGP_LemonHalfSlice_Visual　整理後＝_Parts/Garnish/IGP_LemonHalfSlice_Visual
β1＝Fruits/Garnish/IGP_LemonSlice_Visual　整理後＝_Parts/Garnish/IGP_LemonSlice_Visual
β1＝Fruits/Garnish/IGP_MintSprig_Visual　整理後＝_Parts/Garnish/IGP_MintSprig_Visual
β1＝Fruits/Garnish/IGP_OrangeHalfSlice_Visual　整理後＝_Parts/Garnish/IGP_OrangeHalfSlice_Visual
β1＝Fruits/Garnish/IGP_OrangeSlice_Visual　整理後＝_Parts/Garnish/IGP_OrangeSlice_Visual
β1＝Fruits/Garnish/IGP_PineappleSlice_Visual　整理後＝_Parts/Garnish/IGP_PineappleSlice_Visual
β1＝Fruits/Garnish/IGP_PinkGrapefruitHalfSlice_Visual　整理後＝_Parts/Garnish/IGP_PinkGrapefruitHalfSlice_Visual
β1＝Fruits/Garnish/IGP_PinkGrapefruitSlice_Visual　整理後＝_Parts/Garnish/IGP_PinkGrapefruitSlice_Visual
β1＝Fruits/Garnish/IGP_SoftServe_Visual　整理後＝_Parts/Garnish/IGP_SoftServe_Visual
β1＝Fruits/Garnish/IGP_StrawberryHalf_Visual　整理後＝_Parts/Garnish/IGP_StrawberryHalf_Visual
β1＝Fruits/Garnish/IGP_Strawberry_Visual　整理後＝_Parts/Garnish/IGP_Strawberry_Visual
β1＝Fruits/Garnish/IGP_VanillaIceCream_Visual　整理後＝_Parts/Garnish/IGP_VanillaIceCream_Visual
β1＝Ice/CrushedIceBucket　整理後＝CocktailTools/Ice/IGP_IceBucketCrushed
β1＝Ice/IceCubeBucket　整理後＝CocktailTools/Ice/IGP_IceBucketCube


【06】 Unity の設定ツール

メニューは Unity 上部の「Irise」にあります。Irise > Language／言語 で日本語か English を選び、再コンパイルを待つとメニュー名も切り替わります。

■ テーブルコライダー

Hierarchy で机を選び、「Irise > テーブルコライダー自動設定」を開きます。面の候補が複数あるときの選び方や手動での設定は机にコライダーを設定するにあります。

■ リスポーン設定

「Irise > シーン配置物の管理 > リスポーン設定」を開き、名前・場所・待ち秒数で一覧を絞って、行ごとに秒数を変えます。一括設定を適用すると、表示中のすべての対象に有効・延長・秒数が書き込まれます。

■ ワールド配置

メニュー＝プレハブを配置　設定方法＝シーンに追加したい完成品を選ぶ。配置後は天板や棚に高さを合わせる。
メニュー＝シャンパンタワー　設定方法＝元にするグラスと段数を選び、「タワーをシーンに配置」を押す。
メニュー＝果物のバット　設定方法＝果物、個数、並べ方を選んでトレーを作成する。
メニュー＝ディスペンサー　設定方法＝飲み物と吐出量を選び、壁面をドラッグして配置する。定量を選ぶと指定した分量で止まり、「8割まで」を選ぶと手に持った器の8割まで注ぐ。

■ 器と小物

メニュー＝グラスを作る　用途＝断面を指定して液体を受けるグラスを作る。
メニュー＝ボトルモデルを作る　用途＝瓶の外形を作る。
メニュー＝飲み物ラベル　用途＝瓶や缶のラベルを編集する。Hierarchy の対象の右クリックからも開ける。
メニュー＝模様のスプレー　用途＝器に付ける表面模様を作る。
メニュー＝作者のドリンクカード　用途＝飲み物の保存データを入れ、客に配る読取専用カードを作成する。
メニュー＝氷や果物の大きさ　用途＝選択した氷・果物を調整する。
メニュー＝選んだ果物を飾りにする　用途＝選んだ果物モデルを器に載せられる飾りにする。
メニュー＝任意の物を食べられる化　用途＝選んだ食べ物のモデルを、持って食べられるようにする。味を選べ、食べて減っていく見た目を段階で記録できる。Hierarchy の対象の右クリックからも開ける。
メニュー＝スプーン・お玉を作る　用途＝スプーンやお玉のモデルを、すくえる道具にする。
メニュー＝フルーツ盛り合わせの皿　用途＝皿の形と大きさ、果物と個数を選んで盛り合わせを作る。「盛り直す」で盛り付けが変わる。

瓶の口をポアラーにするか開いた口にするかは、Hierarchy で瓶を右クリックし、「Irise > 瓶の口」で選びます。

■ 飲み物とカクテル

オリジナルレシピを作るには、「Irise > 飲み物とカクテル > カクテルを作る」を開き、名前、使用する器、材料と注ぐ順を設定して「レシピ本に登録」を押します。登録したレシピが名前判定の候補になります。

メニュー＝飲み物を作る　用途＝色、味、風味、炭酸、アルコールなどを設定して材料を作る。
メニュー＝飲み物・フレーバー管理　用途＝作成済みの材料と風味を一覧で確認する。
メニュー＝カクテル名の優先度　用途＝似たレシピにどの名前を優先するか設定する。
メニュー＝JSON からプレハブを作る　用途＝飲料の定義ファイルからプレハブを作成する。

「飲み物を作る」の途中で「残りは推奨で確認へ」を押すと、残りの項目はおすすめの値になります。

新規の自作カードやバット、バットの設定は「Assets/IriseGourmetUser/」に保存されます。既存のカードやバットを更新した場合は元の保存先に残ります。「シーン配置物の管理 > 選択した配置物から古い液体部品を削除」は旧部品の整理用です。


【07】 配置数・互換性・未確認の範囲

「器や道具の配置数」　グラスや道具、トレーに並べた果物は 1 つずつ動くため、数が多いほど重くなります。セットの用途と人数に合わせて、グラス・果物・氷の数を決めてください。セットから品を外すときはプレハブごと外します。外した材料はレシピ本で呼び出せなくなります。

「未確認の範囲」　すべての道具を同時に操作したときの動作と、実機での負荷は確かめていません。

「α v1〜v7との互換性」　β1では構成と名前が変わりました。α v1〜v7の配置や Variant を使っている場合は、プロジェクトのコピーで移行してください。 移行手順


【08】 ライセンス

本モデルはUVLライセンスおよび特別許諾事項の2つのライセンスで公開されています。
このモデルを使用する際には利用者がライセンスを選択して使用できます。

Read Me およびそのリソースファイル（動画、画像）は素材ではありません。改変、配布などしないでください。

■ カクテルデータ

カクテルのレシピデータ（CocktailRecipes.json）と、それを使って作成した名前札などのデータにも、本体と同じライセンスが適用されます。

■ UVLライセンス

【利用規約】

本モデルはUVライセンスで公開されています。
本モデルでは基礎条項に加え、個別条項をもとに以下の行為を許可します。

・個人の商用利用の許可
・法人の利用の許可
・二次的著作物の配布の許可
・配布、販売時のデータ流用の許可
・成人向け表現（性的表現）の許可
・成人向け表現（暴力表現）の許可

規約全文は下記URLを参照してください。

https://uv-license.com/ja/license?utf8=%E2%9C%93&pcu=true&ccu=true&ddw=true&dmd=true&seu=true&veu=true（https://uv-license.com/ja/license?utf8=%E2%9C%93&pcu=true&ccu=true&ddw=true&dmd=true&seu=true&veu=true）

■ 特別許諾事項

■ 用語の定義

- 本モデル：本規約の対象となる3Dモデル及び当該3Dモデルに関するアセットを指す。
- 本著作権者：本モデル等に関する著作権を有する者を指す。
- アセット：コンピュータ上で利用可能な3Dモデル、テクスチャ、アニメーション等のデジタルデータを指す。
- 本モデルの購入者：著作権者および著作権者が委託したサービスからアセットを購入した者を指す。または著作権者および著作権者が委託したサービスからアセットを贈与された者を指す。

■ 特別許諾

- 本モデルの購入者は購入やダウンロードによって得た本モデル等の利用の方法が、本著作権者が現在又は将来得ることができたとみなされる利益を阻害する行為又は本著作権者による本モデル等の配布、更新、公開停止等を阻害する行為である場合、当該行為を禁止するものとする。また、利用者は、利用者を介して本モデル等やその二次創作物を得た第三者にも当該行為を行わせないこととする。
- 本モデルの購入者は他の本モデルの購入者に対してのみ本モデルのアセットを含むデジタルデータを送信してもよい。その際は有償、無償にかかわらず送信してよい。
- 本モデルの購入者は後述(1)の条件の下でのみ本モデルの頂点データ、線データ、面データ、ボーンデータを素材として作成したデジタルデータを販売、配布してもよい。
- (1) 販売、配布サイトにおいて本モデル用の拡張機能であるということを明記して、本モデルの販売が行われているサイトへのリンクを目につくところに掲載する。
- 本モデルの購入者は後述(2)の条件の下でのみ本モデルのアセットを含むデジタルデータを販売、配布してもよい。
- (2) 本モデルの購入者でないものが編集可能な状態でアセットの一部を入手できる手段を用意しないこと、規約によって編集可能な状態で出力することを禁止すること。
- 本モデルの購入者が特別許諾事項に違反した場合、あらゆる利用許諾は自動的に終了し、本著作権者はいつでも当該本モデル等及び二次創作物の利用を停止・削除させることができるものとする。


【09】 困ったとき

症状＝グラスが沈む、浮く、天板の端でだけ落ちる　直し方＝シーンの机を選んで自動設定をやり直し、選んだ面の高さが天板と合っているか確かめます。手動で設定した場合は Collider が有効か、Is Trigger がオフか、コライダーの上面が天板と合っているかを確認します。
症状＝マットの代わりに机を使うと「近くに置く所がありません」　直し方＝手の届く位置にマットを置くか、天板の前に立って呼び直します。天板のコライダーは Is Trigger をオフにし、レイヤーを Default、Environment、PickupNoEnvironment のどれかにします。
症状＝「材料を呼ぶ」で一部だけ来る　直し方＝レシピに対応する実物をシーンに配置したか確認します。実物が使用中なら、点線をたどって元の棚に返してから再試行します。Play 中に在庫を編集した場合は Play を開始し直します。
症状＝クリックしても本を操作できない　直し方＝デスクトップでは本を読みやすい角度で手放し、左ページの項目をクリックします。
症状＝「こぼす」と表示される　直し方＝ボタンを放し、受ける器の側面から口へ照準を移し、「注ぐ」が出てから押します。デスクトップで注ぐ操作
症状＝捨てた缶が棚に戻らない　直し方＝箱の口のすぐ近くで手を放します。複数の箱を同じ親に置いたら、Hierarchy 上でそれぞれ別の名前にします。
症状＝置いた物がいつまでも戻らない　直し方＝対象の行の自動返却と待ち時間を確認します。初期位置から動かして放した物は、持ち主がその場を離れ、待ち時間がたつと戻ります。スタッフ用は30分です。
症状＝ストローで飲めない　直し方＝下端が液面より下にあるか確認します。
症状＝SDK や Irise メニューがない　直し方＝VCC の Manage Project で Worlds SDK を確認し、Unity Console の最初の赤い C# または UdonSharp エラーを開きます。

■ 利用・配布

■ α v1〜v7からβ1に更新できますか？

上書きでは更新できません。β1はα v1〜v7と互換性がありません。
元のプロジェクトを保管し、新しい Worlds プロジェクトで設置と Variant を作り直してください。 移行手順

■ 以前に配布したβ1から更新できますか？

ファイル名に IGP_ を付けたため、上書きでは更新できません。元のプロジェクトを保管し、新しい Worlds プロジェクトで設置と Variant を作り直してください。

■ 改変していいですか？

OK

■ ～というサービスにアップロードしてもよいですか？

本モデルの購入者でないものが編集可能な状態でアセットの一部を入手できる手段を用意していないこと、規約によって編集可能な状態で出力することを禁止していればOKです。

■ モデルをゲームの素材として使用していいですか？

本モデルの購入者でないものが編集可能な状態でアセットの一部を入手できる手段を用意していないこと、規約によって編集可能な状態で出力することを禁止していればOKです。

■ このアセットのモデルをもとにした拡張アセットを販売してもいいですか？

モデルについては販売サイトにおいて本モデル用の拡張アセットであるということを明記して、本モデルの販売が行われているサイトへのリンクを目につくところに掲載すればOKです。

■ アセットのデータを改変したものを友人に送信してもいいですか？

本アセットの購入者同士であればOKです。
またはUVLライセンスの範囲であればOKです。

■ アセットのデータを変換してもよいですか？

UVLライセンスの範囲であればOKです。

■ カクテルのデータをワールドに入れて公開してもいいですか？

OKです。詳しくはカクテルデータの利用条件をご覧ください。

■ このアセットのことをなんて呼べばいいですか

「グルメビール、グルメプレハブ」等と呼んでください。


【10】 クレジット

■ アセット作成者

Kagerou (Irise)

■ カクテルのデータ

カクテルのレシピはパブリックドメインの歴史資料などを基にしています
資料の一覧はカクテル DB の出典をご覧ください
データの利用条件はカクテルデータの利用条件をご覧ください

■ フォント

- BIZ UDPGothic : Copyright 2022 The BIZ UDGothic Project Authors (https://github.com/googlefonts/morisawa-biz-ud-mincho)

SIL Open Font License 1.1で配布されています。ライセンスの全文はパッケージのPrefab/Extras/TasteSensor/OFL.txtとEditor/DrinkLabel/Fonts/OFL.txtにあります

■ 使用しているツール

- UdonSharp
- VRChat SDK

■ AIの使用

このアセットは制作の一部にAIを使用しています

- テクスチャの一部
- モデリングの一部
- Udonプログラムの一部
- シェーダーの一部
- Unity拡張（エディター拡張）の一部
- 説明書の作成


【11】 用語

用語＝コライダー　この製品での意味＝当たり判定の形。天板の上面でグラスの底を支える。
用語＝トリガー　この製品での意味＝接触を検出する範囲。天板の支持面では Is Trigger をオフにする。
用語＝Pickup・Use・Interact　この製品での意味＝Pickup は持つ物、Use は手に持った物を使う操作、Interact はレバーやボタンなどを動かす操作。
用語＝持ち主　この製品での意味＝VRChat でその物の同期を担当するプレイヤー。手放した後も所有権が残る場合がある。
用語＝リスポーン　この製品での意味＝道具が最初に置かれた位置に戻り、状態も元に戻ること。
用語＝セットプレハブ　この製品での意味＝スタッフ用やセルフサービス用に、器や道具などをまとめて配置したもの。
用語＝器・ポアラー　この製品での意味＝器は液を受けるもの、ポアラーは瓶口の注ぎ具。
用語＝バット・マット　この製品での意味＝バットは果物を並べる皿。バーマットは作業台で材料を受け取り片付ける場所。
用語＝タップ・ディスペンサー　この製品での意味＝タップはレバーで液を流す供給装置。壁付けディスペンサーは、設定した分量を自動で量って注ぐ装置。
用語＝ジガー・フレア　この製品での意味＝ジガーは両口の計量カップ。フレアは道具を投げてキャッチする技。
用語＝風味・ドリンクカード　この製品での意味＝風味は液体の味や香り。カードは飲み物の情報を記録し、記録した飲み物を作成したり、材料を自分で加えて再現したりする道具。


【12】 更新履歴

■ β7 (2026/12)

◆ β6以前から更新する方へ
  - 自作カード・バット・設定は製品フォルダー内にもあります。削除や上書きの前に更新手順を確認し、プロジェクトのコピーで作業してください。
  - エディターが軽くなるように、器や道具の中の Udon の部品をまとめました。置いたプレハブはそのまま使えます。まとめた部品（風味・縁・炎・フレアなど）の値をシーンで変えていた場合は、その変更が外れます。
  - 展開（Unpack）した器や、ご自分で作ったプレハブの中に残った部品は「Missing Script」になり、動きません。器のプレハブを置き直してください。シーンに残っていると、シーンを開いたときと、Play・アップロードの前に案内が出て、「選択」で選べます。案内は保存したシーンだけを調べ、ご自分で作ったプレハブの中は調べません。
  - 窓（果物のバット・器・瓶など）で作った物の中の古い部品は、エディターを開いたときに自動で外します（元は Library/IriseGourmetBackup に残します）。縁・粉・風味の粒を使う物は、窓で作り直してください。
  - ディスペンサーに写した液体が古い部品のまま残ったときは、案内の「ディスペンサーの中身を作り直す」を押してください。
  - 温冷プレートから板の形をなくしました。置いてある所には、熱と冷気の演出だけが残ります。
  - ご自分のスクリプトから次の型を使っていた場合は、コンパイルが止まります。DrinkFlavorParticle・DrinkFlavorSound・DrinkFlavorVaporLoss・DrinkFlavorShakeBubble（→ DrinkFlavorAdapter）、RimCoatingState・PowderBulkAppearance（→ DrinkController）、DrinkFireStream・DrinkFireSplashes（→ DrinkFireState）、FlairThrow（→ DrinkPickup）、EmitDirectionPlacer の Udon と AttachTarget（なし）。

◆ Updating from β6 or earlier
  - Work on a copy of your project and read the update steps first. The product folder can hold your own cards, trays and settings.
  - To make the editor lighter, the Udon parts inside vessels and tools were merged. Placed prefabs keep working. Values you changed in a scene on the merged parts (flavour, rim, fire, flair and so on) no longer apply.
  - Parts left on unpacked vessels or inside prefabs you made become "Missing Script" and do nothing: place the vessel's prefab again. A notice opens with the scene and before Play and upload, and "Select" picks them. It looks only at saved scenes, not inside prefabs you made.
  - Old parts inside items the windows made (fruit trays, vessels, bottles and so on) are taken out when the editor opens. The originals stay in Library/IriseGourmetBackup. Items using a rim, powder or flavour particles should be made again with the window.
  - If a dispenser still holds a copied liquid with old parts, press "Remake the dispensers' contents" in the notice.
  - The heating and cooling plates no longer have a plate. Only the heat and cold effects remain where they were placed.
  - Scripts of your own using these types no longer compile: DrinkFlavorParticle, DrinkFlavorSound, DrinkFlavorVaporLoss, DrinkFlavorShakeBubble (→ DrinkFlavorAdapter), RimCoatingState, PowderBulkAppearance (→ DrinkController), DrinkFireStream, DrinkFireSplashes (→ DrinkFireState), FlairThrow (→ DrinkPickup), EmitDirectionPlacer's Udon and AttachTarget (none).

■ 追加・変更

- 液体も具もすくえるスプーンとお玉4種と、果物をつぶして泡立てるミニ泡立て器を追加しました。
- 木の配膳トレー（IGP_StabilizedTrayWood）を追加し、全部のセットに入れました。
- 食べ物のモデルを、持って食べられるようにする窓（Irise > 器と小物 > 任意の物を食べられる化）を追加しました。
- 冷却・加熱の効果を、棚やコンロなどの上に重ねて使えるようにしました。
- 器を複製したり、操作を取り消したりするときの待ち時間を、半分以下にしました。
- レシピ本の五十音の列に ▲▼ を付け、1ページに並ぶ名前を7行にしました。熱い飲み物のレシピでは、お湯のピッチャーを呼びます。
- 急須から注ぐ量を2倍にし、デスクトップでは高さで注ぐ量を変えられるようにしました。
- 飲み物が室温に近づく速さを半分にしました。熱い飲み物に氷を入れたときは、3倍速く冷めます。
- デスクトップの操作の案内を小さくし、3秒で消えるようにしました。手の届く距離は、身長に合わせて伸びます。
- デスクトップのストローは、クリックで器に入れ、Q 長押しで混ぜるようにしました。
- 香りの粒を半分に減らし、紅茶と緑茶のアイコンを新しくしました。

■ 不具合の修正

- 布団つきのコタツで、天板でなく布団に当たり判定が付く不具合を直しました。
- 急須の上に、輪のような形が見えることがある不具合を直しました。
- バースプーンに入れた粉が見えない不具合を直しました。
- 60 °C を超える飲み物を飲んでも、すする音が鳴らない不具合を直しました。
- ロイヤルミルクティーを作ると、香港式ミルクティーと出る不具合を直しました。
- ソフトクリームとバニラアイスが、いっぱいに注いだ器で沈む不具合を直しました。
- デスクトップで飲む・食べる人の器が、ほかの人から口の横に見えることがある不具合を直しました。
- デスクトップで、フォークに果物が刺さって見えない不具合を直しました。
- デスクトップで持った味センサーとバーマットの向きを直しました。味センサーは画面のまん中の物を測ります。自分の口元を測れるのは VR だけです。
- VR で急須を離れた所からつかむと、手が急須にめり込む不具合を直しました。
- 初めて開いたときの案内の一覧に、急須などが出ない不具合を直しました。
- このほかにも、いくつかの不具合を直しました。

■ β6 (2026/12)

◆ β5以前から更新する方へ
  - 自作カード・バット・設定は製品フォルダー内にもあります。削除や上書きの前に更新手順を確認し、プロジェクトのコピーで作業してください。

■ 追加・変更

- 白紙のカードを持たずにレシピ本の「カードに写す」を押すと、棚の白紙のカードが目の前に来て、表示中のレシピが写るようにしました。
- 紅茶のポット（IGP_BlackTeaPot）と烏龍茶のポット（IGP_OolongPot）を竹札付きで追加し、カフェ・居酒屋のセットに入れました。
- 温かい飲み物の湯気が四方に広がらず上へ立ちのぼるようにしました。
- 炭酸の缶4種のラベルの品名を大きくしました。

■ 不具合の修正

- フルーツ盛り合わせの皿に盛った果物を手に取れない不具合を直しました。
- 再現モードで材料を多めに注ぐと完成しない不具合を直しました。カードの量を超えた分はグラスに入りません。
- 再現モードで完成した直後も注ぎ続けると、カードの飲み物の名前が消える不具合を直しました。
- 温かい飲み物のピッチャー5種（コーヒー・紅茶・緑茶・ミルク・お湯）で、液体が蓋の下まで届いていなかったのを直しました。
- シェーカーのフレアで投げ上げたときに、高く上がらない不具合を直しました。
- このほかにも、いくつかの不具合を直しました。

■ β5 (2026/12)

■ 追加・変更

- フルーツ盛り合わせの皿を作る窓（Irise > 器と小物 > フルーツ盛り合わせの皿）を追加しました。見本の皿を IGP_ALLInOne に入れました。
- デスクトップで持った物も、すぐにほかの人の画面で手の中に見えるようにしました。
- グラスから記録したドリンクカードの再現のヒントにも、作り方を出すようにしました。
- フレアで投げた物が手に近づいたときの振動を強くしました。
- ソフトクリームの形を新しくしました。
- 竹札付きの緑茶の急須（IGP_KyusuGreenTea）と湯呑（IGP_GlassYunomi）を、カフェ・居酒屋・自宅のセットに入れました。
- 蓋付きの保温ピッチャーのホットコーヒー（IGP_PitcherHotCoffee）とホットミルク（IGP_PitcherHotMilk）を、バー・カフェ・自宅のセットに入れました。
- 自宅のセット（IGP_SetHome）の果物のバットを、フルーツ盛り合わせの皿（IGP_FruitPlate）に替えました。

■ 不具合の修正

- お箸とデザートフォークで、ストローだけ遠くからつまめる不具合を直しました。
- ピール、キュウリ、オリーブを食べたときの音がほとんど聞こえない不具合を直しました。
- クープなどの縁から浅く注いだとき、流れが見えなくなる不具合を直しました。
- このほかにも、いくつかの不具合を直しました。

■ β4 (2026/12)

◆ β3以前から更新する方へ
  - バットの縁を低くしました（30 mm）。自作のバットは、果物のバットを作る窓で作り直すと同じ高さになります。

■ 追加・変更

- アバター用の IriseDrinkCardSender.unitypackage を同梱しました。自分のアバターから、白紙のドリンクカードへ飲み物を送れます。使い方
- 初めて開いたときの案内から、セットや単品を選んで置けるようにしました。
- マグカップ、パフェグラス、大盃（一升）を追加し、ショットグラスの形を新しくしました。
- 炭酸水の透明なピッチャーと、お湯（100 ℃）の金属のピッチャーを追加しました。
- すべての飾りをバットに10個ずつ盛りました。キュウリ、オリーブ、4種のピール、ソフトクリーム、バニラアイスのバットを追加し、セットの並びを整えました。
- バースプーンの反対側にフォークを付けました。ストローなどの棒の道具とドリンクカードも、元の場所に戻るようにしました。
- レシピブックの開いたページを、その場の全員で同じにしました。難易度と材料を図で示し、カクテル言葉などの蘊蓄を全レシピに付け、材料も絞り込みの画面から選べるようにしました。
- ドリンクカードの再現のヒントに、飾りと作り方を出すようにしました。
- 飲み物ごとの混ざり方とシェイクの乳化を加え、混ざる途中の模様が上からも見えるようにしました。
- 飲み物を作る窓を、質問に順に答える形にしました。グラスを作る窓では、底と側面の丸み、取っ手の高さ、ティーカップの形を決められます。
- 机にコライダーがないと、Play とビルドの前に知らせ、その場で付けられるようにしました。

■ 不具合の修正

- 別のフォルダーや別の PC で初めて開くと、読み込みに数時間かかる不具合を直しました。
- 計量カップに注いでも液体が入らない不具合を直しました。
- 底の細い器に少しだけ注いだ液体が見えない不具合を直しました。
- ほかの人のアバターの状態によって、道具が動かなくなることがある不具合を直しました。
- このほかにも、多数の不具合を直しました。

■ β3 (2026/12)

IGP_ALLInOne を置いたシーンで、Play を押してから動けるようになるまでの待ち時間を約3分の1に短くしました。

◆ β2から更新する方へ
  - 柑橘のピールエッセンスなど、一部の瓶を削除したり 1 本にまとめたりしました。削除した瓶がシーンに残っていると、シーンを開いたときに案内が出て、代わりに使える瓶が表示されます。

■ 追加・変更

- ハート型のカップルストローを追加しました。2人で同時に飲めます。
- お箸とデザートフォークを追加しました。つまんだ物を口へ運ぶと食べられます。
- スタビライザー付きのお盆を追加しました。手ぶれをならすので、器を載せて運んでもこぼれにくくなります。
- 200 mL の計量カップを追加しました。
- ガーニッシュに、ライムピール、グレープフルーツピール、オリーブ、キュウリを追加しました。
- 水を飲むと、口の中の味と風味が消えるようにしました(チェイサー)。
- レシピブックの画面を新しくし、五十音のタブでレシピを探せるようにしました。「呼び出し」で、レシピに合ったグラスと道具も呼べます。
- ドリンクカードを裏返すと、作るモードと再現モードが切り替わるようにしました。カードの色は、Irise メニューからワールドでまとめて変えられます。
- 炭酸の飲み物は、ステアしたり氷を後から入れたりすると炭酸が抜けるようにしました。
- グラスを作る窓で、グラスに取っ手を付けられるようにしました。

■ 不具合の修正

- 持つ・放すが、ほかの人に届かないことがある不具合を直しました。
- リキュール7本の注ぐ量が少なすぎる不具合を直しました。
- 器によって、液体の下側が消えて見える不具合を直しました。
- バースプーンで 5 mL を超えて注げたり、傾けてもこぼれなかったりする不具合を直しました。
- デスクトップで、床から拾った器を机に置くと飛んだり回ったりする不具合を直しました。
- このほかにも、多数の不具合を直しました。

■ β2 (2026/12)

パッケージの容量と、ワールドのアップロード量を減らしました。

◆ β1から更新する方へ
  - シャンパンタワーのグラスの作りを変えたため、β1でタワーのグラスに個別に変えた設定は引き継がれません。設定し直してください。
  - 砂糖の粉皿（IGP_DishSugar）を削除しました。塩の粉皿（IGP_DishSalt）を空にして、砂糖の振り出し容器（IGP_PowderShakerSugar）から補充して使ってください。

■ 追加・変更

- トマトジュースの瓶と、トマトジュースを使うレシピを追加しました。
- 梅酒、日本酒、烏龍茶、麦茶をセットに追加し、それを使うレシピも追加しました。
- バー、自宅、居酒屋・ビアガーデンのセットに、水のピッチャーを追加しました。
- IGP_ALLInOne とバーのセットに、持って運べるバーマットを追加しました。
- バースプーンで 5 mL を量れるようにしました。
- レシピブックの分量を量りやすい量で表示し、原典の分量にも切り替えられるようにしました。
- 全卵を使うレシピは、卵白と卵黄の分量で表示するようにしました。
- カクテルの星の数に、指定どおりにステア・シェイクしたかが反映されるようにしました。
- ドリンクカードを手元で白紙に戻せるようにしました。グラスの縁の飾りも、カードで再現されます。
- 模様のスプレーの霧が丸く広がるようにし、霧の色が模様に合わせて自動で決まるようにしました。IGP_ALLInOne には、模様のスプレーを全種類置いています。
- 果肉、まろやかさ、トマトの味を表示するようにしました。
- ディスペンサーとビールサーバーは、器の8割まで注いで止まるようにしました。

■ 不具合の修正

- 泡があふれたとき、ほかの人には泡が10秒かけて変わって見える不具合を直しました。
- 揺らしたワイングラスで、液体の下側が抜けて見える不具合を直しました。
- 口の広い丸い器で、VR で口を近づけても飲めないことがある不具合を直しました。
- デスクトップで、小さな器へ注げない不具合と、なみなみのピッチャーから注げない不具合を直しました。
- デスクトップで、氷を置く位置の表示とトングの位置がずれる不具合を直しました。
- つぶしたライムから、果汁と果肉が入らない不具合を直しました。
- 両面メジャーカップの上向きの口に注げない不具合を直しました。
- レシピブックに、メロンリキュールや水を使うレシピが載らない不具合を直しました。
- このほかにも、多数の不具合を直しました。

■ β1 (2026/12)

液体の描画を、上層・中層・下層を描き分ける3層シェーダーに変更しました。 異なる色の飲み物をそっと注ぎ重ねると、層の境目が見えます。

◆ α v1〜v7から移行する方へ
  β1はα v1〜v7と互換性がありません。プロジェクトのコピーで移行する手順を確認してください。

- ワールドの用途ごとのセットプレハブを追加（バー、カフェ、パーティー会場、居酒屋・ビアガーデン、自宅、集会会場）
- フォルダを容器や道具の種類ごとに整理
- プレハブの名前を「容器の形 + 中身」に統一
- グラス、瓶、ピッチャー、缶、バーの道具、果物、ディスペンサーを大幅に追加
- カクテルの名前の判定（1124種類）、レシピブック、ドリンクカードを追加
- IGP_ALLInOneに各種プレハブの見本を配置
- 果物のバットの果物をトレーあたり10個に変更
- テーブルコライダー自動設定を追加
- 机の当たり判定のプレハブ（長方形・円形）を削除。テーブルコライダー自動設定を使ってください
- 味と香り、温度、炭酸、アルコール、炎、粉、模様などの飲み物の表現を追加
- Read MeをWebページに変更
- セットとIGP_ALLInOneの果物のバットに果物を盛った状態で配置
- ファイル名の先頭に IGP_ を付け、ほかのアセットと区別しやすくした
- セットを Assets/IriseGourmetPrefabs の直下に移し、並びを IGP_ALLInOne と同じ種類の列にそろえた
- カフェのセットに模様のスプレーを追加
- デスクトップで飲んだ缶を置くと、しばらくして泡が吹き出し続ける不具合を修正

■ α v7

- 自動リスポーン機能追加

■ α v6

- 他人に飲ませる機能を追加
- 乾杯の音を改良、乾杯の音の高さが水面の高さに依存する機能を追加
- 大幅に処理を軽量化
- その他細かい調整、バグ修正

■ α v5

- ビール瓶のデザインを変更
- ガラスコップが白い背景でも見えるように新しいマテリアルを追加
- 暗いところで液体が明るすぎないように調整
- その他細かい調整、バグ修正

■ α v4

- 液体の見た目を専用シェーダーに変更
- 泡の見た目を専用シェーダーに変更
- ガラスコップの見た目を専用シェーダーに変更
- パーティクルを専用シェーダーに変更
- 発泡表現を追加
- 机の当たり判定プレハブを追加
- 机にコップを置くことができるように

■ α v3

- オンザロックグラスのタワー追加
- ピッチャー3種追加
- リキュール3種追加
- グラス2種追加
- 色、見た目を修正
- 振動対応

■ α v2

- 同期の問題を修正
- 音の出方を調整

■ α v1

- リリース
