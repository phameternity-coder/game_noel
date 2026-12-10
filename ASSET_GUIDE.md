# Hướng dẫn Chèn Ảnh Nền Quốc Học, Nhân Vật & Âm Thanh (Ren'Py Demo)

Dự án đã hoàn thiện toàn bộ **lõi gameplay** và chạy được hoàn chỉnh từ đầu đến 7 kết cục (bao gồm True, Survival, Bad, Hidden, H2SO4 và 2 Dead-end Đói/Stress) mà chưa cần ảnh thật. Khi nhóm Art & Âm thanh có file thật, **chỉ cần copy đúng tên file vào đúng thư mục** — code sẽ tự động nhận thay thế placeholder ngay lập tức.

---

## 1. Ảnh nền Trường Quốc Học (`game/images/bg/`)

Đặt ảnh kích thước khuyến nghị **1920×1080** (`.webp`, `.png`, hoặc `.jpg`). Nhớ chừa trống **1/3 phía dưới** cho hộp thoại!
Cần 3 phiên bản màu sắc đặt **trùng tên file** trong 3 thư mục theo khung giờ mới:
* `game/images/bg/afternoon/` — Chiều (17h–18h30, tông ấm)
* `game/images/bg/night/` — Tối (18h30–00h, tông tối lạnh)
* `game/images/bg/horror/` — Nửa đêm kinh dị (00h–6h45, tông ám đỏ/lam)

### A. Ảnh Phòng (`R`) & Ảnh Dùng Chung (`bg_fallback`)

| Mã ảnh | Tên địa điểm trong game | Ghi chú |
|---|---|---|
| `R57_1.webp`, `R57_2_1.png`, `R57_2_2.png` | Phòng STEM (`afternoon/`) | `R57_2_1` trước khi lau bảng, `R57_2_2` sau khi lau bảng |
| `R57_1_1..2`, `R57_2_1..3`, `R57_before`, `R57_after` | Phòng STEM (`night/`) | `R57_1_1→2` sau xếp hộp; `R57_2_1→2→3` sau dán poster & dựng xong cây thông; `before`/`after` lúc lắp cây |
| `R57_1.webp`, `R57_2.webp` | Phòng STEM (`horror/`) | 2 góc chụp nửa đêm (có cây thông Noel hoàn chỉnh) |
| `R12.webp` | Phòng 12 (Tiếng Anh) | Phòng giải lời nguyền Tiếng Anh & có 1 phao cứu sinh |
| `R13.webp` | Phòng 13 (Công nghệ - NN) | Mở 17h–00h; giải lời nguyền CN-NN sau 00h |
| `R24.webp` | Phòng 24 (Địa Lý) | Mở 17h–00h; giải lời nguyền Địa Lý & có 1 phao cứu sinh |
| `R36.webp` | Phòng Kho | Ảnh đứng trước cửa Phòng Kho (`door_only`) |
| `R37.webp` | Phòng Tin Dãy A | Phòng giải lời nguyền Tin Học & có 1 phao cứu sinh |
| `R38.webp` | Phòng Bộ môn | Mở sau khi giải môn Tiếng Anh (chứa **Thuốc an thần**) |
| `R39.webp` | Nhà xe Dãy A (CN-CN) | Mở 17h–00h; giải lời nguyền CN-CN sau 00h |
| `R40.webp` | Phòng Truyền thống (Lịch Sử) | Phòng giải lời nguyền Lịch Sử |
| `R53.webp` | Đại Thính Đường (Toán) | Phòng giải lời nguyền Toán Học |
| `R54.webp` | Cổng Phụ | Ảnh đứng trước Cổng Phụ bị khóa xích (`door_only`) |
| `R55.webp` | Phòng Thí nghiệm Hóa | Phòng giải lời nguyền Hóa Học (chứa **Lọ H2SO4 mất nhãn**) |
| `R56.webp` | Phòng Thí nghiệm Sinh | Phòng giải lời nguyền Sinh Học |
| `R58.webp` | Phòng Thí nghiệm Lý | Phòng giải lời nguyền Vật Lý & có 1 phao cứu sinh |
| `R59.webp` | Thư viện Dãy trên (Ngữ Văn) | Giải Ngữ Văn & chứa **Bài kiểm tra 5 điểm** |
| `R52.webp`, `R60.webp` | Khu vệ sinh Dãy D & Dãy A | Ảnh riêng từng khu WC (còn `R51` dùng chung ảnh với `PD1`) |
| `classroom_a.webp` | Ảnh lớp học Dãy A dùng chung | Fallback tự động cho `R01..R11` (có thể chụp riêng `R03.webp`, `R08.webp` nếu muốn) |
| `classroom_c.webp` | Ảnh lớp học Dãy C dùng chung | Fallback tự động cho `R14..R23, R25..R26` |

> **Các phòng đóng/chưa vào nội thất (`R27..R31`, `R41..R50`):** `R27..R31` (Dãy D) và `R41..R49` (Dãy B) luôn khóa suốt game; riêng `R50` (Hội trường B - KTPL) đứng giải lời nguyền ngay bên ngoài tại `PB5` nên chưa bắt buộc chụp bên trong.

### B. Ảnh Địa điểm Hành lang / Sân trường (`P` — 49 điểm)

Mỗi nút `P` trên sơ đồ nhận ảnh trùng tên (`PGATE.webp`, `PA1.webp`... `PT19.webp`):
* **Cổng & Dãy A:** `PGATE`, `PA1`..`PA10` (`11` điểm)
* **Dãy B & Bảng danh dự:** `PB1`..`PB6` (`6` điểm; `PB5` có lối ngoài vào giải lời nguyền `R50`)
* **Dãy C & Thùng rác:** `PC1`..`PC7` (`7` điểm; `PC4` chứa Thẻ HS bị gạch tên)
* **Dãy D & Hẻm phụ:** `PD1`..`PD6` (`6` điểm)
* **Khu STEM / Thể chất / Đại Thính Đường:** `PT1`..`PT19` (`19` điểm; `PT14` trước cửa Phòng STEM)

> Xem danh sách chi tiết tọa độ & kết nối trong [map_data.rpy](file:///c:/Users/nguye/Documents/GitHub/game_noel/game/core/map_data.rpy).

### C. Bản đồ điện thoại (`game/images/ui/`)
* `school_map.jpg` (`1024×780`) — Đã cài sẵn, game tự chấm điểm tọa độ phòng và gắn ghim đỏ vị trí hiện tại (`BẠN`).

---

## 2. Nhân vật tách nền (`game/images/sprites/`)

Chụp người thật trên phông trơn, tách nền xuất `.png` hoặc `.webp` trong suốt:

* `teacher_angry.png` — Thầy Giám Thị cau có, chỉ tay
* `teacher_cross.png` — Thầy Giám Thị đứng khoanh tay nghe giải thích
* `friend_normal.png` — Bạn Cùng Bàn bình thường
* `friend_mad.png` — Bạn Cùng Bàn cay cú (nếu chọn đổ thừa LC3)
* `friend_serious.png` — Bạn Cùng Bàn nghiêm túc kể lời đồn
* `ghost_crying.png` — "Ai đó" ôm đề cương (lúc xuất hiện bình thường)
* `ghost_jumpscare.png` — "Ai đó" hù dọa người chơi (lúc jumpscare)
* `ghost_smile.png` — "Ai đó" mỉm cười tan thành tuyết (Hidden Ending)
* `new_student_sad.png` — Học sinh mới cúi đầu xin lỗi lúc bị thầy la (Epilogue)
* `new_student_look.png` — Học sinh mới nhìn ngán ngẫm trước dãy phòng STEM (Epilogue)
* `new_student_vuon_vai.png` — Học sinh mới vươn vai (khổ ngang rộng, game tự co vừa khung)

---

## 3. Event CG & Ending CG (`game/images/cg/`)

Đặt file `.webp` / `.png` / `.jpg` (1920×1080):

* `classroom_morning.webp` — Lớp học buổi sáng (đoạn ngủ gật/bị thầy gọi & lúc xem điểm True/Survival Ending)
* `gate_noon.webp` — Cổng trường buổi trưa nắng gắt
* `gate_dawn.webp` — Cổng trường lúc bình minh (khi thoát khỏi trường trong True/Survival Ending)
* `PB3_morning.webp` — Trước cầu thang Dãy B buổi sáng (Epilogue Hidden Ending)
* `ending_bad.webp` — Sương mù đỏ sẫm 06h45 (Bad Ending)
* `ending_h2so4.webp` — Kết cục uống nhầm hóa chất H2SO4 trong Phòng Hóa

---

## 4. Nhạc nền & Hiệu ứng âm thanh (`game/audio/`)

Định dạng khuyên dùng `.ogg` (nhẹ, tương thích tốt cả PC lẫn Web):

* **BGM (`game/audio/bgm/`):**
  * `morning_lofi.ogg` — Nhạc lofi lớp học buổi sáng & Epilogue
  * `xmas_duty.ogg` — Nhạc Giáng sinh sôi động khi trực nhật 17h–00h
  * `horror_drone.ogg` — Nhạc nền u ám sau 00h
  * `ending_dawn.ogg` — Nhạc bình minh cho True / Survival Ending
* **SFX (`game/audio/sfx/`):**
  * `bell_midnight.ogg` — Tiếng chuông trường & trống lúc 00h00 / 06h45
  * `scream_noise_high.ogg` — Tiếng thét oán khí / mất điện
  * `foot_step.ogg` — Tiếng bước chân trên hành lang khi chạm trán "Ai đó"
  * `ringtone.ogg` — Tiếng chuông điện thoại reo lặp trong pha tối
  * `crying.ogg` — Tiếng khóc thút thít sau khi mở khóa Cổng Chính
  * `pipe_1.ogg` đến `pipe_7.ogg` — 7 nốt đàn ống nhựa Đồ-Rê-Mi-Pha-Sol-La-Si

---

## 5. Cách chạy thử ngay trên máy
1. Mở **Ren'Py Launcher** (bản 8.x).
2. Chọn **Projects Directory** trỏ tới `C:\Users\hocsinh\Downloads` (hoặc chọn dự án `game_noel`).
3. Bấm **Launch Project** để chơi thử toàn bộ game ngay lập tức!
