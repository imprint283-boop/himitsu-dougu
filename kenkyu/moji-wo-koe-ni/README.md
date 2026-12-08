[図鑑の研究「文字を声にする」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-moji-wo-koe-ni>)

# 文字を声にする

## この研究に関わる問い

### [最初の案を動かす](<#toi-honyaku-konnyaku-live-conversation>)

#### 前の人がつまずいた所

- 機械音声で6発話は止まらず進みましたが、別のAIの判定で意味が合ったのは6件中4件で、事前に決めた5件に届きませんでした。正しく書き取った「まっすぐ行って」を「横になって」と訳した例があります。発話の終了から訳の声までは6.7〜8.6秒でした。文中の0.6秒以上の間で後ろの言葉が落ちたため、該当するせりふを短くして測り直しました。人の声での通し試験はこれからです。 [試す前の条件](<https://github.com/imprint283-boop/himitsu-dougu/issues/1#issuecomment-7483022073>)、[試した結果](<https://github.com/imprint283-boop/himitsu-dougu/issues/1#issuecomment-7484160982>)、[発話ごとの実行ログ](<https://github.com/imprint283-boop/himitsu-dougu/blob/767e62daecdd170f2c116254ac6922c361bd0846/dougu/honyaku-konnyaku/an1/kekka/log.json>)

#### あなたなら何を試せるか

- **資料を読んで試す**　記録の6発話を原文・書き起こし・訳の順に並べ、意味が崩れた箇所を通し試験のコメントに書いてみてください。
- **コードや装置を動かして試す**　公開手順で機械音声の6発話を再現し、続けて二人がマイクで3回ずつ応答した録音と使用部品を残してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/1>)

### [待ち時間を測って、縮める](<#toi-kotoba-wo-yakusu-finish-to-speech>)

#### あなたなら何を試せるか

- **資料を読んで試す**　公開ログの時刻欄を見て、話し終わりと訳の声の出始めをどの記録から読めるか書き出してみてください。
- **コードや装置を動かして試す**　同じ10文を最初の案と変更版に通し、発話終了から訳の声が出るまでを1文ずつ表にしてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/2>)

### [「通じたのに伝わらなかった」を集める](<#toi-kotoba-wo-yakusu-pragmatic-examples>)

#### あなたなら何を試せるか

- **資料を読んで試す**　実際の会話から、字面は合っていても頼み事や気持ちが違って伝わった例を一つ選び、言葉と場面を添えてみてください。
- **コードや装置を動かして試す**　実例10件を表にし、発言と訳を並べ、訳文から受け取れる用件を当時の用件と照らしてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/7>)

### [誰の声かと、言い方の違いを同時に残せる？](<#toi-moji-wo-koe-ni-voice-and-intent>)

#### あなたなら何を試せるか

- **資料を読んで試す**　お礼と皮肉の台本を読み、文字だけでは同じに見えても間や声の強さが違う例を挙げてみてください。
- **コードや装置を動かして試す**　許可を得た声と初見の30発話で、元の声の人とつもりの両方を聞き手が選べる件数を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/91>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E6%96%87%E5%AD%97%E3%82%92%E5%A3%B0%E3%81%AB%E3%81%99%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E6%96%87%E5%AD%97%E3%82%92%E5%A3%B0%E3%81%AB%E3%81%99%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E6%96%87%E5%AD%97%E3%82%92%E5%A3%B0%E3%81%AB%E3%81%99%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/moji-wo-koe-ni/>)

## 何を解く研究か

文を、声で読み上げて聞けるようにする

書かれた文を、耳で聞けるようにする研究です。入力された文字列（ひと続きの文字）を、決めておいた声で読み上げる方法があります。短い録音を手がかりに、話した人の声に近づける方法もあります。

調べた日　2026年12月7日

## 今どこまで来た？

短い録音を手がかりに、その声に似せて別の文を読み上げられます。VALL-E は3秒の録音を使います。この図鑑の元データによると、訓練に使った音声は英語6万時間です。

## 問いの測り方と条件

<a name="toi-honyaku-konnyaku-live-conversation"></a>

### 最初の案を動かす

- 越えたと言える線　二人がスマホにもキーボードにも触らずに、聞いて答えるやり取りを3回ずつ続けます。その様子を動画か録音で残します。使った部品の名前も記録します。
- 向いている人　プログラムを書ける人

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-honyaku-konnyaku-live-conversation>)
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)、[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)、[聞きたい声だけを拾う](<../../kenkyu/kaiwa-no-oto-wo-wakeru/README.md>)

<a name="toi-kotoba-wo-yakusu-finish-to-speech"></a>

### 待ち時間を測って、縮める

- 越えたと言える線　話し終わってから、訳の声が出始めるまでの秒数を測ります。同じ10個の文を使い、結果を表にまとめます。最初の案より待ち時間が短くなれば、出来たと言えます。
- 向いている人　技術者

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kotoba-wo-yakusu-finish-to-speech>)
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)、[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)

<a name="toi-kotoba-wo-yakusu-pragmatic-examples"></a>

### 「通じたのに伝わらなかった」を集める

- 越えたと言える線　実際にあった例を10個集めます。どの言葉で、どんな場面だったかも記録します。
- 向いている人　だれでも

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kotoba-wo-yakusu-pragmatic-examples>)
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)

<a name="toi-moji-wo-koe-ni-voice-and-intent"></a>

### 誰の声かと、言い方の違いを同時に残せる？

訳した声から、どの人がどんなつもりで言ったかを伝えます。

- 越えたと言える線　本人の許可を得た声で、訳の強さと間を変える仕組みを作ります。「心からのお礼」と「皮肉」を含む初見の30発話を使います。聞き手が元の声と同じ人・同じつもりを24件以上で選べるのが目標です。
- 向いている人　声を作る人、音声の聞こえ方を調べる人

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-moji-wo-koe-ni-voice-and-intent>)

## いちばん進んだ仕組み

### Piper

2023年 · Piper 開発チーム

小さな機器でも、文字を声にして聞けるようにする取り組みです。このチームは、小さな機器でも動く音声合成（文字から声を作る仕組み）を目指しています。公開されている実装（実際に動くよう書いたプログラム）には、2023年11月の版があります。

- [Piper のコード](<https://github.com/rhasspy/piper>)
- [2023年11月の公開版](<https://github.com/rhasspy/piper/releases/tag/2023.11.14-2>)

### VOICEVOX

2025年 · VOICEVOX 開発チーム

日本語の文章を入力すると、声にして読み上げるソフトです。0.25.0 は2025年10月に公開されました。配布ページでは、各OS（コンピューターを動かす基本ソフト）向けのビルド（使える形にまとめた配布ファイル）と変更点を確認できます。

- [配布コード](<https://github.com/VOICEVOX/voicevox>)
- [0.25.0 の配布](<https://github.com/VOICEVOX/voicevox/releases/tag/0.25.0>)

### VALL-E

2023年 · Microsoft

短い録音に似た声を作り、元の録音とは別の文を読み上げる仕組みです。Microsoft が2023年に発表しました。録音は3秒です。訓練には英語の音声6万時間を使いました。40人分の英語の声を聞いて比べた試験で、似かたは平均4.38点（5点満点）でした。別の言葉でも話し方や気持ちを保てるかは別の課題です。

- [論文](<https://arxiv.org/abs/2301.02111>)
- [論文・表3](<https://arxiv.org/html/2301.02111#S5.SS2>)
- [Microsoftの派生研究 VALL-E X（音声例）](<https://www.microsoft.com/en-us/research/project/vall-e-x/overview/>)

### 声の感じと話し方を残す翻訳（SeamlessExpressive）

2023年 · Metaのシームレス研究チーム

自然な発話の試験（mDRAL）で、英語への5方向を比べました。声の特徴を比べる点数（VSim）は、比較元の0.05に対して0.28でした。声の特徴は近づきました。聞き手に気持ちがそのまま伝わったかは、この点数からは分かりません。

- [論文・表22](<https://arxiv.org/html/2312.05187#S4.SS5.SSS3>)
- [コード・評価方法と音声例](<https://github.com/facebookresearch/seamless_communication/blob/main/docs/expressive/README.md>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

この頁で紹介できる測り方は、まだありません。

## まだ解けていない壁

- 元の話し手と似た声を作れても、その人の意図や気持ちまで伝わったかは分かりません。
- この図鑑の道具データでは、話し手の声を再現する場合の条件を定めています。誰の声を、誰の許しで使うかを先に決めます。

## この研究が効く道具と機能

- [ほんやくコンニャク](<../../dougu/honyaku-konnyaku/README.md>)／自分の声と気持ちのまま届ける　元の話し手に似た声を作り、訳した言葉を声の高さや間とともに届けます。
