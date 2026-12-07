# 試した結果（1回め・機械の声）

## 出来たこと

**線1に到達しました。** ノートパソコン1台で、日英の機械音声が交互に入力され、文字起こし、翻訳、訳の読み上げまでを6発話すべて操作なしで通しました。

最後の入力音から訳した声の最初の音まで、**6.716〜8.619秒、中央値6.921秒**でした。待ち時間の合格線は設けていません。[試す前に決めた条件](https://github.com/imprint283-boop/himitsu-dougu/issues/1#issuecomment-7483022073)

| 発話 | 元のせりふ | Whisper の文字起こし | NLLB の訳 | 訳の最初の音まで（秒） | 無音判定（秒） | 文字起こし（秒） | 翻訳（秒） | 音声合成から最初の音まで（秒） |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 駅はどこにありますか？ | 駅はどこにありますか | Where is the station? | 6.716 | 0.603 | 4.046 | 2.038 | 0.029 |
| 2 | Go straight and turn left at the bank. | Go straight and turn left at the bank. | 横になって,銀行で左に曲がる. | 6.963 | 0.605 | 4.135 | 2.188 | 0.034 |
| 3 | ここから歩いて何分ですか？ | ここから歩いて何分ですか | How long is it to walk from here? | 7.206 | 0.610 | 4.184 | 2.382 | 0.030 |
| 4 | It takes about ten minutes. | It takes about 10 minutes. | 10分ほどかかる | 6.879 | 0.610 | 3.897 | 2.331 | 0.041 |
| 5 | ありがとうございます。 | ありがとうございます | Thank you very much. | 6.789 | 0.620 | 4.020 | 2.129 | 0.021 |
| 6 | You're very welcome. | You're very welcome. | お待たせしました | 8.619 | 0.601 | 5.645 | 2.345 | 0.028 |

認識と翻訳の時間には、それぞれモデルの読み込みを含めています。各欄をミリ秒単位で丸めたため、合計と内訳の和に1ミリ秒の差が出ることがあります。

**訳の意味が合ったのは6発話のうち4つで、5つ以上と決めた線3には届きませんでした。** 「まっすぐ行って」は「横になって」に、「どういたしまして」は「お待たせしました」になりました。

## 試した条件

- 実測は2026-12-07 22:17:04〜22:17:58（日本時間）。Windows 11 Home 64ビット、ノートパソコン、Intel Core i7-1260P、物理メモリ約7.7 GiB。再測定の空き物理メモリは開始時867 MiB、0.25秒間隔の観測で最低394 MiBでした。
- Python 3.12.10、Windows PowerShell 5.1、Whisper small、NLLB-200 distilled 600M（CTranslate2 int8）、faster-whisper 1.2.1、CTranslate2 4.9.2、SentencePiece 0.2.3、NumPy 2.5.5、PyAV 19.0.2。推論はCPU、各モデル2スレッド、`int8` で実行しました。
- 日本語は Microsoft Haruka Desktop、英語は Microsoft Zira Desktop。上の表のせりふを、20ミリ秒ごとに実時間で入力し、0.6秒の連続無音で区切りました。
- 追加費用0円。NLLB のモデルは CC BY-NC 4.0です。[モデルの版と指紋](https://github.com/imprint283-boop/himitsu-dougu/blob/main/dougu/honyaku-konnyaku/an1/kekka/buhin.md)・[部品の版と利用条件](https://github.com/imprint283-boop/himitsu-dougu/tree/main/dougu/honyaku-konnyaku/an1#部品と使う時の決まり)

## 見せられる実例

- 会話の音は使った声の決まりを確かめてから置くため、まずは[発話ごとの記録（log.json）](https://github.com/imprint283-boop/himitsu-dougu/blob/main/dougu/honyaku-konnyaku/an1/kekka/log.json)をご覧ください。
- [コードと再現手順](https://github.com/imprint283-boop/himitsu-dougu/tree/main/dougu/honyaku-konnyaku/an1)

## 上手くいかなかった所と未検証の場面

最初の実行では、2つのせりふに0.6秒以上の間があり、間の後の言葉が入力から落ちました。その2つを短い1文に替え、無音の条件を同じまま再測定しました。再測定の6発話が上の表です。

人の声、実際のマイクとイヤホン、話し声が重なる場面、にぎやかな場所での動作は未検証です。
