import card_playing as cp


def start(setting: dict) -> str:
    cp.game_set(setting)
    setting["actions"] = []

    cp.draw(setting["deck"], setting["myhand"])
    cp.draw(setting["deck"], setting["myhand"])
    cp.draw(setting["deck"], setting["dealerhand"])

    setting["myscore"] = cp.calculation(setting["myhand"])
    setting["dealerscore"] = cp.calculation(setting["dealerhand"])

    print(f"your hand: {setting['myhand']} (score: {setting['myscore']}) | "
          f"dealer's hand: {setting['dealerhand']} (score:{setting['dealerscore']})")

    if setting["myscore"] == 21:
        print("BLACK JACK! CONGRATULATION")
        return "win"

    return selecting(setting)


def selecting(setting: dict) -> str:
    while True:
        print(f"your score: {setting['myscore']} your hand:({setting['myhand']}) | "
              f"dealer's score: {setting['dealerscore']} dealer's hand:({setting['dealerhand']})")
        select = input("HIT or STAY (hit / stay): ").strip().lower()

        if select == "hit":
            setting["actions"].append({
                "choice": "hit",
                "myscore": setting["myscore"],
                "dealerscore": setting["dealerscore"],
            })
            return hit(setting)

        if select == "stay":
            setting["actions"].append({
                "choice": "stay",
                "myscore": setting["myscore"],
                "dealerscore": setting["dealerscore"],
            })
            return stay(setting)

        print("Enter only 'hit' or 'stay'")


def hit(setting: dict) -> str:
    card = cp.draw(setting["deck"], setting["myhand"])
    setting["myscore"] = cp.calculation(setting["myhand"])
    print(f"your hand: {setting['myhand']} (your score: {setting['myscore']})")

    if setting["myscore"] > 21:
        print("BURST!")
        return "lose"

    if setting["myscore"] == 21:
        print("You got a 21!   It's dealer's turn")
        return stay(setting)

    return selecting(setting)


def stay(setting: dict) -> str:
    while setting["dealerscore"] < 17:
        cp.draw(setting["deck"], setting["dealerhand"])
        setting["dealerscore"] = cp.calculation(setting["dealerhand"])

    print(f"your score: {setting['myscore']} | dealer's score: {setting['dealerscore']}")

    if setting["dealerscore"] > 21 or setting["myscore"] > setting["dealerscore"]:
        print("YOU WIN!")
        return "win"

    print("YOU LOSE")
    return "lose"