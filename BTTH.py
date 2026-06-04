blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

        
def display_inventory(inventory):
    if inventory == []:
        print('Kho máu hiện chưa có túi máu nào')
        return
    
    total = 0
    print('--- DANH SÁCH KHO MÁU ---')
    for item in (inventory):
        print(f'Mã túi: {item[0]} | Người hiến : {item[1]} | Nhóm máu : {item[2]} | Thể tích : {item[3]} ml | Ngày hết hạn : {item[4]}')
        total += int(item[3])

    print(f'Tổng thể tích máu đang có trong kho {total} ml')

def add_blood_bag(inventory):

    bag_id = input('Nhập mã túi: ').strip().upper()
    for item in inventory:
        if bag_id == item[0]:
            print('Lỗi: Mã túi máu BL001 đã tồn tại! Vui lòng nhập mã khác.')
            return
        
    if not bag_id:
        print('Lỗi: Mã túi máu không được để trống!')
        return
    
    name = input('Nhập tên người hiến: ').strip().title()
    if not name:
        print('Lỗi: Tên người hiến không được để trống!')
        return
    
    blood_group = input('Nhập nhóm máu: ').strip().upper()

    blood_volume = input('Nhập thể tích (ml): ')
    if not blood_volume.isdigit():
        print('Lỗi: Thể tích phải là số nguyên lớn hơn 0!')
        return
    elif int(blood_volume) <= 0:
        print('Lỗi: Thể tích phải là số nguyên lớn hơn 0!')
        return
        
    date = input('Nhập ngày hết hạn (DD/MM/YYYY): ')

    new_inventory_list = [bag_id, name, blood_group, blood_volume, date]
    new_inventory_str = '-'.join(new_inventory_list)
    blood_inventory.append(new_inventory_str)

    print(f'Thành công: Đã nhập túi máu {bag_id} vào kho!')

def update_expiry(inventory):

    bag_id = input('Nhập mã túi máu cần cập nhật: ').strip().upper()

    if not bag_id:
        print('Lỗi: Mã túi máu không được để trống!')
        return

    found = False
    for index, item in enumerate(inventory):
        if bag_id == item[0]:
            found = True

            new_date = input('Nhập ngày hết hạn mới: ')

            item[4] = new_date

            new_str = '-'.join(item)

            blood_inventory[index] = new_str

            print(f'Thành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!')

            break

    if not found:
        print(f'Lỗi: Không tìm thấy túi máu {bag_id} trong kho!')
        return
        


def remove_blood_bag(inventory):
    print('--- XUẤT/HỦY TÚI MÁU ---')

    bag_id = input('Nhập mã túi máu cần xuất/hủy: ').strip().upper()

    if not bag_id:
        print('Lỗi: Mã túi máu không được để trống!')
        return

    found = False
    for index, item in enumerate(inventory):
        if bag_id == item[0]:
            found = True
            new_str = '-'.join(item)
            blood_inventory.remove(new_str)

            print(f'Thành công: Đã xuất túi máu {bag_id} khỏi kho!')
            break

    if not found:
        print(f'Lỗi: Không tìm thấy túi máu {bag_id} trong kho!')
        return


if __name__ == '__main__':

    while True:

        print('''
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình 
======================================== 
''')
        
        choice = int(input('Chọn chức năng (1-5): '))

        new_list_format = []

        for value in blood_inventory:

            list_split = value.split('-')
            if '' in list_split:
                find_index_empty  = list_split.index('')
                list_split[find_index_empty - 1] = list_split[find_index_empty - 1] + '-'
                list_split.pop(find_index_empty)
            new_list_format.append(list_split)

        print(new_list_format)

        match choice:
            case 1:
                display_inventory(new_list_format)

            case 2:
                add_blood_bag(new_list_format)

            case 3:
                update_expiry(new_list_format)

            case 4:
                remove_blood_bag(new_list_format)