# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1\. Nhập tiền gửi và lãi suất | int,float | Lưu thông tin và in số tiền, lãi suất đã nhập | Lỗi: ... khi tiền hoặc lãi suất không hợp lệ |
| 2\. Số dư sau n tháng | int | Sau n tháng: ...đ | Chưa nhập dữ liệu: Chưa nhập tiền gửi và lãi suất (chức năng 1).; dữ liệu sai: Lỗi: ... |
| 3\. Số tháng để đạt mục tiêu | int | Cần k tháng để đạt ...đ. | Mục tiêu đã đạt: 0 tháng; lãi tháng bằng 0 |
| 4\. Bảng số dư cuối mỗi năm | int | Mỗi năm in Năm i: ...đ | Chưa nhập dữ liệu hoặc dữ liệu sai: thông báo tương ứng |
| 5\. Thoát | int | In lời chào tạm biệt và kết thúc chương trình | Không có |

## 2\. Luồng chương trình

1 Khởi tạo tiền gửi và lãi suất ở trạng thái chưa nhập.

2\. Hiển thị menu gồm 5 chức năng.

3\. Nhận lựa chọn của người dùng.

4\. Xử lý theo lựa chọn:

*   Chức năng 1: Nhập tiền gửi và lãi suất, kiểm tra dữ liệu, lưu khi hợp lệ.
*   Chức năng 2: Kiểm tra dữ liệu đã nhập, nhận số tháng và tính số dư.
*   Chức năng 3: Kiểm tra dữ liệu đã nhập, nhận mục tiêu và tính số tháng cần thiết.
*   Chức năng 4: Kiểm tra dữ liệu đã nhập, nhận số năm và in bảng số dư cuối mỗi năm.
*   Chức năng 5: Kết thúc chương trình.

5\. Lựa chọn khác: In thông báo lỗi.

6\. Nếu xảy ra lỗi nhập liệu, in `Lỗi: <thông báo>` và quay lại menu.

7\. Lặp lại cho đến khi người dùng chọn chức năng 5.

## 3\. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
| --- | --- | --- | --- |
| balance\_after | Số tháng còn lại bằng 0, trả về số dư hiện tại. | Tính lãi tháng, cộng vào số dư rồi gọi lại hàm với số tháng giảm 1. | Số tháng giảm dần về 0. |
| months\_to\_reach | Số dư hiện tại đã đạt mục tiêu, trả về 0. Lãi tháng bằng 0, báo không bao giờ đạt. Đã kiểm tra đủ 600 tháng mà chưa đạt, báo vượt giới hạn | Tính lãi tháng, cập nhật số dư rồi gọi lại với số tháng đã tăng 1. | Mục tiêu đạt được, số dư không tăng hoặc số tháng đạt giới hạn 600 |
| yearly\_table | Số năm còn lại bằng 0, kết thúc. | Tính số dư sau 12 tháng, lưu kết quả của năm hiện tại rồi gọi lại với số năm giảm 1. | Số năm giảm dần về 0. |

## 4\. Độ sâu đệ quy và giới hạn 600 tháng

Hàm `months_to_reach` chỉ được phép tính tối đa 600 tháng.

*   Trường hợp mục tiêu đã đạt: không cần đệ quy thêm.
*   Trường hợp lãi tháng bằng 0: kết thúc ngay, không gọi lại vô hạn.
*   Trường hợp cần hơn 600 tháng: dừng tại giới hạn và trả thông báo tương ứng.
*   Trường hợp đạt mục tiêu trong giới hạn: mỗi lần gọi tương ứng một tháng.

Độ sâu tối đa khoảng 601 tầng gọi (bao gồm lời gọi ban đầu và trường hợp kiểm tra tháng thứ 600).

Python thường có giới hạn đệ quy mặc định khoảng 1000 tầng. Giới hạn 600 tháng giúp giữ độ sâu thấp hơn giới hạn này, tránh lỗi `RecursionError` trong điều kiện chạy thông thường.

Hàm `yearly_table` chỉ cần tối đa 50 tầng đệ quy. Mỗi tầng tính thêm 12 tháng bằng `balance_after`