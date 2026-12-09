[図鑑の研究「離れた時計をそろえて通過を測る」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-hanareta-tokei-wo-soroeru>)

# 離れた時計をそろえて通過を測る

## この研究に関わる問い

### [出発より前に着いたと言える条件は何か](<#toi-jiku-no-chikamichi-arrival-before-departure>)

#### あなたなら何を試せるか

- **資料を読んで試す**　時計合わせの資料を読み、同期誤差だけで出発と到着の順が入れ替わって見える時刻の例を一つ書いてみてください。
- **コードや装置を動かして試す**　時刻の付け違いを混ぜた例題を作り、別の観測者の時刻と同期誤差を加えると順番を判定できるか試してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/56>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E9%9B%A2%E3%82%8C%E3%81%9F%E6%99%82%E8%A8%88%E3%82%92%E3%81%9D%E3%82%8D%E3%81%88%E3%81%A6%E9%80%9A%E9%81%8E%E3%82%92%E6%B8%AC%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E9%9B%A2%E3%82%8C%E3%81%9F%E6%99%82%E8%A8%88%E3%82%92%E3%81%9D%E3%82%8D%E3%81%88%E3%81%A6%E9%80%9A%E9%81%8E%E3%82%92%E6%B8%AC%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E9%9B%A2%E3%82%8C%E3%81%9F%E6%99%82%E8%A8%88%E3%82%92%E3%81%9D%E3%82%8D%E3%81%88%E3%81%A6%E9%80%9A%E9%81%8E%E3%82%92%E6%B8%AC%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/hanareta-tokei-wo-soroeru/>)

## 何を解く研究か

別々の時計で記録した二つの出来事の時間差を測る

入口と出口が離れていても、荷が通るのに何秒かかったかを測る研究です。時計をそろえた後、センサーが反応してから時刻を書くまでの遅れも調べます。

調べた日　2026年12月8日

## 今どこまで来た？

White Rabbit は5 kmの光ファイバーで時計のずれを1ナノ秒未満に抑えました。NIST の組み込み機器の実験では、電気信号を受けてから記録するまでを含めると、約8 msの誤差が出ました。

## 問いの測り方と条件

<a name="toi-jiku-no-chikamichi-arrival-before-departure"></a>

### 出発より前に着いたと言える条件は何か

記録を編集しただけで、タイムマシンの証拠として通ってしまうのを防ぎます。

- 越えたと言える線　通信の記録、別の観測者の時刻、時計の同期誤差を使って判定する案を用意します。時刻の付け間違いと、本当に順番が逆の例を、例題で区別できれば出来たと言えます。
- 向いている人　物理を調べる人

- [人生やりなおし機の研究室](<../../dougu/jinsei-yarinaoshi-ki/README.md#toi-jiku-no-chikamichi-arrival-before-departure>)
- [タイムマシンの研究室](<../../dougu/time-machine/README.md#toi-jiku-no-chikamichi-arrival-before-departure>)
- 関連する研究　[遠くへの近道を調べる](<../../kenkyu/jiku-no-chikamichi/README.md>)、[時間の進み方のちがいを測る](<../../kenkyu/tokei-no-susumi/README.md>)

## いちばん進んだ仕組み

### 光ファイバーで離れた時計をそろえる

2011年 · Daniluk、Włostowski

White Rabbit 専用機器を5 kmの光ファイバーでつなぎました。基準と受け手の時計の長時間のずれは1 ns未満でした。

- [計時学会の報告要旨](<https://www.ion.org/publications/abstract.cfm?articleID=10773>)
- [White Rabbit の仕組みと実験](<https://white-rabbit.web.cern.ch/documents/White_Rabbit-a_PTP_application_for_robust_sub-nanosecond_synchronization.pdf>)

### 電気信号の入力まで含めて時刻を校正する

2018年 · Weiss ら（NIST）

組み込み機器が入力端子で受けた信号に時刻を付け、基準と12時間比べました。時計や処理を合わせた誤差は約8 ms、ばらつきは約0.5 msでした。

- [NIST の計時報告・図17](<https://www.govinfo.gov/content/pkg/GOVPUB-C13-3b40dcd27ed955d752c7633eb1d28741/pdf/GOVPUB-C13-3b40dcd27ed955d752c7633eb1d28741.pdf>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **同時の信号と、通ったときの信号**　二つの入力に同時に信号を入れて時計と記録のずれを見ます。荷が通ったときは光センサーの信号を分け、別の計測器でも同じ二つの信号を記録します。

## まだ解けていない壁

- 時計をそろえても、取り付け位置やセンサー・ソフトの遅れで通過時間はずれます。
- 近距離で計時を校正した後に、離れた場所でどこまで精度が出るかを別に確かめる必要があります。

## この研究が効く道具と機能

- [タイムマシン](<../../dougu/time-machine/README.md>)／出発より前の時に着く　出発と到着を別の時計で記録し、時計のずれを差し引いても時刻の順が逆かを調べます。
