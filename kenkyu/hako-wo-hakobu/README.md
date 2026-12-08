[図鑑の研究「倉庫の箱を、手元まで運ぶ」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-hako-wo-hakobu>)

# 倉庫の箱を、手元まで運ぶ

## この研究に関わる問い

### [よく使う物を手前にすると全員が得をする？](<#toi-hako-wo-hakobu-frequent-items-first>)

#### あなたなら何を試せるか

- **資料を読んで試す**　注文の列をよく使う物とめったに使わない物に分け、平均だけでは見落としそうな注文を挙げてみてください。
- **コードや装置を動かして試す**　同じ注文列で品物を手前に移す前後を試し、二つの頻度の組ごとに待ち時間の中央値と最大を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/60>)

### [しまい間違いは受け取り口で見つかる？](<#toi-hako-wo-hakobu-order-verification>)

#### あなたなら何を試せるか

- **資料を読んで試す**　注文札と品物の札を見比べ、棚の番号が合っても違う品を見つけられる情報を挙げてみてください。
- **コードや装置を動かして試す**　注文と一致する10個と入れ違った10個を受け取り口で照合し、20件の正誤と誤判定の理由を記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/59>)

### [しまう場所を減らしても待ち時間は延びない？](<#toi-hako-wo-hakobu-storage-wait>)

#### あなたなら何を試せるか

- **資料を読んで試す**　保管の図と搬送の仕様を読み、箱の交換時間と注文から受け取るまでの待ち時間を分けた表を作ってみてください。
- **コードや装置を動かして試す**　同じ箱と20件の注文で、面積を25%以上減らした配置と元の配置の待ち時間の中央値と最大を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/58>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E5%80%89%E5%BA%AB%E3%81%AE%E7%AE%B1%E3%82%92%E3%80%81%E6%89%8B%E5%85%83%E3%81%BE%E3%81%A7%E9%81%8B%E3%81%B6%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E5%80%89%E5%BA%AB%E3%81%AE%E7%AE%B1%E3%82%92%E3%80%81%E6%89%8B%E5%85%83%E3%81%BE%E3%81%A7%E9%81%8B%E3%81%B6%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E5%80%89%E5%BA%AB%E3%81%AE%E7%AE%B1%E3%82%92%E3%80%81%E6%89%8B%E5%85%83%E3%81%BE%E3%81%A7%E9%81%8B%E3%81%B6%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/hako-wo-hakobu/>)

## 何を解く研究か

たのんだ物が入った箱を、機械が棚から出して運んでくる

倉庫の離れた棚や箱を、指定に合わせて受け取り口まで運ぶ仕組みを見ます。次に使う箱を手前で待たせて、受け渡しを速くする仕組みもあります。

調べた日　2026年12月7日

## 今どこまで来た？

次の箱を手前で待たせると、箱をすばやく入れ替えられます。AutoStore RelayPort の公表値は、待機部（次の箱を置く場所）が6つある構成で最大650箱/時です。最短の交換時間は2.5秒です。

## 問いの測り方と条件

<a name="toi-hako-wo-hakobu-frequent-items-first"></a>

### よく使う物を手前にすると全員が得をする？

平均の待ち時間が短くなっても、めったに使わない物は、前より長く待つことがあります。

- 越えたと言える線　よく使う物とめったに使わない物を分けた注文の列を作ります。両方の待ち時間の中央値と一番長かった時間を、物を移す前後で比べます。
- 向いている人　最適化が好きな人

- [四次元ポケットの研究室](<../../dougu/yojigen-pocket/README.md#toi-hako-wo-hakobu-frequent-items-first>)
- 関連する研究　[すき間なく、たくさんしまう](<../../kenkyu/sukima-wo-herasu/README.md>)

<a name="toi-hako-wo-hakobu-order-verification"></a>

### しまい間違いは受け取り口で見つかる？

棚の番号だけで選ぶと、箱が入れ替わったときに違う物を取り出してしまいます。

- 越えたと言える線　図鑑の試作で、注文と一致する10個と入れ違った10個を受け取り口で照合（注文と照らし合わせること）します。20件すべてを正しく判定できれば、出来たと言えます。
- 向いている人　在庫の仕組みを作る人

- [四次元ポケットの研究室](<../../dougu/yojigen-pocket/README.md#toi-hako-wo-hakobu-order-verification>)
- 関連する研究　[場所を見分ける](<../../kenkyu/basho-wo-miwakeru/README.md>)

<a name="toi-hako-wo-hakobu-storage-wait"></a>

### しまう場所を減らしても待ち時間は延びない？

使う場所は小さくしながら、欲しい物は出しやすくする必要があります。

- 越えたと言える線　同じ箱と20件の注文で試します。箱が取る面積を25%以上減らし、待ち時間の中央値が元と同じか短ければ、出来たと言えます。最も長く待った時間も残します。
- 向いている人　棚の使い方を考える人

- [四次元ポケットの研究室](<../../dougu/yojigen-pocket/README.md#toi-hako-wo-hakobu-storage-wait>)
- 関連する研究　[すき間なく、たくさんしまう](<../../kenkyu/sukima-wo-herasu/README.md>)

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
- [メーカーの技術仕様、箱の交換時間](<https://www.autostoresystem.com/system/workstations/relay-port#technical-specification>)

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

- [四次元ポケット](<../../dougu/yojigen-pocket/README.md>)／ほしい物を選んで出す　探し当てた品が入る箱を、棚から受け取り口まで運びます。受け取り口で次の箱に替える時間と、棚から運ぶ時間がかかります。
