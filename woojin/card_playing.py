import random


def create_deck() -> list[int]:
    return [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10] * 4


def game_set(setting: dict) -> None:
    setting["deck"] = create_deck()
    random.shuffle(setting["deck"])
    setting["myhand"] = []
    setting["dealerhand"] = []
    setting["myscore"] = 0
    setting["dealerscore"] = 0


def draw(deck: list[int], hand: list[int]) -> int:
    card = deck.pop()
    hand.append(card)
    return card


def calculation(hand: list[int]) -> int:
    total = sum(hand)
    aces = hand.count(1)
    while aces > 0 and total + 10 <= 21:
        total += 10
        aces -= 1
    return total