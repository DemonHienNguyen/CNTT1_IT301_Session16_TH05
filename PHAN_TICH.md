# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem sản phẩm theo giá | Lựa chọn thuật toán `1`, `2` hoặc `3` | Danh sách sản phẩm theo giá tăng dần, cùng giá theo mã tăng dần; dòng `Số phép so sánh: <k>` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.` |
| Thêm sản phẩm | Mã chuỗi, tên chuỗi, giá chuỗi | `Đã thêm <mã>` | Mã sai định dạng, mã trùng, tên rỗng hoặc giá không hợp lệ: `Lỗi: <thông báo>` |
| Đo thời gian | Không nhập thêm; kích thước do chương trình cố định 500, 1000, 2000 | Bảng `n \| selection (ms) \| bubble (ms) \| insertion (ms)` | Không có dữ liệu sai trong chức năng này |
| Thoát | Chọn `4` | `Tạm biệt!` | Chọn menu khác: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Các ràng buộc dữ liệu thêm sản phẩm:

- Mã phải có dạng `DMX` và đúng 3 chữ số ASCII, không phân biệt hoa thường khi nhập.
- Mã không được trùng với mã đã có.
- Tên sau khi bỏ khoảng trắng đầu/cuối không được rỗng.
- Giá là số nguyên từ 10 đến 100000.
- Các thao tác lỗi không làm thay đổi danh sách sản phẩm.

## 2. Luồng chương trình (cả menu phụ)

Mã giả:

```text
khởi tạo danh sách make_products()
lặp:
    in menu chính
    nhập lựa chọn
    nếu 1:
        in menu thuật toán
        nhập lựa chọn phụ
        nếu lựa chọn phụ sai: in thông báo sai và quay lại menu chính
        gọi sort_products(danh_sách, thuật_toán)
        in từng sản phẩm đã xếp
        in số phép so sánh
    nếu 2:
        nhập mã, tên, giá
        thử add_product
        nếu ValueError: in "Lỗi: " + thông báo
        nếu thành công: in "Đã thêm " + mã
    nếu 3:
        gọi bench([500, 1000, 2000])
        in tiêu đề và các dòng đo
    nếu 4:
        in "Tạm biệt!" và kết thúc
    nếu lựa chọn khác:
        in thông báo menu chính sai
```

Ba hàm xếp nhận danh sách mới thông qua bản sao, sắp theo khóa `(giá, mã)` và không thay danh sách gốc.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Danh sách mẫu theo thứ tự nhập:

| Mã | Tên | Giá |
|---|---|---:|
| DMX104 | Nồi cơm điện | 1290 |
| DMX101 | Quạt đứng | 690 |
| DMX107 | Máy xay sinh tố | 890 |
| DMX102 | Bàn ủi hơi nước | 690 |
| DMX110 | Lò vi sóng | 2190 |

Kết quả mong muốn:

```text
DMX101 | Quạt đứng | 690
DMX102 | Bàn ủi hơi nước | 690
DMX107 | Máy xay sinh tố | 890
DMX104 | Nồi cơm điện | 1290
DMX110 | Lò vi sóng | 2190
```

Khi đếm mỗi lần so hai sản phẩm theo các vòng thuật toán, kết quả cho dữ liệu mẫu là:

| Thuật toán | Số phép so sánh |
|---|---:|
| Selection | 10 |
| Bubble (cờ dừng sớm) | 9 |
| Insertion | 7 |

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 21.8 | 27.4 | 12.7 |
| 1000 | 91.9 | 122.3 | 55.3 |
| 2000 | 379.5 | 515.3 | 243.1 |

Phiên bản Python: 3.12.10 (64-bit, Windows, MSC v.1943)

Môi trường đo: Windows 64-bit; dữ liệu được tạo trước phần tính giờ, mỗi kích thước dùng hạt giống `Random(5)` và mỗi thuật toán chạy một lần.

Khi n gấp đôi:

| Khoảng n | Selection | Bubble | Insertion |
|---|---:|---:|---:|
| 500 -> 1000 | khoảng 4.2 lần | khoảng 4.5 lần | khoảng 4.3 lần |
| 1000 -> 2000 | khoảng 4.1 lần | khoảng 4.2 lần | khoảng 4.4 lần |

Các giá trị có dao động theo máy và tải hệ thống.

## 5. Nhận xét

Ba thuật toán đều có độ phức tạp xấu nhất O(n²), nên khi n gấp đôi thì thời gian lý thuyết tăng khoảng 4 lần. Đây phù hợp với các số đo thực tế ở trên.

Số phép so sánh là thước đo ổn định hơn thời gian vì nó:

- Không phụ thuộc tốc độ CPU, máy chạy hoặc trạng thái tải máy.
- Cho phép so trực tiếp mức công việc của thuật toán trên cùng một dữ liệu.
- Có thể phân tích bằng công thức/xác định tốt nhất, trung bình và xấu nhất.
- Không bị nhiễu bởi hệ điều hành, lịch trình tiến trình hoặc độ phân giải đồng hồ.

Thời gian vẫn hữu ích để quan sát hiệu năng thực tế, nhưng kết quả đo có thể thay đổi giữa các lần chạy.
