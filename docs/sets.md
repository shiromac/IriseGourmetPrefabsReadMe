# セットを選ぶ

まずワールドの机に Collider を設定し、その天板にセットの底を合わせてください。各品の最初の位置が戻り先です。壁掛けディスペンサーのあるセットは背を壁に合わせます。足りない本・マット・缶・箱は単品で追加できます。 [標準の設置手順](gettingstart.md)

下の内訳の `FruitTray…` は空のトレーです。セットに置くだけで果物が補充される機能はありません。SetCafe に別途置かれているソフトクリームとバニラアイスはそのまま使えます。果物を並べたトレーを追加する操作は[果物のトレー](contents.md#trays)を参照してください。

| セット | 用途 | 自動返却 | 本 | マット | ゴミ箱 |
| --- | --- | ---: | --- | --- | --- |
| SetBar | バー | 1800秒 | 1 | 1 | — |
| SetCafe | カフェ | 1800秒 | — | — | — |
| SetParty | パーティー | 1800秒 | — | — | — |
| SetIzakaya | 居酒屋 | 60秒 | — | — | 樹脂 |
| SetHome | 自宅 | 60秒 | 1 | — | 木製 |
| SetGathering | 集会 | 60秒 | — | — | 金属 |

以下は配布済みβ1の各セットに組み込まれたプレハブです。個数はセット1つ分です。

## SetBar — バー

炭酸水のタップ、シェーカー2種、材料棚を使う本格的な調製台。

- **BarTools**　`BarMat` · `BarSpoon` · `CocktailPestle` · `CocktailStrainer` · `CocktailTweezers` · `FireBurner` · `Jigger` · `Jigger30_45` · `SaltDispenser` · `SugarDispenser` · `Shaker` · `StrawCharcoal` · `StrawJade` · `StrawPink` · `StrawWhite` · `TeaStrainer` · `ThreePieceShaker`
- **Bottles**　`BottleAbsinthe` · `BottleAmaro` · `BottleAppleCider` · `BottleAppleJuice` · `BottleAromaticBitters` · `BottleBerryLiqueur` · `BottleBitterAperitif` · `BottleBrandy` · `BottleCoffeeLiqueur` · `BottleCranberryJuice` · `BottleCreamLiqueur` · `BottleDryFortifiedWhiteWine` · `BottleDryVermouth` · `BottleFalernum` · `BottleGin` · `BottleGingerAle` · `BottleGrapefruitPeelEssence` · `BottleGrenadine` · `BottleHerbalLiqueur` · `BottleHoneySyrup` · `BottleLemonPeelEssence` · `BottleLimeJuice` · `BottleLimePeelEssence` · `BottleLovePotion` · `BottleLycheeLiqueur` · `BottleMaraschinoLiqueur` · `BottleOrangeBitters` · `BottleOrangeBlossomEssence` · `BottleOrangeLiqueur` · `BottleOrangePeelEssence` · `BottleOrgeat` · `BottlePassionFruitSyrup` · `BottlePeachLiqueur` · `BottlePineappleJuice` · `BottleRaspberrySyrup` · `BottleRedWine` · `BottleRoseEssence` · `BottleSimpleSyrup` · `BottleSloeLiqueur` · `BottleSparklingWine` · `BottleSpiceEssence` · `BottleSweetFortifiedRedWine` · `BottleSweetVermouth` · `BottleTequila` · `BottleVodka` · `BottleWhiskey` · `BottleWhiteRum`
- **Dispensers**　`BeerTap`
- **Extras**　`CocktailNamePlate` · `DrinkCard` × 3 · `RecipeBook` · `TableColliderRect` × 7
- **Fruits**　`FruitTrayCherry` · `FruitTrayLemonSlice` · `FruitTrayLimeSlice` · `FruitTrayMintSprig` · `FruitTrayOrangeSlice`
- **Glasses**　`GlassCocktail` · `GlassCoupe` · `GlassFlute` · `GlassRocks` × 3 · `GlassShot` × 2 · `GlassTumbler` · `GlassWine`
- **Ice**　`CrushedIceBucket` · `IceBucketRound` · `IceCubeBucket` · `IcePick` · `IceTongs`
- **Pitchers**　`PitcherBlackTea` · `PitcherCoconutMilk` · `PitcherCoffee` · `PitcherCream` · `PitcherEggWhite` · `PitcherEggYolk` · `PitcherGingerJuice` · `PitcherGreenTea` · `PitcherWholeEgg`

## SetCafe — カフェ

コーヒーなどのピッチャー、果物、アイス、温冷台を使うデザート向け。

- **BarTools**　`CinnamonDispenser` · `CocoaDispenser` · `NutmegDispenser` · `SaltDispenser` · `SugarDispenser` · `StrawCharcoal` · `StrawCoralSpiral` · `StrawGrapeSpiral` · `StrawIvory` · `StrawJade` · `StrawLightBlue` · `StrawMintPinstripe` · `StrawPink` · `StrawRaspberrySpiral` · `StrawSodaSpiral` · `StrawWhite` · `StrawYellow`
- **Bottles**　`BottleAppleJuice` · `BottleCoffeeLiqueur` · `BottleCranberryJuice` · `BottleCreamLiqueur` · `BottleHoneySyrup` · `BottlePassionFruitSyrup` · `BottlePeachLiqueur` · `BottlePineappleJuice` · `BottleRaspberrySyrup` · `BottleRedWine` · `BottleSimpleSyrup` · `BottleWhiskey` · `WhiteWineBottle`
- **Extras**　`DrinkCard` × 3 · `TableColliderRect` × 8 · `CoolPlate` · `HeatPlate`
- **Fruits**　`SoftServe` × 3 · `VanillaIceCream` × 3 · `FruitTrayMintSprig` · `FruitTrayOrangeSlice` · `FruitTrayStrawberry`
- **Glasses**　`GlassCup` × 3 · `GlassTumbler` × 3 · `GlassWine` × 2
- **Ice**　`IceCubeBucket` · `IceTongs`
- **Pitchers**　`PitcherBlackTea` · `PitcherCoffee` · `PitcherCream` · `PitcherGreenTea` · `PitcherMilk` · `PitcherOrangeJuice` · `PitcherSparklingWater`

## SetParty — パーティー

タワーの頂上へ注げる高さと、周囲にグラスを受け渡す空間を確保。

- **Bottles**　`BottleAppleJuice` · `BottleGingerAle` · `BottleRedWine` × 2 · `BottleSparklingWine` × 2 · `WhiteWineBottle` × 2
- **Dispensers**　`BeerBarrelTap`
- **Extras**　`DrinkCard` × 3 · `TableColliderRect` × 6
- **Fruits**　`FruitTrayCherry` · `FruitTrayOrangeSlice` · `FruitTrayPineappleSlice` · `FruitTrayStrawberry`
- **Glasses**　`ChampagneTower` · `GlassBeerMug` × 6 · `GlassTumbler` × 6 · `GlassWine` × 6
- **Ice**　`IceCubeBucket` · `IceTongs`
- **Pitchers**　`PitcherOrangeJuice` · `PitcherSparklingWater`

## SetIzakaya — 居酒屋

1卓4人分。ビールやハイボールを自分で注ぎ、缶は樹脂の箱へ。

- **Bottles**　`BottleBeerDry` · `BottleBeerIPA` · `BottleBeerKuro` · `BottleBeerNama` · `BottleWhiskey`
- **Cans**　`CanCola` × 2 · `CanGingerAle` × 2 · `CanSparklingWater` × 2
- **Dispensers**　`BeerTap`
- **Extras**　`DrinkCard` × 3 · `TableColliderRect` × 6 · `TrashBoxPlastic`
- **Fruits**　`FruitTrayLemonSlice`
- **Glasses**　`GlassBeerMug` × 4 · `GlassTumbler` × 4
- **Ice**　`IceCubeBucket` · `IceTongs`
- **Pitchers**　`PitcherGreenTea` · `PitcherOrangeJuice`

## SetHome — 自宅

缶9種、レシピ本、木のゴミ箱があります。材料を並べるならマットを追加。

- **BarTools**　`BarSpoon` · `Jigger` · `SaltDispenser` · `SugarDispenser` · `Shaker` · `StrawCharcoal` · `StrawJade` · `StrawPink` · `StrawWhite`
- **Bottles**　`BottleAppleJuice` · `BottleBeerDry` · `BottleBeerIPA` · `BottleBeerKuro` · `BottleBeerNama` · `BottleCranberryJuice` · `BottleGin` · `BottleLemonJuice` · `BottleLiqueurBlue` · `BottleLiqueurGreen` · `BottleLiqueurRed` · `BottlePineappleJuice` · `BottleRedWine` · `BottleSimpleSyrup` · `BottleSparklingWine` · `BottleTequila` · `BottleVodka` · `BottleWhiskey` · `BottleWhiteRum` · `WhiteWineBottle`
- **Cans**　`CanAppleCider` · `CanBeerDry` · `CanBeerIPA` · `CanBeerKuro` · `CanBeerNama` × 2 · `CanCola` × 2 · `CanEnergyDrink` · `CanGingerAle` · `CanSparklingWater`
- **Extras**　`DrinkCard` × 3 · `RecipeBook` · `TableColliderRect` × 8 · `CoolPlate` · `HeatPlate` · `TrashBoxWood`
- **Fruits**　`FruitTrayLemonSlice` · `FruitTrayStrawberry`
- **Glasses**　`GlassBeerMug` × 4 · `GlassCup` × 4 · `GlassRocks` × 2 · `GlassTumbler` × 4 · `GlassWine` × 4
- **Ice**　`IceCubeBucket` · `IceTongs`
- **Pitchers**　`PitcherBlackTea` · `PitcherCoffee` · `PitcherGreenTea` · `PitcherMilk` · `PitcherOrangeJuice` · `PitcherSparklingWater`

## SetGathering — 集会

壁付けディスペンサー8台の内訳は次のとおりです。

| 中身 | 手に持ったグラスで受ける量 | グラスを置き、手ぶらでレバーを操作したときの吐出量 |
|---|---|---|
| 緑茶・炭酸水・ジンジャーエール・オレンジジュース・コーラ | それぞれグラスの空き容量分 | 各30 mL |
| ウイスキー | 45 mL | 45 mL |
| 赤ワイン・白ワイン | 各120 mL | 各120 mL |

- **BarTools**　`StrawCharcoal` · `StrawJade` · `StrawPink` · `StrawWhite`
- **Dispensers**　`BeerTap` · `LiquorDispenser` × 8
- **Extras**　`DrinkCard` × 3 · `TableColliderRect` × 5 · `TrashBoxSteel`
- **Glasses**　`GlassBeerMug` × 4 · `GlassTumbler` × 10 · `GlassWine` × 4
- **Ice**　`IceCubeBucket` · `IceTongs`
