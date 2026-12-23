"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    text = str(text).strip()
    # isdigit() loại luôn chuỗi rỗng, số âm, số thập phân và chữ
    if not (text.isascii() and text.isdigit()) or not 1000 <= int(text) <= 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return int(text)


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    key = name.strip().casefold()
    for i in range(len(items)):
        if items[i][0].casefold() == key:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    name = name.strip()
    if name == "":
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, name) != -1:
        raise ValueError("Mặt hàng đã có: " + name)
    price = check_price(price_text)
    items.append([name, price])
    return name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    i = find_index(items, name)
    if i == -1:
        raise ValueError("Không có mặt hàng " + name.strip())
    new_price = check_price(price_text)
    old_price = items[i][1]
    items[i][1] = new_price
    return (items[i][0], old_price, new_price)


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    result = [[name, price] for name, price in items]  # bản chép, bảng gốc giữ nguyên
    n = len(result)
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            a, b = result[j], result[smallest]
            if a[1] < b[1] or (a[1] == b[1] and a[0] < b[0]):
                smallest = j
        if smallest != i:
            result[i], result[smallest] = result[smallest], result[i]
    return result


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    text = str(k_text).strip()
    if not (text.isascii() and text.isdigit()) or not 1 <= int(text) <= len(items):
        raise ValueError("Số mặt hàng phải từ 1 đến %d" % len(items))
    return sort_by_price(items)[:int(text)]