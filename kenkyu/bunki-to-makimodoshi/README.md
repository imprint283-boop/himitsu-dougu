[図鑑の研究「同じ場面から、別の選び方をやり直す」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-bunki-to-makimodoshi>)

# 同じ場面から、別の選び方をやり直す

## この研究に関わる問い

### [同じ出来事から、違う町の話を作れる？](<#toi-bunki-to-makimodoshi-branching-town>)

#### あなたなら何を試せるか

- **資料を読んで試す**　町の紙の遊びの説明を読み、最初の分かれ道で得をする人と困る人を一人ずつ考えてみてください。
- **コードや装置を動かして試す**　同じ出来事から二人で左右の枝を紙の上で試し、最初の行き先と、それぞれで得をした人・困った人を記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/26>)

### [前の選び方も残せる？](<#toi-bunki-to-makimodoshi-keep-prior-choice>)

#### あなたなら何を試せるか

- **資料を読んで試す**　元の選択と二つの枝の結果が別々に残るか、記録例に印を付けてみてください。
- **コードや装置を動かして試す**　同じ入力の二つの枝を順番を逆にして試し、枝ごとの結果と元の記録が一致するか見てみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/22>)

### [同じ出発点へ戻れる？](<#toi-bunki-to-makimodoshi-same-starting-point>)

#### あなたなら何を試せるか

- **資料を読んで試す**　見本の入力と日ごとの記録を読み、再実行のために必要な設定と選択の欄を抜き出してみてください。
- **コードや装置を動かして試す**　設定・乱数の出発番号・選択列を固定して30日分を二度動かし、違う行が出たら最初の日を残してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/27>)

### [二度目の自分は手がかりを使える？](<#toi-bunki-to-makimodoshi-second-attempt-clues>)

#### あなたなら何を試せるか

- **資料を読んで試す**　紙の迷路の見本で、しるしを初めて知る場面と二度目に使える場面を指してみてください。
- **コードや装置を動かして試す**　二人で紙の迷路を遊び、入口を替えた回も含めて、しるしを知った回と使った回と出発回数を数えてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/20>)

### [戻すと持ち物だけが元に戻る？](<#toi-bunki-to-makimodoshi-selective-reset>)

#### あなたなら何を試せるか

- **資料を読んで試す**　分かれ道の状態の表を見て、戻したい持ち物と持ち越したい合図に違う印を付けてみてください。
- **コードや装置を動かして試す**　分かれ道を三つの順番で進み、戻るたびに場所・箱・持ち物・合図を期待した値と照らしてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/21>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E5%90%8C%E3%81%98%E5%A0%B4%E9%9D%A2%E3%81%8B%E3%82%89%E3%80%81%E5%88%A5%E3%81%AE%E9%81%B8%E3%81%B3%E6%96%B9%E3%82%92%E3%82%84%E3%82%8A%E7%9B%B4%E3%81%99%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E5%90%8C%E3%81%98%E5%A0%B4%E9%9D%A2%E3%81%8B%E3%82%89%E3%80%81%E5%88%A5%E3%81%AE%E9%81%B8%E3%81%B3%E6%96%B9%E3%82%92%E3%82%84%E3%82%8A%E7%9B%B4%E3%81%99%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E5%90%8C%E3%81%98%E5%A0%B4%E9%9D%A2%E3%81%8B%E3%82%89%E3%80%81%E5%88%A5%E3%81%AE%E9%81%B8%E3%81%B3%E6%96%B9%E3%82%92%E3%82%84%E3%82%8A%E7%9B%B4%E3%81%99%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/bunki-to-makimodoshi/>)

## 何を解く研究か

前の場面へ戻って、ちがう選び方をした時の続きを見る

前の場面に戻って、別の答えを選んだ先を見られるようにします。物語やシミュレーション（模型を使って変化を試すこと）で、選ぶ直前の状態を保存します。その状態から、別の続きを作ります。その場に置いた物と、前の試行から持ち越すメモは別々に保存します。

調べた日　2026年12月7日

## 今どこまで来た？

選んだ答えに合わせて、話の続きを変えられます。Twine と ink は、選択に応じた分岐（話の道が分かれる所）を作れます。Ren’Py 8.6.2 では、場面を戻すロールバック（進み具合を前の区切りまで戻す機能）が使えます。永続データ（場面を越えて残す記録）は別に扱えます。

## 問いの測り方と条件

<a name="toi-bunki-to-makimodoshi-branching-town"></a>

### 同じ出来事から、違う町の話を作れる？

一つの決まりを変えたことで、誰にどんな心配が生まれたかを見つけます。

- 越えたと言える線　紙の遊びを二人以上で試します。左右の最初の行き先と、得をした人・こまった人を、各一つ記録できたら出来たと言えます。
- 向いている人　だれでも

- [もしもボックスの研究室](<../../dougu/moshimo-box/README.md#toi-bunki-to-makimodoshi-branching-town>)

<a name="toi-bunki-to-makimodoshi-keep-prior-choice"></a>

### 前の選び方も残せる？

あとで比べるために、二つ目を編集しても一つ目が残るようにします。

- 越えたと言える線　同じ入力から進む二つの枝を作ります。どちらを先に試しても、各枝の結果と元の選択が同じだと示せたら、出来たと言えます。
- 向いている人　技術者

- [人生やりなおし機の研究室](<../../dougu/jinsei-yarinaoshi-ki/README.md#toi-bunki-to-makimodoshi-keep-prior-choice>)

<a name="toi-bunki-to-makimodoshi-same-starting-point"></a>

### 同じ出発点へ戻れる？

巻き戻したあとで何が変わったかを見て、決まりのどこを変えたために差が出たかを調べます。

- 越えたと言える線　設定、乱数の出発番号、選択列（選んだ答えの並び）をそろえます。30日ぶんを2回動かします。日ごとの記録が一致したら、出来たと言えます。
- 向いている人　プログラムを書ける人

- [もしもボックスの研究室](<../../dougu/moshimo-box/README.md#toi-bunki-to-makimodoshi-same-starting-point>)
- 関連する研究　[これから起きる事を、計算で予想する](<../../kenkyu/mirai-wo-yosoku/README.md>)

<a name="toi-bunki-to-makimodoshi-second-attempt-clues"></a>

### 二度目の自分は手がかりを使える？

決まった場面を使い、何を持ち越すと役に立つかを実際に確かめます。

- 越えたと言える線　二人で紙の迷路を遊びます。しるしを知った回、使った回、箱が開くまでの出発回数を記録します。入口を替えた回も一つ設けます。これらを記録できたら、出来たと言えます。
- 向いている人　だれでも

- [人生やりなおし機の研究室](<../../dougu/jinsei-yarinaoshi-ki/README.md#toi-bunki-to-makimodoshi-second-attempt-clues>)

<a name="toi-bunki-to-makimodoshi-selective-reset"></a>

### 戻すと持ち物だけが元に戻る？

前にいた場所と、前に知ったことが混ざると、やり直しになりません。

- 越えたと言える線　分かれ道を、3通りの順で試します。戻るたびに、場所・箱・持ち物が初期値（出発時の値）に戻ったことを確かめます。知った合図だけは、期待した値になったことを確かめます。その両方を記録できたら、出来たと言えます。
- 向いている人　プログラムを書ける人

- [人生やりなおし機の研究室](<../../dougu/jinsei-yarinaoshi-ki/README.md#toi-bunki-to-makimodoshi-selective-reset>)

## いちばん進んだ仕組み

### Git の枝とスナップショット

2005年 · Git 開発チーム

同じ所からやり直しても、前の試行を残せます。Git 開発チームの仕組みは2005年に始まりました。枝（別々に進められる履歴）の名前は、履歴上の保存点を指します。保存点では、スナップショット（その時点の状態をまとめた記録）を見られます。別々の枝が一つの保存点を指す所から始められます。保存点と試行の名前を分けると、二つ目を書いても一つ目を調べられます。

- [始まった年と背景](<https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git>)
- [保存点と枝の仕組み](<https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell>)
- [Git の実装](<https://github.com/git/git>)

### Twine

2026年 · Twine 開発チーム

短い場面をつないで、選んだ先へ進む物語を作るソフトです。Twine 開発チームは、2.12.0 を2026年4月に公開しました。場面を矢印でつなぎ、変数（値を入れておく場所）と、次に進む条件を加えられます。出力は HTML（ホームページを書く形式）なので、図書室の物語を一枚で配りやすくなります。

- [公式入口](<https://twinery.org/>)
- [2.12.0 の配布](<https://github.com/klembot/twinejs/releases/tag/2.12.0>)

### ink

2021年 · inkle

選んだ道が同じ場面に合流するように、物語を書くための言語です。inkle は2021年に 1.0 を公開しました。発表では、当時2本の自社ゲームで使ったと説明しています。文の中で、選択や分岐の合流を扱えます。既読（もう読んだ所）も追跡できます。書き手は分岐を読み返しやすくなります。同じ選択列（選んだ答えの並び）で再生し、動きを調べる土台にもなります。

- [1.0 の発表](<https://www.inklestudios.com/2021/02/22/ink-version-1>)
- [GitHub の実装と解説](<https://github.com/inkle/ink>)

### Ren'Py のロールバックと永続データ

2026年 · Ren’Py 開発チーム

前の場面に戻っても、残したい手がかりを取り出せます。Ren'Py 開発チームは、8.6.2を2026年11月26日に公開しました。対話の区切りまで戻るロールバックと、特定の場面に属さない永続データを別に扱えます。分岐後に進み具合を戻しても、手がかりを持ち越せるように作れます。

- [8.6.2 の配布](<https://www.renpy.org/release/8.6.2>)
- [保存と巻き戻し](<https://www.renpy.org/doc/html/save_load_rollback.html>)
- [場面を越える保存](<https://www.renpy.org/doc/html/persistent.html>)
- [GitHub の実装](<https://github.com/renpy/renpy>)

### ライフ イズ ストレンジ リユニオン

2026年 · Deck Nine Games・スクウェア・エニックス

会話や出来事を巻き戻して、別の行動を選んだ先を見られるゲームがあります。Deck Nine Games が開発しました。スクウェア・エニックスが2026年3月27日に発売しました。試せるのは、ゲームに用意された分岐です。現実の相手がどう返事をするかは、このゲームでは予測できません。

- [巻き戻しがある製品](<https://www.jp.square-enix.com/pcgamehub/title/lisru/>)
- [開発元・発売日・対象年齢](<https://www.jp.square-enix.com/column/detail/123/>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **再生時の場面と持ち越す内容**　場面を戻したとき、何が残るかを確かめます。同じ保存点に戻り、同じ選択をします。残るメモと持ち物は別々に照らし合わせます。保存を読み直す場合と、動作中に戻る場合を試します。どちらも同じ期待値（こうなるはずだと決めた値）で判定します。
  - [戻れる区切りの扱い](<https://www.renpy.org/doc/html/save_load_rollback.html>)
  - [別の場面にも残る値](<https://www.renpy.org/doc/html/persistent.html>)
- **戻って分かるか**　図鑑では、同じ選択で前と同じ結果になるかを試します。同じ場面で同じ選択をして、本の数が前と同じになるかを確かめます。読んだ人が、どこを変えたか一文で言えるかも確かめます。

## まだ解けていない壁

- 用意した分岐で返事を聞けます。現実の相手も同じ返事をするかは、その分岐からは分かりません。

## この研究が効く道具と機能

- [人生やりなおし機](<../../dougu/jinsei-yarinaoshi-ki/README.md>)／分かれ道で別の答えを選べる　会話をする前の状態に戻ります。そこから前回とは別の返事を試せます。
- [人生やりなおし機](<../../dougu/jinsei-yarinaoshi-ki/README.md>)／戻る前に覚えたことを持ち越せる　場面や持ち物を戻せます。前に見つけた手がかりは別に持ち越せます。
- [もしもボックス](<../../dougu/moshimo-box/README.md>)／変える前の世界に戻して遊べる　変える直前へ戻って、別の続きを作れます。前に試した結果も残せます。
