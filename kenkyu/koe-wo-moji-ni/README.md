図鑑の頁：研究『声を文字にする』

# 声を文字にする

話した声を、機械が聞き取って文にする

調べた日　2026年12月7日

## 何を解く研究か

人が話した言葉を、録音から文字にする研究です。どれだけ正しく文字にできたかは、実際に話した文と機械が出した文を見比べて測ります。

## 今どこまで来た？

多くの言葉を文字にしたり、大量の録音から学んだりする仕組みがあります。MMS（多くの言語の音声を扱う仕組み）は、1,107言語を扱います。音声認識（声を文字にすること）と音声合成（文字から声を作ること）の両方ができます。Whisper の訓練には、68万時間の音声が使われました。

## いちばん進んだ仕組み

### wav2vec 2.0

2020年 · Facebook AI など

声を文字にする仕組みを学ばせる方法です。書き起こしが付いていない音声も、学習に使えます。まず、正解の文字が付いていない音声から特徴を学びます。次に、文字が付いている少量の音声を使って調整します。LibriSpeech（朗読の音声データ）の試験には、53,000時間のラベル（正解の書き起こし）なし音声を使いました。ラベル付きの音声は、10分使いました。clean（比較的聞き取りやすい区分）の単語誤り率は4.8%でした。other（聞き取りがより難しい区分）では8.2%でした。

- [論文・評価](<https://arxiv.org/html/2006.11477>)

### Whisper

2022年 · OpenAI

長い時間の録音を使って作った、声を文字にする仕組みもあります。OpenAI が2022年に発表しました。訓練には68万時間の音声を使いました。そのうち、英語以外の96の言葉の音声は11.7万時間です。手元の機械だけで動かす版もあります。

- [論文](<https://arxiv.org/abs/2212.04356>)
- [whisper.cpp](<https://github.com/ggml-org/whisper.cpp>)
- [faster-whisper](<https://github.com/SYSTRAN/faster-whisper>)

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

- [ほんやくコンニャク](<../../dougu/honyaku-konnyaku/README.md>)／外国の人と、声で話せる　拾った声を文字の文にして、翻訳に渡せるようにします。
- [ほんやくコンニャク](<../../dougu/honyaku-konnyaku/README.md>)／世界じゅうの、どの言葉でも　翻訳する前に、録音が少ない言葉をどこまで文字にできるかを調べます。

## この研究に関わる問い

### [最初の案を動かす](<../../dougu/honyaku-konnyaku/README.md#toi-1>)

ほんやくコンニャク

- 出来たと言える条件　二人がスマホにもキーボードにも触らずに、聞いて答えるやり取りを3回ずつ続けます。その様子を動画か録音で残します。使った部品の名前も記録します。
- 向いている人　プログラムを書ける人
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/1>)

### [待ち時間を測って、縮める](<../../dougu/honyaku-konnyaku/README.md#toi-2>)

ほんやくコンニャク

- 出来たと言える条件　話し終わってから、訳の声が出始めるまでの秒数を測ります。同じ10個の文を使い、結果を表にまとめます。最初の案より待ち時間が短くなれば、出来たと言えます。
- 向いている人　技術者
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/2>)

### [にぎやかな店でも通じるか](<../../dougu/honyaku-konnyaku/README.md#toi-3>)

ほんやくコンニャク

- 出来たと言える条件　静かな部屋とにぎやかな店で、同じ会話を試します。結果を並べて比べられる形にします。使った道具の名前と日付も記録します。
- 向いている人　だれでも。売っている製品でも試せる
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/3>)

### [方言を1つ、訳せるようにする](<../../dougu/honyaku-konnyaku/README.md#toi-4>)

ほんやくコンニャク

- 出来たと言える条件　1つの方言の文20個を訳します。訳した結果と、どこで間違えたかを一覧にします。
- 向いている人　その方言を話す人と、技術者
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/4>)

## GitHub で案と試した記録を見る

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E5%A3%B0%E3%82%92%E6%96%87%E5%AD%97%E3%81%AB%E3%81%99%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E5%A3%B0%E3%82%92%E6%96%87%E5%AD%97%E3%81%AB%E3%81%99%E3%82%8B%E3%80%91&labels=%E6%8A%80%E8%A1%93%3A%E5%A3%B0%E3%82%92%E6%96%87%E5%AD%97%E3%81%AB%E3%81%99%E3%82%8B&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E5%A3%B0%E3%82%92%E6%96%87%E5%AD%97%E3%81%AB%E3%81%99%E3%82%8B%E3%80%8F%0A%0A>)
- [試した記録を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/koe-wo-moji-ni/>)

GitHub の作業場は、いまは非公開です。
