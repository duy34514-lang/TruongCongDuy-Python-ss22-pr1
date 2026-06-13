from pr1 import calculate_energy_financials


def test_without_discount():

    devices = [
        {
            'id': 'A',
            'location': 'X',
            'old_index': 0,
            'new_index': 10000,
            'status': 'Normal'
        }
    ]

    result = calculate_energy_financials(devices)

    assert result == (
        10000,
        0,
        30000000
    )


def test_with_discount():

    devices = [
        {
            'id': 'A',
            'location': 'X',
            'old_index': 0,
            'new_index': 50000,
            'status': 'Normal'
        }
    ]

    result = calculate_energy_financials(devices)

    assert result == (
        50000,
        3,
        145500000
    )


def test_multiple_devices():

    devices = [
        {
            'id': 'A',
            'location': 'X',
            'old_index': 1000,
            'new_index': 6000,
            'status': 'Normal'
        },
        {
            'id': 'B',
            'location': 'Y',
            'old_index': 2000,
            'new_index': 7000,
            'status': 'Normal'
        }
    ]

    result = calculate_energy_financials(devices)

    assert result == (
        10000,
        0,
        30000000
    )
