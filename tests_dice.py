from dice import parse_num_dice, roll_dice


def test_parse_num_dice_valid():
    assert parse_num_dice("3") == 3


def test_parse_num_dice_invalid():
    try:
        parse_num_dice("9")
        assert False
    except ValueError:
        assert True


def test_roll_dice():
    rolls = roll_dice(5)
    assert len(rolls) == 5
    assert all(1 <= r <= 6 for r in rolls)
