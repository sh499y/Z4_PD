# Zadanie 3
# Wczytujemy macierz sasiedztwa z pliku euler.txt.
# Potem szukamy:
#   - cyklu Eulera (przechodzimy KAZDA krawedz dokladnie raz i wracamy do startu),
#   - pierwszego cyklu Hamiltona z wierzcholka 1 (odwiedzamy KAZDY wierzcholek raz).
#
# Uwaga: wierzcholki w pliku liczymy od 0, ale na ekranie pokazujemy je od 1
# (czyli tak jak czlowiek by je numerowal: 1, 2, 3, ...).


# --- wczytywanie macierzy z pliku ---
def wczytaj_macierz(nazwa_pliku):
    macierz = []                      # tu bedziemy zbierac wiersze macierzy
    plik = open(nazwa_pliku, "r")     # otwieramy plik do czytania
    for linia in plik:                # czytamy plik linijka po linijce
        linia = linia.strip()         # usuwamy spacje i znak nowej linii z koncow
        if linia == "":               # pomijamy puste linie (jakby sie trafily)
            continue
        # zamieniamy tekst "0 0 1 1" na liste liczb [0, 0, 1, 1]
        wiersz = [int(x) for x in linia.split()]
        macierz.append(wiersz)        # dokladamy wiersz do macierzy
    plik.close()                      # zamykamy plik, juz go nie potrzebujemy
    return macierz


# --- szukanie cyklu Eulera ---
def cykl_eulera(macierz, start):
    n = len(macierz)                  # liczba wierzcholkow

    # robimy KOPIE macierzy, bo bedziemy z niej "wymazywac" przebyte krawedzie,
    # a nie chcemy zepsuc oryginalu
    m = [wiersz[:] for wiersz in macierz]

    stos = [start]                    # zaczynamy od wierzcholka startowego
    cykl = []                         # tu powstanie gotowy cykl

    # dopoki mamy cos na stosie - probujemy isc dalej
    while len(stos) > 0:
        v = stos[-1]                  # patrzymy na wierzcholek na wierzchu stosu
        znaleziono_krawedz = False

        # szukamy jakiegokolwiek sasiada, do ktorego jeszcze jest krawedz
        for u in range(n):
            if m[v][u] == 1:
                # usuwamy krawedz w OBIE strony (graf jest nieskierowany)
                m[v][u] = 0
                m[u][v] = 0
                stos.append(u)        # idziemy do sasiada u
                znaleziono_krawedz = True
                break                 # przerywamy, bo zrobilismy jeden krok

        # jezeli z v nie da sie juz nigdzie pojsc - to znaczy ze zamykamy fragment
        if not znaleziono_krawedz:
            cykl.append(stos.pop())   # sciagamy v ze stosu i dodajemy do cyklu

    return cykl


# --- szukanie cyklu Hamiltona (funkcja pomocnicza z nawrotami / backtracking) ---
def szukaj_hamiltona(macierz, sciezka, odwiedzony, start):
    n = len(macierz)

    # jezeli w sciezce sa juz WSZYSTKIE wierzcholki...
    if len(sciezka) == n:
        ostatni = sciezka[-1]
        # ...to sprawdzamy czy z ostatniego da sie wrocic do startu (zamknac cykl)
        if macierz[ostatni][start] == 1:
            return True
        return False

    ostatni = sciezka[-1]             # wierzcholek, w ktorym aktualnie jestesmy

    # probujemy isc do kazdego sasiada po kolei
    for u in range(n):
        # warunek: istnieje krawedz ORAZ jeszcze tam nie bylismy
        if macierz[ostatni][u] == 1 and not odwiedzony[u]:
            odwiedzony[u] = True      # oznaczamy u jako odwiedzony
            sciezka.append(u)         # dokladamy u do sciezki

            # wywolujemy sie rekurencyjnie - probujemy isc dalej
            if szukaj_hamiltona(macierz, sciezka, odwiedzony, start):
                return True           # udalo sie - przekazujemy sukces wyzej

            # jezeli sie nie udalo - COFAMY sie (to jest wlasnie backtracking)
            sciezka.pop()
            odwiedzony[u] = False

    return False                      # zaden sasiad nie dal rozwiazania


def cykl_hamiltona(macierz, start):
    n = len(macierz)
    odwiedzony = [False] * n          # na poczatku nikt nie jest odwiedzony
    odwiedzony[start] = True          # startowy oznaczamy jako odwiedzony
    sciezka = [start]                 # sciezka zaczyna sie od startu

    if szukaj_hamiltona(macierz, sciezka, odwiedzony, start):
        return sciezka + [start]      # dopisujemy start na koniec, zeby zamknac cykl
    return None                       # gdyby cyklu nie bylo


# --- pomocnicza funkcja: zamiana indeksow 0,1,2... na 1,2,3... i ladne wypisanie ---
def wypisz_cykl(cykl):
    # do kazdego numeru dodajemy 1 i sklejamy spacjami
    return " ".join(str(w + 1) for w in cykl)


# --- glowna czesc programu ---
if __name__ == "__main__":
    macierz = wczytaj_macierz("euler.txt")

    print("Macierz sasiedztwa wczytana z pliku:")
    for wiersz in macierz:
        print(" ".join(str(x) for x in wiersz))
    print()

    # zaczynamy z wierzcholka 1, czyli indeks 0
    start = 0

    euler = cykl_eulera(macierz, start)
    print("Cykl Eulera:")
    print(wypisz_cykl(euler))
    print()

    hamilton = cykl_hamiltona(macierz, start)
    print("Pierwszy cykl Hamiltona z wierzcholka 1:")
    if hamilton is not None:
        print(wypisz_cykl(hamilton))
    else:
        print("Brak cyklu Hamiltona")
