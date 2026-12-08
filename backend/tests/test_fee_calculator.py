
from app.fee_calculator import calculate_fee


def test_fee_for_10_dollars():
    assert calculate_fee(10) == 2.00


def test_fee_for_50_dollars():
    assert calculate_fee(50) == 2.00


def test_fee_for_66_67_dollars():
    assert calculate_fee(66.67) == 2.00


def test_fee_for_100_dollars():
    assert calculate_fee(100) == 3.00


def test_fee_for_1000_dollars():
    assert calculate_fee(1000) == 30.00
