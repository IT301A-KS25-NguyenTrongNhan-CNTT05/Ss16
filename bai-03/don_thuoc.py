import re

# Hằng số cấu hình
MAX_QTY = 10
MIN_QTY = 1


def make_book():
    """Khởi tạo sổ đơn thuốc mẫu gồm 3 đơn DT0001 đến DT0003 của 2 khách."""
    book = {
        "orders": {},      # {ma_don: {"phone": sdt, "items": [(ma_thuoc, so_luong), ...]}}
        "by_phone": {},    # {sdt: [ma_don_1, ma_don_2, ...]}
        "next": 1,         # Số thứ tự tiếp theo để sinh mã DTxxxx
    }
    # DT0001: PARA x2, VITC x1 -> khi hủy DT0003 thì top là ("PARA", 2)
    # DT0003: VITC x3          -> tổng VITC của 0912345678 là 1 + 3 = 4
    add_order(book, "0912345678", "PARA x2, VITC x1")
    add_order(book, "0987654321", "AMOX x3, VITC x1")
    add_order(book, "0912345678", "VITC x3")
    return book


def normalize_phone(phone):
    """Bỏ khoảng trắng và kiểm tra SĐT gồm đúng 10 chữ số, bắt đầu bằng 0."""
    cleaned = "".join(str(phone).split())
    if not (len(cleaned) == 10 and cleaned.isdigit() and cleaned.startswith("0")):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return cleaned


def parse_items(raw_items):
    """
    Phân tích chuỗi thuốc dạng 'MÃ xSỐ, MÃ xSỐ'.
    Dùng set để phát hiện thuốc lặp (không phân biệt hoa thường).
    """
    if not raw_items or not raw_items.strip():
        raise ValueError("Dòng thuốc sai dạng: ")

    parts = raw_items.split(",")
    items = []
    seen_codes = set()
    # Mã thuốc: 2-8 chữ cái hoặc chữ số; theo sau là x/X và số lượng
    pattern = re.compile(r"^([A-Za-z0-9]{2,8})\s+[xX]\s*(\d+)$")

    for part in parts:
        token = part.strip()
        if not token:
            raise ValueError("Dòng thuốc sai dạng: ")

        match = pattern.match(token)
        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {token}")

        code = match.group(1).upper()
        qty = int(match.group(2))

        if qty < MIN_QTY or qty > MAX_QTY:
            raise ValueError(f"Dòng thuốc sai dạng: {token}")

        if code in seen_codes:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen_codes.add(code)
        items.append((code, qty))

    return items


def add_order(book, phone, raw_items):
    """
    Tạo đơn mới. Chỉ cấp mã DTxxxx SAU KHI mọi dữ liệu đã hợp lệ
    để đơn lỗi không làm nhảy mã đơn.
    """
    clean_phone = normalize_phone(phone)
    items = parse_items(raw_items)

    order_id = f"DT{book['next']:04d}"
    book["next"] += 1

    book["orders"][order_id] = {
        "phone": clean_phone,
        "items": items,
    }
    book["by_phone"].setdefault(clean_phone, []).append(order_id)
    return order_id


def orders_of(book, phone):
    """Trả về danh sách mã đơn của khách theo thứ tự tạo (O(k), không duyệt toàn bộ đơn)."""
    clean_phone = normalize_phone(phone)
    order_ids = book["by_phone"].get(clean_phone, [])
    if not order_ids:
        raise ValueError(f"Khách {clean_phone} chưa có đơn")
    return list(order_ids)


def top_medicine(book, phone):
    """
    Tìm thuốc khách mua nhiều nhất qua mọi đơn.
    Bằng nhau lấy thuốc xuất hiện trước.
    """
    order_ids = orders_of(book, phone)
    totals = {}

    for oid in order_ids:
        for code, qty in book["orders"][oid]["items"]:
            totals[code] = totals.get(code, 0) + qty

    best_code = None
    best_qty = -1
    for code, qty in totals.items():
        if qty > best_qty:
            best_code = code
            best_qty = qty

    return best_code, best_qty


def cancel_order(book, order_id):
    """Hủy đơn theo mã và trả về SĐT của khách. Xóa key khỏi by_phone nếu khách hết đơn."""
    code = str(order_id).strip().upper()
    if code not in book["orders"]:
        raise ValueError(f"Không có đơn {code}")

    order = book["orders"].pop(code)
    phone = order["phone"]

    phone_orders = book["by_phone"].get(phone, [])
    if code in phone_orders:
        phone_orders.remove(code)
    if not phone_orders:
        book["by_phone"].pop(phone, None)

    return phone