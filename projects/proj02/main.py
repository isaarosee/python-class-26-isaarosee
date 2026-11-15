# Starting file for PROJECT 2
# Include your course number, student first and last name, and date in the comment header
# CS31, Isabella Garciam 11/15/26
# starting functions
print("Welcome to my Superhero Story Game!")
print()
story_count = 0
start_game = input("Would you like to play my game? y/n ")

while start_game.lower() != "y" and start_game.lower() != "n": #using the ! as i learned recently that it's more convenient this way
    print("Sorry, invalid input. Use y or n!")
    start_game = input("Would you like to play my game? y/n ")
#main game loop (very important to put the restart in this, had a lot of trouble with it)
while start_game.lower() == "y":
    print("Great! Let's get started :)")
    print()
    player_name = input("First, what is your name? ")
    print()
    print(f"Hello, {player_name}!") #where would i put this so players don't have to re-enter their name every replay?
    print()
    print("Which storyline would you like to play?")
    print()
    print("a. Getting Your Powers")
    print("b. Joining a Team")
    print()
    choice = input("What is your choice? Type a or b ")
    print()
    while choice.lower() != "a" and choice.lower() != "b":
        print("Sorry, invalid input. Please type a or b!")
        choice = input("What is your choice? Type a or b ")
    if choice.lower() == "a":
        print("Great! Let's get your powers!")
        print()
        print("Let's get some information from you to create your story!")
        print()
        activity = input("1) Give me an activity you love: ")
        color = input("2) What is a color you like? ")
        number = input("3) Give me any whole number: ")
        while number.isdigit() == False: #i found the .isdigit command through google, but the rest is from class lectures/textbook/labs
            print("Sorry, invalid input. Please type any whole number!")
            number = input("3) Give me any whole number: ")
        number = int(number)       
        person = input("4) What is the name of a family/friend? ")
        item = input("5) What is an item you love in your room? ")
        onomatopoeia = input("6) Give me an onomatopoeia: ")
        print()
        print(f"{player_name}, here is your story!")
        print()
        print(f"You trudge home from a long day of {activity}. Thick fog blocks your vision, but you continue forward, just wanting to lie in your bed. Suddenly, a bright {color} light shines in front of you, making you halt your steps. You reach out towards the light and immediately pull back, your arm stinging from the sensation. You check your wrist, seeing a large number {number} etched into your skin. The pain dissipates, and you continue walking because this story needs to move on! In your slumber, you toss and turn, seeing visions of {person} needing help, and you somehow saving them. You jolt awake, glowing and floating from your bed. You try to get out, only now realizing you're floating mid-air with your hands burning. Before you know it, your hands emit heat and suddenly destroy your favorite {item}. As you try to stop your hands from burning more, you feel a sudden wave of exhaustion. You stop floating and fall to the floor, leaving a {onomatopoeia} as your body hits the floor. You weren't sure how this would pan out for you, but you knew that this was the start of something great.")
        story_count += 1
    elif choice.lower() == "b":
        print("Great! Let's see how you are recruited!")
        print()
        number_limit = int(input("1) Give me a number from 6-11: "))
        while number_limit < 6 or number_limit > 11:
            print("Sorry, invalid input. Please list a whole number from 6-11!")
            number_limit = int(input("1) Give me a number from 6-11: "))
        element = input("2) Give me an element: ")
        color_sky = input("3) What color of the sky is your favorite? ")
        action_verb = input("4) Give me an action verb: ")
        fav_superhero = input("5) Who is your favorite superhero? ")
        dance = input("6) Give me any dance: ")
        print()
        print(f"{player_name}, here is your story!")
        print(f"You've lived with powers for {number_limit} months now, perfecting them in every way you can. You have {element} powers, and though it has been nice to explore your powers and help people, you wish there was more you could do. One night, the sky a shade of {color_sky}, you were out patrolling as you usually do, stopping a couple of muggings and such, but nothing huge. Just as you were about to leave the roof you lay on for a break, you felt a presence behind you. You {action_verb} back and ready yourself for whoever you encounter, but instead you see {fav_superhero}. You slightly let your guard down but let them do the talking. As they continue talking, your face turns from confusion to happiness as they say they want you as part of their team. Before you reply, you let out a little happy {dance}, the superhero laughing slightly at your antics. You calm down and nod, following them to headquarters, about to live your dream.")
        story_count += 1
    #story count
    print()
    print(f"You have created {story_count} stories!")
# play again! this is the part that gave me trouble and i addmittedly needed ai assitance because it would either not show up in the code or repeat my print rather than the game
    start_game = input("Would you like to play again? y/n ")
    while start_game.lower() != "y" and start_game.lower() != "n":
        print("Sorry, invalid input. Please type y or n!")
        start_game = input("Would you like to play again? y/n ")
    if start_game.lower() == "y":
        print("Great! Let's get going again.")
        print()
    elif start_game.lower() == "n":
        print("No worries, see you next time!")
print("Thanks for playing!")



