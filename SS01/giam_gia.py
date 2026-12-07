"""Áp dụng giảm giá hàng loạt cho gian hàng trên Shopee."""


def discounted_price(price, percent):
    """Trả về giá sau khi giảm percent%: làm tròn xuống đến nghìn đồng, không thấp hơn 1.000đ (xem đề, mục 2.1)."""
    # kiểm tra phần trăm giảm có hợp lệ hay không
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")
    # Tính giá sau giảm bằng phép chia nguyên để tránh sai số số thực
    raw_price = price * (100 - percent) // 100
    # Làm tròn xuống đến bội số gần nhất của 1.000đ
    rounded_price = (raw_price // 1000) * 1000
    return max(1000, rounded_price)


def apply_discount_in_place(prices, percent):
    """Giảm giá ngay trên list prices, không tạo list mới, không trả về gì (xem đề, mục 2.2)."""
    # duyệt để sửa trực tiếp từng phần tử trong list prices
    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i],percent)


def discounted_copy(prices, percent):
    """Trả về list mới chứa giá sau giảm; list prices giữ nguyên (xem đề, mục 2.3)."""
    # tạo list mới để lưu kết quả xem trước, giữ nguyên list prices ban đầu
    result = []
    for price in prices:
        result.append(discounted_price(price, percent))
    return result


def total_after_discount(prices, percent):
    """Trả về tổng tiền nếu mua mỗi sản phẩm một cái sau khi giảm, không tạo list nào (xem đề, mục 2.4)."""
    # biến int lưu tổng tiền sau giảm
    total_amount = 0
    for price in prices:
        # Cộng giá sau giảm của từng sản phẩm vào biến tổng
        total_amount += discounted_price(price, percent)
    return total_amount


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]
    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))
    preview = discounted_copy(prices, 15)
    print("Xem trước:", preview, "| giá gốc:", prices)
    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))
    print("Áp dụng tại chỗ trả về:", apply_discount_in_place(prices, 15))
    print("Giá sau khi áp dụng:", prices)
    print("Gian hàng trống:", discounted_copy([], 15), total_after_discount([], 15))
    try:
        discounted_copy(prices, 95)
    except ValueError as error:
        print("Giảm 95%:", error)
