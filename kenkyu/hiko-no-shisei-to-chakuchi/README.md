図鑑の頁：研究『空中でかたむかず、安全に降りる』

# 空中でかたむかず、安全に降りる

かたむきと位置を測って、まっすぐに保ち、地面まで下ろす

調べた日　2026年12月7日

## 何を解く研究か

飛んでいる間、傾いても姿勢を戻し、必要な場所に降りられるかを調べます。機体は空中で傾きや位置を測り、力の配り方を変えて姿勢や向きを直します。地面の目印が消えたり部品に異常が起きたりしたときは、どこにどう降りられるかも調べます。

## 今どこまで来た？

飛び方を素早く調整できた例と、地面の目印を追えなくなった例があります。Swift は制御方針（どのように飛び方を直すかという指示）を100 Hz（一秒に百回）で更新しました。Ingenuity の最後の飛行では、離陸から約20秒後には地上の目印を十分に追えなかったと報告されています。

## いちばん進んだ仕組み

### Swift

2023年 · University of Zurich・Intel Labs

速く飛ぶ機体の動きを制御する仕組みです。機体は位置を見直しながら、進み方を変えます。University of Zurich と Intel Labs は、2023年に機体上のセンサーで位置を推定しました。制御方針は100 Hzで更新しました。7つの門がある実コースで、人の選手3人と競いました。勝ったのはこのコースで、風のある初めての場所でも勝てるかは、この結果からは分かりません。

- [論文と制御の図](<https://rpg.ifi.uzh.ch/docs/Nature23_Kaufmann.pdf#page=1>)
- [計測データと解析コード](<https://zenodo.org/records/7955278>)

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

### Helix の異常に備えた設計

2024年 · Pivotal

飛ぶ仕組みが故障した場合にも備えた機体があります。Pivotal は2024年に、その機体の発売を発表しました。飛行制御（飛び方を調整する仕組み）を3重化しています。自動離着陸と、非常時に機体ごと降りるためのパラシュートも備えます。この仕組みを頭に着ける機械に使えるかは、この機体では示していません。

- [発売時の設計説明](<https://www.pivotal.aero/newsroom/pivotal-starts-selling-helix-the-first-production-light-evtol-aircraft-in-the-us>)
- [保護機能](<https://www.pivotal.aero/personal>)

## データと物差し

### 使えるデータ

- **Swift の計測データと解析コード**　実際のコースで人と機体の飛行を比べたときの記録を使えます。結果を調べるために使った解析コードもあります。
  - [データの配布](<https://zenodo.org/records/7955278>)
- **PX4 の異常時の動作を試す環境**　飛行を止める条件や、着地までの機体の動きを調べるときに読めます。機体を飛ばさず、シミュレーション（機体の動きを計算で再現する方法）で調べられます。
  - [異常時のシミュレーション](<https://docs.px4.io/main/en/simulation/failsafes>)
  - [制御ソフトのコード](<https://github.com/PX4/PX4-Autopilot>)

### どう測るか

- **同じ場所にいるときのずれ**　空中で止まるときは、上下と横のずれを分けて記録します。DJI の仕様では、カメラなどによる位置推定と衛星測位の数値を別々に示しています。数値を記録するときは、重量やガード（羽の周りを覆う保護部品）の条件も添えます。
  - [位置精度と飛行条件](<https://www.dji.com/se/neo-2/specs?set_region=SE>)
- **異常から着地するまで**　異常が出てから地面に着くまで、何が起きたかを記録します。位置を推定できなくなった時刻を残します。着地時の水平・鉛直速度（横向きと真上・真下向きの速さ）も記録します。考えられる原因がどれくらい確かかは、別に記録します。
  - [事故調査の観測と推定](<https://www.nasa.gov/missions/mars-2020-perseverance/ingenuity-helicopter/nasa-performs-first-aircraft-accident-investigation-on-another-world/>)
  - [PX4 の模擬試験](<https://docs.px4.io/main/en/simulation/failsafes>)
  - [PX4 のコード](<https://github.com/PX4/PX4-Autopilot>)
- **姿勢を戻す時間**　図鑑では、重さが片側に寄ったとき、機体がどれだけ傾くかを見ます。最も大きい傾きと、基準の傾きに戻るまでの秒数を、計算上の結果として記録します。

## まだ解けていない壁

- 目印の少ない地面では、飛ぶのをやめた後の減速も問題になります。どの条件なら十分に減速して着地できるかは、まだ分かりません。
- 頭だけで人を支える機械では、異常が起きたとき、どう着地すればよいかは分かりません。

## この研究が効く道具と機能

- [タケコプター](<../../dougu/takecopter/README.md>)／空の同じ場所にとどまれる　地面などを手がかりに機体の位置を測ります。目指す位置からずれた分に合わせて、力を配り直します。
- [タケコプター](<../../dougu/takecopter/README.md>)／行きたい方へ向きを変えられる　傾きと向きを測ります。姿勢を変えながら、行きたい方向へ進めるかを調べます。
- [タケコプター](<../../dougu/takecopter/README.md>)／何かがこわれても、落ち着いて降りられる　地上の目印を見失ったり、部品が働かなくなったりしたときの備えを考えます。飛行をやめ、どのように地面に降りられるかを調べます。

## この研究に関わる問い

### [どこに重さを置くと傾きやすいか](<../../dougu/takecopter/README.md#toi-1>)

タケコプター

- 出来たと言える条件　紙の左右で同じ位置に重さを置いた場合と、片方を外へずらした場合を比べます。左右それぞれで3回試し、目印と傾いた向きを表に残します。
- 向いている人　だれでも。厚紙と消しゴムで試せます。
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/38>)

### [重心がずれたとき、姿勢を保てるか](<../../dougu/takecopter/README.md#toi-3>)

タケコプター

- 出来たと言える条件　仮想機体で、重心の左右の位置を3段階変えます。最も大きい傾きと、元の姿勢に戻るまでの復帰時間を、同じ条件で各5回記録します。元の姿勢に戻せない設定も書きます。
- 向いている人　シミュレーターを使える人
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/40>)

### [地面の目印が消えたらどう止めるか](<../../dougu/takecopter/README.md#toi-5>)

タケコプター

- 出来たと言える条件　仮想機体で、目印が多い地面と少ない地面を比べます。異常の検知（異常に気づくこと）までの時間と着地速度を、地面ごとに10件ずつ示します。検知できなかった例も残します。
- 向いている人　画像処理や制御を調べる人
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/42>)

## GitHub で案と試した記録を見る

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E7%A9%BA%E4%B8%AD%E3%81%A7%E3%81%8B%E3%81%9F%E3%82%80%E3%81%8B%E3%81%9A%E3%80%81%E5%AE%89%E5%85%A8%E3%81%AB%E9%99%8D%E3%82%8A%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E7%A9%BA%E4%B8%AD%E3%81%A7%E3%81%8B%E3%81%9F%E3%82%80%E3%81%8B%E3%81%9A%E3%80%81%E5%AE%89%E5%85%A8%E3%81%AB%E9%99%8D%E3%82%8A%E3%82%8B%E3%80%91&labels=%E6%8A%80%E8%A1%93%3A%E7%A9%BA%E4%B8%AD%E3%81%A7%E3%81%8B%E3%81%9F%E3%82%80%E3%81%8B%E3%81%9A%E3%80%81%E5%AE%89%E5%85%A8%E3%81%AB%E9%99%8D%E3%82%8A%E3%82%8B&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E7%A9%BA%E4%B8%AD%E3%81%A7%E3%81%8B%E3%81%9F%E3%82%80%E3%81%8B%E3%81%9A%E3%80%81%E5%AE%89%E5%85%A8%E3%81%AB%E9%99%8D%E3%82%8A%E3%82%8B%E3%80%8F%0A%0A>)
- [試した記録を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/hiko-no-shisei-to-chakuchi/>)

GitHub の作業場は、いまは非公開です。
