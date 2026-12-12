"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                print(render(hall))
                free, total = free_count(hall)
                print(f"Còn trống {free}/{total} ghế")

            elif choice == "2":
                seat = input("Nhập ghế cần đặt: ")
                result = book(hall, seat)
                print(f"Đã đặt ghế {result}.")

            elif choice == "3":
                seat = input("Nhập ghế cần hủy: ")
                result = cancel(hall, seat)
                print(f"Đã hủy ghế {result}.")

            elif choice == "4":
                try:
                    k = int(input("Nhập số người: "))
                except ValueError:
                    raise ValueError(
                        "Số người phải là số nguyên từ 1 đến 10"
                    )

                if k < 1 or k > 10:
                    raise ValueError(
                        "Số người phải là số nguyên từ 1 đến 10"
                    )

                result = find_block(hall, k)

                if result is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    print(f"Gợi ý: {result[0]} đến {result[1]}")
            elif choice == "5":
                print("Chúc quý khách xem phim vui vẻ!")
                break
            else:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                )
        except ValueError as error:
            print(f"Lỗi: {error}")

if __name__ == "__main__":
    main()