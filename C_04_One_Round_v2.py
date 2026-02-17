import random


def initial_points(which_player):
    """Roll dice twice and return total / if double points apply"""

    double = "no"

    # Roll the dice for the user and note if theey got a double
    roll_one = random.randint(1, 6 )
    roll_two = random.randint(1, 6)

    if roll_one == roll_two:
        double = "yes"

    total = roll_one + roll_two
    print(f"{which_player}    - Roll 1: {roll_one} \t| Roll 2: {roll_two} \t| Total: {total} ")

    return total, double

# Roll the dice for the user and note if they got a double
initial_user = initial_points("User")
initial_comp = initial_points("comp")

print("Initial User", initial_user)
print("Initial Computer", initial_comp)

# Retrieve user points (first item returned from function)
user_points = initial_user[0]
comp_points = initial_comp[0]

double_user = initial_user[1]

# Let the user know if they qualify for double points
if double_user == "yes":
    print("Great news - if you win, you will earn double points!")


# assume user goes first
first = "User"
second = "computer"
player_1_points = user_points
player_2_points = comp_points

# if the user has fewer points, they start the game
if user_points < comp_points:
    print("You start because your initial roll was less than the computer\n")
    
# if the user and computer roll equal points, the user player 1
elif user_points == comp_points:
    print("The initial rolls were the same, user 1 starts")

# if the computer has fewer points, switch the computer to "player 1"
else:
    player_1_points, player_2_points = player_2_points, player_1_points
    first, secons = second, first

# loop until we have a winner
while player_1_points < 13 and player_2_points < 13:
    print()
    input("Press <enter> to continue this round\n")

    # first person rolls the die and score is updated
    player_1_points = random.randint(1,6)
    player_1_points += player_1_roll

    # if the first person's score is over 13, end round
    if player_1_points >+ 13:
        break

    # second person rolls the die