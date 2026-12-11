# Nested Dictionaries
# A dictionary can contain dictionaries, this is called nested dictionaries.
team = {
    "player1": {
        "name": "Ana",
        "number": 7
    },
    "player2": {
        "name": "Ben",
        "number": 10
    },
    "player3": {
        "name": "Cleo",
        "number": 23
    }
}
print(team)

# Or, if you want to add three dictionaries into a new dictionary, create three dictionaries first:
player1 = {
    "name": "Ana",
    "number": 7
}
player2 = {
    "name": "Ben",
    "number": 10
}
player3 = {
    "name": "Cleo",
    "number": 23
}

team = {
    "player1": player1,
    "player2": player2,
    "player3": player3
}
print(team)

# Access Items in Nested Dictionaries
# To access items from a nested dictionary, you use the name of the dictionaries, starting with the outer dictionary:
print(team["player2"]["name"])
print(team["player3"]["number"])

# Change a value inside a nested dictionary
team["player1"]["number"] = 9
print(team["player1"])

# Add a new inner dictionary
team["player4"] = {"name": "Dara", "number": 5}
print(len(team))

# Loop Through Nested Dictionaries
# You can loop through a dictionary by using the items() method:
for key, player in team.items():
    print(key)

    for field in player:
        print(field + ":", player[field])
