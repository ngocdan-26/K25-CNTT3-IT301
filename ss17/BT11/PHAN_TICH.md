# Phân tích và thiết kế: xếp hạng theo đánh giá

## 1\. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| --- | --- | --- | --- |
| `summary` | `counts`: list gồm 5 số nguyên không âm | Tuple `(tổng sao, tổng lượt)` | Không dùng phép chia, tránh chia cho 0 |
| `rank_products` | `products`: list các tuple `(mã, counts)` | List các dòng sản phẩm đã xếp hạng | Bỏ qua bản ghi lỗi, sản phẩm 0 đánh giá xếp cuối |

## 2\. So hai điểm trung bình không dùng phép chia

Giả sử có hai sản phẩm A và B:

A có tổng số sao là `s1`, số lượt đánh giá là `t1`.

B có tổng số sao là `s2`, số lượt đánh giá là `t2`.

Với sản phẩm có đánh giá, `t1 > 0` và `t2 > 0`.

Điểm trung bình:

A: `s1 / t1`

B: `s2 / t2`

Để xác định A có điểm cao hơn B hay không, ta sử dụng phép nhân chéo:

`s1 / t1 > s2 / t2`

Tương đương:

`s1 * t2 > s2 * t1`

**Chứng minh:**

Vì `t1` và `t2` đều dương nên nhân hai vế với `t1 * t2` không làm thay đổi chiều bất đẳng thức.

Do đó:

`s1 / t1 > s2 / t2` khi và chỉ khi `s1 * t2 > s2 * t1`.

Nếu hai tích bằng nhau thì hai sản phẩm có điểm trung bình bằng nhau. Khi đó tiếp tục so sánh số lượt đánh giá giảm dần, cuối cùng so sánh mã sản phẩm tăng dần.

## 3\. Giải thuật từng bước và lưu đồ

### Các bước thực hiện

**B1.** Khởi tạo ba danh sách:

`co_hang`: sản phẩm có đánh giá hợp lệ.

`chua_co_danh_gia`: sản phẩm hợp lệ nhưng chưa có đánh giá.

`loi`: thông báo bản ghi không hợp lệ.

**B2.** Duyệt từng sản phẩm trong danh sách đầu vào.

Kiểm tra bằng `is_valid_counts`.

Nếu không hợp lệ, thêm thông báo vào nhóm lỗi.

Nếu hợp lệ, gọi `summary` để tính tổng sao và tổng lượt.

Nếu tổng lượt bằng 0, đưa vào nhóm chưa đánh giá.

Ngược lại, đưa vào nhóm có hạng.

**B3.** Sử dụng Merge Sort để sắp xếp nhóm có đánh giá:

Điểm trung bình giảm dần bằng phép nhân chéo.

Số lượt đánh giá giảm dần.

Mã sản phẩm tăng dần.

**B4.** Sử dụng Merge Sort để sắp xếp nhóm chưa đánh giá theo mã tăng dần.

**B5.** Duyệt nhóm có đánh giá và tạo dòng kết quả, đánh số thứ hạng bắt đầu từ 1. Chỉ sử dụng phép chia khi định dạng điểm hiển thị hai chữ số thập phân.

**B6.** Thêm nhóm chưa đánh giá vào kết quả.

**B7.** Thêm các thông báo lỗi theo đúng thứ tự nhận được và trả về danh sách kết quả.

```
A([Bắt đầu]) --> B[Nhận danh sách products]
    B --> C[Khởi tạo 3 nhóm dữ liệu]
    C --> D{Còn sản phẩm?}
    D -- Có --> E[Kiểm tra is_valid_counts]
    E --> F{Dữ liệu hợp lệ?}
    F -- Không --> G[Thêm thông báo lỗi]
    F -- Có --> H[Tính tổng sao và số lượt]
    H --> I{Số lượt = 0?}
    I -- Có --> J[Thêm vào nhóm chưa đánh giá]
    I -- Không --> K[Thêm vào nhóm có hạng]
    G --> D
    J --> D
    K --> D
    D -- Không --> L[Merge Sort nhóm có hạng]
    L --> M[Merge Sort nhóm chưa đánh giá]
    M --> N[Tạo dòng kết quả và đánh số]
    N --> O[Thêm sản phẩm chưa đánh giá]
    O --> P[Thêm thông báo lỗi]
    P --> Q([Trả về kết quả])
```

## 4\. Chọn thuật toán sắp xếp

Em chọn **Merge Sort (sắp xếp trộn)**.

### Lý do lựa chọn

Dữ liệu đầu vào là danh sách sản phẩm, không được đảm bảo đã có thứ tự.

Có thể có tới 1.500 sản phẩm.

Cần đáp ứng thời gian chạy trong 3 giây.

Merge Sort có độ phức tạp thời gian O(n log n) trong cả trường hợp tốt, trung bình và xấu.

Không sử dụng `sort()` hoặc `sorted()`.

Có thể sử dụng hàm so sánh riêng để xử lý đầy đủ ba tiêu chí xếp hạng.

Thuật toán hoạt động bằng cách chia danh sách thành hai nửa, tiếp tục chia đến khi mỗi phần có tối đa một phần tử, sau đó trộn các phần theo đúng thứ tự.

Việc dùng Merge Sort giúp hiệu năng ổn định hơn các thuật toán có độ phức tạp O(n²) khi số lượng sản phẩm tăng.

## 5\. Chạy tay kịch bản

| Mã | Tổng sao | Số lượt | Nhóm |
| --- | --- | --- | --- |
| SP201 | 60 | 13 | Có hạng |
| SP202 | 9 | 2 | Có hạng |
| SP203 | 27 | 6 | Có hạng |
| SP204 | 18 | 4 | Có hạng |
| SP205 | 14 | 3 | Có hạng |
| SP206 | 2 | 2 | Có hạng |
| SP207 | 0 | 0 | Chưa đánh giá |
| SP209 | 0 | 0 | Chưa đánh giá |
| SP210 | \- | \- | Dữ liệu lỗi |

## 6\. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
| --- | --- | --- |
| `summary([0,0,1,3,9])` | `(60, 13)` | Chưa chạy |
| `SP207: [0,0,0,0,0]`, `SP209: [0,0,0,0,0]` | SP207 đứng trước SP209 | Chưa chạy |
| `SP210: [1,2,-1,0,3]` | Bỏ qua SP210: số đánh giá không hợp lệ | Chưa chạy |
| `SP202: [0,0,0,1,1]`, `SP204: [0,0,0,2,2]` | SP204 đứng trước SP202 | Chưa chạy |
| `SP205: [0,0,0,1,2]`, `SP208: [0,0,0,33,67]` | SP208 đứng trước SP205 | Chưa chạy |
| 1.500 sản phẩm hợp lệ được tạo ngẫu nhiên | Sắp xếp đúng thứ tự, hoàn thành dưới 3 giây | Chưa chạy |

## 7\. Độ phức tạp

### Hàm summary(counts)

| Loại | Độ phức tạp | Giải thích |
| --- | --- | --- |
| Thời gian | O(1) | Luôn duyệt đúng 5 mức sao |
| Bộ nhớ phụ | O(1) | Chỉ sử dụng hai biến tổng |

### Hàm rank\_products(products)

Gọi `n` là số lượng sản phẩm đầu vào.

| Công đoạn | Độ phức tạp |
| --- | --- |
| Phân loại dữ liệu | O(n) |
| Tính tổng sao và số lượt | O(n) |
| Merge Sort nhóm có đánh giá | O(n log n) |
| Merge Sort nhóm chưa đánh giá | O(n log n) |
| Tạo danh sách kết quả | O(n) |