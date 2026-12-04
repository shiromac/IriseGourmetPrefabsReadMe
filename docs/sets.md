# セットを選ぶ / Choose a set

まずワールドの机に Collider を設定し、その天板にセットの底を合わせてください。各品の最初の位置が戻り先です。壁掛けディスペンサーのあるセットは背を壁に合わせます。足りない本・マット・缶・箱は単品で追加できます。 / Set up the table collider first. Align the base of the set with the tabletop and the rear of wall-mounted dispensers with the wall. Each item's initial position is its return point. Add books, mats, cans or bins individually as needed. [標準の設置手順 / Standard setup](gettingstart.md)

下の内訳の `FruitTray…` はトレーの名前です。果物を並べたトレーを追加する操作は[果物のトレー](contents.md#trays)を参照してください。 / A `FruitTray…` entry identifies the tray. See [Garnish trays](contents.md#trays) to place a stocked one.

| セット / Set | 用途 / Service | 自動返却 / Delay | 本 / Book | マット / Mat | ゴミ箱 / Bin |
|---|---|---:|---|---|---|
| SetBar | バー / Staffed cocktail bar | 1800 s | 1 | 1 | — |
| SetCafe | カフェ / Staffed café | 1800 s | — | — | — |
| SetParty | パーティー / Staffed party | 1800 s | — | — | — |
| SetIzakaya | 居酒屋 / Self-service pub | 60 s | — | — | Plastic |
| SetHome | 自宅 / Self-service home bar | 60 s | 1 | — | Wood |
| SetGathering | 集会 / Self-service gathering | 60 s | — | — | Steel |

以下は配布済みβ1の各セットに組み込まれたプレハブです。個数はセット1つ分です。 / Each list gives the prefabs and quantities in one packaged beta 1 set.

## SetBar — バー / Staffed cocktail bar

炭酸水のタップ、シェーカー2種、材料棚を使う本格的な調製台。 / Full mixing station with a soda tap, two shaker styles and ingredient stock.

- **BarTools**　`BarMat` · `BarSpoon` · `CocktailPestle` · `CocktailStrainer` · `CocktailTweezers` · `FireBurner` · `Jigger` · `Jigger30_45` · `SaltDispenser` · `SugarDispenser` · `Shaker` · `StrawCharcoal` · `StrawJade` · `StrawPink` · `StrawWhite` · `TeaStrainer` · `ThreePieceShaker`
- **Bottles**　`BottleAbsinthe` · `BottleAmaro` · `BottleAppleCider` · `BottleAppleJuice` · `BottleAromaticBitters` · `BottleBerryLiqueur` · `BottleBitterAperitif` · `BottleBrandy` · `BottleCoffeeLiqueur` · `BottleCranberryJuice` · `BottleCreamLiqueur` · `BottleDryFortifiedWhiteWine` · `BottleDryVermouth` · `BottleFalernum` · `BottleGin` · `BottleGingerAle` · `BottleGrapefruitPeelEssence` · `BottleGrenadine` · `BottleHerbalLiqueur` · `BottleHoneySyrup` · `BottleLemonPeelEssence` · `BottleLimeJuice` · `BottleLimePeelEssence` · `BottleLovePotion` · `BottleLycheeLiqueur` · `BottleMaraschinoLiqueur` · `BottleOrangeBitters` · `BottleOrangeBlossomEssence` · `BottleOrangeLiqueur` · `BottleOrangePeelEssence` · `BottleOrgeat` · `BottlePassionFruitSyrup` · `BottlePeachLiqueur` · `BottlePineappleJuice` · `BottleRaspberrySyrup` · `BottleRedWine` · `BottleRoseEssence` · `BottleSimpleSyrup` · `BottleSloeLiqueur` · `BottleSparklingWine` · `BottleSpiceEssence` · `BottleSweetFortifiedRedWine` · `BottleSweetVermouth` · `BottleTequila` · `BottleVodka` · `BottleWhiskey` · `BottleWhiteRum`
- **Dispensers**　`BeerTap`
- **Extras**　`CocktailNamePlate` · `DrinkCard` × 3 · `RecipeBook` · `TableColliderRect` × 7
- **Fruits**　`FruitTrayCherry` · `FruitTrayLemonSlice` · `FruitTrayLimeSlice` · `FruitTrayMintSprig` · `FruitTrayOrangeSlice`
- **Glasses**　`GlassCocktail` · `GlassCoupe` · `GlassFlute` · `GlassRocks` × 3 · `GlassShot` × 2 · `GlassTumbler` · `GlassWine`
- **Ice**　`CrushedIceBucket` · `IceBucketRound` · `IceCubeBucket` · `IcePick` · `IceTongs`
- **Pitchers**　`PitcherBlackTea` · `PitcherCoconutMilk` · `PitcherCoffee` · `PitcherCream` · `PitcherEggWhite` · `PitcherEggYolk` · `PitcherGingerJuice` · `PitcherGreenTea` · `PitcherWholeEgg`

## SetCafe — カフェ / Staffed café

コーヒーなどのピッチャー、果物、アイス、温冷台を使うデザート向け。 / Pitchers, garnish, ice cream and hot/cold plates for café service.

- **BarTools**　`CinnamonDispenser` · `CocoaDispenser` · `NutmegDispenser` · `SaltDispenser` · `SugarDispenser` · `StrawCharcoal` · `StrawCoralSpiral` · `StrawGrapeSpiral` · `StrawIvory` · `StrawJade` · `StrawLightBlue` · `StrawMintPinstripe` · `StrawPink` · `StrawRaspberrySpiral` · `StrawSodaSpiral` · `StrawWhite` · `StrawYellow`
- **Bottles**　`BottleAppleJuice` · `BottleCoffeeLiqueur` · `BottleCranberryJuice` · `BottleCreamLiqueur` · `BottleHoneySyrup` · `BottlePassionFruitSyrup` · `BottlePeachLiqueur` · `BottlePineappleJuice` · `BottleRaspberrySyrup` · `BottleRedWine` · `BottleSimpleSyrup` · `BottleWhiskey` · `WhiteWineBottle`
- **Extras**　`DrinkCard` × 3 · `TableColliderRect` × 8 · `CoolPlate` · `HeatPlate`
- **Fruits**　`SoftServe` × 3 · `VanillaIceCream` × 3 · `FruitTrayMintSprig` · `FruitTrayOrangeSlice` · `FruitTrayStrawberry`
- **Glasses**　`GlassCup` × 3 · `GlassTumbler` × 3 · `GlassWine` × 2
- **Ice**　`IceCubeBucket` · `IceTongs`
- **Pitchers**　`PitcherBlackTea` · `PitcherCoffee` · `PitcherCream` · `PitcherGreenTea` · `PitcherMilk` · `PitcherOrangeJuice` · `PitcherSparklingWater`

## SetParty — パーティー / Staffed party

タワーの頂上へ注げる高さと、周囲にグラスを受け渡す空間を確保。 / Leave headroom to pour into the tower and clearance for passing glasses.

- **Bottles**　`BottleAppleJuice` · `BottleGingerAle` · `BottleRedWine` × 2 · `BottleSparklingWine` × 2 · `WhiteWineBottle` × 2
- **Dispensers**　`BeerBarrelTap`
- **Extras**　`DrinkCard` × 3 · `TableColliderRect` × 6
- **Fruits**　`FruitTrayCherry` · `FruitTrayOrangeSlice` · `FruitTrayPineappleSlice` · `FruitTrayStrawberry`
- **Glasses**　`ChampagneTower` · `GlassBeerMug` × 6 · `GlassTumbler` × 6 · `GlassWine` × 6
- **Ice**　`IceCubeBucket` · `IceTongs`
- **Pitchers**　`PitcherOrangeJuice` · `PitcherSparklingWater`

## SetIzakaya — 居酒屋 / Self-service pub

1卓4人分。ビールやハイボールを自分で注ぎ、缶は樹脂の箱へ。 / Four-person beer and highball station with a bin for used cans.

- **Bottles**　`BottleBeerDry` · `BottleBeerIPA` · `BottleBeerKuro` · `BottleBeerNama` · `BottleWhiskey`
- **Cans**　`CanCola` × 2 · `CanGingerAle` × 2 · `CanSparklingWater` × 2
- **Dispensers**　`BeerTap`
- **Extras**　`DrinkCard` × 3 · `TableColliderRect` × 6 · `TrashBoxPlastic`
- **Fruits**　`FruitTrayLemonSlice`
- **Glasses**　`GlassBeerMug` × 4 · `GlassTumbler` × 4
- **Ice**　`IceCubeBucket` · `IceTongs`
- **Pitchers**　`PitcherGreenTea` · `PitcherOrangeJuice`

## SetHome — 自宅 / Self-service home bar

缶9種、レシピ本、木のゴミ箱があります。材料を並べるならマットを追加。 / Nine canned drinks, book and wood bin. Add a mat for recipe calls.

- **BarTools**　`BarSpoon` · `Jigger` · `SaltDispenser` · `SugarDispenser` · `Shaker` · `StrawCharcoal` · `StrawJade` · `StrawPink` · `StrawWhite`
- **Bottles**　`BottleAppleJuice` · `BottleBeerDry` · `BottleBeerIPA` · `BottleBeerKuro` · `BottleBeerNama` · `BottleCranberryJuice` · `BottleGin` · `BottleLemonJuice` · `BottleLiqueurBlue` · `BottleLiqueurGreen` · `BottleLiqueurRed` · `BottlePineappleJuice` · `BottleRedWine` · `BottleSimpleSyrup` · `BottleSparklingWine` · `BottleTequila` · `BottleVodka` · `BottleWhiskey` · `BottleWhiteRum` · `WhiteWineBottle`
- **Cans**　`CanAppleCider` · `CanBeerDry` · `CanBeerIPA` · `CanBeerKuro` · `CanBeerNama` × 2 · `CanCola` × 2 · `CanEnergyDrink` · `CanGingerAle` · `CanSparklingWater`
- **Extras**　`DrinkCard` × 3 · `RecipeBook` · `TableColliderRect` × 8 · `CoolPlate` · `HeatPlate` · `TrashBoxWood`
- **Fruits**　`FruitTrayLemonSlice` · `FruitTrayStrawberry`
- **Glasses**　`GlassBeerMug` × 4 · `GlassCup` × 4 · `GlassRocks` × 2 · `GlassTumbler` × 4 · `GlassWine` × 4
- **Ice**　`IceCubeBucket` · `IceTongs`
- **Pitchers**　`PitcherBlackTea` · `PitcherCoffee` · `PitcherGreenTea` · `PitcherMilk` · `PitcherOrangeJuice` · `PitcherSparklingWater`

## SetGathering — 集会 / Self-service gathering

8台の壁掛けがソフトドリンクを満杯まで、ウイスキーを45 mL、赤白ワインを120 mLずつ提供。 / Eight wall dispensers fill soft drinks to capacity and measure 45 mL of whisky or 120 mL of red or white wine.

- **BarTools**　`StrawCharcoal` · `StrawJade` · `StrawPink` · `StrawWhite`
- **Dispensers**　`BeerTap` · `LiquorDispenser` × 8
- **Extras**　`DrinkCard` × 3 · `TableColliderRect` × 5 · `TrashBoxSteel`
- **Glasses**　`GlassBeerMug` × 4 · `GlassTumbler` × 10 · `GlassWine` × 4
- **Ice**　`IceCubeBucket` · `IceTongs`
