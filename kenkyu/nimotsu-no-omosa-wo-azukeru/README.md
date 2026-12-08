[図鑑の研究「荷物の重さを別の支えに預ける」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-nimotsu-no-omosa-wo-azukeru>)

# 荷物の重さを別の支えに預ける

## この研究に関わる問い

### [台で重さを支えたまま、動く受け口へ荷物を渡せる？](<#toi-nimotsu-no-omosa-wo-azukeru-moving-load-handoff>)

#### あなたなら何を試せるか

- **資料を読んで試す**　荷重の受け渡しの図を読んで、取り付け部が下に引かれる力をどこで測るか書き込んでみてください。
- **コードや装置を動かして試す**　1 kgの箱で取り付け部の力を量り、受け口を止めた場合と高さを10 cm変えた場合の力の増加を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/93>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E8%8D%B7%E7%89%A9%E3%81%AE%E9%87%8D%E3%81%95%E3%82%92%E5%88%A5%E3%81%AE%E6%94%AF%E3%81%88%E3%81%AB%E9%A0%90%E3%81%91%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E8%8D%B7%E7%89%A9%E3%81%AE%E9%87%8D%E3%81%95%E3%82%92%E5%88%A5%E3%81%AE%E6%94%AF%E3%81%88%E3%81%AB%E9%A0%90%E3%81%91%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E8%8D%B7%E7%89%A9%E3%81%AE%E9%87%8D%E3%81%95%E3%82%92%E5%88%A5%E3%81%AE%E6%94%AF%E3%81%88%E3%81%AB%E9%A0%90%E3%81%91%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/nimotsu-no-omosa-wo-azukeru/>)

## 何を解く研究か

荷物を台や床で支え、体や受け口にかかる力を減らす

机の上の箱は、手をはなしても落ちません。机が箱を押し上げ、その力は机の脚から床へ伝わります。荷物を動かす間も、体を通らず床に力を伝える仕組みを考えます。

調べた日　2026年12月8日

## 今どこまで来た？

背負った荷物の重さを、脚に沿う枠で床に渡す試作があります。片足で立つ区間で、36 kgの荷物の重さの平均80％を床に渡せた例があります。

## 問いの測り方と条件

<a name="toi-nimotsu-no-omosa-wo-azukeru-moving-load-handoff"></a>

### 台で重さを支えたまま、動く受け口へ荷物を渡せる？

口が重さを受けないように、別の台で支えます。台にローラーを付け、箱を下から支えたまま口へ送ります。口が上下する時も、台の先が高さに合わせて動くようにします。

- 越えたと言える線　高さが10 cm変わる受け口を、体の代わりの台に付けます。1 kgの箱を通す間、取り付け部が下に引かれる力の増加を1 N以下にします。止めた時と動かした時の両方を満たせば、支え方の試作が一歩進みます。
- 向いている人　荷物を運ぶ機械や、力を測る装置を作る人

- [四次元ポケットの研究室](<../../dougu/yojigen-pocket/README.md#toi-nimotsu-no-omosa-wo-azukeru-moving-load-handoff>)

## いちばん進んだ仕組み

### リュックを脚に沿う枠で支える

2007年 · Walsh・Endo・Herr

36 kgを背負って歩き、枠から床に伝わる力を測りました。片足が地面に着く間は、重さの平均80％が枠から床へ伝わりました。歩く時のエネルギーは普通のリュックより約10％増えました。

- [論文、要約と結果](<https://aspirin.media.mit.edu/biomechatronics/wp-content/uploads/sites/8/2013/07/Walsh-2007_A-QUASI-PASSIVE-LEG-EXOSKELETON-FOR-LOAD-CARRYING-AUGMENTATION.pdf>)

### 床まで延びる棒でリュックを支える

2026年 · 黒木・吉田・長谷

枠を付けた時と普通に背負う時の歩き方を比べました。解析した7人では、肩から首の筋肉の信号の積算値が平均45.4％減りました。歩きやすさや、横に動ける幅には課題が残りました。

- [論文、要約と結果](<https://www.jstage.jst.go.jp/article/jbse/21/2/21_26-00078/_article/-char/ja>)

## データと物差し

### 使えるデータ

- **地上で止まった荷物に働く力**　1 kgの荷物は、地上で約9.8 Nの力で下へ引かれます。Nは力の単位です。止めておくには、支えが同じ強さで上向きに押します。
  - [NASA Glenn、地表付近の重力と落下の説明](<https://www.nasa.gov/centers-and-facilities/glenn/what-is-microgravity/>)

### どう測るか

- **受け口と床が受ける力**　受け口の取り付け部と、荷物を支える台に別々の計器を置きます。止めた時と、荷物を渡す時の両方で力を読みます。

## まだ解けていない壁

- 荷物にかかる重力は、どこで支えても残ります。
- 固定の台が無い所でも、口を動かしながら重さを渡せる支えが必要です。

## この研究が効く道具と機能

- [四次元ポケット](<../../dougu/yojigen-pocket/README.md>)／入れた物の重さを感じない　荷物の重さを体から離れた支えに預けます。受け渡しの間も、腹の口に下向きの力がかからないようにするためです。
