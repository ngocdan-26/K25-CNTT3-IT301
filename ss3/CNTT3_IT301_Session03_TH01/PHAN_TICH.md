# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1 | Trống | tất cả đơn và tổng tiền | Không có đơn hàng |
| 2 | string,float | Đã thêm đơn \<mã>. Hiện có \<n> đơn | đơn hàng không hợp |
| 3 | string | đơn đã tìm được | Không tìm thấy đơn \<mã> |
| 4 | srting | Quận \<tên> có \<k> đơn | quận không hợp |
| Menu | string | menu | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5 |

## 2\. Luồng chương trình

B1: chạy hiển thị menu  
B2: chọn chức năng 1  
\- duyệt danh sách, in thông tin từng đơn và tính tổng tiền thu hộ.  
B3: chọn chức năng 2  
\- nhận thông tin đơn mới, gọi add\_order(). Nếu dữ liệu sai, bắt ValueError và in lỗi.  
B4: chọn chức năng 3  
\- chuẩn hóa mã đơn, gọi find\_order() để tìm kiếm và đếm số lần so sánh.  
B5: chọn chức năng 4  
\- nhận tên quận, gọi count\_by\_district() và in số đơn.  
B6: chọn chức năng 5  
\- in lời chào và kết thúc vòng lặp.  
\- nếu chọn chức năng sai in lỗi rồi in lại menu

## 3\. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
| --- | --- | --- |
| Mã ở đầu | 1 lần | 1 lần |
| Mã ở cuối | 5 lần | n lần |
| Mã không có | 5 lần | n lần |

## 4\. Big-Ov

| **Chức năng** | **Big-O thời gian** | **Lý do** |
| --- | --- | --- |
| 1\. Xem danh sách và tổng tiền | O(n) | Duyệt toàn bộ n đơn để in và tính tổng |
| 2\. Thêm đơn | O(n) | Kiểm tra mã trùng phải duyệt danh sách; thêm cuối danh sách là O(1) trung bình |
| 3\. Tra cứu đơn | O(n) | Tìm kiếm tuyến tính, trường hợp xấu nhất phải so sánh n mã |
| 4\. Đếm đơn theo quận | O(n) | Duyệt toàn bộ danh sách để đếm các đơn thuộc quận cần tìm |