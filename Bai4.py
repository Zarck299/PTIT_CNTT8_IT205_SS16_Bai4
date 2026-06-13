#Phân tích:
# Hàm display_records(records)
# Input (Tham số)
# records: list[str]
# Danh sách hồ sơ bệnh án
# Output (Trả về): None
# Hàm chỉ in dữ liệu ra màn hình
# Pseudocode:
# Nếu records rỗng:
#     In "Hệ thống hiện chưa có hồ sơ nào"
#     return
# In tiêu đề
# Duyệt từng record:
#     split record thành 4 phần
#     in thông tin bệnh nhân
# In dòng kết thúc

# Hàm find_patient_index(records, patient_id)
# Input
# records: list[str]
# patient_id: str
# Output
# int
# Trả về vị trí bệnh nhân nếu tìm thấy.
# Trả về -1 nếu không tìm thấy.
# Mô tả xử lý
# Chuẩn hóa mã:
# patient_id.strip().upper()
# Duyệt danh sách.
# Kiểm tra:
# record.startswith(patient_id + "-")
# Nếu đúng:
# trả về index.
# Nếu duyệt hết:
# trả về -1.
# Pseudocode
# Chuẩn hóa patient_id
# Duyệt qua records:
#     Nếu record bắt đầu bằng patient_id + "-":
#         return index
# return -1

# Hàm add_patient(records)
# Tên hàm
# add_patient(records)
# Input
# records: list[str]
# Output
# None

# Hàm cập nhật trực tiếp danh sách
# Mô tả xử lý
# Bước 1: Nhập mã bệnh nhân
# Xóa khoảng trắng
# Viết hoa
# Kiểm tra trùng mã bằng:
# find_patient_index()
# Nếu trùng:
# Mã bệnh nhân đã tồn tại!
# và kết thúc.
# Bước 2: Nhập tên
# Chuẩn hóa:
# replace("-", " ")
# strip()
# title()
# Bước 3: Nhập năm sinh
# Kiểm tra:
# Là số
# isdigit()
# Trong khoảng hợp lệ
# 1900 ≤ năm sinh ≤ năm hiện tại
# Nếu sai:
# Năm sinh không hợp lệ, vui lòng nhập lại!
# và yêu cầu nhập lại.
# Bước 4: Nhập chẩn đoán
# Chuẩn hóa:
# replace("-", " ")
# strip()
# capitalize()
# Bước 5: Ghép chuỗi
# Dùng:
# "-".join(...)
# Bước 6: Lưu dữ liệu
# Dùng:
# append()
# Pseudocode
# Nhập mã BN
# Chuẩn hóa
# Nếu trùng:
#     báo lỗi
#     return
# Nhập tên
# Chuẩn hóa
# Lặp:
#     Nhập năm sinh
#     Nếu hợp lệ:
#         break
#     Ngược lại báo lỗi
# Nhập chẩn đoán
# Chuẩn hóa
# Ghép thành chuỗi bằng join
# append vào records
# In thành công

# Hàm update_diagnosis(records)
# Input
# records: list[str]
# Output
# None
# Mô tả xử lý
# Bước 1
# Nhập mã BN.
# Chuẩn hóa:
# strip()
# upper()
# Bước 2
# Tìm index bằng:
# find_patient_index()
# Nếu không thấy:
# Không tìm thấy bệnh nhân mang mã ...
# Bước 3
# Nếu tìm thấy:
# Tách chuỗi:
# parts = record.split("-")
# Bước 4
# Nhập chẩn đoán mới.
# Chuẩn hóa:
# replace("-", " ")
# strip()
# capitalize()
# Bước 5
# Cập nhật
# Do String là immutable nên không sửa trực tiếp được.
# Ta phải:
# parts[3] = diagnosis
# sau đó:
# new_record = "-".join(parts)
# Bước 6
# Gán đè:
# records[index] = new_record
# Pseudocode
# Nhập mã BN
# Tìm index
# Nếu không tìm thấy:
#     báo lỗi
#     return
# split chuỗi
# In thông tin hiện tại
# Nhập chẩn đoán mới
# Chuẩn hóa
# parts[3] = diagnosis
# Ghép lại bằng join
# Gán đè vào records
# In thành công

# Hàm generate_age_report(records)
# Input
# records: list[str]
# Output
# None
# Mô tả xử lý
# Lấy năm hiện tại.
# Khởi tạo bộ đếm:
# children = 0
# adult = 0
# elderly = 0
# Duyệt danh sách.
# Với mỗi hồ sơ:
# parts = record.split("-")
# birth_year = int(parts[2])
# Tính tuổi:
# age = current_year - birth_year
# Phân loại
# Trẻ em
# age < 16
# Trưởng thành
# 16 <= age <= 60
# Người cao tuổi
# age > 60
# In báo cáo
# Trẻ em: ...
# Trưởng thành: ...
# Người cao tuổi: ...
# Pseudocode
# Lấy năm hiện tại
# Khởi tạo 3 biến đếm
# Duyệt records:
#     split record
#     lấy năm sinh
#     tính tuổi
#     Nếu tuổi < 16:
#         tăng children
#     Nếu 16 <= tuổi <= 60:
#         tăng adult
#     Nếu tuổi > 60:
#         tăng elderly
# In kết quả thống kê

# Hàm main()
# Input
# Không có
# Output
# None
# Mô tả xử lý
# Khởi tạo dữ liệu ban đầu.
# Hiển thị menu bằng vòng lặp:
# while True
# Nhận lựa chọn.
# Điều hướng đến hàm tương ứng.
# Pseudocode
# Khởi tạo records

# while True:
#     In menu

#     Nhập lựa chọn

#     Nếu chọn 1:
#         display_records()

#     Nếu chọn 2:
#         add_patient()

#     Nếu chọn 3:
#         update_diagnosis()

#     Nếu chọn 4:
#         generate_age_report()

#     Nếu chọn 5:
#         In lời cảm ơn
#         break

#     Ngược lại:
#         Báo lựa chọn không hợp lệ

#Phần code:
from datetime import datetime
records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]
def display_records(records):
    """
    Hiển thị danh sách hồ sơ bệnh án.
    """
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for index, record in enumerate(records, start=1):
        patient_id, patient_name, birth_year, diagnosis = record.split("-")
        print(
            f"{index}. [{patient_id}] "
            f"{patient_name:<18} | "
            f"Năm sinh: {birth_year} | "
            f"Chẩn đoán: {diagnosis}"
        )
    print("--------------------------------------------------------------------------")
def find_patient_index(records, patient_id):
    """
    Tìm vị trí bệnh nhân theo mã.
    Trả về index nếu tìm thấy, ngược lại trả về -1.
    """
    patient_id = patient_id.strip().upper()
    for index, record in enumerate(records):
        if record.startswith(patient_id + "-"):
            return index
    return -1
def add_patient(records):
    """
    Thêm hồ sơ bệnh nhân mới.
    """
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if find_patient_index(records, patient_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return
    patient_name = input("Nhập tên bệnh nhân: ")
    patient_name = patient_name.replace("-", " ").strip().title()
    current_year = datetime.now().year
    while True:
        birth_year = input("Nhập năm sinh: ").strip()
        if (
            birth_year.isdigit()
            and 1900 <= int(birth_year) <= current_year
        ):
            break
        print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")
    diagnosis = input("Nhập chẩn đoán: ")
    diagnosis = diagnosis.replace("-", " ").strip().capitalize()
    new_record = "-".join([
        patient_id,
        patient_name,
        birth_year,
        diagnosis
    ])
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu được lưu là:")
    print(new_record)
def update_diagnosis(records):
    """
    Cập nhật chẩn đoán theo mã bệnh nhân.
    """
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    index = find_patient_index(records, patient_id)
    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {patient_id}!")
        return
    parts = records[index].split("-")
    print(f"\nTìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    new_diagnosis = input("Nhập chẩn đoán mới: ")
    new_diagnosis = (
        new_diagnosis
        .replace("-", " ")
        .strip()
        .capitalize()
    )
    parts[3] = new_diagnosis
    updated_record = "-".join(parts)
    records[index] = updated_record
    print("\nCập nhật chẩn đoán thành công!")
    print("Dữ liệu mới được lưu:")
    print(updated_record)
def generate_age_report(records):
    """
    Báo cáo phân loại bệnh nhân theo độ tuổi.
    """
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    current_year = datetime.now().year
    children = 0
    adults = 0
    elderly = 0
    for record in records:
        birth_year = int(record.split("-")[2])
        age = current_year - birth_year
        if age < 16:
            children += 1
        elif age <= 60:
            adults += 1
        else:
            elderly += 1
    print(f"Trẻ em: {children} bệnh nhân")
    print(f"Trưởng thành: {adults} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")
    print("--------------------------------------")
def main():
    """
    Hàm điều khiển chính của chương trình.
    """
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_records(records)
        elif choice == "2":
            add_patient(records)
        elif choice == "3":
            update_diagnosis(records)
        elif choice == "4":
            generate_age_report(records)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5!")
main()