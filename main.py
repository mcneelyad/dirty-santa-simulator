import json
import random
from typing import Any

from src.services.gift_service import assign_random_gift, steal_gift
from src.utils import load_json_file

ACTION_LIST: list[str] = ["take_gift", "steal_gift"]

def initialize_game_state(gift_data_file: str) -> dict[str, list]:
    """Initialize the game state with gifts and players."""
    gifts_list = load_json_file(gift_data_file)
    players_list = load_json_file('data/players.json')

    # Ensure we have equal number of gifts and players for the game
    gifts = gifts_list[:min(len(gifts_list), len(players_list))]
    players = players_list[:min(len(gifts_list), len(players_list))]

    # Randomize turn order
    turn_order = random.sample(range(len(players)), len(players))

    return {
        "gifts": gifts,
        "players": players,
        "turn_order": turn_order
    }


if __name__ == "__main__":
    game_state = initialize_game_state(gift_data_file='data/gifts.json')
    for turn_order_index in game_state["turn_order"]:
        player = game_state["players"][turn_order_index]
        player_name = player["name"]

        # First player is unable to steal on their first turn
        if turn_order_index == game_state["turn_order"][0]:
            assign_random_gift(game_state, player_name)
        else:
            action = random.choice(ACTION_LIST)
            if action == "take_gift":
                assign_random_gift(game_state, player_name)
            else:
                steal_gift(game_state, player_name)