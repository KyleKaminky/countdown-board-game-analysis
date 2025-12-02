import itertools
import matplotlib.pyplot as plt

DICE_VALUES = [1,2,3,4,5,6]
ROLLS_WITH_SPECIAL_RULES = [(5,6), (6,6)]
WOODEN_PEG_OPTIONS = [1,2,3,4,5,6,7,8,9,10]

def _swap_dice(dice_1, dice_2):
    temp = dice_1
    dice_1 = dice_2
    dice_2 = temp
    return dice_1, dice_2

def _whole_division(a, b):
    if b != 0 and a % b == 0:
        return a // b
    raise ValueError(f"Issue dividing {a}/{b}")


def main():
    print(f"You are rolling two die, the options for each dice are: {DICE_VALUES}")

    # Find all die combos
    possible_rolls = list(itertools.combinations_with_replacement(DICE_VALUES, 2))
    print(f"There are {len(possible_rolls)} possible rolls you can get.")

    results = {}
    
    for (dice_1, dice_2) in possible_rolls:
        if dice_1 > dice_2:
            dice_1, dice_2 = _swap_dice(dice_1, dice_2)

        if (dice_1, dice_2) in ROLLS_WITH_SPECIAL_RULES:
            print(f"Skipping {dice_1},{dice_2} roll because it has special rules.")
            continue

        add = dice_1 + dice_2
        subtract = dice_2 - dice_1
        multiply = dice_1 * dice_2
        divide = _whole_division(dice_2, dice_1)
        options = [add, subtract, multiply, divide]
        for option in options:
            if option in WOODEN_PEG_OPTIONS:
                results[str(option)] = results.get(str(option), 0) + 1

    sorted_items = sorted(results.items(), key=lambda x: int(x[0]))
    print(sorted_items)

    roll_options = [k for k,_ in sorted_items]
    values = [v for _,v in sorted_items]
    plt.bar(roll_options, values)
    plt.xlabel("Keys")
    plt.ylabel("Values")
    plt.title("Bar Chart of Dictionary")
    plt.show()
        



if __name__ == "__main__":
    main()



