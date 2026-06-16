import logging


def show_devices(devices):
    if not devices:
        print("Hệ thống trống")
        return

    print("\nID     LOCATION                OLD     NEW     STATUS")
    for d in devices:
        print(f"{d['id']:<6} {d['location']:<22} "
              f"{d['old_index']:<7} {d['new_index']:<7} "
              f"{d['status']:<10}")


def find_device(devices, device_id):
    for d in devices:
        if d["id"] == device_id:
            return d
    return None


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip().upper()
    device = find_device(devices, device_id)

    if not device:
        print("ERR-E01: Không tìm thấy thiết bị")
        return

    try:
        old_index = int(input("Nhập chỉ số cũ: "))
        new_index = int(input("Nhập chỉ số mới: "))

        if old_index < 0 or new_index < 0:
            print("Chỉ số phải >= 0")
            return

        if new_index < old_index:
            print("ERR-E02: Chỉ số mới nhỏ hơn chỉ số cũ")
            return

        device["old_index"] = old_index
        device["new_index"] = new_index

        logging.info(f"Updated device {device_id}")

    except ValueError:
        print("ERR: nhập số không hợp lệ")


def activate_alert(devices):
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