# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng | Danh sách `staff` và lựa chọn (`str`): `1` theo bảng gốc, `2` theo xếp hạng. | In từng nhân viên kèm số thứ tự. `ranking` trả về một list mới xếp theo doanh số giảm dần. | Bằng doanh số thì giữ thứ tự bảng gốc (ví dụ `NV02` trước `NV04`). Bảng rỗng in `Chưa có nhân viên nào.` và không hỏi menu phụ. |
| 2. Cập nhật nhân viên | Lựa chọn (`str`): `1` cộng doanh số, `2` xóa. Nhập mã (`str`); nếu cộng, nhập thêm số tiền (chuỗi ghi số nguyên dương theo triệu đồng). | Mã được bỏ khoảng trắng hai đầu và viết hoa khi tìm. Hàm trả về nhân viên đã cập nhật hoặc đã xóa; menu in `Đã cập nhật: <thông tin>` hoặc `Đã xóa <mã> - <tên>. Còn <n> nhân viên.` | Mã không có: `Lỗi: Không có nhân viên <MÃ>`. Tiền rỗng, không phải số nguyên hoặc không dương: `Lỗi: Doanh số phải là số nguyên dương`. Khi có lỗi, bảng không đổi. |
| 3. Cao nhất và thấp nhất | Danh sách `staff`; không cần nhập thêm. | `best_and_worst` trả về cặp nhân viên có doanh số cao nhất và thấp nhất. Menu in hai dòng `Cao nhất: ...` và `Thấp nhất: ...`. | Nếu bằng nhau, chọn người xuất hiện trước. Nếu bảng rỗng, hàm trả `(None, None)` và menu in `Chưa có nhân viên nào.` |
| 4. Thống kê | Lựa chọn (`str`): `1` đếm KPI, nhập thêm ngưỡng; `2` tính trung bình. | `count_kpi` đếm người có doanh số `>=` ngưỡng và menu in `Đạt KPI <ngưỡng> triệu: <k>/<n> nhân viên.` `average_sales` trả số thực; menu in một chữ số thập phân, ví dụ `Doanh số trung bình: 104,0 triệu.` | Ngưỡng rỗng, không phải số nguyên hoặc không dương: `Lỗi: Ngưỡng KPI phải là số nguyên dương`. Bảng rỗng in `Chưa có nhân viên nào.` ngay, không hỏi ngưỡng và không chia cho 0. |
| Menu chính, menu phụ và 5. Thoát | Lựa chọn (`str`). | Gọi chức năng tương ứng. Chọn `5` ở menu chính thì in `Đã chốt bảng doanh số. Tạm biệt!` và thoát. | Menu phụ sai in `Lựa chọn không hợp lệ.`; menu chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Sau đó quay lại menu chính. |

## 2. Luồng chương trình

1. Gọi `make_staff()` một lần để tạo bản sao bảng mẫu. Nhân viên đã cập nhật hoặc đã xóa được phản ánh ở các lượt menu sau.
2. In menu chính và đọc lựa chọn. Nếu chọn `1`, `2` hoặc `4`, dùng menu phụ để chọn thao tác; riêng bảng rỗng ở chức năng `1` và `4` thì báo ngay và quay lại.
3. `main.py` đọc dữ liệu và in kết quả. `doanh_so.py` chỉ xử lý dữ liệu; thao tác cộng doanh số chỉ sửa bảng sau khi đã tìm được mã và kiểm tra số hợp lệ.
4. Khi gặp `ValueError`, in `Lỗi: <thông báo>` và quay về menu chính. Khi chọn `5`, in lời chào rồi dừng. Dữ liệu được giữ trong bộ nhớ trong phiên chạy.

## 3. Xếp hạng: sort() hay sorted()

- `staff.sort(...)` sắp xếp ngay trên bảng gốc, làm mất thứ tự chấm công. Nó không tạo một list kết quả mới, nhưng thuật toán sắp xếp của Python vẫn có thể dùng `O(n)` vùng nhớ tạm trong trường hợp xấu nhất.
- `sorted(staff, ...)` trả về list mới chứa `n` tham chiếu tới các dòng, không sao chép từng list con. Cách này dùng `O(n)` bộ nhớ phụ cho list mới và phần nhớ tạm của sắp xếp.

Chọn `sorted()` với khóa là doanh số và `reverse=True`. Cách này giữ nguyên bảng gốc; sắp xếp ổn định nên khi hai người bằng doanh số, người đứng trước vẫn xếp trước. Sắp xếp một bản sao bằng `sort()` cũng được nhưng cần thêm thao tác tạo bản sao.

## 4. Cao nhất và thấp nhất trong một lượt

Nếu bảng rỗng, trả `(None, None)`. Nếu không, đặt cả hai kết quả ban đầu là người đầu tiên, rồi duyệt các người còn lại đúng một lần. Mỗi lượt, cập nhật người cao nhất nếu doanh số **lớn hơn** và cập nhật người thấp nhất nếu doanh số **nhỏ hơn**. Không cập nhật khi bằng nhau, nên giữ được người đứng trước.

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | `O(n)`, tối đa hai phép so sánh doanh số cho mỗi người sau người đầu | `O(1)`: chỉ giữ hai tham chiếu kết quả và vài biến, không tạo list phụ |
| Sắp xếp rồi lấy đầu, cuối | `O(n log n)` trong trường hợp xấu nhất | `O(n)` nếu tạo list xếp hạng để giữ nguyên bảng gốc |

Nếu sắp xếp giảm dần rồi lấy dòng cuối, khi nhiều người cùng doanh số thấp nhất, dòng cuối sẽ là người đứng **sau cùng** trong nhóm đó. Cách sắp xếp cần xử lý thêm trường hợp hòa điểm; duyệt một lượt vừa tránh lỗi này vừa không tốn công xếp hạng.
