# プレハブ仕様

以下のプレハブ名は Unity の Project ウィンドウにある Assets/IriseGourmetPrefabs/Prefab/ からの相対パスです。拡張子は .prefab です。[IGP_ALLInOne](#allinone) とセット(IGP_Set…)だけは一つ上の Assets/IriseGourmetPrefabs/ にあります。

[机](#surfaces) ・ [レシピ本](#book) ・ [バーマット](#mat) ・ [缶](#cans) ・ [ゴミ箱](#bins) ・ [リスポーン](#respawn) ・ [器の容量](#glasses) ・ [ディスペンサー](#dispenser) ・ [粉皿](#dishes) ・ [模様スプレー](#surface-patterns) ・ [風味成分](#flavour-components)

## 作業台と片付け

### 天板の接地面 { #surfaces }

机の見た目を作るメッシュとは別に、缶やグラスの底を支える当たり判定が必要です。まず Hierarchy で机を選び、**[Irise > テーブルコライダー自動設定](editor.md#table)** を開きます。配膳面の高さを選んで設定し、シーンを保存します。

当たり判定を手動で置くときは、天板と一緒に動く子にし、上面の高さと外周を合わせます。四角い机なら **Box Collider** の **Is Trigger** をオフにした接地面も使えます。レイヤーは PickupNoEnvironment（14）にします。

### レシピ本 { #book }

**Extras/**　`IGP_RecipeBook`

レシピ本は開いたページを読める高さに置きます。材料を呼び出すには、瓶・ピッチャー・飾り・道具を棚に置き、手の届く天板にバーマットを敷きます。本と材料とマットは自動で関連付けられます。

Play 開始時またはビルド時に、シーンの材料で作れるレシピが本に載ります。飾りを使うレシピは必要な個数の飾りがあるとき、シェイクするレシピはシェーカーもあるときに載ります。果物とペストルがあれば、その果汁を使うレシピと搾り方も載ります。

**材料を呼ぶ** を押すと、棚の材料がマットに並びます。シェイクするレシピではシェーカーとジガー、ステアや層を重ねるレシピではバースプーンも呼び出せます。

![左ページで選んだレシピの分量が右ページに表示されます。](photos/recipe.webp)

[ワールドでの操作](howtoplay.md#recipes)

### バーマット { #mat }

**CocktailTools/**　`IGP_BarMat`

標準サイズは幅60 cm、奥行き30 cmです。コライダーを設定した机に水平に置き、マット上を空けます。レシピ本は使う人に最も近いマットへ材料と道具を運びます。マットが複数あっても、本と関連付ける作業は要りません。近くにマットがないと、材料は目の前の机に並びます。

**片付け**ボタンは誰が呼んだ品でも、マット上の品を元の場所・初期状態へ戻します。シェーカーの中身も戻るので、調製中の飲み物を残したいときはシェーカーをマットから移します。

マットは標準で固定です。[IGP_SetBar](sets.md#set-bar) と [IGP_ALLInOne](#allinone) には、固定のマットと持って運べるマットが1枚ずつ入っています。**BarMatGrip > プレイヤーが移動できる**をオンにすると、端の取っ手が有効になります。取っ手で持ち上げると、載っていた対応の器・飾りも一緒に運べます。

![平らな面が材料の着地点です。移動を有効にした場合は端の取っ手で運べます。](photos/mat.webp)

[ワールドでの操作](howtoplay.md#recipes)

### ゴミ箱 { #bins }

**Cans/**　`IGP_TrashBoxPlastic` · `IGP_TrashBoxSteel` · `IGP_TrashBoxWood`

樹脂、金属、木の箱は外観違いです。投入口を手の届く高さに置き、上を空けます。缶やカードと結び付ける作業は要りません。

缶を投入口で放すか投げ入れると回収され、最初に配置した棚へ未開封の状態で戻ります。

![開いた投入口で缶を手放します。](photos/bin.webp)

[ワールドでの操作](howtoplay.md#return)

### リスポーンの設定と予告 { #respawn }

缶や器が戻る位置はシーンに最初に置いた位置です。Unity の **[Irise > シーン配置物の管理 > リスポーン設定](editor.md#respawn)** で名前または Hierarchy の場所を絞り、対象の行で有効・無効、待ち時間（秒）、持ち主が近い間の延長を選びます。まとめて適用すると、表示中の対象すべてにこの3項目が書き込まれます。

| 初期設定の対象 | 棚へ戻るまで |
|---|---|
| 単品の缶、[IGP_SetHome](sets.md#set-home)・[IGP_SetIzakaya](sets.md#set-izakaya)・[IGP_SetGathering](sets.md#set-gathering) の自動返却対象 | 60秒 |
| [IGP_SetBar](sets.md#set-bar)・[IGP_SetCafe](sets.md#set-cafe)・[IGP_SetParty](sets.md#set-party) の自動返却対象 | 1800秒（30分） |

待ち時間の最後の約12秒に予告が出て、予告中につかむと返却を中断できます。「持ち主が近い間の延長」をオンにすると、持ち主が品の近くでそちらを向いている間は返却が延びます。[逆さでの返却・返却ボタンの操作](howtoplay.md#return)

## グラスと器 { #glasses }

| プレハブ | 形 | 容量 |
| --- | --- | ---: |
| `Glasses/IGP_GlassBeerMug` | ジョッキ | 320 mL |
| `Glasses/IGP_GlassCocktail` | 逆三角形 | 90 mL |
| `Glasses/IGP_GlassCoupe` | 浅い丸杯 | 120 mL |
| `Glasses/IGP_GlassCup` | コップ | 200 mL |
| `Glasses/IGP_GlassFlute` | 細長い脚付き | 180 mL |
| `Glasses/IGP_GlassRocks` | 背の低い広口 | 200 mL |
| `Glasses/IGP_GlassSake` | 酒器 | 91 mL |
| `Glasses/IGP_GlassShot` | ショット | 30 mL |
| `Glasses/IGP_GlassTumbler` | 背の高いグラス | 365 mL |
| `Glasses/IGP_GlassWine` | ワイングラス | 475 mL |
| `Glasses/IGP_GlassYunomi` | 湯呑 | 170 mL |
| `Glasses/IGP_PlateWhite` | 白い浅皿 | 304 mL |
| `Glasses/IGP_GlassMug` | マグカップ | 404 mL |
| `Glasses/IGP_GlassParfait` | パフェグラス | 300 mL |
| `Glasses/IGP_GlassSakazukiLarge` | 大盃 | 1800 mL |

表の容量は満杯までの液量です。平らな天板に底を合わせ、飲み口の上に瓶を傾けられる空間を空けます。

湯呑を置くときは `Glasses/IGP_GlassYunomi` を使います。`DrinkSupply/TeaSet/Yunomi` は Variant の元になる部品です。

表のどの器にも、縁に粉を付けたり、液面に模様を付けたり、カードに記録した飲み物を再現したりできます。

[注ぐ・飲む操作](howtoplay.md#pour) ・ [粉を付ける操作](howtoplay.md#powder) ・ [フレアの操作](howtoplay.md#flair)

### シャンパンタワー { #tower }

**Glasses/**　`IGP_ChampagneTower`

五段のタワーです。水平な台に底を合わせ、最上段より上に瓶の口を運べる高さを確保します。

別の大きさで組むときは **[Irise > ワールド配置 > シャンパンタワー](editor.md#placement)** で元のグラスを選び、段数を1〜10段から選びます。横幅と段の高さはグラスから自動測定でき、それぞれ個別に手入力もできます。シーン上のグラスをコピー元にすると、そのグラスが頂上に残ります。

[ワールドでの操作](howtoplay.md#dispense)

## 缶 { #cans }

フォルダーは `Cans/` です。

どの缶も容量350 mL、初期量320 mLです。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| ドライビール<br>`IGP_CanBeerDry` | 0 °C | 5.5% | 炭酸、ホップ、麦芽。ビール4種で炭酸が最も強く、苦味は最も弱い |
| IPA<br>`IGP_CanBeerIPA` | 0 °C | 6.5% | 炭酸、ホップ、麦芽。ビール4種でホップの風味と苦味が最も強い |
| 黒ビール<br>`IGP_CanBeerKuro` | 0 °C | 8% | 炭酸、ホップ、麦芽。ビール4種で麦芽の風味が最も強く、炭酸は最も弱い |
| 生ビール<br>`IGP_CanBeerNama` | 0 °C | 5% | 炭酸、ホップ、麦芽。ホップと麦芽の風味が同じ強さ |
| コーラ<br>`IGP_CanCola` | 8 °C | 0% | スパイス、カフェイン、炭酸 |
| エナジードリンク<br>`IGP_CanEnergyDrink` | 8 °C | 0% | パイナップル、さくらんぼ、カフェイン、炭酸 |
| ジンジャーエール<br>`IGP_CanGingerAle` | 8 °C | 0% | しょうが、炭酸 |
| 炭酸水<br>`IGP_CanSparklingWater` | 10 °C | 0% | 炭酸 |

[ワールドでの操作](howtoplay.md#pour)

## 瓶・ピッチャー・ポット

瓶・ピッチャー・ポットは棚の定位置から何度でも使える材料です。下の表の温度・度数・風味は初期値です。

### ビール・ワイン { #beer }

フォルダーは `DrinkSupply/BeerBottle/` と `DrinkSupply/WineBottle/` です。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| ドライビール<br>`IGP_BottleBeerDry` | 0 °C | 5.5% | 炭酸、ホップ、麦芽。ビール4種で炭酸が最も強く、苦味は最も弱い |
| IPA<br>`IGP_BottleBeerIPA` | 0 °C | 6.5% | 炭酸、ホップ、麦芽。ビール4種でホップの風味と苦味が最も強い |
| 黒ビール<br>`IGP_BottleBeerKuro` | 0 °C | 8% | 炭酸、ホップ、麦芽。ビール4種で麦芽の風味が最も強く、炭酸は最も弱い |
| 生ビール<br>`IGP_BottleBeerNama` | 0 °C | 5% | 炭酸、ホップ、麦芽。ホップと麦芽の風味が同じ強さ |
| シードル<br>`IGP_BottleCidre` | 20 °C | 5.5% | りんご、炭酸 |
| 赤ワイン<br>`IGP_BottleRedWine` | 17 °C | 12.5% | ブドウ、ミックスベリー、樽 |
| 白ワイン<br>`IGP_BottleWhiteWine` | 10 °C | 12.5% | ブドウ、りんご |
| スパークリングワイン<br>`IGP_BottleSparklingWine` | 5 °C | 12% | ブドウ、炭酸 |
| 梅酒<br>`IGP_BottleUmeshu` | 20 °C | 14% | アーモンド |
| 日本酒<br>`IGP_BottleSake` | 15 °C | 15% | 米 |

[ワールドでの操作](howtoplay.md#pour)

### 蒸留酒 { #spirits }

フォルダーは `DrinkSupply/SpiritBottle/` です。

注ぎ口は初めから開いています。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| アブサン<br>`IGP_BottleAbsinthe` | 20 °C | 65% | ニガヨモギ、スパイス |
| ブランデー<br>`IGP_BottleBrandy` | 20 °C | 40% | ブドウ |
| ジン<br>`IGP_BottleGin` | 20 °C | 40% | ジュニパー |
| ニュートラルスピリッツ<br>`IGP_BottleNeutralSpirit` | 20 °C | 96% | アルコール |
| テキーラ<br>`IGP_BottleTequila` | 20 °C | 40% | アガベ |
| ウォッカ<br>`IGP_BottleVodka` | 20 °C | 40% | アルコール。基本味には苦味と甘味を含む |
| ウイスキー<br>`IGP_BottleWhiskey` | 20 °C | 40% | 樽 |
| ホワイトラム<br>`IGP_BottleWhiteRum` | 20 °C | 40% | サトウキビ |

[ワールドでの操作](howtoplay.md#pour)

### リキュール { #liqueurs }

フォルダーは `DrinkSupply/LiqueurBottle/` です。アプリコットリキュールだけは `DrinkSupply/WineBottle/` にあります。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| アプリコットリキュール<br>`IGP_BottleApricotLiqueur` | 20 °C | 18% | アプリコット |
| ベリーリキュール<br>`IGP_BottleBerryLiqueur` | 20 °C | 17% | ミックスベリー |
| ビターアペリティフ<br>`IGP_BottleBitterAperitif` | 20 °C | 25% | オレンジ |
| コーヒーリキュール<br>`IGP_BottleCoffeeLiqueur` | 20 °C | 20% | コーヒー、カフェイン |
| クリームリキュール<br>`IGP_BottleCreamLiqueur` | 8 °C | 17% | ミルク、ココア |
| ファレルナム<br>`IGP_BottleFalernum` | 20 °C | 11% | ライムピール、アーモンド、しょうが、スパイス |
| ハーブリキュール<br>`IGP_BottleHerbalLiqueur` | 20 °C | 40% | ハーブ |
| ブルーキュラソー<br>`IGP_BottleLiqueurBlue` | 0 °C | 21% | オレンジ |
| メロンリキュール<br>`IGP_BottleLiqueurGreen` | 0 °C | 25% | メロン |
| 赤いビターリキュール<br>`IGP_BottleLiqueurRed` | 0 °C | 20% | コリアンダー、キャラウェイシード |
| ライチリキュール<br>`IGP_BottleLycheeLiqueur` | 20 °C | 18% | ライチ |
| マラスキーノリキュール<br>`IGP_BottleMaraschinoLiqueur` | 20 °C | 30% | さくらんぼ、アーモンド |
| オレンジリキュール<br>`IGP_BottleOrangeLiqueur` | 20 °C | 40% | オレンジ |
| ピーチリキュール<br>`IGP_BottlePeachLiqueur` | 20 °C | 18% | 桃 |

[ワールドでの操作](howtoplay.md#pour)

### ベルモット { #fortified }

フォルダーは `DrinkSupply/LiqueurBottle/` です。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| ドライベルモット<br>`IGP_BottleDryVermouth` | 5 °C | 18% | ニガヨモギ |
| スイートベルモット<br>`IGP_BottleSweetVermouth` | 5 °C | 16% | ニガヨモギ |

[ワールドでの操作](howtoplay.md#pour)

### 割り材・果汁 { #juices }

フォルダーは `DrinkSupply/JuiceBottle/`・`DrinkSupply/LiqueurBottle/`・`DrinkSupply/SmallBottle/` です。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| りんごジュース<br>`IGP_BottleAppleJuice` | 20 °C | 0% | りんご |
| クランベリージュース<br>`IGP_BottleCranberryJuice` | 20 °C | 0% | クランベリー |
| ジンジャーエール<br>`IGP_BottleGingerAle` | 8 °C | 0% | しょうが、炭酸 |
| レモン果汁<br>`IGP_BottleLemonJuice` | 25 °C | 0% | レモン |
| ライム果汁<br>`IGP_BottleLimeJuice` | 5 °C | 0% | ライム |
| パイナップルジュース<br>`IGP_BottlePineappleJuice` | 5 °C | 0% | パイナップル |
| トマトジュース<br>`IGP_BottleTomatoJuice` | 10 °C | 0% | トマト |

[ワールドでの操作](howtoplay.md#pour)

### ビターズ・シロップ { #syrups }

フォルダーは `DrinkSupply/SmallBottle/` です。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| アロマチックビターズ<br>`IGP_BottleAromaticBitters` | 20 °C | 45% | スパイス |
| オレンジビターズ<br>`IGP_BottleOrangeBitters` | 20 °C | 45% | オレンジピール |
| グレナデンシロップ<br>`IGP_BottleGrenadine` | 20 °C | 0% | ザクロ |
| はちみつシロップ<br>`IGP_BottleHoneySyrup` | 20 °C | 0% | はちみつ |
| オルジャーシロップ<br>`IGP_BottleOrgeat` | 20 °C | 0% | アーモンド |
| パッションフルーツシロップ<br>`IGP_BottlePassionFruitSyrup` | 20 °C | 0% | パッションフルーツ |
| ラズベリーシロップ<br>`IGP_BottleRaspberrySyrup` | 20 °C | 0% | ミックスベリー |
| シュガーシロップ<br>`IGP_BottleSimpleSyrup` | 20 °C | 0% | 砂糖の甘味 |

[ワールドでの操作](howtoplay.md#pour)

### 風味を加える瓶 { #essences }

フォルダーは `DrinkSupply/EssenceBottle/` です。

果皮・花・スパイスの風味やラブポーションの効果を少量ずつ加える振り出し瓶です。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| シトラスピールエッセンス<br>`IGP_BottleCitrusPeelEssence` | 20 °C | 0% | シトラスピール |
| フラワーエッセンス<br>`IGP_BottleFlowerEssence` | 20 °C | 0% | 花 |
| バラのエッセンス<br>`IGP_BottleRoseEssence` | 20 °C | 0% | バラ |
| スパイスのエッセンス<br>`IGP_BottleSpiceEssence` | 20 °C | 0% | スパイス |
| ラブポーション<br>`IGP_BottleLovePotion` | 20 °C | 0% | ラブ |

[ワールドでの操作](howtoplay.md#pour)

### ワインの瓶モデル { #generated-wine }

フォルダーは `_Parts/GeneratedBottles/` です。

白ワインと赤ワインを繰り返し供給できる完成品です。外観だけを配置する果汁瓶・エッセンス瓶のモデルとは異なり、棚から手に取って使用できます。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| 白ワイン<br>`IGP_WhiteWineBottle` | 10 °C | 12.5% | ブドウ、りんご |
| 赤ワイン<br>`IGP_WineBottle` | 17 °C | 12.5% | ブドウ、ミックスベリー、樽 |

[ワールドでの操作](howtoplay.md#pour)

### エッセンス・果汁の瓶モデル { #generated-juice }

**_Parts/GeneratedBottles/**　`IGP_EssenceBottle` · `IGP_FruitsJuiceBottle`

外観を作るためのモデルです。成分や操作を含む供給瓶をシーンに置くには、材料名の付いた完成品（例：BottleLemonJuice、BottleRoseEssence）を選びます。

[ワールドでの操作](howtoplay.md#pour)

### ピッチャー { #pitchers }

フォルダーは `DrinkSupply/Pitcher/` です。

レシピで全卵を使うときは、指定量を卵白5：卵黄3に分けます。`DrinkSupply/HotPitcher/HotPitcher` は中身の入っていない温かい飲み物用ピッチャーです。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| 紅茶<br>`IGP_PitcherBlackTea` | 60 °C | 0% | 紅茶、カフェイン |
| ココナッツミルク<br>`IGP_PitcherCoconutMilk` | 8 °C | 0% | ココナッツ |
| コーヒー<br>`IGP_PitcherCoffee` | 20 °C | 0% | コーヒー、カフェイン |
| クリーム<br>`IGP_PitcherCream` | 8 °C | 0% | ミルク |
| 卵白<br>`IGP_PitcherEggWhite` | 8 °C | 0% | 卵 |
| 卵黄<br>`IGP_PitcherEggYolk` | 8 °C | 0% | 卵 |
| しょうが汁<br>`IGP_PitcherGingerJuice` | 20 °C | 0% | しょうが |
| 緑茶<br>`IGP_PitcherGreenTea` | 90 °C | 0% | 緑茶、カフェイン |
| 烏龍茶<br>`IGP_PitcherOolongTea` | 8 °C | 0% | 紅茶、香ばしさ、カフェイン |
| 麦茶<br>`IGP_PitcherBarleyTea` | 10 °C | 0% | 麦芽 |
| 牛乳<br>`IGP_PitcherMilk` | 10 °C | 0% | ミルク |
| オレンジジュース<br>`IGP_PitcherOrangeJuice` | 10 °C | 0% | オレンジ |
| 炭酸水<br>`IGP_PitcherSparklingWater` | 10 °C | 0% | 炭酸 |
| ホットコーヒー<br>`IGP_PitcherHotCoffee` | 80 °C | 0% | コーヒー、カフェイン |
| ホットミルク<br>`IGP_PitcherHotMilk` | 60 °C | 0% | ミルク |
| お湯<br>`IGP_PitcherHotWater` | 100 °C | 0% | 風味なし |
| 水<br>`IGP_PitcherWater` | 0 °C | 0% | 風味なし |
| 全卵<br>`IGP_PitcherWholeEgg` | 8 °C | 0% | 卵 |

[ワールドでの操作](howtoplay.md#pour)

### 急須とティーポット { #teapots }

フォルダーは `DrinkSupply/TeaSet/` と `DrinkSupply/TeaSet/TeaPots/` です。

| 中身とプレハブ名 | 初期温度 | アルコール度数 | 風味・成分の特徴 |
|---|---:|---:|---|
| 緑茶の急須<br>`IGP_KyusuGreenTea` | 90 °C | 0% | 緑茶、カフェイン |
| 紅茶のティーポット<br>`IGP_BlackTeaPot` | 60 °C | 0% | 紅茶、カフェイン |
| 烏龍茶のティーポット<br>`IGP_OolongPot` | 90 °C | 0% | 紅茶、香ばしさ、カフェイン |

`DrinkSupply/TeaSet/Kyusu` は中身の入っていない急須です。

[ワールドでの操作](howtoplay.md#pour)

## ディスペンサー

### ビアタップ { #taps }

**Dispensers/**　`IGP_BeerTap` · `IGP_BeerBarrelTap` · `IGP_TapSparklingWater`

卓上のサーバーと樽型のサーバーはどちらも、単品の初期設定では生ビールを出します。`IGP_TapSparklingWater` は炭酸水を出す卓上のサーバーです。注ぎ口の下にグラスが入る高さで固定します。[`IGP_SetBar`](sets.md#set-bar) の卓上タップは炭酸水、[`IGP_SetParty`](sets.md#set-party) の樽付きタップと [`IGP_SetIzakaya`](sets.md#set-izakaya)・[`IGP_SetGathering`](sets.md#set-gathering) の卓上タップは生ビールです。

[ワールドでの操作](howtoplay.md#dispense)

### 壁付けディスペンサー { #dispenser }

**Dispensers/**　`IGP_LiquorDispenser`

単品の壁付けディスペンサーには炭酸水が入っています。グラスを手に持って受けるとグラスの8割まで注ぎます。グラスを注ぎ口の下に置き、手ぶらでレバーを操作すると30 mLで止まります。

**[Irise > ワールド配置 > ディスペンサー](editor.md#placement)** で中身・定量を選べます。**8割まで**に設定すると、手持ちの対応グラスの8割まで注ぎます。定量を選ぶと、器の空き容量にかかわらず指定量を吐出します。器を手に持たずレバーを押したときは、「8割まで」の装置も登録された定量を出します。設置時は壁または天井に固定し、使うグラスを注ぎ口の下へ差し込める高さにします。

配置ツールでは壁付けと天井吊りを選び、各台の中身、吐出量、列の順を設定できます。シーンビューでは1台なら設置面をクリックし、複数台なら列の両端をドラッグします。天井吊りでは床から注ぎ口までの高さも指定できます。配置済みの装置を選ぶと、中身・吐出量の変更、左右の入れ替え、列への追加ができます。

![注ぎ口の真下でグラスに受けます。単品の初期設定では、手に持ったグラスの8割まで炭酸水を注ぎます。](photos/dispenser-glass.webp)

[ワールドでの操作](howtoplay.md#dispense)

## 氷・果物・飾り

### 丸氷のバケツ { #round-ice }

**CocktailTools/Ice/**　`IGP_IceBucketRound`

丸氷の直径は5.8 cmで、バケツには丸氷が13個入っています。氷がグラスの口を通らないときは口の広い器を選ぶか、アイスピックで削って小さくできます。

[ワールドでの操作](howtoplay.md#ice)

### 角氷・クラッシュアイス・空のバケツ { #ice-buckets }

**CocktailTools/Ice/**　`IGP_IceBucketCube` · `IGP_IceBucketCrushed` · `IGP_IceBucketEmpty`

角氷のバケツには氷が13個、クラッシュアイスのバケツにはトングで取れる氷が16すくい分入っています。クラッシュアイスは口の狭いグラスにも入れられます。空のバケツは別のバケツから移した氷をまとめるのに使えます。

[ワールドでの操作](howtoplay.md#ice)

### アイストング { #tongs }

**CocktailTools/Ice/**　`IGP_IceTongs`

丸氷、角氷、クラッシュアイスをバケツからグラスへ移せます。

[ワールドでの操作](howtoplay.md#ice)

### アイスピック { #pick }

**CocktailTools/Ice/**　`IGP_IcePick`

氷の直径を少しずつ削る道具です。削れる下限は元の体積の10%です。氷がリスポーンすると、配置時の大きさに戻ります。

[ワールドでの操作](howtoplay.md#ice)

### 果物のトレー { #trays }

**Garnish/Trays/**　`IGP_FruitTrayCherry` · `IGP_FruitTrayLemonHalfSlice` · `IGP_FruitTrayLemonSlice` · `IGP_FruitTrayLimeHalfSlice` · `IGP_FruitTrayLimeSlice` · `IGP_FruitTrayMintSprig` · `IGP_FruitTrayOrangeHalfSlice` · `IGP_FruitTrayOrangeSlice` · `IGP_FruitTrayPineappleSlice` · `IGP_FruitTrayPinkGrapefruitHalfSlice` · `IGP_FruitTrayPinkGrapefruitSlice` · `IGP_FruitTrayStrawberry` · `IGP_FruitTrayStrawberryHalf` · `IGP_FruitTrayCucumberSlice` · `IGP_FruitTrayGrapefruitPeel` · `IGP_FruitTrayLemonPeel` · `IGP_FruitTrayLimePeel` · `IGP_FruitTrayOlive` · `IGP_FruitTrayOrangePeel` · `IGP_FruitTraySoftServe` · `IGP_FruitTrayVanillaIceCream`

単体で置いたトレーは空です。作成ツールでトレーに並べる果物の初期個数は10個で、1〜200個の範囲で選べます。最初から果物を並べておくには **[Irise > ワールド配置 > 果物のバット](editor.md#placement)** で果物の種類・個数・大きさ・並べ方を選び、**バットを作って配置**を押します。並べ方は果物の山、リング、らせんなどから選べます。

[ワールドでの操作](howtoplay.md#fruit)

### 果物とミント { #garnishes }

**Garnish/**　`IGP_Cherry` · `IGP_LemonHalfSlice` · `IGP_LemonSlice` · `IGP_LimeHalfSlice` · `IGP_LimeSlice` · `IGP_MintSprig` · `IGP_OrangeHalfSlice` · `IGP_OrangeSlice` · `IGP_PineappleSlice` · `IGP_PinkGrapefruitHalfSlice` · `IGP_PinkGrapefruitSlice` · `IGP_Strawberry` · `IGP_StrawberryHalf` · `IGP_CucumberSlice` · `IGP_GrapefruitPeel` · `IGP_LemonPeel` · `IGP_LimePeel` · `IGP_OrangePeel` · `IGP_Olive`

Slice は輪切り、HalfSlice は半月形、StrawberryHalf は半分のいちご、Peel は果皮です。CucumberSlice はきゅうりの輪切り、Olive はピックに刺したオリーブです。食べた素材は標準で5秒後に元の位置に戻ります。

**標準サイズの素材をペストルでつぶしたときに加わる液量**

| 素材 | 形と果汁・ミント液の量 |
|---|---|
| レモン・ライム | 輪切り20 mL、半月切り10 mL |
| オレンジ | 輪切り60 mL、半月切り30 mL |
| ピンクグレープフルーツ | 輪切り40 mL、半月切り20 mL |
| いちご | 丸ごと15 mL、半分8 mL |
| チェリー、パイナップル、ミント | チェリー10 mL、パイナップル15 mL、ミント5 mL |

配置ツールで素材のサイズを変えると、体積に合わせて得られる量も変わります。

[ワールドでの操作](howtoplay.md#fruit)

### ソフトクリームとアイス { #ice-cream }

**Garnish/**　`IGP_SoftServe` · `IGP_VanillaIceCream`

ソフトクリームとバニラアイスは手に取れる食用の飾りです。グラスに載せると液面に浮き、皿にも飾れます。

[ワールドでの操作](howtoplay.md#fruit)

### フルーツ盛り合わせの皿 { #fruit-plate }

**Garnish/FruitPlates/**　`IGP_FruitPlate` · `IGP_FruitPlateDish`

`IGP_FruitPlate` は、いちご・オレンジ・パイナップルを盛った深皿の見本です。`IGP_FruitPlateDish` は何も盛っていない皿です。盛り合わせは **[Irise > 器と小物 > フルーツ盛り合わせの皿](editor.md#vessels)** で作れます。

### 飾りの表示モデル { #fruit-models }

**_Parts/Garnish/**　`IGP_Cherry_Visual` · `IGP_LemonHalfSlice_Visual` · `IGP_LemonSlice_Visual` · `IGP_MintSprig_Visual` · `IGP_OrangeHalfSlice_Visual` · `IGP_OrangeSlice_Visual` · `IGP_PineappleSlice_Visual` · `IGP_PinkGrapefruitHalfSlice_Visual` · `IGP_PinkGrapefruitSlice_Visual` · `IGP_SoftServe_Visual` · `IGP_StrawberryHalf_Visual` · `IGP_Strawberry_Visual` · `IGP_VanillaIceCream_Visual`

名前の末尾が **_Visual** のファイルは、形と色だけを表示する部品です。手に取る、食べる、グラスに取り付ける動作を使う場合は、同じ素材名で **_Visual** の付かないプレハブを配置します。

## 調製・仕上げの道具

### ジガー { #jigger }

**CocktailTools/**　`IGP_Jigger30_60` · `IGP_Jigger30_45`

上下が独立した計量カップです。標準の Jigger30_60 は30 mL側と60 mL側、Jigger30_45 は30 mL側と45 mL側を備えます。内側の目盛りは、30 mL側が10・20 mL、45 mL側が15・30 mL、60 mL側が15・30・45 mLです。

[ワールドでの操作](howtoplay.md#measure)

### 計量カップ { #measuring-cup }

**CocktailTools/**　`IGP_MeasuringCup`

50・100・150・200 mL の数字を付けた目盛りがあるカップです。レシピ本の「材料を呼ぶ」でも呼び出されます。

[ワールドでの操作](howtoplay.md#measure)

### 2ピースシェーカー { #shaker }

**CocktailTools/**　`IGP_Shaker`

本体と小さいふたを対にしたプレハブです。

[ワールドでの操作](howtoplay.md#mix)

### 2ピースの本体とふた { #shaker-parts }

**CocktailTools/**　`IGP_ShakerTin` · `IGP_ShakerLid`

ShakerTin は容量728 mLの本体、ShakerLid は容量424 mLの小さい器です。両方とも初期状態は空で、開いた器として液を受けられます。本体とふたを接合して振る動作を使う標準配置には、部品の組み合わせが設定された **[CocktailTools/IGP_Shaker](#shaker)** を選びます。

[ワールドでの操作](howtoplay.md#mix)

### 3ピースシェーカー { #cobbler }

**CocktailTools/**　`IGP_ShakerCobbler`

本体、穴あきのストレーナー、キャップの組です。初めは組み上がっており、飲み物は容量500 mLの本体に入ります。

[ワールドでの操作](howtoplay.md#mix)

### 3ピースの本体 { #cobbler-body }

**_Parts/ShakerCobbler/**　`IGP_Body`

容量500 mL、初期状態は空の本体です。組としてのふたの接合・ストレーナー越しの注ぎ・密閉中のシェイクは、3部品とその接合が設定された **ShakerCobbler** で使えます。

[ワールドでの操作](howtoplay.md#mix)

### バースプーン { #spoon }

**CocktailTools/**　`IGP_BarSpoon`

液に入れてグラスの内壁に沿って回すと、層が混ざります。液面をすくって味見もでき、味見では器の液量は減りません。

[ワールドでの操作](howtoplay.md#taste)

### スプーンとお玉 { #scoops }

**CocktailTools/**　`IGP_Teaspoon` · `IGP_DessertSpoon` · `IGP_Ladle` · `IGP_SlottedLadle`

| 道具 | 一度にすくえる液体・粉 |
| --- | --- |
| ティースプーン | 5 mL |
| デザートスプーン | 10 mL |
| お玉 | 90 mL |
| 穴あきお玉 | すくわない（氷や果物だけが残る） |

液体や粉と一緒に、氷や果物もすくえます。すくった物は、そのまま口へ運ぶか、傾けて別の器に移せます。

[ワールドでの操作](howtoplay.md#pour)

### ミニ泡立て器 { #whisk }

**CocktailTools/**　`IGP_MiniWhisk`

器の中の果物をつぶし、そのまま飲み物と混ぜて泡立てられます。牛乳の入った飲み物は、泡が多く立ちます。

[ワールドでの操作](howtoplay.md#mix)

### カクテルストレーナー { #strainer }

**CocktailTools/**　`IGP_CocktailStrainer`

**注ぐ側**のシェーカーやグラスの口に穴あき板を掛けてから傾けます。液は通り、氷や果物は注ぐ側に残ります。果肉を含む液はこされ、果肉に由来する粘りも減ります。

穴あき板は受ける側のグラスにも載せられます。

[ワールドでの操作](howtoplay.md#strain)

### 茶こし { #sieve }

**CocktailTools/**　`IGP_TeaStrainer`

**受ける側**のグラスの開口部に網を載せるか、その少し上に持って注ぎます。果肉の入った果汁が網を通ると、受けた液の果肉とそれに由来するとろみが減ります。茶こしを注ぐ側の口に載せても濾せます。

[ワールドでの操作](howtoplay.md#strain)

### ペストル { #pestle }

**CocktailTools/**　`IGP_CocktailPestle`

先に、開いた器の中に適した果物やミントを入れます。ペストルの平らな先端で器の底や内壁に押し付けると、押された素材が果汁またはミント液に変わり、器に加わります。

[ワールドでの操作](howtoplay.md#fruit)

### ピンセット { #tweezers }

**CocktailTools/**　`IGP_CocktailTweezers` · `IGP_Chopsticks` · `IGP_DessertFork`

手の代わりに先端で果物やミントをつかみ、飾りの向きと位置を決められます。箸の `IGP_Chopsticks` とデザートフォークの `IGP_DessertFork` も、ピンセットと同じように使えます。

[ワールドでの操作](howtoplay.md#fruit)

### ストロー { #straws }

`CocktailTools/IGP_Straw` · `CocktailTools/Straws/IGP_StrawCharcoal` · `CocktailTools/Straws/IGP_StrawCoralSpiral` · `CocktailTools/Straws/IGP_StrawGrapeSpiral` · `CocktailTools/Straws/IGP_StrawIvory` · `CocktailTools/Straws/IGP_StrawJade` · `CocktailTools/Straws/IGP_StrawLightBlue` · `CocktailTools/Straws/IGP_StrawMintPinstripe` · `CocktailTools/Straws/IGP_StrawPink` · `CocktailTools/Straws/IGP_StrawRaspberrySpiral` · `CocktailTools/Straws/IGP_StrawSodaSpiral` · `CocktailTools/Straws/IGP_StrawWhite` · `CocktailTools/Straws/IGP_StrawYellow` · `CocktailTools/Straws/IGP_CoupleStraw`

どのストローでも飲んだり混ぜたりできます。`IGP_CoupleStraw` はハート形の2人用ストローで、2人同時にも飲めます。

[ワールドでの操作](howtoplay.md#pour)

### バーナー { #burner }

**CocktailTools/**　`IGP_FireBurner`

手に持って Use を押している間だけ先端に炎が出ます。開いた器の表面に近づけると、上層のアルコール度数が20%以上の飲み物に着火できます。炎を容器の側面や閉じた缶に当てると、中身を温められます。

[ワールドでの操作](howtoplay.md#temp)

### 冷却エリアと加熱エリア { #plates }

**Extras/TemperaturePlate/**　`IGP_PlateHeat` · `IGP_PlateCool`

PlateHeat は60 °C、PlateCool は4 °Cに向けて、中に置いた器の飲み物の温度を徐々に変えます。形はなく、熱と冷気の演出だけが見えます。棚やコンロの置く面に合わせて重ねてください。範囲は 24 × 24 cm、高さ 15 cm で、拡大縮小すると演出も一緒に変わります。

演出を隠すときは、DrinkControllersStayEvent の **Effect Mode** を変えます（0 いつも出す、1 器がある間だけ、2 出さない）。

[ワールドでの操作](howtoplay.md#temp)

### 粉の振り出し容器 { #powders }

**CocktailTools/PowderShakers/**　`IGP_PowderShakerCinnamon` · `IGP_PowderShakerCocoa` · `IGP_PowderShakerNutmeg` · `IGP_PowderShakerSalt` · `IGP_PowderShakerSugar` · `IGP_PowderShakerMatcha`

穴から塩・砂糖・ココア・シナモン・ナツメグ・抹茶を少しずつ振り出す道具です。飲み物へ加えると中身の味・風味が変わります。塩や砂糖でグラスの縁を飾るときは、粉の入った皿を使います。粉皿の中身が減ったときは、振り出し容器から補充できます。

[ワールドでの操作](howtoplay.md#powder)

### 粉を入れたシャーレ { #dishes }

**CocktailTools/**　`IGP_DishSalt`

シャーレには最初に約14.7 mLの塩が入っています。砂糖を使うときは皿を空にし、砂糖の振り出し容器（[IGP_PowderShakerSugar](#powders)）から補充します。机に水平に置き、上を空けます。

![空のグラスを逆さにして片側の縁を塩に当てます。](photos/rim-contact.webp)

![グラスを起こすと、粉に触れた縁に白い粒が残ります。](photos/rim-result.webp)

[ワールドでの操作](howtoplay.md#powder)

## 提供・記録・計測

### カクテルの名前札 { #nameplate }

**Extras/**　`IGP_CocktailNamePlate`

対応するグラスには名前札が組み込まれています。飲み物を入れ、グラスを立てて手放すと、材料の比率や飾りに合うカクテル名と星が底の周囲に現れます。標準ではグラスから4 m以内で読めます。

別の器に組み込むときは、中身と液量が変わる対応グラスの子に名前札を置きます。単体で机に並べても、隣のグラスは判定の対象になりません。

[ワールドでの操作](howtoplay.md#cards)

### ドリンクカード { #card }

**Extras/DrinkCard/**　`IGP_DrinkCard`

白紙のカードを飲み物の入ったグラスに使うと、その飲み物の層や飾りを記録できます。レシピ本に使うと、表示中のレシピを写せます。記録済みカードは上書きされません。ただし、レシピ本が呼んだカードは、触らずに置いてあれば、押し直したときに表示中のレシピへ書き直されます。

**作成**では、液や縁の粉が残っていない、口の開いたグラスにカードを使います。**再現**ではカードを器に使って開始し、自分で材料を加えると、ヒントの下に完成までの割合や不足する風味が表示されます。「作成」では、器の中にない氷や果物をワールド内の在庫から補います。

カードの背面から「ドリンクのパスワード」を開くと、記録した飲み物を文字列としてコピーできます。文字列をメモなどに残しておけば、別の日に白紙カードへ貼り付けて読み込めます。対応する送信機能を組み込んだ自分のアバターからは、手に持った白紙カードへ飲み物を受け取れます。

四角いカードは「作成」用です。色帯が液の層を、mL表示が総液量を表します。◇は氷、●は果物などの個数、◎は縁の粉、✿は模様、≋は泡です。「再現」に切り替えると丸くなり、色帯の代わりに材料と分量の目安が出ます。

![白紙のカードと、飲み物の名前や層が表示されたカード。](photos/cards.webp)

[ワールドでの操作](howtoplay.md#cards)

### 記入済みカード { #author-cards }

`Extras/DrinkCard/IGP_DrinkCardAuthor` · `Extras/DrinkCard/Authored/IGP_DrinkCardMojito` · `Extras/DrinkCard/Authored/IGP_DrinkCardShandy` · `Extras/DrinkCard/Authored/IGP_DrinkCardVodkaCollins`

DrinkCardAuthor はワールド作者が内容を設定する読取専用カードの元です。Authored のモヒート、シャンディ、ウォッカコリンズには飲み物があらかじめ記録されています。口の開いた空のグラスと一緒に置くと、すぐに作成または再現できます。

自作の飲み物を記入済みカードとして配布するには、Unity の **[Irise > 器と小物 > 作者のドリンクカード](editor.md#vessels)** を開きます。ドリンクのパスワードを貼り付けるか、中身のあるグラスを Hierarchy で選んで「グラスから読み込む」を押します。日本語名または英語名を入力し、「カードを作成」から「シーンに置く」を選びます。同じ名前のカードを選んだ場合は「カードを上書き…」で内容を確認してから置き換えます。

[ワールドでの操作](howtoplay.md#cards)

### 配膳トレー { #serving-tray }

**Extras/**　`IGP_StabilizedTray` · `IGP_StabilizedTrayWood`

器や飾りを載せて運ぶ丸いお盆です。金属と木の 2 種類があります。面の上で放した器は面に立って留まり、運んでも中身はこぼれません。

### 味センサー { #sensor }

**Extras/TasteSensor/**　`IGP_TasteSensor`

持ったセンサーの上端を、測りたい**液の層・グラスの縁・自分の口元**へ近づけます。液では先端位置の味や風味のほか、器内の量、温度、粘度などを表示します。縁ではその位置に付いた粉、口元では直前に飲食して口に残った味・風味を読めます。デスクトップでは画面のまん中の物を測り、自分の口元は測れません。

[ワールドでの操作](howtoplay.md#taste)

## 全部入りとセット { #allinone }

`IGP_ALLInOne`

IGP_ALLInOne は製品の見本を広い場所に並べた配置です。机の高さに底を合わせて置きます。

**Assets/IriseGourmetPrefabs/**　[`IGP_SetBar`](sets.md#set-bar) · [`IGP_SetCafe`](sets.md#set-cafe) · [`IGP_SetGathering`](sets.md#set-gathering) · [`IGP_SetHome`](sets.md#set-home) · [`IGP_SetIzakaya`](sets.md#set-izakaya) · [`IGP_SetParty`](sets.md#set-party)

用途別に器や材料を並べたセットです。内容、回収時間、本・マット・箱の有無は[セット別の一覧](sets.md)で確認できます。

`IGP_ALLInOne` にはシャンパンタワーの対応品をまとめて戻す `RespawnButtonTower` と、見本全体の対応品を戻す `RespawnButtonAll` が入っています。

## 組み込み部品と制作見本 { #components }

### 飲み物の量・温度・風味の初期設定 { #liquid-presets }

**_Parts/Property/**

器・瓶・ディスペンサーに使う飲み物の設定です。下表は中身のプレハブ自体の初期値です。ワールドにそのまま置く瓶・缶・ピッチャーの設定は、各完成品の表にまとめています。

| 中身のプレハブ | 初期温度・液量 | 風味・成分 |
|---|---|---|
| アブサン<br>`IGP_PropertyAbsinthe` | 20 °C・320 mL | ニガヨモギ、スパイス（アルコール65%） |
| シードル<br>`IGP_PropertyAppleCider` | 20 °C・320 mL | りんご、炭酸（アルコール5.5%） |
| りんごジュース<br>`IGP_PropertyAppleJuice` | 20 °C・320 mL | りんご |
| アロマチックビターズ<br>`IGP_PropertyAromaticBitters` | 20 °C・200 mL | スパイス（アルコール45%） |
| ドライビール<br>`IGP_PropertyBeerDry` | 0 °C・320 mL | 炭酸、ホップ、麦芽（アルコール5.5%） |
| IPA<br>`IGP_PropertyBeerIPA` | 0 °C・320 mL | 炭酸、ホップ、麦芽（アルコール6.5%） |
| 黒ビール<br>`IGP_PropertyBeerKuro` | 0 °C・320 mL | 炭酸、ホップ、麦芽（アルコール8%） |
| 生ビール<br>`IGP_PropertyBeerNama` | 0 °C・320 mL | 炭酸、ホップ、麦芽（アルコール5%） |
| ベリーリキュール<br>`IGP_PropertyBerryLiqueur` | 20 °C・320 mL | ミックスベリー（アルコール17%） |
| ビターアペリティフ<br>`IGP_PropertyBitterAperitif` | 20 °C・200 mL | オレンジ（アルコール25%） |
| 紅茶<br>`IGP_PropertyBlackTea` | 60 °C・320 mL | 紅茶、カフェイン |
| ブルーキュラソー<br>`IGP_PropertyBlueCuracao` | 0 °C・320 mL | オレンジ（アルコール21%） |
| ブランデー<br>`IGP_PropertyBrandy` | 20 °C・200 mL | ブドウ（アルコール40%） |
| チェリー果汁<br>`IGP_PropertyCherryJuice` | 20 °C・200 mL | さくらんぼ、果肉 |
| ココナッツミルク<br>`IGP_PropertyCoconutMilk` | 8 °C・320 mL | ココナッツ |
| コーヒー<br>`IGP_PropertyCoffee` | 20 °C・200 mL | コーヒー、カフェイン |
| コーヒーリキュール<br>`IGP_PropertyCoffeeLiqueur` | 20 °C・200 mL | コーヒー、カフェイン（アルコール20%） |
| コーラ<br>`IGP_PropertyCola` | 8 °C・320 mL | スパイス、カフェイン、炭酸 |
| クランベリージュース<br>`IGP_PropertyCranberryJuice` | 20 °C・320 mL | クランベリー |
| クリーム<br>`IGP_PropertyCream` | 8 °C・320 mL | ミルク |
| クリームリキュール<br>`IGP_PropertyCreamLiqueur` | 8 °C・320 mL | ミルク、ココア（アルコール17%） |
| ドライベルモット<br>`IGP_PropertyDryVermouth` | 5 °C・200 mL | ニガヨモギ（アルコール18%） |
| 卵白<br>`IGP_PropertyEggWhite` | 8 °C・320 mL | 卵 |
| 卵黄<br>`IGP_PropertyEggYolk` | 8 °C・320 mL | 卵 |
| エナジードリンク<br>`IGP_PropertyEnergyDrink` | 8 °C・320 mL | パイナップル、さくらんぼ、カフェイン、炭酸 |
| ファレルナム<br>`IGP_PropertyFalernum` | 20 °C・320 mL | ライムピール、アーモンド、しょうが、スパイス（アルコール11%） |
| ジン<br>`IGP_PropertyGin` | 20 °C・200 mL | ジュニパー（アルコール40%） |
| ジンジャーエール<br>`IGP_PropertyGingerAle` | 8 °C・160 mL | しょうが、炭酸 |
| しょうが汁<br>`IGP_PropertyGingerJuice` | 20 °C・320 mL | しょうが |
| シトラスピールエッセンス<br>`IGP_PropertyCitrusPeelEssence` | 20 °C・320 mL | シトラスピール |
| 緑茶<br>`IGP_PropertyGreenTea` | 60 °C・320 mL | 緑茶、カフェイン |
| グレナデンシロップ<br>`IGP_PropertyGrenadine` | 20 °C・200 mL | ザクロ |
| ハーブリキュール<br>`IGP_PropertyHerbalLiqueur` | 20 °C・200 mL | ハーブ（アルコール40%） |
| はちみつシロップ<br>`IGP_PropertyHoneySyrup` | 20 °C・200 mL | はちみつ |
| レモン果汁<br>`IGP_PropertyLemon` | 25 °C・200 mL | レモン |
| 果肉入りレモン果汁<br>`IGP_PropertyLemonPulpJuice` | 20 °C・200 mL | レモン、果肉 |
| ライム果汁<br>`IGP_PropertyLimeJuice` | 5 °C・200 mL | ライム |
| ラブポーション<br>`IGP_PropertyLovePotion` | 20 °C・320 mL | ラブ |
| ライチリキュール<br>`IGP_PropertyLycheeLiqueur` | 20 °C・320 mL | ライチ（アルコール18%） |
| マラスキーノリキュール<br>`IGP_PropertyMaraschinoLiqueur` | 20 °C・320 mL | さくらんぼ、アーモンド（アルコール30%） |
| メロンリキュール<br>`IGP_PropertyMelonLiqueur` | 0 °C・320 mL | メロン（アルコール25%） |
| 牛乳<br>`IGP_PropertyMilk` | 10 °C・170 mL | ミルク |
| ミント液<br>`IGP_PropertyMintJuice` | 20 °C・200 mL | ミント |
| オレンジビターズ<br>`IGP_PropertyOrangeBitters` | 20 °C・200 mL | オレンジピール（アルコール45%） |
| フラワーエッセンス<br>`IGP_PropertyFlowerEssence` | 20 °C・320 mL | 花 |
| オレンジジュース<br>`IGP_PropertyOrangeJuice` | 10 °C・160 mL | オレンジ |
| オレンジリキュール<br>`IGP_PropertyOrangeLiqueur` | 20 °C・200 mL | オレンジ（アルコール40%） |
| 果肉入りオレンジ果汁<br>`IGP_PropertyOrangePulpJuice` | 20 °C・200 mL | オレンジ、果肉 |
| オルジャーシロップ<br>`IGP_PropertyOrgeat` | 20 °C・320 mL | アーモンド |
| パッションフルーツシロップ<br>`IGP_PropertyPassionFruitSyrup` | 20 °C・320 mL | パッションフルーツ |
| ピーチリキュール<br>`IGP_PropertyPeachLiqueur` | 20 °C・320 mL | 桃（アルコール18%） |
| パイナップルジュース<br>`IGP_PropertyPineappleJuice` | 5 °C・200 mL | パイナップル |
| ピンクグレープフルーツ果汁<br>`IGP_PropertyPinkGrapefruitJuice` | 20 °C・200 mL | グレープフルーツ、果肉 |
| ラズベリーシロップ<br>`IGP_PropertyRaspberrySyrup` | 20 °C・320 mL | ミックスベリー |
| 赤いビターリキュール<br>`IGP_PropertyRedBitterLiqueur` | 0 °C・320 mL | コリアンダー、キャラウェイシード（アルコール20%） |
| 赤ワイン<br>`IGP_PropertyRedWine` | 17 °C・320 mL | ブドウ、ミックスベリー、樽（アルコール12.5%） |
| バラのエッセンス<br>`IGP_PropertyRoseEssence` | 20 °C・320 mL | バラ |
| シュガーシロップ<br>`IGP_PropertySimpleSyrup` | 20 °C・200 mL | 砂糖の甘味 |
| 炭酸水<br>`IGP_PropertySparklingWater` | 10 °C・160 mL | 炭酸 |
| スパークリングワイン<br>`IGP_PropertySparklingWine` | 5 °C・200 mL | ブドウ、炭酸（アルコール12%） |
| スパイスのエッセンス<br>`IGP_PropertySpiceEssence` | 20 °C・320 mL | スパイス |
| いちご果汁<br>`IGP_PropertyStrawberryJuice` | 20 °C・200 mL | いちご、果肉 |
| スイートベルモット<br>`IGP_PropertySweetVermouth` | 5 °C・200 mL | ニガヨモギ（アルコール16%） |
| テキーラ<br>`IGP_PropertyTequila` | 20 °C・200 mL | アガベ（アルコール40%） |
| ウォッカ<br>`IGP_PropertyVodka` | 20 °C・200 mL | アルコール（アルコール40%） |
| 水<br>`IGP_PropertyWater` | 0 °C・1000 mL | 味や風味を加えずに冷やし、薄める |
| ウイスキー<br>`IGP_PropertyWhiskey` | 20 °C・200 mL | 樽（アルコール40%） |
| ホワイトラム<br>`IGP_PropertyWhiteRum` | 20 °C・200 mL | サトウキビ（アルコール40%） |
| 白ワイン<br>`IGP_PropertyWhiteWine` | 10 °C・320 mL | ブドウ、りんご（アルコール12.5%） |
| 全卵<br>`IGP_PropertyWholeEgg` | 8 °C・320 mL | 卵 |

**液量と注ぎ足し**　ビール用の中身4種は使った分だけ液量が減り、ほかの飲み物を受けて味が変わります。コーラ・エナジードリンクの中身は液量が減り、味は固定です。チェリー・ピンクグレープフルーツ・いちご・果肉入りレモン・果肉入りオレンジ・ミントは、ペストルで素材をつぶしたときに移す液の設定です。移る量は素材ごとに決まり、表の初期量とは別です。

### 風味成分とプレハブ名の対応 { #flavour-components }

**_Parts/Flavor/**

| 分類 | プレハブと、配布時に設定されている成分 |
|---|---|
| 口当たり・演出 | `IGP_DrinkFlavorAlcohol`（アルコール）<br>`IGP_DrinkFlavorCaffeine`（カフェイン）<br>`IGP_DrinkFlavorSparkling`（炭酸）<br>`IGP_DrinkFlavorPulp`（果肉）<br>`IGP_DrinkFlavorMellow`（まろやかさ） |
| 柑橘 | `IGP_DrinkFlavorLemon`（レモン）<br>`IGP_DrinkFlavorLime`（ライム）<br>`IGP_DrinkFlavorOrange`（オレンジ）<br>`IGP_DrinkFlavorGrapefruit`（グレープフルーツ）<br>`IGP_DrinkFlavorBitterOrange`（ビターオレンジ） |
| 皮・花 | `IGP_DrinkFlavorCitrusPeel`（シトラスピール）<br>`IGP_DrinkFlavorLemonPeel`（レモンピール）<br>`IGP_DrinkFlavorLimePeel`（ライムピール）<br>`IGP_DrinkFlavorOrangePeel`（オレンジピール）<br>`IGP_DrinkFlavorGrapefruitPeel`（グレープフルーツ皮）<br>`IGP_DrinkFlavorOrangeBlossom`（オレンジピール）<br>`IGP_DrinkFlavorSakura`（桜）<br>`IGP_DrinkFlavorRose`（バラ） |
| 果物 | `IGP_DrinkFlavorApple`（りんご）<br>`IGP_DrinkFlavorCider`（りんご）<br>`IGP_DrinkFlavorGrape`（ブドウ）<br>`IGP_DrinkFlavorWine`（ワイン）<br>`IGP_DrinkFlavorPeach`（桃）<br>`IGP_DrinkFlavorCherry`（さくらんぼ）<br>`IGP_DrinkFlavorMelon`（メロン） |
| ベリー類 | `IGP_DrinkFlavorBerry`（ミックスベリー）<br>`IGP_DrinkFlavorCranberry`（クランベリー）<br>`IGP_DrinkFlavorRaspberry`（ミックスベリー）<br>`IGP_DrinkFlavorStrawberry`（いちご） |
| 熱帯果実など | `IGP_DrinkFlavorLychee`（ライチ）<br>`IGP_DrinkFlavorPassionFruit`（パッションフルーツ）<br>`IGP_DrinkFlavorPineapple`（パイナップル）<br>`IGP_DrinkFlavorPomegranate`（ザクロ）<br>`IGP_DrinkFlavorCoconut`（ココナッツ） |
| 茶・乳製品など | `IGP_DrinkFlavorBlackTea`（紅茶）<br>`IGP_DrinkFlavorGreenTea`（緑茶）<br>`IGP_DrinkFlavorCoffee`（コーヒー）<br>`IGP_DrinkFlavorCocoa`（ココア）<br>`IGP_DrinkFlavorMilk`（ミルク）<br>`IGP_DrinkFlavorCream`（ミルク）<br>`IGP_DrinkFlavorEgg`（卵） |
| 香草・スパイス | `IGP_DrinkFlavorHerb`（ハーブ）<br>`IGP_DrinkFlavorMint`（ミント）<br>`IGP_DrinkFlavorJuniper`（ジュニパー）<br>`IGP_DrinkFlavorWormwood`（ニガヨモギ）<br>`IGP_DrinkFlavorGinger`（しょうが）<br>`IGP_DrinkFlavorCinnamon`（シナモン）<br>`IGP_DrinkFlavorSpice`（スパイス）<br>`IGP_DrinkFlavorNutmeg`（ナツメグ）<br>`IGP_DrinkFlavorCoriander`（コリアンダー）<br>`IGP_DrinkFlavorCarawaySeed`（キャラウェイシード） |
| 酒の原料・樽など | `IGP_DrinkFlavorMalt`（麦芽）<br>`IGP_DrinkFlavorHop`（ホップ）<br>`IGP_DrinkFlavorAgave`（アガベ）<br>`IGP_DrinkFlavorSugarcane`（サトウキビ）<br>`IGP_DrinkFlavorOak`（樽） |
| その他の風味 | `IGP_DrinkFlavorAlmond`（アーモンド）<br>`IGP_DrinkFlavorHoney`（はちみつ）<br>`IGP_DrinkFlavorRoasted`（香ばしさ）<br>`IGP_DrinkFlavorLove`（ラブ） |

中身に組み込む風味成分です。果実や香草の成分は風味を表し、甘味・酸味・苦味などは中身側の値で調整します。ひとつの液の層には通常の風味を5種類まで保持できます。

| 成分 | 味・見た目への影響と設定方法 |
|---|---|
| 柑橘の皮 | 飲み物の作成ツールはレモン・ライム・オレンジ・グレープフルーツの各ピールを、シトラスピールとその果実の風味の組み合わせで登録します。 |
| 以前の素材名からの読み替え | 作成ツールでビターオレンジはシトラスピールとオレンジを組み合わせ、苦味を別に設定します。ワインの風味をブドウ、ラズベリーをベリー、オレンジの花をオレンジピール、クリームを牛乳、サイダーをりんごの風味に読み替えます。飲み物の甘味・酸味・苦味・度数はそれぞれの中身で決まります。 |

### 模様を付けるグラス・クリーム・スプレー { #surface-patterns }

**_Parts/SurfacePatterns/**

液体や器の表面に表示する模様のプリセットです。模様スプレーを対応する器へ向けて使うと模様が付きます。固定ボタンに割り当てた場合はボタンで付けられます。器は模様を最大4個まで保持します。

`IGP_PatternGlass` は模様の見本用のグラスで、容量200 mL、最初からコーヒー色の液が140 mL入っています。`IGP_PatternCream` は手に取ってグラスに浮かべるクリームです。

| プレハブ | 噴き付ける模様 | 模様が加える味 |
|---|---|---|
| `IGP_PatternSpray0` | ラテアートのハート | 甘味 |
| `IGP_PatternSpray1` | フルーツソース | 甘味・酸味 |
| `IGP_PatternSpray2` | チョコソース | 甘味・苦味 |
| `IGP_PatternSpray3` | ビターズの星 | 苦味・甘味 |
| `IGP_PatternSpray4` | コーヒーの三日月 | 苦味 |
| `IGP_PatternSpray5` | バタフライピーの雪の結晶 | 追加の味なし |
| `IGP_PatternSpray6` | ビターズのコウモリ | 苦味・甘味 |
| `IGP_PatternSpray7` | ビターズの Cheers | 苦味・甘味 |
| `IGP_PatternSpray8` | コーヒーの音符 | 苦味 |
| `IGP_PatternSpray9` | カラーチョコスプレー | 甘味 |
| `IGP_PatternSpray10` | 食用ラメ | 追加の味なし |

器がリスポーンすると、模様はワールド作者が器に設定した初期状態に戻ります。

Unity の **[Irise > 器と小物 > 模様のスプレー](editor.md#vessels)** で柄を選び、**シーンに置く** を押すと、その柄のスプレーを追加できます。

### 粉を付けられるグラスのモデル { #coating-models }

**_Parts/PowderSystem/GeneratedGlasses/**

飲み口の形に合わせた縁取り用の器です。来場者に提供するときは Glasses 内から使いたい形の完成品を選べます。

下表はこのフォルダーの器の容量です。Glasses フォルダーにある同じ形の完成品とは容量が異なります。

| 縁取り用プレハブ | 形 | 容量 |
|---|---|---:|
| `IGP_PowderCocktailGlass` | カクテルグラス | 157 mL |
| `IGP_PowderCoupeGlass` | クープ | 160 mL |
| `IGP_PowderFluteGlass` | フルート | 208 mL |
| `IGP_PowderRocksGlass` | ロックグラス | 302 mL |
| `IGP_PowderSakeDish` | 平盃 | 64 mL |
| `IGP_PowderTumblerGlass` | タンブラー | 387 mL |
| `IGP_PowderWineGlass` | ワイングラス | 433 mL |

### 器に組み込む演出・操作・返却用の部品 { #prefab-components }

**_Parts/PowderSystem/**　`IGP_PowderEmitEffecter`

振り出し容器から粉が落ちるときに粒を表示する部品です。

**_Parts/**　`IGP_PowderShakerBase`

粉穴の向きと振る動きを判定する共通の容器です。ワールドに塩・砂糖・香辛料を置くときは、[粉の振り出し容器](#powders)の完成品を選びます。

**_Parts/**　`IGP_FloatingIce` · `IGP_FloatingIceCubes` · `IGP_FloatingCrushedIce`

各バケツに入る丸氷・角氷・クラッシュアイスです。

**_Parts/**　`IGP_GlassOnTheRock`

背の低い広口グラスを構成する器部品です。ワールドに飲み物を受ける完成品を置くときは [Glasses/IGP_GlassRocks](#glasses) を使います。

**_Parts/BasicPrefab/**　`IGP_DrinkPickup` · `IGP_DrinkController` · `IGP_DrinkFixing`

DrinkPickup は持つ・使う・放す操作と状態、DrinkController は飲む・注ぐ・混合などの液体処理、DrinkFixing は固定サーバーの時間式・定量式の吐出を担当します。これらは完成品の中に設定されています。

**_Parts/BasicPrefab/**　`IGP_DesktopPourGuide` · `IGP_FloatingItemDesktopGuide`

DesktopPourGuide は注ぐ器の開口部や操作内容を表示します。FloatingItemDesktopGuide は氷や飾りを置ける場所を示します。対象の道具をデスクトップで持つと使用されます。

**_Parts/BasicPrefab/**　`IGP_EmitDirectionPlacer` · `IGP_LiquidVolumePlacer`

EmitDirectionPlacer は Unity の編集時に注ぎ口の位置と向きを合わせます。固定式では噴出の強さと太さも設定できます。LiquidVolumePlacer は旧プレハブとの互換用です。現在の器の寸法はコンテナ作成ツールで指定します。

**_Parts/BasicPrefab/**　`IGP_RespawnButton` · `IGP_RespawnFeature` · `IGP_RespawnIndicator` · `IGP_RespawnTrashBox`

RespawnButton は対象の返却予告の開始、RespawnFeature は返却の待ち時間と初期位置への移動、RespawnIndicator は返却前の予告を受け持ちます。RespawnTrashBox は品が投入口に届いたときの音と回収演出に使われます。これらは缶やゴミ箱などに組み込まれています。

**_Parts/BasicPrefab/**　`IGP_TowerNode`

シャンパンタワーの一つ一つの器です。タワー配置ツールが器を並べて組み合わせます。

**_Parts/BasicPrefab/**　`IGP_GourmetSticker` · `GourmetSticker Mono`

瓶・タップなどに貼る製品ステッカーです。GourmetSticker はカラー、GourmetSticker Mono は単色で表示します。

**Assets/IriseGourmetPrefabs/Model/Ice/**　`IGP_IceTongsTemp`

アイストングの外観を作るモデルです。氷をつかむ判定と操作を備えた完成品は [CocktailTools/Ice/IGP_IceTongs](#tongs) です。

## ファイル名が違う場合

左は配布済みβ1、右は同じアセットの整理後の名前です。使用中の Project にある方を選びます。

名前が同じでフォルダーだけ変わったものは表に載せていません。`Bottles/` は `DrinkSupply/` の下の瓶の形ごとのフォルダー、`Pitchers/` は `DrinkSupply/Pitcher/`、`BarTools/` は `CocktailTools/`、`Ice/` は `CocktailTools/Ice/`、`Fruits/Garnish/` は `Garnish/`、`Fruits/Trays/` は `Garnish/Trays/`、ゴミ箱は `Cans/` です。

| β1 | 整理後 |
| --- | --- |
| `BarTools/Jigger` | [`CocktailTools/IGP_Jigger30_60`](#jigger) |
| `BarTools/PowderShakers/CinnamonDispenser` | [`CocktailTools/PowderShakers/IGP_PowderShakerCinnamon`](#powders) |
| `BarTools/PowderShakers/CocoaDispenser` | [`CocktailTools/PowderShakers/IGP_PowderShakerCocoa`](#powders) |
| `BarTools/PowderShakers/NutmegDispenser` | [`CocktailTools/PowderShakers/IGP_PowderShakerNutmeg`](#powders) |
| `BarTools/PowderShakers/PowderDispenserBase` | `_Parts/IGP_PowderShakerBase` |
| `BarTools/PowderShakers/SaltDispenser` | [`CocktailTools/PowderShakers/IGP_PowderShakerSalt`](#powders) |
| `BarTools/PowderShakers/SugarDispenser` | [`CocktailTools/PowderShakers/IGP_PowderShakerSugar`](#powders) |
| `BarTools/SaltDish` | [`CocktailTools/IGP_DishSalt`](#dishes) |
| `BarTools/SugarDish` | [`CocktailTools/IGP_DishSalt`](#dishes) |
| [`BarTools/ThreePieceShaker/IGP_Body`](#cobbler-body) | [`_Parts/ShakerCobbler/IGP_Body`](#cobbler-body) |
| `BarTools/ThreePieceShaker/ThreePieceShaker` | [`CocktailTools/IGP_ShakerCobbler`](#cobbler) |
| `Extras/DrinkCard/Authored/DrinkCard_Mojito` | [`Extras/DrinkCard/Authored/IGP_DrinkCardMojito`](#author-cards) |
| `Extras/DrinkCard/Authored/DrinkCard_Shandy` | [`Extras/DrinkCard/Authored/IGP_DrinkCardShandy`](#author-cards) |
| `Extras/DrinkCard/Authored/DrinkCard_Vodka_Collins` | [`Extras/DrinkCard/Authored/IGP_DrinkCardVodkaCollins`](#author-cards) |
| `Extras/TemperaturePlate/CoolPlate` | [`Extras/TemperaturePlate/IGP_PlateCool`](#plates) |
| `Extras/TemperaturePlate/HeatPlate` | [`Extras/TemperaturePlate/IGP_PlateHeat`](#plates) |
| [`Fruits/Garnish/IGP_Cherry_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_Cherry_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_LemonHalfSlice_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_LemonHalfSlice_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_LemonSlice_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_LemonSlice_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_MintSprig_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_MintSprig_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_OrangeHalfSlice_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_OrangeHalfSlice_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_OrangeSlice_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_OrangeSlice_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_PineappleSlice_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_PineappleSlice_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_PinkGrapefruitHalfSlice_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_PinkGrapefruitHalfSlice_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_PinkGrapefruitSlice_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_PinkGrapefruitSlice_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_SoftServe_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_SoftServe_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_StrawberryHalf_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_StrawberryHalf_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_Strawberry_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_Strawberry_Visual`](#fruit-models) |
| [`Fruits/Garnish/IGP_VanillaIceCream_Visual`](#fruit-models) | [`_Parts/Garnish/IGP_VanillaIceCream_Visual`](#fruit-models) |
| `Ice/CrushedIceBucket` | [`CocktailTools/Ice/IGP_IceBucketCrushed`](#ice-buckets) |
| `Ice/IceCubeBucket` | [`CocktailTools/Ice/IGP_IceBucketCube`](#ice-buckets) |
