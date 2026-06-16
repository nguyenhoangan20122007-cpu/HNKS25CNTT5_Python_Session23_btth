from datetime import datetime, time
'''
*** Chức năng 4: Đánh giá vi phạm (Module chuẩn)

Yêu cầu: Viết hàm evaluate_flex_time() trong module hrm_package/time_calc.py.

Sử dụng class datetime.strptime của module chuẩn datetime để chuyển đổi chuỗi "HH:MM" thành đối tượng thời gian để so sánh.

Duyệt qua toàn bộ danh sách. Nếu đã có đủ Giờ Vào và Giờ Ra, áp dụng luật Flex-time:

Giờ vào > 10:00 ➔ In ra: NVxx - Vi phạm: Đến muộn quá 90 phút.
Nếu Giờ vào hợp lệ (<= 10:00), tính (Giờ Ra - Giờ Vào). Nếu tổng thời gian < 9 tiếng ➔ In ra: NVxx - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.
Đủ 9 tiếng ➔ In ra: NVxx - Hợp lệ: Hoàn thành ca làm việc.
'''

def evaluate_flex_time(attendants):
    for attend in attendants:
        if attend['times'][1] is None:
            continue
        time_in = datetime.strptime(attend['times'][0], "%H:%M")
        time_out = datetime.strptime(attend['times'][1], "%H:%M")
        time_diff = (time_out - time_in).total_seconds() / 3600
        if time_in >  datetime.strptime("10:00", "%H:%M"):
            print(f"{attend['id']} - Vi phạm: Đến muộn quá {(time_in - datetime.strptime("10:00", "%H:%M")).total_seconds() / 60} phút.")
            continue
        if time_diff < 9:
            print(f"{attend['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
        
        else:
            print(f"{attend['id']} - Hợp lệ: Hoàn thành ca làm việc.")