[図鑑の研究「おなかの中から信号を送る」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-onaka-kara-shingo>)

# おなかの中から信号を送る

## この研究に関わる問い

### [パンがくずれても、数字の順が残る印を作れる？](<#toi-onaka-kara-shingo-digested-digit-order>)

#### あなたなら何を試せるか

- **資料を読んで試す**　印の並びの図を読み、水でちぎれたときに隣の印との順を復元できなくなりそうな箇所を挙げてみてください。
- **コードや装置を動かして試す**　机で8桁を表す印を付けたパン20組を水でくずし、元の桁の順と読み出した桁を並べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/95>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E3%81%8A%E3%81%AA%E3%81%8B%E3%81%AE%E4%B8%AD%E3%81%8B%E3%82%89%E4%BF%A1%E5%8F%B7%E3%82%92%E9%80%81%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E3%81%8A%E3%81%AA%E3%81%8B%E3%81%AE%E4%B8%AD%E3%81%8B%E3%82%89%E4%BF%A1%E5%8F%B7%E3%82%92%E9%80%81%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E3%81%8A%E3%81%AA%E3%81%8B%E3%81%AE%E4%B8%AD%E3%81%8B%E3%82%89%E4%BF%A1%E5%8F%B7%E3%82%92%E9%80%81%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/onaka-kara-shingo/>)

## 何を解く研究か

飲み込める機械で測り、体の外に情報を送る

体の中の状態を、外から読める信号に変えます。測る物に合わせて、小さなカプセルの中身を作ります。

調べた日　2026年12月8日

## 今どこまで来た？

人や動物の消化管の中で測り、体の外に値を送った研究があります。

## 問いの測り方と条件

<a name="toi-onaka-kara-shingo-digested-digit-order"></a>

### パンがくずれても、数字の順が残る印を作れる？

パンがちぎれても、数字とその位置を一緒に残す印を考えます。

- 越えたと言える線　机の上で、8桁を表す印と読み取り機を作ります。水でくずしたパン20組から、毎回8桁すべてを元の順で読めれば前進です。
- 向いている人　食品の材料や、小さな読取機を作る人

- [アンキパンの研究室](<../../dougu/anki-pan/README.md#toi-onaka-kara-shingo-digested-digit-order>)

## いちばん進んだ仕組み

### おなかの中の状態を送るカプセル（GISMO）

2025年 · Even・Minderhoudら

健康な15人の消化管を調べました。酸っぱさの目安などを20秒おきに測りました。測定値は、体の外の受信機へ送りました。測った値を体の外に送る技術です。パンに書いた字には、別の読み取り方が要ります。

- [Even・Minderhoudら（2025年）、人の消化管を調べる計測カプセル](<https://www.nature.com/articles/s41928-025-01411-4.pdf>)

### 腸で炎症の手がかりを測るカプセル

2023年 · Inda-Webb・Jimenezら

1.4 cm³未満のカプセルを作りました。1.4 cm³は、一辺1 cmのさいころ約1個半分です。ブタの腸で特定の物質を調べ、体の外に無線で送りました。何を読むかに合わせてカプセルを作った例です。字の並びを読み、脳に伝える働きは残ります。

- [Inda-Webb・Jimenezら（2023年）、動物で試した無線の計測カプセル](<https://par.nsf.gov/servlets/purl/10438292>)

## データと物差し

### 使えるデータ

- **消化と脳への入口**　小腸から血へ入る栄養と、血から脳へ入る物を調べます。文字を届ける道を考える時の出発点です。
  - [米国国立糖尿病・消化器・腎疾病研究所、消化と小腸からの吸収](<https://www.niddk.nih.gov/health-information/digestive-diseases/digestive-system-how-it-works>)
  - [Hladky・Barrand（2016年）、血液脳関門を通るブドウ糖とアミノ酸](<https://pmc.ncbi.nlm.nih.gov/articles/PMC5508927/>)

### どう測るか

この頁で紹介できる測り方は、まだありません。

## まだ解けていない壁

- 料理に書いた文字を、消化後も読めるようにするには、順番を保つ別の工夫が要ります。脳への受け渡しも、体外への無線とは別の仕事です。

## この研究が効く道具と機能

- [アンキパン](<../../dougu/anki-pan/README.md>)／パンの中身を頭に届ける　食べたパンの中身を読み出し、原稿ごとに違う信号として届ける道を考えます。
