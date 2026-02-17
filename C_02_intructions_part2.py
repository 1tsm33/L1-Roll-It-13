# functions go here

def yes_no(question):

    """Check user response to to a question is yes / no (y/n), returns 'yes' or 'no' """

    while True:

        response = input(question).lower()

        # check the user says yes / no
        if response == "yes" or response == "y":
            return "yes"
        elif response == "no" or response == "n":
            return "no"
        else:
            print("pleas enter yes / no")


def instructions():
    """Prints instructions"""

    print ("""
*** Instructions ***

Roll the dice and try to win!
    """)


# Main routine

# ask the user if they want intructions (check they say yes / no)
want_instructions = yes_no("Do you want to see the instructions? ")

# Display the instructins if the user wants them...
if want_instructions == "yes":
    instructions()

print()
print("Program continues")