# Phân tích và thiết kế: quầy thuốc Long Châu

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1 | không | Danh sách thuốc,Đang lưu \<size>/\<capacity> ô, đã chép \<copies> lần | không có thuốc nào trong cửa hàng |
| 2 | str,int | Đã cộng thêm \<mã>: còn \<n> hộp | tên không hợp lệ,mã không hợp lệ |
| 3 | str | Vị trí \<i>: \<tên>, còn \<n> hộp (so sánh \<k> mã) | Không có thuốc này (so sánh \<k> mã) |
| 4 | str,int | Bán thuốc thành công | Không bán quá số hộp đang có |
| menu | str | chạy đc chức năng | chức năng không hợp lệ |

## 2\. Luồng chương trình

Gọi `make_shelf()` để tạo quầy thuốc mẫu.

Hiển thị menu gồm 5 chức năng.

Nhận lựa chọn từ người dùng.

Xử lý:

Chọn 1: duyệt `items()` và in danh sách.

Chọn 2: nhận thông tin thuốc, kiểm tra mã bằng `find()`, nếu có thì cộng số hộp, nếu chưa có thì gọi `append()`.

Chọn 3: tìm mã thuốc bằng `find()` và hiển thị kết quả.

Chọn 4: tìm thuốc, kiểm tra số lượng rồi cập nhật số hộp.

Chọn 5: kết thúc chương trình.

Nếu lựa chọn không hợp lệ, thông báo lỗi và quay lại menu.

Tiếp tục cho đến khi người dùng chọn thoát.

## 3\. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
| --- | --- | --- | --- |
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm n thuốc:

Trường hợp xấu nhất: O(n) lần chép

Trung bình mỗi lần thêm: O(1) (amortized)

Kết luận: Tổng số lần chép khi thêm n thuốc là O(n)), vì dung lượng tăng gấp đôi nên không phải chép lại toàn bộ mảng sau mỗi lần thêm

## 4\. Tìm theo mã và Big-O

| Thao tác | Big-O | Lý do |
| --- | --- | --- |
| append không đổi vùng | O(1) | Gán thuốc vào ô tiếp theo |
| append đổi vùng | O(n) | Tạo mảng mới và chép n phần tử |
| append trung bình | O(1) | Chi phí chép được phân bổ qua nhiều lần thêm |
| find | O(n) | Duyệt tuần tự và so sánh mã |
| items | O(n) | Duyệt các ô đang sử dụng và bỏ qua ô None |