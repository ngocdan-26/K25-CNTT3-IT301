"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = str(text).strip()
    if len(time_text) != 5 or time_text[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour_text = time_text[:2]
    minute_text = time_text[3:]
    if not hour_text.isdigit() or not minute_text.isdigit():
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(hour_text)
    minute = int(minute_text)
    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return time_text

def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = str(code).strip().upper()
    for show in shows:
        if show[0].upper() == code:
            return show
    raise ValueError(f"Không có suất {code}")

def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = str(code).strip().upper()
    film = str(film).strip()
    if not code or any(show[0].upper() == code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")
    if not film:
        raise ValueError("Tên phim không được để trống")
    time_text = check_time(time_text)
    try:
        seats = int(str(seats_text).strip())
        if str(seats) != str(seats_text).strip():
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([code, film, time_text, seats])
    return code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    result = [show.copy() for show in shows]
    if mode not in ("gio", "ghe"):
        raise ValueError("Cách xếp không hợp lệ")

    def comes_after(show_a, show_b):
        """Kiểm tra show_a có đứng sau show_b hay không."""
        if mode == "gio":
            key_a = (show_a[2], show_a[0])
            key_b = (show_b[2], show_b[0])
        else:
            key_a = (-show_a[3], show_a[0])
            key_b = (-show_b[3], show_b[0])
        return key_a > key_b
    n = len(result)
    passes = 0
    for i in range(n - 1):
        swapped = False
        passes += 1
        for j in range(n - i - 1):
            if comes_after(result[j], result[j + 1]):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""

    code = str(code).strip().upper()
    show = find_show(shows, code)
    try:
        qty = int(str(qty_text).strip())
        if str(qty) != str(qty_text).strip():
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty > show[3]:
        raise ValueError(f"Suất {code} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
