"""Reusable 3-layer Reel audio mixer & -14 LUFS mastering helper for VidEditor."""
import subprocess
import wave
import numpy as np

SR = 48000


def read_wav(path: str) -> np.ndarray:
    with wave.open(path, "rb") as wf:
        assert wf.getframerate() == SR, f"Expected {SR}Hz, got {wf.getframerate()}"
        ch = wf.getnchannels()
        raw = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        return raw.reshape(-1, 2) if ch == 2 else np.stack([raw, raw], axis=-1)


def write_wav(path: str, audio: np.ndarray) -> None:
    assert not np.isnan(audio).any(), "Audio contains NaN"
    pcm = (np.clip(audio, -0.99, 0.99) * 32767.0).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def place(buf: np.ndarray, seg: np.ndarray, t_sec: float, gain: float = 1.0) -> None:
    i0 = int(round(t_sec * SR))
    if i0 < len(buf):
        i1 = min(len(buf), i0 + len(seg))
        buf[i0:i1] += seg[: i1 - i0] * gain


def fade_edges(seg: np.ndarray, ms: int = 12) -> np.ndarray:
    k = min(int(SR * ms / 1000.0), len(seg) // 4)
    if k > 0:
        ramp = np.linspace(0.0, 1.0, k, dtype=np.float32)[:, None]
        seg[:k] *= ramp
        seg[-k:] *= ramp[::-1]
    return seg


def sfx_pop(freq: float = 540.0, dur: float = 0.075) -> np.ndarray:
    t = np.linspace(0, dur, int(SR * dur), endpoint=False, dtype=np.float32)
    phase = 2 * np.pi * np.cumsum(freq * np.exp(-t * 18.0) + 180.0) / SR
    w = np.sin(phase) * np.exp(-t * 48.0) * np.minimum(1.0, t / 0.004)
    return np.stack([w, w], axis=-1)


def sfx_tick(freq: float = 1350.0, dur: float = 0.035) -> np.ndarray:
    t = np.linspace(0, dur, int(SR * dur), endpoint=False, dtype=np.float32)
    env = np.exp(-t * 110.0) * np.minimum(1.0, t / 0.002)
    w = (np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(2 * np.pi * freq * 2.1 * t)) * env
    return np.stack([w, w], axis=-1)


def sfx_whoosh(dur: float = 0.26) -> np.ndarray:
    n = int(SR * dur)
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 1, n).astype(np.float32)
    t = np.linspace(0, 1, n, dtype=np.float32)
    env = np.maximum(0.0, np.sin(np.pi * t)) ** 1.4
    k = np.hanning(31).astype(np.float32)
    k /= k.sum()
    air = (noise * 0.35 + np.convolve(noise, k, mode="same") * 0.65) * env
    sub = np.sin(2 * np.pi * np.cumsum(np.linspace(140, 55, n) / SR)) * env * 0.45
    return np.stack([(air + sub) * 0.7, (np.roll(air, 9) + sub) * 0.7], axis=-1)


def sfx_glitch_hit(dur: float = 0.22) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False, dtype=np.float32)
    rng = np.random.default_rng(7)
    zap = np.sin(2 * np.pi * np.cumsum((900 * np.exp(-t * 16) + 70) / SR))
    grit = np.sign(rng.normal(0, 1, n).astype(np.float32)) * 0.25
    env = np.exp(-t * 16.0) * np.minimum(1.0, t / 0.003)
    w = (zap * 0.75 + grit * 0.35) * env
    return np.stack([w, np.roll(w, 17)], axis=-1)


def sfx_chime(dur: float = 0.38) -> np.ndarray:
    t = np.linspace(0, dur, int(SR * dur), endpoint=False, dtype=np.float32)
    env = np.exp(-t * 9.5) * np.minimum(1.0, t / 0.005)
    w = (0.65 * np.sin(2 * np.pi * 880 * t) + 0.35 * np.sin(2 * np.pi * 1318.5 * t)) * env
    return np.stack([w, w], axis=-1)


def bgm_pulse(dur: float, bpm: float = 96.0) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False, dtype=np.float32)
    beat_len = 60.0 / bpm
    phase = (t % beat_len) / beat_len
    pulse_env = np.exp(-phase * 5.5) * np.minimum(1.0, phase / 0.02)
    freq = np.where((t % 8.0) < 4.0, 73.42, 58.27)
    sub = np.sin(2 * np.pi * np.cumsum(freq / SR)) * (0.45 + 0.55 * pulse_env)
    harm = np.sin(2 * np.pi * np.cumsum((freq * 2.0) / SR)) * pulse_env * 0.28
    pad = (sub + harm) * 0.055
    return np.stack([pad, pad], axis=-1)


def master_to_lufs(raw_wav: str, out_wav: str, target_lufs: float = -14.0) -> None:
    subprocess.run(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", raw_wav,
            "-af", f"loudnorm=I={target_lufs}:TP=-0.8:LRA=3.5",
            "-ar", str(SR), "-ac", "2",
            out_wav,
        ],
        check=True,
    )
