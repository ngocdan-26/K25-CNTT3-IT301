# Phân tích lỗi: chồng phiếu xuất kho cài bằng chuỗi nút

## 1\. Chuỗi nút sau ba lần push; head sau lần pop đầu

Sau khi push lần lượt PX01, PX02, PX03, chuỗi nút là:  
head  
|  
v  
\[PX03 | next\] -> \[PX02 | next\] -> \[PX01 | None\]  
Do push() chèn nút mới vào đầu chuỗi nên PX03 nằm trên cùng.

Ở mã cũ, sau lần pop() đầu tiên, head vẫn trỏ tới nút PX03. Lý do là pop() chỉ đọc self.head.value rồi trả về, không cập nhật head. Vì vậy lần pop() tiếp theo vẫn đọc PX03.

## 2\. Sửa pop; thứ tự các dòng

Thứ tự đúng:  
value = self.head.value  
self.head = self.head.next  
self.\_size -= 1  
return value  
Phải đọc và lưu giá trị trước khi chuyển head, vì sau khi chuyển, self.head đã là nút kế tiếp. Nếu chuyển head trước rồi mới đọc self.head.value, chương trình sẽ trả về phiếu kế tiếp (hoặc gặp lỗi nếu không còn nút), làm mất phiếu vừa lấy khỏi chồng mà không trả đúng mã phiếu.

## 3\. Nút PX03 cũ sau khi sửa

Sau khi lưu giá trị PX03 và gán self.head = self.head.next, nút PX03 cũ không còn được SlipStack tham chiếu đến. Nếu không còn tham chiếu nào khác tới nút đó, Python sẽ tự thu hồi bộ nhớ của đối tượng khi phù hợp (thông qua cơ chế quản lý bộ nhớ và garbage collection). Không cần tự giải phóng nút.

## 4\. peek trả None

Đặc tả yêu cầu peek() trên chồng rỗng phải ném IndexError("ngăn xếp rỗng"). Trả None là sai vì None có thể bị hiểu nhầm là một giá trị phiếu hợp lệ hoặc làm chương trình bỏ qua lỗi chồng đã hết.

## 5\. Big-O; vì sao cần \_size

| Thao tác | Độ phức tạp | Giải thích |
| --- | --- | --- |
| push() | O(1) | Tạo nút mới và nối vào đầu chuỗi |
| pop() | O(1) | Đọc nút đầu, chuyển head, giảm bộ đếm |
| peek() | O(1) | Đọc giá trị tại head |
| size() | O(1) | Trả về trực tiếp \_size |

## 6\. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
| --- | --- | --- |
| Chồng có 1 phiếu: push("PX01"), rồi pop() | Trả về PX01; chồng rỗng; size() bằng 0 | Đạt |
| pop() trên chồng rỗng | Ném IndexError("ngăn xếp rỗng") | Đạt |
| Push sau khi pop hết: push PX01, pop, push PX02 | peek() trả PX02; size() bằng 1 | Đạt |
| peek() hai lần liên tiếp trên chồng có PX01 | Cả hai lần đều trả PX01; kích thước không đổi | Đạt |

## 7\. So sánh SlipStack và ArrayStack

| Tiêu chí | SlipStack (chuỗi nút, đỉnh ở head) | ArrayStack (Python list, đỉnh ở cuối) |
| --- | --- | --- |
| push() | O(1) | O(1) khấu hao; đôi khi O(n) khi list phải cấp phát lại |
| pop() | O(1) | O(1) |
| peek() | O(1) | O(1) |
| size() | O(1) nếu có bộ đếm | O(1) nhờ len(list) |
| Bộ nhớ thêm | Mỗi nút cần thêm tham chiếu next; các nút được cấp phát riêng | Không cần đối tượng Node hay tham chiếu next; list có thể giữ dung lượng dự phòng |
| Đặc điểm | Không cần dịch chuyển phần tử; có chi phí bộ nhớ cho từng nút | Truy cập cuối nhanh, cấu trúc gọn hơn nhưng có thể cấp phát lại mảng |