# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices: list[int \| float]` (danh sách giá, có thể trùng, có thể rỗng); `k: int` (thứ hạng tính từ 1) | `int \| float`: giá thấp thứ `k` trong danh mục (không sửa `prices`, giá trùng vẫn tính là các món riêng biệt) | Bẫy 1 (giá trùng): trả về bình thường, ví dụ `k=2` và `k=3` đều trả `99`. Bẫy 2 (`k < 1` hoặc `k > n`): ném `ValueError("k phải từ 1 đến <n>")`. Bẫy 3 (`prices` rỗng): ném `ValueError("Không có sản phẩm")` (kiểm tra trước `k`). Bẫy 4: không sửa list gốc do thao tác trên bản sao `list(prices)`. |
| `kth_cheapest_v2` | `prices: list[int \| float]`; `k: int` | `int \| float`: giá thấp thứ `k` trong danh mục (giống hệt `kth_cheapest_v1`, không sửa `prices`) | Bẫy 1 (giá trùng): trả về bình thường (chèn giữ nguyên các giá bằng nhau). Bẫy 2 (`k < 1` hoặc `k > n`): ném `ValueError("k phải từ 1 đến <n>")`. Bẫy 3 (`prices` rỗng): ném `ValueError("Không có sản phẩm")` (kiểm tra trước `k`). Bẫy 4: không sửa list gốc vì chỉ duyệt đọc `prices`. |
| `reference_line` | `prices: list[int \| float]`; `k: int` | `str`: `"Giá thấp thứ <k>: <giá trị> nghìn"` (gọi `kth_cheapest_v2`) | Bẫy 1 (giá trùng): hiển thị bình thường (`"Giá thấp thứ 3: 99 nghìn"`). Bẫy 2 (`k < 1` hoặc `k > n`): `"k phải từ 1 đến <n>"` (không báo lỗi Python). Bẫy 3 (`prices` rỗng): `"Không có sản phẩm"` (kiểm tra trước `k`). Bẫy 4: giữ nguyên `prices`. Bẫy 5 (`n = 5.000`, `k = 3`, 100 lần): chạy xong dưới 2 giây. |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

**Tên giải pháp:** Sắp xếp chọn (Selection Sort) toàn bộ danh sách rồi lấy phần tử thứ `k` (`kth_cheapest_v1`).

**Ý tưởng:** Sao chép `prices` sang một list làm việc mới để không làm thay đổi dữ liệu gốc. Sau đó sắp xếp toàn bộ `n` phần tử theo thứ tự tăng dần bằng thuật toán Selection Sort (mỗi lượt tìm giá trị nhỏ nhất trong phần chưa sắp xếp rồi hoán đổi về đầu phần đó). Cuối cùng trả về phần tử ở chỉ số `k - 1`.

**Minh họa trên ví dụ** `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]`:
- Sau khi Selection Sort toàn bộ list bản sao: `[75, 99, 99, 129, 149, 199, 259, 389, 459]`.
- `k = 1` → chỉ số `0` → `75`.
- `k = 2` → chỉ số `1` → `99`.
- `k = 3` → chỉ số `2` → `99` (giá trùng vẫn chiếm hai vị trí riêng biệt).
- `k = 9` → chỉ số `8` → `459`.

**Giải thuật từng bước:**
- **B1:** Lấy `n = len(prices)`. Nếu `n == 0` thì báo `ValueError("Không có sản phẩm")`; nếu `k < 1` hoặc `k > n` thì báo `ValueError(f"k phải từ 1 đến {n}")`.
- **B2:** Tạo bản sao `working_prices = list(prices)`.
- **B3:** Lặp `i` từ `0` đến `n - 2`:
  - Đặt `smallest_index = i`.
  - Lặp `j` từ `i + 1` đến `n - 1`: nếu `working_prices[j] < working_prices[smallest_index]` thì cập nhật `smallest_index = j`.
  - Nếu `smallest_index != i`, hoán đổi `working_prices[i]` và `working_prices[smallest_index]`.
- **B4:** Trả về `working_prices[k - 1]`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

**Tên giải pháp:** Duy trì danh sách `top_k` gồm `k` giá nhỏ nhất theo thứ tự tăng dần (`kth_cheapest_v2`).

**Ý tưởng:** Chỉ giữ lại đúng `k` giá nhỏ nhất gặp được trong khi duyệt một lượt qua `prices`, luôn giữ `top_k` ở thứ tự tăng dần bằng thao tác chèn cơ bản (giống Insertion Sort). Khi `top_k` đã đủ `k` phần tử, mọi giá mới `>= top_k[k - 1]` đều được bỏ qua ngay sau 1 phép so sánh; nếu nhỏ hơn thì thay vào vị trí cuối `top_k[k - 1]` rồi dịch dần sang trái về đúng chỗ. Sau khi duyệt xong, `top_k[k - 1]` chính là giá thấp thứ `k`.

**Minh họa trên ví dụ** `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]`, `k = 3`:
- Nạp 3 phần tử đầu và sắp tăng dần: `[259]` → `[99, 259]` → `[99, 149, 259]`.
- `389 >= 259` → bỏ qua.
- `129 < 259` → thay `259` bằng `129` rồi chèn lại: `[99, 129, 149]`.
- `99 < 149` → thay `149` bằng `99` rồi chèn lại: `[99, 99, 129]` (giữ cả hai giá `99`).
- `459 >= 129` → bỏ qua.
- `75 < 129` → thay `129` bằng `75` rồi chèn lại: `[75, 99, 99]`.
- `199 >= 99` → bỏ qua.
- Kết quả: `top_k[2] = 99`.

**Giải thuật từng bước:**
- **B1:** Lấy `n = len(prices)`. Nếu `n == 0` thì báo `ValueError("Không có sản phẩm")`; nếu `k < 1` hoặc `k > n` thì báo `ValueError(f"k phải từ 1 đến {n}")`.
- **B2:** Khởi tạo danh sách rỗng `top_k = []`.
- **B3:** Với từng `price` trong `prices`:
  - Nếu `len(top_k) < k`: thêm `price` vào cuối `top_k`.
  - Ngược lại nếu `price < top_k[k - 1]`: gán `top_k[k - 1] = price`.
  - Ngược lại (`price >= top_k[k - 1]`): bỏ qua (`continue`).
  - Đặt `pos = len(top_k) - 1`. Chừng nào `pos > 0` và `top_k[pos - 1] > top_k[pos]`: hoán đổi `top_k[pos - 1]` với `top_k[pos]` và giảm `pos` đi 1.
- **B4:** Trả về `top_k[k - 1]`.

*(Ghi chú: một phương án liên quan khác trong bài sắp xếp cơ bản là Selection Sort dừng sớm đúng `k` lượt, cho đúng $k \cdot n - \frac{k(k+1)}{2}$ phép so sánh nhưng vẫn cần bộ nhớ phụ $O(n)$ và chậm hơn phương án `top_k` khi dữ liệu ngẫu nhiên vì luôn phải quét hết phần còn lại ở cả `k` lượt.)*

## 4. Số phép so sánh và số đo

### Công thức lý thuyết (chỉ đếm phép so sánh giá trị giữa hai phần tử)

- **Giải pháp 1 (Selection Sort toàn bộ):**
  - Mọi trường hợp (tốt nhất = trung bình = xấu nhất):
    $$C_1(n) = (n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2}$$
  - Với `n = 1.000`: `499.500`; `n = 2.000`: `1.999.000`; `n = 4.000`: `7.998.000`.
- **Giải pháp 2 (Giữ `top_k` bằng chèn có thứ tự):**
  - **Tốt nhất** (dữ liệu tăng dần, các phần tử sau đều `>= top_k[k - 1]`):
    $$C_{2,\text{best}}(n, k) = (k - 1) + (n - k) = n - 1$$
  - **Xấu nhất** (dữ liệu giảm dần ngặt, mỗi phần tử mới đều lọt vào đầu `top_k`):
    $$C_{2,\text{worst}}(n, k) = \frac{k(k - 1)}{2} + k(n - k) = k \cdot n - \frac{k(k + 1)}{2}$$
  - **Trung bình trên dữ liệu ngẫu nhiên khi `k` nhỏ:** đa số phần tử lớn hơn `top_k[k - 1]` nên chỉ tốn 1 phép so sánh để loại; số lần chèn thực tế chỉ xấp xỉ $k \ln(n / k)$, vì vậy tổng số phép so sánh rất sát $n - 1$ (chỉ hơn `n` vài chục phép so sánh với `k = 3`).

### Kiểm chứng bằng biến đếm và `timeit`

Thiết lập đo: dữ liệu ngẫu nhiên `random.Random(42)`, giá trong khoảng `[10, 100000]`, `k = 3`. Thời gian mỗi lần gọi đo bằng `timeit.timeit` (trung bình 5 lần cho `v1` với `n = 1.000, 2.000`, 3 lần với `n = 4.000`; trung bình 200 lần cho `v2`).

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500 | 1.028 | 16,22 | 0,04 |
| 2.000 | 1.999.000 | 2.029 | 65,44 | 0,08 |
| 4.000 | 7.998.000 | 4.030 | 271,89 | 0,16 |

- Đối chiếu công thức: `C1` khớp chính xác 100% với công thức $\frac{n(n-1)}{2}$ (`499.500`, `1.999.000`, `7.998.000`). `C2` nằm sát cận dưới `n - 1` (`999`, `1.999`, `3.999`) và thấp hơn rất xa cận trên `3n - 6` (`2.994`, `5.994`, `11.994`).
- Khi `n` tăng gấp đôi, `v1` chậm đi ~4× (đúng bậc $O(n^2)$), còn `v2` chỉ chậm đi ~2× (đúng bậc $O(n)$ khi `k = 3` cố định). Tại `n = 4.000`, `v2` nhanh hơn `v1` khoảng **1.721 lần**.
- **Kiểm chứng Bẫy 5** (`n = 5.000`, `k = 3`, `random.Random(14)`, giá trong `[10, 9000]`):
  - Giải pháp 1 (`kth_cheapest_v1`): **415,81 ms** cho 1 lần gọi → ước tính 100 lần mất khoảng **41,58 giây** (KHÔNG đạt giới hạn 2 giây).
  - Giải pháp 2 (`reference_line`): **19,89 ms (~0,02 giây)** cho cả 100 lần gọi (nhanh hơn ngưỡng 2 giây khoảng 100 lần).

Phiên bản Python, máy đo: **Python 3.14.10**, Linux (`7.3.7-arch1-1 x86_64`), CPU **AMD Ryzen 5 7520U with Radeon Graphics**.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (Selection Sort toàn bộ) | Giải pháp 2 (Giữ danh sách `top_k`) |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ trong mọi trường hợp | Xấu nhất $O(k \cdot n)$, tốt nhất $O(n)$ (trung bình $\approx O(n)$ khi `k` nhỏ) |
| Bộ nhớ phụ (Big-O) | $O(n)$ (sao chép toàn bộ `prices`) | $O(k)$ (chỉ giữ `k` phần tử, không sao chép `prices`) |
| Kết quả đo (`k = 3`, `n = 4.000`) | `7.998.000` phép so sánh; `271,89 ms/lần` (Bẫy 5: ước tính ~41,58 s / 100 lần — trượt) | `4.030` phép so sánh; `0,16 ms/lần` (Bẫy 5: `0,02 s` / 100 lần — đạt) |
| Dễ đọc, dễ bảo trì | Rất quen thuộc, ngắn gọn, dễ hiểu | Ngắn gọn, trực quan, dễ đọc tương đương (chỉ thêm điều kiện bỏ qua khi `price >= top_k[k - 1]`) |
| Phù hợp bối cảnh (`k` nhỏ, gọi rất nhiều lần) | Kém: lãng phí công sắp xếp toàn bộ vài nghìn món chỉ để lấy món thứ 3, gây treo trang đăng bán | Rất phù hợp: chỉ giữ đúng `k = 3` giá nhỏ nhất, tốn rất ít CPU và RAM |

## 6. Lựa chọn và lý do

**Lựa chọn cho `reference_line`:** **Giải pháp 2 (`kth_cheapest_v2` — giữ danh sách `top_k`)**.

**Lý do dựa trên bảng so sánh:**
1. **Tốc độ vượt trội đúng bối cảnh nghiệp vụ:** Lazada thường dùng `k = 3` trên danh mục vài nghìn món và mở hàng trăm lần/phút. Ở `n = 4.000`, Giải pháp 2 giảm số phép so sánh từ gần 8 triệu xuống còn `4.030` (nhanh hơn **~1.721×**). Ở Bẫy 5 (`n = 5.000`, 100 lần), Giải pháp 2 hoàn thành trong **~0,02 giây**, trong khi Giải pháp 1 cần khoảng **41,58 giây** (vượt ngưỡng 2 giây hơn 20 lần).
2. **Tiết kiệm bộ nhớ phụ:** Giải pháp 2 chỉ cần $O(k)$ bộ nhớ phụ (chỉ 3 phần tử khi `k = 3`) và không sao chép cả danh sách vài nghìn giá như Giải pháp 1 ($O(n)$).
3. **Mã nguồn vẫn đơn giản, dễ bảo trì:** Không dùng cấu trúc dữ liệu phức tạp hay hàm bị cấm, đảm bảo đúng với giá trùng và không bao giờ sửa dữ liệu gốc.

**Khi nào lựa chọn này không còn tốt:**
- **Khi `k` lớn hoặc gần bằng `n`** (ví dụ `k = n / 2` hoặc `k = n - 2`): lúc đó chi phí chèn vào `top_k` trở thành $O(n^2)$ với nhiều phép hoán đổi, thậm chí chậm hơn cả Selection Sort. Thực tế đo thử với `n = 1.000, k = 998` (dữ liệu ngẫu nhiên seed `42`): `v2` tốn `26,68 ms` trong khi `v1` chỉ tốn `16,51 ms`. Nếu `k > n / 2`, nên đổi sang tìm phần tử lớn thứ `n - k + 1` (chỉ giữ `n - k + 1` giá lớn nhất), hoặc dùng thuật toán sắp xếp/chọn nhanh hơn ($O(n \log n)$ / $O(n)$).
- **Khi cần truy vấn nhiều giá trị `k` khác nhau trên cùng một danh mục** (ví dụ hiển thị đồng thời top 1, 3, 5, 10, trung vị…): gọi `kth_cheapest_v2` lặp lại nhiều lần sẽ lãng phí vì mỗi lần đều quét lại toàn bộ `n` phần tử. Khi đó nên sắp xếp danh mục **một lần** (bằng thuật toán $O(n \log n)$ như Merge Sort / Quick Sort trong thực tế) và lưu cache để mỗi truy vấn `k` chỉ tốn $O(1)$.

## 7. Chạy tay (k = 3)

Dữ liệu ví dụ: `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]` (`n = 9`, `k = 3`).

### Giải pháp 1: Selection Sort toàn bộ (`kth_cheapest_v1`)

| Lượt | `i` | `min_idx` (giá trị nhỏ nhất) | Đổi chỗ? | List làm việc `working_prices` sau lượt | Phép so sánh lượt | Tích lũy |
|---|---|---|---|---|---|---|
| 1 | 0 | 7 (`75`) | Có (0 ↔ 7) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` | 8 | 8 |
| 2 | 1 | 1 (`99`) | Không | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` | 7 | 15 |
| 3 | 2 | 5 (`99`) | Có (2 ↔ 5) | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` | 6 | 21 |
| 4 | 3 | 4 (`129`) | Có (3 ↔ 4) | `[75, 99, 99, 129, 389, 149, 459, 259, 199]` | 5 | 26 |
| 5 | 4 | 5 (`149`) | Có (4 ↔ 5) | `[75, 99, 99, 129, 149, 389, 459, 259, 199]` | 4 | 30 |
| 6 | 5 | 8 (`199`) | Có (5 ↔ 8) | `[75, 99, 99, 129, 149, 199, 459, 259, 389]` | 3 | 33 |
| 7 | 6 | 7 (`259`) | Có (6 ↔ 7) | `[75, 99, 99, 129, 149, 199, 259, 459, 389]` | 2 | 35 |
| 8 | 7 | 8 (`389`) | Có (7 ↔ 8) | `[75, 99, 99, 129, 149, 199, 259, 389, 459]` | 1 | 36 |

- Trả về `working_prices[2] = 99`.
- **Tổng số phép so sánh:** `36` (= `9 * 8 / 2`). Nhận xét: dù 3 phần tử nhỏ nhất đã nằm đúng chỗ sau lượt 3 (21 phép so sánh), giải pháp 1 vẫn phải chạy tiếp 5 lượt nữa (thêm 15 phép so sánh dư thừa).

### Giải pháp 2: Giữ danh sách `top_k` (`kth_cheapest_v2`)

| Bước | Giá `price` | Hành động | List làm việc `top_k` sau bước | Phép so sánh bước | Tích lũy |
|---|---|---|---|---|---|
| 1 | 259 | Chưa đủ 3 → thêm `259` | `[259]` | 0 | 0 |
| 2 | 99 | Chưa đủ 3 → thêm `99`, đổi với `259` | `[99, 259]` | 1 | 1 |
| 3 | 149 | Chưa đủ 3 → thêm `149`, đổi với `259`, dừng tại `99` | `[99, 149, 259]` | 2 | 3 |
| 4 | 389 | Đủ 3, `389 >= 259` → bỏ qua | `[99, 149, 259]` | 1 | 4 |
| 5 | 129 | `129 < 259` → thay `259`, chèn về giữa | `[99, 129, 149]` | 3 | 7 |
| 6 | 99 | `99 < 149` → thay `149`, đổi với `129`, dừng tại `99` | `[99, 99, 129]` | 3 | 10 |
| 7 | 459 | `459 >= 129` → bỏ qua | `[99, 99, 129]` | 1 | 11 |
| 8 | 75 | `75 < 129` → thay `129`, chèn về đầu | `[75, 99, 99]` | 3 | 14 |
| 9 | 199 | `199 >= 99` → bỏ qua | `[75, 99, 99]` | 1 | 15 |

- Trả về `top_k[2] = 99`.
- **Tổng số phép so sánh:** `15` (chưa bằng một nửa Giải pháp 1 ngay cả trên danh mục nhỏ 9 món).
