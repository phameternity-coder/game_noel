# BỘ QUY TẮC DỰ ÁN — CÂY THÔNG, KỲ THI VÀ GIÁNG SINH (REN'PY)

> **BẮT BUỘC ĐỌC:** Mọi AI Agent và thành viên khi tham gia chỉnh sửa dự án `game_noel` phải tuân thủ nghiêm ngặt các quy tắc dưới đây để đảm bảo code đồng bộ, không xung đột và không làm hỏng luồng game hiện có.

---

## 1. Tổng quan & Cấu trúc Thư mục Chuẩn
- **Engine:** Ren'Py 8.x (độ phân giải ảo `1920x1080`, hỗ trợ tiếng Việt UTF-8).
- **Cấu trúc module trong `game/`:**
  - `game/script.rpy`: Chỉ giữ `label start` và `label check_vital_jump`. **Không viết cốt truyện dài vào đây.**
  - `game/core/`:
    - `assets.rpy`: Quản lý nạp ảnh/âm thanh thật và fallback placeholder tự động.
    - `characters.rpy`: Khai báo `Character(...)`, phím tắt `[Z]`/`[X]`, `DynamicDisplayable` cho Sprite & CG.
    - `variables.rpy`: Biến trạng thái (`default`), vật phẩm (`ITEM_DEFS`), thành tựu (`ACHIEVEMENTS`), hàm `add_time`, `change_stress`, `change_hunger`, `can_trigger_hidden_ending`.
    - `map_data.rpy`: Bản đồ trường Quốc Học (`ROOMS`), cây mở khóa 12+1 môn học (`SUBJECT_META`), hàm `bfs_distance`.
    - `hud_screens.rpy`: HUD sinh tồn, Bản đồ điện thoại, Túi đồ, Thành tựu, Hub khám phá phòng, Bàn phím cổng.
  - `game/story/`: Kịch bản chia 4 file: `01_intro_morning.rpy`, `02_afternoon_duty.rpy`, `03_night_explore.rpy`, `04_endings.rpy`.
  - `game/curses/`: `quiz_engine.rpy` (màn hình làm bài), `questions_main.rpy` (STEM Tutorial + Văn, Anh, Sử, Toán), `questions_sub.rpy` (8 môn phụ).
  - `game/minigames/`: `mg_star_timing.rpy` (Timing lắp cây thông/gắn sao + Đàn ống nhựa).
  - `game/images/` & `game/audio/`: Tài nguyên ảnh (`.webp`/`.png`) và âm thanh (`.ogg`).

---

## 2. Quy tắc Viết Code Ren'Py Bắt Buộc (Tránh Lỗi Crash)
1. **Thụt lề:** Luôn dùng **4 dấu cách (spaces)** cho mỗi cấp, tuyệt đối **không dùng Tab**.
2. **Cú pháp Screen Language (`hud_screens.rpy`, `quiz_engine.rpy`, `mg_star_timing.rpy`):**
   - Thuộc tính trong `screen` dùng **khoảng trắng**, **KHÔNG dùng dấu `=`** (ví dụ: viết `bold True`, `size 24`, `xalign 0.5`; **CẤM** viết `bold=True`).
   - Chỉ `text` mới hỗ trợ `substitute False`; **KHÔNG** đặt `text_substitute False` lên `textbutton`.
   - Không đặt 2 thuộc tính vị trí xung đột trên cùng 1 widget (`xpos` chung với `xalign`, `ypos` chung với `yalign`, `pos` chung với `align`) vì `config.check_conflicting_properties = True` đang bật.
3. **Escape dấu `[` và `%` trong chuỗi thoại & menu:**
   - Trong câu thoại `"..."`, lựa chọn `menu:` hoặc `renpy.notify(...)`, mọi dấu `[` hiển thị nguyên văn phải viết thành `[[` (ví dụ: `"[[Z] Tiếp"`, `"[[Quay lại]"`), trừ khi đang nội suy biến Python hợp lệ (`[stress]`, `[hunger]`).
   - Trong câu thoại `"..."` và lựa chọn `menu:`, mọi dấu `%` hiển thị nguyên văn phải viết thành `%%` (ví dụ: `100%%`, `+10%% Stress`) để Ren'Py không báo `ValueError: unsupported format character`. *(Trong `screen` có `substitute False` thì giữ `%` bình thường.)*
4. **Khai báo biến & Hằng số:**
   - Dùng `default` cho mọi biến thay đổi trong lúc chơi (để Save/Load và Rollback hoạt động đúng).
   - Dùng `define` cho hằng số, `Character(...)`.
5. **Không sửa file biên dịch:** Không chỉnh sửa hay commit `.rpyc`, `.rpymc`, `game/cache/`, `game/saves/`.

---

## 3. Quy tắc Bảo Toàn Logic & Kịch Bản
1. **Không tự ý đổi tên `label` và `screen` cốt lõi:**
   - Giữ nguyên: `start`, `check_vital_jump`, `intro_morning`, `afternoon_duty_start`, `night_explore_start`, `night_explore_loop`, `run_curse_quiz`, `run_tree_timing_minigame`, và 7 label kết cục (`ending_true`, `ending_survival`, `ending_late`, `ending_bad`, `ending_stress`, `ending_hunger`, `ending_hidden`).
2. **Bảo toàn cơ chế sinh tồn & điều kiện Ending:**
   - Không xóa các lời gọi `$ add_time(...)`, `$ change_stress(...)`, `$ change_hunger(...)`, `call check_vital_jump` khi chỉnh sửa lời thoại trong `game/story/*.rpy`.
   - Giữ nguyên 3 mã vật phẩm ẩn (`key_id_card`, `key_exam_5`, `key_sedative`), mã cổng `2512`, và điều kiện Hidden Ending (`cleaned_star` + 4 môn chính + 3 vật phẩm ẩn + `stress >= 65`).
3. **Sửa thoại an toàn:** Khi trau chuốt văn phong trong `game/story/*.rpy`, ưu tiên chỉ sửa nội dung bên trong dấu ngoặc kép `"..."` và biểu cảm `show`/`hide`.
4. **Sửa câu hỏi an toàn:** Trong `questions_main.rpy` và `questions_sub.rpy`, mỗi câu phải có đủ 4 khóa `"q"`, `"choices"` (đúng 4 phần tử), `"ans"` (`0`..`3`), `"hint"`.

---

## 4. Quy tắc Tài Nguyên (Ảnh Quốc Học, Nhân Vật, Âm Thanh)
1. **Runnable First:** Không xóa hệ thống fallback placeholder trong `game/core/assets.rpy`. Game phải luôn chạy được kể cả khi chưa chèn đủ file ảnh/nhạc.
2. **Quy chuẩn đặt tên & thư mục (chi tiết xem `ASSET_GUIDE.md`):**
   - Ảnh nền 3 pha (`afternoon/`, `night/`, `horror/`): trùng tên `R01.webp`–`R23.webp` (1920×1080, `<250KB`, chừa trống 1/3 đáy cho textbox).
   - Khi mở rộng thêm phòng (`R24`–`R44+`): bắt buộc thêm vào `ROOMS` trong `game/core/map_data.rpy` và nối `connections` **hai chiều**.
   - Sprite tách nền (`.png` trong suốt) đặt ở `game/images/sprites/`; Event CG đặt ở `game/images/cg/`; Âm thanh `.ogg` đặt ở `game/audio/bgm/` và `game/audio/sfx/`.

---

## 5. Quy trình Kiểm Tra & Git Trước Khi Nộp
1. Trước khi sửa code, chạy `git pull origin main` và làm việc trên nhánh riêng (không sửa lung tung ngoài phạm vi phần việc được giao).
2. Sau khi sửa xong, mở **Ren'Py Launcher** → chạy **Check Script (Lint)** hoặc **Launch Project** để kiểm tra không có lỗi cú pháp hay lỗi runtime.
3. Không để file rác/tạm trong thư mục `game/` khi `git commit` và `git push`.
