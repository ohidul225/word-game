#A story game

def run_game():
    adjective1 = input("Enter an adjective (Description): ")
    noun1 = input("Enter a noun (person ,place, thing): ")
    adjective2 = input("Enter another adjective (Description): ")
    animal = input("Enter an animal: ")
    while True:
        verb1 = input("Enter a verb ending with 'ing': ")
        if verb1.endswith("ing"):
            break
        else:
            print("Your verb must end with 'ing'. Please try again.")
    noun2 = input("Enter another noun(person ,place, thing): ")
    adjective3 = input("Enter one more adjective (Description): ")

    print(f"One {adjective1} day, I decided to visit the {noun1}.")
    print(f"The weather was {adjective2} and I couldn't wait to see the {animal}.")
    print(f"While {verb1}, I accidentally dropped my {noun2}!")
    print(f"Luckily, a {adjective3} guide helped me find it.")

if __name__ == "__main__":
    run_game()
