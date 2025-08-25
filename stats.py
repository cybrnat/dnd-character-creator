import random

stats = {"STR" : 8, "DEX" : 8, "CON" : 8, "INT" : 8, "WIS" : 8, "CHA" : 8}
array_numbers = [8, 10, 12, 13, 14, 15]
point_cost = {8: 1, 9: 1, 10: 1, 11: 1, 12: 1, 13: 1, 14: 2, 15: 2}

def assign_main():
    while True:
        command = str(input("Let's assign your character's stats.\n info - display information on statistics\n 1 - use standard array allocation \n 2 - roll dice to allocate abilities \n 3 - use the point buy system \n exit - exit program \n"))
        if command.lower() == "info":
            display_text("abilities.txt")
        elif command == "1":
            array_main()
            break
        elif command == "2":
            random_roll_main()
            break
        elif command == "3":
            point_buy_main()
            break
        else:
            print("command not recognised")

def display_text(file_name : str):
    with open(file_name) as new_file:
        for line in new_file:
            print(line)

def calculate_modifier(stat : int):
    modifier = (stat-10)//2
    return modifier

def print_stats(stat_table : dict):
    for key, value in stat_table.items():
        modifier = calculate_modifier(value)
        string = f"{key} {value} (modifier {modifier:+})"
        print(string)
        with open("saved_stats.txt", "a") as my_file:
            my_file.write(f"{string}\n")

def stat_allocation(stats_table : dict, stat : str, num : int):
    if stat.upper() in stats_table:
        stats_table[stat.upper()] = num

def array_main():
    command = str(input(
        "Standard array allocation uses the following numbers: 15, 14, 13, 12, 10, 8 and allocated to the ability of your choosing. \n Proceed with allocation? \n yes or no \n"))
    if command.lower() == "yes":
        array_allocation(array_numbers)
        print("Here are the stats")
        print_stats(stats)
    else:
        assign_main()

def array_allocation(array_table : list):
    print("We will start allocation the scores from the largest down to the smallest. To select an ability to allocate the score to, type its first three letters")
    for num in reversed(array_table):
        command = input(f"You are allocating {num}. Select the ability to assign it to: ")
        stat_allocation(stats, command, num)

def random_roll_main():
    command = input(str("To allocate the random roll, we will roll 4 six-sided dice and combine the three largest results. Then, it will be up to you to allocate the resuls. Would you like to proceed? \n yes or no \n"))
    if command.lower() == "yes":
        random_roll()
        print("Here are the stats")
        print_stats(stats)
    else:
        assign_main()

def random_roll():
    rolls = []
    roll_table = []
    for _ in range(6):
        for _ in range(4):
            roll = random.randint(1,6)
            rolls.append(roll)
        intermediary = sorted(rolls)
        rolls.clear()
        result = intermediary[1]+intermediary[2]+intermediary[3]
        roll_table.append(result)
    print("Here are your roll results:")
    for item in roll_table:
        print(item)
    final_roll_table = sorted(roll_table)
    array_allocation(final_roll_table)

def point_buy_main():
    command = input(
        str("Using a point buy will start all the stats at 8 and give you 27 points to put into all of them. Higher scores get more expensive to 'purchase'. Would you like to proceed? \n yes or no \n"))
    if command.lower() == "yes":
        print("Here are the stats")
        print_stats(stats)
        point_buy(stats)
    else:
        assign_main()

def point_buy(stat_table : dict):
    points = 27
    print("Type in the first three letters of ability to allocate points to it.")
    while True:
        print(f"You have a total of {points} points")
        command = input("Available abilities: str, dex, con, int, wis, cha. Type in 'exit' to save your abilities and exit.\n")
        command = command.upper()
        if command in stat_table:
            points = point_buy_edit(stats, point_cost, command, points)
            print("Here are your stats")
            print_stats(stats)
        if command.lower() == "exit":
            print_stats(stats)
            break

def point_buy_edit(stat_table: dict, point_table : dict, stat : str, total_point : int):
    print(f"You are editing {stat}")
    while True:
        print(f"You have {total_point} points")
        command = input(str("To add to the stat, type in +. To subtract, type in -. To move on, type in 'exit'\n"))
        if command.lower() == "exit":
            return total_point
        elif command.lower() == "+":
            if stat_table[stat] >= 15:
                print("You cannot increase this ability beyond 15 points")
            else:
                modified_number = stat_table[stat]+1
                total_point -= point_table[modified_number]
                if total_point < 0:
                    print("You do not have enough points to increase this ability")
                    total_point += point_table[modified_number]
                else:
                    stat_table[stat] = modified_number
                    modifier = calculate_modifier(stat_table[stat])
                    print(f"You charisma score is {modified_number} (modifier {modifier})")
        elif command.lower() == "-":
            if stat_table[stat] <=8:
                print("You cannot decrease this ability any further")
            else:
                stat_table[stat] -= 1
                total_point += point_table[stat_table[stat]]



def species_select():





