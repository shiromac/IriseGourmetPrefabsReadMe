# プレハブ仕様 / Prefab reference

Project の Assets/IriseGourmetPrefabs/Prefab/ からの相対名です。拡張子は .prefab。ALLInOne だけは一つ上のフォルダーにあります。設置は[標準の設置手順](gettingstart.md)から始めてください。

Paths start at Assets/IriseGourmetPrefabs/Prefab/. Add .prefab to the names below. ALLInOne is one directory above Prefab. Start with the [standard setup](gettingstart.md).

## 作業台と片付け / Workstation and returns

### レシピ本 / Recipe book { #book }

**Extras/**　`RecipeBook`

左ページで名前・材料を選び、右ページで分量・作り方・別処方を読みます。「材料を呼ぶ」で棚から実物を呼び、「片付ける」で返します。白紙カードを持って本に当て Use（デスクトップは本を狙ってクリック）で表示中のレシピを写せます。

Search by name or ingredients on the left. Read quantities, method and available variants on the right. Bring Ingredients and Put Away move the actual stock. To copy the displayed recipe, touch the book with a blank drink card and press Use, or aim at it and click on desktop.

[ワールドでの操作](howtoplay.md#recipes) · [Controls and behaviour](play-en.md#recipes)

### バーマット / Bar mat { #mat }

**BarTools/**　`BarMat`

本・ドリンクカードから呼んだ材料の置き先です。空けて水平に設置します。片付けボタンはマット上の対象物を棚に戻し、個数を表示します。固定・可動の選択と机での代用は標準手順2を参照してください。

A landing area for ingredients called from a book or drink card. Leave the mat level and clear. Its button returns eligible items on the mat and displays the number returned. Setup step 2 covers the optional edge grip and using a desk instead.

[ワールドでの操作](howtoplay.md#recipes) · [Controls and behaviour](play-en.md#recipes)

### ゴミ箱 / Return bins { #bins }

**Extras/**　`TrashBoxPlastic` · `TrashBoxSteel` · `TrashBoxWood`

樹脂・金属・木製の回収箱。回収操作は共通です。缶など回収対応品を開口部で放すか投げ入れると、演出後にその品の初期状態・初期位置に戻ります。箱を複数置けます。

Plastic, steel and wood bins use the same return mechanism. Release an eligible pickup at the opening or throw it in. After the effect the item resets at its starting point. You can place several bins.

[ワールドでの操作](howtoplay.md#return) · [Controls and behaviour](play-en.md#return)

### 飲むと減る缶 / Finite cans { #cans }

**Cans/**　`CanBeerDry` · `CanBeerIPA` · `CanBeerKuro` · `CanBeerNama` · `CanCola` · `CanEnergyDrink`

有限。容量350 mL、初期量320 mL。注いだ量や飲んだ量だけ減ります。 初期は未開封。VR は Use で開けて傾け、デスクトップはクリックで飲用、Q 長押しで注ぎます。回収すると未開封に戻ります。

Finite. Each 350 mL can starts with 320 mL. Pouring and drinking reduce the contents. In VR use the tab and tilt. On desktop click to drink or hold Q to pour. Return the can to reset the tab.

ビール缶4種は開封後、空いた分に別の飲み物を注いで混ぜられます。コーラ缶とエナジードリンク缶は飲むと減りますが、中身の味は固定で、注ぎ足しには使えません。

The four beer cans can receive another drink once open and below capacity. Cola and energy drink cans lose volume when used, but have a fixed flavour and do not accept a refill.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### 繰り返し注げる缶 / Unlimited cans { #refill-cans }

**Cans/**　`CanAppleCider` · `CanGingerAle` · `CanSparklingWater`

供給量は無限。開栓・飲用・回収操作はほかの缶と共通です。 初期は未開封。VR は Use で開けて傾け、デスクトップはクリックで飲用、Q 長押しで注ぎます。回収すると未開封に戻ります。

Unlimited supply. These use the same tab, drinking and bin controls as the other cans. In VR use the tab and tilt. On desktop click to drink or hold Q to pour. Return the can to reset the tab.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### 天板の接地面 / Table support surfaces { #surfaces }

**Extras/**　`TableColliderRect` · `TableColliderRound`

β1に同梱された、手動配置用の長方形・円形の接地面です。使う場合は天板の高さ、大きさ、輪郭に合わせます。新しい机は標準手順1の自動設定で既存面と不足範囲を確認できます。

Rectangular and round support surfaces supplied in beta 1 for manual placement. If used, fit the collider to the height and outline of the tabletop. The table tool in setup step 1 checks coverage on a new counter.

## グラスと器 / Serving vessels { #glasses }

空の器は直立させて注ぎ口を空けます。飲み物を重ねると層ができ、混ぜると色・味・香りが変わります。形と容量で選んでください。 / Place empty vessels upright with room above the rim. Pour into the opening. Layer or mix drinks to change their colour and flavour. Choose a vessel by shape and capacity.

| プレハブ / Prefab | 形 / Shape | 容量 / Capacity |
|---|---|---:|
| `Glasses/GlassBeerMug` | ジョッキ / Beer mug | 320 mL |
| `Glasses/GlassCocktail` | 逆三角形 / Cocktail glass | 90 mL |
| `Glasses/GlassCoupe` | 浅い丸杯 / Coupe | 120 mL |
| `Glasses/GlassCup` | コップ / Cup | 200 mL |
| `Glasses/GlassFlute` | 細長い脚付き / Flute | 180 mL |
| `Glasses/GlassRocks` | 背の低い広口 / Rocks glass | 200 mL |
| `Glasses/GlassSakazukiLarge` | 大盃 / Large sake bowl | 5243 mL |
| `Glasses/GlassSake` | 酒器 / Sake cup | 91 mL |
| `Glasses/GlassShot` | ショット / Shot | 30 mL |
| `Glasses/GlassTumbler` | 背の高いグラス / Tumbler | 365 mL |
| `Glasses/GlassWine` | ワイングラス / Wine glass | 475 mL |
| `Glasses/PlateWhite` | 白い浅皿 / Shallow white plate | 304 mL |

### シャンパンタワー / Champagne tower { #tower }

**Glasses/**　`ChampagneTower`

水平で広い台に置き、頂上のグラスに注ぎます。満杯になると下の段へ流れます。段数を変える場合は「ワールド配置 > シャンパンタワー」で元のグラスと段数を選んで配置します。

Place on a broad, level surface and pour into the top glass. Overflow feeds the rows below. Use World Placement > Champagne Tower to choose the source glass and tier count for a new tower.

[ワールドでの操作](howtoplay.md#dispense) · [Controls and behaviour](play-en.md#dispense)

## 瓶とピッチャー / Bottles and pitchers

標準の飲料瓶・ピッチャーは繰り返し使える供給源です。ラベルが見えるよう棚に立て、作業台に受けるグラスを用意します。VR は瓶口を液面より低くして注ぎ、起こすと止まります。デスクトップはグラスの口を狙って左クリック長押し。シロップやエッセンスを少量量りたいときはジガーで受けます。

Stock bottles and pitchers are unlimited sources. Stand them upright with labels facing the visitor. In VR tilt the mouth below the liquid level and straighten to stop. On desktop aim at the receiving rim and hold left-click. Use a jigger for small measures of syrup or essence.

### ビール・ワイン / Beer and wine { #beer }

**Bottles/**　`BottleBeerDry` · `BottleBeerIPA` · `BottleBeerKuro` · `BottleBeerNama` · `BottleRedWine` · `BottleSparklingWine`

ビール4種・赤ワイン・スパークリング。標準では栓が閉じています。VR は Use で開けてから注ぎます。

Four beers, red wine and sparkling wine start closed. In VR press Use to open before pouring.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### 蒸留酒 / Spirits { #spirits }

**Bottles/**　`BottleAbsinthe` · `BottleBrandy` · `BottleGin` · `BottleTequila` · `BottleVodka` · `BottleWhiskey` · `BottleWhiteRum`

ベースの蒸留酒。開いた注ぎ口をジガーやグラスへ向けます。

Base spirits start open. Direct the outlet into the jigger or serving glass.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### リキュール / Liqueurs { #liqueurs }

**Bottles/**　`BottleAmaro` · `BottleBerryLiqueur` · `BottleBitterAperitif` · `BottleCoffeeLiqueur` · `BottleCreamLiqueur` · `BottleFalernum` · `BottleHerbalLiqueur` · `BottleLiqueurBlue` · `BottleLiqueurGreen` · `BottleLiqueurRed` · `BottleLycheeLiqueur` · `BottleMaraschinoLiqueur` · `BottleOrangeLiqueur` · `BottlePeachLiqueur` · `BottleSloeLiqueur`

リキュール・アペリティフ。青はブルーキュラソー、緑はメロン、赤は赤いビター系。必要な風味の瓶を棚に置きます。

Liqueurs and aperitifs. Blue is blue curaçao, green is melon and red is a red bitter liqueur. Stock the flavours your recipes require.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### 酒精強化ワイン・ベルモット / Fortified wine and vermouth { #fortified }

**Bottles/**　`BottleDryFortifiedWhiteWine` · `BottleSweetFortifiedRedWine` · `BottleDryVermouth` · `BottleSweetVermouth`

酒精強化ワインとベルモット。白・赤、辛口・甘口をレシピに合わせて量ります。

Fortified wines and vermouths. Measure the dry or sweet ingredient specified in the recipe.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### 割り材・果汁 / Mixers and juices { #juices }

**Bottles/**　`BottleAppleCider` · `BottleAppleJuice` · `BottleCranberryJuice` · `BottleGingerAle` · `BottleLemonJuice` · `BottleLimeJuice` · `BottlePineappleJuice`

サイダー、ジュース、ジンジャーエール。柑橘果汁は酸味を含む材料です。

Cider, juices and ginger ale. Use the lemon and lime juice bottles for the fruit's juice flavour.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### ビターズ・シロップ / Bitters and syrups { #syrups }

**Bottles/**　`BottleAromaticBitters` · `BottleOrangeBitters` · `BottleGrenadine` · `BottleHoneySyrup` · `BottleOrgeat` · `BottlePassionFruitSyrup` · `BottleRaspberrySyrup` · `BottleSimpleSyrup`

ビターズとシロップ。オルジャーはアーモンド、グレナデンはザクロのシロップです。

Bitters and syrups. Orgeat supplies almond flavour and grenadine supplies pomegranate.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### 香りを加える瓶 / Essences { #essences }

**Bottles/**　`BottleGrapefruitPeelEssence` · `BottleLemonPeelEssence` · `BottleLimePeelEssence` · `BottleOrangeBlossomEssence` · `BottleOrangePeelEssence` · `BottleRoseEssence` · `BottleSpiceEssence` · `BottleLovePotion`

ピール、花、スパイスの香味とラブポーション。Peel は果皮、Blossom は花の香りです。

Peel, floral and spice essences and Love Potion. Choose Peel for the fruit's rind or Orange Blossom for its flowers.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### ワインの瓶モデル / Wine bottle variants { #generated-wine }

**Bottles/Generated/**　`WhiteWineBottle` · `WineBottle`

白ワイン・赤ワインの供給瓶。VR で閉じている栓を開け、グラスに注ぎます。

White and red wine sources. Open the closure in VR and tip into a glass.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### エッセンス・果汁の瓶モデル / Essence and juice bottle variants { #generated-juice }

**Bottles/Generated/**　`EssenceBottle` · `FruitsJuiceBottle`

エッセンス瓶と果汁瓶の外観モデル。飲料を提供するときは Bottles/ の中身の名前が付いた完成品を選びます。

Bottle models for essence and fruit juice. To serve a drink, choose the finished, ingredient-named pickup under Bottles/.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### ピッチャー / Pitchers { #pitchers }

**Pitchers/**　`PitcherBlackTea` · `PitcherCoconutMilk` · `PitcherCoffee` · `PitcherCream` · `PitcherEggWhite` · `PitcherEggYolk` · `PitcherGingerJuice` · `PitcherGreenTea` · `PitcherMilk` · `PitcherOrangeJuice` · `PitcherSparklingWater` · `PitcherWholeEgg`

紅茶・緑茶、コーヒー、乳・クリーム・ココナッツミルク、果汁・炭酸水、全卵・卵黄・卵白の材料。口は初めから開いています。持って注ぎ口を受ける器に向け、必要量で起こします。

Open pitchers for tea, coffee, milk, cream, coconut milk, juice, soda water and whole egg, yolk or white. Pick one up, tip the spout over the receiver and straighten at the desired amount.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

## ディスペンサー / Fixed dispensers

### ビアタップ・炭酸水タップ / Beer and soda taps { #taps }

**Dispensers/**　`BeerTap` · `BeerBarrelTap` · `TapSparklingWater`

卓上型と樽型。`TapSparklingWater` は中身が炭酸水の卓上型です。注ぎ口の下にグラスが入る高さで固定します。標準はレバーを Interact で5秒間、手持ちの器の口を注ぎ口の真下に入れると満杯分を注ぎます。デスクトップでは器を持ったまま注ぎ口を狙ってクリックします。セット内は中身が異なる場合があります。

Counter and barrel taps. `TapSparklingWater` is a counter tap of soda water. Leave a glass-height gap under the spout. Interact dispenses for five seconds. Holding a vessel with its opening right under the spout dispenses its remaining capacity. On desktop, hold the vessel, aim at the spout and click. Sets can change the drink on tap.

[ワールドでの操作](howtoplay.md#dispense) · [Controls and behaviour](play-en.md#dispense)

### 壁付けディスペンサー / Wall-mounted dispenser { #dispenser }

**Dispensers/**　`LiquorDispenser`

壁や吊り金具に設置する定量式。初期の中身は炭酸水で、手持ちの器の口を注ぎ口の真下に入れると満杯まで注ぎます。デスクトップでは器を持ったまま注ぎ口を狙ってクリックします。何も持たずに Interact すると30 mL。配置ツールで中身と定量／満杯を選べます。

Metered dispenser for a wall or overhead mount. It comes with soda water and fills a held vessel up when its opening is right under the nozzle. On desktop, hold the vessel, aim at the nozzle and click. Interact with empty hands dispenses 30 mL. The placement tool lets you choose the drink and a fixed measure or fill-to-full.

[ワールドでの操作](howtoplay.md#dispense) · [Controls and behaviour](play-en.md#dispense)

## 氷とガーニッシュ / Ice and garnish

### 丸氷のバケツ / Round ice { #round-ice }

**Ice/**　`IceBucketRound`

直径5.8 cmの丸氷13個。広いグラスに一つ入れると浮き方と液面を確認できます。

Holds 13 round ice pieces, 5.8 cm across. Place one in a wide glass to see it float.

[ワールドでの操作](howtoplay.md#ice) · [Controls and behaviour](play-en.md#ice)

### 角氷・クラッシュアイス・空のバケツ / Ice buckets { #ice-buckets }

**Ice/**　`IceCubeBucket` · `CrushedIceBucket` · `IceBucketEmpty`

角氷13個入り、16すくいのクラッシュアイス入り、空のバケツ。必要な粒の大きさで選びます。氷は4 °Cより温かい飲み物で溶け、飲料を冷やします。

Choose a bucket of 13 ice cubes, a bucket with 16 portions of crushed ice, or an empty bucket for collecting pieces. Ice melts in drinks warmer than 4 °C and cools them.

[ワールドでの操作](howtoplay.md#ice) · [Controls and behaviour](play-en.md#ice)

### アイストング / Ice tongs { #tongs }

**Ice/**　`IceTongs`

先端を氷に寄せ Use で1個つかみ、グラス内でもう一度 Use で放します。デスクトップは氷、グラスの順に照準を合わせてクリックします。

Touch the tips to ice and press Use. Press Use in the glass to release. On desktop aim and click first on the ice, then on the glass.

[ワールドでの操作](howtoplay.md#ice) · [Controls and behaviour](play-en.md#ice)

### アイスピック / Ice pick { #pick }

**Ice/**　`IcePick`

爪で氷を突くか、接触中に Use を押すと一回り削れます。デスクトップは氷にひし形が出たら1回クリック。1回で直径が1%減り、最小サイズで止まります。

Stab ice or use the pick while its tips touch it. On desktop aim for the diamond and click once. Each hit shaves 1% off its diameter down to the minimum size.

[ワールドでの操作](howtoplay.md#ice) · [Controls and behaviour](play-en.md#ice)

### 果物のトレー / Garnish trays { #trays }

**Fruits/Trays/**　`FruitTrayCherry` · `FruitTrayLemonHalfSlice` · `FruitTrayLemonSlice` · `FruitTrayLimeHalfSlice` · `FruitTrayLimeSlice` · `FruitTrayMintSprig` · `FruitTrayOrangeHalfSlice` · `FruitTrayOrangeSlice` · `FruitTrayPineappleSlice` · `FruitTrayPinkGrapefruitHalfSlice` · `FruitTrayPinkGrapefruitSlice` · `FruitTrayStrawberry` · `FruitTrayStrawberryHalf`

単体で置くと空のトレーです。果物を並べた状態で配置するには、Unity の **Irise > ワールド配置 > 果物のバット** で果物・個数・並べ方を選び、**バットを作って配置** を押します。果物は1個ずつ手やピンセットで取り出せます。

Each standalone prefab places an empty tray. To stock it, open **Irise > World Placement > Fruit Tray**, choose the fruit, count and arrangement, then select **Create and Place Tray**. Visitors can take individual pieces by hand or with tweezers.

[ワールドでの操作](howtoplay.md#fruit) · [Controls and behaviour](play-en.md#fruit)

### 果物とミント / Fruit and mint { #garnishes }

**Fruits/Garnish/**　`Cherry` · `LemonHalfSlice` · `LemonSlice` · `LimeHalfSlice` · `LimeSlice` · `MintSprig` · `OrangeHalfSlice` · `OrangeSlice` · `PineappleSlice` · `PinkGrapefruitHalfSlice` · `PinkGrapefruitSlice` · `Strawberry` · `StrawberryHalf`

単品の果物・葉。Slice は輪切り、HalfSlice は半月、StrawberryHalf は半分のいちご。縁や器内に置きます。食用の物はVRで持って口へ、デスクトップでは置き先の目印がない状態で Use を長押しします。

Individual fruit or herb pickups. Slice is a wheel, HalfSlice a half-wheel and StrawberryHalf half a berry. Seat on a compatible rim or place inside a glass. To eat an edible garnish, bring it to the mouth while held in VR, or hold Use on desktop away from placement prompts.

[ワールドでの操作](howtoplay.md#fruit) · [Controls and behaviour](play-en.md#fruit)

### ソフトクリームとアイス / Ice cream { #ice-cream }

**Fruits/Garnish/**　`SoftServe` · `VanillaIceCream`

単品のソフトクリームとバニラアイス。デザートやフロートに使う分を置き、グラスや皿に載せます。

Individual soft-serve and vanilla ice cream toppings. Place the portions you want to serve, and add them to a glass or plate.

[ワールドでの操作](howtoplay.md#fruit) · [Controls and behaviour](play-en.md#fruit)

### 飾りの表示モデル / Garnish visuals { #fruit-models }

**Fruits/Garnish/**　`Cherry_Visual` · `LemonHalfSlice_Visual` · `LemonSlice_Visual` · `MintSprig_Visual` · `OrangeHalfSlice_Visual` · `OrangeSlice_Visual` · `PineappleSlice_Visual` · `PinkGrapefruitHalfSlice_Visual` · `PinkGrapefruitSlice_Visual` · `SoftServe_Visual` · `StrawberryHalf_Visual` · `Strawberry_Visual` · `VanillaIceCream_Visual`

飾りの表示用モデル。つかめる果物には同名の _Visual なしの単品、またはトレーを使います。

Garnish visuals used inside the pickups. For a piece visitors can hold, place the corresponding name without _Visual or use its tray.

## 調製・仕上げの道具 / Mixing and finishing tools

### ジガー / Measuring jiggers { #jigger }

**BarTools/**　`Jigger` · `Jigger30_45`

両口のメジャーカップ。Jigger は30/60 mL、Jigger30_45 は30/45 mL。使う側を上にして目盛りまで注ぎ、別の器へ移します。30 mL 側の中間目盛りは10・20 mL。

Double-ended measures. Jigger is 30/60 mL and Jigger30_45 is 30/45 mL. Turn the desired side up, fill to a mark and pour into the mixing vessel. The 30 mL end has 10 and 20 mL marks.

[ワールドでの操作](howtoplay.md#measure) · [Controls and behaviour](play-en.md#measure)

### 2ピースシェーカー / Two-piece shaker { #shaker }

**BarTools/**　`Shaker`

2ピース式一組。本体へ材料を入れ、逆さのふたを口で手放し、接合してから振ります。VR は両手で引き離し、デスクトップは本体を持ってふたの近くで E で開閉、密閉中に Q 長押しで振ります。

Complete two-piece shaker. Fill the tin, invert the lid, release it at the opening and shake once joined. Pull the pieces apart with two hands in VR. On desktop hold the tin with the lid nearby, use E to toggle and hold Q to shake when sealed.

[ワールドでの操作](howtoplay.md#mix) · [Controls and behaviour](play-en.md#mix)

### 2ピースの本体とふた / Two-piece tins { #shaker-parts }

**BarTools/**　`ShakerTin` · `ShakerLid`

2ピース式の本体とふたの個別プレハブ。組として接合・開閉する標準配置は Shaker を選びます。

Individual tin and lid used by the two-piece set. Place Shaker for a paired, working assembly.

[ワールドでの操作](howtoplay.md#mix) · [Controls and behaviour](play-en.md#mix)

### 3ピースシェーカー / Three-piece shaker { #cobbler }

**BarTools/ThreePieceShaker/**　`ThreePieceShaker`

3ピース式。本体、ストレーナー、キャップが別々に持てます。本体に材料を入れ、ストレーナーとキャップを装着して振り、キャップだけを外すと細い口から注げます。

Three-piece cobbler shaker. Add ingredients to the body, fit the strainer and cap and shake while sealed. Remove just the cap to pour through the narrow outlet.

[ワールドでの操作](howtoplay.md#mix) · [Controls and behaviour](play-en.md#mix)

### 3ピースの本体 / Three-piece body { #cobbler-body }

**BarTools/ThreePieceShaker/**　`Body`

3ピース式の本体部品。組み立て済みの上記プレハブをシーンへ置きます。

Body component of the cobbler shaker. Use the assembled prefab above for serving.

[ワールドでの操作](howtoplay.md#mix) · [Controls and behaviour](play-en.md#mix)

### バースプーン / Bar spoon { #spoon }

**BarTools/**　`BarSpoon`

VR はスプーンの先をグラスの内壁に当て、小さい円を描いて層を混ぜます。デスクトップはグラスを狙いクリック長押し。味見の表示が出たら E。

Trace small circles against the inner wall in VR to mix layers. On desktop aim at the opening and hold left-click. Press E when the tasting prompt appears.

[ワールドでの操作](howtoplay.md#taste) · [Controls and behaviour](play-en.md#taste)

### カクテルストレーナー / Cocktail strainer { #strainer }

**BarTools/**　`CocktailStrainer`

注ぐ側の器の口に掛けます。穴のある面を通して注ぐと氷や果物を元の器に残し、果肉を濾せます。

Seat the julep strainer in the pouring vessel. Pour through the perforated plate to retain ice and fruit and filter pulp.

[ワールドでの操作](howtoplay.md#strain) · [Controls and behaviour](play-en.md#strain)

### 茶こし / Tea strainer { #sieve }

**BarTools/**　`TeaStrainer`

受ける側のグラスの上に保持するか、口の近くで手放して載せます。網を通すと果肉が除かれ、とろみが下がります。

Hold over the receiving glass or release near its opening to seat it. Liquid poured through the mesh loses pulp and its associated thickness.

[ワールドでの操作](howtoplay.md#strain) · [Controls and behaviour](play-en.md#strain)

### ペストル / Muddler { #pestle }

**BarTools/**　`CocktailPestle`

果物やミントを器の底・壁に押し付けて1個ずつ果汁・ミント液にします。デスクトップは器内の材料にひし形を合わせ Use。

Press a fruit or mint garnish against the inside of the vessel to convert one piece to its juice. On desktop aim at the ingredient and press Use when the diamond appears.

[ワールドでの操作](howtoplay.md#fruit) · [Controls and behaviour](play-en.md#fruit)

### ピンセット / Garnish tweezers { #tweezers }

**BarTools/**　`CocktailTweezers`

先端を果物に当て Use でつかみ、向きを決めて Use で放します。デスクトップでは丸が器内、ひし形が縁の置き先です。

Grip one garnish at the tips with Use, orient it and press Use to release. Desktop shows a circle for the inside of a vessel and a diamond for the rim.

[ワールドでの操作](howtoplay.md#fruit) · [Controls and behaviour](play-en.md#fruit)

### ストロー / Straws { #straws }

`BarTools/Straw` · `BarTools/Straws/StrawCharcoal` · `BarTools/Straws/StrawCoralSpiral` · `BarTools/Straws/StrawGrapeSpiral` · `BarTools/Straws/StrawIvory` · `BarTools/Straws/StrawJade` · `BarTools/Straws/StrawLightBlue` · `BarTools/Straws/StrawMintPinstripe` · `BarTools/Straws/StrawPink` · `BarTools/Straws/StrawRaspberrySpiral` · `BarTools/Straws/StrawSodaSpiral` · `BarTools/Straws/StrawWhite` · `BarTools/Straws/StrawYellow`

ストローは色・模様違い。下端が液に沈む深さでグラス内に放します。上端に口を近づけるとグラスを立てたまま飲めます。

Straws share the drinking action across colours and patterns. Release one in the glass with its lower end submerged. Drink at the upper end with the glass upright.

[ワールドでの操作](howtoplay.md#pour) · [Controls and behaviour](play-en.md#pour)

### バーナー / Burner { #burner }

**BarTools/**　`FireBurner`

持って Use を押している間に炎を開いた器の液面へ近づけます。表面層の度数が20%以上で点火。Use を放すとバーナーが消え、器の炎は蓋を閉じるなどして消せます。

Hold Use and touch the flame to the exposed liquid surface. A surface layer of at least 20% ABV can ignite. Release Use to turn off the burner. Closing the vessel extinguishes its flame.

[ワールドでの操作](howtoplay.md#temp) · [Controls and behaviour](play-en.md#temp)

### 粉の振り出し容器 / Powder shakers { #powders }

**BarTools/PowderShakers/**　`CinnamonDispenser` · `CocoaDispenser` · `NutmegDispenser` · `SaltDispenser` · `SugarDispenser`

塩、砂糖、ココア、シナモン、ナツメグの振り出し容器。穴を水平より下に向けて振ります。デスクトップは開いた器を狙いクリックでひと振り（0.5 mL）、長押しで連続します。

Salt, sugar, cocoa, cinnamon and nutmeg shakers. Point the holes down and shake. On desktop aim at an open vessel and click for one 0.5 mL sprinkle, or hold for repeated sprinkles.

[ワールドでの操作](howtoplay.md#powder) · [Controls and behaviour](play-en.md#powder)

### 塩皿・砂糖皿 / Rimming dishes { #dishes }

**BarTools/**　`SaltDish` · `SugarDish`

塩・砂糖の粉皿。対応する空のグラスの縁を粉に当て、回して縁取りします。デスクトップは空のグラスを持って皿を狙い、表示に従ってクリックまたは長押しします。

Salt and sugar dishes for coating a rim. Touch an eligible empty glass rim to the powder and roll it. On desktop hold the empty glass, aim at the dish and click or hold when prompted.

[ワールドでの操作](howtoplay.md#powder) · [Controls and behaviour](play-en.md#powder)

## 提供・記録・計測 / Serving, recording and measuring

### カクテルの名前札 / Cocktail nameplate { #nameplate }

**Extras/**　`CocktailNamePlate`

対応グラスに組み込まれている名前表示。飲み物の入ったグラスを立てて手放すと、材料や飾りが一致するカクテルの名前と星が足元に現れます。通常のグラス配置では札を別途取り付ける必要はありません。

Name display included in supported serving glasses. Set the filled glass down upright. A matching recipe and garnish produce a name and stars around its base. The included glasses already have the display.

[ワールドでの操作](howtoplay.md#cards) · [Controls and behaviour](play-en.md#cards)

### ドリンクカード / Drink card { #card }

**Extras/DrinkCard/**　`DrinkCard`

白紙の記録カード。飲み物入りの器に当て Use で1杯を記録。記録済みカードを空の対応グラスに使うと作成できます。再現モードではヒント欄から材料を呼び、自分で加え、進捗を見ながら作ります。デスクトップは照準で対象を選び、Q でモード切替。ゴミ箱で白紙に戻せます。

Writable card for one drink. Touch a filled vessel and use it to record. Use the recorded card on an eligible empty glass to make the drink, or switch to Reproduce Mode to call ingredients from the hints panel, mix them yourself and follow progress. On desktop aim to select and use Q to switch modes. Return it to a bin to clear it.

[ワールドでの操作](howtoplay.md#cards) · [Controls and behaviour](play-en.md#cards)

### 記入済みカード / Authored cards { #author-cards }

`Extras/DrinkCard/DrinkCardAuthor` · `Extras/DrinkCard/Authored/DrinkCard_Mojito` · `Extras/DrinkCard/Authored/DrinkCard_Shandy` · `Extras/DrinkCard/Authored/DrinkCard_Vodka_Collins`

作者が配る読取専用カード。DrinkCardAuthor は編集用の元、Authored はモヒート、シャンディ、ウォッカコリンズの記入済みカードです。空のグラスと一緒に置きます。回収時は作者が設定した内容に戻ります。

Read-only author cards. DrinkCardAuthor is the authoring base. Authored contains ready-to-use Mojito, Shandy and Vodka Collins cards. Place them beside empty glasses. Returning one restores its authored drink.

[ワールドでの操作](howtoplay.md#cards) · [Controls and behaviour](play-en.md#cards)

### 温冷プレート / Heating and cooling plates { #plates }

**Extras/TemperaturePlate/**　`HeatPlate` · `CoolPlate`

飲料の入った器を上に置く温冷台。温める台は60 °C、冷やす台は4 °Cを目標に温度を変えます。味センサーで同じ層を測ると変化を確かめられます。

Place the filled vessel on the plate to warm it toward 60 °C or cool it toward 4 °C. Sample the same liquid layer with the taste sensor to see the change.

[ワールドでの操作](howtoplay.md#temp) · [Controls and behaviour](play-en.md#temp)

### 味センサー / Taste sensor { #sensor }

**Extras/TasteSensor/**　`TasteSensor`

持って上端の先を液の層、グラスの縁、自分の口元に向けて味・香りを読みます。Use で表示を固定・解除。値を取得できない場所は「—」です。

Hold the sensor and aim its probe at a liquid layer, rim or your own mouth to read taste and aroma. Use freezes or releases the reading. A dash indicates an unavailable reading.

[ワールドでの操作](howtoplay.md#taste) · [Controls and behaviour](play-en.md#taste)

## まとめて置く / Collections { #allinone }

`ALLInOne`

製品の見本を並べた配置です。試用シーンの広い天板に合わせて置き、必要な品を選ぶために使います。

A showroom collection for trying the range. Align it with a large supported surface in a test scene and use it to choose stock.

**Sets/**　`SetBar` · `SetCafe` · `SetGathering` · `SetHome` · `SetIzakaya` · `SetParty`

用途別に器や材料を並べたセットです。内容、回収時間、本・マット・箱の有無は[セット別の一覧](sets.md)で確認できます。

Prearranged service stations. See [set inventories](sets.md) for exact contents, return delays and which include the book, mat and bin.

## 組み込み部品 / Prefab components

以下は完成品に組み込む部品です。通常の設置では上の完成品を選んでください。 / The following components are included inside finished products. Use the assembled items above for standard placement.

**_Parts/Property/**　`PropertyAbsinthe` · `PropertyAmaro` · `PropertyAppleCider` · `PropertyAppleJuice` · `PropertyAromaticBitters` · `PropertyBeerDry` · `PropertyBeerIPA` · `PropertyBeerKuro` · `PropertyBeerNama` · `PropertyBerryLiqueur` · `PropertyBitterAperitif` · `PropertyBlackTea` · `PropertyBlueCuracao` · `PropertyBrandy` · `PropertyCherryJuice` · `PropertyCoconutMilk` · `PropertyCoffee` · `PropertyCoffeeLiqueur` · `PropertyCola` · `PropertyCranberryJuice` · `PropertyCream` · `PropertyCreamLiqueur` · `PropertyDryFortifiedWhiteWine` · `PropertyDryVermouth` · `PropertyEggWhite` · `PropertyEggYolk` · `PropertyEnergyDrink` · `PropertyFalernum` · `PropertyGin` · `PropertyGingerAle` · `PropertyGingerJuice` · `PropertyGrapefruitPeelEssence` · `PropertyGreenTea` · `PropertyGrenadine` · `PropertyHerbalLiqueur` · `PropertyHoneySyrup` · `PropertyLemon` · `PropertyLemonPeelEssence` · `PropertyLemonPulpJuice` · `PropertyLimeJuice` · `PropertyLimePeelEssence` · `PropertyLovePotion` · `PropertyLycheeLiqueur` · `PropertyMaraschinoLiqueur` · `PropertyMelonLiqueur` · `PropertyMilk` · `PropertyMintJuice` · `PropertyOrangeBitters` · `PropertyOrangeBlossomEssence` · `PropertyOrangeJuice` · `PropertyOrangeLiqueur` · `PropertyOrangePeelEssence` · `PropertyOrangePulpJuice` · `PropertyOrgeat` · `PropertyPassionFruitSyrup` · `PropertyPeachLiqueur` · `PropertyPineappleJuice` · `PropertyPinkGrapefruitJuice` · `PropertyRaspberrySyrup` · `PropertyRedBitterLiqueur` · `PropertyRedWine` · `PropertyRoseEssence` · `PropertySimpleSyrup` · `PropertySloeLiqueur` · `PropertySparklingWater` · `PropertySparklingWine` · `PropertySpiceEssence` · `PropertyStrawberryJuice` · `PropertySweetFortifiedRedWine` · `PropertySweetVermouth` · `PropertyTequila` · `PropertyVodka` · `PropertyWater` · `PropertyWhiskey` · `PropertyWhiteRum` · `PropertyWhiteWine` · `PropertyWholeEgg`

液体の初期量・味・香味などを供給する中身のプリセット。

Contents presets defining stock liquids, amounts and flavours.

**_Parts/Flavor/**　`DrinkFlavorAgave` · `DrinkFlavorAlcohol` · `DrinkFlavorAlmond` · `DrinkFlavorApple` · `DrinkFlavorBerry` · `DrinkFlavorBitterOrange` · `DrinkFlavorBlackTea` · `DrinkFlavorCaffeine` · `DrinkFlavorCarawaySeed` · `DrinkFlavorCherry` · `DrinkFlavorCider` · `DrinkFlavorCinnamon` · `DrinkFlavorCitrusPeel` · `DrinkFlavorCocoa` · `DrinkFlavorCoconut` · `DrinkFlavorCoffee` · `DrinkFlavorCoriander` · `DrinkFlavorCranberry` · `DrinkFlavorCream` · `DrinkFlavorEgg` · `DrinkFlavorGinger` · `DrinkFlavorGrape` · `DrinkFlavorGrapefruit` · `DrinkFlavorGrapefruitPeel` · `DrinkFlavorGreenTea` · `DrinkFlavorHerb` · `DrinkFlavorHoney` · `DrinkFlavorHop` · `DrinkFlavorJuniper` · `DrinkFlavorLemon` · `DrinkFlavorLemonPeel` · `DrinkFlavorLime` · `DrinkFlavorLimePeel` · `DrinkFlavorLove` · `DrinkFlavorLychee` · `DrinkFlavorMalt` · `DrinkFlavorMellow` · `DrinkFlavorMelon` · `DrinkFlavorMilk` · `DrinkFlavorMint` · `DrinkFlavorNutmeg` · `DrinkFlavorOak` · `DrinkFlavorOrange` · `DrinkFlavorOrangeBlossom` · `DrinkFlavorOrangePeel` · `DrinkFlavorPassionFruit` · `DrinkFlavorPeach` · `DrinkFlavorPineapple` · `DrinkFlavorPomegranate` · `DrinkFlavorPulp` · `DrinkFlavorRaspberry` · `DrinkFlavorRoasted` · `DrinkFlavorRose` · `DrinkFlavorSakura` · `DrinkFlavorSloe` · `DrinkFlavorSparkling` · `DrinkFlavorSpice` · `DrinkFlavorStrawberry` · `DrinkFlavorSugarcane` · `DrinkFlavorWine` · `DrinkFlavorWormwood`

味・香りを構成するフレーバー成分。

Individual flavour components for drink recipes.

**_Parts/SurfacePatterns/**　`PatternCream` · `PatternGlass` · `PatternSpray0` · `PatternSpray1` · `PatternSpray10` · `PatternSpray2` · `PatternSpray3` · `PatternSpray4` · `PatternSpray5` · `PatternSpray6` · `PatternSpray7` · `PatternSpray8` · `PatternSpray9`

クリーム・グラス・スプレー用の表面模様。

Surface decoration presets for cream, glass and sprays.

**_Parts/PowderSystem/GeneratedGlasses/**　`PowderCocktailGlass` · `PowderCoupeGlass` · `PowderFluteGlass` · `PowderRocksGlass` · `PowderSakeDish` · `PowderTumblerGlass` · `PowderWineGlass`

縁の粉表現を持つ器の構成用モデル。

Vessel components used for powder rim effects.

**_Parts/PowderSystem/**　`PowderEmitEffecter`

粉を振り出したときの粒の表示。

Particle effect for dispensed powder.

**BarTools/PowderShakers/**　`PowderDispenserBase`

粉の振り出し容器の共通ベース。完成品は素材名で選びます。

Common powder shaker base. Choose the ingredient-named pickup for service.

**_Parts/**　`FloatingIce` · `FloatingIceCubes` · `FloatingCrushedIce`

丸氷・角氷・クラッシュアイスのバケツ内の個別部品。

Round ice, ice cubes and crushed ice portions used in the buckets.

**_Parts/**　`GlassOnTheRock`

ロックグラスの器部品。客用には Glasses/GlassRocks を配置します。

Rocks glass component. Place Glasses/GlassRocks for guests.

**_Parts/BasicPrefab/**　`DrinkPickup` · `DrinkController` · `DrinkFixing`

持つ器、液体操作、固定サーバーの制御。

Pickup, liquid handling and fixed dispenser controllers.

**_Parts/BasicPrefab/**　`DesktopPourGuide` · `FloatingItemDesktopGuide`

注ぐ・飾る際のデスクトップ用照準表示。

Desktop aiming prompts for pouring and positioning items.

**_Parts/BasicPrefab/**　`EmitDirectionPlacer` · `LiquidVolumePlacer`

注ぎ口の位置・向きと液体の配置に使う設定部品。

Authoring helpers for the outlet pose and liquid volume.

**_Parts/BasicPrefab/**　`OralTasteEffecter`

飲食時に味・香りを見せる演出。

Taste effects for eating and drinking.

**_Parts/BasicPrefab/**　`RespawnButton` · `RespawnFeature` · `RespawnIndicator` · `RespawnTrashBox`

返却の操作部、制御、予告表示、ゴミ箱の回収部。

Return switch, respawn controller, warning indicator and bin mechanism.

**_Parts/BasicPrefab/**　`TowerNode`

タワーの各段を構成する器。

Cup node used to assemble the champagne tower.

**_Parts/BasicPrefab/**　`GourmetSticker` · `GourmetSticker Mono`

製品ラベル用ステッカーの通常・単色表示。

Standard and monochrome product stickers.

**Assets/IriseGourmetPrefabs/Model/**　`IGP_IceTongsTemp`

Assets/IriseGourmetPrefabs/Model/ にあるトングのモデル部品。使用時は Ice/IceTongs を選びます。

Tongs model in Assets/IriseGourmetPrefabs/Model/. Place Ice/IceTongs for the working pickup.

## ファイル名が違う場合 / Filename changes

左は配布済みβ1、右は同じアセットの整理後の名前です。使用中の Project にある方を選びます。 / The left column is the packaged beta 1 name. Use the right column if your Project shows the renamed asset.

| β1 | 整理後 / Renamed |
|---|---|
| `BarTools/Jigger` | `BarTools/Jigger30_60` |
| `BarTools/PowderShakers/CinnamonDispenser` | `BarTools/PowderShakers/PowderShakerCinnamon` |
| `BarTools/PowderShakers/CocoaDispenser` | `BarTools/PowderShakers/PowderShakerCocoa` |
| `BarTools/PowderShakers/NutmegDispenser` | `BarTools/PowderShakers/PowderShakerNutmeg` |
| `BarTools/PowderShakers/PowderDispenserBase` | `_Parts/PowderShakerBase` |
| `BarTools/PowderShakers/SaltDispenser` | `BarTools/PowderShakers/PowderShakerSalt` |
| `BarTools/PowderShakers/SugarDispenser` | `BarTools/PowderShakers/PowderShakerSugar` |
| `BarTools/SaltDish` | `BarTools/DishSalt` |
| `BarTools/SugarDish` | `BarTools/DishSugar` |
| `BarTools/ThreePieceShaker/Body` | `_Parts/ShakerCobbler/Body` |
| `BarTools/ThreePieceShaker/ThreePieceShaker` | `BarTools/ShakerCobbler` |
| `Extras/DrinkCard/Authored/DrinkCard_Mojito` | `Extras/DrinkCard/Authored/DrinkCardMojito` |
| `Extras/DrinkCard/Authored/DrinkCard_Shandy` | `Extras/DrinkCard/Authored/DrinkCardShandy` |
| `Extras/DrinkCard/Authored/DrinkCard_Vodka_Collins` | `Extras/DrinkCard/Authored/DrinkCardVodkaCollins` |
| `Extras/TemperaturePlate/CoolPlate` | `Extras/TemperaturePlate/PlateCool` |
| `Extras/TemperaturePlate/HeatPlate` | `Extras/TemperaturePlate/PlateHeat` |
| `Fruits/Garnish/Cherry_Visual` | `_Parts/Garnish/Cherry_Visual` |
| `Fruits/Garnish/LemonHalfSlice_Visual` | `_Parts/Garnish/LemonHalfSlice_Visual` |
| `Fruits/Garnish/LemonSlice_Visual` | `_Parts/Garnish/LemonSlice_Visual` |
| `Fruits/Garnish/MintSprig_Visual` | `_Parts/Garnish/MintSprig_Visual` |
| `Fruits/Garnish/OrangeHalfSlice_Visual` | `_Parts/Garnish/OrangeHalfSlice_Visual` |
| `Fruits/Garnish/OrangeSlice_Visual` | `_Parts/Garnish/OrangeSlice_Visual` |
| `Fruits/Garnish/PineappleSlice_Visual` | `_Parts/Garnish/PineappleSlice_Visual` |
| `Fruits/Garnish/PinkGrapefruitHalfSlice_Visual` | `_Parts/Garnish/PinkGrapefruitHalfSlice_Visual` |
| `Fruits/Garnish/PinkGrapefruitSlice_Visual` | `_Parts/Garnish/PinkGrapefruitSlice_Visual` |
| `Fruits/Garnish/SoftServe_Visual` | `_Parts/Garnish/SoftServe_Visual` |
| `Fruits/Garnish/StrawberryHalf_Visual` | `_Parts/Garnish/StrawberryHalf_Visual` |
| `Fruits/Garnish/Strawberry_Visual` | `_Parts/Garnish/Strawberry_Visual` |
| `Fruits/Garnish/VanillaIceCream_Visual` | `_Parts/Garnish/VanillaIceCream_Visual` |
| `Ice/CrushedIceBucket` | `Ice/IceBucketCrushed` |
| `Ice/IceCubeBucket` | `Ice/IceBucketCube` |
