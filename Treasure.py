Perishes = 0
Coin = 500
GoldAch = False
JackAch = False
VEVSUklCTEU = False
no = "fdjkfjjkfdjkfdkjdfjkdfjkdfjkdfjkdfjkjkdfdjkfjjkfdjkfdkjdfjkdfjkdfjkdfjkdfjkjkdfdjkfjjkfdjkfdkjdfjkdfjkdfjkdfjkdfjkjkdfdjkfjjkfdjkfdkjdfjkdfjkdfjkdfjkdfjkjkdfdjkfjjkfdjkfdkjdfjkdfjkdfjkdfjkdfjkjkdfdjkfjjkfdjkfdkjdfjkdfjkdfjkdfjkdfjkjkd"
import random
import json
import time
Terrible = {
    "☺♣◘♦┐N1ƒ": "├○817FORGIVE",
    "Decision": "∙b♦↑╫",
    "TERRIBLE": "feffffff",
    "G G lgs": "EEGKù_",
    "COINCOICNOCIc": "is from"
}
symbols = [
    "•◘◘◘◘☺♣♀§",
    "δFyPS♦",
    "•Σm☼☺☻♦♣☺◘○☻Ê'ôû☼╕a│",
    "ƒ",
    "Êσ▼AΩ",
    "☺♠X•╞╖3↨→",
    "Nε§╛ÿ☼",
    "╖ïÄíÑG⌡W",
    "☺.═I@~Äƒ_"
    "ƒ>O2▲]",
]
try:
    with open("SAVE.json", "r") as file:
        contents = json.load(file)
    Coin = contents.get("Coin", Coin)
    Perishes = contents.get("Perishes", Perishes)
    JackAch = contents.get("JackAch", JackAch)
    GoldAch = contents.get("GoldAch", GoldAch)
    VEVSUklCTEU = contents.get("VEVSUklCTEU", VEVSUklCTEU)
except FileNotFoundError:
    pass
while True:
    print("You wander in the cave... 1 to continue, and 0 to exit. Or, 2 to visit the shop.")
    user_choice = input("Enter your choice: ")
    if user_choice == "0":
        player = {
            "Coin": Coin,
            "Perishes":  Perishes,
            "GoldAch": GoldAch,
            "JackAch": JackAch,
            "VEVSUklCTEU": VEVSUklCTEU
                    }
        with open("SAVE.json", "w") as file:
            json.dump(player, file)
        break
    elif user_choice == "1":
        a = random.randint(1, 3)
        if a == 1:
            if random.randint(1,1000) == 92:
                print("Terrible descision.")
                time.sleep(0.5)
                for letters in no:
                    print(random.choice(symbols))
                    time.sleep(0.1)
                    print("Your save☺♣b! En! ☺♣♣1♣2!&")
                    player = Terrible
                    if VEVSUklCTEU == False:
                        VEVSUklCTEU = True
                        print("VGVycmlibGUgZGVjaXNpb24sIFBsYXllciEgWW91IHNob3VsZCBsZWFybiwgUGxheWVyISBEb24ndCBnaXZlIHVwIQ==")
                    else:
                        pass
                    with open("SAVE.JSON", "w") as file:
                        json.dump(player, file)
                    break
                
            ab = random.choice([1, 2, 3])
            if ab == 1:
                print("Monster! 1. Fight 2. Mercy")
                aba = int(input())
                if aba == 1:
                    abab = random.choice([1, 2])
                    if abab == 1:
                            print("The monster perishes...")
                            Perishes += 1
                            continue
                    else:
                        print("GAME OVER")
                        player = {
                            "Coin": Coin,
                            "Perishes": Perishes,
                            "GoldAch": GoldAch,
                            "JackAch": JackAch,
                            "VEVSUklCTEU": VEVSUklCTEU
                        }
                        with open("SAVE.json", "w") as file:
                            json.dump(player, file)
                        break
                elif aba == 2:
                    print("The monster thanks you.")
                    continue
                else:
                    print("I said 1 or 2?")
        elif a == 2:
            p = random.randint(1, 10000)
            print(f"COINS! TREASURE! YOU GOT {p} COINS!")
            if p >= 9000:
                if GoldAch == False:
                    GoldAch = True
                    print("Achievement Unlocked: JACKPOT, BABY!")
                else:
                    pass
            Coin += p
            continue
        elif a == 3:
            print("...Nothing?")
    elif user_choice == "2":
        print("Welcome to the shop! If you haven't played through yet, you have 500 gold. Type 0 to exit! Anyways, what are your needs to buy?")
        while True:
            shop_choice = input(
                "Choose an option:\n"
                "1. Lottery Ticket (200 coins)\n"
                "2. Coin Roll (500 coins)\n"
                "0. Exit\n"
                "Your choice: "
            )
            if shop_choice == "0":
                player = {"Coin": Coin, "Perishes": Perishes, "JackAch": JackAch, "GoldAch": GoldAch, "VEVSUklCTEU": VEVSUklCTEU}
                with open("SAVE.json", "w") as file:
                    json.dump(player, file)
                break
            prev_coin = Coin
            prev_perishes = Perishes
            if shop_choice == "1":
                if Coin < 200:
                    print("Not Enough Coins!")
                else:
                    Coin -= 200
                    if JackAch == False:
                        JackAch = True
                        print("Achievement Unlocked: Gambler")
                    else:
                        pass
                    pp = random.randint(1, 367546345634)
                    if pp == 23:
                        print("YOU WON! ENJOY 534534534534 COINS!")
                        Coin += 534534534534
                    else:
                        print("Womp Womp Skill Issue")
            elif shop_choice == "2":
                if Coin < 500:
                    print("Not Enough Coins!")
                else:
                    Coin -= 500
                    if random.randint(1,100) == 2:
                        Coin += 10000
                        print("GOLDEN ROLL! YOU GOT 10000 COINS!")
                    else:
                        ppp = random.randint(1, 1000)
                        Coin += ppp
                        print(f"Congrats! This was a way more responsible option than the ticket (1 in 367546345634 chance to get 534534534534 coins lol). You gained {ppp} coins!")
            if Coin != prev_coin or Perishes != prev_perishes:
                player = {
                    "Coin": Coin,
                    "Perishes": Perishes,
                    "GoldAch": GoldAch,
                    "JackAch": JackAch,
                    "VEVSUklCTEU": VEVSUklCTEU
                }
                with open("SAVE.json", "w") as file:
                    json.dump(player, file)
                print("0, 1, or 2")
    else:
        print("0 1 OR 2")
        