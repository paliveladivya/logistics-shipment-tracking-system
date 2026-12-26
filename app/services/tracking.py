import secrets


def generate_tracking_number() -> str:
    return "SHP-" + secrets.token_hex(12).upper()


ALLOWED_TRANSITIONS = {
    "created": ["picked_up"],
    "picked_up": ["in_transit"],
    "in_transit": ["out_for_delivery"],
    "out_for_delivery": ["delivered"],
    "delivered": []
}


def is_valid_transition(
    current_status: str,
    new_status: str
) -> bool:
    return new_status in ALLOWED_TRANSITIONS.get(
        current_status, []
    )