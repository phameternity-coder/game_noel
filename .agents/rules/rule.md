# Quy tắc dự án (Ren'Py - ggaem)

## Tổng quan dự án
- Đây là dự án visual novel sử dụng **Ren'Py** (`game/script.rpy`, `game/options.rpy`, `game/screens.rpy`, `game/gui.rpy`).
- Thư mục chính chứa mã nguồn và tài nguyên game là `game/`.

## Quy tắc viết mã (Ren'Py / Python)
- **Thụt lề (Indentation):** Luôn dùng **4 dấu cách (spaces)** cho mỗi cấp thụt lề trong các file `.rpy`, tuyệt đối không dùng Tab.
- **Không sửa file biên dịch:** Không chỉnh sửa trực tiếp các file `.rpyc` hoặc thư mục `game/cache/`, `game/saves/`. Chỉ sửa các file nguồn `.rpy`.
- **Quản lý tài nguyên:**
  - Hình nền và sprite nhân vật đặt trong `game/images/`.
  - Âm thanh, nhạc nền, lồng tiếng đặt trong `game/audio/`.
  - Giao diện đặt trong `game/gui/`.
- **Khai báo rõ ràng:**
  - Khai báo nhân vật (`define`), biến (`default`), và hình ảnh (`image`) ở đầu file hoặc trong các file chuyên biệt để dễ quản lý.
  - Chuỗi văn bản hiển thị cho người dùng nên giữ nhất quán ngôn ngữ và hỗ trợ dịch thuật `_("...")` khi cần (nhất là trong `options.rpy`, `screens.rpy`, `gui.rpy`).

## Quy trình làm việc & Vibe Coding với Ren'Py
- **Ưu tiên chạy được ngay (Runnable First):** Khi tạo cảnh, nhân vật hoặc tài sản mới chưa có file ảnh/âm thanh thật, luôn dùng placeholder (ví dụ: màu nền `scene solid "#1a1a2e"`, `text` tạm, hoặc khai báo `image` tạm) để game không bị lỗi thiếu file khi chạy thử trên Ren'Py Launcher.
- **Tách file theo module:** Không dồn toàn bộ cốt truyện vào `game/script.rpy`. Hãy tách thành các file gọn gàng trong `game/` (ví dụ: `characters.rpy`, `chapter1.rpy`, `variables.rpy`, `custom_screens.rpy`) để dễ đọc, dễ sửa và tránh xung đột.
- **Cấu trúc kịch bản rõ ràng:**
  - Dùng `label`, `jump`, `call` và `return` nhất quán; đặt tên `label` theo dạng `snake_case` mô tả rõ cảnh (ví dụ: `ch1_cafe_intro`).
  - Dùng `default` cho các biến trạng thái game (điểm hảo cảm, cờ lựa chọn, vật phẩm) để hỗ trợ Save/Load và Rollback của Ren'Py.
  - Dùng `define` cho hằng số, `Character(...)`, và cấu hình tĩnh.
- **Chỉnh sửa UI an toàn:** Trước khi thay đổi cấu trúc UI lớn trong `game/screens.rpy` hoặc `game/gui.rpy`, hãy kiểm tra kỹ các biến và style hiện có để tránh xung đột; ưu tiên tạo screen mới trong file riêng (như `custom_screens.rpy`) rồi gọi bằng `show screen` / `call screen` khi mở rộng tính năng.
- **Bảo toàn comment:** Giữ nguyên các comment hướng dẫn mặc định của Ren'Py trừ khi có yêu cầu xóa hoặc cập nhật.
- **Kiểm tra sau khi sửa:** Sau mỗi thay đổi lớn về cú pháp `.rpy` hoặc `screens.rpy`, nhắc người dùng hoặc chạy kiểm tra (nếu có Ren'Py CLI/SDK) bằng `Lint` trong Ren'Py Launcher để bắt sớm lỗi label, biến chưa khai báo, hoặc thụt lề.
