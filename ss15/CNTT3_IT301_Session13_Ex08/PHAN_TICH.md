# Phân tích lỗi: bộ nhớ đệm báo giá

## 1. Chạy tay kịch bản (mã hiện tại)


| Lần hỏi    | Khóa | Gọi dịch vụ? | _cache sau lần hỏi |
| ------------ | ----- | --------------- | -------------------- |
| Bike 5.2 km  | 5     | Có             | {5: 35400}           |
| Car 5.2 km   | 5     | Không          | {5: 35400}           |
| Bike 5.8 km  | 5     | Không          | {5: 35400}           |
| Bike 5.24 km | 5     | Không          | {5: 35400}           |

## 2. Khóa thiếu loại xe; vì sao không dùng list

* Khóa hiện tại chỉ có quãng đường, thiếu thông tin loại xe.
* Bike và Car cùng quãng đường bị xem là một yêu cầu nên Car nhận nhầm giá Bike.
* Cần sử dụng tuple `(round(distance_km, 1), vehicle)` để phân biệt cả quãng đường và loại xe.
* Không dùng list làm khóa dict vì list là kiểu dữ liệu mutable, không hashable, gây lỗi `TypeError: unhashable type: 'list'`.
* Tuple chứa các phần tử hashable nên có thể sử dụng làm khóa dict

## 3. int hay round


| Quãng đường | int(distance_km) | round(distance_km, 1) |
| --------------- | ---------------- | --------------------- |
| 5.2             | 5                | 5.2                   |
| 5.24            | 5                | 5.2                   |
| 5.8             | 5                | 5.8                   |
| 5.25            | 5                | 5.2                   |

* Dùng `int()`: cả bốn quãng đường đều có khóa là 5.
* Dùng `round()`: 5.2, 5.24 và 5.25 cùng khóa 5.2; 5.8 có khóa riêng 5.8.
* Vì vậy phải dùng `round(distance_km, 1)` để làm tròn đến 0,1 km theo đặc tả.

## 4. Gọi dịch vụ với quãng đường nào

Dịch vụ phải nhận quãng đường đã làm tròn, không phải quãng đường gốc.

Nếu chỉ làm tròn khóa nhưng truyền quãng đường gốc vào dịch vụ thì giá lưu trong cache phụ thuộc vào lần hỏi đầu tiên.

Hai thứ tự hỏi khác nhau có thể tạo ra hai mức giá lưu khác nhau cho cùng một khóa.

Cách sửa:

`rounded_distance = round(distance_km, 1)`

Sau đó truyền `rounded_distance` vào `self._service.price()`.

## 5. clear và clear()

* `self._cache.clear` chỉ tham chiếu đến phương thức clear, không thực thi phương thức.
* Python không báo lỗi vì đây là một biểu thức hợp lệ, chỉ lấy đối tượng phương thức mà không gọi nó.
* Cần thêm dấu ngoặc để thực thi:

`self._cache.clear()`

Khi gọi `reset()`, toàn bộ dữ liệu cũ trong cache sẽ bị xóa.

## 6. Số lần gọi dịch vụ, thời gian tiết kiệm

* Có bộ nhớ đệm: 4 lần gọi dịch vụ.
* Không có bộ nhớ đệm: 1.005 lần gọi dịch vụ.
* Số lần gọi tiết kiệm: 1.005 - 4 = 1.001 lần.
* Mỗi lần gọi mất 300 ms.

Thời gian tiết kiệm:

`1001 × 300 = 300300 ms = 300,3 giây`

## 7. Kích thước bộ nhớ đệm

Bộ nhớ đệm có thể tăng dần nếu liên tục phát sinh khóa mới và không gọi `reset()`.

Với quãng đường từ 0,1 km đến 50 km, bước 0,1 km:

* Số mức quãng đường: 50 / 0,1 = 500.
* Có 2 loại xe: Bike và Car.
* Số khóa tối đa: 500 × 2 = 1.000 khóa.

Bộ nhớ đệm không đáng dùng khi:

* Hầu hết yêu cầu đều có khóa khác nhau.
* Dịch vụ tính giá rất nhanh, chi phí thấp.
* Tần suất hỏi lại cùng một khóa quá ít.
* Chi phí bộ nhớ và quản lý cache lớn hơn lợi ích tốc độ nhận được.

## 8. Bộ dữ liệu thử


| Dữ liệu       | Kết quả mong đợi   | Sau khi sửa      |
| ------------- | -------------------| ---------------- |
| Cùng quãng đường 5.2 km, hỏi Bike và Car  | Bike: 35.400; Car: 90.700; gọi dịch vụ 2 lần                                                   | Đạt                         |
| Hỏi Bike 5.2 km và 5.24 km                     | Cùng khóa 5.2, cùng giá 35.400; gọi dịch vụ 1 lần                                          | Đạt                         |
| Hỏi Car 5.2 km, reset rồi hỏi lại            | Giá trước reset: 90.700; sau reset: 90.700 nếu surge không đổi; gọi dịch vụ thêm 1 lần | Đạt                         |
| Đổi surge từ 1.0 sang 1.5 nhưng không reset | Cache vẫn trả giá cũ 90.700 thay vì giá mới 136.100                                         | Đạt (xác nhận cần reset) |
| Hỏi Car 5.2 km 1.000 lần liên tiếp           | Chỉ gọi dịch vụ 1 lần, cache có 1 giá                                                       | Đạt                         |
