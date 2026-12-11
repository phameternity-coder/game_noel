# Hướng dẫn phát triển ứng dụng trong Điện thoại (`game/phone/`)

Thư mục này quản lý toàn bộ giao diện và ứng dụng của chiếc điện thoại viền đen trong game. Cấu trúc được tách riêng để các thành viên khác (hoặc AI hỗ trợ) có thể code app mới mà **không làm hỏng code gameplay chính**.

## 1. Cấu trúc file

| File | Vai trò | Ai nên sửa |
| --- | --- | --- |
| `phone_shell.rpy` | Khung điện thoại viền đen (dọc `492x964` / ngang `1528x784`), màn hình Home 4 app, thanh trạng thái & thanh điều hướng dưới cùng. | Không cần sửa khi làm app con |
| `app_map.rpy` | Ứng dụng Bản đồ (xoay ngang), chú thích theo pha trước/sau 00h, nút Ghim bản đồ, và Widget ghim mini (`pinned_map_phone_widget`). | Hệ thống Map |
| `app_browser.rpy` | Ứng dụng Trình duyệt mất mạng + Chrome Dino dọc (tái sử dụng `ChromeDinoGame` từ `game/minigames/mg_chrome_dino.rpy`). | Hệ thống Browser |
| **`app_gallery.rpy`** | **Ứng dụng Ảnh** (ảnh đẹp, ảnh hài hước, hint, easter egg). Đã tạo sẵn screen `phone_app_gallery()` và mẫu dữ liệu `PHONE_GALLERY_PHOTOS`. | **Dev làm app Ảnh** |
| **`app_flappy.rpy`** | **Ứng dụng Flappy Point** (giống Flappy Bird nhưng nhân vật là một dấu chấm). Đã tạo sẵn screen `phone_app_flappy()` và biến `persistent.flappy_high_score`. | **Dev làm Flappy Point** |

## 2. Thông số màn hình bên trong điện thoại dọc
Cả `phone_app_gallery` và `phone_app_flappy` được nhúng (`use`) vào một vùng cố định trong `phone_shell.rpy`:
- **Kích thước vùng nội dung khả dụng:** `432 x 742 px` (căn gọn bên trong màn hình OLED dọc).
- **Quay về Home điện thoại:** Dùng `SetVariable("phone_open_app", "home")`.
- **Đóng hẳn điện thoại:** Dùng `Hide("phone_screen")` (nút `✕ Đóng` ở thanh dưới của `phone_shell.rpy` đã làm sẵn việc này).
- **Phím `K_ESCAPE`:** Đã được `phone_shell.rpy` xử lý tự động (nếu đang mở app con thì quay về Home; nếu đang ở Home thì đóng điện thoại). Không cần gắn lại `key "K_ESCAPE"` trong app con.

## 3. Biến toàn cục có sẵn (từ `game/core/variables.rpy` & `game/core/map_data.rpy`)
Nếu app Ảnh muốn mở khóa ảnh hint/easter egg theo tiến trình game, có thể đọc (chỉ đọc, không tự sửa logic chính):
- `phase`: `"morning"`, `"afternoon"`, `"night"`, hoặc `"horror"` (sau 00h).
- `current_room`: ID vị trí hiện tại (`"R57"`, `"PA1"`, `"PGATE"`, ...).
- `known_subjects`: `set` các môn học người chơi đã có manh mối.
- `solved_subjects`: `set` các môn học đã giải xong.
- `found_hidden_items`: `set` các vật phẩm ẩn đã nhặt.
- `persistent.flappy_high_score`: điểm cao nhất của Flappy Point (tự lưu vĩnh viễn qua các lần chơi).
- `persistent.dino_high_score`: điểm cao nhất của Dino.

## 4. Gợi ý kỹ thuật cho `Flappy Point` (`app_flappy.rpy`)
- Tham khảo class `ChromeDinoGame(renpy.Displayable)` trong `game/minigames/mg_chrome_dino.rpy` để tạo `FlappyPointGame(renpy.Displayable)` với kích thước khoảng `432 x 560` (hoặc `432 x 600`).
- Dùng `renpy.redraw(self, 0)` trong `render()` khi game đang chạy để đạt 60 FPS mượt mà theo `dt = min(0.05, st - self.last_st)`.
- Lưu ý: Khi đặt biến `default` trong screen, dùng `default flappy_game = FlappyPointGame()`.
- Bắt sự kiện nhảy bằng cả chuột (`pygame.MOUSEBUTTONDOWN` trong `event()`) và bàn phím (`key "K_SPACE"` / `key "K_UP"` gọi `Function(flappy_game.flap)`).
- Chơi minigame trên điện thoại **không trừ Hunger, không trừ Stress, không cộng thời gian** (chỉ giải trí & lưu kỷ lục).

## 5. Quy tắc Ren'Py trong repo (`rule.md`)
- Dùng 4 spaces để thụt lề, không dùng tab.
- Trong thuộc tính screen/style Ren'Py không viết dấu `=` (viết `xsize 432`, không viết `xsize = 432`).
- Với `text` có chuỗi động hoặc chứa ký tự `[` / `{` không phải interpolation, thêm `substitute False`.
- Sau khi sửa xong, chạy `lint` bằng Ren'Py SDK để đảm bảo 0 lỗi trước khi commit.
