import random
rounds = int(input("How many rounds would you like to run this for? "))
keep_or_switch = input("Would you like to keep your door or switch it? ")
correct_guesses = 0
for i in range(rounds):
    door = random.randint(1, 3)
    if "keep" in keep_or_switch or "Keep" in keep_or_switch:
        chosen_door = random.randint(1, 3)
        if chosen_door == door:
            correct_guesses += 1
    else:
        chosen_door = random.randint(1, 3)
        opened_door = random.randint(1, 3)
        while chosen_door == opened_door or door == opened_door:
            opened_door = random.randint(1, 3)
        doors = [chosen_door, opened_door]
        numbers = [1, 2, 3]
        for number in numbers:
            if number not in doors:
                chosen_door = number
        if chosen_door == door:
            correct_guesses += 1
            
win_percentage = correct_guesses/rounds*100
print(f"You won {win_percentage}% of the rounds.")