from app.services.tracking import (
    generate_tracking_number,
    is_valid_transition
)


def test_tracking_number_format():
    tracking_number = generate_tracking_number()
    assert tracking_number.startswith("SHP-")
    assert len(tracking_number) == 28


def test_unique_tracking_numbers():
    numbers = {
        generate_tracking_number()
        for _ in range(100)
    }
    assert len(numbers) == 100


def test_valid_status_transitions():
    assert is_valid_transition("created", "picked_up")
    assert is_valid_transition("picked_up", "in_transit")
    assert is_valid_transition("in_transit", "out_for_delivery")
    assert is_valid_transition("out_for_delivery", "delivered")


def test_invalid_status_transition():
    assert not is_valid_transition("created", "delivered")


def test_delivered_is_final():
    assert not is_valid_transition("delivered", "picked_up")


def test_duplicate_status():
    assert not is_valid_transition("in_transit", "in_transit")