Irise Gourmet Prefabs β1

VRChat ワールド用の飲み物とバーの道具

写真付きの説明書は同梱の ReadMe/index.html で開けます。
https://shiromac.github.io/IriseGourmetPrefabsReadMe/

まず机の天板にコライダーを設定します。グラスが置けたら、レシピ本とマット、缶とゴミ箱、リスポーンの順に確認できます。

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

最初に、プレイヤーがグラスを置く机を決めます。カウンターの上にグラスが立ち、材料を呼んで片付けられ、使い終えた缶が元の棚に戻れば、机・呼び出し・回収の設置を確認できます。

■ 準備

VRChat Creator Companion（VCC）で Worlds プロジェクトを開きます。新規なら Worlds テンプレートで作成し、VRC Scene Descriptor とスポーン地点があるワールドシーンを開きます。VCC が指定する Unity を使ってください。β1の制作環境は Unity 2022.3.22f1。Worlds SDK に UdonSharp が含まれます。Unity の Assets > Import Package > Custom Package… で zip 内の IriseGourmetPrefabs.unitypackage を全項目インポートします。Console に赤いエラーがあれば、最初のエラーを解消してから進みます。VRChat のワールド作成手順（https://creators.vrchat.com/worlds/creating-your-first-world/）

α v1〜v7からの移行 プロジェクトをバックアップし、そのコピーでα v1〜v7のシーン配置と Assets/IriseGourmetPrefabs を取り除いてからβ1を読み込みます。α v1〜v7の Variant はβ1で作り直してください。

■ 1　机にグラスを置けるようにする

Unity に Irise メニューがまだない方は、初めての導入・α v1〜v7からの移行でパッケージを読み込んでから机を選んでください。

1. Unity の Play を止め、Prefab モードを閉じます。Hierarchy でシーン上の有効な机本体を選択します。カウンターが複数あればまとめて選べます。引き出し式の天板は、一緒に動く天板の子オブジェクトを選びます。
2. Irise > ワールド配置 > テーブルコライダー自動設定 を開き、選択した机を設定（N 台） を押します。棚板など高さが複数出たら、Scene ビューで配膳面を確認し、ワールド座標の高さ（m）と面積（m²）が合う行を押します。別の高さにも物を置く場合は、その面にも繰り返します。
3. 「設定済み。既存の面に置けます。」または「不足していた範囲にコライダーを追加しました。」を確認します。追加した場合、机の子に Table Surface Collider ができます。シーンを保存します。
4. Project の Assets/IriseGourmetPrefabs/Prefab/Glasses/GlassRocks.prefab を天板に立てます。Play してグラスを拾い、中央、端、天板の継ぎ目で手放します。底が見た目の天板に接し、沈んだり浮いたりしなければ次へ進みます。

手動で四角い天板を設定する場合　固定の机の子に Box Collider を付け、Is Trigger をオフにします。Edit Collider で上面と外周を天板に合わせます。製品の接地判定は Default（0）と PickupNoEnvironment（14）の面を見ます。Default は通常のワールドの当たり判定、ツールが生成する14番の面は Pickup 用です。既存の歩行用Colliderは用途に合わせて残せます。VRChat のレイヤーが見つからないときは SDK の Builder でレイヤーと Collision Matrix を設定します。VRChat のレイヤー（https://creators.vrchat.com/worlds/layers/）

天板が見つからない場合　表示中の水平な天板メッシュを選びます。机を固定するか Rigidbody の Is Kinematic を有効にします。親を含めスケールが0の軸を直します。IGP_Table が見つからない場合はパッケージの物理マテリアルを再インポートします。

■ 2　レシピ本とバーマットを置く

1. Project の Assets/IriseGourmetPrefabs/Prefab/ を開きます。Extras/RecipeBook はページが見える位置へ、BarTools/BarMat は客の手が届く天板に水平に置きます。マットの標準サイズは60 × 30 cm。手前と上を空け、瓶を並べる場所を確保します。Sets/SetBar を使う場合は本とマットが入っています。Sets/SetHome は本入りで、マットを足せます。
2. 作りたいレシピの瓶、ピッチャー、飾り、道具をシーンに置き、空の提供グラスを添えます。設置テストには「スクリュードライバー」を使えます。Bottles/BottleVodka、Pitchers/PitcherOrangeJuice、BarTools/BarSpoon を棚へ、Glasses/GlassTumbler を作業台へ置きます。配置した位置が返却先です。本・マット・材料の参照は Play またはビルド時に設定されます。
3. Play してカウンターの前に立ちます。左ページで名前または材料から選び、右ページで分量・手順を読み、材料を呼ぶ を押します。スクリュードライバーではウォッカ45 mL・オレンジジュース105 mLをステアします。呼び出すと棚の瓶・ピッチャー・バースプーンがマットに並びます。未配置の材料はメッセージ、使用中の物は位置を示す点線を確認します。
4. 本の 片付ける はその本で呼んだ物を棚へ戻します。マットの片付けボタンは、誰が呼んだかにかかわらず、その上に置かれた対象物を初期状態に戻します。作りかけのシェーカーは中身も戻るため、先に提供グラスに注ぎます。使用中の道具は手放してから試します。マットは標準で固定です。運べる配膳マットにするには BarMatGrip の プレイヤーが移動できる をオンにし、端の取っ手を持ちます。

操作環境＝VR　ページの選び方＝ページ上の項目を選び、「材料を呼ぶ」を押す。　ワールドで確認すること＝選んだ処方で使う実物がマットに並ぶ。
操作環境＝デスクトップ　ページの選び方＝本をページが見える向きで右クリックして置き、項目と「材料を呼ぶ」を順に左クリックする。　ワールドで確認すること＝右ページの処方が切り替わり、棚の材料がマットに移る。

マットを置かない場合 最寄りのマットがプレイヤーの身長の0.8倍以内（水平距離）にないと、本は前方約半身長の位置で、ほぼ水平な Default または Environment の非Trigger面を探します。手順1の自動生成面だけではこの机検索の対象外です。「近くに置く所がありません」と出たら、マットに近づくか、Default の天板を向いて押し直します。

■ 3　缶とゴミ箱を置き、戻り先を試す

1. Cans/CanBeerNama または Cans/CanCola を未使用の缶が並ぶ場所に立てます。客の手が届く所に Extras/TrashBoxPlastic、TrashBoxSteel、TrashBoxWood のいずれかを置き、投入口の上を空けます。個別の缶とゴミ箱を Inspector で結び付ける作業はありません。
2. 缶を棚から取り、次の表で注ぐ操作と回収を確認します。ここで使う缶は容量350 mL、初期量320 mLです。

確認すること＝缶を開ける　VR のボタン・動作＝缶を持って Use　デスクトップのボタン・動作＝左クリックで持ち、ボタンを離して E　確認できる結果＝タブが開き、回収されるまで開いたままになる。
確認すること＝グラスに注ぐ　VR のボタン・動作＝缶の口をグラスの開口部の上で傾ける　デスクトップのボタン・動作＝グラスの口を狙い、注ぐ表示で Q を長押し　確認できる結果＝缶の残量が減り、グラスの液面が上がる。
確認すること＝飲む　VR のボタン・動作＝缶の飲み口を自分の口元に運び、手前に傾ける　デスクトップのボタン・動作＝「飲む」の表示で左クリック　確認できる結果＝缶の中身を飲み、残量が減る。
確認すること＝棚に戻す　VR のボタン・動作＝ゴミ箱の開口部で手放す　デスクトップのボタン・動作＝開口部の近くで右クリックして放す　確認できる結果＝回収音と演出の後、缶が元の棚に未開封で戻る。

■ 4　リスポーン時間を決める

Irise > シーン配置物の管理 > リスポーン設定 を開き、Hierarchy の名前や場所で絞ります。個別の行で リスポーン、持ち主が近い間は延長、待ち時間（秒） を確認します。複数に適用する場合は表示件数を確認してから一括適用し、シーンを保存します。標準の単品缶は60秒。スタッフ用セットは1800秒、セルフサービス用セットは60秒が対象の器に設定されています。

試し方 缶を棚から移し、ゴミ箱から離れた机に置いてその場を離れます。自動リスポーンが有効なら、待ち時間の終盤に約12秒の予告が出て返却されます。予告中につかむと中断します。「持ち主が近い間は延長」がオンの場合、持ち主の近くで視線の前にある物は延長されます。ゴミ箱経由を有効にした物は最寄りの箱へ向かい、箱のないワールドでは直接戻ります。逆さでの返却に対応する器は、初期位置から動かし、逆さで手放すと予告が始まります。返却ボタン付きの配置では、ボタンを Interact すると予告開始、予告中にもう一度押すと取り消しです。

ワールドの場外落下は別設定です。VRC Scene Descriptor の Respawn Height – Y と Object Behaviour At Respawn を確認し、落ちた Pickup を初期位置へ戻したい場合は Respawn を選びます。 VRC Scene Descriptor（https://creators.vrchat.com/worlds/components/vrc_scenedescriptor/）

■ 5　PC と Quest 単体で確認する

- Unity　Play で ClientSim を起動し、設置、ページ選択、注ぐ操作、缶の回収を試します。ClientSim は Unity 内で行う予備確認です。 ClientSim（https://creators.vrchat.com/worlds/clientsim/）
- PC　Windows を選び、VRChat SDK > Show Control Panel > Builder で Build & Test。Clients を2にし、片方で缶を開けて注ぐ・捨てる間、もう片方から位置、液面、戻った缶を確認します。 Build & Test（https://creators.vrchat.com/worlds/udon/using-build-test/）
- Quest 単体　Unity に Android Build Support を入れ、Android 対象にします。開発者モードの Quest を USB 接続し、デバッグを許可します。初回は端末の VRChat を一度起動して終了し、端末をロックせず Builder から Build & Test。両眼で本の文字と液面を読み、取っ手、缶、ゴミ箱を操作します。 Android Build & Test（https://creators.vrchat.com/platforms/android/build-test-mobile/）
- 両方へ公開　Windows 向けと Android 向けのワールドを同じ Blueprint ID にビルド・アップロードします。同期するシーン配置を両方で揃えます。 Cross-platform setup（https://creators.vrchat.com/platforms/android/cross-platform-setup/）

【02】 ワールドでの操作ガイド

操作したい項目を選ぶと、VR・デスクトップそれぞれの操作表を開けます。VRの Grab はつかむ操作、Use は持った道具を使う操作、Interact はレバーなどを動かす操作です。

■ 道具を持つ・使う・置く

■ VR

対象・条件＝持ちたい道具　操作ボタン・動作＝Grab でつかむ　起こること＝道具を手に持つ。
対象・条件＝手に持った道具　操作ボタン・動作＝手放す（Drop）　起こること＝手から離れる。机に置くときは天板の上で放す。
対象・条件＝手に持った道具の機能　操作ボタン・動作＝Use　起こること＝道具に表示された操作を行う。長押しが必要な操作は以下の表に記載。
対象・条件＝レバー・ワールド内のボタン　操作ボタン・動作＝Interact またはUIボタンを押す　起こること＝狙ったスイッチや画面の項目が反応する。

■ デスクトップ

対象・条件＝持ちたい道具　操作ボタン・動作＝道具を狙って左クリックし、ボタンを離す　起こること＝道具を手に持つ。
対象・条件＝手に持った道具　操作ボタン・動作＝右クリック　起こること＝手から離れる。机に置くときは天板の上で放す。
対象・条件＝手に持った道具の機能　操作ボタン・動作＝左クリック　起こること＝道具に表示された操作を行う。長押しが必要な操作は以下の表に記載。
対象・条件＝レバー・ワールド内のボタン　操作ボタン・動作＝対象を狙って左クリック　起こること＝狙ったスイッチや画面の項目が反応する。
対象・条件＝手に持った道具　操作ボタン・動作＝ホイールで前後に動かす。I/K、J/L、U/O で各軸を回す　起こること＝机に置く前に距離と向きを合わせられる。
対象・条件＝シェーカー本体、粉・エッセンスの振り出し瓶、スプーン、トング、ピック、ペストル　操作ボタン・動作＝マウスの中央ボタンを押し続ける　起こること＝道具の操作補助を一時停止して、手元の位置や向きを調節できる。

VRChat 公式のキーボード・マウス操作（https://docs.vrchat.com/docs/keyboard-and-mouse）

■ 注ぐ・こぼす・飲む

■ VR

対象・条件＝棚の瓶　操作ボタン・動作＝Grab で持つ　起こること＝瓶が手に移る。
対象・条件＝閉じた瓶・未開封の缶を持つ　操作ボタン・動作＝Use を押す　起こること＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
対象・条件＝瓶・ピッチャー・開いた缶をグラスの上に持つ　操作ボタン・動作＝注ぎ口をグラスの口へ向けて傾ける　起こること＝液がグラスに入り、液面が上がる。口を外すと液がこぼれる。
対象・条件＝注いでいる器　操作ボタン・動作＝手で起こす　起こること＝液の流れが止まる。
対象・条件＝飲み物の入ったグラス・缶を持つ　操作ボタン・動作＝開いた飲み口を自分の口元で手前へ傾ける　起こること＝飲み物を飲む。有限の器では残量が減る。
対象・条件＝未開封の炭酸缶　操作ボタン・動作＝振ってから Use で開ける　起こること＝泡が十分にたまっていると開封時に噴き出す。
対象・条件＝ストローを飲み物入りのグラスへ入れる　操作ボタン・動作＝下端を液に浸して手放す　起こること＝ストローが器に残る。下端が液面より上なら深く入れ直す。
対象・条件＝液に浸かったストロー　操作ボタン・動作＝上端に口を近づけて保つ　起こること＝グラスを立てたまま少しずつ飲める。
対象・条件＝エッセンス瓶またはラブポーションと開いた器　操作ボタン・動作＝穴を下に向け、器の上でひと振りする　起こること＝香味液を少量加える。さらに加えるときは振るか、もう一度クリックする。
対象・条件＝飲み物の入ったグラスと相手の口元　操作ボタン・動作＝開いた飲み口を相手の口元に運び、飲む向きに傾ける　起こること＝相手が口元で飲み物を受けられる。有限の器では残量が減る。
対象・条件＝乾杯の音が設定された器　操作ボタン・動作＝持った器を別の器に軽く当てる　起こること＝器が触れた音が鳴る。中の液量で音の高さが変わる。
対象・条件＝グラスの中に立てたバースプーンやストロー　操作ボタン・動作＝棒に沿う位置で瓶を傾ける　起こること＝液が棒に沿って流れると、注いだときの混ざり方や泡立ちが穏やかになる。

■ デスクトップ

対象・条件＝棚の瓶　操作ボタン・動作＝瓶を狙い左クリックし、いったんボタンを離す　起こること＝瓶を持った状態になり、グラスの口を狙える。
対象・条件＝閉じた瓶・未開封の缶を持つ　操作ボタン・動作＝開封だけなら E。飲む・注ぐ操作でも自動で開く　起こること＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
対象・条件＝瓶・ピッチャーでグラスの口を狙い「注ぐ」を表示　操作ボタン・動作＝左クリック長押し　起こること＝グラスに注ぐ。「こぼす」の表示で押すと液はグラスを外れる。
対象・条件＝グラス・缶で別の器の口を狙い「Q 長押しで注ぐ」を表示　操作ボタン・動作＝Q 長押し　起こること＝飲用が主操作の器から、狙った器へ注ぐ。
対象・条件＝注ぎ終える、または「こぼす」が出たとき　操作ボタン・動作＝押している左ボタンまたは Q を離す　起こること＝注ぐ動作が止まり、別の開口部を狙い直せる。
対象・条件＝飲み物の入ったグラス・缶を持つ　操作ボタン・動作＝「飲む」の表示で左クリック　起こること＝飲み物を飲む。有限の器では残量が減る。
対象・条件＝「Q で飲む」が表示された注ぐ道具　操作ボタン・動作＝Q を押す　起こること＝道具の中の飲み物を飲む。
対象・条件＝ストローを飲み物入りのグラスへ入れる　操作ボタン・動作＝器の口を狙い、置き先の表示で左クリック　起こること＝ストローが器に残る。下端が液面より上なら深く入れ直す。
対象・条件＝液に浸かったストロー　操作ボタン・動作＝上端までアバターの頭を近づける　起こること＝グラスを立てたまま少しずつ飲める。
対象・条件＝エッセンス瓶またはラブポーションと開いた器　操作ボタン・動作＝器の口を狙って左クリック　起こること＝香味液を少量加える。さらに加えるときは振るか、もう一度クリックする。
対象・条件＝乾杯の音が設定された器　操作ボタン・動作＝持った器を別の器に近づけて触れ合わせる　起こること＝器が触れた音が鳴る。中の液量で音の高さが変わる。
対象・条件＝グラスの中に立てたバースプーンやストロー　操作ボタン・動作＝棒に沿って液が入るように配置し、瓶で開口部を狙って左クリック長押し　起こること＝液が棒に沿って流れると、注いだときの混ざり方や泡立ちが穏やかになる。

ビール瓶・ピッチャーは繰り返し注げます。缶には有限・無限の両方があります。

■ サーバーから注ぐ・タワーに注ぐ

壁付けディスペンサーは、瓶を手に取って量らずに、設定した量を簡単に注げる道具です。定量設定では操作するたびに同じ分量、満杯設定では手に持った器の空き容量に合わせて注ぎます。

■ VR

対象・条件＝壁付けディスペンサーと手に持ったグラス　操作ボタン・動作＝器の口を注ぎ口の真下へ入れる　起こること＝定量設定では指定した分量を注いで自動停止。満杯設定ではグラスの空き容量分を注ぐ。
対象・条件＝手に器を持たず、壁付けディスペンサーの下に器を置く　操作ボタン・動作＝ディスペンサーを Interact　起こること＝グラスを手に持たずに操作した標準の単品は30 mLを注いで止まる。ワールドの設定により吐出量は変わる。
対象・条件＝固定タップの注ぎ口の下にグラスを置く　操作ボタン・動作＝レバーを Interact　起こること＝標準で5秒間流れる。途中で同じレバーを操作すると止まる。
対象・条件＝ビアタップと手に持ったグラス　操作ボタン・動作＝器の口を注ぎ口の真下へ入れる　起こること＝標準設定では空き容量分を注ぐ。
対象・条件＝シャンパンタワー最上段の杯　操作ボタン・動作＝瓶の口を合わせて傾ける　起こること＝頂上の杯が満ちると、あふれた液が下の段へ流れる。

■ デスクトップ

対象・条件＝壁付けディスペンサーと手に持ったグラス　操作ボタン・動作＝グラスを持って注ぎ口を狙い、左クリック　起こること＝定量設定では指定した分量を注いで自動停止。満杯設定ではグラスの空き容量分を注ぐ。
対象・条件＝手に器を持たず、壁付けディスペンサーの下に器を置く　操作ボタン・動作＝ディスペンサーを左クリック　起こること＝グラスを手に持たずに操作した標準の単品は30 mLを注いで止まる。ワールドの設定により吐出量は変わる。
対象・条件＝固定タップの注ぎ口の下にグラスを置く　操作ボタン・動作＝レバーを狙って左クリック　起こること＝標準で5秒間流れる。途中で同じレバーを操作すると止まる。
対象・条件＝ビアタップと手に持ったグラス　操作ボタン・動作＝グラスを持って注ぎ口を狙い、左クリック　起こること＝標準設定では空き容量分を注ぐ。
対象・条件＝シャンパンタワー最上段の杯　操作ボタン・動作＝瓶で杯の口を狙い、左クリック長押し　起こること＝頂上の杯が満ちると、あふれた液が下の段へ流れる。

■ 分量を量る

■ VR

対象・条件＝ジガーの大小のカップ　操作ボタン・動作＝使いたい側を上にして置く　起こること＝上を向いたカップで量れる。上下のカップの中身は独立している。
対象・条件＝机に立てたジガーと瓶　操作ボタン・動作＝瓶を傾け、液面が目盛りに達したら起こす　起こること＝必要な量がジガーに残る。透明な液は内壁の濡れた境目で読む。
対象・条件＝量り終えたジガーとグラス・シェーカー　操作ボタン・動作＝ジガーを持って受ける器へ傾ける　起こること＝量った液が受ける器へ移る。

■ デスクトップ

対象・条件＝ジガーの大小のカップ　操作ボタン・動作＝ジガーを持って E で上下反転し、右クリックで置く　起こること＝上を向いたカップで量れる。上下のカップの中身は独立している。
対象・条件＝机に立てたジガーと瓶　操作ボタン・動作＝ジガーの口を狙い、左クリック長押し。目盛りで離す　起こること＝必要な量がジガーに残る。透明な液は内壁の濡れた境目で読む。
対象・条件＝量り終えたジガーとグラス・シェーカー　操作ボタン・動作＝ジガーを持ち、受ける器の口を狙って「注ぐ」で左クリック長押し　起こること＝量った液が受ける器へ移る。

30/45 mL 型と30/60 mL 型があります。中間目盛りは30 mL 側が10・20、45 mL 側が15・30、60 mL 側が15・30・45 mL。縁まで入れるとその側の容量になります。

■ 層を混ぜる・シェイクする

■ VR

対象・条件＝バースプーンと開いたグラス　操作ボタン・動作＝スプーンの先を液に入れ、内壁に沿って円を描く　起こること＝液の層の境目が薄れ、色と味が混ざる。
対象・条件＝バースプーンを器内に残す　操作ボタン・動作＝器の中で手放す　起こること＝スプーンが器内に残る。静止したスプーンはかき混ぜる動作をしない。
対象・条件＝2ピース式の本体とふた　操作ボタン・動作＝逆さにしたふたの口を本体の口に合わせて放す　起こること＝部品がつながり、密閉して振れる。
対象・条件＝密閉したシェーカー　操作ボタン・動作＝手に持って振る　起こること＝中の材料が混ざる。
対象・条件＝2ピース式を開く　操作ボタン・動作＝左右の手で部品を持ち、引き離す　起こること＝本体の広い口から注げる。
対象・条件＝3ピース式の本体・ストレーナー・キャップ　操作ボタン・動作＝本体の広い口で材料を受け、ストレーナー、キャップの順に合わせる　起こること＝密閉して振れる。キャップだけを外すと細い注ぎ口が開く。

■ デスクトップ

対象・条件＝バースプーンと開いたグラス　操作ボタン・動作＝スプーンで器の口を狙い、左クリック長押し　起こること＝液の層の境目が薄れ、色と味が混ざる。
対象・条件＝バースプーンを器内に残す　操作ボタン・動作＝「Q で置く」で Q　起こること＝スプーンが器内に残る。静止したスプーンはかき混ぜる動作をしない。
対象・条件＝2ピース式の本体とふた　操作ボタン・動作＝本体を持ち、ふたを近くに置き、開閉表示で E　起こること＝部品がつながり、密閉して振れる。
対象・条件＝密閉したシェーカー　操作ボタン・動作＝「Q 長押しで振る」で Q 長押し。離すと停止　起こること＝中の材料が混ざる。
対象・条件＝2ピース式を開く　操作ボタン・動作＝本体を持ち、開閉表示で E　起こること＝本体の広い口から注げる。
対象・条件＝ストレーナー装着済みの3ピース本体　操作ボタン・動作＝本体を持ち、キャップが近くにある状態で E　起こること＝キャップが開閉する。外すとストレーナーの細い口から注げる。
対象・条件＝本体を手動で回す　操作ボタン・動作＝マウス中央ボタンを押しながら動かす　起こること＝手動回転中は自動の注ぎ・シェイクが止まる。

■ 果肉を濾す・氷や果物を残す

■ VR

対象・条件＝カクテルストレーナーと注ぐ側の器　操作ボタン・動作＝穴あき板を器の口に載せて放す　起こること＝注いでも氷や果物は元の器に残り、果肉が濾される。
対象・条件＝茶こしと受ける側のグラス　操作ボタン・動作＝網を縁で放すか、注ぐ間は開口部の上に保持する　起こること＝網を通った液の果肉が減り、果肉によるとろみも下がる。

■ デスクトップ

対象・条件＝カクテルストレーナーと注ぐ側の器　操作ボタン・動作＝ストレーナーで器の口を狙い、取り付け表示で左クリック　起こること＝注いでも氷や果物は元の器に残り、果肉が濾される。
対象・条件＝茶こしと受ける側のグラス　操作ボタン・動作＝茶こしで開いたグラスの口を狙い、取り付け表示で左クリック　起こること＝網を通った液の果肉が減り、果肉によるとろみも下がる。

■ 氷を入れる・削る・冷やす

■ VR

対象・条件＝丸氷・角氷・クラッシュアイスにトングの先を向ける　操作ボタン・動作＝氷に先端を当てて Use　起こること＝トングが氷をつかむ。
対象・条件＝氷をつかんだトングとグラス　操作ボタン・動作＝先端を器の中に入れ、もう一度 Use　起こること＝氷が器に入る。液に浮き、器を運ぶと一緒に動く。
対象・条件＝手に持った氷　操作ボタン・動作＝器の中で手放す　起こること＝トングを使わずに氷を入れられる。
対象・条件＝アイスピックと氷　操作ボタン・動作＝爪で突く、または先端を当てて Use　起こること＝突くたびに直径が1%ずつ小さくなる。最小サイズに達すると止まる。

■ デスクトップ

対象・条件＝丸氷・角氷・クラッシュアイスにトングの先を向ける　操作ボタン・動作＝氷を狙って左クリック　起こること＝トングが氷をつかむ。
対象・条件＝氷をつかんだトングとグラス　操作ボタン・動作＝グラスの口を狙い「氷を入れる」で左クリック　起こること＝氷が器に入る。液に浮き、器を運ぶと一緒に動く。
対象・条件＝手に持った氷　操作ボタン・動作＝置き先の目印を器内に合わせ、左クリック　起こること＝トングを使わずに氷を入れられる。
対象・条件＝アイスピックと氷　操作ボタン・動作＝氷にひし形を合わせて左クリック　起こること＝突くたびに直径が1%ずつ小さくなる。最小サイズに達すると止まる。

4 °Cより温かい飲み物では氷が溶けます。溶けた水が飲み物に加わり、温度が下がります。

■ 飾る・つぶす・食べる

■ VR

対象・条件＝果物・ミントとピンセット　操作ボタン・動作＝先端を素材に当てて Use　起こること＝ピンセットが素材をつかむ。手で直接持つこともできる。
対象・条件＝ピンセットで持った素材とグラス　操作ボタン・動作＝器の中または対応する縁で Use　起こること＝器に素材が入るか、縁に飾りが付く。縁の飾りは器と一緒に動く。
対象・条件＝手で持った飾り　操作ボタン・動作＝取り付けたい位置で放す　起こること＝狙った位置に飾りが付く。
対象・条件＝器内の果物・ミントとペストル　操作ボタン・動作＝ペストルで素材を底や内壁に押し付ける　起こること＝押した素材が果汁またはミント液に変わる。
対象・条件＝手で持った食用の果物　操作ボタン・動作＝果物を自分の口に運ぶ　起こること＝食べた素材の味が口に残る。素材は設定時間後に戻る。

■ デスクトップ

対象・条件＝果物・ミントとピンセット　操作ボタン・動作＝素材を狙って左クリック　起こること＝ピンセットが素材をつかむ。手で直接持つこともできる。
対象・条件＝ピンセットで持った素材とグラス　操作ボタン・動作＝器内の丸、または縁のひし形を狙って左クリック　起こること＝器に素材が入るか、縁に飾りが付く。縁の飾りは器と一緒に動く。
対象・条件＝手で持った飾り　操作ボタン・動作＝器内または縁の目印に合わせて左クリック　起こること＝狙った位置に飾りが付く。
対象・条件＝器内の果物・ミントとペストル　操作ボタン・動作＝器内の素材にひし形を合わせ、「つぶす」で左クリック　起こること＝押した素材が果汁またはミント液に変わる。
対象・条件＝手で持った食用の果物　操作ボタン・動作＝置き先の目印がない所で左クリック長押し　起こること＝食べた素材の味が口に残る。素材は設定時間後に戻る。

■ 粉を振る・グラスの縁に粉を付ける

縁取りと、飲み物に粉を振り入れる操作はそれぞれ効果が異なります。縁取りでは粉皿に触れた部分に粒が見えます。縁の粉を液に浸すと、溶けた分の味が液に移ります。

■ VR

対象・条件＝塩・砂糖・ココア・シナモン・ナツメグの振り出し容器　操作ボタン・動作＝穴を水平より下に向け、受ける器の上で振る　起こること＝粉が器に入り、中身に素材の味や香りが加わる。
対象・条件＝粉を止める・別の器に移る　操作ボタン・動作＝振るのをやめる　起こること＝粉の放出が止まる。
対象・条件＝縁取りに対応した空のグラスと塩皿・砂糖皿　操作ボタン・動作＝グラスを逆さにし、縁を粉に当てて回す　起こること＝粉に触れた部分に縁取りが付く。付いた場所を味センサーで測れる。
対象・条件＝粉が付いたグラスの縁　操作ボタン・動作＝粉の付いた側を自分の口元に当てる　起こること＝口に触れた位置の粉が減り、塩なら塩味、砂糖なら甘味が口に残る。触れていない側の粉は残る。
対象・条件＝縁に粉が付いたグラスとストロー　操作ボタン・動作＝ストローの下端を液に浸し、上端に口を近づける　起こること＝ストローから飲むと液が減る。縁に口を付けないので、縁の粉は残る。
対象・条件＝模様スプレーがあるワールド　操作ボタン・動作＝対応する器の表面から40 cm以内でノズルを向け、持ったスプレーを Use　起こること＝霧と音が出て、器の表面に設定された模様が付く。

■ デスクトップ

対象・条件＝塩・砂糖・ココア・シナモン・ナツメグの振り出し容器　操作ボタン・動作＝器の口を狙い、左クリックで0.5 mL振り入れる。連続で振るには長押し　起こること＝粉が器に入り、中身に素材の味や香りが加わる。
対象・条件＝粉を止める・別の器に移る　操作ボタン・動作＝左ボタンを離して狙い直す　起こること＝粉の放出が止まる。
対象・条件＝縁取りに対応した空のグラスと塩皿・砂糖皿　操作ボタン・動作＝空のグラスで皿を狙い、左クリック。回すには長押し　起こること＝粉に触れた部分に縁取りが付く。付いた場所を味センサーで測れる。
対象・条件＝粉が付いたグラスの縁　操作ボタン・動作＝グラスを持ち「飲む」で左クリック　起こること＝口に触れた位置の粉が減り、塩なら塩味、砂糖なら甘味が口に残る。触れていない側の粉は残る。
対象・条件＝縁に粉が付いたグラスとストロー　操作ボタン・動作＝ストローの下端を液に浸し、上端に口を近づける　起こること＝ストローから飲むと液が減る。縁に口を付けないので、縁の粉は残る。
対象・条件＝模様スプレーがあるワールド　操作ボタン・動作＝対応する器の表面から40 cm以内でノズルを向け、左クリック　起こること＝霧と音が出て、器の表面に設定された模様が付く。

■ 味見する・味を測る

■ VR

対象・条件＝バースプーンと開いた器の液面　操作ボタン・動作＝スプーンを浸して引き上げ、滴を空いている手の甲に移す　起こること＝液面付近の飲み物を味見用に取る。器内の液量は保たれる。
対象・条件＝滴が付いた手　操作ボタン・動作＝手の甲を自分の口元に運ぶ　起こること＝試料の味と香りが表示される。
対象・条件＝味センサーの先端　操作ボタン・動作＝液の層・グラスの縁・自分の口元へ近づける　起こること＝液では味・香り・温度など、縁では粉、口元では飲食後に残った味を読める。「—」は測れない項目。
対象・条件＝センサーが LIVE のとき　操作ボタン・動作＝Use　起こること＝HOLD で表示を固定する。もう一度押すと LIVE に戻る。

■ デスクトップ

対象・条件＝バースプーンで、ふたや茶こしが液面を覆っていない器を狙う　操作ボタン・動作＝「E で味見」で E　起こること＝液面付近の味と香りが表示される。器内の液量は保たれる。
対象・条件＝味センサーの先端　操作ボタン・動作＝持ったセンサーの先を測りたい位置に合わせる　起こること＝液では味・香り・温度など、縁では粉、口元では飲食後に残った味を読める。「—」は測れない項目。
対象・条件＝センサーが LIVE のとき　操作ボタン・動作＝左クリック　起こること＝HOLD で表示を固定する。もう一度押すと LIVE に戻る。

■ 温める・冷やす・火を付ける

■ VR

対象・条件＝飲み物の入った対応容器と温冷プレート　操作ボタン・動作＝プレートの上で手放す　起こること＝温める台では60 °C、冷やす台では4 °Cに近づく。味センサーで同じ層を測ると温度の変化が分かる。
対象・条件＝バーナーと開いた器の液面　操作ボタン・動作＝Use 長押しで先端を液面へ近づける　起こること＝先端に炎が出る。表面層のアルコール度数が20%以上なら飲み物に火が付く。
対象・条件＝点火中のバーナー　操作ボタン・動作＝Use を離す　起こること＝バーナーの火が消える。点火済みの飲み物は表面のアルコールを消費し、度数が10%まで下がると消火する。
対象・条件＝燃えている飲み物と閉められるふた　操作ボタン・動作＝ふたを閉じる　起こること＝飲み物の火が消える。

■ デスクトップ

対象・条件＝飲み物の入った対応容器と温冷プレート　操作ボタン・動作＝プレートの上で右クリックして置く　起こること＝温める台では60 °C、冷やす台では4 °Cに近づく。味センサーで同じ層を測ると温度の変化が分かる。
対象・条件＝バーナーと開いた器の液面　操作ボタン・動作＝左クリック長押しで先端を液面へ近づける　起こること＝先端に炎が出る。表面層のアルコール度数が20%以上なら飲み物に火が付く。
対象・条件＝点火中のバーナー　操作ボタン・動作＝左ボタンを離す　起こること＝バーナーの火が消える。点火済みの飲み物は表面のアルコールを消費し、度数が10%まで下がると消火する。
対象・条件＝燃えている飲み物と閉められるふた　操作ボタン・動作＝開閉表示で E　起こること＝飲み物の火が消える。

■ レシピを調べる・材料を呼ぶ

■ VR

対象・条件＝レシピ本の左ページ　操作ボタン・動作＝名前・材料のタブや候補を指して選ぶ　起こること＝名前・材料で候補を探せる。選んだレシピの分量と作り方が右ページに出る。
対象・条件＝本の検索欄・材料フィルター・ページ送り　操作ボタン・動作＝検索語を入力、または画面の項目を押す　起こること＝検索条件が変わる。解除で絞り込みを戻し、前後のページや別処方を選べる。
対象・条件＝選んだレシピの「材料を呼ぶ」　操作ボタン・動作＝本のボタンを押す　起こること＝空いている実物の材料と道具が近くのマットに届く。使用中の品は点線、未配置の品はメッセージで分かる。
対象・条件＝移動が許可されたマットの端の取っ手　操作ボタン・動作＝取っ手を Grab して持ち上げる　起こること＝対応する器や小物がマットに載ったまま移動する。標準のマットは固定。

■ デスクトップ

対象・条件＝レシピ本の左ページ　操作ボタン・動作＝本を机に置き、タブや候補を左クリック　起こること＝名前・材料で候補を探せる。選んだレシピの分量と作り方が右ページに出る。
対象・条件＝本の検索欄・材料フィルター・ページ送り　操作ボタン・動作＝検索語を入力、または項目を左クリック　起こること＝検索条件が変わる。解除で絞り込みを戻し、前後のページや別処方を選べる。
対象・条件＝選んだレシピの「材料を呼ぶ」　操作ボタン・動作＝置いた本のボタンを左クリック　起こること＝空いている実物の材料と道具が近くのマットに届く。使用中の品は点線、未配置の品はメッセージで分かる。
対象・条件＝移動が許可されたマットの端の取っ手　操作ボタン・動作＝取っ手を左クリックして運ぶ　起こること＝対応する器や小物がマットに載ったまま移動する。標準のマットは固定。

本は材料やマットがなくても読めます。呼び出しでは、シェイク用にシェーカーとジガー、ステア用にバースプーンが対象になります。マット上にある材料はその場で使えます。マットが遠いときは目の前の机を探します。

■ カクテル名を表示する・飲み物をカードに記録する・再現する

■ VR

対象・条件＝飲み物の入った対応グラス　操作ボタン・動作＝グラスを立てて手放す　起こること＝材料の比率と飾りが処方に合うと、足元にカクテル名と星が出る。合う候補がなければ表示は空欄。
対象・条件＝白紙のカードと飲み物入りの器　操作ボタン・動作＝カードを器に当てて Use　起こること＝器の飲み物をドリンクカードに記録する。
対象・条件＝白紙のカードとレシピ本　操作ボタン・動作＝表示中の本にカードを当てて Use　起こること＝表示中の処方をカードに写す。
対象・条件＝記録済みカードのモード切り替え　操作ボタン・動作＝カードのモード切替ボタンを押す　起こること＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
対象・条件＝作成モードのカードと対応する空のグラス　操作ボタン・動作＝カードをグラスに当てて Use　起こること＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
対象・条件＝再現モードのカードとグラス　操作ボタン・動作＝対象のグラスに当てて Use　起こること＝再現の開始・終了を切り替える。材料を自分で加えるとヒント欄の進捗が変わる。
対象・条件＝再現のヒント欄　操作ボタン・動作＝材料を呼ぶボタンを押す　起こること＝必要な在庫を呼べる。片付けの対象はその呼び出しで移動した品。
対象・条件＝カードの「ドリンクのパスワード」　操作ボタン・動作＝背面のボタンを押す　起こること＝記録済みなら飲み物を表す文字列を表示する。書き込み可能な白紙カードでは文字列を読み込める。
対象・条件＝パスワード画面の入力欄　操作ボタン・動作＝VRChat キーボードでコピー・貼り付け。読み込み時は「カードに入れる」を押す　起こること＝有効な文字列を白紙カードに読み込むと、その飲み物を作成・再現できる。不完全な文字列にはエラーが出る。
対象・条件＝専用の送信機能を持つ自分のアバターと白紙カード　操作ボタン・動作＝アバターメニューでドリンクを選び、持ったカードを送信部にかざす　起こること＝受信表示の後、選んだ飲み物が書き込まれる。読取専用カードと記録済みカードには上書きできない。

■ デスクトップ

対象・条件＝飲み物の入った対応グラス　操作ボタン・動作＝グラスを立て、右クリックで置く　起こること＝材料の比率と飾りが処方に合うと、足元にカクテル名と星が出る。合う候補がなければ表示は空欄。
対象・条件＝白紙のカードと飲み物入りの器　操作ボタン・動作＝カードを持ち、器を狙って左クリック　起こること＝器の飲み物をドリンクカードに記録する。
対象・条件＝白紙のカードとレシピ本　操作ボタン・動作＝カードで本を狙って左クリック　起こること＝表示中の処方をカードに写す。
対象・条件＝記録済みカードのモード切り替え　操作ボタン・動作＝カードを持って Q　起こること＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
対象・条件＝作成モードのカードと対応する空のグラス　操作ボタン・動作＝空のグラスを狙い左クリック　起こること＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
対象・条件＝再現モードのカードとグラス　操作ボタン・動作＝グラスを狙って左クリック　起こること＝再現の開始・終了を切り替える。材料を自分で加えるとヒント欄の進捗が変わる。
対象・条件＝再現のヒント欄　操作ボタン・動作＝材料を呼ぶボタンを左クリック　起こること＝必要な在庫を呼べる。片付けの対象はその呼び出しで移動した品。
対象・条件＝カードの「ドリンクのパスワード」　操作ボタン・動作＝カードを持って E　起こること＝記録済みなら飲み物を表す文字列を表示する。書き込み可能な白紙カードでは文字列を読み込める。
対象・条件＝パスワード画面の入力欄　操作ボタン・動作＝Ctrl+C でコピー、Ctrl+V で貼り付け。読み込み時は「カードに入れる」を左クリック　起こること＝有効な文字列を白紙カードに読み込むと、その飲み物を作成・再現できる。不完全な文字列にはエラーが出る。
対象・条件＝専用の送信機能を持つ自分のアバターと白紙カード　操作ボタン・動作＝アバターメニューでドリンクを選び、手に持ったカードと送信部を接触させる　起こること＝受信表示の後、選んだ飲み物が書き込まれる。読取専用カードと記録済みカードには上書きできない。

■ 投げてキャッチする

■ VR

対象・条件＝フレア対応の瓶・シェーカー　操作ボタン・動作＝上に放り、離す瞬間に手首をひねる　起こること＝道具が回転する。高く放ると反対の手でも受けられる。
対象・条件＝戻ってきた道具　操作ボタン・動作＝軌道上で Grab し、近くのグラスに注ぐ　起こること＝キャッチ後は注ぐ向きが最大30度補正される。道具を置くと連続技が終わる。
対象・条件＝コライダーのある天板と対応する器　操作ボタン・動作＝器を立て、底を天板につけた位置から横へ滑らせるように手放す　起こること＝器が天板に沿って滑る。手に取るとその場で受け取れる。

■ デスクトップ

対象・条件＝持っている Pickup を投げる　操作ボタン・動作＝VRChat 標準の右クリック＋F長押し　起こること＝持っている道具を投げられる。
対象・条件＝手の届く範囲に来た道具　操作ボタン・動作＝道具を狙って左クリック　起こること＝道具を手に取る。

■ 片付ける・元の位置に戻す

■ VR

対象・条件＝本・カードの「片付ける」　操作ボタン・動作＝ボタンを押す　起こること＝その呼び出しで移動した品が元の棚に戻る。他の人が持っている品は手元に残る。
対象・条件＝マット上の材料や道具　操作ボタン・動作＝マットの片付けボタンを押す　起こること＝誰が呼んだ品でも、対象物を返して個数を表示する。シェーカーの中身も初期状態に戻る。
対象・条件＝ゴミ箱の投入口と使用済みの缶・カード　操作ボタン・動作＝投入口で手放すか投げ入れる　起こること＝演出後に元の位置へ戻る。飲み残した缶も未開封に戻る。書き込み用カードは白紙、作者カードは設定済みの内容に戻る。
対象・条件＝自動返却が有効な道具　操作ボタン・動作＝移動した道具を机で手放す　起こること＝設定時間の終盤に約12秒の予告が出る。対応する品は最寄りの箱を経由し、箱がなければ直接戻る。
対象・条件＝返却予告中の道具　操作ボタン・動作＝Grab　起こること＝予告が中断し、道具を使い続けられる。
対象・条件＝逆さ返却に対応する器　操作ボタン・動作＝初期位置から移し、逆さにして手放す　起こること＝返却予告が始まる。
対象・条件＝返却ボタンがある配置　操作ボタン・動作＝ボタンを Interact　起こること＝予告を開始する。予告中に同じボタンをもう一度押すと取り消せる。

■ デスクトップ

対象・条件＝本・カードの「片付ける」　操作ボタン・動作＝ボタンを左クリック　起こること＝その呼び出しで移動した品が元の棚に戻る。他の人が持っている品は手元に残る。
対象・条件＝マット上の材料や道具　操作ボタン・動作＝マットの片付けボタンを左クリック　起こること＝誰が呼んだ品でも、対象物を返して個数を表示する。シェーカーの中身も初期状態に戻る。
対象・条件＝ゴミ箱の投入口と使用済みの缶・カード　操作ボタン・動作＝缶やカードを口まで運び、右クリックで放す　起こること＝演出後に元の位置へ戻る。飲み残した缶も未開封に戻る。書き込み用カードは白紙、作者カードは設定済みの内容に戻る。
対象・条件＝自動返却が有効な道具　操作ボタン・動作＝移動した道具を右クリックで置く　起こること＝設定時間の終盤に約12秒の予告が出る。対応する品は最寄りの箱を経由し、箱がなければ直接戻る。
対象・条件＝返却予告中の道具　操作ボタン・動作＝道具を狙って左クリック　起こること＝予告が中断し、道具を使い続けられる。
対象・条件＝逆さ返却に対応する器　操作ボタン・動作＝器を初期位置から移し、逆さで右クリックして放す　起こること＝返却予告が始まる。
対象・条件＝返却ボタンがある配置　操作ボタン・動作＝ボタンを左クリック　起こること＝予告を開始する。予告中に同じボタンをもう一度押すと取り消せる。

自動返却の待ち時間はワールドの設定によります。「持ち主が近い間は延長」が有効だと、置いた品を近くで見ている間は予告が遅れることがあります。

【03】 How to use the drinks and tools (English)

Choose a topic and use its VR or desktop table. In VR, Grab picks up a tool, Use operates it and Interact activates a world control such as a lever.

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
Target or condition＝Hold a glass or can containing a drink　Button or motion＝Bring the open rim to your mouth and tilt it towards you　Result＝You take a sip. A finite vessel loses volume.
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
Target or condition＝Hold a glass or can containing a drink　Button or motion＝Left-click at “drink”　Result＝You take a sip. A finite vessel loses volume.
Target or condition＝A pour-first pickup showing “Press Q to drink”　Button or motion＝Press Q　Result＝Takes a sip from that pickup.
Target or condition＝A straw and a filled glass　Button or motion＝Aim at the opening and left-click at the placement prompt　Result＝The straw stays in the vessel. Lower it if the tip sits above the liquid.
Target or condition＝A straw with its lower tip submerged　Button or motion＝Move your avatar’s head near the upper end　Result＝You sip gradually with the glass upright.
Target or condition＝An essence bottle or Love Potion over an open vessel　Button or motion＝Aim at the opening and left-click　Result＝Adds a small dose of flavoured liquid. Repeat the shake or click for another dose.
Target or condition＝Vessels with a clink sound　Button or motion＝Move the held vessel into contact with another　Result＝The vessels clink. The pitch depends on the amount of liquid in the vessel.
Target or condition＝A spoon or straw standing in the receiving glass　Button or motion＝Position the stick in the stream, aim the bottle at the opening and hold left-click　Result＝A stream that runs along the stick mixes more gently and produces less foam.

Stock beer bottles and pitchers supply repeat pours. Cans come in finite and unlimited versions.

■ Use a tap, dispenser or champagne tower

The wall dispenser delivers a preset measure without picking up a bottle or measuring by hand. A fixed measure gives the same dose each time. Fill mode uses the free space in the held glass.

■ VR

Target or condition＝A wall dispenser and a held glass　Button or motion＝Move the opening into the spout’s detection area　Result＝A fixed measure stops automatically after the preset dose. Fill mode dispenses the glass’s remaining capacity.
Target or condition＝A glass below a wall dispenser, with your hands free　Button or motion＝Interact with the dispenser　Result＝With no held receiver, the stock unit dispenses 30 mL and stops. Worlds can change the dose.
Target or condition＝A glass resting below a fixed tap　Button or motion＝Interact with the lever　Result＝The stock tap runs for five seconds. Operate the lever again to stop it early.
Target or condition＝A beer tap and a held glass　Button or motion＝Move the opening into the spout’s detection area　Result＝The stock tap dispenses the glass’s remaining capacity.
Target or condition＝The top cup of a champagne tower　Button or motion＝Tilt the bottle over the cup　Result＝Once the top cup fills, the overflow runs into the tier below.

■ Desktop

Target or condition＝A wall dispenser and a held glass　Button or motion＝Hold the glass, aim at the spout and left-click　Result＝A fixed measure stops automatically after the preset dose. Fill mode dispenses the glass’s remaining capacity.
Target or condition＝A glass below a wall dispenser, with your hands free　Button or motion＝Left-click the dispenser　Result＝With no held receiver, the stock unit dispenses 30 mL and stops. Worlds can change the dose.
Target or condition＝A glass resting below a fixed tap　Button or motion＝Aim at the lever and left-click　Result＝The stock tap runs for five seconds. Operate the lever again to stop it early.
Target or condition＝A beer tap and a held glass　Button or motion＝Hold the glass, aim at the spout and left-click　Result＝The stock tap dispenses the glass’s remaining capacity.
Target or condition＝The top cup of a champagne tower　Button or motion＝Aim a bottle at the top opening and hold left-click　Result＝Once the top cup fills, the overflow runs into the tier below.

■ Measure a pour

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

Target or condition＝A bar spoon and an open glass　Button or motion＝Immerse the bowl and trace circles along the inside wall　Result＝The boundaries between layers fade as colour and flavour mix.
Target or condition＝Leave the bar spoon in the vessel　Button or motion＝Release it inside the vessel　Result＝Leaves the spoon in the vessel. Stirring requires movement.
Target or condition＝The body and lid of a two-piece shaker　Button or motion＝Invert the lid, align the two openings and release　Result＝Joins the two pieces for shaking.
Target or condition＝A sealed shaker　Button or motion＝Shake by hand　Result＝Mixes the ingredients.
Target or condition＝Open a two-piece shaker　Button or motion＝Hold a piece in each hand and pull apart　Result＝Opens the wide mouth for pouring.
Target or condition＝The body, strainer and cap of a three-piece shaker　Button or motion＝Fill the open body, then fit the strainer and cap　Result＝Seals the assembly for shaking. Remove just the cap to open the narrow outlet.

■ Desktop

Target or condition＝A bar spoon and an open glass　Button or motion＝Aim the spoon at the opening and hold left-click　Result＝The boundaries between layers fade as colour and flavour mix.
Target or condition＝Leave the bar spoon in the vessel　Button or motion＝Press Q at the placement prompt　Result＝Leaves the spoon in the vessel. Stirring requires movement.
Target or condition＝The body and lid of a two-piece shaker　Button or motion＝Hold the body near its matching lid and press E at the lid prompt　Result＝Joins the two pieces for shaking.
Target or condition＝A sealed shaker　Button or motion＝Hold Q at the shake prompt. Release to stop　Result＝Mixes the ingredients.
Target or condition＝Open a two-piece shaker　Button or motion＝Hold the body and press E at the lid prompt　Result＝Opens the wide mouth for pouring.
Target or condition＝A three-piece body with its strainer fitted　Button or motion＝Hold the body near the matching cap and press E at the lid prompt　Result＝Toggles the cap. With the cap open, pour through the strainer’s neck.
Target or condition＝Rotate the shaker body manually　Button or motion＝Hold the middle mouse button and move the mouse　Result＝Manual rotation suspends assisted pouring and shaking.

■ Strain pulp and retain ice or fruit

■ VR

Target or condition＝Cocktail strainer and pouring vessel　Button or motion＝Seat the perforated plate in the opening and release　Result＝When you pour, ice and fruit stay behind and pulp is filtered out.
Target or condition＝Tea strainer and receiving glass　Button or motion＝Release the basket at the rim or hold it above the opening while pouring　Result＝Liquid passing through the mesh loses pulp and some of its thickness.

■ Desktop

Target or condition＝Cocktail strainer and pouring vessel　Button or motion＝Aim the strainer at the opening and left-click at the attachment prompt　Result＝When you pour, ice and fruit stay behind and pulp is filtered out.
Target or condition＝Tea strainer and receiving glass　Button or motion＝Aim the tea strainer at the open glass and left-click to attach　Result＝Liquid passing through the mesh loses pulp and some of its thickness.

■ Add, shave and melt ice

■ VR

Target or condition＝Point the ice tongs at round ice, a cube or crushed ice　Button or motion＝Touch the ice with the tips and press Use　Result＝The tongs grip a piece.
Target or condition＝Loaded tongs and a glass　Button or motion＝Move the tips into the glass and press Use again　Result＝Places the ice in the vessel. It floats in liquid and travels with the glass.
Target or condition＝A piece of ice held directly　Button or motion＝Release inside the vessel　Result＝Places the ice directly into the vessel.
Target or condition＝An ice pick and a piece of ice　Button or motion＝Strike with the prongs or touch and press Use　Result＝Each hit reduces the diameter by 1%, down to the minimum size.

■ Desktop

Target or condition＝Point the ice tongs at round ice, a cube or crushed ice　Button or motion＝Aim at the ice and left-click　Result＝The tongs grip a piece.
Target or condition＝Loaded tongs and a glass　Button or motion＝Aim at the opening and left-click at “add ice”　Result＝Places the ice in the vessel. It floats in liquid and travels with the glass.
Target or condition＝A piece of ice held directly　Button or motion＝Aim the placement marker inside the vessel and left-click　Result＝Places the ice directly into the vessel.
Target or condition＝An ice pick and a piece of ice　Button or motion＝Aim the diamond at the ice and left-click　Result＝Each hit reduces the diameter by 1%, down to the minimum size.

Ice melts in drinks warmer than 4 °C. The meltwater joins the drink and cools it.

■ Garnish, muddle and eat

■ VR

Target or condition＝Fruit or mint and garnish tweezers　Button or motion＝Touch the garnish with the tips and press Use　Result＝Grips the garnish. Loose garnishes can also be picked up by hand.
Target or condition＝Garnish held in the tweezers and a glass　Button or motion＝Press Use inside the vessel or at a compatible rim　Result＝Places it inside or attaches it to the rim. A rim garnish moves with the glass.
Target or condition＝A garnish held directly　Button or motion＝Release at the desired placement　Result＝Places the garnish at the selected position.
Target or condition＝Fruit or mint in a vessel and a muddler　Button or motion＝Press the ingredient against the bottom or inner wall　Result＝The targeted ingredient turns into juice or mint liquid.
Target or condition＝An edible garnish in your hand　Button or motion＝Bring it to your mouth　Result＝Leaves the garnish’s taste in your mouth. The eaten item returns after its configured delay.

■ Desktop

Target or condition＝Fruit or mint and garnish tweezers　Button or motion＝Aim at the garnish and left-click　Result＝Grips the garnish. Loose garnishes can also be picked up by hand.
Target or condition＝Garnish held in the tweezers and a glass　Button or motion＝Aim at the circle inside or the diamond at the rim, then left-click　Result＝Places it inside or attaches it to the rim. A rim garnish moves with the glass.
Target or condition＝A garnish held directly　Button or motion＝Aim at the inside or rim marker and left-click　Result＝Places the garnish at the selected position.
Target or condition＝Fruit or mint in a vessel and a muddler　Button or motion＝Aim the diamond at the ingredient and left-click at “crush”　Result＝The targeted ingredient turns into juice or mint liquid.
Target or condition＝An edible garnish in your hand　Button or motion＝Aim away from placement targets and hold left-click　Result＝Leaves the garnish’s taste in your mouth. The eaten item returns after its configured delay.

■ Sprinkle powder or coat a rim

Powder on the rim is visible as grains where the glass touched the dish. Sprinkling adds powder to the drink. Dipping a coated rim into liquid transfers the dissolved portion’s flavour to the liquid.

■ VR

Target or condition＝A salt, sugar, cocoa, cinnamon or nutmeg shaker　Button or motion＝Point the holes down and shake over the receiving vessel　Result＝Adds powder to the vessel. Each desktop sprinkle adds 0.5 mL.
Target or condition＝Stop or switch vessels　Button or motion＝Stop shaking　Result＝Stops dispensing powder.
Target or condition＝An eligible empty glass and a salt or sugar dish　Button or motion＝Invert the glass and roll its rim through the powder　Result＝Coats the part of the rim that touches the powder. The taste sensor can read the coating.
Target or condition＝A coated rim　Button or motion＝Touch the coated side to your mouth　Result＝Powder is consumed where the rim meets the mouth. Salt tastes salty and sugar tastes sweet. Untouched areas keep their coating.
Target or condition＝A straw in a rimmed glass　Button or motion＝Submerge the lower tip and bring your mouth near the upper end　Result＝Drinking through the straw lowers the liquid level and leaves the rim coating in place.
Target or condition＝A world with a pattern spray　Button or motion＝Point the held nozzle at a compatible surface within 40 cm and press Use　Result＝The spray emits a mist and sound, and applies its pattern to the vessel.

■ Desktop

Target or condition＝A salt, sugar, cocoa, cinnamon or nutmeg shaker　Button or motion＝Aim at the opening and left-click once or hold to repeat　Result＝Adds powder to the vessel. Each desktop sprinkle adds 0.5 mL.
Target or condition＝Stop or switch vessels　Button or motion＝Release the left button and aim again　Result＝Stops dispensing powder.
Target or condition＝An eligible empty glass and a salt or sugar dish　Button or motion＝Aim the empty glass at the dish. Left-click to coat or hold to roll　Result＝Coats the part of the rim that touches the powder. The taste sensor can read the coating.
Target or condition＝A coated rim　Button or motion＝Hold the glass and left-click at “drink”　Result＝Powder is consumed where the rim meets the mouth. Salt tastes salty and sugar tastes sweet. Untouched areas keep their coating.
Target or condition＝A straw in a rimmed glass　Button or motion＝Submerge the lower tip and bring your mouth near the upper end　Result＝Drinking through the straw lowers the liquid level and leaves the rim coating in place.
Target or condition＝A world with a pattern spray　Button or motion＝Hold the spray, aim its nozzle at a compatible surface within 40 cm and left-click　Result＝The spray emits a mist and sound, and applies its pattern to the vessel.

■ Taste a sample or inspect a flavour

■ VR

Target or condition＝A bar spoon and an exposed liquid surface　Button or motion＝Dip the bowl, lift it and transfer the droplet to the back of your free hand　Result＝Takes a sample from near the surface without reducing the drink volume.
Target or condition＝The hand carrying the sample　Button or motion＝Bring the back of that hand to your mouth　Result＝Displays the sample’s taste and aroma.
Target or condition＝The probe on the taste sensor　Button or motion＝Move the probe towards a liquid layer, the rim or your own mouth　Result＝Reads the layer’s flavour, aroma and temperature, the coating on the rim, or the taste left in your mouth. A dash means no reading.
Target or condition＝A live sensor reading　Button or motion＝Press Use　Result＝Switches to HOLD to freeze the reading. Repeat to return to LIVE.

■ Desktop

Target or condition＝Aim a bar spoon at a drink with its lid or strainer removed　Button or motion＝Press E at the taste prompt　Result＝Displays surface taste and aroma without reducing the drink volume.
Target or condition＝The probe on the taste sensor　Button or motion＝Position the held probe at the sample point　Result＝Reads the layer’s flavour, aroma and temperature, the coating on the rim, or the taste left in your mouth. A dash means no reading.
Target or condition＝A live sensor reading　Button or motion＝Left-click　Result＝Switches to HOLD to freeze the reading. Repeat to return to LIVE.

■ Warm, cool or ignite a drink

■ VR

Target or condition＝A compatible filled vessel and a temperature plate　Button or motion＝Release the vessel on the plate　Result＝Warms towards 60 °C or cools towards 4 °C. Sample the same layer with the sensor to compare temperatures.
Target or condition＝A burner and an exposed drink surface　Button or motion＝Hold Use and bring the tip to the surface　Result＝Produces a flame at the tip. A surface layer of at least 20% alcohol can ignite.
Target or condition＝A lit burner　Button or motion＝Release Use　Result＝Extinguishes the burner. A lit drink consumes surface alcohol and goes out at 10%.
Target or condition＝A lit drink with a closable lid　Button or motion＝Close the lid　Result＝Extinguishes the drink.

■ Desktop

Target or condition＝A compatible filled vessel and a temperature plate　Button or motion＝Right-click to set the vessel on the plate　Result＝Warms towards 60 °C or cools towards 4 °C. Sample the same layer with the sensor to compare temperatures.
Target or condition＝A burner and an exposed drink surface　Button or motion＝Hold left-click and bring the tip to the surface　Result＝Produces a flame at the tip. A surface layer of at least 20% alcohol can ignite.
Target or condition＝A lit burner　Button or motion＝Release the left button　Result＝Extinguishes the burner. A lit drink consumes surface alcohol and goes out at 10%.
Target or condition＝A lit drink with a closable lid　Button or motion＝Press E to open separately, or start drinking or pouring to open automatically　Result＝Extinguishes the drink.

■ Look up recipes and bring ingredients

■ VR

Target or condition＝The left page of the recipe book　Button or motion＝Point to a name or ingredient tab and select an entry　Result＝Filters the list by name or ingredients. The selected recipe’s amounts and method appear on the right.
Target or condition＝The book’s search field, ingredient filters and page controls　Button or motion＝Enter text or press a page control　Result＝Changes the results. Clear filters, page through matches or select an alternative recipe.
Target or condition＝Bring Ingredients on the selected recipe　Button or motion＝Press the book button　Result＝Free stock and tools move to the nearby mat. A dotted line marks items in use. A message identifies missing stock.
Target or condition＝The edge grip of a movable mat　Button or motion＝Grab and lift the grip　Result＝Carries eligible items resting on the mat. The stock mat is fixed.

■ Desktop

Target or condition＝The left page of the recipe book　Button or motion＝Set the book down and left-click a tab or result　Result＝Filters the list by name or ingredients. The selected recipe’s amounts and method appear on the right.
Target or condition＝The book’s search field, ingredient filters and page controls　Button or motion＝Enter text or left-click a control　Result＝Changes the results. Clear filters, page through matches or select an alternative recipe.
Target or condition＝Bring Ingredients on the selected recipe　Button or motion＝Left-click the button on the resting book　Result＝Free stock and tools move to the nearby mat. A dotted line marks items in use. A message identifies missing stock.
Target or condition＝The edge grip of a movable mat　Button or motion＝Left-click the grip and carry the mat　Result＝Carries eligible items resting on the mat. The stock mat is fixed.

You can read the book without stock or a mat. A shake can call a shaker and jigger. A stir can call a bar spoon. Stock already on the mat stays there. If the mat is out of reach, the book looks for a tabletop in front of you.

■ Identify, record or reproduce a drink

■ VR

Target or condition＝A filled serving glass that supports a nameplate　Button or motion＝Stand the glass upright and release　Result＝Shows the cocktail name and stars at its base when the proportions and garnish match a recipe. Otherwise the display stays blank.
Target or condition＝A blank card and a filled vessel　Button or motion＝Touch the card to the vessel and press Use　Result＝Records the drink on the card.
Target or condition＝A blank card and the recipe book　Button or motion＝Touch the card to the open book and press Use　Result＝Copies the displayed recipe to the card.
Target or condition＝A recorded card’s mode switch　Button or motion＝Press the card’s mode button　Result＝Switches between Make and Reproduce. Authored read-only cards also support these modes.
Target or condition＝A card in Make mode and an eligible empty glass　Button or motion＝Touch the card to the glass and press Use　Result＝Makes the saved drink. The result reports limitations such as capacity or stock. Use an open glass free of liquid and rim coating.
Target or condition＝A card in Reproduce mode and a glass　Button or motion＝Touch the target glass and press Use　Result＝Starts or ends reproduction. As you add ingredients yourself, the hints panel tracks progress.
Target or condition＝The Reproduce hints panel　Button or motion＝Press Bring Ingredients　Result＝Brings the required stock. Put Away returns the items moved by that call.
Target or condition＝The card’s drink password　Button or motion＝Press the button on the back　Result＝Shows a recorded drink as text. A writable blank card can import this text.
Target or condition＝The password text field　Button or motion＝Use Copy or Paste on the VRChat keyboard. Press the import button to load　Result＝A valid string loads the drink onto the blank card for making or reproducing. An incomplete string shows an error.
Target or condition＝Your own avatar with the drink Contact Sender and a blank card　Button or motion＝Choose the drink in the avatar menu and bring the held card to the sender　Result＝The card shows reception progress and stores the selected drink. Read-only and recorded cards keep their contents.

■ Desktop

Target or condition＝A filled serving glass that supports a nameplate　Button or motion＝Stand the glass upright and right-click to set it down　Result＝Shows the cocktail name and stars at its base when the proportions and garnish match a recipe. Otherwise the display stays blank.
Target or condition＝A blank card and a filled vessel　Button or motion＝Hold the card, aim at the vessel and left-click　Result＝Records the drink on the card.
Target or condition＝A blank card and the recipe book　Button or motion＝Aim the card at the book and left-click　Result＝Copies the displayed recipe to the card.
Target or condition＝A recorded card’s mode switch　Button or motion＝Hold the card and press Q　Result＝Switches between Make and Reproduce. Authored read-only cards also support these modes.
Target or condition＝A card in Make mode and an eligible empty glass　Button or motion＝Aim at the empty glass and left-click　Result＝Makes the saved drink. The result reports limitations such as capacity or stock. Use an open glass free of liquid and rim coating.
Target or condition＝A card in Reproduce mode and a glass　Button or motion＝Aim at the glass and left-click　Result＝Starts or ends reproduction. As you add ingredients yourself, the hints panel tracks progress.
Target or condition＝The Reproduce hints panel　Button or motion＝Left-click Bring Ingredients　Result＝Brings the required stock. Put Away returns the items moved by that call.
Target or condition＝The card’s drink password　Button or motion＝Hold the card and press E　Result＝Shows a recorded drink as text. A writable blank card can import this text.
Target or condition＝The password text field　Button or motion＝Copy with Ctrl+C or paste with Ctrl+V. Click the import button to load　Result＝A valid string loads the drink onto the blank card for making or reproducing. An incomplete string shows an error.
Target or condition＝Your own avatar with the drink Contact Sender and a blank card　Button or motion＝Select the drink in the avatar menu and bring the sender and held card into contact　Result＝The card shows reception progress and stores the selected drink. Read-only and recorded cards keep their contents.

■ Toss and catch

■ VR

Target or condition＝A flair-enabled bottle or shaker　Button or motion＝Toss upwards and twist the wrist as you release　Result＝The pickup spins. A higher or cross-body toss can be caught with the other hand.
Target or condition＝The returning pickup　Button or motion＝Grab it on its path and pour towards a nearby glass　Result＝The pour can receive up to 30 degrees of aim assistance after a flair catch. Setting the pickup down ends the sequence.
Target or condition＝A compatible vessel on a supported countertop　Button or motion＝Keep the vessel upright and release it with a sideways motion along the surface　Result＝The vessel slides across the counter and can be caught.

■ Desktop

Target or condition＝Throw a held pickup　Button or motion＝Use VRChat’s standard right-click + hold F throw control　Result＝Throws the held pickup.
Target or condition＝A pickup within reach　Button or motion＝Aim at the pickup and left-click　Result＝Catches the pickup.

■ Clear the mat, use a bin or return an item

■ VR

Target or condition＝Put Away on the book or card　Button or motion＝Press the button　Result＝Returns items from that call to their original shelves. Held items stay in their player’s hand.
Target or condition＝Stock and tools resting on the mat　Button or motion＝Press the mat’s return button　Result＝Returns eligible items whoever called them and displays the count. A returned shaker’s contents reset too.
Target or condition＝A used can or card at a bin opening　Button or motion＝Release at the opening or throw it in　Result＝The item returns home after the effect. Even a partly used can returns sealed. A writable card clears. An authored card restores its original drink.
Target or condition＝A pickup with timed return enabled　Button or motion＝Move it and release it on the table　Result＝A warning begins roughly 12 seconds before return. Eligible items travel via the nearest bin, or directly home if there is no bin.
Target or condition＝A pickup showing its return warning　Button or motion＝Grab　Result＝Cancels the warning so you can keep using the pickup.
Target or condition＝A vessel configured for upside-down return　Button or motion＝Move it from home, invert it and release　Result＝Starts the return warning.
Target or condition＝An installation with a return button　Button or motion＝Interact with the button　Result＝Starts the warning. Press the same button again during the warning to cancel.

■ Desktop

Target or condition＝Put Away on the book or card　Button or motion＝Left-click the button　Result＝Returns items from that call to their original shelves. Held items stay in their player’s hand.
Target or condition＝Stock and tools resting on the mat　Button or motion＝Left-click the mat’s return button　Result＝Returns eligible items whoever called them and displays the count. A returned shaker’s contents reset too.
Target or condition＝A used can or card at a bin opening　Button or motion＝Carry it to the opening and right-click to drop　Result＝The item returns home after the effect. Even a partly used can returns sealed. A writable card clears. An authored card restores its original drink.
Target or condition＝A pickup with timed return enabled　Button or motion＝Move it, then right-click to set it down　Result＝A warning begins roughly 12 seconds before return. Eligible items travel via the nearest bin, or directly home if there is no bin.
Target or condition＝A pickup showing its return warning　Button or motion＝Aim at the item and left-click　Result＝Cancels the warning so you can keep using the pickup.
Target or condition＝A vessel configured for upside-down return　Button or motion＝Move it away from home, turn it upside down and right-click to drop　Result＝Starts the return warning.
Target or condition＝An installation with a return button　Button or motion＝Left-click the button　Result＝Starts the warning. Press the same button again during the warning to cancel.

The world sets the delay. When the near-owner extension is enabled, remaining close to the item and facing it can postpone the warning.

【04】 プレハブ仕様

Project の Assets/IriseGourmetPrefabs/Prefab/ からの相対名です。拡張子は .prefab。ALLInOne だけは一つ上のフォルダーにあります。設置は標準の設置手順から始めてください。

■ 作業台と片付け

■ 天板の接地面

Extras/　TableColliderRect · TableColliderRound

机の見た目を作るメッシュとは別に、缶やグラスの底を支える当たり判定が必要です。まず Hierarchy で机を選び、Irise > ワールド配置 > テーブルコライダー自動設定を開きます。配膳面の高さを選んで設定し、シーンを保存します。Play で空のグラスを天板の中央・端・継ぎ目で手放し、底が天板と同じ高さで止まることを確認します。

β1には長方形・円形の接地面も同梱しています。手動で置くときは、天板と一緒に動く子にし、上面の高さと外周を合わせます。四角い机なら Box Collider の Is Trigger をオフにした接地面も使えます。器の接地判定は Default または PickupNoEnvironment レイヤーが対象です。

■ レシピ本

Extras/　RecipeBook

本を開いた状態でページが読める高さに置き、呼び出したい瓶・ピッチャー・飾り・道具を元の棚に置きます。呼び出し先には手の届く天板にバーマットを置きます。本、材料、マットの参照は Play またはビルド時に設定されます。閲覧だけなら本単体で使えます。

左ページで名前を入力するか、索引や材料から候補を選びます。右ページには材料名、分量、調製方法、飾り、収録されている別処方や出典が表示されます。誰かが別のレシピを開いても、自分の閲覧ページは切り替わりません。

材料を呼ぶを押すと、棚にある実物がマットに並びます。シェイクではシェーカーとジガー、ステアや層を重ねる処方ではバースプーンも対象です。呼び出せる材料・道具は一度に最大12点です。棚に同じ材料が複数あれば近くの空いている品を選びます。使用中の品には位置を示す目印と点線が出て、未配置の材料名はメッセージで分かります。片付けるで、この本から呼んだ品を棚へ戻せます。

たとえば スクリュードライバー の設置確認には、棚にウォッカ瓶・オレンジジュースのピッチャー・バースプーンを置きます。ページにウォッカ45 mL、オレンジジュース105 mLと表示され、呼んだ材料と道具がマットに届けば設置完了です。表示中の処方は、白紙のドリンクカードにも写せます。

VR

対象・条件＝レシピ本の左ページ　操作ボタン・動作＝名前・材料のタブや候補を指して選ぶ　起こること＝名前・材料で候補を探せる。選んだレシピの分量と作り方が右ページに出る。
対象・条件＝本の検索欄・材料フィルター・ページ送り　操作ボタン・動作＝検索語を入力、または画面の項目を押す　起こること＝検索条件が変わる。解除で絞り込みを戻し、前後のページや別処方を選べる。
対象・条件＝選んだレシピの「材料を呼ぶ」　操作ボタン・動作＝本のボタンを押す　起こること＝空いている実物の材料と道具が近くのマットに届く。使用中の品は点線、未配置の品はメッセージで分かる。

デスクトップ

対象・条件＝レシピ本の左ページ　操作ボタン・動作＝本を机に置き、タブや候補を左クリック　起こること＝名前・材料で候補を探せる。選んだレシピの分量と作り方が右ページに出る。
対象・条件＝本の検索欄・材料フィルター・ページ送り　操作ボタン・動作＝検索語を入力、または項目を左クリック　起こること＝検索条件が変わる。解除で絞り込みを戻し、前後のページや別処方を選べる。
対象・条件＝選んだレシピの「材料を呼ぶ」　操作ボタン・動作＝置いた本のボタンを左クリック　起こること＝空いている実物の材料と道具が近くのマットに届く。使用中の品は点線、未配置の品はメッセージで分かる。

■ バーマット

BarTools/　BarMat

標準サイズは幅60 cm、奥行き30 cmです。コライダーを設定した机に水平に置き、マット上を空けます。レシピ本とドリンクカードはプレイヤーからの水平距離が身長の0.8倍以内にある最寄りのマットへ、材料・道具の実物を運びます。マットが複数あっても本との手動の関連付けは不要です。

範囲内にマットがない場合は、プレイヤーの正面、身長のおよそ半分先にある Default または Environment のほぼ水平な非 Trigger 面を探します。机の自動設定で作られる PickupNoEnvironment の面だけがある机では、この呼び出し用の面を検出できません。「近くに置く所がありません」と表示されたら、マットに近づくか Default の机に向き直して呼びます。

片付けボタンは誰が呼んだ品でも、マット上の対象物を元の場所・初期状態へ戻し、片付けた個数を表示します。シェーカーの中身も戻るので、調製中の飲み物を残したいときはシェーカーをマットから移します。

マットは標準で固定です。BarMatGrip > プレイヤーが移動できるをオンにすると、端の取っ手が有効になります。取っ手で持ち上げると、載っていた対応の器・飾りも一緒に運べます。人が手に持っている品は各人の手元に残ります。SetBar は本とマット入り、SetHome は本入りです。

VR

対象・条件＝マット上の材料や道具　操作ボタン・動作＝マットの片付けボタンを押す　起こること＝誰が呼んだ品でも、対象物を返して個数を表示する。シェーカーの中身も初期状態に戻る。

デスクトップ

対象・条件＝マット上の材料や道具　操作ボタン・動作＝マットの片付けボタンを左クリック　起こること＝誰が呼んだ品でも、対象物を返して個数を表示する。シェーカーの中身も初期状態に戻る。

移動を有効にしたマット

環境＝VR　操作＝端の取っ手を Grab して持ち上げる。　結果＝対応する器や飾りが載ったまま移動する。
環境＝デスクトップ　操作＝取っ手を左クリックして移動し、右クリックで置く。　結果＝対応する器や飾りをまとめて運べる。

■ ゴミ箱

Extras/　TrashBoxPlastic · TrashBoxSteel · TrashBoxWood

樹脂、金属、木の箱は外観違いです。投入口を手の届く高さに置き、上を空けます。缶やカードとは自動で関連付けられるため、棚と箱の組を手で指定する必要はありません。

缶を投入口で放すか、投げ入れると回収され、演出の後に最初に配置した棚へ未開封の状態で戻ります。飲み残しがあっても回収できます。書き込み用カードは白紙、作者が用意したカードは設定済みの内容に戻ります。

自動返却で箱を経由する設定の品は最寄りの箱へ向かいます。箱がない場合は直接戻ります。Irise > シーン配置物の管理 > リスポーン設定で品ごとに有効・無効、待ち時間、持ち主が近い間の延長を設定できます。標準の単品缶は60秒です。返却予告は待ち時間の最後の約12秒で、予告中につかむと中断できます。

VR

対象・条件＝ゴミ箱の投入口と使用済みの缶・カード　操作ボタン・動作＝投入口で手放すか投げ入れる　起こること＝演出後に元の位置へ戻る。飲み残した缶も未開封に戻る。書き込み用カードは白紙、作者カードは設定済みの内容に戻る。
対象・条件＝自動返却が有効な道具　操作ボタン・動作＝移動した道具を机で手放す　起こること＝設定時間の終盤に約12秒の予告が出る。対応する品は最寄りの箱を経由し、箱がなければ直接戻る。
対象・条件＝返却予告中の道具　操作ボタン・動作＝Grab　起こること＝予告が中断し、道具を使い続けられる。

デスクトップ

対象・条件＝ゴミ箱の投入口と使用済みの缶・カード　操作ボタン・動作＝缶やカードを口まで運び、右クリックで放す　起こること＝演出後に元の位置へ戻る。飲み残した缶も未開封に戻る。書き込み用カードは白紙、作者カードは設定済みの内容に戻る。
対象・条件＝自動返却が有効な道具　操作ボタン・動作＝移動した道具を右クリックで置く　起こること＝設定時間の終盤に約12秒の予告が出る。対応する品は最寄りの箱を経由し、箱がなければ直接戻る。
対象・条件＝返却予告中の道具　操作ボタン・動作＝道具を狙って左クリック　起こること＝予告が中断し、道具を使い続けられる。

■ 飲むと減る缶

フォルダーは Cans/ です。

未開封で配置され、容量350 mLの缶に飲み物が320 mL入っています。開封後は飲んだ量・注いだ量に合わせて中身が減ります。ビール缶は空いた分に別の飲み物を注いで味を変えられます。コーラ缶とエナジードリンク缶は中身の味が固定で、注ぎ足しには使えません。

使い終えた缶が戻る場所に未開封の缶を配置します。開けたプルタブはその場では閉じ直せません。ゴミ箱に入れるか自動返却を待つと、元の棚に初期量の未開封缶が戻ります。

VR

対象・条件＝閉じた瓶・未開封の缶を持つ　操作ボタン・動作＝Use を押す　起こること＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
対象・条件＝瓶・ピッチャー・開いた缶をグラスの上に持つ　操作ボタン・動作＝注ぎ口をグラスの口へ向けて傾ける　起こること＝液がグラスに入り、液面が上がる。口を外すと液がこぼれる。
対象・条件＝飲み物の入ったグラス・缶を持つ　操作ボタン・動作＝開いた飲み口を自分の口元で手前へ傾ける　起こること＝飲み物を飲む。有限の器では残量が減る。
対象・条件＝未開封の炭酸缶　操作ボタン・動作＝振ってから Use で開ける　起こること＝泡が十分にたまっていると開封時に噴き出す。

デスクトップ

対象・条件＝閉じた瓶・未開封の缶を持つ　操作ボタン・動作＝開封だけなら E。飲む・注ぐ操作でも自動で開く　起こること＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
対象・条件＝グラス・缶で別の器の口を狙い「Q 長押しで注ぐ」を表示　操作ボタン・動作＝Q 長押し　起こること＝飲用が主操作の器から、狙った器へ注ぐ。
対象・条件＝飲み物の入ったグラス・缶を持つ　操作ボタン・動作＝「飲む」の表示で左クリック　起こること＝飲み物を飲む。有限の器では残量が減る。

中身とプレハブ名＝ドライビール　CanBeerDry　初期温度＝0 °C　アルコール度数＝5.5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で炭酸が最も強く、苦味は最も弱い
中身とプレハブ名＝IPA　CanBeerIPA　初期温度＝0 °C　アルコール度数＝6.5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種でホップの香りと苦味が最も強い
中身とプレハブ名＝黒ビール　CanBeerKuro　初期温度＝0 °C　アルコール度数＝8%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で麦芽の香りが最も強く、炭酸は最も弱い
中身とプレハブ名＝生ビール　CanBeerNama　初期温度＝0 °C　アルコール度数＝5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ホップと麦芽の香りが同じ強さ
中身とプレハブ名＝コーラ　CanCola　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝スパイス、カフェイン、炭酸
中身とプレハブ名＝エナジードリンク　CanEnergyDrink　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝パイナップル、さくらんぼ、カフェイン、炭酸

■ 繰り返し注げる缶

フォルダーは Cans/ です。

アップルサイダー、ジンジャーエール、炭酸水の缶は未開封で並べます。開けてから飲んだりグラスへ注いだりでき、注ぎ続けても供給は尽きません。ビールの有限缶に注ぎ足す割り材としても使えます。プルタブは開封したままで、回収すると最初に配置した位置に未開封で戻ります。

VR

対象・条件＝閉じた瓶・未開封の缶を持つ　操作ボタン・動作＝Use を押す　起こること＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
対象・条件＝瓶・ピッチャー・開いた缶をグラスの上に持つ　操作ボタン・動作＝注ぎ口をグラスの口へ向けて傾ける　起こること＝液がグラスに入り、液面が上がる。口を外すと液がこぼれる。
対象・条件＝飲み物の入ったグラス・缶を持つ　操作ボタン・動作＝開いた飲み口を自分の口元で手前へ傾ける　起こること＝飲み物を飲む。有限の器では残量が減る。

デスクトップ

対象・条件＝閉じた瓶・未開封の缶を持つ　操作ボタン・動作＝開封だけなら E。飲む・注ぐ操作でも自動で開く　起こること＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
対象・条件＝グラス・缶で別の器の口を狙い「Q 長押しで注ぐ」を表示　操作ボタン・動作＝Q 長押し　起こること＝飲用が主操作の器から、狙った器へ注ぐ。
対象・条件＝飲み物の入ったグラス・缶を持つ　操作ボタン・動作＝「飲む」の表示で左クリック　起こること＝飲み物を飲む。有限の器では残量が減る。

中身とプレハブ名＝シードル　CanAppleCider　初期温度＝20 °C　アルコール度数＝5.5%　香味・成分の特徴＝りんご、炭酸
中身とプレハブ名＝ジンジャーエール　CanGingerAle　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝しょうが、炭酸
中身とプレハブ名＝炭酸水　CanSparklingWater　初期温度＝10 °C　アルコール度数＝0%　香味・成分の特徴＝炭酸

■ リスポーンの設定と予告

缶や器が戻る位置はシーンに最初に置いた位置です。Unity の Irise > シーン配置物の管理 > リスポーン設定 で名前または Hierarchy の場所を絞り、対象の行で有効・無効、待ち時間（秒）、持ち主が近い間の延長を選びます。まとめて適用すると、表示中の対象すべてにこの3項目が書き込まれます。

初期設定の対象＝単品の缶、SetHome・SetIzakaya・SetGathering の自動返却対象　棚へ戻るまで＝60秒
初期設定の対象＝SetBar・SetCafe・SetParty の自動返却対象　棚へ戻るまで＝1800秒（30分）

缶を別の机に置き、持ち主がその場を離れると、待ち時間の最後の約12秒に予告が出ます。予告中につかむと返却を中断できます。ゴミ箱に直接入れたときはこの待ち時間を待たずに回収されます。逆さでの返却・返却ボタンの操作

■ グラスと器

プレハブ＝Glasses/GlassBeerMug　形＝ジョッキ　容量＝320 mL
プレハブ＝Glasses/GlassCocktail　形＝逆三角形　容量＝90 mL
プレハブ＝Glasses/GlassCoupe　形＝浅い丸杯　容量＝120 mL
プレハブ＝Glasses/GlassCup　形＝コップ　容量＝200 mL
プレハブ＝Glasses/GlassFlute　形＝細長い脚付き　容量＝180 mL
プレハブ＝Glasses/GlassRocks　形＝背の低い広口　容量＝200 mL
プレハブ＝Glasses/GlassSakazukiLarge　形＝大盃　容量＝5243 mL
プレハブ＝Glasses/GlassSake　形＝酒器　容量＝91 mL
プレハブ＝Glasses/GlassShot　形＝ショット　容量＝30 mL
プレハブ＝Glasses/GlassTumbler　形＝背の高いグラス　容量＝365 mL
プレハブ＝Glasses/GlassWine　形＝ワイングラス　容量＝475 mL
プレハブ＝Glasses/PlateWhite　形＝白い浅皿　容量＝304 mL

表の容量は満杯までの液量です。平らな天板に底を合わせ、飲み口の上に瓶を傾けられる空間を空けます。飲み物を注ぐと液面が上がり、別の器に注ぐか口に運ぶと減ります。異なる材料を重ねると上層・中層・下層に色の違いが見え、スプーンでかき混ぜると境目がなじみます。対応する器では氷や果物を中に入れ、飾りを縁に掛けられます。浅皿も液体を受けられます。

■ シャンパンタワー

Glasses/　ChampagneTower

五段のタワーでは上から順に、各段にグラスが1個、4個、9個、16個、25個あります。水平な台に底を合わせ、最上段より上に瓶の口を運べる高さを確保します。頂上に注いだ飲み物が満杯になると下の器に流れ、順に液面が上がります。別の大きさで組むときは Irise > ワールド配置 > シャンパンタワー で元のグラスと段数を選びます。

VR

対象・条件＝シャンパンタワー最上段の杯　操作ボタン・動作＝瓶の口を合わせて傾ける　起こること＝頂上の杯が満ちると、あふれた液が下の段へ流れる。

デスクトップ

対象・条件＝シャンパンタワー最上段の杯　操作ボタン・動作＝瓶で杯の口を狙い、左クリック長押し　起こること＝頂上の杯が満ちると、あふれた液が下の段へ流れる。

■ 瓶とピッチャー

瓶・ピッチャーは棚の定位置から何度でも使える材料です。通常の瓶は傾けて注ぎ、エッセンス瓶はひと振りずつ出します。下の表の温度・度数・香味はβ1の初期値です。

VR

対象・条件＝閉じた瓶・未開封の缶を持つ　操作ボタン・動作＝Use を押す　起こること＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
対象・条件＝瓶・ピッチャー・開いた缶をグラスの上に持つ　操作ボタン・動作＝注ぎ口をグラスの口へ向けて傾ける　起こること＝液がグラスに入り、液面が上がる。口を外すと液がこぼれる。
対象・条件＝注いでいる器　操作ボタン・動作＝手で起こす　起こること＝液の流れが止まる。

デスクトップ

対象・条件＝閉じた瓶・未開封の缶を持つ　操作ボタン・動作＝開封だけなら E。飲む・注ぐ操作でも自動で開く　起こること＝栓やタブが開く。閉められる瓶は再操作で閉じる。缶のタブは回収まで開いたまま。
対象・条件＝瓶・ピッチャーでグラスの口を狙い「注ぐ」を表示　操作ボタン・動作＝左クリック長押し　起こること＝グラスに注ぐ。「こぼす」の表示で押すと液はグラスを外れる。
対象・条件＝注ぎ終える、または「こぼす」が出たとき　操作ボタン・動作＝押している左ボタンまたは Q を離す　起こること＝注ぐ動作が止まり、別の開口部を狙い直せる。

■ ビール・ワイン

フォルダーは Bottles/ です。

ビール4種と赤ワイン、スパークリングワインの供給瓶です。瓶を持ち、閉じた栓を開けてから、瓶口をグラスの開口部の上へ運びます。傾けて注いでも供給は尽きません。泡の出る飲み物は注ぎ方によって泡立ちが変わります。

中身とプレハブ名＝ドライビール　BottleBeerDry　初期温度＝0 °C　アルコール度数＝5.5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で炭酸が最も強く、苦味は最も弱い
中身とプレハブ名＝IPA　BottleBeerIPA　初期温度＝0 °C　アルコール度数＝6.5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種でホップの香りと苦味が最も強い
中身とプレハブ名＝黒ビール　BottleBeerKuro　初期温度＝0 °C　アルコール度数＝8%　香味・成分の特徴＝炭酸、ホップ、麦芽。ビール4種で麦芽の香りが最も強く、炭酸は最も弱い
中身とプレハブ名＝生ビール　BottleBeerNama　初期温度＝0 °C　アルコール度数＝5%　香味・成分の特徴＝炭酸、ホップ、麦芽。ホップと麦芽の香りが同じ強さ
中身とプレハブ名＝赤ワイン　BottleRedWine　初期温度＝17 °C　アルコール度数＝12.5%　香味・成分の特徴＝ブドウ、ミックスベリー、樽
中身とプレハブ名＝スパークリングワイン　BottleSparklingWine　初期温度＝5 °C　アルコール度数＝12%　香味・成分の特徴＝ブドウ、炭酸

■ 蒸留酒

フォルダーは Bottles/ です。

アブサン、ブランデー、ジン、テキーラ、ウォッカ、ウイスキー、ホワイトラムの供給瓶です。注ぎ口は初めから開いており、傾けてジガーやグラスに注げます。ジガーに量ってから移せば、受ける器へ加えた分量が分かります。

中身とプレハブ名＝アブサン　BottleAbsinthe　初期温度＝20 °C　アルコール度数＝65%　香味・成分の特徴＝ニガヨモギ、スパイス
中身とプレハブ名＝ブランデー　BottleBrandy　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝ブドウ
中身とプレハブ名＝ジン　BottleGin　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝ジュニパー
中身とプレハブ名＝テキーラ　BottleTequila　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝アガベ
中身とプレハブ名＝ウォッカ　BottleVodka　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝アルコール。基本味には苦味と甘味を含む
中身とプレハブ名＝ウイスキー　BottleWhiskey　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝樽
中身とプレハブ名＝ホワイトラム　BottleWhiteRum　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝サトウキビ

■ リキュール

フォルダーは Bottles/ です。

材料に色と香味を加える供給瓶です。瓶名の Blue はブルーキュラソー、Green はメロン、Red はビター系の赤いリキュールを表します。棚に置いた実物を本から呼び出し、ジガーやグラスで受けられます。

中身とプレハブ名＝アマーロ　BottleAmaro　初期温度＝20 °C　アルコール度数＝26%　香味・成分の特徴＝ハーブ、オレンジピール
中身とプレハブ名＝ベリーリキュール　BottleBerryLiqueur　初期温度＝20 °C　アルコール度数＝17%　香味・成分の特徴＝ミックスベリー
中身とプレハブ名＝ビターアペリティフ　BottleBitterAperitif　初期温度＝20 °C　アルコール度数＝25%　香味・成分の特徴＝オレンジ
中身とプレハブ名＝コーヒーリキュール　BottleCoffeeLiqueur　初期温度＝20 °C　アルコール度数＝20%　香味・成分の特徴＝コーヒー、カフェイン
中身とプレハブ名＝クリームリキュール　BottleCreamLiqueur　初期温度＝8 °C　アルコール度数＝17%　香味・成分の特徴＝ミルク、ココア
中身とプレハブ名＝ファレルナム　BottleFalernum　初期温度＝20 °C　アルコール度数＝11%　香味・成分の特徴＝ライムピール、アーモンド、しょうが、スパイス
中身とプレハブ名＝ハーブリキュール　BottleHerbalLiqueur　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝ハーブ
中身とプレハブ名＝ブルーキュラソー　BottleLiqueurBlue　初期温度＝0 °C　アルコール度数＝21%　香味・成分の特徴＝オレンジ
中身とプレハブ名＝メロンリキュール　BottleLiqueurGreen　初期温度＝0 °C　アルコール度数＝25%　香味・成分の特徴＝メロン
中身とプレハブ名＝赤いビターリキュール　BottleLiqueurRed　初期温度＝0 °C　アルコール度数＝20%　香味・成分の特徴＝コリアンダー、キャラウェイシード
中身とプレハブ名＝ライチリキュール　BottleLycheeLiqueur　初期温度＝20 °C　アルコール度数＝18%　香味・成分の特徴＝ライチ
中身とプレハブ名＝マラスキーノリキュール　BottleMaraschinoLiqueur　初期温度＝20 °C　アルコール度数＝30%　香味・成分の特徴＝さくらんぼ、アーモンド
中身とプレハブ名＝オレンジリキュール　BottleOrangeLiqueur　初期温度＝20 °C　アルコール度数＝40%　香味・成分の特徴＝オレンジ
中身とプレハブ名＝ピーチリキュール　BottlePeachLiqueur　初期温度＝20 °C　アルコール度数＝18%　香味・成分の特徴＝桃
中身とプレハブ名＝スローリキュール　BottleSloeLiqueur　初期温度＝20 °C　アルコール度数＝25%　香味・成分の特徴＝スローベリー

■ 酒精強化ワイン・ベルモット

フォルダーは Bottles/ です。

酒精強化ワインの白・赤とベルモットの辛口・甘口は、それぞれ別の材料としてレシピ本から呼び出せます。中身は尽きず、注ぐごとに受ける器へその材料の色・香味が加わります。

中身とプレハブ名＝辛口の酒精強化白ワイン　BottleDryFortifiedWhiteWine　初期温度＝20 °C　アルコール度数＝15%　香味・成分の特徴＝ブドウ、樽
中身とプレハブ名＝甘口の酒精強化赤ワイン　BottleSweetFortifiedRedWine　初期温度＝20 °C　アルコール度数＝20%　香味・成分の特徴＝ブドウ、樽
中身とプレハブ名＝ドライベルモット　BottleDryVermouth　初期温度＝5 °C　アルコール度数＝18%　香味・成分の特徴＝ニガヨモギ
中身とプレハブ名＝スイートベルモット　BottleSweetVermouth　初期温度＝5 °C　アルコール度数＝16%　香味・成分の特徴＝ニガヨモギ

■ 割り材・果汁

フォルダーは Bottles/ です。

サイダーとジンジャーエールは炭酸、果汁は各果実の香味を加える供給瓶です。レモン・ライム果汁は酸味のある液体です。ピールのエッセンスは果皮の香りを少しずつ加える別の道具です。

中身とプレハブ名＝シードル　BottleAppleCider　初期温度＝20 °C　アルコール度数＝5.5%　香味・成分の特徴＝りんご、炭酸
中身とプレハブ名＝りんごジュース　BottleAppleJuice　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝りんご
中身とプレハブ名＝クランベリージュース　BottleCranberryJuice　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝クランベリー
中身とプレハブ名＝ジンジャーエール　BottleGingerAle　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝しょうが、炭酸
中身とプレハブ名＝レモン果汁　BottleLemonJuice　初期温度＝25 °C　アルコール度数＝0%　香味・成分の特徴＝レモン
中身とプレハブ名＝ライム果汁　BottleLimeJuice　初期温度＝5 °C　アルコール度数＝0%　香味・成分の特徴＝ライム
中身とプレハブ名＝パイナップルジュース　BottlePineappleJuice　初期温度＝5 °C　アルコール度数＝0%　香味・成分の特徴＝パイナップル

■ ビターズ・シロップ

フォルダーは Bottles/ です。

香り・苦味を加えるビターズと、甘味を加えるシロップです。グレナデンはザクロ、オルジャーはアーモンドの材料として収録しています。エッセンスの振り出し容器とは操作が異なり、瓶を傾けてジガーやグラスへ注げます。

中身とプレハブ名＝アロマチックビターズ　BottleAromaticBitters　初期温度＝20 °C　アルコール度数＝45%　香味・成分の特徴＝スパイス
中身とプレハブ名＝オレンジビターズ　BottleOrangeBitters　初期温度＝20 °C　アルコール度数＝45%　香味・成分の特徴＝オレンジピール
中身とプレハブ名＝グレナデンシロップ　BottleGrenadine　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝ザクロ
中身とプレハブ名＝はちみつシロップ　BottleHoneySyrup　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝はちみつ
中身とプレハブ名＝オルジャーシロップ　BottleOrgeat　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝アーモンド
中身とプレハブ名＝パッションフルーツシロップ　BottlePassionFruitSyrup　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝パッションフルーツ
中身とプレハブ名＝ラズベリーシロップ　BottleRaspberrySyrup　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝ミックスベリー
中身とプレハブ名＝シュガーシロップ　BottleSimpleSyrup　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝砂糖の甘味

■ 香りを加える瓶

フォルダーは Bottles/ です。

果皮・花・スパイスの香りやラブポーションの効果を少量ずつ加える振り出し瓶です。液体のエッセンスはクリックするたびに振り出せます。

VR

対象・条件＝エッセンス瓶またはラブポーションと開いた器　操作ボタン・動作＝穴を下に向け、器の上でひと振りする　起こること＝香味液を少量加える。さらに加えるときは振るか、もう一度クリックする。

デスクトップ

対象・条件＝エッセンス瓶またはラブポーションと開いた器　操作ボタン・動作＝器の口を狙って左クリック　起こること＝香味液を少量加える。さらに加えるときは振るか、もう一度クリックする。

中身とプレハブ名＝グレープフルーツピール　BottleGrapefruitPeelEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝グレープフルーツピール
中身とプレハブ名＝レモンピール　BottleLemonPeelEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝レモンピール
中身とプレハブ名＝ライムピール　BottleLimePeelEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝ライムピール
中身とプレハブ名＝オレンジの花のエッセンス　BottleOrangeBlossomEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝オレンジピール
中身とプレハブ名＝オレンジピール　BottleOrangePeelEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝オレンジピール
中身とプレハブ名＝バラのエッセンス　BottleRoseEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝バラ
中身とプレハブ名＝スパイスのエッセンス　BottleSpiceEssence　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝スパイス
中身とプレハブ名＝ラブポーション　BottleLovePotion　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝ラブ

■ ワインの瓶モデル

フォルダーは Bottles/Generated/ です。

白ワインと赤ワインを繰り返し供給できる完成品です。閉じた栓を開け、ワイングラスなどの開口部で受けます。外観だけを配置する果汁瓶・エッセンス瓶のモデルとは異なり、棚から手に取って使用できます。

中身とプレハブ名＝白ワイン　WhiteWineBottle　初期温度＝10 °C　アルコール度数＝12.5%　香味・成分の特徴＝ブドウ、りんご
中身とプレハブ名＝赤ワイン　WineBottle　初期温度＝17 °C　アルコール度数＝12.5%　香味・成分の特徴＝ブドウ、ミックスベリー、樽

■ エッセンス・果汁の瓶モデル

Bottles/Generated/　EssenceBottle · FruitsJuiceBottle

外観を作るためのモデルです。成分や操作を含む供給瓶をシーンに置くには、材料名の付いた完成品（例：BottleLemonJuice、BottleRoseEssence）を選びます。

■ ピッチャー

フォルダーは Pitchers/ です。

口が初めから開いた供給用ピッチャーです。注ぎ口のある側に傾けてグラスやジガーへ注ぎ、起こすと止まります。液体の供給は尽きません。全卵・卵黄・卵白は個別の材料で、レシピ本からも区別して呼び出せます。

中身とプレハブ名＝紅茶　PitcherBlackTea　初期温度＝60 °C　アルコール度数＝0%　香味・成分の特徴＝紅茶
中身とプレハブ名＝ココナッツミルク　PitcherCoconutMilk　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝ココナッツ
中身とプレハブ名＝コーヒー　PitcherCoffee　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝コーヒー、カフェイン
中身とプレハブ名＝クリーム　PitcherCream　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝ミルク
中身とプレハブ名＝卵白　PitcherEggWhite　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝卵
中身とプレハブ名＝卵黄　PitcherEggYolk　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝卵
中身とプレハブ名＝しょうが汁　PitcherGingerJuice　初期温度＝20 °C　アルコール度数＝0%　香味・成分の特徴＝しょうが
中身とプレハブ名＝緑茶　PitcherGreenTea　初期温度＝60 °C　アルコール度数＝0%　香味・成分の特徴＝緑茶
中身とプレハブ名＝牛乳　PitcherMilk　初期温度＝10 °C　アルコール度数＝0%　香味・成分の特徴＝ミルク
中身とプレハブ名＝オレンジジュース　PitcherOrangeJuice　初期温度＝10 °C　アルコール度数＝0%　香味・成分の特徴＝オレンジ
中身とプレハブ名＝炭酸水　PitcherSparklingWater　初期温度＝10 °C　アルコール度数＝0%　香味・成分の特徴＝炭酸
中身とプレハブ名＝全卵　PitcherWholeEgg　初期温度＝8 °C　アルコール度数＝0%　香味・成分の特徴＝卵

■ ディスペンサー

■ ビアタップ

Dispensers/　BeerTap · BeerBarrelTap

卓上のサーバーと樽型のサーバーはどちらも、単品の初期設定では生ビールを出します。注ぎ口の下にグラスが入る高さで固定します。何も持たずにレバーを操作すると約5秒流れ、流れている間にもう一度操作すると止まります。標準設定では、手持ちのグラスの開口部を注ぎ口の真下に入れると空き容量分を注いで自動停止します。セット内で供給する飲み物は、単品と異なる場合があります。

VR

対象・条件＝固定タップの注ぎ口の下にグラスを置く　操作ボタン・動作＝レバーを Interact　起こること＝標準で5秒間流れる。途中で同じレバーを操作すると止まる。
対象・条件＝ビアタップと手に持ったグラス　操作ボタン・動作＝器の口を注ぎ口の真下へ入れる　起こること＝標準設定では空き容量分を注ぐ。

デスクトップ

対象・条件＝固定タップの注ぎ口の下にグラスを置く　操作ボタン・動作＝レバーを狙って左クリック　起こること＝標準で5秒間流れる。途中で同じレバーを操作すると止まる。
対象・条件＝ビアタップと手に持ったグラス　操作ボタン・動作＝グラスを持って注ぎ口を狙い、左クリック　起こること＝標準設定では空き容量分を注ぐ。

■ 壁付けディスペンサー

Dispensers/　LiquorDispenser

ジンを毎回30 mLずつ量って注げます。 定量が出ると自動で止まり、注ぎ終えるまで次の操作を重ねても量は増えません。

グラスを置いたまま受ける場合は注ぎ口の直下に置いてレバーを操作します。グラスを手に持っている場合も、標準の単品は30 mLで止まります。Irise > ワールド配置 > ディスペンサーで中身・定量を選べます。満杯までに設定すると、手持ちの対応グラスの空き容量に合わせて吐出量が変わります。設置時は壁または天井に固定し、使うグラスを注ぎ口の下へ差し込める高さにします。

VR

対象・条件＝壁付けディスペンサーと手に持ったグラス　操作ボタン・動作＝器の口を注ぎ口の真下へ入れる　起こること＝定量設定では指定した分量を注いで自動停止。満杯設定ではグラスの空き容量分を注ぐ。
対象・条件＝手に器を持たず、壁付けディスペンサーの下に器を置く　操作ボタン・動作＝ディスペンサーを Interact　起こること＝グラスを手に持たずに操作した標準の単品は30 mLを注いで止まる。ワールドの設定により吐出量は変わる。

デスクトップ

対象・条件＝壁付けディスペンサーと手に持ったグラス　操作ボタン・動作＝グラスを持って注ぎ口を狙い、左クリック　起こること＝定量設定では指定した分量を注いで自動停止。満杯設定ではグラスの空き容量分を注ぐ。
対象・条件＝手に器を持たず、壁付けディスペンサーの下に器を置く　操作ボタン・動作＝ディスペンサーを左クリック　起こること＝グラスを手に持たずに操作した標準の単品は30 mLを注いで止まる。ワールドの設定により吐出量は変わる。

■ 氷とガーニッシュ

■ 丸氷のバケツ

Ice/　IceBucketRound

丸氷の直径は5.8 cmで、バケツには丸氷が13個入っています。広口のグラスなら氷をそのまま入れられます。氷が通らないときは口の広い器を選ぶか、アイスピックで削って小さくできます。グラスの中では液に浮き、飲み物が4 °Cより温かいと徐々に溶け、溶けた水が飲み物に加わります。

■ 角氷・クラッシュアイス・空のバケツ

Ice/　IceCubeBucket · CrushedIceBucket · IceBucketEmpty

角氷のバケツには氷が13個、クラッシュアイスのバケツにはトングで取れる氷が16すくい分入っています。氷を手やアイストングで移すと、受けたグラスでは液面が上がり、氷が占めた分だけ飲み物の入る空間が減ります。クラッシュアイスが多いと、飲み物を揺らしたときの動きも鈍くなります。空のバケツには氷が入っていないため、別のバケツから移した氷をまとめるのに使えます。

■ アイストング

Ice/　IceTongs

丸氷、角氷、クラッシュアイスをバケツからグラスへ移せます。つかんだ氷はトングの先に付いてきます。

VR

対象・条件＝丸氷・角氷・クラッシュアイスにトングの先を向ける　操作ボタン・動作＝氷に先端を当てて Use　起こること＝トングが氷をつかむ。
対象・条件＝氷をつかんだトングとグラス　操作ボタン・動作＝先端を器の中に入れ、もう一度 Use　起こること＝氷が器に入る。液に浮き、器を運ぶと一緒に動く。

デスクトップ

対象・条件＝丸氷・角氷・クラッシュアイスにトングの先を向ける　操作ボタン・動作＝氷を狙って左クリック　起こること＝トングが氷をつかむ。
対象・条件＝氷をつかんだトングとグラス　操作ボタン・動作＝グラスの口を狙い「氷を入れる」で左クリック　起こること＝氷が器に入る。液に浮き、器を運ぶと一緒に動く。

■ アイスピック

Ice/　IcePick

氷の直径を少しずつ削る道具です。ひと突きごとにその時点の直径が1%減り、最小サイズに達すると削れなくなります。

VR

対象・条件＝アイスピックと氷　操作ボタン・動作＝爪で突く、または先端を当てて Use　起こること＝突くたびに直径が1%ずつ小さくなる。最小サイズに達すると止まる。

デスクトップ

対象・条件＝アイスピックと氷　操作ボタン・動作＝氷にひし形を合わせて左クリック　起こること＝突くたびに直径が1%ずつ小さくなる。最小サイズに達すると止まる。

■ 果物のトレー

Fruits/Trays/　FruitTrayCherry · FruitTrayLemonHalfSlice · FruitTrayLemonSlice · FruitTrayLimeHalfSlice · FruitTrayLimeSlice · FruitTrayMintSprig · FruitTrayOrangeHalfSlice · FruitTrayOrangeSlice · FruitTrayPineappleSlice · FruitTrayPinkGrapefruitHalfSlice · FruitTrayPinkGrapefruitSlice · FruitTrayStrawberry · FruitTrayStrawberryHalf

単体で置くと空のトレーです。最初から果物を並べておくには Irise > ワールド配置 > 果物のバット で果物の種類・個数・大きさ・並べ方を選び、バットを作って配置を押します。果物の山、リング、らせんなどを選ぶとトレー上の配置が変わります。来場者は果物を個別に取り出し、手やピンセットでグラスへ移せます。

■ 果物とミント

Fruits/Garnish/　Cherry · LemonHalfSlice · LemonSlice · LimeHalfSlice · LimeSlice · MintSprig · OrangeHalfSlice · OrangeSlice · PineappleSlice · PinkGrapefruitHalfSlice · PinkGrapefruitSlice · Strawberry · StrawberryHalf

Slice は輪切り、HalfSlice は半月形、StrawberryHalf は半分のいちごです。手やピンセットでグラスの中へ放すか、縁の目印に合わせると飾りとして付き、グラスと一緒に移動します。器の中でペストルを押し付けると、対応する果物は果汁、ミントはミント液に変わります。食用の飾りを持って口に運ぶと姿が消えて味が口に残り、設定時間が経つと戻ります。

VR

対象・条件＝手で持った飾り　操作ボタン・動作＝取り付けたい位置で放す　起こること＝狙った位置に飾りが付く。
対象・条件＝手で持った食用の果物　操作ボタン・動作＝果物を自分の口に運ぶ　起こること＝食べた素材の味が口に残る。素材は設定時間後に戻る。

デスクトップ

対象・条件＝手で持った飾り　操作ボタン・動作＝器内または縁の目印に合わせて左クリック　起こること＝狙った位置に飾りが付く。
対象・条件＝手で持った食用の果物　操作ボタン・動作＝置き先の目印がない所で左クリック長押し　起こること＝食べた素材の味が口に残る。素材は設定時間後に戻る。

標準サイズの素材をペストルでつぶしたときに加わる液量

素材＝レモン・ライム　形と果汁・ミント液の量＝輪切り20 mL、半月切り10 mL
素材＝オレンジ　形と果汁・ミント液の量＝輪切り60 mL、半月切り30 mL
素材＝ピンクグレープフルーツ　形と果汁・ミント液の量＝輪切り40 mL、半月切り20 mL
素材＝いちご　形と果汁・ミント液の量＝丸ごと15 mL、半分8 mL
素材＝チェリー、パイナップル、ミント　形と果汁・ミント液の量＝チェリー10 mL、パイナップル15 mL、ミント5 mL

配置ツールで素材のサイズを変えると、体積に合わせて得られる量も変わります。

■ ソフトクリームとアイス

Fruits/Garnish/　SoftServe · VanillaIceCream

ソフトクリームとバニラアイスは手に取れる食用の飾りです。グラスに載せると液面に浮き、皿にも飾れます。自分で持って口に運ぶと食べられ、甘味が残ります。デスクトップでは置き先の目印が出ていない所で左クリックを長押しします。

VR

対象・条件＝手で持った飾り　操作ボタン・動作＝取り付けたい位置で放す　起こること＝狙った位置に飾りが付く。

デスクトップ

対象・条件＝手で持った飾り　操作ボタン・動作＝器内または縁の目印に合わせて左クリック　起こること＝狙った位置に飾りが付く。

■ 飾りの表示モデル

Fruits/Garnish/　Cherry_Visual · LemonHalfSlice_Visual · LemonSlice_Visual · MintSprig_Visual · OrangeHalfSlice_Visual · OrangeSlice_Visual · PineappleSlice_Visual · PinkGrapefruitHalfSlice_Visual · PinkGrapefruitSlice_Visual · SoftServe_Visual · StrawberryHalf_Visual · Strawberry_Visual · VanillaIceCream_Visual

名前の末尾が _Visual のファイルは、形と色だけを表示する部品です。手に取る、食べる、グラスに取り付ける動作を使う場合は、同じ素材名で _Visual の付かないプレハブを配置します。

■ 調製・仕上げの道具

■ ジガー

BarTools/　Jigger · Jigger30_45

上下が独立した計量カップです。標準の Jigger は30 mL側と60 mL側、Jigger30_45 は30 mL側と45 mL側を備えます。内側の目盛りは、30 mL側が10・20 mL、45 mL側が15・30 mL、60 mL側が15・30・45 mLです。縁まで入れるとその側の容量になります。使う側が上を向くように置き、液面が目盛りに達したら注ぐのを止め、ジガーを傾けてグラスやシェーカーへ移します。デスクトップではジガーを持って E を押すと上下を反転できます。

VR

対象・条件＝ジガーの大小のカップ　操作ボタン・動作＝使いたい側を上にして置く　起こること＝上を向いたカップで量れる。上下のカップの中身は独立している。
対象・条件＝机に立てたジガーと瓶　操作ボタン・動作＝瓶を傾け、液面が目盛りに達したら起こす　起こること＝必要な量がジガーに残る。透明な液は内壁の濡れた境目で読む。
対象・条件＝量り終えたジガーとグラス・シェーカー　操作ボタン・動作＝ジガーを持って受ける器へ傾ける　起こること＝量った液が受ける器へ移る。

デスクトップ

対象・条件＝ジガーの大小のカップ　操作ボタン・動作＝ジガーを持って E で上下反転し、右クリックで置く　起こること＝上を向いたカップで量れる。上下のカップの中身は独立している。
対象・条件＝机に立てたジガーと瓶　操作ボタン・動作＝ジガーの口を狙い、左クリック長押し。目盛りで離す　起こること＝必要な量がジガーに残る。透明な液は内壁の濡れた境目で読む。
対象・条件＝量り終えたジガーとグラス・シェーカー　操作ボタン・動作＝ジガーを持ち、受ける器の口を狙って「注ぐ」で左クリック長押し　起こること＝量った液が受ける器へ移る。

■ 2ピースシェーカー

BarTools/　Shaker

本体と小さいふたを対にしたプレハブです。本体へ材料を入れ、ふたを逆さにして口どうしを合わせて放すと接合し、振ると中の層が混ざります。VRでは左右の手で部品を持って引き離すと開きます。デスクトップではふたが近くにあるとき本体を持って E で開閉し、密閉中は Q 長押しで振れます。開けてから本体を傾けると混ぜた飲み物をグラスへ移せます。

VR

対象・条件＝2ピース式の本体とふた　操作ボタン・動作＝逆さにしたふたの口を本体の口に合わせて放す　起こること＝部品がつながり、密閉して振れる。
対象・条件＝密閉したシェーカー　操作ボタン・動作＝手に持って振る　起こること＝中の材料が混ざる。
対象・条件＝2ピース式を開く　操作ボタン・動作＝左右の手で部品を持ち、引き離す　起こること＝本体の広い口から注げる。

デスクトップ

対象・条件＝2ピース式の本体とふた　操作ボタン・動作＝本体を持ち、ふたを近くに置き、開閉表示で E　起こること＝部品がつながり、密閉して振れる。
対象・条件＝密閉したシェーカー　操作ボタン・動作＝「Q 長押しで振る」で Q 長押し。離すと停止　起こること＝中の材料が混ざる。
対象・条件＝2ピース式を開く　操作ボタン・動作＝本体を持ち、開閉表示で E　起こること＝本体の広い口から注げる。

■ 2ピースの本体とふた

BarTools/　ShakerTin · ShakerLid

ShakerTin は容量728 mLの本体、ShakerLid は容量424 mLの小さい器です。両方とも初期状態は空で、開いた器として液を受けられます。本体とふたを接合して振る動作を使う標準配置には、部品の組み合わせが設定された BarTools/Shaker を選びます。

■ 3ピースシェーカー

BarTools/ThreePieceShaker/　ThreePieceShaker

本体、穴あきのストレーナー、キャップの組です。初めは組み上がっており、飲み物は容量500 mLの本体に入ります。ストレーナーを外すと本体の広い口から材料や氷を入れられます。ストレーナーとキャップを戻して密閉すると振って混ぜられます。キャップだけを外すと、ストレーナーが氷を止め、細い注ぎ口から液を移せます。

VR

対象・条件＝3ピース式の本体・ストレーナー・キャップ　操作ボタン・動作＝本体の広い口で材料を受け、ストレーナー、キャップの順に合わせる　起こること＝密閉して振れる。キャップだけを外すと細い注ぎ口が開く。
対象・条件＝密閉したシェーカー　操作ボタン・動作＝手に持って振る　起こること＝中の材料が混ざる。

デスクトップ

対象・条件＝ストレーナー装着済みの3ピース本体　操作ボタン・動作＝本体を持ち、キャップが近くにある状態で E　起こること＝キャップが開閉する。外すとストレーナーの細い口から注げる。
対象・条件＝密閉したシェーカー　操作ボタン・動作＝「Q 長押しで振る」で Q 長押し。離すと停止　起こること＝中の材料が混ざる。
対象・条件＝本体を手動で回す　操作ボタン・動作＝マウス中央ボタンを押しながら動かす　起こること＝手動回転中は自動の注ぎ・シェイクが止まる。

■ 3ピースの本体

BarTools/ThreePieceShaker/　Body

容量500 mL、初期状態は空の本体です。組としてのふたの接合・ストレーナー越しの注ぎ・密閉中のシェイクは、3部品とその接合が設定された ThreePieceShaker で使えます。

■ バースプーン

BarTools/　BarSpoon

液に入れてグラスの内壁に沿って回すと、層が混ざります。立てたスプーンに沿わせて別の液を注ぐと、混ざり方や泡立ちを抑えられます。VRでは液面をすくって空いた手の甲に滴を移し、その手を口元へ運ぶと味見できます。デスクトップでは開いたグラスを狙って左クリックを長押しするとステア、Q でスプーンをグラスに残し、味見の表示で E を押すと液面付近の味と香りが分かります。味見では器の液量は減りません。

VR

対象・条件＝バースプーンと開いたグラス　操作ボタン・動作＝スプーンの先を液に入れ、内壁に沿って円を描く　起こること＝液の層の境目が薄れ、色と味が混ざる。
対象・条件＝バースプーンを器内に残す　操作ボタン・動作＝器の中で手放す　起こること＝スプーンが器内に残る。静止したスプーンはかき混ぜる動作をしない。

デスクトップ

対象・条件＝バースプーンと開いたグラス　操作ボタン・動作＝スプーンで器の口を狙い、左クリック長押し　起こること＝液の層の境目が薄れ、色と味が混ざる。
対象・条件＝バースプーンを器内に残す　操作ボタン・動作＝「Q で置く」で Q　起こること＝スプーンが器内に残る。静止したスプーンはかき混ぜる動作をしない。

味見

環境＝VR　操作＝液面をすくい、空いた手の甲に滴を移して口に運ぶ。　結果＝すくった位置の味と香りが分かる。
環境＝デスクトップ　操作＝スプーンで開いた器を狙い、味見の表示で E。　結果＝液面付近の味と香りが分かる。

■ カクテルストレーナー

BarTools/　CocktailStrainer

注ぐ側のシェーカーやグラスの口に穴あき板を掛けてから傾けます。液は通り、氷や果物は注ぐ側に残ります。果肉を含む液はこされ、果肉に由来する粘りも減ります。

VR

対象・条件＝カクテルストレーナーと注ぐ側の器　操作ボタン・動作＝穴あき板を器の口に載せて放す　起こること＝注いでも氷や果物は元の器に残り、果肉が濾される。

デスクトップ

対象・条件＝カクテルストレーナーと注ぐ側の器　操作ボタン・動作＝ストレーナーで器の口を狙い、取り付け表示で左クリック　起こること＝注いでも氷や果物は元の器に残り、果肉が濾される。

■ 茶こし

BarTools/　TeaStrainer

受ける側のグラスの開口部に網を載せるか、その少し上に持って注ぎます。果肉の入った果汁が網を通ると、受けた液の果肉とそれに由来するとろみが減ります。グラスも網も立てて、網をグラスの口付近で放すと上に載り、グラスと一緒に動かせます。

VR

対象・条件＝茶こしと受ける側のグラス　操作ボタン・動作＝網を縁で放すか、注ぐ間は開口部の上に保持する　起こること＝網を通った液の果肉が減り、果肉によるとろみも下がる。

デスクトップ

対象・条件＝茶こしと受ける側のグラス　操作ボタン・動作＝茶こしで開いたグラスの口を狙い、取り付け表示で左クリック　起こること＝網を通った液の果肉が減り、果肉によるとろみも下がる。

■ ペストル

BarTools/　CocktailPestle

適した果物やミントを先に開いた器の中に入れます。ペストルの平らな先端で器の底や内壁に押し付けると、押された素材が果汁またはミント液に変わり、器に加わります。先端を持ち上げて次の素材を押すと、順に加工できます。

VR

対象・条件＝器内の果物・ミントとペストル　操作ボタン・動作＝ペストルで素材を底や内壁に押し付ける　起こること＝押した素材が果汁またはミント液に変わる。

デスクトップ

対象・条件＝器内の果物・ミントとペストル　操作ボタン・動作＝器内の素材にひし形を合わせ、「つぶす」で左クリック　起こること＝押した素材が果汁またはミント液に変わる。

■ ピンセット

BarTools/　CocktailTweezers

手の代わりに先端で果物やミントをつかみ、飾りの向きと位置を決められます。

VR

対象・条件＝果物・ミントとピンセット　操作ボタン・動作＝先端を素材に当てて Use　起こること＝ピンセットが素材をつかむ。手で直接持つこともできる。
対象・条件＝ピンセットで持った素材とグラス　操作ボタン・動作＝器の中または対応する縁で Use　起こること＝器に素材が入るか、縁に飾りが付く。縁の飾りは器と一緒に動く。

デスクトップ

対象・条件＝果物・ミントとピンセット　操作ボタン・動作＝素材を狙って左クリック　起こること＝ピンセットが素材をつかむ。手で直接持つこともできる。
対象・条件＝ピンセットで持った素材とグラス　操作ボタン・動作＝器内の丸、または縁のひし形を狙って左クリック　起こること＝器に素材が入るか、縁に飾りが付く。縁の飾りは器と一緒に動く。

■ ストロー

BarTools/Straw · BarTools/Straws/StrawCharcoal · BarTools/Straws/StrawCoralSpiral · BarTools/Straws/StrawGrapeSpiral · BarTools/Straws/StrawIvory · BarTools/Straws/StrawJade · BarTools/Straws/StrawLightBlue · BarTools/Straws/StrawMintPinstripe · BarTools/Straws/StrawPink · BarTools/Straws/StrawRaspberrySpiral · BarTools/Straws/StrawSodaSpiral · BarTools/Straws/StrawWhite · BarTools/Straws/StrawYellow

色やしま模様が違うストローは、飲み方が共通です。下端が液に浸かる深さでグラスに挿し、上端へ口を近づけると、グラスを傾けずに飲めます。下端が液面から出ると吸えなくなります。粉を付けたグラスでも口が縁に触れないため、ストローを使った分だけ液量が減り、縁取りは残ります。

VR

対象・条件＝ストローを飲み物入りのグラスへ入れる　操作ボタン・動作＝下端を液に浸して手放す　起こること＝ストローが器に残る。下端が液面より上なら深く入れ直す。
対象・条件＝液に浸かったストロー　操作ボタン・動作＝上端に口を近づけて保つ　起こること＝グラスを立てたまま少しずつ飲める。

デスクトップ

対象・条件＝ストローを飲み物入りのグラスへ入れる　操作ボタン・動作＝器の口を狙い、置き先の表示で左クリック　起こること＝ストローが器に残る。下端が液面より上なら深く入れ直す。
対象・条件＝液に浸かったストロー　操作ボタン・動作＝上端までアバターの頭を近づける　起こること＝グラスを立てたまま少しずつ飲める。

■ バーナー

BarTools/　FireBurner

手に持って Use を押している間だけ先端に炎が出ます。開いた器の表面に近づけると、上層のアルコール度数が20%以上の飲み物に着火できます。ボタンを離すとバーナーの火は消えます。着火した飲み物は表面のアルコールを消費し、度数が10%まで下がるか、対応するふたを閉じると消えます。

VR

対象・条件＝バーナーと開いた器の液面　操作ボタン・動作＝Use 長押しで先端を液面へ近づける　起こること＝先端に炎が出る。表面層のアルコール度数が20%以上なら飲み物に火が付く。
対象・条件＝点火中のバーナー　操作ボタン・動作＝Use を離す　起こること＝バーナーの火が消える。点火済みの飲み物は表面のアルコールを消費し、度数が10%まで下がると消火する。
対象・条件＝燃えている飲み物と閉められるふた　操作ボタン・動作＝ふたを閉じる　起こること＝飲み物の火が消える。

デスクトップ

対象・条件＝バーナーと開いた器の液面　操作ボタン・動作＝左クリック長押しで先端を液面へ近づける　起こること＝先端に炎が出る。表面層のアルコール度数が20%以上なら飲み物に火が付く。
対象・条件＝点火中のバーナー　操作ボタン・動作＝左ボタンを離す　起こること＝バーナーの火が消える。点火済みの飲み物は表面のアルコールを消費し、度数が10%まで下がると消火する。
対象・条件＝燃えている飲み物と閉められるふた　操作ボタン・動作＝開閉表示で E　起こること＝飲み物の火が消える。

■ 粉の振り出し容器

BarTools/PowderShakers/　CinnamonDispenser · CocoaDispenser · NutmegDispenser · SaltDispenser · SugarDispenser

穴から塩・砂糖・ココア・シナモン・ナツメグを少しずつ振り出す道具です。飲み物へ加えると中身の味・香りが変わります。塩や砂糖でグラスの縁を飾るときは、粉の入った皿を使います。

VR

対象・条件＝塩・砂糖・ココア・シナモン・ナツメグの振り出し容器　操作ボタン・動作＝穴を水平より下に向け、受ける器の上で振る　起こること＝粉が器に入り、中身に素材の味や香りが加わる。
対象・条件＝粉を止める・別の器に移る　操作ボタン・動作＝振るのをやめる　起こること＝粉の放出が止まる。

デスクトップ

対象・条件＝塩・砂糖・ココア・シナモン・ナツメグの振り出し容器　操作ボタン・動作＝器の口を狙い、左クリックで0.5 mL振り入れる。連続で振るには長押し　起こること＝粉が器に入り、中身に素材の味や香りが加わる。
対象・条件＝粉を止める・別の器に移る　操作ボタン・動作＝左ボタンを離して狙い直す　起こること＝粉の放出が止まる。

■ 塩皿・砂糖皿

BarTools/　SaltDish · SugarDish

塩皿・砂糖皿には約14.7 mLの粉が入っています。机に水平に置き、上を空け、隣に空の対応グラスを置きます。VRではグラスを逆さにし、縁を粉に当てます。少し傾けて片側だけ触れさせると、その側だけに粒が付きます。接触した状態でグラスを回すと、粉が付く範囲が広がります。

起こしたグラスには粉が付いた箇所に粒が残ります。その側を口に当てると、触れたところの粉が減り、塩なら塩味、砂糖なら甘味が口に残ります。口に付けなかった側の粉は残り、味センサーを近づけると位置ごとの違いを読めます。ストローで飲むと縁取りは残ります。粉の付いた縁を別の器の液に浸すと、粉が溶けて液に味が移ります。

VR

対象・条件＝縁取りに対応した空のグラスと塩皿・砂糖皿　操作ボタン・動作＝グラスを逆さにし、縁を粉に当てて回す　起こること＝粉に触れた部分に縁取りが付く。付いた場所を味センサーで測れる。
対象・条件＝粉が付いたグラスの縁　操作ボタン・動作＝粉の付いた側を自分の口元に当てる　起こること＝口に触れた位置の粉が減り、塩なら塩味、砂糖なら甘味が口に残る。触れていない側の粉は残る。
対象・条件＝縁に粉が付いたグラスとストロー　操作ボタン・動作＝ストローの下端を液に浸し、上端に口を近づける　起こること＝ストローから飲むと液が減る。縁に口を付けないので、縁の粉は残る。

デスクトップ

対象・条件＝縁取りに対応した空のグラスと塩皿・砂糖皿　操作ボタン・動作＝空のグラスで皿を狙い、左クリック。回すには長押し　起こること＝粉に触れた部分に縁取りが付く。付いた場所を味センサーで測れる。
対象・条件＝粉が付いたグラスの縁　操作ボタン・動作＝グラスを持ち「飲む」で左クリック　起こること＝口に触れた位置の粉が減り、塩なら塩味、砂糖なら甘味が口に残る。触れていない側の粉は残る。
対象・条件＝縁に粉が付いたグラスとストロー　操作ボタン・動作＝ストローの下端を液に浸し、上端に口を近づける　起こること＝ストローから飲むと液が減る。縁に口を付けないので、縁の粉は残る。

■ 提供・記録・計測

■ カクテルの名前札

Extras/　CocktailNamePlate

対応するグラスには名前札が組み込まれています。飲み物を入れ、グラスを立てて手放すと、材料の比率や飾りに合うカクテル名と星が底の周囲に現れ、約10秒で消えます。候補を区別できない飲み物では複数の名前が表示され、どの処方にも合わないときは文字が出ません。標準ではグラスから4 m以内で読めます。

VR

対象・条件＝飲み物の入った対応グラス　操作ボタン・動作＝グラスを立てて手放す　起こること＝材料の比率と飾りが処方に合うと、足元にカクテル名と星が出る。合う候補がなければ表示は空欄。

デスクトップ

対象・条件＝飲み物の入った対応グラス　操作ボタン・動作＝グラスを立て、右クリックで置く　起こること＝材料の比率と飾りが処方に合うと、足元にカクテル名と星が出る。合う候補がなければ表示は空欄。

■ ドリンクカード

Extras/DrinkCard/　DrinkCard

白紙のカードを飲み物の入ったグラスに使うと、その飲み物の層や飾りを記録できます。レシピ本に使うと、表示中の処方を写せます。記録済みカードは上書きされません。ゴミ箱で回収すると、白紙のカードが元の位置に戻ります。

作成では、液や縁の粉が残っていない、口の開いたグラスにカードを使います。容量を超える量、ワールドにない香味・飾り、器にない模様などは可能な範囲で作成し、制限を表示します。再現ではカードを器に使って開始し、自分で材料を加えるとヒント欄の進捗が変わります。ヒント欄から材料を呼び、使い終わったらその呼び出しで移動した品を返せます。

カードの背面から「ドリンクのパスワード」を開くと、記録した飲み物を文字列としてコピーできます。白紙カードには文字列を貼り付けて読み込めます。デスクトップでは持ったまま Q で作成・再現の切り替え、E でパスワード画面を開きます。対応する送信機能を組み込んだ自分のアバターからは、手に持った白紙カードへ飲み物を受け取れます。

VR

対象・条件＝白紙のカードと飲み物入りの器　操作ボタン・動作＝カードを器に当てて Use　起こること＝器の飲み物をドリンクカードに記録する。
対象・条件＝白紙のカードとレシピ本　操作ボタン・動作＝表示中の本にカードを当てて Use　起こること＝表示中の処方をカードに写す。
対象・条件＝記録済みカードのモード切り替え　操作ボタン・動作＝カードのモード切替ボタンを押す　起こること＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
対象・条件＝作成モードのカードと対応する空のグラス　操作ボタン・動作＝カードをグラスに当てて Use　起こること＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
対象・条件＝再現モードのカードとグラス　操作ボタン・動作＝対象のグラスに当てて Use　起こること＝再現の開始・終了を切り替える。材料を自分で加えるとヒント欄の進捗が変わる。
対象・条件＝カードの「ドリンクのパスワード」　操作ボタン・動作＝背面のボタンを押す　起こること＝記録済みなら飲み物を表す文字列を表示する。書き込み可能な白紙カードでは文字列を読み込める。
対象・条件＝パスワード画面の入力欄　操作ボタン・動作＝VRChat キーボードでコピー・貼り付け。読み込み時は「カードに入れる」を押す　起こること＝有効な文字列を白紙カードに読み込むと、その飲み物を作成・再現できる。不完全な文字列にはエラーが出る。
対象・条件＝専用の送信機能を持つ自分のアバターと白紙カード　操作ボタン・動作＝アバターメニューでドリンクを選び、持ったカードを送信部にかざす　起こること＝受信表示の後、選んだ飲み物が書き込まれる。読取専用カードと記録済みカードには上書きできない。

デスクトップ

対象・条件＝白紙のカードと飲み物入りの器　操作ボタン・動作＝カードを持ち、器を狙って左クリック　起こること＝器の飲み物をドリンクカードに記録する。
対象・条件＝白紙のカードとレシピ本　操作ボタン・動作＝カードで本を狙って左クリック　起こること＝表示中の処方をカードに写す。
対象・条件＝記録済みカードのモード切り替え　操作ボタン・動作＝カードを持って Q　起こること＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
対象・条件＝作成モードのカードと対応する空のグラス　操作ボタン・動作＝空のグラスを狙い左クリック　起こること＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
対象・条件＝再現モードのカードとグラス　操作ボタン・動作＝グラスを狙って左クリック　起こること＝再現の開始・終了を切り替える。材料を自分で加えるとヒント欄の進捗が変わる。
対象・条件＝カードの「ドリンクのパスワード」　操作ボタン・動作＝カードを持って E　起こること＝記録済みなら飲み物を表す文字列を表示する。書き込み可能な白紙カードでは文字列を読み込める。
対象・条件＝パスワード画面の入力欄　操作ボタン・動作＝Ctrl+C でコピー、Ctrl+V で貼り付け。読み込み時は「カードに入れる」を左クリック　起こること＝有効な文字列を白紙カードに読み込むと、その飲み物を作成・再現できる。不完全な文字列にはエラーが出る。
対象・条件＝専用の送信機能を持つ自分のアバターと白紙カード　操作ボタン・動作＝アバターメニューでドリンクを選び、手に持ったカードと送信部を接触させる　起こること＝受信表示の後、選んだ飲み物が書き込まれる。読取専用カードと記録済みカードには上書きできない。

■ 記入済みカード

Extras/DrinkCard/DrinkCardAuthor · Extras/DrinkCard/Authored/DrinkCard_Mojito · Extras/DrinkCard/Authored/DrinkCard_Shandy · Extras/DrinkCard/Authored/DrinkCard_Vodka_Collins

DrinkCardAuthor はワールド作者が内容を設定する読取専用カードの元です。Authored のモヒート、シャンディ、ウォッカコリンズには飲み物があらかじめ記録されています。口の開いた空のグラスと一緒に置くと、すぐに作成または再現できます。回収後も作者が設定した内容で元の位置に戻り、来場者が書き換えることはできません。

VR

対象・条件＝記録済みカードのモード切り替え　操作ボタン・動作＝カードのモード切替ボタンを押す　起こること＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
対象・条件＝作成モードのカードと対応する空のグラス　操作ボタン・動作＝カードをグラスに当てて Use　起こること＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
対象・条件＝再現モードのカードとグラス　操作ボタン・動作＝対象のグラスに当てて Use　起こること＝再現の開始・終了を切り替える。材料を自分で加えるとヒント欄の進捗が変わる。

デスクトップ

対象・条件＝記録済みカードのモード切り替え　操作ボタン・動作＝カードを持って Q　起こること＝作成と再現を切り替える。作者が用意した読取専用カードでも利用できる。
対象・条件＝作成モードのカードと対応する空のグラス　操作ボタン・動作＝空のグラスを狙い左クリック　起こること＝記録した飲み物を作成する。容量や在庫が足りない場合は結果表示で確認できる。ふたを開け、液や縁の粉が残っていないグラスを使う。
対象・条件＝再現モードのカードとグラス　操作ボタン・動作＝グラスを狙って左クリック　起こること＝再現の開始・終了を切り替える。材料を自分で加えるとヒント欄の進捗が変わる。

■ 温冷プレート

Extras/TemperaturePlate/　HeatPlate · CoolPlate

HeatPlate は60 °C、CoolPlate は4 °Cに向けて、プレートに置いた器の飲み物の温度を徐々に変えます。器を載せたまま味センサーで測ると経過を読めます。途中で温冷台から器を移すこともできます。

VR

対象・条件＝飲み物の入った対応容器と温冷プレート　操作ボタン・動作＝プレートの上で手放す　起こること＝温める台では60 °C、冷やす台では4 °Cに近づく。味センサーで同じ層を測ると温度の変化が分かる。

デスクトップ

対象・条件＝飲み物の入った対応容器と温冷プレート　操作ボタン・動作＝プレートの上で右クリックして置く　起こること＝温める台では60 °C、冷やす台では4 °Cに近づく。味センサーで同じ層を測ると温度の変化が分かる。

■ 味センサー

Extras/TasteSensor/　TasteSensor

持ったセンサーの上端を、測りたい液の層・グラスの縁・自分の口元へ近づけます。液では先端位置の味や香りのほか、器内の量、温度、粘度などを表示します。縁ではその位置に付いた粉、口元では直前に飲食して口に残った味・香りを読めます。時間が経つと口の中に残る味は薄れます。Use（デスクトップでは左クリック）で HOLD にすると測定値を固定でき、もう一度押すと LIVE に戻ります。取得できない値は「—」です。

VR

対象・条件＝味センサーの先端　操作ボタン・動作＝液の層・グラスの縁・自分の口元へ近づける　起こること＝液では味・香り・温度など、縁では粉、口元では飲食後に残った味を読める。「—」は測れない項目。
対象・条件＝センサーが LIVE のとき　操作ボタン・動作＝Use　起こること＝HOLD で表示を固定する。もう一度押すと LIVE に戻る。

デスクトップ

対象・条件＝味センサーの先端　操作ボタン・動作＝持ったセンサーの先を測りたい位置に合わせる　起こること＝液では味・香り・温度など、縁では粉、口元では飲食後に残った味を読める。「—」は測れない項目。
対象・条件＝センサーが LIVE のとき　操作ボタン・動作＝左クリック　起こること＝HOLD で表示を固定する。もう一度押すと LIVE に戻る。

■ まとめて置く

ALLInOne

ALLInOne は製品の見本を広い場所に並べた配置です。試用する机の高さに底を合わせます。サービス用のセットは必要な品が初期配置済みで、棚の位置が各品の戻り先になります。SetBar はレシピ本とバーマット、SetHome はレシピ本と缶・木のゴミ箱、SetGathering は壁付けの定量ディスペンサーと金属のゴミ箱を含みます。SetCafe はデザート用の器と温冷台、SetParty はシャンパンタワー、SetIzakaya はビールサーバーと樹脂のゴミ箱を備えます。自動返却は SetBar・SetCafe・SetParty の対象品が1800秒、その他のセットの対象品が60秒です。

Sets/　SetBar · SetCafe · SetGathering · SetHome · SetIzakaya · SetParty

用途別に器や材料を並べたセットです。内容、回収時間、本・マット・箱の有無はセット別の一覧で確認できます。

■ 組み込み部品

以下は完成品に組み込む部品です。通常の設置では上の完成品を選んでください。

_Parts/Property/　PropertyAbsinthe · PropertyAmaro · PropertyAppleCider · PropertyAppleJuice · PropertyAromaticBitters · PropertyBeerDry · PropertyBeerIPA · PropertyBeerKuro · PropertyBeerNama · PropertyBerryLiqueur · PropertyBitterAperitif · PropertyBlackTea · PropertyBlueCuracao · PropertyBrandy · PropertyCherryJuice · PropertyCoconutMilk · PropertyCoffee · PropertyCoffeeLiqueur · PropertyCola · PropertyCranberryJuice · PropertyCream · PropertyCreamLiqueur · PropertyDryFortifiedWhiteWine · PropertyDryVermouth · PropertyEggWhite · PropertyEggYolk · PropertyEnergyDrink · PropertyFalernum · PropertyGin · PropertyGingerAle · PropertyGingerJuice · PropertyGrapefruitPeelEssence · PropertyGreenTea · PropertyGrenadine · PropertyHerbalLiqueur · PropertyHoneySyrup · PropertyLemon · PropertyLemonPeelEssence · PropertyLemonPulpJuice · PropertyLimeJuice · PropertyLimePeelEssence · PropertyLovePotion · PropertyLycheeLiqueur · PropertyMaraschinoLiqueur · PropertyMelonLiqueur · PropertyMilk · PropertyMintJuice · PropertyOrangeBitters · PropertyOrangeBlossomEssence · PropertyOrangeJuice · PropertyOrangeLiqueur · PropertyOrangePeelEssence · PropertyOrangePulpJuice · PropertyOrgeat · PropertyPassionFruitSyrup · PropertyPeachLiqueur · PropertyPineappleJuice · PropertyPinkGrapefruitJuice · PropertyRaspberrySyrup · PropertyRedBitterLiqueur · PropertyRedWine · PropertyRoseEssence · PropertySimpleSyrup · PropertySloeLiqueur · PropertySparklingWater · PropertySparklingWine · PropertySpiceEssence · PropertyStrawberryJuice · PropertySweetFortifiedRedWine · PropertySweetVermouth · PropertyTequila · PropertyVodka · PropertyWater · PropertyWhiskey · PropertyWhiteRum · PropertyWhiteWine · PropertyWholeEgg

器・瓶・ディスペンサーに使う飲み物の設定です。上・中・下層の色や味、香味の成分、粘度、初期温度・量を保持します。炭酸水・生ビールなど設定した材料によって、同じサーバーでも吐出する飲み物が変わります。

_Parts/Flavor/　DrinkFlavorAgave · DrinkFlavorAlcohol · DrinkFlavorAlmond · DrinkFlavorApple · DrinkFlavorBerry · DrinkFlavorBitterOrange · DrinkFlavorBlackTea · DrinkFlavorCaffeine · DrinkFlavorCarawaySeed · DrinkFlavorCherry · DrinkFlavorCider · DrinkFlavorCinnamon · DrinkFlavorCitrusPeel · DrinkFlavorCocoa · DrinkFlavorCoconut · DrinkFlavorCoffee · DrinkFlavorCoriander · DrinkFlavorCranberry · DrinkFlavorCream · DrinkFlavorEgg · DrinkFlavorGinger · DrinkFlavorGrape · DrinkFlavorGrapefruit · DrinkFlavorGrapefruitPeel · DrinkFlavorGreenTea · DrinkFlavorHerb · DrinkFlavorHoney · DrinkFlavorHop · DrinkFlavorJuniper · DrinkFlavorLemon · DrinkFlavorLemonPeel · DrinkFlavorLime · DrinkFlavorLimePeel · DrinkFlavorLove · DrinkFlavorLychee · DrinkFlavorMalt · DrinkFlavorMellow · DrinkFlavorMelon · DrinkFlavorMilk · DrinkFlavorMint · DrinkFlavorNutmeg · DrinkFlavorOak · DrinkFlavorOrange · DrinkFlavorOrangeBlossom · DrinkFlavorOrangePeel · DrinkFlavorPassionFruit · DrinkFlavorPeach · DrinkFlavorPineapple · DrinkFlavorPomegranate · DrinkFlavorPulp · DrinkFlavorRaspberry · DrinkFlavorRoasted · DrinkFlavorRose · DrinkFlavorSakura · DrinkFlavorSloe · DrinkFlavorSparkling · DrinkFlavorSpice · DrinkFlavorStrawberry · DrinkFlavorSugarcane · DrinkFlavorWine · DrinkFlavorWormwood

中身に組み込む香味成分です。果実や香草の成分は香りを表し、甘味・酸味・苦味などは中身側の値で調整します。Alcohol は度数と揮発、Sparkling は炭酸の泡、Pulp は潰した果物の粒、Mellow はシェイクで増える口当たりにも関わります。

_Parts/SurfacePatterns/　PatternCream · PatternGlass · PatternSpray0 · PatternSpray1 · PatternSpray10 · PatternSpray2 · PatternSpray3 · PatternSpray4 · PatternSpray5 · PatternSpray6 · PatternSpray7 · PatternSpray8 · PatternSpray9

液体や器の表面に表示する模様のプリセットです。作者が用意した模様スプレーを対応する器へ40 cm以内から向けて使うと、霧と音とともに模様が付きます。固定ボタンに割り当てた場合はボタンで付けられます。器は模様を最大4個まで保持します。

_Parts/PowderSystem/GeneratedGlasses/　PowderCocktailGlass · PowderCoupeGlass · PowderFluteGlass · PowderRocksGlass · PowderSakeDish · PowderTumblerGlass · PowderWineGlass

飲み口の形に合わせた縁取り用の器です。縁のどこが粉の山・液・口に触れたかを判定し、付いた範囲に合わせて粒を表示します。来場者に提供するときは Glasses 内から使いたい形の完成品を選べます。

_Parts/PowderSystem/　PowderEmitEffecter

振り出し容器から粉が落ちるときに粒を表示する部品です。何の粉がどの量だけ入るかは、振り出した容器と受ける器で決まります。

BarTools/PowderShakers/　PowderDispenserBase

粉穴の向きと振る動きを判定する共通の容器です。ワールドに塩・砂糖・香辛料を置くときは、同じフォルダーにある素材名の付いた完成品を選びます。

_Parts/　FloatingIce · FloatingIceCubes · FloatingCrushedIce

各バケツに入る丸氷・角氷・クラッシュアイスです。グラスへ移すと液面に浮き、飲み物の温度に応じて溶け、体積が小さくなります。

_Parts/　GlassOnTheRock

背の低い広口グラスを構成する器部品です。ワールドに飲み物を受ける完成品を置くときは Glasses/GlassRocks を使います。

_Parts/BasicPrefab/　DrinkPickup · DrinkController · DrinkFixing

DrinkPickup は持つ・使う・放す操作と状態、DrinkController は飲む・注ぐ・混合などの液体処理、DrinkFixing は固定サーバーの時間式・定量式の吐出を担当します。これらは完成品の中に設定されています。

_Parts/BasicPrefab/　DesktopPourGuide · FloatingItemDesktopGuide

DesktopPourGuide は注ぐ器の開口部や操作内容を表示します。FloatingItemDesktopGuide は氷や飾りを置ける場所を示し、器内と縁を目印で区別します。対象の道具をデスクトップで持つと使用されます。

_Parts/BasicPrefab/　EmitDirectionPlacer · LiquidVolumePlacer

EmitDirectionPlacer は注ぎ口から出る位置・向き、LiquidVolumePlacer は器の内部に表示する液体の位置・大きさを合わせるための制作部品です。

_Parts/BasicPrefab/　OralTasteEffecter

飲み物や食用の飾りを口へ運んだとき、その人に味・香りを表示する部品です。対応する器内で使われ、個人の口に残った味は味センサーでも確認できます。

_Parts/BasicPrefab/　RespawnButton · RespawnFeature · RespawnIndicator · RespawnTrashBox

RespawnButton は手動返却の予告開始・取り消し、RespawnFeature は返却の待ち時間と初期位置への移動、RespawnIndicator は返却前の予告を受け持ちます。RespawnTrashBox は品が投入口に届いたときの音と回収演出に使われます。これらは缶やゴミ箱などに組み込まれています。

_Parts/BasicPrefab/　TowerNode

シャンパンタワーの一つ一つの器です。上段の器からあふれた飲み物が下段の対応する器へ渡るよう、タワー配置ツールが器を並べて組み合わせます。

_Parts/BasicPrefab/　GourmetSticker · GourmetSticker Mono

瓶・タップなどに貼る製品ステッカーです。GourmetSticker はカラー、GourmetSticker Mono は単色で表示します。

Assets/IriseGourmetPrefabs/Model/　IGP_IceTongsTemp

アイストングの外観を作るモデルです。氷をつかむ判定と操作を備えた完成品は Ice/IceTongs です。

■ ファイル名が違う場合

左は配布済みβ1、右は同じアセットの整理後の名前です。使用中の Project にある方を選びます。

β1＝BarTools/Jigger　整理後＝BarTools/Jigger30_60
β1＝BarTools/PowderShakers/CinnamonDispenser　整理後＝BarTools/PowderShakers/PowderShakerCinnamon
β1＝BarTools/PowderShakers/CocoaDispenser　整理後＝BarTools/PowderShakers/PowderShakerCocoa
β1＝BarTools/PowderShakers/NutmegDispenser　整理後＝BarTools/PowderShakers/PowderShakerNutmeg
β1＝BarTools/PowderShakers/PowderDispenserBase　整理後＝_Parts/PowderShakerBase
β1＝BarTools/PowderShakers/SaltDispenser　整理後＝BarTools/PowderShakers/PowderShakerSalt
β1＝BarTools/PowderShakers/SugarDispenser　整理後＝BarTools/PowderShakers/PowderShakerSugar
β1＝BarTools/SaltDish　整理後＝BarTools/DishSalt
β1＝BarTools/SugarDish　整理後＝BarTools/DishSugar
β1＝BarTools/ThreePieceShaker/Body　整理後＝_Parts/ShakerCobbler/Body
β1＝BarTools/ThreePieceShaker/ThreePieceShaker　整理後＝BarTools/ShakerCobbler
β1＝Extras/DrinkCard/Authored/DrinkCard_Mojito　整理後＝Extras/DrinkCard/Authored/DrinkCardMojito
β1＝Extras/DrinkCard/Authored/DrinkCard_Shandy　整理後＝Extras/DrinkCard/Authored/DrinkCardShandy
β1＝Extras/DrinkCard/Authored/DrinkCard_Vodka_Collins　整理後＝Extras/DrinkCard/Authored/DrinkCardVodkaCollins
β1＝Extras/TemperaturePlate/CoolPlate　整理後＝Extras/TemperaturePlate/PlateCool
β1＝Extras/TemperaturePlate/HeatPlate　整理後＝Extras/TemperaturePlate/PlateHeat
β1＝Fruits/Garnish/Cherry_Visual　整理後＝_Parts/Garnish/Cherry_Visual
β1＝Fruits/Garnish/LemonHalfSlice_Visual　整理後＝_Parts/Garnish/LemonHalfSlice_Visual
β1＝Fruits/Garnish/LemonSlice_Visual　整理後＝_Parts/Garnish/LemonSlice_Visual
β1＝Fruits/Garnish/MintSprig_Visual　整理後＝_Parts/Garnish/MintSprig_Visual
β1＝Fruits/Garnish/OrangeHalfSlice_Visual　整理後＝_Parts/Garnish/OrangeHalfSlice_Visual
β1＝Fruits/Garnish/OrangeSlice_Visual　整理後＝_Parts/Garnish/OrangeSlice_Visual
β1＝Fruits/Garnish/PineappleSlice_Visual　整理後＝_Parts/Garnish/PineappleSlice_Visual
β1＝Fruits/Garnish/PinkGrapefruitHalfSlice_Visual　整理後＝_Parts/Garnish/PinkGrapefruitHalfSlice_Visual
β1＝Fruits/Garnish/PinkGrapefruitSlice_Visual　整理後＝_Parts/Garnish/PinkGrapefruitSlice_Visual
β1＝Fruits/Garnish/SoftServe_Visual　整理後＝_Parts/Garnish/SoftServe_Visual
β1＝Fruits/Garnish/StrawberryHalf_Visual　整理後＝_Parts/Garnish/StrawberryHalf_Visual
β1＝Fruits/Garnish/Strawberry_Visual　整理後＝_Parts/Garnish/Strawberry_Visual
β1＝Fruits/Garnish/VanillaIceCream_Visual　整理後＝_Parts/Garnish/VanillaIceCream_Visual
β1＝Ice/CrushedIceBucket　整理後＝Ice/IceBucketCrushed
β1＝Ice/IceCubeBucket　整理後＝Ice/IceBucketCube

【05】 セットの内訳

まずワールドの机に Collider を設定し、その天板にセットの底を合わせてください。各品の最初の位置が戻り先です。壁掛けディスペンサーのあるセットは背を壁に合わせます。足りない本・マット・缶・箱は単品で追加できます。 標準の設置手順

下の内訳の FruitTray… はトレーの名前です。果物を並べたトレーを追加する操作は果物のトレーを参照してください。

セット＝SetBar　用途＝バー　自動返却＝1800秒　本＝1　マット＝1　ゴミ箱＝—
セット＝SetCafe　用途＝カフェ　自動返却＝1800秒　本＝—　マット＝—　ゴミ箱＝—
セット＝SetParty　用途＝パーティー　自動返却＝1800秒　本＝—　マット＝—　ゴミ箱＝—
セット＝SetIzakaya　用途＝居酒屋　自動返却＝60秒　本＝—　マット＝—　ゴミ箱＝樹脂
セット＝SetHome　用途＝自宅　自動返却＝60秒　本＝1　マット＝—　ゴミ箱＝木製
セット＝SetGathering　用途＝集会　自動返却＝60秒　本＝—　マット＝—　ゴミ箱＝金属

以下は配布済みβ1の各セットに組み込まれたプレハブです。個数はセット1つ分です。

■ SetBar — バー

炭酸水のタップ、シェーカー2種、材料棚を使う本格的な調製台。

- BarTools　BarMat · BarSpoon · CocktailPestle · CocktailStrainer · CocktailTweezers · FireBurner · Jigger · Jigger30_45 · SaltDispenser · SugarDispenser · Shaker · StrawCharcoal · StrawJade · StrawPink · StrawWhite · TeaStrainer · ThreePieceShaker
- Bottles　BottleAbsinthe · BottleAmaro · BottleAppleCider · BottleAppleJuice · BottleAromaticBitters · BottleBerryLiqueur · BottleBitterAperitif · BottleBrandy · BottleCoffeeLiqueur · BottleCranberryJuice · BottleCreamLiqueur · BottleDryFortifiedWhiteWine · BottleDryVermouth · BottleFalernum · BottleGin · BottleGingerAle · BottleGrapefruitPeelEssence · BottleGrenadine · BottleHerbalLiqueur · BottleHoneySyrup · BottleLemonPeelEssence · BottleLimeJuice · BottleLimePeelEssence · BottleLovePotion · BottleLycheeLiqueur · BottleMaraschinoLiqueur · BottleOrangeBitters · BottleOrangeBlossomEssence · BottleOrangeLiqueur · BottleOrangePeelEssence · BottleOrgeat · BottlePassionFruitSyrup · BottlePeachLiqueur · BottlePineappleJuice · BottleRaspberrySyrup · BottleRedWine · BottleRoseEssence · BottleSimpleSyrup · BottleSloeLiqueur · BottleSparklingWine · BottleSpiceEssence · BottleSweetFortifiedRedWine · BottleSweetVermouth · BottleTequila · BottleVodka · BottleWhiskey · BottleWhiteRum
- Dispensers　BeerTap
- Extras　CocktailNamePlate · DrinkCard × 3 · RecipeBook · TableColliderRect × 7
- Fruits　FruitTrayCherry · FruitTrayLemonSlice · FruitTrayLimeSlice · FruitTrayMintSprig · FruitTrayOrangeSlice
- Glasses　GlassCocktail · GlassCoupe · GlassFlute · GlassRocks × 3 · GlassShot × 2 · GlassTumbler · GlassWine
- Ice　CrushedIceBucket · IceBucketRound · IceCubeBucket · IcePick · IceTongs
- Pitchers　PitcherBlackTea · PitcherCoconutMilk · PitcherCoffee · PitcherCream · PitcherEggWhite · PitcherEggYolk · PitcherGingerJuice · PitcherGreenTea · PitcherWholeEgg

■ SetCafe — カフェ

コーヒーなどのピッチャー、果物、アイス、温冷台を使うデザート向け。

- BarTools　CinnamonDispenser · CocoaDispenser · NutmegDispenser · SaltDispenser · SugarDispenser · StrawCharcoal · StrawCoralSpiral · StrawGrapeSpiral · StrawIvory · StrawJade · StrawLightBlue · StrawMintPinstripe · StrawPink · StrawRaspberrySpiral · StrawSodaSpiral · StrawWhite · StrawYellow
- Bottles　BottleAppleJuice · BottleCoffeeLiqueur · BottleCranberryJuice · BottleCreamLiqueur · BottleHoneySyrup · BottlePassionFruitSyrup · BottlePeachLiqueur · BottlePineappleJuice · BottleRaspberrySyrup · BottleRedWine · BottleSimpleSyrup · BottleWhiskey · WhiteWineBottle
- Extras　DrinkCard × 3 · TableColliderRect × 8 · CoolPlate · HeatPlate
- Fruits　SoftServe × 3 · VanillaIceCream × 3 · FruitTrayMintSprig · FruitTrayOrangeSlice · FruitTrayStrawberry
- Glasses　GlassCup × 3 · GlassTumbler × 3 · GlassWine × 2
- Ice　IceCubeBucket · IceTongs
- Pitchers　PitcherBlackTea · PitcherCoffee · PitcherCream · PitcherGreenTea · PitcherMilk · PitcherOrangeJuice · PitcherSparklingWater

■ SetParty — パーティー

タワーの頂上へ注げる高さと、周囲にグラスを受け渡す空間を確保。

- Bottles　BottleAppleJuice · BottleGingerAle · BottleRedWine × 2 · BottleSparklingWine × 2 · WhiteWineBottle × 2
- Dispensers　BeerBarrelTap
- Extras　DrinkCard × 3 · TableColliderRect × 6
- Fruits　FruitTrayCherry · FruitTrayOrangeSlice · FruitTrayPineappleSlice · FruitTrayStrawberry
- Glasses　ChampagneTower · GlassBeerMug × 6 · GlassTumbler × 6 · GlassWine × 6
- Ice　IceCubeBucket · IceTongs
- Pitchers　PitcherOrangeJuice · PitcherSparklingWater

■ SetIzakaya — 居酒屋

1卓4人分。ビールやハイボールを自分で注ぎ、缶は樹脂の箱へ。

- Bottles　BottleBeerDry · BottleBeerIPA · BottleBeerKuro · BottleBeerNama · BottleWhiskey
- Cans　CanCola × 2 · CanGingerAle × 2 · CanSparklingWater × 2
- Dispensers　BeerTap
- Extras　DrinkCard × 3 · TableColliderRect × 6 · TrashBoxPlastic
- Fruits　FruitTrayLemonSlice
- Glasses　GlassBeerMug × 4 · GlassTumbler × 4
- Ice　IceCubeBucket · IceTongs
- Pitchers　PitcherGreenTea · PitcherOrangeJuice

■ SetHome — 自宅

缶9種、レシピ本、木のゴミ箱があります。材料を並べるならマットを追加。

- BarTools　BarSpoon · Jigger · SaltDispenser · SugarDispenser · Shaker · StrawCharcoal · StrawJade · StrawPink · StrawWhite
- Bottles　BottleAppleJuice · BottleBeerDry · BottleBeerIPA · BottleBeerKuro · BottleBeerNama · BottleCranberryJuice · BottleGin · BottleLemonJuice · BottleLiqueurBlue · BottleLiqueurGreen · BottleLiqueurRed · BottlePineappleJuice · BottleRedWine · BottleSimpleSyrup · BottleSparklingWine · BottleTequila · BottleVodka · BottleWhiskey · BottleWhiteRum · WhiteWineBottle
- Cans　CanAppleCider · CanBeerDry · CanBeerIPA · CanBeerKuro · CanBeerNama × 2 · CanCola × 2 · CanEnergyDrink · CanGingerAle · CanSparklingWater
- Extras　DrinkCard × 3 · RecipeBook · TableColliderRect × 8 · CoolPlate · HeatPlate · TrashBoxWood
- Fruits　FruitTrayLemonSlice · FruitTrayStrawberry
- Glasses　GlassBeerMug × 4 · GlassCup × 4 · GlassRocks × 2 · GlassTumbler × 4 · GlassWine × 4
- Ice　IceCubeBucket · IceTongs
- Pitchers　PitcherBlackTea · PitcherCoffee · PitcherGreenTea · PitcherMilk · PitcherOrangeJuice · PitcherSparklingWater

■ SetGathering — 集会

壁付けディスペンサー8台がソフトドリンクを満杯まで、ウイスキーを45 mL、赤白ワインを120 mLずつ提供。

- BarTools　StrawCharcoal · StrawJade · StrawPink · StrawWhite
- Dispensers　BeerTap · LiquorDispenser × 8
- Extras　DrinkCard × 3 · TableColliderRect × 5 · TrashBoxSteel
- Glasses　GlassBeerMug × 4 · GlassTumbler × 10 · GlassWine × 4
- Ice　IceCubeBucket · IceTongs

【06】 Unity の設定ツール

メニューは Unity 上部の Irise にあります。ツール上部の Language で日英を切り替え、再コンパイルを待つとメニュー名も切り替わります。通常の設置に使うのは次の2か所です。

■ テーブルコライダー

Irise > ワールド配置 > テーブルコライダー自動設定。Hierarchy の机を選び、対象台数を確認して設定します。複数の棚がある場合の選択、手動設定、置けるかの試し方は標準の設置手順にあります。

■ リスポーン設定

Irise > シーン配置物の管理 > リスポーン設定。対象の名前・場所・待ち秒数で一覧を絞ります。行の名前を押すとシーン内の実物を選択できます。缶だけを変更する例では CanCola を検索し、場所が目的の棚か確認してその行の秒数を変えます。行単位の下限は20秒。一括設定のスライダーは20～1800秒で、適用時に表示中の対象の有効・延長・秒数をすべて書き込みます。

■ ワールド配置

メニュー＝プレハブを配置　選ぶものと結果＝シーンに追加したい完成品を選ぶ。配置後は天板や棚に高さを合わせる。
メニュー＝シャンパンタワー　選ぶものと結果＝元にするグラスと段数を選び「タワーをシーンに配置」。最上段に注いで確認。
メニュー＝果物のバット　選ぶものと結果＝果物、個数、並べ方を選んでトレーを作成。
メニュー＝ディスペンサー　選ぶものと結果＝飲み物と吐出量を選び、壁面をドラッグして配置。定量を選ぶと指定した分量で止まり、満杯を選ぶと手に持った器の空き容量に合わせて注ぐ。

■ 器と小物

メニュー＝グラスを作る　用途＝断面を指定して液体を受けるグラスを作る。
メニュー＝ボトルモデルを作る　用途＝瓶の外形を作る。
メニュー＝飲み物ラベル　用途＝瓶や缶のラベルを編集。Hierarchy の対象の右クリックからも開ける。
メニュー＝模様のスプレー　用途＝器に付ける表面模様を作る。
メニュー＝作者のドリンクカード　用途＝飲み物の保存データを入れ、客に配る読取専用カードを作成。
メニュー＝氷や果物の大きさ　用途＝選択した氷・果物を調整。
メニュー＝選んだ果物を飾りにする　用途＝選んだ果物モデルを器に載せられる飾りにする。

Hierarchy の 右クリック > Irise > 瓶の口 はポアラーまたは開いた口を選ぶ操作です。

■ 飲み物とカクテル

オリジナルレシピは カクテルを作る を開き、名前、使用する器、材料と注ぐ順を設定して レシピ帳に登録 を押します。追加した処方が名前判定の候補になります。

メニュー＝飲み物を作る　用途＝色、味、香り、炭酸、アルコールなどを設定して材料を作る。
メニュー＝飲み物・フレーバー管理　用途＝作成済みの材料と香りを一覧で確認。
メニュー＝カクテル名の優先度　用途＝似た処方にどの名前を優先するか設定。
メニュー＝JSON からプレハブを作る　用途＝飲料の定義ファイルからプレハブを作成。

作成ツールのユーザー用アセットは Assets/IriseGourmetUser/ で確認できます。「シーン配置物の管理 > 選択した配置物から古い液体部品を削除」は旧部品の整理用です。

【07】 困ったとき・利用と配布

症状＝グラスが沈む、浮く、端だけ落ちる　確認すること＝シーンの机を選んで自動設定し直し、選んだ高さと実際の天板を見比べます。手動面は Collider が有効、Is Trigger がオフで、上面が天板に一致するか確認。
症状＝マットの代わりに机を使うと「近くに置く所がありません」　確認すること＝手の届く位置にマットを置くか、前方の水平な Default または Environment レイヤーの面を確認。グラスが置けても本の机検索が当たらない場合があります。
症状＝「材料を呼ぶ」で一部だけ来る　確認すること＝レシピに対応する実物をシーンに配置したか確認。使用中なら点線をたどり、元の棚に返したあと再試行します。Play 中に在庫を編集した場合は Play を開始し直します。
症状＝クリックしても本を操作できない　確認すること＝デスクトップでは本を読みやすい角度で手放し、左ページの項目をクリックします。
症状＝「こぼす」と表示される　確認すること＝ボタンを放し、受ける器の側面から口へ照準を移し、「注ぐ」が出てから押します。デスクトップで注ぐ操作
症状＝缶がゴミ箱に戻らない　確認すること＝缶の元の位置を覚え、箱の口のすぐ近くで手を放して試します。複数の箱を同じ親に置いたら、Hierarchy 上でそれぞれ別の名前にします。
症状＝置いた物がいつまでも戻らない　確認すること＝対象の行の自動返却と待ち時間を確認。初期位置から動かして放し、持ち主がその場を離れて試します。スタッフ用は30分です。
症状＝ストローで飲めない　確認すること＝下端が液面より下にあるか確認。
症状＝SDK や Irise メニューがない　確認すること＝VCC の Manage Project で Worlds SDK を確認し、Unity Console の最初の赤い C# または UdonSharp エラーを開きます。

■ α v1〜v7からβ1に更新できますか？
上書きでは更新できません。β1はα v1〜v7と互換性がありません。
Assets/IriseGourmetPrefabsフォルダを削除してからβ1をインポートしてください。詳しくは始め方をご覧ください。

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

置く数を決める。 グラスや道具ごとに Udon が動き、果物のトレーには複数の実物が入ります。ALLInOne は品選びに使い、本番では使うセットと人数に合わせてグラス・果物・氷の数を決めてください。セットから減らすときは完成した品ごとに外します。材料を外すと、本やカードで呼び出せる在庫も減ります。

PC と Quest。 ClientSim で設置を確認した後、Windows の実クライアントで2人分の操作と返却を試してください。Quest 単体では Android ビルドで、両眼の文字・液面、手で届く高さ、複数の器や炎が見える場面の負荷を確認します。すべての道具の同時操作・実機負荷は未確認です。手順は標準の設置手順を参照してください。

α v1〜v7との互換性。 β1では構成と名前が変わりました。α v1〜v7の配置や Variant を使っている場合はプロジェクトのコピーで移行してください。 移行手順

用語＝コライダー　この製品での意味＝当たり判定の形。天板の上面でグラスの底を支える。
用語＝トリガー　この製品での意味＝接触を検出する範囲。天板の支持面では Is Trigger をオフにする。
用語＝Pickup・Use・Interact　この製品での意味＝Pickup は持つ物、Use は手に持った物を使う操作、Interact はタップなどに働きかける操作。
用語＝持ち主　この製品での意味＝VRChat でその物の同期を担当するプレイヤー。手放した後も所有権が残る場合がある。
用語＝リスポーン　この製品での意味＝配置した初期の位置・状態への復帰。
用語＝セットプレハブ　この製品での意味＝スタッフ用またはセルフサービス用の配置済みの一組。
用語＝器・ポアラー　この製品での意味＝器は液を受けるもの、ポアラーは瓶口の注ぎ具。
用語＝バット・マット　この製品での意味＝バットは果物を並べる皿。バーマットは作業台で材料を受け取り片付ける場所。
用語＝タップ・ディスペンサー　この製品での意味＝タップはレバーで液を流す供給装置。壁付けディスペンサーは、設定した分量を自動で量って注ぐ装置。
用語＝ジガー・フレア　この製品での意味＝ジガーは両口の計量カップ。フレアは道具を投げてキャッチする技。
用語＝風味・ドリンクカード　この製品での意味＝風味は液体の味や香り。カードは飲み物の情報を記録し、材料を呼び出したり中身を再現したりする道具。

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

■ β1 (2026/12)

液体の描画を、上層・中層・下層を描き分ける3層シェーダーに変更しました。 異なる色の飲み物をそっと注ぎ重ねると、グラスの側面から層の境目が見えます。バースプーンで混ぜると境目が薄れ、色がなじみます。

移行時の注意
β1はα v1〜v7と互換性がありません。プロジェクトのコピーで移行する手順を確認してください。

- ワールドの用途ごとのセットプレハブを追加（バー、カフェ、パーティー会場、居酒屋・ビアガーデン、自宅、集会会場）
- フォルダを容器や道具の種類ごとに整理
- プレハブの名前を「容器の形 + 中身」に統一
- グラス、瓶、ピッチャー、缶、バーの道具、果物、ディスペンサーを大幅に追加
- カクテルの名前の判定（1124種類）、レシピブック、ドリンクカードを追加
- ALLInOneに各種プレハブの見本を配置
- 果物のバットの果物をトレーあたり10個に変更
- テーブルコライダー自動設定を追加。配布時期により従来の長方形・円形の当たり判定も同梱
- 味と香り、温度、炭酸、アルコール、炎、粉、模様などの飲み物の表現を追加
- Read MeをWebページに変更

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
