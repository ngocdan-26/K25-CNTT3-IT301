# Phân tích lỗi: gộp danh sách phát được chia sẻ

## 1. Hình vẽ hai danh sách sau lệnh target.tail.next = source.head
Trước khi nối:

mine:
ZM001 -> ZM002 -> ZM003 -> None
                         ^
                         mine.tail

shared:
ZM003 -> ZM004 -> ZM005 -> None
^
shared.head

Sau khi thực hiện target.tail.next = source.head:

mine:
ZM001 -> ZM002 -> ZM003 -> ZM003 -> ZM004 -> ZM005 -> None
                         |       |       |
                         +-------+-------+
                                 |
shared:                         |
ZM003 -> ZM004 -> ZM005 -> None
^
shared.head

Hai danh sách đang dùng chung các node ZM003 (node thứ hai), ZM004 và ZM005.

Các node này vừa thuộc phần liên kết của mine, vừa thuộc shared. Đây là lỗi chia sẻ node giữa hai danh sách.
## 2. Vì sao ZM006 xuất hiện trong danh sách của tôi?
Sau khi nối, mine và shared cùng tham chiếu đến chuỗi node ZM003 (thứ hai) -> ZM004 -> ZM005.

Khi bạn bè gọi shared.add_last("ZM006"), phương thức này nối node ZM006 vào cuối chuỗi node của shared.

Do mine cũng đang sử dụng chung chuỗi node đó nên khi duyệt mine, ZM006 cũng xuất hiện.

Nguyên nhân là hai danh sách không độc lập về bộ nhớ.
## 3. mine.tail trỏ tới đâu sau lệnh nối? Gọi mine.add_last("ZM007") thì hai danh sách ra sao?
Sau lệnh nối, mine.tail vẫn trỏ đến node ZM003 đầu tiên (node cuối ban đầu của mine), không phải node ZM005.

Nếu gọi mine.add_last("ZM007"), phương thức sẽ gán mine.tail.next bằng node ZM007 mới.

Điều này làm mất liên kết từ ZM003 đầu tiên đến node ZM003 thứ hai.

Kết quả:

mine:
ZM001 -> ZM002 -> ZM003 -> ZM007 -> None

shared:
ZM003 -> ZM004 -> ZM005 -> None

Như vậy, danh sách của tôi bị mất khả năng truy cập đến ZM003 thứ hai, ZM004 và ZM005. Danh sách của bạn vẫn giữ nguyên các node này.
## 4. Cách đưa từng bài của source vào target để hai danh sách độc lập
Cần duyệt từng node của source, sau đó sử dụng target.add_last(current.value) để tạo node mới trong danh sách đích.

Không được gán trực tiếp con trỏ next của hai danh sách với nhau.

Phương thức add_last() có sẵn sẽ tự cập nhật tail, size và xử lý cả trường hợp danh sách đích đang rỗng.    
## 5. Cách kiểm tra bài đã có; khi nào tăng biến đếm
Sử dụng phương thức target.find(current.value) để kiểm tra bài hát đã tồn tại trong danh sách đích hay chưa.

Nếu find() trả về None: bài chưa tồn tại, gọi add_last() để thêm node mới và tăng biến đếm lên 1.

Nếu find() tìm thấy node: bỏ qua, không tăng biến đếm.

Nhờ vậy, các bài bị trùng sẽ không được thêm vào danh sách.
## 6. Vì sao target rỗng báo AttributeError? Cách mới có cần xử lý riêng không?
Khi target rỗng, cả target.head và target.tail đều bằng None.

Lệnh target.tail.next = source.head cố truy cập thuộc tính next của None, dẫn đến lỗi AttributeError.

Cách mới không cần xử lý riêng trường hợp này vì add_last() đã có sẵn chức năng xử lý danh sách rỗng. Khi thêm node đầu tiên, phương thức sẽ cập nhật cả head và tail.
## 7. Chi phí của cách làm đúng theo n và m; phần tốn nhất
Gọi:

n là số node ban đầu của target.

m là số node của source.

Với mỗi node trong source, chương trình phải gọi find() để kiểm tra trùng. Việc tìm kiếm có thể mất O(n + m) trong trường hợp xấu nhất vì danh sách đích tăng dần sau mỗi lần thêm.

Tổng độ phức tạp thời gian trong trường hợp xấu nhất:

O(m × (n + m))

Phần tốn thời gian nhất là tìm kiếm bằng find() vì phải duyệt danh sách đích nhiều lần.

Việc thêm node bằng add_last() chỉ mất O(1) cho mỗi lần thêm.

Ngoài ra, cần tạo tối đa m node mới, nên bộ nhớ phụ dành cho các node mới là O(m).
## 8. Khi nào nối thẳng hai danh sách là chấp nhận được?
Có thể nối thẳng hai danh sách khi thực hiện thao tác chuyển quyền sở hữu node (splice) và không còn yêu cầu hai danh sách độc lập.

Điều kiện:

Hai danh sách không được tiếp tục sử dụng chung các node.

Phải cập nhật chính xác head, tail, size.

Phải xác định rõ danh sách nguồn sau khi chuyển node sẽ rỗng hoặc không còn sở hữu các node đã chuyển.

Không cần kiểm tra trùng nếu nghiệp vụ cho phép.

Trong bài toán này, nối thẳng không phù hợp vì yêu cầu hai danh sách độc lập và phải loại bỏ bài hát trùng.