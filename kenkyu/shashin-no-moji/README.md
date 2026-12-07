図鑑の頁：研究『写真の文字を読む』

# 写真の文字を読む

写真に写った字を、機械が読み取って文字にする

調べた日　2026年12月7日

## 何を解く研究か

紙の写真から、文字を取り出せるようにする研究です。写真の中で字のある場所を探し、そこを読み取って文字列（文字の並び）にします。活字と手書きでは誤り方が違います。どこを読み違えたかは、元の文と見比べて確かめます。

## 今どこまで来た？

日本語が写った写真からも、文字を取り出せます。Tesseract には、日本語を読むモデル（読み取りに使う仕組み）があります。PP-OCRv6 は、日本語を含む50言語を単一モデル（言葉ごとに切り替えずに使うモデル）で扱います。

## いちばん進んだ仕組み

### Tesseract

2007年 · Tesseract 開発チーム・Google Research

手元の画像で、印刷した字を読み取る仕組みが使えます。Google Research は2007年に、初期の仕組みを報告しました。今の公開実装（実際に動かせる形で公開されたソフト）は100を超える言語を扱います。日本語の学習済みモデル（読み取り方をすでに学んだ仕組み）も選べます。手元の画像で動かせるので、図鑑では規則的な活字を写すときの比較の基準にします。

- [初期の技術報告](<https://research.google/pubs/an-overview-of-the-tesseract-ocr-engine/>)
- [現行実装](<https://github.com/tesseract-ocr/tesseract>)
- [言語とモデルの配布](<https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html>)

### TrOCR

2021年 · Microsoft Research Asia など

手書きの画像を読み、文字の並びにする仕組みもあります。画像の特徴を読む部分と、文字列を作る部分に Transformer（関係の強い部分に注目して読み取る仕組み）を使います。論文の表4では、large モデルの文字誤り率（元の文の文字数に対して誤りが占める割合）が2.89%でした。この数字は、IAM（英語の手書きを集めたデータ）で出た結果です。

- [論文・表4](<https://arxiv.org/html/2109.10282>)

### PP-OCRv6

2026年 · PaddlePaddle

多くの言葉で書かれた文字を、画像から同じ仕組みで読み取れます。PaddlePaddle は、2026年6月に PaddleOCR 3.7.0 でこの仕組みを公開しました。日本語を含む50言語を単一モデルで扱います。開発元は内部評価で、medium の文字認識が v5_server より+5.1%だったと報告しています。図鑑では、別の画像にも同じ差が出ると見なさず、ノートの写真で比べます。

- [公開コード・発表](<https://github.com/PaddlePaddle/PaddleOCR>)
- [対応モデル・指標・評価の注記](<https://www.paddleocr.ai/main/en/version3.x/module_usage/text_recognition.html>)

## データと物差し

### 使えるデータ

- **文字認識のモデルと評価**　どの読み取りモデルを使えるかと、どんな条件で試したかを確認できます。PaddleOCR の文字認識モジュール（仕組みの中で文字を読む部分）の資料に載っています。
  - [モデルと指標](<https://www.paddleocr.ai/main/en/version3.x/module_usage/text_recognition.html>)

### どう測るか

- **文字誤り率**　写真から写した文字が、元の文字とどれだけ違うかを測ります。元の文字列を用意し、置換（別の文字への入れ替わり）、脱落（文字の抜け）、余分な文字を数えます。行の順番、横書きと縦書き、活字と手書きを分けて記録します。
  - [モデルの評価と注意点](<https://www.paddleocr.ai/main/en/version3.x/module_usage/text_recognition.html>)

## まだ解けていない壁

- 字のにじみ方や書き方が違うと、どこまで正しく写せるかを個別に確かめる必要があります。にじんだ字、手書き、縦書きは、実際のノートと照らし合わせます。

## この研究が効く道具と機能

- [アンキパン](<../../dougu/anki-pan/README.md>)／紙にある文字を写せる　覚えたい内容を札にするために、写真から文字列を取り出します。元の紙と照らし合わせて、どこを読み違えたかを見つけます。

## この研究に関わる問い

### [手書きのノートを、読めるカードにできる？](<../../dougu/anki-pan/README.md#toi-2>)

アンキパン

- 出来たと言える条件　自分で作った活字10枚・手書き10枚を読み取ります。読み取った結果を元の文字列と比べます。誤りの場所と直す時間を、二方式で並べます。
- 向いている人　技術者
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/9>)

## GitHub で案と試した記録を見る

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E5%86%99%E7%9C%9F%E3%81%AE%E6%96%87%E5%AD%97%E3%82%92%E8%AA%AD%E3%82%80%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E5%86%99%E7%9C%9F%E3%81%AE%E6%96%87%E5%AD%97%E3%82%92%E8%AA%AD%E3%82%80%E3%80%91&labels=%E6%8A%80%E8%A1%93%3A%E5%86%99%E7%9C%9F%E3%81%AE%E6%96%87%E5%AD%97%E3%82%92%E8%AA%AD%E3%82%80&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E5%86%99%E7%9C%9F%E3%81%AE%E6%96%87%E5%AD%97%E3%82%92%E8%AA%AD%E3%82%80%E3%80%8F%0A%0A>)
- [試した記録を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/shashin-no-moji/>)

GitHub の作業場は、いまは非公開です。
