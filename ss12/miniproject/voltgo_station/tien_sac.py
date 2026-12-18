"""Tính tiền sạc theo bậc bằng đệ quy."""

BANG_GIA = [
    (10, 3500),
    (20, 4000),
    (None, 4500)
]


def tien_sac(kwh, bang_gia=BANG_GIA):
    if (
        isinstance(kwh, bool)
        or not isinstance(kwh, int)
        or kwh < 0
    ):
        raise ValueError("Số kWh phải là số nguyên không âm")

    if kwh == 0:
        return 0

    if not bang_gia:
        raise ValueError("Bảng giá không hợp lệ")

    gioi_han, don_gia = bang_gia[0]

    if gioi_han is None:
        return kwh * don_gia

    dung_luong = min(kwh, gioi_han)
    tien_bac_nay = dung_luong * don_gia

    return tien_bac_nay + tien_sac(
        kwh - dung_luong,
        bang_gia[1:]
    )


def dinh_dang_tien(so_tien):
    return f"{so_tien:,}".replace(",", ".") + "đ"