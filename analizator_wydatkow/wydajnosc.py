import time

lista = list(range(100000))
zbior = set(lista)  

zmienna_szukana = -1

start = time.perf_counter()

wynik = zmienna_szukana in lista

koniec = time.perf_counter()

czas_listy = koniec - start 
 
print("Czas wyszukiwania w liście:", f"{czas_listy:.6f}")

start = time.perf_counter()

wynik_zbioru = zmienna_szukana in zbior

koniec = time.perf_counter()

czas_zbioru = koniec - start 
 
print("Czas wyszukiwania w zbiorze:", f"{czas_zbioru:.6f}")


# Pomiar 1: 
# Lista: 0.000519
# Zbiór: 0.000002
 
# Pomiar 2: 
# Lista: 0.000518
# Zbiór: 0.000002
 
# Pomiar 3: 
# Lista: 0.000683
# Zbiór: 0.000003

# 1. Która struktura danych umożliwia szybsze wyszukiwanie?
# Zbiór (set) umożliwia zazwyczaj szybsze wyszukiwanie niż lista (list).

# 2. Dlaczego występuje różnica w czasie wyszukiwania?
# Lista sprawdza kolejne elementy, natomiast zbiór wykorzystuje tablicę haszującą, która pozwala szybko ustalić miejsce wyszukiwania.

# 3. Jaka jest typowa złożoność wyszukiwania w liście, a jaka w zbiorze?
# Lista: O(n) – czas rośnie wraz z liczbą elementów.
# Zbiór: średnio O(1) – koszt wyszukiwania jest w przybliżeniu stały.

# 4. Kiedy warto wykorzystać zbiór zamiast listy?
# Gdy często sprawdzamy, czy element istnieje, lub potrzebujemy unikalnych wartości, a kolejność elementów nie ma znaczenia.

# 5. Dlaczego wydajność ma znaczenie podczas przetwarzania dużych zbiorów danych?
# Ponieważ odpowiedni dobór struktur danych i algorytmów pozwala skrócić czas przetwarzania oraz zmniejszyć zużycie zasobów obliczeniowych.