import argparse
import hashlib
import json
from pathlib import Path
import subprocess


WHISPER = {
    "small": ("536b0662742c02347bc0e980a01041f333bce120", 2370, 483546902,
              "3e305921506d8872816023e4c273e75d2419fb89b24da97b4fe7bce14170d671"),
    "base": ("ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66", 2309, 145217532,
             "d01c3014881c9c6f3133c182f3d2887eb6ca1c789a7538c5c007196857a0a6a9"),
}
NLLB_REPO = "JustFrederik/nllb-200-distilled-600M-ct2-int8"
NLLB_REVISION = "302d78f00e6fdb50a1064059df7c392b735e9d05"
NLLB_FILES = {
    "config.json": (159, None),
    "model.bin": (622595991, "ed1beaf75134de7505315a5223162f56acff397eff6b50638a500d3936fe707b"),
    "sentencepiece.bpe.model": (4852054, "14bb8dfb35c0ffdea7bc01e56cea38b9e3d5efcdcb9c251d6b40538e1aab555a"),
    "shared_vocabulary.txt": (2568098, None),
}


def download(folder, repo, revision, files):
    folder.mkdir(parents=True, exist_ok=True)
    records = []
    for name, (size, published_sha256) in files.items():
        path = folder / name
        source = f"https://huggingface.co/{repo}/resolve/{revision}/{name}"
        if not path.is_file():
            partial = path.with_suffix(path.suffix + ".part")
            subprocess.run([
                "curl.exe", "--fail", "--location", "--retry", "2",
                "--max-filesize", str(size), "--output", str(partial), source,
            ], check=True)
        else:
            partial = path
        with partial.open("rb") as stream:
            sha256 = hashlib.file_digest(stream, "sha256").hexdigest()
        if partial.stat().st_size != size or (published_sha256 and sha256 != published_sha256):
            raise ValueError(f"配布元と一致しません: {repo}/{name}")
        if partial != path:
            partial.replace(path)
        records.append({"file": name, "bytes": size, "sha256": sha256, "source": source})
        print(f"{name}: {size} bytes  {sha256}", flush=True)
    return {"repository": repo, "revision": revision, "files": records}


def main():
    parser = argparse.ArgumentParser(description="指定した版のモデルデータを取得します。")
    parser.add_argument("--work", type=Path, default=Path("_work"))
    parser.add_argument("--whisper", choices=WHISPER, default="small")
    args = parser.parse_args()
    revision, config_size, model_size, model_hash = WHISPER[args.whisper]
    models = args.work / "models"
    whisper_files = {
        "config.json": (config_size, None),
        "tokenizer.json": (2203239, None),
        "vocabulary.txt": (459861, None),
        "model.bin": (model_size, model_hash),
    }
    nllb_data = download(models / "nllb", NLLB_REPO, NLLB_REVISION, NLLB_FILES)
    whisper_data = download(models / args.whisper, f"Systran/faster-whisper-{args.whisper}",
                            revision, whisper_files)
    manifest = models / f"{args.whisper}-manifest.json"
    manifest.write_text(json.dumps([whisper_data, nllb_data], indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
