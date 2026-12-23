"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit
from copy import deepcopy
ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    # raise NotImplementedError
    stripped = code.strip().upper()
    if (not stripped) or stripped[:3] != "DMX" or (not str(stripped[3:]).isdigit()) or len(stripped) != 6:
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    if stripped in [pro[0] for pro in products]:
        raise ValueError(f"Mã đã có: {stripped}")
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    try:
        price_value = int(price_text)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    if price_value < 10 or price_value > 100_000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    products.append([stripped, name, price_value])
    return stripped


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    # raise NotImplementedError
    algorithm = algorithm.strip().lower()
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    result = deepcopy(products)
    count = 0
    if algorithm == "selection":
        for i in range(len(result) - 1):
            min_index = i 
            for j in range(i+1, len(result)):
                count += 1
                if (result[j][2], result[j][0]) < (result[min_index][2], result[min_index][0]):
                    min_index = j 
            result[min_index], result[i] = result[i], result[min_index]
        
    elif algorithm == "bubble":
        for i in range(len(result) - 1):
            swaped = False
            for j in range(len(result) - 1 - i):
                count += 1
                if (result[j][2], result[j][0]) > (result[j + 1][2], result[j + 1][0]):
                    result[j], result[j+1] = result[j+1], result[j]
                    swaped = True
            if not swaped:
                break
    elif algorithm == "insertion":
        for i in range(1, len(result)):
            key = result[i]
            j = i - 1
            while j >= 0:
                count += 1
                if (key[2], key[0]) >= (result[j][2], result[j][0]):
                    break
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = key
    return (result, count)

def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    # raise NotImplementedError
    rows = []
    for n in sizes:
        rng = random.Random(5)

        # Dựng dữ liệu trước khi đo; dữ liệu này có thể reset theo từng n
        products = [
            [f"DMX{i:03d}", f"Sản phẩm {i}", rng.randint(10, 100_000)] for i in range(n)]

        times = []
        for algorithm in ALGORITHMS:
            elapsed = timeit.timeit(
                lambda products=products, algorithm=algorithm:
                    sort_products([row[:] for row in products], algorithm),
                number=1,
            )
            times.append(elapsed * 1000)

        rows.append((n, *times))

    return rows
