# =============================================
#   Restaurant Ordering System
#   Afficher un menu, prendre une commande,
#   calculer le prix final.
# =============================================

TAX_RATE = 0.19  # TVA de 19 %

# Le menu : un dictionnaire {numéro: (nom, prix, catégorie)}
MENU = {
    1: ("Salade César", 450.0, "Entrées"),
    2: ("Chorba", 350.0, "Entrées"),
    3: ("Couscous au poulet", 900.0, "Plats"),
    4: ("rechta", 850.0, "Plats"),
    5: ("Pizza Margherita", 700.0, "Pizzas"),
    6: ("Pizza Poulet", 800.0, "Pizzas"),
    7: ("Burger maison", 500.0, "Plats"),
    8: ("Burger spécial", 650.0, "Plats"),
    9: ("Tiramisu", 400.0, "Desserts"),
    10: ("Salade de fruits", 300.0, "Desserts"),
    11: ("creme brûlée", 450.0, "Desserts"),
    12: ("Café", 150.0, "Boissons"),
    13: ("Jus d'orange", 200.0, "Boissons"),
    14: ("Eau minérale", 80.0, "Boissons"),
}


def display_menu():
    """Affiche le menu regroupé par catégorie."""
    print("\n" + "=" * 40)
    print("            MENU DU RESTAURANT")
    print("=" * 40)
    categories = []
    for name, price, category in MENU.values():
        if category not in categories:
            categories.append(category)

    for category in categories:
        print("\n" + "-" * 16 + f"{category:<8}" + "-" * 16 )
        for number, (name, price, cat) in MENU.items():
            if cat == category:
                print(f"  {number}. {name:<22} {price:>7.2f} DA")
    print()


def read_int(message):
    """Demande un nombre entier à l'utilisateur (redemande si erreur)."""
    while True:
        value = input(message)
        if value.isdigit():
            return int(value)
        print("  Veuillez entrer un nombre valide.")


def add_item(order):
    """Ajoute un plat à la commande."""
    display_menu()
    number = read_int("Numéro de l'article : ")
    if number not in MENU:
        print("  Cet article n'existe pas.")
        return
    quantity = read_int("Quantité : ")
    if quantity <= 0:
        print("  La quantité doit être supérieure à 0.")
        return
    # Si le plat est déjà commandé, on additionne les quantités
    order[number] = order.get(number, 0) + quantity
    print(f"  {quantity} x {MENU[number][0]} ajouté(s).")


def remove_item(order):
    """Retire un plat de la commande."""
    if not order:
        print("  La commande est vide.")
        return
    show_order(order)
    number = read_int("Numéro de l'article à retirer : ")
    if number in order:
        del order[number]
        print("  Article retiré.")
    else:
        print("  Cet article n'est pas dans la commande.")


def calculate_total(order):
    """Retourne (sous-total, taxe, total)."""
    subtotal = 0
    for number, quantity in order.items():
        price = MENU[number][1]
        subtotal += price * quantity
    tax = subtotal * TAX_RATE
    total = subtotal + tax
    return subtotal, tax, total


def show_order(order):
    """Affiche la commande en cours avec les prix."""
    if not order:
        print("\n  La commande est vide.")
        return
    print("\n" + "-" * 40)
    print("           VOTRE COMMANDE")
    print("-" * 40)
    for number, quantity in order.items():
        name, price, _ = MENU[number]
        line_total = price * quantity
        print(f"  {number}. {name:<18} x{quantity:<3} {line_total:>8.2f} DA")

    subtotal, tax, total = calculate_total(order)
    print("-" * 40)
    print(f"  Sous-total :              {subtotal:>8.2f} DA")
    print(f"  TVA ({int(TAX_RATE * 100)} %) :              {tax:>8.2f} DA")
    print(f"  TOTAL :                   {total:>8.2f} DA")
    print("-" * 40)


def main():
    order = {}  # {numéro du plat: quantité}
    print("Bienvenue dans notre restaurant !")

    while True:
        print("\n1. Voir le menu")
        print("2. Ajouter un plat")
        print("3. Retirer un plat")
        print("4. Voir ma commande")
        print("5. Valider et payer")
        print("6. Quitter")
        choice = input("Votre choix : ")

        if choice == "1":
            display_menu()
        elif choice == "2":
            add_item(order)
        elif choice == "3":
            remove_item(order)
        elif choice == "4":
            show_order(order)
        elif choice == "5":
            if not order:
                print("  Ajoutez au moins un plat avant de valider.")
                continue
            show_order(order)
            print("\nMerci pour votre commande ! Bon appétit ")
            break
        elif choice == "6":
            print("Au revoir !")
            break
        else:
            print("  Choix invalide.")

main()