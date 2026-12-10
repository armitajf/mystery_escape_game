def show_intro():
    print("\n================================")
    print(" MYSTERY ESCAPE GAME")
    print("================================")
    print("You are trapped in a mysterious room.")
    print("Find the hidden key and escape!")
    print("--------------------------------")


def play_room():
    score = 0
    has_key = False
    used_hint = False

    while True:
        print("\nWhat would you like to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Ask for a hint")

        choice = input("Choose 1, 2, 3, or 4: ").strip()

        if choice == "1":
            if has_key:
                print("\nYou used the key and opened the door!")
                print("Congratulations! You escaped!")
                score += 20
                break
            else:
                print("\nThe door is locked.")
                print("You need to find a key first.")

        elif choice == "2":
            if not has_key:
                print("\nYou looked under the table.")
                print("You found a hidden key!")
                has_key = True
                score += 10
                print("+10 points!")
            else:
                print("\nYou already found the key.")

        elif choice == "3":
            print("\nYou looked at the window.")
            print("Unfortunately, it is locked.")

        elif choice == "4":
            if not used_hint:
                print("\nHint: Sometimes, important things")
                print("are hidden in unexpected places.")
                used_hint = True
            else:
                print("\nYou have already used your hint.")

        else:
            print("\nInvalid choice. Please choose 1, 2, 3, or 4.")

    print("\n================================")
    print(" GAME OVER")
    print("================================")
    print(f"Your final score: {score}")
    print("Thanks for playing!")


def main():
    show_intro()
    play_room()


if __name__ == "__main__":
    main()

