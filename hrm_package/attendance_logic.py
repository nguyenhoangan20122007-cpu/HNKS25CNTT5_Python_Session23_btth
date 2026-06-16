'''
Nhập Mã NV, Tên NV và Giờ vào (Ví dụ: 08:45). Tạo mới một dictionary với tuple times là ("08:45", None) và thêm vào mảng. Mã NV không được trùng.
'''

def find_index(id, attendants):
    for index, attend in enumerate(attendants):
        if attend['id'] == id:
            return index
    return -1

def clock_in(attendants):
    id_inp = input("Nhập mã nhân viên: ").strip().upper()
    if find_index(id_inp, attendants) != -1:
        print(f"{id_inp} đã tồn tại!!!!")
        return
    name_inp = input("Nhập tên nhân viên: ").strip().title()
    time_in = input("Nhập giờ vào (HH:MM): ").strip()
    
    new_attend = {"id": id_inp, "name": name_inp, "times": (time_in, None)}
    attendants.append(new_attend)
    print(f"Thành công: Đã ghi nhận {id_inp} chấm công vào lúc {time_in}!")
    
'''
*** Chức năng 3: Chấm công Ra (Clock-out)

Yêu cầu: Viết hàm clock_out(). Nhập Mã NV và Giờ ra (Ví dụ: 18:00).

Xử lý Tuple cốt lõi: Tìm nhân viên có mã tương ứng. Trích xuất Giờ Vào cũ từ tuple, sau đó tạo một Tuple hoàn toàn mới kết hợp (Giờ Vào cũ, Giờ Ra mới) và ghi đè lại vào key times.
'''    
    
def clock_out(attendants):
    id_inp = input("Nhập mã nhân viên: ").strip().upper()
    index = find_index(id_inp, attendants)
    if index == -1:
        print(f"{id_inp} không tồn tại!!!!")
        return
    if attendants[index]['times'][1] != None:
        print("Nhân viên này đã tan làm rồi")
        return
    time_out = input("Nhập giờ ra (HH:MM): ").strip()
    new_times = (attendants[index]['times'][0], time_out)
    attendants[index]['times']= new_times
    print(f"Thành công: Đã ghi nhận {id_inp} tan làm vào lúc {time_out}!")