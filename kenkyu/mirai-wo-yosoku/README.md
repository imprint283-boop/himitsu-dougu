[図鑑の研究「これから起きる事を、計算で予想する」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-mirai-wo-yosoku>)

# これから起きる事を、計算で予想する

## この研究に関わる問い

### [同じ出発点へ戻れる？](<#toi-bunki-to-makimodoshi-same-starting-point>)

#### あなたなら何を試せるか

- **資料を読んで試す**　見本の入力と日ごとの記録を読み、再実行のために必要な設定と選択の欄を抜き出してみてください。
- **コードや装置を動かして試す**　設定・乱数の出発番号・選択列を固定して30日分を二度動かし、違う行が出たら最初の日を残してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/27>)

### [未来の予想を外れ方まで見せられるか](<#toi-mirai-wo-yosoku-forecast-errors>)

#### あなたなら何を試せるか

- **資料を読んで試す**　公開予報で発表日と対象日時を見分け、観測値と並べられる一組の資料を探してみてください。
- **コードや装置を動かして試す**　同じ場所と時間の1日前・3日前の予報を各10日分取り出し、観測との差を同じ目盛りに描いてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/54>)

### [写真と計算の絵が見分けられるか](<#toi-mirai-wo-yosoku-photos-versus-simulations>)

#### あなたなら何を試せるか

- **資料を読んで試す**　写真と計算の絵を見本の説明から選び、どこまで分かるかを示す短い表示文を考えてみてください。
- **コードや装置を動かして試す**　観測・計算・資料無しを各5件そろえ、種類の表示を出す場合と隠す場合の正答数を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/52>)

### [住人の決め方を替えても結論は残る？](<#toi-mirai-wo-yosoku-replace-agent-rules>)

#### あなたなら何を試せるか

- **資料を読んで試す**　図書館の貸出の想定を読み、人気の本へ希望が集まった時に待ちが増えそうな人を書いてみてください。
- **コードや装置を動かして試す**　人気の本へ希望が集まる場合と均等な場合を同じ模型で走らせ、待ちの差が逆向きになる条件を探してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/29>)

### [一つの変更だけを比べられる？](<#toi-mirai-wo-yosoku-single-change>)

#### あなたなら何を試せるか

- **資料を読んで試す**　貸出期間の異なる二つの入力表を読み、期間以外に違う箇所がないか印を付けてみてください。
- **コードや装置を動かして試す**　同じ入力の30組以上で貸出期間だけを3日と6日に変え、待ち人数の差を出してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/28>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E3%81%93%E3%82%8C%E3%81%8B%E3%82%89%E8%B5%B7%E3%81%8D%E3%82%8B%E4%BA%8B%E3%82%92%E3%80%81%E8%A8%88%E7%AE%97%E3%81%A7%E4%BA%88%E6%83%B3%E3%81%99%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E3%81%93%E3%82%8C%E3%81%8B%E3%82%89%E8%B5%B7%E3%81%8D%E3%82%8B%E4%BA%8B%E3%82%92%E3%80%81%E8%A8%88%E7%AE%97%E3%81%A7%E4%BA%88%E6%83%B3%E3%81%99%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E3%81%93%E3%82%8C%E3%81%8B%E3%82%89%E8%B5%B7%E3%81%8D%E3%82%8B%E4%BA%8B%E3%82%92%E3%80%81%E8%A8%88%E7%AE%97%E3%81%A7%E4%BA%88%E6%83%B3%E3%81%99%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/mirai-wo-yosoku/>)

## 何を解く研究か

今の様子と条件から、先の変化を計算する

今の様子から、この先に何が起きそうかを計算します。今の観測結果や、決めておいたルールを使います。始まりの状態を少しずつ変え、結果がどれくらい違うかも調べます。

調べた日　2026年12月7日

## 今どこまで来た？

天気の予報では、出発時の状態を変えて、この先に起こりうることを計算します。AIFS ENS v1（違う出発点から複数の天気予報を計算する仕組み）では、運用開始時に基準1通りを計算しました。初期条件（出発するときの設定）を変えた50通りも計算しました。計算したのは、最長15日先までです。

## 問いの測り方と条件

<a name="toi-bunki-to-makimodoshi-same-starting-point"></a>

### 同じ出発点へ戻れる？

巻き戻したあとで何が変わったかを見て、決まりのどこを変えたために差が出たかを調べます。

- 越えたと言える線　設定、乱数の出発番号、選択列（選んだ答えの並び）をそろえます。30日ぶんを2回動かします。日ごとの記録が一致したら、出来たと言えます。
- 向いている人　プログラムを書ける人

- [もしもボックスの研究室](<../../dougu/moshimo-box/README.md#toi-bunki-to-makimodoshi-same-starting-point>)
- 関連する研究　[同じ場面から、別の選び方をやり直す](<../../kenkyu/bunki-to-makimodoshi/README.md>)

<a name="toi-mirai-wo-yosoku-forecast-errors"></a>

### 未来の予想を外れ方まで見せられるか

当たった予想だけを選ぶと、外れ方が分かりません。予報が何日先になると外れ方が変わるかを見ます。

- 越えたと言える線　一つの公開予報を選び、同じ場所と対象時刻について比べます。1日前と3日前に公表された予想を記録します。どちらの予想も、観測値との誤差を各10日分示します。
- 向いている人　予報や観測を調べる人

- [タイムマシンの研究室](<../../dougu/time-machine/README.md#toi-mirai-wo-yosoku-forecast-errors>)

<a name="toi-mirai-wo-yosoku-photos-versus-simulations"></a>

### 写真と計算の絵が見分けられるか

再現した絵の画質と、その絵と証拠になる資料を見分けやすいかは、別々に確かめます。

- 越えたと言える線　観測記録、計算で作った絵、資料がない例を各5件用意します。種類を示す表示を付けた場合と付けない場合で、正答数を残します。
- 向いている人　表示を作る人と、見て試す人

- [タイムマシンの研究室](<../../dougu/time-machine/README.md#toi-mirai-wo-yosoku-photos-versus-simulations>)
- 関連する研究　[昔の記録を探す](<../../kenkyu/mukashi-no-kiroku/README.md>)

<a name="toi-mirai-wo-yosoku-replace-agent-rules"></a>

### 住人の決め方を替えても結論は残る？

どんな仮定があるから、その結論が成り立つのかを調べます。

- 越えたと言える線　人気の本に希望が集中する場合と、均等になる場合を比べます。それぞれで、差の向きと大きさを図にします。差の向きが逆になる条件を示せたら、出来たと言えます。
- 向いている人　技術者

- [もしもボックスの研究室](<../../dougu/moshimo-box/README.md#toi-mirai-wo-yosoku-replace-agent-rules>)

<a name="toi-mirai-wo-yosoku-single-change"></a>

### 一つの変更だけを比べられる？

変えるつもりのなかった所まで変わっていないかを見つけます。一回だけ起きた偶然も見分けます。

- 越えたと言える線　貸出期間の違いを比べます。期間は3日と6日です。それ以外の入力が同じだと、入力の差分（変わった箇所の記録）で示します。30組以上で待ち人数の差を出せたら、出来たと言えます。
- 向いている人　プログラムを書ける人

- [もしもボックスの研究室](<../../dougu/moshimo-box/README.md#toi-mirai-wo-yosoku-single-change>)

## いちばん進んだ仕組み

### NetLogo・Wolf Sheep Predation

1997年 · ノースウェスタン大学 CCL

動物それぞれの動きから、群れ全体がどう変わるかを調べる模型です。これは、ノースウェスタン大学 CCL（模型を使った学びを研究するセンター）の1997年のモデルです。草の生え直しを計算に入れるかどうかで、モデルは2種類あります。個体ごとの移動、捕食（ほかの動物を食べること）、繁殖から、群れの変化を計算します。BehaviorSpace は、条件を替えて計算を繰り返せる機能です。乱数（でたらめに見える数の並び）の出発番号をそろえることもできます。

- [モデルと実行リンク](<https://ccl.northwestern.edu/netlogo/models/WolfSheepPredation>)
- [繰り返し測定の手引き](<https://docs.netlogo.org/behaviorspace.html>)

### En-ROADS

2026年 · Climate Interactive・Ventana Systems・UML Climate Change Initiative・MIT Sloan

対策を変えると、世界全体がどう変わるかを計算する模型です。技術資料は2026年11月に更新されました。資料には Climate Interactive と Ventana Systems の名前が並びます。UML Climate Change Initiative（マサチューセッツ大学ローウェル校の気候研究の取り組み）も名を連ねています。ほかに、MIT Sloan（米国の経営大学院）の名前があります。操作ガイドには、対策を動かすつまみが19個あります。人口、資本（経済活動に使う資金や設備など）、炭素などの増減をつないで計算します。世界全体をまとめた模型なので、市町村の判断には別の材料が要ります。

- [式・前提・評価資料](<https://docs.climateinteractive.org/projects/en-roads-reference-guide/en/latest/>)
- [19個のつまみ](<https://docs.climateinteractive.org/projects/en-roads/en/latest/guide/tutorial.html>)
- [変換ツール SDEverywhere](<https://github.com/climateinteractive/SDEverywhere>)

### CESM2 Large Ensemble

2021年 · NSF NCAR・IBS Center for Climate Physics

地球の気候を何通りも計算する研究計画です。地球の気候が、海と大気の出発状態によってどれくらい変わるかを調べられます。この計画には、NSF NCAR（米国の大気研究センター）が参加しました。IBS Center for Climate Physics（気候を物理から調べる研究センター）も参加しました。計画では、1850〜2100年を100通りで計算しました。どの計算も、CMIP6（各国の気候モデルを比べる国際計画）の過去条件を使います。将来条件には、どの計算も SSP3-7.0（将来の社会や温室効果ガスなどの変化を想定した条件）を使います。海と大気の初期状態（出発する時点の状態）は変えます。前半50通りと後半50通りでは、排出の扱いに違いがあります。違いがあるのは、1990〜2020年のバイオマス燃焼（植物などに由来する物を燃やすこと）による排出です。

- [実験設計とデータ入口](<https://www.cesm.ucar.edu/community-projects/lens2>)

### GraphCast

2023年 · Google DeepMind

大気が今どうなっているかを使って、これからの天気を予測する仕組みです。Google DeepMind が2023年に発表しました。計算に入れるのは、観測などから推定した現在と6時間前の大気の状態です。10日分の予測は、TPU v4（機械学習の計算を速める装置）1台で1分未満と報告しました。この結果から、どの地点でも、どの種類の予報でも当たるとは言えません。

- [モデルと評価](<https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/>)
- [コードとモデル](<https://github.com/google-deepmind/weathernext>)

### AIFS ENS v1

2025年 · ECMWF

出発時の設定を変え、先の大気がどうなるかを確率で見る予測の仕組みです。これは ECMWF（ヨーロッパ中期予報センター）が2025年に運用を始めた時の仕様です。初期条件を変える50通りと、基準の1通りを使います。格子間隔（計算する地点どうしの間隔）は約31 kmです。最長15日先まで計算します。従来の物理モデルのアンサンブル（条件を変えた複数の予測の組）では、格子間隔は9 kmと報告しています。

- [運用開始](<https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational>)
- [予報範囲と格子](<https://confluence.ecmwf.int/pages/viewpage.action?pageId=540954900>)

## データと物差し

### 使えるデータ

- **CESM2 Large Ensemble のデータ**　地球の気候を何通りも計算したデータを見られます。対象は1850〜2100年で、100通りの計算があります。海と大気の初期状態を変えています。前半50通りと後半50通りでは、1990〜2020年のバイオマス燃焼に由来する排出の扱いも違います。
  - [実験設計とデータ入口](<https://www.cesm.ucar.edu/community-projects/lens2>)
- **星の位置を時刻から計算する Stellarium Web**　場所と日時を選ぶと、そこから見える星空を計算できます。指定した過去の日時の見え方も、実際に観測した写真とは区別して扱います。
  - [Web 版の案内](<https://stellarium.com/products/>)

### どう測るか

- **乱数をそろえた複数回の比較**　比べるときは、出発点と偶然の起き方をそろえます。条件AとBで、初期状態と乱数の出発番号をそろえます。番号を替えて計算を繰り返します。各組の差の分布（どんな差がどれくらい出たか）を調べます。
  - [BehaviorSpace の乱数と反復](<https://docs.netlogo.org/behaviorspace.html>)
- **変えた決まりの数**　図鑑では、変えたい所だけが変わったかを確かめます。比べる二つの設定を保存します。指定した一項目だけ異なることを記録します。
- **借りられなかった割合**　図鑑では、本を借りたくても借りられなかった人がどれくらいいたかを調べます。一日ごとに、借りたい人数と借りられた人数を残します。平均と並べて、いちばん混んだ日の人数も出します。
- **いつ、どの予想が当たったか**　何をいつ予想して、どれだけ当たったかを調べます。予想を出した時刻と、予想が対象にした時刻を分けて記録します。何日先の予想かと、何を予想したかをそろえます。観測結果と照らし合わせて、誤差（実際との差）を調べます。
  - [GraphCast の評価条件](<https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/>)
  - [予報の時刻と出力の仕様](<https://confluence.ecmwf.int/pages/viewpage.action?pageId=540954900>)

## まだ解けていない壁

- 予想の当たりやすさを比べるには、何日先を予想したかと、何を予想したかをそろえます。予報期間や対象が違う予測の精度は、直接は比べられません。
- 模型で決まりを変えると、どんな結果になるかを計算できます。その結果が、現実の小さな地域にも当てはまるかは分かりません。

## この研究が効く道具と機能

- [もしもボックス](<../../dougu/moshimo-box/README.md>)／世界の決まりを一つ変えられる　もしもボックスのように世界の決まりを一つ変えると、何が起きるかを調べます。草が生え直す条件などを一つずつ変えます。群れの数がどう変わるかを計算します。
- [もしもボックス](<../../dougu/moshimo-box/README.md>)／変えたせいで何が起きるか読める　もしもボックスで決まりを変えたせいで、どんな差が出るかを調べます。出発点をそろえ、設定だけを替えます。何回も計算し、結果がどのくらいの幅に収まるかを比べます。
- [タイムマシン](<../../dougu/time-machine/README.md>)／記録がない時代の様子を思いうかべられる　タイムマシンで見たい時代に記録がないとき、計算から何が分かるかを考えます。星の位置は計算で求められます。記録がなくて分からない出来事は、分けて考えます。
- [タイムマシン](<../../dougu/time-machine/README.md>)／未来にどうなるかを見通せる　タイムマシンで未来を見るように、この先の状態を今の観測から計算します。あとで観測と照らし合わせ、予測がどれくらい外れたかを測ります。
