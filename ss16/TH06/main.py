"""Chương trình menu dòng lệnh giỏ hàng Hasaki. Chạy: python main.py"""
from gio_hang import add_item, remove_item, merge_lines, memory_report

SIZES = (1000, 10000, 100000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    cart = {"SRM0101": 2, "TONER22": 1}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            # Hiển thị các sản phẩm trong giỏ theo đúng thứ tự thêm lần đầu
            if not cart:
                print("Giỏ hàng đang trống.")
            else:
                print(", ".join(f"{sku} x{qty}" for sku, qty in cart.items()))

        elif choice == "2":
            # Thêm hoặc gộp một sản phẩm vào giỏ
            raw_line = input("Sản phẩm: ")
            try:
                sku, new_qty = add_item(cart, raw_line)
                print(f"Giỏ có {sku} x{new_qty}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Bỏ toàn bộ một mã sản phẩm khỏi giỏ
            sku_text = input("Mã sản phẩm cần bỏ: ")
            try:
                removed_qty = remove_item(cart, sku_text)
                print(f"Đã bỏ {removed_qty} sản phẩm.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            # Dán nhiều dòng cách nhau bởi dấu chấm phẩy; có lỗi thì giỏ không đổi
            pasted = input("Dán các dòng: ")
            try:
                line_count = merge_lines(cart, pasted)
                print(f"Đã gộp {line_count} dòng. Giỏ có {len(cart)} sản phẩm.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            # Đo dung lượng vùng chứa list, set, dict với các cỡ dữ liệu SIZES
            print("n | list (byte) | set (byte) | dict (byte)")
            for n, list_bytes, set_bytes, dict_bytes in memory_report(SIZES):
                print(f"{n} | {list_bytes} | {set_bytes} | {dict_bytes}")

        elif choice == "6":
            print("Đã lưu giỏ hàng. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
