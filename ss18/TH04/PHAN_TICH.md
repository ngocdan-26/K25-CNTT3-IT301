# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1\. Xem thứ tự lên máy bay | Không có | In danh sách khách theo thứ tự ưu tiên | Nếu danh sách rỗng: `Không còn khách chờ`. Không làm thay đổi danh sách |
| 2\. Check-in | str | Đã check-in \<mã> | Mã vé phải có dạng VJ và 4 chữ số; Hành khách đã check-in: \<mã>;  Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường;  Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F;  Ghế \<ghế> đã có người |
| 3\. Mời khách lên máy bay | int | \<mã>, \<mã> | Số khách phải từ 1 đến \<n> |
| 4\. Thoát | Không có | Kết thúc chương trình | Không có |

## 2\. Luồng chương trình

### Chức năng 1: Xem thứ tự lên máy bay

*   Nhận danh sách hành khách đang chờ.
*   Nếu danh sách rỗng, in `Không còn khách chờ`.
*   Nếu có khách, duyệt danh sách từ đầu đến cuối.
*   In số thứ tự, mã vé, nhóm và ghế.
*   Không thay đổi danh sách.

### Chức năng 2: Check-in hành khách

*   Nhập mã vé, nhóm và ghế.
*   Chuẩn hóa dữ liệu:
*   Mã vé chuyển thành chữ in hoa.
*   Nhóm chuyển về tên chuẩn.
*   Ghế chuyển thành chữ in hoa.
*   Kiểm tra định dạng mã vé.
*   Kiểm tra mã vé đã tồn tại hay chưa.
*   Kiểm tra nhóm hành khách có hợp lệ không.
*   Kiểm tra định dạng ghế.
*   Kiểm tra ghế đã có người hay chưa.
*   Nếu có lỗi, trả về thông báo lỗi tương ứng và không thêm khách.
*   Nếu hợp lệ, thêm khách vào danh sách.
*   Sử dụng Insertion sort để sắp xếp lại danh sách.

### Chức năng 3: Mời khách lên máy bay

*   Nhập số lượng khách k.
*   Kiểm tra k có phải số nguyên hay không.
*   Kiểm tra k nằm trong khoảng từ 1 đến số khách đang chờ.
*   Nếu không hợp lệ, thông báo lỗi và giữ nguyên danh sách.
*   Nếu hợp lệ, lấy k khách đầu danh sách.
*   Xóa những khách đã được mời khỏi danh sách chờ.
*   In danh sách mã vé đã được mời.

### Chức năng 4: Thoát

*   Người dùng chọn chức năng 4.
*   Kết thúc vòng lặp menu.
*   Kết thúc chương trình.

## 3\. Khóa so sánh ba tiêu chí

Sử dụng ba tiêu chí để xác định thứ tự lên máy bay:

*   **Nhóm hành khách:** Hỗ trợ đặc biệt trước, SkyBoss thứ hai, Thường cuối cùng.
*   **Hàng ghế:** Trong cùng nhóm, hàng có số lớn hơn được lên trước.
*   **Chữ ghế:** Nếu cùng nhóm và cùng hàng, chữ ghế theo thứ tự A đến F.

Quy đổi nhóm thành số ưu tiên:

| Nhóm | Giá trị ưu tiên |
| --- | --- |
| Hỗ trợ đặc biệt | 0 |
| SkyBoss | 1 |
| Thường | 2 |

Khóa so sánh của một hành khách:

(mức\_ưu\_tiên, -số\_hàng, chữ\_ghế)

## 4\. Insertion sort: giải thuật, lưu đồ, chạy tay

### 4.1. Giải thuật Insertion sort

Ý tưởng:

*   Coi phần tử đầu tiên đã được sắp xếp.
*   Lấy từng hành khách tiếp theo làm phần tử cần chèn.
*   So sánh khóa của hành khách đó với các hành khách đứng trước.
*   Dịch chuyển những hành khách có khóa lớn hơn sang phải.
*   Chèn hành khách vào đúng vị trí.
*   Lặp lại đến hết danh sách.

### 4.2. Lưu đồ

```
       Bắt đầu
           |
           v
       i = 1
           |
           v
       i < n ?
       /     \
     Sai     Đúng
      |        |
      v        v
     Kết     key = a[i]
     thúc    j = i - 1
               |
               v
       j >= 0 và key < a[j] ?
           /          \
         Đúng          Sai
          |              |
          v              |
    a[j+1] = a[j]        |
    j = j - 1            |
          |              |
          +---- quay lại |
                         v
                  a[j+1] = key
                         |
                         v
                       i = i + 1
                         |
                         +---- quay lại i < n
```

### 4.3. Chạy tay trên 6 khách mẫu

Danh sách ban đầu:

| Mã vé | Nhóm | Ghế |
| --- | --- | --- |
| VJ1001 | Thường | 12C |
| VJ1002 | SkyBoss | 2A |
| VJ1003 | Thường | 31F |
| VJ1004 | Hỗ trợ đặc biệt | 18B |
| VJ1005 | Thường | 31A |
| VJ1006 | SkyBoss | 1C |

### 4.4. Độ phức tạp

| Trường hợp | Độ phức tạp | Giải thích |
| --- | --- | --- |
| Tốt nhất | O(n) | Danh sách gần như đã được sắp xếp |
| Trung bình | O(n²) | Phải so sánh và dịch chuyển nhiều phần tử |
| Xấu nhất | O(n²) | Danh sách ngược thứ tự cần sắp xếp |
| Bộ nhớ phụ | O(1) | Sắp xếp trực tiếp trên danh sách |