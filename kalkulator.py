def dodaj(x, y):
    return x + y

def odejmij(x, y):
    return x - y

def pomnoz(x, y):
    return x * y

def podziel(x, y):
    if y == 0:
        return "Błąd: Dzielenie przez zero!"
    return x / y

print("Wybierz operację: 1.Dodawanie 2.Odejmowanie 3.Mnożenie 4.Dzielenie")
wybor = input("Wpisz numer operacji (1/2/3/4): ")

liczba1 = float(input("Podaj pierwszą liczbę: "))
liczba2 = float(input("Podaj drugą liczbę: "))

if wybor == '1':
    print("Wynik:", dodaj(liczba1, liczba2))
elif wybor == '2':
    print("Wynik:", odejmij(liczba1, liczba2))
elif wybor == '3':
    print("Wynik:", pomnoz(liczba1, liczba2))
elif wybor == '4':
    print("Wynik:", podziel(liczba1, liczba2))
else:
    print("Nieprawidłowy wybór.")


