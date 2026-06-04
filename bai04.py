order_list = ["GE001 - PENDING","GE002 - DELIVERING","GE003 - CANCELLED"]
def show_orders():
    if not order_list:
        print("Danh sách đơn hàng hiện đang trống.")
    else:
        print("Danh sách đơn hàng hiện tại:")
        for i, order in enumerate(order_list, start=1):
            print(f"{i}. {order}")
def normalize(text):
    return text.strip().upper()
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    choice = input("Chọn chức năng (1-4): ").strip()
    if choice == "1":
        show_orders()
    elif choice == "2":
        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            sub_choice = input("Chọn chức năng (1-4): ").strip()
            if sub_choice == "1":
                order_id = normalize(input("Nhập mã đơn hàng: "))
                status = normalize(input("Nhập trạng thái: "))

                new_order = f"{order_id} - {status}"
                order_list.append(new_order)

                print("Đã thêm đơn hàng:", new_order)
            elif sub_choice == "2":
                pos = input("Nhập vị trí cần sửa: ").strip()

                if not pos.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                index = int(pos) - 1

                if 0 <= index < len(order_list):
                    order_id = normalize(input("Nhập mã mới: "))
                    status = normalize(input("Nhập trạng thái mới: "))

                    order_list[index] = f"{order_id} - {status}"
                    print("Cập nhật thành công!")
                else:
                    print("Không tồn tại đơn hàng ở vị trí này!")
            elif sub_choice == "3":
                pos = input("Nhập vị trí cần xóa: ").strip()

                if not pos.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                index = int(pos) - 1

                if 0 <= index < len(order_list):
                    removed = order_list.pop(index)
                    print("Đã xóa:", removed)
                else:
                    print("Không tồn tại đơn hàng ở vị trí này!")
            elif sub_choice == "4":
                break
            else:
                print("Lựa chọn không hợp lệ!")
    elif choice == "3":
        pending = delivering = completed = cancelled = 0

        for order in order_list:
            parts = order.split(" - ")

            if len(parts) == 2:
                status = parts[1]

                if status == "PENDING":
                    pending += 1
                elif status == "DELIVERING":
                    delivering += 1
                elif status == "COMPLETED":
                    completed += 1
                elif status == "CANCELLED":
                    cancelled += 1
        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {pending}")
        print(f"DELIVERING: {delivering}")
        print(f"COMPLETED: {completed}")
        print(f"CANCELLED: {cancelled}")
        print(f"Tổng số đơn hàng: {len(order_list)}")
    elif choice == "4":
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")