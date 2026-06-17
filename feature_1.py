current_playlist = []

def format_song_and_artist(content):
    while True:
        user_input = input(f"{content}: ").strip()
        if user_input:
            return user_input
        
        print("Tên bài hát và nghệ sĩ không được để trống")

song_title = format_song_and_artist("Nhập vào tên bài hát")
artist_name = format_song_and_artist("Nhập vào tên nghệ sĩ")

genres_string = input("Nhập vào danh sách thể loại (cách nhau bởi dấu ','): ")

song_title = song_title.title()
artist_name = artist_name.upper()

genres_list = genres_string.split(",")
# for index, genre in enumerate(genres_list):
#     genres_list[index] = genre.strip()
    
genres_list = [genre.strip() for genre in genres_list]

print("-"*20)
print("Thông tin bài hát sau khi chuẩn hoá: ")
print(f"Tên bài hát: {song_title}")
print(f"Nghệ sĩ: {artist_name}")
print(f"Danh sách thể loại: {genres_list}")
print(f"Số lượng thể loại: {len(genres_list)}")
print("-"*20)

new_song = f"{song_title} - {artist_name}"

current_playlist.append(new_song)