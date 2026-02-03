# Player data
player = {"health": 100,"gold": 0, "attack": 5,"Quest1":None,"Quest2": None}
player_inventory = []

# Locations
def tavern():
    print("\nYou enter the tavern.")
    print("Warm light fills the room, and the smell of ale surrounds you.")
    print("A bartender cleans a mug while adventurers whisper at nearby tables.")

    print("\nWhat do you want to do?")
    print("1 - Talk to the bartender")
    print("2 - Listen to rumors")
    print("3 - Leave the tavern")

    choice = input("Your choice: ")

    if choice == "1":
        print("\nThe bartender looks at you.")
        print("'Trouble's been brewing near the woods,' he says quietly.")
        print("'Bandits have been seen not far from the road.'")
        go()

    elif choice == "2":
        print("\nYou sit quietly and listen.")
        print("You hear talk of a reward posted on the board.")
        print("Someone mentions strange noises coming from the woods at night.")#
        go()
    elif choice == "3":
        print("\nYou leave the tavern and step back into the city.")
        go()

def board():
    global active_quest

    print("\nYou approach the message board.")
    print("Several quests are posted.\n")

    print("1) Bandit Trouble")
    print("   Merchants are attacked near the woods.")
    print("   Reward: 20 gold\n")

    print("2) Lost Traveler")
    print("   Someone is missing in the woods.")
    print("   Reward: A mysterious item\n")

    choice = input("Choose a quest (1/2) or type 'leave': ")

    if choice == "1":
        active_quest = "Bandit Trouble"
        print("Quest accepted: Bandit Trouble")
        player["Quest1"] = "Bandit Trouble"
        go()
    elif choice == "2":
        active_quest = "Lost Traveler"
        print("Quest accepted: Lost Traveler")
        player["Quest2"] = "Lost Traveler"
        go()
    else:
        print("You step away from the board.")
        go()

def woods():
    print("\nYou enter the woods.")
    print("The trees are tall and the forest is eerily quiet...\n")

    event = random.choice([
        "herbs",
        "nothing",
        "animal",
        "stranger",
        "ambush"
    ])

    if event == "herbs":
        print("You find useful healing herbs on the forest floor.")
        player_inventory.append("Healing Herbs")
        print("Item added to your inventory.")
        go()

    elif event == "nothing":
        print("You wander for a while, but find nothing of interest.")
        go()

    elif event == "animal":
        print("A wild animal appears between the trees!")
        print("It watches you carefully before disappearing into the forest.")
        go()


    elif event == "stranger":
        print("A hooded stranger crosses your path.")
        print("Without a word, they vanish among the trees.")
        if player["Quest2"] == "Lost Traveler":
            print("You find the lost man and complet your Quest")
            print("You gain 10 gold")
            player["gold"] += 10
        go()

    elif event == "ambush":
        print("Bandits leap from behind the trees!")
        print("You barely manage to escape with your life.")
        go()

def bandit_camp():
    print("\nYou spot a bandit camp hidden among the trees.")
    print("There are several bandits, but they seem distracted.")

    print("\nWhat do you do?")
    print("1) Attack")
    print("2) Sneak")
    print("3) Leave")

    choice = input("> ")

    if choice == "1":
        if random.random(1,10) < 6:
            print("You ambush the bandits and win!")
            player["gold"] += 20
            print("You gain 20 gold.")
            if player["Quest1"] == "Bandit Trouble":
                print("You complet the Quest:Bandit Trouble")
                print("You gain 20 Gold")
                player["gold"] += 20
            go()

        else:
            print("The fight goes badly.")
            player["health"] -= 20
            print("You lose 20 health.")
            go()

    elif choice == "2":
        if random.random() < 0.7:
            print("You sneak into the camp and steal some supplies.")
            player["gold"] += 10
            print("You gain 10 gold.")
            go()
        else:
            print("You are spotted and forced to flee.")
            player["health"] -= 10
            print("You lose 10 health.")
            go()

    else:
        print("You decide it's not worth the risk.")
        go()


import random

def arena():
    print("\nYou step into the arena.")
    print("The crowd roars as you enter the sand-covered battlefield.")
    print("A fight awaits!\n")

    choice = input("Do you want to fight? (yes / no): ").lower()
    if choice != "yes":
        print("You leave the arena.")
        go()

    enemy_hp = random.randint(10, 18)
    enemy_attack = random.randint(3, 6)

    print("\nA challenger steps forward!")

    while enemy_hp > 0 and player["health"] > 0:
        input("\nPress Enter to attack!")
        enemy_hp -= player["attack"]
        print(f"You hit the enemy. Enemy HP: {enemy_hp}")

        if enemy_hp <= 0:
            break

        player["health"] -= enemy_attack
        print(f"The enemy strikes back. Your HP: {player['health']}")

    if player["health"] > 0:
        reward = random.randint(5, 10)
        player["gold"] += reward
        print("\nYou win the fight!")
        print(f"You earn {reward} gold.")
    else:
        print("\nYou are defeated.")
        print("You wake up later in the city, patched up by a healer.")
        player["health"] = 10
        go()


# Visit 
def visit(place):
    actions = {
        "Tavern": tavern,
        "Board": board,
        "Woods": woods,
        "Bandit camp": bandit_camp,
        "Arena": arena
    }

    actions.get(place)()

# Movement menu
def go():
    print("\nWhere would you like to go?")
    print("Tavern")
    print("Board")
    print("Woods")
    print("Bandit camp")
    print("Arena")
    visit(input("Your choice: "))

# Introduction
print("Welcome, traveler!")
print("This is a text-based adventure game.")
print("Your choices will shape your story.")
print("Choose wisely... and have fun!\n")

# Character creation
player["name"] = input("What is your name, traveler? ")
print(f"\nGreetings, {player['name']}.")

print("\nChoose your race:")
print("Human  – Balanced and adaptable")
print("Elf    – Agile and wise")
print("Dwarf  – Strong and resilient")
player["race"] = input("Your choice: ")

# World intro
print("\nWelcome to the world of Knowledge.")
print("Your journey begins in a small but lively city.")
print("People whisper rumors of danger and opportunity.")

print("\nFrom here, you can visit:")
print("Tavern")
print("Board")
print("Woods")
print("Bandit camp")
print("Arena")

go()
