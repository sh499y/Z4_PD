"""
Problem plecakowy (problem załadunku statku) 0/1.

Statek o ładowności `b` ton. Mamy `n` kontenerów; kontener i-ty ma
ciężar a(i) oraz wartość c(i). Należy wybrać podzbiór kontenerów tak,
aby ich łączny ciężar nie przekroczył ładowności statku, a łączna
wartość była maksymalna. Każdy kontener bierzemy w całości albo wcale
(wariant 0/1 — nie wolno ładować ułamka kontenera).

Moduł zawiera dwa rozwiązania:
  * knapsack_dp     – programowanie dynamiczne (rozwiązanie optymalne),
  * knapsack_greedy – algorytm zachłanny (heurystyka).
"""


def knapsack_dp(capacity, weights, values):
    """Programowanie dynamiczne dla problemu plecakowego 0/1.

    Buduje tablicę dp[i][w] = maksymalna wartość, jaką można uzyskać,
    rozważając pierwszych i kontenerów przy dostępnej ładowności w.

    Zwraca krotkę (wartość_optymalna, lista_indeksów_załadowanych).
    Złożoność czasowa i pamięciowa: O(n * b).
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wi = weights[i - 1]
        vi = values[i - 1]
        for w in range(capacity + 1):
            # wariant: nie bierzemy i-tego kontenera
            dp[i][w] = dp[i - 1][w]
            # wariant: bierzemy i-ty kontener (o ile się mieści)
            if wi <= w:
                cand = dp[i - 1][w - wi] + vi
                if cand > dp[i][w]:
                    dp[i][w] = cand

    # Odtworzenie zbioru załadowanych kontenerów na podstawie tablicy dp.
    chosen = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(i - 1)
            w -= weights[i - 1]
    chosen.reverse()

    return dp[n][capacity], chosen


def knapsack_greedy(capacity, weights, values):
    """Algorytm zachłanny dla problemu plecakowego 0/1.

    Kontenery sortowane są malejąco według współczynnika
    wartość/ciężar (c(i)/a(i)). Następnie ładujemy kolejno te, które
    jeszcze mieszczą się na statku. Każdy kontener bierzemy w całości
    (wariant 0/1), więc wynik nie musi być optymalny.

    Zwraca krotkę (wartość_uzyskana, lista_indeksów_załadowanych).
    Złożoność czasowa: O(n log n) (dominuje sortowanie).
    """
    n = len(weights)
    order = sorted(range(n), key=lambda i: values[i] / weights[i], reverse=True)

    total = 0
    remaining = capacity
    chosen = []
    for i in order:
        if weights[i] <= remaining:
            chosen.append(i)
            remaining -= weights[i]
            total += values[i]

    chosen.sort()
    return total, chosen


if __name__ == "__main__":
    # Prosty przykład sprawdzający poprawność obu algorytmów.
    weights = [2, 3, 4, 5, 9]   # ciężary kontenerów a(i)
    values = [3, 4, 5, 8, 10]   # wartości kontenerów c(i)
    capacity = 10               # ładowność statku b

    v_dp, sel_dp = knapsack_dp(capacity, weights, values)
    v_gr, sel_gr = knapsack_greedy(capacity, weights, values)

    print(f"Ładowność statku b = {capacity}")
    print(f"Ciężary  a = {weights}")
    print(f"Wartości c = {values}\n")
    print(f"DP        : wartość = {v_dp}, załadowane kontenery (indeksy) = {sel_dp}")
    print(f"Zachłanny : wartość = {v_gr}, załadowane kontenery (indeksy) = {sel_gr}")
