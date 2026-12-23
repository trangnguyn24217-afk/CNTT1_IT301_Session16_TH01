# Bảng giá rau củ Bách Hóa Xanh

Chương trình menu dòng lệnh quản lý bảng giá rau củ trong ngày: xem bảng giá tăng dần, thêm mặt hàng, đổi giá, xem k món rẻ nhất.

## Các tệp

| Tệp | Nội dung |
| --- | --- |
| `bang_gia.py` | Các hàm nghiệp vụ |
| `main.py` | Vòng lặp menu dòng lệnh |
| `kiem_tra.py` | Bộ tự kiểm tra của đề (không sửa) |
| `kiem_tra_them.py` | Bộ kiểm tra bổ sung |

## Cách chạy

Cần Python 3, không cần cài thêm thư viện. Chạy trong thư mục của bài:

```
python main.py            # dùng chương trình
python kiem_tra.py        # 4 mục kiểm tra của đề
python kiem_tra_them.py   # 7 mục kiểm tra bổ sung
```

## Menu

```
===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====
1. Xem bảng giá (thấp đến cao)
2. Thêm mặt hàng
3. Đổi giá
4. Xem k món rẻ nhất
5. Thoát
```

Nhập sai dữ liệu thì chương trình in `Lỗi: <thông báo>` rồi quay lại menu. Lựa chọn ngoài 1-5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## Các hàm trong `bang_gia.py`

Bảng giá là list các cặp `[tên, giá]` (giá tính bằng đồng/kg).

| Hàm | Việc làm | Trả về |
| --- | --- | --- |
| `make_items()` | Dữ liệu mẫu 5 mặt hàng | list các cặp |
| `check_price(text)` | Kiểm tra giá là số nguyên từ 1000 đến 500000 | giá kiểu `int` |
| `find_index(items, name)` | Tìm mặt hàng theo tên, không phân biệt hoa thường, bỏ khoảng trắng hai đầu | vị trí, hoặc `-1` |
| `add_item(items, name, price_text)` | Thêm mặt hàng mới vào cuối bảng | tên đã bỏ khoảng trắng |
| `update_price(items, name, price_text)` | Đổi giá mặt hàng đã có | `(tên, giá cũ, giá mới)` |
| `sort_by_price(items)` | Xếp giá tăng dần, cùng giá thì theo tên | list MỚI, bảng gốc giữ nguyên |
| `cheapest(items, k_text)` | Lấy k mặt hàng rẻ nhất | list k cặp, tăng dần |

## Thông báo lỗi (`ValueError`)

| Trường hợp | Thông báo |
| --- | --- |
| Giá không phải số nguyên từ 1000 đến 500000 | `Giá phải là số nguyên từ 1000 đến 500000` |
| Tên trống khi thêm | `Tên mặt hàng không được để trống` |
| Thêm mặt hàng đã có | `Mặt hàng đã có: <tên vừa nhập>` |
| Đổi giá mặt hàng không có | `Không có mặt hàng <tên vừa nhập>` |
| k ngoài khoảng 1 đến số mặt hàng | `Số mặt hàng phải từ 1 đến <số mặt hàng>` |

## Cách làm

- **Sắp xếp:** Selection sort tự viết, không dùng `sort()` hay `sorted()`. Mỗi lượt tìm cặp nhỏ nhất trong phần chưa xếp (so giá trước, cùng giá thì so tên) rồi đổi chỗ lên đầu. Hàm chép bảng ra list mới trước khi xếp nên bảng gốc không đổi. 2.000 mặt hàng xếp xong trong dưới 3 giây.
- **Kiểm tra giá và k:** chỉ nhận chuỗi toàn chữ số sau khi bỏ khoảng trắng hai đầu, nên số âm, số thập phân, chữ và chuỗi rỗng đều bị từ chối.
- **Thứ tự báo lỗi khi thêm:** tên trống, rồi tên trùng, rồi giá sai.
- **Thứ tự báo lỗi khi đổi giá:** không có mặt hàng, rồi giá sai.
- **Khi có lỗi:** bảng giá giữ nguyên, không thêm hay sửa dở dang.
- **Trong menu:** chương trình hỏi đủ tên và giá rồi mới kiểm tra.

## Kết quả kiểm tra

- `kiem_tra.py`: 4/4 mục đạt
- `kiem_tra_them.py`: 7/7 mục đạt