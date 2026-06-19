# Zadanie 4
# Problem plecakowy 0/1.
# Dane wczytujemy z terminala (klawiatury) i wypisujemy "tabelke wartosci
# posrednich", czyli tablice programowania dynamicznego (DP), z ktorej
# powstaje wynik.
#
# Kolejnosc wpisywania danych:
#   1) liczba elementow (n)
#   2) rozmiary elementow (ciezary) - oddzielone spacjami, np: 3 2 4 3 1
#   3) wartosci elementow            - oddzielone spacjami, np: 5 3 4 4 2
#   4) rozmiar (pojemnosc) plecaka


# --- wczytywanie danych z terminala ---
def wczytaj_dane():
    # funkcja input() czeka, az uzytkownik cos wpisze i wcisnie ENTER
    n = int(input("Podaj liczbe elementow: "))

    # uzytkownik wpisuje liczby oddzielone spacjami, np. "3 2 4 3 1"
    # .split() rozbija ten tekst na pojedyncze kawalki, a int(...) zamienia je na liczby
    rozmiary = [int(x) for x in input("Podaj rozmiary (oddzielone spacjami): ").split()]
    wartosci = [int(x) for x in input("Podaj wartosci (oddzielone spacjami): ").split()]

    pojemnosc = int(input("Podaj pojemnosc plecaka: "))

    return n, rozmiary, wartosci, pojemnosc


# --- budowanie tabelki DP ---
def plecak(n, rozmiary, wartosci, pojemnosc):
    # Tworzymy tabelke o (n+1) wierszach i (pojemnosc+1) kolumnach,
    # na poczatku wypelniona samymi zerami.
    # dp[i][w] = najwieksza wartosc, jaka da sie uzyskac uzywajac pierwszych i
    # przedmiotow przy plecaku o pojemnosci w.
    dp = [[0 for _ in range(pojemnosc + 1)] for _ in range(n + 1)]

    # przechodzimy po kolejnych przedmiotach
    for i in range(1, n + 1):
        # przechodzimy po wszystkich mozliwych pojemnosciach plecaka
        for w in range(pojemnosc + 1):

            # wariant 1: NIE bierzemy i-tego przedmiotu
            # (przepisujemy wynik z wiersza wyzej)
            dp[i][w] = dp[i - 1][w]

            # wariant 2: bierzemy i-ty przedmiot, ale tylko jak sie miesci
            if rozmiary[i - 1] <= w:
                # wartosc przedmiotu + najlepszy wynik dla reszty miejsca
                z_przedmiotem = dp[i - 1][w - rozmiary[i - 1]] + wartosci[i - 1]
                # zostawiamy ten wariant, ktory daje wieksza wartosc
                if z_przedmiotem > dp[i][w]:
                    dp[i][w] = z_przedmiotem

    return dp


# --- ladne wypisanie tabelki na ekran ---
def wypisz_tabelke(dp, pojemnosc):
    # naglowek: numery kolumn, czyli kolejne pojemnosci 0, 1, 2, ... W
    print("        w =", end="")
    for w in range(pojemnosc + 1):
        print(f"{w:4d}", end="")
    print()
    print("       " + "-" * (4 * (pojemnosc + 1) + 4))

    # kazdy wiersz to "i" przedmiotow
    for i in range(len(dp)):
        print(f"  i={i:2d} |", end="")
        for w in range(pojemnosc + 1):
            print(f"{dp[i][w]:4d}", end="")
        print()


# --- glowna czesc programu ---
if __name__ == "__main__":
    n, rozmiary, wartosci, pojemnosc = wczytaj_dane()

    print()
    print("Dane wczytane z terminala:")
    print("Liczba elementow:", n)
    print("Rozmiary:", rozmiary)
    print("Wartosci:", wartosci)
    print("Pojemnosc plecaka:", pojemnosc)
    print()

    dp = plecak(n, rozmiary, wartosci, pojemnosc)

    print("Tabelka wartosci posrednich (tablica DP):")
    wypisz_tabelke(dp, pojemnosc)
    print()

    # ostatnia komorka tabelki to najlepszy mozliwy wynik
    print("Maksymalna wartosc, jaka zmiescimy w plecaku:", dp[n][pojemnosc])
