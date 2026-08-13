import pandas

# Functions here
def make_statement(statement, decoration):
    """Emphasises headings by adding decoration at the start and end"""

    return f"{decoration * 3} {statement} {decoration * 3}"

def string_check(question, valid_answers=('yes', 'no'), num_letters=1):
    """Checks that users enter the full word
    or the 'n' letter/s of a word from a list of valid responses'"""

    while True:

        response = input(question).lower()

        for item in valid_answers:

            # check if the response is the entire word
            if response == item:
                return item

            # check if it's the first letter
            elif response == item[:num_letters]:
                return item

        print(f"Please choose an option from {valid_answers}")

def instructions():
    print(make_statement("Instructions", "💵"))

    print('''
Words
    ''')

def not_blank(question):
    """Checks that a user response is not a blank"""

    while True:
        response = input(question)

        if response != "":
            return response

        print("Sorry, this can't be blank. Please try again.\n")

def int_check(question):
    """Checks users enter an integer"""

    error = "Oops - please enter an integer."

    while True:

        try:
            # Return the response if it's an integer
            response = int(input(question))

            return response

        except ValueError:
            print(error)

def currency(x):
    return "${:.2f}".format(x)

# Main Routine

# Initialise Variables
MIN_BUDGET = 5

# Program main heading
print(make_statement("Budget Checker", "💰"))

# Ask user if they want to see the instructions
# and display them if necessary
print()
want_instructions = string_check("Do you want to see the instructions? ")

if want_instructions == "yes":
    instructions()

print()

budget = int_check("Budget: $")

while budget < MIN_BUDGET:
    print()

if budget < MIN_BUDGET:
    print(f"${budget} is too low. Please choose a budget of ${MIN_BUDGET} or higher.")