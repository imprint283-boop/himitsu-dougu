# 取ったモデルのファイルと SHA-256

取得日 2026-12-07。サイズはバイト単位です。Hugging Face から指定した版のデータファイルを取り、取得後のファイルから SHA-256 を計算しました。重み2つと NLLB の SentencePiece モデルは、配布元のファイル情報にある SHA-256 とも一致しました。

## Whisper small

配布元は [Systran/faster-whisper-small](https://huggingface.co/Systran/faster-whisper-small/tree/536b0662742c02347bc0e980a01041f333bce120)、版は `536b0662742c02347bc0e980a01041f333bce120` です。合計486,212,372バイト。

| ファイル | バイト | SHA-256 |
| --- | ---: | --- |
| `config.json` | 2,370 | `b55496ac7940a7ae47d2c01eab40edfd8701feec1229d9cce3b40014383fb828` |
| `tokenizer.json` | 2,203,239 | `fb7b63191e9bb045082c79fd742a3106a12c99513ab30df4a0d47fa6cb6fd0ab` |
| `vocabulary.txt` | 459,861 | `34ce3fe1c5041027b3f8d42912270993f986dbc4bb34cf27f951e34a1e453913` |
| `model.bin` | 483,546,902 | `3e305921506d8872816023e4c273e75d2419fb89b24da97b4fe7bce14170d671` |

## NLLB-200 distilled 600M

配布元は [JustFrederik/nllb-200-distilled-600M-ct2-int8](https://huggingface.co/JustFrederik/nllb-200-distilled-600M-ct2-int8/tree/302d78f00e6fdb50a1064059df7c392b735e9d05)、版は `302d78f00e6fdb50a1064059df7c392b735e9d05` です。合計630,016,302バイト。配布元が変換元として案内しているのは [Meta の facebook/nllb-200-distilled-600M](https://huggingface.co/facebook/nllb-200-distilled-600M) です。取得時に Hugging Face のAPIで直近1か月のダウンロード数46,435を確認しました。

| ファイル | バイト | SHA-256 |
| --- | ---: | --- |
| `config.json` | 159 | `0c2f6fa2057c7264d052fb4a62ba3476eeae70487acddfa8e779a53a00cbf44c` |
| `model.bin` | 622,595,991 | `ed1beaf75134de7505315a5223162f56acff397eff6b50638a500d3936fe707b` |
| `sentencepiece.bpe.model` | 4,852,054 | `14bb8dfb35c0ffdea7bc01e56cea38b9e3d5efcdcb9c251d6b40538e1aab555a` |
| `shared_vocabulary.txt` | 2,568,098 | `a132a83330f45514c2476eb81d1d69b3c41762264d16ce0a7ea982e5d6c728e5` |
