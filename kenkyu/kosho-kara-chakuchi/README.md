[図鑑の研究「飛ぶ力を失っても降りる」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-kosho-kara-chakuchi>)

# 飛ぶ力を失っても降りる

## この研究に関わる問い

### [地面の目印が消えたらどう止めるか](<#toi-hiko-no-shisei-to-chakuchi-missing-ground-marks>)

#### あなたなら何を試せるか

- **資料を読んで試す**　地面の見本画像で位置合わせに使える模様を囲み、見当たらない画像でどんな誤りが起きそうか記してみてください。
- **コードや装置を動かして試す**　仮想機体で目印の多い地面と少ない地面を各10件試し、検知時間と着地速度、検知できなかった件を残してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/42>)

### [飛ぶ力を失ったとき、低い所でも落ちる速さをおさえられる？](<#toi-kosho-kara-chakuchi-low-altitude-power-loss>)

#### あなたなら何を試せるか

- **資料を読んで試す**　着地試験の図を読み、モーター1基停止と全動力喪失で記録する距離と下向きの速さを表にしてみてください。
- **コードや装置を動かして試す**　人を乗せない模型の地上2 mからの降下をまず計算で再現し、二つの故障で目印からの距離と着地速度を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/85>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E9%A3%9B%E3%81%B6%E5%8A%9B%E3%82%92%E5%A4%B1%E3%81%A3%E3%81%A6%E3%82%82%E9%99%8D%E3%82%8A%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E9%A3%9B%E3%81%B6%E5%8A%9B%E3%82%92%E5%A4%B1%E3%81%A3%E3%81%A6%E3%82%82%E9%99%8D%E3%82%8A%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E9%A3%9B%E3%81%B6%E5%8A%9B%E3%82%92%E5%A4%B1%E3%81%A3%E3%81%A6%E3%82%82%E9%99%8D%E3%82%8A%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/kosho-kara-chakuchi/>)

## 何を解く研究か

飛ぶ部分が止まったとき、落ちる速さをおさえて降りる

飛んでいる間に羽が止まったら、どうやって地面まで降りるかを調べます。残った羽を使える故障と、別の仕組みが要る故障を分けます。

調べた日　2026年12月8日

## 今どこまで来た？

小型の無人機では、羽を1つ失っても浮けた実験があります。着地までできるかは、残った力や、地面までの高さで変わります。

## 問いの測り方と条件

<a name="toi-hiko-no-shisei-to-chakuchi-missing-ground-marks"></a>

### 地面の目印が消えたらどう止めるか

位置の表示が出ていても、推定が外れていることがあります。

- 越えたと言える線　仮想機体で、目印が多い地面と少ない地面を比べます。異常の検知（異常に気づくこと）までの時間と着地速度を、地面ごとに10件ずつ示します。検知できなかった例も残します。
- 向いている人　画像処理や制御を調べる人

- [タケコプターの研究室](<../../dougu/takecopter/README.md#toi-hiko-no-shisei-to-chakuchi-missing-ground-marks>)
- 関連する研究　[空中で向きと位置を保つ](<../../kenkyu/hiko-no-shisei-to-chakuchi/README.md>)

<a name="toi-kosho-kara-chakuchi-low-altitude-power-loss"></a>

### 飛ぶ力を失ったとき、低い所でも落ちる速さをおさえられる？

残った羽で降りる仕組みと、羽がすべて止まっても働く仕組みを作ります。

- 越えたと言える線　図鑑の試作目標です。人を乗せない模型を使い、地上2 mで止まった状態から始めます。モーター1基が止まる場合と、飛ぶための動力をすべて失う場合を分けます。どちらも目印から1 m以内に着き、下向きの速さを毎秒1 m以下にします。人が安全に降りられるかは、別に確かめます。
- 向いている人　飛行制御、独立した電源、着地装置を作る人

- [タケコプターの研究室](<../../dougu/takecopter/README.md#toi-kosho-kara-chakuchi-low-altitude-power-loss>)

## いちばん進んだ仕組み

### 羽を失った機体で浮く研究

2015年 · ミュラーとダンドレア

屋内の無人機で、羽1つが働かない状態を調べました。機体は回りながら浮き、高さは目標から約0.8 mずれました。向かい合う羽2つを失った状態も、実物で調べました。

- [論文の屋内実験・図8と9](<https://hiperlab.berkeley.edu/wp-content/uploads/2018/05/2015_RelaxedHoverSolutionsForMulticoptersApplicationToAlgorithmicRedundancyAndNovelVehicles.pdf#page=16>)

### 電気で飛ぶ一人乗り機の故障への備え

2025年 · ジェットソン

メーカー仕様では、8基のうちモーター1基を失っても飛べます。機体用の落下傘も備えます。初回納入の発表は2025年です。

- [メーカーの装備と安全機能の説明](<https://jetson.com/jetson-one>)
- [2025年の納入の発表](<https://jetson.com/news/jetson-palmer-luckey>)

## データと物差し

### 使えるデータ

- **機体用の傘を使う高さの資料**　シーラスの訓練資料には、エンジンが止まったとき、機種ごとにどれくらいの高さで傘を開くかの目安があります。
  - [訓練資料のエンジン停止の節](<https://cirrusaircraft.com/wp-content/uploads/2014/12/CAPS_Syllabus_Pilot_Edition.pdf#page=8>)

### どう測るか

- **地面までにどれだけ減速できたか**　止まった部品と、その時の高さを記録します。着地点のずれや、地面に着くときの横と下に動く速さも調べます。

## まだ解けていない壁

- 全部の羽が止まると、残った羽で飛ぶ方法は使えません。
- 低い所では、別の仕組みが働き始めてから減速するまでの時間が短くなります。

## この研究が効く道具と機能

- [タケコプター](<../../dougu/takecopter/README.md>)／何かがこわれても、安全に降りる　頭の羽が止まった後に、落ちる速さをおさえる仕組みに使います。
