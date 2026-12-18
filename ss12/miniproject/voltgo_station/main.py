"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"

def _in_lich(lich):
    print("Lịch sạc: " + noi(lich.ds_lich))

def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()

    print(MENU)

    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break
        try:
            chuc_nang = int(lua_chon)
        except ValueError:
            chuc_nang = -1

        if chuc_nang == 0:
            print("Tạm biệt!")
            break

        try:
            if chuc_nang == 1:
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")
                loai, bs = tram.xe_den(bien_so, pin)
                ten_hang = ("ưu tiên" if loai == "uu_tien"else "thường")
                print(f"Đã xếp {bs} vào hàng {ten_hang}.")

            elif chuc_nang == 2:
                bs = tram.goi_xe()
                if bs is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")

            elif chuc_nang == 3:
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")

            elif chuc_nang == 4:
                uu_tien = tram.hang_uu_tien.to_list()
                thuong = tram.hang_thuong.to_list()

                print(
                    f"Ưu tiên ({len(uu_tien)}): "
                    f"{noi(uu_tien)}"
                )
                print(
                    f"Thường ({len(thuong)}): "
                    f"{noi(thuong)}"
                )
                print("Vừa gọi: " + noi(list(tram.gan_day)))

            elif chuc_nang == 5:
                bs = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
                _in_lich(lich)

            elif chuc_nang == 6:
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                _in_lich(lich)

            elif chuc_nang == 7:
                bs = lich.hoan_tac()
                if bs is None:
                    print("Không có thao tác để hoàn tác." )
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")
                _in_lich(lich)

            elif chuc_nang == 8:
                bs = lich.lam_lai()
                if bs is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")
                _in_lich(lich)

            elif chuc_nang == 9:
                text_kwh = input("Số kWh: ").strip()

                if not text_kwh.isdigit():
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                kwh = int(text_kwh)
                if not 1 <= kwh <= 200:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                tien = tien_sac(kwh)
                print(
                    f"Tiền sạc {kwh} kWh: "
                    f"{dinh_dang_tien(tien)}"
                )

            elif chuc_nang == 10:
                print(
                    "n | list.pop(0) (ms) | "
                    "LinkedQueue (ms) | deque (ms)"
                )
                for dong in do_goi_het([20000, 40000, 80000]):
                    print(
                        f"{dong[0]} | "
                        f"{dong[1]:.1f} | "
                        f"{dong[2]:.1f} | "
                        f"{dong[3]:.1f}"
                    )
            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 0 đến 10."
                )
        except ValueError as e:
            print(f"Lỗi: {e}")
        except IndexError as e:
            print(f"Lỗi: {e}")
        print()

if __name__ == "__main__":
    main()
