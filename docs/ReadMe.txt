Irise Gourmet Prefabs β6

VRChat ワールド用の飲み物とバーの道具

更新は「β4以前からの更新」、英語の導入・更新は「Installation and updates (English)」を目次の後で確認してください。
For installation and safe updates, see section 01 below.

写真付きの説明書は同梱の ReadMe/index.html で開けます。
https://shiromac.github.io/IriseGourmetPrefabsReadMe/

まず机の天板にコライダーを設定し、セットの底を天板に合わせます。配置した位置がそれぞれの品の戻り先です。壁掛けディスペンサーは背面を壁に合わせます。レシピ本、マット、缶、ゴミ箱は単品でも追加できます。 標準の設置手順

目次
章番号を隅付き括弧で囲んで検索すると本文に移動できます。
01　標準の設置手順
02　ワールドでの操作ガイド
03　How to use the drinks and tools (English)
04　プレハブ仕様
05　セットの内訳
06　Unity の設定ツール
07　困ったとき・利用と配布
08　配置数・互換性・用語
09　クレジットと利用条件
10　更新履歴

【01】 標準の設置手順

■ Installation and updates (English)

■ Updating from β4 or earlier

Keep the original project intact. Work in a copy. The product folder can contain your own cards and trays. Deleting it can destroy your work. Importing over it can leave obsolete scripts that prevent compilation.

1. Save your work, switch to an empty scene and close Unity. Duplicate the whole project. Use only the copy from now on. Keep Assets/IriseGourmetUser in place.
2. In the copy, move Assets/IriseGourmetPrefabs and its adjacent IriseGourmetPrefabs.meta together to a safe place outside the project. Check for your own assets and edited settings as listed below.
3. Open the copy. Use Assets > Import Package > Custom Package… to import all items from IriseGourmetPrefabs.unitypackage. Close Unity without opening or saving your world scene.
4. Stop if a file would be overwritten, a .meta file is missing or you edited shared settings. In particular, Editor/IGP_FruitTraySpecs.asset also ships with the package. Keep your original settings, compare the changes and reapply them in the new tool.
5. Copy your custom assets and their matching .meta files back to the same relative paths. Check Prefab/Extras/DrinkCard/Authored for card prefabs and Prefab/Garnish/Trays for each tray prefab and its matching _Mesh.asset. Include your custom dependencies. Do not restore the whole old folder or old scripts.
6. Open the copy. Check the Console, Missing Prefab and Missing Script warnings, recorded card data, tray shapes, fruit and counts. If anything is missing or different, close without saving the scene and return to the original project.

The four citrus peel essences now use Citrus Peel Essence. Use Flower Essence for orange blossom, Hard Cider for apple cider, Berry Liqueur for sloe, Herbal Liqueur plus 1 mL of Citrus Peel Essence for amaro, and red or white wine for the corresponding fortified wine.

■ First installation

1. Open a Worlds project in VRChat Creator Companion (VCC) using the Unity version it recommends. The Worlds SDK includes UdonSharp. Open a scene with a VRC Scene Descriptor and spawn point.
2. Extract the ZIP. Use Assets > Import Package > Custom Package… and import all items in IriseGourmetPrefabs.unitypackage. Resolve the first red Console error before continuing.
3. Choose Irise > Language／言語 > English and wait for recompilation. For α v1–v7 or older β1 projects, keep the original and recreate placements and variants in a fresh project. Do not import over the old version.

■ Check the table

1. Exit Play and Prefab mode. Select the table in the Hierarchy. Open Irise > World Placement > Set Up Table Colliders and click Add collider to selected tabletop. If several surfaces appear, check the height and area in Scene view first. Add collider here applies immediately.
2. Check that the tool added a Table Surface Collider child or reported that the tabletop already supports glasses. Place Assets/IriseGourmetPrefabs/Prefab/Glasses/IGP_GlassRocks.prefab on the table. In Play mode, release the glass at the center, edges and seams. It should rest on the surface.
3. Check your world in the VRChat SDK using Build & Test on Windows and Android for standalone Quest. Confirm the glass, pouring and pick-up interactions on each platform.

まずグラスを置く机を決め、天板にコライダーを設定します。手放したグラスが天板に立つことを確かめてから、レシピ本で材料を呼び出して片付ける操作と、使った缶をゴミ箱から元の棚に戻す操作を順に試します。

■ β4以前からの更新

元のプロジェクトを残し、コピーで作業してください。 自作カードやバットは製品フォルダーの中にもあります。フォルダーを削除すると作品が失われ、上書きすると旧スクリプトが残ってコンパイルに失敗します。

1. 作業を保存して空のシーンに切り替え、Unity を閉じます。プロジェクト全体を複製し、以後はコピーだけを使います。Assets/IriseGourmetUser はそのまま残します。
2. コピーの Assets/IriseGourmetPrefabs と、その隣の IriseGourmetPrefabs.meta を一緒にプロジェクトの外へ退避します。下記の自作ファイルや編集した設定があるか確認します。
3. コピーを開き、Assets > Import Package > Custom Package… で同梱の IriseGourmetPrefabs.unitypackage を全項目読み込みます。元のワールドを開いたり保存したりせず、Unity を閉じます。
4. 同名のファイルがある場合、.meta がない場合、変更した設定がある場合は、上書きせずに止めてください。 特にバットの設定 Editor/IGP_FruitTraySpecs.asset は配布ファイルと同じ場所です。旧版の内容を保管し、変更箇所を照合してから新しいツールで設定を引き継ぎます。
5. 退避したフォルダーから、自作ファイルとそれぞれの .meta を元と同じ相対位置へコピーします。カードは Prefab/Extras/DrinkCard/Authored の .prefab、バットは Prefab/Garnish/Trays の .prefab と対応する _Mesh.asset が一組です。自作の素材や参照先も確認します。旧フォルダー全体や旧スクリプトは戻しません。
6. コピーを開き、Console のエラー、Missing Prefab、Missing Script がないか確認します。カードの記録とバットの形・果物・個数を元の状態と比べます。欠落や違いがあれば、シーンを保存せずに閉じて元のプロジェクトに戻ります。

更新履歴で、変更・統合された瓶も確認してください。

■ 準備

初めて導入する場合は、ZIP を展開して次の手順で読み込みます。

VRChat Creator Companion（VCC）で Worlds プロジェクトを開きます。新規なら Worlds テンプレートで作成し、VRC Scene Descriptor とスポーン地点があるワールドシーンを開きます。VCC が指定する Unity を使ってください。Worlds SDK に UdonSharp が含まれます。Unity の Assets > Import Package > Custom Package… で zip 内の IriseGourmetPrefabs.unitypackage を全項目インポートします。Console に赤いエラーがあれば、最初のエラーを解消してから進みます。VRChat のワールド作成手順（https://creators.vrchat.com/worlds/creating-your-first-world/）

Unity の Irise > Language／言語 で日本語と英語を切り替えられます。

IGP を入れたり更新したりしたあと、初めてワールドをビルドするときに、プレハブの取り込みが数分かかることがあります。2 回目からは起きません。

α v1〜v7・旧β1からの移行　元のプロジェクトを保管し、新しい Worlds プロジェクトで設置と Variant を作り直してください。

■ 1　机にグラスを置けるようにする

Unity に Irise メニューがまだない方は、初めての導入・旧版からの移行でパッケージを読み込んでから机を選んでください。

1. Unity の Play を止め、Prefab モードを閉じます。Hierarchy でシーン上の有効な机本体を選びます。複数のカウンターはまとめて選べます。引き出し式の天板には、天板と一緒に動く子オブジェクトを選んでください。
2. Irise > ワールド配置 > テーブルコライダー自動設定 で 選択した天板にコライダーを設置 を押します。複数台を選ぶと台数が表示されます。候補が複数ある場合は、Scene ビューで天板の高さ（m）と面積（m²）を確認します。目的の行の この面に設置 を押すと、その場で設置されます。
3. 「天板にコライダーを設置しました。」と表示されたら、机の子に Table Surface Collider があることを確認します。「すでにグラスを置ける天板です。追加の必要はありません。」の場合はそのまま進みます。シーンを保存します。
4. Project の Assets/IriseGourmetPrefabs/Prefab/Glasses/IGP_GlassRocks.prefab を天板に立てます。Play してグラスを拾い、中央、端、天板の継ぎ目で手放します。底が見た目の天板に接し、沈んだり浮いたりしなければ次へ進みます。

手動で四角い天板を設定する場合　固定の机の子に Box Collider を付け、Is Trigger をオフにします。Edit Collider で上面と外周を天板に合わせます。製品の接地判定は Default（0）と PickupNoEnvironment（14）の面を見ます。Default は通常のワールドの当たり判定、ツールが生成する14番の面は Pickup 用です。既存の歩行用Colliderは用途に合わせて残せます。VRChat のレイヤーが見つからないときは SDK の Builder でレイヤーと Collision Matrix を設定します。VRChat のレイヤー（https://creators.vrchat.com/worlds/layers/）

天板が見つからない場合　表示中の水平な天板メッシュを選びます。机を固定するか Rigidbody の Is Kinematic を有効にします。親を含めスケールが0の軸を直します。IGP_Table が見つからない場合はパッケージの物理マテリアルを再インポートします。

■ 2　レシピ本とバーマットを置く

1. Project の Assets/IriseGourmetPrefabs/Prefab/ を開きます。Extras/IGP_RecipeBook はページが見える位置へ、CocktailTools/IGP_BarMat は客の手が届く天板に水平に置きます。マットの標準サイズは60 × 30 cm。手前と上を空け、瓶を並べる場所を確保します。セットは Assets/IriseGourmetPrefabs/ 直下にあります。IGP_SetBar を使う場合は本とマットが入っています。IGP_SetHome は本入りで、マットを足せます。
2. 作りたいレシピの瓶、ピッチャー、飾り、道具をシーンに置き、空の提供グラスを添えます。設置テストには「スクリュードライバー」を使えます。DrinkSupply/SpiritBottle/IGP_BottleVodka、DrinkSupply/Pitcher/IGP_PitcherOrangeJuice、CocktailTools/IGP_BarSpoon を棚へ、Glasses/IGP_GlassTumbler を作業台へ置きます。配置した位置が返却先です。Play 開始時またはビルド時に、シーンの材料で作れるレシピが本に載ります。飾りは処方に必要な個数を置き、シェイクする処方にはシェーカーも置きます。果物とペストルがあれば、その果汁を使う処方と搾り方も載ります。ブレンダーを使う処方は掲載されません。
3. Play を開始してカウンターの前に立ちます。本の左ページで名前または材料からレシピを選び、右ページで分量と手順を読みます。スクリュードライバーなら、ウォッカ45 mLとオレンジジュース105 mLをステアする処方です。材料を呼ぶ を押すと、棚の瓶・ピッチャー・バースプーンがマットに並びます。探している処方が一覧にないときは、材料と飾りの個数、必要な道具を確認してから Play を開始し直します。誰かが使っている品は点線で位置が分かります。
4. 本の 片付ける を押すと、その本から呼んだ品が棚に戻ります。マットの片付けボタンを押すと、誰が呼んだかにかかわらず、マットに載っている回収対象の品が初期状態に戻ります。シェーカーの中身も元に戻るので、残したい飲み物は先にグラスへ注ぎます。使用中の道具は手放してから試します。標準のマットは固定されています。運べる配膳マットにするには、BarMatGrip の プレイヤーが移動できる をオンにして端の取っ手を持ちます。

操作環境＝VR　レシピの選択と材料の呼び出し＝ページ上の項目を選び、「材料を呼ぶ」を押す。　本の表示・材料の位置＝選んだ処方で使う実物がマットに並ぶ。
操作環境＝デスクトップ　レシピの選択と材料の呼び出し＝本をページが見える向きで右クリックして置き、項目と「材料を呼ぶ」を順に左クリックする。　本の表示・材料の位置＝右ページの処方が切り替わり、棚の材料がマットに移る。

マットを置かない場合 最寄りのマットがプレイヤーの身長の0.8倍以内（水平距離）にないと、本は目の前の机（足元より0.2 m以上高い、ほぼ水平な非Trigger面。手順1の面も含みます）を探し、材料をその上に並べます。床には置きません。「近くに置く所がありません」と出たら、マットに近づくか、机の前に立って押し直します。 / Without a mat within reach, the book places the ingredients on the table in front of you (a level, non-trigger surface at least 0.2 m above your feet, including the step 1 surface), never on the floor. If it says there is nowhere to put them, move closer to a mat or stand at a table and press again.

■ 3　缶とゴミ箱を置き、戻り先を試す

1. Cans/IGP_CanBeerNama を未使用の缶が並ぶ場所に立てます。客の手が届く所に Cans/IGP_TrashBoxPlastic、IGP_TrashBoxSteel、IGP_TrashBoxWood のいずれかを置き、投入口の上を空けます。個別の缶とゴミ箱を Inspector で結び付ける作業はありません。
2. 缶を棚から取り、次の表で注ぐ操作と回収を確認します。ここで使う缶は容量350 mL、初期量320 mLです。

確認項目＝缶を開ける　VRでの操作＝缶を持って Use　デスクトップでの操作＝左クリックで持ち、ボタンを離して E　缶とグラスの状態＝タブが開き、回収されるまで開いたままになる。
確認項目＝グラスに注ぐ　VRでの操作＝缶の口をグラスの開口部の上で傾ける　デスクトップでの操作＝グラスの口を狙い、注ぐ表示で Q を長押し　缶とグラスの状態＝缶の残量が減り、グラスの液面が上がる。
確認項目＝飲む　VRでの操作＝缶の飲み口を自分の口元に運び、手前に傾ける　デスクトップでの操作＝「飲む」の表示で左クリック　缶とグラスの状態＝缶の中身を飲み、残量が減る。
確認項目＝棚に戻す　VRでの操作＝ゴミ箱の開口部で手放す　デスクトップでの操作＝開口部の近くで右クリックして放す　缶とグラスの状態＝回収音と演出の後、缶が元の棚に未開封で戻る。

■ 4　リスポーン時間を決める

Irise > シーン配置物の管理 > リスポーン設定 を開き、Hierarchy の名前や場所で絞ります。個別の行で リスポーン、持ち主が近い間は延長、待ち時間（秒） を確認します。複数に適用する場合は表示件数を確認してから一括適用し、シーンを保存します。標準の単品缶は60秒。スタッフ用セットは1800秒、セルフサービス用セットは60秒が対象の器に設定されています。

試し方 缶を棚から移し、ゴミ箱から離れた机に置いてその場を離れます。自動リスポーンが有効なら、待ち時間の終盤に約12秒の予告が出て返却されます。予告中につかむと中断します。「持ち主が近い間は延長」がオンの場合、持ち主の近くで視線の前にある物は延長されます。ゴミ箱経由を有効にした物は最寄りの箱へ向かい、箱のないワールドでは直接戻ります。逆さでの返却に対応する器は、初期位置から動かし、逆さで手放すと予告が始まります。IGP_ALLInOne の一括返却ボタンは、対象の品の返却予告を開始します。使い続けたい品は予告中につかみます。

ワールドの場外落下は別設定です。VRC Scene Descriptor の Respawn Height – Y と Object Behaviour At Respawn を確認し、落ちた Pickup を初期位置へ戻したい場合は Respawn を選びます。 VRC Scene Descriptor（https://creators.vrchat.com/worlds/components/vrc_scenedescriptor/）

■ 5　PC と Quest 単体で確認する

- Unity　Play で ClientSim を起動し、設置、ページ選択、注ぐ操作、缶の回収を試します。ClientSim は Unity 内で行う予備確認です。 ClientSim（https://creators.vrchat.com/worlds/clientsim/）
- PC　Windows を選び、VRChat SDK > Show Control Panel > Builder で Build & Test。Clients を2にし、片方で缶を開けて注ぐ・捨てる間、もう片方から位置、液面、戻った缶を確認します。 Build & Test（https://creators.vrchat.com/worlds/udon/using-build-test/）
- Quest 単体　Unity に Android Build Support を入れ、Android 対象にします。開発者モードの Quest を USB 接続し、デバッグを許可します。初回は端末の VRChat を一度起動して終了し、端末をロックせず Builder から Build & Test。両眼で本の文字と液面を読み、取っ手、缶、ゴミ箱を操作します。 Android Build & Test（https://creators.vrchat.com/platforms/android/build-test-mobile/）
- 両方へ公開　Windows 向けと Android 向けのワールドを同じ Blueprint ID にビルド・アップロードします。同期するシーン配置を両方で揃えます。 Cross-platform setup（https://creators.vrchat.com/platforms/android/cross-platform-setup/）

【02】 ワールドでの操作ガイド

操作したい項目を選ぶと、VR・デスクトップそれぞれの操作表を開けます。VRの Grab はつかむ操作、Use は持った道具を使う操作、Interact はレバーなどを動かす操作です。

手元の操作表示やレシピ本、カードは、各プレイヤーの VRChat の言語設定に合わせて表示されます。日本語を選ぶと日本語、それ以外では英語です。

■ 道具を持つ・使う・置く

■ VR

道具の状態＝持ちたい道具　操作方法＝Grab でつかむ　操作結果＝道具を手に持つ。
道具の状態＝手に持った道具　操作方法＝手放す（Drop）　操作結果＝手から離れる。机に置くときは天板の上で放す。
道具の状態＝手に持った道具の機能　操作方法＝Use　操作結果＝道具に表示された操作を行う。長押しが必要な操作は以下の表に記載。
道具の状態＝レバー・ワールド内のボタン　操作方法＝Interact またはUIボタンを押す　操作結果＝狙ったスイッチや画面の項目が反応する。

■ デスクトップ

道具の状態＝持ちたい道具　操作方法＝道具を狙って左クリックし、ボタンを離す　操作結果＝道具を手に持つ。
道具の状態＝手に持った道具　操作方法＝右クリック　操作結果＝手から離れる。机に置くときは天板の上で放す。
道具の状態＝手に持った道具の機能　操作方法＝左クリック　操作結果＝道具に表示された操作を行う。長押しが必要な操作は以下の表に記載。
道具の状態＝レバー・ワールド内のボタン　操作方法＝対象を狙って左クリック　操作結果＝狙ったスイッチや画面の項目が反応する。
道具の状態＝手に持った道具　操作方法＝ホイールで前後に動かす。I/K、J/L、U/O で各軸を回す　操作結果＝机に置く前に距離と向きを合わせられる。
道具の状態＝シェーカー本体、粉・エッセンスの振り出し瓶、スプーン、トング、ピック、ペストル　操作方法＝マウスの中央ボタンを押し続ける　操作結果＝道具の操作補助を一時停止して、手元の位置や向きを調節できる。

VRChat 公式のキーボード・マウス操作（https://docs.vrchat.com/docs/keyboard-and-mouse）

■ 注ぐ・こぼす・飲む

■ VR

道具・条件＝棚の瓶　操作方法＝Grab で持つ　操作結果＝瓶が手に移る。
道具・条件＝閉じた瓶・未開封の缶を持つ　操作方法＝Use を押す　操作結果＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
道具・条件＝瓶・ピッチャー・開いた缶　操作方法＝グラスの口の上で注ぎ口を傾ける　操作結果＝液がグラスに入り、液面が上がる。注ぎ口がグラスの口から外れると、液がこぼれる。
道具・条件＝注いでいる器　操作方法＝傾けた器を起こす　操作結果＝液の流れが止まる。
道具・条件＝飲み物の入ったグラス・開封した缶を持つ　操作方法＝開いた飲み口を自分の口元で手前へ傾ける　操作結果＝飲んだ分だけ残量が減る。
道具・条件＝未開封の炭酸缶　操作方法＝振ってから Use で開ける　操作結果＝泡が十分にたまっていると開封時に噴き出す。
道具・条件＝ストローを飲み物入りのグラスへ入れる　操作方法＝下端を液に浸して手放す　操作結果＝ストローが器に残る。下端が液面より上なら深く入れ直す。
道具・条件＝液に浸かったストロー　操作方法＝上端に口を近づけて保つ　操作結果＝グラスを立てたまま少しずつ飲める。
道具・条件＝エッセンス瓶・ラブポーションと開いた器　操作方法＝瓶の穴を下に向け、器の上でひと振りする　操作結果＝香味液が少量入る。振るたびに追加できる。
道具・条件＝飲み物の入ったグラスと相手の口元　操作方法＝開いた飲み口を相手の口元に運び、飲む向きに傾ける　操作結果＝相手が口元で飲み物を受けられる。有限の器では残量が減る。
道具・条件＝乾杯の音が設定された器　操作方法＝持った器を別の器に軽く当てる　操作結果＝器が触れた音が鳴る。中の液量で音の高さが変わる。
道具・条件＝グラスの中に立てたバースプーンやストロー　操作方法＝棒に沿う位置で瓶を傾ける　操作結果＝液が棒に沿って流れると、注いだときの混ざり方や泡立ちが穏やかになる。

■ デスクトップ

道具・条件＝棚の瓶　操作方法＝瓶を狙い左クリックし、いったんボタンを離す　操作結果＝瓶を持った状態になり、グラスの口を狙える。
道具・条件＝閉じた瓶・未開封の缶を持つ　操作方法＝開封だけなら E。飲む・注ぐ操作でも自動で開く　操作結果＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
道具・条件＝瓶・ピッチャーでグラスの口を狙い「注ぐ」と表示されたとき　操作方法＝左クリックを長押しする　操作結果＝グラスに液が入る。「こぼす」のまま押すと、液はグラスの外にこぼれる。
道具・条件＝飲む操作が優先されるグラス・缶　操作方法＝別の器の口を狙い、「Q 長押しで注ぐ」が出たら Q を長押しする　操作結果＝手に持ったグラスや缶から、狙った器に液が入る。
道具・条件＝注ぎ終える、または「こぼす」が出たとき　操作方法＝押している左ボタンまたは Q を離す　操作結果＝注ぐ動作が止まり、別の開口部を狙い直せる。
道具・条件＝飲み物の入ったグラス・開封した缶を持つ　操作方法＝「飲む」の表示で左クリック　操作結果＝飲んだ分だけ残量が減る。
道具・条件＝「Q で飲む」が表示された注ぐ道具　操作方法＝Q を押す　操作結果＝道具の中の飲み物を飲む。
道具・条件＝ストローを飲み物入りのグラスへ入れる　操作方法＝器の口を狙い、「Q で置く」の表示で Q を押す　操作結果＝ストローが器に残る。下端が液面より上なら深く入れ直す。
道具・条件＝液に浸かったストロー　操作方法＝上端までアバターの頭を近づける　操作結果＝グラスを立てたまま少しずつ飲める。
道具・条件＝エッセンス瓶・ラブポーションと開いた器　操作方法＝器の口を狙って左クリックする　操作結果＝香味液が少量入る。クリックするたびに追加できる。
道具・条件＝乾杯の音が設定された器　操作方法＝持った器を別の器に近づけて触れ合わせる　操作結果＝器が触れた音が鳴る。中の液量で音の高さが変わる。
道具・条件＝グラスの中に立てたバースプーンやストロー　操作方法＝棒に沿って液が入るように配置し、瓶で開口部を狙って左クリック長押し　操作結果＝液が棒に沿って流れると、注いだときの混ざり方や泡立ちが穏やかになる。

ビール瓶・ピッチャーは繰り返し注げます。缶はどの種類も、飲んだ分・注いだ分だけ残量が減ります。空になると、それ以上は飲んだり注いだりできません。

■ サーバーから注ぐ・タワーに注ぐ

単品の壁付けディスペンサーには炭酸水が入っています。グラスを手に持って受けるとグラスの8割まで注ぎます。グラスを注ぎ口の下に置き、手ぶらでレバーを操作すると30 mLで止まります。ワールド作者は中身と吐出量を変更できます。

■ VR

グラスの位置＝壁付けディスペンサーと手に持ったグラス　操作方法＝器の口を注ぎ口の真下へ入れる　注がれる量・液の流れ＝定量設定では指定した分量を注いで自動停止。「8割まで」の設定ではグラスの8割まで注ぐ。
グラスの位置＝注ぎ口の下にグラスを置き、手に器を持っていないとき　操作方法＝ディスペンサーを Interact　注がれる量・液の流れ＝単品の初期設定では30 mLで止まる。注ぐ量はワールドの設定によって変わる。
グラスの位置＝固定タップの注ぎ口の下にグラスを置く　操作方法＝レバーを Interact　注がれる量・液の流れ＝標準で5秒間流れる。途中で同じレバーを操作すると止まる。
グラスの位置＝ビアタップと手に持ったグラス　操作方法＝器の口を注ぎ口の真下へ入れる　注がれる量・液の流れ＝標準設定では器の8割まで注ぐ。
グラスの位置＝シャンパンタワー最上段の杯　操作方法＝瓶の口を合わせて傾ける　注がれる量・液の流れ＝頂上の杯が満ちると、あふれた液が下の段へ流れる。

■ デスクトップ

グラスの位置＝壁付けディスペンサーと手に持ったグラス　操作方法＝グラスを持って注ぎ口を狙い、左クリック　注がれる量・液の流れ＝定量設定では指定した分量を注いで自動停止。「8割まで」の設定ではグラスの8割まで注ぐ。
グラスの位置＝注ぎ口の下にグラスを置き、手に器を持っていないとき　操作方法＝ディスペンサーを左クリックする　注がれる量・液の流れ＝単品の初期設定では30 mLで止まる。注ぐ量はワールドの設定によって変わる。
グラスの位置＝固定タップの注ぎ口の下にグラスを置く　操作方法＝レバーを狙って左クリック　注がれる量・液の流れ＝標準で5秒間流れる。途中で同じレバーを操作すると止まる。
グラスの位置＝ビアタップと手に持ったグラス　操作方法＝グラスを持って注ぎ口を狙い、左クリック　注がれる量・液の流れ＝標準設定では器の8割まで注ぐ。
グラスの位置＝シャンパンタワー最上段の杯　操作方法＝瓶で杯の口を狙い、左クリック長押し　注がれる量・液の流れ＝頂上の杯が満ちると、あふれた液が下の段へ流れる。

■ 分量を量る

■ VR

ジガーの状態＝ジガーの大小のカップ　操作方法＝使いたい側を上にして置く　計量・注ぎ分けの結果＝上を向いたカップで量れる。上下のカップの中身は独立している。
ジガーの状態＝机に立てたジガーと瓶　操作方法＝瓶を傾け、液面が目盛りに達したら起こす　計量・注ぎ分けの結果＝必要な量がジガーに残る。透明な液は内壁の濡れた境目で読む。
ジガーの状態＝量り終えたジガーとグラス・シェーカー　操作方法＝ジガーを持って受ける器へ傾ける　計量・注ぎ分けの結果＝量った液が受ける器へ移る。

■ デスクトップ

ジガーの状態＝ジガーの大小のカップ　操作方法＝ジガーを持って E で上下反転し、右クリックで置く　計量・注ぎ分けの結果＝上を向いたカップで量れる。上下のカップの中身は独立している。
ジガーの状態＝机に立てたジガーと瓶　操作方法＝ジガーの口を狙い、左クリック長押し。目盛りで離す　計量・注ぎ分けの結果＝必要な量がジガーに残る。透明な液は内壁の濡れた境目で読む。
ジガーの状態＝量り終えたジガーとグラス・シェーカー　操作方法＝ジガーを持ち、受ける器の口を狙って「注ぐ」で左クリック長押し　計量・注ぎ分けの結果＝量った液が受ける器へ移る。

30/45 mL 型と30/60 mL 型があります。中間目盛りは30 mL 側が10・20、45 mL 側が15・30、60 mL 側が15・30・45 mL。縁まで入れるとその側の容量になります。

■ 層を混ぜる・シェイクする

■ VR

道具・条件＝バースプーンまたはストローと、開いたグラス　操作方法＝道具の先を液に入れ、内壁に沿って円を描く　器と中身の変化＝液の層の境目が薄れ、色と味が混ざる。
道具・条件＝バースプーンを器内に残す　操作方法＝器の中で手放す　器と中身の変化＝スプーンが器内に残る。静止したスプーンはかき混ぜる動作をしない。
道具・条件＝2ピース式の本体とふた　操作方法＝逆さにしたふたの口を本体の口に合わせて放す　器と中身の変化＝部品がつながり、密閉して振れる。
道具・条件＝密閉したシェーカー　操作方法＝手に持って振る　器と中身の変化＝中の材料が混ざる。
道具・条件＝2ピース式を開く　操作方法＝左右の手で部品を持ち、引き離す　器と中身の変化＝本体の広い口から注げる。
道具・条件＝3ピース式の本体・ストレーナー・キャップ　操作方法＝本体の広い口で材料を受け、ストレーナー、キャップの順に合わせる　器と中身の変化＝密閉して振れる。キャップだけを外すと細い注ぎ口が開く。
道具・条件＝材料を追加したい3ピースシェーカー　操作方法＝ストレーナーを握って Use を押し、本体から離す　器と中身の変化＝本体の広い口から液や氷を入れられる。キャップがストレーナーに付いていれば一緒に外れる。
道具・条件＝3ピースシェーカーのキャップまたはストレーナー　操作方法＝外す部品を持って Use。戻すときは合わせ目に近づけて手放す　器と中身の変化＝キャップだけ外すと細い口から注げる。ストレーナーを外すと本体に氷や材料を入れられる。

■ デスクトップ

道具・条件＝バースプーンまたはストローと、開いたグラス　操作方法＝道具で器の口を狙い、左クリック長押し　器と中身の変化＝液の層の境目が薄れ、色と味が混ざる。
道具・条件＝バースプーンを器内に残す　操作方法＝「Q で置く」で Q　器と中身の変化＝スプーンが器内に残る。静止したスプーンはかき混ぜる動作をしない。
道具・条件＝2ピース式の本体とふた　操作方法＝本体を持ち、ふたを近くに置き、開閉表示で E　器と中身の変化＝部品がつながり、密閉して振れる。
道具・条件＝密閉したシェーカー　操作方法＝「Q 長押しで振る」で Q 長押し。離すと停止　器と中身の変化＝中の材料が混ざる。
道具・条件＝2ピース式を開く　操作方法＝本体を持ち、開閉表示で E　器と中身の変化＝本体の広い口から注げる。
道具・条件＝ストレーナー装着済みの3ピース本体　操作方法＝本体を持ち、キャップが近くにある状態で E　器と中身の変化＝キャップが開閉する。外すとストレーナーの細い口から注げる。
道具・条件＝本体を手動で回す　操作方法＝マウス中央ボタンを押しながら動かす　器と中身の変化＝手動回転中は自動の注ぎ・シェイクが止まる。
道具・条件＝密閉した3ピースシェーカーに材料を足す　操作方法＝本体を持って E でキャップを開け、本体を置く。ストレーナーを左クリックで持ち、ボタンを離してからもう一度左クリックして離す　器と中身の変化＝本体の広い口が開き、液や氷を追加できる。

■ 果肉を濾す・氷や果物を残す

■ VR

道具の位置＝カクテルストレーナーと注ぐ側の器　操作方法＝穴あき板を器の口に載せて放す　操作結果＝注いでも氷や果物は元の器に残り、果肉が濾される。
道具の位置＝茶こしと受ける側のグラス　操作方法＝網を縁で放すか、注ぐ間は開口部の上に保持する　操作結果＝網を通った液の果肉が減り、果肉によるとろみも下がる。
道具の位置＝グラスに載せた茶こし・カクテルストレーナー　操作方法＝道具の柄をつかんで持ち上げる　操作結果＝道具がグラスから外れ、別の器へ移せる。

■ デスクトップ

道具の位置＝カクテルストレーナーと注ぐ側の器　操作方法＝ストレーナーで器の口を狙い、取り付け表示で左クリック　操作結果＝注いでも氷や果物は元の器に残り、果肉が濾される。
道具の位置＝茶こしと受ける側のグラス　操作方法＝茶こしで開いたグラスの口を狙い、取り付け表示で左クリック　操作結果＝網を通った液の果肉が減り、果肉によるとろみも下がる。
道具の位置＝グラスに載せた茶こし・カクテルストレーナー　操作方法＝道具の柄を狙い、左クリックで持つ　操作結果＝道具がグラスから外れ、別の器へ移せる。

■ 氷を入れる・削る・冷やす

■ VR

氷と道具＝丸氷・角氷・クラッシュアイスにトングの先を向ける　操作方法＝氷に先端を当てて Use　氷と飲み物の変化＝トングが氷をつかむ。
氷と道具＝氷をつかんだトングとグラス　操作方法＝先端を器の中に入れ、もう一度 Use　氷と飲み物の変化＝氷が器に入る。液に浮き、器を運ぶと一緒に動く。
氷と道具＝手に持った氷　操作方法＝器の中で手放す　氷と飲み物の変化＝トングを使わずに氷を入れられる。
氷と道具＝アイスピックと氷　操作方法＝爪で突く、または先端を当てて Use　氷と飲み物の変化＝突くたびに直径が1%ずつ小さくなる。最小サイズに達すると止まる。
氷と道具＝氷や果物の浮いたグラスと空いた器　操作方法＝こし器を外し、受ける器の口に向けてグラスを傾ける　氷と飲み物の変化＝両方の口を通る氷や果物が液と一緒に移る。

■ デスクトップ

氷と道具＝丸氷・角氷・クラッシュアイスにトングの先を向ける　操作方法＝氷を狙って左クリック　氷と飲み物の変化＝トングが氷をつかむ。
氷と道具＝氷をつかんだトングとグラス　操作方法＝グラスの口を狙い「氷を入れる」で左クリック　氷と飲み物の変化＝氷が器に入る。液に浮き、器を運ぶと一緒に動く。
氷と道具＝手に持った氷　操作方法＝置き先の目印を器内に合わせ、左クリック　氷と飲み物の変化＝トングを使わずに氷を入れられる。
氷と道具＝アイスピックと氷　操作方法＝氷にひし形を合わせて左クリック　氷と飲み物の変化＝突くたびに直径が1%ずつ小さくなる。最小サイズに達すると止まる。
氷と道具＝氷や果物の浮いたグラスと空いた器　操作方法＝こし器を外し、受ける器を狙って「Q 長押しで注ぐ」で Q を長押し　氷と飲み物の変化＝両方の口を通る氷や果物が液と一緒に移る。

4 °Cより温かい飲み物では氷が溶けます。溶けた水が飲み物に加わり、温度が下がります。

■ 飾る・つぶす・食べる

■ VR

素材・条件＝果物・ミントとピンセット　操作方法＝先端を素材に当てて Use　素材の位置・味の変化＝ピンセットが素材をつかむ。手で直接持つこともできる。
素材・条件＝ピンセットで持った素材とグラス　操作方法＝器の中または対応する縁で Use　素材の位置・味の変化＝器に素材が入るか、縁に飾りが付く。縁の飾りは器と一緒に動く。
素材・条件＝手で持った飾り　操作方法＝取り付けたい位置で放す　素材の位置・味の変化＝狙った位置に飾りが付く。
素材・条件＝器内の果物・ミントとペストル　操作方法＝ペストルで素材を底や内壁に押し付ける　素材の位置・味の変化＝押した素材が果汁またはミント液に変わる。
素材・条件＝手で持った食用の果物　操作方法＝果物を自分の口に運ぶ　素材の位置・味の変化＝食べた素材の味が口に残る。素材は設定時間後に戻る。
素材・条件＝持ち上げたグラスの縁に付けた果物　操作方法＝グラスを動かし、飾りを自分または相手の口元に当てる　素材の位置・味の変化＝縁から果物が消え、食べた人の口に味が残る。
素材・条件＝器の中の果物・ミントとペストル　操作方法＝先端の平らな面を素材に当てたまま Use　素材の位置・味の変化＝先端に触れた素材が消え、その素材の果汁またはミント液が器に加わる。

■ デスクトップ

素材・条件＝果物・ミントとピンセット　操作方法＝素材を狙って左クリック　素材の位置・味の変化＝ピンセットが素材をつかむ。手で直接持つこともできる。
素材・条件＝ピンセットで持った素材とグラス　操作方法＝器内の丸、または縁のひし形を狙って左クリック　素材の位置・味の変化＝器に素材が入るか、縁に飾りが付く。縁の飾りは器と一緒に動く。
素材・条件＝手で持った飾り　操作方法＝器内または縁の目印に合わせて左クリック　素材の位置・味の変化＝狙った位置に飾りが付く。
素材・条件＝器内の果物・ミントとペストル　操作方法＝器内の素材にひし形を合わせ、「つぶす」で左クリック　素材の位置・味の変化＝押した素材が果汁またはミント液に変わる。
素材・条件＝手で持った食用の果物　操作方法＝置き先の目印がない所で左クリック長押し　素材の位置・味の変化＝食べた素材の味が口に残る。素材は設定時間後に戻る。
素材・条件＝ほかの人が手に持つ果物、またはその人が持つグラスの縁の果物　操作方法＝アバターの口を果物に近づける　素材の位置・味の変化＝果物を受け取る操作をせずに食べられ、口に味が残る。

■ 粉を振る・グラスの縁に粉を付ける

模様スプレーを使った飲み物では、飲むたびに模様とその味を最上層の液と一緒に取り込み、最上層を飲み切ると模様が消えます。縁に掛けた飾りにも、器の内側に張り出した上向きの面に柄が付きます。

飲み物に粉を振り入れると、素材の味や香りが加わります。グラスの縁に付ける場合は、粉皿に触れた部分に粒が残ります。その部分を飲み物に浸すと、粉が溶けた分だけ味が飲み物に移ります。

■ VR

道具・条件＝塩・砂糖・ココア・シナモン・ナツメグの振り出し容器　操作方法＝穴を水平より下に向け、受ける器の上で振る　見た目と味の変化＝粉が器に入り、中身に素材の味や香りが加わる。
道具・条件＝粉を止める・別の器に移る　操作方法＝振るのをやめる　見た目と味の変化＝粉の放出が止まる。
道具・条件＝縁に粉を付けられる空のグラスと粉を入れたシャーレ　操作方法＝グラスを逆さにし、縁を粉に当てて回す　見た目と味の変化＝皿に当てた部分にだけ粉が付く。味センサーで粉の付いた位置を確認できる。
道具・条件＝粉が付いたグラスの縁　操作方法＝粉の付いた側を自分の口元に当てる　見た目と味の変化＝口に触れた位置の粉が減り、塩なら塩味、砂糖なら甘味が口に残る。触れていない側の粉は残る。
道具・条件＝縁に粉が付いたグラスとストロー　操作方法＝ストローの下端を液に浸し、上端に口を近づける　見た目と味の変化＝ストローから飲むと液が減る。縁に口を付けないので、縁の粉は残る。
道具・条件＝模様スプレーがあるワールド　操作方法＝対応する器の表面から40 cm以内でノズルを向け、持ったスプレーを Use　見た目と味の変化＝霧と音が出て、器の表面に設定された模様が付く。

■ デスクトップ

道具・条件＝塩・砂糖・ココア・シナモン・ナツメグの振り出し容器　操作方法＝器の口を狙い、左クリックで0.5 mL振り入れる。連続で振るには長押し　見た目と味の変化＝粉が器に入り、中身に素材の味や香りが加わる。
道具・条件＝粉を止める・別の器に移る　操作方法＝左ボタンを離して狙い直す　見た目と味の変化＝粉の放出が止まる。
道具・条件＝縁に粉を付けられる空のグラスと粉を入れたシャーレ　操作方法＝空のグラスを持って皿を狙い、左クリックする。グラスを回すには長押しする　見た目と味の変化＝皿に当てた部分にだけ粉が付く。味センサーで粉の付いた位置を確認できる。
道具・条件＝粉が付いたグラスの縁　操作方法＝グラスを持ち「飲む」で左クリック　見た目と味の変化＝口に触れた位置の粉が減り、塩なら塩味、砂糖なら甘味が口に残る。触れていない側の粉は残る。
道具・条件＝縁に粉が付いたグラスとストロー　操作方法＝ストローの下端を液に浸し、上端に口を近づける　見た目と味の変化＝ストローから飲むと液が減る。縁に口を付けないので、縁の粉は残る。
道具・条件＝模様スプレーがあるワールド　操作方法＝対応する器の表面から40 cm以内でノズルを向け、左クリック　見た目と味の変化＝霧と音が出て、器の表面に設定された模様が付く。

■ 味見する・味を測る

LIVE で液や縁に向けると、自分にだけ見える金色の点が測定位置を示します。HOLD にするか、手放すか、口内を測ると点は消えます。

■ VR

測る場所・条件＝バースプーンと開いた器の液面　操作方法＝スプーンを浸して引き上げ、滴を空いている手の甲に移す　味見・測定の結果＝液面付近の飲み物を味見用に取る。器内の液量は保たれる。
測る場所・条件＝滴が付いた手　操作方法＝手の甲を自分の口元に運ぶ　味見・測定の結果＝試料の味と香りが表示される。
測る場所・条件＝味センサーの先端　操作方法＝液の層・グラスの縁・自分の口元へ近づける　味見・測定の結果＝液では味・香り・温度など、縁では粉、口元では飲食後に残った味を読める。「—」は測れない項目。
測る場所・条件＝センサーが LIVE のとき　操作方法＝Use　味見・測定の結果＝HOLD で表示を固定する。もう一度押すと LIVE に戻る。
測る場所・条件＝容器に入った粉　操作方法＝センサーを持ち、先端を粉に向ける　味見・測定の結果＝表示が「粉」に切り替わり、香味を確認できる。
測る場所・条件＝開いた器と自分の口元　操作方法＝飲み口を口元に運び、液がこぼれない角度でしばらく保つ　味見・測定の結果＝香りの演出が出る。液が流れ出さなければ飲み物は減らない。

■ デスクトップ

測る場所・条件＝バースプーンで、ふたや茶こしが液面を覆っていない器を狙う　操作方法＝「E で味見」で E　味見・測定の結果＝液面付近の味と香りが表示される。器内の液量は保たれる。
測る場所・条件＝味センサーの先端　操作方法＝持ったセンサーの先を測りたい位置に合わせる　味見・測定の結果＝液では味・香り・温度など、縁では粉、口元では飲食後に残った味を読める。「—」は測れない項目。
測る場所・条件＝センサーが LIVE のとき　操作方法＝左クリック　味見・測定の結果＝HOLD で表示を固定する。もう一度押すと LIVE に戻る。
測る場所・条件＝容器に入った粉　操作方法＝持ったセンサーの先を粉に向ける　味見・測定の結果＝表示が「粉」に切り替わり、香味を確認できる。

■ 温める・冷やす・火を付ける

■ VR

器と道具＝飲み物の入った対応容器と温冷プレート　操作方法＝プレートの上で手放す　温度と炎の変化＝温める台では60 °C、冷やす台では4 °Cに近づく。味センサーで同じ層を測ると温度の変化が分かる。
器と道具＝バーナーと開いた器の液面　操作方法＝Use 長押しで先端を液面へ近づける　温度と炎の変化＝先端に炎が出る。表面層のアルコール度数が20%以上なら飲み物に火が付く。
器と道具＝点火中のバーナー　操作方法＝Use を離す　温度と炎の変化＝バーナーの火が消える。点火済みの飲み物は表面のアルコールを消費し、度数が10%まで下がると消火する。
器と道具＝燃えている飲み物と閉められるふた　操作方法＝ふたを閉じる　温度と炎の変化＝飲み物の火が消える。
器と道具＝中身を温めたいグラス・閉じたビール缶　操作方法＝バーナーを持って Use を押し続け、炎を容器の側面に当てる　温度と炎の変化＝中身の温度が上がる。味センサーで温度を確認できる。
器と道具＝液面の炎を消す　操作方法＝VR内の空いた手か指先を液面の炎に触れさせる　温度と炎の変化＝液面の炎が消え、燃焼が止まる。

■ デスクトップ

器と道具＝飲み物の入った対応容器と温冷プレート　操作方法＝プレートの上で右クリックして置く　温度と炎の変化＝温める台では60 °C、冷やす台では4 °Cに近づく。味センサーで同じ層を測ると温度の変化が分かる。
器と道具＝バーナーと開いた器の液面　操作方法＝左クリック長押しで先端を液面へ近づける　温度と炎の変化＝先端に炎が出る。表面層のアルコール度数が20%以上なら飲み物に火が付く。
器と道具＝点火中のバーナー　操作方法＝左ボタンを離す　温度と炎の変化＝バーナーの火が消える。点火済みの飲み物は表面のアルコールを消費し、度数が10%まで下がると消火する。
器と道具＝燃えている飲み物と閉められるふた　操作方法＝開閉表示で E　温度と炎の変化＝飲み物の火が消える。
器と道具＝中身を温めたいグラス・閉じたビール缶　操作方法＝バーナーを持って左クリックを長押しし、炎を容器の側面に当てる　温度と炎の変化＝中身の温度が上がる。味センサーで温度を確認できる。

■ レシピを調べる・材料を呼ぶ

■ VR

道具・条件＝レシピ本の左ページ　操作方法＝名前・材料のタブや候補を指して選ぶ　操作結果＝名前・材料で候補を探せる。選んだレシピの分量と作り方が右ページに出る。
道具・条件＝本の検索欄・材料フィルター・ページ送り　操作方法＝検索語を入力、または画面の項目を押す　操作結果＝検索条件が変わる。解除で絞り込みを戻し、前後のページや別処方を選べる。
道具・条件＝選んだレシピの「材料を呼ぶ」　操作方法＝本のボタンを押す　操作結果＝空いている実物の材料と道具が近くのマットに届く。使用中の品は点線、未配置の品はメッセージで分かる。
道具・条件＝移動が許可されたマットの端の取っ手　操作方法＝取っ手を Grab して持ち上げる　操作結果＝対応する器や小物がマットに載ったまま移動する。標準のマットは固定。
道具・条件＝開いたレシピ本と白紙のドリンクカード　操作方法＝本とカードを別々の手で持ち、本を持つ手で Use　操作結果＝表示中の処方がもう片方の手のカードに写る。

■ デスクトップ

道具・条件＝レシピ本の左ページ　操作方法＝本を机に置き、タブや候補を左クリック　操作結果＝名前・材料で候補を探せる。選んだレシピの分量と作り方が右ページに出る。
道具・条件＝本の検索欄・材料フィルター・ページ送り　操作方法＝検索語を入力、または項目を左クリック　操作結果＝検索条件が変わる。解除で絞り込みを戻し、前後のページや別処方を選べる。
道具・条件＝選んだレシピの「材料を呼ぶ」　操作方法＝置いた本のボタンを左クリック　操作結果＝空いている実物の材料と道具が近くのマットに届く。使用中の品は点線、未配置の品はメッセージで分かる。
道具・条件＝移動が許可されたマットの端の取っ手　操作方法＝取っ手を左クリックして運ぶ　操作結果＝対応する器や小物がマットに載ったまま移動する。標準のマットは固定。

Play 開始時またはビルド時に、シーンの材料で作れるレシピが本に載ります。飾りは処方に必要な個数を置き、シェイクする処方にはシェーカーも置きます。果物とペストルがあれば、その果汁を使う処方と搾り方も載ります。ブレンダーを使う処方は掲載されません。 作れる処方がないときは、本に「このワールドの材料で作れるレシピはありません」と表示されます。閲覧にマットは不要です。

呼び出しでは、シェイク用にシェーカーとジガー、ステア用にバースプーンが対象になります。マット上にある材料はその場で使えます。マットが遠いときは目の前の机を探します。

■ カクテル名を表示する・飲み物をカードに記録する・再現する

■ VR

道具・条件＝飲み物の入った対応グラス　操作方法＝グラスを立てて手放す　操作結果＝材料の比率と飾りが処方に合うと、足元にカクテル名と星が出る。合う候補がなければ表示は空欄。
道具・条件＝白紙のカードと飲み物入りの器　操作方法＝カードを器に当てて Use　操作結果＝器の飲み物をドリンクカードに記録する。
道具・条件＝白紙のカードとレシピ本　操作方法＝表示中の本にカードを当てて Use　操作結果＝表示中の処方をカードに写す。
道具・条件＝カードを持っていないときのレシピ本　操作方法＝本の「カードに写す」を押す　操作結果＝棚の白紙のカードが目の前に来て、表示中の処方が写る。空いている白紙のカードがなければ、カードの当て方を表示する。
道具・条件＝記録済みカードのモード切り替え　操作方法＝グラスから離し、手に持ったカードを見ながら裏返す　操作結果＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
道具・条件＝作成モードのカードと対応する空のグラス　操作方法＝カードをグラスに当てて Use　操作結果＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
道具・条件＝再現モードのカードとグラス　操作方法＝対象のグラスに当てて Use　操作結果＝再現の開始・終了を切り替える。材料を自分で加えると、ヒントの下に完成までの割合や不足する香味が表示される。
道具・条件＝カードの「ドリンクのパスワード」　操作方法＝背面のボタンを押す　操作結果＝記録済みなら飲み物を表す文字列を表示する。書き込み可能な白紙カードでは文字列を読み込める。
道具・条件＝パスワード画面の入力欄　操作方法＝VRChat キーボードでコピー・貼り付け。読み込み時は「カードに入れる」を押す　操作結果＝有効な文字列を白紙カードに読み込むと、その飲み物を作成・再現できる。不完全な文字列にはエラーが出る。
道具・条件＝専用の送信機能を持つ自分のアバターと白紙カード　操作方法＝アバターメニューでドリンクを選び、持ったカードを送信部にかざす　操作結果＝受信表示の後、選んだ飲み物が書き込まれる。読取専用カードと記録済みカードには上書きできない。
道具・条件＝再現中のグラスと同じ飲み物を記録したカード　操作方法＝カードをグラスに当てて Use　操作結果＝再現が終了し、それまでに入れた材料はグラスに残る。

■ デスクトップ

道具・条件＝飲み物の入った対応グラス　操作方法＝グラスを立て、右クリックで置く　操作結果＝材料の比率と飾りが処方に合うと、足元にカクテル名と星が出る。合う候補がなければ表示は空欄。
道具・条件＝白紙のカードと飲み物入りの器　操作方法＝カードを持ち、器を狙って左クリック　操作結果＝器の飲み物をドリンクカードに記録する。
道具・条件＝白紙のカードとレシピ本　操作方法＝カードで本を狙って左クリック　操作結果＝表示中の処方をカードに写す。
道具・条件＝カードを持っていないときのレシピ本　操作方法＝本の「カードに写す」を押す　操作結果＝棚の白紙のカードが目の前に来て、表示中の処方が写る。空いている白紙のカードがなければ、カードの当て方を表示する。
道具・条件＝記録済みカードのモード切り替え　操作方法＝カードを持って Q　操作結果＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
道具・条件＝作成モードのカードと対応する空のグラス　操作方法＝空のグラスを狙い左クリック　操作結果＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
道具・条件＝再現モードのカードとグラス　操作方法＝グラスを狙って左クリック　操作結果＝再現の開始・終了を切り替える。材料を自分で加えると、ヒントの下に完成までの割合や不足する香味が表示される。
道具・条件＝カードの「ドリンクのパスワード」　操作方法＝カードを持って E　操作結果＝記録済みなら飲み物を表す文字列を表示する。書き込み可能な白紙カードでは文字列を読み込める。
道具・条件＝パスワード画面の入力欄　操作方法＝Ctrl+C でコピー、Ctrl+V で貼り付け。読み込み時は「カードに入れる」を左クリック　操作結果＝有効な文字列を白紙カードに読み込むと、その飲み物を作成・再現できる。不完全な文字列にはエラーが出る。
道具・条件＝専用の送信機能を持つ自分のアバターと白紙カード　操作方法＝アバターメニューでドリンクを選び、手に持ったカードと送信部を接触させる　操作結果＝受信表示の後、選んだ飲み物が書き込まれる。読取専用カードと記録済みカードには上書きできない。
道具・条件＝再現中のグラスと同じ飲み物を記録したカード　操作方法＝カードを持ち、グラスを狙って左クリック。別の器に選択枠が移った場合は、枠を確かめてもう一度クリック　操作結果＝選んだグラスの再現が終了し、中身は残る。

■ 投げてキャッチする

■ VR

対象・条件＝フレア対応の器（グラス・瓶・缶・シェーカーなど）　操作方法＝上に放り、離す瞬間に手首をひねる　道具の動き＝道具が回転する。高く放ると反対の手でも受けられる。
対象・条件＝戻ってきた道具　操作方法＝軌道上で Grab し、近くのグラスに注ぐ　道具の動き＝キャッチ後は注ぐ向きが最大30度補正される。道具を置くと連続技が終わる。
対象・条件＝コライダーのある天板と対応する器　操作方法＝器を立て、底を天板につけた位置から横へ滑らせるように手放す　道具の動き＝器が天板に沿って滑る。手に取るとその場で受け取れる。
対象・条件＝フレア対応の器　操作方法＝その場で手首を素早く回して放す。反対の手へ渡すには上向きに高く放る　道具の動き＝低い回転と体の反対側への投げ渡しを使い分けられる。

■ デスクトップ

対象・条件＝持っている Pickup を投げる　操作方法＝VRChat 標準の右クリック＋F長押し　道具の動き＝持っている道具を投げられる。
対象・条件＝手の届く範囲に来た道具　操作方法＝道具を狙って左クリック　道具の動き＝道具を手に取る。

■ 片付ける・元の位置に戻す

■ VR

対象・条件＝レシピ本の「片付ける」　操作方法＝ボタンを押す　回収・返却時の動作＝その呼び出しで移動した品が元の棚に戻る。他の人が持っている品は手元に残る。
対象・条件＝マット上の材料や道具　操作方法＝マットの片付けボタンを押す　回収・返却時の動作＝誰が呼んだ品でも、対象物を返して個数を表示する。シェーカーの中身も初期状態に戻る。
対象・条件＝ゴミ箱の投入口と使用済みの缶・カード　操作方法＝投入口で手放すか投げ入れる　回収・返却時の動作＝演出後に元の位置へ戻る。飲み残した缶も未開封に戻る。書き込み用カードは白紙、作者カードは設定済みの内容に戻る。
対象・条件＝自動返却が有効な道具　操作方法＝移動した道具を机で手放す　回収・返却時の動作＝設定時間の終盤に約12秒の予告が出る。対応する品は最寄りの箱を経由し、箱がなければ直接戻る。
対象・条件＝返却予告中の道具　操作方法＝Grab　回収・返却時の動作＝予告が中断し、道具を使い続けられる。
対象・条件＝逆さ返却に対応する器　操作方法＝初期位置から移し、逆さにして手放す　回収・返却時の動作＝返却予告が始まる。
対象・条件＝IGP_ALLInOne のタワー用・全体用返却ボタン　操作方法＝ボタンを Interact　回収・返却時の動作＝ボタンの対象範囲で返却予告が始まる。使い続けたい品は予告中につかむ。
対象・条件＝配布タワーの頂上のグラス　操作方法＝持ち上げて0.5秒を超えてから、机やほかの面に載せず、逆さにして空中で手放す　回収・返却時の動作＝タワーの返却可能なグラスに予告が出て、元の段に戻る。
対象・条件＝ゴミ箱へ飛んでいる缶　操作方法＝投入口に着く前に、軌道上で Grab　回収・返却時の動作＝回収を中断し、開封状態と残量を保った缶を受け取る。投入口の直前ではつかめない。

■ デスクトップ

対象・条件＝レシピ本の「片付ける」　操作方法＝ボタンを左クリック　回収・返却時の動作＝その呼び出しで移動した品が元の棚に戻る。他の人が持っている品は手元に残る。
対象・条件＝マット上の材料や道具　操作方法＝マットの片付けボタンを左クリック　回収・返却時の動作＝誰が呼んだ品でも、対象物を返して個数を表示する。シェーカーの中身も初期状態に戻る。
対象・条件＝ゴミ箱の投入口と使用済みの缶・カード　操作方法＝缶やカードを口まで運び、右クリックで放す　回収・返却時の動作＝演出後に元の位置へ戻る。飲み残した缶も未開封に戻る。書き込み用カードは白紙、作者カードは設定済みの内容に戻る。
対象・条件＝自動返却が有効な道具　操作方法＝移動した道具を右クリックで置く　回収・返却時の動作＝設定時間の終盤に約12秒の予告が出る。対応する品は最寄りの箱を経由し、箱がなければ直接戻る。
対象・条件＝返却予告中の道具　操作方法＝道具を狙って左クリック　回収・返却時の動作＝予告が中断し、道具を使い続けられる。
対象・条件＝逆さ返却に対応する器　操作方法＝器を初期位置から移し、逆さで右クリックして放す　回収・返却時の動作＝返却予告が始まる。
対象・条件＝IGP_ALLInOne のタワー用・全体用返却ボタン　操作方法＝ボタンを左クリック　回収・返却時の動作＝ボタンの対象範囲で返却予告が始まる。使い続けたい品は予告中につかむ。
対象・条件＝ゴミ箱へ飛んでいる缶　操作方法＝手の届く位置に来た缶を狙い、投入口に着く前に左クリック　回収・返却時の動作＝回収を中断して受け取る。投入口の直前ではつかめない。

自動返却の待ち時間はワールドの設定によります。「持ち主が近い間は延長」が有効だと、置いた品を近くで見ている間は予告が遅れることがあります。

【03】 How to use the drinks and tools (English)

Choose a topic and use its VR or desktop table. In VR, Grab picks up a tool, Use operates it and Interact activates a world control such as a lever.

In-world text follows your VRChat language setting. It uses Japanese when Japanese is selected and English for other languages.

■ Pick up, use and put down a tool

■ VR

Target or condition＝A loose tool　Button or motion＝Grab　Result＝You are holding the tool.
Target or condition＝A held tool　Button or motion＝Drop　Result＝The tool leaves your hand. Release it above the tabletop to set it down.
Target or condition＝A held tool’s action　Button or motion＝Use　Result＝Activates the held tool’s prompt. The tables specify when to hold the button.
Target or condition＝A lever or world button　Button or motion＝Interact or press the UI button　Result＝Activates the targeted control.

■ Desktop

Target or condition＝A loose tool　Button or motion＝Aim at the tool, left-click, then release the button　Result＝You are holding the tool.
Target or condition＝A held tool　Button or motion＝Right-click　Result＝The tool leaves your hand. Release it above the tabletop to set it down.
Target or condition＝A held tool’s action　Button or motion＝Left-click　Result＝Activates the held tool’s prompt. The tables specify when to hold the button.
Target or condition＝A lever or world button　Button or motion＝Aim and left-click　Result＝Activates the targeted control.
Target or condition＝A held pickup　Button or motion＝Roll the mouse wheel to move it closer or farther away. I/K, J/L and U/O rotate it on three axes.　Result＝Adjusts the position and angle for placing a tool.
Target or condition＝A shaker body, powder or essence shaker, spoon, tongs, ice pick or muddler　Button or motion＝Hold the middle mouse button　Result＝Temporarily suspends the tool’s assisted motion while you position it.

VRChat keyboard and mouse controls（https://docs.vrchat.com/docs/keyboard-and-mouse）

■ Pour, spill and sip

■ VR

Target or condition＝Bottle on the shelf　Button or motion＝Grab the bottle　Result＝The bottle is in your hand.
Target or condition＝Hold a closed bottle or sealed can　Button or motion＝Press Use　Result＝Opens the cap or tab. Repeat to close a resealable bottle. A can stays open until returned.
Target or condition＝Hold a bottle, pitcher or open can above a glass　Button or motion＝Tilt the outlet towards the opening　Result＝Liquid enters the glass and the level rises. Missing the opening spills the stream.
Target or condition＝A pouring vessel　Button or motion＝Turn it upright　Result＝The stream stops.
Target or condition＝Hold a filled glass or an open can　Button or motion＝Bring the open rim to your mouth and tilt it towards you　Result＝Each sip reduces the amount left.
Target or condition＝A sealed carbonated can　Button or motion＝Shake, then press Use　Result＝Built-up foam can spray out as the tab opens.
Target or condition＝A straw and a filled glass　Button or motion＝Lower the tip into the drink and release　Result＝The straw stays in the vessel. Lower it if the tip sits above the liquid.
Target or condition＝A straw with its lower tip submerged　Button or motion＝Keep your mouth near its upper end　Result＝You sip gradually with the glass upright.
Target or condition＝An essence bottle or Love Potion over an open vessel　Button or motion＝Point the holes down over the vessel and shake once　Result＝Adds a small dose of flavoured liquid. Repeat the shake or click for another dose.
Target or condition＝A filled glass and another player's mouth　Button or motion＝Bring the open rim to their mouth and tilt the glass towards them　Result＝The other player can sip from the glass. A finite glass loses liquid.
Target or condition＝Vessels with a clink sound　Button or motion＝Tap the held vessel against another　Result＝The vessels clink. The pitch depends on the amount of liquid in the vessel.
Target or condition＝A spoon or straw standing in the receiving glass　Button or motion＝Tilt the bottle so the stream runs along the stick　Result＝A stream that runs along the stick mixes more gently and produces less foam.

■ Desktop

Target or condition＝Bottle on the shelf　Button or motion＝Aim at it, left-click, then release the button　Result＝You are holding the bottle. The next press operates it.
Target or condition＝Hold a closed bottle or sealed can　Button or motion＝Press E to open separately, or start drinking or pouring to open automatically　Result＝Opens the cap or tab. Repeat to close a resealable bottle. A can stays open until returned.
Target or condition＝Aim a bottle or pitcher at the opening until “pour” appears　Button or motion＝Hold left-click　Result＝Fills the glass. At the “spill” prompt the stream misses it.
Target or condition＝Aim a glass or can at another opening until the Q pour prompt appears　Button or motion＝Hold Q　Result＝Pours from a drink-first vessel into the targeted vessel.
Target or condition＝Finish pouring or correct a spill　Button or motion＝Release the left button or Q　Result＝Stops the flow so you can aim again.
Target or condition＝Hold a filled glass or an open can　Button or motion＝Left-click at “drink”　Result＝Each sip reduces the amount left.
Target or condition＝A pour-first pickup showing “Press Q to drink”　Button or motion＝Press Q　Result＝Takes a sip from that pickup.
Target or condition＝A straw and a filled glass　Button or motion＝Aim at the opening and press Q at the placement prompt　Result＝The straw stays in the vessel. Lower it if the tip sits above the liquid.
Target or condition＝A straw with its lower tip submerged　Button or motion＝Move your avatar’s head near the upper end　Result＝You sip gradually with the glass upright.
Target or condition＝An essence bottle or Love Potion over an open vessel　Button or motion＝Aim at the opening and left-click　Result＝Adds a small dose of flavoured liquid. Repeat the shake or click for another dose.
Target or condition＝Vessels with a clink sound　Button or motion＝Move the held vessel into contact with another　Result＝The vessels clink. The pitch depends on the amount of liquid in the vessel.
Target or condition＝A spoon or straw standing in the receiving glass　Button or motion＝Position the stick in the stream, aim the bottle at the opening and hold left-click　Result＝A stream that runs along the stick mixes more gently and produces less foam.

Beer bottles and pitchers can supply repeated pours. Every can loses liquid when you sip or pour. Once a can is empty, you can no longer drink or pour from it.

■ Use a tap, dispenser or champagne tower

The stock wall dispenser fills a held glass to 80% with sparkling water. To dispense 30 mL, set the glass under the spout and operate the lever with empty hands. The world author can change the drink and dose.

■ VR

Target or condition＝A wall dispenser and a held glass　Button or motion＝Move the opening directly below the spout　Result＝A fixed measure stops automatically after the preset dose. Fill mode fills the glass to 80%.
Target or condition＝A glass below a wall dispenser, with your hands free　Button or motion＝Interact with the dispenser　Result＝With no held receiver, the stock unit dispenses 30 mL and stops. Worlds can change the dose.
Target or condition＝A glass resting below a fixed tap　Button or motion＝Interact with the lever　Result＝The stock tap runs for five seconds. Operate the lever again to stop it early.
Target or condition＝A beer tap and a held glass　Button or motion＝Move the opening directly below the spout　Result＝The stock tap fills the glass to 80%.
Target or condition＝The top cup of a champagne tower　Button or motion＝Tilt the bottle over the cup　Result＝Once the top cup fills, the overflow runs into the tier below.

■ Desktop

Target or condition＝A wall dispenser and a held glass　Button or motion＝Hold the glass, aim at the spout and left-click　Result＝A fixed measure stops automatically after the preset dose. Fill mode fills the glass to 80%.
Target or condition＝A glass below a wall dispenser, with your hands free　Button or motion＝Left-click the dispenser　Result＝With no held receiver, the stock unit dispenses 30 mL and stops. Worlds can change the dose.
Target or condition＝A glass resting below a fixed tap　Button or motion＝Aim at the lever and left-click　Result＝The stock tap runs for five seconds. Operate the lever again to stop it early.
Target or condition＝A beer tap and a held glass　Button or motion＝Hold the glass, aim at the spout and left-click　Result＝The stock tap fills the glass to 80%.
Target or condition＝The top cup of a champagne tower　Button or motion＝Aim a bottle at the top opening and hold left-click　Result＝Once the top cup fills, the overflow runs into the tier below.

■ Measure a pour

For a recipe calling for whole egg, use five parts egg white to three parts yolk by volume. For 50 mL, pour 31.25 mL of egg white and 18.75 mL of yolk.

■ VR

Target or condition＝The two ends of a jigger　Button or motion＝Turn the desired end upwards and set it down　Result＝The upper cup is ready to measure. Each end holds its own contents.
Target or condition＝A bottle and a jigger standing on the counter　Button or motion＝Tilt the bottle, then straighten it when the level reaches the mark　Result＝The measured portion stays in the jigger. For clear liquid, read the wet boundary on the wall.
Target or condition＝A measured portion and a serving glass or shaker　Button or motion＝Pick up the jigger and tip it into the receiving vessel　Result＝Transfers the measured portion.

■ Desktop

Target or condition＝The two ends of a jigger　Button or motion＝Hold the jigger, press E to flip and right-click to set down　Result＝The upper cup is ready to measure. Each end holds its own contents.
Target or condition＝A bottle and a jigger standing on the counter　Button or motion＝Aim at the jigger and hold left-click. Release at the mark　Result＝The measured portion stays in the jigger. For clear liquid, read the wet boundary on the wall.
Target or condition＝A measured portion and a serving glass or shaker　Button or motion＝Hold the jigger, aim at the receiving opening and hold left-click at “pour”　Result＝Transfers the measured portion.

The two models pair 30 mL with 45 or 60 mL. Intermediate marks are 10 and 20 on the 30 mL end, 15 and 30 on the 45 mL end, and 15, 30 and 45 on the 60 mL end. The rim marks full capacity.

■ Stir layers or shake

■ VR

Target or condition＝A bar spoon or straw and an open glass　Button or motion＝Immerse the tip and trace circles along the inside wall　Result＝The boundaries between layers fade as colour and flavour mix.
Target or condition＝Leave the bar spoon in the vessel　Button or motion＝Release it inside the vessel　Result＝Leaves the spoon in the vessel. Stirring requires movement.
Target or condition＝The body and lid of a two-piece shaker　Button or motion＝Invert the lid, align the two openings and release　Result＝Joins the two pieces for shaking.
Target or condition＝A sealed shaker　Button or motion＝Shake by hand　Result＝Mixes the ingredients.
Target or condition＝Open a two-piece shaker　Button or motion＝Hold a piece in each hand and pull apart　Result＝Opens the wide mouth for pouring.
Target or condition＝The body, strainer and cap of a three-piece shaker　Button or motion＝Fill the open body, then fit the strainer and cap　Result＝Seals the assembly for shaking. Remove just the cap to open the narrow outlet.
Target or condition＝A three-piece shaker that needs more ingredients　Button or motion＝Grab the strainer, press Use and move it away from the body.　Result＝The wide opening accepts liquid and ice. A cap still attached to the strainer comes off with it.
Target or condition＝The cap or strainer of a three-piece shaker　Button or motion＝Grab the part and press Use. Release it at its seat to reattach it.　Result＝Removing the cap opens the narrow outlet. Removing the strainer opens the body for ingredients and ice.

■ Desktop

Target or condition＝A bar spoon or straw and an open glass　Button or motion＝Aim the tool at the opening and hold left-click　Result＝The boundaries between layers fade as colour and flavour mix.
Target or condition＝Leave the bar spoon in the vessel　Button or motion＝Press Q at the placement prompt　Result＝Leaves the spoon in the vessel. Stirring requires movement.
Target or condition＝The body and lid of a two-piece shaker　Button or motion＝Hold the body near its matching lid and press E at the lid prompt　Result＝Joins the two pieces for shaking.
Target or condition＝A sealed shaker　Button or motion＝Hold Q at the shake prompt. Release to stop　Result＝Mixes the ingredients.
Target or condition＝Open a two-piece shaker　Button or motion＝Hold the body and press E at the lid prompt　Result＝Opens the wide mouth for pouring.
Target or condition＝A three-piece body with its strainer fitted　Button or motion＝Hold the body near the matching cap and press E at the lid prompt　Result＝Toggles the cap. With the cap open, pour through the strainer’s neck.
Target or condition＝Rotate the shaker body manually　Button or motion＝Hold the middle mouse button and move the mouse　Result＝Manual rotation suspends assisted pouring and shaking.
Target or condition＝A closed three-piece shaker that needs more ingredients　Button or motion＝Hold the body, press E to open the cap, then put the body down. Left-click to pick up the strainer, release the button, then click again and move the strainer away.　Result＝The wide opening is exposed so you can add liquid and ice.

■ Strain pulp and retain ice or fruit

■ VR

Target or condition＝Cocktail strainer and pouring vessel　Button or motion＝Seat the perforated plate in the opening and release　Result＝When you pour, ice and fruit stay behind and pulp is filtered out.
Target or condition＝Tea strainer and receiving glass　Button or motion＝Release the basket at the rim or hold it above the opening while pouring　Result＝Liquid passing through the mesh loses pulp and some of its thickness.
Target or condition＝A tea or cocktail strainer seated on a vessel　Button or motion＝Pick up the handle and lift it away.　Result＝The strainer detaches and can be moved to another vessel.

■ Desktop

Target or condition＝Cocktail strainer and pouring vessel　Button or motion＝Aim the strainer at the opening and left-click at the attachment prompt　Result＝When you pour, ice and fruit stay behind and pulp is filtered out.
Target or condition＝Tea strainer and receiving glass　Button or motion＝Aim the tea strainer at the open glass and left-click to attach　Result＝Liquid passing through the mesh loses pulp and some of its thickness.
Target or condition＝A tea or cocktail strainer seated on a vessel　Button or motion＝Aim at the handle and left-click to pick it up.　Result＝The strainer detaches and can be moved to another vessel.

■ Add, shave and melt ice

■ VR

Target or condition＝Point the ice tongs at round ice, a cube or crushed ice　Button or motion＝Touch the ice with the tips and press Use　Result＝The tongs grip a piece.
Target or condition＝Loaded tongs and a glass　Button or motion＝Move the tips into the glass and press Use again　Result＝Places the ice in the vessel. It floats in liquid and travels with the glass.
Target or condition＝A piece of ice held directly　Button or motion＝Release inside the vessel　Result＝Places the ice directly into the vessel.
Target or condition＝An ice pick and a piece of ice　Button or motion＝Strike with the prongs or touch and press Use　Result＝Each hit reduces the diameter by 1%, down to the minimum size.
Target or condition＝A glass with floating ice or fruit and a receiving vessel　Button or motion＝Remove any strainer and tilt the glass over the receiving opening　Result＝Ice or fruit that fits through both openings can travel with the liquid.

■ Desktop

Target or condition＝Point the ice tongs at round ice, a cube or crushed ice　Button or motion＝Aim at the ice and left-click　Result＝The tongs grip a piece.
Target or condition＝Loaded tongs and a glass　Button or motion＝Aim at the opening and left-click at “add ice”　Result＝Places the ice in the vessel. It floats in liquid and travels with the glass.
Target or condition＝A piece of ice held directly　Button or motion＝Aim the placement marker inside the vessel and left-click　Result＝Places the ice directly into the vessel.
Target or condition＝An ice pick and a piece of ice　Button or motion＝Aim the diamond at the ice and left-click　Result＝Each hit reduces the diameter by 1%, down to the minimum size.
Target or condition＝A glass with floating ice or fruit and a receiving vessel　Button or motion＝Remove any strainer, aim at the opening and hold Q at the pour prompt　Result＝Ice or fruit that fits through both openings can travel with the liquid.

Ice melts in drinks warmer than 4 °C. The meltwater joins the drink and cools it.

■ Garnish, muddle and eat

■ VR

Target or condition＝Fruit or mint and garnish tweezers　Button or motion＝Touch the garnish with the tips and press Use　Result＝Grips the garnish. Loose garnishes can also be picked up by hand.
Target or condition＝Garnish held in the tweezers and a glass　Button or motion＝Press Use inside the vessel or at a compatible rim　Result＝Places it inside or attaches it to the rim. A rim garnish moves with the glass.
Target or condition＝A garnish held directly　Button or motion＝Release at the desired placement　Result＝Places the garnish at the selected position.
Target or condition＝Fruit or mint in a vessel and a muddler　Button or motion＝Press the ingredient against the bottom or inner wall　Result＝The targeted ingredient turns into juice or mint liquid.
Target or condition＝An edible garnish in your hand　Button or motion＝Bring it to your mouth　Result＝Leaves the garnish’s taste in your mouth. The eaten item returns after its configured delay.
Target or condition＝Fruit on the rim of a held glass　Button or motion＝Bring the garnish to your mouth or another player’s mouth.　Result＝The fruit disappears from the rim. The person who ate it tastes it.
Target or condition＝Fruit or mint inside a vessel and a muddler　Button or motion＝Touch the ingredient with the flat end and press Use.　Result＝The ingredient disappears and its juice or mint liquid is added to the vessel.

■ Desktop

Target or condition＝Fruit or mint and garnish tweezers　Button or motion＝Aim at the garnish and left-click　Result＝Grips the garnish. Loose garnishes can also be picked up by hand.
Target or condition＝Garnish held in the tweezers and a glass　Button or motion＝Aim at the circle inside or the diamond at the rim, then left-click　Result＝Places it inside or attaches it to the rim. A rim garnish moves with the glass.
Target or condition＝A garnish held directly　Button or motion＝Aim at the inside or rim marker and left-click　Result＝Places the garnish at the selected position.
Target or condition＝Fruit or mint in a vessel and a muddler　Button or motion＝Aim the diamond at the ingredient and left-click at “crush”　Result＝The targeted ingredient turns into juice or mint liquid.
Target or condition＝An edible garnish in your hand　Button or motion＝Aim away from placement targets and hold left-click　Result＝Leaves the garnish’s taste in your mouth. The eaten item returns after its configured delay.
Target or condition＝Fruit another player is holding or serving on the rim of a held glass　Button or motion＝Move your avatar’s mouth to the fruit.　Result＝You can eat the fruit directly and taste it.

■ Sprinkle powder or coat a rim

When you sip a drink decorated with a pattern spray, you take in some of the pattern and its flavour. The pattern disappears when you finish the top layer. On a rim garnish, the spray coats the upward-facing part that extends into the glass.

Powder on the rim is visible as grains where the glass touched the dish. Sprinkling adds powder to the drink. Dipping a coated rim into liquid transfers the dissolved portion’s flavour to the liquid.

■ VR

Target or condition＝A salt, sugar, cocoa, cinnamon or nutmeg shaker　Button or motion＝Point the holes down and shake over the receiving vessel　Result＝Adds powder to the vessel. Each desktop sprinkle adds 0.5 mL.
Target or condition＝Stop or switch vessels　Button or motion＝Stop shaking　Result＝Stops dispensing powder.
Target or condition＝An eligible empty glass and a dish filled with salt or sugar. For sugar, empty the dish and refill from IGP_PowderShakerSugar　Button or motion＝Invert the glass and roll its rim through the powder　Result＝Coats the part of the rim that touches the powder. The taste sensor can read the coating.
Target or condition＝A coated rim　Button or motion＝Touch the coated side to your mouth　Result＝Powder is consumed where the rim meets the mouth. Salt tastes salty and sugar tastes sweet. Untouched areas keep their coating.
Target or condition＝A straw in a rimmed glass　Button or motion＝Submerge the lower tip and bring your mouth near the upper end　Result＝Drinking through the straw lowers the liquid level and leaves the rim coating in place.
Target or condition＝A world with a pattern spray　Button or motion＝Point the held nozzle at a compatible surface within 40 cm and press Use　Result＝The spray emits a mist and sound, and applies its pattern to the vessel.

■ Desktop

Target or condition＝A salt, sugar, cocoa, cinnamon or nutmeg shaker　Button or motion＝Aim at the opening and left-click once or hold to repeat　Result＝Adds powder to the vessel. Each desktop sprinkle adds 0.5 mL.
Target or condition＝Stop or switch vessels　Button or motion＝Release the left button and aim again　Result＝Stops dispensing powder.
Target or condition＝An eligible empty glass and a dish filled with salt or sugar　Button or motion＝Aim the empty glass at the dish. Left-click to coat or hold to roll　Result＝Coats the part of the rim that touches the powder. The taste sensor can read the coating.
Target or condition＝A coated rim　Button or motion＝Hold the glass and left-click at “drink”　Result＝Powder is consumed where the rim meets the mouth. Salt tastes salty and sugar tastes sweet. Untouched areas keep their coating.
Target or condition＝A straw in a rimmed glass　Button or motion＝Submerge the lower tip and bring your mouth near the upper end　Result＝Drinking through the straw lowers the liquid level and leaves the rim coating in place.
Target or condition＝A world with a pattern spray　Button or motion＝Hold the spray, aim its nozzle at a compatible surface within 40 cm and left-click　Result＝The spray emits a mist and sound, and applies its pattern to the vessel.

■ Taste a sample or inspect a flavour

In LIVE mode, a gold dot shows you where the probe hits the drink or rim. The dot disappears when you switch to HOLD, put the sensor down or sample your mouth.

■ VR

Target or condition＝A bar spoon and an exposed liquid surface　Button or motion＝Dip the bowl, lift it and transfer the droplet to the back of your free hand　Result＝Takes a sample from near the surface without reducing the drink volume.
Target or condition＝The hand carrying the sample　Button or motion＝Bring the back of that hand to your mouth　Result＝Displays the sample’s taste and aroma.
Target or condition＝The probe on the taste sensor　Button or motion＝Move the probe towards a liquid layer, the rim or your own mouth　Result＝Reads the layer’s flavour, aroma and temperature, the coating on the rim, or the taste left in your mouth. A dash means no reading.
Target or condition＝A live sensor reading　Button or motion＝Press Use　Result＝Switches to HOLD to freeze the reading. Repeat to return to LIVE.
Target or condition＝Powder in a container　Button or motion＝Hold the sensor and point its tip at the powder.　Result＝The display reads POWDER and shows its taste and aroma.
Target or condition＝An open vessel containing a drink　Button or motion＝Bring the opening to your mouth and keep it at a non-pouring angle for a moment　Result＝An aroma effect appears without consuming liquid.

■ Desktop

Target or condition＝Aim a bar spoon at a drink with its lid or strainer removed　Button or motion＝Press E at the taste prompt　Result＝Displays surface taste and aroma without reducing the drink volume.
Target or condition＝The probe on the taste sensor　Button or motion＝Position the held probe at the sample point　Result＝Reads the layer’s flavour, aroma and temperature, the coating on the rim, or the taste left in your mouth. A dash means no reading.
Target or condition＝A live sensor reading　Button or motion＝Left-click　Result＝Switches to HOLD to freeze the reading. Repeat to return to LIVE.
Target or condition＝Powder in a container　Button or motion＝Hold the sensor and aim its tip at the powder.　Result＝The display reads POWDER and shows its taste and aroma.

■ Warm, cool or ignite a drink

■ VR

Target or condition＝A compatible filled vessel and a temperature plate　Button or motion＝Release the vessel on the plate　Result＝Warms towards 60 °C or cools towards 4 °C. Sample the same layer with the sensor to compare temperatures.
Target or condition＝A burner and an exposed drink surface　Button or motion＝Hold Use and bring the tip to the surface　Result＝Produces a flame at the tip. A surface layer of at least 20% alcohol can ignite.
Target or condition＝A lit burner　Button or motion＝Release Use　Result＝Extinguishes the burner. A lit drink consumes surface alcohol and goes out at 10%.
Target or condition＝A lit drink with a closable lid　Button or motion＝Close the lid　Result＝Extinguishes the drink.
Target or condition＝A filled glass or a closed beer can　Button or motion＝Hold Use and direct the burner flame at the side of the container.　Result＝The drink warms up. Check its temperature with the taste sensor.
Target or condition＝A virtual flame on a drink　Button or motion＝Touch the surface flame with an empty avatar hand or fingertip　Result＝The flame goes out and the drink stops burning.

■ Desktop

Target or condition＝A compatible filled vessel and a temperature plate　Button or motion＝Right-click to set the vessel on the plate　Result＝Warms towards 60 °C or cools towards 4 °C. Sample the same layer with the sensor to compare temperatures.
Target or condition＝A burner and an exposed drink surface　Button or motion＝Hold left-click and bring the tip to the surface　Result＝Produces a flame at the tip. A surface layer of at least 20% alcohol can ignite.
Target or condition＝A lit burner　Button or motion＝Release the left button　Result＝Extinguishes the burner. A lit drink consumes surface alcohol and goes out at 10%.
Target or condition＝A lit drink with a closable lid　Button or motion＝Press E to open separately, or start drinking or pouring to open automatically　Result＝Extinguishes the drink.
Target or condition＝A filled glass or a closed beer can　Button or motion＝Hold the left mouse button with the burner aimed at the side of the container.　Result＝The drink warms up. Check its temperature with the taste sensor.

■ Look up recipes and bring ingredients

■ VR

Target or condition＝The left page of the recipe book　Button or motion＝Point to a name or ingredient tab and select an entry　Result＝Filters the list by name or ingredients. The selected recipe’s amounts and method appear on the right.
Target or condition＝The book’s search field, ingredient filters and page controls　Button or motion＝Enter text or press a page control　Result＝Changes the results. Clear filters, page through matches or select an alternative recipe.
Target or condition＝Bring Ingredients on the selected recipe　Button or motion＝Press the book button　Result＝Free stock and tools move to the nearby mat. A dotted line marks items in use. A message identifies missing stock.
Target or condition＝The edge grip of a movable mat　Button or motion＝Grab and lift the grip　Result＝Carries eligible items resting on the mat. The stock mat is fixed.
Target or condition＝Open recipe book and a blank drink card　Button or motion＝Hold the book and the card in separate hands. Press Use with the hand holding the book.　Result＝The recipe on the open page is copied to the card in your other hand.

■ Desktop

Target or condition＝The left page of the recipe book　Button or motion＝Set the book down and left-click a tab or result　Result＝Filters the list by name or ingredients. The selected recipe’s amounts and method appear on the right.
Target or condition＝The book’s search field, ingredient filters and page controls　Button or motion＝Enter text or left-click a control　Result＝Changes the results. Clear filters, page through matches or select an alternative recipe.
Target or condition＝Bring Ingredients on the selected recipe　Button or motion＝Left-click the button on the resting book　Result＝Free stock and tools move to the nearby mat. A dotted line marks items in use. A message identifies missing stock.
Target or condition＝The edge grip of a movable mat　Button or motion＝Left-click the grip and carry the mat　Result＝Carries eligible items resting on the mat. The stock mat is fixed.

When the author enters Play Mode or builds the world, the book lists the recipes that can be made with the ingredients in the scene. Each garnish needs the quantity the recipe calls for, and shaken recipes need a shaker. Fruit and a pestle can supply juice. The book shows how to prepare it. Recipes that require a blender are omitted. If no recipe can be made, the book displays “No recipes can be made in this world”. You can browse available recipes without a mat.

A shake can call a shaker and jigger. A stir can call a bar spoon. Stock already on the mat stays there. If the mat is out of reach, the book looks for a tabletop in front of you.

■ Identify, record or reproduce a drink

■ VR

Target or condition＝A filled serving glass that supports a nameplate　Button or motion＝Stand the glass upright and release　Result＝Shows the cocktail name and stars at its base when the proportions and garnish match a recipe. Otherwise the display stays blank.
Target or condition＝A blank card and a filled vessel　Button or motion＝Touch the card to the vessel and press Use　Result＝Records the drink on the card.
Target or condition＝A blank card and the recipe book　Button or motion＝Touch the card to the open book and press Use　Result＝Copies the displayed recipe to the card.
Target or condition＝A recorded card’s mode switch　Button or motion＝Hold the card away from the glass, look at it and flip it over　Result＝Switches between Make and Reproduce. Authored read-only cards also support these modes.
Target or condition＝A card in Make mode and an eligible empty glass　Button or motion＝Touch the card to the glass and press Use　Result＝Makes the saved drink. The result reports limitations such as capacity or stock. Use an open glass free of liquid and rim coating.
Target or condition＝A card in Reproduce mode and a glass　Button or motion＝Touch the target glass and press Use　Result＝Starts or ends reproduction. As you add ingredients yourself, the display below the hints shows how far you are from the target and which flavours are missing.
Target or condition＝The card’s drink password　Button or motion＝Press the button on the back　Result＝Shows a recorded drink as text. A writable blank card can import this text.
Target or condition＝The password text field　Button or motion＝Use Copy or Paste on the VRChat keyboard. Press the import button to load　Result＝A valid string loads the drink onto the blank card for making or reproducing. An incomplete string shows an error.
Target or condition＝Your own avatar with the drink Contact Sender and a blank card　Button or motion＝Choose the drink in the avatar menu and bring the held card to the sender　Result＝The card shows reception progress and stores the selected drink. Read-only and recorded cards keep their contents.
Target or condition＝A glass in Reproduce mode and a card with the same drink　Button or motion＝Touch the card to the glass and press Use.　Result＝Reproduction ends. The ingredients already added stay in the glass.

■ Desktop

Target or condition＝A filled serving glass that supports a nameplate　Button or motion＝Stand the glass upright and right-click to set it down　Result＝Shows the cocktail name and stars at its base when the proportions and garnish match a recipe. Otherwise the display stays blank.
Target or condition＝A blank card and a filled vessel　Button or motion＝Hold the card, aim at the vessel and left-click　Result＝Records the drink on the card.
Target or condition＝A blank card and the recipe book　Button or motion＝Aim the card at the book and left-click　Result＝Copies the displayed recipe to the card.
Target or condition＝A recorded card’s mode switch　Button or motion＝Hold the card and press Q　Result＝Switches between Make and Reproduce. Authored read-only cards also support these modes.
Target or condition＝A card in Make mode and an eligible empty glass　Button or motion＝Aim at the empty glass and left-click　Result＝Makes the saved drink. The result reports limitations such as capacity or stock. Use an open glass free of liquid and rim coating.
Target or condition＝A card in Reproduce mode and a glass　Button or motion＝Aim at the glass and left-click　Result＝Starts or ends reproduction. As you add ingredients yourself, the display below the hints shows how far you are from the target and which flavours are missing.
Target or condition＝The card’s drink password　Button or motion＝Hold the card and press E　Result＝Shows a recorded drink as text. A writable blank card can import this text.
Target or condition＝The password text field　Button or motion＝Copy with Ctrl+C or paste with Ctrl+V. Click the import button to load　Result＝A valid string loads the drink onto the blank card for making or reproducing. An incomplete string shows an error.
Target or condition＝Your own avatar with the drink Contact Sender and a blank card　Button or motion＝Select the drink in the avatar menu and bring the sender and held card into contact　Result＝The card shows reception progress and stores the selected drink. Read-only and recorded cards keep their contents.
Target or condition＝A glass in Reproduce mode and a card with the same drink　Button or motion＝Hold the card, aim at the glass and left-click. If the highlight moves to another glass, check the highlight and click again.　Result＝Reproduction ends in the selected glass. Its contents stay in place.

■ Toss and catch

■ VR

Target or condition＝A flair-enabled vessel, such as a glass, bottle, can or shaker　Button or motion＝Toss upwards and twist the wrist as you release　Result＝The pickup spins. A higher or cross-body toss can be caught with the other hand.
Target or condition＝The returning pickup　Button or motion＝Grab it on its path and pour towards a nearby glass　Result＝The pour can receive up to 30 degrees of aim assistance after a flair catch. Setting the pickup down ends the sequence.
Target or condition＝A compatible vessel on a supported countertop　Button or motion＝Keep the vessel upright and release it with a sideways motion along the surface　Result＝The vessel slides across the counter and can be caught.
Target or condition＝A flair-enabled vessel　Button or motion＝Release with a quick wrist spin for a low flip, or toss upwards more strongly for a cross throw　Result＝A low spin stays near the releasing hand. A high toss arcs to the other side of your body.

■ Desktop

Target or condition＝Throw a held pickup　Button or motion＝Use VRChat’s standard right-click + hold F throw control　Result＝Throws the held pickup.
Target or condition＝A pickup within reach　Button or motion＝Aim at the pickup and left-click　Result＝Catches the pickup.

■ Clear the mat, use a bin or return an item

■ VR

Target or condition＝Put Away on the recipe book　Button or motion＝Press the button　Result＝Returns items from that call to their original shelves. Held items stay in their player’s hand.
Target or condition＝Stock and tools resting on the mat　Button or motion＝Press the mat’s return button　Result＝Returns eligible items whoever called them and displays the count. A returned shaker’s contents reset too.
Target or condition＝A used can or card at a bin opening　Button or motion＝Release at the opening or throw it in　Result＝The item returns home after the effect. Even a partly used can returns sealed. A writable card clears. An authored card restores its original drink.
Target or condition＝A pickup with timed return enabled　Button or motion＝Move it and release it on the table　Result＝A warning begins roughly 12 seconds before return. Eligible items travel via the nearest bin, or directly home if there is no bin.
Target or condition＝A pickup showing its return warning　Button or motion＝Grab　Result＝Cancels the warning so you can keep using the pickup.
Target or condition＝A vessel configured for upside-down return　Button or motion＝Move it from home, invert it and release　Result＝Starts the return warning.
Target or condition＝The tower or whole-display return button on IGP_ALLInOne　Button or motion＝Interact with the button　Result＝Starts return warnings for that group. Pick up an item during its warning to keep using it.
Target or condition＝Top glass of the supplied champagne tower　Button or motion＝Hold it for more than half a second, turn it upside down and release it clear of any supporting surface.　Result＝Eligible tower glasses show a return warning and go back to their places in the tower.
Target or condition＝A can flying towards a bin　Button or motion＝Grab it along its flight path before it reaches the bin.　Result＝Catching it cancels the return and preserves the tab and contents. The final part of the flight cannot be caught.

■ Desktop

Target or condition＝Put Away on the recipe book　Button or motion＝Left-click the button　Result＝Returns items from that call to their original shelves. Held items stay in their player’s hand.
Target or condition＝Stock and tools resting on the mat　Button or motion＝Left-click the mat’s return button　Result＝Returns eligible items whoever called them and displays the count. A returned shaker’s contents reset too.
Target or condition＝A used can or card at a bin opening　Button or motion＝Carry it to the opening and right-click to drop　Result＝The item returns home after the effect. Even a partly used can returns sealed. A writable card clears. An authored card restores its original drink.
Target or condition＝A pickup with timed return enabled　Button or motion＝Move it, then right-click to set it down　Result＝A warning begins roughly 12 seconds before return. Eligible items travel via the nearest bin, or directly home if there is no bin.
Target or condition＝A pickup showing its return warning　Button or motion＝Aim at the item and left-click　Result＝Cancels the warning so you can keep using the pickup.
Target or condition＝A vessel configured for upside-down return　Button or motion＝Move it away from home, turn it upside down and right-click to drop　Result＝Starts the return warning.
Target or condition＝The tower or whole-display return button on IGP_ALLInOne　Button or motion＝Left-click the button　Result＝Starts return warnings for that group. Pick up an item during its warning to keep using it.
Target or condition＝A can in flight towards a bin　Button or motion＝Aim at the can within reach and left-click before it reaches the opening.　Result＝Catching it cancels the return. The can cannot be picked up just before it lands.

The world sets the delay. When the near-owner extension is enabled, remaining close to the item and facing it can postpone the warning.

【04】 プレハブ仕様

以下のプレハブ名は、Unity の Project ウィンドウにある Assets/IriseGourmetPrefabs/Prefab/ からの相対パスです。拡張子は .prefab です。IGP_ALLInOne だけは一つ上のフォルダーにあります。初めて設置する方は標準の設置手順を参照してください。

■ 作業台と片付け

■ 天板の接地面

机の見た目を作るメッシュとは別に、缶やグラスの底を支える当たり判定が必要です。まず Hierarchy で机を選び、Irise > ワールド配置 > テーブルコライダー自動設定を開きます。配膳面の高さを選んで設定し、シーンを保存します。Play で空のグラスを天板の中央・端・継ぎ目で手放し、底が天板と同じ高さで止まることを確認します。

手動で置くときは、天板と一緒に動く子にし、上面の高さと外周を合わせます。四角い机なら Box Collider の Is Trigger をオフにした接地面も使えます。器の接地判定は Default または PickupNoEnvironment レイヤーが対象です。

器を正立させて面の近くで放すと底が面にそろい、飲み口側の接地判定もある器は逆さに置けます。デスクトップで反転したジガーは Environment の天板にも置けます。

■ レシピ本

Extras/　IGP_RecipeBook

レシピ本は、開いたページを読める高さに置きます。材料を呼び出すには、瓶・ピッチャー・飾り・道具を棚に置き、手の届く天板にバーマットを敷きます。本と材料とマットは自動で関連付けられます。

Play 開始時またはビルド時に、シーンの材料で作れるレシピが本に載ります。飾りは処方に必要な個数を置き、シェイクする処方にはシェーカーも置きます。果物とペストルがあれば、その果汁を使う処方と搾り方も載ります。ブレンダーを使う処方は掲載されません。 本だけを置いた場合、掲載件数は0件です。

左ページで名前を入力するか、索引や材料から候補を選びます。右ページには材料名、分量、調製方法、飾り、収録されている別処方などが表示されます。出典は紙面に収まる場合に読めます。誰かが別のレシピを開いても、自分の閲覧ページは切り替わりません。

材料を呼ぶ を押すと、棚の材料がマットに並びます。シェイクするレシピではシェーカーとジガー、ステアや層を重ねるレシピではバースプーンも呼び出せます。一度に呼び出せる材料と道具は合わせて最大12点です。同じ材料が複数ある場合は、使われていない近くの品が選ばれます。使用中の品には位置を示す目印と点線が出ます。片付ける を押すと、その本から呼んだ品が棚に戻ります。

たとえば スクリュードライバー の設置確認には、棚にウォッカ瓶・オレンジジュースのピッチャー・バースプーンを置きます。ページにウォッカ45 mL、オレンジジュース105 mLと表示され、呼んだ材料と道具がマットに届けば設置完了です。表示中の処方は、白紙のドリンクカードにも写せます。

「材料」で材料名を選ぶと、その組み合わせをすべて含む処方に絞れます。左ページの「名前」に候補数が出るので、そこを選ぶと該当するカクテル名が並びます。材料をもう一度選ぶと、その条件だけを外せます。「条件をクリア」で一覧に戻れます。名前の検索欄は日本語名・英語名のどちらも受け付けます。

材料や道具はワールドに置いた実物なので、呼ぶとほかの人にも移動が見えます。同じ本から別の処方を呼ぶと、引き続き使う品は残り、今回使わない品は棚へ戻ります。手に持っている品はその人の手元に残ります。使用中の品を示す点線は呼んだ本人に最長20秒間見えます。使用中・未配置の通知は、それぞれ該当する品が1種類なら名前、複数なら件数を表示します。

VR

ページ・ボタン＝レシピ本の左ページ　操作方法＝名前・材料のタブや候補を指して選ぶ　表示・呼び出し結果＝名前・材料で候補を探せる。選んだレシピの分量と作り方が右ページに出る。
ページ・ボタン＝本の検索欄・材料フィルター・ページ送り　操作方法＝検索語を入力、または画面の項目を押す　表示・呼び出し結果＝検索条件が変わる。解除で絞り込みを戻し、前後のページや別処方を選べる。
ページ・ボタン＝選んだレシピの「材料を呼ぶ」　操作方法＝本のボタンを押す　表示・呼び出し結果＝空いている実物の材料と道具が近くのマットに届く。使用中の品は点線、未配置の品はメッセージで分かる。
ページ・ボタン＝開いたレシピ本と白紙のドリンクカード　操作方法＝本とカードを別々の手で持ち、本を持つ手で Use　表示・呼び出し結果＝表示中の処方がもう片方の手のカードに写る。

デスクトップ

ページ・ボタン＝レシピ本の左ページ　操作方法＝本を机に置き、タブや候補を左クリック　表示・呼び出し結果＝名前・材料で候補を探せる。選んだレシピの分量と作り方が右ページに出る。
ページ・ボタン＝本の検索欄・材料フィルター・ページ送り　操作方法＝検索語を入力、または項目を左クリック　表示・呼び出し結果＝検索条件が変わる。解除で絞り込みを戻し、前後のページや別処方を選べる。
ページ・ボタン＝選んだレシピの「材料を呼ぶ」　操作方法＝置いた本のボタンを左クリック　表示・呼び出し結果＝空いている実物の材料と道具が近くのマットに届く。使用中の品は点線、未配置の品はメッセージで分かる。

■ バーマット

CocktailTools/　IGP_BarMat

標準サイズは幅60 cm、奥行き30 cmです。コライダーを設定した机に水平に置き、マット上を空けます。レシピ本はプレイヤーからの水平距離が身長の0.8倍以内にある最寄りのマットへ、材料・道具の実物を運びます。マットが複数あっても本との手動の関連付けは不要です。

近くにマットがないときは、正面にあるほぼ水平な天板を探します。足元より0.2 m以上高く、Default（0）、Environment（11）、PickupNoEnvironment（14）のいずれかにある非トリガーの面が対象です。テーブルコライダー自動設定で作った天板も使えます。「近くに置く所がありません」と出たら、机の前に立って呼び直します。

片付けボタンは誰が呼んだ品でも、マット上の対象物を元の場所・初期状態へ戻し、片付けた個数を表示します。シェーカーの中身も戻るので、調製中の飲み物を残したいときはシェーカーをマットから移します。

マットは標準で固定です。IGP_SetBar と IGP_ALLInOne には、固定のマットと持って運べるマットが1枚ずつ入っています。BarMatGrip > プレイヤーが移動できるをオンにすると、端の取っ手が有効になります。取っ手で持ち上げると、載っていた対応の器・飾りも一緒に運べます。人が手に持っている品は各人の手元に残ります。IGP_SetBar は本とマット入り、IGP_SetHome は本入りです。

移動できるマットは、取っ手を放すと水平に戻ります。すぐ下に対応する平らな面があればそこに着地します。運んでいる途中でも、ほかの人がマット上の器や飾りを取れます。マットを空にして「片付け」を押すと「マットの上に片付ける物はありません」と表示します。

VR

マットの状態＝マット上の材料や道具　操作方法＝マットの片付けボタンを押す　片付けの結果＝誰が呼んだ品でも、対象物を返して個数を表示する。シェーカーの中身も初期状態に戻る。

デスクトップ

マットの状態＝マット上の材料や道具　操作方法＝マットの片付けボタンを左クリック　片付けの結果＝誰が呼んだ品でも、対象物を返して個数を表示する。シェーカーの中身も初期状態に戻る。

移動を有効にしたマット

環境＝VR　操作＝端の取っ手を Grab して持ち上げる。　結果＝対応する器や飾りが載ったまま移動する。
環境＝デスクトップ　操作＝取っ手を左クリックして移動し、右クリックで置く。　結果＝対応する器や飾りをまとめて運べる。

■ ゴミ箱

Cans/　IGP_TrashBoxPlastic · IGP_TrashBoxSteel · IGP_TrashBoxWood

樹脂、金属、木の箱は外観違いです。投入口を手の届く高さに置き、上を空けます。缶やカードとは自動で関連付けられるため、棚と箱の組を手で指定する必要はありません。

缶を投入口で放すか、投げ入れると回収され、演出の後に最初に配置した棚へ未開封の状態で戻ります。飲み残しがあっても回収できます。書き込み用カードは白紙、作者が用意したカードは設定済みの内容に戻ります。

自動返却で箱を経由する設定の品は最寄りの箱へ向かいます。箱がない場合は直接戻ります。Irise > シーン配置物の管理 > リスポーン設定で品ごとに有効・無効、待ち時間、持ち主が近い間の延長を設定できます。標準の単品缶は60秒です。返却予告は待ち時間の最後の約12秒で、予告中につかむと中断できます。

飛んでくる缶は、投入口に届く少し前まで途中でつかめます。つかむと回収が中断され、缶の開封状態と飲み残しが保たれます。箱の中心に近い位置で手放した缶は、その場で回収演出に移ります。

VR

対象・条件＝ゴミ箱の投入口と使用済みの缶・カード　操作方法＝投入口で手放すか投げ入れる　回収時の動作＝演出後に元の位置へ戻る。飲み残した缶も未開封に戻る。書き込み用カードは白紙、作者カードは設定済みの内容に戻る。
対象・条件＝自動返却が有効な道具　操作方法＝移動した道具を机で手放す　回収時の動作＝設定時間の終盤に約12秒の予告が出る。対応する品は最寄りの箱を経由し、箱がなければ直接戻る。
対象・条件＝返却予告中の道具　操作方法＝Grab　回収時の動作＝予告が中断し、道具を使い続けられる。
対象・条件＝ゴミ箱へ飛んでいる缶　操作方法＝投入口に着く前に、軌道上で Grab　回収時の動作＝回収を中断し、開封状態と残量を保った缶を受け取る。投入口の直前ではつかめない。

デスクトップ

対象・条件＝ゴミ箱の投入口と使用済みの缶・カード　操作方法＝缶やカードを口まで運び、右クリックで放す　回収時の動作＝演出後に元の位置へ戻る。飲み残した缶も未開封に戻る。書き込み用カードは白紙、作者カードは設定済みの内容に戻る。
対象・条件＝自動返却が有効な道具　操作方法＝移動した道具を右クリックで置く　回収時の動作＝設定時間の終盤に約12秒の予告が出る。対応する品は最寄りの箱を経由し、箱がなければ直接戻る。
対象・条件＝返却予告中の道具　操作方法＝道具を狙って左クリック　回収時の動作＝予告が中断し、道具を使い続けられる。
対象・条件＝ゴミ箱へ飛んでいる缶　操作方法＝手の届く位置に来た缶を狙い、投入口に着く前に左クリック　回収時の動作＝回収を中断して受け取る。投入口の直前ではつかめない。

■ 缶の開封・残量・回収

フォルダーは Cans/ です。

全9種とも、開封した缶から直接飲んだり、グラスに注いだりできます。飲んだ分・注いだ分だけ残量が減り、空になると止まります。ビール缶4種は容量350 mL、初期量320 mLです。開けたビール缶には、空いた分だけ別の飲み物を注ぎ足せます。

使い終えた缶が戻る場所に未開封の缶を配置します。開けたプルタブはその場では閉じ直せません。ゴミ箱に入れるか自動返却を待つと、元の棚に初期量の未開封缶が戻ります。

VR

容器の状態＝閉じた瓶・未開封の缶を持つ　操作方法＝Use を押す　栓・泡・残量の変化＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
容器の状態＝瓶・ピッチャー・開いた缶　操作方法＝グラスの口の上で注ぎ口を傾ける　栓・泡・残量の変化＝液がグラスに入り、液面が上がる。注ぎ口がグラスの口から外れると、液がこぼれる。
容器の状態＝飲み物の入ったグラス・開封した缶を持つ　操作方法＝開いた飲み口を自分の口元で手前へ傾ける　栓・泡・残量の変化＝飲んだ分だけ残量が減る。
容器の状態＝未開封の炭酸缶　操作方法＝振ってから Use で開ける　栓・泡・残量の変化＝泡が十分にたまっていると開封時に噴き出す。

デスクトップ

容器の状態＝閉じた瓶・未開封の缶を持つ　操作方法＝開封だけなら E。飲む・注ぐ操作でも自動で開く　栓・泡・残量の変化＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
容器の状態＝飲む操作が優先されるグラス・缶　操作方法＝別の器の口を狙い、「Q 長押しで注ぐ」が出たら Q を長押しする　栓・泡・残量の変化＝手に持ったグラスや缶から、狙った器に液が入る。
容器の状態＝飲み物の入ったグラス・開封した缶を持つ　操作方法＝「飲む」の表示で左クリック　栓・泡・残量の変化＝飲んだ分だけ残量が減る。

中身とプレハブ名＝ドライビール　IGP_CanBeerDry　初期温度＝0 °C　アルコール度数＝5.5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で炭酸が最も強く、苦味は最も弱い
中身とプレハブ名＝IPA　IGP_CanBeerIPA　初期温度＝0 °C　アルコール度数＝6.5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種でホップの香りと苦味が最も強い
中身とプレハブ名＝黒ビール　IGP_CanBeerKuro　初期温度＝0 °C　アルコール度数＝8%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で麦芽の香りが最も強く、炭酸は最も弱い
中身とプレハブ名＝生ビール　IGP_CanBeerNama　初期温度＝0 °C　アルコール度数＝5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ホップと麦芽の香りが同じ強さ
中身とプレハブ名＝コーラ　IGP_CanCola　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝スパイス、カフェイン、炭酸
中身とプレハブ名＝エナジードリンク　IGP_CanEnergyDrink　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝パイナップル、さくらんぼ、カフェイン、炭酸
中身とプレハブ名＝ジンジャーエール　IGP_CanGingerAle　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝しょうが、炭酸
中身とプレハブ名＝炭酸水　IGP_CanSparklingWater　初期温度＝10 °C　アルコール度数＝0%　香味・成分の特徴＝炭酸

■ リスポーンの設定と予告

缶や器が戻る位置はシーンに最初に置いた位置です。Unity の Irise > シーン配置物の管理 > リスポーン設定 で名前または Hierarchy の場所を絞り、対象の行で有効・無効、待ち時間（秒）、持ち主が近い間の延長を選びます。まとめて適用すると、表示中の対象すべてにこの3項目が書き込まれます。

初期設定の対象＝単品の缶、IGP_SetHome・IGP_SetIzakaya・IGP_SetGathering の自動返却対象　棚へ戻るまで＝60秒
初期設定の対象＝IGP_SetBar・IGP_SetCafe・IGP_SetParty の自動返却対象　棚へ戻るまで＝1800秒（30分）

缶を別の机に置き、持ち主がその場を離れると、待ち時間の最後の約12秒に予告が出ます。予告中につかむと返却を中断できます。ゴミ箱に直接入れたときはこの待ち時間を待たずに回収されます。逆さでの返却・返却ボタンの操作

逆さ返却が有効な器をすぐに取り落としても、予告は始まりません。初期位置から動かし、0.5秒を超えて持った後、最初の姿勢から上下をほぼ反転させて空中で放すと予告が始まります。机に載せた場合は通常の待ち時間が適用されます。「持ち主が近い間は延長」は、持ち主の頭からの距離がアバターの目の高さのおよそ1.1倍以内で、かつ顔の前方にその品がある場合に働きます。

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

表の容量は満杯までの液量です。平らな天板に底を合わせ、飲み口の上に瓶を傾けられる空間を空けます。飲み物を注ぐと液面が上がり、別の器に注ぐか口に運ぶと減ります。異なる材料を重ねると上層・中層・下層に色の違いが見え、スプーンでかき混ぜると境目がなじみます。対応する器では氷や果物を中に入れ、飾りを縁に掛けられます。浅皿も液体を受けられます。

注いだ液体は密度の小さい順に上から並びます。色の異なる材料を加えても、性質が近いと同じ層に入ります。すでに上・中・下の層があるときは、密度が最も近い層と混ざります。静かに置いても境目は時間とともになじみ、注ぐときは上の層から順に出ます。

炭酸のある液体は、注いだり振ったりした後も少し遅れて泡が盛り上がります。縁を超えた泡はこぼれ、時間がたつとしぼみます。グラスを動かすと液面が揺れ、器同士を当てると波紋が出ます。乾杯の音は、中身が多いほど低くなります。

表にあるグラス10種と白い浅皿には、縁に粉を付けたり、液面に模様を付けたり、カードに記録した飲み物を再現したりできます。氷や果物を液と一緒に移せるのは、注ぐ器と受ける器の両方の口を通る大きさのものです。注ぐ器にストレーナーを付けるか、受ける器で茶こしを通すと、氷や果物は注いだ側に残ります。

表面の模様は開いた器に重ねられます。模様を4個重ねた後にさらに付けると、最初の模様が消えます。飲むたびに模様とその味を最上層の液と一緒に取り込み、最上層を飲み切ると模様が消えます。

開いた器の飲み口を口元に近づけ、液が流れてこない向きで待つと、飲み物を減らさずに香りの演出を見られます。香る範囲は温度によって変わります。

フレアに対応する器は、軽く放ると手元で回転し、高く放ると体の反対側へ弧を描きます。キャッチできずに落ちた器は接地面で起き上がり、着地面が見つからなければ初期位置へ戻ります。

VR

対象・条件＝氷や果物の浮いたグラスと空いた器　操作方法＝こし器を外し、受ける器の口に向けてグラスを傾ける　操作結果＝両方の口を通る氷や果物が液と一緒に移る。
対象・条件＝開いた器と自分の口元　操作方法＝飲み口を口元に運び、液がこぼれない角度でしばらく保つ　操作結果＝香りの演出が出る。液が流れ出さなければ飲み物は減らない。
対象・条件＝フレア対応の器　操作方法＝その場で手首を素早く回して放す。反対の手へ渡すには上向きに高く放る　操作結果＝低い回転と体の反対側への投げ渡しを使い分けられる。

デスクトップ

対象・条件＝氷や果物の浮いたグラスと空いた器　操作方法＝こし器を外し、受ける器を狙って「Q 長押しで注ぐ」で Q を長押し　操作結果＝両方の口を通る氷や果物が液と一緒に移る。

■ シャンパンタワー

Glasses/　IGP_ChampagneTower

五段のタワーでは上から順に、各段にグラスが1個、4個、9個、16個、25個あります。水平な台に底を合わせ、最上段より上に瓶の口を運べる高さを確保します。頂上に注いだ飲み物が満杯になると下の器に流れ、順に液面が上がります。別の大きさで組むときは Irise > ワールド配置 > シャンパンタワー で元のグラスと段数を選びます。

タワーに並んだグラスも手に取れます。β1に同梱のタワーでは、頂上のグラスで逆さ返却の予告が始まると、ほかの返却可能なグラスにも予告が伝わります。タワーのグラスはゴミ箱を経由せず元の段に戻ります。別のタワーを作る場合は「シャンパンタワー」で段数を1〜10段から選びます。横幅と段の高さはグラスから自動測定でき、それぞれ個別に手入力もできます。シーン上のグラスをコピー元にすると、そのグラスが頂上に残ります。

VR

対象のグラス＝シャンパンタワー最上段の杯　操作方法＝瓶の口を合わせて傾ける　タワーの動作＝頂上の杯が満ちると、あふれた液が下の段へ流れる。
対象のグラス＝配布タワーの頂上のグラス　操作方法＝持ち上げて0.5秒を超えてから、机やほかの面に載せず、逆さにして空中で手放す　タワーの動作＝タワーの返却可能なグラスに予告が出て、元の段に戻る。

デスクトップ

対象のグラス＝シャンパンタワー最上段の杯　操作方法＝瓶で杯の口を狙い、左クリック長押し　タワーの動作＝頂上の杯が満ちると、あふれた液が下の段へ流れる。

■ 瓶とピッチャー

瓶・ピッチャーは棚の定位置から何度でも使える材料です。通常の瓶は傾けて注ぎ、エッセンス瓶はひと振りずつ出します。下の表の温度・度数・香味は初期値です。

VR

容器の状態＝閉じた瓶・未開封の缶を持つ　操作方法＝Use を押す　栓と液の状態＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
容器の状態＝瓶・ピッチャー・開いた缶　操作方法＝グラスの口の上で注ぎ口を傾ける　栓と液の状態＝液がグラスに入り、液面が上がる。注ぎ口がグラスの口から外れると、液がこぼれる。
容器の状態＝注いでいる器　操作方法＝傾けた器を起こす　栓と液の状態＝液の流れが止まる。

デスクトップ

容器の状態＝閉じた瓶・未開封の缶を持つ　操作方法＝開封だけなら E。飲む・注ぐ操作でも自動で開く　栓と液の状態＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
容器の状態＝瓶・ピッチャーでグラスの口を狙い「注ぐ」と表示されたとき　操作方法＝左クリックを長押しする　栓と液の状態＝グラスに液が入る。「こぼす」のまま押すと、液はグラスの外にこぼれる。
容器の状態＝注ぎ終える、または「こぼす」が出たとき　操作方法＝押している左ボタンまたは Q を離す　栓と液の状態＝注ぐ動作が止まり、別の開口部を狙い直せる。

■ ビール・ワイン

フォルダーは DrinkSupply/BeerBottle/ と DrinkSupply/WineBottle/ です。

ビール4種とシードル、赤ワイン、スパークリングワイン、梅酒、日本酒の供給瓶です。瓶を持ち、閉じた栓を開けてから、瓶口をグラスの開口部の上へ運びます。傾けて注いでも供給は尽きません。泡の出る飲み物は注ぎ方によって泡立ちが変わります。

中身とプレハブ名＝ドライビール　IGP_BottleBeerDry　初期温度＝0 °C　アルコール度数＝5.5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で炭酸が最も強く、苦味は最も弱い
中身とプレハブ名＝IPA　IGP_BottleBeerIPA　初期温度＝0 °C　アルコール度数＝6.5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種でホップの香りと苦味が最も強い
中身とプレハブ名＝黒ビール　IGP_BottleBeerKuro　初期温度＝0 °C　アルコール度数＝8%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で麦芽の香りが最も強く、炭酸は最も弱い
中身とプレハブ名＝生ビール　IGP_BottleBeerNama　初期温度＝0 °C　アルコール度数＝5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ホップと麦芽の香りが同じ強さ
中身とプレハブ名＝シードル　IGP_BottleCidre　初期温度＝20 °C　アルコール度数＝5.5%　香味・成分の特徴＝りんご、炭酸
中身とプレハブ名＝赤ワイン　IGP_BottleRedWine　初期温度＝17 °C　アルコール度数＝12.5%　香味・成分の特徴＝ブドウ、ミックスベリー、樽
中身とプレハブ名＝スパークリングワイン　IGP_BottleSparklingWine　初期温度＝5 °C　アルコール度数＝12%　香味・成分の特徴＝ブドウ、炭酸
中身とプレハブ名＝梅酒　IGP_BottleUmeshu　初期温度＝20 °C　アルコール度数＝14%　香味・成分の特徴＝アーモンド
中身とプレハブ名＝日本酒　IGP_BottleSake　初期温度＝15 °C　アルコール度数＝15%　香味・成分の特徴＝米

■ 蒸留酒

フォルダーは DrinkSupply/SpiritBottle/ です。

アブサン、ブランデー、ジン、テキーラ、ウォッカ、ウイスキー、ホワイトラムの供給瓶です。注ぎ口は初めから開いており、傾けてジガーやグラスに注げます。ジガーに量ってから移せば、受ける器へ加えた分量が分かります。

中身とプレハブ名＝アブサン　IGP_BottleAbsinthe　初期温度＝20 °C　アルコール度数＝65%　香味・成分の特徴＝ニガヨモギ、スパイス
中身とプレハブ名＝ブランデー　IGP_BottleBrandy　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝ブドウ
中身とプレハブ名＝ジン　IGP_BottleGin　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝ジュニパー
中身とプレハブ名＝テキーラ　IGP_BottleTequila　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝アガベ
中身とプレハブ名＝ウォッカ　IGP_BottleVodka　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝アルコール。基本味には苦味と甘味を含む
中身とプレハブ名＝ウイスキー　IGP_BottleWhiskey　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝樽
中身とプレハブ名＝ホワイトラム　IGP_BottleWhiteRum　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝サトウキビ

■ リキュール

フォルダーは DrinkSupply/LiqueurBottle/ です。

材料に色と香味を加える供給瓶です。瓶名の Blue はブルーキュラソー、Green はメロン、Red はビター系の赤いリキュールを表します。棚に置いた実物を本から呼び出し、ジガーやグラスで受けられます。

中身とプレハブ名＝ベリーリキュール　IGP_BottleBerryLiqueur　初期温度＝20 °C　アルコール度数＝17%　香味・成分の特徴＝ミックスベリー
中身とプレハブ名＝ビターアペリティフ　IGP_BottleBitterAperitif　初期温度＝20 °C　アルコール度数＝25%　香味・成分の特徴＝オレンジ
中身とプレハブ名＝コーヒーリキュール　IGP_BottleCoffeeLiqueur　初期温度＝20 °C　アルコール度数＝20%　香味・成分の特徴＝コーヒー、カフェイン
中身とプレハブ名＝クリームリキュール　IGP_BottleCreamLiqueur　初期温度＝8 °C　アルコール度数＝17%　香味・成分の特徴＝ミルク、ココア
中身とプレハブ名＝ファレルナム　IGP_BottleFalernum　初期温度＝20 °C　アルコール度数＝11%　香味・成分の特徴＝ライムピール、アーモンド、しょうが、スパイス
中身とプレハブ名＝ハーブリキュール　IGP_BottleHerbalLiqueur　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝ハーブ
中身とプレハブ名＝ブルーキュラソー　IGP_BottleLiqueurBlue　初期温度＝0 °C　アルコール度数＝21%　香味・成分の特徴＝オレンジ
中身とプレハブ名＝メロンリキュール　IGP_BottleLiqueurGreen　初期温度＝0 °C　アルコール度数＝25%　香味・成分の特徴＝メロン
中身とプレハブ名＝赤いビターリキュール　IGP_BottleLiqueurRed　初期温度＝0 °C　アルコール度数＝20%　香味・成分の特徴＝コリアンダー、キャラウェイシード
中身とプレハブ名＝ライチリキュール　IGP_BottleLycheeLiqueur　初期温度＝20 °C　アルコール度数＝18%　香味・成分の特徴＝ライチ
中身とプレハブ名＝マラスキーノリキュール　IGP_BottleMaraschinoLiqueur　初期温度＝20 °C　アルコール度数＝30%　香味・成分の特徴＝さくらんぼ、アーモンド
中身とプレハブ名＝オレンジリキュール　IGP_BottleOrangeLiqueur　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝オレンジ
中身とプレハブ名＝ピーチリキュール　IGP_BottlePeachLiqueur　初期温度＝20 °C　アルコール度数＝18%　香味・成分の特徴＝桃

■ ベルモット

フォルダーは DrinkSupply/LiqueurBottle/ です。

ベルモットの辛口・甘口は、それぞれ別の材料としてレシピ本から呼び出せます。中身は尽きず、注ぐごとに受ける器へその材料の色・香味が加わります。

中身とプレハブ名＝ドライベルモット　IGP_BottleDryVermouth　初期温度＝5 °C　アルコール度数＝18%　香味・成分の特徴＝ニガヨモギ
中身とプレハブ名＝スイートベルモット　IGP_BottleSweetVermouth　初期温度＝5 °C　アルコール度数＝16%　香味・成分の特徴＝ニガヨモギ

■ 割り材・果汁

フォルダーは DrinkSupply/JuiceBottle/・DrinkSupply/LiqueurBottle/・DrinkSupply/SmallBottle/ です。

サイダーとジンジャーエールは炭酸、果汁は各果実の香味を加える供給瓶です。レモン・ライム果汁は酸味のある液体です。ピールのエッセンスは果皮の香りを少しずつ加える別の道具です。

中身とプレハブ名＝りんごジュース　IGP_BottleAppleJuice　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝りんご
中身とプレハブ名＝クランベリージュース　IGP_BottleCranberryJuice　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝クランベリー
中身とプレハブ名＝ジンジャーエール　IGP_BottleGingerAle　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝しょうが、炭酸
中身とプレハブ名＝レモン果汁　IGP_BottleLemonJuice　初期温度＝25 °C　アルコール度数＝0%　香味・成分の特徴＝レモン
中身とプレハブ名＝ライム果汁　IGP_BottleLimeJuice　初期温度＝5 °C　アルコール度数＝0%　香味・成分の特徴＝ライム
中身とプレハブ名＝パイナップルジュース　IGP_BottlePineappleJuice　初期温度＝5 °C　アルコール度数＝0%　香味・成分の特徴＝パイナップル
中身とプレハブ名＝トマトジュース　IGP_BottleTomatoJuice　初期温度＝10 °C　アルコール度数＝0%　香味・成分の特徴＝トマト

■ ビターズ・シロップ

フォルダーは DrinkSupply/SmallBottle/ です。

香り・苦味を加えるビターズと、甘味を加えるシロップです。グレナデンはザクロ、オルジャーはアーモンドの材料として収録しています。エッセンスの振り出し容器とは操作が異なり、瓶を傾けてジガーやグラスへ注げます。

中身とプレハブ名＝アロマチックビターズ　IGP_BottleAromaticBitters　初期温度＝20 °C　アルコール度数＝45%　香味・成分の特徴＝スパイス
中身とプレハブ名＝オレンジビターズ　IGP_BottleOrangeBitters　初期温度＝20 °C　アルコール度数＝45%　香味・成分の特徴＝オレンジピール
中身とプレハブ名＝グレナデンシロップ　IGP_BottleGrenadine　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝ザクロ
中身とプレハブ名＝はちみつシロップ　IGP_BottleHoneySyrup　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝はちみつ
中身とプレハブ名＝オルジャーシロップ　IGP_BottleOrgeat　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝アーモンド
中身とプレハブ名＝パッションフルーツシロップ　IGP_BottlePassionFruitSyrup　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝パッションフルーツ
中身とプレハブ名＝ラズベリーシロップ　IGP_BottleRaspberrySyrup　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝ミックスベリー
中身とプレハブ名＝シュガーシロップ　IGP_BottleSimpleSyrup　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝砂糖の甘味

■ 香りを加える瓶

フォルダーは DrinkSupply/EssenceBottle/ です。

果皮・花・スパイスの香りやラブポーションの効果を少量ずつ加える振り出し瓶です。液体のエッセンスはクリックするたびに振り出せます。

VR

瓶と器＝エッセンス瓶・ラブポーションと開いた器　操作方法＝瓶の穴を下に向け、器の上でひと振りする　加わる香味＝香味液が少量入る。振るたびに追加できる。

デスクトップ

瓶と器＝エッセンス瓶・ラブポーションと開いた器　操作方法＝器の口を狙って左クリックする　加わる香味＝香味液が少量入る。クリックするたびに追加できる。

中身とプレハブ名＝シトラスピールエッセンス　IGP_BottleCitrusPeelEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝シトラスピール
中身とプレハブ名＝フラワーエッセンス　IGP_BottleFlowerEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝花
中身とプレハブ名＝バラのエッセンス　IGP_BottleRoseEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝バラ
中身とプレハブ名＝スパイスのエッセンス　IGP_BottleSpiceEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝スパイス
中身とプレハブ名＝ラブポーション　IGP_BottleLovePotion　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝ラブ

■ ワインの瓶モデル

フォルダーは _Parts/GeneratedBottles/ です。

白ワインと赤ワインを繰り返し供給できる完成品です。閉じた栓を開け、ワイングラスなどの開口部で受けます。外観だけを配置する果汁瓶・エッセンス瓶のモデルとは異なり、棚から手に取って使用できます。

中身とプレハブ名＝白ワイン　IGP_WhiteWineBottle　初期温度＝10 °C　アルコール度数＝12.5%　香味・成分の特徴＝ブドウ、りんご
中身とプレハブ名＝赤ワイン　IGP_WineBottle　初期温度＝17 °C　アルコール度数＝12.5%　香味・成分の特徴＝ブドウ、ミックスベリー、樽

■ エッセンス・果汁の瓶モデル

_Parts/GeneratedBottles/　IGP_EssenceBottle · IGP_FruitsJuiceBottle

外観を作るためのモデルです。成分や操作を含む供給瓶をシーンに置くには、材料名の付いた完成品（例：IGP_BottleLemonJuice、IGP_BottleRoseEssence）を選びます。

■ ピッチャー

フォルダーは DrinkSupply/Pitcher/ です。

口が初めから開いた供給用ピッチャーです。注ぎ口のある側に傾けてグラスやジガーへ注ぎ、起こすと止まります。液体の供給は尽きません。レシピで全卵を使うときは、指定量を卵白5：卵黄3に分けます。全卵50 mLなら、卵白31.25 mLと卵黄18.75 mLです。

中身とプレハブ名＝紅茶　IGP_PitcherBlackTea　初期温度＝60 °C　アルコール度数＝0%　香味・成分の特徴＝紅茶
中身とプレハブ名＝ココナッツミルク　IGP_PitcherCoconutMilk　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝ココナッツ
中身とプレハブ名＝コーヒー　IGP_PitcherCoffee　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝コーヒー、カフェイン
中身とプレハブ名＝クリーム　IGP_PitcherCream　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝ミルク
中身とプレハブ名＝卵白　IGP_PitcherEggWhite　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝卵
中身とプレハブ名＝卵黄　IGP_PitcherEggYolk　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝卵
中身とプレハブ名＝しょうが汁　IGP_PitcherGingerJuice　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝しょうが
中身とプレハブ名＝緑茶　IGP_PitcherGreenTea　初期温度＝60 °C　アルコール度数＝0%　香味・成分の特徴＝緑茶
中身とプレハブ名＝烏龍茶　IGP_PitcherOolongTea　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝紅茶、香ばしさ、カフェイン
中身とプレハブ名＝麦茶　IGP_PitcherBarleyTea　初期温度＝10 °C　アルコール度数＝0%　香味・成分の特徴＝麦芽
中身とプレハブ名＝牛乳　IGP_PitcherMilk　初期温度＝10 °C　アルコール度数＝0%　香味・成分の特徴＝ミルク
中身とプレハブ名＝オレンジジュース　IGP_PitcherOrangeJuice　初期温度＝10 °C　アルコール度数＝0%　香味・成分の特徴＝オレンジ
中身とプレハブ名＝炭酸水　IGP_PitcherSparklingWater　初期温度＝10 °C　アルコール度数＝0%　香味・成分の特徴＝炭酸
中身とプレハブ名＝ホットコーヒー　IGP_PitcherHotCoffee　初期温度＝80 °C　アルコール度数＝0%　香味・成分の特徴＝コーヒー、カフェイン
中身とプレハブ名＝ホットミルク　IGP_PitcherHotMilk　初期温度＝60 °C　アルコール度数＝0%　香味・成分の特徴＝ミルク
中身とプレハブ名＝全卵　IGP_PitcherWholeEgg　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝卵

緑茶の急須 DrinkSupply/TeaSet/IGP_KyusuGreenTea の中身は、緑茶のピッチャーと同じです。

■ ディスペンサー

■ ビアタップ

Dispensers/　IGP_BeerTap · IGP_BeerBarrelTap

卓上のサーバーと樽型のサーバーはどちらも、単品の初期設定では生ビールを出します。注ぎ口の下にグラスが入る高さで固定します。何も持たずにレバーを操作すると約5秒流れ、流れている間にもう一度操作すると止まります。標準設定では、手持ちのグラスの開口部を注ぎ口の真下に入れると器の8割まで注いで自動停止します。セット内で供給する飲み物は、単品と異なる場合があります。

器の8割まで注ぐ場合、VR では注ぎ終わるまで器を流れの真下に保ちます。デスクトップでは受ける器を持ってレバーをクリックすると、持った器に直接注がれます。ジガーを持つ場合は上向きのカップが対象です。IGP_SetBar の卓上タップは炭酸水、IGP_SetParty の樽付きタップと IGP_SetIzakaya・IGP_SetGathering の卓上タップは生ビールです。

VR

グラスの位置＝固定タップの注ぎ口の下にグラスを置く　操作方法＝レバーを Interact　注ぐ量・時間＝標準で5秒間流れる。途中で同じレバーを操作すると止まる。
グラスの位置＝ビアタップと手に持ったグラス　操作方法＝器の口を注ぎ口の真下へ入れる　注ぐ量・時間＝標準設定では器の8割まで注ぐ。

デスクトップ

グラスの位置＝固定タップの注ぎ口の下にグラスを置く　操作方法＝レバーを狙って左クリック　注ぐ量・時間＝標準で5秒間流れる。途中で同じレバーを操作すると止まる。
グラスの位置＝ビアタップと手に持ったグラス　操作方法＝グラスを持って注ぎ口を狙い、左クリック　注ぐ量・時間＝標準設定では器の8割まで注ぐ。

■ 壁付けディスペンサー

Dispensers/　IGP_LiquorDispenser

単品の壁付けディスペンサーには炭酸水が入っています。グラスを手に持って受けるとグラスの8割まで注ぎます。グラスを注ぎ口の下に置き、手ぶらでレバーを操作すると30 mLで止まります。

Irise > ワールド配置 > ディスペンサーで中身・定量を選べます。「8割まで」に設定すると、手持ちの対応グラスの8割まで注ぎます。設置時は壁または天井に固定し、使うグラスを注ぎ口の下へ差し込める高さにします。

定量を選ぶと、器の空き容量にかかわらず指定量を吐出します。どちらの設定でも2秒以内に注ぎ終わります。「8割まで」の設定では、手持ちの器にすでに8割入っていると注ぎ口の接触では作動しません。器を手に持たずレバーを押したときは、「8割まで」の装置も登録された定量を出します。IGP_SetGathering のソフトドリンク用はこの場合30 mLです。

配置ツールでは壁付けと天井吊りを選び、各台の中身、吐出量、列の順を設定できます。シーンビューで単独の装置は設置面をクリックし、複数の装置は列の両端をドラッグします。天井吊りでは床から注ぎ口までの高さも指定できます。配置済みの装置を選ぶと、中身・吐出量の変更、左右の入れ替え、列への追加ができます。

VR

グラスの持ち方＝壁付けディスペンサーと手に持ったグラス　操作方法＝器の口を注ぎ口の真下へ入れる　注がれる量＝定量設定では指定した分量を注いで自動停止。「8割まで」の設定ではグラスの8割まで注ぐ。
グラスの持ち方＝注ぎ口の下にグラスを置き、手に器を持っていないとき　操作方法＝ディスペンサーを Interact　注がれる量＝単品の初期設定では30 mLで止まる。注ぐ量はワールドの設定によって変わる。

デスクトップ

グラスの持ち方＝壁付けディスペンサーと手に持ったグラス　操作方法＝グラスを持って注ぎ口を狙い、左クリック　注がれる量＝定量設定では指定した分量を注いで自動停止。「8割まで」の設定ではグラスの8割まで注ぐ。
グラスの持ち方＝注ぎ口の下にグラスを置き、手に器を持っていないとき　操作方法＝ディスペンサーを左クリックする　注がれる量＝単品の初期設定では30 mLで止まる。注ぐ量はワールドの設定によって変わる。

■ 氷とガーニッシュ

■ 丸氷のバケツ

CocktailTools/Ice/　IGP_IceBucketRound

丸氷の直径は5.8 cmで、バケツには丸氷が13個入っています。広口のグラスなら氷をそのまま入れられます。氷が通らないときは口の広い器を選ぶか、アイスピックで削って小さくできます。グラスの中では液に浮き、飲み物が4 °Cより温かいと徐々に溶け、溶けた水が飲み物に加わります。

氷を削ると破片が飛びます。削る前に比べた直径はひと突きごとに1%ずつ小さくなり、元の氷の体積の10%まで削れます。これより小さくするには温かい飲み物の中で溶かします。

■ 角氷・クラッシュアイス・空のバケツ

CocktailTools/Ice/　IGP_IceBucketCube · IGP_IceBucketCrushed · IGP_IceBucketEmpty

角氷のバケツには氷が13個、クラッシュアイスのバケツにはトングで取れる氷が16すくい分入っています。氷を手やアイストングで移すと、受けたグラスでは液面が上がり、氷が占めた分だけ飲み物の入る空間が減ります。クラッシュアイスが多いと、飲み物を揺らしたときの動きも鈍くなります。空のバケツには氷が入っていないため、別のバケツから移した氷をまとめるのに使えます。

クラッシュアイスは細かい氷のひとまとまりとして移せます。口の狭いグラスにも入れられ、中では器の内側に合わせた形に広がります。液に対してクラッシュアイスが多いほど、揺れが収まりやすくなります。

■ アイストング

CocktailTools/Ice/　IGP_IceTongs

丸氷、角氷、クラッシュアイスをバケツからグラスへ移せます。つかんだ氷はトングの先に付いてきます。

トングで運べるのは、ひとつかみのクラッシュアイスか、丸氷・角氷のいずれか1個です。対象から離れたところで空のトングを使うと、先端だけが閉じて開きます。VRでは、氷を挟んだままグラスから離れた場所で Use を押すと、そこで氷を放します。

VR

氷と器＝丸氷・角氷・クラッシュアイスにトングの先を向ける　操作方法＝氷に先端を当てて Use　氷の移動＝トングが氷をつかむ。
氷と器＝氷をつかんだトングとグラス　操作方法＝先端を器の中に入れ、もう一度 Use　氷の移動＝氷が器に入る。液に浮き、器を運ぶと一緒に動く。

デスクトップ

氷と器＝丸氷・角氷・クラッシュアイスにトングの先を向ける　操作方法＝氷を狙って左クリック　氷の移動＝トングが氷をつかむ。
氷と器＝氷をつかんだトングとグラス　操作方法＝グラスの口を狙い「氷を入れる」で左クリック　氷の移動＝氷が器に入る。液に浮き、器を運ぶと一緒に動く。

■ アイスピック

CocktailTools/Ice/　IGP_IcePick

氷の直径を少しずつ削る道具です。ひと突きごとにその時点の直径が1%減り、最小サイズに達すると削れなくなります。

削るたびに氷のかけらが飛んで、手元の氷が小さくなります。ピックで削れる下限は元の体積の10%です。飲み物の中ではさらに溶けます。氷が元の位置にリスポーンすると、配置時の大きさに戻ります。

VR

対象の氷＝アイスピックと氷　操作方法＝爪で突く、または先端を当てて Use　氷の大きさ＝突くたびに直径が1%ずつ小さくなる。最小サイズに達すると止まる。

デスクトップ

対象の氷＝アイスピックと氷　操作方法＝氷にひし形を合わせて左クリック　氷の大きさ＝突くたびに直径が1%ずつ小さくなる。最小サイズに達すると止まる。

■ 果物のトレー

Garnish/Trays/　IGP_FruitTrayCherry · IGP_FruitTrayLemonHalfSlice · IGP_FruitTrayLemonSlice · IGP_FruitTrayLimeHalfSlice · IGP_FruitTrayLimeSlice · IGP_FruitTrayMintSprig · IGP_FruitTrayOrangeHalfSlice · IGP_FruitTrayOrangeSlice · IGP_FruitTrayPineappleSlice · IGP_FruitTrayPinkGrapefruitHalfSlice · IGP_FruitTrayPinkGrapefruitSlice · IGP_FruitTrayStrawberry · IGP_FruitTrayStrawberryHalf

単体で置くと空のトレーです。作成ツールでトレーに並べる果物の初期個数は10個で、1〜200個の範囲で選べます。最初から果物を並べておくには Irise > ワールド配置 > 果物のバット で果物の種類・個数・大きさ・並べ方を選び、バットを作って配置を押します。果物の山、リング、らせんなどを選ぶとトレー上の配置が変わります。来場者は果物を個別に取り出し、手やピンセットでグラスへ移せます。

トレーを水平に置いて果物を手放すと、その場所と傾きが保たれます。輪切りを立て掛けたままトレーを持ち運べます。果汁を受けたりペストルでつぶしたりするには、素材をグラスやシェーカー本体に移します。果物入りトレーがリスポーンすると、机に置いた果物や別のトレーに移した果物は元の並びに戻ります。手やピンセットで持っている果物、グラスの中や縁にある果物はそのまま使えます。

■ 果物とミント

Garnish/　IGP_Cherry · IGP_LemonHalfSlice · IGP_LemonSlice · IGP_LimeHalfSlice · IGP_LimeSlice · IGP_MintSprig · IGP_OrangeHalfSlice · IGP_OrangeSlice · IGP_PineappleSlice · IGP_PinkGrapefruitHalfSlice · IGP_PinkGrapefruitSlice · IGP_Strawberry · IGP_StrawberryHalf

Slice は輪切り、HalfSlice は半月形、IGP_StrawberryHalf は半分のいちごです。手やピンセットでグラスの中へ放すか、縁の目印に合わせると飾りとして付き、グラスと一緒に移動します。器の中でペストルを押し付けると、対応する果物は果汁、ミントはミント液に変わります。食用の飾りを持って口に運ぶと姿が消えて味が口に残り、設定時間が経つと戻ります。

手に持った果物や、持ち上げたグラスの縁に付けた果物を、ほかの人の口元に運ぶこともできます。食べた人の口に素材の味が残り、素材は標準で5秒後に元の位置に戻ります。デスクトップで自分が持つグラスの飾りを食べるには、果物を縁から取って手に持ちます。

VR

飾りの位置＝手で持った飾り　操作方法＝取り付けたい位置で放す　飾りと味の変化＝狙った位置に飾りが付く。
飾りの位置＝手で持った食用の果物　操作方法＝果物を自分の口に運ぶ　飾りと味の変化＝食べた素材の味が口に残る。素材は設定時間後に戻る。
飾りの位置＝持ち上げたグラスの縁に付けた果物　操作方法＝グラスを動かし、飾りを自分または相手の口元に当てる　飾りと味の変化＝縁から果物が消え、食べた人の口に味が残る。

デスクトップ

飾りの位置＝手で持った飾り　操作方法＝器内または縁の目印に合わせて左クリック　飾りと味の変化＝狙った位置に飾りが付く。
飾りの位置＝手で持った食用の果物　操作方法＝置き先の目印がない所で左クリック長押し　飾りと味の変化＝食べた素材の味が口に残る。素材は設定時間後に戻る。
飾りの位置＝ほかの人が手に持つ果物、またはその人が持つグラスの縁の果物　操作方法＝アバターの口を果物に近づける　飾りと味の変化＝果物を受け取る操作をせずに食べられ、口に味が残る。

標準サイズの素材をペストルでつぶしたときに加わる液量

素材＝レモン・ライム　形と果汁・ミント液の量＝輪切り20 mL、半月切り10 mL
素材＝オレンジ　形と果汁・ミント液の量＝輪切り60 mL、半月切り30 mL
素材＝ピンクグレープフルーツ　形と果汁・ミント液の量＝輪切り40 mL、半月切り20 mL
素材＝いちご　形と果汁・ミント液の量＝丸ごと15 mL、半分8 mL
素材＝チェリー、パイナップル、ミント　形と果汁・ミント液の量＝チェリー10 mL、パイナップル15 mL、ミント5 mL

配置ツールで素材のサイズを変えると、体積に合わせて得られる量も変わります。

■ ソフトクリームとアイス

Garnish/　IGP_SoftServe · IGP_VanillaIceCream

ソフトクリームとバニラアイスは手に取れる食用の飾りです。グラスに載せると液面に浮き、皿にも飾れます。自分で持って口に運ぶと食べられ、甘味が残ります。デスクトップでは置き先の目印が出ていない所で左クリックを長押しします。

グラスに入れるとソフトクリームもバニラアイスも液面に浮きます。ペストルで押しても形を保ちます。食べると姿が消え、標準で5秒後に元の位置へ戻ります。

VR

対象＝手で持った飾り　操作方法＝取り付けたい位置で放す　アイスが付く位置＝狙った位置に飾りが付く。

デスクトップ

対象＝手で持った飾り　操作方法＝器内または縁の目印に合わせて左クリック　アイスが付く位置＝狙った位置に飾りが付く。

■ 飾りの表示モデル

_Parts/Garnish/　IGP_Cherry_Visual · IGP_LemonHalfSlice_Visual · IGP_LemonSlice_Visual · IGP_MintSprig_Visual · IGP_OrangeHalfSlice_Visual · IGP_OrangeSlice_Visual · IGP_PineappleSlice_Visual · IGP_PinkGrapefruitHalfSlice_Visual · IGP_PinkGrapefruitSlice_Visual · IGP_SoftServe_Visual · IGP_StrawberryHalf_Visual · IGP_Strawberry_Visual · IGP_VanillaIceCream_Visual

名前の末尾が _Visual のファイルは、形と色だけを表示する部品です。手に取る、食べる、グラスに取り付ける動作を使う場合は、同じ素材名で _Visual の付かないプレハブを配置します。

■ 調製・仕上げの道具

■ ジガー

CocktailTools/　IGP_Jigger30_60 · IGP_Jigger30_45

上下が独立した計量カップです。標準の IGP_Jigger30_60 は30 mL側と60 mL側、IGP_Jigger30_45 は30 mL側と45 mL側を備えます。内側の目盛りは、30 mL側が10・20 mL、45 mL側が15・30 mL、60 mL側が15・30・45 mLです。縁まで入れるとその側の容量になります。使う側が上を向くように置き、液面が目盛りに達したら注ぐのを止め、ジガーを傾けてグラスやシェーカーへ移します。デスクトップではジガーを持って E を押すと上下を反転できます。

VR

ジガーの状態＝ジガーの大小のカップ　操作方法＝使いたい側を上にして置く　計量・注ぎ分けの結果＝上を向いたカップで量れる。上下のカップの中身は独立している。
ジガーの状態＝机に立てたジガーと瓶　操作方法＝瓶を傾け、液面が目盛りに達したら起こす　計量・注ぎ分けの結果＝必要な量がジガーに残る。透明な液は内壁の濡れた境目で読む。
ジガーの状態＝量り終えたジガーとグラス・シェーカー　操作方法＝ジガーを持って受ける器へ傾ける　計量・注ぎ分けの結果＝量った液が受ける器へ移る。

デスクトップ

ジガーの状態＝ジガーの大小のカップ　操作方法＝ジガーを持って E で上下反転し、右クリックで置く　計量・注ぎ分けの結果＝上を向いたカップで量れる。上下のカップの中身は独立している。
ジガーの状態＝机に立てたジガーと瓶　操作方法＝ジガーの口を狙い、左クリック長押し。目盛りで離す　計量・注ぎ分けの結果＝必要な量がジガーに残る。透明な液は内壁の濡れた境目で読む。
ジガーの状態＝量り終えたジガーとグラス・シェーカー　操作方法＝ジガーを持ち、受ける器の口を狙って「注ぐ」で左クリック長押し　計量・注ぎ分けの結果＝量った液が受ける器へ移る。

■ 2ピースシェーカー

CocktailTools/　IGP_Shaker

本体と小さいふたを対にしたプレハブです。本体へ材料を入れ、ふたを逆さにして口どうしを合わせて放すと接合し、振ると中の層が混ざります。VRでは左右の手で部品を持って引き離すと開きます。デスクトップではふたが近くにあるとき本体を持って E で開閉し、密閉中は Q 長押しで振れます。開けてから本体を傾けると混ぜた飲み物をグラスへ移せます。

密閉したシェーカーは、本体とふたのどちらを握っても両方が一緒に動きます。閉じたまま傾けても液は出ず、口元に運んでも飲めません。デスクトップで E を押して開くと、ふたは本体の脇に移り、本体を持ったまま閉め直せます。

密閉したシェーカーは、材料が内側の端に当たる勢いで混ざり方が変わります。強く振ると泡立ち、氷入りなら氷が早く溶けて液量が増え、味が薄まって冷えます。氷を入れずに振ると温度は手の温度に近づきます。振り方に応じて「まろやかさ」の風味も加わります。

VR

シェーカーの状態＝2ピース式の本体とふた　操作方法＝逆さにしたふたの口を本体の口に合わせて放す　器と中身の変化＝部品がつながり、密閉して振れる。
シェーカーの状態＝密閉したシェーカー　操作方法＝手に持って振る　器と中身の変化＝中の材料が混ざる。
シェーカーの状態＝2ピース式を開く　操作方法＝左右の手で部品を持ち、引き離す　器と中身の変化＝本体の広い口から注げる。

デスクトップ

シェーカーの状態＝2ピース式の本体とふた　操作方法＝本体を持ち、ふたを近くに置き、開閉表示で E　器と中身の変化＝部品がつながり、密閉して振れる。
シェーカーの状態＝密閉したシェーカー　操作方法＝「Q 長押しで振る」で Q 長押し。離すと停止　器と中身の変化＝中の材料が混ざる。
シェーカーの状態＝2ピース式を開く　操作方法＝本体を持ち、開閉表示で E　器と中身の変化＝本体の広い口から注げる。

■ 2ピースの本体とふた

CocktailTools/　IGP_ShakerTin · IGP_ShakerLid

IGP_ShakerTin は容量728 mLの本体、IGP_ShakerLid は容量424 mLの小さい器です。両方とも初期状態は空で、開いた器として液を受けられます。本体とふたを接合して振る動作を使う標準配置には、部品の組み合わせが設定された CocktailTools/IGP_Shaker を選びます。

■ 3ピースシェーカー

CocktailTools/　IGP_ShakerCobbler

本体、穴あきのストレーナー、キャップの組です。初めは組み上がっており、飲み物は容量500 mLの本体に入ります。ストレーナーを外すと本体の広い口から材料や氷を入れられます。ストレーナーとキャップを戻して密閉すると振って混ぜられます。キャップだけを外すと、ストレーナーが氷を止め、細い注ぎ口から液を移せます。

キャップだけを外した状態は注ぎ出し用です。ストレーナーが本体に付いている間は、新しい液や氷を入れられません。材料を追加したいときはストレーナーを外し、本体の広い口を出します。

VRではキャップを持って Use を押すと細い注ぎ口が開きます。ストレーナーを持って Use を押すと本体から外れ、氷の入る広い口が開きます。外した部品は合わせ目で手を離すと接合します。

VR

シェーカーの状態＝3ピース式の本体・ストレーナー・キャップ　操作方法＝本体の広い口で材料を受け、ストレーナー、キャップの順に合わせる　操作結果＝密閉して振れる。キャップだけを外すと細い注ぎ口が開く。
シェーカーの状態＝密閉したシェーカー　操作方法＝手に持って振る　操作結果＝中の材料が混ざる。
シェーカーの状態＝材料を追加したい3ピースシェーカー　操作方法＝ストレーナーを握って Use を押し、本体から離す　操作結果＝本体の広い口から液や氷を入れられる。キャップがストレーナーに付いていれば一緒に外れる。
シェーカーの状態＝3ピースシェーカーのキャップまたはストレーナー　操作方法＝外す部品を持って Use。戻すときは合わせ目に近づけて手放す　操作結果＝キャップだけ外すと細い口から注げる。ストレーナーを外すと本体に氷や材料を入れられる。

デスクトップ

シェーカーの状態＝ストレーナー装着済みの3ピース本体　操作方法＝本体を持ち、キャップが近くにある状態で E　操作結果＝キャップが開閉する。外すとストレーナーの細い口から注げる。
シェーカーの状態＝密閉したシェーカー　操作方法＝「Q 長押しで振る」で Q 長押し。離すと停止　操作結果＝中の材料が混ざる。
シェーカーの状態＝本体を手動で回す　操作方法＝マウス中央ボタンを押しながら動かす　操作結果＝手動回転中は自動の注ぎ・シェイクが止まる。
シェーカーの状態＝密閉した3ピースシェーカーに材料を足す　操作方法＝本体を持って E でキャップを開け、本体を置く。ストレーナーを左クリックで持ち、ボタンを離してからもう一度左クリックして離す　操作結果＝本体の広い口が開き、液や氷を追加できる。

■ 3ピースの本体

_Parts/ShakerCobbler/　IGP_Body

容量500 mL、初期状態は空の本体です。組としてのふたの接合・ストレーナー越しの注ぎ・密閉中のシェイクは、3部品とその接合が設定された IGP_ShakerCobbler で使えます。

■ バースプーン

CocktailTools/　IGP_BarSpoon

液に入れてグラスの内壁に沿って回すと、層が混ざります。立てたスプーンに沿わせて別の液を注ぐと、混ざり方や泡立ちを抑えられます。VRでは液面をすくって空いた手の甲に滴を移し、その手を口元へ運ぶと味見できます。デスクトップでは開いたグラスを狙って左クリックを長押しするとステア、Q でスプーンをグラスに残し、味見の表示で E を押すと液面付近の味と香りが分かります。味見では器の液量は減りません。

味見の結果は約8秒間表示されます。VRでは滴を移した手の甲を見ると味と香りを確認でき、デスクトップでは視界の右側に結果が出ます。

VR

スプーンと器＝バースプーンと開いたグラス　操作方法＝スプーンの先を液に入れ、内壁に沿って円を描く　液の混ざり方・スプーンの位置＝液の層の境目が薄れ、色と味が混ざる。
スプーンと器＝バースプーンを器内に残す　操作方法＝器の中で手放す　液の混ざり方・スプーンの位置＝スプーンが器内に残る。静止したスプーンはかき混ぜる動作をしない。

デスクトップ

スプーンと器＝バースプーンと開いたグラス　操作方法＝スプーンで器の口を狙い、左クリック長押し　液の混ざり方・スプーンの位置＝液の層の境目が薄れ、色と味が混ざる。
スプーンと器＝バースプーンを器内に残す　操作方法＝「Q で置く」で Q　液の混ざり方・スプーンの位置＝スプーンが器内に残る。静止したスプーンはかき混ぜる動作をしない。

味見

環境＝VR　操作＝液面をすくい、空いた手の甲に滴を移して口に運ぶ。　結果＝すくった位置の味と香りが分かる。
環境＝デスクトップ　操作＝スプーンで開いた器を狙い、味見の表示で E。　結果＝液面付近の味と香りが分かる。

■ カクテルストレーナー

CocktailTools/　IGP_CocktailStrainer

注ぐ側のシェーカーやグラスの口に穴あき板を掛けてから傾けます。液は通り、氷や果物は注ぐ側に残ります。果肉を含む液はこされ、果肉に由来する粘りも減ります。

穴あき板は受ける側のグラスにも載せられます。板を上に向け、その上から液を注ぐと果肉が減り、氷や果物は注ぐ器に残ります。器の口に載せた道具は器と一緒に動き、柄を持ち上げると外れます。

VR

器とストレーナー＝カクテルストレーナーと注ぐ側の器　操作方法＝穴あき板を器の口に載せて放す　濾した結果＝注いでも氷や果物は元の器に残り、果肉が濾される。

デスクトップ

器とストレーナー＝カクテルストレーナーと注ぐ側の器　操作方法＝ストレーナーで器の口を狙い、取り付け表示で左クリック　濾した結果＝注いでも氷や果物は元の器に残り、果肉が濾される。

■ 茶こし

CocktailTools/　IGP_TeaStrainer

受ける側のグラスの開口部に網を載せるか、その少し上に持って注ぎます。果肉の入った果汁が網を通ると、受けた液の果肉とそれに由来するとろみが減ります。グラスも網も立てて、網をグラスの口付近で放すと上に載り、グラスと一緒に動かせます。

受けるグラスで網を使った場合も、注ぐ器に入っていた氷や果物は元の器に残ります。網を持ったまま使うときは、くぼみを上に向け、注ぎ口・網・グラスの口が上から順に並ぶ位置に保ちます。茶こしを注ぐ側の口に載せても濾せます。載せた茶こしは持ち上げると外れます。

VR

器と茶こし＝茶こしと受ける側のグラス　操作方法＝網を縁で放すか、注ぐ間は開口部の上に保持する　操作結果＝網を通った液の果肉が減り、果肉によるとろみも下がる。
器と茶こし＝グラスに載せた茶こし・カクテルストレーナー　操作方法＝道具の柄をつかんで持ち上げる　操作結果＝道具がグラスから外れ、別の器へ移せる。

デスクトップ

器と茶こし＝茶こしと受ける側のグラス　操作方法＝茶こしで開いたグラスの口を狙い、取り付け表示で左クリック　操作結果＝網を通った液の果肉が減り、果肉によるとろみも下がる。
器と茶こし＝グラスに載せた茶こし・カクテルストレーナー　操作方法＝道具の柄を狙い、左クリックで持つ　操作結果＝道具がグラスから外れ、別の器へ移せる。

■ ペストル

CocktailTools/　IGP_CocktailPestle

適した果物やミントを先に開いた器の中に入れます。ペストルの平らな先端で器の底や内壁に押し付けると、押された素材が果汁またはミント液に変わり、器に加わります。先端を持ち上げて次の素材を押すと、順に加工できます。

VRでは、先端が素材に触れたところで Use を押してもつぶせます。トレーにある素材やグラスの縁に掛けた飾りは、器の中に移すと対象になります。ソフトクリームとバニラアイスは押しても果汁に変わりません。

VR

器の中の素材＝器内の果物・ミントとペストル　操作方法＝ペストルで素材を底や内壁に押し付ける　つぶした後の状態＝押した素材が果汁またはミント液に変わる。
器の中の素材＝器の中の果物・ミントとペストル　操作方法＝先端の平らな面を素材に当てたまま Use　つぶした後の状態＝先端に触れた素材が消え、その素材の果汁またはミント液が器に加わる。

デスクトップ

器の中の素材＝器内の果物・ミントとペストル　操作方法＝器内の素材にひし形を合わせ、「つぶす」で左クリック　つぶした後の状態＝押した素材が果汁またはミント液に変わる。

■ ピンセット

CocktailTools/　IGP_CocktailTweezers

手の代わりに先端で果物やミントをつかみ、飾りの向きと位置を決められます。

先端で挟んだ位置と素材の向きが保たれます。輪切りの端を挟んで手首を回すと、断面を見せる向きで縁に掛けられます。VRでは器の外で再び Use を押せば、その場に素材を放します。

VR

素材と器＝果物・ミントとピンセット　操作方法＝先端を素材に当てて Use　素材の移動先＝ピンセットが素材をつかむ。手で直接持つこともできる。
素材と器＝ピンセットで持った素材とグラス　操作方法＝器の中または対応する縁で Use　素材の移動先＝器に素材が入るか、縁に飾りが付く。縁の飾りは器と一緒に動く。

デスクトップ

素材と器＝果物・ミントとピンセット　操作方法＝素材を狙って左クリック　素材の移動先＝ピンセットが素材をつかむ。手で直接持つこともできる。
素材と器＝ピンセットで持った素材とグラス　操作方法＝器内の丸、または縁のひし形を狙って左クリック　素材の移動先＝器に素材が入るか、縁に飾りが付く。縁の飾りは器と一緒に動く。

■ ストロー

CocktailTools/IGP_Straw · CocktailTools/Straws/IGP_StrawCharcoal · CocktailTools/Straws/IGP_StrawCoralSpiral · CocktailTools/Straws/IGP_StrawGrapeSpiral · CocktailTools/Straws/IGP_StrawIvory · CocktailTools/Straws/IGP_StrawJade · CocktailTools/Straws/IGP_StrawLightBlue · CocktailTools/Straws/IGP_StrawMintPinstripe · CocktailTools/Straws/IGP_StrawPink · CocktailTools/Straws/IGP_StrawRaspberrySpiral · CocktailTools/Straws/IGP_StrawSodaSpiral · CocktailTools/Straws/IGP_StrawWhite · CocktailTools/Straws/IGP_StrawYellow

どのストローでも飲んだり混ぜたりできます。VRでは先を液に入れ、器の内壁に沿って円を描きます。デスクトップではグラスの口を狙い、左クリック長押しで混ぜ、Q で挿します。下端が液に浸かる深さでグラスに挿し、上端へ口を近づけると、グラスを傾けずに飲めます。下端が液面から出ると吸えなくなります。粉を付けたグラスでも口が縁に触れないため、ストローを使った分だけ液量が減り、縁取りは残ります。

VRでは手に持ったままストローの下端を液中に保っても飲めます。グラスに挿した場合も手に持った場合も、上端に口を当て続けると約1.2秒ごとに飲み物が減ります。口を離すか、下端を液から上げると止まります。

VR

ストローの位置＝ストローを飲み物入りのグラスへ入れる　操作方法＝下端を液に浸して手放す　操作結果＝ストローが器に残る。下端が液面より上なら深く入れ直す。
ストローの位置＝液に浸かったストロー　操作方法＝上端に口を近づけて保つ　操作結果＝グラスを立てたまま少しずつ飲める。

デスクトップ

ストローの位置＝ストローを飲み物入りのグラスへ入れる　操作方法＝器の口を狙い、「Q で置く」の表示で Q を押す　操作結果＝ストローが器に残る。下端が液面より上なら深く入れ直す。
ストローの位置＝液に浸かったストロー　操作方法＝上端までアバターの頭を近づける　操作結果＝グラスを立てたまま少しずつ飲める。

■ バーナー

CocktailTools/　IGP_FireBurner

手に持って Use を押している間だけ先端に炎が出ます。開いた器の表面に近づけると、上層のアルコール度数が20%以上の飲み物に着火できます。ボタンを離すとバーナーの火は消えます。着火した飲み物は表面のアルコールを消費し、度数が10%まで下がるか、対応するふたを閉じると消えます。

バーナーの炎は、有限の飲み物が入った対応容器の側面や閉じた缶に当てても中身を温めます。ゲーム内の標準の加熱上限は80 °Cです。表面が燃えている間はアルコールが減って飲み物が温まり、表面の層に香ばしさが加わります。

ゲーム内で火の付いた液を注ぐと、流れる液と飛沫にも炎が見えます。受ける器の液面が着火条件を満たしていると火が移ります。机や床に落ちた飛沫の炎は時間がたつと消えます。液面の炎は、VRでアバターの空いている手を触れさせるか、当たり判定のある物で覆うと消えます。その飲み物を飲んだときも液面の火が消えます。

VR

器と炎の状態＝バーナーと開いた器の液面　操作方法＝Use 長押しで先端を液面へ近づける　炎と飲み物の変化＝先端に炎が出る。表面層のアルコール度数が20%以上なら飲み物に火が付く。
器と炎の状態＝点火中のバーナー　操作方法＝Use を離す　炎と飲み物の変化＝バーナーの火が消える。点火済みの飲み物は表面のアルコールを消費し、度数が10%まで下がると消火する。
器と炎の状態＝燃えている飲み物と閉められるふた　操作方法＝ふたを閉じる　炎と飲み物の変化＝飲み物の火が消える。
器と炎の状態＝中身を温めたいグラス・閉じたビール缶　操作方法＝バーナーを持って Use を押し続け、炎を容器の側面に当てる　炎と飲み物の変化＝中身の温度が上がる。味センサーで温度を確認できる。
器と炎の状態＝液面の炎を消す　操作方法＝VR内の空いた手か指先を液面の炎に触れさせる　炎と飲み物の変化＝液面の炎が消え、燃焼が止まる。

デスクトップ

器と炎の状態＝バーナーと開いた器の液面　操作方法＝左クリック長押しで先端を液面へ近づける　炎と飲み物の変化＝先端に炎が出る。表面層のアルコール度数が20%以上なら飲み物に火が付く。
器と炎の状態＝点火中のバーナー　操作方法＝左ボタンを離す　炎と飲み物の変化＝バーナーの火が消える。点火済みの飲み物は表面のアルコールを消費し、度数が10%まで下がると消火する。
器と炎の状態＝燃えている飲み物と閉められるふた　操作方法＝開閉表示で E　炎と飲み物の変化＝飲み物の火が消える。
器と炎の状態＝中身を温めたいグラス・閉じたビール缶　操作方法＝バーナーを持って左クリックを長押しし、炎を容器の側面に当てる　炎と飲み物の変化＝中身の温度が上がる。味センサーで温度を確認できる。

■ 粉の振り出し容器

CocktailTools/PowderShakers/　IGP_PowderShakerCinnamon · IGP_PowderShakerCocoa · IGP_PowderShakerNutmeg · IGP_PowderShakerSalt · IGP_PowderShakerSugar

穴から塩・砂糖・ココア・シナモン・ナツメグを少しずつ振り出す道具です。飲み物へ加えると中身の味・香りが変わります。塩や砂糖でグラスの縁を飾るときは、粉の入った皿を使います。

空の器に粉だけを振ると粉が積もります。別の粉を重ねても粉のままで、液を注ぐと粉の味や香りが飲み物に移ります。粉皿の中身が減ったときも、振り出し容器から補充できます。

VR

道具・条件＝塩・砂糖・ココア・シナモン・ナツメグの振り出し容器　操作方法＝穴を水平より下に向け、受ける器の上で振る　粉の出方＝粉が器に入り、中身に素材の味や香りが加わる。
道具・条件＝粉を止める・別の器に移る　操作方法＝振るのをやめる　粉の出方＝粉の放出が止まる。

デスクトップ

道具・条件＝塩・砂糖・ココア・シナモン・ナツメグの振り出し容器　操作方法＝器の口を狙い、左クリックで0.5 mL振り入れる。連続で振るには長押し　粉の出方＝粉が器に入り、中身に素材の味や香りが加わる。
道具・条件＝粉を止める・別の器に移る　操作方法＝左ボタンを離して狙い直す　粉の出方＝粉の放出が止まる。

■ 粉を入れたシャーレ

CocktailTools/　IGP_DishSalt

シャーレには最初に約14.7 mLの塩が入っています。砂糖を使うときは皿を空にし、砂糖の振り出し容器（IGP_PowderShakerSugar）から補充します。机に水平に置き、上を空け、隣に空の対応グラスを置きます。VRではグラスを逆さにし、縁を粉に当てます。少し傾けて片側だけ触れさせると、その側だけに粒が付きます。接触した状態でグラスを回すと、粉が付く範囲が広がります。

起こしたグラスには粉が付いた箇所に粒が残ります。その側を口に当てると、触れたところの粉が減り、塩なら塩味、砂糖なら甘味が口に残ります。口に付けなかった側の粉は残り、味センサーを近づけると位置ごとの違いを読めます。ストローで飲むと縁取りは残ります。粉の付いた縁を別の器の液に浸すと、粉が溶けて液に味が移ります。

粉が縁に付くと、その分だけ皿の粉が減ります。グラスの縁をあらかじめ水で濡らす手順は不要です。デスクトップでは空のグラスで、手に持っていない粉皿を狙います。粉が縁全体に届くほど広がっていれば、一度の操作で全周に付きます。粉の山が小さい場合は片側から付き、長押しでグラスが回ると粉の付く範囲が広がります。縁に付いた粉は別の器の液だけでなく、そのグラスの飲み物が縁まで達したときにも溶けます。

VR

グラスの状態＝縁に粉を付けられる空のグラスと粉を入れたシャーレ　操作方法＝グラスを逆さにし、縁を粉に当てて回す　縁の粉と味の変化＝皿に当てた部分にだけ粉が付く。味センサーで粉の付いた位置を確認できる。
グラスの状態＝粉が付いたグラスの縁　操作方法＝粉の付いた側を自分の口元に当てる　縁の粉と味の変化＝口に触れた位置の粉が減り、塩なら塩味、砂糖なら甘味が口に残る。触れていない側の粉は残る。
グラスの状態＝縁に粉が付いたグラスとストロー　操作方法＝ストローの下端を液に浸し、上端に口を近づける　縁の粉と味の変化＝ストローから飲むと液が減る。縁に口を付けないので、縁の粉は残る。

デスクトップ

グラスの状態＝縁に粉を付けられる空のグラスと粉を入れたシャーレ　操作方法＝空のグラスを持って皿を狙い、左クリックする。グラスを回すには長押しする　縁の粉と味の変化＝皿に当てた部分にだけ粉が付く。味センサーで粉の付いた位置を確認できる。
グラスの状態＝粉が付いたグラスの縁　操作方法＝グラスを持ち「飲む」で左クリック　縁の粉と味の変化＝口に触れた位置の粉が減り、塩なら塩味、砂糖なら甘味が口に残る。触れていない側の粉は残る。
グラスの状態＝縁に粉が付いたグラスとストロー　操作方法＝ストローの下端を液に浸し、上端に口を近づける　縁の粉と味の変化＝ストローから飲むと液が減る。縁に口を付けないので、縁の粉は残る。

■ 提供・記録・計測

■ カクテルの名前札

Extras/　IGP_CocktailNamePlate

対応するグラスには名前札が組み込まれています。飲み物を入れ、グラスを立てて手放すと、材料の比率や飾りに合うカクテル名と星が底の周囲に現れ、約10秒で消えます。候補を区別できない飲み物では複数の名前が表示され、どの処方にも合わないときは文字が出ません。標準ではグラスから4 m以内で読めます。

別の器に組み込むときは、中身と液量が変わる対応グラスの子に名前札を置きます。単体で机に並べても、隣のグラスは判定の対象になりません。置いたまま材料や飾りを変えても名前は再判定されます。星は処方への近さを表し、最大は星5個です。表示中にグラスを持ち上げたり横へ動かしたりすると、名前はその下の机や床に沿って移動します。

VR

対象＝飲み物の入った対応グラス　操作方法＝グラスを立てて手放す　名前札の表示＝材料の比率と飾りが処方に合うと、足元にカクテル名と星が出る。合う候補がなければ表示は空欄。

デスクトップ

対象＝飲み物の入った対応グラス　操作方法＝グラスを立て、右クリックで置く　名前札の表示＝材料の比率と飾りが処方に合うと、足元にカクテル名と星が出る。合う候補がなければ表示は空欄。

■ ドリンクカード

Extras/DrinkCard/　IGP_DrinkCard

白紙のカードを飲み物の入ったグラスに使うと、その飲み物の層や飾りを記録できます。レシピ本に使うと、表示中の処方を写せます。記録済みカードは上書きされません。ゴミ箱で回収すると、白紙のカードが元の位置に戻ります。

作成では、液や縁の粉が残っていない、口の開いたグラスにカードを使います。容量を超える量、ワールドにない香味・飾り、器にない模様などは可能な範囲で作成し、制限を表示します。再現ではカードを器に使って開始し、自分で材料を加えると、ヒントの下に完成までの割合や不足する香味が表示されます。カードで材料と分量の目安を読み、必要な実物は棚から取るか、レシピ本の「材料を呼ぶ」で作業台に並べます。

カードの背面から「ドリンクのパスワード」を開くと、記録した飲み物を文字列としてコピーできます。白紙カードには文字列を貼り付けて読み込めます。デスクトップでは持ったまま Q で作成・再現の切り替え、E でパスワード画面を開きます。対応する送信機能を組み込んだ自分のアバターからは、手に持った白紙カードへ飲み物を受け取れます。

四角いカードは「作成」用です。色帯が液の層を、mL表示が総液量を表します。◇は氷、●は果物などの個数、◎は縁の粉、✿は模様、≋は泡です。「再現」に切り替えると丸くなり、色帯の代わりに材料と分量の目安が出ます。材料を推定できない場合は、液量や主な香味などが手掛かりになります。記録した飲み物と選んだモードは同じインスタンスの参加者に共有されます。

「作成」は記録元の器に対する液の割合を、作成先の容量に合わせます。たとえば半分まで入った器を記録すると、氷を入れる前の目安は作成先でも半分です。氷が占める分だけ空き容量が減ります。氷や果物は器の中にある同種の品を数え、不足分をワールド内の在庫から補います。縁に挟んだ飾りは記録の対象ですが、「作成」後は手で縁に付けます。液が空でも縁に粉が付いていれば、白紙カードにその状態を記録できます。

「再現」は液の残っていない器で始めます。縁に粉が付いたままでも開始できます。「あと」に続く表示は不足している味や香りなどの目安です。判定対象の各成分が目標の8割に達すると、液が記録した配合に整い、対応する縁の粉や模様が反映され、「完成」が約3秒間出ます。途中で同じ記録のカードを使うと、作りかけの飲み物を残して終了できます。別の処方に替えるときは、先に再現を終了するか器を空にします。

VRではカードが本や器に触れていない場所で Use を押しても、パスワード画面を開けます。作成先には、液の量や味が変わる器を使います。繰り返し注げる瓶・タップや味が固定された容器に使うと「この器には作れません」と表示します。

VR

カードの状態・対象＝白紙のカードと飲み物入りの器　操作方法＝カードを器に当てて Use　操作結果＝器の飲み物をドリンクカードに記録する。
カードの状態・対象＝白紙のカードとレシピ本　操作方法＝表示中の本にカードを当てて Use　操作結果＝表示中の処方をカードに写す。
カードの状態・対象＝カードを持っていないときのレシピ本　操作方法＝本の「カードに写す」を押す　操作結果＝棚の白紙のカードが目の前に来て、表示中の処方が写る。空いている白紙のカードがなければ、カードの当て方を表示する。
カードの状態・対象＝記録済みカードのモード切り替え　操作方法＝グラスから離し、手に持ったカードを見ながら裏返す　操作結果＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
カードの状態・対象＝作成モードのカードと対応する空のグラス　操作方法＝カードをグラスに当てて Use　操作結果＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
カードの状態・対象＝再現モードのカードとグラス　操作方法＝対象のグラスに当てて Use　操作結果＝再現の開始・終了を切り替える。材料を自分で加えると、ヒントの下に完成までの割合や不足する香味が表示される。
カードの状態・対象＝カードの「ドリンクのパスワード」　操作方法＝背面のボタンを押す　操作結果＝記録済みなら飲み物を表す文字列を表示する。書き込み可能な白紙カードでは文字列を読み込める。
カードの状態・対象＝パスワード画面の入力欄　操作方法＝VRChat キーボードでコピー・貼り付け。読み込み時は「カードに入れる」を押す　操作結果＝有効な文字列を白紙カードに読み込むと、その飲み物を作成・再現できる。不完全な文字列にはエラーが出る。
カードの状態・対象＝専用の送信機能を持つ自分のアバターと白紙カード　操作方法＝アバターメニューでドリンクを選び、持ったカードを送信部にかざす　操作結果＝受信表示の後、選んだ飲み物が書き込まれる。読取専用カードと記録済みカードには上書きできない。
カードの状態・対象＝再現中のグラスと同じ飲み物を記録したカード　操作方法＝カードをグラスに当てて Use　操作結果＝再現が終了し、それまでに入れた材料はグラスに残る。

デスクトップ

カードの状態・対象＝白紙のカードと飲み物入りの器　操作方法＝カードを持ち、器を狙って左クリック　操作結果＝器の飲み物をドリンクカードに記録する。
カードの状態・対象＝白紙のカードとレシピ本　操作方法＝カードで本を狙って左クリック　操作結果＝表示中の処方をカードに写す。
カードの状態・対象＝カードを持っていないときのレシピ本　操作方法＝本の「カードに写す」を押す　操作結果＝棚の白紙のカードが目の前に来て、表示中の処方が写る。空いている白紙のカードがなければ、カードの当て方を表示する。
カードの状態・対象＝記録済みカードのモード切り替え　操作方法＝カードを持って Q　操作結果＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
カードの状態・対象＝作成モードのカードと対応する空のグラス　操作方法＝空のグラスを狙い左クリック　操作結果＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
カードの状態・対象＝再現モードのカードとグラス　操作方法＝グラスを狙って左クリック　操作結果＝再現の開始・終了を切り替える。材料を自分で加えると、ヒントの下に完成までの割合や不足する香味が表示される。
カードの状態・対象＝カードの「ドリンクのパスワード」　操作方法＝カードを持って E　操作結果＝記録済みなら飲み物を表す文字列を表示する。書き込み可能な白紙カードでは文字列を読み込める。
カードの状態・対象＝パスワード画面の入力欄　操作方法＝Ctrl+C でコピー、Ctrl+V で貼り付け。読み込み時は「カードに入れる」を左クリック　操作結果＝有効な文字列を白紙カードに読み込むと、その飲み物を作成・再現できる。不完全な文字列にはエラーが出る。
カードの状態・対象＝専用の送信機能を持つ自分のアバターと白紙カード　操作方法＝アバターメニューでドリンクを選び、手に持ったカードと送信部を接触させる　操作結果＝受信表示の後、選んだ飲み物が書き込まれる。読取専用カードと記録済みカードには上書きできない。
カードの状態・対象＝再現中のグラスと同じ飲み物を記録したカード　操作方法＝カードを持ち、グラスを狙って左クリック。別の器に選択枠が移った場合は、枠を確かめてもう一度クリック　操作結果＝選んだグラスの再現が終了し、中身は残る。

■ 記入済みカード

Extras/DrinkCard/IGP_DrinkCardAuthor · Extras/DrinkCard/Authored/IGP_DrinkCardMojito · Extras/DrinkCard/Authored/IGP_DrinkCardShandy · Extras/DrinkCard/Authored/IGP_DrinkCardVodkaCollins

IGP_DrinkCardAuthor はワールド作者が内容を設定する読取専用カードの元です。Authored のモヒート、シャンディ、ウォッカコリンズには飲み物があらかじめ記録されています。口の開いた空のグラスと一緒に置くと、すぐに作成または再現できます。回収後も作者が設定した内容で元の位置に戻り、来場者が書き換えることはできません。

自作の飲み物を記入済みカードとして配布するには、Unity の Irise > 器と小物 > 作者のドリンクカードを開きます。ドリンクのパスワードを貼り付けるか、中身のあるグラスを Hierarchy で選んで「グラスから読み込む」を押します。日本語名または英語名を入力し、「カードを作成」から「シーンに置く」を選びます。同じ名前のカードを選んだ場合は「カードを上書き…」で内容を確認してから置き換えます。

VR

カードの状態・対象＝記録済みカードのモード切り替え　操作方法＝グラスから離し、手に持ったカードを見ながら裏返す　操作結果＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
カードの状態・対象＝作成モードのカードと対応する空のグラス　操作方法＝カードをグラスに当てて Use　操作結果＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
カードの状態・対象＝再現モードのカードとグラス　操作方法＝対象のグラスに当てて Use　操作結果＝再現の開始・終了を切り替える。材料を自分で加えると、ヒントの下に完成までの割合や不足する香味が表示される。

デスクトップ

カードの状態・対象＝記録済みカードのモード切り替え　操作方法＝カードを持って Q　操作結果＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
カードの状態・対象＝作成モードのカードと対応する空のグラス　操作方法＝空のグラスを狙い左クリック　操作結果＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
カードの状態・対象＝再現モードのカードとグラス　操作方法＝グラスを狙って左クリック　操作結果＝再現の開始・終了を切り替える。材料を自分で加えると、ヒントの下に完成までの割合や不足する香味が表示される。

■ 温冷プレート

Extras/TemperaturePlate/　IGP_PlateHeat · IGP_PlateCool

IGP_PlateHeat は60 °C、IGP_PlateCool は4 °Cに向けて、プレートに置いた器の飲み物の温度を徐々に変えます。器を載せたまま味センサーで測ると経過を読めます。途中で温冷台から器を移すこともできます。

温度が変化する設定の飲み物は、台から降ろすと室温の25 °Cに徐々に近づきます。中身が50 °Cを超えると湯気、20 °C未満では冷気が見えます。温度は感じる味にも影響します。

VR

対象の器＝飲み物の入った対応容器と温冷プレート　操作方法＝プレートの上で手放す　飲み物の温度＝温める台では60 °C、冷やす台では4 °Cに近づく。味センサーで同じ層を測ると温度の変化が分かる。

デスクトップ

対象の器＝飲み物の入った対応容器と温冷プレート　操作方法＝プレートの上で右クリックして置く　飲み物の温度＝温める台では60 °C、冷やす台では4 °Cに近づく。味センサーで同じ層を測ると温度の変化が分かる。

■ 味センサー

Extras/TasteSensor/　IGP_TasteSensor

持ったセンサーの上端を、測りたい液の層・グラスの縁・自分の口元へ近づけます。液では先端位置の味や香りのほか、器内の量、温度、粘度などを表示します。縁ではその位置に付いた粉、口元では直前に飲食して口に残った味・香りを読めます。時間が経つと口の中に残る味は薄れます。Use（デスクトップでは左クリック）で HOLD にすると測定値を固定でき、もう一度押すと LIVE に戻ります。取得できない値は「—」です。

センサーは先端が向いた先を約50 cmまで測ります。LIVE で液や縁に向けると、自分にだけ見える金色の点が測定位置を示します。HOLD にするか、手放すか、口内を測ると点は消えます。自分の口元から約10 cm以内では口内を優先します。粉の入った対応容器へ向けると「粉」、グラスの縁へ向けると「縁」を測定します。液を測ったときは味のグラフ、香り、炭酸、アルコール度数のほか、量・温度・屈折率・粘度も読めます。口内では量や温度などが「—」になります。測定と表示の固定は持っている本人の画面に反映され、センサーを置くと次に測るまで直前の表示が残ります。

VR

測る場所・条件＝味センサーの先端　操作方法＝液の層・グラスの縁・自分の口元へ近づける　センサーの表示＝液では味・香り・温度など、縁では粉、口元では飲食後に残った味を読める。「—」は測れない項目。
測る場所・条件＝センサーが LIVE のとき　操作方法＝Use　センサーの表示＝HOLD で表示を固定する。もう一度押すと LIVE に戻る。
測る場所・条件＝容器に入った粉　操作方法＝センサーを持ち、先端を粉に向ける　センサーの表示＝表示が「粉」に切り替わり、香味を確認できる。

デスクトップ

測る場所・条件＝味センサーの先端　操作方法＝持ったセンサーの先を測りたい位置に合わせる　センサーの表示＝液では味・香り・温度など、縁では粉、口元では飲食後に残った味を読める。「—」は測れない項目。
測る場所・条件＝センサーが LIVE のとき　操作方法＝左クリック　センサーの表示＝HOLD で表示を固定する。もう一度押すと LIVE に戻る。
測る場所・条件＝容器に入った粉　操作方法＝持ったセンサーの先を粉に向ける　センサーの表示＝表示が「粉」に切り替わり、香味を確認できる。

■ まとめて置く

IGP_ALLInOne

IGP_ALLInOne は製品の見本を広い場所に並べた配置です。試用する机の高さに底を合わせます。サービス用のセットは必要な品が初期配置済みで、棚の位置が各品の戻り先になります。IGP_SetBar はレシピ本とバーマット、IGP_SetHome はレシピ本と缶・木のゴミ箱、IGP_SetGathering は壁付けの定量ディスペンサーと金属のゴミ箱を含みます。IGP_SetCafe はデザート用の器と温冷台、IGP_SetParty はシャンパンタワー、IGP_SetIzakaya はビールサーバーと樹脂のゴミ箱を備えます。自動返却は IGP_SetBar・IGP_SetCafe・IGP_SetParty の対象品が1800秒、その他のセットの対象品が60秒です。

Assets/IriseGourmetPrefabs/　IGP_SetBar · IGP_SetCafe · IGP_SetGathering · IGP_SetHome · IGP_SetIzakaya · IGP_SetParty

用途別に器や材料を並べたセットです。内容、回収時間、本・マット・箱の有無はセット別の一覧で確認できます。

IGP_ALLInOne には、シャンパンタワーの対応品をまとめて戻す RespawnButtonTower と、見本全体の対応品を戻す RespawnButtonAll が入っています。ボタンを操作すると手に持たれていない対象に約12秒の予告が出ます。缶などを使い続けたい人は、予告中にその品をつかめます。

■ 組み込み部品と制作見本

このフォルダーには完成品を構成する部品と、模様を試せるグラスやスプレーが入っています。

■ 飲み物の量・温度・香味の初期設定

_Parts/Property/

器・瓶・ディスペンサーに使う飲み物の設定です。上・中・下層の色や味、香味の成分、粘度、初期温度・量を保持します。炭酸水・生ビールなど設定した材料によって、同じサーバーでも吐出する飲み物が変わります。

下表は中身のプレハブ自体の初期値です。ワールドにそのまま置く瓶・缶・ピッチャーの設定は、各完成品の表にまとめています。たとえば IGP_PropertyBlackTea と IGP_PropertyGreenTea はカフェインを含みますが、β1の標準の紅茶・緑茶ピッチャーに入っている香味成分はそれぞれ紅茶・緑茶です。

中身のプレハブ＝アブサン　IGP_PropertyAbsinthe　初期温度・液量＝20 °C・320 mL　香味・成分＝ニガヨモギ、スパイス（アルコール65%）
中身のプレハブ＝シードル　IGP_PropertyAppleCider　初期温度・液量＝20 °C・320 mL　香味・成分＝りんご、炭酸（アルコール5.5%）
中身のプレハブ＝りんごジュース　IGP_PropertyAppleJuice　初期温度・液量＝20 °C・320 mL　香味・成分＝りんご
中身のプレハブ＝アロマチックビターズ　IGP_PropertyAromaticBitters　初期温度・液量＝20 °C・200 mL　香味・成分＝スパイス（アルコール45%）
中身のプレハブ＝ドライビール　IGP_PropertyBeerDry　初期温度・液量＝0 °C・320 mL　香味・成分＝炭酸、ホップ、麦芽（アルコール5.5%）
中身のプレハブ＝IPA　IGP_PropertyBeerIPA　初期温度・液量＝0 °C・320 mL　香味・成分＝炭酸、ホップ、麦芽（アルコール6.5%）
中身のプレハブ＝黒ビール　IGP_PropertyBeerKuro　初期温度・液量＝0 °C・320 mL　香味・成分＝炭酸、ホップ、麦芽（アルコール8%）
中身のプレハブ＝生ビール　IGP_PropertyBeerNama　初期温度・液量＝0 °C・320 mL　香味・成分＝炭酸、ホップ、麦芽（アルコール5%）
中身のプレハブ＝ベリーリキュール　IGP_PropertyBerryLiqueur　初期温度・液量＝20 °C・320 mL　香味・成分＝ミックスベリー（アルコール17%）
中身のプレハブ＝ビターアペリティフ　IGP_PropertyBitterAperitif　初期温度・液量＝20 °C・200 mL　香味・成分＝オレンジ（アルコール25%）
中身のプレハブ＝紅茶　IGP_PropertyBlackTea　初期温度・液量＝60 °C・320 mL　香味・成分＝紅茶、カフェイン
中身のプレハブ＝ブルーキュラソー　IGP_PropertyBlueCuracao　初期温度・液量＝0 °C・320 mL　香味・成分＝オレンジ（アルコール21%）
中身のプレハブ＝ブランデー　IGP_PropertyBrandy　初期温度・液量＝20 °C・200 mL　香味・成分＝ブドウ（アルコール40%）
中身のプレハブ＝チェリー果汁　IGP_PropertyCherryJuice　初期温度・液量＝20 °C・200 mL　香味・成分＝さくらんぼ、果肉
中身のプレハブ＝ココナッツミルク　IGP_PropertyCoconutMilk　初期温度・液量＝8 °C・320 mL　香味・成分＝ココナッツ
中身のプレハブ＝コーヒー　IGP_PropertyCoffee　初期温度・液量＝20 °C・200 mL　香味・成分＝コーヒー、カフェイン
中身のプレハブ＝コーヒーリキュール　IGP_PropertyCoffeeLiqueur　初期温度・液量＝20 °C・200 mL　香味・成分＝コーヒー、カフェイン（アルコール20%）
中身のプレハブ＝コーラ　IGP_PropertyCola　初期温度・液量＝8 °C・320 mL　香味・成分＝スパイス、カフェイン、炭酸
中身のプレハブ＝クランベリージュース　IGP_PropertyCranberryJuice　初期温度・液量＝20 °C・320 mL　香味・成分＝クランベリー
中身のプレハブ＝クリーム　IGP_PropertyCream　初期温度・液量＝8 °C・320 mL　香味・成分＝ミルク
中身のプレハブ＝クリームリキュール　IGP_PropertyCreamLiqueur　初期温度・液量＝8 °C・320 mL　香味・成分＝ミルク、ココア（アルコール17%）
中身のプレハブ＝ドライベルモット　IGP_PropertyDryVermouth　初期温度・液量＝5 °C・200 mL　香味・成分＝ニガヨモギ（アルコール18%）
中身のプレハブ＝卵白　IGP_PropertyEggWhite　初期温度・液量＝8 °C・320 mL　香味・成分＝卵
中身のプレハブ＝卵黄　IGP_PropertyEggYolk　初期温度・液量＝8 °C・320 mL　香味・成分＝卵
中身のプレハブ＝エナジードリンク　IGP_PropertyEnergyDrink　初期温度・液量＝8 °C・320 mL　香味・成分＝パイナップル、さくらんぼ、カフェイン、炭酸
中身のプレハブ＝ファレルナム　IGP_PropertyFalernum　初期温度・液量＝20 °C・320 mL　香味・成分＝ライムピール、アーモンド、しょうが、スパイス（アルコール11%）
中身のプレハブ＝ジン　IGP_PropertyGin　初期温度・液量＝20 °C・200 mL　香味・成分＝ジュニパー（アルコール40%）
中身のプレハブ＝ジンジャーエール　IGP_PropertyGingerAle　初期温度・液量＝8 °C・160 mL　香味・成分＝しょうが、炭酸
中身のプレハブ＝しょうが汁　IGP_PropertyGingerJuice　初期温度・液量＝20 °C・320 mL　香味・成分＝しょうが
中身のプレハブ＝シトラスピールエッセンス　IGP_PropertyCitrusPeelEssence　初期温度・液量＝20 °C・320 mL　香味・成分＝シトラスピール
中身のプレハブ＝緑茶　IGP_PropertyGreenTea　初期温度・液量＝60 °C・320 mL　香味・成分＝緑茶、カフェイン
中身のプレハブ＝グレナデンシロップ　IGP_PropertyGrenadine　初期温度・液量＝20 °C・200 mL　香味・成分＝ザクロ
中身のプレハブ＝ハーブリキュール　IGP_PropertyHerbalLiqueur　初期温度・液量＝20 °C・200 mL　香味・成分＝ハーブ（アルコール40%）
中身のプレハブ＝はちみつシロップ　IGP_PropertyHoneySyrup　初期温度・液量＝20 °C・200 mL　香味・成分＝はちみつ
中身のプレハブ＝レモン果汁　IGP_PropertyLemon　初期温度・液量＝25 °C・200 mL　香味・成分＝レモン
中身のプレハブ＝果肉入りレモン果汁　IGP_PropertyLemonPulpJuice　初期温度・液量＝20 °C・200 mL　香味・成分＝レモン、果肉
中身のプレハブ＝ライム果汁　IGP_PropertyLimeJuice　初期温度・液量＝5 °C・200 mL　香味・成分＝ライム
中身のプレハブ＝ラブポーション　IGP_PropertyLovePotion　初期温度・液量＝20 °C・320 mL　香味・成分＝ラブ
中身のプレハブ＝ライチリキュール　IGP_PropertyLycheeLiqueur　初期温度・液量＝20 °C・320 mL　香味・成分＝ライチ（アルコール18%）
中身のプレハブ＝マラスキーノリキュール　IGP_PropertyMaraschinoLiqueur　初期温度・液量＝20 °C・320 mL　香味・成分＝さくらんぼ、アーモンド（アルコール30%）
中身のプレハブ＝メロンリキュール　IGP_PropertyMelonLiqueur　初期温度・液量＝0 °C・320 mL　香味・成分＝メロン（アルコール25%）
中身のプレハブ＝牛乳　IGP_PropertyMilk　初期温度・液量＝10 °C・170 mL　香味・成分＝ミルク
中身のプレハブ＝ミント液　IGP_PropertyMintJuice　初期温度・液量＝20 °C・200 mL　香味・成分＝ミント
中身のプレハブ＝オレンジビターズ　IGP_PropertyOrangeBitters　初期温度・液量＝20 °C・200 mL　香味・成分＝オレンジピール（アルコール45%）
中身のプレハブ＝フラワーエッセンス　IGP_PropertyFlowerEssence　初期温度・液量＝20 °C・320 mL　香味・成分＝花
中身のプレハブ＝オレンジジュース　IGP_PropertyOrangeJuice　初期温度・液量＝10 °C・160 mL　香味・成分＝オレンジ
中身のプレハブ＝オレンジリキュール　IGP_PropertyOrangeLiqueur　初期温度・液量＝20 °C・200 mL　香味・成分＝オレンジ（アルコール40%）
中身のプレハブ＝果肉入りオレンジ果汁　IGP_PropertyOrangePulpJuice　初期温度・液量＝20 °C・200 mL　香味・成分＝オレンジ、果肉
中身のプレハブ＝オルジャーシロップ　IGP_PropertyOrgeat　初期温度・液量＝20 °C・320 mL　香味・成分＝アーモンド
中身のプレハブ＝パッションフルーツシロップ　IGP_PropertyPassionFruitSyrup　初期温度・液量＝20 °C・320 mL　香味・成分＝パッションフルーツ
中身のプレハブ＝ピーチリキュール　IGP_PropertyPeachLiqueur　初期温度・液量＝20 °C・320 mL　香味・成分＝桃（アルコール18%）
中身のプレハブ＝パイナップルジュース　IGP_PropertyPineappleJuice　初期温度・液量＝5 °C・200 mL　香味・成分＝パイナップル
中身のプレハブ＝ピンクグレープフルーツ果汁　IGP_PropertyPinkGrapefruitJuice　初期温度・液量＝20 °C・200 mL　香味・成分＝グレープフルーツ、果肉
中身のプレハブ＝ラズベリーシロップ　IGP_PropertyRaspberrySyrup　初期温度・液量＝20 °C・320 mL　香味・成分＝ミックスベリー
中身のプレハブ＝赤いビターリキュール　IGP_PropertyRedBitterLiqueur　初期温度・液量＝0 °C・320 mL　香味・成分＝コリアンダー、キャラウェイシード（アルコール20%）
中身のプレハブ＝赤ワイン　IGP_PropertyRedWine　初期温度・液量＝17 °C・320 mL　香味・成分＝ブドウ、ミックスベリー、樽（アルコール12.5%）
中身のプレハブ＝バラのエッセンス　IGP_PropertyRoseEssence　初期温度・液量＝20 °C・320 mL　香味・成分＝バラ
中身のプレハブ＝シュガーシロップ　IGP_PropertySimpleSyrup　初期温度・液量＝20 °C・200 mL　香味・成分＝砂糖の甘味
中身のプレハブ＝炭酸水　IGP_PropertySparklingWater　初期温度・液量＝10 °C・160 mL　香味・成分＝炭酸
中身のプレハブ＝スパークリングワイン　IGP_PropertySparklingWine　初期温度・液量＝5 °C・200 mL　香味・成分＝ブドウ、炭酸（アルコール12%）
中身のプレハブ＝スパイスのエッセンス　IGP_PropertySpiceEssence　初期温度・液量＝20 °C・320 mL　香味・成分＝スパイス
中身のプレハブ＝いちご果汁　IGP_PropertyStrawberryJuice　初期温度・液量＝20 °C・200 mL　香味・成分＝いちご、果肉
中身のプレハブ＝スイートベルモット　IGP_PropertySweetVermouth　初期温度・液量＝5 °C・200 mL　香味・成分＝ニガヨモギ（アルコール16%）
中身のプレハブ＝テキーラ　IGP_PropertyTequila　初期温度・液量＝20 °C・200 mL　香味・成分＝アガベ（アルコール40%）
中身のプレハブ＝ウォッカ　IGP_PropertyVodka　初期温度・液量＝20 °C・200 mL　香味・成分＝アルコール（アルコール40%）
中身のプレハブ＝水　IGP_PropertyWater　初期温度・液量＝0 °C・1000 mL　香味・成分＝味や香りを加えずに冷やし、薄める
中身のプレハブ＝ウイスキー　IGP_PropertyWhiskey　初期温度・液量＝20 °C・200 mL　香味・成分＝樽（アルコール40%）
中身のプレハブ＝ホワイトラム　IGP_PropertyWhiteRum　初期温度・液量＝20 °C・200 mL　香味・成分＝サトウキビ（アルコール40%）
中身のプレハブ＝白ワイン　IGP_PropertyWhiteWine　初期温度・液量＝10 °C・320 mL　香味・成分＝ブドウ、りんご（アルコール12.5%）
中身のプレハブ＝全卵　IGP_PropertyWholeEgg　初期温度・液量＝8 °C・320 mL　香味・成分＝卵

液量と注ぎ足し　ビール用の中身4種は使った分だけ液量が減り、ほかの飲み物を受けて味が変わります。コーラ・エナジードリンクの中身は液量が減り、味は固定です。チェリー・ピンクグレープフルーツ・いちご・果肉入りレモン・果肉入りオレンジ・ミントは、ペストルで素材をつぶしたときに移す液の設定です。移る量は素材ごとに決まり、表の初期量とは別です。

■ 香味成分とプレハブ名の対応

_Parts/Flavor/

分類＝口当たり・演出　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorAlcohol（アルコール）　IGP_DrinkFlavorCaffeine（カフェイン）　IGP_DrinkFlavorSparkling（炭酸）　IGP_DrinkFlavorPulp（果肉）　IGP_DrinkFlavorMellow（まろやかさ）
分類＝柑橘　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorLemon（レモン）　IGP_DrinkFlavorLime（ライム）　IGP_DrinkFlavorOrange（オレンジ）　IGP_DrinkFlavorGrapefruit（グレープフルーツ）　IGP_DrinkFlavorBitterOrange（ビターオレンジ）
分類＝皮・花　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorCitrusPeel（シトラスピール）　IGP_DrinkFlavorLemonPeel（レモンピール）　IGP_DrinkFlavorLimePeel（ライムピール）　IGP_DrinkFlavorOrangePeel（オレンジピール）　IGP_DrinkFlavorGrapefruitPeel（グレープフルーツ皮）　IGP_DrinkFlavorOrangeBlossom（オレンジピール）　IGP_DrinkFlavorSakura（桜）　IGP_DrinkFlavorRose（バラ）
分類＝果物　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorApple（りんご）　IGP_DrinkFlavorCider（りんご）　IGP_DrinkFlavorGrape（ブドウ）　IGP_DrinkFlavorWine（ワイン）　IGP_DrinkFlavorPeach（桃）　IGP_DrinkFlavorCherry（さくらんぼ）　IGP_DrinkFlavorMelon（メロン）
分類＝ベリー類　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorBerry（ミックスベリー）　IGP_DrinkFlavorCranberry（クランベリー）　IGP_DrinkFlavorRaspberry（ミックスベリー）　IGP_DrinkFlavorStrawberry（いちご）
分類＝熱帯果実など　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorLychee（ライチ）　IGP_DrinkFlavorPassionFruit（パッションフルーツ）　IGP_DrinkFlavorPineapple（パイナップル）　IGP_DrinkFlavorPomegranate（ザクロ）　IGP_DrinkFlavorCoconut（ココナッツ）
分類＝茶・乳製品など　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorBlackTea（紅茶）　IGP_DrinkFlavorGreenTea（緑茶）　IGP_DrinkFlavorCoffee（コーヒー）　IGP_DrinkFlavorCocoa（ココア）　IGP_DrinkFlavorMilk（ミルク）　IGP_DrinkFlavorCream（ミルク）　IGP_DrinkFlavorEgg（卵）
分類＝香草・スパイス　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorHerb（ハーブ）　IGP_DrinkFlavorMint（ミント）　IGP_DrinkFlavorJuniper（ジュニパー）　IGP_DrinkFlavorWormwood（ニガヨモギ）　IGP_DrinkFlavorGinger（しょうが）　IGP_DrinkFlavorCinnamon（シナモン）　IGP_DrinkFlavorSpice（スパイス）　IGP_DrinkFlavorNutmeg（ナツメグ）　IGP_DrinkFlavorCoriander（コリアンダー）　IGP_DrinkFlavorCarawaySeed（キャラウェイシード）
分類＝酒の原料・樽など　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorMalt（麦芽）　IGP_DrinkFlavorHop（ホップ）　IGP_DrinkFlavorAgave（アガベ）　IGP_DrinkFlavorSugarcane（サトウキビ）　IGP_DrinkFlavorOak（樽）
分類＝その他の香味　プレハブと、配布時に設定されている成分＝IGP_DrinkFlavorAlmond（アーモンド）　IGP_DrinkFlavorHoney（はちみつ）　IGP_DrinkFlavorRoasted（香ばしさ）　IGP_DrinkFlavorLove（ラブ）

中身に組み込む香味成分です。果実や香草の成分は香りを表し、甘味・酸味・苦味などは中身側の値で調整します。Alcohol は度数と揮発、Sparkling は炭酸の泡、Pulp は潰した果物の粒、Mellow はシェイクで増える口当たりにも関わります。

ひとつの液の層には通常の香味を5種類まで保持できます。同じ香味は強さが合わさります。種類が増えて収まりきらないと、弱い香味が雑味に回ります。炭酸、シェイクで泡に変わった炭酸、アルコール、果肉にはそれぞれ専用の枠があります。

成分＝カフェイン・アルコール　味・見た目への影響と設定方法＝飲んだ後に光の演出が出ます。カフェインとアルコールで色の変わる順序が異なります。
成分＝炭酸・果肉・まろやかさ　味・見た目への影響と設定方法＝炭酸は泡立ち、果肉は液中の粒ととろみ、まろやかさはシェイクによる口当たりに関わります。果実の香りと果肉は別々に扱われるため、果肉を濾した液にも香りが残ります。
成分＝柑橘の皮　味・見た目への影響と設定方法＝飲み物の作成ツールはレモン・ライム・オレンジ・グレープフルーツの各ピールを、シトラスピールとその果実の香りの組み合わせで登録します。
成分＝以前の素材名からの読み替え　味・見た目への影響と設定方法＝作成ツールでビターオレンジはシトラスピールとオレンジを組み合わせ、苦味を別に設定します。ワインの香りをブドウ、ラズベリーをベリー、オレンジの花をオレンジピール、クリームを牛乳、サイダーをりんごの香りに読み替えます。飲み物の甘味・酸味・苦味・度数はそれぞれの中身で決まります。

■ 模様を付けるグラス・クリーム・スプレー

_Parts/SurfacePatterns/

液体や器の表面に表示する模様のプリセットです。作者が用意した模様スプレーを対応する器へ40 cm以内から向けて使うと、霧と音とともに模様が付きます。固定ボタンに割り当てた場合はボタンで付けられます。器は模様を最大4個まで保持します。

模様を試すには IGP_PatternGlass と好きな柄のスプレーをシーンに置きます。IGP_PatternGlass は容量200 mLで、最初からコーヒー色の液が140 mL入っています。IGP_PatternCream は手に取ってグラスに浮かべるクリームです。温かい飲み物に入れても溶けず、液面と一緒にクリームの上にも柄が映ります。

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

標準のスプレーは、正面の範囲内で最も近い対応器の中央に、使った人から読める向きで柄を付けます。ふたを閉じた器はふたを開けて使います。すでに柄が4個あるところへ吹き付けると、最も古い柄が消えて新しい柄が加わります。飲むたびに模様とその味を最上層の液と一緒に取り込み、最上層を飲み切ると模様が消えます。縁に掛けた飾りにも、器の内側に張り出した上向きの面に柄が付きます。ストローを使っても表面の柄を取り込みます。器をリスポーンさせると、模様はワールド作者が器に設定した初期状態に戻ります。

Unity の Irise > 器と小物 > 模様のスプレー で柄を選び、プレビューの絵と味を確認して シーンに置く を押すと、その柄のスプレーを追加できます。

■ 粉を付けられるグラスのモデル

_Parts/PowderSystem/GeneratedGlasses/

飲み口の形に合わせた縁取り用の器です。縁のどこが粉の山・液・口に触れたかを判定し、付いた範囲に合わせて粒を表示します。来場者に提供するときは Glasses 内から使いたい形の完成品を選べます。

どの器も初めは空です。下表はこのフォルダーの器の容量です。Glasses フォルダーにある同じ形の完成品とは容量が異なります。

縁取り用プレハブ＝IGP_PowderCocktailGlass　形＝カクテルグラス　容量＝157 mL
縁取り用プレハブ＝IGP_PowderCoupeGlass　形＝クープ　容量＝160 mL
縁取り用プレハブ＝IGP_PowderFluteGlass　形＝フルート　容量＝208 mL
縁取り用プレハブ＝IGP_PowderRocksGlass　形＝ロックグラス　容量＝302 mL
縁取り用プレハブ＝IGP_PowderSakeDish　形＝平盃　容量＝64 mL
縁取り用プレハブ＝IGP_PowderTumblerGlass　形＝タンブラー　容量＝387 mL
縁取り用プレハブ＝IGP_PowderWineGlass　形＝ワイングラス　容量＝433 mL

■ 器に組み込む演出・操作・返却用の部品

_Parts/PowderSystem/　IGP_PowderEmitEffecter

振り出し容器から粉が落ちるときに粒を表示する部品です。何の粉がどの量だけ入るかは、振り出した容器と受ける器で決まります。

_Parts/　IGP_PowderShakerBase

粉穴の向きと振る動きを判定する共通の容器です。ワールドに塩・砂糖・香辛料を置くときは、同じフォルダーにある素材名の付いた完成品を選びます。

_Parts/　IGP_FloatingIce · IGP_FloatingIceCubes · IGP_FloatingCrushedIce

各バケツに入る丸氷・角氷・クラッシュアイスです。グラスへ移すと液面に浮き、飲み物の温度に応じて溶け、体積が小さくなります。

_Parts/　IGP_GlassOnTheRock

背の低い広口グラスを構成する器部品です。ワールドに飲み物を受ける完成品を置くときは Glasses/IGP_GlassRocks を使います。

_Parts/BasicPrefab/　IGP_DrinkPickup · IGP_DrinkController · IGP_DrinkFixing

IGP_DrinkPickup は持つ・使う・放す操作と状態、IGP_DrinkController は飲む・注ぐ・混合などの液体処理、IGP_DrinkFixing は固定サーバーの時間式・定量式の吐出を担当します。これらは完成品の中に設定されています。

_Parts/BasicPrefab/　IGP_DesktopPourGuide · IGP_FloatingItemDesktopGuide

IGP_DesktopPourGuide は注ぐ器の開口部や操作内容を表示します。IGP_FloatingItemDesktopGuide は氷や飾りを置ける場所を示し、器内と縁を目印で区別します。対象の道具をデスクトップで持つと使用されます。

_Parts/BasicPrefab/　IGP_EmitDirectionPlacer · IGP_LiquidVolumePlacer

IGP_EmitDirectionPlacer は Unity の編集時に注ぎ口の位置と向きを合わせます。固定式では噴出の強さと太さも設定できます。IGP_LiquidVolumePlacer は旧プレハブとの互換用です。現在の器の寸法はコンテナ作成ツールで指定します。

_Parts/BasicPrefab/　IGP_RespawnButton · IGP_RespawnFeature · IGP_RespawnIndicator · IGP_RespawnTrashBox

IGP_RespawnButton は対象の返却予告の開始、IGP_RespawnFeature は返却の待ち時間と初期位置への移動、IGP_RespawnIndicator は返却前の予告を受け持ちます。IGP_RespawnTrashBox は品が投入口に届いたときの音と回収演出に使われます。これらは缶やゴミ箱などに組み込まれています。

_Parts/BasicPrefab/　IGP_TowerNode

シャンパンタワーの一つ一つの器です。上段の器からあふれた飲み物が下段の対応する器へ渡るよう、タワー配置ツールが器を並べて組み合わせます。

_Parts/BasicPrefab/　IGP_GourmetSticker · IGP_GourmetSticker Mono

瓶・タップなどに貼る製品ステッカーです。IGP_GourmetSticker はカラー、IGP_GourmetSticker Mono は単色で表示します。

Assets/IriseGourmetPrefabs/Model/　IGP_IceTongsTemp

アイストングの外観を作るモデルです。氷をつかむ判定と操作を備えた完成品は CocktailTools/Ice/IGP_IceTongs です。

■ ファイル名が違う場合

左は配布済みβ1、右は同じアセットの整理後の名前です。使用中の Project にある方を選びます。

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

【05】 セットの内訳

まず机の天板にコライダーを設定し、セットの底を天板に合わせます。配置した位置がそれぞれの品の戻り先です。壁掛けディスペンサーは背面を壁に合わせます。レシピ本、マット、缶、ゴミ箱は単品でも追加できます。 標準の設置手順

内訳にある IGP_FruitTray… には果物が10個ずつ盛ってあります(トレーの隣の「… Items」がその果物です。トレーと一緒に動かしてください)。トレーを単品で置いたときに果物を盛る方法は果物のトレーを参照してください。ソフトクリームとバニラアイスもトレーに盛ってあります。

セット＝IGP_SetBar　用途＝バー　自動返却＝1800秒　本＝1　マット＝2（固定・持ち運び用）　ゴミ箱＝—
セット＝IGP_SetCafe　用途＝カフェ　自動返却＝1800秒　本＝—　マット＝—　ゴミ箱＝—
セット＝IGP_SetParty　用途＝パーティー　自動返却＝1800秒　本＝—　マット＝—　ゴミ箱＝—
セット＝IGP_SetIzakaya　用途＝居酒屋　自動返却＝60秒　本＝—　マット＝—　ゴミ箱＝樹脂
セット＝IGP_SetHome　用途＝自宅　自動返却＝60秒　本＝1　マット＝—　ゴミ箱＝木製
セット＝IGP_SetGathering　用途＝集会　自動返却＝60秒　本＝—　マット＝—　ゴミ箱＝金属

以下はβ6の各セットに組み込まれたプレハブです。個数はセット1つ分です。

■ IGP_SetBar — バー

炭酸水のタップ、シェーカー2種、材料棚を使う本格的な調製台。

- CocktailTools　IGP_BarMat × 2 · IGP_BarSpoon · IGP_Chopsticks · IGP_CocktailPestle · IGP_CocktailStrainer · IGP_CocktailTweezers · IGP_DessertFork · IGP_FireBurner · IGP_IceBucketCrushed · IGP_IceBucketCube · IGP_IceBucketRound · IGP_IcePick · IGP_IceTongs · IGP_Jigger30_45 · IGP_Jigger30_60 · IGP_MeasuringCup · IGP_PowderShakerMatcha · IGP_PowderShakerSalt · IGP_PowderShakerSugar · IGP_Shaker · IGP_ShakerCobbler · IGP_StrawCharcoal · IGP_StrawJade · IGP_StrawPink · IGP_StrawWhite · IGP_TeaStrainer
- Dispensers　IGP_TapSparklingWater
- DrinkSupply　IGP_BottleAbsinthe · IGP_BottleAppleJuice · IGP_BottleApricotLiqueur · IGP_BottleAromaticBitters · IGP_BottleBerryLiqueur · IGP_BottleBitterAperitif · IGP_BottleBrandy · IGP_BottleCidre · IGP_BottleCitrusPeelEssence · IGP_BottleCoffeeLiqueur · IGP_BottleCranberryJuice · IGP_BottleCreamLiqueur · IGP_BottleDryVermouth · IGP_BottleFalernum · IGP_BottleFlowerEssence · IGP_BottleGin · IGP_BottleGingerAle · IGP_BottleGrenadine · IGP_BottleHerbalLiqueur · IGP_BottleHoneySyrup · IGP_BottleLimeJuice · IGP_BottleLovePotion · IGP_BottleLycheeLiqueur · IGP_BottleMaraschinoLiqueur · IGP_BottleOrangeBitters · IGP_BottleOrangeLiqueur · IGP_BottleOrgeat · IGP_BottlePassionFruitSyrup · IGP_BottlePeachLiqueur · IGP_BottlePineappleJuice · IGP_BottleRaspberrySyrup · IGP_BottleRedWine · IGP_BottleRoseEssence · IGP_BottleSake · IGP_BottleSimpleSyrup · IGP_BottleSparklingWine · IGP_BottleSpiceEssence · IGP_BottleSweetVermouth · IGP_BottleTequila · IGP_BottleTomatoJuice · IGP_BottleUmeshu · IGP_BottleVodka · IGP_BottleWhiskey · IGP_BottleWhiteRum · IGP_PitcherBarleyTea · IGP_PitcherBlackTea · IGP_PitcherCoconutMilk · IGP_PitcherCoffee · IGP_PitcherCream · IGP_PitcherEggWhite · IGP_PitcherEggYolk · IGP_PitcherGingerJuice · IGP_PitcherGreenTea · IGP_PitcherHotCoffee · IGP_PitcherHotMilk · IGP_PitcherMilk · IGP_PitcherOolongTea · IGP_PitcherWater · IGP_PitcherWholeEgg
- Extras　IGP_CocktailNamePlate · IGP_DrinkCard × 3 · IGP_RecipeBook · IGP_StabilizedTray
- Garnish　IGP_FruitTrayCherry · IGP_FruitTrayCucumberSlice · IGP_FruitTrayGrapefruitPeel · IGP_FruitTrayLemonHalfSlice · IGP_FruitTrayLemonPeel · IGP_FruitTrayLemonSlice · IGP_FruitTrayLimeHalfSlice · IGP_FruitTrayLimePeel · IGP_FruitTrayLimeSlice · IGP_FruitTrayMintSprig · IGP_FruitTrayOlive · IGP_FruitTrayOrangeHalfSlice · IGP_FruitTrayOrangePeel · IGP_FruitTrayOrangeSlice · IGP_FruitTrayPinkGrapefruitHalfSlice · IGP_FruitTrayPinkGrapefruitSlice · IGP_FruitTrayStrawberryHalf
- Glasses　IGP_GlassCocktail · IGP_GlassCoupe · IGP_GlassFlute · IGP_GlassRocks × 3 · IGP_GlassShot × 2 · IGP_GlassTumbler · IGP_GlassWine

■ IGP_SetCafe — カフェ

コーヒーなどのピッチャー、果物、アイス、温冷台、ラテアートなどの模様のスプレーを使うデザート向け。

- CocktailTools　IGP_Chopsticks · IGP_CoupleStraw · IGP_DessertFork · IGP_IceBucketCube · IGP_IceTongs · IGP_PowderShakerCinnamon · IGP_PowderShakerCocoa · IGP_PowderShakerMatcha · IGP_PowderShakerNutmeg · IGP_PowderShakerSalt · IGP_PowderShakerSugar · IGP_StrawCharcoal · IGP_StrawCoralSpiral · IGP_StrawGrapeSpiral · IGP_StrawIvory · IGP_StrawJade · IGP_StrawLightBlue · IGP_StrawMintPinstripe · IGP_StrawPink · IGP_StrawRaspberrySpiral · IGP_StrawSodaSpiral · IGP_StrawWhite · IGP_StrawYellow
- DrinkSupply　IGP_BlackTeaPot · IGP_BottleAppleJuice · IGP_BottleCoffeeLiqueur · IGP_BottleCranberryJuice · IGP_BottleCreamLiqueur · IGP_BottleHoneySyrup · IGP_BottlePassionFruitSyrup · IGP_BottlePeachLiqueur · IGP_BottlePineappleJuice · IGP_BottleRaspberrySyrup · IGP_BottleRedWine · IGP_BottleSake · IGP_BottleSimpleSyrup · IGP_BottleUmeshu · IGP_BottleWhiskey · IGP_BottleWhiteWine · IGP_KyusuGreenTea · IGP_OolongPot · IGP_PitcherBarleyTea · IGP_PitcherBlackTea · IGP_PitcherCoffee · IGP_PitcherCream · IGP_PitcherGreenTea · IGP_PitcherHotCoffee · IGP_PitcherHotMilk · IGP_PitcherMilk · IGP_PitcherOolongTea · IGP_PitcherOrangeJuice · IGP_PitcherSparklingWater
- Extras　IGP_DrinkCard × 3 · IGP_PlateCool · IGP_PlateHeat · IGP_StabilizedTray
- Garnish　IGP_FruitTrayLemonHalfSlice · IGP_FruitTrayMintSprig · IGP_FruitTrayOrangeSlice · IGP_FruitTraySoftServe · IGP_FruitTrayStrawberry · IGP_FruitTrayStrawberryHalf · IGP_FruitTrayVanillaIceCream
- Glasses　IGP_GlassCup × 3 · IGP_GlassMug × 3 · IGP_GlassParfait × 3 · IGP_GlassTumbler × 3 · IGP_GlassWine × 2 · IGP_GlassYunomi × 2
- _Parts/SurfacePatterns　IGP_PatternSpray0 · IGP_PatternSpray2 · IGP_PatternSpray4 · IGP_PatternSpray8 · IGP_PatternSpray9

■ IGP_SetParty — パーティー

タワーの頂上へ注げる高さと、周囲にグラスを受け渡す空間を確保。

- CocktailTools　IGP_IceBucketCube · IGP_IceTongs
- Dispensers　IGP_BeerBarrelTap
- DrinkSupply　IGP_BottleAppleJuice · IGP_BottleGingerAle · IGP_BottleRedWine × 2 · IGP_BottleSake · IGP_BottleSparklingWine × 2 · IGP_BottleUmeshu · IGP_BottleWhiteWine × 2 · IGP_PitcherBarleyTea · IGP_PitcherOolongTea · IGP_PitcherOrangeJuice · IGP_PitcherSparklingWater
- Extras　IGP_DrinkCard × 3 · IGP_StabilizedTray
- Garnish　IGP_FruitTrayCherry · IGP_FruitTrayOrangeSlice · IGP_FruitTrayPineappleSlice · IGP_FruitTrayPinkGrapefruitSlice · IGP_FruitTrayStrawberry · IGP_FruitTrayStrawberryHalf
- Glasses　IGP_ChampagneTower · IGP_GlassBeerMug × 6 · IGP_GlassTumbler × 6 · IGP_GlassWine × 6

■ IGP_SetIzakaya — 居酒屋

1卓4人分。ビールやハイボールを自分で注ぎ、缶は樹脂の箱へ。

- Cans　IGP_CanCola × 2 · IGP_CanGingerAle × 2 · IGP_CanSparklingWater × 2 · IGP_TrashBoxPlastic
- CocktailTools　IGP_IceBucketCube · IGP_IceTongs
- Dispensers　IGP_BeerTap
- DrinkSupply　IGP_BlackTeaPot · IGP_BottleBeerDry · IGP_BottleBeerIPA · IGP_BottleBeerKuro · IGP_BottleBeerNama · IGP_BottleSake · IGP_BottleUmeshu · IGP_BottleWhiskey · IGP_KyusuGreenTea · IGP_OolongPot · IGP_PitcherBarleyTea · IGP_PitcherGreenTea · IGP_PitcherOolongTea · IGP_PitcherOrangeJuice · IGP_PitcherWater
- Extras　IGP_DrinkCard × 3 · IGP_StabilizedTray
- Garnish　IGP_FruitTrayLemonSlice · IGP_LemonPeel
- Glasses　IGP_GlassBeerMug × 4 · IGP_GlassTumbler × 4 · IGP_GlassYunomi × 2

■ IGP_SetHome — 自宅

缶9種、レシピ本、木のゴミ箱があります。材料を並べるならマットを追加。

- Cans　IGP_CanBeerDry · IGP_CanBeerIPA · IGP_CanBeerKuro · IGP_CanBeerNama × 2 · IGP_CanCola × 2 · IGP_CanEnergyDrink · IGP_CanGingerAle · IGP_CanSparklingWater · IGP_TrashBoxWood
- CocktailTools　IGP_BarSpoon · IGP_Chopsticks · IGP_CoupleStraw · IGP_DessertFork · IGP_IceBucketCube · IGP_IceTongs · IGP_Jigger30_60 · IGP_MeasuringCup · IGP_PowderShakerMatcha · IGP_PowderShakerSalt · IGP_PowderShakerSugar · IGP_Shaker · IGP_StrawCharcoal · IGP_StrawJade · IGP_StrawPink · IGP_StrawWhite
- DrinkSupply　IGP_BottleAppleJuice · IGP_BottleBeerDry · IGP_BottleBeerIPA · IGP_BottleBeerKuro · IGP_BottleBeerNama · IGP_BottleCidre · IGP_BottleCranberryJuice · IGP_BottleGin · IGP_BottleLemonJuice · IGP_BottleLiqueurBlue · IGP_BottleLiqueurGreen · IGP_BottleLiqueurRed · IGP_BottlePineappleJuice · IGP_BottleRedWine · IGP_BottleSake · IGP_BottleSimpleSyrup · IGP_BottleSparklingWine · IGP_BottleTequila · IGP_BottleUmeshu · IGP_BottleVodka · IGP_BottleWhiskey · IGP_BottleWhiteRum · IGP_BottleWhiteWine · IGP_KyusuGreenTea · IGP_PitcherBarleyTea · IGP_PitcherBlackTea · IGP_PitcherCoffee · IGP_PitcherGreenTea · IGP_PitcherHotCoffee · IGP_PitcherHotMilk · IGP_PitcherMilk · IGP_PitcherOolongTea · IGP_PitcherOrangeJuice · IGP_PitcherSparklingWater · IGP_PitcherWater
- Extras　IGP_DrinkCard × 3 · IGP_PlateCool · IGP_PlateHeat · IGP_RecipeBook · IGP_StabilizedTray
- Garnish　IGP_FruitPlate · IGP_LemonPeel
- Glasses　IGP_GlassBeerMug × 4 · IGP_GlassCup × 4 · IGP_GlassMug × 4 · IGP_GlassRocks × 2 · IGP_GlassTumbler × 4 · IGP_GlassWine × 4 · IGP_GlassYunomi × 2

■ IGP_SetGathering — 集会

壁付けディスペンサー8台の内訳は次のとおりです。

中身＝緑茶・炭酸水・ジンジャーエール・オレンジジュース・コーラ　手に持ったグラスで受ける量＝それぞれグラスの8割まで　グラスを置き、手ぶらでレバーを操作したときの吐出量＝各30 mL
中身＝ウイスキー　手に持ったグラスで受ける量＝45 mL　グラスを置き、手ぶらでレバーを操作したときの吐出量＝45 mL
中身＝赤ワイン・白ワイン　手に持ったグラスで受ける量＝各120 mL　グラスを置き、手ぶらでレバーを操作したときの吐出量＝各120 mL

- Cans　IGP_TrashBoxSteel
- CocktailTools　IGP_IceBucketCube · IGP_IceTongs · IGP_StrawCharcoal · IGP_StrawJade · IGP_StrawPink · IGP_StrawWhite
- Dispensers　IGP_BeerTap · IGP_LiquorDispenser × 8
- DrinkSupply　IGP_BottleSake · IGP_BottleUmeshu · IGP_PitcherBarleyTea · IGP_PitcherOolongTea
- Extras　IGP_DrinkCard × 3 · IGP_StabilizedTray
- Glasses　IGP_GlassBeerMug × 4 · IGP_GlassTumbler × 10 · IGP_GlassWine × 4

【06】 Unity の設定ツール

メニューは Unity 上部の Irise にあります。Irise > Language／言語 で日本語か English を選び、再コンパイルを待つとメニュー名も切り替わります。通常の設置に使うのは次の2か所です。

■ テーブルコライダー

Hierarchy で机を選び、Irise > ワールド配置 > テーブルコライダー自動設定 を開きます。対象の台数を確認して設定してください。棚板が複数あるときの選び方、手動での設定、グラスを置いて確かめる手順は机にグラスを置けるようにするにあります。

■ リスポーン設定

Irise > シーン配置物の管理 > リスポーン設定。対象の名前・場所・待ち秒数で一覧を絞ります。行の名前を押すとシーン内の実物を選択できます。缶だけを変更する例では IGP_CanCola を検索し、場所が目的の棚か確認してその行の秒数を変えます。行単位の下限は20秒。一括設定のスライダーは20～1800秒で、適用時に表示中の対象の有効・延長・秒数をすべて書き込みます。

■ ワールド配置

メニュー＝プレハブを配置　設定方法＝シーンに追加したい完成品を選ぶ。配置後は天板や棚に高さを合わせる。
メニュー＝シャンパンタワー　設定方法＝元にするグラスと段数を選び「タワーをシーンに配置」。最上段に注いで確認。
メニュー＝果物のバット　設定方法＝果物、個数、並べ方を選んでトレーを作成。
メニュー＝ディスペンサー　設定方法＝飲み物と吐出量を選び、壁面をドラッグして配置。定量を選ぶと指定した分量で止まり、「8割まで」を選ぶと手に持った器の8割まで注ぐ。

■ 器と小物

メニュー＝グラスを作る　用途＝断面を指定して液体を受けるグラスを作る。
メニュー＝ボトルモデルを作る　用途＝瓶の外形を作る。
メニュー＝飲み物ラベル　用途＝瓶や缶のラベルを編集。Hierarchy の対象の右クリックからも開ける。
メニュー＝模様のスプレー　用途＝器に付ける表面模様を作る。
メニュー＝作者のドリンクカード　用途＝飲み物の保存データを入れ、客に配る読取専用カードを作成。
メニュー＝氷や果物の大きさ　用途＝選択した氷・果物を調整。
メニュー＝選んだ果物を飾りにする　用途＝選んだ果物モデルを器に載せられる飾りにする。
メニュー＝フルーツ盛り合わせの皿　用途＝皿の形と大きさ、果物と個数を選んで盛り合わせを作る。「盛り直す」で盛り付けが変わる。

Hierarchy の 右クリック > Irise > 瓶の口 はポアラーまたは開いた口を選ぶ操作です。

■ アバターにドリンクカードを付ける

同梱の IriseDrinkCardSender.unitypackage は、ワールドではなく自分のアバターのプロジェクトに読み込みます。Modular Avatar 1.12 以上が必要です。

1. ワールドでドリンクカードの背面から「ドリンクのパスワード」を開き、文字列をコピーします。
2. アバターのプロジェクトで Irise > アバター > ドリンクカードをアバターに付ける を開き、アバターを選びます。
3. 名前（日本語・英語）を入れ、パスワードを貼り付けて サークルメニューに追加 を押します。
4. アバターをアップロードします。ワールドで白紙のカードを右手に持ち、メニューで飲み物を選ぶと、カードに書き込まれます。送信は2回で自動で止まります。

■ 飲み物とカクテル

オリジナルレシピは カクテルを作る を開き、名前、使用する器、材料と注ぐ順を設定して レシピ帳に登録 を押します。追加した処方が名前判定の候補になります。

メニュー＝飲み物を作る　用途＝色、味、香り、炭酸、アルコールなどを設定して材料を作る。
メニュー＝飲み物・フレーバー管理　用途＝作成済みの材料と香りを一覧で確認。
メニュー＝カクテル名の優先度　用途＝似た処方にどの名前を優先するか設定。
メニュー＝JSON からプレハブを作る　用途＝飲料の定義ファイルからプレハブを作成。

新規の自作カードやバット、バットの設定は Assets/IriseGourmetUser/ で確認できます。既存のカードやバットを更新した場合は元の保存先に残ります。「シーン配置物の管理 > 選択した配置物から古い液体部品を削除」は旧部品の整理用です。

【07】 困ったとき・利用と配布

症状＝グラスが沈む、浮く、天板の端でだけ落ちる　確認方法・対処方法＝シーンの机を選んで自動設定をやり直し、選んだ面の高さが天板と合っているか確かめます。手動で設定した場合は Collider が有効か、Is Trigger がオフか、コライダーの上面が天板と合っているかを確認します。
症状＝マットの代わりに机を使うと「近くに置く所がありません」　確認方法・対処方法＝手の届く位置にマットを置くか、足元より0.2 m以上高い天板の前に立って呼び直します。天板の非トリガーのコライダーには Default、Environment、PickupNoEnvironment が使えます。
症状＝「材料を呼ぶ」で一部だけ来る　確認方法・対処方法＝レシピに対応する実物をシーンに配置したか確認。使用中なら点線をたどり、元の棚に返したあと再試行します。Play 中に在庫を編集した場合は Play を開始し直します。
症状＝クリックしても本を操作できない　確認方法・対処方法＝デスクトップでは本を読みやすい角度で手放し、左ページの項目をクリックします。
症状＝「こぼす」と表示される　確認方法・対処方法＝ボタンを放し、受ける器の側面から口へ照準を移し、「注ぐ」が出てから押します。デスクトップで注ぐ操作
症状＝缶がゴミ箱に戻らない　確認方法・対処方法＝缶の元の位置を覚え、箱の口のすぐ近くで手を放して試します。複数の箱を同じ親に置いたら、Hierarchy 上でそれぞれ別の名前にします。
症状＝置いた物がいつまでも戻らない　確認方法・対処方法＝対象の行の自動返却と待ち時間を確認。初期位置から動かして放し、持ち主がその場を離れて試します。スタッフ用は30分です。
症状＝ストローで飲めない　確認方法・対処方法＝下端が液面より下にあるか確認。
症状＝SDK や Irise メニューがない　確認方法・対処方法＝VCC の Manage Project で Worlds SDK を確認し、Unity Console の最初の赤い C# または UdonSharp エラーを開きます。

■ α v1〜v7からβ1に更新できますか？
上書きでは更新できません。β1はα v1〜v7と互換性がありません。
元のプロジェクトを保管し、新しい Worlds プロジェクトで設置と Variant を作り直してください。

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

【08】 配置数・互換性・用語

器や道具の配置数　グラスや道具はそれぞれ Udon で動作します。トレーに果物を並べた場合も、果物ごとに処理されます。IGP_ALLInOne で使いたい品を選び、実際のワールドではセットの用途と人数に合わせてグラス・果物・氷の数を決めてください。セットから品を外すときは、完成品ごとに外します。材料を外した分だけ、レシピ本で呼び出せる在庫も減ります。

PC と Quest での動作確認　ClientSim で設置を確認したら、Windows の VRChat で2人分の操作と返却を試してください。Quest 単体では Android ビルドを使い、本の文字と液面が両眼で見えるか、道具に手が届くかを確かめます。複数の器や炎が同時に見える場面では描画負荷も確認します。すべての道具を同時に操作したときの動作と実機での負荷は未確認です。標準の設置手順

α v1〜v7との互換性　β1では構成と名前が変わりました。α v1〜v7の配置や Variant を使っている場合は、プロジェクトのコピーで移行してください。 移行手順

用語＝コライダー　この製品での意味＝当たり判定の形。天板の上面でグラスの底を支える。
用語＝トリガー　この製品での意味＝接触を検出する範囲。天板の支持面では Is Trigger をオフにする。
用語＝Pickup・Use・Interact　この製品での意味＝Pickup は持つ物、Use は手に持った物を使う操作、Interact はタップなどに働きかける操作。
用語＝持ち主　この製品での意味＝VRChat でその物の同期を担当するプレイヤー。手放した後も所有権が残る場合がある。
用語＝リスポーン　この製品での意味＝道具が最初に置かれた位置に戻り、状態も元に戻ること。
用語＝セットプレハブ　この製品での意味＝スタッフ用やセルフサービス用に、器や道具などをまとめて配置したもの。
用語＝器・ポアラー　この製品での意味＝器は液を受けるもの、ポアラーは瓶口の注ぎ具。
用語＝バット・マット　この製品での意味＝バットは果物を並べる皿。バーマットは作業台で材料を受け取り片付ける場所。
用語＝タップ・ディスペンサー　この製品での意味＝タップはレバーで液を流す供給装置。壁付けディスペンサーは、設定した分量を自動で量って注ぐ装置。
用語＝ジガー・フレア　この製品での意味＝ジガーは両口の計量カップ。フレアは道具を投げてキャッチする技。
用語＝風味・ドリンクカード　この製品での意味＝風味は液体の味や香り。カードは飲み物の情報を記録し、記録した飲み物を作成したり、材料を自分で加えて再現したりする道具。

【09】 クレジットと利用条件

■ アセット作成者
Kagerou (Irise)

■ カクテルのデータ
カクテルの処方はパブリックドメインの歴史資料などを基にしています
資料の一覧はカクテル DB の出典をご覧ください
データの利用条件はカクテルデータの利用条件をご覧ください

■ フォント
- BIZ UDPGothic : Copyright 2022 The BIZ UDGothic Project Authors (https://github.com/googlefonts/morisawa-biz-ud-mincho)

SIL Open Font License 1.1で配布されています。ライセンスの全文はパッケージのPrefab/Extras/TasteSensor/OFL.txtとEditor/DrinkLabel/Fonts/OFL.txtにあります

■ 使用しているツール
- UdonSharp
- VRChat SDK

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

https://uv-license.com/ja/license?utf8=%E2%9C%93&pcu=true&ccu=true&ddw=true&dmd=true&seu=true&veu=true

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

【10】 更新履歴

■ β6 (2026/12)

レシピ本から白紙のカードを呼べるようにし、フルーツ盛り合わせの皿の果物が取れない不具合などを直しました。

β5以前から更新する方へ
- 自作カード・バット・設定は製品フォルダー内にもあります。削除や上書きの前に更新手順を確認し、プロジェクトのコピーで作業してください。

■ 追加・変更

- レシピ本の「カードに写す」を、白紙のカードを持たずに押すと、棚の白紙のカードが目の前に来て、表示中の処方が写るようにしました。
- 紅茶のポット（IGP_BlackTeaPot）と烏龍茶のポット（IGP_OolongPot）を竹札付きで追加し、カフェ・居酒屋のセットに入れました。
- 温かい飲み物の湯気が、四方に広がらず上へ立ちのぼるようにしました。
- 炭酸の缶4種のラベルの品名を大きくしました。

■ 不具合の修正

- フルーツ盛り合わせの皿に盛った果物を手に取れない不具合を直しました。
- 再現モードで材料を多めに注ぐと完成しない不具合を直しました。カードの量を超えた分はグラスに入りません。
- 再現モードで、完成した直後も注ぎ続けると、カードの飲み物の名前が消える不具合を直しました。
- 温かい飲み物のピッチャー5種（コーヒー・紅茶・緑茶・ミルク・お湯）で、液体が蓋の下まで届いていなかったのを直しました。
- シェーカーのフレアで投げ上げたときに、高く上がらない不具合を直しました。
- このほかにも、いくつかの不具合を直しました。

■ β5 (2026/12)

フルーツ盛り合わせの皿を作る窓と、急須・湯呑・保温ピッチャーを追加し、ほかの人が持った物の位置の同期を新しくしました。

β4以前から更新する方へ
- 自作カード・バット・設定は製品フォルダー内にもあります。削除や上書きの前に更新手順を確認し、プロジェクトのコピーで作業してください。

■ 追加・変更

- フルーツ盛り合わせの皿を作る窓（Irise > 器と小物 > フルーツ盛り合わせの皿）を追加しました。深皿・平皿・脚付きの皿に果物を盛り、「盛り直す」で盛り付けを変えられます。見本の皿を IGP_ALLInOne に入れました。
- ほかの人が持ったり置いたりした物の位置を、持ち主の最新の位置だけで合わせるようにしました。デスクトップで持った物も、すぐにほかの人の画面で手の中に見えます。
- グラスから記録したドリンクカードの再現のヒントにも、作り方を出すようにしました。シェイクした飲み物はシェイク、2種類以上が混ざりきった飲み物はステアです。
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

自分のアバターからドリンクカードへ飲み物を送る道具（アバター用）を同梱しました。

β3以前から更新する方へ
- 自作カード・バット・設定は製品フォルダー内にもあります。削除や上書きの前に更新手順を確認し、プロジェクトのコピーで作業してください。
- バットの縁を低くしました（30 mm）。自作のバットは、果物のバットを作る窓で作り直すと同じ高さになります。

■ 追加・変更

- アバター用の IriseDrinkCardSender.unitypackage を同梱しました。ドリンクのパスワードを貼り付けてボタンを押すと、アバターのメニューに飲み物が加わり、手に持った白紙のカードへ送れます。使い方
- 初めて開いたときの案内から、セットや単品を選んで置けるようにしました。
- マグカップ、パフェグラス、大盃（一升）を追加し、ショットグラスの形を新しくしました。
- 炭酸水の透明なピッチャーと、お湯（100 ℃）の金属のピッチャーを追加しました。
- すべての飾りをバットに10個ずつ盛りました。キュウリ、オリーブ、4種のピール、ソフトクリーム、バニラアイスのバットを追加し、セットの並びを整えました。オリーブは、赤い詰め物をした3つ刺しのピックにしました。
- バースプーンの反対側にフォークを付けました。ストローなどの棒の道具とドリンクカードも、元の場所に戻るようにしました。
- レシピブックの開いたページを、その場の全員で同じにしました。難易度と材料を図で示し、カクテル言葉などの蘊蓄を全レシピに付け、材料も絞り込みの画面から選べるようにしました。
- ドリンクカードの再現のヒントに、飾りと作り方を出すようにしました。
- 飲み物ごとの混ざり方とシェイクの乳化を加え、混ざる途中の模様が上からも見えるようにしました。炭酸の泡は内壁で育ちます。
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

β2から更新する方へ
- β2の自作カード・バット・設定は製品フォルダー内にもあります。削除や上書きの前に01「β2からの更新」を確認し、プロジェクトのコピーで作業してください。
- レモン・ライム・オレンジ・グレープフルーツのピールエッセンスはシトラスピールエッセンス、オレンジ花エッセンスはフラワーエッセンスで代用できます。
- アップルサイダーの瓶と缶はシードル、スローリキュールはベリーリキュール、アマーロはハーブリキュールとシトラスピールエッセンス 1 mL、酒精強化ワインは対応する赤・白ワインが代わりになります。
- 柑橘のピールエッセンスなど、一部の瓶を削除したり 1 本にまとめたりしました。削除した瓶がシーンに残っていると、シーンを開いたときに案内が出て、代わりに使える瓶が表示されます。

既知の不具合
- IGP を入れたプロジェクトを別のフォルダーへ写したり別の PC で開いたりすると、初めて開いたときの読み込みに数時間かかることがあります。途中で Unity を閉じると最初からやり直しになるので、終わるまでお待ちください。次のバージョンで直します。

■ 追加・変更

- ハート型のカップルストローを追加しました。2人で同時に飲めます。
- お箸とデザートフォークを追加しました。つまんだ物を口へ運ぶと食べられます。
- スタビライザー付きのお盆を追加しました。手ぶれをならすので、器を載せて運んでもこぼれにくくなります。
- 200 mL の計量カップを追加しました。
- ガーニッシュに、ライムピール、グレープフルーツピール、オリーブ、キュウリを追加しました。
- 水を飲むと、口の中の味と風味が消えるようにしました(チェイサー)。
- レシピブックの画面を新しくし、五十音のタブでレシピを探せるようにしました。「呼び出し」で、レシピに合ったグラスと道具も呼べます。
- ドリンクカードを裏返すと、作るモードと再現モードが切り替わるようにしました。カードの色は、Irise メニューからワールドでまとめて変えられます。
- 炭酸の飲み物は、ステアしたり氷を後から入れたりすると炭酸が抜けるようにしました。ハイボールは、氷を先に入れて 1 回ステアすると★5 になります。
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

β1から更新する方へ
- シャンパンタワーのグラスの作りを変えたため、β1でタワーのグラスに個別に変えた設定は引き継がれません。設定し直してください。
- 砂糖の粉皿（IGP_DishSugar）を削除しました。塩の粉皿（IGP_DishSalt）を空にして、砂糖の振り出し容器（IGP_PowderShakerSugar）から補充して使ってください。

■ 追加・変更

- トマトジュースの瓶と、トマトジュースを使うレシピを追加しました。
- 梅酒、日本酒、烏龍茶、麦茶をセットに追加し、それを使うレシピも追加しました。
- バー、自宅、居酒屋・ビアガーデンのセットに、水のピッチャーを追加しました。
- IGP_ALLInOne とバーのセットに、持って運べるバーマットを追加しました。
- バースプーンで 5 mL を量れるようにしました。満杯が近づくと、振動と音で知らせます。
- レシピブックの分量を量りやすい量で表示し、原典の分量にも切り替えられるようにしました。
- 全卵を使うレシピは、卵白と卵黄の分量で表示するようにしました。
- カクテルの星の数に、指定どおりにステア・シェイクしたかが反映されるようにしました。
- ドリンクカードを手元で白紙に戻せるようにしました。グラスの縁の飾りも、カードで再現されます。
- 模様のスプレーの霧が丸く広がるようにし、霧の色が模様に合わせて自動で決まるようにしました。IGP_ALLInOne には、模様のスプレーを全種類置いています。
- 果肉、まろやかさ、トマトの味を表示するようにしました。
- ディスペンサーとビールサーバーは、器の8割まで注いで止まるようにしました。2秒以内に注ぎ終わります。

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

液体の描画を、上層・中層・下層を描き分ける3層シェーダーに変更しました。 異なる色の飲み物をそっと注ぎ重ねると、グラスの側面から層の境目が見えます。バースプーンで混ぜると境目が薄れ、色がなじみます。

α v1〜v7から移行する方へ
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
