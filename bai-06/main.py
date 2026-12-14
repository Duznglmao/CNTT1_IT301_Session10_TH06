"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""
from man_hinh_bep import make_board, add_order, finish, bench_window

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    board = make_board()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                for order in board.orders:
                    print(f"{order[0]} | {order[1]}")
                print(f"Đang hiện {len(board.orders)}/{board.orders.maxlen} đơn")
            case "2":
                text = input("Món: ")
                try:
                    order, evicted = add_order(board, text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                    continue
                print(f"Đã thêm {order[0]}: {order[1]}.")
                if evicted is not None:
                    print(f"{evicted[0]} rời màn hình.")
            case "3":
                text = input("Mã đơn: ")
                try:
                    order = finish(board, text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                    continue
                print(f"Đã xong {order[0]}: {order[1]}.")
            case "4":
                print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")
                for n, ms_del, ms_slice, ms_deque in bench_window(SIZES):
                    print(f"{n} | {ms_del:.1f} | {ms_slice:.1f} | {ms_deque:.1f}")
            case "5":
                print("Bếp đóng ca. Tạm biệt!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
