[図鑑の研究「言葉を訳す」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-kotoba-wo-yakusu>)

# 言葉を訳す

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

### [前のやり取りを使い、言い回しの意味を残せる？](<#toi-kotoba-wo-yakusu-context-idioms>)

#### あなたなら何を試せるか

- **資料を読んで試す**　同じ表現でも意味が変わる用例を一組選び、訳す前にどの発言が分かれば意味を選べるか書いてみてください。
- **コードや装置を動かして試す**　同じ30組の書き起こしを、直前の発言を渡す方法と渡さない方法で訳し、二つの意味がともに伝わった組を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/87>)

### [方言を1つ、訳せるようにする](<#toi-kotoba-wo-yakusu-dialect-sentences>)

#### あなたなら何を試せるか

- **資料を読んで試す**　話者に意味を確認できる方言の例文から、標準語の直訳では意味がずれそうな箇所を挙げてみてください。
- **コードや装置を動かして試す**　一つの方言の20文を訳し、話者が確かめた意味と並べて誤った語や用件を記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/4>)

### [分かった所から声に出し、思い違いはすぐ直せる？](<#toi-kotoba-wo-yakusu-early-speech-correction>)

#### あなたなら何を試せるか

- **資料を読んで試す**　最後だけ肯定と否定が違う文を一組作り、いつ訳を言い始めれば取り違えが起きるか印を付けてみてください。
- **コードや装置を動かして試す**　同じ30組を全文待ちと先出し・訂正の二方式で訳し、用件の言い直しに要る時間と最後の取り違えを比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/88>)

### [待ち時間を測って、縮める](<#toi-kotoba-wo-yakusu-finish-to-speech>)

#### あなたなら何を試せるか

- **資料を読んで試す**　公開ログの時刻欄を見て、話し終わりと訳の声の出始めをどの記録から読めるか書き出してみてください。
- **コードや装置を動かして試す**　同じ10文を最初の案と変更版に通し、発話終了から訳の声が出るまでを1文ずつ表にしてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/2>)

### [日本語の「話の途中で訳す」を、世界の物差しで測る](<#toi-kotoba-wo-yakusu-iwslt-latency>)

#### あなたなら何を試せるか

- **資料を読んで試す**　IWSLTの同時通訳トラックの資料を読み、訳の質、遅れ、英日と日英で比べられる条件を表にしてみてください。
- **コードや装置を動かして試す**　英日と日英の同時翻訳を同じ計測手順で動かし、訳の質と遅れを記録して旧課題の2秒・4秒の線に当ててみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/5>)

### [「通じたのに伝わらなかった」を集める](<#toi-kotoba-wo-yakusu-pragmatic-examples>)

#### あなたなら何を試せるか

- **資料を読んで試す**　実際の会話から、字面は合っていても頼み事や気持ちが違って伝わった例を一つ選び、言葉と場面を添えてみてください。
- **コードや装置を動かして試す**　実例10件を表にし、発言と訳を並べ、訳文から受け取れる用件を当時の用件と照らしてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/7>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E8%A8%80%E8%91%89%E3%82%92%E8%A8%B3%E3%81%99%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E8%A8%80%E8%91%89%E3%82%92%E8%A8%B3%E3%81%99%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E8%A8%80%E8%91%89%E3%82%92%E8%A8%B3%E3%81%99%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/kotoba-wo-yakusu/>)

## 何を解く研究か

ある言葉で言った事を、別の言葉で同じ意味に言いかえる

ある言葉の意味を、別の言葉で伝える研究です。会話では、意味が決まった所から訳を出すと待ち時間を縮められます。

調べた日　2026年12月7日

## 今どこまで来た？

文字を訳す場合と声を訳す場合で、対応する言葉の数を分けて見ます。NLLB-200（多くの言葉の間で文字を訳す仕組み）は200言語の文字の翻訳を扱います。道具の頁で紹介した63言語は、Google Meet が2026年10月に発表した音声翻訳の範囲です。

## 問いの測り方と条件

<a name="toi-honyaku-konnyaku-live-conversation"></a>

### 最初の案を動かす

- 越えたと言える線　二人がスマホにもキーボードにも触らずに、聞いて答えるやり取りを3回ずつ続けます。その様子を動画か録音で残します。使った部品の名前も記録します。
- 向いている人　プログラムを書ける人

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-honyaku-konnyaku-live-conversation>)
- 関連する研究　[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)、[文字を声にする](<../../kenkyu/moji-wo-koe-ni/README.md>)、[聞きたい声だけを拾う](<../../kenkyu/kaiwa-no-oto-wo-wakeru/README.md>)

<a name="toi-kaiwa-no-oto-wo-wakeru-noisy-shop"></a>

### にぎやかな店でも通じるか

- 越えたと言える線　静かな部屋とにぎやかな店で、同じ会話を試します。結果を並べて比べられる形にします。使った道具の名前と日付も記録します。
- 向いている人　だれでも。売っている製品でも試せる

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kaiwa-no-oto-wo-wakeru-noisy-shop>)
- 関連する研究　[聞きたい声だけを拾う](<../../kenkyu/kaiwa-no-oto-wo-wakeru/README.md>)、[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)

<a name="toi-kotoba-wo-yakusu-context-idioms"></a>

### 前のやり取りを使い、言い回しの意味を残せる？

同じ言葉でも、直前の話によって意味が変わる時に効きます。

- 越えたと言える線　直前の発言と、似た言い回しの用例を渡す訳し方を作ります。同じ表現を二つの意味で使う例を30組集めます。訳を読んだ人に、二つとも正しく意味が伝わった組を数えます。前の発言を渡さない方式より、6組以上増やすのが目標です。
- 向いている人　翻訳ソフトを作る人、日英の言い回しに詳しい人

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kotoba-wo-yakusu-context-idioms>)

<a name="toi-kotoba-wo-yakusu-dialect-sentences"></a>

### 方言を1つ、訳せるようにする

- 越えたと言える線　1つの方言の文20個を訳します。訳した結果と、どこで間違えたかを一覧にします。
- 向いている人　その方言を話す人と、技術者

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kotoba-wo-yakusu-dialect-sentences>)
- 関連する研究　[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)

<a name="toi-kotoba-wo-yakusu-early-speech-correction"></a>

### 分かった所から声に出し、思い違いはすぐ直せる？

文末で打ち消す日本語でも、聞き手が途中で返事を考えられます。

- 越えたと言える線　決まった部分を先に声にし、意味が変わりうる所を待つ仕組みを作ります。早とちりには短い訂正を返します。最後の肯定・否定だけが違う日本語30組を英語に訳します。話し始めから、聞き手が用件を正しく言い直すまでを比べます。全文を待つ方式より中央値で1秒縮め、最後に意味を取り違える件数を増やさないのが目標です。
- 向いている人　同時通訳の仕組み、音声の会話を作る人

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kotoba-wo-yakusu-early-speech-correction>)

<a name="toi-kotoba-wo-yakusu-finish-to-speech"></a>

### 待ち時間を測って、縮める

- 越えたと言える線　話し終わってから、訳の声が出始めるまでの秒数を測ります。同じ10個の文を使い、結果を表にまとめます。最初の案より待ち時間が短くなれば、出来たと言えます。
- 向いている人　技術者

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kotoba-wo-yakusu-finish-to-speech>)
- 関連する研究　[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)、[文字を声にする](<../../kenkyu/moji-wo-koe-ni/README.md>)

<a name="toi-kotoba-wo-yakusu-iwslt-latency"></a>

### 日本語の「話の途中で訳す」を、世界の物差しで測る

- 越えたと言える線　英語と日本語の間で訳し、IWSLT と同じ物差しで遅れと訳の質を測ります。測った遅れを2秒と4秒の上限に照らし合わせます。条件ごとに、遅れが上限を下回ったかを示します。
- 向いている人　同時翻訳を測る研究者

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kotoba-wo-yakusu-iwslt-latency>)

<a name="toi-kotoba-wo-yakusu-pragmatic-examples"></a>

### 「通じたのに伝わらなかった」を集める

- 越えたと言える線　実際にあった例を10個集めます。どの言葉で、どんな場面だったかも記録します。
- 向いている人　だれでも

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kotoba-wo-yakusu-pragmatic-examples>)
- 関連する研究　[文字を声にする](<../../kenkyu/moji-wo-koe-ni/README.md>)

## いちばん進んだ仕組み

### NLLB-200

2024年 · Meta

多くの言葉の組み合わせを、同じ仕組みで訳す研究があります。Meta は Nature の2024年の論文で、200の言葉を訳せる仕組みを発表しました。どの言葉からどの言葉へ訳すか、約4万通りの向きに1つの仕組みで対応します。訳の出来を比べる物差し FLORES-200 も公開しています。

- [Nature 論文本文・翻訳の比較](<https://www.kheafield.com/papers/facebook/nllb_nature.pdf#page=3>)
- [配っている場所](<https://github.com/facebookresearch/fairseq/tree/nllb>)

### Seamless

2025年 · Meta

声と文字の翻訳を、まとめて扱う研究もあります。Meta は2025年の論文で、約100言語を扱う SeamlessM4T（声と文字をまとめて扱う翻訳の仕組み）を報告しました。声から声へ訳す場合、入力101言語・出力36言語に対応します。声から文字へ訳す場合は、入力101言語・出力96言語に対応します。部品をつなぐ方式と比べ、BLEU（お手本と単語の並びがどれだけ重なるかを測る点数）は声から声で最大23%高くなりました。声から文字では最大8%高くなりました。声から文字の試験では、雑音や話者の違いに対して平均約50%強いと報告しています。研究資料は非商用（商売以外で使う条件）で公開されています。

- [Nature 論文本文](<https://www.nature.com/articles/s41586-024-08359-z.pdf#page=1>)
- [配っている場所](<https://github.com/facebookresearch/seamless_communication>)

### 話の途中から声で訳す研究（SeamlessStreaming）

2023年 · Metaのシームレス研究チーム

元の声が続いている間に訳を出す研究です。読み上げの音声で、元の声が終わってから訳の声が終わるまでの時間を測りました。

- [論文・5.2.3節と表30](<https://arxiv.org/html/2312.05187#S5.SS2.SSS3>)
- [公開コードと音声の例](<https://github.com/facebookresearch/seamless_communication>)

### アッカド語を英語へ

2023年 · テルアビブ大学・アリエル大学など

粘土板に残った楔形文字（くさびの形を組み合わせた文字）の資料を、英語に訳す研究です。論文の BLEU4（末尾の数字は、採点で見る単語の並びの長さの上限）は、楔形文字を入力した場合は36.52でした。ラテン文字に転写（別の文字で書き写すこと）した資料では37.47でした。研究では、人が訳を確認して直す使い方を想定しています。

- [論文全文・表3](<https://www.researchgate.net/publication/370482228_Translating_Akkadian_to_English_with_neural_machine_translation>)

### 日本の研究

2025年 · 情報通信研究機構

日本でも、話しながら使える翻訳を研究しています。情報通信研究機構（NICT）は、研究用のアプリとして VoiceTra を配っています。31の言葉に対応しています。そのうち、実用の精度に届いたのは23の言葉です。同機構は2020年度から、同時通訳（相手が話している間に訳すこと）の研究を進めています。同時通訳は2025年の大阪・関西万博で使われました。

- [総務省の白書（令和8年版）](<https://www.soumu.go.jp/johotsusintokei/whitepaper/ja/r08/html/nd227320.html>)
- [VoiceTra](<https://voicetra.nict.go.jp/>)

### Google Meet の音声翻訳

2026年 · Google

会議の最中に、話し手に似た声で訳を出す製品があります。Google は2025年に、仕組みの構成と開発の経緯を公開しました。2026年10月22日には、同じ会議で63言語のどの組み合わせも扱う音声翻訳を発表しました。63は、製品の発表時点の言語数です。

- [製品の技術解説](<https://blog.google/products-and-platforms/products/workspace/google-meet-langauge-translation-ai/>)
- [63言語への拡大発表](<https://workspaceupdates.googleblog.com/2026/10/real-time-speech-translation-in-google-Meet-expands-to-63-languages-with-automatic-language-detection.html>)

### 文の途中で訳す研究

2018年 · STACL・英日語順研究・Hikari の各チーム

相手の話が終わる前に訳し始める研究があります。2018年に論文が公開された STACL（話の先を予想しながら訳す方法）は、話を途中まで聞いた段階で訳を出し始めます。後から来る言葉は、予想しながら訳します。2024年には、英語と日本語の語順に着目した研究も出ました。Hikari は2026年の査読前論文（専門家の審査を受ける前の論文）で、訳の遅れを取り戻す方法を報告しました。初版では、訳の質を BLEU の点数で比べました。英語から日・独・露への翻訳で最高点を報告しました。低遅延（遅れを小さくする条件）と高遅延（より大きな遅れを許す条件）の両方での結果です。9月改訂版では比較対象を増やしました。訳の遅れでは、独・露への翻訳で最小だったと報告しています。日本語への翻訳では、他と競える遅れだったと報告しています。

- [STACL](<https://arxiv.org/abs/1810.08398>)
- [英日翻訳と語順](<https://arxiv.org/abs/2406.08940>)
- [Hikari 初版](<https://arxiv.org/html/2603.11578v1>)
- [Hikari 9月改訂版](<https://arxiv.org/html/2603.11578v2>)
- [Simul-MuST-C](<https://aclanthology.org/2024.emnlp-main.1238/>)

### 決まった言い回しを、意味で訳す研究

2023年 · リウ・チョードリー・ノイビッグ

仏語・フィンランド語・日本語の約4,000文で試しました。似た用例を引くなどの工夫で、日本語の言い回しの正答率が約4.5ポイント上がりました。この試験で比べたのは決まった言い回しの訳です。会話の流れから皮肉を見分けることは別の課題です。

- [論文・自然な言い回しの実験](<https://aclanthology.org/2023.emnlp-main.933.pdf>)

### 次の言葉を予想して訳す研究（STACL）

2019年 · マら

中国語から英語への文字の翻訳を人が評価しました。3語分待つ設定で予想した語の55.4%、7語分待つ設定で66.7%が正解でした。この値は中国語から英語への文字の翻訳で、先を予想した語についての結果です。

- [論文・6.3節と表2](<https://arxiv.org/html/1810.08398#S6.SS3>)

## データと物差し

### 使えるデータ

- **FLORES-200**　どの言葉からどの言葉へ訳すかで、訳の出来を比べるためのデータです。NLLB-200 の翻訳を評価するときに使えます。
  - [Nature 論文・評価](<https://www.nature.com/articles/s41586-024-07335-x.pdf#page=1>)
- **IWSLT 2026・SimulEval**　話の途中で訳す仕組みを、同じ条件で比べるための競技と測定ツールです。IWSLT（話の途中で訳す仕組みを比べる競技）の2026年の対象は、英語からドイツ語・イタリア語・中国語への翻訳です。チェコ語から英語への翻訳も比べます。日本語は対象に入っていません。SimulEval（同時翻訳を測るツール）で、話の途中で訳す仕組みを評価できます。
  - [2026年の部門](<https://iwslt.org/2026/simultaneous>)
  - [SimulEval のコード](<https://github.com/facebookresearch/SimulEval>)
- **Simul-MuST-C**　話し終わる前に訳す仕組みを評価するために使える資料です。
  - [論文](<https://aclanthology.org/2024.emnlp-main.1238/>)

### どう測るか

- **訳の質**　訳の出来は、お手本にどれだけ近いかと、意味が合うかで測れます。お手本に近いかは BLEU や chrF（お手本と文字の並びがどれだけ重なるかを測る点数）で測ります。意味が合うかは COMET（原文やお手本を手がかりに訳を採点する物差し）で測ります。
- **遅れ**　IWSLT 2026の競技では、元の発話に対する訳の遅れを測るLongYAALを使い、計算時間は順位に含めません。会話で聞き手が要点を理解するまでには、処理や通信の時間もかかります。
  - [IWSLT 2026](<https://iwslt.org/2026/simultaneous>)
  - [SimulEval](<https://github.com/facebookresearch/SimulEval>)
- **聞き返した回数**　この図鑑の試し方では、相手が聞き返した回数を数えます。話が通じなかった回数の目安にします。
- **聞いてから答えが返るまでの秒数**　この図鑑の試し方では、聞いてから答えが返るまでを秒数で測ります。会話のテンポを比べる目安にします。

## まだ解けていない壁

- 日本語の「行きます」と「行きません」のように、文の終わりで意味が分かれると、違いが届くまで訳を決められません。
- 早く訳せたかと、訳がどれだけ正しいかは、両方を測る必要があります。
- 文字だけが残っている昔の言葉は、読めても、実際に声で話して通じたかまでは分かりません。

## この研究が効く道具と機能

- [ほんやくコンニャク](<../../dougu/honyaku-konnyaku/README.md>)／意味を、別の言葉に置きかえる　前の発言から言い回しの意味を選び、聞き手の言葉に置きかえます。
- [ほんやくコンニャク](<../../dougu/honyaku-konnyaku/README.md>)／待たずに話す　文の終わりまで待つ所と、途中から伝えられる所を分けます。
