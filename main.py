import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

devices = [
    {'id': 'M01', 'location': 'Mechanical Shop A',
     'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
    {'id': 'M02', 'location': 'Assembly Line B',
     'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
]


def menu():
    print("\n" + "=" * 45)
    print(" SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN ")
    print("=" * 45)
    print("1. Xem danh sách thiết bị giám sát")
    print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
    print("3. Kích hoạt trạng thái cảnh báo quá tải")
    print("4. Tính tổng lượng điện & Chi phí năng lượng")
    print("5. Thoát chương trình")
    print("=" * 45)


def show_devices(devices):
    print("\n--- DANH SÁCH THIẾT BỊ GIÁM SÁT ---")

    if not devices:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print(f"{'MÃ TB':<6} | {'VỊ TRÍ PHÂN XƯỞNG':<25} | "
          f"{'CHỈ SỐ CŨ':<10} | {'CHỈ SỐ MỚI':<10} | {'TRẠNG THÁI'}")

    for d in devices:
        print(f"{d['id']:<6} | {d['location']:<25} | "
              f"{d['old_index']:<10} | {d['new_index']:<10} | "
              f"{d['status']}")


def find_device(devices, device_id):
    for d in devices:
        if d["id"] == device_id:
            return d
    return None


def update_indices(devices):
    print("\n--- CẬP NHẬT CHỈ SỐ ĐIỆN ---")

    device_id = input("Nhập mã thiết bị: ").strip().upper()
    device = find_device(devices, device_id)

    if not device:
        print("ERR-E01: Không tìm thấy thiết bị")
        return

    while True:
        try:
            old_index = int(input("Nhập chỉ số cũ: "))
            new_index = int(input("Nhập chỉ số mới: "))

            if old_index < 0 or new_index < 0:
                print("Chỉ số phải >= 0")
                continue

            if new_index < old_index:
                print("ERR-E02: Chỉ số mới nhỏ hơn chỉ số cũ")
                continue

            device["old_index"] = old_index
            device["new_index"] = new_index

            logging.info(f"Updated device {device_id}")
            print("Cập nhật thành công!")
            break

        except ValueError:
            print("ERR: vui lòng nhập số hợp lệ")


def activate_alert(devices):
    print("\n--- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO ---")

    device_id = input("Nhập mã thiết bị: ").strip().upper()
    device = find_device(devices, device_id)

    if not device:
        print("ERR-E01: Không tìm thấy thiết bị")
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiết bị đã quá tải")
        return

    usage = device["new_index"] - device["old_index"]

    if usage > 5000:
        device["status"] = "Overload"
        logging.warning(f"Overload detected: {device_id}")
        print("Đã kích hoạt cảnh báo quá tải")
    else:
        print("Thiết bị hoạt động bình thường")


def calculate_energy_financials(devices):
    total_kwh = sum(d["new_index"] - d["old_index"] for d in devices)
    total_cost = total_kwh * 3000

    discount = 0.03 if total_kwh >= 50000 else 0
    final_cost = total_cost * (1 - discount)

    return total_kwh, discount * 100, final_cost


def main():
    while True:
        menu()

        try:
            choice = int(input("\nMời chọn chức năng (1-5): "))
        except ValueError:
            print("Sai định dạng, nhập số từ 1-5")
            continue

        if choice == 1:
            show_devices(devices)

        elif choice == 2:
            update_indices(devices)

        elif choice == 3:
            activate_alert(devices)

        elif choice == 4:
            print("\n--- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ---")
            kwh, discount, cost = calculate_energy_financials(devices)

            print(f"Tổng lượng điện tiêu thụ: {kwh:,} kWh")
            print(f"Tỉ lệ chiết khấu áp dụng: {discount}%")
            print(f"Tổng chi phí năng lượng: {cost:,.0f} VND")

            logging.info("Energy report generated")

        elif choice == 5:
            print("Đã thoát chương trình. Hẹn gặp lại!")
            logging.info("System shutdown")
            break

        else:
            print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()