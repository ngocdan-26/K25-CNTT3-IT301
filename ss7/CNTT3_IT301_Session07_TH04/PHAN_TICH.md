# Phân tích và thiết kế: lộ trình Ahamove

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| **1\. Xem lộ trình** | route (list\[str\]) | 1\. Kho Quận 1 -> 2. Chợ Bến Thành -> ... | Lộ trình rỗng: không có điểm dừng |
| **2\. Chèn điểm dừng** | position (int), name (str) | Đã chèn vào vị trí 2 (dịch 4 điểm). | Vị trí sai: báo vị trí phải từ 1 đến n+1; không phải số nguyên: báo lỗi; tên trống: báo tên không hợp lệ |
| **3\. Xóa điểm dừng** | position (int) | Đã xóa Chợ Bến Thành (dịch 3 điểm). | Lộ trình rỗng hoặc vị trí sai: báo lỗi |
| **4\. Sắp lại lộ trình** | Lựa chọn menu phụ (int), k (int) nếu chọn 2 | Đảo ngược: in số lần đổi chỗ; xoay: in số lần đổi chỗ | Menu phụ sai: báo lựa chọn không hợp lệ; k sai: báo lỗi vị trí |
| **5\. Thoát** | choice (int) | Chúc quý khách một ngày giao hàng thuận lợi! | Lựa chọn menu chính không thuộc 1–5: báo lựa chọn không hợp lệ |

## 2\. Luồng chương trình

1.  Khởi tạo lộ trình bằng make\_route().
2.  Hiển thị menu chính gồm 5 chức năng.
3.  Nhận lựa chọn của người dùng.
4.  Xử lý theo chức năng:
    *   Chức năng 1: Duyệt danh sách, đánh số và hiển thị các điểm dừng.
    *   Chức năng 2: Nhập vị trí và tên điểm dừng; kiểm tra dữ liệu; dịch các phần tử từ cuối về vị trí cần chèn; chèn điểm mới.
    *   Chức năng 3: Nhập vị trí; lưu tên điểm cần xóa; dịch các phần tử phía sau lên trước một vị trí; xóa phần tử cuối.
    *   Chức năng 4: Hiển thị menu phụ:
        *   Chọn 1: đảo ngược toàn bộ lộ trình.
        *   Chọn 2: nhập k và xoay lộ trình bằng ba lần đảo đoạn.
    *   Chức năng 5: Kết thúc chương trình.
5.  Nếu dữ liệu sai, hiển thị lỗi và quay lại menu chính.
6.  Lặp lại cho đến khi người dùng chọn thoát.

## 3\. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
| --- | --- | --- | --- | --- |
| Chèn | n điểm | n - i + 1 điểm | 0 điểm | O(n) |
| Xóa | n - 1 điểm | n - i điểm | 0 điểm | O(n) |

## 4\. Xoay bằng ba lần đảo

| **Bước** | **Lộ trình sau bước** |
| --- | --- |
| Ban đầu | Kho Quận 1 → Chợ Bến Thành → Nhà thờ Đức Bà → Landmark 81 → Thảo Điền |
| Đảo đoạn đầu (0 đến 1) | Chợ Bến Thành → Kho Quận 1 → Nhà thờ Đức Bà → Landmark 81 → Thảo Điền |
| Đảo đoạn sau (2 đến 4) | Chợ Bến Thành → Kho Quận 1 → Thảo Điền → Landmark 81 → Nhà thờ Đức Bà |
| Đảo cả list (0 đến 4) | Nhà thờ Đức Bà → Landmark 81 → Thảo Điền → Kho Quận 1 → Chợ Bến Thành |

Số lần đổi chỗ, bộ nhớ phụ:

Gọi `n` là số điểm dừng, `k` là vị trí bắt đầu (đánh số từ 1).

Đảo đoạn đầu:\[(k-1)/2 \] lần đổi chỗ.

Đảo đoạn sau: \[(n-k+1)/2 \] lần đổi chỗ.

Đảo cả danh sách: \[n/2 \] lần đổi chỗ.