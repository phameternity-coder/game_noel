#!/usr/bin/env python3
"""Single-pass release packer:
- Windows EXE: built directly from repo (full 1920x1080 BGs, 96k BGM, full boil).
- Web HTML5 & Android APK: built from temp staging copy with B1 (1280x720 BGs/CGs),
  B2 (64k music / 48k mono noise BGM), and B6 (1x1 transparent boil f1/f2 stubs).
"""

import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import zipfile
from PIL import Image

REPO = pathlib.Path(r"C:\Users\kishikuun\Documents\game_noel-main")
SDK = pathlib.Path(r"C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk")
RENPY_PY = SDK / "lib" / "py3-windows-x86_64" / "python.exe"
RENPY_SCRIPT = SDK / "renpy.py"
LAUNCHER = SDK / "launcher"
DEV_PY = pathlib.Path(r"C:\Users\kishikuun\AppData\Local\Programs\Python\Python314\python.exe")
RELEASES = pathlib.Path(r"C:\Users\kishikuun\Tools\game_noel_releases")
APKSIGNER = SDK / "rapt" / "Sdk" / "build-tools" / "34.0.0" / "apksigner.bat"
KEYSTORE_BAK = RELEASES / "android_signing_backup" / "android.keystore"
STAGE_DIR = pathlib.Path(r"C:\Users\kishikuun\.gemini\antigravity-cli\brain\0cb4bc88-a67a-4abc-b70e-8c1f978a765b\scratch\mobile_stage")

SKIP_TOP = {".git", ".pytest_cache", "fanpage_screenshots", "tests", "__pycache__"}
NOISE_KEYS = ("birdchirping", "wind_noise", "school_noise")


def _ignore(dirpath, names):
    out = []
    dp = pathlib.Path(dirpath)
    for n in names:
        if n in SKIP_TOP or n.endswith((".rpyc", ".rpymc")):
            out.append(n)
        elif dp == REPO / "game" and n in ("cache", "saves"):
            out.append(n)
    return out


def apply_mobile_lite_stage(stage: pathlib.Path):
    # B1: Resize bg/**/*.webp and cg/**/*.webp to 1280x720 WebP Q76
    b1_before = b1_after = 0
    for sub in ("bg", "cg"):
        d = stage / "game" / "images" / sub
        if not d.exists():
            continue
        for p in d.rglob("*.webp"):
            b1_before += p.stat().st_size
            with Image.open(p) as im:
                im = im.convert("RGB")
                if im.size != (1280, 720):
                    im = im.resize((1280, 720), Image.Resampling.LANCZOS)
                buf = io.BytesIO()
                im.save(buf, "WEBP", quality=76, method=6)
                data = buf.getvalue()
            p.write_bytes(data)
            b1_after += len(data)
    print(f"STAGE_B1_BG_CG: {b1_before/1024/1024:.2f} -> {b1_after/1024/1024:.2f} MB", flush=True)

    # B2: BGM -> 64k stereo (music) / 48k mono (ambient noise)
    b2_before = b2_after = 0
    for p in (stage / "game" / "audio" / "bgm").glob("*.ogg"):
        b2_before += p.stat().st_size
        is_noise = any(k in p.name.lower() for k in NOISE_KEYS)
        with tempfile.NamedTemporaryFile(suffix=".ogg", delete=False) as tf:
            tmp = pathlib.Path(tf.name)
        try:
            cmd = ["ffmpeg", "-y", "-i", str(p), "-vn", "-c:a", "libvorbis", "-ar", "44100"]
            cmd += ["-ac", "1", "-b:a", "48k"] if is_noise else ["-ac", "2", "-b:a", "64k"]
            cmd.append(str(tmp))
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if tmp.stat().st_size < p.stat().st_size:
                p.write_bytes(tmp.read_bytes())
            b2_after += p.stat().st_size
        finally:
            if tmp.exists():
                tmp.unlink()
    print(f"STAGE_B2_BGM: {b2_before/1024/1024:.2f} -> {b2_after/1024/1024:.2f} MB", flush=True)

    # B6: Stub *_f1.png and *_f2.png boil frames with 1x1 transparent PNG
    stub_buf = io.BytesIO()
    Image.new("RGBA", (1, 1), (0, 0, 0, 0)).save(stub_buf, "PNG", optimize=True)
    stub = stub_buf.getvalue()
    b6_before = b6_cnt = 0
    for p in (stage / "game" / "gui" / "custom").glob("*_f[12].png"):
        b6_before += p.stat().st_size
        p.write_bytes(stub)
        b6_cnt += 1
    print(f"STAGE_B6_BOIL: stubbed {b6_cnt} files (saved {b6_before/1024:.1f} KB)", flush=True)


def build_win():
    win_zip = RELEASES / "CayThongKyThiGiangSinh-1.0-win.zip"
    if win_zip.exists():
        win_zip.unlink()
    subprocess.run(
        [str(RENPY_PY), str(RENPY_SCRIPT), str(LAUNCHER), "distribute", "--package", "win", "--destination", str(RELEASES), str(REPO)],
        check=True,
    )
    with tempfile.TemporaryDirectory() as td:
        with zipfile.ZipFile(win_zip) as zf:
            zf.extractall(td)
        exe = next(pathlib.Path(td).rglob("CayThongKyThiGiangSinh.exe"))
        env = os.environ.copy()
        env["SDL_VIDEODRIVER"] = "dummy"
        env["SDL_AUDIODRIVER"] = "dummy"
        r = subprocess.run([str(exe), ".", "quit"], cwd=str(exe.parent), env=env)
        assert r.returncode == 0, f"EXE quit failed: {r.returncode}"
        assert not (exe.parent / "traceback.txt").exists(), "EXE produced traceback.txt"
    print(f"WIN_OK: {win_zip.stat().st_size/1024/1024:.2f} MB", flush=True)


def build_web_and_apk():
    if STAGE_DIR.exists():
        shutil.rmtree(STAGE_DIR)
    shutil.copytree(REPO, STAGE_DIR, ignore=_ignore)
    try:
        apply_mobile_lite_stage(STAGE_DIR)

        # Web HTML5
        web_dir = RELEASES / "web_build"
        if web_dir.exists():
            shutil.rmtree(web_dir)
        subprocess.run(
            [str(RENPY_PY), str(RENPY_SCRIPT), str(LAUNCHER), "web_build", str(STAGE_DIR), "--destination", str(web_dir)],
            check=True,
        )
        web_zip = RELEASES / "CayThongKyThiGiangSinh-1.0-web.zip"
        subprocess.run(
            [str(DEV_PY), str(REPO / "tools" / "patch_web_build.py"), str(web_dir), str(web_zip)],
            check=True,
        )
        print(f"WEB_OK: {web_zip.stat().st_size/1024/1024:.2f} MB", flush=True)

        # Signed Android universal APK (rapt/project/local.properties reads key.store from REPO)
        repo_ks = REPO / "android.keystore"
        shutil.copy2(KEYSTORE_BAK, STAGE_DIR / "android.keystore")
        shutil.copy2(KEYSTORE_BAK, repo_ks)
        android_json = {
            "expansion": False,
            "google_play_key": None,
            "google_play_salt": None,
            "heap_size": "3",
            "icon_name": "Cây thông & Kỳ thi",
            "include_pil": False,
            "include_sqlite": False,
            "layout": None,
            "name": "Cây thông, kỳ thi và Giáng sinh",
            "numeric_version": "110",
            "orientation": "sensorLandscape",
            "package": "org.qhqn.stem.caythonggiangsinh",
            "permissions": ["VIBRATE", "INTERNET"],
            "source": False,
            "store": "none",
            "update_always": True,
            "update_icons": True,
            "update_keystores": False,
        }
        (STAGE_DIR / "android.json").write_text(json.dumps(android_json, ensure_ascii=False, indent=2), encoding="utf-8")
        src_ico = Image.open(STAGE_DIR / "game" / "gui" / "window_icon.png").convert("RGBA").resize((288, 288), Image.Resampling.LANCZOS)
        fg = Image.new("RGBA", (432, 432), (0, 0, 0, 0))
        fg.paste(src_ico, (72, 72), src_ico)
        fg.save(STAGE_DIR / "android-icon_foreground.png")
        Image.new("RGBA", (432, 432), (10, 12, 18, 255)).save(STAGE_DIR / "android-icon_background.png")

        apk_tmp = STAGE_DIR.parent / "apk_out_v7"
        if apk_tmp.exists():
            shutil.rmtree(apk_tmp)
        apk_tmp.mkdir(parents=True)
        env = os.environ.copy()
        env["JAVA_HOME"] = r"C:\Users\kishikuun\Tools\jdk-21"
        env["PATH"] = env["JAVA_HOME"] + r"\bin;" + env.get("PATH", "")
        subprocess.run(
            [str(RENPY_PY), str(RENPY_SCRIPT), str(LAUNCHER), "android_build", str(STAGE_DIR), "--destination", str(apk_tmp)],
            check=True,
            env=env,
        )
        built_apk = next(apk_tmp.glob("*.apk"))
        final_apk = RELEASES / "CayThongKyThiGiangSinh-1.0-universal.apk"
        shutil.copy2(built_apk, final_apk)
        shutil.rmtree(apk_tmp)
        subprocess.run([str(APKSIGNER), "verify", "--print-certs", str(final_apk)], check=True, env=env, stdout=subprocess.DEVNULL)
        print(f"APK_OK: {final_apk.stat().st_size/1024/1024:.2f} MB", flush=True)
    finally:
        repo_ks = REPO / "android.keystore"
        if repo_ks.exists():
            repo_ks.unlink()
        if STAGE_DIR.exists():
            shutil.rmtree(STAGE_DIR)


def main():
    build_win()
    build_web_and_apk()
    # Clean any caches created inside repo root during win build
    cache = REPO / "game" / "cache"
    if cache.exists():
        shutil.rmtree(cache)
    for ext in ("*.rpyc", "*.rpymc"):
        for f in (REPO / "game").rglob(ext):
            f.unlink()
    print("ALL_3_RELEASES_BUILT_AND_VERIFIED", flush=True)


if __name__ == "__main__":
    main()
