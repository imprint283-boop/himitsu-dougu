図鑑の頁：研究『倉庫の箱を、手元まで運ぶ』

# 倉庫の箱を、手元まで運ぶ

たのんだ物が入った箱を、機械が棚から出して運んでくる

調べた日　2026年12月7日

## 何を解く研究か

倉庫の離れた棚や箱を、指定に合わせて受け取り口まで運ぶ仕組みを見ます。次に使う箱を手前で待たせて、受け渡しを速くする仕組みもあります。

## 今どこまで来た？

次の箱を手前で待たせると、箱をすばやく入れ替えられます。AutoStore RelayPort の公表値は、待機部（次の箱を置く場所）が6つある構成で最大650箱/時です。最短の交換時間は2.5秒です。

## いちばん進んだ仕組み

### 棚を作業者へ運ぶ Kiva の方式

2012年 · Kiva Systems・Amazon

作業者が棚を探し回らなくても、必要な在庫が手元に届く仕組みです。Amazon の解説では、ロボットは床にある目印を読み取って経路を決めます。目印には、二次元バーコード（縦横に並んだ模様で情報を表す印）を使います。

- [Amazon の2012年発表](<https://press.aboutamazon.com/news-releases/news-release-details/amazoncom-acquire-kiva-systems-inc/>)
- [棚を運ぶ仕組み](<https://www.aboutamazon.com/news/innovation-at-amazon/bots-by-the-numbers-facts-and-figures-about-robotics-at-amazon>)

### 次の箱を待機させる受け取り口

2023年 · AutoStore

受け取り口で次の箱を待たせておく仕組みです。AutoStore は2023年の用語集に RelayPort を載せています。メーカー仕様では、最短交換は2.5秒です。待機部が6つある構成では、最大650箱/時です。注文して棚から最初の箱が届くまでの時間は、箱を交換する時間と別です。

- [2023年のメーカー解説](<https://www.autostoresystem.com/insights/warehouse-automation-glossary>)
- [構成と公称性能](<https://www.autostoresystem.com/system/workstations/relay-port>)
- [箱の寸法](<https://www.autostoresystem.com/faq/bins>)

### 運搬・積み付け・作業台をつなぐ

2023年 · Amazon

倉庫に届いた品物をしまうところから、注文の処理までを機械でつなぎます。Amazon の Sequoia（2023年）は、移動ロボットを、横に動く機械やアーム（機械の腕）につなぎます。同社によると、受け入れた在庫の識別と収納を、従来より最大75%速くしました。注文が倉庫の中を通る処理時間の短縮は別の指標（比べるために測る値）で、最大25%でした。

- [Amazon の発表](<https://www.aboutamazon.com/news/operations/amazon-introduces-new-robotics-solutions>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **最大処理数と1件の待ち時間**　注文してから箱を受け取るまで、どのくらい待つかを測ります。RelayPort の仕様でいう最大650箱/時と最短交換2.5秒は、別の指標です。必要な箱が棚の奥にある場合も含め、要求してから受け取りが完了するまでを測ります。
  - [最短と最大の仕様](<https://www.autostoresystem.com/system/workstations/relay-port>)
- **注文から手渡しまで**　図鑑では、箱を頼んでから届くまでの時間を20件で測ります。待ち時間の中央値（短い順に並べたときの真ん中の値）と、一番長かった待ち時間を残します。間違った物を出した回数も記録します。

## まだ解けていない壁

- 棚の奥の箱でも、注文してから受け取るまでにどれくらい待つかを調べる必要があります。待ち時間の分布（短い待ちと長い待ちがどれくらいあるか）は、この図鑑ではまだ調べていません。

## この研究が効く道具と機能

- [四次元ポケット](<../../dougu/yojigen-pocket/README.md>)／別の場所に置いた荷物を受け取れる　四次元ポケットのように、別の場所に置いた荷物を手元で受け取るには、荷物を運ぶ仕組みが要ります。離れた棚から箱を運び、注文してから受け取るまでの時間を調べます。

## この研究に関わる問い

### [しまう場所を減らしても待ち時間は延びない？](<../../dougu/yojigen-pocket/README.md#toi-2>)

四次元ポケット

- 出来たと言える条件　同じ箱と20件の注文で試します。箱が取る面積を25%以上減らし、待ち時間の中央値が元と同じか短ければ、出来たと言えます。最も長く待った時間も残します。
- 向いている人　棚の使い方を考える人
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/58>)

### [しまい間違いは受け取り口で見つかる？](<../../dougu/yojigen-pocket/README.md#toi-3>)

四次元ポケット

- 出来たと言える条件　図鑑の試作で、注文と一致する10個と入れ違った10個を受け取り口で照合（注文と照らし合わせること）します。20件すべてを正しく判定できれば、出来たと言えます。
- 向いている人　在庫の仕組みを作る人
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/59>)

### [よく使う物を手前にすると全員が得をする？](<../../dougu/yojigen-pocket/README.md#toi-4>)

四次元ポケット

- 出来たと言える条件　よく使う物とめったに使わない物を分けた注文の列を作ります。両方の待ち時間の中央値と一番長かった時間を、物を移す前後で比べます。
- 向いている人　最適化が好きな人
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/60>)

## GitHub で案と試した記録を見る

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E5%80%89%E5%BA%AB%E3%81%AE%E7%AE%B1%E3%82%92%E3%80%81%E6%89%8B%E5%85%83%E3%81%BE%E3%81%A7%E9%81%8B%E3%81%B6%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E5%80%89%E5%BA%AB%E3%81%AE%E7%AE%B1%E3%82%92%E3%80%81%E6%89%8B%E5%85%83%E3%81%BE%E3%81%A7%E9%81%8B%E3%81%B6%E3%80%91&labels=%E6%8A%80%E8%A1%93%3A%E5%80%89%E5%BA%AB%E3%81%AE%E7%AE%B1%E3%82%92%E3%80%81%E6%89%8B%E5%85%83%E3%81%BE%E3%81%A7%E9%81%8B%E3%81%B6&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E5%80%89%E5%BA%AB%E3%81%AE%E7%AE%B1%E3%82%92%E3%80%81%E6%89%8B%E5%85%83%E3%81%BE%E3%81%A7%E9%81%8B%E3%81%B6%E3%80%8F%0A%0A>)
- [試した記録を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/hako-wo-hakobu/>)

GitHub の作業場は、いまは非公開です。
