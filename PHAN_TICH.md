# Phân tích bài: Bảng giá rau củ Bách Hóa Xanh

## 1. Bài toán

Chương trình menu dòng lệnh quản lý bảng giá rau củ trong ngày: xem bảng giá tăng dần, thêm mặt hàng, đổi giá, xem k món rẻ nhất.

- **Dữ liệu:** bảng giá là một list các cặp `[tên, giá]`, giá là số nguyên tính bằng đồng/kg. Bảng luôn giữ thứ tự nhập; việc xếp theo giá chỉ làm trên bản chép.
- **Đầu vào:** mọi thứ người dùng gõ đều là chuỗi (lựa chọn menu, tên, giá, k).
- **Đầu ra:** các dòng `1. Hành lá - 8000 đ/kg`, các dòng xác nhận, hoặc `Lỗi: <thông báo>`.
- **Ràng buộc:** giá là số nguyên từ 1000 đến 500000; tên không trống và không trùng (không phân biệt hoa thường); k từ 1 đến số mặt hàng; sắp xếp phải tự viết bằng Selection sort, không dùng `sort()`, `sorted()`.

## 2. Luồng chương trình

`main.py` chỉ lo nhập, xuất; mọi kiểm tra và xử lý nằm trong `bang_gia.py`.

1. Tạo bảng giá mẫu bằng `make_items()`.
2. In menu, đọc lựa chọn (bỏ khoảng trắng hai đầu).
3. Theo lựa chọn:
   - `1`: gọi `sort_by_price(items)` rồi in từng dòng.
   - `2`: hỏi tên, hỏi giá, gọi `add_item`, in `Đã thêm <tên>`.
   - `3`: hỏi tên, hỏi giá mới, gọi `update_price`, in `Đã đổi giá <tên>: <cũ> -> <mới>`.
   - `4`: hỏi k, gọi `cheapest`, in k dòng.
   - `5`: in `Đang có <n> mặt hàng. Tạm biệt!` rồi dừng.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`
4. Nếu hàm nghiệp vụ ném `ValueError` thì in `Lỗi: <thông báo>`.
5. Quay lại bước 2 (trừ khi đã chọn `5`).

Chương trình hỏi đủ các ô nhập rồi mới kiểm tra, nên mỗi lượt chọn in menu đúng một lần và lỗi không làm chương trình dừng.

### Lưu đồ vòng lặp menu

```
            [Bắt đầu]
                |
        items = make_items()
                |
                v
  +-----> In menu, đọc choice
  |             |
  |             v
  |      <choice = "5"?> --Đúng--> In "Đang có n mặt hàng. Tạm biệt!" --> [Kết thúc]
  |             |
  |            Sai
  |             v
  |      <choice thuộc 1-4?> --Sai--> In "Lựa chọn không hợp lệ..." ------+
  |             |                                                         |
  |            Đúng                                                       |
  |             v                                                         |
  |      Đọc dữ liệu, gọi hàm nghiệp vụ                                   |
  |             |                                                         |
  |             v                                                         |
  |      <có ValueError?> --Đúng--> In "Lỗi: <thông báo>" ----------------+
  |             |                                                         |
  |            Sai                                                        |
  |             v                                                         |
  |      In kết quả                                                       |
  |             |                                                         |
  +-------------+<--------------------------------------------------------+
```

## 3. Giải thuật từng hàm

### `check_price(text)`

1. Bỏ khoảng trắng hai đầu.
2. Nếu chuỗi không phải toàn chữ số 0-9 thì báo lỗi. Bước này loại luôn chuỗi rỗng, số âm, số có dấu `+`, số thập phân, chữ, số có dấu phân cách.
3. Đổi sang số nguyên; nếu nằm ngoài 1000 đến 500000 thì báo lỗi.
4. Trả giá kiểu `int`.

### `find_index(items, name)` (tìm tuần tự)

1. Chuẩn hóa tên cần tìm: bỏ khoảng trắng hai đầu, đưa về chữ thường.
2. Duyệt i từ 0 đến hết bảng; nếu tên ở vị trí i (đã đưa về chữ thường) bằng tên cần tìm thì trả i.
3. Duyệt hết mà không thấy thì trả -1.

### `add_item(items, name, price_text)`

1. Bỏ khoảng trắng hai đầu của tên; tên rỗng thì báo `Tên mặt hàng không được để trống`.
2. `find_index` khác -1 thì báo `Mặt hàng đã có: <tên vừa nhập>`.
3. `check_price` kiểm tra giá.
4. Thêm cặp `[tên, giá]` vào cuối bảng, trả tên.

Việc thêm nằm sau cả ba bước kiểm tra, nên có lỗi thì bảng giữ nguyên.

### `update_price(items, name, price_text)`

1. `find_index` trả -1 thì báo `Không có mặt hàng <tên vừa nhập>`.
2. `check_price` kiểm tra giá mới.
3. Ghi nhớ giá cũ, gán giá mới vào đúng vị trí đó.
4. Trả `(tên gốc trong bảng, giá cũ, giá mới)`.

### `sort_by_price(items)` (Selection sort)

1. Chép từng cặp của `items` sang list mới `result`; gọi n là số cặp.
2. Cho i chạy từ 0 đến n-2:
   1. Đặt `smallest = i`.
   2. Cho j chạy từ i+1 đến n-1: nếu cặp j "nhỏ hơn" cặp `smallest` thì `smallest = j`. Cặp a nhỏ hơn cặp b khi giá của a thấp hơn, hoặc hai giá bằng nhau và tên của a đứng trước.
   3. Nếu `smallest` khác i thì đổi chỗ hai cặp ở vị trí i và `smallest`.
3. Trả `result`.

Sau lượt i, các vị trí 0 đến i đã là i+1 cặp nhỏ nhất, đúng thứ tự.

```
              [Bắt đầu]
                  |
     result = bản chép từng cặp; n = số cặp; i = 0
                  |
                  v
  +-------> <i < n-1?> --Sai--> Trả result --> [Kết thúc]
  |               |
  |              Đúng
  |               v
  |      smallest = i; j = i+1
  |               |
  |               v
  |  +----> <j < n?> --Sai--> <smallest khác i?> --Đúng--> Đổi chỗ result[i], result[smallest]
  |  |            |                   |                                 |
  |  |           Đúng                Sai                                |
  |  |            v                   +----------------+----------------+
  |  |  <result[j] nhỏ hơn                             |
  |  |   result[smallest]?>                            v
  |  |      |           |                          i = i + 1
  |  |     Đúng        Sai                             |
  |  |      v           |                              |
  |  |  smallest = j    |                              |
  |  |      |           |                              |
  |  |      v           v                              |
  |  +---- j = j + 1 <--+                              |
  |                                                    |
  +----------------------------------------------------+
```

### `cheapest(items, k_text)`

1. Bỏ khoảng trắng hai đầu; chuỗi không phải toàn chữ số, hoặc k ngoài khoảng 1 đến số mặt hàng, thì báo `Số mặt hàng phải từ 1 đến <số mặt hàng>`.
2. Gọi `sort_by_price(items)` và trả k cặp đầu.

## 4. Chạy tay Selection sort trên dữ liệu mẫu

Bảng ban đầu (n = 5), viết gọn giá theo nghìn đồng:

| Vị trí | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Cặp | Cải ngọt 18 | Cà chua 25 | Hành lá 8 | Khoai tây 32 | Cà rốt 22 |

| Lượt i | Các lần so sánh (j với `smallest`) | `smallest` cuối lượt | Đổi chỗ | Bảng sau lượt |
| --- | --- | --- | --- | --- |
| 0 | 25<18 sai; 8<18 đúng; 32<8 sai; 22<8 sai | 2 (Hành lá) | 0 và 2 | **Hành lá 8**, Cà chua 25, Cải ngọt 18, Khoai tây 32, Cà rốt 22 |
| 1 | 18<25 đúng; 32<18 sai; 22<18 sai | 2 (Cải ngọt) | 1 và 2 | **Hành lá 8, Cải ngọt 18**, Cà chua 25, Khoai tây 32, Cà rốt 22 |
| 2 | 32<25 sai; 22<25 đúng | 4 (Cà rốt) | 2 và 4 | **Hành lá 8, Cải ngọt 18, Cà rốt 22**, Khoai tây 32, Cà chua 25 |
| 3 | 25<32 đúng | 4 (Cà chua) | 3 và 4 | **Hành lá 8, Cải ngọt 18, Cà rốt 22, Cà chua 25**, Khoai tây 32 |

Phần in đậm là phần đã xếp xong. Tổng cộng 4 + 3 + 2 + 1 = 10 lần so sánh và 4 lần đổi chỗ. Kết quả khớp với màn hình chức năng 1: `1. Hành lá - 8000 đ/kg` ... `5. Khoai tây - 32000 đ/kg`.

## 5. Số phép so sánh: n(n-1)/2

Ở lượt i, vòng trong so cặp `smallest` với mọi cặp đứng sau vị trí i, tức n-1-i lần:

| Lượt i | 0 | 1 | ... | n-2 |
| --- | --- | --- | --- | --- |
| Số lần so sánh | n-1 | n-2 | ... | 1 |

Tổng: (n-1) + (n-2) + ... + 1 = n(n-1)/2.

- Với n = 5: 5 x 4 / 2 = 10, đúng bằng số đếm ở bảng chạy tay.
- Con số này không phụ thuộc dữ liệu: bảng đã xếp sẵn hay xếp ngược đều so đủ n(n-1)/2 lần, vì vòng trong luôn duyệt hết phần chưa xếp mới biết cặp nào nhỏ nhất.
- Số lần đổi chỗ thì ít: mỗi lượt nhiều nhất một lần, tổng nhiều nhất n-1 lần.
- Số phép so sánh tăng theo n bình phương: n gấp đôi thì thời gian gấp khoảng bốn. Với 2.000 mặt hàng là 1.999.000 lần so sánh, chạy thử mất khoảng 0,1 giây; bảng giá rau củ một cửa hàng chỉ vài chục đến vài trăm món nên cách này đủ nhanh.

## 6. Vì sao phải chép từng cặp

Bảng giá là list chứa các list con. Có ba cách "chép", chỉ cách thứ ba đúng yêu cầu:

| Cách | Điều xảy ra |
| --- | --- |
| `result = items` | Không chép gì, hai tên cùng chỉ một list. Xếp `result` là xếp luôn bảng gốc, mất thứ tự nhập. |
| `result = items[:]` | List ngoài là mới, nhưng các cặp bên trong vẫn dùng chung. Xếp thì bảng gốc không đổi thứ tự, nhưng sửa `result[0][1] = 1` sẽ đổi luôn giá trong bảng gốc. |
| `result = [[name, price] for name, price in items]` | List ngoài mới và từng cặp cũng mới. Kết quả độc lập hoàn toàn với bảng gốc. |

Đề yêu cầu trả list MỚI và không sửa `items`, nên hàm dùng cách thứ ba. Tên và giá là chuỗi và số nguyên, không sửa tại chỗ được, nên chép đến mức từng cặp là đủ.

## 7. Thông báo lỗi và thứ tự kiểm tra

| Trường hợp | Thông báo (`ValueError`) |
| --- | --- |
| Giá không phải số nguyên từ 1000 đến 500000 | `Giá phải là số nguyên từ 1000 đến 500000` |
| Tên trống khi thêm | `Tên mặt hàng không được để trống` |
| Thêm mặt hàng đã có | `Mặt hàng đã có: <tên vừa nhập>` |
| Đổi giá mặt hàng không có | `Không có mặt hàng <tên vừa nhập>` |
| k ngoài khoảng 1 đến số mặt hàng | `Số mặt hàng phải từ 1 đến <số mặt hàng>` |

- Khi thêm: tên trống, rồi tên trùng, rồi giá sai.
- Khi đổi giá: không có mặt hàng, rồi giá sai.

## 8. Các tệp và cách chạy

| Tệp | Nội dung |
| --- | --- |
| `bang_gia.py` | Các hàm nghiệp vụ |
| `main.py` | Vòng lặp menu dòng lệnh |
| `kiem_tra.py` | Bộ tự kiểm tra gốc của đề (giữ nguyên, không sửa) |
| `kiem_tra_them.py` | Bộ kiểm tra bổ sung tự viết |

Cần Python 3, không cần cài thêm thư viện. Chạy trong thư mục của bài:

```
python main.py            # dùng chương trình
python kiem_tra.py        # bộ kiểm tra gốc của đề
python kiem_tra_them.py   # 7 mục kiểm tra bổ sung
```

## 9. Kết quả kiểm tra

- `kiem_tra.py` (tệp gốc của đề): ___/4 mục đạt
- `kiem_tra_them.py`: 7/7 mục đạt