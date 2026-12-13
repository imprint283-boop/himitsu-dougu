[図鑑の研究「遠くへの近道を調べる」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-jiku-no-chikamichi>)

# 遠くへの近道を調べる

## この研究に関わる問い

### [出発より前に着いたと言える条件は何か](<#toi-jiku-no-chikamichi-arrival-before-departure>)

#### あなたなら何を試せるか

- **資料を読んで試す**　時計合わせの資料を読み、同期誤差だけで出発と到着の順が入れ替わって見える時刻の例を一つ書いてみてください。
- **コードや装置を動かして試す**　時刻の付け違いを混ぜた例題を作り、別の観測者の時刻と同期誤差を加えると順番を判定できるか試してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/56>)

### [手だけ通る小さな近道は、人が通る道より楽になる？](<#toi-jiku-no-chikamichi-hand-sized-opening>)

#### あなたなら何を試せるか

- **資料を読んで試す**　Morris・Thorneの式(51)を開き、最も狭い所の半径が入る記号に印を付けてみてください。
- **コードや装置を動かして試す**　同じ式に半径15 cmと1 mを入れ、それぞれの張力をPaで求めて比を出してください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/120>)

### [人が通れる幅の近道を、何で開いたまま保てる？](<#toi-jiku-no-chikamichi-one-metre-opening>)

#### あなたなら何を試せるか

- **資料を読んで試す**　近道の模型の式から、最も狭い幅と、幅を保つのに要る力の項に印を付けてみてください。
- **コードや装置を動かして試す**　幅1 m以上の模型を一つ選び、要る力と候補の場で出せる値を同じ単位と時間で計算してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/75>)

### [体の移動を、画像や複製と見分けられるか](<#toi-jiku-no-chikamichi-same-object-evidence>)

#### あなたなら何を試せるか

- **資料を読んで試す**　量子状態を送った報告と映像の記録を見て、印のある実物が別の場所に現れたと判定するには何が足りないか挙げてみてください。
- **コードや装置を動かして試す**　印付きの試料で、実物・写真・複製の記録を別々に作り、別の観測者が実物の移動だけを判定できる基準を試してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/19>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E9%81%A0%E3%81%8F%E3%81%B8%E3%81%AE%E8%BF%91%E9%81%93%E3%82%92%E8%AA%BF%E3%81%B9%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E9%81%A0%E3%81%8F%E3%81%B8%E3%81%AE%E8%BF%91%E9%81%93%E3%82%92%E8%AA%BF%E3%81%B9%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E9%81%A0%E3%81%8F%E3%81%B8%E3%81%AE%E8%BF%91%E9%81%93%E3%82%92%E8%AA%BF%E3%81%B9%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/jiku-no-chikamichi/>)

## 何を解く研究か

遠い場所どうしをつなぐ近道が作れるかを、理論で考える

遠くの場所や別の時刻へ近道できるとしたら、何が必要かを計算します。理論で考えられている通り道を調べます。その特徴を計算機の中で再現した実験も見ます。

調べた日　2026年12月7日

## 今どこまで来た？

遠くへの近道がどう働くかを、計算機の中で調べた研究があります。2022年の研究では、9量子ビット（量子計算で情報を扱う単位）の回路を使いました。通れるワームホール（時空の離れた場所をつなぐと考えられる近道）の理論に対応する模型を動かしました。

## 問いの測り方と条件

<a name="toi-jiku-no-chikamichi-arrival-before-departure"></a>

### 出発より前に着いたと言える条件は何か

記録を編集しただけで、タイムマシンの証拠として通ってしまうのを防ぎます。

- 越えたと言える線　通信の記録、別の観測者の時刻、時計の同期誤差を使って判定する案を用意します。時刻の付け間違いと、本当に順番が逆の例を、例題で区別できれば出来たと言えます。
- 向いている人　物理を調べる人

- [人生やりなおし機の研究室](<../../dougu/jinsei-yarinaoshi-ki/README.md#toi-jiku-no-chikamichi-arrival-before-departure>)
- [タイムマシンの研究室](<../../dougu/time-machine/README.md#toi-jiku-no-chikamichi-arrival-before-departure>)
- 関連する研究　[時間の進み方のちがいを測る](<../../kenkyu/tokei-no-susumi/README.md>)、[離れた時計をそろえて通過を測る](<../../kenkyu/hanareta-tokei-wo-soroeru/README.md>)

<a name="toi-jiku-no-chikamichi-hand-sized-opening"></a>

### 手だけ通る小さな近道は、人が通る道より楽になる？

袋に手を入れて戻る間、狭い道を保つ条件が、半径でどう変わるか調べます。

- 越えたと言える線　図鑑の計算案です。同じ形のMorris・Thorneが考えた、時間で形が変わらず、どの向きから見ても同じ形（球対称）の模型で、最も狭い所の半径を15 cmと1 mにします。論文404頁の式(51)で最も狭い所の張力をPaで求め、比を確かめます。この式では15 cmの方が約44倍です。さらにエネルギーの総量を比べるなら、何を数えるか、空間の分布、どこからどこまで足し合わせるかを決めます。同じ条件の総量をJどうしで比べられた時に前進です。
- 向いている人　重力の理論を式で読み、張力やエネルギーの分布を計算できる人。

- [とりよせバッグの研究室](<../../dougu/toriyose-baggu/README.md#toi-jiku-no-chikamichi-hand-sized-opening>)

<a name="toi-jiku-no-chikamichi-one-metre-opening"></a>

### 人が通れる幅の近道を、何で開いたまま保てる？

道が閉じる前に、人が両向きに通れる設計を考えられます。

- 越えたと言える線　最も狭い幅が1 m以上の模型を一つ選びます。開き続けるのに要る力とエネルギーの分布を求めます。候補の場で出せる値を、同じ単位と時間幅で比べます。幅を保てる時間と、条件が重なるかを式で示せれば前進です。
- 向いている人　重力の理論、真空のエネルギーを研究する人

- [どこでもドアの研究室](<../../dougu/dokodemo-door/README.md#toi-jiku-no-chikamichi-one-metre-opening>)

<a name="toi-jiku-no-chikamichi-same-object-evidence"></a>

### 体の移動を、画像や複製と見分けられるか

量子状態の転送（状態の情報を移すこと）、遠隔表示（離れた場所を画面に映すこと）、物体の移動は、別々の成功として数えます。

- 越えたと言える線　印を付けた試料（実験に使う物）を使います。人体は使いません。異なる場所での計測をもとに、印を付けた同じ実物が移ったと判定する基準を示します。何をどう測るかは、この図鑑ではまだ決めていません。実験を再現するために必要な観測も、第三者が読める形で示します。
- 向いている人　物理を調べる人

- [どこでもドアの研究室](<../../dougu/dokodemo-door/README.md#toi-jiku-no-chikamichi-same-object-evidence>)
- 関連する研究　[光が持つ情報を、遠くへ移す](<../../kenkyu/ryoshi-no-jotai-wo-utsusu/README.md>)

## いちばん進んだ仕組み

### 人が通れる近道を開いて保つ条件

1988年 · Morris・Thorne

二人は遠い場所を結ぶ近道を、重力の式で調べました。最も狭い所で、道に沿って引く強さは体積あたりのエネルギーを上回ります。半径10 mの例では、引く強さは約5×10⁴⁰ Paです。ふつうの物質ではこの条件を満たせません。

- [論文404頁、式(51)・(56)](<https://pages.jh.edu/rrynasi1/spacetime/eprints/Morris%2BThorne1988WormholesInSpacetime%2BTheirUseForInterstellarTravel.pdf#page=10>)
- [論文399頁、張力の定義と重力の式](<https://pages.jh.edu/rrynasi1/spacetime/eprints/Morris%2BThorne1988WormholesInSpacetime%2BTheirUseForInterstellarTravel.pdf#page=5>)

### 通れるワームホールの両端の時刻をずらす

1988年 · Caltech

近道の両端で時間の進み方が違うと、出発より前に戻れるかを計算した研究があります。Caltech は1988年に、穴の片方を光速近くで往復させる場合を考えました。計算では、両端に時刻差ができます。条件次第では、出発より前に戻る経路ができます。この計算は、通れる穴を作って保てることが前提です。

- [論文の図2と時空の計算](<https://physics.uwyo.edu/~mbrother/acs/p1446_1.pdf#page=1>)

### 時間の順序を守るという予想

1992年 · University of Cambridge

過去へ戻る道ができかけたとき、その道を妨げる働きがあるかを考えた研究があります。University of Cambridge は1992年に、限られた領域で時間の経路が輪になりかける場合を調べました。そこで、真空の量子的な効果（何もないように見える空間でも生じる、細かな世界の法則による影響）を考えました。計算の例では、境界までの距離に対応する数を変数にします。その値が小さいほど、式の中でエネルギーと運動量（物の動きの勢いを表す量）を表す部分が大きくなります。この部分を項と呼びます。項の大きさは、変数の4乗に反比例します。時空への影響で、過去へ戻れる輪の経路ができにくくなるという予想があります。この計算は、その予想を支えます。

- [論文とモデル例](<https://lweb.cfa.harvard.edu/~loeb/Hawking_C.pdf#page=8>)

### 通れるワームホールに対応する模型

2022年 · Caltech・Harvard・Fermilab など

遠くへ通り抜けられる近道の理論を、計算機の中の模型で調べた研究です。Caltech・Harvard・Fermilab などは2022年に、Google の Sycamore 上で模型を実装しました。模型には、9量子ビットと164個の2量子ビットゲート（量子計算で状態を変える操作）を使いました。実験で調べたのは、理論に対応する量子回路の振る舞いです。実際の空間を観測したわけではありません。

- [Caltech の説明](<https://www.caltech.edu/about/news/physicists-observe-wormhole-dynamics-using-a-quantum-computer>)
- [論文](<https://lss.fnal.gov/archive/2022/pub/fermilab-pub-22-887-qis.pdf>)
- [研究チームの回路説明とQ&A](<https://inqnet.caltech.edu/wormhole2022/>)

### 計算機の模型はどこまで近道に似ているか

2023年 · Kobrin・Schuster・Yaoと実験チーム

別の研究者は、同じ特徴が近道を表さない模型でも出ると指摘しました。実験チームは、使った回路での情報の伝わり方は理論と合うと答えました。

- [異論](<https://arxiv.org/abs/2302.07897>)
- [実験チームの返答](<https://arxiv.org/abs/2303.15423>)

### ごく近い金属どうしが引き合う実験（カシミール効果）

1997年 · Lamoreaux

金属の平面と丸い面のすき間を0.6〜6 μmにして、引く力を測りました。1 μmは1 mmの千分の一です。真空より低いエネルギーを考える手がかりです。この実験で測ったのは金属を引く力です。

- [力を測った論文](<https://web.mit.edu/~kardar/www/research/seminars/Pressure/papers/PRL-Lamoreaux.pdf>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **二つの時刻の順番**　図鑑では、仮に過去行きを検証するときに何を記録するかを考えます。出発より前に受信したと分かる、独立した記録を残します。時計の同期誤差（そろえた時計どうしに残る時刻のずれ）も残します。

## まだ解けていない壁

- 人や物が通れる穴を作れるか、作った穴を保てるかは、まだ分かっていません。
- 出発する前の時刻に到着したことを示す観測も、まだ確かめられていません。

## この研究が効く道具と機能

- [人生やりなおし機](<../../dougu/jinsei-yarinaoshi-ki/README.md>)／読み取った記憶と力を、選んだ年齢の本人へ届ける　過去へ届く道の理論を調べます。物や情報が送るより前の時刻に届いた実験は、調べた範囲で見つかっていません。
- [どこでもドア](<../../dougu/dokodemo-door/README.md>)／ここと向こうをつなぐ　遠い場所をつなぐ道を、何で開いたまま保てるかを計算します。計算機の模型を動かすことと、実際に道を開くことは別です。
- [タイムマシン](<../../dougu/time-machine/README.md>)／出発より前の時に着く　出発より前につながる近道の前提と、道を開いたまま保つ条件を理論で調べます。
- [とりよせバッグ](<../../dougu/toriyose-baggu/README.md>)／袋の口を、その物のすぐそばへつなぐ　手と持ち物が行き来できる道を開いておく条件を調べます。半径の違う模型で、最も狭い所の張力を比べます。
