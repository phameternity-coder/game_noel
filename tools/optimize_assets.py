"""Công cụ tối ưu tài nguyên ảnh (WebP/PNG/JPEG) và âm thanh (OGG Vorbis) an toàn cho game_noel."""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
GAME_DIR = ROOT / "game"

TARGET_W = 1920
TARGET_H = 1080
MAX_BG_BYTES = 350 * 1024
MAX_RGB_DIFF = 5.0
MAX_AUDIO_DURATION_DIFF = 0.1

MAIN_BGM_STEMS = {"aternoon", "main_menu_theme"}
AMBIENT_BGM_STEMS = {
    "birdchirping_noise",
    "wind_noise_gradually",
    "winterwind_noise_cold",
    "school_noise1",
    "lamp_noise",
}


def find_tool(name: str, fallback_paths=()):
    found = shutil.which(name)
    if found:
        return found
    for candidate in fallback_paths:
        if Path(candidate).is_file():
            return str(candidate)
    return None


def _has_real_alpha(im: Image.Image) -> bool:
    if "A" not in im.getbands():
        return False
    alpha = im.getchannel("A")
    lo, _ = alpha.getextrema()
    return lo < 255


def _mean_abs_rgb_diff(img_a: Image.Image, img_b: Image.Image) -> float:
    thumb_a = np.asarray(img_a.convert("RGB").resize((160, 100), Image.Resampling.BILINEAR), dtype=np.float32)
    thumb_b = np.asarray(img_b.convert("RGB").resize((160, 100), Image.Resampling.BILINEAR), dtype=np.float32)
    return float(np.mean(np.abs(thumb_a - thumb_b)))


def _safe_temp_path(target: Path, suffix: str) -> Path:
    fd, tmp_name = tempfile.mkstemp(prefix=".opt_", suffix=suffix, dir=str(target.parent))
    os.close(fd)
    return Path(tmp_name)


def optimize_bg_cg(dry_run: bool = False, verify_only: bool = False):
    targets = []
    for phase in ("afternoon", "night", "horror"):
        d = GAME_DIR / "images" / "bg" / phase
        if d.is_dir():
            targets.extend(sorted(d.glob("*.webp")))
    cg_dir = GAME_DIR / "images" / "cg"
    if cg_dir.is_dir():
        targets.extend(sorted(cg_dir.glob("*.webp")))

    total_orig = 0
    total_new = 0
    changed = 0
    skipped = 0

    for path in targets:
        orig_bytes = path.stat().st_size
        total_orig += orig_bytes

        with Image.open(path) as im:
            im.load()
            w, h = im.size
            keep_alpha = _has_real_alpha(im)
            src_conv = im.convert("RGBA" if keep_alpha else "RGB")

        scale = max(TARGET_W / float(w), TARGET_H / float(h))
        if scale < 1.0:
            nw = int(round(w * scale))
            nh = int(round(h * scale))
            work_im = src_conv.resize((nw, nh), Image.Resampling.LANCZOS)
        else:
            nw, nh = w, h
            work_im = src_conv

        if verify_only:
            total_new += orig_bytes
            continue

        if dry_run:
            print(f"[DRY-RUN] {path.relative_to(ROOT)}: {w}x{h} -> {nw}x{nh}, alpha={keep_alpha}, {orig_bytes/1024:.1f} KB")
            total_new += orig_bytes
            continue

        tmp_path = _safe_temp_path(path, ".webp")
        try:
            work_im.save(tmp_path, format="WEBP", lossless=False, quality=80, method=6)
            if tmp_path.stat().st_size > MAX_BG_BYTES:
                tmp_75 = _safe_temp_path(path, ".q75.webp")
                try:
                    work_im.save(tmp_75, format="WEBP", lossless=False, quality=75, method=6)
                    if tmp_75.stat().st_size < tmp_path.stat().st_size:
                        os.replace(tmp_75, tmp_path)
                finally:
                    if tmp_75.exists():
                        tmp_75.unlink(missing_ok=True)

            new_bytes = tmp_path.stat().st_size
            with Image.open(tmp_path) as check_im:
                check_im.load()
                if check_im.size != (nw, nh):
                    raise ValueError(f"Kích thước sau nén không khớp: {check_im.size} != {(nw, nh)}")
                diff = _mean_abs_rgb_diff(work_im, check_im)
                if diff >= MAX_RGB_DIFF:
                    raise ValueError(f"Sai lệch màu quá ngưỡng ({diff:.2f} >= {MAX_RGB_DIFF}): {path.name}")

            if new_bytes < orig_bytes:
                os.replace(tmp_path, path)
                total_new += new_bytes
                changed += 1
            else:
                total_new += orig_bytes
                skipped += 1
        finally:
            if tmp_path.exists():
                tmp_path.unlink(missing_ok=True)

    print(
        f"[BG+CG] files={len(targets)}, changed={changed}, skipped={skipped}, "
        f"before={total_orig/1024/1024:.2f} MB, after={total_new/1024/1024:.2f} MB"
    )


def _optimize_jpeg(path: Path, resize_to=None, quality: int = 84, dry_run: bool = False, verify_only: bool = False):
    orig_bytes = path.stat().st_size
    with Image.open(path) as im:
        im.load()
        w, h = im.size
        src_rgb = im.convert("RGB")
    if resize_to and (w, h) != tuple(resize_to):
        nw, nh = resize_to
        work_im = src_rgb.resize((nw, nh), Image.Resampling.LANCZOS)
    else:
        nw, nh = w, h
        work_im = src_rgb

    if verify_only or dry_run:
        if dry_run:
            print(f"[DRY-RUN] {path.relative_to(ROOT)}: {w}x{h} -> {nw}x{nh}, {orig_bytes/1024:.1f} KB")
        return orig_bytes, orig_bytes, False

    tmp_path = _safe_temp_path(path, ".jpg")
    try:
        work_im.save(tmp_path, format="JPEG", quality=quality, optimize=True, progressive=False)
        new_bytes = tmp_path.stat().st_size
        with Image.open(tmp_path) as check_im:
            check_im.load()
            if check_im.size != (nw, nh):
                raise ValueError(f"JPEG size mismatch {check_im.size} != {(nw, nh)}")
            diff = _mean_abs_rgb_diff(work_im, check_im)
            if diff >= MAX_RGB_DIFF:
                raise ValueError(f"JPEG diff quá ngưỡng ({diff:.2f}): {path.name}")
        if new_bytes < orig_bytes:
            os.replace(tmp_path, path)
            return orig_bytes, new_bytes, True
        return orig_bytes, orig_bytes, False
    finally:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)


def optimize_gui_items(oxipng_bin: str, dry_run: bool = False, verify_only: bool = False):
    total_orig = 0
    total_new = 0
    changed = 0

    extra_count = 0
    main_menu_jpg = GAME_DIR / "gui" / "main_menu.jpg"
    if main_menu_jpg.is_file():
        extra_count += 1
        with Image.open(main_menu_jpg) as im:
            mw, mh = im.size
        target_sz = (1920, int(round(mh * (1920.0 / mw)))) if mw > 1920 else (mw, mh)
        ob, nb, ch = _optimize_jpeg(main_menu_jpg, resize_to=target_sz, quality=84, dry_run=dry_run, verify_only=verify_only)
        total_orig += ob
        total_new += nb
        changed += int(ch)

    school_map_webp = GAME_DIR / "images" / "ui" / "school_map.webp"
    if school_map_webp.is_file():
        extra_count += 1
        with Image.open(school_map_webp) as im:
            im.load()
            if im.size != (1024, 601):
                raise ValueError(f"school_map.webp sai kich thuoc: {im.size} != (1024, 601)")
        ob = school_map_webp.stat().st_size
        total_orig += ob
        total_new += ob

    png_files = sorted((GAME_DIR / "gui").rglob("*.png")) + sorted((GAME_DIR / "images" / "items").glob("*.png"))
    for path in png_files:
        orig_bytes = path.stat().st_size
        total_orig += orig_bytes
        with Image.open(path) as im:
            im.load()
            orig_size = im.size
            orig_mode = im.mode

        if verify_only or dry_run:
            total_new += orig_bytes
            continue

        if not oxipng_bin:
            raise RuntimeError("Không tìm thấy oxipng.exe để tối ưu PNG lossless.")

        tmp_path = _safe_temp_path(path, ".png")
        try:
            shutil.copyfile(path, tmp_path)
            res = subprocess.run(
                [oxipng_bin, "-o", "4", "--nc", "--strip", "safe", "--quiet", str(tmp_path)],
                capture_output=True,
                text=True,
                check=False,
            )
            if res.returncode != 0:
                raise RuntimeError(f"oxipng lỗi với {path.name}: {res.stderr}")
            new_bytes = tmp_path.stat().st_size
            with Image.open(tmp_path) as check_im:
                check_im.load()
                if check_im.size != orig_size or check_im.mode != orig_mode:
                    raise ValueError(f"PNG metadata thay đổi: {path.name}")
            if new_bytes < orig_bytes:
                os.replace(tmp_path, path)
                total_new += new_bytes
                changed += 1
            else:
                total_new += orig_bytes
        finally:
            if tmp_path.exists():
                tmp_path.unlink(missing_ok=True)

    print(
        f"[GUI+ITEMS+UI] files={len(png_files) + extra_count}, changed={changed}, "
        f"before={total_orig/1024:.1f} KB, after={total_new/1024:.1f} KB"
    )


def _probe_audio(ffprobe_bin: str, path: Path):
    res = subprocess.run(
        [
            ffprobe_bin,
            "-v",
            "error",
            "-show_entries",
            "format=duration:stream=codec_name,sample_rate,channels",
            "-of",
            "json",
            str(path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if res.returncode != 0:
        raise RuntimeError(f"ffprobe lỗi với {path.name}: {res.stderr}")
    data = json.loads(res.stdout)
    st = data["streams"][0]
    fm = data["format"]
    return {
        "codec": st.get("codec_name", ""),
        "sample_rate": int(st.get("sample_rate", 0)),
        "channels": int(st.get("channels", 0)),
        "duration": float(fm.get("duration", 0.0)),
    }


def optimize_audio(ffmpeg_bin: str, ffprobe_bin: str, dry_run: bool = False, verify_only: bool = False):
    ogg_files = sorted((GAME_DIR / "audio").rglob("*.ogg"))
    total_orig = 0
    total_new = 0
    changed = 0

    for path in ogg_files:
        orig_bytes = path.stat().st_size
        total_orig += orig_bytes
        info = _probe_audio(ffprobe_bin, path)
        if info["codec"] != "vorbis" or info["duration"] <= 0:
            raise ValueError(f"Audio gốc không hợp lệ: {path.name} ({info})")

        stem = path.stem
        rel_str = path.relative_to(GAME_DIR / "audio").as_posix()
        target_sr = min(info["sample_rate"], 44100)

        if stem in MAIN_BGM_STEMS:
            target_ch = info["channels"]
            q_level = "3"
        elif stem in AMBIENT_BGM_STEMS:
            target_ch = info["channels"]
            q_level = "2"
        elif rel_str == "sfx/ringtone.ogg" or rel_str.startswith("sfx/textbleep/"):
            target_ch = 1
            q_level = "3"
        else:
            target_ch = info["channels"]
            q_level = "3"

        if verify_only:
            total_new += orig_bytes
            continue

        if dry_run:
            print(
                f"[DRY-RUN] {rel_str}: {orig_bytes/1024:.1f} KB, "
                f"{info['sample_rate']}Hz/{info['channels']}ch -> {target_sr}Hz/{target_ch}ch q={q_level}"
            )
            total_new += orig_bytes
            continue

        tmp_path = _safe_temp_path(path, ".ogg")
        try:
            cmd = [
                ffmpeg_bin,
                "-y",
                "-v",
                "error",
                "-i",
                str(path),
                "-vn",
                "-map_metadata",
                "-1",
                "-ar",
                str(target_sr),
                "-ac",
                str(target_ch),
                "-c:a",
                "libvorbis",
                "-q:a",
                q_level,
                str(tmp_path),
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, check=False)
            if res.returncode != 0:
                raise RuntimeError(f"ffmpeg lỗi với {path.name}: {res.stderr}")

            new_info = _probe_audio(ffprobe_bin, tmp_path)
            if new_info["codec"] != "vorbis":
                raise ValueError(f"Audio sau nén không phải vorbis: {path.name}")
            if abs(new_info["duration"] - info["duration"]) > MAX_AUDIO_DURATION_DIFF:
                raise ValueError(
                    f"Lệch thời lượng quá {MAX_AUDIO_DURATION_DIFF}s ở {path.name}: "
                    f"{info['duration']:.3f}s -> {new_info['duration']:.3f}s"
                )

            new_bytes = tmp_path.stat().st_size
            if new_bytes < orig_bytes:
                os.replace(tmp_path, path)
                total_new += new_bytes
                changed += 1
            else:
                total_new += orig_bytes
        finally:
            if tmp_path.exists():
                tmp_path.unlink(missing_ok=True)

    print(
        f"[AUDIO] files={len(ogg_files)}, changed={changed}, "
        f"before={total_orig/1024:.1f} KB, after={total_new/1024:.1f} KB"
    )


def main():
    parser = argparse.ArgumentParser(description="Tối ưu tài nguyên cho game_noel")
    parser.add_argument(
        "--mode",
        choices=("bg-cg", "gui-items", "audio", "all"),
        default="all",
        help="Nhóm tài nguyên cần tối ưu",
    )
    parser.add_argument("--dry-run", action="store_true", help="Chỉ liệt kê thay đổi dự kiến")
    parser.add_argument("--verify", action="store_true", help="Chỉ kiểm tra decode tài nguyên hiện tại")
    parser.add_argument("--oxipng", default=None, help="Đường dẫn tới oxipng.exe")
    parser.add_argument("--ffmpeg", default=None, help="Đường dẫn tới ffmpeg.exe")
    parser.add_argument("--ffprobe", default=None, help="Đường dẫn tới ffprobe.exe")
    args = parser.parse_args()

    oxipng_bin = args.oxipng or find_tool("oxipng", [r"C:\Users\kishikuun\Tools\oxipng.exe"])
    ffmpeg_bin = args.ffmpeg or find_tool("ffmpeg", [r"C:\ffmpeg\bin\ffmpeg.exe"])
    ffprobe_bin = args.ffprobe or find_tool("ffprobe", [r"C:\ffmpeg\bin\ffprobe.exe"])

    if args.mode in ("bg-cg", "all"):
        optimize_bg_cg(dry_run=args.dry_run, verify_only=args.verify)
    if args.mode in ("gui-items", "all"):
        optimize_gui_items(oxipng_bin=oxipng_bin, dry_run=args.dry_run, verify_only=args.verify)
    if args.mode in ("audio", "all"):
        if not ffmpeg_bin or not ffprobe_bin:
            print("Lỗi: cần có ffmpeg và ffprobe để tối ưu/kiểm tra audio.", file=sys.stderr)
            return 1
        optimize_audio(ffmpeg_bin=ffmpeg_bin, ffprobe_bin=ffprobe_bin, dry_run=args.dry_run, verify_only=args.verify)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
