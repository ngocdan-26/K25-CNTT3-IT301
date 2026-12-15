# Phân tích và thiết kế: đặt cọc CellphoneS

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| Xem toàn bộ | Lựa chọn `1` (int) | In danh sách bằng `to_text()` và `Tổng: n khách` | Menu phụ sai: `Lựa chọn không hợp lệ.` |
| Xem một trang | Lựa chọn `2` (int), vị trí bắt đầu (int) | In tối đa 3 khách, kèm vị trí tương ứng | Vị trí không hợp lệ: thông báo lỗi vị trí |
| Khách đặt cọc | Mã khách (str) | Thêm khách vào cuối, in mã khách và vị trí mới | Mã sai dạng hoặc mã đã tồn tại: thông báo lỗi |
| Chèn khách ưu tiên | Mã khách (str), vị trí (int) | Chèn khách vào vị trí được chọn | Mã sai dạng, mã trùng, vị trí ngoài phạm vi `1..n+1` |
| Hủy suất | Vị trí (int) | Xóa khách tại vị trí, in mã khách đã hủy | Danh sách rỗng hoặc vị trí ngoài phạm vi `1..n` |
| Thoát | Lựa chọn `5` (int) | Kết thúc chương trình | Lựa chọn menu không hợp lệ: `Lựa chọn không hợp lệ.` |

## 2\. Luồng chương trình

Khởi tạo chương trình: Tạo danh sách mẫu gồm 5 khách từ KH101 đến KH105.

Hiển thị menu: In menu chính gồm 5 chức năng để người dùng lựa chọn.

Nhận lựa chọn: Người dùng nhập số tương ứng với chức năng muốn thực hiện.

Xử lý chức năng:

Chọn 1: Hiển thị toàn bộ danh sách hoặc một trang 3 khách.

Chọn 2: Nhập mã khách và thêm vào cuối danh sách.

Chọn 3: Nhập mã khách và vị trí để chèn khách ưu tiên.

Chọn 4: Nhập vị trí và hủy suất của khách tương ứng.

Chọn 5: Kết thúc chương trình.

Kiểm tra dữ liệu: Kiểm tra mã khách có đúng định dạng, có bị trùng không và vị trí nhập vào có hợp lệ hay không.

Thông báo kết quả: Nếu dữ liệu hợp lệ, cập nhật danh sách và in kết quả. Nếu dữ liệu sai, hiển thị thông báo lỗi.

Tiếp tục chương trình: Sau mỗi chức năng, quay lại menu chính. Chương trình tiếp tục cho đến khi người dùng chọn 5 để thoát.

## 3\. Sơ đồ con trỏ khi chèn, hủy

**Chèn đầu:**

\[X\] -> \[A\] -> \[B\] -> None  
head tail

Cập nhật X.next = head, sau đó head = X.

**Chèn giữa:**

\[A\] -> \[X\] -> \[B\] -> None

Cập nhật X.next = prev.next, prev.next = X.

**Chèn cuối:**

\[A\] -> \[B\] -> \[X\] -> None  
tail

Cập nhật tail.next = X, tail = X.

**Hủy cuối:**

\[A\] -> \[B\] -> None  
tail

Cập nhật prev.next = None, tail = prev.

## 4\. Số node đi qua và Big-O

| Phương thức | Số node đi qua | Big-O |
| --- | --- | --- |
| get(k) | Tối đa k node | O(n) |
| insert\_at(k) | k - 1 node | O(n) |
| remove\_at(k) | k - 1 node | O(n) |
| page(start) | Tối đa start + 2 node | O(n) |

## 5\. So với list Python

| Thao tác | Linked List | Python List |
| --- | --- | --- |
| Chèn đầu | O(1) | O(n) |
| Hủy đầu | O(1) | O(n) |
| Chèn giữa | O(n) | O(n) |
| Thêm cuối | O(1) nếu có tail | O(1) trung bình |