
STARTING_MONEY_LOW = 0
STARTING_MONEY_HIGH = 10

STARTING_HEALTH_LOW = 10
STARTING_HEALTH_HIGH = 15

STARTING_MIN_DMG_LOW = 1
STARTING_MIN_DMG_HIGH = 3

STARTING_MAX_DMG_LOW = 8
STARTING_MAX_DMG_HIGH = 12

INN_PRICE = 1

RPS_MAP = {
    1: "Rock",
    2: "Paper",
    3: "Scissors",
}

ROCK_PRICE = 5
ROCK_MIN_DAMAGE_BONUS = 5

PAPER_PRICE = 5
PAPER_MAX_HEALTH_BONUS = 20

SCISSORS_PRICE = 5
SCISSORS_MAX_DAMAGE_BONUS = 5

CROWN_PRICE = 30

EXAM_ANSWER_KEY_PRICE = 35

ENCOUNTER_CHANCE = 0.20

AMBUSH_POOL = [
    {
        "name": "Coin Snatcher",
        "description": "A petty thief who ambushes shoppers.",
        "health": 6,
        "min_damage": 1,
        "max_damage": 2,
    },
    {
        "name": "Pantry Rat",
        "description": "An oversized rat searching for food near the shop or inn.",
        "health": 4,
        "min_damage": 1,
        "max_damage": 2,
    },
    {
        "name": "Sleepwalking Goblin",
        "description": "A confused goblin who starts trouble with travelers.",
        "health": 5,
        "min_damage": 1,
        "max_damage": 2,
    },
]

BOUNTY_POOL = {
    "mimic": {
        "name": "The Mimic",
        "description": "Studies and imitates your last attack.",
        "threat": "Medium",
        "health": 24,
        "min_damage": 2,
        "max_damage": 4,
        "reward": 20,
        "behavior": "mimic",
    },
    "bandit": {
        "name": "Rockhand Bandit",
        "description": "A roadside robber who favors brute force.",
        "threat": "Low",
        "health": 14,
        "min_damage": 1,
        "max_damage": 3,
        "reward": 12,
        "behavior": "rock_fan",
    },
    "duelist": {
        "name": "Paper Duelist",
        "description": "A boastful challenger fond of paper tricks.",
        "threat": "Low",
        "health": 16,
        "min_damage": 1,
        "max_damage": 3,
        "reward": 12,
        "behavior": "paper_fan",
    },
    "knight": {
        "name": "Iron Scissor Knight",
        "description": "An armored fighter who favors scissors.",
        "threat": "High",
        "health": 34,
        "min_damage": 3,
        "max_damage": 6,
        "reward": 30,
        "behavior": "scissors_fan",
    },
    "oracle": {
        "name": "The Oracle",
        "description": "Anticipates a repeat of your previous attack.",
        "threat": "High",
        "health": 36,
        "min_damage": 3,
        "max_damage": 6,
        "reward": 30,
        "behavior": "oracle",
    },
}
