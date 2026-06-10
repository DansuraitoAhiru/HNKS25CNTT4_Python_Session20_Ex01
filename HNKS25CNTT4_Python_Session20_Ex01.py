# code gốc
# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
# data = [
#     ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
#     ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
#     ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
# ]

# # Hàm xử lý dồn cục, đặt tên biến kém
# def tinh_toan(ds):
#     print("--- BẢNG XẾP HẠNG KDA ---")
#     for x in ds:
#         n = x[0]
#         k = x[1]
#         d = x[2]
#         a = x[3]
        
#         # Ép kiểu và tính toán trực tiếp
#         kda = (int(k) + int(a)) / int(d)
#         print("Tuyển thủ", n, "có chỉ số KDA là:", kda)

# # Chạy hệ thống
# tinh_toan(data)

# Phân tích lỗi:
# chương trình lại in ra dòng chữ ZeroDivisionError: division by zero vì trong data của tuyển thủ ShowMaker có deaths = 0, tính ra theo công thức thì sẽ là (15 + 10) / 0 mà phép chia cho 0 ko hợp lệ
# Nếu chúng ta tạm xóa ShowMaker khỏi danh sách, thì khi xử lý đến Chovy, màn hình Console sẽ in ra thông báo lỗi (Exception) tên là ValueError vì trong code ta đang để int(d) mà "ba" thì không thể chuyển chuỗi "ba" thành số nguyên
# Đánh giá về cách đặt tên biến ds, x, n, k, d, a bị khó hiểu vì người đọc phải tự suy luận ý nghĩa, vừa mất thời gian nghĩ mà  mình nghĩ cũng chưa chắc đúng ý người code
# Nên đổi lại thành các tên có ý nghĩa như
# ds thành players
# x thành player
# n thành player_name
# k thành kills
# d thành deaths
# a thành assists
# Lợi ích của việc tách hàm calculate_kda() sẽ giúp tránh lặp lại công thức ở nhiều nơi trong chương trình, cũng như dễ tái sử dụng hơn

# Sửa
# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]


def calculate_kda(kills, deaths, assists):
    return (int(kills) + int(assists)) / int(deaths)


def show_rank(players):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in players:
        name, kills, deaths, assists = player

        try:
            kda = calculate_kda(kills, deaths, assists)
            print(f"{name}: KDA = {kda}")

        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue

# Chạy hệ thống
show_rank(data)