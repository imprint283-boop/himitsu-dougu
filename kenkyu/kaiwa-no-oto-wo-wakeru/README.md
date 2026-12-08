[図鑑の研究「聞きたい声だけを拾う」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-kaiwa-no-oto-wo-wakeru>)

# 聞きたい声だけを拾う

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

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E8%81%9E%E3%81%8D%E3%81%9F%E3%81%84%E5%A3%B0%E3%81%A0%E3%81%91%E3%82%92%E6%8B%BE%E3%81%86%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E8%81%9E%E3%81%8D%E3%81%9F%E3%81%84%E5%A3%B0%E3%81%A0%E3%81%91%E3%82%92%E6%8B%BE%E3%81%86%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E8%81%9E%E3%81%8D%E3%81%9F%E3%81%84%E5%A3%B0%E3%81%A0%E3%81%91%E3%82%92%E6%8B%BE%E3%81%86%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/kaiwa-no-oto-wo-wakeru/>)

## 何を解く研究か

周りの音の中から、話している人の声を分けて取り出す

まわりが騒がしい所でも、話している相手の声を拾う方法です。店の音やほかの人の声が混ざったときに、相手の声を分けます。訳した声を誰に聞かせるかは、声を出す先をイヤホンなどで分けて決められます。

調べた日　2026年12月7日

## 今どこまで来た？

聞きたい相手を見て、その声を拾うようにできる試作があります。Look Once to Hear では、人を3〜5秒見て覚えさせます。21人の試験では、聞き取りやすさの評価がおよそ2倍でした。

## 問いの測り方と条件

<a name="toi-honyaku-konnyaku-live-conversation"></a>

### 最初の案を動かす

- 越えたと言える線　二人がスマホにもキーボードにも触らずに、聞いて答えるやり取りを3回ずつ続けます。その様子を動画か録音で残します。使った部品の名前も記録します。
- 向いている人　プログラムを書ける人

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-honyaku-konnyaku-live-conversation>)
- 関連する研究　[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)、[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)、[文字を声にする](<../../kenkyu/moji-wo-koe-ni/README.md>)

<a name="toi-kaiwa-no-oto-wo-wakeru-noisy-shop"></a>

### にぎやかな店でも通じるか

- 越えたと言える線　静かな部屋とにぎやかな店で、同じ会話を試します。結果を並べて比べられる形にします。使った道具の名前と日付も記録します。
- 向いている人　だれでも。売っている製品でも試せる

- [ほんやくコンニャクの研究室](<../../dougu/honyaku-konnyaku/README.md#toi-kaiwa-no-oto-wo-wakeru-noisy-shop>)
- 関連する研究　[声を文字にする](<../../kenkyu/koe-wo-moji-ni/README.md>)、[言葉を訳す](<../../kenkyu/kotoba-wo-yakusu/README.md>)

## いちばん進んだ仕組み

### VoiceFilter

2018年 · Google

聞きたい相手の録音を手がかりに、混ざった音からその人の声を抜き出す仕組みです。録音をもとに、相手の声が残るように音の成分を選びます。論文では、LibriSpeech（朗読の音声データ）から取った二人の声を混ぜて試しました。単語誤り率（聞き違い・抜け・余分な単語の数を、元の単語数で割った割合）は、55.9%から23.4%になりました。

- [論文・表2](<https://arxiv.org/html/1810.04826>)

### Look Once to Hear

2024年 · ワシントン大学

聞きたい相手を見て選び、その声だけを残すヘッドホンの試作です。ワシントン大学が2024年に報告しました。相手を3〜5秒見て覚えさせると、その人の声を残してほかの音を消します。市販の雑音消しヘッドホンの両耳に、マイクを付けて試作しました。21人の試験では、声の聞き取りやすさの評価がおよそ2倍でした。一度に覚えられるのは1人です。研究チームはコードを公開しています。

- [論文](<https://arxiv.org/abs/2405.06289>)
- [大学の発表](<https://www.washington.edu/news/2024/05/23/ai-headphones-noise-cancelling-target-speech-hearing>)

### 骨の振動とマイクで声を拾う Timekettle W4

2025年 · Timekettle

声を拾うときに、耳の近くで感じる骨の振動を手がかりにする方法もあります。この翻訳用イヤホンは2025年の製品です。耳に着けたセンサー（振動を検出する部品）で、骨の振動を拾います。その振動をマイクが拾った音と合わせ、周りの音から着けた人の声を分けます。

- [製品の入口](<https://www.timekettle.co/ja>)
- [W4 の方式と比較](<https://www.timekettle.co/en-inter/blogs/tips-and-tricks/w4-vs-wt2-edge-the-comprehensive-comparison>)

### イヤホンで訳した声を聞く

2026年 · Apple・Timekettle

話す二人が、自分のイヤホンで相手の話の訳を聞ける方式があります。AirPods のライブ翻訳（話している最中に訳を聞ける機能）では、対応する機器を使うと、相手の話の訳を自分のイヤホンで聞けます。相手も対応するイヤホンを設定すると、こちらの返事の訳を相手が自分の耳で聞けます。Timekettle の製品にも、二人がイヤホンで訳を聞ける方式があります。

- [AirPods のライブ翻訳](<https://support.apple.com/en-us/123185>)
- [Timekettle](<https://www.timekettle.co/ja>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **手で触った回数**　この図鑑の試し方では、手で触った回数を数えます。比較の基準は、ほんやくコンニャクの0回です。

## まだ解けていない壁

- 試作のヘッドホンが、一度に覚えられる相手は1人です。
- 同じ方向から別の声が重なると、聞きたい声を分けにくくなります。
- 何も着けずに、聞かせたい相手だけへ訳した声を届ける方法は分かりません。

## この研究が効く道具と機能

- [ほんやくコンニャク](<../../dougu/honyaku-konnyaku/README.md>)／相手の声を聞き取る　店の音やほかの人の声から、訳したい相手の声を取り出します。
