# すぐに使い始めましょう
ここではVRChatのワールドでIrise Gourmet Prefabsを使用する方法について説明します
一般的なワールド制作と変わらない所については説明を省略しますので詳しい方法については適宜[googleなどの検索サイトで検索](https://www.google.com/search?q=vrchat+%E3%83%AF%E3%83%BC%E3%83%AB%E3%83%89+%E3%82%A2%E3%83%83%E3%83%97%E3%83%AD%E3%83%BC%E3%83%89)してください

## プロジェクトを作成する
まず、VRChat Creator Companion（VCC）を起動してワールド用の新しいProjectを作成します
VCCのワールド用プロジェクトにはVRChat SDK（Worlds）とUdonSharpが入っています

!!! warning
    VRChatが対応しているUnityのバージョンはその時々によって変わりますので、VCCが指定するバージョンを使用してください
    Irise Gourmet Prefabs β1はUnity 2022.3.22f1で作成しています

## α版を削除する
α版をインポートしたことがあるプロジェクトでは先にα版を削除します
β1はα版と互換性がありませんので、α版に上書きすると正しく動作しません

1. UnityのProjectウィンドウでAssets/IriseGourmetPrefabsフォルダを選択
2. 右クリックして「Delete」を選択し、フォルダを削除
3. α版のプレハブをシーンに設置していた場合はシーンからも削除。α版のプレハブを基に作成したプレハブ（Prefab Variantなど）も動作しなくなります

!!! warning
    削除する前にプロジェクトのバックアップを忘れずにしてください

## UnityPackageをインポート
zipの中のIriseGourmetPrefabs.unitypackageをインポートします
Unityのメニューから「Assets > Import Package > Custom Package...」を選択してファイルを開きます

!!! warning
    インポートする前に必ずVRChat SDK（Worlds）とUdonSharpを入れておいてください

## セットプレハブをシーンに追加する
Assets/IriseGourmetPrefabs/Prefab/Setsフォルダに入っているセットプレハブの中からワールドに合うものをシーンに追加します
セットプレハブの奥の端をカウンターの奥か壁に合わせて設置してください
どのセットプレハブを選ぶかは[セットプレハブ](sets.md)をご覧ください

プレハブを一つずつ設置したい場合はPrefabフォルダの中から好きなものを選んでください
フォルダの内容は[内容物](contents.md)をご覧ください

## Playボタンで試す
ここまでくれば何も設定せずにワールドを試すことができます。
UnityのPlayボタンを押すとClientSimでワールドが動きます。グラスや瓶を持って傾けると中身を注ぐことができます。
飲み物をお楽しみください。
