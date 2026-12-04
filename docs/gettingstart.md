# 標準の設置手順 / Standard setup

最初に、プレイヤーがグラスを置く机を決めます。カウンターの上にグラスが立ち、材料を呼んで片付けられ、使い終えた缶が元の棚に戻れば、ひと通り営業できます。

Start with the counter where visitors will put their glasses. The checks below take you from a bare tabletop to a working recipe station and a can that returns to its shelf ready for the next visitor.

## 準備 / Before placing anything { #install }

VRChat Creator Companion（VCC）で Worlds プロジェクトを開きます。新規なら Worlds テンプレートで作成し、VRC Scene Descriptor とスポーン地点があるワールドシーンを開きます。VCC 指定の Unity を使ってください。β1の制作環境は Unity 2022.3.22f1。Worlds SDK に UdonSharp が含まれます。Unity の **Assets > Import Package > Custom Package…** で zip 内の IriseGourmetPrefabs.unitypackage を全項目インポートします。Console に赤いエラーがあれば、最初のエラーを解消してから進みます。[VRChat のワールド作成手順](https://creators.vrchat.com/worlds/creating-your-first-world/)

Open a Worlds project in VCC using the Unity version it offers. For a new world, use the Worlds template and open a world scene with a VRC Scene Descriptor and a spawn point. Beta 1 was authored in Unity 2022.3.22f1. The Worlds SDK includes UdonSharp. Extract the download, choose **Assets > Import Package > Custom Package…**, import every item and let compilation finish. Resolve the first red Console error before continuing. To switch the Irise menus to English, open the table tool below and select English in its language toolbar. [VRChat world setup](https://creators.vrchat.com/worlds/creating-your-first-world/)

**α版からの移行 / Upgrading from alpha.** プロジェクトをバックアップし、そのコピーでα版のシーン配置と Assets/IriseGourmetPrefabs を取り除いてからβ1を読み込みます。α版の Variant はβ1で作り直してください。Back up the project. In the copy, remove the old scene instances and alpha Assets/IriseGourmetPrefabs folder before importing beta 1. Rebuild alpha prefab variants against beta 1.

## 1　机にグラスを置けるようにする / Give the tabletop a collider { #table }

Unity に **Irise** メニューがまだない方は、[初めての導入・α版からの移行](#install)でパッケージを読み込んでから机を選んでください。 / If Unity has no **Irise** menu yet, [import the package or migrate from alpha](#install) before selecting the table.

1. Unity の Play を止め、Prefab モードを閉じます。Hierarchy でシーン上の有効な机本体を選択します。カウンターが複数あればまとめて選べます。引き出し式の天板は、一緒に動く天板の子オブジェクトを選びます。
2. **Irise > ワールド配置 > テーブルコライダー自動設定** を開き、**選択した机を設定（N 台）** を押します。棚板など高さが複数出たら、Scene ビューで配膳面を確認し、ワールド座標の高さ（m）と面積（m²）が合う行を押します。別の高さにも物を置く場合は、その面にも繰り返します。
3. 「設定済み。既存の面に置けます。」または「不足していた範囲にコライダーを追加しました。」を確認します。追加した場合、机の子に **Table Surface Collider** ができます。シーンを保存します。
4. Project の **Assets/IriseGourmetPrefabs/Prefab/Glasses/GlassRocks.prefab** を天板に立てます。Play してグラスを拾い、中央、端、天板の継ぎ目で手放します。底が見た目の天板に接し、沈んだり浮いたりしなければ次へ進みます。

**English**

1. Stop Play Mode and exit Prefab Mode. Select the active table in the scene Hierarchy. You can select several tables. For a sliding worktop, select the part that moves with the top.
2. Open **Irise > World Placement > Set Up Table Colliders** and press **Set Up Selected Tables (N)**. If the table has several shelves, choose the serving surface by its world height and area. Repeat for other levels used to hold drinks.
3. Look for **Already set up** or **Added a collider for the unsupported area**. The tool adds a child named **Table Surface Collider** where coverage is missing. Save the scene.
4. Stand **Glasses/GlassRocks.prefab** on the tabletop. In Play Mode, pick it up and release it at the centre, edge and any seam. Its base should rest on the visible surface at all three points.

![Hierarchy で机を1台選んだ状態。選択数を確認して設定ボタンを押します。 / With one table selected in the Hierarchy, check the count on the setup button.](photos/table-tool.webp)

*Hierarchy で机を1台選んだ状態。選択数を確認して設定ボタンを押します。 / With one table selected in the Hierarchy, check the count on the setup button.*

![緑線は生成した接地面の外周。机の見える縁と高さを合わせます。 / The green outline marks the generated support surface. Check its height and edges against the tabletop.](photos/table-surface.webp)

*緑線は生成した接地面の外周。机の見える縁と高さを合わせます。 / The green outline marks the generated support surface. Check its height and edges against the tabletop.*

**手動で四角い天板を設定する場合**　固定の机の子に Box Collider を付け、Is Trigger をオフにします。Edit Collider で上面と外周を天板に合わせます。製品の接地判定は Default（0）と PickupNoEnvironment（14）の面を見ます。Default は通常のワールドの当たり判定、ツールが生成する14番の面は Pickup 用です。既存の歩行用Colliderは用途に合わせて残せます。VRChat のレイヤーが見つからないときは SDK の Builder でレイヤーと Collision Matrix を設定します。[VRChat のレイヤー](https://creators.vrchat.com/worlds/layers/)

**Manual setup for a rectangular top.** Add a Box Collider to a child of the fixed table. Clear Is Trigger and use Edit Collider to align its upper face and edges to the visible top. The product checks Default (0) and PickupNoEnvironment (14) for support. Default is suitable for ordinary world geometry. The tool creates a pickup support surface on layer 14. Keep any player collision geometry you need. If a VRChat layer is missing, use the Builder's layer and collision matrix setup. [VRChat layer definitions](https://creators.vrchat.com/worlds/layers/)

**天板が見つからない場合**　表示中の水平な天板メッシュを選びます。机を固定するか Rigidbody の Is Kinematic を有効にします。親を含めスケールが0の軸を直します。IGP_Table が見つからない場合はパッケージの物理マテリアルを再インポートします。
**If setup cannot find the top**, select the visible horizontal tabletop mesh. Use a static table or a kinematic Rigidbody, correct any zero scale on the table or its parents, and reimport the supplied physics material if the tool reports IGP_Table missing.

## 2　レシピ本とバーマットを置く / Set up the recipe station { #recipe-station }

1. Project の **Assets/IriseGourmetPrefabs/Prefab/** を開きます。**Extras/RecipeBook** はページが見える位置へ、**BarTools/BarMat** は客の手が届く天板に水平に置きます。マットの標準サイズは60 × 30 cm。手前と上を空け、瓶を並べる場所を確保します。**Sets/SetBar** を使う場合は本とマットが入っています。**Sets/SetHome** は本入りで、マットを足せます。
2. 作りたいレシピの瓶、ピッチャー、飾り、道具をシーンに置き、空の提供グラスを添えます。設置テストには「スクリュードライバー」を使えます。Bottles/BottleVodka、Pitchers/PitcherOrangeJuice、BarTools/BarSpoon を棚へ、Glasses/GlassTumbler を作業台へ置きます。配置した位置が返却先です。本・マット・材料の参照は Play またはビルド時に設定されます。
3. Play してカウンターの前に立ちます。デスクトップでは本を手放してからページをクリックします。左ページで名前または材料から選び、右ページで分量・手順を読み、**材料を呼ぶ** を押します。スクリュードライバーではウォッカ45 mL・オレンジジュース105 mLをステアします。呼び出すと棚の瓶・ピッチャー・バースプーンがマットに並びます。未配置の材料はメッセージ、使用中の物は位置を示す点線を確認します。
4. 本の **片付ける** はその本で呼んだ物を棚へ戻します。マットの片付けボタンは、誰が呼んだかにかかわらず、その上に置かれた対象物を初期状態に戻します。作りかけのシェーカーは中身も戻るため、先に提供グラスに注ぎます。使用中の道具は手放してから試します。マットは標準で固定です。運べる配膳マットにするには BarMatGrip の **プレイヤーが移動できる** をオンにし、端の取っ手を持ちます。

**English**

1. In **Assets/IriseGourmetPrefabs/Prefab/**, drag **Extras/RecipeBook** into the scene with its pages visible. Set **BarTools/BarMat** flat on the counter within reach. Leave the 60 × 30 cm mat and the space above it clear for bottles. **Sets/SetBar** includes both. **Sets/SetHome** includes the book and can take an additional mat.
2. Stock the actual ingredients, garnishes and tools needed for the recipes you want visitors to make. Add an empty serving glass. For a complete test, stock Bottles/BottleVodka, Pitchers/PitcherOrangeJuice and BarTools/BarSpoon, and stand Glasses/GlassTumbler on the counter. Choose Screwdriver. Its starting position is its return point. Scene references are filled when you enter Play Mode or build.
3. Stand at the counter. On desktop, release the book before clicking a page. Search by name or ingredient on the left, read the amounts and method on the right, then press **Bring Ingredients**. For the Screwdriver, the book specifies 45 mL vodka and 105 mL orange juice, stirred. The available bottle, pitcher and bar spoon move from the shelf to the mat. A message identifies missing stock and a dotted line locates items in use.
4. **Put Away** in the book returns items called by that book. The button on the mat returns eligible items resting on it, including another player's ingredients. This also resets a shaker's contents, so serve the drink before clearing the mat. Release held items first. The mat is fixed by default. For a serving tray, enable **Players can move this mat** on BarMatGrip, then pick it up by its edge grip.

![マットの平らな面が材料の着地点です。 / Keep the flat part of the mat clear for arriving ingredients.](photos/mat.webp)

*マットの平らな面が材料の着地点です。 / Keep the flat part of the mat clear for arriving ingredients.*

**マットを置かない場合 / Without a mat.** 最寄りのマットがプレイヤーの身長の0.8倍以内（水平距離）にないと、本は前方約半身長の位置で、ほぼ水平な Default または Environment の非Trigger面を探します。手順1の自動生成面だけではこの机検索の対象外です。「近くに置く所がありません」と出たら、マットに近づくか、Default の天板を向いて押し直します。

If the nearest mat is farther away horizontally than 0.8 times the avatar's height, the book looks down for a nearly level, non-trigger Default or Environment surface about half an avatar height ahead. The pickup-only surface generated in step 1 falls outside this search. If the book reports nowhere to set things, approach a mat or face a Default-layer tabletop and try again.

## 3　缶とゴミ箱を置き、戻り先を試す / Stock cans and test the return { #cans }

1. **Cans/CanBeerNama** または **Cans/CanCola** を未使用の缶が並ぶ場所に立てます。客の手が届く所に **Extras/TrashBoxPlastic**、**TrashBoxSteel**、**TrashBoxWood** のいずれかを置き、投入口の上を空けます。個別の缶とゴミ箱を Inspector で結び付ける作業はありません。
2. VR は缶を持ち Use でプルタブを開け、グラスの上で傾けます。デスクトップは持った後、グラスの口を狙い画面の **Q 長押し** で注ぎ、クリックで飲みます。この2種は初期量320 mLで、注ぐと減ります。開栓後は閉め直せません。
3. 缶をゴミ箱の口まで運んで手放します。回収の音・演出のあと、元の棚に未開封の缶が戻ること、再び開けて注げることを確かめます。離れた所から投げ入れる動作は、この確認ができてから試します。

**English**

1. Stand **Cans/CanBeerNama** or **Cans/CanCola** where fresh cans should appear. Place **Extras/TrashBoxPlastic**, **TrashBoxSteel** or **TrashBoxWood** within reach with the opening clear. The cans discover the bins automatically.
2. In VR, pick up a can, press Use to open its tab and tilt it over a glass. On desktop, hold the can, aim at the glass opening and hold **Q** when prompted to pour. Click to drink. These two cans start with 320 mL, lose liquid when poured and stay open once used.
3. Release the can at the bin opening. After the collection effect, check that it returns to its original shelf closed and that you can open it and pour again. Then try throwing it into the bin from farther away.

![缶を投入口で放し、元の棚に未開封で戻るところまで確認します。 / Release a can at the opening and check its shelf for the sealed can.](photos/bin.webp)

*缶を投入口で放し、元の棚に未開封で戻るところまで確認します。 / Release a can at the opening and check its shelf for the sealed can.*

## 4　リスポーン時間を決める / Set the return delay { #returns }

**Irise > シーン配置物の管理 > リスポーン設定** を開き、Hierarchy の名前や場所で絞ります。個別の行で **リスポーン**、**持ち主が近い間は延長**、**待ち時間（秒）** を確認します。複数に適用する場合は表示件数を確認してから一括適用し、シーンを保存します。標準の単品缶は60秒。スタッフ用セットは1800秒、セルフサービス用セットは60秒が対象の器に設定されています。

Open **Irise > Scene Object Management > Respawn Settings**. Filter by object name or Hierarchy path. For each matching vessel check **Respawn**, **Extend Near Owner** and **Delay (s)**. Bulk Apply writes all three settings to the visible rows. Check the count, apply and save. Standalone stock cans use 60 seconds. Staffed sets use 1,800 seconds for their configured vessels and self-service sets use 60 seconds.

**試し方 / Test it.** 缶を棚から移し、ゴミ箱から離れた机に置いてその場を離れます。自動リスポーンが有効なら、待ち時間の終盤に約12秒の予告が出て返却されます。予告中につかむと中断します。「持ち主が近い間は延長」がオンの場合、持ち主の近くで視線の前にある物は延長されます。ゴミ箱経由を有効にした物は最寄りの箱へ向かい、箱のないワールドでは直接戻ります。逆さでの返却に対応する器は、初期位置から動かし、逆さで手放すと予告が始まります。返却ボタン付きの配置では、ボタンを Interact すると予告開始、予告中にもう一度押すと取り消しです。

Move a can off its shelf, set it on the table away from the bin and walk away. With auto respawn enabled, a warning appears for roughly the last 12 seconds before return. Picking up the item during the warning cancels it. **Extend Near Owner** postpones the timer while the item is close and in front of its owner. Eligible items return via the nearest bin, or directly when there is no bin. Vessels configured for an inverted drop start a warning when moved away from their starting point and released upside down. On assemblies with a return button, use Interact to start the warning. Press it again during the warning to cancel.

ワールドの場外落下は別設定です。VRC Scene Descriptor の **Respawn Height – Y** と **Object Behaviour At Respawn** を確認し、落ちた Pickup を初期位置へ戻したい場合は Respawn を選びます。The world handles out-of-bounds pickups separately. In VRC Scene Descriptor, check the respawn height and choose **Respawn** for **Object Behaviour At Respawn** if fallen pickups should return. [VRC Scene Descriptor](https://creators.vrchat.com/worlds/components/vrc_scenedescriptor/)

## 5　PC と Quest 単体で確認する / Test on PC and standalone Quest { #test }

- **Unity**　Play で ClientSim を起動し、設置、ページ選択、注ぐ操作、缶の回収を試します。ClientSim は Unity 内で行う予備確認です。Use ClientSim in Play Mode to check placement, page selection, pouring and the bin. [ClientSim](https://creators.vrchat.com/worlds/clientsim/)
- **PC**　Windows を選び、VRChat SDK > Show Control Panel > Builder で Build & Test。Clients を2にし、片方で缶を開けて注ぐ・捨てる間、もう片方から位置、液面、戻った缶を確認します。Select Windows and use Build & Test. Launch two clients and have the second watch the pickup, pour and return. [Build & Test](https://creators.vrchat.com/worlds/udon/using-build-test/)
- **Quest 単体**　Unity に Android Build Support を入れ、Android 対象にします。開発者モードの Quest を USB 接続し、デバッグを許可します。初回は端末の VRChat を一度起動して終了し、端末をロックせず Builder から Build & Test。両眼で本の文字と液面を読み、取っ手、缶、ゴミ箱を操作します。Install Android Build Support. Connect an unlocked developer-mode Quest, allow USB debugging, launch and close VRChat once, then Build & Test with Android selected. On the headset check both eyes, small text, liquid surfaces and the grip and bin at arm's reach. [Android Build & Test](https://creators.vrchat.com/platforms/android/build-test-mobile/)
- **両方へ公開 / Publishing**　同じワールドの Windows 版と Android 版を同じ Blueprint ID にビルド・アップロードします。同期するシーン配置を両方で揃えます。Build both platforms for the same world ID and keep networked objects consistent. [Cross-platform setup](https://creators.vrchat.com/platforms/android/cross-platform-setup/)
