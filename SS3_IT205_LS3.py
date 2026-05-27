# Phân tích & Thiết kế Giải pháp
# Input (dữ liệu đầu vào):
# Mã nhân viên (string, ví dụ: NV001).
# Họ và tên nhân viên (string).
# Phòng ban công tác (string).
# Output (dữ liệu đầu ra):
# Phiếu hồ sơ nhân sự điện tử in ra màn hình, gồm đầy đủ thông tin.
# Nếu dữ liệu không hợp lệ (mã hoặc tên trống/chỉ có khoảng trắng) → in cảnh báo đỏ và bỏ qua.
# Giải pháp:
# Dùng vòng lặp for chạy đúng 3 lần cho 3 nhân viên.
# Mỗi lần nhập liệu, kiểm tra:
# Nếu employee_id.strip() hoặc employee_name.strip() rỗng → cảnh báo, bỏ qua.
# Ngược lại → in phiếu hồ sơ.
# Sau khi hoàn tất 3 lượt, in thông báo kết thúc.
# Pseudocode:
# for i in range(3):
#     nhập employee_id, employee_name, department
#     nếu employee_id.strip() == "" hoặc employee_name.strip() == "":
#         in cảnh báo
#         continue
#     in phiếu hồ sơ nhân sự
# in "Hoàn tất"


print("=== HỆ THỐNG KHỞI TẠO HỒ SƠ NHÂN SỰ ===")

for i in range(1, 4):
    print(f"\n--- Nhập thông tin cho nhân viên {i} ---")
    employee_id = input("Mã nhân viên: ").strip()
    employee_name = input("Họ và tên: ").strip()
    department = input("Phòng ban: ").strip()

    # Edge case: kiểm tra dữ liệu rỗng hoặc chỉ khoảng trắng
    if not employee_id or not employee_name:
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue

    # In phiếu hồ sơ điện tử
    print("\n--- Phiếu Hồ Sơ Nhân Sự Điện Tử ---")
    print(f"Mã nhân viên : {employee_id}")
    print(f"Họ và tên    : {employee_name}")
    print(f"Phòng ban    : {department}")
    print("-----------------------------------")

print("\n>>> Đã hoàn tất quá trình khởi tạo hồ sơ cho 3 nhân viên! <<<")
