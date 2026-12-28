"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat = str(text).strip().upper()
    if len(seat) < 2 or len(seat) > 3:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = seat[:-1]
    letter = seat[-1]
    if not row.isdigit() or not (1 <= int(row) <= 40):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    if letter not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return int(row), letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    group = str(name).strip().casefold()
    for index, item in enumerate(GROUPS):
        if group == item.casefold():
            return index
    raise ValueError(
        "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    )


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = str(ticket).strip().upper()
    group = str(group).strip()
    seat = str(seat).strip().upper()
    if len(ticket) != 6 or not ticket.startswith("VJ") or not ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for passenger in passengers:
        if passenger[0].upper() == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")
    rank = group_rank(group)
    group = GROUPS[rank]
    parse_seat(seat)
    for passenger in passengers:
        if passenger[2].upper() == seat:
            raise ValueError(f"Ghế {seat} đã có người")
    passengers.append([ticket, group, seat])
    return ticket   


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [passenger.copy() for passenger in passengers]
    def passenger_key(passenger):
        rank = group_rank(passenger[1])
        row, letter = parse_seat(passenger[2])
        return (rank, -row, letter)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and passenger_key(key) < passenger_key(result[j]):
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result

def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    try:
        k = int(str(k_text).strip())
    except (ValueError, TypeError):
        raise ValueError(
            f"Số khách phải từ 1 đến {len(passengers)}"
        )
    if k < 1 or k > len(passengers):
        raise ValueError(
            f"Số khách phải từ 1 đến {len(passengers)}"
        )
    ordered = boarding_order(passengers)
    invited = [passenger[0] for passenger in ordered[:k]]
    invited_set = set(invited)
    passengers[:] = [
        passenger for passenger in passengers
        if passenger[0] not in invited_set
    ]
    return invited
