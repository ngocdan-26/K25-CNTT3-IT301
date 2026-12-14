# Phân tích lỗi: nút "Bài trước" và "Bài tiếp theo"

## 1\. current ở đâu sau play\_first() và next\_song()? prev\_song() hiện tại dời theo liên kết nào?

Sau khi gọi play\_first(), con trỏ current trỏ đến node ZM001.

Sau khi gọi next\_song(), current chuyển đến node ZM002.

Tuy nhiên, phương thức prev\_song() hiện tại sử dụng self.current.next, tức là vẫn di chuyển theo chiều tiến.

Vì vậy, khi đang ở ZM002, bấm "Bài trước" thì current lại chuyển đến ZM003 thay vì ZM001.

## 2\. Dòng lệnh cần sửa trong prev\_song

Thay dòng:  
self.current = self.current.next  
Bằng:  
self.current = self.current.prev  
Như vậy, trình phát sẽ di chuyển đúng chiều khi người nghe bấm "Bài trước".

## 3\. Lần bấm "Bài trước" thứ hai: current thành gì? Vì sao AttributeError?

Sau lần bấm "Bài trước" đầu tiên theo mã cũ, current đang ở ZM003.

Khi bấm "Bài trước" lần thứ hai, chương trình thực hiện:

self.current = self.current.next

Do ZM003 là bài cuối nên current.next bằng None.

Vì vậy, current trở thành None.

Lệnh:

return "Đang phát: " + self.current.value

bị lỗi vì chương trình đang truy cập thuộc tính value của None, dẫn đến:

AttributeError: 'NoneType' object has no attribute 'value'

## 4\. Vì sao phải kiểm tra biên trước khi dời current?

Phải kiểm tra biên trước khi thay đổi current để tránh làm mất vị trí bài đang phát.

Nếu di chuyển trước rồi mới kiểm tra, current có thể trở thành None, khiến trình phát mất dấu bài đang phát.

Khi không thể chuyển tiếp hoặc lùi, cần giữ nguyên current và trả về thông báo phù hợp.

## 5\. Điều kiện "đang ở bài cuối", "đang ở bài đầu" chỉ dùng current

Đang ở bài cuối: self.current.next is None.

Đang ở bài đầu: self.current.prev is None.

## 6\. Trình phát mới mở: current là gì? next\_song() báo lỗi gì?

Với trình phát mới mở, current có giá trị None vì chưa có bài nào được phát.

Khi gọi next\_song() theo mã cũ, chương trình thực hiện:

self.current = self.current.next

Do self.current đang là None, chương trình không thể truy cập thuộc tính next và báo lỗi:

AttributeError: 'NoneType' object has no attribute 'next'

Cần kiểm tra current is None trước khi truy cập next.

## 7\. play\_first() khi danh sách chưa có bài: hiện tại làm gì, sửa thế nào?

Mã hiện tại gán:

self.current = self.head

Nếu danh sách rỗng thì self.head bằng None, nên current cũng bằng None.

Sau đó chương trình truy cập self.current.value và gây lỗi AttributeError.

Cách sửa là kiểm tra self.head is None trước. Nếu danh sách rỗng thì trả về:

Danh sách phát đang trống.

Nếu có bài thì gán current = head và trả về tên bài đang phát.

## 8\. Số bước mỗi lần bấm nút; nếu là danh sách liên kết đơn thì nút "Bài trước" tốn bao nhiêu?

Với danh sách liên kết đôi, mỗi lần bấm "Bài trước" hoặc "Bài tiếp theo" chỉ cần kiểm tra một liên kết và di chuyển một con trỏ.

Do đó, độ phức tạp thời gian là O(1), không phụ thuộc vào số lượng bài hát.

Nếu sử dụng danh sách liên kết đơn, mỗi node chỉ có next, không có prev. Muốn tìm bài đứng trước bài hiện tại, phải duyệt từ head để tìm node có next trỏ đến current.

Trong trường hợp xấu nhất, phải duyệt qua gần như toàn bộ danh sách.

Do đó, nút "Bài trước" trong danh sách liên kết đơn có độ phức tạp O(n), với n là số bài hát.

## Bảng trạng thái (nên điền)

| Thao tác | current trước | current sau | Thông báo trả về |
| --- | --- | --- | --- |
| play\_first() | None | ZM001 | Đang phát: ZM001 |
| next\_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| prev\_song() | ZM002 | ZM001 | Đang phát: ZM001 |
| prev\_song() | ZM001 | ZM001 | Đã ở bài đầu, không thể lùi. |
| next\_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| next\_song() | ZM002 | ZM003 | Đang phát: ZM003 |
| next\_song() | ZM003 | ZM003 | Đã ở bài cuối, không thể chuyển tiếp. |