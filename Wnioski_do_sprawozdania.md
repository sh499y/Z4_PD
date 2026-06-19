# Problem plecakowy — załadunek statku
## Treść zadania i wnioski

---

### Zadanie

> **1.** W porcie stoi statek o ładowności **b** ton gotowy do załadunku.
> Statek można załadować różnymi kontenerami, których liczba jest równa **n**.
> Kontener i-ty posiada swój ciężar **a(i)** oraz wartość **c(i)**.
> Podaj optymalny załadunek na statek, tzn. które kontenery zostaną załadowane,
> w taki sposób, aby wartość ładunku była maksymalna.

**Wniosek:**
Problem to klasyczny **dyskretny (0/1) problem plecakowy** — każdy kontener
ładujemy w całości albo wcale. Szukamy podzbioru kontenerów o łącznym ciężarze
nieprzekraczającym ładowności `b` i maksymalnej łącznej wartości:

```
maks.  D = Σ c(i)·x(i)   p.w.  Σ a(i)·x(i) ≤ b,   x(i) ∈ {0,1}
```

Optymalny załadunek (wartość **oraz** listę wybranych kontenerów) wyznacza
algorytm programowania dynamicznego — odtwarzamy go, cofając się po tablicy
`dp`. Dla danych testowych `a = [2,3,4,5,9]`, `c = [3,4,5,8,10]`, `b = 10`
optymalny załadunek to kontenery {0, 1, 3} o wartości **15**.

---

### Zadanie

> **2.** Problem ten rozwiąż za pomocą algorytmu programowania dynamicznego.
> Efektywność uzyskanego rozwiązania porównaj z algorytmem zachłannym, mierząc:
> **i)** czas uzyskania rozwiązania dla obu metod, dla tych samych instancji problemu;
> **ii)** jakość rozwiązań generowanych przez algorytm zachłanny (błąd względny
> dla każdej z instancji wg wzoru (D_dyn − D_zach) / D_dyn).
> Podaj wykresy porównawcze dla obu metod przy:
> **a)** stałej ładowności statku, zmiennej liczbie kontenerów,
> **b)** zmiennej ładowności, liczba kontenerów pozostaje stała.

**Wniosek:**

**i) Czas obliczeń.** Programowanie dynamiczne ma złożoność **O(n·b)** —
jego czas rośnie liniowo zarówno z liczbą kontenerów *n* (scenariusz a), jak
i z ładownością *b* (scenariusz b). Algorytm zachłanny ma złożoność
**O(n·log n)** (dominuje sortowanie po współczynniku c/a), jest niewrażliwy
na *b* i okazał się około **100× szybszy** od DP. Na wspólnym wykresie krzywa
zachłannego wygląda na „prawie płaską”, ale faktycznie rośnie z *n* —
to efekt skali, nie brak wzrostu.

**ii) Jakość rozwiązań.** Programowanie dynamiczne zawsze daje wynik optymalny.
Błąd względny algorytmu zachłannego na losowych instancjach był niewielki
(poniżej ~1%) i **malał** wraz ze wzrostem liczby kontenerów oraz ładowności
— gdy statek mieści niemal wszystko, oba algorytmy dają ten sam wynik.
Algorytm zachłanny **nie ma jednak gwarancji optymalności**: dla
`a = [10,20,30]`, `c = [60,100,120]`, `b = 50` zwraca 160 zamiast optymalnego
220 (błąd względny 27%).

**Wykresy porównawcze:**

| Scenariusz a) stała ładowność b = 200, zmienne n | |
|---|---|
| ![Czas a](sprawozdanie/wykresy/a_czas.png) | ![Błąd a](sprawozdanie/wykresy/a_blad.png) |

| Scenariusz b) zmienne b, stała liczba kontenerów n = 100 | |
|---|---|
| ![Czas b](sprawozdanie/wykresy/b_czas.png) | ![Błąd b](sprawozdanie/wykresy/b_blad.png) |

---

### Zadanie

> **3.** Sformułuj wnioski dotyczące efektywności zastosowanych metod oraz ich
> złożoności obliczeniowej. Podaj przynależność badanego problemu do określonej
> klasy problemów ze względu na ich złożoność obliczeniową.

**Wniosek:**

Oba algorytmy rozwiązują ten sam problem, ale w inny sposób i z innym skutkiem:

- **Programowanie dynamiczne** zawsze znajduje najlepszy możliwy załadunek,
  ale jest wolniejsze i potrzebuje dużo pamięci. Im większa ładowność statku,
  tym dłużej liczy.
- **Algorytm zachłanny** jest bardzo szybki i prosty, ale potrafi się pomylić
  — nie zawsze wybierze najlepszy zestaw kontenerów.

Mówiąc po ludzku: dynamiczny to „dokładny, ale powolny”, a zachłanny to
„szybki, ale niepewny”. Wybór między nimi to wybór między dokładnością
a czasem.

**Do jakiej klasy należy ten problem?**
Problem plecakowy to jeden z tzw. **problemów NP-trudnych** — czyli takich,
dla których nie znamy szybkiego (wielomianowego) sposobu na zawsze optymalne
rozwiązanie. Programowanie dynamiczne radzi sobie dobrze tylko dlatego, że
jego czas zależy od ładowności `b`; gdy `b` jest bardzo duże, ono też staje
się powolne. Dlatego mówimy, że ma złożoność **pseudo-wielomianową** — wygląda
na szybkie, ale tak naprawdę nie rozwiązuje trudności tego typu problemów.

**Podsumowanie.** Do tego zadania najlepszy jest **algorytm dynamiczny**, bo
daje pewność, że ładunek ma maksymalną wartość. Algorytm zachłanny przydaje
się jako szybkie porównanie oraz wtedy, gdy wystarczy nam wynik „wystarczająco
dobry” uzyskany od razu.
