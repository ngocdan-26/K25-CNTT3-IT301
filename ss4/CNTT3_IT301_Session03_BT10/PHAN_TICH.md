# Phân tích và thiết kế: định dạng số tiền trên biên lai

## 1\. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| --- | --- | --- | --- |
| `format_money` | int | Chuỗi có dấu chấm phân cách hàng nghìn | số rất lớn vẫn định dạng đúng |
| `receipt_line` | int | Chuỗi biên lai có tên và số tiền | tên không hợp lệ |

## 2\. Ba câu hỏi kiểm tra cho format\_money

## 3\. Chạy tay format\_money(1005000)

| Lời gọi | amount | Phần đầu | Ba chữ số cuối | Trả về |
| --- | --- | --- | --- | --- |
| 1 | 1005000 | 1005 | 000 | 1.005.000 |
| 2 | 1005 | 1 | 005 | 1.005 |
| 3 | 1 | \- | \- | 1 |

Bước làm cách viết nhanh ra 1.5.0:

Lập trình viên lấy phần đầu và phần dư nhưng không bổ sung các số 0 ở đầu nhóm cuối

## 4\. Xử lý số âm ở đâu

Nên xử lý số âm trước khi thực hiện đệ quy:

*   Nếu amount \< 0, gọi đệ quy với -amount
*   Thêm dấu - vào đầu kết quả
*   Nếu amount >= 0, tiếp tục định dạng bình thường

Cách này giúp không phải xử lý dấu âm trong từng nhóm ba chữ số và tránh dấu chấm xuất hiện sai vị trí

## 5\. Số lời gọi với số có d chữ số

Mỗi lần đệ quy chia số tiền cho 1000, tức là bỏ đi tối đa ba chữ số

Với số có d chữ số, số lời gọi là:

ceil(d / 3)

## 6\. Độ phức tạp

Gọi:

n là giá trị tuyệt đối của số tiền

d là số chữ số của số tiền

Độ phức tạp thời gian theo số chữ số:

O(d)

Độ phức tạp theo giá trị số tiền:

O(log n)

Hai cách ghi đều đúng vì số chữ số của một số nguyên tỷ lệ với logarit của giá trị số đó

## 7\. So sánh cách chia 1000 và cách xử lý chuỗi

Cách khác là dùng str(amount) rồi chèn dấu chấm từ phải sang trái.

**Ưu điểm:**

Dễ hiểu và dễ xử lý từng nhóm ba chữ số.

Không cần phép chia và phép lấy dư.

**Nhược điểm:**

Phải xử lý riêng số âm và vị trí dấu chấm.

Nếu sử dụng vòng lặp thì không đáp ứng yêu cầu đệ quy của bài tập.

## 8\. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
| --- | --- | --- |
| 0 | "0" | "0" |
| 950 | "950" | "950" |
| 1000 | "1.000" | "1.000" |
| 1005 | "1.005" | "1.005" |
| 45000 | "45.000" | "45.000" |
| 1234567 | "1.234.567" | "1.234.567" |