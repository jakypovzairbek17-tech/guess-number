import random


def main():
    secret = random.randint(1, 100)
    tries = 0
    while True:
        text = input("1ден 100гө чейин сан: ")
        if not text.isdigit():
            print("Сан киргизиңиз")
            continue
        tries += 1
        guess = int(text)
        if guess < secret:
            print("Чоңураак")
        elif guess > secret:
            print("Кичирээк")
        else:
            print(f"Таптыңыз! Аракет саны: {tries}")
            break


if __name__ == "__main__":
    main()
