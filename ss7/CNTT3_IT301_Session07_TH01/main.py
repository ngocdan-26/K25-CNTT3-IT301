"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    for i in range(shelf.size()):
        drug = shelf.get(i)
        print(f"{i + 1}. {drug[0]} | {drug[1]} | {drug[2]} hộp")
    print(
        f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, "
        f"đã chép {shelf.copies} lần"
    )

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shelf = make_shelf()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()
        if choice == "1":
            show_shelf(shelf)
        elif choice == "2":
            code = input("Mã thuốc: ")
            name = input("Tên thuốc: ")
            qty = input("Số hộp nhập: ")
            try:
                action, drug = receive(shelf, code, name, qty)
                if action == "cộng":
                    print(f"Đã cộng thêm {drug[0]}: còn {drug[2]} hộp.")
                else:
                    print(f"Đã thêm mới {drug[0]}: còn {drug[2]} hộp.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            code = input("Nhập mã thuốc cần tìm: ").strip().upper()

            old_checks = shelf.checks
            index = shelf.find(code)
            comparisons = shelf.checks - old_checks

            if index is None:
                print(f"Không có thuốc này (so sánh {comparisons} mã).")
            else:
                drug = shelf.get(index)
                print(
                    f"Vị trí {index + 1}: {drug[1]}, "
                    f"còn {drug[2]} hộp (so sánh {comparisons} mã)."
                )
        elif choice == "4":
            code = input("Mã thuốc cần bán: ")
            qty = input("Số hộp bán: ")
            try:
                drug = sell(shelf, code, qty)
                print(f"Đã bán thuốc {drug[0]}, còn {drug[2]} hộp")

            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Đã đóng quầy. Chúc sức khỏe!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()