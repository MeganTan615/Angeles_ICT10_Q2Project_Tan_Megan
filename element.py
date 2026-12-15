from pyscript import document

non_metals = {
    "H": ["Hydrogen", 1, 1.008],
    "He": ["Helium", 2, 4.003],
    "C": ["Carbon", 6, 12.011],
    "N": ["Nitrogen", 7, 14.007],
    "O": ["Oxygen", 8, 15.999],
    "F": ["Fluorine", 9, 18.998],
    "Ne": ["Neon", 10, 20.180],
    "P": ["Phosphorus", 15, 30.974],
    "S": ["Sulfur", 16, 32.06],
    "Cl": ["Chlorine", 17, 35.45],
    "Ar": ["Argon", 18, 39.95],
    "Se": ["Selenium", 34, 78.971],
    "Br": ["Bromine", 35, 79.904],
    "Kr": ["Krypton", 36, 83.798],
    "I": ["Iodine", 53, 126.904],
    "Xe": ["Xenon", 54, 131.293],
    "Rn": ["Radon", 86, 222],
}

def check_element(event):
    symbol = document.getElementById("symbol").value

    symbol = symbol.strip().capitalize()

    result = document.getElementById("result")

    if symbol in non_metals:
        name = non_metals[symbol][0]
        atomic_number = non_metals[symbol][1]
        atomic_mass = non_metals[symbol][2]

        result.innerHTML = (
            "Symbol: " + symbol + "<br>"
            + "Element: " + name + "<br>"
            + "Atomic Number: " + str(atomic_number) + "<br>"
            + "Atomic Mass: " + str(atomic_mass)
        )
        result.style.color = "#212529"
    else:
        result.innerHTML = (
            "The element does not exist in the non-metals list."
        )
        result.style.color = "red"
