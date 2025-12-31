
DICE_DESIGN= {

    1: (

        "┌─────────┐",

        "│         │",

        "│    ●    │",

        "│         │",

        "└─────────┘",

    ),

    2: (

        "┌─────────┐",

        "│  ●      │",

        "│         │",

        "│      ●  │",

        "└─────────┘",

    ),

    3: (

        "┌─────────┐",

        "│  ●      │",

        "│    ●    │",

        "│      ●  │",

        "└─────────┘",

    ),

    4: (

        "┌─────────┐",

        "│  ●   ●  │",

        "│         │",

        "│  ●   ●  │",

        "└─────────┘",

    ),

    5: (

        "┌─────────┐",

        "│  ●   ●  │",

        "│    ●    │",

        "│  ●   ●  │",

        "└─────────┘",

    ),

    6: (

        "┌─────────┐",

        "│  ●   ●  │",

        "│  ●   ●  │",

        "│  ●   ●  │",

        "└─────────┘",

    ),

}


DICE_HEIGHT = len(DICE_DESIGN[1])
SEPARATOR = " "


def render_dice(dice_values: list[int]) -> str:
    dice_faces = [DICE_DESIGN[value] for value in dice_values]

    rows = []
    for i in range(DICE_HEIGHT):
        rows.append(SEPARATOR.join(face[i] for face in dice_faces))

    width = len(rows[0])
    header = " RESULTS ".center(width, "~")

    return "\n".join([header] + rows)
