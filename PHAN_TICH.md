Phân tích và thiết kế: kho sách Fahasa

1. Input và Output của từng chức năng
Chức năng 1 (Xem kho sách):
Đầu vào là danh sách kho sách.
Hợp lệ: in từng đầu sách theo số thứ tự và dòng Tổng số đầu sách, tổng số cuốn, tổng trị giá.
Bẫy (kho rỗng): in "Kho sách đang trống.".

Chức năng 2 (Nhập sách):
Đầu vào là mã sách, nếu mã đã có thì nhập thêm số lượng nhập thêm; nếu mã mới thì nhập tên sách, giá bán, số lượng nhập.
Hợp lệ: mã đã có thì cộng dồn tồn và in "Đã cộng thêm sách. Tồn mới: <n>."; mã mới thì thêm cuối kho và in "Đã thêm sách mới <MÃ>. Kho có <n> đầu sách.".
Bẫy (mã trống, tên trống, giá bán hoặc số lượng không phải số nguyên dương như 0, số âm, số thực, chữ, bỏ trống): hàm báo ValueError, chương trình in "Lỗi: <thông báo>" và kho giữ nguyên.

Chức năng 3 (Bán sách):
Đầu vào là mã sách và số lượng bán.
Hợp lệ: trừ tồn và in "Đã bán. <tên sách> còn <n> cuốn.".
Bẫy (mã không có trong kho, số lượng không phải số nguyên dương, bán quá số tồn): hàm báo ValueError, chương trình in "Lỗi: <thông báo>" và số tồn giữ nguyên.

Chức năng 4 (Top 3 sách tồn nhiều nhất):
Đầu vào là danh sách kho sách.
Hợp lệ: in "Top 3 sách tồn nhiều nhất:" kèm tối đa 3 đầu sách tồn nhiều nhất (bằng nhau giữ nguyên thứ tự trong kho).
Bẫy (kho rỗng): in "Kho sách đang trống.".

Menu (Chọn chức năng từ 1 đến 5):
Đầu vào là chuỗi lựa chọn.
Hợp lệ: từ 1 đến 4 thực hiện chức năng tương ứng, 5 in "Đã đóng sổ kho. Hẹn gặp lại!" và thoát.
Bẫy (nhập sai ngoài 1 đến 5 hoặc bỏ trống): in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." và hỏi lại.

2. Luồng chương trình
Bước 1: Khởi tạo kho mẫu bằng make_books().
Bước 2: Lặp vô hạn, gọi show_menu() và đọc lựa chọn của người dùng.
Bước 3: Rẽ nhánh theo lựa chọn: 1 gọi show_books(books), 2 gọi receive_menu(books), 3 gọi sell_menu(books), 4 gọi top_menu(books), 5 in lời tạm biệt rồi thoát vòng lặp, ngược lại in thông báo lỗi lựa chọn.

3. Top 3 và thứ tự của kho; bộ nhớ phụ
Không được sắp xếp thẳng trên danh sách kho (như gọi sort trực tiếp lên books) vì thao tác đó làm thay đổi thứ tự ban đầu của kho sách.
Cách làm dùng một mảng đánh dấu kích thước n (số đầu sách) và một danh sách kết quả tối đa k phần tử, không thay đổi books; bộ nhớ phụ tốn O(n).

4. Big-O thời gian của bốn chức năng theo n
Chức năng 1 (xem kho sách): O(n) vì duyệt qua toàn bộ n đầu sách để tính tổng và in.
Chức năng 2 (nhập sách): O(n) vì phải tìm kiếm tuyến tính theo mã qua tối đa n đầu sách.
Chức năng 3 (bán sách): O(n) vì phải tìm kiếm tuyến tính theo mã qua tối đa n đầu sách.
Chức năng 4 (top k = 3 sách tồn nhiều nhất): O(n) vì lặp k lần, mỗi lần duyệt n đầu sách (k = 3 là hằng số nên k nhân n rút gọn thành O(n)).
