import don_thuoc as dt


def print_menu():
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def handle_create(book):
    phone = input("Số điện thoại: ")
    raw_items = input("Thuốc: ")
    try:
        order_id = dt.add_order(book, phone, raw_items)
        print(f"Đã tạo đơn {order_id}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_lookup(book):
    phone = input("Số điện thoại: ")
    print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
    sub_choice = input("Chọn: ").strip()

    try:
        if sub_choice == "1":
            order_ids = dt.orders_of(book, phone)
            print("Các đơn:", ", ".join(order_ids))
        elif sub_choice == "2":
            code, qty = dt.top_medicine(book, phone)
            print(f"Mua nhiều nhất: {code} ({qty})")
        else:
            print("Lựa chọn không hợp lệ.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_cancel(book):
    order_id = input("Mã đơn cần hủy: ")
    try:
        phone = dt.cancel_order(book, order_id)
        print(f"Đã hủy đơn của khách {phone}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def main():
    book = dt.make_book()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            handle_create(book)
        elif choice == "2":
            handle_lookup(book)
        elif choice == "3":
            handle_cancel(book)
        elif choice == "4":
            print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        print()


if __name__ == "__main__":
    main()