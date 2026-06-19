# Wnioski — Problem plecakowy (załadunek statku)

## Który algorytm daje rozwiązanie optymalne

**Rozwiązanie optymalne daje wyłącznie algorytm programowania dynamicznego.**
Zawsze zwraca on maksymalną możliwą wartość ładunku D_dyn. Algorytm zachłanny
jest jedynie **heurystyką** — czasem trafia w optimum, ale nie daje żadnej
gwarancji. Kontrprzykład: dla `a = [10, 20, 30]`, `c = [60, 100, 120]`,
`b = 50` algorytm zachłanny zwraca 160, podczas gdy optimum wynosi 220
(błąd względny 27%).

---

## Programowanie dynamiczne

**Zalety**
- Gwarancja optymalności — zawsze najlepszy możliwy załadunek.
- Wynik deterministyczny i powtarzalny, niezależny od układu danych.
- Pozwala łatwo odtworzyć, które kontenery załadować.

**Wady**
- Złożoność czasowa O(n · b) — czas rośnie z liczbą kontenerów i z ładownością.
- Pamięć O(n · b) — duża tablica, problematyczna przy dużym b.
- Złożoność pseudo-wielomianowa — zależy od wartości b, nie od jej rozmiaru
  w bitach; dla bardzo dużych ładowności staje się niepraktyczna.
- Wymaga całkowitych ciężarów (indeksowanie tablicy).

---

## Algorytm zachłanny

**Zalety**
- Bardzo szybki — O(n · log n), praktycznie niewrażliwy na ładowność b.
- Mała pamięć — O(n).
- Prosty w implementacji; działa też dla niecałkowitych ciężarów/wartości.
- Na typowych instancjach (wiele drobnych kontenerów) daje wynik bliski optimum.

**Wady**
- Brak gwarancji optymalności — może się znacząco pomylić.
- Jakość zależy od struktury danych; błąd bywa duży, gdy kilka ciężkich,
  cennych kontenerów „nie dopina się” do najlepszego współczynnika c/a.
- Nie nadaje się tam, gdzie liczy się każda jednostka wartości ładunku.

---

## Obserwacje z eksperymentu

- Czas programowania dynamicznego rośnie **liniowo** zarówno z liczbą
  kontenerów n (przy stałym b), jak i z ładownością b (przy stałym n), co
  potwierdza złożoność O(n · b).
- Czas algorytmu zachłannego rośnie z n bardzo wolno (O(n · log n), mała
  stała) i nie zależy od b — na wspólnym wykresie wygląda na „prawie płaski”,
  bo jest około 100× szybszy od DP (efekt skali, nie brak wzrostu).
- Błąd względny zachłannego maleje wraz ze wzrostem liczby kontenerów oraz
  ładowności (gdy statek mieści prawie wszystko, oba algorytmy dają ten sam
  wynik).

---

## Złożoność obliczeniowa i klasa problemu

- Decyzyjna wersja problemu plecakowego jest **NP-zupełna**, a wersja
  optymalizacyjna **NP-trudna**.
- Złożoność programowania dynamicznego O(n · b) jest **pseudo-wielomianowa** —
  zależy od wartości danych (b), a nie tylko od rozmiaru wejścia. Dla dużych
  ładowności b (zapisanych binarnie na wielu bitach) koszt rośnie wykładniczo
  względem długości wejścia, dlatego algorytm DP nie jest dowodem na P = NP.

---

## Rekomendacja praktyczna

| Sytuacja | Wybór |
|----------|-------|
| Ładowność b umiarkowana, ważna optymalność | Programowanie dynamiczne |
| Bardzo duże b lub potrzebny natychmiastowy wynik, dopuszczalne przybliżenie | Algorytm zachłanny |

W tym ćwiczeniu, gdzie celem jest maksymalna wartość ładunku, właściwym
rozwiązaniem jest **programowanie dynamiczne**; algorytm zachłanny służy jako
szybki punkt odniesienia, którego błąd względem optimum mierzymy.
