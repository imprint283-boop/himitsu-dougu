図鑑の頁：『四次元ポケット』の研究室

# 四次元ポケットを作る四つの部品

倉庫の品を届ける力は、もう使えます。小さな口、広い置き場、重さを受ける場所を、どうつなぐかが残ります。

調べた日　2026年12月8日

[GitHub の作業場を見る](<https://github.com/imprint283-boop/himitsu-dougu>)

## 以前の問いを読む

<a name="toi-1"></a>

- [以前の問い1（GitHub #57）](<https://github.com/imprint283-boop/himitsu-dougu/issues/57>)

<a name="toi-2"></a>

- [以前の問い2（GitHub #58）](<https://github.com/imprint283-boop/himitsu-dougu/issues/58>)

<a name="toi-3"></a>

- [以前の問い3（GitHub #59）](<https://github.com/imprint283-boop/himitsu-dougu/issues/59>)

<a name="toi-4"></a>

- [以前の問い4（GitHub #60）](<https://github.com/imprint283-boop/himitsu-dougu/issues/60>)

<a name="toi-5"></a>

- [以前の問い5（GitHub #61）](<https://github.com/imprint283-boop/himitsu-dougu/issues/61>)

<a name="toi-6"></a>

- [以前の問い6（GitHub #62）](<https://github.com/imprint283-boop/himitsu-dougu/issues/62>)

ファンが作る非公式の図鑑。部品の分け方は、この図鑑の考えです。

## 1 ほしい物を選んで出す

**出来た**

### 何をする部品か

指定された品を見つけて、取り出す所まで運びます。広い置き場があっても、この部品がなければ探し回ります。

### 今いちばん進んだ研究・製品

- **倉庫の箱を次々に届ける作業口（RelayPort）**（2026年・AutoStore・製品仕様）

  2026年12月に開いた仕様では、箱の交換は最短2.5秒です。機械が選んだ箱を、同じ作業口に次々に出します。

  選んだ箱を手元の口で受け取れます。2.5秒は口で箱を入れ替える時間です。注文から箱が届くまでには、棚から運ぶ時間もかかります。

  [メーカーの技術仕様、箱の交換時間](<https://www.autostoresystem.com/system/workstations/relay-port#technical-specification>)

- **棚から頼まれた品を取る腕（Vulcan）**（2025年・アマゾン・製品仕様）

  同社の紹介では、品を置く棚の区画は一辺約30 cmです。カメラで奥行きを調べ、吸い付く道具で指定の品を取ります。

  棚を運んだあと、品そのものを選んで取れます。他の品にさえぎられて取りにくい時は、人に回します。

  [アマゾンの発表、棚と取り出す腕](<https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch>)、[取り出し手順の技術解説](<https://www.amazon.science/blog/how-amazons-vulcan-robots-use-touch-to-plan-and-execute-motions>)

- **札とカメラでかくれた品を取る腕（RFusion）**（2021年・Boroushaki・Perper・Nachin・Rodriguez・Adib・実測）

  台の上で、札が付いた品の場所を電波とカメラでしぼりました。五つの置き方を合わせ、50回中48回で取れました。

  目当ての品が下にあれば、上の物をどかせます。札の番号は先に指定し、腕が届く台の上で使います。

  [論文、9.5節・表2](<https://www.mit.edu/~fadel/papers/RFusion-paper.pdf>)

### 技術の壁

- 倉庫と受け取り口が近ければ、選んだ品を出せます。動くポケットに出すには、倉庫からそこまでの道と時間が要ります。札は品を見つける手がかりです。運ぶ距離は短くなりません。
  - [Amazon（2023）、倉庫に置ける品の数と、注文後に棚を運ぶ工程](<https://www.aboutamazon.com/news/workplace/amazon-employee-shares-fulfillment-center-jobs>)
  - [Boroushakiら（2021）、札とカメラで指定の品を取り出す試作、2節・9.5節・表2](<https://www.mit.edu/~fadel/papers/RFusion-paper.pdf>)
  - [Amazon Japan（2026）、日本の倉庫・配送網と対象地域での当日配送](<https://www.aboutamazon.jp/news/economic-and-community-contributions/2025-economic-impact>)

### 技術者の問い

<a name="toi-basho-wo-miwakeru-labelled-shelves"></a>

#### 問い1　棚の名前だけで、早く出せる？

たくさんしまえることより、しまった場所が分かることが役に立つ場面もあります。

- 越えたと言える線　紙の注文遊びを、2つの並べ方で各3回行います。めくった紙の数と間違いを表にまとめます。
- 向いている人　だれでも
- 関連する研究　[場所を見分ける](<../../kenkyu/basho-wo-miwakeru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/57>)

<a name="toi-hako-wo-hakobu-storage-wait"></a>

#### 問い2　しまう場所を減らしても待ち時間は延びない？

使う場所は小さくしながら、欲しい物は出しやすくする必要があります。

- 越えたと言える線　同じ箱と20件の注文で試します。箱が取る面積を25%以上減らし、待ち時間の中央値が元と同じか短ければ、出来たと言えます。最も長く待った時間も残します。
- 向いている人　棚の使い方を考える人
- 関連する研究　[倉庫の箱を、手元まで運ぶ](<../../kenkyu/hako-wo-hakobu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/58>)

<a name="toi-hako-wo-hakobu-order-verification"></a>

#### 問い3　しまい間違いは受け取り口で見つかる？

棚の番号だけで選ぶと、箱が入れ替わったときに違う物を取り出してしまいます。

- 越えたと言える線　図鑑の試作で、注文と一致する10個と入れ違った10個を受け取り口で照合（注文と照らし合わせること）します。20件すべてを正しく判定できれば、出来たと言えます。
- 向いている人　在庫の仕組みを作る人
- 関連する研究　[倉庫の箱を、手元まで運ぶ](<../../kenkyu/hako-wo-hakobu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/59>)

<a name="toi-hako-wo-hakobu-frequent-items-first"></a>

#### 問い4　よく使う物を手前にすると全員が得をする？

平均の待ち時間が短くなっても、めったに使わない物は、前より長く待つことがあります。

- 越えたと言える線　よく使う物とめったに使わない物を分けた注文の列を作ります。両方の待ち時間の中央値と一番長かった時間を、物を移す前後で比べます。
- 向いている人　最適化が好きな人
- 関連する研究　[倉庫の箱を、手元まで運ぶ](<../../kenkyu/hako-wo-hakobu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/60>)

<a name="toi-basho-wo-miwakeru-single-pick"></a>

#### 問い5　箱の中で重なった物を一つだけ出せる？

棚から正しい箱が届いたあとも、箱の中から欲しい物を1個選ぶ必要があります。

- 越えたと言える線　形の違う30個の物を使い、重ね方を変えて試します。目標の物だけを無傷で取り出せた回数が27回以上なら、出来たと言えます。二重取りと、人が直した回数も残します。
- 向いている人　ロボットを作る人
- 関連する研究　[場所を見分ける](<../../kenkyu/basho-wo-miwakeru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/62>)

この部品の研究の頁　[場所を見分ける](<../../kenkyu/basho-wo-miwakeru/README.md>)、[倉庫の箱を、手元まで運ぶ](<../../kenkyu/hako-wo-hakobu/README.md>)

同じ研究がつながる道具：[どこでもドア](<../../dougu/dokodemo-door/README.md>)（行き先を決める／向こうの様子を見る）、[とりよせバッグ](<../../dougu/toriyose-baggu/README.md>)（その一つが、今どこにあるかを知る）

## 2 口より大きな物を通す

**とちゅう**

### 何をする部品か

使う時は大きい物も、小さな口から出し入れできるようにします。通す時だけ形を変える方法なら、もう一部の物に使えます。

### 今いちばん進んだ研究・製品

- **巻いて運び、宇宙で広げた太陽電池の翼（ROSA）**（2017年・Chamberlain・Kiefer・Banik・実測）

  巻いた翼を運び、宇宙で開きました。2018年の報告書では、開いた翼は長さ5.40 m、幅1.67 mでした。

  広い翼を細く巻けます。曲がる面と、巻ける支えに作り変えた翼です。

  [NASA技術報告、序論と図1](<https://ntrs.nasa.gov/api/citations/20190000446/downloads/20190000446.pdf#page=1>)、[NASAの展開映像](<https://www.youtube.com/watch?v=1Pm4MbIwRDw>)

- **空気を抜いて、ふとんを薄くする袋**（2026年・レック・製品仕様）

  2026年12月に開いた製品説明では、かさは約3分の1です。掃除機でふとんの空気を吸い出す製品です。

  やわらかい荷物を薄くできます。形を変えられない板や球には使えません。

  [レックの製品説明](<https://www.lec-online.com/c/11interior/4903320398900>)

### 物理の決まりの壁

- **物を折り、元に戻す技術**　口を通すには、折り目の厚さまで考えてたたみます。広げた後は、元の形と働きに戻す作りが要ります。
  - [レック、ふとん圧縮袋M（O-389）の製品説明、2026年12月閲覧](<https://www.lec-online.com/c/11interior/4903320398900>)
  - [Chamberlainら（2018）、太陽電池の翼を広げた2017年の軌道上試験、NASA技術報告の序論](<https://ntrs.nasa.gov/api/citations/20190000446/downloads/20190000446.pdf#page=1>)
- **形を保つかたい物**　平らな板の丸い穴なら、直径12 cmに直径30 cmのかたい球は通れません。球の真ん中が通る時、直径30 cmの断面を通す場所が要ります。直径で18 cm足りません。これはふつうの空間での寸法の例です。
  - [Wolfram MathWorld、球の断面。30 cmと12 cmの比較は図鑑の計算例](<https://mathworld.wolfram.com/Sphere.html>)

### 技術者の問い

<a name="toi-oritatande-chiisaku-folding-workbench"></a>

#### 問い6　かたい板をつないだ作業台を、小さな口で出し入れできる？

板のつなぎ目を曲げ、口を通る太さまで折る作りを考えます。広げたら、つなぎ目を止めて台に戻します。

- 越えたと言える線　幅30 cmの台を折り、内径12 cmの丸い口を通します。板を外さず、その場で広げて1 kgの荷物を支えます。出し入れを10回行っても同じように戻せれば成功です。
- 向いている人　折りたたみ家具や、開く機械を作る人
- 関連する研究　[折りたたんで小さくする](<../../kenkyu/oritatande-chiisaku/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/98>)

<a name="toi-oritatande-chiisaku-box-opening"></a>

#### 問い7　どこまで口を小さくできる？

荷物が入るかどうかは、容積に加えて、荷物の向きと受け取り口の形でも決まります。

- 越えたと言える線　形の違う紙箱5種類について、どの向きで通してよいかを決めます。箱をつぶさずに通せる四角い口の幅と高さを、組にして記録します。
- 向いている人　工作が好きな人
- 関連する研究　[折りたたんで小さくする](<../../kenkyu/oritatande-chiisaku/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/61>)

この部品の研究の頁　[折りたたんで小さくする](<../../kenkyu/oritatande-chiisaku/README.md>)、[すき間なく、たくさんしまう](<../../kenkyu/sukima-wo-herasu/README.md>)

同じ研究がつながる道具：[スモールライト](<../../dougu/small-light/README.md>)（小さい間の変化を保って、元に戻る）

## 3 中を、外より広くする

**まだ・一番の壁**

### 何をする部品か

ポケットの外をふくらませず、口の奥に広い置き場を作ります。物が口を通れても、置く広さが無いとしまえません。

### 今いちばん進んだ研究・製品

- **細いすき間で、重力の決まりを調べる**（2020年・Lee・Adelberger・Cook・Fleischer・Heckel・実測）

  重りのすき間を52 μmから3.0 mmまで変えました。52 μmは0.052 mmです。力は、今の重力の決まりに合いました。

  余分な向きが輪になった一つの模型では、最大の輪の半径を30 μm未満にしぼれます。模型を変えると、この上限はそのまま使えません。

  [論文、図5とその後の結論](<https://arxiv.org/pdf/2002.11761#page=5>)

- **ぶつけた粒から出た二つの光を調べる**（2024年・欧州原子核研究機構の実験チーム（CMS）・実測）

  2016〜2018年に、陽子を13 TeVでぶつけた記録を使いました。TeVは粒のエネルギーの単位です。二つの光のエネルギーと向きから、組の質量を求めます。組の数は、今の物理の予想をはっきり上回りませんでした。

  余分な向きを3つ仮定した模型で調べました。模型のエネルギー尺度の下限は11.1 TeVでした。表5の95％信頼水準での下限です。荷物を通せる向きや広さを測った数字は、まだありません。

  [実験論文、結果と表5](<https://arxiv.org/html/2405.09320v2>)

### 物理の決まりの壁

- ふつうの箱なら、外が10 cm角でも、中に入るのは多くて1 Lです。箱の厚みがあれば、さらに減ります。家ほどの置き場が続く空間の形と、開いたまま保つ条件が要ります。小さく巻かれた向きが見つかっても、物をその向きへ動かす仕組みが別に要ります。
  - [CERN夏の学校（2016）、空間の見えない向きをホースにたとえる講義、スライド12](<https://indico.cern.ch/event/521309/attachments/1318789/1977481/CERN-SS-2016-KN6.pdf#page=12>)
  - [Leeら（2020）、物の間の重力を52 μmまで探った測定、図5と結論](<https://arxiv.org/pdf/2002.11761#page=5>)
  - [CMS（2024年公開の論文）、二つの光を使った余分な次元の探索、表5](<https://arxiv.org/html/2405.09320v2>)

### 技術者の問い

<a name="toi-mienai-muki-wo-shiraberu-hidden-volume-opening"></a>

#### 問い8　小さな口につながる広い置き場を、どんな空間の形なら保てる？

空間を曲げる案なら、どこを曲げ、何で入口を保つかまで設計する必要があります。

- 越えたと言える線　外が10 cm角の入れ物を考えます。入口の先に1 Lを超える置き場が続く形を計算します。物を置いた後も入口が開く条件を示します。その形を支える物や力を実際に用意できると示せれば、仕組みの候補になります。
- 向いている人　重力の理論や、空間の形を計算する人
- 関連する研究　[空間の見えない向きを調べる](<../../kenkyu/mienai-muki-wo-shiraberu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/90>)

この部品の研究の頁　[空間の見えない向きを調べる](<../../kenkyu/mienai-muki-wo-shiraberu/README.md>)

## 4 入れた物の重さを感じない

**まだ**

### 何をする部品か

中身を支える力が、ポケットを付けた人にかからないようにします。荷物を受け渡す間も、どこが支えるかを決めます。

### 今いちばん進んだ研究・製品

- **背中の荷物を脚に沿う枠で支える**（2007年・Walsh・Endo・Herr・実測）

  36 kgの荷物を背負って歩く試作です。片足が地面に着く区間では、枠が荷物の重さの平均80％を床へ伝えました。

  床に預けると体にかかる力を減らせます。この試作で歩く時に使ったエネルギーは、普通のリュックより約10％増えました。

  [試作の論文、要約と測定結果](<https://aspirin.media.mit.edu/biomechatronics/wp-content/uploads/sites/8/2013/07/Walsh-2007_A-QUASI-PASSIVE-LEG-EXOSKELETON-FOR-LOAD-CARRYING-AUGMENTATION.pdf>)

- **背負った荷物を床へ支える棒**（2026年・黒木・吉田・長谷・実測）

  かたい棒で荷物を床に支え、肩の筋肉の働きを電気の信号で調べました。解析した7人では、肩から首の筋肉の信号の積算値が平均45.4％減りました。

  肩にかかる負担を減らせます。45.4％は筋肉の信号の差で、荷物が軽くなった割合ではありません。横に動ける幅にも課題が残りました。

  [日本機械学会の論文、要約と結果](<https://www.jstage.jst.go.jp/article/jbse/21/2/21_26-00078/_article/-char/ja>)

### 物理の決まりの壁

- 地面で止まった1 kgの荷物は、およそ9.8 Nの力で地球に引かれます。Nは押したり引いたりする力の単位です。荷物を止めておくには、上向きの力が要ります。服のポケットだけが支えるなら、その力は服から人に伝わります。
  - [NASA Glenn、地表付近の重力による速さの変化は毎秒毎秒約9.8 m、What is Microgravity?](<https://www.nasa.gov/centers-and-facilities/glenn/what-is-microgravity/>)
- 荷物を床や別の置き場で支えれば、口にかかる力は減らせます。口が動いても荷物までの経路がつながり、離れた場所が支え続ける方法は見つかっていません。
  - [NASA、宇宙ステーションで人や物が浮くわけ、What Is Microgravity?](<https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-microgravity-2/>)
  - [Walsh・Endo・Herr（2007）、背中の荷物の重さを床へ渡す試作、要約と測定結果](<https://aspirin.media.mit.edu/biomechatronics/wp-content/uploads/sites/8/2013/07/Walsh-2007_A-QUASI-PASSIVE-LEG-EXOSKELETON-FOR-LOAD-CARRYING-AUGMENTATION.pdf>)
  - [黒木・吉田・長谷（2026）、床への力の伝わり方を変えた歩行補助の試作、日本機械学会](<https://www.jstage.jst.go.jp/article/jbse/21/2/21_26-00078/_article/-char/ja>)

### 技術者の問い

<a name="toi-nimotsu-no-omosa-wo-azukeru-moving-load-handoff"></a>

#### 問い9　台で重さを支えたまま、動く受け口へ荷物を渡せる？

口が重さを受けないように、別の台で支えます。台にローラーを付け、箱を下から支えたまま口へ送ります。口が上下する時も、台の先が高さに合わせて動くようにします。

- 越えたと言える線　高さが10 cm変わる受け口を、体の代わりの台に付けます。1 kgの箱を通す間、取り付け部が下に引かれる力の増加を1 N以下にします。止めた時と動かした時の両方を満たせば、支え方の試作が一歩進みます。
- 向いている人　荷物を運ぶ機械や、力を測る装置を作る人
- 関連する研究　[荷物の重さを別の支えに預ける](<../../kenkyu/nimotsu-no-omosa-wo-azukeru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/93>)

この部品の研究の頁　[荷物の重さを別の支えに預ける](<../../kenkyu/nimotsu-no-omosa-wo-azukeru/README.md>)

## 試した結果の残し方

問いが公開されたら、その問いの GitHub に結果を書けます。
出来たこと、使った道具や条件、見せられる実例を残してください。

掲載前の試作や、研究の説明のまちがいもメールで送れます。
[試作やまちがいを送る窓口](<mailto:toraos283@gmail.com>)

問いが進んだら、図鑑の頁に結果を反映します。
載せてよいと言った人の名前を添えます。

[結果の残し方を読む](<https://github.com/imprint283-boop/himitsu-dougu/blob/main/KEKKA.md>)
