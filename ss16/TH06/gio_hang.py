"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import sys


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    cleaned = text.strip()
    parts = cleaned.split()
    if len(parts) != 2:
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    sku = parts[0].upper()
    qty_part = parts[1]

    # Kiểm tra SKU gồm 4 đến 10 chữ cái tiếng Anh hoặc chữ số
    if not (4 <= len(sku) <= 10 and sku.isascii() and sku.isalnum()):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    # Kiểm tra phần số lượng dạng xSỐ với SỐ nguyên từ 1 đến 50
    if len(qty_part) < 2 or qty_part[0] not in ("x", "X"):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")
    qty_digits = qty_part[1:]
    if not (qty_digits.isascii() and qty_digits.isdigit()):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    qty = int(qty_digits)
    if qty < 1 or qty > 50:
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    return (sku, qty)


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, qty = parse_line(text)
    new_qty = cart.get(sku, 0) + qty
    if new_qty > 50:
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
    cart[sku] = new_qty
    return (sku, new_qty)


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()
    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")
    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    raw_lines = pasted.split(";")

    # Bước 1: phân tích cú pháp toàn bộ các dòng trước
    parsed_items = [parse_line(line) for line in raw_lines]

    # Bước 2: kiểm tra tổng số lượng sau gộp không vượt quá 50 cho mọi SKU
    added_counts = {}
    for sku, qty in parsed_items:
        projected_qty = cart.get(sku, 0) + added_counts.get(sku, 0) + qty
        if projected_qty > 50:
            raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
        added_counts[sku] = added_counts.get(sku, 0) + qty

    # Bước 3: mọi dòng đều hợp lệ mới cập nhật vào giỏ hàng
    for sku, qty in parsed_items:
        cart[sku] = cart.get(sku, 0) + qty

    return len(parsed_items)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    rows = []
    for n in sizes:
        sku_list = [f"HS{i:06d}" for i in range(n)]
        sku_set = set(sku_list)
        sku_dict = {sku: 1 for sku in sku_list}
        rows.append((
            n,
            sys.getsizeof(sku_list),
            sys.getsizeof(sku_set),
            sys.getsizeof(sku_dict),
        ))
    return rows
