# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1\. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
| --- | --- | --- | --- |
| 1 | ChatGPT | Tự bổ sung link thật | Hỗ trợ FR-05 đến FR-11 |

## 2\. Giữ – sửa – loại bỏ (ai\_thong\_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
| --- | --- | --- | --- |
| ai\_tong\_kwh | Giữ | 10 + 20 = 30 | Cộng đúng tổng kWh |
| ai\_bo\_phien\_xong | Sửa | Hai phiên xong liên tiếp | Có thể bỏ sót phần tử |
| ai\_dem\_luot | Giữ | A, B, A, C, B, A | Kết quả đúng, O(n²) |

## 3\. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Hàm ai\_bo\_phien\_xong duyệt trực tiếp danh sách  
và sử dụng remove để xóa phần tử.

Khi xóa một phần tử, các phần tử phía sau dịch  
sang trái. Vòng lặp chuyển sang phần tử tiếp theo  
nên có thể bỏ qua phần tử vừa dịch chuyển.

Dữ liệu kiểm tra:

ds = \[  
{"bien\_so": "A", "kwh": 10, "trang\_thai": "xong"},  
{"bien\_so": "B", "kwh": 20, "trang\_thai": "xong"},  
{"bien\_so": "C", "kwh": 30, "trang\_thai": "dang\_sac"}  
\]

Kết quả đúng chỉ còn phiên C.

Bản sửa bo\_phien\_xong tạo danh sách mới,  
không thay đổi dữ liệu ban đầu và có O(n).

## 4\. Kiểm thử

*   Hàng đợi rỗng.
*   Hàng đợi một phần tử.
*   Xóa node đầu, giữa và cuối.
*   Ngăn xếp rỗng.
*   Hoàn tác và làm lại.
*   Đặt lịch trùng.
*   Nhập pin không hợp lệ.
*   Biển số không hợp lệ.
*   Nhập lựa chọn menu không hợp lệ.