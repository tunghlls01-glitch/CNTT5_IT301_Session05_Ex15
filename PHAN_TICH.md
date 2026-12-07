# Phản biện mã do AI viết về mảng động lưu đơn giao ghép

## 1. Các bộ dữ liệu thử

Mảng ban đầu được tạo bằng `append`. Cột “Kết quả đúng” là kết quả tính tay trước khi chạy. Với các dòng xóa, `remove_all_fast` cũng cho cùng kết quả ở cột cuối.

| Bộ | Dữ liệu | Phương thức | Kết quả đúng | Kết quả của mã gốc | Đúng / Sai | Sau khi sửa |
|---|---|---|---|---|---|---|
| 1 | Có `[A]`, thêm 10 đơn từ `B1` đến `B10`. | `extend` | Có 11 đơn theo thứ tự `[A, B1, …, B10]`. | Báo `IndexError`, mới thêm được `B1`. | Sai | Có đủ 11 đơn theo thứ tự. |
| 2 | Mảng rỗng, thêm `[A, B, C]`. | `extend` | Có `[A, B, C]`. | Báo `IndexError`, chỉ có `[A, B]`. | Sai | Có `[A, B, C]`. |
| 3 | Mảng rỗng, tìm `X`. | `index_of` | Báo `ValueError`. | Trả `-1`. | Sai | Báo `ValueError`. |
| 4 | Có `[B, A, A]`, tìm `A`. | `index_of` | Trả vị trí `1`. | Trả `1`. | Đúng | Trả `1`. |
| 5 | Có `[A, A]`, xóa `A`. | `remove_all` | Trả `2`, còn `[]`. | Trả `1`, còn `[A]`. | Sai | Trả `2`, còn `[]`. |
| 6 | Có `[B, A, A]`, xóa `A`. | `remove_all` | Trả `2`, còn `[B]`. | Trả `1`, còn `[B, A]`. | Sai | Trả `2`, còn `[B]`. |
| 7 | Có `[B, C]`, xóa `A`. | `remove_all` | Trả `0`, còn `[B, C]`. | Trả `0`, còn `[B, C]`. | Đúng | Trả `0`, còn `[B, C]`. |
| 8 | Có 20.000 đơn `B` rồi đến 20.000 đơn `A`, xóa `A`. | `remove_all` | Trả `20000`, còn 20.000 đơn `B`. | Trả `10000`, còn 20.000 đơn `B` và 10.000 đơn `A`. | Sai | Trả `20000`, còn 20.000 đơn `B`. |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu nhỏ nhất | Dòng trong mã gốc | Nguyên nhân |
|---|---|---|---|
| Thêm lô lớn bị lỗi | Bộ 2 | Dòng 45 `self._resize(2 * self._capacity)` và dòng 47 ghi vào mảng. | Sức chứa từ 1 chỉ tăng lên 2. Khi ghi đơn thứ ba thì hết ô. |
| Tìm mã không có trả sai | Bộ 3 | Dòng 55 `return -1`. | Đề yêu cầu báo lỗi `ValueError` khi không tìm thấy. |
| Xóa sót mã trùng liền nhau | Bộ 5 | Dòng 65 `j += 1`. | Sau `pop(j)`, đơn phía sau vừa dời vào ô `j`. Tăng `j` ngay sẽ bỏ qua ô đó. |

### Chạy tay lỗi 1

Thêm `[A, B, C]` vào mảng rỗng. Cột vị trí ghi lấy từ `_size` trước khi ghi.

| Bước | Vị trí ghi | `_size` | `_capacity` | `_data` |
|---|---:|---:|---:|---|
| Ban đầu | — | 0 | 1 | `[None]` |
| Tăng gấp đôi sức chứa | — | 0 | 2 | `[None, None]` |
| Ghi A | 0 | 1 | 2 | `[A, None]` |
| Ghi B | 1 | 2 | 2 | `[A, B]` |
| Ghi C, báo `IndexError` | 2 | 2 | 2 | `[A, B]` |

### Chạy tay lỗi 2

Tìm `X` trong mảng rỗng. `range(0)` không có lượt nào nên chưa có giá trị `j`.

| Bước | `j` | `_size` | `_capacity` | `_data` |
|---|---|---:|---:|---|
| Vào hàm | — | 0 | 1 | `[None]` |
| Đi qua vòng lặp và trả `-1` | — | 0 | 1 | `[None]` |

### Chạy tay lỗi 3

Xóa `A` khỏi `[A, A]`.

| Bước | `j` | `_size` | `_capacity` | `_data` |
|---|---:|---:|---:|---|
| Bắt đầu đọc ô đầu | 0 | 2 | 2 | `[A, A]` |
| `pop(0)` xóa một đơn và dời đơn thứ hai sang trái | 0 | 1 | 2 | `[A, None]` |
| Tăng `j`, vòng lặp dừng vì `j = _size` | 1 | 1 | 2 | `[A, None]` |

## 3. Độ phức tạp thật của remove_all

Nếu mảng đang có `s` đơn và xóa ở vị trí `j`, hàm `pop(j)` phải dời `s - j - 1` đơn nằm phía sau. Muốn biết tổng số lần dời thì cộng con số này sau từng lần xóa.

Nếu ban đầu có `n` đơn và cả `m` lần xóa đều ở vị trí 0, số lần dời là `(n - 1) + (n - 2) + … + (n - m)`, bằng `m(2n - m - 1) / 2`. Khi có nhiều đơn phải xóa, thời gian xấu nhất là `O(n²)`. Chỉ duyệt ngoài một lượt vẫn có thể tốn nhiều thời gian vì mỗi lần `pop` lại dời các đơn phía sau.

Với bộ số 8, mã gốc xóa được 10.000 đơn và `moves` ghi nhận 100.000.000 lần dời. Hàm `remove_all` đã sửa xóa đủ 20.000 đơn và ghi nhận 199.990.000 lần dời. Cụ thể, phần đuôi có 20.000 đơn cần xóa, nên bản đã sửa dời `19.999 + 19.998 + … + 0` lần.

Lần đo dùng Python 3.12.10 trên Windows 11, máy dùng Intel Core i7-13620H. Thời gian chỉ tính lúc gọi hàm xóa, sau khi đã tạo mảng.

| Phương thức | 40.000 đơn |
|---|---:|
| `remove_all` gốc | 11,69 giây |
| `remove_all` đã sửa | 24,69 giây |
| `remove_all_fast` | 0,005 giây |

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã gốc | Quyết định | Lý do |
|---|---|---|
| Vòng lặp đọc từng đơn trong `extend` | Giữ | Các đơn được thêm theo đúng thứ tự. |
| Điều kiện mở rộng và lời gọi `self._resize(2 * self._capacity)` ngay trong `extend` | Loại bỏ | Gọi `append` cho từng đơn để mảng tự mở rộng mỗi khi đầy. |
| Tìm từ đầu và trả vị trí đầu tiên trong `index_of` | Giữ | Cách duyệt này tìm đúng lần xuất hiện đầu tiên. |
| `return -1` trong `index_of` | Sửa | Dùng `raise ValueError` theo yêu cầu của đề. |
| `pop(j)` trong `remove_all` | Giữ | Hàm này xóa một đơn, dồn các đơn phía sau và giảm số đơn hiện có. |
| `j += 1` sau khi xóa | Sửa | Chỉ tăng vị trí khi gặp đơn cần giữ. Sau khi xóa thì kiểm tra lại cùng vị trí. |
| Nhận xét “duyệt một lượt nên O(n)” | Loại bỏ | Cần tính cả số lần dời do `pop`. |

## 5. Giải pháp thứ hai

Dùng một vị trí đọc và một vị trí ghi, giống cách dọn đơn ở Bài 12. Đọc mỗi đơn một lần. Gặp đơn cần giữ thì đặt vào vị trí ghi rồi tăng vị trí ghi. Sau khi đọc xong, đặt các ô thừa ở cuối về `None` và cập nhật số đơn.

```text
Nhớ số đơn ban đầu
Đặt vị trí ghi bằng 0
Đọc lần lượt các đơn từ đầu mảng
    Nếu đơn khác mã cần xóa
        Ghi đơn vào vị trí ghi
        Tăng vị trí ghi thêm 1
Đặt các ô thừa đã dùng ở đuôi về None
Đặt số đơn hiện có bằng vị trí ghi
Trả số đơn ban đầu trừ số đơn hiện có
```

| Tiêu chí | `remove_all` đã sửa | `remove_all_fast` |
|---|---|---|
| Thời gian theo Big-O | Xấu nhất `O(n²)` vì có thể phải dời nhiều đơn sau mỗi lần `pop`. | `O(n)` vì đọc mỗi đơn một lần rồi dọn phần đuôi. |
| Bộ nhớ phụ | `O(1)`, chỉ dùng vài biến. | `O(1)`, chỉ dùng vài biến. |
| Thời gian đo với cùng 40.000 đơn | 24,69 giây. | 0,005 giây. |
| Dễ đọc | Dễ hiểu nếu đã biết `pop`. Cần nhớ kiểm tra lại vị trí vừa xóa. | Cần hiểu vị trí đọc và vị trí ghi. |
| Phù hợp với 5 đơn và 200.000 đơn | Với chuyến 5 đơn thì dùng được. Khi có 200.000 đơn và phải xóa nhiều, việc dời nhiều lần sẽ chậm. | Dùng được cho cả hai. Với 200.000 đơn, trong đó nửa sau cần xóa, lần chạy mất 0,018 giây và xóa đúng 100.000 đơn. |

Em chọn `remove_all_fast` khi cần xử lý mảng lớn vì mỗi đơn chỉ được đọc một lần và cách này dùng ngay mảng đang có.

## 6. Kiểm chứng sau khi sửa

Cả 8 bộ dữ liệu trong bảng đều cho kết quả đúng sau khi sửa. Hai hàm xóa cho cùng kết quả ở các bộ 5–8. Ba kiểm thử có sẵn trong `test_don_ghep.py` đều chạy qua.
