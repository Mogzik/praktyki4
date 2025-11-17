from datetime import datetime

zadania = []

PRIORYTETY = {
    "wysoki": 3,
    "średni": 2,
    "sredni": 2,  # alternatywna pisownia
    "niski": 1
}

def dodaj_zadanie():
    opis = input("Podaj opis zadania: ")
    priorytet = input("Podaj priorytet (wysoki/średni/niski): ").lower()

    while priorytet not in PRIORYTETY:
        print("Nieprawidłowy priorytet!")
        priorytet = input("Podaj priorytet (wysoki/średni/niski): ").lower()

    termin = input("Podaj termin (YYYY-MM-DD): ")

    # Walidacja formatu daty
    try:
        datetime.strptime(termin, "%Y-%m-%d")
    except ValueError:
        print("Błędny format daty! Użyj YYYY-MM-DD.")
        return

    zadania.append({
        "opis": opis,
        "priorytet": priorytet,
        "termin": termin
    })

    print("Dodano zadanie!")

def pokaz_zadania():
    if not zadania:
        print("Brak zadań.")
        return

    print("\nLista zadań:")
    for z in zadania:
        print(f"- {z['opis']} | priorytet: {z['priorytet']} | termin: {z['termin']}")

def sortuj_zadania():
    posortowane = sorted(zadania, key=lambda z: PRIORYTETY[z["priorytet"]], reverse=True)

    print("\nZadania posortowane według priorytetu:")
    for z in posortowane:
        print(f"- {z['opis']} | {z['priorytet']} | {z['termin']}")

def sortuj_deadline():
    posortowane = sorted(zadania, key=lambda z: z["termin"])

    print("\nZadania posortowane według najbliższych terminów:")
    for z in posortowane:
        print(f"- {z['opis']} | {z['priorytet']} | termin: {z['termin']}")
while True:
    komenda = input("\nWpisz komendę (add, show, sort, deadline, exit): ").lower()

    if komenda == "add":
        dodaj_zadanie()
    elif komenda == "show":
        pokaz_zadania()
    elif komenda == "sort":
        sortuj_zadania()
    elif komenda == "deadline":
        sortuj_deadline()
    elif komenda == "exit":
        print("Zamykanie programu…")
        break
    else:
        print("Nieznana komenda!")
