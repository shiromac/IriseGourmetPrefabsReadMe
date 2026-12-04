Irise Gourmet Prefabs（アイリゼグルメプレハブ）
VRChat ワールドで、飲み物を注ぐ・混ぜる・飲むためのプレハブ集

日本語ガイドはこの下にあります。For instructions in English, search for “Using the beer bottle and glass”.
利用条件は末尾にあります。License terms follow the English guide.
商品ページ / Product page　https://irise.booth.pm/items/4077082

[JA] 日本語ガイド

■ ビール瓶とグラスの使い方

ビール瓶と空のグラスをワールドに置いて、ビールを注いでみましょう。

1. ワールドを開く
   VRChat Creator Companion（VCC）で Worlds プロジェクトを開きます。
   新規なら Worlds テンプレートで作成し、付属のワールドシーンを開きます。
   UdonSharp は Worlds SDK に含まれます。
   VRChat 公式の導入手順　https://creators.vrchat.com/worlds/creating-your-first-world/

2. パッケージを読み込む
   Unity の「Assets > Import Package > Custom Package…」で、
   ダウンロードした IriseGourmetPrefabs の .unitypackage を選びます。
   項目をすべて選択したまま Import を押し、コンパイルが終わるまで待ちます。

3. 瓶とグラスを並べる
   Project ウィンドウで Assets/IriseGourmetPrefabs/Prefab を開きます。
   次の2点を Hierarchy にドラッグします。スポーン地点の近くのテーブルに、
   瓶とグラスを手に取りやすい高さで立てて並べます。シーンを保存します。

   瓶　　　Bottles/BottleBeerNama.prefab
   グラス　Glasses/GlassBeerMug.prefab

   1.0.0 パッケージで上記のフォルダーが見当たらない場合は、
   同じ Prefab フォルダーから次の2点を選びます。
   瓶　　　BottleBeerNama.prefab
   グラス　DefaultCups/DefaultCocktail.prefab

4. 注いで飲む
   Unity のビルド対象を Windows にして「VRChat SDK > Show Control Panel」を開き、
   Builder タブの Build & Test でワールドに入ります。

   デスクトップ
   ・瓶を左クリックで持ち、一度ボタンを離します。
   ・グラスの口に照準を合わせ、「注ぐ」の表示に従って左クリックを長押しします。
     「Q 長押しで注ぐ」と出る瓶は Q を長押しします。離すと注ぎ終わります。
   ・右クリックで瓶を置き、グラスを持ってもう一度左クリックすると一口飲めます。

   VR（PC VR・Quest 単体）
   ・瓶を持ち、Use（通常はトリガー）で栓を開けます。
   ・瓶の口をグラスの上に寄せてゆっくり傾け、起こすと注ぎ終わります。
   ・グラスの縁を口元に運び、自分の方へ傾けて飲みます。

   グラスの液面が注ぐと上がり、飲むと下がれば成功です。
   Quest 単体向けに公開する際は Android 版もビルドし、
   ヘッドセットで同じ操作と両目の液面表示を確認してください。

■ ワールドに追加する

以下の場所は Assets/IriseGourmetPrefabs/Prefab からの相対パスです。
収録物とフォルダー構成はバージョンによって異なります。

・バーやカフェをまとめて置く　Sets/ に SetBar、SetCafe、SetParty、SetIzakaya、SetHome、
  SetGathering があります。個別に置いたグラスや瓶だけでも使えます。
・器と飲み物を選ぶ　Glasses/ にグラスやジョッキ、Pitchers/ に牛乳やジュース、
  Bottles/ と Cans/ に瓶や缶があります。
・卓上に道具を足す　Ice/ に氷とトング、BarTools/ にジガー、バースプーン、ストロー、
  シェーカーがあります。Fruits/Trays/ では飾りたい果物を選べます。
・レシピを見る　Extras/RecipeBook.prefab を置きます。
  デスクトップでは本を読みやすい位置で手放してから、左ページで名前や材料からカクテルを選ぶと、
  右ページで分量と作り方を読めます。
・シャンパンタワーを置く　Glasses/ChampagneTower.prefab を使います。
  段数を変えたいときは「Irise > ワールド配置 > シャンパンタワー」を開きます。
  コピー元のグラスと段数を選び、「タワーをシーンに配置」を押します。

Editor ツールを英語に切り替えるには「Irise > ワールド配置 > プレハブを配置」を開き、
右上の「Language」から「English」を選びます。

■ 道具の使い方

ビールサーバーと缶
  Dispensers/ の BeerTap や BeerBarrelTap は固定式です。
  注ぎ口の下にグラスを置き、サーバーを Interact すると注げます。
  使い終わった缶は Extras/ のゴミ箱に入れると、中身が戻って元の場所に再出現します。

氷とトング
  Ice/IceBucketRound.prefab には直径 5.8 cm の丸氷が13個入っています。
  幅の広いグラスに入れると、氷が浮く様子を見やすくなります。
  VR ではトングの先を氷に寄せて Use でつかみ、グラスの中でもう一度 Use で放します。
  デスクトップではトングを持ち、氷、グラスの順に狙ってクリックします。
  氷はグラスと一緒に動き、4 ℃より温かい飲み物の中で少しずつ溶けて、飲み物を冷やします。
  グラスがリスポーンすると氷は元のバケツに戻ります。

バースプーンとストロー
  VR で層のある飲み物を混ぜるには、スプーンの先をグラスの内壁に当て、小さな円を描きます。
  デスクトップではスプーンを持ってグラスの口を狙い、左クリック長押しで混ぜます。
  「E で味見」が出たら E を押すと味を確認できます。
  ストローは下端が液に浸かる位置で手放し、上端に口を近づけると、グラスを立てたまま飲めます。

シェーカー
  BarTools/Shaker.prefab は本体とふたの2ピースです。
  VR ではふたを逆さにして本体の口で手放し、閉じたら振ります。
  注ぐときは両手で本体とふたを持って引き離します。
  デスクトップでは本体を持ち、ふたを手の届く位置に置きます。
  操作表示に従って E で開閉し、閉じた状態で Q を長押しすると振れます。

フレア（VR）
  瓶やシェーカーを軽く上へ放り、戻ってきたところをつかみます。
  回転をつけるには、離す瞬間に手首をひねります。反対の手へ渡すには、高く放るか、
  軌道の頂点が体の反対側に来るように放ります。キャッチ後、道具を置くまでは次の技を出しやすくなり、
  近くのグラスへ注ぐときは流れの向きが最大30度補正されます。
  補正が大きいほど、注いでいる手に強い振動が伝わります。

■ 困ったとき

・デスクトップで「こぼす」と出る　ボタンや Q を離し、グラスに近づいて、
  側面ではなく開口部に照準を合わせます。「注ぐ」に変わってから押し直します。
・VR で瓶から何も出ない　瓶を持ったまま Use で栓を開け、瓶の口が液面より低くなるまで傾けます。
・ストローで飲めない　下端が液に浸かっているか確認します。
・VRChat SDK メニューが出ない、またはインポート後にエラーが出る
  VCC の「Manage Project」で VRChat SDK - Worlds が入っているか確認します。
  Unity の「Window > General > Console」で最初の赤いエラーを開きます。
  UdonSharp のコンパイルエラーもここに表示されます。

■ 利用・配布に関するよくある質問

利用時は末尾のライセンスを選択し、その条件に従ってください。

・改変できますか？　できます。データ形式の変換は UVL ライセンスの範囲で行えます。
・ゲームや外部サービスで使えますか？
  購入者以外がアセットの一部を編集可能な状態で取得する手段を設けず、
  編集可能な状態での出力を規約で禁止する場合は使えます。
・拡張アセットを販売できますか？　原則として Udon プログラムを変更して販売することはお控えください。
  モデルを使った拡張アセットは、本モデル用であることを販売ページに明記し、
  元の販売ページへのリンクを目につく場所に掲載してください。
・改変したデータを友人に送れますか？　本アセットの購入者同士、
  または UVL ライセンスが認める範囲で送れます。
・製品の呼び方は？　「グルメビール」「グルメプレハブ」などとお呼びください。

アーリーアクセス版の仕様や価格は、内容の追加に伴い変更される場合があります。
購入時の価格と収録内容は冒頭の商品ページでご確認ください。


[EN] English guide

Irise Gourmet Prefabs lets visitors pour, mix and drink in a VRChat world.

■ Using the beer bottle and glass

Start with a beer bottle and an empty glass. Place one of each within reach of the player.

1. Open your world
   Open a Worlds project in VRChat Creator Companion (VCC). For a new project, use the Worlds
   template and open its included world scene. The Worlds SDK includes UdonSharp.
   VRChat setup guide　https://creators.vrchat.com/worlds/creating-your-first-world/

2. Import the package
   In Unity, choose Assets > Import Package > Custom Package… and select the IriseGourmetPrefabs
   .unitypackage you downloaded. Keep all items selected, click Import and wait for compilation to
   finish.

3. Place the bottle and glass
   In the Project window, open Assets/IriseGourmetPrefabs/Prefab. Drag the following two prefabs
   into the Hierarchy. Stand them upright on a table near the spawn point where players can reach
   them, then save the scene.

   Bottle   Bottles/BottleBeerNama.prefab
   Glass    Glasses/GlassBeerMug.prefab

   If your 1.0.0 package has a different layout, choose these from the same Prefab folder.
   Bottle   BottleBeerNama.prefab
   Glass    DefaultCups/DefaultCocktail.prefab

4. Pour and take a sip
   Select Windows as the build target and open VRChat SDK > Show Control Panel.
   In the Builder tab, click Build & Test to enter your world.

   Desktop
   • Left-click to pick up the bottle, then release the button.
   • Aim at the opening of the glass. Hold left-click to pour, or hold Q if the prompt says
     “Hold Q” to pour. Release to stop.
   • Right-click to put the bottle down, pick up the glass and left-click again to take a sip.

   VR (PC VR or standalone Quest)
   • Pick up the bottle and press Use (usually the trigger) to open it.
   • Bring the mouth of the bottle above the glass, tilt to pour and straighten it to stop.
   • Bring the rim of the glass to your mouth and tilt it toward you to drink.

   Look at the liquid level in the glass. It should rise as you pour and fall when you drink. When
   publishing for standalone Quest, also build the Android version and repeat the check on the
   headset. Check that the liquid surface appears in both eyes.

■ Add to your world

These paths start at Assets/IriseGourmetPrefabs/Prefab. The selection and folder layout vary by
version.

• Furnish a bar or café. Sets/ contains SetBar, SetCafe, SetParty, SetIzakaya, SetHome and
   SetGathering. You can also place just the individual glasses and bottles you want.
• Choose vessels and drinks. Glasses/ contains glasses and mugs, Pitchers/ includes milk and
   juice, and Bottles/ and Cans/ hold bottled and canned drinks.
• Add tools and garnishes. Look in Ice/ for ice and tongs, BarTools/ for jiggers, bar spoons,
   straws and shakers, and Fruits/Trays/ for fruit garnishes.
• Look up a recipe. Place Extras/RecipeBook.prefab. On desktop, position the book where you can
   read it, put it down, then select a cocktail by name or ingredient on the left page. The right
   page shows the amounts and method.
• Set up a champagne tower. Place Glasses/ChampagneTower.prefab. To choose the number of tiers,
  open Irise > World Placement > Champagne Tower. Select a source glass, set the tier count
  and click Place Tower in Scene.

For English editor menus, open Irise > ワールド配置 > プレハブを配置 (World Placement > Place Prefabs).
Choose English from the Language menu at the top right of the window.

■ Use the bar tools

Beer taps and cans
  BeerTap and BeerBarrelTap in Dispensers/ are fixed in place. Put a glass under the spout and use
  Interact on the tap to pour. Drop a used can into a bin from Extras/ to refill it and return it
  to its starting position.

Ice and tongs
  Ice/IceBucketRound.prefab holds 13 ice spheres, each 5.8 cm across. Use a wide glass to see the
  ice float.
  In VR, touch the tips of the tongs to the ice and press Use to pick it up. Move the ice inside
  the glass and press Use again to release it. On desktop, hold the tongs, aim at the ice and
  click, then aim at the glass and click. Ice moves with the glass and gradually melts in drinks
  warmer than 4 °C, cooling the drink. When the glass respawns, the ice returns to its bucket.

Bar spoon and straw
  In VR, place the tip of the spoon against the inside wall of the glass and trace small circles to
  mix the layers. On desktop, aim the spoon at the opening and hold left-click to stir. When “E to
  taste” appears, press E to sample the drink.
  To drink through a straw, release it with the lower end in the liquid, then bring your mouth to
  the top. The glass can stay upright.

Shaker
  BarTools/Shaker.prefab is a two-piece shaker. In VR, turn the lid upside down and release it at
  the mouth of the tin. Shake once it snaps shut. To pour, hold one piece in each hand and pull
  them apart. On desktop, hold the tin with the lid within reach. When prompted, press E to open or
  close it and hold Q to shake it while closed.

Flair tricks (VR)
  Toss a bottle or shaker gently upward and catch it as it returns. Twist your wrist as you release
  it to add spin. To pass it to your other hand, toss it high or aim so the top of the arc crosses
  your body. After the catch, tricks are easier to repeat until you set the item down. A pour
  toward a nearby glass can turn by up to 30 degrees to reach the opening. A larger correction
  gives stronger vibration in the pouring hand.

■ Troubleshooting

• The desktop prompt says “spill”. Release the button or Q, move closer and aim at the opening
   of the glass. Press again once the prompt changes to “pour”.
• Nothing comes out of the bottle in VR. Press Use to open the bottle, then tilt it until
  the mouth is below the liquid level.
• The straw is in the glass but you cannot drink. Check that the lower end reaches the liquid.
• The VRChat SDK menu is missing or import produced errors. Open Manage Project in VCC and check
   for VRChat SDK - Worlds. In Unity, open Window > General > Console and read the first red error.
   The Console also reports UdonSharp compilation errors.

■ Questions about use and distribution

Choose a license from the terms below and follow its conditions.

• May I modify the assets? Yes. You may convert the data format within the scope of the UVL
   license.
• May I use the assets in a game or upload them to a service? Yes, provided that non-purchasers
   have no way to obtain any part of the assets in editable form and the terms prohibit exporting
   them in editable form.
• May I sell an expansion? As a general rule, please refrain from selling modified Udon programs.
   For a model expansion, clearly identify it as an expansion for this model on the sales page and
   include a prominent link to the original product page.
• May I send modified data to a friend? You may share it with another purchaser of this asset, or
   as permitted by the UVL license.
• What can I call the product? “Gourmet Beer” and “Gourmet Prefabs” are both fine.

Features and pricing may change as content is added during early access. See the product page at
the top for the price and contents of the version you are purchasing.


◆ライセンス / License

カクテルのレシピデータ（CocktailRecipes.json）と、それを使って作成した名前札などのデータにも、本体と同じライセンスが適用されます。
The same license you choose for Irise Gourmet Prefabs also applies to the cocktail recipe database (CocktailRecipes.json) and data generated from it, such as cocktail name plates.

本モデルはUVLライセンスおよび特別許諾事項の2つのライセンスで公開されています。 このモデルを使用する際には利用者がライセンスを選択して使用できます。

Read Me およびそのリソースファイル（動画、画像）は素材ではありません。改変、配布などしないでください。

This model is published under two licenses, the UVL license and the Special License Agreement. When using this model, the user can select and use the license.

Read Me and its resource files (videos, images) are not material. Please don't modify or distribute it.

UVLライセンス (UVL License)
【利用規約】

本モデルはUVライセンスで公開されています。 本モデルでは基礎条項に加え、個別条項をもとに以下の行為を許可します。

・個人の商用利用の許可 ・法人の利用の許可 ・二次的著作物の配布の許可 ・配布、販売時のデータ流用の許可 ・成人向け表現（性的表現）の許可 ・成人向け表現（暴力表現）の許可

本データは以下の特記事項があります。

ここに特記事項を記入してください

規約全文は下記URLを参照してください。

https://uv-license.com/ja/license?utf8=%E2%9C%93&pcu=true&ccu=true&ddw=true&dmd=true&seu=true&veu=true&remarks=true

【Terms of Use】

This model is released under UV license. This model allows the following actions based on Individual terms in addition to the Basic Terms.

・Personal Commercial Use ・Corporate Commercial Use ・Distribution of Derivative Works ・Diversion of Model Data ・For Adults, Sexual Expressions Use ・For Adults, Violence Expressions Use

This data has the following special notes.

Remarks

For the full text of the rules, please refer to the following URL.

https://uv-license.com/en/license?utf8=%E2%9C%93&pcu=true&ccu=true&ddw=true&dmd=true&seu=true&veu=true&remarks=true

LicenceImage

特別許諾事項 (Special license terms)
用語の定義 (Definition of terms)
本モデル：本規約の対象となる3Dモデル及び当該3Dモデルに関するアセットを指す。
本著作権者：本モデル等に関する著作権を有する者を指す。
アセット：コンピュータ上で利用可能な3Dモデル、やテクスチャ、アニメーション等のデジタルデータを指す。
本モデルの購入者：著作権者および著作権者が委託したサービスからアセットを購入した者を指す。または著作権者および著作権者が委託したサービスからアセットを贈与されたもの者を指す。

This Model: The 3D Model and the assets related to the 3D Model that are subject to these Terms.

Copyright Holder: The person who holds the copyright to the Model.
Assets: Refers to digital data such as 3D models, textures, and animations that are available on a computer.
Purchaser of this model: refers to the copyright holder and the person who purchased the asset from the service commissioned by the copyright holder. Or the copyright holder and those who have been gifted assets from a service commissioned by the copyright holder.
特別許諾 (Special permission)
本モデルの購入者は購入やダウンロードによって得た本モデル等の利用の方法が、本著作権者が現在又は将来得ることができたとみなされる利益を阻害する行為又は本著作権者による本モデル等の配布、更新、公開停止等を阻害する行為である場合、当該行為を禁止するものとする。また、利用者は、利用者を介して本モデル等やその二次創作物を得た第三者にも当該行為を行わせないこととする。
本モデルの購入者は他の本モデルの購入者に対してのみ本モデルのアセットを含むデジタルデータを送信してもよい。その際は有償、無償にかかわらず送信してよい。
本モデルの購入者は後述(1)の条件の下でのみ本モデルの頂点データ、線データ、面データ、ボーンデータを素材として作成したデジタルデータを販売、配布してもよい。
(1) 販売、配布サイトにおいて本モデル用の拡張機能であるということを明記して、本モデルの販売が行われているサイトへのリンクを目につくところに掲載する。
本モデルの購入者は後述(2)の条件の下でのみ本モデルのアセットを含むデジタルデータを販売、配布してもよい。
(2) 本モデルの購入者でないものが編集可能な状態でアセットの一部を入手できる手段を用意しないこと、規約によって編集可能な状態で出力することを禁止すること。
本モデルの購入者が特別許諾事項に違反した場合、あらゆる利用許諾は自動的に終了し、本著作権者はいつでも当該本モデル等及び二次創作物の利用を停止・削除させることができるものとする。

The purchaser of the Model shall be prohibited from using the Model, etc. obtained through purchase or download if the method of use of the Model, etc. is an act that interferes with the current or future benefits deemed to be obtained by the Copyright Holder, or an act that interferes with the distribution, updating, or suspension of publication of the Model, etc. by the Copyright Holder. In addition, the User shall not allow any third party who obtained the Model, etc. or derivative works thereof through the User to perform such acts. Translated with www.DeepL.com/Translator (free version)

The purchaser of this model may send digital data containing assets of this model only to other purchasers of this model. In this case, you may send it whether it is paid or not.
The purchaser of this model may sell and distribute digital data made from vertex data, line data, surface data, and bone data of this model as materials only under the conditions described below (1).
(1) On the sales and distribution site, clearly state that the expantion is for this model, and post a noticeable link to the site where this model is being sold.
The purchaser of this model may sell and distribute the digital data containing the assets of this model only under the conditions described in (2) below.
(2) Not to provide a means for non-purchasers of this model to obtain a portion of the asset in an editable state, and to prohibit the output of the asset in an editable state by agreement.
If the purchaser of this model violates the special license agreement, any license will be automatically terminated, and the copyright holder may have the use of the model and derivative works suspended or deleted at any time.
