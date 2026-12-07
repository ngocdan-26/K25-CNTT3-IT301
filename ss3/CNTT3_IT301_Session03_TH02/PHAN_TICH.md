# Phân tích và thiết kế: kho sách Fahasa

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1\. Xem kho sách | Không cần nhập | Tổng: \<a> đầu sách, \<b> cuốn, trị giá \<c> | kho chưa có sách |
| 2\. Nhập sách | str,int | Mã đã có, mã mới | nhập không hợp lệ |
| 3\. Bán sách | str,int | Trừ số lượng tồn kho và in số cuốn còn lại. | Mã không tồn tại  ,Bán quá tồn  ,Số lượng không hợp lệ |
| 4\. Top 3 sách tồn nhiều nhất | Không cần nhập | In tối đa 3 sách có số lượng tồn lớn nhất theo thứ tự giảm dần | Không làm thay đổi thứ tự danh sách kho |
| Menu | str | menu | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5 |

## 2\. Luồng chương trình

B1: chạy hiển thị menu  
B2: chọn chức năng 1  
\- Duyệt danh sách books, in thông tin từng đầu sách và tính tổng số đầu sách, tổng số cuốn, tổng giá trị tồn kho.  
B3: chọn chức năng 2  
\- Nhập mã sách, kiểm tra mã đã tồn tại hay chưa. Nếu có thì cộng dồn số lượng tồn. Nếu chưa có thì nhập tên, giá bán, số lượng và gọi add\_book(). Nếu dữ liệu sai, in thông báo lỗi và giữ nguyên kho.  
B4: chọn chức năng 3  
\- Nhập mã sách và số lượng bán, gọi sell\_book() để tìm sách và cập nhật số lượng tồn. Nếu mã không tồn tại, số lượng sai hoặc bán vượt tồn thì in thông báo lỗi.  
B5: chọn chức năng 4  
\- Gọi top\_books() để tìm 3 sách có số lượng tồn lớn nhất. Nếu số lượng bằng nhau thì giữ thứ tự ban đầu. Không làm thay đổi danh sách kho.  
B6: chọn chức năng 5  
\- in lời chào và kết thúc vòng lặp.  
\- nếu chọn chức năng sai in lỗi rồi in lại menu

## 3\. Top 3 và thứ tự của kho; bộ nhớ phụ

*   Không được sắp xếp trực tiếp danh sách books bằng books.sort() vì sẽ làm thay đổi thứ tự các đầu sách trong kho ban đầu. Điều này vi phạm yêu cầu giữ nguyên thứ tự kho sau khi xem Top 3.
*   cách của bạn tốn thêm **O(1)** bộ nhớ phụ theo n

## 4\. Big-O

| Chức năng | Big-O thời gian | Lý do |
| --- | --- | --- |
| 1\. Xem kho sách | O(n) | Duyệt toàn bộ danh sách để in thông tin và tính tổng số sách, số cuốn, giá trị tồn kho. |
| 2\. Nhập sách | O(n) | Cần tìm mã sách trong danh sách. Nếu mã mới thì thêm vào cuối danh sách. |
| 3\. Bán sách | O(n) | Cần tìm mã sách trong danh sách trước khi cập nhật số lượng tồn. |
| 4\. Top 3 sách tồn nhiều nhất | O(n) | Duyệt một lần danh sách và duy trì tối đa 3 sách có số lượng tồn lớn nhất. |