"""Tính cước theo vùng và khối lượng cho GHN: mỗi vùng một bảng ngưỡng, tra mức bằng bisect."""
from bisect import bisect_left

TABLES = {
    "nội thành": ([500, 1000, 2000, 5000], [22000, 27000, 33000, 45000, 60000]),
    "ngoại thành": ([500, 1000, 3000], [30000, 35000, 42000, 65000]),
    "liên tỉnh": ([500, 1000, 2000, 3000, 5000], [32000, 37000, 45000, 52000, 68000, 90000]),
}


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def table_error(limits, fees):
    if len(fees) != len(limits) + 1:
        return "số mức cước phải nhiều hơn số ngưỡng một"

    for i in range(len(limits)):
        if limits[i] <= 0:
            return "ngưỡng phải dương và tăng dần"

        if i > 0 and limits[i] <= limits[i - 1]:
            return "ngưỡng phải dương và tăng dần"

    return None

def quote(zone, weight, tables):
    """Cước (đồng) của một kiện theo vùng và khối lượng (gam); dữ liệu sai trả chuỗi thông báo."""
    zone =  normalize(zone)
    if zone not in tables:
        return f"Vùng này không hợp lệ {zone}"
    if weight <= 0 :
        return f"Khối lượng không hợp lệ {weight}"
    limits,fees = tables[zone]

    error = table_error(limits,fees)
    if error is not None:
        return f"Bảng cước lỗi ({zone}) : ({error})"
    index = bisect_left(limits,weight)
    return fees[index]


def quote_many(orders, tables):
    """Dòng cước của từng đơn (mã, vùng, gam) và dòng tổng; đơn lỗi in lý do, không cộng vào tổng."""
    result = []
    total = 0

    for order_id, zone, weight in orders:
        zone = normalize(zone)
        fee = quote(zone, weight, tables)

        if isinstance(fee, str):
            result.append(f"{order_id} | lỗi: {fee}")
        else:
            result.append(f"{order_id} | {zone} | {weight} g | {fee}")
            total += fee

    result.append(f"Tổng cước: {total}")
    return result


if __name__ == "__main__":
    orders = [("GH101", "Nội thành", 500), ("GH102", " ngoại thành ", 3000), ("GH103", "liên tỉnh", 3001),
              ("GH104", "LIÊN TỈNH", 120), ("GH105", "hải đảo", 800), ("GH106", "nội thành", 0)]
    for line in quote_many(orders, TABLES):
        print(line)
    broken = {"nội thành": ([500, 500, 2000], [22000, 27000, 33000, 45000])}
    print(quote("nội thành", 700, broken))
    print(quote("nội thành", 700, {"nội thành": ([500, 1000], [22000, 27000])}))
