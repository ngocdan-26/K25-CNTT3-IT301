# Phân tích và thiết kế: sơ đồ ghế CGV

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1\. Xem sơ đồ ghế | kh | Hiển thị sơ đồ ghế và Còn trống 44/50 ghế | Không có bẫy riêng |
| 2\. Đặt ghế | Mstr | Đã đặt ghế C5. | Ghế không hợp lệ; ghế ngoài phòng chiếu; ghế đã có người đặt |
| 3\. Hủy ghế | str | Đã hủy ghế C5. | Ghế không hợp lệ; ghế ngoài phòng chiếu; ghế chưa được đặt |
| 4\. Tìm ghế ngồi cùng nhau | int | Gợi ý: C1 đến C4 (tùy vị trí ghế trống) | Số người phải là số nguyên từ 1 đến 10; không còn đủ ghế liền nhau |
| 5\. Thoát | str | Đã đóng quầy. Chúc sức khỏe! | Không có bẫy riêng |
| Nhập sai chức năng | str | Không có | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2\. Luồng chương trình

Tạo phòng chiếu bằng make\_sample\_hall().

Hiển thị menu gồm 5 chức năng.

Nhập lựa chọn:

*   **Xem sơ đồ:** gọi render, tính số ghế trống bằng free\_count, in tổng số ghế.
*   **Đặt ghế:** nhập tên ghế, gọi book, in kết quả hoặc thông báo lỗi.
*    **Hủy ghế:** nhập tên ghế, gọi cancel, in kết quả hoặc thông báo lỗi.
*    **Tìm ghế cùng nhau:** nhập số người, gọi find\_block; in khối ghế đầu tiên tìm được hoặc thông báo không đủ ghế.
*    **Thoát:** in Đã đóng quầy. Chúc sức khỏe! và kết thúc chương trình.

Nếu lựa chọn không hợp lệ, in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

Sau mỗi thao tác, quay lại menu chính. Lỗi dữ liệu không làm chương trình dừng.

## 3\. Sơ đồ tham chiếu; kiểm chứng bằng is

Sơ đồ tham chiếu:

```
Cách tạo sai:

hall ──┬──> Hàng chung: [".", ".", "."]
       └──> Hàng chung: [".", ".", "."]


Cách tạo đúng:

hall ──┬──> Hàng 0: [".", ".", "."]
       └──> Hàng 1: [".", ".", "."]
```

Kết luận: phải tạo từng hàng riêng bằng list comprehension để việc đặt hoặc hủy ghế ở một hàng không ảnh hưởng hàng khác.

## 4\. Công thức chỉ số và Big-O

| Thao tác | Big-O theo R, C | Lý do |
| --- | --- | --- |
| make\_hall | O(R × C) | Tạo R hàng, mỗi hàng có C ô |
| parse\_seat | O(1) | Chuyển tên ghế thành hai chỉ số, không duyệt sơ đồ |
| book | O(1) | Kiểm tra và cập nhật trực tiếp một ô |
| cancel | O(1) | Kiểm tra và cập nhật trực tiếp một ô |
| free\_count | O(R × C) | Duyệt toàn bộ các ô để đếm ghế trống |
| find\_block | O(R × C) | Mỗi hàng duyệt tối đa C ghế để tìm khối liên tiếp |
| Truy cập hall\[i\]\[j\] | O(1) | Truy cập trực tiếp theo hai chỉ số |