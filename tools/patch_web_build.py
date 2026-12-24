#!/usr/bin/env python3
"""Idempotent post-processor for Ren'Py Web HTML5 builds.

Applies multi-aspect safe-area viewport sync, adaptive mobile DPR/WebGL
antialias optimizations (for old iPhone/Android & non-Chrome browsers),
touch-safe #overlayDiv forwarding, OMORI chalkboard #inputDiv styling,
and a clean Mobile (iOS / Android) web-presplash image.
"""

import os
import re
import sys
import zipfile


HTML_MARKER = "<!-- QHQN_MOBILE_WEB_PATCH_V2 -->"
PREJS_MARKER = "/* QHQN_OVERLAY_TOUCH_PATCH_V2 */"

EXTRA_HEAD_STYLE = """
  <!-- QHQN_MOBILE_WEB_PATCH_V2 -->
  <style id="qhqn-mobile-style">
    html, body {
      width: 100%;
      height: 100%;
      height: 100dvh;
      overflow: hidden;
      background: #000;
      margin: 0;
      padding: 0;
      overscroll-behavior: none;
      -webkit-user-select: none;
      user-select: none;
      -webkit-touch-callout: none;
      -webkit-tap-highlight-color: transparent;
      touch-action: manipulation;
    }

    #canvas, #overlayDiv {
      position: fixed;
      top: env(safe-area-inset-top, 0px);
      left: env(safe-area-inset-left, 0px);
      width: calc(var(--qhqn-vw, 100%) - env(safe-area-inset-left, 0px) - env(safe-area-inset-right, 0px));
      height: calc(var(--qhqn-vh, 100dvh) - env(safe-area-inset-top, 0px) - env(safe-area-inset-bottom, 0px));
      border: 0 none;
      touch-action: none;
    }

    #inputDiv {
      background: rgba(10, 12, 18, 0.96) !important;
      border: 2px solid #e2e8f0;
      box-shadow: 0 8px 28px rgba(0, 0, 0, 0.78);
      border-radius: 0 !important;
      width: min(88vw, 580px) !important;
      min-width: 260px !important;
      margin: 0 auto;
      padding: 14px 18px !important;
      position: fixed !important;
      top: calc(env(safe-area-inset-top, 0px) + 14px) !important;
      left: 0;
      right: 0;
      box-sizing: border-box;
      z-index: 40;
    }

    #inputPrompt {
      color: #f8fafc !important;
      font-size: clamp(16px, 2.5vw, 22px) !important;
      font-weight: 700;
      margin: 0 0 10px 0 !important;
    }

    .inputRow {
      display: flex;
      gap: 10px;
      align-items: center;
    }

    #inputText {
      flex: 1 1 auto;
      min-width: 0;
      font-size: clamp(16px, 2.6vw, 22px) !important;
      padding: 9px 12px !important;
      background: rgba(20, 24, 34, 0.96) !important;
      border: 1px solid #f2c96b !important;
      border-radius: 0 !important;
      color: #ffe49e !important;
      outline: none;
      -webkit-user-select: text;
      user-select: text;
      box-sizing: border-box;
    }

    #inputText:focus {
      color: #ffffff !important;
      border-color: #fde68a !important;
    }

    #inputSubmit {
      flex: 0 0 auto;
      padding: 9px 18px;
      font-size: clamp(16px, 2.2vw, 20px);
      font-weight: 700;
      background: #f2c96b;
      color: #0b0d12;
      border: 1px solid #fde68a;
      border-radius: 0;
      cursor: pointer;
    }

    #portraitTipBar {
      display: none;
      position: fixed;
      top: calc(env(safe-area-inset-top, 0px) + 6px);
      left: 50%;
      transform: translateX(-50%);
      z-index: 35;
      background: rgba(10, 13, 20, 0.92);
      border: 1px solid #f2c96b;
      color: #f8fafc;
      font-size: 13px;
      padding: 6px 12px;
      max-width: 92vw;
      box-sizing: border-box;
      align-items: center;
      gap: 10px;
    }

    #portraitTipBar button {
      background: transparent;
      border: 1px solid #94a3b8;
      color: #f2c96b;
      font-size: 13px;
      padding: 2px 8px;
      cursor: pointer;
    }

    @media (max-height: 460px) {
      #inputDiv {
        top: calc(env(safe-area-inset-top, 0px) + 8px) !important;
        padding: 10px 14px !important;
      }
      #inputPrompt {
        margin-bottom: 6px !important;
      }
    }
  </style>
"""

EARLY_PERF_SCRIPT = """  <script id="qhqn-mobile-early-shim">
    (function() {
      // 1. Safari / old iOS (<=14.4) / restricted WebKit WebAudio shim & StereoPanner polyfill
      if (typeof window.AudioContext === 'undefined') {
        if (typeof window.webkitAudioContext !== 'undefined') {
          window.AudioContext = window.webkitAudioContext;
        } else {
          window.AudioContext = function() {
            this.state = 'running';
            this.sampleRate = 44100;
            this.currentTime = 0;
            this.destination = {};
            var mkParam = function(v) { return { value: v, setValueAtTime: function() {}, linearRampToValueAtTime: function() {}, exponentialRampToValueAtTime: function() {}, cancelScheduledValues: function() {} }; };
            var mkNode = function() { return { connect: function(dest) { return dest; }, disconnect: function() {}, gain: mkParam(1), pan: mkParam(0) }; };
            this.resume = function() { return Promise.resolve(); };
            this.suspend = function() { return Promise.resolve(); };
            this.close = function() { return Promise.resolve(); };
            this.createGain = mkNode;
            this.createStereoPanner = mkNode;
            this.createScriptProcessor = function() { return { connect: function(dest) { return dest; }, disconnect: function() {}, onaudioprocess: null }; };
            this.createBufferSource = function() { return { buffer: null, loop: false, onended: null, playbackRate: mkParam(1), connect: function(dest) { return dest; }, disconnect: function() {}, start: function() {}, stop: function() {} }; };
            this.decodeAudioData = function(b, ok) { if (ok) ok({}); return Promise.resolve({}); };
          };
        }
      }
      if (window.AudioContext && window.AudioContext.prototype && !window.AudioContext.prototype.createStereoPanner) {
        window.AudioContext.prototype.createStereoPanner = function() {
          var g = this.createGain ? this.createGain() : { connect: function() {}, disconnect: function() {} };
          g.pan = { value: 0, setValueAtTime: function() {}, linearRampToValueAtTime: function() {}, exponentialRampToValueAtTime: function() {}, cancelScheduledValues: function() {} };
          return g;
        };
      }

      // 2. Detect mobile / old iOS / old Android / non-Chrome Android browsers (exclude desktop Opera/CocCoc)
      var ua = navigator.userAgent || '';
      var isMob = /Android|iPhone|iPad|iPod|Mobile|Tablet|Silk|SamsungBrowser|UCBrowser|MiuiBrowser|VivoBrowser|HeyTapBrowser|HuaweiBrowser|Quark/i.test(ua) ||
        ((navigator.maxTouchPoints || 0) > 0 && window.matchMedia && window.matchMedia('(pointer: coarse)').matches);
      var mem = Number(navigator.deviceMemory || 0);
      var cores = Number(navigator.hardwareConcurrency || 0);
      var isIOS = /iPhone|iPad|iPod/i.test(ua) || ((navigator.maxTouchPoints || 0) > 0 && /Macintosh/i.test(ua));
      var isLowEnd = (!isIOS && ((mem > 0 && mem <= 4) || (cores > 0 && cores <= 4))) ||
        /Firefox|SamsungBrowser|UCBrowser|MiuiBrowser|VivoBrowser|HeyTapBrowser|iPhone OS 1[0-5]/i.test(ua);

      // 3. Pixel-budgeted cached DPR (prevents 2110x700 WebGL explosion on iPhone 14 Safari)
      var rawDpr = (typeof window.devicePixelRatio === 'number' && window.devicePixelRatio > 0) ? window.devicePixelRatio : 1;
      var cachedDpr = 1.0;
      var lastVw = 0;
      var lastVh = 0;
      function recomputeDpr(vw, vh) {
        if (isLowEnd) {
          cachedDpr = 1.0;
          return cachedDpr;
        }
        try {
          var maxPx = 750000;
          var byPx = Math.sqrt(maxPx / Math.max(1, vw * vh));
          var dpr = Math.max(1.0, Math.min(rawDpr, 1.5, byPx));
          cachedDpr = Math.round(dpr * 100) / 100;
        } catch (e) {
          cachedDpr = 1.0;
        }
        return cachedDpr;
      }
      recomputeDpr(
        (window.visualViewport && window.visualViewport.width) || window.innerWidth || 1280,
        (window.visualViewport && window.visualViewport.height) || window.innerHeight || 720
      );
      window.__qhqnEffectiveDpr = function() { return cachedDpr; };
      if (isMob && typeof window.devicePixelRatio === 'number') {
        try {
          Object.defineProperty(window, 'devicePixelRatio', {
            get: function() { return cachedDpr; },
            configurable: true
          });
        } catch (e) {}
      }

      // 3b. Debounced IDBFS flush + non-blocking native JS save mirror (never freezes frames)
      var _qhqnSyncInFlight = false;
      var _qhqnSyncPending = false;
      var _qhqnLastSyncAt = 0;
      var _qhqnPendingMirror = null;
      var _qhqnMirrorTimer = null;
      function _qhqnGetFs() {
        if (typeof FS !== 'undefined' && FS) return FS;
        if (window.Module && window.Module.FS) return window.Module.FS;
        return null;
      }
      window.__qhqnSyncFs = function(force) {
        try {
          if (_qhqnSyncInFlight) {
            if (force) _qhqnSyncPending = true;
            return;
          }
          var now = Date.now();
          if (!force && (now - _qhqnLastSyncAt) < 2000) return;
          var fs = _qhqnGetFs();
          if (fs && typeof fs.syncfs === 'function') {
            _qhqnSyncInFlight = true;
            _qhqnSyncPending = false;
            _qhqnLastSyncAt = now;
            fs.syncfs(false, function() {
              _qhqnSyncInFlight = false;
              if (_qhqnSyncPending) {
                _qhqnSyncPending = false;
                window.__qhqnSyncFs(true);
              }
            });
          }
        } catch (e) {
          _qhqnSyncInFlight = false;
        }
      };
      function _qhqnFlushMirrorNow() {
        if (_qhqnMirrorTimer) { clearTimeout(_qhqnMirrorTimer); _qhqnMirrorTimer = null; }
        var job = _qhqnPendingMirror;
        _qhqnPendingMirror = null;
        if (!job) return;
        try {
          var fs = _qhqnGetFs();
          if (!fs || !job.filePath || !job.slotId) { window.__qhqnSyncFs(true); return; }
          var bytes = fs.readFile(job.filePath);
          if (!bytes || !bytes.length || bytes.length > 524288) { window.__qhqnSyncFs(true); return; }
          var parts = [];
          var step = 32768;
          for (var i = 0; i < bytes.length; i += step) {
            parts.push(String.fromCharCode.apply(null, bytes.subarray(i, Math.min(i + step, bytes.length))));
          }
          var payload = JSON.stringify({ slot: String(job.slotId), b64: btoa(parts.join('')) });
          try { window.localStorage.setItem('qhqn_noel_save_v1', payload); } catch (e) {}
        } catch (e) {}
        window.__qhqnSyncFs(true);
      }
      window.__qhqnMirrorSave = function(filePath, slotId) {
        _qhqnPendingMirror = { filePath: filePath, slotId: slotId };
        if (_qhqnMirrorTimer) clearTimeout(_qhqnMirrorTimer);
        _qhqnMirrorTimer = setTimeout(_qhqnFlushMirrorNow, 60);
      };
      window.__qhqnRestoreSave = function(saveDir) {
        try {
          var fs = _qhqnGetFs();
          if (!fs || !saveDir) return 0;
          var raw = window.localStorage.getItem('qhqn_noel_save_v1');
          if (!raw) return 0;
          var d = JSON.parse(raw);
          if (!d || !d.slot || !d.b64 || !/^[A-Za-z0-9_-]+$/.test(String(d.slot))) return 0;
          var dir = saveDir.replace(/\\/$/, '');
          var target = dir + '/' + d.slot + '-LT1.save';
          try {
            var st = fs.stat(target);
            if (st && st.size > 0) return 0;
          } catch (e) {}
          var bin = atob(d.b64);
          if (!bin.length || bin.length > 524288) return 0;
          var out = new Uint8Array(bin.length);
          for (var j = 0; j < bin.length; j++) out[j] = bin.charCodeAt(j);
          try { if (fs.mkdirTree) fs.mkdirTree(dir); } catch (e) {}
          fs.writeFile(target, out);
          window.__qhqnSyncFs(true);
          return 1;
        } catch (e) {
          return 0;
        }
      };
      document.addEventListener('visibilitychange', function() {
        if (document.visibilityState === 'hidden') {
          _qhqnFlushMirrorNow();
          window.__qhqnSyncFs(true);
        }
      });
      window.addEventListener('pagehide', function() {
        _qhqnFlushMirrorNow();
        window.__qhqnSyncFs(true);
      });

      // 4. Disable heavy WebGL MSAA on mobile GPUs to cut fillrate lag across Safari/Firefox/Samsung/old Android
      if (isMob && typeof HTMLCanvasElement !== 'undefined') {
        var origGetContext = HTMLCanvasElement.prototype.getContext;
        HTMLCanvasElement.prototype.getContext = function(type, attrs) {
          if (type === 'webgl' || type === 'webgl2' || type === 'experimental-webgl') {
            var patched = {};
            if (attrs && typeof attrs === 'object') {
              for (var k in attrs) {
                if (Object.prototype.hasOwnProperty.call(attrs, k)) {
                  patched[k] = attrs[k];
                }
              }
            }
            patched.antialias = false;
            patched.powerPreference = patched.powerPreference || 'default';
            return origGetContext.call(this, type, patched);
          }
          return origGetContext.call(this, type, attrs);
        };
      }

      // 5. Multi-aspect visualViewport & orientation resize sync + portrait hint bar
      window.addEventListener('DOMContentLoaded', function() {
        var dismissedPortrait = false;
        var tipBar = document.getElementById('portraitTipBar');
        var tipClose = document.getElementById('portraitTipClose');
        if (tipClose) {
          tipClose.addEventListener('click', function() {
            dismissedPortrait = true;
            if (tipBar) tipBar.style.display = 'none';
          });
        }

        function syncViewport() {
          try {
            var vv = window.visualViewport;
            var vw = vv ? Math.round(vv.width) : window.innerWidth;
            var vh = vv ? Math.round(vv.height) : window.innerHeight;
            var changed = (vw !== lastVw || vh !== lastVh);
            if (!changed) return false;
            lastVw = vw;
            lastVh = vh;
            recomputeDpr(vw, vh);
            document.documentElement.style.setProperty('--qhqn-vw', vw + 'px');
            document.documentElement.style.setProperty('--qhqn-vh', vh + 'px');
            document.documentElement.style.height = vh + 'px';
            document.body.style.height = vh + 'px';
            if (tipBar) {
              var showPortrait = isMob && !dismissedPortrait && vh > vw && vw <= 640;
              tipBar.style.display = showPortrait ? 'flex' : 'none';
            }
            return true;
          } catch (e) {
            return false;
          }
        }

        var resizeTimer = null;
        function scheduleSync() {
          if (!syncViewport()) return;
          if (resizeTimer) clearTimeout(resizeTimer);
          resizeTimer = setTimeout(function() {
            try { window.dispatchEvent(new Event('resize')); } catch (e) {}
          }, 150);
        }

        syncViewport();
        window.addEventListener('orientationchange', scheduleSync);
        if (window.visualViewport) {
          window.visualViewport.addEventListener('resize', scheduleSync);
        } else {
          window.addEventListener('resize', scheduleSync);
        }
      });
    })();
  </script>
"""

INPUT_DIV_OLD_RE = re.compile(
    r'<div id="inputDiv" class="hidden">.*?</div>\s*(?=<script)',
    re.DOTALL,
)

INPUT_DIV_NEW = """<div id="portraitTipBar" role="status">
    <span>Xoay ngang điện thoại để chữ to và chơi mượt hơn</span>
    <button type="button" id="portraitTipClose" aria-label="Đóng">✕</button>
  </div>

  <div id="inputDiv" class="hidden">
    <form id="inputForm">
      <div id="inputPrompt"></div>
      <div class="inputRow">
        <input id="inputText" type="text" enterkeyhint="done" autocomplete="off">
        <button type="submit" id="inputSubmit">OK</button>
      </div>
    </form>
  </div>

  """

OVERLAY_OLD = """    let overlayDiv = document.getElementById("overlayDiv");

    for (let eventName of ["mousedown", "mouseup", "mousemove" ]) {
        overlayDiv.addEventListener(eventName, function (e) {
            canvas.dispatchEvent(new MouseEvent(e.type, e));

            if (e.type == "mouseup") {
                overlayDiv.remove();
            }

        });

    };"""

OVERLAY_OLD_POINTER = """    let overlayDiv = document.getElementById("overlayDiv");
    for (let eventName of ["pointerdown", "pointerup", "pointermove"]) {
        overlayDiv.addEventListener(eventName, function (e) {
            canvas.dispatchEvent(new PointerEvent(e.type, e));
            if (e.type == "pointerup") {
                overlayDiv.remove();
            }
        });
    }"""

OVERLAY_NEW_POINTER = """    /* QHQN_OVERLAY_TOUCH_PATCH_V2 */
    let overlayDiv = document.getElementById("overlayDiv");
    if (overlayDiv) {
        let cleared = false;
        function clearOverlay() {
            if (cleared) return;
            cleared = true;
            if (overlayDiv && overlayDiv.parentNode) {
                overlayDiv.remove();
            }
        }
        for (let eventName of ["pointerdown", "pointerup", "pointermove"]) {
            overlayDiv.addEventListener(eventName, function (e) {
                canvas.dispatchEvent(new PointerEvent(e.type, e));
                if (e.type === "pointerup") {
                    clearOverlay();
                }
            });
        }
        overlayDiv.addEventListener("pointerdown", function (e) {
            if (e && e.pointerType === "mouse") return;
            clearOverlay();
        }, { passive: true });
    }"""

OVERLAY_NEW = """    /* QHQN_OVERLAY_TOUCH_PATCH_V2 */
    let overlayDiv = document.getElementById("overlayDiv");
    if (overlayDiv) {
        let cleared = false;
        function clearOverlay() {
            if (cleared) return;
            cleared = true;
            if (overlayDiv && overlayDiv.parentNode) {
                overlayDiv.remove();
            }
        }
        for (let eventName of ["mousedown", "mouseup", "mousemove"]) {
            overlayDiv.addEventListener(eventName, function (e) {
                canvas.dispatchEvent(new MouseEvent(e.type, e));
                if (e.type === "mouseup") {
                    clearOverlay();
                }
            });
        }
        overlayDiv.addEventListener("touchstart", function (e) {
            if (cleared) return;
            try {
                var t = e.changedTouches && e.changedTouches[0];
                if (t) {
                    var opts = {
                        bubbles: true, cancelable: true, button: 0, buttons: 1,
                        clientX: t.clientX, clientY: t.clientY
                    };
                    canvas.dispatchEvent(new MouseEvent("mousedown", opts));
                    canvas.dispatchEvent(new MouseEvent("mouseup", Object.assign({}, opts, { buttons: 0 })));
                }
            } catch (err) {}
            clearOverlay();
        }, { passive: true });
        overlayDiv.addEventListener("pointerdown", function (e) {
            if (e && e.pointerType === "mouse") return;
            clearOverlay();
        }, { passive: true });
    }"""


def patch_index_html(web_dir):
    path = os.path.join(web_dir, "index.html")
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    # Ensure vi lang and viewport-fit=cover
    html = html.replace('<html lang="en-us">', '<html lang="vi">')
    html = re.sub(
        r'<meta name="viewport"[^>]*>',
        '<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">',
        html,
        count=1,
    )

    # Strip previous QHQN mobile patch blocks so re-runs always apply the latest patch cleanly
    html = re.sub(r'[ \t]*' + re.escape(HTML_MARKER) + r'[ \t]*\r?\n?', "", html)
    html = re.sub(r'[ \t]*<style id="qhqn-mobile-style">.*?</style>[ \t]*\r?\n?', "", html, flags=re.DOTALL)
    html = re.sub(r'[ \t]*<script id="qhqn-mobile-early-shim">.*?</script>[ \t]*\r?\n?', "", html, flags=re.DOTALL)
    html = re.sub(r'\s*</head>', EXTRA_HEAD_STYLE + EARLY_PERF_SCRIPT + "</head>", html, count=1)

    if 'id="inputSubmit"' not in html:
        html, n = INPUT_DIV_OLD_RE.subn(INPUT_DIV_NEW, html, count=1)
        if n != 1:
            raise RuntimeError("Could not locate #inputDiv block in index.html")

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path


def patch_renpy_pre_js(web_dir):
    path = os.path.join(web_dir, "renpy-pre.js")
    with open(path, "r", encoding="utf-8") as f:
        js = f.read()

    if PREJS_MARKER not in js:
        if OVERLAY_OLD in js:
            js = js.replace(OVERLAY_OLD, OVERLAY_NEW, 1)
        elif OVERLAY_OLD_POINTER in js:
            js = js.replace(OVERLAY_OLD_POINTER, OVERLAY_NEW_POINTER, 1)
        else:
            raise RuntimeError("Could not locate stock overlayDiv block in renpy-pre.js")

    with open(path, "w", encoding="utf-8") as f:
        f.write(js)
    return path


def generate_presplash(project_dir, web_dir):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return None

    bg_path = os.path.join(project_dir, "game", "gui", "main_menu.jpg")
    if not os.path.exists(bg_path):
        return None

    im = Image.open(bg_path).convert("RGB")
    # Center-crop to 16:9 1280x720
    tw, th = 1280, 720
    iw, ih = im.size
    target_ratio = tw / float(th)
    src_ratio = iw / float(ih)
    if src_ratio > target_ratio:
        nw = int(ih * target_ratio)
        left = (iw - nw) // 2
        im = im.crop((left, 0, left + nw, ih))
    else:
        nh = int(iw / target_ratio)
        top = (ih - nh) // 2
        im = im.crop((0, top, iw, top + nh))
    im = im.resize((tw, th), Image.Resampling.LANCZOS).convert("RGBA")

    # Left dark gradient scrim for crisp chalk text
    scrim = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    for x in range(int(tw * 0.68)):
        a = int(205 * max(0.0, 1.0 - (x / (tw * 0.68)) ** 1.35))
        sd.line([(x, 0), (x, th)], fill=(6, 9, 14, a))
    im = Image.alpha_composite(im, scrim)
    draw = ImageDraw.Draw(im)

    font_dir = os.path.join(project_dir, "game", "fonts")
    f_mono = ImageFont.truetype(os.path.join(font_dir, "JetBrainsMono-Regular.ttf"), 20)
    f_sub = ImageFont.truetype(os.path.join(font_dir, "JetBrainsMono-Bold.ttf"), 22)
    f_disp1 = ImageFont.truetype(os.path.join(font_dir, "ShantellSans-Bold.ttf"), 38)
    f_disp2 = ImageFont.truetype(os.path.join(font_dir, "ShantellSans-Bold.ttf"), 56)

    draw.text((64, 210), "FILE 24.12 // THPT QUỐC HỌC QUY NHƠN", font=f_mono, fill=(242, 201, 107, 255))
    draw.text((64, 248), "Cây thông, kỳ thi &", font=f_disp1, fill=(248, 250, 252, 255))
    draw.text((64, 294), "GIÁNG SINH", font=f_disp2, fill=(242, 201, 107, 255))
    draw.rectangle([64, 378, 430, 381], fill=(242, 201, 107, 220))
    draw.text((64, 402), "Đang tải tài nguyên... / Loading...", font=f_sub, fill=(241, 245, 249, 255))
    draw.text(
        (64, 440),
        "Mobile (iOS / Android): Xoay ngang màn hình để chơi mượt nhất",
        font=f_mono,
        fill=(226, 232, 240, 240),
    )

    out_path = os.path.join(web_dir, "web-presplash.jpg")
    im.convert("RGB").save(out_path, "JPEG", quality=88, optimize=True)
    return out_path


def repack_zip(web_dir, zip_path):
    abs_zip = os.path.abspath(zip_path)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for root, _, files in os.walk(web_dir):
            for fn in files:
                full = os.path.join(root, fn)
                if os.path.abspath(full) == abs_zip:
                    continue
                rel = os.path.relpath(full, web_dir).replace(os.sep, "/")
                zf.write(full, rel)
    return os.path.getsize(zip_path)


def main():
    if len(sys.argv) < 2:
        print("Usage: python tools/patch_web_build.py <web_build_dir> [output_zip_path]")
        sys.exit(2)
    web_dir = os.path.abspath(sys.argv[1])
    project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    patch_index_html(web_dir)
    patch_renpy_pre_js(web_dir)
    generate_presplash(project_dir, web_dir)
    print(f"PATCHED_WEB_DIR={web_dir}")
    if len(sys.argv) >= 3:
        zip_path = os.path.abspath(sys.argv[2])
        sz = repack_zip(web_dir, zip_path)
        print(f"PACKED_WEB_ZIP={zip_path} ({sz} bytes)")


if __name__ == "__main__":
    main()
