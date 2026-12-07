# Phân tích và thiết kế: giảm giá hàng loạt

## 1. Input / Output

| Hàm                                        | Đầu vào (kiểu dữ liệu)          | Trả về khi hợp lệ | Trả về / báo lỗi trong các bẫy |
| ------------------------------------------ | ------------------------------- | ----------------- | ------------------------------ |
| `discounted_price(price, percent)`         | price: int, percent: int        | int               | ValueError                     |
| `apply_discount_in_place(prices, percent)` | prices: list[int], percent: int | None              | ValueError                     |
| `discounted_copy(prices, percent)`         | price: list[int], percent: int  | list[int]         | ValueError                     |
| `total_after_discount(prices, percent)`    | list[int], percent: int         | int               | ValueError                     |

## 2. Công thức làm tròn xuống đến nghìn đồng

| Giá gốc | Giảm 15% | Sau làm tròn |
| ------- | -------- | ------------ |
| 259.000 | 220.150  | 220.000      |
| 99.000  | 84.150   | 84.000       |
| 1.500   | 1.275    | 1.000        |

## 3. Hình các list trong bộ nhớ sau mỗi hàm

List ban đầu (**1 list** trong bộ nhớ):

prices = [259000, 99000, 1490000, 1500]

1. Sau `preview = discounted_copy(prices, 15)` — **2 list** trong bộ nhớ:

prices  = [259000, 99000, 1490000, 1500]  (list gốc giữ nguyên)
preview = [220000, 84000, 1266000, 1000]  (list mới do result trả về)

2. Sau `total_after_discount(prices, 15)` — **1 list** trong bộ nhớ:

prices                           = [259000, 99000, 1490000, 1500]  (list gốc giữ nguyên)
giá trị trả về (từ total_amount) = 1571000                          (chỉ là 1 số nguyên, không tạo list)

3. Sau `apply_discount_in_place(prices, 15)` — **1 list** trong bộ nhớ:

prices         = [220000, 84000, 1266000, 1000]  (sửa trực tiếp trên list cũ)
giá trị trả về = None

## 4. Độ phức tạp

| Hàm                       | Thời gian | Bộ nhớ phụ |
| ------------------------- | --------- | ---------- |
| `discounted_price`        | O(1)      | O(1)       |
| `apply_discount_in_place` | O(n)      | O(1)       |
| `discounted_copy`         | O(n)      | O(n)       |
| `total_after_discount`    | O(n)      | O(1)       |

Vì sao màn hình "Áp dụng" không dùng discounted_copy rồi gán đè:
1.Tốn gấp đôi bộ nhớ tạm thời (cấp phát thêm list 200.000 phần tử, bộ nhớ phụ là 𝑂(𝑛) thay vì 𝑂(1)).
2.Nếu có biến/thành phần khác trong chương trình đang cùng tham chiếu tới list prices gốc, việc gán đè prices = discounted_copy(...) chỉ đổi tham chiếu cục bộ chứ không cập nhật dữ liệu cho các nơi khác đang giữ list gốc.

## 5. Số lần kiểm tra percent; list có bị giảm giá dở dang không
