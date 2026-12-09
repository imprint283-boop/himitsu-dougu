図鑑の頁：『バイバイン』の研究室

# バイバインの研究室

読み取り、材料の用意、組み立てを合わせて5分が目標です。増えた1個にも、その働きを引き継がせる方法を考えます。

調べた日　2026年12月8日

[GitHub の作業場を見る](<https://github.com/imprint283-boop/himitsu-dougu>)

ファンが作る非公式の図鑑。部品の分け方は、この図鑑の考えです。

## 1 元のまんじゅうの中を読む

**とちゅう**

### 何をする部品か

元の形と、皮・あん・栗がどこにあるかを読みます。これが次の1個を組み立てる手がかりになります。

### 今いちばん進んだ研究・製品

- **蒸しパンを切らずに中の泡を測る**（2023年・武漢軽工大学などのYuら・実測）

  卓上のX線CTで、中国の蒸しパンの中の泡を立体にしました。画像を作る立体の点（ボクセル）は一辺0.16 mmです。

  泡の形や大きさは読めました。砂糖や香りの成分がどこにあるかは調べていません。

  [論文の方法2.4節・図4](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10648753/>)

### 技術の壁

- **形と成分を同じ地図にする**　X線CTで得たのは、X線の通りやすさの地図です。元と同じように組み立てるには、皮・あん・栗の場所と、主な成分の量も読める必要があります。
  - [Yuら｜蒸しパンの中の泡を調べた論文（2023年、方法2.4節・図4）](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10648753/>)
  - [文部科学省｜食品成分データベース「くりまんじゅう・こしあん入り」（食品番号15031）](<https://fooddb.mext.go.jp/details/details.pl?ITEM_NO=15_15031_7>)

### 技術者の問い

<a name="toi-nakami-wo-kowasazu-shiraberu-filling-scans"></a>

#### 問い1　CTと近赤外線で、切らずにあんの境目と糖の量を読めるか

近赤外線は、目には見えない光の一種です。形を読むCTと別の手がかりを組み合わせ、皮に隠れたあんの糖の量を推定します。

- 越えたと言える線　測る前に試験用のまんじゅうを取り分けます。切る前に境目と糖の量を予測し、切った後に測った値と比べます。前進の目安は、境目のずれ2 mm以内、あんの糖の量のずれ10％以内です。
- 向いている人　食品の成分を測る人、断面の画像を調べる人
- 関連する研究　[物の中身を、壊さずに調べる](<../../kenkyu/nakami-wo-kowasazu-shiraberu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/92>)

この部品の研究の頁　[物の中身を、壊さずに調べる](<../../kenkyu/nakami-wo-kowasazu-shiraberu/README.md>)

同じ研究がつながる道具：[タイムふろしき](<../../dougu/time-furoshiki/README.md>)（包んだ物の、今の様子をつかむ）

## 2 材料と作る力をそろえる

**とちゅう**

### 何をする部品か

増えた1個の重さを受け持つ材料をそろえます。材料を集めたり、別の成分に変えたりする力も必要です。

### 今いちばん進んだ研究・製品

- **二酸化炭素からでんぷんを作る**（2021年・中国科学院天津工業生物技術研究所のCaiら・実測）

  二酸化炭素と水素から、細胞を使わずにでんぷんを作りました。4時間の試験の平均で、触媒と反応に使うたんぱく質の合計1 mgあたり、毎分22ナノモルの炭素をでんぷんに取り込みました。

  この装置で作ったのはでんぷんです。皮・あん・栗の材料一式をそろえる働きは試していません。

  [論文の要旨](<https://www.science.org/doi/10.1126/science.abh4049>)、[論文PDFの表1](<https://canli.dicp.ac.cn/literaturereading/20211023zhangyajing.pdf#page=2>)

- **たんぱく質を含む粉「Solein」**（2024年・Solar Foods・製品仕様）

  二酸化炭素・水素・酸素と栄養を与え、目に見えないほど小さな生き物を育てて粉にします。2024年4月に動き始めた工場の設計能力は年160トンです。

  食べ物の材料を工場で作る例です。皿のそばで、次のまんじゅうに要る成分をまとめて作る働きとは条件が違います。

  [工場の発表](<https://solarfoods.com/factory-01-begins-the-season-of-new-harvests/>)、[操業開始の報告](<https://view.news.eu.nasdaq.com/view?id=b65ecc8cd38e0093cebbf17d9a9d60789&lang=en>)、[原料の説明](<https://solarfoods.com/wp-content/uploads/2024/04/Solar-Foods-press-release-15-April-2024-Opening-the-window-to-the-food-industrys-future-the-worlds-first-factory-growing-food-out-of-thin-air-launches.pdf#page=3>)

### とても大きな力が要る壁

- **空気と水を使う案の試算**　二酸化炭素と水からブドウ糖を20 g作ると仮定します。標準条件で反応に要る理想的な仕事は約319 kJです。5分で行うと平均約1.06 kWになります。直径5 cmの円が、太陽電池の試験と同じ強さの光から受けるのは約2 Wです。
  - [Schmidt-Rohr｜光合成の反応に必要な自由エネルギー（2021年、式1）](<https://www.mdpi.com/2075-1729/11/11/1191>)
  - [NREL｜太陽電池の標準試験の光の強さ（3節）](<https://docs.nlr.gov/docs/fy21osti/80437.pdf#page=11>)
- **増えるほど要る力も増える**　1個から始めて食べずに待つと、60分で4,096個です。その次の5分で新しく4,096個増えます。1個を作るのに使うエネルギーが同じなら、その間の平均の出力も最初の5分の4,096倍です。同じ数え方で2時間後は16,777,216個です。
  - [ドラえもんチャンネル｜2017年10月13日放送「バイバイン」のあらすじ（一滴・5分ごとの倍増）](<https://dora-world.com/contents/295&title=dora-world.com>)
- **技術の壁もある**　でんぷんやたんぱく質を含む粉を作る方法はあります。一方、皮やあんに使う糖なども、次の1個に間に合う速さでそろえる必要があります。
  - [Caiら｜二酸化炭素からでんぷんを作った論文（2021年、表1の原文PDF）](<https://canli.dicp.ac.cn/literaturereading/20211023zhangyajing.pdf#page=2>)
  - [Solar Foods｜Soleinを作るときに加えるガスと栄養（2024年4月の発表資料）](<https://solarfoods.com/wp-content/uploads/2024/04/Solar-Foods-press-release-15-April-2024-Opening-the-window-to-the-food-industrys-future-the-worlds-first-factory-growing-food-out-of-thin-air-launches.pdf#page=3>)

### 技術者の問い

<a name="toi-kuuki-kara-tabemono-starch-from-carbon"></a>

#### 問い2　二酸化炭素からでんぷん35 gを5分で作るには？

栗まんじゅうに使う材料のうち、でんぷんだけで速さの壁を確かめます。論文の速さが続くと仮定すると、触媒とたんぱく質は合計約12 kgです。

- 越えたと言える線　最初に、でんぷん35 gあたりの材料と触媒の量を計算します。試作では、回収したでんぷんの乾いた重さを測ります。5分で35 gを回収できれば、でんぷんをそろえる速さの目安に届きます。
- 向いている人　化学反応や食品原料の製造を調べる人
- 関連する研究　[空気と水から、食べ物の成分を作る](<../../kenkyu/kuuki-kara-tabemono/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/89>)

この部品の研究の頁　[空気と水から、食べ物の成分を作る](<../../kenkyu/kuuki-kara-tabemono/README.md>)

## 3 元と同じ1個を組み立てる

**とちゅう**

### 何をする部品か

読み取った中身に合わせて、皮であんと栗を包みます。形に加え、口に入れたときの味や歯ざわりもそろえます。

### 今いちばん進んだ研究・製品

- **7種類の材料で組み立てたケーキ**（2023年・コロンビア大学などのBlutingerら・実測）

  ペースト状の材料を重ね、レーザーの光で一部を加熱しました。最後の設計では、1切れを印刷するのに約30分かかりました。

  材料の置き場所を調整した実験です。元のケーキを測って、味や歯ざわりが同じかを比べた実験ではありません。

  [論文の図1・表1](<https://www.jonathanblutinger.com/img/The_future_of_software-controlled_cooking.pdf>)、[大学の発表・動画](<https://www.me.columbia.edu/news/honey-the-3d-print-i-mean-dessert-is-ready>)

- **積みながら部分ごとに食感を変える**（2025年・Blutingerら・実測）

  実験では、クラッカーのペーストを光で加熱し、押したときのかたさを測りました。別の実演では、14種類のペーストや粉を使い、前菜・主菜・デザートを一つの形に組み立てました。

  かたさを調べる手がかりになります。元のまんじゅうに似た味や歯ざわりかを、人が食べ比べる試験は行っていません。

  [論文の表1・図5・3.4節](<https://www.jonathanblutinger.com/img/Multi-wavelength%20laser%20texturization%20with%203D-printed%20foods.pdf>)

### 技術の壁

- **包むところから、元の一個を写すところまで**　栗を生地とあんで包む成形は市販機でできます。元のまんじゅうから読み取った中身の位置と、焼いた後の歯ざわりまでそろえるには、その読み取りと成形をつなぐ必要があります。
  - [レオン自動機｜固形物包あん装置の仕様（一粒栗まんじゅうの成形）](<https://www.rheon.com/products/ja012/>)
  - [Blutingerら｜7種類の材料でケーキを作った論文（2023年、図1・表1）](<https://www.jonathanblutinger.com/img/The_future_of_software-controlled_cooking.pdf>)
  - [Blutingerら｜レーザーで食感を変えながら食べ物を積んだ論文（2025年オンライン公開、表1・図5・3.4節）](<https://www.jonathanblutinger.com/img/Multi-wavelength%20laser%20texturization%20with%203D-printed%20foods.pdf>)

### 技術者の問い

<a name="toi-tabemono-wo-kumitateru-baked-filling-position"></a>

#### 問い3　読み取ったあんの位置を、焼いた後もそろえられるか

元と同じ形にするには、包んだ後に焼くと皮がどう変わるかも見込んで、生地の置き方を決める必要があります。

- 越えたと言える線　図鑑の試験案では、同じ向きで切った断面のあんの境目を比べます。最大のずれが2 mm以内なら形は前進です。味と歯ざわりは、どちらが元かを知らせずに別に比べます。
- 向いている人　菓子づくりや食品の成形機を設計する人
- 関連する研究　[食べ物を、材料から組み立てる](<../../kenkyu/tabemono-wo-kumitateru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/100>)

この部品の研究の頁　[食べ物を、材料から組み立てる](<../../kenkyu/tabemono-wo-kumitateru/README.md>)

## 4 増えた1個もまた増える

**まだ・一番の壁**

### 何をする部品か

新しい1個にも、次の1個を増やす働きを引き継がせます。その働きがあれば、親の1個と子の1個の両方から次の1個ができます。

### 今いちばん進んだ研究・製品

- **用意したブロックで自分と同じ形を組む**（2005年・コーネル大学のZykovら・実測）

  4個のブロックでできたロボットが、同じ形の機械を組むのに約2分半かかりました。人が完成済みのブロックを補い、電気は台から送りました。

  子を組む動きはできました。ブロックの中の部品を作る作業は外に任せています。

  [論文の図1・本文](<https://fab.cba.mit.edu/classes/865.18/replication/Zykov.pdf#page=1>)

- **自分の部品の一部を作るRepRap**（2011年・バース大学などのJonesら・実測）

  2008年の3Dプリンターは、自分と同じ機種の部品の一部を作りました。部品数で48％、ナット・ボルト・座金まで数に入れると13％でした。

  残りの部品を用意し、組み立てるのは人の仕事でした。人が組み立てた子の機械も、部品を印刷しました。

  [論文の第6節](<https://fab.cba.mit.edu/classes/865.24/topics/self_replication/Jones.pdf#page=12>)

- **カエルの細胞の集まりが子を作る**（2021年・バーモント大学などのKriegmanら・実測）

  細胞の集まりが、周りに用意された細胞を寄せて子を作りました。親が球形のときは最大2回、C字形の親から始めると最大4回、子を作ることが続きました。

  子は丸く、研究者が次の皿へ移しました。食べ物に増える働きを持たせた例とは、材料も増やす仕組みも違います。

  [論文の図2・方法](<https://pmc.ncbi.nlm.nih.gov/articles/PMC8670470/>)

### まだ分からない

- **増える働きまで引き継がせる**　用意した部品で組めるロボットや、自分の部品を一部作れる機械はあります。食べられるまんじゅうに増える働きをどう持たせ、子にも引き継がせるかは分かっていません。
  - [Jonesら｜RepRapの論文（2011年、第6節・2008年の機体）](<https://fab.cba.mit.edu/classes/865.24/topics/self_replication/Jones.pdf#page=12>)
  - [Zykovら｜同じ形のブロックを組むロボットの論文（2005年、図1）](<https://fab.cba.mit.edu/classes/865.18/replication/Zykov.pdf#page=1>)
  - [Kriegmanら｜カエルの細胞の集まりが子を作った論文（2021年、図2と実験方法）](<https://pmc.ncbi.nlm.nih.gov/articles/PMC8670470/>)

### 技術者の問い

<a name="toi-jibun-to-onaji-mono-wo-tsukuru-copied-joint"></a>

#### 問い4　増える働きを持つ部品を、子の機械でも作り直せるか

ブロックを組む研究では、完成した部品を使いました。次は、材料から成形した部品を使って、子の機械でも同じ仕事ができるかを見ます。

- 越えたと言える線　親の機械が材料から継ぎ手を一つ作り、子の機械へ取り付けます。その子が人の組み立てを借りず、同じ働きの継ぎ手を作って孫の機械へ取り付けられれば前進です。外から渡した完成部品と電力も記録します。
- 向いている人　ロボットの組み立てや3Dプリンターを設計する人
- 関連する研究　[自分と同じ物を、自分で作る](<../../kenkyu/jibun-to-onaji-mono-wo-tsukuru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/74>)

この部品の研究の頁　[自分と同じ物を、自分で作る](<../../kenkyu/jibun-to-onaji-mono-wo-tsukuru/README.md>)

## 試した結果の残し方

問いが公開されたら、その問いの GitHub に結果を書けます。
出来たこと、使った道具や条件、見せられる実例を残してください。

掲載前の試作や、研究の説明のまちがいもメールで送れます。
[試作やまちがいを送る窓口](<mailto:toraos283@gmail.com>)

問いが進んだら、図鑑の頁に結果を反映します。
載せてよいと言った人の名前を添えます。

[結果の残し方を読む](<https://github.com/imprint283-boop/himitsu-dougu/blob/main/KEKKA.md>)
