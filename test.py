inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def find_id(inventory_list, item_id):
    for index, item in enumerate(inventory_list):
        if item["id"] == item_id:
            return index
    return -1

def show_inventory(inventory_list):
    if not inventory_list:
        print("\nKho hàng đang trống!")
        return
    print(f"\n{'ID':<5} | {'Tên hàng hoá':<20} | {'Số lượng tồn':<15}")
    print("-" * 50)
    for item in inventory_list:
        print('{id:<5} | {name:<20} | {quantity:<15}'.format_map(item))
    print("-" * 50)

def add_item(inventory_list):
    print("\n--- NHẬP HÀNG MỚI ---")
    
    while True:
        input_id = input("Nhập mã hàng hoá (ID): ").strip().upper()
        if not input_id:
            print("Mã hàng hoá không được để trống!")
            continue
        
        if find_id(inventory_list, input_id) != -1:
            print(f"Mã hàng hoá [{input_id}] đã tồn tại trong kho!")
            return
        break
        
    while True:
        input_name = input("Nhập tên hàng hoá: ").strip()
        if input_name:
            break
        print("Tên hàng hoá không được để trống!")
        
    while True:
        try:
            input_quantity = int(input("Nhập số lượng hàng hoá: "))
            if input_quantity > 0:
                break
            print("Số lượng phải lớn hơn 0!")
        except ValueError:
            print("Số lượng phải là số nguyên dương!") 


    inventory_list.append(
        {'id': input_id, "name": input_name, 'quantity': input_quantity}
    )
    print(f"Đã thêm mới hàng hóa [{input_id} - {input_name}] thành công!")

def update_quantity(inventory_list):
    print("\n--- CẬP NHẬT SỐ LƯỢNG ---")
    while True:
        input_id = input("Nhập mã hàng hoá (ID) cần cập nhật: ").strip().upper()
        if input_id:
            break
        print("Mã hàng hoá không được để trống!")
        
    index = find_id(inventory_list, input_id)
    if index == -1:
        print(f"Không tìm thấy hàng hóa có mã [{input_id}]!")
        return
        
    current_item = inventory_list[index]
    print(f"Tìm thấy hàng hoá: {current_item['name']} (Số lượng hiện tại: {current_item['quantity']})")
    
    while True:
        try:
            input_quantity = int(input("Nhập số lượng hàng hoá mới: "))
            if input_quantity > 0:
                break
            print("Số lượng phải lớn hơn 0!")
        except ValueError:
            print("Số lượng phải là số nguyên dương!") 
            
    inventory_list[index]['quantity'] = input_quantity
    print(f"Cập nhật số lượng cho hàng hóa [{input_id}] thành công!")


def main():
    while True:
        print('''
======================================
QUẢN LÝ KHO HÀNG - GROCERY STORE
======================================
1. Xem danh sách hàng tồn kho
2. Nhập thêm hàng hóa mới
3. Cập nhật số lượng tồn kho theo ID
4. Thoát chương trình
======================================''')
        choice = input("Nhập lựa chọn (1-4): ").strip()
        match choice:
            case "1":
                show_inventory(inventory)
            case "2":
                add_item(inventory)
            case "3":
                update_quantity(inventory)
            case "4":
                print("Cảm ơn bạn đã sử dụng chương trình. Thoát!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 4.")
main()