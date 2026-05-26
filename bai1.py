# Phân tích Input / Output:
# 1. Input
# Dữ liệu đầu vào: Hashtag
# Kiểu dữ liệu: String
# Ý nghĩa: Chuỗi hashtag người dùng nhập
# 2. Output
# Dữ liệu đầu ra: “Hashtag hợp lệ” Nếu hashtag đúng quy tắc, “Hashtag không hợp lệ” Nếu hashtag sai quy tắc

# Đề xuất giải pháp cho chức năng: Kiểm tra tính hợp lệ của hashtag
# 1. Các hàm/phương thức sử dụng: startswith("#") Kiểm tra hashtag có bắt đầu bằng # hay không, " " in hashtag Kiểm tra có chứa khoảng trắng không

# 2. Kiểm tra dữ liệu hợp lệ: Bắt đầu bằng ký tự #, Không chứa khoảng trắng,  Phải có ít nhất 2 ký tự, bao gồm cả ký tự #

# 3. Các bước thực hiện chương trình: 
# B1: Nhập hashtag từ bàn phím.
# B2: Dùng strip() để loại bỏ khoảng trắng thừa.
# B3: Kiểm tra dữ liệu
# B4: Nếu tất cả điều kiện đúng: In Hashtag hợp lệ ngược lại thì in không hợp lệ

# 4. Mô tả luồng chương trình
# 1. Người dùng nhập hashtag.
# 2. Chương trình nhận dữ liệu và xử lý chuỗi.
# 3. Kiểm tra
# 4. Kết thúc chương trình.

account_name = ""
video_title = ""
video_description = ""
hashtags = []

while True:

    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")
    print("==========================")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
        continue

    match choice:
        case 1:
            account_name = input(
                "Nhập tên tài khoản: "
            ).strip()

            if account_name == "":
                print("Tên tài khoản không được rỗng")
                continue

            video_title = input(
                "Nhập tiêu đề video: "
            ).strip()

            video_title = video_title.title()

            video_description = input(
                "Nhập mô tả video: "
            ).strip()

            if video_description == "":
                print("Mô tả video không được rỗng")
                continue

            hashtag_input = input(
                "Nhập danh sách hashtag "
                "(cách nhau bằng dấu phẩy): "
            )

            hashtags = []
            hashtag_list = hashtag_input.split(",")
            for tag in hashtag_list:
                cleaned_tag = tag.strip()
                if cleaned_tag != "":
                    hashtags.append(cleaned_tag)
            description_length = len(video_description)
            word_count = len(
                video_description.split()
            )

            print("\n======= BÁO CÁO THỐNG KÊ =======")
            print(f"Tên tài khoản: {account_name}")
            print(f"Tiêu đề video: {video_title}")
            print(f"Mô tả video: {video_description}")
            print(f"Độ dài mô tả: {description_length}")
            print(f"Số lượng từ: {word_count}")
            print(f"Danh sách hashtag: {hashtags}")
            print(f"Số lượng hashtag: {len(hashtags)}")
            print("\nMô tả chữ thường:")
            print(video_description.lower())
            print("\nMô tả chữ hoa:")
            print(video_description.upper())

        case 2:
            username = input(
                "Nhập tên tài khoản TikTok: "
            ).strip()
            if username == "":
                print("Tên tài khoản không được rỗng")
                continue

            original_username = username
            username = username.lower()
            if not username.startswith("@"):
                username = "@" + username

            print("\nTên tài khoản ban đầu:")
            print(original_username)

            print("\nTên tài khoản sau chuẩn hóa:")
            print(username)

        case 3:
            hashtag = input(
                "Nhập hashtag cần kiểm tra: "
            ).strip()
            if hashtag == "":
                print("Hashtag không được rỗng")
                continue
            if not hashtag.startswith("#"):
                print(
                    "Hashtag phải bắt đầu bằng ký tự #"
                )
                continue
            if len(hashtag) < 2:
                print(
                    "Hashtag phải có ít nhất 2 ký tự"
                )
                continue

            if " " in hashtag:
                print(
                    "Hashtag không được chứa khoảng trắng"
                )
                continue

            valid = True
            for char in hashtag[1:]:

                if not (
                    char.isalnum()
                    or char == "_"
                ):
                    valid = False
                    break

            if valid:
                print("Hashtag hợp lệ")
                hashtags.append(hashtag)
                print(
                    "Đã thêm hashtag vào danh sách"
                )
                print(
                    "Danh sách hashtag hiện tại:"
                )
                print(hashtags)
            else:
                print(
                    "Hashtag chỉ được chứa "
                    "chữ cái, chữ số "
                    "hoặc dấu gạch dưới"
                )

        case 4:
            if video_description.strip() == "":
                print(
                    "Chưa có mô tả video để xử lý"
                )
                continue

            keyword = input(
                "Nhập từ khóa cần tìm: "
            ).strip()

            new_keyword = input(
                "Nhập từ khóa thay thế: "
            ).strip()

            if keyword not in video_description:

                print(
                    "Không tìm thấy từ khóa "
                    "trong mô tả"
                )
            else:
                count = video_description.count(
                    keyword
                )

                updated_description = (
                    video_description.replace(
                        keyword,
                        new_keyword
                    )
                )
                print(
                    "\nMô tả sau khi thay thế:"
                )
                print(updated_description)
                print(
                    f"\nSố lần từ khóa xuất hiện: "
                    f"{count}"
                )
                video_description = (
                    updated_description
                )
        case 5:
            print("Thoát chương trình")
            break