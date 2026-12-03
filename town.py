# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================

from text import (
    MAIN_SCREEN,
    VALID_MAIN_CHOICES,
    MAIN_REPEAT_MESSAGE
)

from game_utils import Player
from game_utils import Boss
from Bounty import (
    initialize_bounties,
    display_bounty_board,
    choose_bounty,
    create_bounty_enemy,
)
from battle_ground import boss_unlocked, run_encounter



def display_stats(player: Player):
    """
    Display the player's current statistics and inventory.

    The function should display:
    - current gold
    - current health
    - minimum damage
    - maximum damage

    If at least one item is owned, display an INVENTORY heading
    followed by only the items whose ownership flags are True.
    If no items are owned, do not display the INVENTORY heading.
    Displaying information must not change any player attributes.

    The inventory should display each item the player currently owns:
    - Weighted Rock
    - Paper Armor
    - Sharpened Scissors
    - Crown of the Three Hands

    After displaying the player's information, pause until the
    player presses Enter.

    Args:
        player: The Player object representing the current player.
    """

    # Display the player's current stats.
    # HINT: Look at the attributes available in the Player class.
    print(f"Money:      {player.money}")
    print(f"Health:     {player.health}/{player.max_health}")
    print(f"Min Damage: {player.min_damage}")
    print(f"Max Damage: {player.max_damage}")

    items = []
    if player.has_weighted_rock:
        items.append("Weighted Rock")
    if player.has_paper_armor:
        items.append("Paper Armor")
    if player.has_sharpened_scissors:
        items.append("Sharpened Scissors")
    if player.has_exam_answer_key:
        items.append("Exam Answer Key")
    if player.has_crown:
        items.append("Crown of the Three Hands")

    if items:
        print("\nINVENTORY:")
        for item in items:
            print(f"- {item}")

    input("\nPress Enter to continue...")


def chose_what_to_do(player: Player) -> str:
    """
    Display the main town menu and ask the player what they want to do.

    The function should:
    1. Display the player's current statistics and inventory using
       display_stats().
    2. Display the main menu.
    3. Include the player's name in the main menu message.
    4. Ask the player to choose an action.
    5. Validate the player's choice.
    6. Continue asking until a valid choice is entered.
    7. Return the valid choice.

    Args:
        player: The Player object representing the current player.

    Returns:
        The validated choice as a string:
        - "1" for shopping
        - "2" for fighting
        - "3" for resting
        - "exit" for quitting
    """

    # First, display the player's stats and inventory.
    initialize_bounties(player)

    while True:
        display_stats(player)
        display_bounty_board(player)
        print(f"\n{player.name}, what would you like to do?")
        print("1. Shop")
        print("2. Fight a regular enemy")
        print("3. Sleep at the inn")
        print("4. Choose a bounty")
        if boss_unlocked(player):
            print("5. Challenge The Professor")
        else:
            print("5. The Professor [LOCKED: complete all 3 bounties]")
        print("exit. Quit")

        choice = input("Your choice: ").strip().lower()

        if choice in ("1", "2", "3", "exit"):
            return choice

        if choice == "4":
            bounty_id = choose_bounty(player)
            if bounty_id is not None:
                enemy = create_bounty_enemy(bounty_id)
                run_encounter(player, enemy, "bounty", bounty_id)
            continue

        if choice == "5":
            if not boss_unlocked(player):
                print("Complete all 3 active bounties before challenging The Professor.")
                continue

            result = run_encounter(player, Boss(), "boss")
            if result == "victory":
                return "boss_won"
            continue

        print("Please enter 1, 2, 3, 4, 5, or exit.")
