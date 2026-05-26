# 1. PHÂN TÍCH INPUT / OUTPUT

# Input:
# - Tuổi (Integer)
# - Huyết áp tâm thu (Integer)
# - Đường huyết (Integer)

# Output:
# - "ĐỦ ĐIỀU KIỆN PHẪU THUẬT"
# - "TỪ CHỐI PHẪU THUẬT"
# - Nếu dữ liệu âm -> "Dữ liệu nhập vào không hợp lệ"


# 2. ĐỀ XUẤT GIẢI PHÁP

# Giải pháp 1: Gộp điều kiện (Flat Logic)
# - Dùng toán tử and để kiểm tra tất cả điều kiện trong một câu lệnh
# - Code ngắn gọn, dễ viết

# Giải pháp 2: Điều kiện lồng nhau (Nested If)
# - Kiểm tra từng điều kiện theo từng bước
# - Có thể thông báo lỗi chi tiết hơn

# So sánh:
# - Flat Logic:
#   + Code ngắn
#   + Dễ bảo trì
#   + Thông báo thường chung chung

# - Nested If:
#   + Code dài hơn
#   + Nhiều thụt lề
#   + Thông báo chi tiết từng lỗi

# Chọn giải pháp:
# - Chọn Nested If
# - Vì giúp xác định rõ bệnh nhân bị từ chối do tiêu chí nào


# 3. THUẬT TOÁN (PSEUDOCODE)

# B1: Nhập tuổi, huyết áp và đường huyết
# B2: Kiểm tra dữ liệu âm
#     - Nếu có -> báo lỗi và kết thúc
# B3: Kiểm tra từng điều kiện y khoa
#     - Tuổi < 75
#     - Huyết áp từ 90 đến 140
#     - Đường huyết < 150
# B4: Nếu đạt tất cả điều kiện
#     -> ĐỦ ĐIỀU KIỆN PHẪU THUẬT
#     Ngược lại -> TỪ CHỐI PHẪU THUẬT

# NHẬP DỮ LIỆU

age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập đường huyết: "))


# KIỂM TRA DỮ LIỆU KHÔNG HỢP LỆ

if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")

else:

    # KIỂM TRA ĐIỀU KIỆN PHẪU THUẬT

    if age < 75:

        if 90 <= blood_pressure <= 140:

            if blood_sugar < 150:
                print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")

            else:
                print("TỪ CHỐI PHẪU THUẬT - Đường huyết quá cao")

        else:
            print("TỪ CHỐI PHẪU THUẬT - Huyết áp không an toàn")

    else:
        print("TỪ CHỐI PHẪU THUẬT - Tuổi vượt giới hạn")