import random


def parse_num_dice(value: str) -> int:
    if value.strip() in {"1", "2", "3", "4", "5", "6"}:
        return int(value)
    raise ValueError("Number of dice must be between 1 and 6")


def roll_dice(num_dice: int) -> list[int]:
    if not 1 <= num_dice <= 6:
        raise ValueError("Number of dice must be between 1 and 6")
    return [random.randint(1, 6) for _ in range(num_dice)]
