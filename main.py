from pyscript import document, display

def applicant_search(e):
    club = grade_7.union(grade_8, grade_9, grade_10) # Combines all the sets into one set.
    first_name = document.getElementById("user_input").value.strip()
    last_name = document.getElementById("user_input2").value.strip()
    full_name = f"{first_name} {last_name}".title()  # Joins both inputs and converts to title case.
    message = document.getElementById("message")

    if full_name.lower() in [n.lower() for n in club]:  # Checks against list, ignoring case variance.
        message.innerHTML = f"Congratulations, {full_name}! You are qualified to join the SS Club."  # F string is used to convert full_name variable ino string for display.
    else:
        message.innerHTML = f"Apologies, {full_name}, you do not meet the qualifications required to join the club."
        
    document.getElementById("user_input").value = ""
    document.getElementById("user_input2").value = ""

from typing import NamedTuple

class Element(NamedTuple):
    name: str 
    number: int
    atomic_Mass: int
    info: str

halogens = { "F" : Element("Fluorine", 9, 19.00, "Most reactive nonmetal; used in toothpaste and Teflon"),
             "Cl" : Element("Chlorine", 17, 35.45, "Used in disinfectants and PVC; symbol from chloros (green)"),
             "Br" : Element("Bromine", 35, 79.90, "Used in flame retardants and some medications; symbol from bromos (stench)"),
             "I" : Element("Iodine", 53, 126.90, "Used in disinfectants and iodized salt; symbol from iodes (violet)"),
             "At" : Element("Astatine", 85, 210.00, "Rare and radioactive; symbol from astatos (unstable)")
}


def element_search(e):
    symbol = document.getElementById("user_input").value.strip()
    message = document.getElementById("message")


    if symbol.lower() in [n.lower() for n in halogens]:
        element = halogens[symbol.strip().capitalize()]
        message.innerHTML = f"Element: {element.name}<br>Atomic Number: {element.number}<br>Atomic Mass: {element.atomic_Mass}<br>Info: {element.info}"
    else:
        message.innerHTML = f"Apologies, {symbol} is not a recognized halogen."

    document.getElementById("user_input").value = ""

grade_7 = {'Allison Burgers', 'Holly Block'}
grade_8 = {'Lux Embourg', 'Gabriel Bortoleto'}
grade_9 = {'Philip Pines', 'Iden Tificationcard'}
grade_10 = {'John French', 'Telly Vishon'}

def applicant_display(e):
    club = grade_7.union(grade_8, grade_9, grade_10) # Combines all the sets into one set.
    first_name = document.getElementById("user_input").value.strip()
    last_name = document.getElementById("user_input2").value.strip()
    full_name = f"{first_name} {last_name}".title()  # Joins both inputs and converts to title case.
    club.add(full_name)  # Adds the full name to the set.
    members = "<br>".join(club) # converts the set to a string for display purposes.
    document.getElementById("output").innerHTML = f"<h1>Club Members:</h1><br>{members}<br>Total Count: {len(club)}"  # Displays the updated set of club members and the total count.
    document.getElementById("output").style.display = "block"  # Shows the output div.

