[図鑑の研究「声を文字にする」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-koe-wo-moji-ni>)

# 声を文字にする

## この研究に関わる問い

### [最初の案を動かす](<#toi-honyaku-konnyaku-live-conversation>)

#### 前の人がつまずいた所

- 機械音声で6発話は止まらず進みましたが、別のAIの判定で意味が合ったのは6件中4件で、事前に決めた5件に届きませんでした。正しく書き取った「まっすぐ行って」を「横になって」と訳した例があります。発話の終了から訳の声までは6.7〜8.6秒でした。文中の0.6秒以上の間で後ろの言葉が落ちたため、該当するせりふを短くして測り直しました。人の声での通し試験はこれからです。 [試す前の条件](<https://github.com/imprint283-boop/himitsu-dougu/issues/1#issuecomment-7483022073>)、[試した結果](<https://github.com/imprint283-boop/himitsu-dougu/issues/1#issuecomment-7484160982>)、[発話ごとの実行ログ](<https://github.com/imprint283-boop/himitsu-dougu/blob/767e62daecdd170f2c116254ac6922c361bd0846/dougu/honyaku-konnyaku/an1/kekka/log.json>)

#### あなたなら何を試せるか

- **資料を読んで試す**　記録の6発話を原文・書き起こし・訳の順に並べ、意味が崩れた箇所を通し試験のコメントに書いてみてください。
- **コードや装置を動かして試す**　公開手順で機械音声の6発話を再現し、続けて二人がマイクで3回ずつ応答した録音と使用部品を残してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/1>)

### [にぎやかな店でも通じるか](<#toi-kaiwa-no-oto-wo-wakeru-noisy-shop>)

#### あなたなら何を試せるか

- **資料を読んで試す**　会話の台本を一つ選び、静かな部屋と店で照合する用件や数字に印を付けてみてください。
- **コードや装置を動かして試す**　使う道具をそろえ、静かな部屋とにぎやかな店で同じ台本を話し、聞き取れなかった箇所と日付を並べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/3>)

### [3人が続けて頼んでも、だれに何を作るか取り違えず書き取れる？](<#toi-kikikaeshite-erabu-three-diners>)

#### あなたなら何を試せるか

- **資料を読んで試す**　家で「あったかいの」のように、それだけでは決められない言い方を10個集め、何を聞き返すか書きます。
- **コードや装置を動かして試す**　同じ30場面を二つの方式に通し、正しい組、聞き返し、保留、根拠なく確定した数を分けて数えます。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/127>)

### [お手本の録音が少ない言葉で、名前と数を拾える？](<#toi-koe-wo-moji-ni-low-resource-names-and-numbers>)

#### あなたなら何を試せるか

- **資料を読んで試す**　協力を得られる言葉の原文と書き起こしを読み比べ、名前と数の誤りだけを数える基準を作ってみてください。
- **コードや装置を動かして試す**　一覧と録音を加える前後の仕組みに、追加に使っていない話者の同じ音声を通し、名前と数の誤りを比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/83>)

### [話し声が重なっても、名前と町を取り違えずに渡せるか](<#toi-koe-wo-moji-ni-overlapping-names-and-towns>)

#### あなたなら何を試せるか

- **資料を読んで試す**　呼びかけの台本を読み、名前だけ合う、町だけ合う、誤ったまま確定する場合を別々に印付けしてみてください。
- **コードや装置を動かして試す**　声を同程度の強さで重ねた未使用の60件を公開2モデルと試作に入力し、両方正しい件と誤確定した件を数えてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/84>)

### [続けて話題を替えた時、両方を順どおり渡せたのは何組？](<#toi-koe-wo-moji-ni-tsugi-no-wadai>)

#### あなたなら何を試せるか

- **資料を読んで試す**　レアゾンの表2を読み、一文字の違いで別の会になる例を一組書きます。
- **コードや装置を動かして試す**　録音と記録の許しを得た大人同士で、別の人に正解を預け、まず一組を手元で両方に通します。声は外に送らず、撤回分を消します。間違えたら、書き取り、話題の切り出し、前の話題の消し忘れを分けます。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/142>)

### [方言を1つ、訳せるようにする](<#toi-kotoba-wo-yakusu-dialect-sentences>)

#### あなたなら何を試せるか

- **資料を読んで試す**　話者に意味を確認できる方言の例文から、標準語の直訳では意味がずれそうな箇所を挙げてみてください。
- **コードや装置を動かして試す**　一つの方言の20文を訳し、話者が確かめた意味と並べて誤った語や用件を記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/4>)

### [待ち時間を測って、縮める](<#toi-kotoba-wo-yakusu-finish-to-speech>)

#### あなたなら何を試せるか

- **資料を読んで試す**　公開ログの時刻欄を見て、話し終わりと訳の声の出始めをどの記録から読めるか書き出してみてください。
- **コードや装置を動かして試す**　同じ10文を最初の案と変更版に通し、発話終了から訳の声が出るまでを1文ずつ表にしてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/2>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E5%A3%B0%E3%82%92%E6%96%87%E5%AD%97%E3%81%AB%E3%81%99%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E5%A3%B0%E3%82%92%E6%96%87%E5%AD%97%E3%81%AB%E3%81%99%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E5%A3%B0%E3%82%92%E6%96%87%E5%AD%97%E3%81%AB%E3%81%99%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/koe-wo-moji-ni/>)

## 何を解く研究か

話した声を、機械が聞き取って文にする

人が話した言葉を、録音から文字にする研究です。どれだけ正しく文字にできたかは、実際に話した文と機械が出した文を見比べて測ります。

調べた日　2026年12月9日

## 今どこまで来た？

多くの言語の声を文字にする仕組みや、日本語に対応した音声モデルがあります。Liquid AIの2026年の日本語モデルは、公開した評価で日本語の読み上げの文字誤り率が4.42%、テレビ音声では24.24%でした。名前と町がそろって合う割合や、同時に話す人がいる場合の成績は別に調べます。

## 問いの測り方と条件

<a name="toi-honyaku-konnyaku-live-conversation"></a>

### 最初の案を動かす

- 越えたと言える線　二人がスマホにもキーボードにも触らずに、聞いて答えるやり取りを3回ずつ続けます。その様子を動画か録音で残します。使った部品の名前も記録します。
- 向いている人　プログラムを書ける人

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-honyaku-konnyaku-live-conversation>)
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)、[文字を声にする](<../../kenkyu/moji-wo-koe-ni/README.md>)、[聞きたい声だけを拾う](<../../kenkyu/kaiwa-no-oto-wo-wakeru/README.md>)

<a name="toi-kaiwa-no-oto-wo-wakeru-noisy-shop"></a>

### にぎやかな店でも通じるか

- 越えたと言える線　静かな部屋とにぎやかな店で、同じ会話を試します。結果を並べて比べられる形にします。使った道具の名前と日付も記録します。
- 向いている人　だれでも。売っている製品でも試せる

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kaiwa-no-oto-wo-wakeru-noisy-shop>)
- 関連する研究　[聞きたい声だけを拾う](<../../kenkyu/kaiwa-no-oto-wo-wakeru/README.md>)、[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)

<a name="toi-kikikaeshite-erabu-three-diners"></a>

### 3人が続けて頼んでも、だれに何を作るか取り違えず書き取れる？

声で注文を受ける部品で、品を聞き返すと人と料理の組を取り違えにくくなるかを確かめます。米国の店舗調査は車の窓口の注文を測ったもので、3人を取り違えないかは別の試験です。

- 越えたと言える線　図鑑の試験案です。日本語の注文を30場面用意します。1場面で3人が続けて1品ずつ頼みます。うち10場面には「さっきと同じの」「あったかいの」など、その人の言葉だけでは品が決まらない注文を入れます。場面ごとに、本人が望む品と聞き返された時の返事を先に決めます。聞き返す方式と、聞き返さず最も近い品に決める方式に、同じ30場面を通します。3人全員の品が正しい場面数（30場面中）、人と料理の組が正しい数（90組中）を数えます。聞き返した回数、決まらずに残した数、決められないのに確定した数も記録します。越える線は二つで、分けて判定します。①聞き返さない方式より、正しい人と料理の組が多い。②30場面を通して、最初の注文か聞き返したあとの返事で品が一つに決まる注文は、頼んだ人と品の組をすべて正しく決めます。聞き返しても品が決まらない注文だけを保留します。人や品の取り違えと、決め手がないまま確定した数は、どちらも0です。保留は正しい組の数に入れません。
- 向いている人　日本語の声を文字にする仕組みや、会話から注文を整理する仕組みを扱う人

- [グルメテーブルかけの研究室](<../../dougu/gurume-teeburu-kake/README.md#toi-kikikaeshite-erabu-three-diners>)
- 関連する研究　[聞き返して候補を一つに絞る](<../../kenkyu/kikikaeshite-erabu/README.md>)

<a name="toi-koe-wo-moji-ni-low-resource-names-and-numbers"></a>

### お手本の録音が少ない言葉で、名前と数を拾える？

聞き違えた名前や数を、そのまま訳す失敗を減らします。

- 越えたと言える線　協力を得られる一つの言葉で、短い録音と名前・数の一覧を加えます。学習に入れていない話し手の会話で、追加前より名前と数の誤りを半分以下にするのが目標です。
- 向いている人　音声認識を作る人、その言葉を使う人

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-koe-wo-moji-ni-low-resource-names-and-numbers>)

<a name="toi-koe-wo-moji-ni-overlapping-names-and-towns"></a>

### 話し声が重なっても、名前と町を取り違えずに渡せるか

声を文字にする時に名前か町を取り違えると、次の部品が本来の相手を候補に入れられません。文全体の成績とは別に、呼びかけから名前と町を正しく渡せるかを試します。

- 越えたと言える線　図鑑の試験案です。設定に使っていない話者の呼びかけ60件に、音の強さが同程度の別の声を重ねます。架空の名前と町が両方合う回を54回以上、誤ったまま確定する回を0にします。同じ音声でLFM2.5-Audio-1.5B-JPとReazonSpeech NeMo v2をそれぞれ動かし、どちらよりも多く正答できるか比べます。
- 向いている人　日本語の音声認識を手元で動かし、雑音を重ねて正解と書き起こしを比べられる人。

- [会いたいヒト回転寿司の研究室](<../../dougu/aitai-hito-kaiten-zushi/README.md#toi-koe-wo-moji-ni-overlapping-names-and-towns>)

<a name="toi-koe-wo-moji-ni-tsugi-no-wadai"></a>

### 続けて話題を替えた時、両方を順どおり渡せたのは何組？

日本語の書き取りで文字の誤りが少なくても、二回目に前の話題を渡す失敗は見つけられません。

- 越えたと言える線　図鑑の試験案です。録音と使い方に同意した大人の、架空の会の呼びかけを使います。二回を一組にして食べ物から遊びへ、逆に遊びから食べ物へ各10組を用意します。各方向の5組には言い直しを入れ、一組終わるたびに合図のない雑談を続けます。正解は伏せます。録音ごとにレアゾンの書き取り（ReazonSpeech-k2-v2）を使います。一方は決まった言い方から話題を抜きます。もう一方は同じ書き取りから言い直しの最後を採り、合図ごとに前の欄を消します。両方に同じ時刻の模擬合図を渡します。二回とも話題、順番、合図が合った組を各10組のうち何組かで比べます。保留は正解に入れません。後者でどちらの方向も正解の組が増え、誤った話題の確定と合図なしで送った回数がともに0なら前進です。
- 向いている人　日本語の書き取りや、文から言葉を取り出す仕組みを試せる人

- [あつまれホイッスルの研究室](<../../dougu/atsumare-hoissuru/README.md#toi-koe-wo-moji-ni-tsugi-no-wadai>)

<a name="toi-kotoba-wo-yakusu-dialect-sentences"></a>

### 方言を1つ、訳せるようにする

- 越えたと言える線　1つの方言の文20個を訳します。訳した結果と、どこで間違えたかを一覧にします。
- 向いている人　その方言を話す人と、技術者

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kotoba-wo-yakusu-dialect-sentences>)
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)

<a name="toi-kotoba-wo-yakusu-finish-to-speech"></a>

### 待ち時間を測って、縮める

- 越えたと言える線　話し終わってから、訳の声が出始めるまでの秒数を測ります。同じ10個の文を使い、結果を表にまとめます。最初の案より待ち時間が短くなれば、出来たと言えます。
- 向いている人　技術者

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kotoba-wo-yakusu-finish-to-speech>)
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)、[文字を声にする](<../../kenkyu/moji-wo-koe-ni/README.md>)

## いちばん進んだ仕組み

### 日本語の音声を文字にする LFM2.5-Audio-1.5B-JP

2026年 · Liquid AI

公開された文字誤り率は、Common Voice 8の日本語試験用音声で4.42%、ReazonSpeechの試験用音声で24.24%でした。前者は読み上げ、後者はテレビ番組から取った音声です。同じ表に、比較相手のReazonSpeech NeMo v2は9.1%、11.2%とあります。呼びかけの人名と地名が両方合う割合は、この表の数字から出せません。

- [両モデルの公開評価・ASR表](<https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B-JP#asr2>)
- [比較相手の配布元](<https://huggingface.co/reazon-research/reazonspeech-nemo-v2>)

### wav2vec 2.0

2020年 · Facebook AI など

声を文字にする仕組みを学ばせる方法です。まず、書き起こしのない約53,000時間の音声で事前学習をしました。次に、正解の書き起こしが付いた10分間の音声で調整しました。この音声モデルに、単語の並びを手がかりに書き取りの候補を選ぶ言語モデルを組み合わせ、朗読音声（LibriSpeech）で試しました。単語の誤り率は、聞き取りやすい区分（test-clean）で4.8%、難しい区分（test-other）で8.2%でした。

- [論文・評価](<https://arxiv.org/html/2006.11477>)

### Whisper

2022年 · OpenAI

長い時間の録音を使って作った、声を文字にする仕組みもあります。OpenAI が2022年に発表しました。訓練には68万時間の音声を使いました。このうち、英語以外の96言語の書き取り用は11.7万時間です。英語への翻訳用には別に12.5万時間を使いました。手元の機械だけで動かす版もあります。large-v2 を読み上げの録音（FLEURS）で試すと、英語の単語の誤り率は4.2%、日本語の文字の誤り率は5.3%でした。自然な会話や雑音の中での成績は、別に確かめる必要があります。

- [論文](<https://arxiv.org/abs/2212.04356>)
- [whisper.cpp](<https://github.com/ggml-org/whisper.cpp>)
- [faster-whisper](<https://github.com/SYSTRAN/faster-whisper>)
- [論文の公開版・付録D.2.4](<https://cdn.openai.com/papers/whisper.pdf#page=24>)
- [公開コードとモデル](<https://github.com/openai/whisper>)

### MMS

2023年 · Meta

多くの言語で、声と文字の両方を扱う仕組みがあります。Meta は2023年に、聖書を読み上げた録音から作った仕組みを発表しました。1,107の言葉で、声を文字にしたり、文字を声にしたりできます。何の言語かを聞き分ける機能は、4,000以上の言葉を扱います。Meta は、MMS と Whisper の両方が対応する54言語で、読み上げ音声（FLEURS）の書き取りを比べました。54言語の誤り率を平均すると、MMS（1,107言語に対応するLSAH版に外部の言語モデルを組み合わせたもの）は18.7%、Whisper large-v2 は44.3%でした。タイ語・ラオ語・ビルマ語・クメール語では文字の誤り率を、ほかの50言語では単語の誤り率を使いました。

- [論文・表3と比較の条件](<https://www.jmlr.org/papers/volume25/23-1318/23-1318.pdf#page=21>)
- [発表](<https://ai.meta.com/blog/multilingual-model-speech-recognition/>)
- [配っている場所](<https://github.com/facebookresearch/fairseq/tree/main/examples/mms>)

### 車の窓口で声の注文を受けた店の調査

2026年 · 調査会社インタッチ・インサイト

声のAIを使っていると報告されていた米国の3チェーンのドライブスルーを、2026年6〜7月に延べ120回訪ねました。声の仕組みが注文の一部か全部を受けたのは92回で、最初から最後まで受けたのは77回です。注文全体の受付を数えた調査です。声を文字にした時の誤りや、聞き返して特定した品の正しさは、この件数からは分かりません。

- [調査の第6節と調べ方](<https://www.intouchinsight.com/blog/drive-thru-trends>)

## データと物差し

### 使えるデータ

- **Common Voice と FLEURS**　人が読み上げた録音を集めたデータや、文字にする力を比べる物差しがあります。Mozilla の Common Voice は、人が声を提供して作るデータです。読み上げの第26版は2026年6月に公開され、294言語を収録していました。第27版は9月に公開され、295言語を収録していました。FLEURS は102言語で音声認識の結果を比べる物差しです。
  - [Common Voice](<https://commonvoice.mozilla.org/>)
  - [読み上げの版と収録言語数](<https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md>)
  - [FLEURS 論文](<https://arxiv.org/abs/2205.12446>)

### どう測るか

- **文字にする正しさ**　文字にした結果を正しい文と見比べ、単語をどれだけ間違えたかを調べます。これを WER（単語誤り率）で表します。聞き違い・抜け・余分な単語の数を、元の単語数で割った値です。文字誤り率（CER）は、これを文字ごとに数えて元の文字数で割った値です。どちらも、人名と地名を正しく渡せた注文の割合とは別に扱います。

## まだ解けていない壁

- 録音が少ない言葉や方言を、どこまで正しく書き取れるかは分かりません。
- 声を文字にできる言語数と、声のまま訳せる言語数では、数えている機能が違います。

## この研究が効く道具と機能

- [ほんやくコンニャク](<../../dougu/honyaku-konnyaku/README.md>)／相手の声を聞き取る　相手の声を、訳す部品に渡せる言葉の並びにします。
- [会いたいヒト回転寿司](<../../dougu/aitai-hito-kaiten-zushi/README.md>)／声の注文を聞き取る　マイクで話した名前と地名を、会いたい人を絞る部品に渡します。聞き取れない所は分かる形で残します。
- [グルメテーブルかけ](<../../dougu/gurume-teeburu-kake/README.md>)／食べたい料理を聞き取って、一つに決める　何人かが話す注文の言葉を文字にし、だれが何を頼んだか決める部品に渡します。
- [あつまれホイッスル](<../../dougu/atsumare-hoissuru/README.md>)／言ったことを、次のひと吹きに結び付ける　続けて話題を替えた時、二つの会の話題を順に書き取り、合図に結び付ける部品へ渡します。
