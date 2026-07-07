#print("hello world")

import random
playing = True

while playing:

    print("\n===============================")
    print("Welcome to the Adventure Game")
    print("===============================")

    hero = {
        # left side of colon = key, right side of colon = value
        "name": input("\nWhat is your hero's name? "),
        "health": 100,
        "weapon": "",
        "backpack": []
    }

    enemy = {
        # left side of colon = key, right side of colon = value
        "name": "goblin",
        "health": 75,
        "weapon": "club"
    }

    # Choose weapon:
    print(f"You see three weapons on the ground!")
    # sword attack 15-18, ax attack 10-20, bow attack 15
    print("1. Sword")
    print("2. Axe")
    print("3. Bow")
    hero_weapon = input("Choose a weapon: ")

    if hero_weapon == "1":
        hero["weapon"] = "Sword"
    elif hero_weapon == "2":
        hero["weapon"] = "Axe"
    else:
        hero["weapon"] = "Bow"


    battle_round = 1

    print(f"\nName: {hero["name"]}")
    print(f"Health: {hero['health']}")
    print(f"Weapon: {hero['weapon']}")

    print(f"\nWelcome, {hero['name']}")
    print("\nYou wake up in a room. After looking around you notice a potion on the ground")

    # Do we choose to pick up the random potion, or leave it?
    while True:

        potion_choice = input("Do you want to pick it up? YES or NO? ")

        if potion_choice.lower().strip() == "yes":
            hero["backpack"].append("Potion")
            print("Potion added to inventory")
            break
        elif potion_choice.lower().strip() == "no":
            print("You decided to leave it behind")
            break
        else:
            print("Please choose a valid option.")


    choice = input("There are two doors. Do you go LEFT or RIGHT? ")

    if choice.lower().strip() == "left":
        print(f"\nYou chose {choice.strip()}")
        print(f"Way to go {hero['name']}! you found a room full of treasure!")
        print("YOU WIN!")
    else:
        print(f"\nYou chose to go {choice.strip()}")
        print("A big ol goblin bad guy jumps out!")

        attack_run_choice = input("\nWould you like to ATTACK or RUN? ")
        if attack_run_choice.lower().strip() == "attack":
            while hero["health"] > 0 and enemy["health"] > 0:
                print(f"\nRound {battle_round}:")
                input("Press ENTER to attack!")

                if hero["weapon"] == "Sword":
                    hero_attack = random.randint(15,18)
                elif hero["weapon"] == "Axe":
                    hero_attack = random.randint(10,20)
                else:
                    hero_attack = 15

                print(f"\nYou use your {hero['weapon']} and dealt {hero_attack} damage!")
                enemy["health"] -= hero_attack
                if enemy["health"] <= 0:
                    print("Yay, you conquered the monster!")
                    break
                print("\n-------------")
                print(f"Goblin Health: {enemy['health']}/75")
                enemy_attack = random.randint(13,25)
                print(f"The goblin attacked and dealt {enemy_attack} damage!")

                hero["health"] -= enemy_attack
                if hero["health"] <= 0:
                    print(f"{hero['name']} - you have been defeated!")
                    break
                print("----------------")
                print(f"{hero['name']}'s health: {hero['health']}/100")
                print("----------------")
                battle_round += 1

        else:
            print("you escaped!")

    play_again = input("Play again? ")

    if play_again.lower() != "yes":
        playing = False
        print(f"Good game {hero['name']}!")

# We need to limit the options users can input
# We need to check after each round if the user wants to keep attacking
# We need to figure out what happens AFTER we defeat the monster and continue on