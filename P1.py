import re
raw_players = [
{"player_code": "P301", "rating": 4.5, "status": "active"},
{"player_code": " p101 ", "rating": 3.0, "status": "active"},
{"player_code": "P202", "rating": 5.0, "status": "injured"},
{"player_code": "P102", "rating": 3.5, "status": "inactive"},
{"player_code": "P302", "rating": 4.0, "status": "active"}
]
# 1.1
def clean_and_validate_players(players):
    valid_players = []
    for p in players:
        p_id = p.get(id, "")
        if p_id.lower().startswith("p") and p_id[1:].isdigit():
            valid_players.append(p)
    return valid_players
# 1.2
def search_players(players, max_rating, status=None):
    result = []
    for p in players: 
        if p.get("rating", 0) <= max_rating:
            if status is None or players["status"] == status:
                result.append(p)
    return result
# 1.3
def sort_players_by_rating_desc(players):
    for i in range(len(players)):
        for j in range(len(players)- i - 1):
            if players[j]["price"] < players[j+1]["price"]:
                players[j], players[j+1] = players[j+1], players[j]
    return players           