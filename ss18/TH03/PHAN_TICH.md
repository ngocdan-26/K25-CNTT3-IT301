# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| xem xuất chiếu | str | hiện danh sách sắp xếp theo lựa chọn, Cuối danh sách in`(xếp xong sau <k> lượt)` | Suất 0 ghế in`Hết vé` |
| Thêm suất | str,int | Đã thêm suất\<mã> | Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59; Mã suất trống hoặc đã có:\<mã>; Tên phim không được để trống; Số ghế phải là số nguyên từ 0 đến 200 |
| Đặt vé | str,int | Trừ số ghế trống sau khi đặt vé thành công | Số vé phải từ 1 đến 10; Suất\<mã> chỉ còn \<k> ghế; Không có suất \<mã> |
| Thoát | Không có | Bạn thoát chương trình thành công | không có |

## 2\. Luồng chương trình (cả menu phụ)

### Chức năng 1: Xem suất chiếu

*   Hiển thị menu phụ:

1.  Theo giờ chiếu.
2.  Theo ghế trống.

*   Nhập lựa chọn cách xếp.
*   Nếu nhập sai, in thông báo lỗi và quay lại menu chính.
*   Nếu chọn 1, sắp xếp theo giờ tăng dần, cùng giờ thì theo mã suất tăng dần.
*   Nếu chọn 2, sắp xếp theo số ghế trống giảm dần, cùng số ghế thì theo mã suất tăng dần.
*   Sử dụng Bubble sort có cờ dừng sớm.
*   In danh sách suất chiếu.
*   Suất có 0 ghế trống thì in Hết vé.
*   In số lượt đã chạy.
*   Không thay đổi danh sách gốc.

### Chức năng 2: Thêm suất chiếu

*   Nhập mã suất, tên phim, giờ chiếu và số ghế trống.
*   Chuẩn hóa mã suất thành chữ in hoa.
*   Kiểm tra mã suất không được để trống và không bị trùng.
*   Kiểm tra tên phim không được để trống.
*   Kiểm tra định dạng giờ chiếu.
*   Kiểm tra số ghế trống từ 0 đến 200.
*   Nếu có lỗi, thông báo và không thêm suất.
*   Nếu hợp lệ, thêm suất vào danh sách.
*   In thông báo thêm thành công.

### Chức năng 3: Đặt vé

*   Nhập mã suất và số vé cần đặt.
*   Chuẩn hóa mã suất thành chữ in hoa.
*   Tìm suất chiếu theo mã.
*   Nếu không tìm thấy, báo Không có suất <mã>.
*   Kiểm tra số vé phải từ 1 đến 10.
*   Kiểm tra số ghế trống có đủ hay không.
*   Nếu không đủ ghế, báo số ghế hiện còn.
*   Nếu hợp lệ, trừ số ghế trống tương ứng.
*   Không thay đổi số ghế khi đặt vé thất bại.

### Chức năng 4: Thoát

*   Người dùng chọn 4.
*   Kết thúc vòng lặp menu.
*   Kết thúc chương trình.

## 3\. Hàm so sánh cho hai cách xếp

### Cách 1: Xếp theo giờ chiếu

*   Ưu tiên giờ chiếu sớm hơn.
*   Nếu hai suất có cùng giờ thì mã suất theo thứ tự chữ cái tăng dần.
*   Khóa so sánh:
*   (giờ_chiếu, mã_suất)

### Cách 2: Xếp theo ghế trống

*   Ưu tiên suất có nhiều ghế trống hơn.
*   Nếu hai suất có cùng số ghế trống thì mã suất theo thứ tự chữ cái tăng dần.
*   Khóa so sánh:
*   (-số_ghế_trống, mã_suất)
*   Dấu âm giúp số ghế lớn hơn được xếp trước khi so sánh tăng dần.

## 4\. Bubble sort có cờ: giải thuật, lưu đồ, chạy ta

### 4.1. Ý tưởng thuật toán

Bubble sort so sánh từng cặp phần tử liền kề.

Nếu hai suất sai thứ tự thì đổi chỗ.

Sau mỗi lượt, phần tử lớn nhất hoặc nhỏ nhất được đưa về đúng vị trí.

Sử dụng biến swapped để kiểm tra có xảy ra đổi chỗ hay không.

Nếu một lượt không có lần đổi chỗ nào thì dừng sớm.

### 4.2. Lưu đồ

          Bắt đầu
              |
              v
       n = độ dài danh sách
       so_luot = 0
       i = 0
              |
              v
          i < n - 1 ?
          /        \
       Sai          Đúng
        |             |
        v             v
      Kết thúc    swapped = False
                  so_luot += 1
                  j = 0
                       |
                       v
                  j < n-i-1 ?
                  /        \
               Sai          Đúng
                |              |
                |              v
                |       Hai suất sai thứ tự?
                |          /       \
                |        Đúng       Sai
                |         |           |
                |         v           |
                |      Đổi chỗ        |
                |      swapped=True   |
                |         |           |
                |         +-----+-----+
                |               |
                |            j = j+1
                |               |
                |          quay lại
                |               |
                v               |
          swapped == False? <---+
             /       \
           Đúng       Sai
            |          |
            v          v
          Kết thúc   i = i+1
                        |
                        +---- quay lại


### 4.3. Chạy tay xếp theo giờ trên 5 suất mẫu

Danh sách ban đầu theo thứ tự nhập:

| Mã | Giờ |
| --- | --- |
| S1 | 19:30 |
| S2 | 09:15 |
| S3 | 14:00 |
| S4 | 10:45 |
| S5 | 21:50 |

### 4.4. Bảng tổng hợp các lượt

| Lượt | Danh sách sau lượt chạy | Cờ swapped |
| --- | --- | --- |
| Ban đầu | S1, S2, S3, S4, S5 | \- |
| 1 | S2, S3, S4, S1, S5 | True |
| 2 | S2, S4, S3, S1, S5 | True |
| 3 | S2, S4, S3, S1, S5 | False |

### 4.5. Độ phức tạp thuật toán

| Trường hợp | Độ phức tạp | Giải thích |
| --- | --- | --- |
| Tốt nhất | O(n) | Danh sách đã có thứ tự, chỉ cần 1 lượt kiểm tra. |
| Trung bình | O(n²) | Cần nhiều lượt so sánh và đổi chỗ. |
| Xấu nhất | O(n²) | Danh sách ngược thứ tự cần nhiều lần đổi chỗ. |
| Bộ nhớ phụ | O(1) | Bubble sort sử dụng một số biến phụ. |