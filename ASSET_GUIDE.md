# Hướng dẫn Chèn Ảnh Nền Quốc Học, Nhân Vật & Âm Thanh (Ren'Py Demo)

Dự án đã hoàn thiện toàn bộ **lõi gameplay** và chạy được hoàn chỉnh từ đầu đến 6 kết cục mà chưa cần ảnh thật. Khi nhóm Art & Âm thanh có file thật, **chỉ cần copy đúng tên file vào đúng thư mục** — code sẽ tự động nhận thay thế placeholder ngay lập tức.

---

## 1. Ảnh nền Trường Quốc Học (`game/images/bg/`)

Đặt ảnh kích thước khuyến nghị **1920×1080** (`.webp`, `.png`, hoặc `.jpg`). Nhớ chừa trống **1/3 phía dưới** cho hộp thoại!
Cần 3 phiên bản màu sắc đặt **trùng tên file** trong 3 thư mục:
* `game/images/bg/afternoon/` — Chiều tối (17h–19h, tông ấm)
* `game/images/bg/night/` — Buổi tối (19h–00h, tông tối lạnh)
* `game/images/bg/horror/` — Kinh dị (00h–6h45, tông ám đỏ/lam)

| Mã ảnh | Tên địa điểm trong game | Ghi chú góc chụp |
|---|---|---|
| `R01.webp` | Phòng STEM | 2 góc bao quát bàn ghế, bảng đen, cây thông |
| `R02.webp` | Hành lang Dãy Bộ Môn (Tầng 2) | Thấy các cửa Lý-Hóa-Sinh-STEM & cầu thang |
| `R03.webp` | Phòng Vật Lý | Đứng từ mép cửa chụp vào bàn thí nghiệm Lý |
| `R04.webp` | Phòng Hóa Học | Tủ hóa chất và dãy bàn thực hành Hóa |
| `R05.webp` | Phòng Sinh Học | Mô hình giải phẫu và kính hiển vi |
| `R06.webp` | Sân trước Dãy Bộ Môn | Điểm nối Dãy Bộ Môn, ngã tư WC & Sân trường |
| `R07.webp` | Thư Viện | Giá sách & góc gầm tủ (chứa Bài 5đ) |
| `R08.webp` | Ngã tư WC & Thư Viện Dãy A | Thấy rõ cửa WC, lối Thư viện, Nhà xe & Dãy A |
| `R09.webp` | Nhà vệ sinh Dãy A | Góc bồn rửa tay |
| `R10.webp` | Kho dưới cầu thang Dãy A | Kho tối chứa Lọ thuốc an thần |
| `R11.webp` | Nhà xe Dãy A | Khu nhà xe (chứa Công nghệ - CN) |
| `R12.webp` | Hành lang Dãy A (Tầng 1) | Cửa Phòng 12, Phòng 13 & cầu thang Tầng 2 |
| `R13.webp` | Phòng 12 (Tiếng Anh) | Bao quát bục giảng Phòng 12 |
| `R14.webp` | Phòng 13 (Công nghệ - NN) | Bao quát Phòng 13 |
| `R15.webp` | Phòng Vi Tính (Dãy A Tầng 2) | Dãy máy tính phòng Tin học |
| `R16.webp` | Sân Trường Trung Tâm | Thấy lối Dãy C, Đại Thính Đường, Thùng rác & Cổng |
| `R17.webp` | Hành lang Dãy C | Nối Phòng Truyền Thống, Phòng 24 & Hội trường B |
| `R18.webp` | Phòng Truyền Thống | Tủ kỷ vật & bảng vàng Lịch sử |
| `R19.webp` | Phòng 24 (Địa Lý) | Bản đồ treo tường và bục giảng |
| `R20.webp` | Hội Trường B (KT-PL) | Khán phòng & sân khấu Hội trường B |
| `R21.webp` | Đại Thính Đường (Toán) | Không gian rộng lớn của Đại Thính Đường |
| `R22.webp` | Khu Thùng Rác Xa | Góc khuất thùng rác (Thẻ HS bị gạch tên) |
| `R23.webp` | Cổng Chính Trường Quốc Học | Cổng chính nhìn ra đường |

> **Mở rộng lên 44+ điểm chụp:** Khi có thêm điểm hành lang trung gian (`R24`..`R44`), chỉ cần thêm các phòng mới vào dictionary `ROOMS` trong [map_data.rpy](file:///C:/Users/hocsinh/Downloads/game_noel/game/core/map_data.rpy) và nối `connections` hai chiều là game tự hiển thị trên Bản đồ & Hub di chuyển.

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

* `morning_desk.webp` — Cảnh ngủ gật mặt bàn mờ
* `morning_teacher.webp` — Góc nhìn từ ghế ngước lên bục giảng
* `noon_gate.webp` — Sân/cổng trường buổi trưa nắng gắt
* `stem_zoom.webp` — Cảnh tiến vào phòng STEM lúc 17h
* `ending_true.webp` — Bình minh & phòng thi (True Ending)
* `ending_survival.webp` — Bình minh & bảng điểm lệch (Survival Ending)
* `ending_bad.webp` — Sương mù đỏ sẫm 06h45 (Bad Ending)
* `ending_hidden.webp` — Ánh mắt đỏ rực trong phòng tối (Hidden Ending)
* `epilogue_stairs_b.webp` — Trước cầu thang Dãy B buổi sáng (Epilogue Hidden Ending)
* `epilogue_stem_front.webp` — Trước dãy phòng STEM buổi chiều (Epilogue Hidden Ending)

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
  * `scream.ogg` — Tiếng thét oán khí / mất điện
  * `footsteps.ogg` — Tiếng bước chân trên hành lang khi chạm trán "Ai đó"
  * `pipe_1.ogg` đến `pipe_5.ogg` — 5 nốt đàn ống nhựa Đồ-Rê-Mi-Pha-Sol

---

## 5. Cách chạy thử ngay trên máy
1. Mở **Ren'Py Launcher** (bản 8.x).
2. Chọn **Projects Directory** trỏ tới `C:\Users\hocsinh\Downloads` (hoặc chọn dự án `game_noel`).
3. Bấm **Launch Project** để chơi thử toàn bộ game ngay lập tức!
