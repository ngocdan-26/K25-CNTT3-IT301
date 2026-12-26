"""Xếp hạng sản phẩm theo điểm đánh giá trung bình trên Lazada."""


def is_valid_counts(counts):
    """Có sẵn. Hợp lệ khi là list đúng 5 số nguyên không âm (số lượt 1 sao đến 5 sao)."""
    return isinstance(counts, list) and len(counts) == 5 and all(isinstance(c, int) and c >= 0 for c in counts)


def summary(counts):
    """Trả về (tổng số sao, số lượt đánh giá) từ 5 số đếm."""
    tong_sao = 0
    tong_luot = 0
    for i in range(5):
        tong_sao += counts[i] * (i + 1)
        tong_luot += counts[i]
    return tong_sao, tong_luot

def merge_sort(data, compare):
    """Sắp xếp trộn Merge Sort."""
    if len(data) <= 1:
        return data[:]
    mid = len(data) // 2
    left = merge_sort(data[:mid], compare)
    right = merge_sort(data[mid:], compare)
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if compare(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result

def dung_truoc(a, b):
    """Kiểm tra sản phẩm a có đứng trước sản phẩm b không."""
    ma_a, sao_a, luot_a = a
    ma_b, sao_b, luot_b = b
    # So sánh điểm trung bình chính xác bằng nhân chéo.
    if sao_a * luot_b != sao_b * luot_a:
        return sao_a * luot_b > sao_b * luot_a
    # Cùng điểm thì nhiều lượt đánh giá đứng trước.
    if luot_a != luot_b:
        return luot_a > luot_b
    # Cùng điểm và số lượt thì mã nhỏ đứng trước.
    return ma_a < ma_b

def rank_products(products):
    """Các dòng xếp hạng: sản phẩm có đánh giá, rồi sản phẩm chưa có đánh giá, rồi dòng bỏ qua."""
    co_hang = []
    chua_danh_gia = []
    loi = []
    
    # B1: Phân loại sản phẩm.
    for ma, counts in products:
        if not is_valid_counts(counts):
            loi.append(f"Bỏ qua {ma}: số đánh giá không hợp lệ")
            continue
        tong_sao, tong_luot = summary(counts)
        if tong_luot == 0:
            chua_danh_gia.append(ma)
        else:
            co_hang.append((ma, tong_sao, tong_luot))

    # B2: Sắp xếp hai nhóm.
    co_hang = merge_sort(co_hang, dung_truoc)
    chua_danh_gia = merge_sort(
        [(ma,) for ma in chua_danh_gia],
        lambda a, b: a[0] < b[0]
    )

    # B3: Tạo kết quả.
    ket_qua = []
    for i, (ma, tong_sao, tong_luot) in enumerate(co_hang, start=1):
        diem = tong_sao / tong_luot
        ket_qua.append(
            f"{i}. {ma} | {diem:.2f} sao | {tong_luot} đánh giá"
        )
    for item in chua_danh_gia:
        ket_qua.append(f"- {item[0]} | chưa có đánh giá")
    ket_qua.extend(loi)
    return ket_qua

if __name__ == "__main__":
    products = [("SP201", [0, 0, 1, 3, 9]), ("SP202", [0, 0, 0, 1, 1]), ("SP203", [0, 0, 1, 1, 4]),
                ("SP204", [0, 0, 0, 2, 2]), ("SP209", [0, 0, 0, 0, 0]), ("SP205", [0, 0, 0, 1, 2]),
                ("SP210", [1, 2, -1, 0, 3]), ("SP206", [2, 0, 0, 0, 0]), ("SP207", [0, 0, 0, 0, 0])]
    for line in rank_products(products):
        print(line)