# PHÂN TÍCH BÀI 11: TÍNH CƯỚC VẬN CHUYỂN GHN

## 1. Phân tích đầu vào và đầu ra

### 1.1. Hàm table_error(limits, fees)

**Input:**
- limits: Danh sách các ngưỡng khối lượng (gam).
- fees: Danh sách các mức cước vận chuyển (đồng).

**Output:**
- Trả về None nếu bảng cước hợp lệ.
- Trả về chuỗi thông báo nếu bảng cước không hợp lệ.

**Điều kiện kiểm tra:**
- Số mức cước phải nhiều hơn số ngưỡng một.
- Các ngưỡng phải lớn hơn 0.
- Các ngưỡng phải tăng dần nghiêm ngặt.

**Thông báo lỗi:**
- `số mức cước phải nhiều hơn số ngưỡng một`
- `ngưỡng phải dương và tăng dần`

**Ví dụ:**

- limits = [500, 1000, 2000]
- fees = [22000, 27000, 33000, 45000]

Kết quả: None vì bảng hợp lệ.

### 1.2. Hàm quote(zone, weight, tables)

**Input:**
- zone: Tên vùng giao hàng, kiểu str.
- weight: Khối lượng kiện hàng, kiểu int.
- tables: Bảng cước của các vùng, kiểu dict.

**Output:**
- Trả về số nguyên là cước vận chuyển nếu dữ liệu hợp lệ.
- Trả về chuỗi thông báo nếu dữ liệu không hợp lệ.

**Các trường hợp lỗi:**

- Vùng không tồn tại:
  `Vùng không hợp lệ: hải đảo`

- Khối lượng không dương:
  `Khối lượng không hợp lệ: 0`

- Bảng cước không hợp lệ:
  `Bảng cước lỗi (nội thành): ngưỡng phải dương và tăng dần`

**Ví dụ:**

- zone = "nội thành"
- weight = 800
- tables = TABLES

Kết quả: 27000 đồng.

### 1.3. Hàm quote_many(orders, tables)

**Input:**
- orders: Danh sách các đơn hàng gồm mã đơn, vùng và khối lượng.
- tables: Bảng cước vận chuyển của các vùng.

**Output:**
- Trả về danh sách các chuỗi kết quả.
- Mỗi đơn hàng hợp lệ được tính cước và cộng vào tổng.
- Đơn hàng không hợp lệ chỉ hiển thị thông báo lỗi.
- Dòng cuối cùng hiển thị tổng cước.

**Định dạng kết quả:**

- Đơn hợp lệ:
  `GH101 | nội thành | 500 g | 22000`

- Đơn không hợp lệ:
  `GH105 | lỗi: Vùng không hợp lệ: hải đảo`

- Tổng cước:
  `Tổng cước: 164000`

- Nếu danh sách đơn hàng rỗng:
  `Tổng cước: 0`

## 2. Lựa chọn bisect_left hay bisect_right

Trong bài toán này, em sử dụng bisect_left vì quy tắc tính cước
bao gồm cả giá trị tại ngưỡng.

Bisect_left tìm vị trí đầu tiên có giá trị lớn hơn hoặc bằng
khối lượng cần tra cứu.

Bisect_right tìm vị trí sau các phần tử có giá trị bằng
khối lượng cần tra cứu.

Ví dụ bảng cước vùng liên tỉnh:

- limits = [500, 1000, 2000, 3000, 5000]
- fees = [32000, 37000, 45000, 52000, 68000, 90000]

| Khối lượng | Vị trí left | Cước left | Vị trí right | Cước right |
|---|---:|---:|---:|---:|
| 500 | 0 | 32000 | 1 | 37000 |
| 501 | 1 | 37000 | 1 | 37000 |
| 3000 | 3 | 52000 | 4 | 68000 |
| 3001 | 4 | 68000 | 4 | 68000 |

**Kết luận:**

Bisect_left phù hợp hơn vì khi khối lượng đúng bằng ngưỡng,
kiện hàng vẫn được tính theo mức cước của ngưỡng đó.

## 3. Chạy tay trên bảng cước bị lỗi

Giả sử bảng ngưỡng:

limits = [500, 500, 2000]

### Trường hợp 1: Khối lượng 500 gam

- Bisect_left trả về vị trí 0.
- Vì đây là vị trí đầu tiên có giá trị bằng 500.

### Trường hợp 2: Khối lượng 700 gam

- Hai phần tử 500 đều nhỏ hơn 700.
- Bisect_left trả về vị trí 2.

**Nhận xét:**

Thuật toán vẫn tìm được vị trí nhưng bảng cước có hai ngưỡng
trùng nhau, làm một mức cước không có khoảng khối lượng tương ứng.

Vì vậy, cần kiểm tra tính hợp lệ của bảng trước khi tra cước.

## 4. Thiết kế thuật toán hàm quote

### Bước 1
Chuẩn hóa tên vùng bằng hàm normalize.

### Bước 2
Kiểm tra vùng có tồn tại trong bảng cước hay không.
Nếu không tồn tại thì trả thông báo lỗi vùng.

### Bước 3
Kiểm tra khối lượng có lớn hơn 0 hay không.
Nếu không hợp lệ thì trả thông báo lỗi khối lượng.

### Bước 4
Lấy danh sách ngưỡng và mức cước của vùng.

### Bước 5
Gọi hàm table_error để kiểm tra bảng cước.
Nếu bảng lỗi thì trả thông báo kèm lý do.

### Bước 6
Sử dụng bisect_left để tìm vị trí mức cước.

### Bước 7
Trả về mức cước tại vị trí tìm được.

### Lưu đồ thuật toán

```mermaid
flowchart TD
    A[Bắt đầu] --> B[Chuẩn hóa vùng]
    B --> C{Vùng tồn tại?}
    C -- Không --> D[Trả lỗi vùng]
    C -- Có --> E{Khối lượng > 0?}
    E -- Không --> F[Trả lỗi khối lượng]
    E -- Có --> G[Lấy bảng cước]
    G --> H{Bảng hợp lệ?}
    H -- Không --> I[Trả lỗi bảng]
    H -- Có --> J[Tra bằng bisect_left]
    J --> K[Trả mức cước]
```

## 5. Thiết kế thuật toán hàm quote_many

### Bước 1
Khởi tạo danh sách kết quả và tổng cước bằng 0.

### Bước 2
Duyệt từng đơn hàng trong danh sách orders.

### Bước 3
Lấy mã đơn, vùng và khối lượng của từng đơn hàng.

### Bước 4
Chuẩn hóa vùng và gọi hàm quote để tính cước.

### Bước 5
Nếu kết quả là chuỗi thì lưu thông báo lỗi,
không cộng vào tổng cước.

### Bước 6
Nếu kết quả là số nguyên thì lưu kết quả
và cộng vào tổng cước.

### Bước 7
Thêm dòng tổng cước vào danh sách kết quả.

### Bước 8
Trả về danh sách kết quả.

## 6. Bộ dữ liệu kiểm thử

| STT | Dữ liệu đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---:|---|---|---|
| 1 | Nội thành, 500g | 22000 | Chưa chạy |
| 2 | Nội thành, 501g | 27000 | Chưa chạy |
| 3 | Ngoại thành, 3000g | 42000 | Chưa chạy |
| 4 | Liên tỉnh, 3001g | 68000 | Chưa chạy |
| 5 | " ngoại thành ", 3000g | 42000 | Chưa chạy |
| 6 | "LIÊN TỈNH", 120g | 32000 | Chưa chạy |
| 7 | Hải đảo, 800g | Vùng không hợp lệ: hải đảo | Chưa chạy |
| 8 | Nội thành, 0g | Khối lượng không hợp lệ: 0 | Chưa chạy |
| 9 | Nội thành, -1g | Khối lượng không hợp lệ: -1 | Chưa chạy |
| 10 | Bảng có ngưỡng [500, 500, 2000] | Bảng cước lỗi | Chưa chạy |
| 11 | Bảng thiếu mức cước | Bảng cước lỗi | Chưa chạy |
| 12 | Danh sách đơn rỗng | Tổng cước: 0 | Chưa chạy |
| 13 | 100.000 đơn hàng | Tổng cước chính xác, dưới 2 giây | Chưa chạy |

**Lệnh chạy chương trình:**

```bash
python bang_cuoc_vung.py
```

**Lệnh kiểm thử:**

```bash
pytest -q
```

## 7. Phân tích độ phức tạp

Gọi:
- m là số lượng đơn hàng.
- k là số lượng ngưỡng lớn nhất trong một bảng cước.
- r là số lượng vùng giao hàng.

### Hàm table_error

- Thời gian: O(k).
- Bộ nhớ phụ: O(1).

Nguyên nhân: Cần duyệt các ngưỡng để kiểm tra tính hợp lệ.

### Hàm quote

- Kiểm tra bảng: O(k).
- Tìm kiếm nhị phân: O(log k).
- Tổng thời gian: O(k).
- Bộ nhớ phụ: O(1).

### Hàm quote_many

- Thời gian: O(m * k).
- Bộ nhớ: O(m) để lưu kết quả của các đơn hàng.

## 8. Đề xuất tối ưu

Nếu mỗi đơn hàng đều kiểm tra lại bảng cước thì sẽ mất
nhiều thời gian khi số lượng đơn hàng lớn.

Có thể tối ưu bằng cách kiểm tra bảng cước của mỗi vùng
một lần trong quá trình xử lý danh sách đơn hàng.

Sau đó sử dụng kết quả kiểm tra để tính cước cho các đơn
hàng tiếp theo trong cùng vùng.

Khi bảng cước thay đổi, cần kiểm tra lại tính hợp lệ.

Độ phức tạp thời gian sau khi tối ưu:

O(r * k + m * log k)

Việc tối ưu giúp giảm số lần kiểm tra bảng cước và tăng
tốc độ xử lý khi có 100.000 đơn hàng.

Không được thay đổi dữ liệu bảng cước ban đầu.