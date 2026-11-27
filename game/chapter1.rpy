## Chương 1: Cảnh mở đầu ở quán cà phê

label ch1_cafe_intro:

    scene bg cafe with dissolve

    "Buổi chiều muộn, tiếng mưa lất phất bên ngoài cửa kính quán cà phê."
    "Hương cà phê rang thoang thoảng trong không gian yên tĩnh."

    show a placeholder with dissolve
    a "Chào cậu, xin lỗi vì đến hơi trễ. Cậu đợi lâu chưa?"

    show b placeholder with dissolve
    b "Không sao đâu, mình cũng vừa mới gọi đồ uống thôi."

    a "Nhân tiện, hôm nay cậu muốn nói chuyện gì với mình vậy?"

    menu:
        "Ở lại trò chuyện nghiêm túc về kế hoạch sắp tới":
            jump ch1_branch_serious

        "Rủ A đi dạo cho thoải mái rồi nói chuyện sau":
            jump ch1_branch_walk


label ch1_branch_serious:

    b "Mình nghĩ chúng ta nên bắt đầu luôn vào chuyện chính. Dự án này cần chuẩn bị kỹ."

    a "Ừm, nghe có vẻ quan trọng đấy. Để mình lấy sổ ra ghi chép lại."

    "Cả hai cùng ngồi lại bên bàn, tập trung bàn bạc từng bước cho kế hoạch mới."

    return


label ch1_branch_walk:

    b "Thật ra chuyện cũng không gấp lắm. Hay là mình ra ngoài đi dạo một chút cho thoáng nhé?"

    a "Ý hay đấy! Mưa cũng tạnh rồi, đi bộ một vòng chắc sẽ dễ nói chuyện hơn."

    "Cả hai rời khỏi quán cà phê, vừa đi dọc theo con phố vừa trò chuyện vui vẻ."

    return
