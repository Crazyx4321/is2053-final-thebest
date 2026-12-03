import random

from constants import BOUNTY_POOL
from game_utils import Enemy


def initialize_bounties(player):
    if player.active_bounties:
        return

    other_ids = [bounty_id for bounty_id in BOUNTY_POOL if bounty_id != "mimic"]
    player.active_bounties = ["mimic"] + random.sample(other_ids, 2)
    random.shuffle(player.active_bounties)


def display_bounty_board(player):
    print("\n========== BOUNTY BOARD ==========")
    for number, bounty_id in enumerate(player.active_bounties, start=1):
        bounty = BOUNTY_POOL[bounty_id]
        if bounty_id in player.completed_bounties:
            status = "Completed"
        else:
            status = "Unfinished"
        print(
            f"{number}. {bounty['name']} | {bounty['threat']} threat | "
            f"{bounty['reward']} gold | {status}"
        )
        print(f"   {bounty['description']}")

    completed = sum(
        bounty_id in player.completed_bounties
        for bounty_id in player.active_bounties
    )
    print(f"Bounties completed: {completed}/3")


def choose_bounty(player):
    display_bounty_board(player)
    while True:
        choice = input("Choose a bounty number, or 0 to go back: ").strip()
        if choice == "0":
            return None

        valid_numbers = [str(number) for number in range(1, len(player.active_bounties) + 1)]
        if choice not in valid_numbers:
            print("Enter one of the listed numbers, or 0.")
            continue

        bounty_id = player.active_bounties[int(choice) - 1]
        if bounty_id in player.completed_bounties:
            print("You already completed that bounty. Choose another.")
            continue

        return bounty_id


def create_bounty_enemy(bounty_id):
    bounty = BOUNTY_POOL[bounty_id]
    enemy = Enemy(
        name=bounty["name"],
        health=bounty["health"],
        min_damage=bounty["min_damage"],
        max_damage=bounty["max_damage"]
    )
    enemy.behavior = bounty["behavior"]
    return enemy


def complete_bounty(player, bounty_id):
    if bounty_id not in player.active_bounties:
        return 0
    if bounty_id in player.completed_bounties:
        return 0

    player.completed_bounties.append(bounty_id)
    reward = BOUNTY_POOL[bounty_id]["reward"]
    player.money += reward
    return reward
