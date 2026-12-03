# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================

from game_utils import Player
from text import (
    INN_MESSAGE,
    VALID_INN_CHOICES,
    INN_REPEAT_MESSAGE,
)
from constants import INN_PRICE
from battle_ground import maybe_ambush

def rest(player: Player):
    while True:
        choice = input(INN_MESSAGE)
        while choice not in VALID_INN_CHOICES:
            choice = input(INN_REPEAT_MESSAGE)

        if choice == "2":
            print("You leave the inn.")
            input("Press Enter to continue.")
            return

        if not maybe_ambush(player):
            return

        if player.money < INN_PRICE:
            print("You cannot afford this inn.")
            input("Press Enter to continue.")
            return

        player.money -= INN_PRICE
        player.health = player.max_health
        print("You rested and restored your health.")
        input("Press Enter to continue.")