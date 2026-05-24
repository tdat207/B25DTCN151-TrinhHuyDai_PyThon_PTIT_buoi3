"""
Input:
- Lựa chọn menu
- Mã đơn hàng mới
- Mã đơn hàng cần xóa

Kiểu dữ liệu:
- str

Output:
- Danh sách đơn hàng
- Mảng đơn hàng sau khi thêm
- Thông báo lỗi nếu không tìm thấy đơn hàng
- Thông báo lỗi nếu nhập sai menu

Giải pháp:
- Dùng list lưu dữ liệu.
- Dùng while True hiển thị menu liên tục.
- Dùng if/elif/else chia chức năng.
- Dùng:
  + strip(): Xóa khoảng trắng thừa
  + upper(): Viết hoa
  + append(): Thêm đơn
  + remove(): Xóa đơn
- Kiểm tra Edge cases:
  + len() == 0 check list rỗng
  + Toán tử 'in' check mã tồn tại trước khi xóa
"""

order_list = ["GE001", "GE002", "GE003"]

while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input()

    if choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index in range(len(order_list)):
                print(f"{index + 1}. {order_list[index]}")

    elif choice == "2":
        new_order = input("Nhập mã đơn hàng mới: ")
        clean_order = new_order.strip().upper()
        order_list.append(clean_order)
        print(order_list)

    elif choice == "3":
        delete_order = input("Nhập mã đơn hàng cần xóa: ")
        clean_delete_order = delete_order.strip().upper()

        if clean_delete_order in order_list:
            order_list.remove(clean_delete_order)
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")
            
    elif choice == "4":
        print("Thoát chương trình.")
        break
    
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")