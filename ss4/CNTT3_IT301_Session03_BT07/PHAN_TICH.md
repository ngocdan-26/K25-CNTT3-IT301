# Phân tích lỗi: số dư tiết kiệm online

## 1\. Chạy tay balance\_after(10000000, 6, 3)

| Tầng (years) | Giá trị trả về | Lãi được tính trên |
| --- | --- | --- |
| 1 | 10.600.000đ | 10.000.000đ |
| 2 | 11.200.000đ | 10.000.000đ |
| 3 | 11.800.000đ | 10.000.000đ |

Vì sao năm 1 vẫn đúng:

\- do năm đầu tiên số dư đầu năm chính là số tiền gửi ban đầu (10.000.000đ), nên tính lãi trên `principal` vẫn cho kết quả đúng. Từ năm thứ 2 phải tính lãi trên số dư đã cộng lãi của năm trước.

## 2\. Phần ghép đúng

previous = balance\_after(principal, rate, years - 1)  
interest = previous \* rate // 100  
return previous + interest

Kết quả sau 3 năm:

*   Năm 1: 10.600.000đ.
*   Năm 2: 11.236.000đ.
*   Năm 3: 11.910.160đ.

## 3\. years = 0 và cơ sở đúng

Với year = 0 dẫn đến lỗi RecursionError 

Cách sửa: 

thêm 1 điều kiện:

if years == 0:  
   return principal

## 4\. Chạy tay history(10000000, 6, 2)

| Tầng | Thao tác | Kết quả |
| --- | --- | --- |
| years = 0 | Trả về \[10000000\] | List |
| years = 1 | Gọi .append(10600000) | None |
| years = 2 | Gọi .append() trên None | AttributeError |

**Giải thích:**

*   Tầng years = 1 trả về None vì phương thức list.append() chỉ thêm phần tử vào list tại chỗ, không trả về list.
*   Tầng years = 2 gây lỗi AttributeError vì chương trình gọi .append() trên giá trị None.

**Cách sửa:** Tách append() và return thành hai câu lệnh riêng.

## 5\. history sau khi sửa; số lời gọi

\- def history(principal, rate, years):  
   if years == 0:  
       return \[principal\]

   result = history(principal, rate, years - 1)  
   result.append(balance\_after(principal, rate, years))

   return result

### \- Bản sửa gọi balance\_after ở mỗi tầng

Mỗi tầng từ years = 1 đến years = n đều gọi balance\_after một lần.

Số lần gọi trực tiếp: n.

Nhưng mỗi lần gọi balance\_after lại đệ quy từ n về 0.

\- có cách nào chỉ cần n lời gọi

Lấy số dư cuối cùng từ list bằng result\[-1\] để tính tiếp, không cần gọi balance\_after.

## 6\. Làm tròn từng năm và làm tròn ở cuối

Phải làm tròn xuống từng năm vì quy định của ngân hàng yêu cầu tiền lãi mỗi năm phải được làm tròn xuống đến đồng trước khi cộng vào số dư. Nếu chỉ làm tròn một lần ở cuối kỳ thì kết quả có thể khác.