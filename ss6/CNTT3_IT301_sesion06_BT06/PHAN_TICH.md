# Phân tích lỗi: chèn điểm dừng vào lộ trình

## 1\. Chạy tay chèn "Chợ Lớn" (mã hiện tại)

| Vòng (j) | Lệnh gán | \_data sau vòng |
| --- | --- | --- |
| 1 | 'Đón khách', 'Bến Thành', 'Bến Thành', None\] | \_data\[2\] = \_data\[1\] |
| 2 | \['Đón khách', 'Bến Thành', 'Bến Thành', 'Bến Thành'\] | `_data[3] = _data[2]` |

Vòng làm mất "Sân bay":

Nguyên nhân là vòng dịch đi từ đầu đến cuối, khiến phần tử chưa được dịch bị ghi đè.

## 2\. Vòng dịch đúng chiều; chạy tay lại

Phải dịch từ cuối về đầu:

for j in range(self.\_size, index, -1):

    self.\_data\[j\] = self.\_data\[j - 1\]

    self.moves += 1

Chạy tay với index = 1:

| Vòng (j) | Lệnh gán | \_data sau vòng |
| --- | --- | --- |
| 1 (j=3) | \_data\[3\] = \_data\[2\] | \['Đón khách', 'Bến Thành', 'Sân bay', 'Sân bay'\] |
| 2 (j=2) | \_data\[2\] = \_data\[1\] | \['Đón khách', 'Bến Thành', 'Bến Thành', 'Sân bay'\] |

Số tham chiếu đã dịch: **2 lần**.

## 3\. Vì sao lần chèn thứ hai báo IndexError

Sau lần chèn đầu tiên, mã cũ có trạng thái:

\_capacity = 4

\_size = 4

Vùng lưu trữ có 4 ô và cả 4 ô đều đã được sử dụng.

Lần chèn thứ hai gọi:

route.insert(-1, "Quận 3")

Mã cũ không chuẩn hóa chỉ số âm và cũng không gọi \_resize() khi mảng đầy.

Vòng lặp tiếp tục dịch phần tử đến \_data\[4\], trong khi danh sách chỉ có các chỉ số từ 0 đến 3.

Do đó Python phát sinh:

IndexError: list assignment index out of range

Cách khắc phục: kiểm tra \_size == \_capacity và mở rộng mảng trước khi dịch phần tử.

## 4\. Chỉ số âm

Mã hiện tại chỉ xử lý trường hợp index > self.\_size, không xử lý chỉ số âm.

Theo đặc tả:

index = -1: chèn trước điểm cuối, tương đương len(route) - 1.

index = -99: nhỏ hơn -len(route), nên chèn vào đầu.

Công thức chuẩn hóa:

if index \< 0:

    index = max(0, index + self.\_size)

else:

    index = min(index, self.\_size)

## 5\. Số tham chiếu phải dịch; Big-O

| Chèn vào | Số tham chiếu dịch |
| --- | --- |
| 0 | 6 |
| 2 | 4 |
| len | 0 |

## 6\. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
| --- | --- | --- |
| Lộ trình rỗng, chèn (0, "A") | \['A'\] | Đạt |
| Mảng đầy, chèn (1, "X") vào \['A', 'B'\] | \['A', 'X', 'B'\] | Đạt |
| Chỉ số âm, chèn (-1, "X") vào \['A', 'B', 'C'\] | \['A', 'B', 'X', 'C'\] | Đạt |
| Chỉ số vượt, chèn (99, "X") vào \['A', 'B'\] | \['A', 'B', 'X'\] | Đạt |