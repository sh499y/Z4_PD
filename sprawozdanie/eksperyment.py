"""
Badanie efektywności programowania dynamicznego i algorytmu zachłannego
dla problemu plecakowego (załadunku statku) 0/1.

Mierzymy:
  i)  czas uzyskania rozwiązania dla obu metod (dla tych samych instancji),
  ii) jakość rozwiązań algorytmu zachłannego — błąd względny liczony jako
      (D_dyn - D_zach) / D_dyn.

Badamy dwa scenariusze:
  a) stała ładowność statku, zmienna liczba kontenerów,
  b) zmienna ładowność, stała liczba kontenerów.

Wykresy przygotowywane są przy użyciu matplotlib.pyplot i zapisywane
do katalogu ./wykresy.
"""

import os
import random
import time

import matplotlib.pyplot as plt

from knapsack import knapsack_dp, knapsack_greedy

# Stały ziarnem generatora -> powtarzalne instancje i wyniki.
SEED = 42
# Ile losowych instancji uśredniamy dla każdego punktu pomiarowego.
POWTORZENIA = 15

WYKRESY_DIR = os.path.join(os.path.dirname(__file__), "wykresy")


def losowa_instancja(n, rng, max_waga=20, max_wartosc=50):
    """Zwraca losową instancję: (ciężary, wartości) dla n kontenerów."""
    weights = [rng.randint(1, max_waga) for _ in range(n)]
    values = [rng.randint(1, max_wartosc) for _ in range(n)]
    return weights, values


def pomiar(capacity, weights, values):
    """Uruchamia obie metody na jednej instancji.

    Zwraca: (czas_dp, czas_zach, wartość_dp, wartość_zach).
    """
    t0 = time.perf_counter()
    v_dp, _ = knapsack_dp(capacity, weights, values)
    t_dp = time.perf_counter() - t0

    t0 = time.perf_counter()
    v_gr, _ = knapsack_greedy(capacity, weights, values)
    t_gr = time.perf_counter() - t0

    return t_dp, t_gr, v_dp, v_gr


def blad_wzgledny(v_dp, v_gr):
    """Błąd względny rozwiązania zachłannego: (D_dyn - D_zach) / D_dyn."""
    if v_dp == 0:
        return 0.0
    return (v_dp - v_gr) / v_dp


# --------------------------------------------------------------------------- #
#  Scenariusz a) stała ładowność, zmienna liczba kontenerów
# --------------------------------------------------------------------------- #
def scenariusz_a(capacity=200, lista_n=None):
    if lista_n is None:
        lista_n = list(range(10, 401, 20))

    rng = random.Random(SEED)
    czasy_dp, czasy_gr, bledy = [], [], []

    for n in lista_n:
        cd = cg = bl = 0.0
        for _ in range(POWTORZENIA):
            weights, values = losowa_instancja(n, rng)
            t_dp, t_gr, v_dp, v_gr = pomiar(capacity, weights, values)
            cd += t_dp
            cg += t_gr
            bl += blad_wzgledny(v_dp, v_gr)
        czasy_dp.append(cd / POWTORZENIA)
        czasy_gr.append(cg / POWTORZENIA)
        bledy.append(bl / POWTORZENIA)
        print(f"[a] n={n:4d}  czas_DP={czasy_dp[-1]*1e3:8.3f} ms  "
              f"czas_ZACH={czasy_gr[-1]*1e3:8.3f} ms  blad={bledy[-1]*100:6.3f}%")

    return lista_n, czasy_dp, czasy_gr, bledy, capacity


# --------------------------------------------------------------------------- #
#  Scenariusz b) zmienna ładowność, stała liczba kontenerów
# --------------------------------------------------------------------------- #
def scenariusz_b(n=100, lista_b=None):
    if lista_b is None:
        lista_b = list(range(50, 2001, 100))

    rng = random.Random(SEED)
    czasy_dp, czasy_gr, bledy = [], [], []

    for capacity in lista_b:
        cd = cg = bl = 0.0
        for _ in range(POWTORZENIA):
            weights, values = losowa_instancja(n, rng)
            t_dp, t_gr, v_dp, v_gr = pomiar(capacity, weights, values)
            cd += t_dp
            cg += t_gr
            bl += blad_wzgledny(v_dp, v_gr)
        czasy_dp.append(cd / POWTORZENIA)
        czasy_gr.append(cg / POWTORZENIA)
        bledy.append(bl / POWTORZENIA)
        print(f"[b] b={capacity:5d}  czas_DP={czasy_dp[-1]*1e3:8.3f} ms  "
              f"czas_ZACH={czasy_gr[-1]*1e3:8.3f} ms  blad={bledy[-1]*100:6.3f}%")

    return lista_b, czasy_dp, czasy_gr, bledy, n


# --------------------------------------------------------------------------- #
#  Rysowanie wykresów
# --------------------------------------------------------------------------- #
def wykres_czasu(x, czasy_dp, czasy_gr, xlabel, tytul, plik):
    plt.figure(figsize=(8, 5))
    plt.plot(x, [t * 1e3 for t in czasy_dp], "o-", label="Programowanie dynamiczne")
    plt.plot(x, [t * 1e3 for t in czasy_gr], "s-", label="Algorytm zachłanny")
    plt.xlabel(xlabel)
    plt.ylabel("Czas wykonania [ms]")
    plt.title(tytul)
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(WYKRESY_DIR, plik), dpi=150)
    plt.close()


def wykres_bledu(x, bledy, xlabel, tytul, plik):
    plt.figure(figsize=(8, 5))
    plt.plot(x, [b * 100 for b in bledy], "d-", color="crimson",
             label="Błąd względny alg. zachłannego")
    plt.xlabel(xlabel)
    plt.ylabel("Błąd względny (D_dyn - D_zach) / D_dyn  [%]")
    plt.title(tytul)
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(WYKRESY_DIR, plik), dpi=150)
    plt.close()


def main():
    os.makedirs(WYKRESY_DIR, exist_ok=True)

    print("=== Scenariusz a) stała ładowność, zmienna liczba kontenerów ===")
    xa, dp_a, gr_a, bl_a, cap_a = scenariusz_a()
    wykres_czasu(xa, dp_a, gr_a, "Liczba kontenerów n",
                 f"Czas wykonania (stała ładowność b = {cap_a})",
                 "a_czas.png")
    wykres_bledu(xa, bl_a, "Liczba kontenerów n",
                 f"Błąd względny alg. zachłannego (stała ładowność b = {cap_a})",
                 "a_blad.png")

    print("\n=== Scenariusz b) zmienna ładowność, stała liczba kontenerów ===")
    xb, dp_b, gr_b, bl_b, n_b = scenariusz_b()
    wykres_czasu(xb, dp_b, gr_b, "Ładowność statku b",
                 f"Czas wykonania (stała liczba kontenerów n = {n_b})",
                 "b_czas.png")
    wykres_bledu(xb, bl_b, "Ładowność statku b",
                 f"Błąd względny alg. zachłannego (stała liczba kontenerów n = {n_b})",
                 "b_blad.png")

    print(f"\nWykresy zapisano w katalogu: {WYKRESY_DIR}")


if __name__ == "__main__":
    main()
