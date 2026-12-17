# HỆ THỐNG CẢNH BÁO GIAO DỊCH BẤT THƯỜNG

# 1. Danh sách log giao dịch
logs = [
    ("08:00:00", "Thành công", "192.168.1.1"),
    ("08:05:12", "Thất bại", "113.190.23.5"),
    ("08:05:15", "Thất bại", "113.190.23.5"),
    ("08:05:20", "Thất bại", "113.190.23.5"),
    ("09:15:00", "Thành công", "192.168.1.1")
]

# 2. Lọc ra danh sách IP đăng nhập thất bại
ip_that_bai = [x[2] for x in logs if x[1] == "Thất bại"]

print("Danh sách IP đăng nhập thất bại:", ip_that_bai)

# 3. Kiểm tra nếu có IP nào đăng nhập thất bại 3 lần trở lên
if len(ip_that_bai) >= 3:
    print("TÀI KHOẢN BỊ KHÓA TẠM THỜI DO ĐĂNG NHẬP SAI NHIỀU LẦN!")