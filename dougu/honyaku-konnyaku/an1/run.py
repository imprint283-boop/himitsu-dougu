import argparse
import ctypes
from datetime import datetime
import json
import os
from pathlib import Path
import subprocess
from threading import Event, Thread
from time import perf_counter, sleep
import wave

os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"

import ctranslate2
from faster_whisper import WhisperModel
import numpy as np
import sentencepiece


HERE = Path(__file__).resolve().parent
RATE = 16_000
FRAME = 320
THRESHOLD = 164
END_SILENCE = 9_600
PAUSE = bytes(2 * 4_000)
MAX_WAV_BYTES = 3_000_000
CPU_THREADS = 2
NLLB_LANGUAGES = {"ja": "jpn_Jpan", "en": "eng_Latn"}
VOICES = {"ja": "Microsoft Haruka Desktop", "en": "Microsoft Zira Desktop"}


class MemoryStatus(ctypes.Structure):
    _fields_ = [("length", ctypes.c_uint32), ("load", ctypes.c_uint32),
                ("total_phys", ctypes.c_uint64), ("avail_phys", ctypes.c_uint64),
                ("other", ctypes.c_uint64 * 5)]


def available_memory():
    state = MemoryStatus()
    state.length = ctypes.sizeof(state)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(state)):
        raise ctypes.WinError()
    return state.avail_phys // (1024 ** 2)


def sample_memory(stop, samples):
    while not stop.wait(0.25):
        samples.append(available_memory())


def synthesize(worker, language, text, path):
    request = {"language": language, "text": text, "file": str(path.resolve())}
    worker.stdin.write(json.dumps(request) + "\n")
    worker.stdin.flush()
    if worker.stdout.readline().strip() != "FIRST":
        raise RuntimeError("Windows の声から音が得られませんでした。")
    first_sample_at = perf_counter()
    if worker.stdout.readline().strip() != "DONE":
        raise RuntimeError("Windows の声をファイルに書き出せませんでした。")
    return np.frombuffer(path.read_bytes(), dtype="<i2"), first_sample_at


def stream_until_silence(pcm):
    # The endpoint only sees one real-time frame at a time. Silence is detected from PCM.
    pcm = np.pad(pcm, (0, END_SILENCE + FRAME))
    started = perf_counter()
    last_sample = None
    for offset in range(0, len(pcm) - FRAME + 1, FRAME):
        end = offset + FRAME
        sleep(max(0.0, started + end / RATE - perf_counter()))
        received_at = perf_counter()
        audible = np.flatnonzero(np.abs(pcm[offset:end].astype(np.int32)) >= THRESHOLD)
        if audible.size:
            last_sample = offset + int(audible[-1]) + 1
            last_audio_at = received_at - (end - last_sample) / RATE
        if last_sample is not None and end - last_sample >= END_SILENCE:
            return pcm[:end], last_sample, last_audio_at, received_at
    raise ValueError("入力に発話と無音の区切りがありません。")


def transcribe(audio, language, model_dir):
    started = perf_counter()
    model = WhisperModel(str(model_dir), device="cpu", compute_type="int8",
                         cpu_threads=CPU_THREADS, num_workers=1, local_files_only=True)
    loaded = perf_counter()
    segments, _ = model.transcribe(audio.astype(np.float32) / 32768, language=language,
                                   beam_size=1, temperature=0, vad_filter=False,
                                   condition_on_previous_text=False)
    text = "".join(segment.text for segment in segments).strip()
    if not text:
        raise ValueError("Whisper が空の文を返しました。")
    return text, loaded - started


def translate(text, source, target, tokenizer, model_dir):
    started = perf_counter()
    model = ctranslate2.Translator(str(model_dir), device="cpu", compute_type="int8",
                                  inter_threads=1, intra_threads=CPU_THREADS)
    loaded = perf_counter()
    tokens = [NLLB_LANGUAGES[source], *tokenizer.encode(text, out_type=str), "</s>"]
    result = model.translate_batch([tokens], target_prefix=[[NLLB_LANGUAGES[target]]],
                                   beam_size=2, max_decoding_length=80)[0].hypotheses[0]
    if not result or result[0] != NLLB_LANGUAGES[target]:
        raise ValueError("NLLB の出力に指定した言語の印がありません。")
    translated = tokenizer.decode(result[1:]).strip()
    if not translated:
        raise ValueError("NLLB が空の文を返しました。")
    return translated, loaded - started


def append_audio(wav, parts):
    total_frames = wav.getnframes() + sum(len(part) // 2 for part in parts)
    if 44 + 2 * total_frames > MAX_WAV_BYTES:
        raise ValueError("WAV が 3 MB を超えます。")
    wav.writeframes(b"".join(parts))


def main():
    parser = argparse.ArgumentParser(description="機械の声で日英の会話を3往復試します。")
    parser.add_argument("--work", type=Path, default=Path("_work"))
    parser.add_argument("--output", type=Path, default=HERE / "kekka")
    parser.add_argument("--whisper", choices=("small", "base"), default="small")
    args = parser.parse_args()

    lines = json.loads((HERE / "serifu.json").read_text(encoding="utf-8"))
    expected = [("A", "ja"), ("B", "en")] * 3
    if ([(line["speaker"], line["language"]) for line in lines] != expected
            or any(not isinstance(line["text"], str) or not line["text"].strip() for line in lines)):
        parser.error("せりふには A（日本語）・B（英語）を交互に3組書いてください。")

    models = args.work / "models"
    whisper_dir = models / args.whisper
    nllb_dir = models / "nllb"
    tokenizer = sentencepiece.SentencePieceProcessor(model_file=str(nllb_dir / "sentencepiece.bpe.model"))
    audio_work = args.work / "audio"
    audio_work.mkdir(parents=True, exist_ok=True)
    temp = args.work / "tmp"
    temp.mkdir(parents=True, exist_ok=True)
    args.output.mkdir(parents=True, exist_ok=True)
    wav_path = args.output / "kaiwa.wav"
    log_path = args.output / "log.json"
    log = {
        "started_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "status": "running",
        "whisper": args.whisper,
        "compute_type": "int8",
        "device": "cpu",
        "cpu_threads_per_model": CPU_THREADS,
        "sample_rate_hz": RATE,
        "frame_ms": 20,
        "endpoint_silence_seconds": END_SILENCE / RATE,
        "audible_threshold_pcm16": THRESHOLD,
        "windows_voices": VOICES,
        "available_physical_memory_mib_at_start": available_memory(),
        "turns": [],
    }
    samples = [log["available_physical_memory_mib_at_start"]]
    stop = Event()
    monitor = Thread(target=sample_memory, args=(stop, samples))
    monitor.start()
    stage = "voice_start"
    turn = 0
    try:
        # The synthesizer is kept ready. Only one inference model is loaded at a time.
        with subprocess.Popen([
            "powershell.exe", "-NoProfile", "-NonInteractive", "-File", str(HERE / "make_voices.ps1"),
        ], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="ascii", bufsize=1,
            env={**os.environ, "TEMP": str(temp.resolve()), "TMP": str(temp.resolve())},
            creationflags=subprocess.CREATE_NO_WINDOW) as voice, wave.open(str(wav_path), "wb") as wav:
            wav.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
            if voice.stdout.readline().strip() != "READY":
                raise RuntimeError("Windows の声を準備できませんでした。")
            for turn, line in enumerate(lines, start=1):
                print(f"{turn}/6 {line['speaker']} 入力開始", flush=True)
                source = line["language"]
                target = "en" if source == "ja" else "ja"
                stage = "input_synthesis"
                source_pcm, _ = synthesize(voice, source, line["text"], audio_work / f"{turn}-input.pcm")
                stage = "stream_input"
                utterance, last_sample, ended_at, endpoint_at = stream_until_silence(source_pcm)
                if np.any(np.abs(source_pcm[len(utterance):].astype(np.int32)) >= THRESHOLD):
                    raise ValueError("せりふの途中に0.6秒以上の間があります。短い1文にしてください。")
                stage = "transcription"
                recognized, whisper_load = transcribe(utterance, source, whisper_dir)
                recognized_at = perf_counter()
                stage = "translation"
                translated, nllb_load = translate(recognized, source, target, tokenizer, nllb_dir)
                translated_at = perf_counter()
                stage = "output_synthesis"
                translated_pcm, first_sample_at = synthesize(
                    voice, target, translated, audio_work / f"{turn}-output.pcm"
                )
                stage = "write_outputs"
                input_clip = utterance[:last_sample + RATE // 10].tobytes()
                translated_clip = translated_pcm.tobytes()
                input_start = wav.getnframes()
                input_end = input_start + len(input_clip) // 2
                output_start = input_end + len(PAUSE) // 2
                output_end = output_start + len(translated_clip) // 2
                append_audio(wav, [input_clip, PAUSE, translated_clip, PAUSE])
                log["turns"].append({
                    "turn": turn, **line, "target_language": target,
                    "recognized": recognized, "translated": translated,
                    "latency_seconds": round(first_sample_at - ended_at, 3),
                    "endpoint_seconds": round(endpoint_at - ended_at, 3),
                    "transcription_seconds": round(recognized_at - endpoint_at, 3),
                    "translation_seconds": round(translated_at - recognized_at, 3),
                    "synthesis_to_first_audio_seconds": round(first_sample_at - translated_at, 3),
                    "whisper_load_seconds": round(whisper_load, 3),
                    "nllb_load_seconds": round(nllb_load, 3),
                    "wav_input_samples": [input_start, input_end],
                    "wav_translation_samples": [output_start, output_end],
                })
                log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n",
                                    encoding="utf-8", newline="\n")
                print(f"{turn}/6 完了: {log['turns'][-1]['latency_seconds']:.3f} 秒", flush=True)
        log["status"] = "complete"
    except Exception as exc:
        log["status"] = "failed"
        log["failure"] = {"turn": turn, "stage": stage, "error_type": type(exc).__name__}
        raise
    finally:
        stop.set()
        monitor.join()
        log["finished_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
        log["minimum_sampled_available_physical_memory_mib"] = min(samples)
        log["memory_samples"] = len(samples)
        log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
