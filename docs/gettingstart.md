# 標準の設置手順

まずグラスを置く机を決め、天板にコライダーを設定します。手放したグラスが天板に立つことを確かめてから、レシピ本で材料を呼び出して片付ける操作と、使った缶をゴミ箱から元の棚に戻す操作を順に試します。

## 準備 { #install }

VRChat Creator Companion（VCC）で Worlds プロジェクトを開きます。新規なら Worlds テンプレートで作成し、VRC Scene Descriptor とスポーン地点があるワールドシーンを開きます。VCC が指定する Unity を使ってください。β1の制作環境は Unity 2022.3.22f1。Worlds SDK に UdonSharp が含まれます。Unity の **Assets > Import Package > Custom Package…** で zip 内の IriseGourmetPrefabs.unitypackage を全項目インポートします。Console に赤いエラーがあれば、最初のエラーを解消してから進みます。[VRChat のワールド作成手順](https://creators.vrchat.com/worlds/creating-your-first-world/)

**β2からの更新** Assets/IriseGourmetPrefabs フォルダーを削除してからβ3を読み込みます。自分で作った物の Assets/IriseGourmetUser は削除しません。削除したプレハブなどは[更新履歴](changelog.md)を確認してください。

**別のフォルダー・別の PC で開くとき** IGP を入れたプロジェクトを別のフォルダーへ写したり別の PC で開いたりすると、初めて開いたときに VRChat SDK がプレハブの参照を 1 つずつつなぎ直すため、長いと数時間かかることがあります。途中で Unity を閉じると最初からやり直しになるので、終わるまでお待ちください。次のバージョンで直す予定です。IGP を入れたり更新したりしたあと、初めてワールドをビルドするときに、プレハブの取り込みが数分かかることがあります。2 回目からは起きません。

**α v1〜v7からの移行** プロジェクトをバックアップし、そのコピーでα v1〜v7のシーン配置と Assets/IriseGourmetPrefabs を取り除いてからβ1を読み込みます。α v1〜v7の Variant はβ1で作り直してください。

## 1　机にグラスを置けるようにする { #table }

グラスや瓶は、Default や Environment のコライダーをすり抜ける設定になっています。机の見た目や既存の当たり判定だけでは支えられないため、天板に専用のコライダーを設定します。

Unity に **Irise** メニューがまだない方は、[初めての導入・α v1〜v7からの移行](#install)でパッケージを読み込んでから机を選んでください。

1. Unity の Play を止め、Prefab モードを閉じます。Hierarchy でシーン上の有効な机本体を選びます。複数のカウンターはまとめて選べます。引き出し式の天板には、天板と一緒に動く子オブジェクトを選んでください。
2. **Irise > ワールド配置 > テーブルコライダー自動設定** を開き、**選択した机を設定（N 台）** を押します。棚板などで高さの候補が複数あるときは、Scene ビューでグラスを置く面を確認し、その面の高さ（ワールド座標、m）と面積（m²）に合う行を選びます。ほかの高さにも物を置く場合は、その面にも同じ設定をします。
3. 「設定済み。既存の面に置けます。」または「不足していた範囲にコライダーを追加しました。」を確認します。追加した場合、机の子に **Table Surface Collider** ができます。シーンを保存します。
4. Project の **Assets/IriseGourmetPrefabs/Prefab/Glasses/IGP_GlassRocks.prefab** を天板に立てます。Play してグラスを拾い、中央、端、天板の継ぎ目で手放します。底が見た目の天板に接し、沈んだり浮いたりしなければ次へ進みます。

![Hierarchy で机を1台選んだ状態。選択数を確認して設定ボタンを押します。](photos/table-tool.webp)

*Hierarchy で机を1台選んだ状態。選択数を確認して設定ボタンを押します。*

![緑線は生成した接地面の外周。机の見える縁と高さを合わせます。](photos/table-surface.webp)

*緑線は生成した接地面の外周。机の見える縁と高さを合わせます。*

**手動で四角い天板を設定する場合**　固定の机の子に Box Collider を付け、Is Trigger をオフにします。Edit Collider で上面と外周を天板に合わせます。製品の接地判定は Default（0）と PickupNoEnvironment（14）の面を見ます。Default は通常のワールドの当たり判定、ツールが生成する14番の面は Pickup 用です。既存の歩行用Colliderは用途に合わせて残せます。VRChat のレイヤーが見つからないときは SDK の Builder でレイヤーと Collision Matrix を設定します。[VRChat のレイヤー](https://creators.vrchat.com/worlds/layers/)

**天板が見つからない場合**　表示中の水平な天板メッシュを選びます。机を固定するか Rigidbody の Is Kinematic を有効にします。親を含めスケールが0の軸を直します。IGP_Table が見つからない場合はパッケージの物理マテリアルを再インポートします。

## 2　レシピ本とバーマットを置く { #recipe-station }

1. Project の **Assets/IriseGourmetPrefabs/Prefab/** を開きます。**Extras/IGP_RecipeBook** はページが見える位置へ、**CocktailTools/IGP_BarMat** は客の手が届く天板に水平に置きます。マットの標準サイズは60 × 30 cm。手前と上を空け、瓶を並べる場所を確保します。セットは **Assets/IriseGourmetPrefabs/** 直下にあります。**IGP_SetBar** を使う場合は本とマットが入っています。**IGP_SetHome** は本入りで、マットを足せます。
2. 作りたいレシピの瓶、ピッチャー、飾り、道具をシーンに置き、空の提供グラスを添えます。設置テストには「スクリュードライバー」を使えます。DrinkSupply/SpiritBottle/IGP_BottleVodka、DrinkSupply/Pitcher/IGP_PitcherOrangeJuice、CocktailTools/IGP_BarSpoon を棚へ、Glasses/IGP_GlassTumbler を作業台へ置きます。配置した位置が返却先です。Play 開始時またはビルド時に、シーンの材料で作れるレシピが本に載ります。飾りは処方に必要な個数を置き、シェイクする処方にはシェーカーも置きます。果物とペストルがあれば、その果汁を使う処方と搾り方も載ります。ブレンダーを使う処方は掲載されません。
3. Play を開始してカウンターの前に立ちます。本の左ページで名前または材料からレシピを選び、右ページで分量と手順を読みます。スクリュードライバーなら、ウォッカ45 mLとオレンジジュース105 mLをステアする処方です。**材料を呼ぶ** を押すと、棚の瓶・ピッチャー・バースプーンがマットに並びます。探している処方が一覧にないときは、材料と飾りの個数、必要な道具を確認してから Play を開始し直します。誰かが使っている品は点線で位置が分かります。
4. 本の **片付ける** を押すと、その本から呼んだ品が棚に戻ります。マットの片付けボタンを押すと、誰が呼んだかにかかわらず、マットに載っている回収対象の品が初期状態に戻ります。シェーカーの中身も元に戻るので、残したい飲み物は先にグラスへ注ぎます。使用中の道具は手放してから試します。標準のマットは固定されています。運べる配膳マットにするには、BarMatGrip の **プレイヤーが移動できる** をオンにして端の取っ手を持ちます。

| 操作環境 | レシピの選択と材料の呼び出し | 本の表示・材料の位置 |
|---|---|---|
| VR | ページ上の項目を選び、「材料を呼ぶ」を押す。 | 選んだ処方で使う実物がマットに並ぶ。 |
| デスクトップ | 本をページが見える向きで右クリックして置き、項目と「材料を呼ぶ」を順に左クリックする。 | 右ページの処方が切り替わり、棚の材料がマットに移る。 |

![マットの平らな面が材料の着地点です。](photos/mat.webp)

*マットの平らな面が材料の着地点です。*

**マットを置かない場合** 最寄りのマットがプレイヤーの身長の0.8倍以内（水平距離）にないと、本は目の前の机（足元より0.2 m以上高い、ほぼ水平な非Trigger面。手順1の面も含みます）を探し、材料をその上に並べます。床には置きません。「近くに置く所がありません」と出たら、マットに近づくか、机の前に立って押し直します。 / Without a mat within reach, the book places the ingredients on the table in front of you (a level, non-trigger surface at least 0.2 m above your feet, including the step 1 surface), never on the floor. If it says there is nowhere to put them, move closer to a mat or stand at a table and press again.

## 3　缶とゴミ箱を置き、戻り先を試す { #cans }

1. **Cans/IGP_CanBeerNama** を未使用の缶が並ぶ場所に立てます。客の手が届く所に **Cans/IGP_TrashBoxPlastic**、**IGP_TrashBoxSteel**、**IGP_TrashBoxWood** のいずれかを置き、投入口の上を空けます。個別の缶とゴミ箱を Inspector で結び付ける作業はありません。
2. 缶を棚から取り、次の表で注ぐ操作と回収を確認します。ここで使う缶は容量350 mL、初期量320 mLです。

| 確認項目 | VRでの操作 | デスクトップでの操作 | 缶とグラスの状態 |
|---|---|---|---|
| 缶を開ける | 缶を持って Use | 左クリックで持ち、ボタンを離して E | タブが開き、回収されるまで開いたままになる。 |
| グラスに注ぐ | 缶の口をグラスの開口部の上で傾ける | グラスの口を狙い、注ぐ表示で Q を長押し | 缶の残量が減り、グラスの液面が上がる。 |
| 飲む | 缶の飲み口を自分の口元に運び、手前に傾ける | 「飲む」の表示で左クリック | 缶の中身を飲み、残量が減る。 |
| 棚に戻す | ゴミ箱の開口部で手放す | 開口部の近くで右クリックして放す | 回収音と演出の後、缶が元の棚に未開封で戻る。 |

![缶を投入口で放し、元の棚に未開封で戻るところまで確認します。](photos/bin.webp)

*缶を投入口で放し、元の棚に未開封で戻るところまで確認します。*

## 4　リスポーン時間を決める { #returns }

**Irise > シーン配置物の管理 > リスポーン設定** を開き、Hierarchy の名前や場所で絞ります。個別の行で **リスポーン**、**持ち主が近い間は延長**、**待ち時間（秒）** を確認します。複数に適用する場合は表示件数を確認してから一括適用し、シーンを保存します。標準の単品缶は60秒。スタッフ用セットは1800秒、セルフサービス用セットは60秒が対象の器に設定されています。

**試し方** 缶を棚から移し、ゴミ箱から離れた机に置いてその場を離れます。自動リスポーンが有効なら、待ち時間の終盤に約12秒の予告が出て返却されます。予告中につかむと中断します。「持ち主が近い間は延長」がオンの場合、持ち主の近くで視線の前にある物は延長されます。ゴミ箱経由を有効にした物は最寄りの箱へ向かい、箱のないワールドでは直接戻ります。逆さでの返却に対応する器は、初期位置から動かし、逆さで手放すと予告が始まります。IGP_ALLInOne の一括返却ボタンは、対象の品の返却予告を開始します。使い続けたい品は予告中につかみます。

ワールドの場外落下は別設定です。VRC Scene Descriptor の **Respawn Height – Y** と **Object Behaviour At Respawn** を確認し、落ちた Pickup を初期位置へ戻したい場合は Respawn を選びます。 [VRC Scene Descriptor](https://creators.vrchat.com/worlds/components/vrc_scenedescriptor/)

## 5　PC と Quest 単体で確認する { #test }

- **Unity**　Play で ClientSim を起動し、設置、ページ選択、注ぐ操作、缶の回収を試します。ClientSim は Unity 内で行う予備確認です。 [ClientSim](https://creators.vrchat.com/worlds/clientsim/)
- **PC**　Windows を選び、VRChat SDK > Show Control Panel > Builder で Build & Test。Clients を2にし、片方で缶を開けて注ぐ・捨てる間、もう片方から位置、液面、戻った缶を確認します。 [Build & Test](https://creators.vrchat.com/worlds/udon/using-build-test/)
- **Quest 単体**　Unity に Android Build Support を入れ、Android 対象にします。開発者モードの Quest を USB 接続し、デバッグを許可します。初回は端末の VRChat を一度起動して終了し、端末をロックせず Builder から Build & Test。両眼で本の文字と液面を読み、取っ手、缶、ゴミ箱を操作します。 [Android Build & Test](https://creators.vrchat.com/platforms/android/build-test-mobile/)
- **両方へ公開**　Windows 向けと Android 向けのワールドを同じ Blueprint ID にビルド・アップロードします。同期するシーン配置を両方で揃えます。 [Cross-platform setup](https://creators.vrchat.com/platforms/android/cross-platform-setup/)
