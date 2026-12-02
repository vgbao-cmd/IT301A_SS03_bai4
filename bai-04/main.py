"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for index, employee in enumerate(rows, start=1):
        print(f"{index}. {format_staff(employee)}")


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    if not staff:
        print(EMPTY)
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        print_rows(staff)
    elif choice == "2":
        print_rows(ranking(staff))
    else:
        print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số  2. Xóa nhân viên nghỉ việc")
    choice = input("Chọn cách cập nhật: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Mã nhân viên: ")
    try:
        if choice == "1":
            amount_text = input("Doanh số đơn mới (triệu): ")
            employee = add_sales(staff, code, amount_text)
            print(f"Đã cập nhật: {format_staff(employee)}")
        else:
            employee = remove_staff(staff, code)
            print(f"Đã xóa {employee[0]} - {employee[1]}. Còn {len(staff)} nhân viên.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()
    if choice == "1":
        threshold_text = input("Ngưỡng KPI (triệu): ")
        try:
            count = count_kpi(staff, threshold_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
        else:
            print(f"Đạt KPI {int(threshold_text)} triệu: {count}/{len(staff)} nhân viên.")
    elif choice == "2":
        average_text = f"{average_sales(staff):.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {average_text} triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    staff = make_staff()  # Các thao tác cùng dùng một bảng trong phiên chạy.
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(staff)
        elif choice == "2":
            update_menu(staff)
        elif choice == "3":
            best, worst = best_and_worst(staff)
            if best is None:
                print(EMPTY)
            else:
                print(f"Cao nhất: {format_staff(best)}")
                print(f"Thấp nhất: {format_staff(worst)}")
        elif choice == "4":
            stats_menu(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
