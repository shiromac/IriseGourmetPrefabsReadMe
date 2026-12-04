# エディタ拡張 (Editor Tools)

Unity のメニューの「Irise」から、ワールド作りを助ける道具を使えます。
見出しは「Irise」の下の段の名前です。たとえばリスポーン設定は「Irise > シーン配置物の管理 > リスポーン設定」にあります。
メニューの言葉は日本語か英語に切り替えられます。

## ワールド配置 (World Placement)

| メニュー (Menu) | できること (What it does) |
| --- | --- |
| プレハブを配置 (Place Prefabs) | プレハブを選んで、シーンに置きます |
| テーブルコライダー自動設定 (Set Up Table Colliders) | カウンターの天板に、物を置くための当たり判定を付けます |
| シャンパンタワー (Champagne Tower) | 段の数を決めて、シャンパンタワーを置きます |
| 果物のバット (Fruit Tray) | 果物の種類、数、盛り方を選んで、果物のバットを作ります |
| ディスペンサー (Dispensers) | シーンの面をドラッグして、ディスペンサーを一列に置きます。中身はどの飲み物にもできます |

## 器と小物 (Vessels and Items)

| メニュー (Menu) | できること (What it does) |
| --- | --- |
| グラスを作る (Create Glass) | 断面の形を描いて、新しいグラスを作ります |
| ボトルモデルを作る (Create Bottle Model) | 新しい瓶の形を作ります |
| 飲み物ラベル (Drink Label) | 瓶や缶のラベルを作ります |
| 模様のスプレー (Pattern Sprays) | スプレーで器に描く模様を作ります |
| 作者のドリンクカード (Author's Drink Card) | あなたが作った飲み物を記録したカードを作ります |
| 氷や果物の大きさ (Ice and Fruit Size) | 氷や果物の大きさを変えます |
| 選んだ果物を飾りにする (Make Selected Fruit a Garnish) | 選んだ果物をグラスに飾れる果物にします |

## 飲み物とカクテル (Drinks and Cocktails)

| メニュー (Menu) | できること (What it does) |
| --- | --- |
| 飲み物を作る (Create Drinks) | 色、味、香り、炭酸、アルコールを決めて、新しい飲み物を作ります |
| 飲み物・フレーバー管理 (Drink and Flavor Library) | 作った飲み物と香りを一覧で管理します |
| カクテルを作る (Create Cocktails) | 材料を決めて、オリジナルのカクテルを登録します |
| カクテル名の優先度 (Cocktail Name Priority) | 似たカクテルがあるときに、どの名前を出すかを決めます |
| JSON からプレハブを作る (Create Prefabs from JSON) | JSON で書いた飲み物から、プレハブを作ります |

### オリジナルのカクテルの名前を出す (Show Your Own Cocktail's Name) { #original-cocktail }

1. 「Irise > 飲み物とカクテル > カクテルを作る」を開きます。
2. カクテルの日本語名を入れ、器と、材料を注ぐ手順を決めます。
3. 「レシピ帳に登録」を押します。

登録したカクテルは、ワールドでカクテルの名前を決めるときの候補に入ります。

## シーン配置物の管理 (Scene Object Management) { #respawn }

| メニュー (Menu) | できること (What it does) |
| --- | --- |
| リスポーン設定 (Respawn Settings) | シーンに置いた物が元の場所に戻るまでの時間(片付けの時間)をまとめて変えます |
| 選択した配置物から古い液体部品を削除 (Remove Legacy Liquid Components from Selection) | 古い液体の部品を取り除きます |

## 物の右クリック (Right-click on an Object)

Hierarchy で物を右クリックすると、「Irise」から次の設定を開けます。

- 飲み物ラベル (Drink Label)
- 氷や果物の大きさ (Ice and Fruit Size)
- 瓶の口 (Bottle Opening): ポアラー、開いた口

## 作った物の置き場所 (Where Your Items Are Saved)

エディタ拡張で作った物は、`Assets/IriseGourmetUser` フォルダに保存されます。
パッケージを更新しても、このフォルダの中の物は消えません。
