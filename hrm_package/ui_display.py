from tabulate import tabulate

def display_records(attendants):
    table = []
    for attend in attendants:
        attend_list =  [attend['id'], attend['name'], attend['times'][0], attend['times'][1] if  attend['times'][1] != None else '[Đang làm việc]']
        table.append(attend_list)
    print("--- BẢNG CHẤM CÔNG ---")
    print(tabulate(table, headers=["Mã NV","Tên Nhân Viên", "Giờ Vào", "Giờ Ra"], tablefmt="github"))