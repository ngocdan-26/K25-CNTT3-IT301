# Phân tích và thiết kế: dọn danh sách đơn tại chỗ

## 1\. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| --- | --- | --- | --- |
| remove\_cancelled | orders: list\[tuple\] | Số đơn hủy đã xóa | Không có đơn hủy: 0; toàn bộ hủy: list rỗng |
| keep\_last | orders: list, k: int | Số đơn đã bỏ | k >= n: 0; k \<= 0: n |
| cleanup\_message | orders: list, k: int | Chuỗi thông báo | List rỗng vẫn trả thông báo với số liệu chính xác |

## 2\. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch

Chạy tay:

Gặp GF2, xóa tại vị trí 1.

GF3 dịch từ vị trí 2 sang vị trí 1.

Vòng lặp chuyển sang phần tử tiếp theo, bỏ qua GF3.

Gặp GF4.

Tiếp tục gặp GF6 và xóa.

Kết quả sai vì GF3 vẫn còn trong danh sách.

Số tham chiếu phải dịch:

Xóa GF2: có 5 phần tử phía sau cần dịch.

Xóa GF6: có 1 phần tử phía sau cần dịch.

Tổng cộng: 6 lượt dịch tham chiếu.

## 3\. Cách dọn một lượt; chạy tay ví dụ

Sử dụng kỹ thuật hai con trỏ:

read\_index: đọc từng phần tử trong danh sách.

write\_index: vị trí ghi phần tử hợp lệ tiếp theo.

Nếu đơn chưa bị hủy, ghi nó vào vị trí write\_index, sau đó tăng chỉ số ghi.

| Bước | Chỉ số đọc | Chỉ số ghi | List |
| --- | --- | --- | --- |
| 1 | \- | 0 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| 2 | 0 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| 3 | 1 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| 4 | 2 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| 5 | 3 | 2 | GF1, GF4, GF3, GF4, GF5, GF6, GF7 |
| 6 | 4 | 3 | GF1, GF4, GF5, GF4, GF5, GF6, GF7 |
| 7 | 5 | 3 | GF1, GF4, GF5, GF4, GF5, GF6, GF7 |
| 8 | 6 | 4 | GF1, GF4, GF5, GF7, GF5, GF6, GF7 |

## 4\. keep\_last có ghi đè không

Không bị ghi đè, vì vị trí đích luôn nằm trước vị trí nguồn

Duyệt từ trái sang phải nên phần tử chưa kịp dời luôn nằm phía sau, không bị ghi đè.

## 5\. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
| --- | --- | --- |
| GF1 DONE, GF2 CANCELLED, GF3 CANCELLED | Xóa 2, còn GF1 | Chờ chạy |
| GF1 DONE, GF2 DONE | Xóa 0, giữ nguyên | Chờ chạy |
| GF1 CANCELLED, GF2 CANCELLED | Xóa 2, list rỗng | Chờ chạy |
| 3 đơn hợp lệ, k = 5 | Bỏ 0, giữ nguyên | Chờ chạy |
| 3 đơn hợp lệ, k = 0 | Bỏ 3, list rỗng | Chờ chạy |
| 3 đơn hợp lệ, k = -1 | Bỏ 3, list rỗng | Chờ chạy |
| 7 đơn, 3 đơn hủy, k = 3 | Xóa 3, bỏ 1, còn GF4, GF5, GF7 | Chờ chạy |
| 200.000 đơn, 66.667 đơn hủy, k = 1.000 | Xóa 66.667, bỏ 132.333, còn 1.000 | Chờ chạy |

## 6\. Độ phức tạp

| Cách | Thời gian | Bộ nhớ phụ |
| --- | --- | --- |
| Bản cũ dùng remove | O(n²) | O(1) |
| remove\_cancelled | O(n) | O(1) |
| keep\_last | O(k) | O(1) |