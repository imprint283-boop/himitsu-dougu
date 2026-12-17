図鑑の頁：『スモールライト』の研究室

# スモールライトの研究室

照らす、縮める、小さいまま働く、戻す。四つのうち、一番の壁はその相手だけを中まで縮めることです。

調べた日　2026年12月8日

[GitHub の作業場を見る](<https://github.com/imprint283-boop/himitsu-dougu>)

## 以前の問いを読む

<a name="toi-1"></a>

- [以前の問い1（GitHub #32）](<https://github.com/imprint283-boop/himitsu-dougu/issues/32>)

<a name="toi-2"></a>

- [以前の問い2（GitHub #33）](<https://github.com/imprint283-boop/himitsu-dougu/issues/33>)

<a name="toi-3"></a>

- [以前の問い3（GitHub #34）](<https://github.com/imprint283-boop/himitsu-dougu/issues/34>)

<a name="toi-4"></a>

- [以前の問い4（GitHub #35）](<https://github.com/imprint283-boop/himitsu-dougu/issues/35>)

<a name="toi-5"></a>

- [以前の問い5（GitHub #36）](<https://github.com/imprint283-boop/himitsu-dougu/issues/36>)

<a name="toi-6"></a>

- [以前の問い6（GitHub #37）](<https://github.com/imprint283-boop/himitsu-dougu/issues/37>)

ファンが作る非公式の図鑑。部品の分け方は、この図鑑の考えです。

## 1 狙った相手に光を当てる

**出来た**

### 何をする部品か

相手の表面に光が届くように向きと光の広がりを決めます。ここで照らした場所が、次の部品にとって縮め始める目印です。

### 今いちばん進んだ研究・製品

- **金属の狙った所に光で印を付ける加工機**（2026年・Trotec（資料の確認年）・製品仕様）

  F-160レンズを使うと、光の点の直径は約45 μm（0.045 mm）です。

  表面の小さな場所を狙えます。数値は光の点の大きさです。

  [Trotecの加工資料、F-160レンズ使用時の光の点の直径（2026年12月確認）](<https://www.troteclaser.com/en-gb/helpcenter/materials/material-usage-hints/deep-engraving-metal>)

- **発表用の赤い光の指し棒（R500）**（2021年・Logitech（仕様書の版）・製品仕様）

  メーカーの仕様書では、連続点灯時のレーザーの出力は最大1 mWです。

  手元からスクリーンに光の点を示せます。工場の加工機のように表面を削る用途ではありません。

  [Logitech R500の仕様書、脚注1（2021年版）](<https://futureisnow.logitech.com/content/dam/logitech/en/business/pdf/r500-laser-presentation-remote-data-sheet.pdf#page=2>)

### 使える条件

- 表面の狙った所に光が届けば、この部品の仕事は出来ています。レンズと狙う場所までの距離で、光の当たり方が変わります。
  - [Trotecの加工資料、F-160レンズ使用時の光の点の直径（2026年12月確認）](<https://www.troteclaser.com/en-gb/helpcenter/materials/material-usage-hints/deep-engraving-metal>)
  - [Logitech R500の仕様書、脚注1（2021年版）](<https://futureisnow.logitech.com/content/dam/logitech/en/business/pdf/r500-laser-presentation-remote-data-sheet.pdf#page=2>)

### 技術者の問い

<a name="toi-hikari-wo-shiboru-nearby-spill"></a>

#### 問い1　目当ての円の明るさを保って、隣に漏れる光を減らせる？

当てたい物の縁まで照らせるかと、隣の物に光が届く量を、同じ条件で比べます。

- 越えたと言える線　紙に同じ大きさの円を二つ描き、同じLEDをまずそのまま、次に遮光板かレンズを一つ足して照らします。距離を二通り決め、距離ごとに光源の位置と向き、測る点、周りの明るさをそろえ、両方の円の中心と縁で照度を記録します。測定のばらつきを確かめた上で、どの距離でも目当ての円の各点の照度が元と同等以上で、隣の円の照度が下がれば前進です。届かない場合は、目当ての円のどこが暗くなったか、隣のどこに光が残ったかを記録します。
- 向いている人　照明を作る人、LEDと照度計で試せる人
- 関連する研究　[狙った範囲に光を絞る](<../../kenkyu/hikari-wo-shiboru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/70>)

この部品の研究の頁　[狙った範囲に光を絞る](<../../kenkyu/hikari-wo-shiboru/README.md>)

同じ研究がつながる道具：[ビッグライト](<../../dougu/biggu-raito/README.md>)（狙った相手に光を当てる）

## 2 その相手だけを、中のつくりごと縮める

**まだ・一番の壁**

### 何をする部品か

光を受けた表面から、裏側や中の部品まで同じ物を縮めます。接している机はそのままにします。

### 今いちばん進んだ研究・製品

- **高い圧力で鉄を縮める**（1990年・Maoら・実測）

  室温でダイヤモンドの先端で押し、純鉄の試料を300 GPaを超える圧力まで測りました。圧力の単位Paは、1 m²あたりにかかる力で表します。

  鉄の体積が減ることを測りました。いくつもの材料を組んだ道具を、動くまま縮めた実験ではありません。

  [Maoら、常温での鉄の圧縮実験（1990年、論文の要約）](<https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/jb095ib13p21737>)

- **中に模様を作った土台を縮める（Implosion Fabrication）**（2018年・Oranら・実測）

  ゲルの水を抜いた試料では、横の縮み倍率は平均10.6倍（5個）、厚みは34.8倍（6個）でした。

  中の模様も縮みました。横と厚みで縮み方が違うため、両方の寸法を測る必要があります。

  [Oranら、ゲルと内部の模様を縮める実験（2018年、本文・図1）](<https://med.stanford.edu/content/dam/sm/skylarscottlab/documents/1281.full.pdf#page=1>)

- **ゲルの中の空白をほぼ同じ割合で縮める（ImpCarv）**（2026年・Yangら（MIT・フジクラなど）・実測）

  光で中に空白を作ったゲルを、液に浸す工程と乾かす工程で縮めました。よく縮む配合では、長さは最後に約13分の1になりました。

  空白の並びを使って光を制御しました。今ある時計を縮める工法とは、出発点が違います。

  [Yangら、模様を付けたゲルの収縮（2026年、著者公開の論文本文・図1と収縮率）](<https://synthneuro.org/wp-content/uploads/2026/08/2606yangFULL.pdf#page=3>)、[MIT、ゲルの空白ごと縮める研究（2026年、研究紹介）](<https://news.mit.edu/2026/powerful-shrinking-technique-could-enable-devices-compute-light-0512>)

### まだ分からない

- 光が届かない内部まで、隣の物を巻きこまずに縮める仕組みが要ります。材料を先に設計する実験が手がかりです。
  - [Oranら、ゲルと内部の模様を縮める実験（2018年、本文・図1）](<https://med.stanford.edu/content/dam/sm/skylarscottlab/documents/1281.full.pdf#page=1>)
  - [Yangら、模様を付けたゲルの収縮（2026年、本文・図1、補足図2）](<https://www.nature.com/articles/s41566-026-01896-1.pdf#page=6>)
- **同じ原子を残す案**　同じ原子とつながりを残し、間の距離まで一律に10分の1にする案には、物理の決まりの壁があります。結びつきには落ち着く距離があり、そこから強く押し縮めた状態を、ふつうの環境で保つことは出来ません。
  - [Maoら、常温での鉄の圧縮実験（1990年、論文の要約）](<https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/jb095ib13p21737>)
  - [OpenStax『大学物理』、分子を作る原子の間の距離（図9.2）](<https://openstax.org/books/university-physics-volume-3/pages/9-1-types-of-molecular-bonds>)

### 技術者の問い

<a name="toi-zairyo-wo-chijimeru-shrink-mixed-material-pipe"></a>

#### 問い2　違う材料を組んだ部品を、通り道ごと小さく作れる？

中の寸法と働きを一緒に残せる材料や縮め方を選ぶためです。

- 越えたと言える線　二つの材料で、水が通る曲がった管を作ります。試作では、三方向の長さと中の目印の間隔を、どれも元の47.5〜52.5%にすることを目指します。管に水が通り、接している台の寸法が変わらなければ前進です。
- 向いている人　材料を研究する人、細い流路を作る人
- 関連する研究　[材料ごと、小さく縮める](<../../kenkyu/zairyo-wo-chijimeru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/102>)

<a name="toi-rittai-no-mokei-minimum-opening"></a>

#### 問い3　穴と溝はどちらが先に消える？

穴が開いているように見えても、棒が通る幅は別に確かめます。造形機の画素やノズル（材料の出口）の寸法だけでは、通る穴の最小幅は決まりません。

- 越えたと言える線　同じ機械を使い、2つの縮尺で模型を各3個作ります。穴、開いた溝、細い線のそれぞれについて、残った最小の幅を表にします。
- 向いている人　造形を試す人
- 関連する研究　[材料ごと、小さく縮める](<../../kenkyu/zairyo-wo-chijimeru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/34>)

<a name="toi-zairyo-wo-chijimeru-gel-grid"></a>

#### 問い4　小さくなっても形を保てる？

全体の大きさが小さくなっても、つぶれた方向があれば、形が保たれたとは言いにくくなります。

- 越えたと言える線　ゲルの中に立体格子（線が立体的に規則正しく並んだ構造）を作って調べます。3方向の縮小率と10か所の格子間隔を測ります。各方向の縮小率が、平均から5%以内に収まることを示します。
- 向いている人　材料を研究する人
- 関連する研究　[材料ごと、小さく縮める](<../../kenkyu/zairyo-wo-chijimeru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/35>)

この部品の研究の頁　[材料ごと、小さく縮める](<../../kenkyu/zairyo-wo-chijimeru/README.md>)、[立体の模型を作る](<../../kenkyu/rittai-no-mokei/README.md>)

同じ研究がつながる道具：[やりくりアリ](<../../dougu/yarikuri-ari/README.md>)（動く仕掛けまで作って仕上げる）

## 3 小さい間も、本人や道具が働く

**まだ**

### 何をする部品か

縮んだ本人の体温、呼吸、神経の働きを保ちます。時計なら、歯車がかみ合い、針を動かす力を伝え続けます。

### 今いちばん進んだ研究・製品

- **とても小さな哺乳類が体を温める**（1997年・Fonsら・実測）

  コビトジャコウネズミの成体7匹（平均2.4 g）が、活動を落とした後に体を温め直す様子を測りました。体温が約17 ℃になるまでは、主に熱を作る脂肪（褐色脂肪）が働きました。その後は筋肉も熱を作ります。

  小さな体が熱を作る実例です。縮んだ人の体温や呼吸を保った実験ではありません。

  [Fonsら、コビトジャコウネズミの体温の回復と呼吸（1997年、論文の要約）](<https://pubmed.ncbi.nlm.nih.gov/9192497/>)、[日本哺乳類学会『世界哺乳類標準和名目録』、コビトジャコウネズミ](<https://www.jstage.jst.go.jp/article/mammalianscience/58/Supplement/58_S1/_pdf#page=37>)

- **虫ほどの大きさで飛ぶロボット（RoboBee X-Wing）**（2019年・Jafferisら・実測）

  光を電気に変える部品を積んだ259 mgの機体が、強い照明の下で電源の線なしに飛びました。

  小さくても飛べる設計の例です。大きかった機体を縮めた結果ではありません。

  [ハーバード大学、JafferisらのRoboBeeの飛行（2019年、研究紹介と映像）](<https://seas.harvard.edu/news/robobee-flies-solo>)

### 人の体の壁

- **人の体**　同じ形で長さを10分の1にすると、体積に対する表面積は10倍です。体温は、周りに熱を渡す量と体が熱を作る量で変わります。呼吸や神経に必要な条件は、寸法の計算だけでは決まりません。
  - [Fonsら、コビトジャコウネズミの体温の回復と呼吸（1997年、論文の要約）](<https://pubmed.ncbi.nlm.nih.gov/9192497/>)
  - [OpenStax『生物学』、体の大きさと表面積・体積の関係（図24.5）](<https://openstax.org/books/biology-ap-courses/pages/24-1-animal-form-and-function>)
- **機械**　歯車なら、歯のかみ合いと力の伝わり方が必要です。小さな機械を一から作るときは、電源や動く部品もその大きさに合わせて設計します。
  - [ハーバード大学、JafferisらのRoboBeeの飛行（2019年、研究紹介と映像）](<https://seas.harvard.edu/news/robobee-flies-solo>)

### 技術者の問い

<a name="toi-ookisa-to-karada-warm-small-model"></a>

#### 問い5　小さな体の模型を、同じ温かさに保つには何を変える？

小さい体を保温するために、熱を作る量や逃がさない工夫を設計できます。

- 越えたと言える線　同じ形で長さが半分の模型を作り、元の模型とともに室温20 ℃に置きます。小さい方の発熱量や断熱材の厚みを選びます。両方の中の温度を34〜36 ℃に10分保てる組み合わせができれば前進です。温度と時間は試作の目標です。
- 向いている人　伝熱を研究する人、生き物の体温を研究する人
- 関連する研究　[大きさが変わると、体の働きはどう変わるか](<../../kenkyu/ookisa-to-karada/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/97>)

<a name="toi-rittai-no-mokei-miniature-motion"></a>

#### 問い6　小さなまま、元と同じ動きをする？

見た目を保てる縮尺と、機能を保てる縮尺を分けて確かめます。

- 越えたと言える線　動く部品が1つある非電動の模型を使います。縮めた後、可動範囲（部品が動ける範囲）と100回の作動結果を、元の物の記録と並べて残します。
- 向いている人　機械設計をする人
- 関連する研究　[大きさが変わると、体の働きはどう変わるか](<../../kenkyu/ookisa-to-karada/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/37>)

この部品の研究の頁　[大きさが変わると、体の働きはどう変わるか](<../../kenkyu/ookisa-to-karada/README.md>)、[立体の模型を作る](<../../kenkyu/rittai-no-mokei/README.md>)

同じ研究がつながる道具：[ビッグライト](<../../dougu/biggu-raito/README.md>)（大きい間も、本人や物が働ける）、[やりくりアリ](<../../dougu/yarikuri-ari/README.md>)（動く仕掛けまで作って仕上げる）

## 4 小さい間の変化を保って、元に戻る

**まだ**

### 何をする部品か

小さい間に起きた変化を残し、同じ人や道具を元の大きさに戻します。時計なら、進んだ針の位置を残したまま時を刻みます。

### 今いちばん進んだ研究・製品

- **光を消すと元の大きさに戻るゲル粒**（2019年・Zhaoら・実測）

  近赤外線（目に見えない光）で粒を温めると、体積が元の約30%になりました。消灯後に膨らむ動きは10回くり返せました。

  同じ粒で体積は戻りました。中の目印の位置や、機械の働きが戻るかは測っていません。

  [Zhaoら、光を当てたゲル粒の収縮と回復（2019年、本文・図4）](<https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/advs.201901280#page=4>)

- **温度を変えると何度も縮み、膨らむゲル**（2023年・Kamadaら・実測）

  液の温度を70 ℃と5 ℃で10回切り替え、ゲルの長さを調べました。縮み方と膨らみ方に大きな変化はありませんでした。

  戻り方を繰り返し測れます。光だけで切り替えた実験ではありません。

  [Kamadaら、温度で縮み、膨らむゲル（2023年、本文・図3）](<https://www.mdpi.com/1420-3049/28/13/5274>)

### まだ分からない

- 体積が戻る材料でも、それだけでは中の配置が同じか分かりません。今ある人や道具を戻して、縮んでいた間の変化と働きを両方残す仕組みが要ります。
  - [Zhaoら、光を当てたゲル粒の収縮と回復（2019年、本文・図4）](<https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/advs.201901280#page=4>)
  - [Kamadaら、温度で縮み、膨らむゲル（2023年、本文・図3）](<https://www.mdpi.com/1420-3049/28/13/5274>)

### 技術者の問い

<a name="toi-zairyo-wo-chijimeru-preserve-valve-state"></a>

#### 問い7　縮めた部品を戻す時、小さい間に開いた通り道も残せる？

大きさと、途中で変えた状態の両方を戻す仕組みに近づけます。

- 越えたと言える線　曲がった管と開け閉めできる栓を一体にした試料を作ります。縮めた間に栓を開け、試料を元の大きさに戻します。戻した後の三方向の寸法と内部の目印3組の間隔が元の値の±5%以内で、開けた栓を通って水が流れ、栓を閉じると止まれば前進です。
- 向いている人　伸び縮みする材料を研究する人、流路や弁を作る人
- 関連する研究　[材料ごと、小さく縮める](<../../kenkyu/zairyo-wo-chijimeru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/101>)

<a name="toi-oritatande-chiisaku-fold-fatigue"></a>

#### 問い8　同じ形に、何度でも戻れる？

収納に使うなら、繰り返しても同じように使えるかが気になります。一度元に戻るかに加え、何度もたたんだときの変化を見ます。

- 越えたと言える線　同じ折り構造を、たたんで広げる動きで100回往復させます。初回と100回目に開いた幅の差が2%以内に収まり、折り目が破損しなければ条件を満たします。
- 向いている人　材料・機構を作る人
- 関連する研究　[材料ごと、小さく縮める](<../../kenkyu/zairyo-wo-chijimeru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/36>)

この部品の研究の頁　[材料ごと、小さく縮める](<../../kenkyu/zairyo-wo-chijimeru/README.md>)、[折りたたんで小さくする](<../../kenkyu/oritatande-chiisaku/README.md>)

同じ研究がつながる道具：[四次元ポケット](<../../dougu/yojigen-pocket/README.md>)（口より大きな物を通す）

## 試した結果の残し方

問いが公開されたら、その問いの GitHub に結果を書けます。
出来たこと、使った道具や条件、見せられる実例を残してください。

掲載前の試作や、研究の説明のまちがいもメールで送れます。
[試作やまちがいを送る窓口](<mailto:toraos283@gmail.com>)

問いが進んだら、図鑑の頁に結果を反映します。
載せてよいと言った人の名前を添えます。

[結果の残し方を読む](<https://github.com/imprint283-boop/himitsu-dougu/blob/main/KEKKA.md>)
