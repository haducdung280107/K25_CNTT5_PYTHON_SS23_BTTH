from tabulate import tabulate
from hrm_package import attendance_book
attendance_book = [
    {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
    {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)}, # Đang làm việc, chưa chấm công ra
    {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
]
def display_records():
    print("\n--- BẢNG CHẤM CÔNG ---")
    
    table_data = []
    for record in attendance_book:
        clock_in = record["times"][0]
        clock_out = record["times"][1]
        
        if clock_out is None:
            clock_out = "[Đang làm việc]"
            
        table_data.append([record["id"], record["name"], clock_in, clock_out])
    
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    print(tabulate(table_data, headers=headers, tablefmt="simple"))