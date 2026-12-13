# Convertisseur d'unités - programme principal

from temperatures import celsius_vers_fahrenheit, fahrenheit_vers_celsius, celsius_vers_kelvin
from longueurs import km_vers_miles, miles_vers_km, metres_vers_pieds
from masses import kg_vers_livres, livres_vers_kg

CONVERSIONS = {
    "1": ("Celsius -> Fahrenheit", celsius_vers_fahrenheit, "°F"),
    "2": ("Fahrenheit -> Celsius", fahrenheit_vers_celsius, "°C"),
    "3": ("Celsius -> Kelvin", celsius_vers_kelvin, "K"),
    "4": ("Kilomètres -> Miles", km_vers_miles, "miles"),
    "5": ("Miles -> Kilomètres", miles_vers_km, "km"),
    "6": ("Mètres -> Pieds", metres_vers_pieds, "pieds"),
    "7": ("Kilogrammes -> Livres", kg_vers_livres, "lb"),
    "8": ("Livres -> Kilogrammes", livres_vers_kg, "kg"),
}


def afficher_menu():
    print("\n=== Convertisseur d'unités ===")
    for cle, (nom, _, _) in CONVERSIONS.items():
        print(f"{cle}. {nom}")
    print("0. Quitter")


def main():
    while True:
        afficher_menu()
        choix = input("Ton choix : ").strip()

        if choix == "0":
            print("À plus !")
            break

        if choix not in CONVERSIONS:
            print("Choix invalide, réessaie.")
            continue

        nom, fonction, unite = CONVERSIONS[choix]
        try:
            valeur = float(input("Valeur à convertir : ").replace(",", "."))
        except ValueError:
            print("Il faut entrer un nombre.")
            continue

        print(f"Résultat : {fonction(valeur):.2f} {unite}")


if __name__ == "__main__":
    main()
