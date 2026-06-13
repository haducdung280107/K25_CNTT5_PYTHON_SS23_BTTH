from datetime import datetime
from hrm_package import attendance_book

def evaluate_flex_time():
    print("\n*** Chức năng 4: Đánh giá vi phạm ***")
    limit_time = datetime.strptime("10:00", "%H:%M")
    
    for record in attendance_book:
        times = record["times"]
        nv_id = record["id"]
        if times[0] and times[1]:
            t_in = datetime.strptime(times[0], "%H:%M")
            t_out = datetime.strptime(times[1], "%H:%M")
            if t_in > limit_time:
                print(f"-> {nv_id} - Vi phạm: Đến muộn quá 90 phút.")
            else:
                duration = t_out - t_in
                total_hours = duration.total_seconds() / 3600  
                if total_hours < 9:
                    print(f"{nv_id} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
                else:
                    print(f"{nv_id} - Hợp lệ: Hoàn thành ca làm việc.")