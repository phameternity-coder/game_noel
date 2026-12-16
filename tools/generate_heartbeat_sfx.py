"""Synthesize compact 22050 Hz 16-bit mono WAV sound effects for the ghost heartbeat minigame."""
import math
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SFX_DIR = ROOT / "game" / "audio" / "sfx"
SAMPLE_RATE = 22050


def _write_wav(path: Path, samples: np.ndarray):
    clipped = np.clip(samples, -1.0, 1.0)
    pcm = (clipped * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())


def make_heartbeat_hit() -> np.ndarray:
    """Warm, deep double-thump 'lub-dub' heartbeat pulse (~0.32s)."""
    dur = 0.32
    t = np.linspace(0.0, dur, int(SAMPLE_RATE * dur), endpoint=False)

    def _thump(t_local, f0, f1, decay, width):
        active = t_local >= 0.0
        tl = np.maximum(0.0, t_local)
        freq = f1 + (f0 - f1) * np.exp(-tl / max(0.01, width))
        phase = 2.0 * math.pi * np.cumsum(freq) / SAMPLE_RATE
        env = np.where(active, (1.0 - np.exp(-tl / 0.008)) * np.exp(-tl / decay), 0.0)
        return np.sin(phase) * env

    lub = _thump(t, 88.0, 50.0, 0.065, 0.038) * 1.0 + _thump(t, 155.0, 82.0, 0.022, 0.015) * 0.48
    dub = _thump(t - 0.115, 102.0, 54.0, 0.072, 0.040) * 0.88 + _thump(t - 0.115, 172.0, 88.0, 0.024, 0.016) * 0.40
    sub = np.sin(2.0 * math.pi * 46.0 * t) * np.exp(-t / 0.10) * 0.30
    sig = np.tanh((lub + dub + sub) * 1.45)
    peak = max(1e-6, float(np.max(np.abs(sig))))
    return (sig / peak) * 0.97


def make_heartbeat_miss() -> np.ndarray:
    """Tense off-beat dissonant thud + short rasp (~0.26s)."""
    dur = 0.26
    t = np.linspace(0.0, dur, int(SAMPLE_RATE * dur), endpoint=False)
    rng = np.random.default_rng(2512)

    env = (1.0 - np.exp(-t / 0.004)) * np.exp(-t / 0.065)
    tone_a = np.sin(2.0 * math.pi * 135.0 * t)
    tone_b = np.sin(2.0 * math.pi * 192.0 * t)
    tone_c = np.sin(2.0 * math.pi * 68.0 * t) * 0.6

    # Short filtered rasp at attack
    noise = rng.uniform(-1.0, 1.0, size=t.shape)
    rasp_env = np.exp(-t / 0.032)
    rasp = np.convolve(noise, np.ones(5) / 5.0, mode="same") * rasp_env * 0.35

    sig = (tone_a * 0.55 + tone_b * 0.45 + tone_c * 0.75) * env + rasp * 1.35
    sat = np.tanh(sig * 1.6)
    peak = max(1e-6, float(np.max(np.abs(sat))))
    return (sat / peak) * 0.97


def main():
    SFX_DIR.mkdir(parents=True, exist_ok=True)
    _write_wav(SFX_DIR / "heartbeat_hit.wav", make_heartbeat_hit())
    _write_wav(SFX_DIR / "heartbeat_miss.wav", make_heartbeat_miss())
    print("Generated heartbeat_hit.wav and heartbeat_miss.wav in game/audio/sfx/.")


if __name__ == "__main__":
    main()
