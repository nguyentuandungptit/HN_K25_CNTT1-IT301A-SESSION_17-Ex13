"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: Sắp xếp chọn (Selection Sort) toàn bộ bản sao rồi lấy phần tử thứ k.

    Ý tưởng: sao chép `prices` sang list mới để không sửa dữ liệu gốc, chạy Selection Sort
    tăng dần trên toàn bộ n phần tử, sau đó trả về phần tử ở chỉ số `k - 1`.
    Độ phức tạp: thời gian O(n^2) trong mọi trường hợp, bộ nhớ phụ O(n).
    """
    n = len(prices)
    if n == 0:
        raise ValueError("Không có sản phẩm")
    if k < 1 or k > n:
        raise ValueError(f"k phải từ 1 đến {n}")

    working_prices = list(prices)
    for i in range(n - 1):
        smallest_index = i
        for j in range(i + 1, n):
            if working_prices[j] < working_prices[smallest_index]:
                smallest_index = j
        if smallest_index != i:
            working_prices[i], working_prices[smallest_index] = (
                working_prices[smallest_index],
                working_prices[i],
            )
    return working_prices[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: Duy trì danh sách `top_k` gồm k giá nhỏ nhất theo thứ tự tăng dần.

    Ý tưởng: duyệt từng giá trong `prices` (không sao chép và không sửa list gốc).
    Khi `top_k` chưa đủ k phần tử thì thêm vào; khi đã đủ k phần tử thì chỉ nhận giá mới
    nếu nó nhỏ hơn phần tử lớn nhất hiện tại `top_k[k - 1]`, rồi chèn về đúng vị trí.
    Độ phức tạp: thời gian xấu nhất O(k * n), tốt nhất O(n) (rất nhanh khi k nhỏ);
    bộ nhớ phụ O(k).
    """
    n = len(prices)
    if n == 0:
        raise ValueError("Không có sản phẩm")
    if k < 1 or k > n:
        raise ValueError(f"k phải từ 1 đến {n}")

    top_k = []
    for price in prices:
        if len(top_k) < k:
            top_k.append(price)
        elif price < top_k[k - 1]:
            top_k[k - 1] = price
        else:
            continue

        pos = len(top_k) - 1
        while pos > 0 and top_k[pos - 1] > top_k[pos]:
            top_k[pos - 1], top_k[pos] = top_k[pos], top_k[pos - 1]
            pos -= 1
    return top_k[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp 2 (top_k); kiểm tra dữ liệu trước.

    Thứ tự kiểm tra: danh mục rỗng trước, sau đó kiểm tra khoảng hợp lệ của k.
    Độ phức tạp: thời gian xấu nhất O(k * n), bộ nhớ phụ O(k).
    """
    if not prices:
        return "Không có sản phẩm"
    n = len(prices)
    if k < 1 or k > n:
        return f"k phải từ 1 đến {n}"
    value = kth_cheapest_v2(prices, k)
    return f"Giá thấp thứ {k}: {value} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)
