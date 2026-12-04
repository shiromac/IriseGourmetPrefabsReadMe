# 始め方 (Getting Started)

ここでは、ワールドのプロジェクトに Irise Gourmet Prefabs を入れて、シーンに置くまでを説明します。

## 1. ワールドのプロジェクトを用意する (Prepare a World Project)

VRChat Creator Companion (VCC) で、ワールド用のプロジェクトを作ります。
VCC のワールド用プロジェクトには、VRChat SDK (Worlds) と UdonSharp が入っています。

!!! warning
    VRChat が対応している Unity のバージョンは、時期によって変わります。VCC が指定するバージョンを使ってください。
    Irise Gourmet Prefabs β1 は Unity 2022.3.22f1 で作っています。

## 2. α 版を削除する (Remove the Alpha Version)

α 版を入れたことがあるプロジェクトでは、先に α 版を削除します。
β1 は α 版と互換性がないため、β1 を α 版に上書きすると正しく動きません。

1. Unity の Project ウィンドウで `Assets/IriseGourmetPrefabs` フォルダを選びます。
2. 右クリックして「Delete」を選び、フォルダを削除します。
3. α 版のプレハブをシーンに置いていた場合は、シーンからも削除します。α 版のプレハブをもとに作ったプレハブ(Prefab Variant など)も動かなくなります。

!!! note
    削除する前に、プロジェクトのバックアップを取ってください。

## 3. パッケージをインポートする (Import the Package)

zip の中の `IriseGourmetPrefabs.unitypackage` をプロジェクトにインポートします。
Unity のメニューで「Assets > Import Package > Custom Package...」を選び、ファイルを開きます。

!!! warning
    パッケージをインポートする前に、必ず VRChat SDK (Worlds) と UdonSharp を入れてください。

## 4. 一式を置く (Place a Set)

`Assets/IriseGourmetPrefabs/Prefab/Sets` フォルダから、ワールドに合う一式を選んでシーンに置きます。
一式の奥の端をカウンターの奥か壁に合わせて置いてください。
どの一式を選ぶかは [ワールドに合う一式](sets.md) をご覧ください。

プレハブを一つずつ置きたい場合は、`Prefab` フォルダの中から選んで置きます。
フォルダの分け方は [内容物](contents.md) をご覧ください。

## 5. 試す (Try It)

Unity の Play ボタンを押すと、ClientSim でワールドを試せます。
グラスや瓶を持って傾けると、中身を注げます。
