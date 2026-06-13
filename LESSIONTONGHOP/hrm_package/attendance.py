from hrm_package import attendance_book

def clock_in():
    print("\n*** Chức năng 2: Chấm công Vào (Clock-in) ***")
    nv_id = input("Nhập mã nhân viên: ").strip()
    
    for record in attendance_book:
        if record["id"] == nv_id:
            print(f"Lỗi: Mã nhân viên {nv_id} đã tồn tại!")
            return
            
    name = input("Nhập tên nhân viên: ").strip()
    time_in = input("Nhập giờ vào (HH:MM): ").strip()
    new_record = {
        "id": nv_id,
        "name": name,
        "times": (time_in, None)
    }
    attendance_book.append(new_record)
    print(f"Thành công: Đã ghi nhận {nv_id} chấm công vào lúc {time_in}!")
def clock_out():
    print("\n*** Chức năng 3: Chấm công Ra (Clock-out) ***")
    nv_id = input("Nhập Mã NV: ").strip()
    found_record = None
    for record in attendance_book:
        if record["id"] == nv_id:
            found_record = record
            break
    if found_record is None:
        print(f"Lỗi: Không tìm thấy nhân viên có mã {nv_id}!")
        return
        
    time_out = input("Nhập Giờ ra (HH:MM): ").strip()
    time_in = found_record["times"][0]
    found_record["times"] = (time_in, time_out)
    print(f"Thành công: Đã ghi nhận {nv_id} chấm công ra lúc {time_out}!")