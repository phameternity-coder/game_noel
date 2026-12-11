# Báo cáo Tối ưu Hóa & Dọn dẹp Dự án — Cây thông, kỳ thi và Giáng sinh

## 1. Tóm tắt Nguyên nhân & Kết quả Giảm Dung lượng

Qua quét toàn bộ dự án, **98,2% dung lượng gốc (672,87 MB / 685,03 MB)** không đến từ engine Ren'Py mà đến từ **199 ảnh nền (`bg/`) và Event CG (`cg/`) được xuất ở định dạng WebP Lossless (`VP8L`) với độ phân giải vượt quá `1920x1080`** (nhiều ảnh tới `2528x1684`, nặng tới `6,56 MB/ảnh`).

Sau toàn bộ các phase tối ưu tài nguyên, sửa lỗi và rút gọn mã nguồn có kiểm thử cuối mỗi phase, toàn bộ dự án đã giảm **95,1%** dung lượng mà **không mất bất kỳ tính năng, màn hình, kết cục hay chất lượng hiển thị cần thiết nào**:

| Hạng mục | Trước tối ưu | Sau tối ưu | Thay đổi | Ghi chú kỹ thuật |
|---|---:|---:|---:|---|
| `images/bg/afternoon/` (61 ảnh) | 219,74 MB | 9,70 MB | -95,6% | WebP Lossy q=75–80, tỉ lệ chuẩn phủ `1920x1080` |
| `images/bg/night/` (65 ảnh) | 207,02 MB | 6,74 MB | -96,7% | WebP Lossy q=75–80, tỉ lệ chuẩn phủ `1920x1080` |
| `images/bg/horror/` (70 ảnh) | 229,83 MB | 7,53 MB | -96,7% | WebP Lossy q=75–80, tỉ lệ chuẩn phủ `1920x1080` |
| `images/cg/` (4 ảnh) | 16,36 MB | 0,71 MB | -95,7% | WebP Lossy q=80, tỉ lệ chuẩn phủ `1920x1080` |
| `images/sprites/` (11 ảnh) | 0,34 MB | 0,34 MB | 0,0% | Giữ nguyên bản gốc có alpha (`VP8 + ALPH`) |
| `images/items/` (11 icon) | 3,4 KB | 3,2 KB | -4,4% | Nén PNG lossless (`oxipng --nc`), giữ `64x64 RGBA` |
| `images/ui/` (`school_map.jpg`) | 158,1 KB | 131,5 KB | -16,8% | Giữ nguyên kích thước chính xác `1024x780` |
| `gui/` (96 file) | 1,08 MB | 0,66 MB | -39,4% | PNG lossless (`oxipng --nc`), `main_menu.jpg` `1920x1440`, xóa 9 ảnh mẫu thừa |
| `audio/` (27 file `.ogg`) | 8,70 MB | 6,00 MB | -31,0% | Ogg Vorbis `<= 44100 Hz`, mono cho ringtone/textbleep |
| `fonts/` (5 font + OFL) | 1,40 MB | 1,14 MB | -18,6% | Xóa `Merriweather-Italic.ttf` không được dùng |
| **Thư mục `game/`** | **685,03 MB** | **33,33 MB** | **-95,1%** | **404 file** (`.rpy`: 42 file, mọi file `<= 455` dòng) |
| **Toàn bộ Workspace** | **685,11 MB** | **33,41 MB** | **-95,1%** | Bao gồm `tests/`, `tools/`, [AGENTS.md](file:///C:/Users/kishikuun/Documents/game_noel-main/AGENTS.md) và tài liệu |

---

## 2. Các Tối ưu Mã nguồn, Sửa lỗi, Hiệu năng & Đa nền tảng đã Thực hiện

1. **Sửa lỗi thực tế & chống hồi quy:**
   - Sửa lỗi hiển thị thừa ngoặc kép `[[Click...` (do dùng `[[` chung với `substitute False`) tại [dialogs_keypad.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/ui/hud/dialogs_keypad.rpy).
   - Sửa lỗi mất âm thanh hét ở `ending_stress` trong [04_endings.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/story/04_endings.rpy#L104) (`"scream"` → `"scream_noise_high"` khớp file `scream_noise_high.ogg`).
   - Sửa `SyntaxWarning` chuỗi escape trong [main_subjects.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/curses/questions/main_subjects.rpy) (`A \ B` → `A \\ B`).
2. **Rút gọn sâu mã nguồn, xóa dead code & boilerplate thừa (~315 dòng `.rpy` + 9 ảnh mẫu):**
   - Gỡ toàn bộ boilerplate `NVL` và `Bubble` không dùng ở hệ thống screen (`-216` dòng) & [gui.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/gui.rpy) (`485 → 425` dòng, `-60` dòng), đồng thời xóa 9 ảnh PNG template thừa (`main_menu.png`, `game_menu.png`, `textbox.png`, `namebox.png`, `nvl.png`, `phone/nvl.png`, `bubble.png`, `thoughtbubble.png`, `custom/icon_trophy.png`).
   - Gom ~21 khối thuộc tính nút/khung HUD lặp lại vào 5 cặp `style` chuẩn (`hud_panel`, `hud_btn_pill`, `hud_btn_danger`, `hud_btn_success`, `hud_keypad_btn`) trong [ui/hud/styles.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/ui/hud/styles.rpy).
   - [assets.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/core/assets.rpy) (`232 → 221` dòng): Xóa `import os`, `_dyn_room_bg` và `transform snow_drift` không dùng.
   - [characters.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/core/characters.rpy) (`60 → 58` dòng): Xóa `image cg ending_true` và `image cg ending_survival` không dùng.
   - Xóa `game/fonts/Merriweather-Italic.ttf`, các thư mục `__pycache__/` và cập nhật [.gitignore](file:///C:/Users/kishikuun/Documents/game_noel-main/.gitignore).
3. **Tối ưu RAM/VRAM & tốc độ đọc đĩa (`assets.rpy` & `options.rpy`):**
   - Thêm cache `_ASSET_CACHE` cho `resolve_asset()` trong [assets.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/core/assets.rpy#L8-L19), tránh gọi `renpy.loadable()` lặp lại mỗi câu thoại (`textbleep`) và mỗi lần vẽ `DynamicDisplayable`.
   - Cấu hình giới hạn bộ nhớ an toàn trong [options.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/options.rpy#L162-L164): `config.image_cache_size_mb = 64 if renpy.mobile else 128` và `config.predict_statements = 16 if renpy.mobile else 32` giúp máy RAM thấp, Windows 32-bit (giới hạn 2 GB RAM) và điện thoại không bị tràn bộ nhớ.
4. **Cấu hình đóng gói `.rpa` & loại bỏ file phát triển (`options.rpy`):**
   - Loại trừ toàn bộ file test/tool/rule (`tests/**`, `tools/**`, `.agents/**`, `.vscode/**`, `rule.md`, `ASSET_GUIDE.md`, `OPTIMIZATION_REPORT.md`, `AGENTS.md`, `.unslop-anything/**`, `**/README.txt`, v.v.) khỏi bản build phân phối.
   - Bật đóng gói archive `.rpa` cho `game/**.webp`, `game/**.png`, `game/**.jpg`, `game/**.ogg`, `game/**.ttf`.
5. **Sẵn sàng cho thiết bị cảm ứng (Mobile/Tablet):**
   - Bổ sung nút điều khiển cảm ứng `Nhảy` và `Cúi né chim` cùng padding tối ưu khoảng trống khi `renpy.variant("touch")` (không thay đổi giao diện PC) và bỏ `self.px = 3` dư thừa trong [screen.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/minigames/chrome_dino/screen.rpy).
6. **Cài đặt `unslop-anything`, Tái cấu trúc Modular Chuẩn Quốc tế & `AGENTS.md`:**
   - Cài skill `unslop-anything` tại `C:\Users\kishikuun\.gemini\config\skills\unslop-anything` và kích hoạt rà soát 6 màn hình chính (lưu ý `detect.js` không hỗ trợ đuôi `.rpy` nên đã đánh giá thủ công theo `tells.md`).
   - Tách 8 file đơn khối dài (tới `1.619` dòng) thành **29 module nhỏ gọn** (`core/state/`, `core/map/`, `ui/screens/`, `ui/hud/`, `curses/questions/`, `minigames/chrome_dino/`, `story/02a..02d`): toàn bộ **42 file `.rpy` đều `<= 455` dòng** (ngưỡng cưỡng chế `<= 500` dòng trong [test_project_integrity.py](file:///C:/Users/kishikuun/Documents/game_noel-main/tests/test_project_integrity.py)).
   - Tạo [AGENTS.md](file:///C:/Users/kishikuun/Documents/game_noel-main/AGENTS.md) bằng tiếng Anh (81 dòng `<= 200`, tối đa 426 ký tự/dòng `<= 1000`) hướng dẫn đầy đủ cho các AI agents tiếp theo.

---

## 3. Công cụ Kiểm thử & Tối ưu Tự động cho Team

- **Chạy toàn bộ kiểm thử (`pytest` — 43 test cases):**
  ```powershell
  python -m pytest -v
  ```
  Bao gồm 3 bộ test:
  - [test_advance_time.py](file:///C:/Users/kishikuun/Documents/game_noel-main/tests/test_advance_time.py): Logic thời gian, passive drain, time dilation.
  - [test_project_integrity.py](file:///C:/Users/kishikuun/Documents/game_noel-main/tests/test_project_integrity.py): Toàn vẹn đồ thị 49 địa điểm / 56 phòng, 123 câu hỏi, tuân thủ `rule.md`, 0 `SyntaxWarning`, không double-escape cùng `substitute False`, kiểm tra mọi tham chiếu audio tồn tại, tương thích Python 3.9+, decode toàn bộ ảnh & audio.
  - [test_gameplay_logic.py](file:///C:/Users/kishikuun/Documents/game_noel-main/tests/test_gameplay_logic.py): Vòng đời state, 11 vật phẩm (`use_item`), 13 môn mở khóa & mã cổng `2512`, Hidden Ending, trạng thái cửa theo pha, Quiz Engine, Minigames & ảnh STEM.
- **Tối ưu tự động khi team thêm ảnh/âm thanh mới:**
  ```powershell
  python tools/optimize_assets.py --mode all --dry-run
  python tools/optimize_assets.py --mode all
  ```
  Xem chi tiết trong [optimize_assets.py](file:///C:/Users/kishikuun/Documents/game_noel-main/tools/optimize_assets.py).

---

## 4. Hướng dẫn Build Đa nền tảng

- **PC 64-bit (Windows / Linux / macOS — Ren'Py 8.3.7+):**
  - Mở project bằng **Ren'Py 8.3.7 SDK** → chạy **Check Script (Lint)** → **Build Distributions** (`PC` / `Linux` / `Mac`). Nhờ `build.classify(..., 'archive')` và ảnh đã nén, gói cài đặt dự kiến chỉ còn ~35–40 MB (kèm runtime).
- **Windows 32-bit / Máy rất cũ:**
  - Dùng **Ren'Py 8.1.3 SDK** (phiên bản Ren'Py 8 cuối cùng hỗ trợ Windows 32-bit `x86` chính thức) — mã Python trong `game/logic/` đã được kiểm tra tương thích Python 3.9+, đồng thời `config.image_cache_size_mb = 128` giúp chạy ổn định trong giới hạn 2 GB RAM.
  - Hoặc chọn **Web (HTML5)** trong Ren'Py 8.3.7 Launcher để chạy trực tiếp trên trình duyệt mọi máy cũ/mới không cần cài đặt.
- **Điện thoại (Android / iOS trong tương lai):**
  - Build qua **Ren'Py 8.3.7 Launcher → Android** (APK/AAB). Đã có sẵn biến thể GUI `@gui.variant def touch()`/`small()`, giới hạn VRAM 64 MB, và điều khiển cảm ứng cho Chrome Dino.

---

## 5. Các Vấn đề Gốc Ghi nhận (Chưa có tài nguyên / Giữ tương thích)

1. [03_night_explore.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/story/03_night_explore.rpy#L83) gọi `play_sfx_safe("crying")`, hiện chưa có file `game/audio/sfx/crying.ogg` (hàm `play_sfx_safe` tự bỏ qua an toàn, không gây crash).
2. [characters.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/core/characters.rpy#L24) có dòng `define sys = Character(...)` — `renpy lint` cảnh báo trùng tên built-in `sys` (giữ nguyên để bảo toàn toàn bộ kịch bản gọi `sys "..."`).
3. Một số biến chờ mở rộng kịch bản trong [defaults.rpy](file:///C:/Users/kishikuun/Documents/game_noel-main/game/core/state/defaults.rpy) (`blamed_friend`, `used_far_trash_bin`, `exam_missed`).
