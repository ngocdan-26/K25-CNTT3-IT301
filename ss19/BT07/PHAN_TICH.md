# Phân tích lỗi: ô "Chuyến rẻ nhất"

## 1\. Cây chia và các lần trộn của mã hiện tại

Cây chia của Merge Sort:

```
                         [FT101, FT108, FT102, FT103, FT110, FT105]
                                           |
                     -----------------------------------------
                     |                                       |
             [FT101, FT108, FT102]                  [FT103, FT110, FT105]
                     |                                       |
              -------------                           -------------
              |           |                           |           |
        [FT101,FT108]  [FT102]                  [FT103,FT110]  [FT105]
              |                                       |
          --------                                --------
          |      |                                |      |
       FT101   FT108                            FT103   FT110
```

Các lần trộn theo giá của mã hiện tại:

| Lần trộn | Hai danh sách | Kết quả |
| --- | --- | --- |
| 1 | FT101 (250), FT108 (290) | FT101, FT108 |
| 2 | FT103 (250), FT110 (275) | FT103, FT110 |
| 3 | FT101, FT108 và FT102 (310) | FT101, FT108, FT102 |
| 4 | FT103, FT110 và FT105 (290) | FT103, FT105, FT110 |
| 5 | FT101, FT108, FT102 và FT103, FT105, FT110 | FT103, FT101, FT110, FT105, FT108, FT102 |

Kết quả cuối cùng bị sai thứ tự đối với hai chuyến cùng giá 250.

## 2\. Lần trộn đưa FT103 lên trước

FT103 được đưa lên trước FT101 ở lần trộn cuối cùng.

Phép so sánh quyết định là:

```
if key(left[i]) < key(right[j]):
```

Khi hai chuyến cùng giá 250:

```
250 < 250  # False
```

Chương trình chạy nhánh `else`, lấy phần tử bên phải là FT103 trước FT101.

## 3\. Tính ổn định và dấu so sánh

Tính ổn định của thuật toán sắp xếp là khi hai phần tử có cùng khóa thì thứ tự ban đầu của chúng được giữ nguyên sau khi sắp xếp.

Trong bài này:

FT101 khởi hành lúc 05:30.

FT103 khởi hành lúc 09:15.

Cả hai có giá 250 nghìn đồng.

Vì FT101 xuất hiện trước FT103 trong danh sách ban đầu nên kết quả cũng phải giữ FT101 trước FT103.

Cần sửa dấu `<` thành `<=` tại vòng trộn:

```
if key(left[i]) <= key(right[j]):
```

Khi hai khóa bằng nhau, chương trình lấy phần tử bên trái trước, giúp Merge Sort giữ được tính ổn định.

## 4\. Vì sao lỗi không lộ khi giá khác nhau

Khi tất cả chuyến xe có giá khác nhau, không xảy ra trường hợp hai khóa bằng nhau.

Do đó, phép so sánh `<` luôn xác định được phần tử có giá thấp hơn và thứ tự sắp xếp vẫn chính xác.

Lỗi chỉ xuất hiện khi có ít nhất hai chuyến cùng giá.

## 5\. Lát cắt với k âm và cách sửa

Trong Python, lát cắt `ranked[:k]` có ý nghĩa:

*   Với `k = -1`: lấy tất cả phần tử trừ phần tử cuối.
*   Với `k = 0`: trả về danh sách rỗng.
*   Với `k = -3`: lấy tất cả phần tử trừ ba phần tử cuối.

Vì vậy, `ranked[:-1]` trả về 5 chuyến thay vì danh sách rỗng.

Cách sửa: kiểm tra `k <= 0` trước khi thực hiện sắp xếp và cắt danh sách.

## 6\. Dùng sorted thay thế

Nếu sử dụng:

```
sorted(trips, key=lambda t: t[1])
```

thì kết quả vẫn giữ đúng quy định cùng giá, chuyến khởi hành sớm hơn đứng trước.

Lý do: `sorted()` trong Python là thuật toán sắp xếp ổn định. Các phần tử có cùng khóa vẫn giữ nguyên thứ tự ban đầu.

Tuy nhiên, bài yêu cầu tự cài đặt `merge_sort_by`, vì vậy không sử dụng `sorted()` hoặc `sort()` trong bài làm.

## 7\. Độ phức tạp và ý tưởng khi k nhỏ

Gọi n là số chuyến xe.

| Công việc | Độ phức tạp |
| --- | --- |
| Merge Sort | O(n log n) |
| Lấy k mã chuyến đầu | O(k) |
| Tổng thời gian | O(n log n) |
| Bộ nhớ phụ | O(n) |

Giải thích:

*   Merge Sort chia danh sách thành các phần nhỏ và thực hiện trộn.
*   Mỗi cấp trộn xử lý tổng cộng n phần tử.
*   Có khoảng log n cấp chia.
*   Cần bộ nhớ phụ để lưu các danh sách khi trộn.

**Khi k rất nhỏ và n lớn:**

Có thể sử dụng Min Heap hoặc Max Heap để chỉ giữ lại k chuyến có giá thấp nhất trong quá trình duyệt danh sách.

Như vậy, không cần sắp xếp toàn bộ n chuyến, giúp giảm lượng công việc khi k nhỏ.

## 8\. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
| --- | --- | --- |
| k = 0, danh sách 6 chuyến | `[]` | `[]` |
| k = 10, danh sách 6 chuyến | 6 mã chuyến | 6 mã chuyến |
| List rỗng, k = 3 | `[]` | `[]` |
| Ba chuyến cùng giá: FT201 (05:00), FT202 (08:00), FT203 (10:00), k = 3 | `['FT201', 'FT202', 'FT203']` | `['FT201', 'FT202', 'FT203']` |