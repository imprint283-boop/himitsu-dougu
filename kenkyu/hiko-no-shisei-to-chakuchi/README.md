[図鑑の研究「空中で向きと位置を保つ」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-hiko-no-shisei-to-chakuchi>)

# 空中で向きと位置を保つ

## この研究に関わる問い

### [地面の目印が消えたらどう止めるか](<#toi-hiko-no-shisei-to-chakuchi-missing-ground-marks>)

#### あなたなら何を試せるか

- **資料を読んで試す**　地面の見本画像で位置合わせに使える模様を囲み、見当たらない画像でどんな誤りが起きそうか記してみてください。
- **コードや装置を動かして試す**　仮想機体で目印の多い地面と少ない地面を各10件試し、検知時間と着地速度、検知できなかった件を残してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/42>)

### [どこに重さを置くと傾きやすいか](<#toi-hiko-no-shisei-to-chakuchi-offset-weight>)

#### あなたなら何を試せるか

- **資料を読んで試す**　紙の模型の図で左右の重りの位置と支点を印にし、外へずらしたときにどちらに傾くか予想してみてください。
- **コードや装置を動かして試す**　厚紙に重りを左右同じ位置に置いたときと片方を外へずらしたときを左右それぞれ3回比べ、傾いた方向を記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/38>)

### [体の揺れをおさえ、同じ場所で向きを変えられる？](<#toi-hiko-no-shisei-to-chakuchi-recover-and-turn>)

#### あなたなら何を試せるか

- **資料を読んで試す**　姿勢制御の図に、10度傾ける始点、50 cmの範囲、90度向き直った後の10秒を描き込んでみてください。
- **コードや装置を動かして試す**　羽の出す力に上限を設けた模型を計算で傾け、位置復帰から旋回後の保持までの軌跡を出してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/72>)

### [重心がずれたとき、姿勢を保てるか](<#toi-hiko-no-shisei-to-chakuchi-shifted-centre>)

#### あなたなら何を試せるか

- **資料を読んで試す**　姿勢の時系列の図に最大傾きと復帰時刻の読み取り位置を印で示し、戻らなかったとする基準も書いてみてください。
- **コードや装置を動かして試す**　仮想機体の重心を左右に3段階変え、各5回の最大傾きと復帰時間を戻らない回も含めて記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/40>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E7%A9%BA%E4%B8%AD%E3%81%A7%E3%81%8B%E3%81%9F%E3%82%80%E3%81%8B%E3%81%9A%E3%80%81%E5%AE%89%E5%85%A8%E3%81%AB%E9%99%8D%E3%82%8A%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E7%A9%BA%E4%B8%AD%E3%81%A7%E5%90%91%E3%81%8D%E3%81%A8%E4%BD%8D%E7%BD%AE%E3%82%92%E4%BF%9D%E3%81%A4%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E7%A9%BA%E4%B8%AD%E3%81%A7%E5%90%91%E3%81%8D%E3%81%A8%E4%BD%8D%E7%BD%AE%E3%82%92%E4%BF%9D%E3%81%A4%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/hiko-no-shisei-to-chakuchi/>)

## 何を解く研究か

かたむきと位置を測って、向きと場所を元に戻す

機体が傾いたり、風で流されたりしても、目指す向きと場所に戻れるようにします。傾きや位置を測り、羽に配る力を変えます。

調べた日　2026年12月7日

## 今どこまで来た？

小型機は、傾きや向きを何度も調べて飛び方を直せます。速く飛ぶ無人機 Swift では、飛び方を直す指示を1秒に100回出しました。

## 問いの測り方と条件

<a name="toi-hiko-no-shisei-to-chakuchi-missing-ground-marks"></a>

### 地面の目印が消えたらどう止めるか

位置の表示が出ていても、推定が外れていることがあります。

- 越えたと言える線　仮想機体で、目印が多い地面と少ない地面を比べます。異常の検知（異常に気づくこと）までの時間と着地速度を、地面ごとに10件ずつ示します。検知できなかった例も残します。
- 向いている人　画像処理や制御を調べる人

- [タケコプターの研究室](<../../dougu/takecopter/README.md#toi-hiko-no-shisei-to-chakuchi-missing-ground-marks>)
- 関連する研究　[飛ぶ力を失っても降りる](<../../kenkyu/kosho-kara-chakuchi/README.md>)

<a name="toi-hiko-no-shisei-to-chakuchi-offset-weight"></a>

### どこに重さを置くと傾きやすいか

機体を押す推力が生まれる位置と、体や荷物の重さがかかる位置を、模型で見比べます。

- 越えたと言える線　紙の左右で同じ位置に重さを置いた場合と、片方を外へずらした場合を比べます。左右それぞれで3回試し、目印と傾いた向きを表に残します。
- 向いている人　だれでも。厚紙と消しゴムで試せます。

- [タケコプターの研究室](<../../dougu/takecopter/README.md#toi-hiko-no-shisei-to-chakuchi-offset-weight>)

<a name="toi-hiko-no-shisei-to-chakuchi-recover-and-turn"></a>

### 体の揺れをおさえ、同じ場所で向きを変えられる？

頭の装置と体の動きを見ながら、羽の力の向きと、体を回す力を別々に調節する仕組みを作ります。

- 越えたと言える線　図鑑の試作目標です。頭の装置と30 kgの人形を計算で再現し、体を横に10度傾けて手を離した状態から始めます。体の位置を目印の50 cm以内に戻します。その範囲を保ったまま90度向き直り、その向きで10秒とどまります。計算には羽が出せる力の上限も入れます。
- 向いている人　機体の動きと、飛び方を直すソフトを作る人

- [タケコプターの研究室](<../../dougu/takecopter/README.md#toi-hiko-no-shisei-to-chakuchi-recover-and-turn>)

<a name="toi-hiko-no-shisei-to-chakuchi-shifted-centre"></a>

### 重心がずれたとき、姿勢を保てるか

重心が設計値どおりのときにしか飛べない機体では、荷物を変えると使えません。

- 越えたと言える線　仮想機体で、重心の左右の位置を3段階変えます。最も大きい傾きと、元の姿勢に戻るまでの復帰時間を、同じ条件で各5回記録します。元の姿勢に戻せない設定も書きます。
- 向いている人　シミュレーターを使える人

- [タケコプターの研究室](<../../dougu/takecopter/README.md#toi-hiko-no-shisei-to-chakuchi-shifted-centre>)

## いちばん進んだ仕組み

### Swift

2023年 · University of Zurich・Intel Labs

速く飛ぶ機体の動きを制御する仕組みです。機体は位置を見直しながら、進み方を変えます。University of Zurich と Intel Labs は、2023年に機体上のセンサーで位置を推定しました。制御方針は100 Hzで更新しました。7つの門がある実コースで、人の選手3人と競いました。勝ったのはこのコースで、風のある初めての場所でも勝てるかは、この結果からは分かりません。

- [論文と制御の図](<https://rpg.ifi.uzh.ch/docs/Nature23_Kaufmann.pdf#page=1>)
- [計測データと解析コード](<https://zenodo.org/records/7955278>)

### つり荷の揺れを機体から読む無人機

2023年 · デ・アンジェリスとジュリエッティ（ボローニャ大学）

2023年の論文では、屋外で荷物をつるした小型機を飛ばしました。毎秒100回計算し、荷物の揺れを見積もって角度計と比べました。

- [論文の屋外実験・図17〜21](<https://www.mdpi.com/2504-446X/7/11/654>)

### DJI Neo 2

2025年 · DJI

空中にとどまったときのずれが、位置の測り方で変わる小型無人機です。DJI が2025年に示した小型無人機には、カメラ、前方の LiDAR（光の反射から距離を測るセンサー）、下向きの赤外線センサーがあります。視覚測位（カメラの映像を使って位置を求める方法）での横方向のずれは、仕様で±0.3 mです。衛星測位（衛星からの信号で位置を求める方法）では±1.5 mです。いずれもホバリング（空中の同じ場所にとどまること）の仕様です。人が乗った場合の値は、この仕様からは分かりません。

- [装置と発売の発表](<https://www.dji.com/no/media-center/announcements/dji-release-neo-2>)
- [位置精度の仕様](<https://www.dji.com/se/neo-2/specs?set_region=SE>)

### Ingenuity の最後の飛行

2024年 · NASA JPL・AeroVironment

地面の目印を見失うと、着地するころに横への動きが残る場合があります。NASA JPL（米国のジェット推進研究所）と AeroVironment は、2024年に72回目の飛行を調査しました。離陸から約20秒後には、地上の画像から目印を十分に追えなくなりました。横方向の速さが残ったまま斜面に当たったという説明が有力です。調査は原因を一つに断定していません。

- [事故調査の経過](<https://www.nasa.gov/missions/mars-2020-perseverance/ingenuity-helicopter/nasa-performs-first-aircraft-accident-investigation-on-another-world/>)

### 地上に目印が少ない砂丘での試験

2025年 · NASA JPL

目印が少ない地面で、自分の位置をどこまで見失わずに飛べるかを調べた試験があります。NASA JPL は2025年に、米国の砂丘などで研究用のドローン3機を使った試験を発表しました。次の火星機に向けて、目印の乏しい地面で位置推定を試しました。火星で確実に降りられるかは、砂丘での試験だけでは分かりません。

- [試験の場所と目的](<https://www.nasa.gov/solar-system/planets/mars/nasa-tests-drones-in-death-valley-preps-for-martian-sands-and-skies/>)

### 傾きと位置を別々に直す小型機（Crazyflie）

2025年 · ビットクレイズ

標準の制御では、傾きと向きの計算は毎秒500回です。位置と速さは毎秒100回です。公開した制御の説明書とコードで確認できます。傾きと位置を別々の速さで直す、小型機の制御です。

- [傾きと位置の制御の説明書](<https://www.bitcraze.io/documentation/repository/crazyflie-firmware/master/functional-areas/sensor-to-control/controllers/>)
- [ビットクレイズの公開コード 2025.02](<https://github.com/bitcraze/crazyflie-firmware/blob/2025.02/src/modules/src/controller/controller_pid.c>)

## データと物差し

### 使えるデータ

- **Swift の計測データと解析コード**　実際のコースで人と機体の飛行を比べたときの記録を使えます。結果を調べるために使った解析コードもあります。
  - [データの配布](<https://zenodo.org/records/7955278>)

### どう測るか

- **同じ場所にいるときのずれ**　空中で止まるときは、上下と横のずれを分けて記録します。DJI の仕様では、カメラなどによる位置推定と衛星測位の数値を別々に示しています。数値を記録するときは、重量やガード（羽の周りを覆う保護部品）の条件も添えます。
  - [位置精度と飛行条件](<https://www.dji.com/se/neo-2/specs?set_region=SE>)
- **姿勢を戻す時間**　図鑑では、重さが片側に寄ったとき、機体がどれだけ傾くかを見ます。最も大きい傾きと、基準の傾きに戻るまでの秒数を、計算上の結果として記録します。

## まだ解けていない壁

- 地上の目印が少ないと、空中で位置を見失う場合があります。
- 飛ぶ装置の下で人が動くと、重さがかかる位置が変わります。その揺れも含めて直す必要があります。

## この研究が効く道具と機能

- [タケコプター](<../../dougu/takecopter/README.md>)／空中で止まり、向きを変える　頭の装置に体がつながった状態で、揺れをおさえ、位置と向きを保つことに役立ちます。
