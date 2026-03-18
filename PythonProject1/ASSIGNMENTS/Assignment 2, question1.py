# Function to find teammates
def find_teammates(num_needed):
    print("Searching for", num_needed, "teammates...")


# Battle royale mode
def battle_royale():
    players = int(input("Enter number of players in your team: "))

    team_size = 3
    teammates_needed = team_size - players

    if teammates_needed > 0:
        find_teammates(teammates_needed)
    else:
        print("Team already full.")

    print("Match starting...")


# Practice mode
def practice():
    desired_map = input("Enter desired map: ")
    print("Launching practice on", desired_map)


# Main program
mode = input("Enter game mode (br for battle royale): ")

if mode == "br":
    battle_royale()
else:
    practice()


