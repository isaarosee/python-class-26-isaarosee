# Starting file for YOUR FINAL PROJECT
# Include your course number, student first and last name, and date in the comment header
# cs 31 Isabella Garcia 12/13/26
# just want to say thank you for this class! I learned so much that I didn't think I would find value in, if I'm being frank, and it has opened my eyes to a pasttime I truly enjoy. Thank you for making python easy to learn!
import random #random character stats
import csv #holds player data
import os #checks existence of csv file
import time #pauses battle so users can actually see the battle!
#create file name for csv
file_name = "characters.csv"
#create to organize csv file and save easier
gamenames = [
    "name", "type", "Strength", "Intellect",
    "Hit Points", "Wisdom", "Charisma", "Agility",
    "Wins", "Losses", "Level"
]
def get_yes_no(question): #asks user yes or no, keeps asking until valid input
    answer = input(question).strip().lower()
    while answer not in ["yes", "no"]:
        print("Invalid input! Please enter yes or no.")
        answer = input(question).strip().lower()
    return answer
def get_number(question, minimum, maximum): #asks user for number in specified range and prevents numbers outside of range to pass
    while True:
        try:
            number = int(input(question))
            if minimum <= number <= maximum:
                return number
            print("Please enter a number between",
                  minimum, "and", maximum)
        except ValueError:
            print("Please enter a valid number.")
def get_character_name(): #gets users characters name, provided it's not a pre-existing name and <30 but not 0
    while True:
        name = input("Enter your new bender name: ").strip()
        if name == "":
            print("Name cannot be empty.")
        elif len(name) > 30:
            print("Name must be 30 characters or less.")
        elif any(char["name"].lower() == name.lower()
                 for char in load_characters()):
            print("That bender name already exists!")
        else:
            return name
#csv file
def load_characters(): #loads saved characters from csv file
    characters = []
    if not os.path.exists(file_name):
        return characters
    with open(file_name, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if not row:
                continue
            character = {
                "name": row["name"],
                "type": row["type"],
                "stats": {
                    "Strength": int(row["Strength"]),
                    "Intellect": int(row["Intellect"]),
                    "Hit Points": int(row["Hit Points"]),
                    "Wisdom": int(row["Wisdom"]),
                    "Charisma": int(row["Charisma"]),
                    "Agility": int(row["Agility"])
                },
                "wins": int(row["Wins"]),
                "losses": int(row["Losses"]),
                "level": int(row["Level"])
            }
            characters.append(character)
    return characters
def save_characters(characters): #saves character and their battle info to csv file
    with open(file_name, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=gamenames)
        writer.writeheader()
        for character in characters:
            row = {
                "name": character["name"],
                "type": character["type"],
                "Wins": character["wins"],
                "Losses": character["losses"],
                "Level": character["level"]
            }
            for stat, value in character["stats"].items():
                row[stat] = value
            writer.writerow(row)
def create_character(name): #randomly generates character with 0 wins and losses
    character_types = [
        "Water Type",
        "Fire Type",
        "Air Type",
        "Earth Type",
        "Metal Type"
    ]
    stats = {
        "Strength": random.randint(5, 20),
        "Intellect": random.randint(5, 20),
        "Hit Points": random.randint(70, 120),
        "Wisdom": random.randint(5, 20),
        "Charisma": random.randint(5, 20),
        "Agility": random.randint(5, 20)
    }
    character = {
        "name": name,
        "type": random.choice(character_types),
        "stats": stats,
        "wins": 0,
        "losses": 0,
        "level": 1
    }
    return character
def create_new_character(): #allows user to randomly generate new character with 0 wins and losses
    characters = load_characters()
    print("\n𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜ CREATE BENDER 𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜")
    name = get_character_name()
    character = create_character(name)
    characters.append(character)
    save_characters(characters)
    print("\nYour new bender has been created!")
    display_character(character)
#character info
def display_character(character): #displays characters name, type, and level
    print("\n𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜ 𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜")
    print("       BENDER DETAILS")
    print("𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜ 𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜")
    print("Name:", character["name"])
    print("Type:", character["type"])
    print("Level:", character["level"])
    print("𓆝 𓆟 𓆞 𓆝 𓆟 𓆝 𓆟 𓆞 𓆝 𓆟 𓆝 𓆟")
    for stat, value in character["stats"].items():
        print(stat + ":", value)
    print("𓆝 𓆟 𓆞 𓆝 𓆟 𓆝 𓆟 𓆞 𓆝 𓆟 𓆝 𓆟")
    print("Wins:", character["wins"])
    print("Losses:", character["losses"])
    print("𓆝 𓆟 𓆞 𓆝 𓆟 𓆝 𓆟 𓆞 𓆝 𓆟 𓆝 𓆟")
#all characters
def list_characters(): #prints saved characters from csv file
    characters = load_characters()
    print("\n𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜ BENDER TEAM 𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜")
    if len(characters) == 0:
        print("No benders found.")
        return
    for number, character in enumerate(characters, 1):
        print("\nBender #" + str(number))
        print("𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜")
        print("Name:", character["name"])
        print("Type:", character["type"])
        print("Level:", character["level"])
        print("HP:", character["stats"]["Hit Points"])
        print("Strength:", character["stats"]["Strength"])
        print("Agility:", character["stats"]["Agility"])
        print("Wins:", character["wins"])
        print("Losses:", character["losses"])
    print("\nTotal Benders:", len(characters))
def search_character(): #allows user to search for any character by name with their stats visible
    characters = load_characters()
    print("\n=𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜ SEARCH BENDER 𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜")
    name = input("Enter bender name to search: ").strip()
    for character in characters:
        if character["name"].lower() == name.lower():
            display_character(character)
            return
    print("Sorry! Bender not found.")
#delete character
def delete_character(): #allows user to delete any character, providing a confirmation screen before being finalized
    characters = load_characters()
    print("\n✘𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜ DELETE BENDER 𓈒𓏸.°• ᨒ ˗ˏˋ ঌ ˎˊ˗ ꩜✘")
    name = input("Enter bender name to delete: ").strip()
    for character in characters:
        if character["name"].lower() == name.lower():
            display_character(character)
            confirm = get_yes_no(
                "\nAre you sure you want to delete this bender? (yes/no): "
            )
            if confirm == "yes":
                characters.remove(character)
                save_characters(characters)
                print("\nBender successfully deleted!")
            else:
                print("\nDeletion cancelled.")
            return
    print("Bender not found.")
#battle info
def calculate_damage(attacker): #calculates random attack damage from characters stats
    strength = attacker["stats"]["Strength"]
    agility = attacker["stats"]["Agility"]
    damage = random.randint(5, 15) + strength // 2
    damage += random.randint(0, agility // 3)
    return damage
def heal_character(character): #allows user to randomly heal character without exceeding max hp
    healing = random.randint(10, 25)
    old_hp = character["current_hp"]
    character["current_hp"] = min(
        character["max_hp"],
        character["current_hp"] + healing
    )
    actual_healing = character["current_hp"] - old_hp
    print(character["name"], "uses healing spirit water!")
    print("Gained", actual_healing, "HP!")
    time.sleep(1) #used to have a pause between moves to user can follow the battle better
#player self-turn
def player_turn(attacker, defender): #allows user to choose action during their turn, strike heal or special
    print("\nWhat would", attacker["name"], "like to do?")
    print("1. Strike")
    print("2. Heal")
    print("3. Special Attack")
    choice = get_number("Choose your action: ", 1, 3)
    if choice == 1:
        damage = calculate_damage(attacker)
        defender["current_hp"] -= damage
        print("\n", attacker["name"], "attacks!")
        print("Deals", damage, "damage!")
    elif choice == 2:
        heal_character(attacker)
    elif choice == 3:
        damage = calculate_damage(attacker) * 2
        defender["current_hp"] -= damage
        print("\nSPECIAL ATTACK!")
        print(attacker["name"], "unleashes a charged elemental attack!")
        print("Deals", damage, "damage!")
    print("\n", defender["name"], "HP:",
          max(0, defender["current_hp"]))
    time.sleep(1)
#player auto-turn
def automatic_turn(attacker, defender): #automatically chooses users actions, strike heal or special
    action = random.choice(["strike", "strike", "heal", "special"])
    if action == "heal" and attacker["current_hp"] < attacker["max_hp"]:
        heal_character(attacker)
    elif action == "special":
        damage = calculate_damage(attacker) * 2
        defender["current_hp"] -= damage
        print("\n", attacker["name"], "uses a special elemental attack!")
        print("Deals", damage, "damage!")
    else:
        damage = calculate_damage(attacker)
        defender["current_hp"] -= damage
        print("\n", attacker["name"], "strikes!")
        print("Deals", damage, "damage!")
    print(defender["name"], "HP:",
          max(0, defender["current_hp"]))
    time.sleep(1)
#character stat increase
def level_up(character): #allows winning character to level up each stat randomly
    print("\nLEVEL UP!")
    character["level"] += 1
    strength_bonus = random.randint(1, 4)
    agility_bonus = random.randint(1, 3)
    hp_bonus = random.randint(5, 15)
    character["stats"]["Strength"] += strength_bonus
    character["stats"]["Agility"] += agility_bonus
    character["stats"]["Hit Points"] += hp_bonus
    print(character["name"], "reached level",
          character["level"], "!")
    print("Strength increased by", strength_bonus)
    print("Agility increased by", agility_bonus)
    print("Maximum HP increased by", hp_bonus)
#battle
def battle(player, opponent): #main battle functions, manual or auto play, saves data to csv
    print("\n*ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆")
    print("          THE AGNI KAI TEMPLE")
    print("*ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆")
    print(player["name"], "VS", opponent["name"])
    player["current_hp"] = player["stats"]["Hit Points"]
    opponent["current_hp"] = opponent["stats"]["Hit Points"]
    player["max_hp"] = player["stats"]["Hit Points"]
    opponent["max_hp"] = opponent["stats"]["Hit Points"]
    print("\n1. Bend the elements yourself")
    print("2. Bend them for me")
    mode = get_number("Choose battle mode: ", 1, 2)
    print("\nTHE AGNI KAI BEGINS!")
    time.sleep(1)
    turn = 1
    while player["current_hp"] > 0 and opponent["current_hp"] > 0:
        print("\n(ง'̀-'́)ง TURN", turn, "(ง'̀-'́)ง")
        if mode == 1:
            player_turn(player, opponent)
        else:
            automatic_turn(player, opponent)
        if opponent["current_hp"] <= 0:
            break
        print("\nOpponent's turn!")
        automatic_turn(opponent, player)
        turn += 1
    print("\n*ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆")
    print("          AGNI KAI RESULTS")
    print("ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆ *ੈ𑁍༘⋆")
    if player["current_hp"] > 0:
        print(player["name"], "WINS!")
        player["wins"] += 1
        opponent["losses"] += 1
        level_up(player)
    else:
        print(opponent["name"], "WINS!")
        opponent["wins"] += 1
        player["losses"] += 1
        print(player["name"], "has been defeated!")
    print("\nFinal HP:")
    print(player["name"], ":", max(0, player["current_hp"]))
    print(opponent["name"], ":", max(0, opponent["current_hp"]))
    #save stats and history
    characters = load_characters()
    for character in characters:
        if character["name"] == player["name"]:
            character.update(player)
        elif character["name"] == opponent["name"]:
            character.update(opponent)
    save_characters(characters)
    print("\nBattle history successfully saved!")
    print("𓆝 𓆟 𓆞 𓆝 𓆟 𓆝 𓆟 𓆞 𓆝 𓆟 𓆝 𓆟")
#choose your character
def start_battle(): #allows user to choose their benders to fight or randomly generate a battle
    characters = load_characters()
    print("\n=*ੈ𑁍༘⋆ AGNI KAI MENU *ੈ𑁍༘⋆")#ik agni kai is only w firebenders but let me have fun!!
    if len(characters) < 2:
        print("You need at least two benders to battle!")
        return
    print("1. Choose your benders")
    print("2. Random bender battle")
    choice = get_number("Choose an option: ", 1, 2)
    if choice == 1:
        list_characters()
        first = get_number(
            "\nEnter the number of the first bender: ",
            1, len(characters)
        )
        second = get_number(
            "Enter the number of the second bender: ",
            1, len(characters)
        )
        while first == second:
            print("You cannot battle the same bender!")
            second = get_number(
                "Choose a different opponent: ",
                1, len(characters)
            )
        player = characters[first - 1]
        opponent = characters[second - 1]
    else:
        player, opponent = random.sample(characters, 2)
        print("\nRandom opponents selected!")
    print("\nBENDERS:")
    print(player["name"], "VS", opponent["name"])
    battle(player, opponent)
#starting characters
def create_starting_characters(): #creates default characters, uploads to csv
    characters = load_characters()
    if len(characters) == 0:
        starter_names = [
            "Aang",
            "Katara",
            "Sokka",#ik not a bender, but we can pretend he was alive during korra and maybe he would've gotten some bending...
            "Toph",
            "Zuko",
            "Suki"
        ]
        print("\nCreating your starting benders...")
        for name in starter_names:
            characters.append(create_character(name))
        save_characters(characters)
        print("Six starting benders have been created!")
#main
def main(): #main menu functions, displays menu options and continues running until user exits
    create_starting_characters()
    print("\n************************************")
    print("       BENDER GENERATOR ATLA RPG")
    print("************************************")
    while True:
        print("\n☯︎  MAIN MENU ☯︎")#slightly off in format and i'm not sure why, saying a character is invisible so most likely due to that 
        print("1. Create a New Bender")
        print("2. List All Benders")
        print("3. Search for a Bender")
        print("4. Delete a Bender")
        print("5. Battle")
        print("6. Exit")
        print("𓆝 𓆟 𓆞 𓆝 𓆟 𓆝 𓆟 𓆞 𓆝 𓆟 𓆝 𓆟 𓆞 𓆝 𓆟")
        choice = get_number("Choose an option (1-6): ", 1, 6)
        if choice == 1:
            create_new_character()
        elif choice == 2:
            list_characters()
        elif choice == 3:
            search_character()
        elif choice == 4:
            delete_character()
        elif choice == 5:
            start_battle()
        elif choice == 6:
            print("\nThanks for playing!")
            print("Your characters and battle history are saved.")
            print("Goodbye, bender! Thank you for playing my Bender Generator RPG :)")
            break
if __name__ == "__main__":
    main()