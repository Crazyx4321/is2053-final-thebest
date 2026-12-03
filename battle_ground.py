# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================
import sys
import random

from game_utils import Player, Enemy
from text import (
    FIGHT_RUN_MESSAGE,
    VALID_FIGHT_RUN_CHOICES,
    FIGHT_RUN_REPEAT_MESSAGE,
    RPS_MESSAGE,
    VALID_RPS_CHOICES,
    RPS_REPEAT_MESSAGE,
)
from constants import RPS_MAP
from constants import AMBUSH_POOL, ENCOUNTER_CHANCE
from game_utils import Boss
from Bounty import complete_bounty 


# THIS FILE IS DONE, COMPLETED BY CORBIN DO NOT EDIT


#######################################################
# HELPERS
#######################################################

def check_if_win_or_dead(player: Player, enemy: Enemy) -> tuple[bool, str]:
    """
    Check whether the battle has ended.

    The battle is over when either:
    - the enemy's health is 0 or less
    - the player's health is 0 or less

    Returns:
        A tuple containing:
        - a Boolean indicating whether the fight is over
        - a string identifying the winner

        The winner should be:
        - "player" if the enemy has been defeated
        - "enemy" if the player has been defeated
        - an empty string if the battle is still continuing
    """

    # Start by assuming the fight is still going.
    fights_over = False
    winner = ""

    # If the enemy has no health left,
    # the player won.
    # HINT: look at what attributes the enemy has
    if enemy.health <= 0:
        fights_over = True
        winner = "player"

    # Otherwise, if the player has no health left,
    # the enemy won.
    # HINT: look at what attributes the player has
    elif player.health <= 0:
        fights_over = True
        winner = "enemy"

    # Return BOTH values as a tuple.
    return fights_over, winner


def fight_or_run(player: Player, enemy: Enemy) -> str:
    """
    Ask the player whether they want to fight or run.

    The function should:
    1. Display the fight-or-run message.
    2. Include the enemy's name in the message.
    3. Include the player's current health in the message.
    4. Ask the player to choose whether to fight or run.
    5. Validate the player's choice.
    6. Continue asking until a valid choice is entered.
    7. Return the valid choice.

    Args:
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.

    Returns:
        The player's validated fight-or-run choice as a string.
    """

    # Start with the provided fight message.
    fight_message = FIGHT_RUN_MESSAGE

    # Replace the placeholders in the message.
    #
    # HINT: look at the fight_run_message
    # Replace ~ENEMYNAME~ with the enemy's name.
    # Replace ~HEALTH~ with the player's current health as a string.
    # my_string.replace("old text", "new text")
    fight_message = fight_message.replace("~ENEMYNAME~", enemy.name)
    fight_message = fight_message.replace("~HEALTH~", str(player.health))

    # Ask the player whether they want to fight or run.
    fight_run_choice = input(fight_message)

    # Validate the player's choice.
    while fight_run_choice not in VALID_FIGHT_RUN_CHOICES:
        fight_run_choice = input(FIGHT_RUN_REPEAT_MESSAGE)

    return fight_run_choice


def determine_rps_winner(
    player_rps_choice: int,
    enemy_rps_choice: int
) -> int:
    """
    Determine the winner of one Rock-Paper-Scissors round.

    The choices use the following values:
    - 1 = Rock
    - 2 = Paper
    - 3 = Scissors

    The function should:
    1. Display the player's choice.
    2. Display the enemy's choice.
    3. Determine whether the player wins, loses, or draws.
    4. Display an appropriate message describing the result.

    Returns:
        1 if the player wins.
        2 if the enemy wins.
        3 if the round is a draw.
        note we are returning integers not strings.
    """

    # RPS_MAP converts the numbers 1, 2, and 3
    # into the words Rock, Paper, and Scissors.
    #CHECK FUNCTIONALITY
    player_choice_text = RPS_MAP[player_rps_choice]
    enemy_choice_text = RPS_MAP[enemy_rps_choice]

    print()
    print(f"You picked: {player_choice_text}")
    print(f"They picked: {enemy_choice_text}")
    print()

    # If both choices are the same, it is a draw.
    #NOT SURE ABOUT THIS, PLS CHECK FUNCTIONALITY
    if player_choice_text == enemy_choice_text:
        print(f"You both chose {player_choice_text}")
        return 3

    # Otherwise, check all three ways the player can win.
    elif (
        # Rock beats Scissors
        (player_choice_text == "Rock" and enemy_choice_text == "Scissors")
        or
        # Paper beats Rock
        (player_choice_text == "Paper" and enemy_choice_text == "Rock")
        or
        # Scissors beat Paper
        (player_choice_text == "Scissors" and enemy_choice_text == "Paper")
    ):
        print(
            f"You win! {player_choice_text} "
            f"beats {enemy_choice_text}"
        )
        return 1

    # If it was not a draw and the player did not win,
    # the enemy must have won.
    else:
        print(
            f"You lose! {enemy_choice_text} "
            f"beats {player_choice_text}"
        )
        return 2


def handle_outcome(
    rps_outcome: int,
    player: Player,
    enemy: Enemy
):
    """
    Apply damage based on the result of a Rock-Paper-Scissors round.

    If the player wins:
    - Generate a random amount of damage between the player's
      minimum and maximum damage.
    - Apply that damage to the enemy.
    - Display the amount of damage dealt.

    If the enemy wins:
    - Generate a random amount of damage between the enemy's
      minimum and maximum damage.
    - Apply that damage to the player.
    - Display the amount of damage taken.

    If the round is a draw:
    - No damage should be dealt.

    Args:
        rps_outcome: The result of the Rock-Paper-Scissors round.
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.
    """

    # Outcome 1 means the player won the RPS round.
    # HINT: rps_outcome is an integer: 1 = player wins, 2 = enemy wins, 3 = draw.
    if rps_outcome == 1:

        # Generate damage using the player's damage range.
        dmg_amount = random.randint(
            player.min_damage,
            player.max_damage
        )

        print(f"You deal {dmg_amount} damage to the enemy!")

        # Apply damage to the enemy.
        # HINT: Look at the Enemy methods in game_utils.py.
        enemy.take_damage(dmg_amount)

    # Outcome 2 means the enemy won the RPS round.
    elif rps_outcome == 2:

        # Generate damage using the enemy's damage range.
        dmg_amount = random.randint(
            enemy.min_damage,
            enemy.max_damage
        )

        print(f"You take {dmg_amount} damage!")

        # Apply damage to the player.
        player.take_damage(dmg_amount)

    # Outcome 3 is a draw, so no damage occurs.
    elif rps_outcome == 3:
        pass


def rps(player: Player, enemy: Enemy) -> int:
    """
    Run one Rock-Paper-Scissors round.

    The function should:
    1. Ask the player to choose Rock, Paper, or Scissors.
    2. Validate the player's choice.
    3. Convert the player's valid choice to an integer.
    4. Generate the enemy's choice.
    5. Determine the winner using determine_rps_winner().
    6. Return the result of the round.

    Args:
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.

    Returns:
        1 if the player wins.
        2 if the enemy wins.
        3 if the round is a draw.
    """

    # Ask the player to choose Rock, Paper, or Scissors.
    enemy_rps_choice = choose_enemy_move(player, enemy)
    revealed = False

    while True:
        print(RPS_MESSAGE)
        if not player.has_exam_answer_key:
            print("Exam Answer Key: not owned")
        elif enemy.answer_key_used:
            print("Exam Answer Key: already used this battle")
        else:
            print("Enter 4 to use Exam Answer Key (once this battle)")

        if revealed:
            print(f"Revealed enemy move: {RPS_MAP[enemy_rps_choice]}")

        choice = input("Your choice: ").strip()
        if choice == "4":
            if not player.has_exam_answer_key:
                print("You do not own an Exam Answer Key.")
            elif enemy.answer_key_used:
                print("You already used the key in this battle.")
            else:
                enemy.answer_key_used = True
                revealed = True
            continue

        if choice not in VALID_RPS_CHOICES:
            print("Enter 1, 2, or 3 for a move, or 4 for the key.")
            continue

        player_rps_choice = int(choice)
        outcome = determine_rps_winner(player_rps_choice, enemy_rps_choice)
        player.move_counts[player_rps_choice] += 1
        enemy.previous_player_move = player_rps_choice
        return outcome


def flee():
    """
    Display a message indicating that the player fled the battle
    and returned to town.
    """

    print(f"The player has fled from the battle and has returned to town.")




def defeat():
    """
    Handle the player losing the battle.

    The function should:
    1. Tell the player that their health reached zero.
    2. Display a game-over message.
    3. Pause until the player presses Enter.
    4. End the program.
    """

    print("Your health has reached zero.")
    print("Game Over! Press enter to exit the game.")

    # Pause before ending the program.
    # Hint: use an input() without assignment
    input()

    # End the program.
    sys.exit()



def victory(player: Player, enemy: Enemy, encounter_type="regular", bounty_id=None):
    print(f"\nYou have defeated {enemy.name}!")

    if encounter_type == "bounty":
        gold = complete_bounty(player, bounty_id)
        print(f"Bounty reward: {gold} gold!")
    elif encounter_type == "boss":
        player.professor_defeated = True
        player.has_crown = True
        print("The Professor gives up the Crown of the Three Hands!")
    else:
        if encounter_type == "ambush":
            gold = random.randint(1, 3)
        else:
            gold = random.randint(5, 10)
        player.money += gold
        print(f"You earned {gold} gold!")

    player.win_counter += 1


#######################################################
# MAIN FUNCTION
#######################################################

def battle(player: Player):
    enemy = Enemy(
        name="Clarg'ar",
        health=6,
        min_damage=1,
        max_damage=3
    )
    return run_encounter(player, enemy, "regular")

def boss_unlocked(player: Player) -> bool:
    return (
        len(player.active_bounties) == 3
        and len(set(player.active_bounties)) == 3
        and all(
            bounty_id in player.completed_bounties
            for bounty_id in player.active_bounties
        )
    )


def choose_enemy_move(player: Player, enemy: Enemy) -> int:
    if enemy.behavior == "professor":
        if not enemy.phase_two and enemy.health * 2 < enemy.max_health:
            enemy.phase_two = True
            print("\nPHASE 2: The Professor opens his gradebook!")
            print("He is now studying your moves from every battle.")

        if enemy.phase_two:
            highest_count = max(player.move_counts.values())
            if highest_count == 0:
                return random.randint(1, 3)

            favorite_moves = [
                move for move, count in player.move_counts.items()
                if count == highest_count
            ]
            favorite = random.choice(favorite_moves)
            counters = {1: 2, 2: 3, 3: 1}
            return counters[favorite]

        return random.randint(1, 3)

    if enemy.behavior == "mimic":
        if enemy.previous_player_move is not None:
            if random.random() < 0.75:
                return enemy.previous_player_move
        return random.randint(1, 3)

    if enemy.behavior == "oracle":
        if enemy.previous_player_move is not None:
            if random.random() < 0.60:
                counters = {1: 2, 2: 3, 3: 1}
                return counters[enemy.previous_player_move]
        return random.randint(1, 3)

    favorite_moves = {
        "rock_fan": 1,
        "paper_fan": 2,
        "scissors_fan": 3,
    }
    if enemy.behavior in favorite_moves:
        if random.random() < 0.60:
            return favorite_moves[enemy.behavior]

    return random.randint(1, 3)

def run_encounter(player: Player, enemy: Enemy, encounter_type, bounty_id=None):
    if encounter_type not in ("regular", "bounty", "ambush", "boss"):
        raise ValueError("Unknown encounter type")

    is_boss = isinstance(enemy, Boss) or enemy.behavior == "professor"
    if is_boss or encounter_type == "boss":
        if not isinstance(enemy, Boss) or encounter_type != "boss":
            print("The Professor must be challenged through the boss option.")
            return "fled"
        if not boss_unlocked(player):
            print("The Professor is locked. Complete all 3 active bounties first.")
            return "fled"
        if player.professor_defeated:
            print("You already defeated The Professor.")
            return "fled"

    if encounter_type == "bounty":
        if bounty_id not in player.active_bounties:
            print("That bounty is not active.")
            return "fled"
        if bounty_id in player.completed_bounties:
            print("That bounty is already completed.")
            return "fled"

    if player.health <= 0:
        defeat()

    enemy.previous_player_move = None
    enemy.answer_key_used = False
    enemy.phase_two = False

    if fight_or_run(player, enemy) == "2":
        flee()
        input("Press Enter to continue...")
        return "fled"

    while True:
        print(f"\nYour health: {player.health}/{player.max_health}")
        print(f"{enemy.name}: {enemy.health}/{enemy.max_health} health")
        outcome = rps(player, enemy)
        handle_outcome(outcome, player, enemy)
        fights_over, winner = check_if_win_or_dead(player, enemy)

        if fights_over:
            if winner == "enemy":
                defeat()
            victory(player, enemy, encounter_type, bounty_id)
            input("Press Enter to continue...")
            return "victory"

        input("Press Enter to continue...")


def maybe_ambush(player: Player) -> bool:
    if random.random() >= ENCOUNTER_CHANCE:
        return True

    details = random.choice(AMBUSH_POOL)
    print(f"\nAMBUSH! {details['name']}")
    print(details["description"])
    enemy = Enemy(
        name=details["name"],
        health=details["health"],
        min_damage=details["min_damage"],
        max_damage=details["max_damage"]
    )
    result = run_encounter(player, enemy, "ambush")
    return result == "victory"