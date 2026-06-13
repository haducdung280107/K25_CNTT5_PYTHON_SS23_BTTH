from hrm_package.ui_display import display_records
from hrm_package.attendance import clock_in, clock_out
from hrm_package.timecalc import evaluate_flex_time
attendance_book = [
    {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
    {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)}, # Đang làm việc, chưa chấm công ra
    {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
]
def display_menu():
    print("===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
    print("1. Xem bảng chấm công ngày")
    print("2. Chấm công Vào (Clock-in)")
    print("3. Chấm công Ra (Clock-out)")
    print("4. Đánh giá vi phạm")
    print("5. Thoát chương trình")
while True:
    display_menu()
    try:
        choice=int(input("Nhập lựa chọn của bạn: "))
    except ValueError:
        print("chức năng không hợp lệ")
        continue
    match choice:
        case 1:
            display_records()
        case 2:
            clock_in()
        case 3:
            clock_out()
        case 4:
            evaluate_flex_time()
        case 5:
            break
        case _:
            print("Lựa chọn không hợp lệ")