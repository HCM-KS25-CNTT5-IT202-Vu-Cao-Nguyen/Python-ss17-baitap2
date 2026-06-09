import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def parse_product(product):
    """
       Phân tích chuỗi sản phẩm thành dictionary.

       Parameters:
           product (str): Chuỗi sản phẩm theo định dạng:
                          MaSP-Ten-Gia-Rating

       Returns:
           dict | None:
               Dictionary chứa thông tin sản phẩm nếu hợp lệ.
               None nếu dữ liệu lỗi.
       """

    try:
        parts = product.split("-")

        product_id = parts[0]
        name = parts[1]
        price = parts[2]
        rating = parts[3]

        if not price.isdigit():
            print(f"Bỏ qua sản phẩm {product_id} do giá tiền không hợp lệ")
            return None
        return {
            "id": product_id,
            "name": name,
            "price": int(price),
            "rating": float(rating)
        }
    except IndexError:
        code = product.split("-") [0]
        print(f"Bỏ qua sản phẩm {code} do sai cấu trúc dữ liệu")
        return None
    except ValueError:
        code = product.split("-")[0]
        print(f"Bỏ qua sản phẩm {code} do dữ liệu không hợp lệ")
        return None
def display_labels():
    """
    Hiển thị tem nhãn sản phẩm bằng format_map
    và F-String.
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = (
        "Mã: {id} | "
        "Tên: {name} | "
        "Giá: {price} VND | "
        "Rating: {rating}*"
    )

    for product in product_list:
        data = parse_product(product)

        if data is None:
            continue
        labels_data = {"id": f"{data['id']:<10}",
            "name": f"{data['name']:<20}",
            "price": f"{data['price']:,}",
            "rating": data["rating"]
        }
        print(template.format_map(labels_data))

def product_sort_key(product):
    """
       Tạo khóa sắp xếp cho sản phẩm.

       Parameters:
           product (str): Chuỗi sản phẩm.

       Returns:
           tuple:
               (-rating, price)
    """
    data = parse_product(product)

    if data is None:
        return (float("inf"), float("inf"))
    return(-data["rating"], data["price"])

def sort_products():
    """
       Sắp xếp sản phẩm theo:
       - Rating giảm dần
       - Giá tăng dần
    """
    product_list.sort(key = product_sort_key())

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, product in enumerate(product_list, start = 1):
        print(f"{index}. {product}")

def calculate_total_inventory_value():
    """
    Tính tổng giá trị kho hàng bằng reduce.

    Returns:
        int: Tổng giá trị kho.
    """
    prices = []

    for product in product_list:
        data = parse_product(product)

        if data is not None:
            prices.append(data["price"])

    if not prices:
        return 0

    total = functools.reduce(
        lambda acc, value: acc + value,
        prices
    )

    return total


def show_total_inventory():
    """
    Hiển thị tổng giá trị kho hàng.
    """
    total = calculate_total_inventory_value()

    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    print(
        f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND."
    )


def display_menu():
    """
    Hiển thị menu hệ thống.
    """
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")


def main():
    """
    Hàm điều khiển chương trình.
    """
    while True:
        display_menu()

        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                display_labels()

            case "2":
                sort_products()

            case "3":
                show_total_inventory()

            case "4":
                print("Đóng hệ thống thành công.")
                break

            case _:
                print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()