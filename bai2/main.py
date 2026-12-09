# main.py
# Chuong trinh menu FPT Play - Xem tiep.

from xem_tiep import ContinueList, make_list


def show_menu():
    print("\n===== FPT PLAY - XEM TIẾP =====")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")


def main():
    continue_list = ContinueList(make_list())

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(continue_list.to_text())
            print(f"Có {continue_list.count()} chương trình")

        elif choice == "2":
            name = input("Tên chương trình: ").strip()

            if name == "":
                print("Tên chương trình không được để trống.")
            elif len(name) > 40:
                print("Tên chương trình không được dài hơn 40 ký tự.")
            else:
                result = continue_list.watch(name)
                print(f"Đang xem: {name}.")
                if result is not True:
                    print(f"Đã bỏ chương trình cũ nhất: {result}.")

        elif choice == "3":
            name = continue_list.next_to_watch()
            if name is None:
                print("Danh sách xem tiếp đang trống.")
            else:
                print(f"Đang xem tiếp: {name}.")

        elif choice == "4":
            if continue_list.is_empty():
                print("Không có chương trình để đánh dấu đã xem xong.")
            else:
                name = continue_list.next_to_watch()
                continue_list.mark_watched()
                print(f"Đã xem xong: {name}.")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()
