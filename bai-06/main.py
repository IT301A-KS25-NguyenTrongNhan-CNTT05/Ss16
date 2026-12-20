import gio_hang as gh


def print_menu():
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def format_cart(cart):
    if not cart:
        return "Giỏ hàng trống."
    return ", ".join(f"{sku} x{qty}" for sku, qty in cart.items())


def handle_view(cart):
    print(format_cart(cart))


def handle_add(cart):
    raw_line = input("Sản phẩm: ")
    try:
        sku, qty = gh.add_item(cart, raw_line)
        print(f"Giỏ có {sku} x{qty}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_remove(cart):
    raw_sku = input("SKU cần bỏ: ")
    try:
        removed_qty = gh.remove_item(cart, raw_sku)
        print(f"Đã bỏ {removed_qty} sản phẩm.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_merge(cart):
    raw_text = input("Dán các dòng (cách nhau dấu ;): ")
    try:
        count = gh.merge_lines(cart, raw_text)
        print(f"Đã gộp {count} dòng. Giỏ có {len(cart)} sản phẩm.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_memory():
    rows = gh.memory_report((1000, 10000, 100000))
    print("n | list (byte) | set (byte) | dict (byte)")
    for n, list_b, set_b, dict_b in rows:
        print(f"{n} | {list_b} | {set_b} | {dict_b}")


def main():
    cart = {"SRM0101": 2, "TONER22": 1}

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            handle_view(cart)
        elif choice == "2":
            handle_add(cart)
        elif choice == "3":
            handle_remove(cart)
        elif choice == "4":
            handle_merge(cart)
        elif choice == "5":
            handle_memory()
        elif choice == "6":
            print("Đã lưu giỏ hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        print()


if __name__ == "__main__":
    main()