# ほんやくコンニャクの最初の案を機械の声で試す

日本語と英語の6発話を、Windows の声で交互に作ります。音を20ミリ秒ずつ実時間で送り、約0.6秒の無音で区切ります。Whisper で文字にし、NLLB で相手の言葉に訳し、Windows の声で読み上げます。最初に実行を始めると、3往復が自動で進みます。

## 用意する物

- Windows 11（64ビット）、Windows PowerShell 5.1、Python 3.12（64ビット）、Windows 標準の `curl.exe`
- Windows のデスクトップ音声 `Microsoft Haruka Desktop` と `Microsoft Zira Desktop`
- ディスクの空き2 GB以上。実測したPCは物理メモリ7.7 GiBのノートパソコン。空き物理メモリは1 GiB程度が目安です。CPUで各モデルを `int8`、2スレッドで使い、1発話ごとに1つずつ読み込みます。
- 部品とモデルを取るためのインターネット接続。会話の処理はPC内で完結します。

## 入れて動かす

PowerShell で、この README がある `an1` フォルダを開き、1行ずつ実行します。

```powershell
py -3.12 -m venv _work/venv
_work/venv/Scripts/python.exe -m pip --isolated install --index-url https://pypi.org/simple --only-binary=:all: --no-cache-dir --no-compile -r requirements.txt
_work/venv/Scripts/python.exe -m pip check
_work/venv/Scripts/python.exe -B get_models.py --work _work
_work/venv/Scripts/python.exe -B run.py --work _work --output _work/kekka
```

部品の取得先は PyPI、モデルの取得先は Hugging Face です。モデルは版を指定して必要なデータファイルだけを取ります。重みの SHA-256 を配布元の値と照らし合わせます。部品・モデルの取得費用は0円です。

実行後は `_work/kekka/log.json` に、元のせりふ、認識結果、訳、各段階の秒数が出ます。会話の音は使った声の決まりを確かめてから置くため、まずは[発話ごとの記録（log.json）](kekka/log.json)をご覧ください。公開用の実測例は [結果の記録](kekka/README.md) にあります。`--output` を省くとスクリプトの隣の `kekka/` に出力し、同名のWAVとログを上書きします。

時間の始点は、入力の音量が最後にしきい値（16ビットPCMの絶対値164）に達したサンプルです。終点は、出力で同じしきい値に達したサンプルを Windows の音声合成から受け取った通知時刻です。区切りの判定、認識、翻訳、合成開始から最初の音までの時間を記録します。認識と翻訳の欄にはモデルの読み込み時間を含みます。WAVの間は試聴用に短く揃えています。実際の待ち時間はログで確認できます。

## うまく行かない時

- 途中で止まったら、PowerShell のエラーと `log.json` の `failure` を確認します。最後まで進んだ発話は `turns` に残ります。
- せりふを変えるときは、途中に長い間が入らない短い1文を1発話にします。約0.6秒の無音で区切ったあとに元の音が残っている場合は、文の途中で切れたことをエラーとして返します。
- メモリ不足なら、他の重い処理が終わってから試します。別条件で比較するときは下の2行で多言語版 Whisper `base` に替えられます。今回の実測は `small` です。
- 音声の準備で止まったら、`Add-Type -AssemblyName System.Speech` のあとに `([System.Speech.Synthesis.SpeechSynthesizer]::new()).GetInstalledVoices().VoiceInfo | Select-Object Name` で指定の2つのデスクトップ音声を確認します。実行ポリシーのエラーが出る場合は、端末の管理者が認める PowerShell スクリプトの実行方法を確認してください。

```powershell
_work/venv/Scripts/python.exe -B get_models.py --work _work --whisper base
_work/venv/Scripts/python.exe -B run.py --work _work --whisper base --output _work/kekka-base
```

## 部品と使う時の決まり

| 部品 | 実測の版 | 配布元と条件 |
| --- | --- | --- |
| Whisper | small、CTranslate2 形式 | [Systran の変換済みデータ](https://huggingface.co/Systran/faster-whisper-small)・[OpenAI Whisper（MIT）](https://github.com/openai/whisper/blob/main/LICENSE) |
| NLLB-200 distilled | 600M、CTranslate2 int8 | [変換済みデータ](https://huggingface.co/JustFrederik/nllb-200-distilled-600M-ct2-int8)・[Meta の元モデル（CC BY-NC 4.0、商用不可）](https://huggingface.co/facebook/nllb-200-distilled-600M) |
| faster-whisper | 1.2.1 | [Systran（MIT）](https://github.com/SYSTRAN/faster-whisper) |
| CTranslate2 | 4.9.2 | [OpenNMT（MIT）](https://github.com/OpenNMT/CTranslate2) |
| SentencePiece | 0.2.3 | [PyPI](https://pypi.org/project/sentencepiece/0.2.3/)・[Apache-2.0](https://github.com/google/sentencepiece/blob/master/LICENSE) |
| NumPy | 2.5.5 | [PyPI](https://pypi.org/project/numpy/2.5.5/)・[BSD-3-Clause](https://numpy.org/doc/stable/license.html) |
| PyAV | 19.0.2 | [PyPI](https://pypi.org/project/av/19.0.2/)・[BSD-3-Clause](https://github.com/PyAV-Org/PyAV/blob/main/LICENSE.txt) |
| Windows の声 | Haruka Desktop、Zira Desktop | Windows 付属。使用は [Microsoft の Windows ライセンス](https://www.microsoft.com/en-us/useterms) に従います。 |

残りのPython部品と版は [requirements.txt](requirements.txt)、取得ファイルと SHA-256 は [部品の記録](kekka/buhin.md) を参照してください。
