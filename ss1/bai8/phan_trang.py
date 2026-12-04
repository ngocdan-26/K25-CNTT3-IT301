"""Xem lịch sử đơn hàng theo trang trong ứng dụng Shopee."""


def total_pages(n_orders, size):
    # Tính tổng số trang cần thiết để hiển thị hết đơn hàng.
    # Trang cuối có thể không đủ số đơn.
    if size <= 0:
        return 0

    return (n_orders + size - 1) // size


def get_page(orders, page, size):
    # Kiểm tra số trang và sức chứa
    if page < 1 or size <= 0:
        return []

    n_orders = len(orders)

    # Vị trí đơn mới nhất của trang cần lấy
    newest_index = n_orders - 1 - (page - 1) * size

    # Trang không tồn tại
    if newest_index < 0:
        return []

    # Vị trí đơn cũ nhất trong trang
    oldest_index = max(0, newest_index - size + 1)

    result = []

    # Lấy đơn từ mới nhất đến cũ hơn
    for i in range(newest_index, oldest_index - 1, -1):
        result.append(orders[i])

    return result


if __name__ == "__main__":
    orders = ["DH8001", "DH8002", "DH8003", "DH8004", "DH8005", "DH8006", "DH8007"]
    print("Số trang (3 đơn mỗi trang):", total_pages(len(orders), 3))
    print("Trang 1:", get_page(orders, 1, 3))
    print("Trang 2:", get_page(orders, 2, 3))
    print("Trang 3:", get_page(orders, 3, 3))
    print("Trang 0:", get_page(orders, 0, 3))
    print("Trang 4:", get_page(orders, 4, 3))
    print("Số trang của 6 đơn:", total_pages(6, 3), "| của 0 đơn:", total_pages(0, 3))