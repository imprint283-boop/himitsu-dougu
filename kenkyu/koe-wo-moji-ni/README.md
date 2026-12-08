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

調べた日　2026年12月7日

## 今どこまで来た？

多くの言葉を文字にしたり、大量の録音から学んだりする仕組みがあります。MMS（多くの言語の音声を扱う仕組み）は、1,107言語を扱います。音声認識（声を文字にすること）と音声合成（文字から声を作ること）の両方ができます。Whisper の訓練には、68万時間の音声が使われました。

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

<a name="toi-koe-wo-moji-ni-low-resource-names-and-numbers"></a>

### お手本の録音が少ない言葉で、名前と数を拾える？

聞き違えた名前や数を、そのまま訳す失敗を減らします。

- 越えたと言える線　協力を得られる一つの言葉で、短い録音と名前・数の一覧を加えます。学習に入れていない話し手の会話で、追加前より名前と数の誤りを半分以下にするのが目標です。
- 向いている人　音声認識を作る人、その言葉を使う人

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-koe-wo-moji-ni-low-resource-names-and-numbers>)

<a name="toi-koe-wo-moji-ni-overlapping-names-and-towns"></a>

### 話し声が重なっても、名前と町を取り違えずに渡せるか

**どこの壁か**

「呼びかけを文字にする」から「候補を見分ける質問を作る」へ渡すのは、文字にした名前と町、聞き取れなかった箇所です。雑音で名前を別人の名前に直されると、本来の候補が消えます。候補を決める前に、聞き返せる形で渡すところを試します。

**今いちばん近い研究・実証**

- LFM2.5-Audio-1.5B-JP（Liquid AI、2026年）。公開音声の文字誤り率（書き起こしのずれを文字で数える割合）を報告しました。Common Voice 8の日本語は4.42%、テレビ音声のReazonSpeechの評価用区分は24.24%でした。 [モデルと音声認識の評価表](<https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B-JP#asr2>)
- ReazonSpeech NeMo v2（Reazon Human Interaction Lab（開発）、Liquid AI（比較表）、2026年）。同じ公開評価表には、Common Voice 8の日本語で9.1%、ReazonSpeechの評価用区分で11.2%とあります。短い呼びかけに絞った数字は、この図鑑ではまだ調べていません。 [比較の評価表](<https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B-JP>)、[ReazonSpeech の配布元](<https://huggingface.co/reazon-research/reazonspeech-nemo-v2>)

**越えたと言える線**

図鑑の試験案です。設定に使っていない話者の呼びかけ60件に、音の強さが同程度の別の声を重ねます。架空の名前と町が両方合う回を54回以上、誤ったまま確定する回を0にします。同じ音声で公開2モデルより多く正答できるか比べます。

**向いている人**

日本語の音声認識を手元で動かし、雑音を重ねて正解と書き起こしを比べられる人。 最初に読む頁は『[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)』です。

- [会いたいヒト回転寿司の研究室](<../../dougu/aitai-hito-kaiten-zushi/README.md#toi-koe-wo-moji-ni-overlapping-names-and-towns>)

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

### wav2vec 2.0

2020年 · Facebook AI など

声を文字にする仕組みを学ばせる方法です。書き起こしが付いていない音声も、学習に使えます。まず、正解の文字が付いていない音声から特徴を学びます。次に、文字が付いている少量の音声を使って調整します。LibriSpeech（朗読の音声データ）の試験には、53,000時間のラベル（正解の書き起こし）なし音声を使いました。ラベル付きの音声は、10分使いました。clean（比較的聞き取りやすい区分）の単語誤り率は4.8%でした。other（聞き取りがより難しい区分）では8.2%でした。

- [論文・評価](<https://arxiv.org/html/2006.11477>)

### Whisper

2022年 · OpenAI

長い時間の録音を使って作った、声を文字にする仕組みもあります。OpenAI が2022年に発表しました。訓練には68万時間の音声を使いました。そのうち、英語以外の96の言葉の音声は11.7万時間です。手元の機械だけで動かす版もあります。large-v2 を読み上げの録音（FLEURS）で試すと、英語の単語の誤り率は4.5%、日本語の文字の誤り率は5.3%でした。自然な会話や雑音の中での成績は、別に確かめる必要があります。

- [論文](<https://arxiv.org/abs/2212.04356>)
- [whisper.cpp](<https://github.com/ggml-org/whisper.cpp>)
- [faster-whisper](<https://github.com/SYSTRAN/faster-whisper>)
- [論文の公開版・付録D.2.4](<https://cdn.openai.com/papers/whisper.pdf#page=24>)
- [公開コードとモデル](<https://github.com/openai/whisper>)

### MMS

2023年 · Meta

多くの言語で、声と文字の両方を扱う仕組みがあります。Meta は2023年に、聖書を読み上げた録音から作った仕組みを発表しました。1,107の言葉で、声を文字にしたり、文字を声にしたりできます。何の言語かを聞き分ける機能は、4,000以上の言葉を扱います。Meta が行った比較では、間違いの割合は Whisper の半分でした。

- [発表](<https://ai.meta.com/blog/multilingual-model-speech-recognition/>)
- [配っている場所](<https://github.com/facebookresearch/fairseq/tree/main/examples/mms>)

## データと物差し

### 使えるデータ

- **Common Voice と FLEURS**　人が読み上げた録音を集めたデータや、文字にする力を比べる物差しがあります。Mozilla の Common Voice は、人が声を提供して作るデータです。読み上げの第26版は2026年6月に公開され、294言語を収録していました。第27版は9月に公開され、295言語を収録していました。FLEURS は102言語で音声認識の結果を比べる物差しです。
  - [Common Voice](<https://commonvoice.mozilla.org/>)
  - [読み上げの版と収録言語数](<https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md>)
  - [FLEURS 論文](<https://arxiv.org/abs/2205.12446>)

### どう測るか

- **文字にする正しさ**　文字にした結果を正しい文と見比べ、単語をどれだけ間違えたかを調べます。これを WER（単語誤り率）で表します。聞き違い・抜け・余分な単語の数を、元の単語数で割った値です。

## まだ解けていない壁

- 録音が少ない言葉や方言を、どこまで正しく書き取れるかは分かりません。
- 声を文字にできる言語数と、声のまま訳せる言語数では、数えている機能が違います。

## この研究が効く道具と機能

- [ほんやくコンニャク](<../../dougu/honyaku-konnyaku/README.md>)／相手の声を聞き取る　相手の声を、訳す部品に渡せる言葉の並びにします。
