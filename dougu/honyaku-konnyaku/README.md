図鑑の頁：『ほんやくコンニャク』の研究室

# ほんやくコンニャクの研究室

声を拾ってから相手に返すまで、部品ごとに研究、作るときの壁、次に試せる問いをまとめました。

調べた日　2026年12月8日

[GitHub の作業場を見る](<https://github.com/imprint283-boop/himitsu-dougu>)

## 以前の問いを読む

<a name="toi-1"></a>

- [以前の問い1（GitHub #1）](<https://github.com/imprint283-boop/himitsu-dougu/issues/1>)

<a name="toi-2"></a>

- [以前の問い2（GitHub #2）](<https://github.com/imprint283-boop/himitsu-dougu/issues/2>)

<a name="toi-3"></a>

- [以前の問い3（GitHub #3）](<https://github.com/imprint283-boop/himitsu-dougu/issues/3>)

<a name="toi-4"></a>

- [以前の問い4（GitHub #4）](<https://github.com/imprint283-boop/himitsu-dougu/issues/4>)

<a name="toi-5"></a>

- [以前の問い5（GitHub #5）](<https://github.com/imprint283-boop/himitsu-dougu/issues/5>)

<a name="toi-6"></a>

- [以前の問い6（GitHub #6）](<https://github.com/imprint283-boop/himitsu-dougu/issues/6>)

<a name="toi-7"></a>

- [以前の問い7（GitHub #7）](<https://github.com/imprint283-boop/himitsu-dougu/issues/7>)

ファンが作る非公式の図鑑。部品の分け方は、この図鑑の考えです。

## 1 相手の声を聞き取る

**出来た**

### 何をする部品か

拾った声から、話したとおりの言葉の並びを作ります。聞き落とした名前や数は、訳す部品にも渡りません。

### 今いちばん進んだ研究・製品

- **声を文字に書き取る研究（Whisper large-v2）**（2022年・OpenAIのラドフォードら・計算機での実験）

  読み上げの試験（FLEURS）で、英語の単語の誤り率は4.5%、日本語の文字の誤り率は5.3%でした。

  書き取れる言葉でも、自然な会話や雑音下での成績は別に確かめる必要があります。

  [論文の公開版・付録D.2.4](<https://cdn.openai.com/papers/whisper.pdf#page=24>)、[公開コードとモデル](<https://github.com/openai/whisper>)

- **録音の少ない言葉まで広げる研究（MMS）**（2024年・Metaのプラタップら・計算機での実験）

  1,107言語対応の仕組みを、比較先と共通する54言語で試しました。聞き違いなどの誤りは平均18.7%でした。一部は単語の代わりに文字で数えています。

  対応する言葉は増えました。1,107言語それぞれの成績は、この平均からは分かりません。

  [論文・表3と比較の条件](<https://www.jmlr.org/papers/volume25/23-1318/23-1318.pdf#page=21>)、[公開コードとモデル](<https://github.com/facebookresearch/fairseq/tree/main/examples/mms>)

### 技術の壁

- 録音が少ない言葉や、何人も話す場所では、名前や数を拾う精度を上げる必要があります。
  - [ラドフォードら（2022年公開）、読み上げ音声を書き取る実験・表13](<https://cdn.openai.com/papers/whisper.pdf#page=24>)
  - [プラタップら（2024年）、1,107言語の書き取りと比較・表3](<https://www.jmlr.org/papers/volume25/23-1318/23-1318.pdf#page=21>)

### 技術者の問い

<a name="toi-koe-wo-moji-ni-low-resource-names-and-numbers"></a>

#### 問い1　お手本の録音が少ない言葉で、名前と数を拾える？

聞き違えた名前や数を、そのまま訳す失敗を減らします。

- 越えたと言える線　協力を得られる一つの言葉で、短い録音と名前・数の一覧を加えます。学習に入れていない話し手の会話で、追加前より名前と数の誤りを半分以下にするのが目標です。
- 向いている人　音声認識を作る人、その言葉を使う人
- 関連する研究　[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/83>)

<a name="toi-kaiwa-no-oto-wo-wakeru-noisy-shop"></a>

#### 問い2　にぎやかな店でも通じるか



- 越えたと言える線　静かな部屋とにぎやかな店で、同じ会話を試します。結果を並べて比べられる形にします。使った道具の名前と日付も記録します。
- 向いている人　だれでも。売っている製品でも試せる
- 関連する研究　[聞きたい声だけを拾う](<../../kenkyu/kaiwa-no-oto-wo-wakeru/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/3>)

この部品の研究の頁　[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)、[聞きたい声だけを拾う](<../../kenkyu/kaiwa-no-oto-wo-wakeru/README.md>)

同じ研究がつながる道具：[会いたいヒト回転寿司](<../../dougu/aitai-hito-kaiten-zushi/README.md>)（声の注文を聞き取る）、[グルメテーブルかけ](<../../dougu/gurume-teeburu-kake/README.md>)（食べたい料理を聞き取って、一つに決める）、[あつまれホイッスル](<../../dougu/atsumare-hoissuru/README.md>)（言ったことを、次のひと吹きに結び付ける）

## 2 意味を、別の言葉に置きかえる

**とちゅう**

### 何をする部品か

話の前後から意味を選び、聞き手の言葉に直します。言葉が聞き取れていても、この部品がなければ別の言葉にできません。

### 今いちばん進んだ研究・製品

- **多くの言葉を文字で訳す研究（NLLB-200）**（2024年・Metaの研究チーム・計算機での実験）

  200の言葉で、どの言葉からどの言葉へ訳すかを4万通り以上試しました。前の一番の方式と比べた試験（101の言葉、約1万通り）では、人の訳と単語の並びがどれだけ合うかの点数（spBLEU）が、平均16.7点から24.0点へ、約7.3点上がりました。

  文字の翻訳を広げる手がかりです。会話の冗談や声でのやり取りまで出来た数字ではありません。

  [Nature 論文本文・翻訳の比較](<https://www.kheafield.com/papers/facebook/nllb_nature.pdf#page=3>)、[公開コードと学習済みモデル](<https://github.com/facebookresearch/fairseq/tree/nllb>)

- **決まった言い回しを、意味で訳す研究**（2023年・リウ・チョードリー・ノイビッグ・計算機での実験）

  仏語・フィンランド語・日本語の約4,000文で試しました。似た用例を引くなどの工夫で、日本語の言い回しの正答率が約4.5ポイント上がりました。

  決まった言い回しに効く方法です。前後の会話を読んで皮肉を見分ける課題は残ります。

  [論文・自然な言い回しの実験](<https://aclanthology.org/2023.emnlp-main.933.pdf>)

### 技術の壁

- 少ない用例で訳せる言葉を広げる課題が残ります。言い回しでは、直前の発言を手がかりとして訳に取り込む設計も要ります。
  - [Meta（2024年）、文字で約200言語を訳す論文・表3](<https://doi.org/10.1038/s41586-024-07335-x>)
  - [リウら（2023年）、言い回しの意味を訳すための用例と学習](<https://aclanthology.org/2023.emnlp-main.933.pdf>)

### 技術者の問い

<a name="toi-kotoba-wo-yakusu-context-idioms"></a>

#### 問い3　前のやり取りを使い、言い回しの意味を残せる？

同じ言葉でも、直前の話によって意味が変わる時に効きます。

- 越えたと言える線　直前の発言と、似た言い回しの用例を渡す訳し方を作ります。同じ表現を二つの意味で使う例を30組集めます。訳を読んだ人に、二つとも正しく意味が伝わった組を数えます。前の発言を渡さない方式より、6組以上増やすのが目標です。
- 向いている人　翻訳ソフトを作る人、日英の言い回しに詳しい人
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/87>)

<a name="toi-kotoba-wo-yakusu-dialect-sentences"></a>

#### 問い4　方言を1つ、訳せるようにする



- 越えたと言える線　1つの方言の文20個を訳します。訳した結果と、どこで間違えたかを一覧にします。
- 向いている人　その方言を話す人と、技術者
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/4>)

<a name="toi-kotoba-wo-yakusu-pragmatic-examples"></a>

#### 問い5　「通じたのに伝わらなかった」を集める



- 越えたと言える線　実際にあった例を10個集めます。どの言葉で、どんな場面だったかも記録します。
- 向いている人　だれでも
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/7>)

この部品の研究の頁　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)

## 3 待たずに話す

**とちゅう**

### 何をする部品か

どこまで聞けば、訳を出してよいかを決めます。全文を毎回待つと、相手が返事を始めるのも遅くなります。

### 今いちばん進んだ研究・製品

- **話の途中から声で訳す研究（SeamlessStreaming）**（2023年・Metaのシームレス研究チーム・計算機での実験）

  読み上げの試験（FLEURS）で、元の声と訳の声が終わる時刻を比べました。訳の終わりは、英語への訳で平均2.79秒、英語からの訳で4.64秒遅れました。訳を出すしきい値は0.5です。

  これは何種類かの言葉の平均です。日英だけの遅れや、聞き手が用件を理解した時刻は分かりません。

  [論文・5.2.3節と表30](<https://arxiv.org/html/2312.05187#S5.SS2.SSS3>)、[公開コードと音声の例](<https://github.com/facebookresearch/seamless_communication>)

- **次の言葉を予想して訳す研究（STACL）**（2019年・マら・計算機での実験）

  中国語から英語への文字の翻訳を人が評価しました。3語分待つ設定で予想した語の55.4%、7語分待つ設定で66.7%が正解でした。

  待つ長さで翻訳の正しさが変わる例です。日英の会話の速さや正答率を測った値ではありません。

  [論文・6.3節と表2](<https://arxiv.org/html/1810.08398#S6.SS3>)

### 言葉の仕組みの壁

- 聞こえた部分が同じで、最後だけで意味が変わる場合、違いが聞こえるまで訳の意味は決まりません。
  - [マら（2018年公開、2019年刊行）、読みながら訳して先を予想する実験・6.3節と表2](<https://arxiv.org/html/1810.08398#S6.SS3>)
- **作るときの課題**　確定した部分だけを先に出し、あとで分かる部分だけを待たせるようにします。
  - [Meta（2023年）、読み上げを途中から声で訳す実験・5.2.3節と表30](<https://arxiv.org/html/2312.05187#S5.SS2.SSS3>)
  - [マら（2018年公開、2019年刊行）、読みながら訳して先を予想する実験・6.3節と表2](<https://arxiv.org/html/1810.08398#S6.SS3>)

### 技術者の問い

<a name="toi-kotoba-wo-yakusu-early-speech-correction"></a>

#### 問い6　分かった所から声に出し、思い違いはすぐ直せる？

文末で打ち消す日本語でも、聞き手が途中で返事を考えられます。

- 越えたと言える線　決まった部分を先に声にし、意味が変わりうる所を待つ仕組みを作ります。早とちりには短い訂正を返します。最後の肯定・否定だけが違う日本語30組を英語に訳します。話し始めから、聞き手が用件を正しく言い直すまでを比べます。全文を待つ方式より中央値で1秒縮め、最後に意味を取り違える件数を増やさないのが目標です。
- 向いている人　同時通訳の仕組み、音声の会話を作る人
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/88>)

<a name="toi-honyaku-konnyaku-live-conversation"></a>

#### 問い7　最初の案を動かす



- 越えたと言える線　二人がスマホにもキーボードにも触らずに、聞いて答えるやり取りを3回ずつ続けます。その様子を動画か録音で残します。使った部品の名前も記録します。
- 向いている人　プログラムを書ける人
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/1>)

<a name="toi-kotoba-wo-yakusu-finish-to-speech"></a>

#### 問い8　待ち時間を測って、縮める



- 越えたと言える線　話し終わってから、訳の声が出始めるまでの秒数を測ります。同じ10個の文を使い、結果を表にまとめます。最初の案より待ち時間が短くなれば、出来たと言えます。
- 向いている人　技術者
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/2>)

<a name="toi-kotoba-wo-yakusu-iwslt-latency"></a>

#### 問い9　日本語の「話の途中で訳す」を、世界の物差しで測る



- 越えたと言える線　英語と日本語の間で訳し、IWSLT と同じ物差しで遅れと訳の質を測ります。測った遅れを2秒と4秒の上限に照らし合わせます。条件ごとに、遅れが上限を下回ったかを示します。
- 向いている人　同時翻訳を測る研究者
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/5>)

この部品の研究の頁　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)

## 4 自分の声と気持ちのまま届ける

**とちゅう**

### 何をする部品か

訳した言葉を、声の高さや間も含めて音にします。この部品がなければ、話した人らしい調子を届けられません。

### 今いちばん進んだ研究・製品

- **声の感じと話し方を残す翻訳（SeamlessExpressive）**（2023年・Metaのシームレス研究チーム・計算機での実験）

  自然な発話の試験（mDRAL）で、英語への5方向を比べました。声の特徴を比べる点数（VSim）は、比較元の0.05に対して0.28でした。

  声の特徴は近づきました。聞き手に気持ちがそのまま伝わったかは、この点数からは分かりません。

  [論文・表22](<https://arxiv.org/html/2312.05187#S4.SS5.SSS3>)、[コード・評価方法と音声例](<https://github.com/facebookresearch/seamless_communication/blob/main/docs/expressive/README.md>)

- **短い録音から、本人に似た声を作る研究（VALL-E）**（2023年・ワンら（Microsoft）・計算機での実験）

  3秒の英語の録音で、同じ人に似せて別の文を読み上げました。40人分の声を聞いて比べた試験で、似かたは平均4.38点（5点満点）でした。

  初めての話し手に声を似せる手がかりです。別の言葉でも話し方や気持ちを保てるかは別の課題です。

  [論文・表3](<https://arxiv.org/html/2301.02111#S5.SS2>)、[Microsoftの音声例](<https://www.microsoft.com/en-us/research/project/vall-e-x/overview/>)

### 技術の壁

- 聞き手がだれの声か分かることと、言い方から気持ちを受け取ることは、別々に合わせる必要があります。訳すと、強く読む場所や、間を置く位置も変わります。
  - [Meta（2023年）、訳した声の似かた・話す速さ・間を比べる表22](<https://arxiv.org/html/2312.05187#S4.SS5.SSS3>)
  - [ワンら（2023年公開）、短い録音を使い本人に似た声を作る実験・表2と表3](<https://arxiv.org/html/2301.02111#S5.SS2>)

### 技術者の問い

<a name="toi-moji-wo-koe-ni-voice-and-intent"></a>

#### 問い10　誰の声かと、言い方の違いを同時に残せる？

訳した声から、どの人がどんなつもりで言ったかを伝えます。

- 越えたと言える線　本人の許可を得た声で、訳の強さと間を変える仕組みを作ります。「心からのお礼」と「皮肉」を含む初見の30発話を使います。聞き手が元の声と同じ人・同じつもりを24件以上で選べるのが目標です。
- 向いている人　声を作る人、音声の聞こえ方を調べる人
- 関連する研究　[文字を声にする](<../../kenkyu/moji-wo-koe-ni/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/91>)

この部品の研究の頁　[文字を声にする](<../../kenkyu/moji-wo-koe-ni/README.md>)

## 5 食べるだけで、頭の中で分かる

**まだ・一番の壁**

### 何をする部品か

食べるだけで、外の声を拾い、訳を頭へ届けます。相手にもこちらの返事が届くよう、外との行き来が要ります。

### 今いちばん進んだ研究・製品

- **話そうとした言葉を、脳の信号から読む研究**（2023年・ウィレットら・実測）

  脳に置いた小さな電極で、1人が話そうとした時の信号を測りました。1分に62語で文字にしました。約12万5,000語を候補にした時の単語誤り率は23.8%でした。

  本人の発話を外へ取り出す方向の研究です。相手から来た訳を脳へ送る方法は示していません。

  [論文・要約、図2と表1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10468393/>)

- **脳の血流の変化から、聞いた話の大意を読む研究**（2023年・タンら・実測）

  3人が話を聞く時の脳の血流を、装置で記録しました。一人ずつ、自然に語られた物語を聞いた約16時間分の記録で学習しました。

  聞いた話を別の言い方で取り出せる例がありました。記録する装置と本人ごとの学習が要ります。新しい意味を送る方向は試していません。

  [論文・図1と研究方法](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11304553/>)

### まだ分からない

- 入り口の壁は、外の声を拾うしくみを食べられる形でどう持つかです。出口の壁は、音や文字を使わず、まだ知らない用件の意味をどう届けるかです。読み取りの実験から、そのまま逆向きに働くとは言えません。
  - [ウィレットら（2023年）、脳の信号から意図した発話を文字にする実験](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10468393/>)
  - [タンら（2023年）、脳の記録から聞いた話の大意を読む研究・図1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11304553/>)
  - [米国国立糖尿病・消化器・腎疾病研究所、食べ物の消化の仕組み](<https://www.niddk.nih.gov/health-information/digestive-diseases/digestive-system-how-it-works>)

### 技術者の問い

<a name="toi-kotoba-no-imi-to-nou-brain-paraphrases"></a>

#### 問い11　言い方が変わっても、同じ意味を拾う仕組みを作れる？

意味を届ける仕組みを考える前に、音と意味の手がかりを切り分けます。

- 越えたと言える線　研究利用に同意がある公開記録で、同じ意味の言い換えを一組として教えます。脳の記録から、その意味に合う文を選ぶ仕組みを作ります。教えていない人と文で、同じ意味を選ぶ成績が、音の特徴だけを手がかりに学んだ方法を上回れば前進です。
- 向いている人　言葉を理解する脳の働きや、信号を調べる研究者
- 関連する研究　[言葉の意味と脳の合図](<../../kenkyu/kotoba-no-imi-to-nou/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/86>)

この部品の研究の頁　[言葉の意味と脳の合図](<../../kenkyu/kotoba-no-imi-to-nou/README.md>)、[ねらった記憶を作る](<../../kenkyu/kioku-wo-kakikomu/README.md>)

同じ研究がつながる道具：[アンキパン](<../../dougu/anki-pan/README.md>)（頭の中に記憶を書き込む）、[人生やりなおし機](<../../dougu/jinsei-yarinaoshi-ki/README.md>)（届いた記憶と力を、その年齢の本人の脳で使えるようにする）、[もしもボックス](<../../dougu/moshimo-box/README.md>)（場面の人が新しい決まりで当たり前に動き、使った本人は違いに気づける）

## 試した結果の残し方

問いが公開されたら、その問いの GitHub に結果を書けます。
出来たこと、使った道具や条件、見せられる実例を残してください。

掲載前の試作や、研究の説明のまちがいもメールで送れます。
[試作やまちがいを送る窓口](<mailto:toraos283@gmail.com>)

問いが進んだら、図鑑の頁に結果を反映します。
載せてよいと言った人の名前を添えます。

[結果の残し方を読む](<https://github.com/imprint283-boop/himitsu-dougu/blob/main/KEKKA.md>)
