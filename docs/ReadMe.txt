Irise Gourmet Prefabs β1
VRChat ワールド用 飲み物とバーの道具 / Drinks and bar tools for VRChat worlds

写真付きの説明は同梱の ReadMe/index.html で開けます。Web版は次のURLです。
For the illustrated guide, open ReadMe/index.html in your download or visit
https://shiromac.github.io/IriseGourmetPrefabsReadMe/

設置では最初に机にコライダーを設定してください。グラスが置けたら、レシピ本とマット、缶とゴミ箱、リスポーンの順に確認します。
For setup, start with the tabletop collider. Once a glass rests on the counter, check the recipe book and mat, the cans and bins, then timed returns.

目次 / Contents
番号を「【01】」の形式で検索すると、その章の本文に移動できます。
Search for a chapter number in brackets, for example 【04】, to jump to its text.
01　標準の設置 / Standard setup
02　できること・遊び方（日本語）
03　What you can do (English)
04　プレハブ別仕様 / Prefab reference
05　6セットの内訳 / Set inventories
06　設定ツール / Editor tools
07　困ったとき・利用と配布 / Troubleshooting, use and distribution
08　制限と用語 / Limitations and glossary
09　クレジットと利用条件 / Credits and licence


【01】 標準の設置 / Standard setup

■ 標準の設置手順 / Standard setup

最初に、プレイヤーがグラスを置く机を決めます。カウンターの上にグラスが立ち、材料を呼んで片付けられ、使い終えた缶が元の棚に戻れば、ひと通り営業できます。

Start with the counter where visitors will put their glasses. The checks below take you from a bare tabletop to a working recipe station and a can that returns to its shelf ready for the next visitor.

■ 準備 / Before placing anything

VRChat Creator Companion（VCC）で Worlds プロジェクトを開きます。新規なら Worlds テンプレートで作成し、VRC Scene Descriptor とスポーン地点があるワールドシーンを開きます。VCC 指定の Unity を使ってください。β1の制作環境は Unity 2022.3.22f1。Worlds SDK に UdonSharp が含まれます。Unity の Assets > Import Package > Custom Package… で zip 内の IriseGourmetPrefabs.unitypackage を全項目インポートします。Console に赤いエラーがあれば、最初のエラーを解消してから進みます。VRChat のワールド作成手順　https://creators.vrchat.com/worlds/creating-your-first-world/

Open a Worlds project in VCC using the Unity version it offers. For a new world, use the Worlds template and open a world scene with a VRC Scene Descriptor and a spawn point. Beta 1 was authored in Unity 2022.3.22f1. The Worlds SDK includes UdonSharp. Extract the download, choose Assets > Import Package > Custom Package…, import every item and let compilation finish. Resolve the first red Console error before continuing. To switch the Irise menus to English, open the table tool below and select English in its language toolbar. VRChat world setup　https://creators.vrchat.com/worlds/creating-your-first-world/

α版からの移行 / Upgrading from alpha. プロジェクトをバックアップし、そのコピーでα版のシーン配置と Assets/IriseGourmetPrefabs を取り除いてからβ1を読み込みます。α版の Variant はβ1で作り直してください。Back up the project. In the copy, remove the old scene instances and alpha Assets/IriseGourmetPrefabs folder before importing beta 1. Rebuild alpha prefab variants against beta 1.

■ 1　机にグラスを置けるようにする / Give the tabletop a collider

Unity に Irise メニューがまだない方は、直前の「準備 / Before placing anything」でパッケージを読み込んでから机を選んでください。
If Unity has no Irise menu yet, follow “Before placing anything” immediately above to import the package before selecting the table.

1. Unity の Play を止め、Prefab モードを閉じます。Hierarchy でシーン上の有効な机本体を選択します。カウンターが複数あればまとめて選べます。引き出し式の天板は、一緒に動く天板の子オブジェクトを選びます。
2. Irise > ワールド配置 > テーブルコライダー自動設定 を開き、選択した机を設定（N 台） を押します。棚板など高さが複数出たら、Scene ビューで配膳面を確認し、ワールド座標の高さ（m）と面積（m²）が合う行を押します。別の高さにも物を置く場合は、その面にも繰り返します。
3. 「設定済み。既存の面に置けます。」または「不足していた範囲にコライダーを追加しました。」を確認します。追加した場合、机の子に Table Surface Collider ができます。シーンを保存します。
4. Project の Assets/IriseGourmetPrefabs/Prefab/Glasses/GlassRocks.prefab を天板に立てます。Play してグラスを拾い、中央、端、天板の継ぎ目で手放します。底が見た目の天板に接し、沈んだり浮いたりしなければ次へ進みます。

English

1. Stop Play Mode and exit Prefab Mode. Select the active table in the scene Hierarchy. You can select several tables. For a sliding worktop, select the part that moves with the top.
2. Open Irise > World Placement > Set Up Table Colliders and press Set Up Selected Tables (N). If the table has several shelves, choose the serving surface by its world height and area. Repeat for other levels used to hold drinks.
3. Look for Already set up or Added a collider for the unsupported area. The tool adds a child named Table Surface Collider where coverage is missing. Save the scene.
4. Stand Glasses/GlassRocks.prefab on the tabletop. In Play Mode, pick it up and release it at the centre, edge and any seam. Its base should rest on the visible surface at all three points.

〔photos/table-tool.webp〕Hierarchy で机を1台選んだ状態。選択数を確認して設定ボタンを押します。 / With one table selected in the Hierarchy, check the count on the setup button.

〔photos/table-surface.webp〕緑線は生成した接地面の外周。机の見える縁と高さを合わせます。 / The green outline marks the generated support surface. Check its height and edges against the tabletop.

手動で四角い天板を設定する場合　固定の机の子に Box Collider を付け、Is Trigger をオフにします。Edit Collider で上面と外周を天板に合わせます。製品の接地判定は Default（0）と PickupNoEnvironment（14）の面を見ます。Default は通常のワールドの当たり判定、ツールが生成する14番の面は Pickup 用です。既存の歩行用Colliderは用途に合わせて残せます。VRChat のレイヤーが見つからないときは SDK の Builder でレイヤーと Collision Matrix を設定します。VRChat のレイヤー　https://creators.vrchat.com/worlds/layers/

Manual setup for a rectangular top. Add a Box Collider to a child of the fixed table. Clear Is Trigger and use Edit Collider to align its upper face and edges to the visible top. The product checks Default (0) and PickupNoEnvironment (14) for support. Default is suitable for ordinary world geometry. The tool creates a pickup support surface on layer 14. Keep any player collision geometry you need. If a VRChat layer is missing, use the Builder's layer and collision matrix setup. VRChat layer definitions　https://creators.vrchat.com/worlds/layers/

天板が見つからない場合　表示中の水平な天板メッシュを選びます。机を固定するか Rigidbody の Is Kinematic を有効にします。親を含めスケールが0の軸を直します。IGP_Table が見つからない場合はパッケージの物理マテリアルを再インポートします。
If setup cannot find the top, select the visible horizontal tabletop mesh. Use a static table or a kinematic Rigidbody, correct any zero scale on the table or its parents, and reimport the supplied physics material if the tool reports IGP_Table missing.

■ 2　レシピ本とバーマットを置く / Set up the recipe station 

1. Project の Assets/IriseGourmetPrefabs/Prefab/ を開きます。Extras/RecipeBook はページが見える位置へ、BarTools/BarMat は客の手が届く天板に水平に置きます。マットの標準サイズは60 × 30 cm。手前と上を空け、瓶を並べる場所を確保します。Sets/SetBar を使う場合は本とマットが入っています。Sets/SetHome は本入りで、マットを足せます。
2. 作りたいレシピの瓶、ピッチャー、飾り、道具をシーンに置き、空の提供グラスを添えます。設置テストには「スクリュードライバー」を使えます。Bottles/BottleVodka、Pitchers/PitcherOrangeJuice、BarTools/BarSpoon を棚へ、Glasses/GlassTumbler を作業台へ置きます。配置した位置が返却先です。本・マット・材料の参照は Play またはビルド時に設定されます。
3. Play してカウンターの前に立ちます。デスクトップでは本を手放してからページをクリックします。左ページで名前または材料から選び、右ページで分量・手順を読み、材料を呼ぶ を押します。スクリュードライバーではウォッカ45 mL・オレンジジュース105 mLをステアします。呼び出すと棚の瓶・ピッチャー・バースプーンがマットに並びます。未配置の材料はメッセージ、使用中の物は位置を示す点線を確認します。
4. 本の 片付ける はその本で呼んだ物を棚へ戻します。マットの片付けボタンは、誰が呼んだかにかかわらず、その上に置かれた対象物を初期状態に戻します。作りかけのシェーカーは中身も戻るため、先に提供グラスに注ぎます。使用中の道具は手放してから試します。マットは標準で固定です。運べる配膳マットにするには BarMatGrip の プレイヤーが移動できる をオンにし、端の取っ手を持ちます。

English

1. In Assets/IriseGourmetPrefabs/Prefab/, drag Extras/RecipeBook into the scene with its pages visible. Set BarTools/BarMat flat on the counter within reach. Leave the 60 × 30 cm mat and the space above it clear for bottles. Sets/SetBar includes both. Sets/SetHome includes the book and can take an additional mat.
2. Stock the actual ingredients, garnishes and tools needed for the recipes you want visitors to make. Add an empty serving glass. For a complete test, stock Bottles/BottleVodka, Pitchers/PitcherOrangeJuice and BarTools/BarSpoon, and stand Glasses/GlassTumbler on the counter. Choose Screwdriver. Its starting position is its return point. Scene references are filled when you enter Play Mode or build.
3. Stand at the counter. On desktop, release the book before clicking a page. Search by name or ingredient on the left, read the amounts and method on the right, then press Bring Ingredients. For the Screwdriver, the book specifies 45 mL vodka and 105 mL orange juice, stirred. The available bottle, pitcher and bar spoon move from the shelf to the mat. A message identifies missing stock and a dotted line locates items in use.
4. Put Away in the book returns items called by that book. The button on the mat returns eligible items resting on it, including another player's ingredients. This also resets a shaker's contents, so serve the drink before clearing the mat. Release held items first. The mat is fixed by default. For a serving tray, enable Players can move this mat on BarMatGrip, then pick it up by its edge grip.

〔photos/mat.webp〕マットの平らな面が材料の着地点です。 / Keep the flat part of the mat clear for arriving ingredients.

マットを置かない場合 / Without a mat. 最寄りのマットがプレイヤーの身長の0.8倍以内（水平距離）にないと、本は前方約半身長の位置で、ほぼ水平な Default または Environment の非Trigger面を探します。手順1の自動生成面だけではこの机検索の対象外です。「近くに置く所がありません」と出たら、マットに近づくか、Default の天板を向いて押し直します。

If the nearest mat is farther away horizontally than 0.8 times the avatar's height, the book looks down for a nearly level, non-trigger Default or Environment surface about half an avatar height ahead. The pickup-only surface generated in step 1 falls outside this search. If the book reports nowhere to set things, approach a mat or face a Default-layer tabletop and try again.

■ 3　缶とゴミ箱を置き、戻り先を試す / Stock cans and test the return 

1. Cans/CanBeerNama または Cans/CanCola を未使用の缶が並ぶ場所に立てます。客の手が届く所に Extras/TrashBoxPlastic、TrashBoxSteel、TrashBoxWood のいずれかを置き、投入口の上を空けます。個別の缶とゴミ箱を Inspector で結び付ける作業はありません。
2. VR は缶を持ち Use でプルタブを開け、グラスの上で傾けます。デスクトップは持った後、グラスの口を狙い画面の Q 長押し で注ぎ、クリックで飲みます。この2種は初期量320 mLで、注ぐと減ります。開栓後は閉め直せません。
3. 缶をゴミ箱の口まで運んで手放します。回収の音・演出のあと、元の棚に未開封の缶が戻ること、再び開けて注げることを確かめます。離れた所から投げ入れる動作は、この確認ができてから試します。

English

1. Stand Cans/CanBeerNama or Cans/CanCola where fresh cans should appear. Place Extras/TrashBoxPlastic, TrashBoxSteel or TrashBoxWood within reach with the opening clear. The cans discover the bins automatically.
2. In VR, pick up a can, press Use to open its tab and tilt it over a glass. On desktop, hold the can, aim at the glass opening and hold Q when prompted to pour. Click to drink. These two cans start with 320 mL, lose liquid when poured and stay open once used.
3. Release the can at the bin opening. After the collection effect, check that it returns to its original shelf closed and that you can open it and pour again. Then try throwing it into the bin from farther away.

〔photos/bin.webp〕缶を投入口で放し、元の棚に未開封で戻るところまで確認します。 / Release a can at the opening and check its shelf for the sealed can.

■ 4　リスポーン時間を決める / Set the return delay 

Irise > シーン配置物の管理 > リスポーン設定 を開き、Hierarchy の名前や場所で絞ります。個別の行で リスポーン、持ち主が近い間は延長、待ち時間（秒） を確認します。複数に適用する場合は表示件数を確認してから一括適用し、シーンを保存します。標準の単品缶は60秒。スタッフ用セットは1800秒、セルフサービス用セットは60秒が対象の器に設定されています。

Open Irise > Scene Object Management > Respawn Settings. Filter by object name or Hierarchy path. For each matching vessel check Respawn, Extend Near Owner and Delay (s). Bulk Apply writes all three settings to the visible rows. Check the count, apply and save. Standalone stock cans use 60 seconds. Staffed sets use 1,800 seconds for their configured vessels and self-service sets use 60 seconds.

試し方 / Test it. 缶を棚から移し、ゴミ箱から離れた机に置いてその場を離れます。自動リスポーンが有効なら、待ち時間の終盤に約12秒の予告が出て返却されます。予告中につかむと中断します。「持ち主が近い間は延長」がオンの場合、持ち主の近くで視線の前にある物は延長されます。ゴミ箱経由を有効にした物は最寄りの箱へ向かい、箱のないワールドでは直接戻ります。逆さでの返却に対応する器は、初期位置から動かし、逆さで手放すと予告が始まります。返却ボタン付きの配置では、ボタンを Interact すると予告開始、予告中にもう一度押すと取り消しです。

Move a can off its shelf, set it on the table away from the bin and walk away. With auto respawn enabled, a warning appears for roughly the last 12 seconds before return. Picking up the item during the warning cancels it. Extend Near Owner postpones the timer while the item is close and in front of its owner. Eligible items return via the nearest bin, or directly when there is no bin. Vessels configured for an inverted drop start a warning when moved away from their starting point and released upside down. On assemblies with a return button, use Interact to start the warning. Press it again during the warning to cancel.

ワールドの場外落下は別設定です。VRC Scene Descriptor の Respawn Height – Y と Object Behaviour At Respawn を確認し、落ちた Pickup を初期位置へ戻したい場合は Respawn を選びます。The world handles out-of-bounds pickups separately. In VRC Scene Descriptor, check the respawn height and choose Respawn for Object Behaviour At Respawn if fallen pickups should return. VRC Scene Descriptor　https://creators.vrchat.com/worlds/components/vrc_scenedescriptor/

■ 5　PC と Quest 単体で確認する / Test on PC and standalone Quest 

- Unity　Play で ClientSim を起動し、設置、ページ選択、注ぐ操作、缶の回収を試します。ClientSim は Unity 内で行う予備確認です。Use ClientSim in Play Mode to check placement, page selection, pouring and the bin. ClientSim　https://creators.vrchat.com/worlds/clientsim/
- PC　Windows を選び、VRChat SDK > Show Control Panel > Builder で Build & Test。Clients を2にし、片方で缶を開けて注ぐ・捨てる間、もう片方から位置、液面、戻った缶を確認します。Select Windows and use Build & Test. Launch two clients and have the second watch the pickup, pour and return. Build & Test　https://creators.vrchat.com/worlds/udon/using-build-test/
- Quest 単体　Unity に Android Build Support を入れ、Android 対象にします。開発者モードの Quest を USB 接続し、デバッグを許可します。初回は端末の VRChat を一度起動して終了し、端末をロックせず Builder から Build & Test。両眼で本の文字と液面を読み、取っ手、缶、ゴミ箱を操作します。Install Android Build Support. Connect an unlocked developer-mode Quest, allow USB debugging, launch and close VRChat once, then Build & Test with Android selected. On the headset check both eyes, small text, liquid surfaces and the grip and bin at arm's reach. Android Build & Test　https://creators.vrchat.com/platforms/android/build-test-mobile/
- 両方へ公開 / Publishing　同じワールドの Windows 版と Android 版を同じ Blueprint ID にビルド・アップロードします。同期するシーン配置を両方で揃えます。Build both platforms for the same world ID and keep networked objects consistent. Cross-platform setup　https://creators.vrchat.com/platforms/android/cross-platform-setup/


【02】 できること・遊び方（日本語）

■ できること・遊び方

English ・ 写真から道具を探す ・ プレハブ名から探す

知りたい動作を選んでください。VRの Grab は物を持つ操作、Use は持った物を使う操作です。タップや返却ボタンは Interact で動かします。デスクトップでは左クリックで持ち、一度離してから手元の操作表示に従います。右クリックで置けます。E・Q の役割は持っている道具と照準の対象で変わります。VRChat 公式のキーボード・マウス操作　https://docs.vrchat.com/docs/keyboard-and-mouse

注ぐ・こぼす・飲む ・ サーバーから注ぐ・タワーに注ぐ ・ 分量を量る ・ 層を混ぜる・シェイクする ・ 果肉を濾す・氷や果物を残す ・ 氷を入れる・削る・冷やす ・ 飾る・つぶす・食べる ・ 粉を振る・グラスを縁取る ・ 味見する・味を測る ・ 温める・冷やす・火を付ける ・ レシピを調べる・材料を呼ぶ ・ 名前を表示する・一杯を記録する・再現する ・ 投げてキャッチする ・ 片付ける・元の位置に戻す

■ 注ぐ・こぼす・飲む 

〔photos/can-tabs.webp〕ビール缶を上から見たところ。左は未開封、右はタブを開けた状態です。

瓶やピッチャーから注ぐ。 VRでは、閉じた瓶は持ったままUseで開け、瓶口をグラスの開口部の上に持ってきます。液が口へ流れるまで傾けるとグラスの液面が上がり、起こすと止まります。デスクトップは左クリックで持ち、一度ボタンを離します。器の口を狙い「注ぐ」が出たら左クリックを長押し。「こぼす」のまま押すと、液が器に入りません。ボタンを離して狙い直せます。

グラスや缶から飲む。 VRは開いた口を自分の口元に運び、手前へ傾けます。デスクトップは持ったグラスや缶をクリックして一口飲みます。飲用が主操作の物から別の器へ注ぐときは、受ける器の口を狙ってQを長押しします。液面が下がるのは有限の器です。ビール瓶やピッチャーは繰り返し供給でき、缶には有限と無限の両方があります。デスクトップで開封だけしたいときは、未開封の缶を持ってEを押します。開いたタブは回収されるまで開いたままです。炭酸の入った閉じた缶を振って開けると、溜まった泡が吹き出すことがあります。

ストローから飲む。 ストローの下端が液に浸かる深さでグラス内に放し、上端に口を近づけておくと、グラスを立てたまま少しずつ飲めます。飲んで液面が下端より低くなったら、ストローを深く入れ直します。

■ サーバーから注ぐ・タワーに注ぐ 

ビアタップは固定式です。グラスを注ぎ口の下に置き、レバーをInteractすると標準で5秒間流れます。手に持った器を注ぎ口に重ねた場合は、器の空き容量を基に注ぎます。壁付けのディスペンサーでは、一度の操作で設定された量が出ます。標準の単品は30 mL。ワールドによってはジュースは満杯、ウイスキーは45 mLなど、飲み物ごとに設定されています。

シャンパンタワーは一番上の杯に注ぎます。頂上の杯が満ちると、あふれた液が下の段に流れます。注ぐ量が少ないうちは上の段にとどまります。

■ 分量を量る 

〔photos/jigger.webp〕左から空、15、30、45 mL。透明な液体も、内壁の濡れた部分の境目で読み取れます。

ジガーは上下に独立したカップがあり、30/45 mLと30/60 mLの2種類です。大きい側と小さい側を、必要量に合わせて上にします。VRでは手で返し、デスクトップではジガーを持ち「E で上下反転」が出たらE。机に立てておけば、片手で瓶を持つデスクトップでも量れます。

数字の付いた輪に液面の境目が重なったら注ぐのを止めます。30 mL側の線は10・20、45 mL側は15・30、60 mL側は15・30・45 mLです。縁まで入れた量がその側の容量です。量り終えたジガーを持ち、グラスやシェーカーの口を狙って移します。

■ 層を混ぜる・シェイクする 

〔photos/shakers.webp〕左の大小2個で2ピース式を構成します。右はキャップまで取り付けた3ピース式です。

バースプーン。 VRでは先を液に入れ、内壁に沿って小さな円を描きます。デスクトップはスプーンを持って開口部を狙い、左クリックを長押しします。異なる層の境目が薄れ、色と味が混ざります。スプーンを挿しただけではステアの動きになりません。

2ピースシェーカー。 本体に材料を入れ、逆さにしたふたの口を本体の口に合わせて放します。接合した状態で振ると中身が混ざります。VRでは片方ずつ両手に持って引き離すと注げます。

3ピースシェーカー。 本体・ストレーナー・キャップの3部品です。材料を入れるときは広い口を開け、振るときは両方を取り付けます。キャップだけを外すとストレーナーの細い口から注げます。デスクトップのシェーカーは、本体を持って対応する部品を近くに置き、画面に出るEで開閉、密閉中のQ長押しでシェイクします。

■ 果肉を濾す・氷や果物を残す 

〔photos/strainers.webp〕左が注ぎ元の穴あき板、右が受けるグラスの網かご。どちらも縁に載せたときの向きです。

カクテルストレーナーは注ぐ側に掛けます。穴のある板を元の器の口に載せ、その器を傾けて注ぎます。氷や果物は元の器に残り、果肉が濾された液が移ります。

茶こしは受ける側です。網のカゴを空のグラスの口で手放して載せるか、開口部の上に持ったまま、上から液を注ぎます。果肉が減り、果肉由来のとろみも下がります。デスクトップでは道具を持ち、開いた器の口に照準を合わせ、取り付けの案内が出たらクリックします。

■ 氷を入れる・削る・冷やす 

丸氷、角氷、クラッシュアイスを手でつかむか、トングの先でUseして1個ずつ移せます。VRでは器の中でもう一度Useすると放します。デスクトップは氷に合わせてクリックし、次にグラスの口を狙って「氷を入れる」でクリックします。入った氷は液に浮き、器と一緒に動きます。4 °Cより温かい飲み物では氷が小さくなり、溶けた水が飲み物に加わって温度が下がります。

アイスピックの爪で氷を突くか、先端を当ててUseすると直径が1%ずつ小さくなります。デスクトップは狙った氷にひし形が出たら1回クリック。最小サイズに達した氷はそれ以上削れません。

■ 飾る・つぶす・食べる 

果物は手かピンセットで1個ずつ扱えます。VRでは先端を当ててUseでつかみ、器の中または対応する縁でUseして放します。デスクトップでは狙ってクリック。丸い目印は器の中、ひし形は縁です。グラスの縁に取り付けた飾りは、グラスを持ち上げても付いてきます。

ペストルでグラス内の果物やミントを底や壁へ押し付けると、その1個が果汁またはミント液に変わります。氷を小さくする道具はアイスピックです。デスクトップは器内の材料に「つぶす」の表示を出してUseします。食用の果物は、VRで持って口に運ぶか、デスクトップで置き先の目印がないときにUseを長押しすると食べられます。味が口に残り、食べた物は設定時間後に戻ります。

■ 粉を振る・グラスを縁取る 

〔photos/powders.webp〕ラベルで粉を選べます。粉を振り入れる容器と、グラスの縁を付ける粉皿は別の道具です。

塩・砂糖・ココア・シナモン・ナツメグを振り出せます。VRは穴を水平より下に向けて振り、止めると放出も止まります。デスクトップは開いた器を狙ってクリックすると0.5 mL、長押しで連続。別の器へ向けるときは一度離して狙い直せます。

塩皿・砂糖皿では、縁取りに対応した空のグラスを逆さにし、縁を粉に当てて回すと接触した部分に粉が付きます。デスクトップは空のグラスを持って粉皿を狙い、クリックで付着、長押しで回転。飲み口のどの部分に粉が付いたかは味センサーで測れます。

■ 味見する・味を測る 

〔photos/sensor.webp〕味センサーの表示。測る場所と、表示を固定しているかを確認できます。

スプーンで味見。 VRではスプーンの先を開いた器の液に浸して引き上げ、付いた滴を空いている手の甲に落とし、その手を口元へ運びます。デスクトップはスプーンを持ってグラスの口を狙い、「E で味見」でEを一度押します。液面付近の味と香りが表示され、元の器の液量は保たれます。ふたや茶こしが液面を覆っているときは外します。

味センサーで測る。 持ったセンサーの先を液の層に向けるとその位置の味、香り、温度などが表示されます。縁を狙うと付着した粉、自分の口元に近づけると直前の飲食で残った味を測ります。Useで表示をHOLD、もう一度でLIVEに戻ります。「—」は値を取得できない項目です。

■ 温める・冷やす・火を付ける 

対応する飲み物の入った器を温める台に載せると60 °C、冷やす台では4 °Cを目標に温度が変わります。温度の変化は味センサーで同じ場所を測ると読み取れます。

バーナーは持ってUseしている間、先端に火が出ます。開いた器の液面へ近づけ、表面層のアルコール度数が20%以上なら点火できます。Useを離すとバーナーが消えます。燃えている飲料では表面のアルコールを消費し、度数が10%まで下がると消えます。ふたを閉じることでも消火できます。

■ レシピを調べる・材料を呼ぶ 

〔photos/recipe.webp〕左に材料による絞り込み、右に選んだ処方の分量と操作ボタンがあります。

レシピ本は、左ページで名前・材料から候補を選び、右ページで材料の量・作り方・別処方を読めます。デスクトップでは本を机に置いてからページをクリックします。調べるだけなら、材料もマットも要りません。

「材料を呼ぶ」を押すと、シーンに置かれた実物のうち、空いている材料・飾り・道具が近くのマットへ移ります。すでにマット上にある材料はそのまま使えます。シェイクはシェーカーとジガー、ステアはバースプーンが呼び出しの対象です。マットが遠いときは目の前の机を探します。使用中の物は点線で場所を示し、未配置の物はメッセージで分かります。手に持っている他の人から材料を取り上げることはありません。

運べる設定のマットは端の取っ手で持ち上げると、上に置かれた対応する器や小物を一緒に運べます。標準のマットは固定です。

■ 名前を表示する・一杯を記録する・再現する 

〔photos/cards.webp〕カードには一杯の名前や液の層が表示されます。

対応グラスに入れた飲み物を立てて手放すと、中身と飾りに合うカクテル名と星がグラスの足元に現れます。一致する候補がなければ何も出ません。同じ材料でも量の比率や飾りで結果が変わります。

白紙のドリンクカードを飲み物入りの器に当ててUse（デスクトップは器を狙ってクリック）すると、その一杯を記録します。本に表示中のレシピも白紙カードに写せます。記録済みカードには次の使い方があります。作者が用意したカードは読取専用です。

モード  ／  空の対応グラスに使った結果
作成  ／  カードの内容をグラスに入れます。容量やワールドの材料・飾りに制約があれば、作成できた範囲と不足を確認できます。
再現  ／  ヒントの材料を自分で加え、進捗を確認できます。ヒント欄から材料を呼ぶこともできます。

デスクトップではQでモードを切り替えます。ふたが閉じている器は開け、液や縁の粉が残っている場合は空のグラスを選びます。カードを回収すると、白紙カードは白紙に、作者カードは作者の設定した内容に戻ります。

■ 投げてキャッチする 

VRでは対応する瓶やシェーカーを上へ軽く放り、戻る軌道で再びつかめます。離す瞬間に手首をひねると回転が付き、高い軌道や体を横切る軌道では反対の手で受けられます。キャッチ後、近くのグラスへ注ぐと、流れの向きが最大30度補正されます。道具を置くと連続技を終えます。

■ 片付ける・元の位置に戻す 

〔photos/bin.webp〕缶を放す位置の例。箱の近くの床で放すより、投入口まで運ぶと回収を確認しやすくなります。

操作  ／  対象と結果
本やカードの「片付ける」  ／  その呼び出しで出した対象物を元の棚に戻します。手に持たれている物は残ります。
マットの片付けボタン  ／  誰が呼んだ物でも、マット上の対象物を戻し、個数を表示します。対象のシェーカーは中身も初期状態に戻ります。
ゴミ箱の口で放す・投げ入れる  ／  缶など回収対応品は、箱の演出の後に配置時の場所と状態に戻ります。飲み残しのある缶も回収でき、次に棚に現れるときは未開封です。
使った場所に置く  ／  自動返却が有効な品は設定時間の終盤に約12秒の予告を出します。予告中につかむと中断。対応品は最寄りの箱を経由し、箱がなければ直接戻ります。
逆さで放す・返却ボタンを押す  ／  対応する配置で返却予告が始まります。ボタン付きなら予告中にもう一度押して取り消せます。

自動返却の時間はワールドによります。持ち主の近くで延長する設定では、置いた場所の前にそのまま立っていると予告が始まらないことがあります。缶をすぐ戻したいときは箱の口まで運んで手放せます。

道具の仕様　ゴミ箱 · バーマット · 飲むと減る缶


【03】 What you can do (English)

■ What you can do

日本語 · Find an item by appearance · Prefab specifications

Choose an action below. In VR, Grab holds a pickup and Use operates it. Interact activates a control such as a tap or return button. On desktop, left-click to pick up, release the button, then follow the held item's prompt. Right-click to put it down. The E and Q prompts depend on what you are holding and aiming at. VRChat keyboard and mouse controls　https://docs.vrchat.com/docs/keyboard-and-mouse

Pour, spill and sip ・ Use a tap, dispenser or champagne tower ・ Measure a pour ・ Stir layers or shake ・ Strain pulp and retain ice or fruit ・ Add, shave and melt ice ・ Garnish, muddle and eat ・ Sprinkle powder or coat a rim ・ Taste a sample or inspect a flavour ・ Warm, cool or ignite a drink ・ Look up recipes and bring ingredients ・ Identify, record or reproduce a drink ・ Toss and catch ・ Clear the mat, use a bin or return an item

■ Pour, spill and sip 

〔photos/can-tabs.webp〕Beer can viewed from above. Left, sealed. Right, tab opened.

Pour from a bottle or pitcher. In VR, hold the bottle and use it to open a closed cap. Bring the mouth above the receiving rim and tilt until liquid flows. The level rises in the glass. Straighten to stop. On desktop, left-click to pick up, release the button, aim at the opening and hold left-click when the prompt says “pour”. If it says “spill”, the liquid will miss the glass. Release and aim again.

Sip from a glass or can. In VR bring the open rim to your mouth and tilt it towards you. On desktop click the held glass or can to sip. To pour from a drink-first pickup, aim at a receiving rim and hold Q. The level drops in a finite vessel. Stock beer bottles and pitchers supply repeat pours. Cans come in both finite and unlimited versions. On desktop, press E while holding a sealed can to open the tab on its own. The tab stays open until the can returns. A shaken, closed carbonated can may spurt if foam has built up when you open it.

Sip through a straw. Release it into a glass with its lower end below the liquid. Bring your mouth to the top and stay there to sip with the glass upright. If the level drops below the tip, lower the straw.

■ Use a tap, dispenser or champagne tower 

A beer tap is fixed in place. Set a glass under the spout and Interact with the lever for a five-second timed stream at the stock setting. Bringing a held vessel into the nozzle instead uses its remaining capacity. A wall dispenser delivers a measure per activation. The standalone unit delivers 30 mL. Worlds can set each drink separately, for example filling a glass with juice or dispensing 45 mL of whisky.

Pour into the uppermost cup of a champagne tower. The liquid stays in the top cup until it fills. Further pouring sends the overflow into the tier below.

■ Measure a pour 

〔photos/jigger.webp〕From left to right, empty, 15, 30 and 45 mL. The wet boundary on the inner wall makes clear liquid visible.

A jigger has independent cups at opposite ends. The models pair 30 mL with either 45 or 60 mL. Turn the end you need upwards by hand in VR, or press E on desktop when the flip prompt appears. You can stand the jigger on the counter while holding the bottle in desktop mode.

Stop when the liquid boundary meets the engraved ring. The 30 mL end has 10 and 20 mL marks, the 45 mL end has 15 and 30, and the 60 mL end has 15, 30 and 45. A full cup up to the rim gives the end's rated capacity. Pick up the measured portion and pour it through the opening of the glass or shaker.

■ Stir layers or shake 

〔photos/shakers.webp〕The two tins at left form the two-piece shaker. At right is the assembled three-piece shaker with its cap on.

Bar spoon. In VR immerse the tip and trace small circles along the inside wall. On desktop aim the held spoon at an open glass and hold left-click. The boundaries between layers fade as colour and flavour mix. A stationary spoon does not perform a stir.

Two-piece shaker. Add ingredients to the tin. Invert the lid, bring its opening to the tin and release it to join. Shake the sealed assembly to mix. In VR take one piece in each hand and pull them apart to pour.

Three-piece shaker. The body, strainer and cap come apart. Use the wide opening to fill, and fit both upper pieces before shaking. Remove just the cap to pour through the strainer's narrow neck. On desktop hold the body near its matching pieces. When prompted, press E to operate the lid or cap, or hold Q while sealed to shake.

■ Strain pulp and retain ice or fruit 

〔photos/strainers.webp〕Left, perforated plate on the source vessel. Right, mesh basket on the receiving glass. Both are shown in position.

The cocktail strainer goes on the pouring vessel. Seat its perforated plate in the source vessel's opening. Tilt that vessel to pour. Ice and fruit remain behind while the liquid passes with its pulp filtered out.

The tea strainer goes on the receiving glass. Release the mesh basket at the rim to seat it, or hold it above the opening and pour through it. Removing pulp also reduces its contribution to thickness. On desktop hold the tool, aim at an open rim and click when the attachment prompt appears.

■ Add, shave and melt ice 

Pick up round ice, cubes or crushed portions by hand, or grip one with Use at the tips of the ice tongs. In VR press Use again inside the glass to release. On desktop click the ice, then aim at the glass opening and click the add-ice prompt. Ice floats in the drink and travels with the vessel. Above 4 °C it gradually shrinks, adding meltwater and cooling the drink.

Stab a piece with the ice pick or use the pick with its tip touching the ice. Each hit reduces the diameter by 1%. On desktop click once when the diamond marks the chosen piece. Shaving stops at the minimum size.

■ Garnish, muddle and eat 

Use a hand or the tweezers to take one garnish. In VR touch it with the tips, press Use to grip and press Use again inside a glass or at a compatible rim. On desktop aim and click. A circle marks an inside placement and a diamond marks the rim. An attached garnish travels with the glass when you lift it.

Press fruit or mint against the bottom or inner wall with the pestle to turn that piece into juice or mint liquid. Use the ice pick for shaving ice. On desktop aim at the ingredient inside the vessel and press Use at the crush prompt. To eat edible fruit, bring it to your mouth while held in VR, or hold Use on desktop away from a placement target. The taste lingers and the eaten piece returns after its configured delay.

■ Sprinkle powder or coat a rim 

〔photos/powders.webp〕Labels identify the five powders. The shakers sprinkle powder. The separate powder dishes coat a rim.

The five shakers dispense salt, sugar, cocoa, cinnamon or nutmeg. In VR point the holes below horizontal and shake. Stop moving to stop sprinkling. On desktop aim at an open vessel and click for a 0.5 mL sprinkle, or hold for repeated sprinkles. Release before choosing another vessel.

For a salt or sugar rim, turn an eligible empty glass upside down and roll the rim through the powder dish. The part that touches the powder picks it up. On desktop hold the empty glass, aim at the dish and click to coat or hold to roll. The taste sensor can read different spots on the rim.

■ Taste a sample or inspect a flavour 

〔photos/sensor.webp〕Taste sensor display. Check the sampled location and whether the reading is live or held.

Taste with a spoon. In VR dip the bowl in an open drink, lift it out, let the droplets land on the back of your free hand and bring that hand to your mouth. On desktop aim the spoon at the glass opening and press E once at the taste prompt. The display shows the taste and aroma near the surface. The volume in the glass stays the same. Remove a lid or strainer that covers the sample.

Read the taste sensor. Hold the probe and point at a liquid layer to read that location's taste, aroma and physical properties, including temperature. Aim at the rim for its coating or bring it to your own mouth to read the taste left by recent eating or drinking. Use switches from LIVE to HOLD and back. A dash means no reading is available for that field.

■ Warm, cool or ignite a drink 

Rest a compatible filled vessel on the heating plate to warm it toward 60 °C, or on the cooling plate to cool it toward 4 °C. Read the same layer with the sensor to see the change.

Hold the burner and press Use for a flame at the tip. Bring it to the exposed surface of an open vessel. A top layer of at least 20% alcohol can ignite. Releasing Use extinguishes the burner. A burning drink consumes surface alcohol and goes out when the concentration falls to 10%. Closing the lid also extinguishes the drink.

■ Look up recipes and bring ingredients 

〔photos/recipe.webp〕Ingredient filtering on the left, with the selected recipe, quantities and controls on the right.

Use the left page to search by name or ingredient. Select a result to read amounts, method and available variants on the right. On desktop set the book down before clicking. Browsing works even when a world has no mat or ingredients.

Bring Ingredients moves available stock, garnishes and tools already placed in the world onto a nearby mat. Items already there can be used in place. A shake calls a shaker and jigger. A stir calls a bar spoon. If the mat is too far away, the book looks for a table in front of you. A dotted line locates items in use and a message names missing stock. A held item stays in its player's hand.

If the world enables the mat's edge grip, lift the grip to carry eligible vessels and small items resting on it. The stock mat is fixed.

■ Identify, record or reproduce a drink 

〔photos/cards.webp〕A recorded card shows the drink's name and liquid bands.

Stand a filled serving glass upright and release it. If its contents and garnish match a recipe, the name and stars appear at its foot. Without a match the display stays blank. Ingredient proportions and garnish can change the result.

Touch a blank drink card to a filled vessel and use it, or aim at the glass and click on desktop. The card records that drink. You can also copy the recipe shown in a book onto a blank card. Recorded and read-only author cards have two modes.

Mode  ／  What happens with an eligible empty glass
Make  ／  Makes the saved drink in the glass. If capacity, ingredients or garnish are limited, check what was made and what was missing.
Reproduce  ／  Add the ingredients yourself and follow the progress display. You can call ingredients from the hints panel.

Press Q on desktop to switch modes. Open any lid. If liquid or a rim coating remains, choose an empty glass. Returning a writable card clears it. Returning an author's card restores its authored drink.

■ Toss and catch 

In VR, gently release an eligible bottle or shaker upwards and catch it on its return. Twist the wrist on release for spin. A high toss or an arc across the body can be caught with the other hand. After a catch, a pour toward a nearby glass can receive up to 30 degrees of directional assistance. Set the item down to end the sequence.

■ Clear the mat, use a bin or return an item 

〔photos/bin.webp〕Example release position. Hold the can at the opening to check the return.

Action  ／  What returns and what changes
Put Away in the book or on the card  ／  Returns eligible items from that call to their original shelves. Items in someone's hand stay there.
Mat's return button  ／  Returns eligible items resting on the mat, whoever called them, and shows the count. A returned shaker's contents reset too.
Release at a bin opening or throw into it  ／  Eligible items such as cans reset to their original place and state after the collection effect. Partly used cans are accepted and return sealed.
Leave a used item on the counter  ／  With timed return enabled, a warning appears for roughly the final 12 seconds. Picking the item up cancels it. Eligible stock returns via the nearest bin, or directly if there is no bin.
Release upside down or use a return button  ／  On configured items this starts the return warning. A second press on a return button during the warning cancels it.

Delays depend on the world. With the near-owner extension enabled, staying close to a set-down item and facing it can postpone the warning. For an immediate can return, release the can at the bin opening.

Prefab reference　Return bins · Bar mat · Finite cans


【04】 プレハブ別仕様 / Prefab reference

■ プレハブ仕様 / Prefab reference

Project の Assets/IriseGourmetPrefabs/Prefab/ からの相対名です。拡張子は .prefab。ALLInOne だけは一つ上のフォルダーにあります。設置は標準の設置手順から始めてください。

Paths start at Assets/IriseGourmetPrefabs/Prefab/. Add .prefab to the names below. ALLInOne is one directory above Prefab. Start with the standard setup.

■ 作業台と片付け / Workstation and returns

■ レシピ本 / Recipe book 

Extras/　RecipeBook

左ページで名前・材料を選び、右ページで分量・作り方・別処方を読みます。「材料を呼ぶ」で棚から実物を呼び、「片付ける」で返します。白紙カードを持って本に当て Use（デスクトップは本を狙ってクリック）で表示中のレシピを写せます。

Search by name or ingredients on the left. Read quantities, method and available variants on the right. Bring Ingredients and Put Away move the actual stock. To copy the displayed recipe, touch the book with a blank drink card and press Use, or aim at it and click on desktop.

■ バーマット / Bar mat 

BarTools/　BarMat

本・ドリンクカードから呼んだ材料の置き先です。空けて水平に設置します。片付けボタンはマット上の対象物を棚に戻し、個数を表示します。固定・可動の選択と机での代用は標準手順2を参照してください。

A landing area for ingredients called from a book or drink card. Leave the mat level and clear. Its button returns eligible items on the mat and displays the number returned. Setup step 2 covers the optional edge grip and using a desk instead.

■ ゴミ箱 / Return bins 

Extras/　TrashBoxPlastic · TrashBoxSteel · TrashBoxWood

樹脂・金属・木製の回収箱。回収操作は共通です。缶など回収対応品を開口部で放すか投げ入れると、演出後にその品の初期状態・初期位置に戻ります。箱を複数置けます。

Plastic, steel and wood bins use the same return mechanism. Release an eligible pickup at the opening or throw it in. After the effect the item resets at its starting point. You can place several bins.

■ 飲むと減る缶 / Finite cans 

Cans/　CanBeerDry · CanBeerIPA · CanBeerKuro · CanBeerNama · CanCola · CanEnergyDrink

有限。容量350 mL、初期量320 mL。注いだ量や飲んだ量だけ減ります。 初期は未開封。VR は Use で開けて傾け、デスクトップはクリックで飲用、Q 長押しで注ぎます。回収すると未開封に戻ります。

Finite. Each 350 mL can starts with 320 mL. Pouring and drinking reduce the contents. In VR use the tab and tilt. On desktop click to drink or hold Q to pour. Return the can to reset the tab.

ビール缶4種は開封後、空いた分に別の飲み物を注いで混ぜられます。コーラ缶とエナジードリンク缶は飲むと減りますが、中身の味は固定で、注ぎ足しには使えません。

The four beer cans can receive another drink once open and below capacity. Cola and energy drink cans lose volume when used, but have a fixed flavour and do not accept a refill.

■ 繰り返し注げる缶 / Unlimited cans 

Cans/　CanAppleCider · CanGingerAle · CanSparklingWater

供給量は無限。開栓・飲用・回収操作はほかの缶と共通です。 初期は未開封。VR は Use で開けて傾け、デスクトップはクリックで飲用、Q 長押しで注ぎます。回収すると未開封に戻ります。

Unlimited supply. These use the same tab, drinking and bin controls as the other cans. In VR use the tab and tilt. On desktop click to drink or hold Q to pour. Return the can to reset the tab.

■ 天板の接地面 / Table support surfaces 

Extras/　TableColliderRect · TableColliderRound

β1に同梱された、手動配置用の長方形・円形の接地面です。使う場合は天板の高さ、大きさ、輪郭に合わせます。新しい机は標準手順1の自動設定で既存面と不足範囲を確認できます。

Rectangular and round support surfaces supplied in beta 1 for manual placement. If used, fit the collider to the height and outline of the tabletop. The table tool in setup step 1 checks coverage on a new counter.

■ グラスと器 / Serving vessels 

空の器は直立させて注ぎ口を空けます。飲み物を重ねると層ができ、混ぜると色・味・香りが変わります。形と容量で選んでください。 / Place empty vessels upright with room above the rim. Pour into the opening. Layer or mix drinks to change their colour and flavour. Choose a vessel by shape and capacity.

プレハブ / Prefab  ／  形 / Shape  ／  容量 / Capacity
Glasses/GlassBeerMug  ／  ジョッキ / Beer mug  ／  320 mL
Glasses/GlassCocktail  ／  逆三角形 / Cocktail glass  ／  90 mL
Glasses/GlassCoupe  ／  浅い丸杯 / Coupe  ／  120 mL
Glasses/GlassCup  ／  コップ / Cup  ／  200 mL
Glasses/GlassFlute  ／  細長い脚付き / Flute  ／  180 mL
Glasses/GlassRocks  ／  背の低い広口 / Rocks glass  ／  200 mL
Glasses/GlassSakazukiLarge  ／  大盃 / Large sake bowl  ／  5243 mL
Glasses/GlassSake  ／  酒器 / Sake cup  ／  91 mL
Glasses/GlassShot  ／  ショット / Shot  ／  30 mL
Glasses/GlassTumbler  ／  背の高いグラス / Tumbler  ／  365 mL
Glasses/GlassWine  ／  ワイングラス / Wine glass  ／  475 mL
Glasses/PlateWhite  ／  白い浅皿 / Shallow white plate  ／  304 mL

■ シャンパンタワー / Champagne tower 

Glasses/　ChampagneTower

水平で広い台に置き、頂上のグラスに注ぎます。満杯になると下の段へ流れます。段数を変える場合は「ワールド配置 > シャンパンタワー」で元のグラスと段数を選んで配置します。

Place on a broad, level surface and pour into the top glass. Overflow feeds the rows below. Use World Placement > Champagne Tower to choose the source glass and tier count for a new tower.

■ 瓶とピッチャー / Bottles and pitchers

標準の飲料瓶・ピッチャーは繰り返し使える供給源です。ラベルが見えるよう棚に立て、作業台に受けるグラスを用意します。VR は瓶口を液面より低くして注ぎ、起こすと止まります。デスクトップはグラスの口を狙って左クリック長押し。シロップやエッセンスを少量量りたいときはジガーで受けます。

Stock bottles and pitchers are unlimited sources. Stand them upright with labels facing the visitor. In VR tilt the mouth below the liquid level and straighten to stop. On desktop aim at the receiving rim and hold left-click. Use a jigger for small measures of syrup or essence.

■ ビール・ワイン / Beer and wine 

Bottles/　BottleBeerDry · BottleBeerIPA · BottleBeerKuro · BottleBeerNama · BottleRedWine · BottleSparklingWine

ビール4種・赤ワイン・スパークリング。標準では栓が閉じています。VR は Use で開けてから注ぎます。

Four beers, red wine and sparkling wine start closed. In VR press Use to open before pouring.

■ 蒸留酒 / Spirits 

Bottles/　BottleAbsinthe · BottleBrandy · BottleGin · BottleTequila · BottleVodka · BottleWhiskey · BottleWhiteRum

ベースの蒸留酒。開いた注ぎ口をジガーやグラスへ向けます。

Base spirits start open. Direct the outlet into the jigger or serving glass.

■ リキュール / Liqueurs 

Bottles/　BottleAmaro · BottleBerryLiqueur · BottleBitterAperitif · BottleCoffeeLiqueur · BottleCreamLiqueur · BottleFalernum · BottleHerbalLiqueur · BottleLiqueurBlue · BottleLiqueurGreen · BottleLiqueurRed · BottleLycheeLiqueur · BottleMaraschinoLiqueur · BottleOrangeLiqueur · BottlePeachLiqueur · BottleSloeLiqueur

リキュール・アペリティフ。青はブルーキュラソー、緑はメロン、赤は赤いビター系。必要な風味の瓶を棚に置きます。

Liqueurs and aperitifs. Blue is blue curaçao, green is melon and red is a red bitter liqueur. Stock the flavours your recipes require.

■ 酒精強化ワイン・ベルモット / Fortified wine and vermouth 

Bottles/　BottleDryFortifiedWhiteWine · BottleSweetFortifiedRedWine · BottleDryVermouth · BottleSweetVermouth

酒精強化ワインとベルモット。白・赤、辛口・甘口をレシピに合わせて量ります。

Fortified wines and vermouths. Measure the dry or sweet ingredient specified in the recipe.

■ 割り材・果汁 / Mixers and juices 

Bottles/　BottleAppleCider · BottleAppleJuice · BottleCranberryJuice · BottleGingerAle · BottleLemonJuice · BottleLimeJuice · BottlePineappleJuice

サイダー、ジュース、ジンジャーエール。柑橘果汁は酸味を含む材料です。

Cider, juices and ginger ale. Use the lemon and lime juice bottles for the fruit's juice flavour.

■ ビターズ・シロップ / Bitters and syrups 

Bottles/　BottleAromaticBitters · BottleOrangeBitters · BottleGrenadine · BottleHoneySyrup · BottleOrgeat · BottlePassionFruitSyrup · BottleRaspberrySyrup · BottleSimpleSyrup

ビターズとシロップ。オルジャーはアーモンド、グレナデンはザクロのシロップです。

Bitters and syrups. Orgeat supplies almond flavour and grenadine supplies pomegranate.

■ 香りを加える瓶 / Essences 

Bottles/　BottleGrapefruitPeelEssence · BottleLemonPeelEssence · BottleLimePeelEssence · BottleOrangeBlossomEssence · BottleOrangePeelEssence · BottleRoseEssence · BottleSpiceEssence · BottleLovePotion

ピール、花、スパイスの香味とラブポーション。Peel は果皮、Blossom は花の香りです。

Peel, floral and spice essences and Love Potion. Choose Peel for the fruit's rind or Orange Blossom for its flowers.

■ ワインの瓶モデル / Wine bottle variants 

Bottles/Generated/　WhiteWineBottle · WineBottle

白ワイン・赤ワインの供給瓶。VR で閉じている栓を開け、グラスに注ぎます。

White and red wine sources. Open the closure in VR and tip into a glass.

■ エッセンス・果汁の瓶モデル / Essence and juice bottle variants 

Bottles/Generated/　EssenceBottle · FruitsJuiceBottle

エッセンス瓶と果汁瓶の外観モデル。飲料を提供するときは Bottles/ の中身の名前が付いた完成品を選びます。

Bottle models for essence and fruit juice. To serve a drink, choose the finished, ingredient-named pickup under Bottles/.

■ ピッチャー / Pitchers 

Pitchers/　PitcherBlackTea · PitcherCoconutMilk · PitcherCoffee · PitcherCream · PitcherEggWhite · PitcherEggYolk · PitcherGingerJuice · PitcherGreenTea · PitcherMilk · PitcherOrangeJuice · PitcherSparklingWater · PitcherWholeEgg

紅茶・緑茶、コーヒー、乳・クリーム・ココナッツミルク、果汁・炭酸水、全卵・卵黄・卵白の材料。口は初めから開いています。持って注ぎ口を受ける器に向け、必要量で起こします。

Open pitchers for tea, coffee, milk, cream, coconut milk, juice, soda water and whole egg, yolk or white. Pick one up, tip the spout over the receiver and straighten at the desired amount.

■ ディスペンサー / Fixed dispensers

■ ビアタップ・炭酸水タップ / Beer and soda taps 

Dispensers/　BeerTap · BeerBarrelTap · TapSparklingWater

卓上型と樽型。TapSparklingWater は中身が炭酸水の卓上型です。注ぎ口の下にグラスが入る高さで固定します。標準はレバーを Interact で5秒間、手持ちの器の口を注ぎ口の真下に入れると満杯分を注ぎます。デスクトップでは器を持ったまま注ぎ口を狙ってクリックします。セット内は中身が異なる場合があります。

Counter and barrel taps. TapSparklingWater is a counter tap of soda water. Leave a glass-height gap under the spout. Interact dispenses for five seconds. Holding a vessel with its opening right under the spout dispenses its remaining capacity. On desktop, hold the vessel, aim at the spout and click. Sets can change the drink on tap.

■ 壁付けディスペンサー / Wall-mounted dispenser 

Dispensers/　LiquorDispenser

壁や吊り金具に設置する定量式。初期の中身は炭酸水で、手持ちの器の口を注ぎ口の真下に入れると満杯まで注ぎます。デスクトップでは器を持ったまま注ぎ口を狙ってクリックします。何も持たずに Interact すると30 mL。配置ツールで中身と定量／満杯を選べます。

Metered dispenser for a wall or overhead mount. It comes with soda water and fills a held vessel up when its opening is right under the nozzle. On desktop, hold the vessel, aim at the nozzle and click. Interact with empty hands dispenses 30 mL. The placement tool lets you choose the drink and a fixed measure or fill-to-full.

■ 氷とガーニッシュ / Ice and garnish

■ 丸氷のバケツ / Round ice 

Ice/　IceBucketRound

直径5.8 cmの丸氷13個。広いグラスに一つ入れると浮き方と液面を確認できます。

Holds 13 round ice pieces, 5.8 cm across. Place one in a wide glass to see it float.

■ 角氷・クラッシュアイス・空のバケツ / Ice buckets 

Ice/　IceCubeBucket · CrushedIceBucket · IceBucketEmpty

角氷13個入り、16すくいのクラッシュアイス入り、空のバケツ。必要な粒の大きさで選びます。氷は4 °Cより温かい飲み物で溶け、飲料を冷やします。

Choose a bucket of 13 ice cubes, a bucket with 16 portions of crushed ice, or an empty bucket for collecting pieces. Ice melts in drinks warmer than 4 °C and cools them.

■ アイストング / Ice tongs 

Ice/　IceTongs

先端を氷に寄せ Use で1個つかみ、グラス内でもう一度 Use で放します。デスクトップは氷、グラスの順に照準を合わせてクリックします。

Touch the tips to ice and press Use. Press Use in the glass to release. On desktop aim and click first on the ice, then on the glass.

■ アイスピック / Ice pick 

Ice/　IcePick

爪で氷を突くか、接触中に Use を押すと一回り削れます。デスクトップは氷にひし形が出たら1回クリック。1回で直径が1%減り、最小サイズで止まります。

Stab ice or use the pick while its tips touch it. On desktop aim for the diamond and click once. Each hit shaves 1% off its diameter down to the minimum size.

■ 果物のトレー / Garnish trays 

Fruits/Trays/　FruitTrayCherry · FruitTrayLemonHalfSlice · FruitTrayLemonSlice · FruitTrayLimeHalfSlice · FruitTrayLimeSlice · FruitTrayMintSprig · FruitTrayOrangeHalfSlice · FruitTrayOrangeSlice · FruitTrayPineappleSlice · FruitTrayPinkGrapefruitHalfSlice · FruitTrayPinkGrapefruitSlice · FruitTrayStrawberry · FruitTrayStrawberryHalf

単体で置くと空のトレーです。果物を並べた状態で配置するには、Unity の Irise > ワールド配置 > 果物のバット で果物・個数・並べ方を選び、バットを作って配置 を押します。果物は1個ずつ手やピンセットで取り出せます。

Each standalone prefab places an empty tray. To stock it, open Irise > World Placement > Fruit Tray, choose the fruit, count and arrangement, then select Create and Place Tray. Visitors can take individual pieces by hand or with tweezers.

■ 果物とミント / Fruit and mint 

Fruits/Garnish/　Cherry · LemonHalfSlice · LemonSlice · LimeHalfSlice · LimeSlice · MintSprig · OrangeHalfSlice · OrangeSlice · PineappleSlice · PinkGrapefruitHalfSlice · PinkGrapefruitSlice · Strawberry · StrawberryHalf

単品の果物・葉。Slice は輪切り、HalfSlice は半月、StrawberryHalf は半分のいちご。縁や器内に置きます。食用の物はVRで持って口へ、デスクトップでは置き先の目印がない状態で Use を長押しします。

Individual fruit or herb pickups. Slice is a wheel, HalfSlice a half-wheel and StrawberryHalf half a berry. Seat on a compatible rim or place inside a glass. To eat an edible garnish, bring it to the mouth while held in VR, or hold Use on desktop away from placement prompts.

■ ソフトクリームとアイス / Ice cream 

Fruits/Garnish/　SoftServe · VanillaIceCream

単品のソフトクリームとバニラアイス。デザートやフロートに使う分を置き、グラスや皿に載せます。

Individual soft-serve and vanilla ice cream toppings. Place the portions you want to serve, and add them to a glass or plate.

■ 飾りの表示モデル / Garnish visuals 

Fruits/Garnish/　Cherry_Visual · LemonHalfSlice_Visual · LemonSlice_Visual · MintSprig_Visual · OrangeHalfSlice_Visual · OrangeSlice_Visual · PineappleSlice_Visual · PinkGrapefruitHalfSlice_Visual · PinkGrapefruitSlice_Visual · SoftServe_Visual · StrawberryHalf_Visual · Strawberry_Visual · VanillaIceCream_Visual

飾りの表示用モデル。つかめる果物には同名の _Visual なしの単品、またはトレーを使います。

Garnish visuals used inside the pickups. For a piece visitors can hold, place the corresponding name without _Visual or use its tray.

■ 調製・仕上げの道具 / Mixing and finishing tools

■ ジガー / Measuring jiggers 

BarTools/　Jigger · Jigger30_45

両口のメジャーカップ。Jigger は30/60 mL、Jigger30_45 は30/45 mL。使う側を上にして目盛りまで注ぎ、別の器へ移します。30 mL 側の中間目盛りは10・20 mL。

Double-ended measures. Jigger is 30/60 mL and Jigger30_45 is 30/45 mL. Turn the desired side up, fill to a mark and pour into the mixing vessel. The 30 mL end has 10 and 20 mL marks.

■ 2ピースシェーカー / Two-piece shaker 

BarTools/　Shaker

2ピース式一組。本体へ材料を入れ、逆さのふたを口で手放し、接合してから振ります。VR は両手で引き離し、デスクトップは本体を持ってふたの近くで E で開閉、密閉中に Q 長押しで振ります。

Complete two-piece shaker. Fill the tin, invert the lid, release it at the opening and shake once joined. Pull the pieces apart with two hands in VR. On desktop hold the tin with the lid nearby, use E to toggle and hold Q to shake when sealed.

■ 2ピースの本体とふた / Two-piece tins 

BarTools/　ShakerTin · ShakerLid

2ピース式の本体とふたの個別プレハブ。組として接合・開閉する標準配置は Shaker を選びます。

Individual tin and lid used by the two-piece set. Place Shaker for a paired, working assembly.

■ 3ピースシェーカー / Three-piece shaker 

BarTools/ThreePieceShaker/　ThreePieceShaker

3ピース式。本体、ストレーナー、キャップが別々に持てます。本体に材料を入れ、ストレーナーとキャップを装着して振り、キャップだけを外すと細い口から注げます。

Three-piece cobbler shaker. Add ingredients to the body, fit the strainer and cap and shake while sealed. Remove just the cap to pour through the narrow outlet.

■ 3ピースの本体 / Three-piece body 

BarTools/ThreePieceShaker/　Body

3ピース式の本体部品。組み立て済みの上記プレハブをシーンへ置きます。

Body component of the cobbler shaker. Use the assembled prefab above for serving.

■ バースプーン / Bar spoon 

BarTools/　BarSpoon

VR はスプーンの先をグラスの内壁に当て、小さい円を描いて層を混ぜます。デスクトップはグラスを狙いクリック長押し。味見の表示が出たら E。

Trace small circles against the inner wall in VR to mix layers. On desktop aim at the opening and hold left-click. Press E when the tasting prompt appears.

■ カクテルストレーナー / Cocktail strainer 

BarTools/　CocktailStrainer

注ぐ側の器の口に掛けます。穴のある面を通して注ぐと氷や果物を元の器に残し、果肉を濾せます。

Seat the julep strainer in the pouring vessel. Pour through the perforated plate to retain ice and fruit and filter pulp.

■ 茶こし / Tea strainer 

BarTools/　TeaStrainer

受ける側のグラスの上に保持するか、口の近くで手放して載せます。網を通すと果肉が除かれ、とろみが下がります。

Hold over the receiving glass or release near its opening to seat it. Liquid poured through the mesh loses pulp and its associated thickness.

■ ペストル / Muddler 

BarTools/　CocktailPestle

果物やミントを器の底・壁に押し付けて1個ずつ果汁・ミント液にします。デスクトップは器内の材料にひし形を合わせ Use。

Press a fruit or mint garnish against the inside of the vessel to convert one piece to its juice. On desktop aim at the ingredient and press Use when the diamond appears.

■ ピンセット / Garnish tweezers 

BarTools/　CocktailTweezers

先端を果物に当て Use でつかみ、向きを決めて Use で放します。デスクトップでは丸が器内、ひし形が縁の置き先です。

Grip one garnish at the tips with Use, orient it and press Use to release. Desktop shows a circle for the inside of a vessel and a diamond for the rim.

■ ストロー / Straws 

BarTools/Straw · BarTools/Straws/StrawCharcoal · BarTools/Straws/StrawCoralSpiral · BarTools/Straws/StrawGrapeSpiral · BarTools/Straws/StrawIvory · BarTools/Straws/StrawJade · BarTools/Straws/StrawLightBlue · BarTools/Straws/StrawMintPinstripe · BarTools/Straws/StrawPink · BarTools/Straws/StrawRaspberrySpiral · BarTools/Straws/StrawSodaSpiral · BarTools/Straws/StrawWhite · BarTools/Straws/StrawYellow

ストローは色・模様違い。下端が液に沈む深さでグラス内に放します。上端に口を近づけるとグラスを立てたまま飲めます。

Straws share the drinking action across colours and patterns. Release one in the glass with its lower end submerged. Drink at the upper end with the glass upright.

■ バーナー / Burner 

BarTools/　FireBurner

持って Use を押している間に炎を開いた器の液面へ近づけます。表面層の度数が20%以上で点火。Use を放すとバーナーが消え、器の炎は蓋を閉じるなどして消せます。

Hold Use and touch the flame to the exposed liquid surface. A surface layer of at least 20% ABV can ignite. Release Use to turn off the burner. Closing the vessel extinguishes its flame.

■ 粉の振り出し容器 / Powder shakers 

BarTools/PowderShakers/　CinnamonDispenser · CocoaDispenser · NutmegDispenser · SaltDispenser · SugarDispenser

塩、砂糖、ココア、シナモン、ナツメグの振り出し容器。穴を水平より下に向けて振ります。デスクトップは開いた器を狙いクリックでひと振り（0.5 mL）、長押しで連続します。

Salt, sugar, cocoa, cinnamon and nutmeg shakers. Point the holes down and shake. On desktop aim at an open vessel and click for one 0.5 mL sprinkle, or hold for repeated sprinkles.

■ 塩皿・砂糖皿 / Rimming dishes 

BarTools/　SaltDish · SugarDish

塩・砂糖の粉皿。対応する空のグラスの縁を粉に当て、回して縁取りします。デスクトップは空のグラスを持って皿を狙い、表示に従ってクリックまたは長押しします。

Salt and sugar dishes for coating a rim. Touch an eligible empty glass rim to the powder and roll it. On desktop hold the empty glass, aim at the dish and click or hold when prompted.

■ 提供・記録・計測 / Serving, recording and measuring

■ カクテルの名前札 / Cocktail nameplate 

Extras/　CocktailNamePlate

対応グラスに組み込まれている名前表示。飲み物の入ったグラスを立てて手放すと、材料や飾りが一致するカクテルの名前と星が足元に現れます。通常のグラス配置では札を別途取り付ける必要はありません。

Name display included in supported serving glasses. Set the filled glass down upright. A matching recipe and garnish produce a name and stars around its base. The included glasses already have the display.

■ ドリンクカード / Drink card 

Extras/DrinkCard/　DrinkCard

白紙の記録カード。飲み物入りの器に当て Use で1杯を記録。記録済みカードを空の対応グラスに使うと作成できます。再現モードではヒント欄から材料を呼び、自分で加え、進捗を見ながら作ります。デスクトップは照準で対象を選び、Q でモード切替。ゴミ箱で白紙に戻せます。

Writable card for one drink. Touch a filled vessel and use it to record. Use the recorded card on an eligible empty glass to make the drink, or switch to Reproduce Mode to call ingredients from the hints panel, mix them yourself and follow progress. On desktop aim to select and use Q to switch modes. Return it to a bin to clear it.

■ 記入済みカード / Authored cards 

Extras/DrinkCard/DrinkCardAuthor · Extras/DrinkCard/Authored/DrinkCard_Mojito · Extras/DrinkCard/Authored/DrinkCard_Shandy · Extras/DrinkCard/Authored/DrinkCard_Vodka_Collins

作者が配る読取専用カード。DrinkCardAuthor は編集用の元、Authored はモヒート、シャンディ、ウォッカコリンズの記入済みカードです。空のグラスと一緒に置きます。回収時は作者が設定した内容に戻ります。

Read-only author cards. DrinkCardAuthor is the authoring base. Authored contains ready-to-use Mojito, Shandy and Vodka Collins cards. Place them beside empty glasses. Returning one restores its authored drink.

■ 温冷プレート / Heating and cooling plates 

Extras/TemperaturePlate/　HeatPlate · CoolPlate

飲料の入った器を上に置く温冷台。温める台は60 °C、冷やす台は4 °Cを目標に温度を変えます。味センサーで同じ層を測ると変化を確かめられます。

Place the filled vessel on the plate to warm it toward 60 °C or cool it toward 4 °C. Sample the same liquid layer with the taste sensor to see the change.

■ 味センサー / Taste sensor 

Extras/TasteSensor/　TasteSensor

持って上端の先を液の層、グラスの縁、自分の口元に向けて味・香りを読みます。Use で表示を固定・解除。値を取得できない場所は「—」です。

Hold the sensor and aim its probe at a liquid layer, rim or your own mouth to read taste and aroma. Use freezes or releases the reading. A dash indicates an unavailable reading.

■ まとめて置く / Collections 

ALLInOne

製品の見本を並べた配置です。試用シーンの広い天板に合わせて置き、必要な品を選ぶために使います。

A showroom collection for trying the range. Align it with a large supported surface in a test scene and use it to choose stock.

Sets/　SetBar · SetCafe · SetGathering · SetHome · SetIzakaya · SetParty

用途別に器や材料を並べたセットです。内容、回収時間、本・マット・箱の有無はセット別の一覧で確認できます。

Prearranged service stations. See set inventories for exact contents, return delays and which include the book, mat and bin.

■ 組み込み部品 / Prefab components

以下は完成品に組み込む部品です。通常の設置では上の完成品を選んでください。 / The following components are included inside finished products. Use the assembled items above for standard placement.

_Parts/Property/　PropertyAbsinthe · PropertyAmaro · PropertyAppleCider · PropertyAppleJuice · PropertyAromaticBitters · PropertyBeerDry · PropertyBeerIPA · PropertyBeerKuro · PropertyBeerNama · PropertyBerryLiqueur · PropertyBitterAperitif · PropertyBlackTea · PropertyBlueCuracao · PropertyBrandy · PropertyCherryJuice · PropertyCoconutMilk · PropertyCoffee · PropertyCoffeeLiqueur · PropertyCola · PropertyCranberryJuice · PropertyCream · PropertyCreamLiqueur · PropertyDryFortifiedWhiteWine · PropertyDryVermouth · PropertyEggWhite · PropertyEggYolk · PropertyEnergyDrink · PropertyFalernum · PropertyGin · PropertyGingerAle · PropertyGingerJuice · PropertyGrapefruitPeelEssence · PropertyGreenTea · PropertyGrenadine · PropertyHerbalLiqueur · PropertyHoneySyrup · PropertyLemon · PropertyLemonPeelEssence · PropertyLemonPulpJuice · PropertyLimeJuice · PropertyLimePeelEssence · PropertyLovePotion · PropertyLycheeLiqueur · PropertyMaraschinoLiqueur · PropertyMelonLiqueur · PropertyMilk · PropertyMintJuice · PropertyOrangeBitters · PropertyOrangeBlossomEssence · PropertyOrangeJuice · PropertyOrangeLiqueur · PropertyOrangePeelEssence · PropertyOrangePulpJuice · PropertyOrgeat · PropertyPassionFruitSyrup · PropertyPeachLiqueur · PropertyPineappleJuice · PropertyPinkGrapefruitJuice · PropertyRaspberrySyrup · PropertyRedBitterLiqueur · PropertyRedWine · PropertyRoseEssence · PropertySimpleSyrup · PropertySloeLiqueur · PropertySparklingWater · PropertySparklingWine · PropertySpiceEssence · PropertyStrawberryJuice · PropertySweetFortifiedRedWine · PropertySweetVermouth · PropertyTequila · PropertyVodka · PropertyWater · PropertyWhiskey · PropertyWhiteRum · PropertyWhiteWine · PropertyWholeEgg

液体の初期量・味・香味などを供給する中身のプリセット。

Contents presets defining stock liquids, amounts and flavours.

_Parts/Flavor/　DrinkFlavorAgave · DrinkFlavorAlcohol · DrinkFlavorAlmond · DrinkFlavorApple · DrinkFlavorBerry · DrinkFlavorBitterOrange · DrinkFlavorBlackTea · DrinkFlavorCaffeine · DrinkFlavorCarawaySeed · DrinkFlavorCherry · DrinkFlavorCider · DrinkFlavorCinnamon · DrinkFlavorCitrusPeel · DrinkFlavorCocoa · DrinkFlavorCoconut · DrinkFlavorCoffee · DrinkFlavorCoriander · DrinkFlavorCranberry · DrinkFlavorCream · DrinkFlavorEgg · DrinkFlavorGinger · DrinkFlavorGrape · DrinkFlavorGrapefruit · DrinkFlavorGrapefruitPeel · DrinkFlavorGreenTea · DrinkFlavorHerb · DrinkFlavorHoney · DrinkFlavorHop · DrinkFlavorJuniper · DrinkFlavorLemon · DrinkFlavorLemonPeel · DrinkFlavorLime · DrinkFlavorLimePeel · DrinkFlavorLove · DrinkFlavorLychee · DrinkFlavorMalt · DrinkFlavorMellow · DrinkFlavorMelon · DrinkFlavorMilk · DrinkFlavorMint · DrinkFlavorNutmeg · DrinkFlavorOak · DrinkFlavorOrange · DrinkFlavorOrangeBlossom · DrinkFlavorOrangePeel · DrinkFlavorPassionFruit · DrinkFlavorPeach · DrinkFlavorPineapple · DrinkFlavorPomegranate · DrinkFlavorPulp · DrinkFlavorRaspberry · DrinkFlavorRoasted · DrinkFlavorRose · DrinkFlavorSakura · DrinkFlavorSloe · DrinkFlavorSparkling · DrinkFlavorSpice · DrinkFlavorStrawberry · DrinkFlavorSugarcane · DrinkFlavorWine · DrinkFlavorWormwood

味・香りを構成するフレーバー成分。

Individual flavour components for drink recipes.

_Parts/SurfacePatterns/　PatternCream · PatternGlass · PatternSpray0 · PatternSpray1 · PatternSpray10 · PatternSpray2 · PatternSpray3 · PatternSpray4 · PatternSpray5 · PatternSpray6 · PatternSpray7 · PatternSpray8 · PatternSpray9

クリーム・グラス・スプレー用の表面模様。

Surface decoration presets for cream, glass and sprays.

_Parts/PowderSystem/GeneratedGlasses/　PowderCocktailGlass · PowderCoupeGlass · PowderFluteGlass · PowderRocksGlass · PowderSakeDish · PowderTumblerGlass · PowderWineGlass

縁の粉表現を持つ器の構成用モデル。

Vessel components used for powder rim effects.

_Parts/PowderSystem/　PowderEmitEffecter

粉を振り出したときの粒の表示。

Particle effect for dispensed powder.

BarTools/PowderShakers/　PowderDispenserBase

粉の振り出し容器の共通ベース。完成品は素材名で選びます。

Common powder shaker base. Choose the ingredient-named pickup for service.

_Parts/　FloatingIce · FloatingIceCubes · FloatingCrushedIce

丸氷・角氷・クラッシュアイスのバケツ内の個別部品。

Round ice, ice cubes and crushed ice portions used in the buckets.

_Parts/　GlassOnTheRock

ロックグラスの器部品。客用には Glasses/GlassRocks を配置します。

Rocks glass component. Place Glasses/GlassRocks for guests.

_Parts/BasicPrefab/　DrinkPickup · DrinkController · DrinkFixing

持つ器、液体操作、固定サーバーの制御。

Pickup, liquid handling and fixed dispenser controllers.

_Parts/BasicPrefab/　DesktopPourGuide · FloatingItemDesktopGuide

注ぐ・飾る際のデスクトップ用照準表示。

Desktop aiming prompts for pouring and positioning items.

_Parts/BasicPrefab/　EmitDirectionPlacer · LiquidVolumePlacer

注ぎ口の位置・向きと液体の配置に使う設定部品。

Authoring helpers for the outlet pose and liquid volume.

_Parts/BasicPrefab/　OralTasteEffecter

飲食時に味・香りを見せる演出。

Taste effects for eating and drinking.

_Parts/BasicPrefab/　RespawnButton · RespawnFeature · RespawnIndicator · RespawnTrashBox

返却の操作部、制御、予告表示、ゴミ箱の回収部。

Return switch, respawn controller, warning indicator and bin mechanism.

_Parts/BasicPrefab/　TowerNode

タワーの各段を構成する器。

Cup node used to assemble the champagne tower.

_Parts/BasicPrefab/　GourmetSticker · GourmetSticker Mono

製品ラベル用ステッカーの通常・単色表示。

Standard and monochrome product stickers.

Assets/IriseGourmetPrefabs/Model/　IGP_IceTongsTemp

Assets/IriseGourmetPrefabs/Model/ にあるトングのモデル部品。使用時は Ice/IceTongs を選びます。

Tongs model in Assets/IriseGourmetPrefabs/Model/. Place Ice/IceTongs for the working pickup.

■ ファイル名が違う場合 / Filename changes

左は配布済みβ1、右は同じアセットの整理後の名前です。使用中の Project にある方を選びます。 / The left column is the packaged beta 1 name. Use the right column if your Project shows the renamed asset.

β1  ／  整理後 / Renamed
BarTools/Jigger  ／  BarTools/Jigger30_60
BarTools/PowderShakers/CinnamonDispenser  ／  BarTools/PowderShakers/PowderShakerCinnamon
BarTools/PowderShakers/CocoaDispenser  ／  BarTools/PowderShakers/PowderShakerCocoa
BarTools/PowderShakers/NutmegDispenser  ／  BarTools/PowderShakers/PowderShakerNutmeg
BarTools/PowderShakers/PowderDispenserBase  ／  _Parts/PowderShakerBase
BarTools/PowderShakers/SaltDispenser  ／  BarTools/PowderShakers/PowderShakerSalt
BarTools/PowderShakers/SugarDispenser  ／  BarTools/PowderShakers/PowderShakerSugar
BarTools/SaltDish  ／  BarTools/DishSalt
BarTools/SugarDish  ／  BarTools/DishSugar
BarTools/ThreePieceShaker/Body  ／  _Parts/ShakerCobbler/Body
BarTools/ThreePieceShaker/ThreePieceShaker  ／  BarTools/ShakerCobbler
Extras/DrinkCard/Authored/DrinkCard_Mojito  ／  Extras/DrinkCard/Authored/DrinkCardMojito
Extras/DrinkCard/Authored/DrinkCard_Shandy  ／  Extras/DrinkCard/Authored/DrinkCardShandy
Extras/DrinkCard/Authored/DrinkCard_Vodka_Collins  ／  Extras/DrinkCard/Authored/DrinkCardVodkaCollins
Extras/TemperaturePlate/CoolPlate  ／  Extras/TemperaturePlate/PlateCool
Extras/TemperaturePlate/HeatPlate  ／  Extras/TemperaturePlate/PlateHeat
Fruits/Garnish/Cherry_Visual  ／  _Parts/Garnish/Cherry_Visual
Fruits/Garnish/LemonHalfSlice_Visual  ／  _Parts/Garnish/LemonHalfSlice_Visual
Fruits/Garnish/LemonSlice_Visual  ／  _Parts/Garnish/LemonSlice_Visual
Fruits/Garnish/MintSprig_Visual  ／  _Parts/Garnish/MintSprig_Visual
Fruits/Garnish/OrangeHalfSlice_Visual  ／  _Parts/Garnish/OrangeHalfSlice_Visual
Fruits/Garnish/OrangeSlice_Visual  ／  _Parts/Garnish/OrangeSlice_Visual
Fruits/Garnish/PineappleSlice_Visual  ／  _Parts/Garnish/PineappleSlice_Visual
Fruits/Garnish/PinkGrapefruitHalfSlice_Visual  ／  _Parts/Garnish/PinkGrapefruitHalfSlice_Visual
Fruits/Garnish/PinkGrapefruitSlice_Visual  ／  _Parts/Garnish/PinkGrapefruitSlice_Visual
Fruits/Garnish/SoftServe_Visual  ／  _Parts/Garnish/SoftServe_Visual
Fruits/Garnish/StrawberryHalf_Visual  ／  _Parts/Garnish/StrawberryHalf_Visual
Fruits/Garnish/Strawberry_Visual  ／  _Parts/Garnish/Strawberry_Visual
Fruits/Garnish/VanillaIceCream_Visual  ／  _Parts/Garnish/VanillaIceCream_Visual
Ice/CrushedIceBucket  ／  Ice/IceBucketCrushed
Ice/IceCubeBucket  ／  Ice/IceBucketCube


【05】 6セットの内訳 / Set inventories

■ セットを選ぶ / Choose a set

まずワールドの机に Collider を設定し、その天板にセットの底を合わせてください。各品の最初の位置が戻り先です。壁掛けディスペンサーのあるセットは背を壁に合わせます。足りない本・マット・缶・箱は単品で追加できます。 / Set up the table collider first. Align the base of the set with the tabletop and the rear of wall-mounted dispensers with the wall. Each item's initial position is its return point. Add books, mats, cans or bins individually as needed. 標準の設置手順 / Standard setup

下の内訳の FruitTray… はトレーの名前です。果物を並べたトレーを追加する操作は果物のトレーを参照してください。 / A FruitTray… entry identifies the tray. See Garnish trays to place a stocked one.

セット / Set  ／  用途 / Service  ／  自動返却 / Delay  ／  本 / Book  ／  マット / Mat  ／  ゴミ箱 / Bin
SetBar  ／  バー / Staffed cocktail bar  ／  1800 s  ／  1  ／  1  ／  —
SetCafe  ／  カフェ / Staffed café  ／  1800 s  ／  —  ／  —  ／  —
SetParty  ／  パーティー / Staffed party  ／  1800 s  ／  —  ／  —  ／  —
SetIzakaya  ／  居酒屋 / Self-service pub  ／  60 s  ／  —  ／  —  ／  Plastic
SetHome  ／  自宅 / Self-service home bar  ／  60 s  ／  1  ／  —  ／  Wood
SetGathering  ／  集会 / Self-service gathering  ／  60 s  ／  —  ／  —  ／  Steel

以下は配布済みβ1の各セットに組み込まれたプレハブです。個数はセット1つ分です。 / Each list gives the prefabs and quantities in one packaged beta 1 set.

■ SetBar — バー / Staffed cocktail bar

炭酸水のタップ、シェーカー2種、材料棚を使う本格的な調製台。 / Full mixing station with a soda tap, two shaker styles and ingredient stock.

- BarTools　BarMat · BarSpoon · CocktailPestle · CocktailStrainer · CocktailTweezers · FireBurner · Jigger · Jigger30_45 · SaltDispenser · SugarDispenser · Shaker · StrawCharcoal · StrawJade · StrawPink · StrawWhite · TeaStrainer · ThreePieceShaker
- Bottles　BottleAbsinthe · BottleAmaro · BottleAppleCider · BottleAppleJuice · BottleAromaticBitters · BottleBerryLiqueur · BottleBitterAperitif · BottleBrandy · BottleCoffeeLiqueur · BottleCranberryJuice · BottleCreamLiqueur · BottleDryFortifiedWhiteWine · BottleDryVermouth · BottleFalernum · BottleGin · BottleGingerAle · BottleGrapefruitPeelEssence · BottleGrenadine · BottleHerbalLiqueur · BottleHoneySyrup · BottleLemonPeelEssence · BottleLimeJuice · BottleLimePeelEssence · BottleLovePotion · BottleLycheeLiqueur · BottleMaraschinoLiqueur · BottleOrangeBitters · BottleOrangeBlossomEssence · BottleOrangeLiqueur · BottleOrangePeelEssence · BottleOrgeat · BottlePassionFruitSyrup · BottlePeachLiqueur · BottlePineappleJuice · BottleRaspberrySyrup · BottleRedWine · BottleRoseEssence · BottleSimpleSyrup · BottleSloeLiqueur · BottleSparklingWine · BottleSpiceEssence · BottleSweetFortifiedRedWine · BottleSweetVermouth · BottleTequila · BottleVodka · BottleWhiskey · BottleWhiteRum
- Dispensers　BeerTap
- Extras　CocktailNamePlate · DrinkCard × 3 · RecipeBook · TableColliderRect × 7
- Fruits　FruitTrayCherry · FruitTrayLemonSlice · FruitTrayLimeSlice · FruitTrayMintSprig · FruitTrayOrangeSlice
- Glasses　GlassCocktail · GlassCoupe · GlassFlute · GlassRocks × 3 · GlassShot × 2 · GlassTumbler · GlassWine
- Ice　CrushedIceBucket · IceBucketRound · IceCubeBucket · IcePick · IceTongs
- Pitchers　PitcherBlackTea · PitcherCoconutMilk · PitcherCoffee · PitcherCream · PitcherEggWhite · PitcherEggYolk · PitcherGingerJuice · PitcherGreenTea · PitcherWholeEgg

■ SetCafe — カフェ / Staffed café

コーヒーなどのピッチャー、果物、アイス、温冷台を使うデザート向け。 / Pitchers, garnish, ice cream and hot/cold plates for café service.

- BarTools　CinnamonDispenser · CocoaDispenser · NutmegDispenser · SaltDispenser · SugarDispenser · StrawCharcoal · StrawCoralSpiral · StrawGrapeSpiral · StrawIvory · StrawJade · StrawLightBlue · StrawMintPinstripe · StrawPink · StrawRaspberrySpiral · StrawSodaSpiral · StrawWhite · StrawYellow
- Bottles　BottleAppleJuice · BottleCoffeeLiqueur · BottleCranberryJuice · BottleCreamLiqueur · BottleHoneySyrup · BottlePassionFruitSyrup · BottlePeachLiqueur · BottlePineappleJuice · BottleRaspberrySyrup · BottleRedWine · BottleSimpleSyrup · BottleWhiskey · WhiteWineBottle
- Extras　DrinkCard × 3 · TableColliderRect × 8 · CoolPlate · HeatPlate
- Fruits　SoftServe × 3 · VanillaIceCream × 3 · FruitTrayMintSprig · FruitTrayOrangeSlice · FruitTrayStrawberry
- Glasses　GlassCup × 3 · GlassTumbler × 3 · GlassWine × 2
- Ice　IceCubeBucket · IceTongs
- Pitchers　PitcherBlackTea · PitcherCoffee · PitcherCream · PitcherGreenTea · PitcherMilk · PitcherOrangeJuice · PitcherSparklingWater

■ SetParty — パーティー / Staffed party

タワーの頂上へ注げる高さと、周囲にグラスを受け渡す空間を確保。 / Leave headroom to pour into the tower and clearance for passing glasses.

- Bottles　BottleAppleJuice · BottleGingerAle · BottleRedWine × 2 · BottleSparklingWine × 2 · WhiteWineBottle × 2
- Dispensers　BeerBarrelTap
- Extras　DrinkCard × 3 · TableColliderRect × 6
- Fruits　FruitTrayCherry · FruitTrayOrangeSlice · FruitTrayPineappleSlice · FruitTrayStrawberry
- Glasses　ChampagneTower · GlassBeerMug × 6 · GlassTumbler × 6 · GlassWine × 6
- Ice　IceCubeBucket · IceTongs
- Pitchers　PitcherOrangeJuice · PitcherSparklingWater

■ SetIzakaya — 居酒屋 / Self-service pub

1卓4人分。ビールやハイボールを自分で注ぎ、缶は樹脂の箱へ。 / Four-person beer and highball station with a bin for used cans.

- Bottles　BottleBeerDry · BottleBeerIPA · BottleBeerKuro · BottleBeerNama · BottleWhiskey
- Cans　CanCola × 2 · CanGingerAle × 2 · CanSparklingWater × 2
- Dispensers　BeerTap
- Extras　DrinkCard × 3 · TableColliderRect × 6 · TrashBoxPlastic
- Fruits　FruitTrayLemonSlice
- Glasses　GlassBeerMug × 4 · GlassTumbler × 4
- Ice　IceCubeBucket · IceTongs
- Pitchers　PitcherGreenTea · PitcherOrangeJuice

■ SetHome — 自宅 / Self-service home bar

缶9種、レシピ本、木のゴミ箱があります。材料を並べるならマットを追加。 / Nine canned drinks, book and wood bin. Add a mat for recipe calls.

- BarTools　BarSpoon · Jigger · SaltDispenser · SugarDispenser · Shaker · StrawCharcoal · StrawJade · StrawPink · StrawWhite
- Bottles　BottleAppleJuice · BottleBeerDry · BottleBeerIPA · BottleBeerKuro · BottleBeerNama · BottleCranberryJuice · BottleGin · BottleLemonJuice · BottleLiqueurBlue · BottleLiqueurGreen · BottleLiqueurRed · BottlePineappleJuice · BottleRedWine · BottleSimpleSyrup · BottleSparklingWine · BottleTequila · BottleVodka · BottleWhiskey · BottleWhiteRum · WhiteWineBottle
- Cans　CanAppleCider · CanBeerDry · CanBeerIPA · CanBeerKuro · CanBeerNama × 2 · CanCola × 2 · CanEnergyDrink · CanGingerAle · CanSparklingWater
- Extras　DrinkCard × 3 · RecipeBook · TableColliderRect × 8 · CoolPlate · HeatPlate · TrashBoxWood
- Fruits　FruitTrayLemonSlice · FruitTrayStrawberry
- Glasses　GlassBeerMug × 4 · GlassCup × 4 · GlassRocks × 2 · GlassTumbler × 4 · GlassWine × 4
- Ice　IceCubeBucket · IceTongs
- Pitchers　PitcherBlackTea · PitcherCoffee · PitcherGreenTea · PitcherMilk · PitcherOrangeJuice · PitcherSparklingWater

■ SetGathering — 集会 / Self-service gathering

8台の壁掛けがソフトドリンクを満杯まで、ウイスキーを45 mL、赤白ワインを120 mLずつ提供。 / Eight wall dispensers fill soft drinks to capacity and measure 45 mL of whisky or 120 mL of red or white wine.

- BarTools　StrawCharcoal · StrawJade · StrawPink · StrawWhite
- Dispensers　BeerTap · LiquorDispenser × 8
- Extras　DrinkCard × 3 · TableColliderRect × 5 · TrashBoxSteel
- Glasses　GlassBeerMug × 4 · GlassTumbler × 10 · GlassWine × 4
- Ice　IceCubeBucket · IceTongs


【06】 設定ツール / Editor tools

﻿# Unity の設定ツール / Unity editor tools

メニューは Unity 上部の Irise にあります。ツール上部の Language で日英を切り替え、再コンパイルを待つとメニュー名も切り替わります。通常の設置に使うのは次の2か所です。 / Open Irise in Unity's menu bar. Use the Language toolbar to switch languages and let Unity recompile the menus.

■ テーブルコライダー / Set Up Table Colliders

Irise > ワールド配置 > テーブルコライダー自動設定。Hierarchy の机を選び、対象台数を確認して設定します。複数の棚がある場合の選択、手動設定、置けるかの試し方は標準の設置手順にあります。

Irise > World Placement > Set Up Table Colliders. Select the table in the Hierarchy and check the number of selected tables before applying. Choosing a surface, manual setup and testing

■ リスポーン設定 / Respawn Settings 

Irise > シーン配置物の管理 > リスポーン設定。対象の名前・場所・待ち秒数で一覧を絞ります。行の名前を押すとシーン内の実物を選択できます。缶だけを変更する例では CanCola を検索し、場所が目的の棚か確認してその行の秒数を変えます。行単位の下限は20秒。一括設定のスライダーは20～1800秒で、適用時に表示中の対象の有効・延長・秒数をすべて書き込みます。

Irise > Scene Object Management > Respawn Settings. Filter by name, path or delay. Click a row name to select its scene object. For a single can, search for CanCola, check the shelf path and edit the delay in its row. Individual rows accept 20 seconds or more. The bulk slider spans 20–1,800 seconds. Applying the bulk settings writes the enable flag, near-owner extension and delay to every visible row.

■ ワールド配置 / World Placement

メニュー / Menu  ／  選ぶものと結果 / Input and result
プレハブを配置 / Place Prefabs  ／  シーンに追加したい完成品を選ぶ。配置後は天板や棚に高さを合わせる。 / Select the finished item to place, then align its base to the surface.
シャンパンタワー / Champagne Tower  ／  元にするグラスと段数を選び「タワーをシーンに配置」。最上段に注いで確認。 / Choose a source glass and tier count, place the tower and pour into its top glass.
果物のバット / Fruit Tray  ／  果物、個数、並べ方を選んでトレーを作成。 / Select a garnish, quantity and arrangement to create a stocked tray.
ディスペンサー / Dispensers  ／  飲み物と1回量、または満杯を選び、壁面などをドラッグして列を配置。注ぎ口の下に器を持てる空間を残す。 / Choose a drink and a measure or fill-to-full, then drag along a mounting surface to place a row. Leave clearance below each nozzle.

■ 器と小物 / Vessels and Items

メニュー / Menu  ／  用途 / Use
グラスを作る / Create Glass  ／  断面を指定して液体を受けるグラスを作る。 / Draw the profile of a new serving glass.
ボトルモデルを作る / Create Bottle Model  ／  瓶の外形を作る。 / Create a bottle shape.
飲み物ラベル / Drink Label  ／  瓶や缶のラベルを編集。Hierarchy の対象の右クリックからも開ける。 / Edit a bottle or can label, also available from the object's context menu.
模様のスプレー / Pattern Sprays  ／  器に付ける表面模様を作る。 / Create surface patterns for vessels.
作者のドリンクカード / Author's Drink Card  ／  飲み物の保存データを入れ、客に配る読取専用カードを作成。 / Supply saved drink data to create a read-only card for guests.
氷や果物の大きさ / Ice and Fruit Size  ／  選択した氷・果物を調整。 / Resize the selected ice or garnish.
選んだ果物を飾りにする / Make Selected Fruit a Garnish  ／  選んだ果物モデルを器に載せられる飾りにする。 / Configure a selected fruit model as a garnish.

Hierarchy の 右クリック > Irise > 瓶の口 はポアラーまたは開いた口を選ぶ操作です。 / In the Hierarchy context menu, Irise > Bottle Opening selects a pourer or an open mouth.

■ 飲み物とカクテル / Drinks and Cocktails 

オリジナルレシピは カクテルを作る を開き、名前、使用する器、材料と注ぐ順を設定して レシピ帳に登録 を押します。追加した処方が名前判定の候補になります。 / In Create Cocktails, enter the name, choose the vessel and ingredients in pouring order, then register the recipe in the book. It becomes a candidate for cocktail naming.

メニュー / Menu  ／  用途 / Use
飲み物を作る / Create Drinks  ／  色、味、香り、炭酸、アルコールなどを設定して材料を作る。 / Create an ingredient with its colour, taste, aroma, carbonation and alcohol.
飲み物・フレーバー管理 / Drink and Flavor Library  ／  作成済みの材料と香りを一覧で確認。 / Inspect the library of drinks and flavours.
カクテル名の優先度 / Cocktail Name Priority  ／  似た処方にどの名前を優先するか設定。 / Choose which name takes priority when recipes resemble one another.
JSON からプレハブを作る / Create Prefabs from JSON  ／  飲料の定義ファイルからプレハブを作成。 / Generate drink prefabs from a JSON definition.

作成ツールのユーザー用アセットは Assets/IriseGourmetUser/ で確認できます。「シーン配置物の管理 > 選択した配置物から古い液体部品を削除」は旧部品の整理用です。 / Look under Assets/IriseGourmetUser/ for user-authored assets. Scene Object Management > Remove Legacy Liquid Components from Selection is a cleanup command for old liquid components.


【07】 困ったとき・利用と配布 / Troubleshooting, use and distribution

■ 困ったとき / Troubleshooting

症状 / Symptom  ／  確認すること / What to check
グラスが沈む、浮く、端だけ落ちる / Glass sinks, floats or falls near an edge  ／  シーンの机を選んで自動設定し直し、選んだ高さと実際の天板を見比べます。手動面は Collider が有効、Is Trigger がオフで、上面が天板に一致するか確認。 / Rerun table setup on the scene instance, compare the selected height with the worktop and check that the collider is enabled, solid and flush with the visible surface.
マットの代わりに机を使うと「近くに置く所がありません」 / Book cannot find a landing area  ／  手の届く位置にマットを置くか、前方の水平な Default / Environment 面を確認。グラスが置けても本の机検索が当たらない場合があります。 / Move within reach of a mat, or face a level Default or Environment surface. The book and pickups check different layers.
「材料を呼ぶ」で一部だけ来る / Only some ingredients arrive  ／  レシピに対応する実物をシーンに配置したか確認。使用中なら点線をたどり、元の棚に返したあと再試行します。Play 中に在庫を編集した場合は Play を開始し直します。 / Check that the matching stock exists. Follow the dotted line to items in use, return them to the shelf and retry. Restart Play Mode after editing the scene inventory.
クリックしても本を操作できない / Clicking won't select a recipe  ／  デスクトップでは本を読みやすい角度で手放し、左ページの項目をクリックします。 / On desktop release the book with the pages facing you, then click an entry on the left.
「こぼす」と表示される / Desktop prompt says “spill”  ／  ボタンを放し、受ける器の側面から口へ照準を移し、「注ぐ」が出てから押します。VR は閉じた栓を Use で開けます。 / Release the button, move closer and aim at the opening until “pour” appears. In VR open a closed bottle before tilting.
缶がゴミ箱に戻らない / Can misses the bin  ／  缶の元の位置を覚え、箱の口のすぐ近くで手を放して試します。複数の箱を同じ親に置いたら、Hierarchy 上でそれぞれ別の名前にします。 / Release the can right at the opening and check its original shelf. Give sibling bins distinct Hierarchy names so each has its own path.
置いた物がいつまでも戻らない / Timed return never fires  ／  対象の行の自動返却と待ち時間を確認。初期位置から動かして放し、持ち主がその場を離れて試します。スタッフ用は30分です。 / Check the object's row in Respawn Settings, move it off its initial position, release it and have its owner walk away. Staff sets use a 30-minute delay.
ストローで飲めない / Straw won't draw  ／  下端が液面より下にあるか確認。 / Check that the lower tip reaches the liquid.
SDK や Irise メニューがない / Missing SDK or Irise menu  ／  VCC の Manage Project で Worlds SDK を確認し、Unity Console の最初の赤い C# または UdonSharp エラーを開きます。 / Check the Worlds SDK in VCC's Manage Project. Open the first red C# or UdonSharp error in Unity's Console.

標準の設置手順 / Standard setup ・ プレハブ仕様 / Prefab reference

■ 利用・配布 / Use and distribution

利用条件 / License

■ α版からβ1に更新できますか？
上書きでは更新できません。β1はα版と互換性がありません。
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

■ English

- Upgrading from alpha. Back up first and follow the migration steps in Standard setup.
- Modification and conversion. Modification is permitted. Format conversion is permitted within the UVL licence.
- Games and online services. Non-purchasers must have no way to obtain editable assets, and the service terms must prohibit editable export.
- Model expansions. Identify the expansion as made for this product and prominently link to its original sales page.
- Sharing files. Share with another purchaser or as permitted by the UVL licence.
- Cocktail data. You may include the data in your world under the cocktail data terms.
- Product name. “Gourmet Beer” and “Gourmet Prefabs” are both fine.


【08】 制限と用語 / Limitations and glossary

﻿# 配置数・互換性・確認環境 / Performance, compatibility and testing

置く数を決める。 グラスや道具ごとに Udon が動き、果物のトレーには複数の実物が入ります。ALLInOne は品選びに使い、本番では使うセットと人数に合わせてグラス・果物・氷の数を決めてください。セットから減らすときは完成した品ごとに外します。材料を外すと、本やカードで呼び出せる在庫も減ります。

Choose stock for the expected number of visitors. Each vessel and tool includes behaviours. Trays contain individual pickups. Use ALLInOne to choose items and stock the live world for its expected service capacity. Remove whole unused items from a set. Removing an ingredient also removes that copy from the supply available to books and cards.

PC と Quest。 ClientSim で設置を確認した後、Windows の実クライアントで2人分の操作と返却を試してください。Quest 単体では Android ビルドで、両眼の文字・液面、手で届く高さ、複数の器や炎が見える場面の負荷を確認します。すべての道具の同時操作・実機負荷は未確認です。手順は標準の設置手順を参照してください。

PC and standalone Quest. After the ClientSim placement check, use two Windows clients to test simultaneous use and returns. On Quest, test the Android build for text and liquid in both eyes, reach and frame rate with the expected load of glasses and effects. Device performance and concurrent use of every tool have yet to be verified. See platform test steps.

α版との互換性。 β1では構成と名前が変わりました。α版の配置や Variant を使っている場合はプロジェクトのコピーで移行してください。 / Alpha compatibility. Beta 1 changed prefab names and structure. Migrate alpha scenes and variants in a backup copy. 移行手順 / Migration

■ 用語 / Glossary

用語 / Term  ／  この製品での意味 / Meaning in this kit
Collider / コライダー  ／  当たり判定の形。天板の上面でグラスの底を支える。 / Collision shape. The tabletop face supports a released glass.
Trigger / トリガー  ／  接触を検出する範囲。天板の支持面では Is Trigger をオフにする。 / An overlap detector. Leave Is Trigger off on a load-bearing tabletop.
Pickup・Use・Interact  ／  Pickup は持つ物、Use は手に持った物を使う操作、Interact はタップなどに働きかける操作。 / A pickup is a grabbable object. Use operates the held item. Interact activates an object such as a fixed tap.
Owner / 持ち主  ／  VRChat でその物の同期を担当するプレイヤー。手放した後も所有権が残る場合がある。 / The player responsible for an object's network state, who may still own it after release.
Respawn / リスポーン  ／  配置した初期の位置・状態への復帰。 / Return to the authored starting pose and state.
Set prefab / セットプレハブ  ／  スタッフ用またはセルフサービス用の配置済みの一組。 / Prearranged items for staffed or self service.
Vessel・pourer / 器・ポアラー  ／  器は液を受けるもの、ポアラーは瓶口の注ぎ具。 / A vessel holds liquid. A pourer directs it from a bottle.
Tray・mat / バット・マット  ／  バットは果物を並べる皿。バーマットは作業台で材料を受け取り片付ける場所。 / A tray stocks garnish. The bar mat receives and returns ingredients.
Tap・dispenser / タップ・ディスペンサー  ／  固定の供給装置。レバー操作や器を重ねる操作で注ぐ。 / Fixed sources operated by Interact or by bringing a vessel to the nozzle.
Jigger・flair / ジガー・フレア  ／  ジガーは両口の計量カップ。フレアは道具を投げてキャッチする技。 / A jigger is a double-ended measure. Flair involves tossing and catching barware.
Flavor・drink card / 風味・ドリンクカード  ／  風味は液体の味や香り。カードは1杯の情報を記録・作成・再現する道具。 / Flavour describes taste and aroma. A drink card stores a drink for making or reproducing it.


【09】 クレジットと利用条件 / Credits and licence

■ クレジット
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

■ English credits

Kagerou (Irise) created the assets using the VRChat SDK and UdonSharp. Recipe credits list the historical and other sources for individual cocktails. The product uses BIZ UDPGothic under the SIL Open Font License 1.1, copyright 2022 The BIZ UDGothic Project Authors. The licence is included in Prefab/Extras/TasteSensor/OFL.txt and Editor/DrinkLabel/Fonts/OFL.txt. Recipe sources · Cocktail data terms

◆ライセンス / License

■ ライセンス (License)

本モデルはUVLライセンスおよび特別許諾事項の2つのライセンスで公開されています。
このモデルを使用する際には利用者がライセンスを選択して使用できます。

Read Me およびそのリソースファイル（動画、画像）は素材ではありません。改変、配布などしないでください。

This model is published under two licenses, the UVL license and the Special License Agreement.
When using this model, the user can select and use the license.

Read Me and its resource files (videos, images) are not material. Please don't modify or distribute it.

■ カクテルデータ / Cocktail data 

カクテルのレシピデータ（CocktailRecipes.json）と、それを使って作成した名前札などのデータにも、本体と同じライセンスが適用されます。

The same license you choose for Irise Gourmet Prefabs also applies to the cocktail recipe database (CocktailRecipes.json) and data generated from it, such as cocktail name plates.

レシピの出典 / Recipe sources

■ UVLライセンス (UVL License)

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

https://uv-license.com/ja/license?utf8=%E2%9C%93&pcu=true&ccu=true&ddw=true&dmd=true&seu=true&veu=true　https://uv-license.com/ja/license?utf8=%E2%9C%93&pcu=true&ccu=true&ddw=true&dmd=true&seu=true&veu=true

【Terms of Use】

This model is released under UV license.
This model allows the following actions based on Individual terms in addition to the Basic Terms.

・Personal Commercial Use
・Corporate Commercial Use
・Distribution of Derivative Works
・Diversion of Model Data
・For Adults, Sexual Expressions Use
・For Adults, Violence Expressions Use

For the full text of the rules, please refer to the following URL.

https://uv-license.com/en/license?utf8=%E2%9C%93&pcu=true&ccu=true&ddw=true&dmd=true&seu=true&veu=true　https://uv-license.com/en/license?utf8=%E2%9C%93&pcu=true&ccu=true&ddw=true&dmd=true&seu=true&veu=true

■ 特別許諾事項 (Special license terms)
■ 用語の定義 (Definition of terms)
- 本モデル：本規約の対象となる3Dモデル及び当該3Dモデルに関するアセットを指す。
- 本著作権者：本モデル等に関する著作権を有する者を指す。
- アセット：コンピュータ上で利用可能な3Dモデル、テクスチャ、アニメーション等のデジタルデータを指す。
- 本モデルの購入者：著作権者および著作権者が委託したサービスからアセットを購入した者を指す。または著作権者および著作権者が委託したサービスからアセットを贈与された者を指す。

- This Model: The 3D Model and the assets related to the 3D Model that are subject to these Terms.
- Copyright Holder: The person who holds the copyright to the Model.
- Assets: Refers to digital data such as 3D models, textures, and animations that are available on a computer.
- Purchaser of this model: refers to the copyright holder and the person who purchased the asset from the service commissioned by the copyright holder. Or the copyright holder and those who have been gifted assets from a service commissioned by the copyright holder.

■ 特別許諾 (Special permission)
- 本モデルの購入者は購入やダウンロードによって得た本モデル等の利用の方法が、本著作権者が現在又は将来得ることができたとみなされる利益を阻害する行為又は本著作権者による本モデル等の配布、更新、公開停止等を阻害する行為である場合、当該行為を禁止するものとする。また、利用者は、利用者を介して本モデル等やその二次創作物を得た第三者にも当該行為を行わせないこととする。
- 本モデルの購入者は他の本モデルの購入者に対してのみ本モデルのアセットを含むデジタルデータを送信してもよい。その際は有償、無償にかかわらず送信してよい。
- 本モデルの購入者は後述(1)の条件の下でのみ本モデルの頂点データ、線データ、面データ、ボーンデータを素材として作成したデジタルデータを販売、配布してもよい。
    - (1) 販売、配布サイトにおいて本モデル用の拡張機能であるということを明記して、本モデルの販売が行われているサイトへのリンクを目につくところに掲載する。
- 本モデルの購入者は後述(2)の条件の下でのみ本モデルのアセットを含むデジタルデータを販売、配布してもよい。
    - (2) 本モデルの購入者でないものが編集可能な状態でアセットの一部を入手できる手段を用意しないこと、規約によって編集可能な状態で出力することを禁止すること。
- 本モデルの購入者が特別許諾事項に違反した場合、あらゆる利用許諾は自動的に終了し、本著作権者はいつでも当該本モデル等及び二次創作物の利用を停止・削除させることができるものとする。

- The purchaser of the Model shall be prohibited from using the Model, etc. obtained through purchase or download if the method of use of the Model, etc. is an act that interferes with the current or future benefits deemed to be obtained by the Copyright Holder, or an act that interferes with the distribution, updating, or suspension of publication of the Model, etc. by the Copyright Holder. In addition, the User shall not allow any third party who obtained the Model, etc. or derivative works thereof through the User to perform such acts.
Translated with www.DeepL.com/Translator (free version)
- The purchaser of this model may send digital data containing assets of this model only to other purchasers of this model. In this case, you may send it whether it is paid or not.
- The purchaser of this model may sell and distribute digital data made from vertex data, line data, surface data, and bone data of this model as materials only under the conditions described below (1).
    - (1) On the sales and distribution site, clearly state that the expansion is for this model, and post a noticeable link to the site where this model is being sold.
- The purchaser of this model may sell and distribute the digital data containing the assets of this model only under the conditions described in (2) below.
    - (2) Not to provide a means for non-purchasers of this model to obtain a portion of the asset in an editable state, and to prohibit the output of the asset in an editable state by agreement.
- If the purchaser of this model violates the special license agreement, any license will be automatically terminated, and the copyright holder may have the use of the model and derivative works suspended or deleted at any time.
