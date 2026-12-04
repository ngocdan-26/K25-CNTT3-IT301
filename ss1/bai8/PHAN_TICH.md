# Phân tích lỗi: xem lịch sử đơn hàng theo trang

## 1. Công thức số trang

| Số đơn | n_orders // size | Số trang đúng |
|--------|------------------|---------------|
| 6      | 2                | 2             |
| 7      | 2                | 3             |
| 0      | 0                | 0             |

Công thức làm tròn lên:
- (n_orders + size - 1) // size

## 2. start của trang 1 và công thức đúng
- Với trang 1, mã hiện tại tính `start` bằng:
start = page * size
start = 1 * 3
start = 3

-  Đơn mới nhất nằm ở vị trí nào trong `newest_first`:
newest_first = orders[::-1]

- Sửa công thức :
start = (page - 1) * size

## 3. Vì sao trang 0 hiện đơn; điều kiện cần kiểm tra
- Trang 0 vẫn hiện ra ba đơn vì chương trình cũ chưa kiểm tra số trang hợp lệ trước khi lấy dữ liệu.

- Điều kiện cần kiểm tra trước khi lấy đơn:

if newest_index < 0:
    return []

## 4. Bộ nhớ phụ của orders[::-1]
Với khách hàng có 50.000 đơn hàng, câu lệnh:
- newest_first = orders[::-1]

Bộ nhớ phụ của get_page hiện tại là O(n), vì orders[::-1] tạo bản sao toàn bộ danh sách, với n là tổng số đơn hàng.

## 5. Vị trí đơn mới nhất của trang page; chạy tay trang 2
- Viết lại hàm get_page:
def get_page(orders, page, size):
    if page < 1 or size <= 0:
        return []

    n_orders = len(orders)

    # Vị trí đơn mới nhất của trang
    newest_index = n_orders - 1 - (page - 1) * size

    if newest_index < 0:
        return []

    # Vị trí đơn cũ nhất cần lấy
    oldest_index = max(0, newest_index - size + 1)

    result = []

    for i in range(newest_index, oldest_index - 1, -1):
        result.append(orders[i])

    return result

Danh sách ban đầu có 7 đơn, mỗi trang 3 đơn:
orders = [
    "DH8001", "DH8002", "DH8003",
    "DH8004", "DH8005", "DH8006", "DH8007"
]

| Lượt | i | Đơn thêm vào kết quả |
|------|---|----------------------|
| 1    | 3 | DH8004               |
| 2    | 2 | DH8003               |
| 3    | 1 | DH8002               |

## 6. Bảng độ phức tạp

|               | Thời gian | Bộ nhớ phụ |
|---------------|-----------|------------|
| Trước khi sửa | O(n)      | O(n)       |
| Sau khi sửa   | O(size)   | O(size)    |