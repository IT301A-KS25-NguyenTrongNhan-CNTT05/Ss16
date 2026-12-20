# Phân tích và Thiết kế: Hệ thống gom đơn thuốc Nhà thuốc An Khang

## 1. Input / Output từng chức năng

| Chức năng | Input | Output thường | Output khi gặp bẫy / lỗi |
| --- | --- | --- | --- |
| **1. Tạo đơn** | Số điện thoại (`str`), chuỗi thuốc dạng `MÃ xSỐ, ...` (`str`) | Trả về mã đơn `DTxxxx`, lưu vào `orders` và `by_phone` | - SĐT sai -> `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Thiếu `x`, số lượng `0`/`11`, mã sai độ dài/ký tự lạ, dòng rỗng -> `Dòng thuốc sai dạng: <phần sai>`<br>- Thuốc lặp (không phân biệt hoa/thường, vd `PARA` và `para`) -> `Thuốc lặp trong đơn: <MÃ>` |
| **2. Tra cứu theo khách** | Số điện thoại (`str`), lựa chọn phụ `1` hoặc `2` | - Chọn `1`: Danh sách mã đơn theo thứ tự tạo<br>- Chọn `2`: Mã thuốc và tổng số lượng cao nhất (bằng nhau lấy thuốc xuất hiện trước) | - SĐT sai -> `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Khách chưa có đơn hoặc đã hủy hết đơn -> `Khách <số> chưa có đơn` |
| **3. Hủy đơn** | Mã đơn `DTxxxx` (`str`) | Xóa đơn khỏi `orders` và `by_phone` (nếu hết đơn thì xóa key SĐT) | - Đơn không tồn tại hoặc đã bị hủy trước đó -> `Không có đơn <MÃ>` |
| **4. Thoát** | Chọn `4` | In lời chào và kết thúc vòng lặp chương trình | Chọn ngoài `1-4` -> báo lỗi và in lại menu |

---

## 2. Luồng chương trình (Mã giả)

```text
Khởi tạo book = make_book()
Lặp vô hạn:
    In menu chính (1-4)
    Đọc lựa chọn choice
    Nếu choice == "1":
        Nhập phone, raw_items
        Gọi create_order(book, phone, raw_items) -> in mã đơn hoặc bắt ValueError in lỗi
    Ngược lại nếu choice == "2":
        Nhập phone, sub_choice
        Nếu sub_choice == "1": gọi get_orders_by_phone -> in danh sách
        Nếu sub_choice == "2": gọi get_top_medicine -> in thuốc mua nhiều nhất
        (Bắt ValueError in lỗi)
    Ngược lại nếu choice == "3":
        Nhập order_id
        Gọi cancel_order(book, order_id) -> in kết quả hoặc bắt ValueError in lỗi
    Ngược lại nếu choice == "4":
        Thoát vòng lặp
    Ngược lại:
        Báo lựa chọn không hợp lệ