"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Nhân viên có mã code (không phân biệt hoa thường, bỏ khoảng trắng) hoặc None."""
    code = code.strip().upper()
    for employee in staff:
        if employee[0].strip().upper() == code:
            return employee
    return None


def _read_positive(text, message):
    """Giữ đúng thông báo nghiệp vụ nếu không đổi được chuỗi thành số."""
    try:
        return parse_positive(text, message)
    except ValueError:
        raise ValueError(message) from None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên, trả về nhân viên đó. Lỗi (bảng giữ nguyên):
    "Không có nhân viên <MÃ>", "Doanh số phải là số nguyên dương"."""
    code = code.strip().upper()
    employee = find_staff(staff, code)
    if employee is None:
        raise ValueError(f"Không có nhân viên {code}")

    amount = _read_positive(amount_text, "Doanh số phải là số nguyên dương")
    employee[2] += amount
    return employee


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc, trả về nhân viên đã xóa; không có báo ValueError("Không có nhân viên <MÃ>")."""
    code = code.strip().upper()
    for index, employee in enumerate(staff):
        if employee[0].strip().upper() == code:
            return staff.pop(index)
    raise ValueError(f"Không có nhân viên {code}")


def ranking(staff):
    """List mới xếp doanh số giảm dần; bằng nhau giữ thứ tự trong bảng; không làm đổi thứ tự của staff."""
    # Sắp xếp ổn định trên list mới, không đổi thứ tự bảng gốc.
    return sorted(staff, key=lambda employee: employee[2], reverse=True)


def best_and_worst(staff):
    """(nhân viên doanh số cao nhất, thấp nhất) tìm trong MỘT lượt duyệt, không sắp xếp; bằng nhau lấy người đứng trước.
    Bảng rỗng trả (None, None)."""
    if not staff:
        return None, None

    best = staff[0]
    worst = staff[0]
    # Duyệt phần còn lại đúng một lần, không cắt list để tránh tạo bản sao.
    for index in range(1, len(staff)):
        employee = staff[index]
        # Chỉ cập nhật khi lớn hơn hoặc nhỏ hơn để giữ người đứng trước nếu bằng nhau.
        if employee[2] > best[2]:
            best = employee
        if employee[2] < worst[2]:
            worst = employee
    return best, worst


def count_kpi(staff, threshold_text):
    """Số nhân viên có doanh số >= ngưỡng; ngưỡng sai báo ValueError("Ngưỡng KPI phải là số nguyên dương")."""
    threshold = _read_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    count = 0
    for employee in staff:
        if employee[2] >= threshold:
            count += 1
    return count


def average_sales(staff):
    """Doanh số trung bình (số thực) hoặc None khi bảng rỗng."""
    if not staff:
        return None

    total = 0
    for employee in staff:
        total += employee[2]
    return total / len(staff)
