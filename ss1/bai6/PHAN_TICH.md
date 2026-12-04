# Phân tích lỗi: chia lô đơn hàng cho kho

## 1. Kiểu dữ liệu của batch / 2; biểu thức chia đôi làm tròn lên

- Phép chia / trong Python luôn trả về kiểu số thực (float), kể cả khi kết quả chia hết.

- Để chia đôi và làm tròn lên, chỉ sử dụng số nguyên, ta dùng biểu thức:
batch = (batch + 1) // 2
Trong đó:
// là phép chia lấy phần nguyên.
Cộng thêm 1 giúp làm tròn lên khi số đơn là số lẻ.

## 2. Chạy tay 1.000 đơn, sức chứa 500

| Lượt | batch trước | Điều kiện batch >= capacity | batch sau |
|------|-------------|-----------------------------|-----------|
| 1    |         1000| 1000 >= 500 (Đúng)          | 500       |
| 2    |          500| 500  >= 500 (Đúng)          | 500       |

Cách sửa điều kiện:
- while batch > capacity

## 3. Vì sao capacity = 0 làm vòng lặp không dừng

- vì luôn đúng khi batch không âm.

| Lượt | batch |
|------|-------|
| 1    |   64  |
| 2    |   32  |
| 3    |   16  |
| 4    |   8   |
| 5    |   4   |
| 6    |   2   |
| 7    |   1   |
| 8    |   1   |

Kiểm tra cần thêm trước vòng lặp:

if capacity <= 0:
    return None

## 4. Số lần chia đôi theo n
- sức chứa 500

| n         | Số lần chia |
|-----------|-------------|
| 1.000     |      2      |
| 10.000    |      5      |
| 100.000   |      8      |
| 1.000.000 |      11     |

- khi số đơn tăng gấp 10 lần, số lần chia chỉ tăng khoảng 3 đến 4 lần, 
không tăng gấp 10 lần.

## 5. Vì sao là O(log n)

Thuật toán sử dụng vòng lặp chia đôi số đơn sau mỗi lần lặp.

Sau mỗi lần chia, số đơn giảm xấp xỉ một nửa:
- Lần 1: n/2
- Lần 2: n/4
- Lần 3: n/8
- Lần k: n/2^k
Vòng lặp dừng khi số đơn không vượt quá capacity.

Do số lần chia tăng theo logarit của n nên độ phức tạp thời gian là:
- O(log n)

## 6. Ước lượng với 8.000.000 đơn

Với 8.000.000 đơn và sức chứa 500:
Ta có:
- 8.000.000 / 2^14 ≈ 488,28
-> Sau 14 lần chia, số đơn lớn nhất là 489.