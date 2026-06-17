current_playlist = []

def format_song_and_artist(content):
    while True:
        user_input = input(f"{content}: ").strip()
        if user_input:
            return user_input
        
        print("Tên bài hát và nghệ sĩ không được để trống")

def display_menu(title, title_width, *options):
    header = f" {title} ".center(title_width, "=")
    menu = ""
    for index, option in enumerate(options, 1):
        menu += f"{index}. {option}\n"
        
    menu_footer = "="*len(header)
    
    print(f"{header}\n{menu}{menu_footer}")

while True:   
    display_menu(" HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY ", 
                 50, 
                 "Thêm bài hát mới & Phân tích dữ liệu",
                 "Quản lý danh sách phát",
                 "Tìm kiếm và thay thế",
                 "Sắp xếp danh sách phát",
                 "Thoát chương trình"
            )
    
    user_choice = input("Chọn chức năng (1 - 5): ")
    
    match user_choice:
        case "1":
            song_title = format_song_and_artist("Nhập vào tên bài hát")
            artist_name = format_song_and_artist("Nhập vào tên nghệ sĩ")
            genres_string = input("Nhập vào danh sách thể loại (cách nhau bởi dấu ','): ")

            song_title = song_title.strip().title()
            artist_name = artist_name.strip().upper()

            genres_list = genres_string.split(",")
            for index, genre in enumerate(genres_list):
                genres_list[index] = genre.strip()

            print("-"*20)
            print("Thông tin bài hát sau khi chuẩn hoá: ")
            print(f"Tên bài hát: {song_title}")
            print(f"Nghệ sĩ: {artist_name}")
            print(f"Danh sách thể loại: {genres_list}")
            print(f"Số lượng thể loại: {len(genres_list)}")
            print("-"*20)
            
            new_song = f"{song_title} - {artist_name}"

            current_playlist.append(new_song)
            print(current_playlist)
            
        case "2":
            display_menu(
                " QUẢN LÝ DANH SÁCH PHÁT ",
                50,
                "Chèn bài hát vào vị trí bất kỳ",
                "Xoá bài hát theo tên chính xác",
                "Xoá bài hát cuối cùng",
                "Xem Playlist",
                "Quay lại menu chính"
            )
            submenu_input = input("Chọn chức năng con (1 - 5): ")
            
        case "3":
            print("Chức năng 3")
            
        case "4":
            print("Chức năng 4")
            
        case "5":
            break
        
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại!!!")