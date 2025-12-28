from typing import Any, List
import random

NUM_STEALS_ALLOWED: int = 3

def _get_player_gifts(game_state: dict[str, Any], player_name: str) -> List[dict[str, Any]]:
    """Return a list of gifts owned by the specified player."""
    return [gift for gift in game_state["gifts"] if gift.get("currently_owned_by") == player_name]

def _get_stealable_gifts(game_state: dict[str, Any], current_player_name: str) -> List[Any]:
    """Return a list of (victim_name, gift) tuples that can be stolen."""
    stealable = []
    for player in game_state["players"]:
        if player["name"] == current_player_name:
            continue
        for gift in _get_player_gifts(game_state, player["name"]):
            if gift.get("steal_count", 0) < NUM_STEALS_ALLOWED and not gift.get("is_dead", False):
                stealable.append((player["name"], gift))
    return stealable

def assign_random_gift(game_state: dict[str, Any], player_name: str) -> bool:
    """Assign a random available gift to the player."""
    available_gifts = [gift for gift in game_state["gifts"] if gift.get("currently_owned_by") is None]
    if not available_gifts:
        print(f"{player_name} wanted to take a gift but none are available.")
        return False

    chosen_gift = random.choice(available_gifts)
    chosen_gift["steal_count"] = 0
    chosen_gift["currently_owned_by"] = player_name
    print(f"{player_name} takes a gift: {chosen_gift['name']}")
    return True

def steal_gift(game_state: dict[str, Any], player_name: str) -> None:
    """Attempt to steal a gift for the player."""
    stealable_gifts = _get_stealable_gifts(game_state, player_name)
    if not stealable_gifts:
        print(f"{player_name} wanted to steal but no gifts are available to steal.")
        return

    # Filter out any gifts that are not actually stealable (defensive check)
    valid_steals = []
    for victim_name, gift in stealable_gifts:
        if gift.get("steal_count", 0) < NUM_STEALS_ALLOWED and not gift.get("is_dead", False):
            valid_steals.append((victim_name, gift))
    if not valid_steals:
        print(f"{player_name} wanted to steal but no valid gifts are available to steal.")
        return

    victim_name, chosen_gift = random.choice(valid_steals)
    chosen_gift["steal_count"] = chosen_gift.get("steal_count", 0) + 1
    chosen_gift["currently_owned_by"] = player_name

    print(f"{player_name} steals a gift from {victim_name}: {chosen_gift['name']}")
    if chosen_gift["steal_count"] == NUM_STEALS_ALLOWED:
        chosen_gift["is_dead"] = True
        print(f"{chosen_gift['name']} has reached the maximum steal limit and can no longer be stolen.")

    # if there are no available gifts left, the victim cannot take a new gift
    if not assign_random_gift(game_state, victim_name):
        print(f"{victim_name} could not take a new gift.")