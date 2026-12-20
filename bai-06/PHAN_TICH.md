# Phân tích và Thiết kế: Hasaki Cart Merge CLI

## 1. Input / Output từng chức năng

| Chức năng | Input | Output thường | Output khi gặp bẫy / lỗi |
| --- | --- | --- | --- |
| **1. Xem giỏ** | Không | Chuỗi dạng `SKU xSỐ, ...` theo thứ tự thêm lần đầu | Giỏ trống -> `Giỏ hàng trống.` |
| **2. Thêm sản phẩm** | Dòng dạng `SKU xSỐ` (`str`) | Cộng dồn nếu trùng (giữ vị trí cũ), in `Giỏ có <SKU> x<SỐ>.` | - Thiếu `x`, SKU quá ngắn/dài/ký tự lạ, số lượng `0`, `51`, thập phân, dòng rỗng -> `Dòng sản phẩm sai dạng: <dòng>`<br>- Tổng sau khi cộng > 50 -> `Mỗi sản phẩm tối đa 50 cái: <SKU>` (giữ nguyên số lượng cũ) |
| **3. Bỏ sản phẩm** | `SKU` (`str`, không phân biệt hoa thường) | Xóa SKU khỏi giỏ, in `Đã bỏ <SỐ> sản phẩm.` | SKU không tồn tại trong giỏ -> `Giỏ không có <SKU>` |
| **4. Dán nhiều dòng** | Chuỗi các dòng cách nhau `;` | Kiểm tra tất cả trước, hợp lệ mới gộp, in `Đã gộp <k> dòng. Giỏ có <m> sản phẩm.` | Có ít nhất 1 dòng sai hoặc vượt 50 -> báo lỗi dòng đầu tiên bị lỗi, **giỏ hàng không thay đổi** |
| **5. Đo bộ nhớ** | Không (mặc định `n = 1000, 10000, 100000`) | Bảng `n \| list (byte) \| set (byte) \| dict (byte)` dùng `sys.getsizeof` | Không |
| **6. Thoát** | Chọn `6` | In `Đã lưu giỏ hàng. Tạm biệt!` và kết thúc chương trình | Nhập ngoài `1-6` -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

---

## 2. Luồng chương trình (Mã giả)

```text
Khởi tạo cart = {"SRM0101": 2, "TONER22": 1}
Lặp vô hạn:
    In menu chính (1-6)
    Đọc choice
    1 -> In format_cart(cart)
    2 -> Nhập raw_line -> gọi add_item(cart, raw_line) -> in kết quả hoặc ValueError
    3 -> Nhập raw_sku -> gọi remove_item(cart, raw_sku) -> in kết quả hoặc ValueError
    4 -> Nhập raw_text -> gọi merge_lines(cart, raw_text) -> in kết quả hoặc ValueError
    5 -> Gọi memory_report((1000, 10000, 100000)) -> in bảng
    6 -> In lời chào và break
    Khác -> Báo lựa chọn không hợp lệ