[図鑑の研究「次に復習する日を決める」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-fukushu-no-hi>)

# 次に復習する日を決める

## この研究に関わる問い

### [同じ練習時間で、テストの日によく思い出せるカードを作れる？](<#toi-fukushu-no-hi-recall-schedule>)

#### あなたなら何を試せるか

- **資料を読んで試す**　一定間隔とFSRSの復習記録を読み、練習時間・札数・7日後と30日後の正答率・中断人数をそろえて見られる表を作ってみてください。
- **コードや装置を動かして試す**　同じ札数と練習時間で一定間隔とFSRSを動かし、7日後・30日後の正答率と途中でやめた人数を記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/13>)

### [一週間後にも思い出せる？](<#toi-fukushu-no-hi-retention-after-week>)

#### あなたなら何を試せるか

- **資料を読んで試す**　二つの練習の手順書を読み、練習前の難しさと7日後の点差を別々に記録できる欄を作ってみてください。
- **コードや装置を動かして試す**　練習時間と札の割り当てをそろえて二つの条件を試し、練習前の難しさと7日後の点差を並べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/11>)

### [二つの探偵作戦で、次の日の記憶は変わる？](<#toi-omoidasu-renshu-next-day-detectives>)

#### あなたなら何を試せるか

- **資料を読んで試す**　二つの遊びの手順を読み、宝物の組と役を替えても遊ぶ時間が同じか表にしてみてください。
- **コードや装置を動かして試す**　紙の札で同じ時間だけ二つの遊びを行い、組と役を交代した場合も翌日の正答数を記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/8>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E6%AC%A1%E3%81%AB%E5%BE%A9%E7%BF%92%E3%81%99%E3%82%8B%E6%97%A5%E3%82%92%E6%B1%BA%E3%82%81%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E6%AC%A1%E3%81%AB%E5%BE%A9%E7%BF%92%E3%81%99%E3%82%8B%E6%97%A5%E3%82%92%E6%B1%BA%E3%82%81%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E6%AC%A1%E3%81%AB%E5%BE%A9%E7%BF%92%E3%81%99%E3%82%8B%E6%97%A5%E3%82%92%E6%B1%BA%E3%82%81%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/fukushu-no-hi/>)

## 何を解く研究か

答えられたか、まちがえたかを見て、次に出す日を決める

覚えたことをいつ復習すればよいかを調べる研究です。これまで答えが合っていたかを手がかりに、次も答えられそうかを見積もります。いつまで覚えておきたいかと、練習に使える時間を考えて、次に出す日を決めます。

調べた日　2026年12月7日

## 今どこまで来た？

これまでの答えをもとに、次の復習日を決める方法が使われています。Anki が採用した FSRS-6（記憶の残り方に合わせて復習の間隔を決める方式）がその一つです。21個のパラメータ（計算に使う調整値）で、問題の難しさや、今思い出せる確率を扱います。

## 問いの測り方と条件

<a name="toi-fukushu-no-hi-recall-schedule"></a>

### 同じ練習時間で、テストの日によく思い出せるカードを作れる？

次の練習日の予測を確かめます。負担を測って、実際に続けられるかも見ます。

- 越えたと言える線　同じ時間やカード数で、一定間隔と FSRS（覚え具合に合わせて次の復習日を決める仕組み）を比べます。7日後と30日後に、それぞれの正答率を比べます。途中で練習をやめた人数も残します。 図鑑で次に試す機能は、答えた記録と本番の日から次に出す札を決めます。一定間隔を毎日にそろえた場合に、7日後の正答率が10ポイント高ければ試作の前進とします。
- 向いている人　学習アプリを作る人、授業で復習を工夫する人

- [アンキパンの研究室](<../../dougu/anki-pan/README.md#toi-fukushu-no-hi-recall-schedule>)

<a name="toi-fukushu-no-hi-retention-after-week"></a>

### 一週間後にも思い出せる？

練習の直後に答えられたかと、時間を置いても答えられたかを分けて調べます。

- 越えたと言える線　二つの条件で、練習時間と札の割り当てをそろえます。7日後の点差と、練習前の難しさの差を報告します。
- 向いている人　技術者

- [アンキパンの研究室](<../../dougu/anki-pan/README.md#toi-fukushu-no-hi-retention-after-week>)
- 関連する研究　[思い出す練習をする](<../../kenkyu/omoidasu-renshu/README.md>)

<a name="toi-omoidasu-renshu-next-day-detectives"></a>

### 二つの探偵作戦で、次の日の記憶は変わる？

紙だけで、答えを思い出す練習ができるかを体験します。

- 越えたと言える線　二組とも同じ時間で遊びます。翌日、二組それぞれの正答数を記録します。宝物の組を替え、役を交代した記録も残します。
- 向いている人　だれでも

- [アンキパンの研究室](<../../dougu/anki-pan/README.md#toi-omoidasu-renshu-next-day-detectives>)
- 関連する研究　[思い出す練習をする](<../../kenkyu/omoidasu-renshu/README.md>)

## いちばん進んだ仕組み

### 復習までの間隔と最後の試験の関係

2008年 · カリフォルニア大学サンディエゴ校など

試験までの日数に合わせて、いつ復習するとよいかを調べた研究があります。1,350人を超える参加者に、知識を学んでもらいました。学んでから復習までの間隔と、そこから最長1年後の試験の成績を比べました。試験までの日数が長い場合、適した復習間隔も長くなりました。参加者は1,354人で、32問を学び直し、学び直した日から7〜350日後にテストを受けました。

- [大学が公開している論文本文](<https://www.yorku.ca/ncepeda/publications/CVRWP2008.pdf>)
- [Cepedaら（2008年）、復習の間とテストまでの日数、表1・図3](<https://laplab.ucsd.edu/articles/Cepeda%20et%20al%202008_psychsci.pdf>)

### Half-life regression

2016年 · Duolingo

思い出せる確率が半分になるまでの時間を見積もる方法があります。Duolingo は2016年の論文で、過去の正誤と単語の情報を使って、この時間を推定しました。論文の比較相手は Leitner 方式（覚えたかどうかで札を分け、出す間隔を変える方法）でした。単語の復習データでは、平均絶対誤差（予測と実際の差の大きさの平均）が少なくとも45%減りました。この数字は、その論文での比較結果です。現在の製品全体の効果を表す数字ではありません。

- [論文・比較表](<https://aclanthology.org/P16-1174.pdf>)
- [実装と公開データ](<https://github.com/duolingo/halflife-regression>)

### FSRS-6

2025年 · Open Spaced Repetition・Anki 開発チーム

覚えておきたい度合いに合わせて、次に出す日を変えられる方法もあります。Open Spaced Repetition の方式には、21個のパラメータがあります。問題の難しさ、記憶がどれだけ持ちこたえるか、今思い出せる確率を扱います。2025年の Anki 25.07 で、この方式が採用されました。目標の確率を最初の90%より上げると、次に出すまでの間隔が短くなります。その分、復習量が増えます。

- [Anki 25.07 の変更点](<https://github.com/ankitects/anki/releases/tag/25.07>)
- [式と各パラメータ](<https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm>)
- [Rust 実装](<https://github.com/open-spaced-repetition/fsrs-rs>)
- [目標と負荷の説明](<https://docs.ankiweb.net/deck-options.html>)

### 答えられたかで復習日を変える仕組み（FSRS）

2023年 · アンキ開発チーム

2023年版から、答えた記録に合わせて復習日を変えるFSRSが使えます。復習日に思い出せる確率の目標は、初期設定で90％です。

- [アンキの更新記録](<https://github.com/ankitects/anki/blob/main/docs-site/releases/changes/changes/23.10.mdx>)
- [現行の説明書、復習の目標](<https://docs.ankiweb.net/manual/deck-options#fsrs>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **思い出せる確率のずれ**　次に思い出せるという予測が、本当に当たるかを調べます。復習履歴のうち、後の記録を評価用に残します。思い出せると予測した確率を、その記録の正誤と比べます。ログ損失（高い確信を持って外した予測ほど、大きく減点する物差し）も記録します。
  - [実装とベンチマークの入口](<https://github.com/open-spaced-repetition/fsrs-rs>)
  - [評価方法と比較表](<https://aclanthology.org/P16-1174.pdf>)

## まだ解けていない壁

- 同じ時間の練習で何日後まで覚えていられるかを、実際に比べる必要があります。次に答えられるかをうまく予測できても、記憶が長く残るかはその比較で確かめます。

## この研究が効く道具と機能

- [アンキパン](<../../dougu/anki-pan/README.md>)／テストで答えを思い出す　テストの日に思い出せるよう、答えられたかを手がかりに復習する日を決めます。
