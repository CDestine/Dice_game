from dice import parse_num_dice, roll_dice
from display import render_dice


def main():
    user_input = input("How many dice do you want to roll? [1-6] ")

    try:
        num_dice = parse_num_dice(user_input)
    except ValueError as e:
        print(e)
        return

    rolls = roll_dice(num_dice)
    diagram = render_dice(rolls)

    print(diagram)


if __name__ == "__main__":
    main()
