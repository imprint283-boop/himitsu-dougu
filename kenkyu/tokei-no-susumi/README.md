[図鑑の研究「時間の進み方のちがいを測る」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-tokei-no-susumi>)

# 時間の進み方のちがいを測る

## この研究に関わる問い

### [出発より前に着いたと言える条件は何か](<#toi-jiku-no-chikamichi-arrival-before-departure>)

#### あなたなら何を試せるか

- **資料を読んで試す**　時計合わせの資料を読み、同期誤差だけで出発と到着の順が入れ替わって見える時刻の例を一つ書いてみてください。
- **コードや装置を動かして試す**　時刻の付け違いを混ぜた例題を作り、別の観測者の時刻と同期誤差を加えると順番を判定できるか試してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/56>)

### [時計の差を別の人が再計算できるか](<#toi-tokei-no-susumi-clock-difference>)

#### あなたなら何を試せるか

- **資料を読んで試す**　飛行時計の表から東回りと西回りの進み・遅れの符号を読み、丸める前と後を区別して書いてみてください。
- **コードや装置を動かして試す**　論文の4台の時計の差を表計算に入れ、東回りと西回りの平均を公表値と照らし合わせてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/55>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E6%99%82%E9%96%93%E3%81%AE%E9%80%B2%E3%81%BF%E6%96%B9%E3%81%AE%E3%81%A1%E3%81%8C%E3%81%84%E3%82%92%E6%B8%AC%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E6%99%82%E9%96%93%E3%81%AE%E9%80%B2%E3%81%BF%E6%96%B9%E3%81%AE%E3%81%A1%E3%81%8C%E3%81%84%E3%82%92%E6%B8%AC%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E6%99%82%E9%96%93%E3%81%AE%E9%80%B2%E3%81%BF%E6%96%B9%E3%81%AE%E3%81%A1%E3%81%8C%E3%81%84%E3%82%92%E6%B8%AC%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/tokei-no-susumi/>)

## 何を解く研究か

高さや速さがちがうと、時計に出るわずかな差を測る

別の道を通った時計や、違う高さに置いた時計を比べます。それぞれの時計で進んだ時間に、どれくらい差が出たかを測ります。時計の読み違いや、時刻合わせの誤差（基準の時刻とのずれ）も見分けます。

調べた日　2026年12月7日

## 今どこまで来た？

高さがわずかに違うだけでも、時間の進み方の差を測れました。同じ原子の雲（集めた原子）の中で、約1 mm離れた高さを比べました。相対的な周波数差（振動を繰り返す頻度の差を、基準の頻度に対する割合で表したもの）は、10⁻¹⁹程度でした。

## 問いの測り方と条件

<a name="toi-jiku-no-chikamichi-arrival-before-departure"></a>

### 出発より前に着いたと言える条件は何か

記録を編集しただけで、タイムマシンの証拠として通ってしまうのを防ぎます。

- 越えたと言える線　通信の記録、別の観測者の時刻、時計の同期誤差を使って判定する案を用意します。時刻の付け間違いと、本当に順番が逆の例を、例題で区別できれば出来たと言えます。
- 向いている人　物理を調べる人

- [タイムマシンの研究室](<../../dougu/time-machine/README.md#toi-jiku-no-chikamichi-arrival-before-departure>)
- 関連する研究　[遠くへの近道を調べる](<../../kenkyu/jiku-no-chikamichi/README.md>)、[離れた時計をそろえて通過を測る](<../../kenkyu/hanareta-tokei-wo-soroeru/README.md>)

<a name="toi-tokei-no-susumi-clock-difference"></a>

### 時計の差を別の人が再計算できるか

時計が逆向きに進むことと、別の時計より遅れることを区別するためです。

- 越えたと言える線　飛行時計論文に載っている4台の差から、東回りと西回りの平均を再計算します。符号（進みか遅れかを示すプラス・マイナス）と丸め（数字の桁をそろえる処理）を含めて、公表された表と比べます。同じ値を出せる手順を示せれば、出来たと言えます。
- 向いている人　表を読んで計算できる人

- [タイムマシンの研究室](<../../dougu/time-machine/README.md#toi-tokei-no-susumi-clock-difference>)

## いちばん進んだ仕組み

### 飛行機で運んだ原子時計

1972年 · ワシントン大学セントルイス・米海軍天文台

飛行機に載せた時計と地上の時計を比べた実験があります。Washington University in St. Louis と米海軍天文台が行った研究です。実験は1971年に行いました。結果は1972年に発表しました。セシウム時計（セシウムという原子を使う時計）4台を、東回りと西回りに運びました。地上基準（比べる基準にした地上の時計）より、東回りでは59±10 ns（短い時間を表すナノ秒）遅れました。西回りでは273±7 ns進みました。この差には、高さと運動の効果が重なっています。

- [論文と実測表](<https://download.itp3.uni-stuttgart.de/rt2324/Hafele_Keating-Experiment.pdf#page=3>)
- [論文と観測値](<https://www.science.org/doi/10.1126/science.177.4044.168>)

### 高速で回る粒の寿命

1977年 · Bailey ら（CERN）

光に近い速さで回るミュー粒子という小さな粒の寿命を測りました。時間の比は約29.33です。正の電気を帯びた粒の寿命から求めた倍率は、理論と95%信頼水準で相対誤差0.2%の精度で一致しました。

- [論文の要旨と測定値](<https://www.nature.com/articles/268301a0>)

### 33 cmの高さの差を原子時計で測る

2010年 · NIST

別々の時計を違う高さに置いて、進み方を比べました。光で読み取る二つの原子時計（原子が決まった振動の速さに反応する性質を使う時計）を、33 cm違う高さに置きました。高いほうが速く進むことを測りました。2022年に原子の雲の上下を比べた方法に先立つ、別々の時計を使った実験です。

- [NIST の実験解説](<https://www.nist.gov/news-events/news/2010/09/nist-pair-aluminum-atomic-clocks-reveal-einsteins-relativity-personal>)
- [NISTの装置と実験](<https://www.nist.gov/news-events/news/2010/09/nist-pair-aluminum-atomic-clocks-reveal-einsteins-relativity-personal-scale>)
- [論文](<https://www.science.org/doi/10.1126/science.1192720>)

### ストロンチウム原子で高さの差を測る

2022年 · JILA・NIST

同じ原子の雲の中でも、上と下の進み方の違いを測れます。JILA（原子時計などを研究する機関）は2022年に、同じストロンチウム原子（この時計に使った原子）の雲の上下を比べました。上下の高さの差は約1 mmです。相対的な周波数差は10⁻¹⁹程度でした。別々の時計を違う高さに置いた測定とは区別します。

- [測定の詳細](<https://www.nist.gov/news-events/news/2022/02/jila-atomic-clocks-measure-einsteins-general-relativity-millimeter-scale>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **時計の符号と誤差**　時計の進みや遅れは、どの時計を基準にしたかで決まります。基準より何ナノ秒進んだか、または遅れたかを比べます。不確かさ（測った値がどのくらいぶれうるか）も一緒に示します。地上時計をどう定めたかと、どの時計同士を比べたかも示します。
  - [飛行時計の実測表](<https://download.itp3.uni-stuttgart.de/rt2324/Hafele_Keating-Experiment.pdf#page=3>)
  - [JILA の時刻比較](<https://www.nist.gov/news-events/news/2022/02/jila-atomic-clocks-measure-einsteins-general-relativity-millimeter-scale>)

## まだ解けていない壁

- 時計が進む速さに差が出ることは測れます。その差を測っても、過去の時刻や身体に戻れるかは分かりません。

## この研究が効く道具と機能

- [人生やりなおし機](<../../dougu/jinsei-yarinaoshi-ki/README.md>)／本当に昔の体と時代へ戻れる　人生やりなおし機で昔の体や時代に戻ることを考えるとき、実験で実際に何が測れたかを確かめます。この研究で測るのは、時計が刻んだ時間の差です。
- [タイムふろしき](<../../dougu/time-furoshiki/README.md>)／包んだ物だけ時間を逆にできる　タイムふろしきで包んだ物の時刻を逆にできるかを考える手がかりにします。この研究で測るのは、時計が進む速さにどんな差が出たかです。時刻を逆にすることとは区別します。
- [タイムマシン](<../../dougu/time-machine/README.md>)／自分の時間をゆっくりにして、未来へ速く進む　動く時計にどれだけ時間の差が出たかを測り、乗った人だけ短い時間で未来へ行くための手がかりにします。
