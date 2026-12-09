# Phân tích và thiết kế: thẻ thành viên Highlands

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1 | None | Điểm: \<p> - Hạng: \<hạng> | Lịch sử rỗng, một hóa đơn |
| 2 | float | Đã thêm hóa đơn \<tiền>. Điểm mới: \<p> | nhập số tiền kh hợp lệ |
| 3 | float | Có \<k> hóa đơn từ \<ngưỡng> trở lên | nhập ngưỡng kh hợp lệ |
| 4 | None | Hóa đơn lớn nhất: \<tiền> | Lịch sử rỗng |
| Menu | str | Menu | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2\. Luồng chương trình

B1:Chạy code và hiển thị menu  
B2: chọn chức năng  
2.1 chọn chức năng 1  
\+ hiển thị lịch sử tiền và điểm  
\+ nếu lịch sử rỗng hiển thị chưa có đơn nào  
2.2 chọn chức năng 2  
\+ nhập số tiền và thêm vào cuối lịch sử  
\+ nếu nhập sai số tiền hiển thị số tiền không hợp lệ  
\+ hiển thị Đã thêm hóa đơn \<tiền>. Điểm mới: \<p>  
2.3 chọn chức năng 3  
\+ nhập ngưỡng tiền cần để xác định số đơn cần tìm  
\+ nếu nhập ngưỡng tiền không hợp lệ thông báo  
\+ đếm hóa đơn rồi in Có hóa đơn từ \<ngưỡng> trở lên  
2.4 chọn chức năng 4  
\+ In Hóa đơn lớn nhất: \<tiền>`, không dùng` max()  
2.5 chọn chức năng 5  
\+ In Cảm ơn quý khách. Hẹn gặp lại!  
\+ dừng chương trình  
2.6 chọn chức năng không hợp lệ  
\+ in lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5  
\+ hiển thị lại menu

## 3\. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
| --- | --- | --- | --- |
| total\_points | Danh sách rỗng trả về 0 | Lấy điểm phần tử đầu (\`bills\[0\] // 10000\`) cộng với kết quả gọi hàm trên \`bills\[1:\]\` | Mỗi lần gọi loại bỏ một phần tử, cuối cùng danh sách rỗng |
| count\_big | Danh sách rỗng trả về 0 | Kiểm tra phần tử đầu có lớn hơn hoặc bằng ngưỡng không, cộng \`1\` nếu đúng rồi gọi đệ quy với phần còn lại | Mỗi lần gọi giảm một phần tử, cuối cùng danh sách rỗng |
| largest | Danh sách rỗng trả về None; một phần tử trả về chính nó | Tìm giá trị lớn nhất của phần còn lại, so sánh với phần tử đầu và trả về giá trị lớn hơn | Mỗi lần gọi giảm một phần tử, cuối cùng còn một phần tử hoặc danh sách rỗng |

Chuỗi lời gọi của total\_points(\[45000, 120000, 59000\]):

total\_points(\[45000, 120000, 59000\])  
\= 4 + total\_points(\[120000, 59000\])  
\= 4 + 12 + total\_points(\[59000\])  
\= 4 + 12 + 5 + total\_points(\[\])  
\= 4 + 12 + 5 + 0  
\= 21 điểm

## 4\. Hội viên có 5.000 hóa đơn

Nếu một hội viên có 5.000 hóa đơn, các hàm đệ quy có thể gặp lỗi:

RecursionError: maximum recursion depth exceeded

**Nguyên nhân:**

*   Mỗi lần gọi hàm đệ quy tạo thêm một mức gọi hàm.
*   Python có giới hạn độ sâu đệ quy mặc định khoảng 1.000 mức.
*   Với 5.000 hóa đơn, số lần gọi hàm có thể vượt quá giới hạn.
*   Việc sử dụng bills\[1:\] còn tạo danh sách mới ở mỗi lần gọi, làm tăng bộ nhớ sử dụng.

**Cách khắc phục:**

Trong bài thực hành, sử dụng đệ quy để hiểu cách xử lý danh sách.

Trong ứng dụng thực tế, nên sử dụng vòng lặp hoặc phương pháp xử lý dữ liệu phù hợp để tránh giới hạn độ sâu đệ quy và giảm chi phí bộ nhớ.