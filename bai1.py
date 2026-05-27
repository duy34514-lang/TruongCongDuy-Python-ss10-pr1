cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:

    print("""
SHOPEE CART MANAGEMENT SYSTEM

1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình

""")

    choice = input("Mời bạn chọn chức năng (1-5): _").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:

        print("\n===== GIỎ HÀNG =====")

        print(f"{'Mã':<10}{'Tên sản phẩm':<25}"
              f"{'SL':<10}{'Đơn giá':<15}"
              f"{'Thành tiền'}")

        total_quantity = 0
        total_price = 0

        for item in cart_items:

            product_code = item[0]
            product_name = item[1]
            quantity = item[2]
            price = item[3]
            subtotal = quantity * price
            total_quantity += quantity
            total_price += subtotal
            print(f"{product_code:<10}"
                  f"{product_name:<25}"
                  f"{quantity:<10}"
                  f"{price:<15,}"
                  f"{subtotal:,}")

        print("\nTổng số lượng:", total_quantity)
        print("Tổng tiền:", f"{total_price:,} VNĐ")

    elif choice == 2:

        print("\n===== THÊM SẢN PHẨM =====")
        product_code = input("Nhập mã sản phẩm: ").strip()
        product_name = input("Nhập tên sản phẩm: ").strip()
        quantity = int(input("Nhập số lượng: "))
        price = int(input("Nhập đơn giá: "))

        if quantity <= 0:
            print("Số lượng phải lớn hơn 0")
            continue
        if price < 0:
            print("Đơn giá không được âm")
            continue
        found = False

        for item in cart_items:
            if item[0] == product_code:
                item[2] += quantity
                found = True
                print("Đã cộng dồn số lượng sản phẩm")
                break
        if not found:

            cart_items.append([
                product_code,
                product_name,
                quantity,
                price
            ])

            print("Đã thêm sản phẩm mới")
    elif choice == 3:

        print("\n===== CẬP NHẬT SỐ LƯỢNG =====")
        product_code = input(
            "Nhập mã sản phẩm: "
        ).strip()

        new_quantity = int(
            input("Nhập số lượng mới: ")
        )
        if new_quantity <= 0:
            print("Số lượng phải lớn hơn 0")
            continue
        found = False

        for item in cart_items:
            if item[0] == product_code:
                item[2] = new_quantity
                found = True
                print("Cập nhật số lượng thành công")
                break

        if not found:
            print(
                "Mã sản phẩm không tồn tại trong giỏ hàng."
            )
    elif choice == 4:

        print("\n===== XÓA SẢN PHẨM =====")
        product_code = input(
            "Nhập mã sản phẩm muốn xóa: "
        ).strip()
        found = False
        for item in cart_items:
            if item[0] == product_code:
                cart_items.remove(item)
                found = True
                print("Đã xóa sản phẩm thành công")
                break
        if not found:
            print(
                "Mã sản phẩm không tồn tại trong giỏ hàng."
            )
    elif choice == 5:

        print("Thoát chương trình")
        break
