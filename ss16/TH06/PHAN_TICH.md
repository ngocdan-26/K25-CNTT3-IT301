# Phân tích và thiết kế: giỏ hàng Hasaki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| 1. Xem giỏ | Không cần nhập thêm | In danh sách sản phẩm theo đúng thứ tự thêm lần đầu dạng SRM0101 x2, TONER22 x1 | Giỏ trống in Giỏ hàng đang trống. |
| 2. Thêm sản phẩm | Một dòng dạng SKU xSỐ (str; SKU 4 đến 10 chữ cái hoặc chữ số không phân biệt hoa thường; SỐ nguyên từ 1 đến 50) | Gộp trùng cộng dồn số lượng và giữ nguyên vị trí cũ, in Giỏ có SKU xSỐ. | Dòng sai dạng (thiếu x, SKU quá ngắn, có ký tự lạ, số 0, 51, thập phân, rỗng) in Lỗi: Dòng sản phẩm sai dạng: dòng; tổng vượt 50 in Lỗi: Mỗi sản phẩm tối đa 50 cái: SKU và giữ nguyên số lượng cũ |
| 3. Bỏ sản phẩm | Mã SKU (str, không phân biệt hoa thường, cắt khoảng trắng hai đầu) | Xóa SKU khỏi giỏ và in Đã bỏ n sản phẩm. (n là số lượng của SKU đã bỏ) | Mã không có trong giỏ in Lỗi: Giỏ không có SKU |
| 4. Dán nhiều dòng từ bảng tính | Nhiều dòng cách nhau bởi dấu chấm phẩy ; (str) | Kiểm tra toàn bộ dòng hợp lệ và không vượt 50 rồi gộp tất cả vào giỏ, in Đã gộp k dòng. Giỏ có m sản phẩm. | Bất kỳ dòng nào sai dạng hoặc làm tổng vượt 50 đều in Lỗi tương ứng và toàn bộ giỏ hàng không thay đổi (kể cả các dòng đúng đứng trước) |
| 5. Đo bộ nhớ list, set, dict | Không cần nhập thêm (đo cố định với n bằng 1.000, 10.000, 100.000) | In bảng tiêu đề và số byte vùng chứa đo bằng sys.getsizeof cho từng cỡ n | Không có lỗi |
| 6. Thoát | Không cần nhập thêm | In Đã lưu giỏ hàng. Tạm biệt! và dừng vòng lặp | Không có lỗi |
| Chọn menu sai | Chuỗi ngoài 1 đến 6 (str) | Không thực hiện thao tác nào | In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. và quay lại menu |

## 2. Luồng chương trình

Bước 1: Khởi tạo giỏ hàng ban đầu cart = {"SRM0101": 2, "TONER22": 1}.

Bước 2: Vào vòng lặp chính while True, gọi show_menu() để in 6 chức năng và đọc lựa chọn của người dùng sau khi cắt khoảng trắng hai đầu.

Bước 3: Rẽ nhánh theo lựa chọn:
- Nếu chọn 1: nếu giỏ rỗng thì in Giỏ hàng đang trống.; ngược lại nối từng cặp SKU xSỐ theo đúng thứ tự trong cart bằng dấu phẩy và in ra.
- Nếu chọn 2: đọc một dòng sản phẩm, gọi add_item(cart, raw_line) trong khối try/except ValueError. Nếu hợp lệ thì in Giỏ có SKU xSỐ.; nếu sai thì in Lỗi kèm thông báo.
- Nếu chọn 3: đọc mã SKU, gọi remove_item(cart, sku_text) trong khối try/except ValueError. Nếu xóa thành công thì in Đã bỏ n sản phẩm.; nếu không có thì in Lỗi: Giỏ không có SKU.
- Nếu chọn 4: đọc chuỗi nhiều dòng, gọi merge_lines(cart, pasted) trong khối try/except ValueError. Hàm kiểm tra cú pháp toàn bộ dòng và kiểm tra tổng số lượng dự kiến không vượt quá 50 trước khi cập nhật giỏ, bảo đảm tính toàn vẹn khi có lỗi. Nếu thành công thì in Đã gộp k dòng. Giỏ có m sản phẩm.
- Nếu chọn 5: gọi memory_report(SIZES) với n = 1.000, 10.000, 100.000 và in bảng số byte của list, set, dict.
- Nếu chọn 6: in Đã lưu giỏ hàng. Tạm biệt! và dùng break để kết thúc chương trình.
- Nếu chọn khác 1 đến 6: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.

Bước 4: Quay lại Bước 2 cho đến khi người dùng chọn chức năng 6 để thoát.

## 3. Số đo bộ nhớ trên máy của bạn

Kết quả chạy chức năng 5 trên Windows 11, Python 3.14.5 (đo riêng dung lượng vùng chứa bằng sys.getsizeof, không tính bộ nhớ của các chuỗi SKU):

| n | list (byte) | set (byte) | dict (byte) |
| :--- | :--- | :--- | :--- |
| 1000 | 8856 | 32984 | 26032 |
| 10000 | 85176 | 524504 | 207616 |
| 100000 | 800984 | 4194520 | 3844864 |

## 4. Dict so với list các cặp

- Vì sao dict vừa gộp trùng O(1) vừa giữ thứ tự thêm: từ Python 3.7 trở đi, dict sử dụng thiết kế bảng băm nén (compact hash table) gồm hai phần: một mảng chỉ số băm thưa để tra khóa trong O(1) trung bình, và một mảng mục lưu các cặp (hash, key, value) theo đúng thứ tự thêm khóa lần đầu. Khi cập nhật giá trị cho khóa đã tồn tại (như srm0101 x3 cộng vào SRM0101), dict chỉ thay đổi giá trị tại ô cũ mà không dời vị trí khóa, nên giữ nguyên thứ tự hiển thị ban đầu.
- So sánh với list các cặp (SKU, số lượng):

| Thao tác | list các cặp | dict SKU -> số lượng |
| :--- | :--- | :--- |
| Thêm hoặc gộp 1 sản phẩm | O(m) do phải duyệt tìm trùng trong m sản phẩm đã có | O(1) trung bình nhờ tra cứu trực tiếp qua bảng băm |
| Bỏ 1 sản phẩm theo SKU | O(m) để tìm và dịch các phần tử phía sau | O(1) trung bình bằng cart.pop(sku) |
| Gộp 100.000 lần thêm vào giỏ 20.000 SKU | O(n * m), lên tới hàng trăm triệu phép so sánh, mất nhiều giây | O(n), hoàn thành trong chưa tới 1 giây |

## 5. Đánh đổi bộ nhớ và tốc độ

- Tỷ lệ bộ nhớ so với list từ bảng đo thực tế:
  - Ở n = 1.000: set gấp khoảng 3,7 lần list; dict gấp khoảng 2,9 lần list.
  - Ở n = 10.000: set gấp khoảng 6,2 lần list; dict gấp khoảng 2,4 lần list.
  - Ở n = 100.000: set gấp khoảng 5,2 lần list; dict gấp khoảng 4,8 lần list.
- Nguyên nhân set và dict tốn bộ nhớ hơn list: bảng băm phải cấp phát dư các ô trống để giữ hệ số tải thấp (tránh va chạm), đồng thời lưu thêm mã băm và giá trị đi kèm.
- Đánh đổi này hoàn toàn xứng đáng cho Hasaki: với 100.000 sản phẩm, vùng chứa dict chỉ tốn khoảng 3,67 MB RAM (rất nhỏ so với bộ nhớ máy chủ hiện nay), đổi lại tốc độ gộp trùng giảm từ O(n * m) xuống O(n), giúp xử lý đơn sỉ 100.000 dòng ngay lập tức thay vì treo ứng dụng nhiều giây.
