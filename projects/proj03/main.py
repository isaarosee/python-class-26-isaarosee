# Starting file for PROJECT 3
# Include your course number, student first and last name, and date in the comment header
# CS31 Isabella Garcia 11/29/26

import random
# added to easily have a function if/when user says no, book help
def get_yes_no(question):
    answer = input(question).lower()
    while answer != "yes" and answer != "no":
        print("Sorry, invalid input. Please type yes or no.")
        answer = input(question).lower()
    return answer
# create character type options, at least 5
def create_character(name):
    character_types = ["Water Type", "Fire Type", "Air Type",
                       "Earth Type", "Metal Type"]
    character_number = random.randint(1, 5)
    if character_number == 1:
        character_type = "Water Type"
    elif character_number == 2:
        character_type = "Fire Type"
    elif character_number == 3:
        character_type = "Air Type"
    elif character_number == 4:
        character_type = "Earth Type"
    else:
        character_type = "Metal Type"
    stats = {
        "Strength": random.randint(1, 20),
        "Intellect": random.randint(1, 20),
        "Hit Points": random.randint(50, 100),
        "Wisdom": random.randint(1, 20),
        "Charisma": random.randint(1, 20),
        "Agility": random.randint(1, 20)
    }
    character = {
        "name": name,
        "type": character_type,
        "stats": stats
    }
    return character
# show character info in output
def display_character(character):
    print("\n==============================")
    print("       CHARACTER DETAILS")
    print("==============================")
    print("Name:", character["name"])
    print("Type:", character["type"])
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    for stat, value in character["stats"].items():
        print(stat + ":", value)
    print("==============================")
# asking if they want to battle after creating character
def ask_to_battle():
    fight = get_yes_no("\nDo you wish to battle the Final Boss? (yes/no): ")
    return fight
# BOSS FIGHT
def battle(player, boss):
    print("\n================================")
    print("          BOSS BATTLE!")
    print("================================")
    player_hp = player["stats"]["Hit Points"]
    boss_hp = boss["stats"]["Hit Points"]
    print(player["name"], "VS", boss["name"])
    print("\nThe battle begins!")
    while player_hp > 0 and boss_hp > 0:
        damage = random.randint(5, 20)
        boss_hp -= damage
        print("\n" + player["name"], "attacks!")
        print("Deals", damage, "damage!")
        print(boss["name"], "HP:", max(0, boss_hp))
        if boss_hp <= 0:
            break
        damage = random.randint(5, 20)
        player_hp -= damage
        print("\n" + boss["name"], "attacks!")
        print("Deals", damage, "damage!")
        print(player["name"], "HP:", max(0, player_hp))
    print("\n================================")
    print("          BATTLE RESULTS")
    print("================================")
    if player_hp <= 0:
        print(boss["name"], "WINS!")
        print(player["name"], "has been defeated!")
    else:
        print(player["name"], "WINS!")
        print("The Phoenix King has been defeated!")
    print("================================")
# pre-made boss, happens for every player but their character is diff
boss = {
    "name": "The Phoenix King",
    "type": "Fire Type",
    "stats": {
        "Strength": 18,
        "Intellect": 20,
        "Hit Points": 85,
        "Wisdom": 16,
        "Charisma": 4,
        "Agility": 12
    }
}
# main program timeee
print("********************************")
print("    CHARACTER GENERATOR GAME")
print("********************************")
play = get_yes_no("\nWould you like to create a character? (yes/no): ")
while play == "yes":
    name = input("\nEnter your character's name: ")
    player = create_character(name)
    display_character(player)
    again = get_yes_no("\nWould you like to generate a different character? (yes/no): ")
    while again == "yes":
        name = input("\nEnter your new character's name: ")
        player = create_character(name)
        display_character(player)
        again = get_yes_no("\nWould you like to generate a different character? (yes/no): ")
    print("\nYour opponent will be:")
    display_character(boss)
    fight = ask_to_battle()
    if fight == "yes":
        battle(player, boss)
        again = get_yes_no("\nWould you like to battle the Phoenix King again? (yes/no): ")
        while again == "yes":
            battle(player, boss)
            again = get_yes_no("\nWould you like to battle again? (yes/no): ")
    else:
        print("\nYou decided not to battle today!")
    play = get_yes_no("\nWould you like to create a new character and play again? (yes/no): ")
# closing statement
print("\nThanks for playing my Character Generator Game! Goodbye!")