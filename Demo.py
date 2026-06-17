def show_orders(orders_list):
    if not orders_list:
        print("[Thông báo]: Chưa có đơn hàng nào trong hệ thống!")
        return

    print("\n{:<15} {:<25} {:<20} {:<15}".format(
        "MÃ ĐƠN", "TÊN ĐẠI LÝ", "GIÁ TRỊ", "TRẠNG THÁI"
    ))
    print("-" * 75)

    for order in orders_list:
        print("{:<15} {:<25} {:<20,.0f} {:<15}".format(
            order["id"],
            order["agent_name"],
            order["total_amount"],
            order["status"]
        ))


def create_order(orders_list):
    order_id = input("Nhập mã đơn hàng: ").strip()

    for order in orders_list:
        if order["id"] == order_id:
            print("[Lỗi] ERR-01: Mã đơn hàng này đã tồn tại trong hệ thống!")
            return

    agent_name = input("Nhập tên đại lý: ").strip()

    if agent_name == "":
        print("[Lỗi]: Tên đại lý không được để trống!")
        return

    while True:
        total_amount = input("Nhập giá trị đơn hàng: ").strip()

        if total_amount.replace(".", "", 1).isdigit():
            total_amount = float(total_amount)

            if total_amount > 0:
                break

        print("[Lỗi] ERR-02: Giá trị đơn hàng phải là số tiền lớn hơn 0!")

    new_order = {
        "id": order_id,
        "agent_name": agent_name,
        "total_amount": total_amount,
        "status": "Unpaid"
    }

    orders_list.append(new_order)
    print(f"[Thành công]: Đã tạo đơn hàng {order_id}!")


def update_payment_status(orders_list):
    if not orders_list:
        print("[Thông báo]: Chưa có đơn hàng nào trong hệ thống!")
        return

    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for order in orders_list:
        if order["id"] == order_id:

            if order["status"] == "Paid":
                print("[Lỗi] ERR-04: Đơn hàng này đã được thanh toán trước đó!")
                return

            order["status"] = "Paid"
            print(
                f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN."
            )
            return

    print(f"[Lỗi] ERR-03: Không tìm thấy đơn hàng nào có mã {order_id}!")


def calculate_financials(orders_list):
    revenue = 0

    for order in orders_list:
        if order["status"] == "Paid":
            revenue += order["total_amount"]

    discount_rate = 0.05 if revenue >= 100_000_000 else 0
    discount_amount = revenue * discount_rate

    return revenue, discount_rate, discount_amount


def is_valid_menu(choice):
    return choice.isdigit() and 1 <= int(choice) <= 5


def main():
    orders_list = []

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ĐẠI LÝ =====")
        print("1. Xem danh sách đơn hàng")
        print("2. Tạo mới đơn hàng")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính doanh thu và chiết khấu")
        print("5. Thoát")

        choice = input("Nhập lựa chọn của bạn: ").strip()

        if not is_valid_menu(choice):
            print("[Lỗi] ERR-05: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")
            continue

        match int(choice):
            case 1:
                show_orders(orders_list)

            case 2:
                create_order(orders_list)

            case 3:
                update_payment_status(orders_list)

            case 4:
                revenue, discount_rate, discount_amount = calculate_financials(
                    orders_list
                )

                print("\n===== BÁO CÁO TÀI CHÍNH =====")
                print(f"Tổng doanh thu thực tế: {revenue:,.0f} VND")
                print(f"Tỷ lệ chiết khấu: {discount_rate * 100:.0f}%")
                print(f"Số tiền chiết khấu: {discount_amount:,.0f} VND")

            case 5:
                print("Đã thoát chương trình.")
                break


main()