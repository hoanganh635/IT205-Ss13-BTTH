parking_list = [
    {
    "id": 1,
    "plate": "59A-12345",
    "type": "Xe máy",
    "entry_time": 8},
    {
    "id": 2,
    "plate": "51B-67890",
    "type": "Ô tô",
    "entry_time": 9}
]

choice = 0
while choice != 5:
    print("=================QUẢN LÝ BÃI XE - SMART PARKING =================")
    print("1. Check-in (đăng ký xe vào)")
    print("2. Báo cáo tồn kho (hiển thị danh sách)")
    print("3. Tìm kiếm xe (theo biển số)")
    print("4. Check-out (xử lý xe ra & tính phí)")
    print("5. Thoát chương trình ")
    
    while True:
        choice = input("Nhập lựa chọn : ").strip()
        if(choice.isdecimal()):
            choice = int(choice)
            if(choice < 1 or choice > 5):
                print("Nhập từ 1-->5")
                continue
        else:
            print("Nhập từ 1-->5")
            continue
        break
    
    match choice:
        case 1:
            print("1. Check-in (đăng ký xe vào)")
            while True:
                finded = None
                number_plate = input("Nhập biển số xe : ").strip().upper()
                if(len(number_plate) == 0):
                    print("KO dc bỏ trống ")
                    continue
                for item in parking_list:
                    if(number_plate == item["plate"]):
                        finded = 1
                        break
                if(finded):
                    print("Biển số xe đã tồn tại, nhập lại !")
                    continue
                break
            
            while True:
                type_vehicle = (input("Xe máy (1) hay ô tô (2) : ")).strip()
                if(type_vehicle == "1"):
                    type_vehicle = "Xe máy"
                elif(type_vehicle == "2"):
                    type_vehicle = "Ô tô"
                else:
                    print("ko hợp lệ , chọn lại ")
                    continue
                break
            
            while True:
                inp_time = input("Nhập giờ vào : ")
                if(inp_time.isdecimal()):
                    inp_time = int(inp_time)
                    if(inp_time < 0 or inp_time >= 24):
                        print("Nhap lai ")
                        continue
                else:
                    print("Nhap lai ")
                    continue
                break
            
            id_vehicle = len(parking_list) + 1
            
            new_check_in = {
                "id": id_vehicle,
                "plate": number_plate,
                "type": type_vehicle,
                "entry_time": inp_time}
            
            parking_list.append(new_check_in)
            print("Thêm thành công !")
            
        case 2:
            print("2. Báo cáo tồn kho (hiển thị danh sách)")
            if(len(parking_list)):
                print(f"{"ID":<10} | "
                    f"{"Biển số xe ":<40} |"
                    f"{"Loại xe":<30} |"
                    f"{"Giờ vào":<10} \n"
                    f"{"-"*95}")
                for item in parking_list:
                    print(f"{item["id"]:<10} | "
                    f"{item["plate"]:<40} |"
                    f"{item["type"]:<30} |"
                    f"{item["entry_time"]:<10} ")
            else:
                print("[Thông báo ! bãi xe hiện dang trống]")
                
        case 3:
            
            print("3. Tìm kiếm xe (theo biển số)")
            number_plate = input("Nhập biển số xe cần tìm: ").strip().upper()
            if len(number_plate) == 0:
                print("[ERR-01] Biển số không được để trống!")
            else:
                found = None
                for item in parking_list:
                    if item["plate"] == number_plate:
                        found = item
                        break
                if found:
                    print(f'{"ID":<10} | {"Biển số xe":<40} | {"Loại xe":<30} | {"Giờ vào":<20}')
                    print("-" * 110)
                    print(f'{found["id"]:<10} | {found["plate"]:<40} | {found["type"]:<30} | {found["entry_time"]:<20}')
                else:
                    print(f"[ERR-02] Không tìm thấy biển số {number_plate} trong hệ thống!")

        case 4:
            print("4. Check-out (xử lý xe ra & tính phí)")
            number_plate = input("Nhập biển số xe cần ra: ").strip().upper()
            if len(number_plate) == 0:
                print("[ERR-01] Biển số không được để trống!")
            else:
                found = None
                for item in parking_list:
                    if item["plate"] == number_plate:
                        found = item
                        break
                if found:
                    while True:
                        exit_time = input("Nhập giờ ra: ").strip()
                        if exit_time.isdecimal():
                            exit_time = int(exit_time)
                            if exit_time < found["entry_time"] or exit_time >= 24:
                                print("[ERR-03] Giờ ra phải >= giờ vào và < 24!")
                                continue
                        else:
                            print("[ERR-04] Giờ ra phải là số nguyên!")
                            continue
                        break

                    # Tính phí
                    duration = exit_time - found["entry_time"]
                    if found["type"] == "Xe máy":
                        fee = duration * 5000
                    else:
                        fee = duration * 20000

                    print(f"Xe {found['plate']} ({found['type']}) đã ra khỏi bãi.")
                    print(f"Thời gian gửi: {duration} giờ. Phí gửi: {fee:,} VND")

                    parking_list.remove(found)
                else:
                    print(f"[ERR-02] Không tìm thấy biển số {number_plate} trong hệ thống!")

                            
                
            
    

