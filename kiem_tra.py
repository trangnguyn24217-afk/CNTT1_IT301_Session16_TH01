"""Kiểm tra bổ sung (ngoài kiem_tra.py). Chạy trong thư mục của bài: python kiem_tra_them.py"""
import os
import random
import subprocess
import sys

import bang_gia
from bang_gia import make_items, check_price, find_index, add_item, update_price, sort_by_price, cheapest

PRICE_ERROR = "Giá phải là số nguyên từ 1000 đến 500000"


def raises(message, task):
    try:
        task()
    except ValueError as error:
        assert str(error) == message, f'báo "{error}", cần "{message}"'
        return
    raise AssertionError(f'phải báo ValueError("{message}")')


def run_main(keys, seconds=10):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, "main.py"], input="\n".join(keys) + "\n", capture_output=True,
                       text=True, encoding="utf-8", timeout=seconds, env=env)
    assert "Traceback" not in r.stderr, "main.py dừng vì lỗi: " + r.stderr.strip().split("\n")[-1]
    return r.stdout


def in_order(out, lines):
    pos = 0
    for line in lines:
        k = out.find(line, pos)
        assert k >= 0, f'không thấy "{line}" (hoặc xuất hiện sai thứ tự)'
        pos = k + len(line)


def check_price_edges():
    assert check_price("1000") == 1000 and check_price("500000") == 500000, "hai đầu mút phải hợp lệ"
    assert check_price(" 2000 ") == 2000, "bỏ khoảng trắng hai đầu"
    assert type(check_price("2000")) is int, "phải trả số nguyên"
    for bad in ("999", "500001", "0", "1e4", "+2000", "1 000", "1,000", "2000đ", "10.0", "   ", "²000"):
        raises(PRICE_ERROR, lambda: check_price(bad))


def check_find():
    items = make_items()
    assert find_index(items, "Cải ngọt") == 0 and find_index(items, "Cà rốt") == 4
    assert find_index(items, "  KHOAI TÂY  ") == 3 and find_index(items, "hành LÁ") == 2
    assert find_index(items, "Hành") == -1, "phải khớp cả tên, không khớp một phần"
    assert find_index(items, "") == -1 and find_index([], "Cà chua") == -1


def check_add_keeps_table():
    items = make_items()
    snapshot = [p[:] for p in items]
    raises("Mặt hàng đã có: cà RỐT", lambda: add_item(items, "  cà RỐT ", "20000"))
    raises("Tên mặt hàng không được để trống", lambda: add_item(items, "", "20000"))
    raises("Tên mặt hàng không được để trống", lambda: add_item(items, "  ", "abc"))
    raises("Mặt hàng đã có: Cà chua", lambda: add_item(items, "Cà chua", "abc"))
    raises(PRICE_ERROR, lambda: add_item(items, "Su hào", "999"))
    assert items == snapshot, "thêm lỗi thì bảng phải giữ nguyên"
    assert add_item(items, "Su hào", " 1000 ") == "Su hào" and items[-1] == ["Su hào", 1000]
    assert add_item(items, "Bí xanh", "500000") == "Bí xanh" and len(items) == 7
    raises("Mặt hàng đã có: su hào", lambda: add_item(items, "su hào", "5000"))


def check_update_keeps_table():
    items = make_items()
    snapshot = [p[:] for p in items]
    raises(PRICE_ERROR, lambda: update_price(items, "Cà chua", "500001"))
    raises(PRICE_ERROR, lambda: update_price(items, "Cà chua", ""))
    raises("Không có mặt hàng Mướp", lambda: update_price(items, "Mướp", "abc"))
    raises("Không có mặt hàng ", lambda: update_price(items, "   ", "5000"))
    assert items == snapshot, "đổi giá lỗi thì bảng phải giữ nguyên"
    assert update_price(items, "  HÀNH LÁ ", " 9000 ") == ("Hành lá", 8000, 9000)
    assert update_price(items, "Hành lá", "9000") == ("Hành lá", 9000, 9000), "đổi sang đúng giá cũ vẫn được"
    assert items[2] == ["Hành lá", 9000] and len(items) == 5, "chỉ đổi giá, không đổi tên hay vị trí"


def check_sort_more():
    items = make_items()
    out = sort_by_price(items)
    out[0][1] = 1
    out.append(["Thử", 1000])
    assert items == make_items(), "sửa kết quả không được ảnh hưởng bảng gốc"
    assert sort_by_price([["Bầu", 5000]]) == [["Bầu", 5000]]
    up = [["A", 1000], ["B", 2000], ["C", 3000]]
    assert sort_by_price(up) == up and sort_by_price(up[::-1]) == up
    rng = random.Random(7)
    for n in (2, 3, 10, 57, 300):
        data = [["MH%03d" % rng.randint(0, 999), rng.randint(1, 8) * 1000] for _ in range(n)]
        before = [p[:] for p in data]
        assert sort_by_price(data) == sorted(data, key=lambda p: (p[1], p[0])), f"sai với {n} mặt hàng"
        assert data == before
    src = open(bang_gia.__file__, encoding="utf-8").read().split('"""', 2)[-1]
    assert "sorted(" not in src and ".sort(" not in src and "min(" not in src, "phải tự viết Selection sort"


def check_cheapest_more():
    items = make_items()
    assert cheapest(items, "1") == [["Hành lá", 8000]]
    assert cheapest(items, "5") == sort_by_price(items)
    assert items == make_items(), "không được sửa bảng gốc"
    for bad in ("2.0", "1 2", "+2", "hai", "  "):
        raises("Số mặt hàng phải từ 1 đến 5", lambda: cheapest(items, bad))
    add_item(items, "Bí đỏ", "1000")
    assert cheapest(items, "6")[0] == ["Bí đỏ", 1000]
    raises("Số mặt hàng phải từ 1 đến 6", lambda: cheapest(items, "7"))
    twins = [["Xà lách", 20000], ["Bầu", 20000], ["Mướp", 20000]]
    assert cheapest(twins, "2") == [["Bầu", 20000], ["Mướp", 20000]], "cùng giá thì theo tên"


def check_cli_more():
    out = run_main(["", " 4 ", "5", "2", "   ", "5000", "3", " KHOAI TÂY ", "abc", "3", "khoai tây", "1000",
                    "1", "2", "Su Su", "500000", "4", "x", "1", "abc", "0", " 5 "])
    in_order(out, [
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "1. Hành lá - 8000 đ/kg", "5. Khoai tây - 32000 đ/kg",
        "Lỗi: Tên mặt hàng không được để trống",
        "Lỗi: Giá phải là số nguyên từ 1000 đến 500000",
        "Đã đổi giá Khoai tây: 32000 -> 1000",
        "1. Khoai tây - 1000 đ/kg", "2. Hành lá - 8000 đ/kg", "5. Cà chua - 25000 đ/kg",
        "Đã thêm Su Su",
        "Lỗi: Số mặt hàng phải từ 1 đến 6",
        "1. Khoai tây - 1000 đ/kg", "6. Su Su - 500000 đ/kg",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Đang có 6 mặt hàng. Tạm biệt!",
    ])
    assert out.count("Tạm biệt!") == 1 and out.rstrip().endswith("Tạm biệt!"), "sau khi Thoát không in gì thêm"
    assert out.count("===== BÁCH HÓA XANH") == 12, "mỗi lượt chọn phải in menu đúng một lần"


CHECKS = [
    ("check_price: đầu mút, khoảng trắng, dạng số lạ", check_price_edges),
    ("find_index: hoa thường, khoảng trắng, không có", check_find),
    ("add_item: thứ tự báo lỗi, lỗi thì bảng giữ nguyên", check_add_keeps_table),
    ("update_price: lỗi thì bảng giữ nguyên, giữ tên gốc", check_update_keeps_table),
    ("sort_by_price: bản chép độc lập, so với đáp án ngẫu nhiên", check_sort_more),
    ("cheapest: k = 1, k = tất cả, giới hạn đổi theo bảng", check_cheapest_more),
    ("main.py: kịch bản phím thứ hai", check_cli_more),
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        try:
            check()
            print("ĐẠT      |", name)
            passed += 1
        except NotImplementedError:
            print("CHƯA LÀM |", name)
        except AssertionError as error:
            print("CHƯA ĐẠT |", name, "-", error)
        except Exception as error:
            print("LỖI      |", name, "-", type(error).__name__, error)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")