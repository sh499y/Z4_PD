# Sprawozdanie — Problem plecakowy (załadunek statku)
### Porównanie programowania dynamicznego z algorytmem zachłannym

---

## 1. Sformułowanie problemu

W porcie stoi statek o ładowności **b** ton gotowy do załadunku. Do dyspozycji
mamy **n** kontenerów. Kontener *i*-ty ma ciężar **a(i)** oraz wartość **c(i)**.
Należy wskazać taki podzbiór kontenerów, aby:

* łączny ciężar nie przekroczył ładowności statku:  Σ a(i) ≤ b,
* łączna wartość ładunku Σ c(i) była **maksymalna**.

Każdy kontener możemy załadować w całości albo wcale — jest to klasyczny
**dyskretny (0/1) problem plecakowy**.

Formalnie szukamy wektora x ∈ {0,1}ⁿ maksymalizującego:

```
    maks.   D = Σ  c(i) · x(i)
    p.w.    Σ  a(i) · x(i) ≤ b
            x(i) ∈ {0, 1}
```

---

## 2. Zastosowane metody

### 2.1. Programowanie dynamiczne (rozwiązanie optymalne)

Budujemy tablicę `dp[i][w]` oznaczającą maksymalną wartość ładunku możliwą
do uzyskania z pierwszych *i* kontenerów przy dostępnej ładowności *w*.
Zależność rekurencyjna:

```
dp[i][w] = dp[i-1][w]                                   gdy a(i) > w
dp[i][w] = max( dp[i-1][w],  dp[i-1][w - a(i)] + c(i) ) gdy a(i) ≤ w
```

Rozwiązaniem optymalnym jest `dp[n][b]`. Zbiór załadowanych kontenerów
odtwarzamy, cofając się po tablicy. Metoda **zawsze daje rozwiązanie
optymalne** D_dyn.

* złożoność czasowa: **O(n · b)**,
* złożoność pamięciowa: **O(n · b)**.

### 2.2. Algorytm zachłanny (heurystyka)

Kontenery sortujemy malejąco według współczynnika opłacalności
**c(i) / a(i)** (wartość przypadająca na jednostkę ciężaru), a następnie
ładujemy kolejno te, które jeszcze mieszczą się na statku. Każdy kontener
bierzemy w całości (wariant 0/1), więc otrzymana wartość D_zach **nie musi
być optymalna**.

* złożoność czasowa: **O(n · log n)** (dominuje sortowanie),
* złożoność pamięciowa: **O(n)**.

Implementacja obu metod znajduje się w pliku [`knapsack.py`](knapsack.py),
a kod eksperymentu w [`eksperyment.py`](eksperyment.py).

---

## 3. Metodyka badań

Dla każdego punktu pomiarowego generowano **15 losowych instancji**
(ciężary 1–20, wartości 1–50) ze stałym ziarnem generatora (powtarzalność
wyników), a wyniki uśredniano. Dla każdej instancji mierzono:

* **czas** uzyskania rozwiązania obiema metodami (`time.perf_counter`),
* **błąd względny** rozwiązania zachłannego wg wzoru:

```
            D_dyn - D_zach
    błąd =  ───────────────
                D_dyn
```

Zbadano dwa scenariusze wymagane w treści zadania:

* **a)** stała ładowność `b = 200`, zmienna liczba kontenerów `n = 10 … 390`,
* **b)** zmienna ładowność `b = 50 … 1950`, stała liczba kontenerów `n = 100`.

---

## 4. Wyniki

### a) Stała ładowność, zmienna liczba kontenerów

| | |
|---|---|
| ![Czas — scenariusz a](wykresy/a_czas.png) | ![Błąd — scenariusz a](wykresy/a_blad.png) |

* Czas programowania dynamicznego rośnie **liniowo** względem *n* (przy
  ustalonym *b*), co potwierdza złożoność O(n · b).
* Czas algorytmu zachłannego jest o **dwa–trzy rzędy wielkości mniejszy**
  i rośnie bardzo wolno (O(n log n)).
* Błąd względny rozwiązania zachłannego jest niewielki (rzędu ułamków
  procenta) i **maleje wraz ze wzrostem liczby kontenerów** — przy wielu
  drobnych kontenerach łatwiej „dopełnić” ładownię i strata pojedynczego
  źle dobranego kontenera ma mniejsze znaczenie.

### b) Zmienna ładowność, stała liczba kontenerów

| | |
|---|---|
| ![Czas — scenariusz b](wykresy/b_czas.png) | ![Błąd — scenariusz b](wykresy/b_blad.png) |

* Czas programowania dynamicznego rośnie **liniowo względem ładowności b**,
  co ponownie potwierdza złożoność O(n · b) — to ładowność, a nie sama
  liczba kontenerów, jest głównym czynnikiem kosztu DP.
* Czas algorytmu zachłannego **praktycznie nie zależy od b** (sortowanie
  zależy tylko od *n*).
* Błąd względny **maleje do zera** wraz ze wzrostem ładowności: gdy statek
  jest na tyle pojemny, że mieści (prawie) wszystkie kontenery, oba
  algorytmy dają ten sam, oczywisty wynik.

---

## 5. Wnioski

1. **Jakość rozwiązań.** Programowanie dynamiczne zawsze zwraca rozwiązanie
   optymalne. Algorytm zachłanny jest jedynie heurystyką — dla badanych
   instancji losowych dawał wyniki bardzo bliskie optimum (błąd względny
   poniżej ~1%), ale **nie ma gwarancji optymalności**. Łatwo wskazać
   kontrprzykład: dla `a = [10, 20, 30]`, `c = [60, 100, 120]`, `b = 50`
   algorytm zachłanny (po współczynniku c/a) wybierze kontener o najlepszym
   współczynniku, ale pominie lepsze rozwiązanie całościowe — w wariancie
   0/1 błąd może być duży.

2. **Czas obliczeń.** Algorytm zachłanny jest dramatycznie szybszy
   (O(n log n) wobec O(n · b)) i niewrażliwy na wielkość ładowności.
   Programowanie dynamiczne płaci za optymalność czasem rosnącym liniowo
   zarówno z liczbą kontenerów, jak i z ładownością statku.

3. **Złożoność i klasa problemu.** Decyzyjna wersja problemu plecakowego
   jest **NP-zupełna**, a wersja optymalizacyjna **NP-trudna**. Złożoność
   programowania dynamicznego O(n · b) jest **pseudo-wielomianowa** —
   zależy od *wartości* danych wejściowych (b), a nie tylko od rozmiaru
   wejścia. Dla dużych ładowności b (zapisanych binarnie na wielu bitach)
   koszt rośnie wykładniczo względem długości wejścia, dlatego algorytm DP
   nie jest dowodem na P = NP.

4. **Rekomendacja praktyczna.** Gdy ładowność *b* jest umiarkowana,
   programowanie dynamiczne jest najlepszym wyborem — daje gwarancję
   optymalności w akceptowalnym czasie. Gdy *b* jest bardzo duże lub
   wymagana jest natychmiastowa odpowiedź, a dopuszczalne jest rozwiązanie
   przybliżone, korzystniejszy jest szybki algorytm zachłanny.

---

## 6. Uruchomienie

```bash
# z katalogu sprawozdanie/
python eksperyment.py     # wykonuje pomiary i zapisuje wykresy do ./wykresy
python knapsack.py        # demonstracja działania obu algorytmów na przykładzie
```

Wymagana biblioteka: `matplotlib`.
