from pyscript import display, document

NMElements = { # dictionary that stores all the elements and tuple for the values stored
    "H": ("Hydrogen", 1, 1.008),
    "He": ("Helium", 2, 4.0026),
    "C": ("Carbon", 6, 12.011),
    "N": ("Nitrogen", 7, 14.007),
    "O": ("Oxygen", 8, 15.999),
    "F": ("Fluorine", 9, 18.998),
    "Ne": ("Neon", 10, 20.180),
    "P": ("Phosphorus", 15, 30.974),
    "S": ("Sulfur", 16, 32.065), 
    "Cl": ("Chlorine", 17, 35.453),
    "Ar": ("Argon", 18, 39.948),
    "Se": ("Selenium", 34, 78.960),
    "Br": ("Bromine", 35, 79.904),
    "Kr": ("Krypton", 36, 83.798),
    "I": ("Iodine", 53, 126.90),
    "Xe": ("Xenon", 54, 131.29),
    "At": ("Astatine", 85, 210),
    "Rn": ("Radon", 86, 222),
    "Ts": ("Tennessine", 117, 294),
    "Og": ("Oganesson", 118, 294),
}


def element_checker(e): # runs when user clicks a button

    document.getElementById("element_result").innerHTML = "" # clears the results

    element1 = document.getElementById("element_name").value.strip().capitalize() # ensures that whatever the user typed is in correct format

    result = NMElements.get( # gets the element from the dictionary and if its not there it shows element not found
        element1, ("Element not found", "-", "-")
    )

    if result[0] == "Element not found": # js shows that the element isnt from the dictionary same for line 39 to 42

        document.getElementById("element_result").innerHTML = """   
        <b>Result:</b> Element not found.<br>
        Please enter a valid non-metal symbol.
        """

    else: # if the element the user input is there it will show the stuff below from 46 to 51

        document.getElementById("element_result").innerHTML = f""" 
        <b>Symbol:</b> {element1}<br>
        <b>Element Name:</b> {result[0]}<br>
        <b>Atomic Number:</b> {result[1]}<br>
        <b>Atomic Mass:</b> {result[2]}
        """


def candidate_checker(e):
    club_members = ["William Sparks", "Melissa Cooper", "Brick Heck", "Squidward Tentacles", "Eugene Krabs", 
                    "Sheldon Plankton", "Georgie Cooper", "Sheldon Cooper", "Tam Nguyen", "Axl Heck", 
                    "Sue Heck", "Spongebob Squarepants"]
    
    first_name = document.getElementById('home_first_name').value 
    last_name = document.getElementById('home_last_name').value
    candidate = first_name + ' ' + last_name # concatenates the items
    member_checker = candidate.title() in club_members # 0 and 1, true or false

    messages = (f'Sorry {candidate}. You are not welcome in our club, better luck next time (╥﹏╥)', f'Congrats {candidate}! You have been accepted into our club ദ്ദി◝ ⩊ ◜.ᐟ') # first message if they arent welcome, second if they are

    document.getElementById('home_result').innerHTML = messages[member_checker] # shows the message itself


# are all sets for each level so each element is unique
grade_7 = {"William Sparks", "Melissa Cooper", "Brick Heck"}
grade_8 = {"Squidward Tentacles", "Eugene Krabs", "Sheldon Plankton"}
grade_9 = {"Georgie Cooper", "Sheldon Cooper", "Tam Nguyen"}
grade_10 = {"Axl Heck", "Sue Heck", "Spongebob Squarepants"}

# contains all of the sets  above
all_members = grade_7 | grade_8 | grade_9 | grade_10

# the function when the button is clicked
def result_checker(event):
    global all_members

# gets the user's input
    first = document.getElementById("club_first_name").value
    last = document.getElementById("club_last_name").value

# joins the names and capitalizes the first letter
    full_name = f"{first} {last}".strip().title()

# this adds the new member to the whole set
    new_member = {full_name}

    all_members = all_members | new_member

# removes blank entries and avoids repetition of names
    all_members = all_members - {""}

# lines up all the names in alphabetical order
    member_list = "<br>".join(sorted(all_members))

# shows the output
    document.getElementById("output").innerHTML = f"""
        <b>All members:</b><br>{member_list}<br><br>
        <b>Total members:</b> {len(all_members)}
    """

# resets the text boxes so the user can input the next members
    document.getElementById("club_first_name").value = ""
    document.getElementById("club_last_name").value = ""