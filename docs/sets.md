# セットを選ぶ

まず机の天板にコライダーを設定し、セットの底を天板に合わせます。配置した位置がそれぞれの品の戻り先です。壁掛けディスペンサーは背面を壁に合わせます。レシピ本、マット、缶、ゴミ箱は単品でも追加できます。 [標準の設置手順](gettingstart.md)

内訳にある `IGP_FruitTray…` には果物が10個ずつ盛ってあります(トレーの隣の「… Items」がその果物です。トレーと一緒に動かしてください)。トレーを単品で置いたときに果物を盛る方法は[果物のトレー](contents.md#trays)を参照してください。ソフトクリームとバニラアイスもトレーに盛ってあります。

| セット | 用途 | 自動返却 | 本 | マット | ゴミ箱 |
| --- | --- | ---: | --- | --- | --- |
| IGP_SetBar | バー | 1800秒 | 1 | 2（固定・持ち運び用） | — |
| IGP_SetCafe | カフェ | 1800秒 | — | — | — |
| IGP_SetParty | パーティー | 1800秒 | — | — | — |
| IGP_SetIzakaya | 居酒屋 | 60秒 | — | — | 樹脂 |
| IGP_SetHome | 自宅 | 60秒 | 1 | — | 木製 |
| IGP_SetGathering | 集会 | 60秒 | — | — | 金属 |

以下はβ6の各セットに組み込まれたプレハブです。個数はセット1つ分です。

## IGP_SetBar — バー

炭酸水のタップ、シェーカー2種、材料棚を使う本格的な調製台。

- **CocktailTools**　`IGP_BarMat` × 2 · `IGP_BarSpoon` · `IGP_Chopsticks` · `IGP_CocktailPestle` · `IGP_CocktailStrainer` · `IGP_CocktailTweezers` · `IGP_DessertFork` · `IGP_FireBurner` · `IGP_IceBucketCrushed` · `IGP_IceBucketCube` · `IGP_IceBucketRound` · `IGP_IcePick` · `IGP_IceTongs` · `IGP_Jigger30_45` · `IGP_Jigger30_60` · `IGP_MeasuringCup` · `IGP_PowderShakerMatcha` · `IGP_PowderShakerSalt` · `IGP_PowderShakerSugar` · `IGP_Shaker` · `IGP_ShakerCobbler` · `IGP_StrawCharcoal` · `IGP_StrawJade` · `IGP_StrawPink` · `IGP_StrawWhite` · `IGP_TeaStrainer`
- **Dispensers**　`IGP_TapSparklingWater`
- **DrinkSupply**　`IGP_BottleAbsinthe` · `IGP_BottleAppleJuice` · `IGP_BottleApricotLiqueur` · `IGP_BottleAromaticBitters` · `IGP_BottleBerryLiqueur` · `IGP_BottleBitterAperitif` · `IGP_BottleBrandy` · `IGP_BottleCidre` · `IGP_BottleCitrusPeelEssence` · `IGP_BottleCoffeeLiqueur` · `IGP_BottleCranberryJuice` · `IGP_BottleCreamLiqueur` · `IGP_BottleDryVermouth` · `IGP_BottleFalernum` · `IGP_BottleFlowerEssence` · `IGP_BottleGin` · `IGP_BottleGingerAle` · `IGP_BottleGrenadine` · `IGP_BottleHerbalLiqueur` · `IGP_BottleHoneySyrup` · `IGP_BottleLimeJuice` · `IGP_BottleLovePotion` · `IGP_BottleLycheeLiqueur` · `IGP_BottleMaraschinoLiqueur` · `IGP_BottleOrangeBitters` · `IGP_BottleOrangeLiqueur` · `IGP_BottleOrgeat` · `IGP_BottlePassionFruitSyrup` · `IGP_BottlePeachLiqueur` · `IGP_BottlePineappleJuice` · `IGP_BottleRaspberrySyrup` · `IGP_BottleRedWine` · `IGP_BottleRoseEssence` · `IGP_BottleSake` · `IGP_BottleSimpleSyrup` · `IGP_BottleSparklingWine` · `IGP_BottleSpiceEssence` · `IGP_BottleSweetVermouth` · `IGP_BottleTequila` · `IGP_BottleTomatoJuice` · `IGP_BottleUmeshu` · `IGP_BottleVodka` · `IGP_BottleWhiskey` · `IGP_BottleWhiteRum` · `IGP_PitcherBarleyTea` · `IGP_PitcherBlackTea` · `IGP_PitcherCoconutMilk` · `IGP_PitcherCoffee` · `IGP_PitcherCream` · `IGP_PitcherEggWhite` · `IGP_PitcherEggYolk` · `IGP_PitcherGingerJuice` · `IGP_PitcherGreenTea` · `IGP_PitcherHotCoffee` · `IGP_PitcherHotMilk` · `IGP_PitcherMilk` · `IGP_PitcherOolongTea` · `IGP_PitcherWater` · `IGP_PitcherWholeEgg`
- **Extras**　`IGP_CocktailNamePlate` · `IGP_DrinkCard` × 3 · `IGP_RecipeBook` · `IGP_StabilizedTray`
- **Garnish**　`IGP_FruitTrayCherry` · `IGP_FruitTrayCucumberSlice` · `IGP_FruitTrayGrapefruitPeel` · `IGP_FruitTrayLemonHalfSlice` · `IGP_FruitTrayLemonPeel` · `IGP_FruitTrayLemonSlice` · `IGP_FruitTrayLimeHalfSlice` · `IGP_FruitTrayLimePeel` · `IGP_FruitTrayLimeSlice` · `IGP_FruitTrayMintSprig` · `IGP_FruitTrayOlive` · `IGP_FruitTrayOrangeHalfSlice` · `IGP_FruitTrayOrangePeel` · `IGP_FruitTrayOrangeSlice` · `IGP_FruitTrayPinkGrapefruitHalfSlice` · `IGP_FruitTrayPinkGrapefruitSlice` · `IGP_FruitTrayStrawberryHalf`
- **Glasses**　`IGP_GlassCocktail` · `IGP_GlassCoupe` · `IGP_GlassFlute` · `IGP_GlassRocks` × 3 · `IGP_GlassShot` × 2 · `IGP_GlassTumbler` · `IGP_GlassWine`

## IGP_SetCafe — カフェ

コーヒーなどのピッチャー、果物、アイス、温冷台、ラテアートなどの模様のスプレーを使うデザート向け。

- **CocktailTools**　`IGP_Chopsticks` · `IGP_CoupleStraw` · `IGP_DessertFork` · `IGP_IceBucketCube` · `IGP_IceTongs` · `IGP_PowderShakerCinnamon` · `IGP_PowderShakerCocoa` · `IGP_PowderShakerMatcha` · `IGP_PowderShakerNutmeg` · `IGP_PowderShakerSalt` · `IGP_PowderShakerSugar` · `IGP_StrawCharcoal` · `IGP_StrawCoralSpiral` · `IGP_StrawGrapeSpiral` · `IGP_StrawIvory` · `IGP_StrawJade` · `IGP_StrawLightBlue` · `IGP_StrawMintPinstripe` · `IGP_StrawPink` · `IGP_StrawRaspberrySpiral` · `IGP_StrawSodaSpiral` · `IGP_StrawWhite` · `IGP_StrawYellow`
- **DrinkSupply**　`IGP_BlackTeaPot` · `IGP_BottleAppleJuice` · `IGP_BottleCoffeeLiqueur` · `IGP_BottleCranberryJuice` · `IGP_BottleCreamLiqueur` · `IGP_BottleHoneySyrup` · `IGP_BottlePassionFruitSyrup` · `IGP_BottlePeachLiqueur` · `IGP_BottlePineappleJuice` · `IGP_BottleRaspberrySyrup` · `IGP_BottleRedWine` · `IGP_BottleSake` · `IGP_BottleSimpleSyrup` · `IGP_BottleUmeshu` · `IGP_BottleWhiskey` · `IGP_BottleWhiteWine` · `IGP_KyusuGreenTea` · `IGP_OolongPot` · `IGP_PitcherBarleyTea` · `IGP_PitcherBlackTea` · `IGP_PitcherCoffee` · `IGP_PitcherCream` · `IGP_PitcherGreenTea` · `IGP_PitcherHotCoffee` · `IGP_PitcherHotMilk` · `IGP_PitcherMilk` · `IGP_PitcherOolongTea` · `IGP_PitcherOrangeJuice` · `IGP_PitcherSparklingWater`
- **Extras**　`IGP_DrinkCard` × 3 · `IGP_PlateCool` · `IGP_PlateHeat` · `IGP_StabilizedTray`
- **Garnish**　`IGP_FruitTrayLemonHalfSlice` · `IGP_FruitTrayMintSprig` · `IGP_FruitTrayOrangeSlice` · `IGP_FruitTraySoftServe` · `IGP_FruitTrayStrawberry` · `IGP_FruitTrayStrawberryHalf` · `IGP_FruitTrayVanillaIceCream`
- **Glasses**　`IGP_GlassCup` × 3 · `IGP_GlassMug` × 3 · `IGP_GlassParfait` × 3 · `IGP_GlassTumbler` × 3 · `IGP_GlassWine` × 2 · `IGP_GlassYunomi` × 2
- **_Parts/SurfacePatterns**　`IGP_PatternSpray0` · `IGP_PatternSpray2` · `IGP_PatternSpray4` · `IGP_PatternSpray8` · `IGP_PatternSpray9`

## IGP_SetParty — パーティー

タワーの頂上へ注げる高さと、周囲にグラスを受け渡す空間を確保。

- **CocktailTools**　`IGP_IceBucketCube` · `IGP_IceTongs`
- **Dispensers**　`IGP_BeerBarrelTap`
- **DrinkSupply**　`IGP_BottleAppleJuice` · `IGP_BottleGingerAle` · `IGP_BottleRedWine` × 2 · `IGP_BottleSake` · `IGP_BottleSparklingWine` × 2 · `IGP_BottleUmeshu` · `IGP_BottleWhiteWine` × 2 · `IGP_PitcherBarleyTea` · `IGP_PitcherOolongTea` · `IGP_PitcherOrangeJuice` · `IGP_PitcherSparklingWater`
- **Extras**　`IGP_DrinkCard` × 3 · `IGP_StabilizedTray`
- **Garnish**　`IGP_FruitTrayCherry` · `IGP_FruitTrayOrangeSlice` · `IGP_FruitTrayPineappleSlice` · `IGP_FruitTrayPinkGrapefruitSlice` · `IGP_FruitTrayStrawberry` · `IGP_FruitTrayStrawberryHalf`
- **Glasses**　`IGP_ChampagneTower` · `IGP_GlassBeerMug` × 6 · `IGP_GlassTumbler` × 6 · `IGP_GlassWine` × 6

## IGP_SetIzakaya — 居酒屋

1卓4人分。ビールやハイボールを自分で注ぎ、缶は樹脂の箱へ。

- **Cans**　`IGP_CanCola` × 2 · `IGP_CanGingerAle` × 2 · `IGP_CanSparklingWater` × 2 · `IGP_TrashBoxPlastic`
- **CocktailTools**　`IGP_IceBucketCube` · `IGP_IceTongs`
- **Dispensers**　`IGP_BeerTap`
- **DrinkSupply**　`IGP_BlackTeaPot` · `IGP_BottleBeerDry` · `IGP_BottleBeerIPA` · `IGP_BottleBeerKuro` · `IGP_BottleBeerNama` · `IGP_BottleSake` · `IGP_BottleUmeshu` · `IGP_BottleWhiskey` · `IGP_KyusuGreenTea` · `IGP_OolongPot` · `IGP_PitcherBarleyTea` · `IGP_PitcherGreenTea` · `IGP_PitcherOolongTea` · `IGP_PitcherOrangeJuice` · `IGP_PitcherWater`
- **Extras**　`IGP_DrinkCard` × 3 · `IGP_StabilizedTray`
- **Garnish**　`IGP_FruitTrayLemonSlice` · `IGP_LemonPeel`
- **Glasses**　`IGP_GlassBeerMug` × 4 · `IGP_GlassTumbler` × 4 · `IGP_GlassYunomi` × 2

## IGP_SetHome — 自宅

缶9種、レシピ本、木のゴミ箱があります。材料を並べるならマットを追加。

- **Cans**　`IGP_CanBeerDry` · `IGP_CanBeerIPA` · `IGP_CanBeerKuro` · `IGP_CanBeerNama` × 2 · `IGP_CanCola` × 2 · `IGP_CanEnergyDrink` · `IGP_CanGingerAle` · `IGP_CanSparklingWater` · `IGP_TrashBoxWood`
- **CocktailTools**　`IGP_BarSpoon` · `IGP_Chopsticks` · `IGP_CoupleStraw` · `IGP_DessertFork` · `IGP_IceBucketCube` · `IGP_IceTongs` · `IGP_Jigger30_60` · `IGP_MeasuringCup` · `IGP_PowderShakerMatcha` · `IGP_PowderShakerSalt` · `IGP_PowderShakerSugar` · `IGP_Shaker` · `IGP_StrawCharcoal` · `IGP_StrawJade` · `IGP_StrawPink` · `IGP_StrawWhite`
- **DrinkSupply**　`IGP_BottleAppleJuice` · `IGP_BottleBeerDry` · `IGP_BottleBeerIPA` · `IGP_BottleBeerKuro` · `IGP_BottleBeerNama` · `IGP_BottleCidre` · `IGP_BottleCranberryJuice` · `IGP_BottleGin` · `IGP_BottleLemonJuice` · `IGP_BottleLiqueurBlue` · `IGP_BottleLiqueurGreen` · `IGP_BottleLiqueurRed` · `IGP_BottlePineappleJuice` · `IGP_BottleRedWine` · `IGP_BottleSake` · `IGP_BottleSimpleSyrup` · `IGP_BottleSparklingWine` · `IGP_BottleTequila` · `IGP_BottleUmeshu` · `IGP_BottleVodka` · `IGP_BottleWhiskey` · `IGP_BottleWhiteRum` · `IGP_BottleWhiteWine` · `IGP_KyusuGreenTea` · `IGP_PitcherBarleyTea` · `IGP_PitcherBlackTea` · `IGP_PitcherCoffee` · `IGP_PitcherGreenTea` · `IGP_PitcherHotCoffee` · `IGP_PitcherHotMilk` · `IGP_PitcherMilk` · `IGP_PitcherOolongTea` · `IGP_PitcherOrangeJuice` · `IGP_PitcherSparklingWater` · `IGP_PitcherWater`
- **Extras**　`IGP_DrinkCard` × 3 · `IGP_PlateCool` · `IGP_PlateHeat` · `IGP_RecipeBook` · `IGP_StabilizedTray`
- **Garnish**　`IGP_FruitPlate` · `IGP_LemonPeel`
- **Glasses**　`IGP_GlassBeerMug` × 4 · `IGP_GlassCup` × 4 · `IGP_GlassMug` × 4 · `IGP_GlassRocks` × 2 · `IGP_GlassTumbler` × 4 · `IGP_GlassWine` × 4 · `IGP_GlassYunomi` × 2

## IGP_SetGathering — 集会

壁付けディスペンサー8台の内訳は次のとおりです。

| 中身 | 手に持ったグラスで受ける量 | グラスを置き、手ぶらでレバーを操作したときの吐出量 |
|---|---|---|
| 緑茶・炭酸水・ジンジャーエール・オレンジジュース・コーラ | それぞれグラスの8割まで | 各30 mL |
| ウイスキー | 45 mL | 45 mL |
| 赤ワイン・白ワイン | 各120 mL | 各120 mL |

- **Cans**　`IGP_TrashBoxSteel`
- **CocktailTools**　`IGP_IceBucketCube` · `IGP_IceTongs` · `IGP_StrawCharcoal` · `IGP_StrawJade` · `IGP_StrawPink` · `IGP_StrawWhite`
- **Dispensers**　`IGP_BeerTap` · `IGP_LiquorDispenser` × 8
- **DrinkSupply**　`IGP_BottleSake` · `IGP_BottleUmeshu` · `IGP_PitcherBarleyTea` · `IGP_PitcherOolongTea`
- **Extras**　`IGP_DrinkCard` × 3 · `IGP_StabilizedTray`
- **Glasses**　`IGP_GlassBeerMug` × 4 · `IGP_GlassTumbler` × 10 · `IGP_GlassWine` × 4
