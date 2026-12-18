# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

*   **Họ tên:** Đỗ Ngọc Dân
*   **Lớp:** CNTT3
*   **Link repository:**
*   **Máy đo (CPU, hệ điều hành) và phiên bản Python:Windows 10, Python 3.14.5, CPU: ghi tên CPU thực tế của máy.**

## 1\. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc | Big-O | Lý do |
| --- | --- | --- | --- |
| Hàng xe chờ | LinkedQueue | enqueue O(1), dequeue O(1) | FIFO, có head và tail |
| Gọi xe ưu tiên | Hai LinkedQueue | O(1) | Quản lý hai hàng riêng |
| Xe rời hàng | LinkedQueue | O(n) | Phải tìm biển số |
| Lịch sạc | List | O(n) | Giữ thứ tự lượt sạc |
| Hoàn tác/Làm lại | LinkedStack | O(1) cho push/pop | Lấy thao tác gần nhất |
| Xe vừa gọi | deque | O(1) | Giữ tối đa 5 xe |
| Tính tiền | Đệ quy | O(b) | Xử lý từng bậc giá |

## 2\. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
| --- | --- | --- |
| LinkedQueue.enqueue | **O(1)** | Thêm node vào cuối hàng đợi thông qua con trỏ tail, không cần duyệt danh sách. |
| LinkedQueue.dequeue | **O(1)** | Lấy node đầu hàng đợi và cập nhật head. |
| LinkedQueue.roi\_hang | **O(n)** | Phải duyệt hàng đợi để tìm xe cần rời hàng và nối lại các node. |
| LichSac.huy\_lich | **O(n)** | Phải tìm vị trí biển số trong danh sách trước khi xóa. |
| LichSac.hoan\_tac (thao tác hủy) | **O(n)** | Phải chèn lại biển số vào vị trí cũ trong danh sách, các phần tử phía sau có thể phải dịch chuyển. |
| TramSac.xe\_den | **O(1)** | Thêm xe vào cuối hàng đợi bằng thao tác enqueue. |
| TramSac.goi\_xe | **O(1)** | Lấy xe ở đầu hàng đợi bằng thao tác dequeue. |

## 3\. Số đo hiệu năng (chức năng 10 trên máy của bạn)

<table><tbody><tr><td>n</td><td>list.pop(0) (ms)</td><td>LinkedQueue (ms)</td><td>deque (m)</td></tr><tr><td>20000&nbsp;</td><td>72.6&nbsp;</td><td>5.7</td><td>1.3</td></tr><tr><td>40000</td><td>275.5&nbsp;</td><td>15.0</td><td>3.2</td></tr><tr><td>80000</td><td>1269.3&nbsp;</td><td>42.5</td><td>8.9</td></tr></tbody></table>

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi số lượng phần tử `n` tăng gấp đôi, thời gian của `list.pop(0)` thường tăng khoảng 2 lần vì phải dịch chuyển các phần tử còn lại. Trong khi đó, `LinkedQueue.dequeue()` và `deque.popleft()` có thời gian tăng ít hơn, thường gần như không đổi vì chỉ cần cập nhật vị trí đầu hàng đợi. Vì vậy, với VoltGo, nên sử dụng `LinkedQueue` hoặc `deque` để quản lý hàng xe chờ sạc thay vì dùng `list.pop(0)`. Cách này giúp chương trình hoạt động hiệu quả hơn khi số lượng xe tăng lên.

## 4\. Phân tích mã do AI sinh (ai\_thong\_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
| --- | --- | --- | --- |
| ai\_tong\_kwh | Đúng – Giữ lại | O(n) | Duyệt danh sách và cộng tổng số kWh của các phiên sạc. |
| ai\_bo\_phien\_xong | Sai – Cần sửa | O(n²) | Xóa phần tử trực tiếp trong lúc duyệt danh sách có thể làm bỏ sót phần tử; thao tác xóa trên list còn phải dEịch chuyển phần tử. |
| ai\_dem\_luot | Đúng – Giữ lại | O(n) | Duyệt danh sách một lần để đếm số lượt sạc. |