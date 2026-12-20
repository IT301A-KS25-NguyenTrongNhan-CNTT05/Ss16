import re
import sys

# Hằng số cấu hình
MAX_QTY = 50
MIN_QTY = 1
_LINE_PATTERN = re.compile(r"^([A-Za-z0-9]{4,10})\s+[xX]\s*(\d+)$")


def parse_line(raw_line):
    """
    Phân tích 1 dòng sản phẩm dạng 'SKU xSỐ'.
    - SKU: 4 đến 10 chữ cái hoặc chữ số (không phân biệt hoa thường).
    - Số lượng: số nguyên từ 1 đến 50.
    Trả về tuple (sku_upper, qty).
    """
    text = str(raw_line).strip()
    match = _LINE_PATTERN.match(text)
    if not match:
        raise ValueError(f"Dòng sản phẩm sai dạng: {text}")

    sku = match.group(1).upper()
    qty = int(match.group(2))
    if qty < MIN_QTY or qty > MAX_QTY:
        raise ValueError(f"Dòng sản phẩm sai dạng: {text}")

    return sku, qty


def add_item(cart, raw_line):
    """
    Thêm 1 sản phẩm vào giỏ hàng (dict SKU -> số lượng).
    Trùng thì cộng dồn và giữ nguyên vị trí thêm lần đầu; tổng vượt 50 bị từ chối.
    Trả về tuple (sku, new_qty).
    """
    sku, qty = parse_line(raw_line)
    current_qty = cart.get(sku, 0)
    new_qty = current_qty + qty

    if new_qty > MAX_QTY:
        raise ValueError(f"Mỗi sản phẩm tối đa {MAX_QTY} cái: {sku}")

    cart[sku] = new_qty
    return sku, new_qty


def remove_item(cart, raw_sku):
    """
    Bỏ sản phẩm khỏi giỏ theo SKU (không phân biệt hoa thường).
    Trả về số lượng đã bỏ.
    """
    sku = str(raw_sku).strip().upper()
    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")

    return cart.pop(sku)


def merge_lines(cart, raw_text):
    """
    Gộp nhiều dòng sản phẩm cách nhau dấu chấm phẩy ';'.
    Kiểm tra tất cả dòng trước (trên bản sao tạm) — nếu có bất kỳ dòng lỗi nào
    hoặc tổng vượt 50 thì giỏ gốc không đổi.
    Trả về số dòng đã gộp.
    """
    parts = str(raw_text).split(";")
    parsed = [parse_line(part) for part in parts]

    # Kiểm tra giới hạn tối đa 50 trên bản sao số lượng của các SKU liên quan
    staged = {}
    for sku, qty in parsed:
        base = staged.get(sku, cart.get(sku, 0))
        new_qty = base + qty
        if new_qty > MAX_QTY:
            raise ValueError(f"Mỗi sản phẩm tối đa {MAX_QTY} cái: {sku}")
        staged[sku] = new_qty

    # Toàn bộ hợp lệ -> cập nhật vào giỏ gốc (giữ đúng thứ tự thêm lần đầu)
    for sku, qty in parsed:
        cart[sku] = cart.get(sku, 0) + qty

    return len(parsed)


def memory_report(sizes=(1000, 10000, 100000)):
    """
    Đo kích thước bộ nhớ (byte) của vùng chứa list, set, dict chứa cùng n SKU
    bằng sys.getsizeof (không tính kích thước các chuỗi SKU bên trong).
    Trả về list các tuple (n, list_bytes, set_bytes, dict_bytes).
    """
    rows = []
    for n in sizes:
        skus = [f"HS{i:06d}" for i in range(n)]
        sku_set = set(skus)
        sku_dict = {sku: 1 for sku in skus}
        rows.append((
            n,
            sys.getsizeof(skus),
            sys.getsizeof(sku_set),
            sys.getsizeof(sku_dict),
        ))
    return rows