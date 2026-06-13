import logging


devices = [
    {
        'id': 'M01',
        'location': 'Mechanical Shop A',
        'old_index': 1200,
        'new_index': 4500,
        'status': 'Normal'
    },
    {
        'id': 'M02',
        'location': 'Assembly Line B',
        'old_index': 2300,
        'new_index': 8500,
        'status': 'Overload'
    }
]


def setup_logging():
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(levelname)s - %(message)s',
        filename='log_energy.log',
        filemode='a',
        encoding='utf-8'
    )


def show_devices(device_list):
    if not device_list:
        print('Hệ thống chưa có thiết bị')
        return

    print(
        f'{"ID":<10}{"Location":<25}'
        f'{"Old":<15}{"New":<15}{"Status":<15}'
    )

    for device in device_list:
        print(
            f'{device["id"]:<10}'
            f'{device["location"]:<25}'
            f'{device["old_index"]:<15}'
            f'{device["new_index"]:<15}'
            f'{device["status"]:<15}'
        )


def input_number(text):
    while True:
        try:
            value = int(input(text))

            if value < 0:
                print('Giá trị phải >= 0')
                continue

            return value

        except ValueError:
            print('Dữ liệu phải là số')


def find_device(device_list, device_id):
    for device in device_list:
        if device['id'] == device_id:
            return device

    return None


def update_indices(device_list):
    device_id = input('Nhập mã thiết bị: ')

    device = find_device(device_list, device_id)

    if device is None:
        logging.error('ERR-E01 Không tìm thấy thiết bị')
        print('ERR-E01 Không tìm thấy thiết bị')
        return

    old_index = input_number('Nhập chỉ số cũ: ')

    while True:
        new_index = input_number('Nhập chỉ số mới: ')

        if new_index < old_index:
            logging.error('ERR-E02 Chỉ số mới nhỏ hơn chỉ số cũ')
            print('ERR-E02 Chỉ số mới phải >= chỉ số cũ')
            continue

        break

    device['old_index'] = old_index
    device['new_index'] = new_index

    logging.info(
        f'Cập nhật {device_id} thành công'
    )

    print('Cập nhật thành công')


def activate_warning(device_list):
    device_id = input('Nhập mã thiết bị: ')

    device = find_device(device_list, device_id)

    if device is None:
        logging.error('ERR-E01 Không tìm thấy thiết bị')
        print('ERR-E01 Không tìm thấy thiết bị')
        return

    if device['status'] == 'Overload':
        logging.error('ERR-E04 Thiết bị đã quá tải')
        print('ERR-E04 Thiết bị đã quá tải')
        return

    energy = device['new_index'] - device['old_index']

    if energy > 5000:
        device['status'] = 'Overload'

        logging.warning(
            f'Thiết bị {device_id} quá tải'
        )

        print('Kích hoạt cảnh báo quá tải thành công')

    else:
        print('Thiết bị chưa đạt mức quá tải')


def calculate_energy_financials(device_list):
    total_energy = 0

    for device in device_list:
        total_energy += (
            device['new_index']
            -
            device['old_index']
        )

    price = 3000

    total_money = total_energy * price

    if total_energy >= 50000:
        discount = 3
        total_money = total_money * 0.97

    else:
        discount = 0

    return (
        total_energy,
        discount,
        total_money
    )


def show_financials(device_list):

    energy, discount, money = calculate_energy_financials(
        device_list
    )

    print(
        f'Tổng điện: {energy} kWh'
    )

    print(
        f'Chiết khấu: {discount}%'
    )

    print(
        f'Tổng tiền: {money} VND'
    )


def main():

    setup_logging()

    logging.info('Chương trình bắt đầu')

    while True:

        print(
            '''
SMART ENERGY MONITOR

1. Xem danh sách thiết bị
2. Cập nhật chỉ số điện
3. Kích hoạt cảnh báo
4. Tính điện & chi phí
5. Thoát
'''
        )

        try:
            choice = int(
                input('Chọn chức năng: ')
            )

        except ValueError:
            print('Vui lòng nhập số')
            continue

        match choice:

            case 1:
                show_devices(devices)

            case 2:
                update_indices(devices)

            case 3:
                activate_warning(devices)

            case 4:
                show_financials(devices)

            case 5:
                logging.info('Kết thúc chương trình')
                print('Tạm biệt')
                break

            case _:
                print('Lựa chọn không hợp lệ')


if __name__ == '__main__':
    main()
