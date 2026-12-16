# Phân tích và thiết kế: hàng chờ ưu tiên khách TikiNOW

## 1\. Input / Output

| Hàm / phương thức | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
| --- | --- | --- | --- |
| `add` | code: str, is\_vip: bool | True | Mã trùng ở bất kỳ hàng nào: False |
| `serve` | Không có | Mã khách được phục vụ | Hai hàng rỗng: None |
| `waiting` | Không có | (số VIP, số thường) | Hai hàng rỗng: (0, 0) |
| `serve_all` | desk: PriorityDesk | List mã khách theo thứ tự phục vụ | Hàng rỗng: \[\] |

## 2\. Thông tin lưu thêm; bảng điều kiện chọn hàng

| VIP đang chờ | Thường đang chờ | VIP liên tiếp | Phục vụ |
| --- | --- | --- | --- |
| Có | Có | Nhỏ hơn 3 | VIP |
| Có | Có | Từ 3 trở lên | Thường |
| Có | Không | Bất kỳ | VIP |
| Không | Có | Bất kỳ | Thường |
| Không | Không | Bất kỳ | `None` |

## 3\. Chạy tay ví dụ và bẫy 3

Ví dụ chính: VIP V1–V5, khách thường T1–T2.

| Lượt | Hàng VIP trước lượt | Hàng thường trước lượt | VIP liên tiếp | Phục vụ |
| --- | --- | --- | --- | --- |
| 1 | V1,V2,V3,V4,V5 | T1,T2 | 0 | V1: |
| 2 | V2,V3,V4,V5 | T1,T2 | 1 | V2 |
| 3 | V3,V4,V5 | T1,T2 | 2 | V3 |
| 4 | V4,V5 | T1,T2 | 3 | T1 |
| 5 | V4,V5 | T2 | 0 | V4 |
| 6 | V5 | T2 | 1 | V5 |
| 7 | Rỗng | T2 | 2 | T2 |

Bẫy 3 – khách thường đến muộn:

| Lượt | Hàng VIP | Hàng thường | VIP liên tiếp | Phục vụ |
| --- | --- | --- | --- | --- |
| 1 | V1,V2,V3,V4 | Rỗng | 0 | V1 |
| 2 | V2,V3,V4 | Rỗng | 1 | V2 |
| 3 | V3,V4 | Rỗng | 2 | V3 |
| 4 | V4 | T1 | 3 | T1 |

## 4\. Vì sao dùng deque

deque.append() thêm cuối hàng O(1), deque.popleft() lấy đầu hàng O(1). Nếu dùng list và pop(0), các phần tử còn lại phải dịch chuyển nên mất O(n). Với hàng nghìn khách, deque phù hợp hơn

## 5\. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
| --- | --- | --- |
| Có T1,T2 và V1–V5 | V1,V2,V3,T1,V4,V5,T2 | Đạt |
| Chỉ có VIP V0–V4 | V0,V1,V2,V3,V4; không dừng ở VIP thứ 3 | Đạt |
| Chỉ có thường T1,T2,T3 | T1,T2,T3 theo FIFO | Đạt |
| Phục vụ 3 VIP khi hàng thường rỗng, sau đó thêm T1 | Lượt tiếp theo phục vụ T1 | Đạt |
| Thêm V1 vào hàng VIP rồi thêm V1 vào hàng thường | Lần thêm thứ hai trả False; V1 vẫn ở hàng VIP | Đạt |
| Hết cả hai hàng rồi gọi serve(), sau đó thêm N1 | serve() trả None; N1 được phục vụ và waiting là (0,0) | Đạt |
| Peek không có trong đặc tả; gọi waiting khi rỗng | (0,0) | Đạt |
| 8.000 khách, trộn VIP/thường | Phục vụ đủ 8.000 khách, không trùng hoặc bỏ sót | Đạt |

## 6\. Độ phức tạp

| Thao tác | Big-O | Giải thích |
| --- | --- | --- |
| add() | O(1) trung bình | Kiểm tra set và append deque |
| serve() | O(1) | Kiểm tra hàng và popleft |
| waiting() | O(1) | Lấy độ dài hai deque |
| serve\_all() | O(v + t) | Phục vụ từng khách đúng một lần |