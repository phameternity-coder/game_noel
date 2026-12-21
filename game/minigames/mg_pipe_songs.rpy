## Pipe Piano song bank: 3 main songs (pipe_virtuoso) + 10 free-play meme songs

init -2 python:
    PIPE_SONGS = [
        {
            "id": "jingle",
            "title": "Jingle Bells",
            "seq": [
                (3, 0.26), (3, 0.26), (3, 0.46),
                (3, 0.26), (3, 0.26), (3, 0.46),
                (3, 0.26), (5, 0.26), (1, 0.32), (2, 0.22), (3, 0.54),
            ],
        },
        {
            "id": "rickroll",
            "title": "Rickroll PVC",
            "seq": [
                (1, 0.20), (2, 0.20), (4, 0.20), (2, 0.20),
                (6, 0.34), (6, 0.34), (5, 0.48),
                (1, 0.20), (2, 0.20), (4, 0.20), (2, 0.20),
                (5, 0.34), (5, 0.34), (4, 0.48),
            ],
        },
        {
            "id": "yi_jian_mei",
            "title": "Teo Teo Teo (Yi Jian Mei)",
            "seq": [
                (3, 0.26), (3, 0.26), (5, 0.28), (6, 0.34),
                (5, 0.26), (3, 0.26), (2, 0.42),
                (3, 0.26), (5, 0.26), (3, 0.26), (2, 0.26), (1, 0.48),
            ],
        },
    ]

    PIPE_MEME_SONGS = [
        {
            "id": "do_toc_2",
            "title": "Độ Tộc 2 (Nà ná na na)",
            "region": "VN",
            "quip": "Từ phòng STEM đến Cao Bằng - Nà ná na na!",
            "seq": [
                (3, 0.22), (3, 0.22), (5, 0.26), (6, 0.26),
                (5, 0.22), (3, 0.26), (2, 0.22), (3, 0.36),
                (5, 0.22), (5, 0.22), (6, 0.26), (5, 0.36),
            ],
        },
        {
            "id": "see_tinh",
            "title": "See Tình",
            "region": "VN",
            "quip": "Tình tang tang tính... nghe là muốn nhảy luôn giữa lớp!",
            "seq": [
                (5, 0.22), (5, 0.22), (3, 0.22), (5, 0.22),
                (6, 0.30), (5, 0.22), (3, 0.28),
                (2, 0.22), (3, 0.22), (5, 0.26), (3, 0.34),
            ],
        },
        {
            "id": "cat_doi_noi_sau",
            "title": "Cắt Đôi Nỗi Sầu",
            "region": "VN",
            "quip": "Cắt đôi nỗi sầu, còn bài kiểm tra vẫn chưa cắt được...",
            "seq": [
                (6, 0.26), (5, 0.22), (3, 0.26), (2, 0.26),
                (3, 0.30), (5, 0.22), (3, 0.26),
                (2, 0.22), (1, 0.26), (2, 0.26), (3, 0.40),
            ],
        },
        {
            "id": "de_mi_noi",
            "title": "Để Mị Nói Cho Mà Nghe",
            "region": "VN",
            "quip": "Để Mị nói cho mà nghe... tối nay trực nhật hơi dài rồi!",
            "seq": [
                (1, 0.20), (3, 0.20), (5, 0.24), (5, 0.24),
                (6, 0.26), (5, 0.22), (3, 0.26),
                (2, 0.22), (3, 0.22), (5, 0.26), (6, 0.36),
            ],
        },
        {
            "id": "megalovania",
            "title": "Megalovania",
            "region": "World",
            "quip": "Bạn cảm thấy như sắp có một buổi thi rất tệ...",
            "seq": [
                (2, 0.16), (2, 0.16), (6, 0.24), (5, 0.26),
                (4, 0.24), (3, 0.24), (2, 0.20), (3, 0.20), (4, 0.24),
            ],
        },
        {
            "id": "mario",
            "title": "Super Mario Theme",
            "region": "World",
            "quip": "It's-a me... học sinh trực nhật!",
            "seq": [
                (3, 0.18), (3, 0.24), (3, 0.26), (1, 0.18),
                (3, 0.26), (5, 0.36), (1, 0.32),
                (5, 0.26), (3, 0.26), (6, 0.24), (5, 0.34),
            ],
        },
        {
            "id": "baby_shark",
            "title": "Baby Shark",
            "region": "World",
            "quip": "Doo doo doo doo... bài này lọt tai khó gỡ lắm đó!",
            "seq": [
                (2, 0.22), (3, 0.22), (5, 0.20), (5, 0.20),
                (5, 0.20), (5, 0.20), (5, 0.20), (5, 0.28),
                (5, 0.22), (4, 0.34),
            ],
        },
        {
            "id": "happy_birthday",
            "title": "Happy Birthday",
            "region": "World",
            "quip": "Chúc mừng sinh nhật... cây thông Giáng sinh phòng STEM!",
            "seq": [
                (1, 0.22), (1, 0.18), (2, 0.34), (1, 0.34), (4, 0.34), (3, 0.48),
                (1, 0.22), (1, 0.18), (2, 0.34), (1, 0.34), (5, 0.34), (4, 0.48),
            ],
        },
        {
            "id": "nyan_cat",
            "title": "Nyan Cat",
            "region": "World",
            "quip": "Mèo cầu vồng bay ngang bảng đen lớp 12!",
            "seq": [
                (4, 0.18), (5, 0.18), (6, 0.22), (4, 0.18),
                (5, 0.18), (6, 0.22), (7, 0.18), (6, 0.18),
                (5, 0.18), (4, 0.18), (5, 0.26), (3, 0.30),
            ],
        },
        {
            "id": "crab_rave",
            "title": "Crab Rave",
            "region": "World",
            "quip": "Bài kiểm tra biến mất rồi! (ước gì thật...)",
            "seq": [
                (2, 0.18), (5, 0.18), (4, 0.18), (4, 0.18),
                (2, 0.18), (2, 0.18), (6, 0.20), (5, 0.20),
                (4, 0.20), (3, 0.22), (2, 0.30),
            ],
        },
    ]

    def get_pipe_song_def(song_id):
        for item in PIPE_SONGS:
            if item["id"] == song_id:
                return item
        for item in PIPE_MEME_SONGS:
            if item["id"] == song_id:
                return item
        return None

    def is_pipe_meme_song(song_id):
        return any(item["id"] == song_id for item in PIPE_MEME_SONGS)
