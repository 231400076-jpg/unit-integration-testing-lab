import pytest
from bank_app import transfer, calculate_interest

def test_transfer_success():
    from_bal, to_bal = transfer(1000, 500, 300)
    assert from_bal == 700
    assert to_bal == 800

def test_transfer_insufficient_balance():
    with pytest.raises(ValueError):
        transfer(200, 500, 400)

def test_transfer_then_interest():
    from_bal, _ = transfer(2000, 1000, 500)
    interest = calculate_interest(from_bal, 10, 1)
    assert round(interest, 2) == 1650.00
