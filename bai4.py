'''
Input:
employee_id : str
employee_name : str
department : str

Output:
phiếu Hồ sơ Nhân sự Điện tử
hoặc
thông báo cảnh báo dữ liệu không hợp lệ

giải pháp:
dùng vòng lặp for chạy 3 lần để nhập thông tin cho 3 nhân viên.

Kiểm tra dữ liệu: nếu mã nhân viên hoặc họ tên
bị bỏ trống / chỉ chứa khoảng trắng
in cảnh báo
thông in phiếu
chuyển sang nhân viên tiếp theo
nếu hợp lệ:
in Phiếu Hồ sơ Điện tử


Pseudocode:

bắt đầu chương trình

lặp 3 lần

    nhập thông tin nhân viên

    nếu dữ liệu không hợp lệ:
        In cảnh báo
        continue

    in phiếu hồ sơ


in thông báo hoàn thành

kết thúc chương trình
'''

for employee_number in range(1, 4):

    print(f"\n===== NHÂN VIÊN {employee_number} =====")

    employee_id = input("Nhập mã nhân viên: ")

    employee_name = input("Nhập họ và tên nhân viên: ")

    department = input("Nhập phòng ban công tác: ")

    if employee_id.strip() == "" or employee_name.strip() == "":
        print(
            "[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ!"
        )
        print("Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue

    print("\n===== HỒ SƠ NHÂN SỰ ĐIỆN TỬ =====")

    print("Mã nhân viên:", employee_id)
    print("Họ và tên:", employee_name)
    print("Phòng ban:", department)

print("\nHoàn thành tạo hồ sơ cho 3 nhân viên!")