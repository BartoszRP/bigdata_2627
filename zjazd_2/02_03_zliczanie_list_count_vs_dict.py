# Wczytujemy wbudowany moduł 'random', który pozwala losować liczby.
# Liczenie wystąpień: count() a słownik
# Wczytujemy wbudowany moduł random do generowania liczb pseudolosowych.
# Przy każdym uruchomieniu zestaw danych może być inny, więc także pomiar się zmieni.
import random

# Wczytujemy wbudowany moduł 'time' do pomiaru czasu wykonania za pomocą stopera.
# Wczytujemy wbudowany moduł time, z którego skorzystamy przy mierzeniu czasu.
# time.perf_counter() daje odczyt dokładnego zegara do mierzenia odstępów czasu.
# Różnica dwóch odczytów pokaże czas trwania fragmentu programu w sekundach.
import time

# Tworzymy listę 'dane' zawierającą 20 000 losowych liczb całkowitych za pomocą konstrukcji List
# Comprehension (nawiasy kwadratowe '[...]'):
# 1. 'random.randint(1, 500)' – z modułu 'random' wywołujemy funkcję 'randint' (random integer – losowa
# liczba całkowita) z przedziału od 1 do 500 włącznie.
# 2. 'for _ in range(20_000)' – pętla powtarza to losowanie 20 tysięcy razy (używamy znaku '_' jako nazwy
# zmiennej pętli, bo numer kolejnego losowania nie jest nam do niczego potrzebny).
# Losujemy 20 000 ocen/liczb z zakresu od 1 do 500 włącznie. Wyniki będą się powtarzać, bo możliwości jest
# tylko 500.
# Ponieważ nie ustawiono ziarna losowego, dokładny rozkład zmieni się przy kolejnym uruchomieniu.
dane = [random.randint(1, 500) for _ in range(20_000)]

# Włączamy stoper i zapisujemy czas w zmiennej 'start'.
# Uruchamiamy pomiar czasu: odczytujemy aktualną wartość zegara.
# Zapisujemy ją do zmiennej start, aby później odjąć odczyt końcowy.
# Nie jest to czas bieżącej godziny, lecz licznik służący do pomiaru odstępów.
start = time.perf_counter()

# Tworzymy zmienną 'statystyki_wolno' i przypisujemy do niej pusty słownik '{}' (nawiasy klamrowe).
# W słowniku kluczem będzie wylosowana liczba (np. 42), a wartością – ile razy ta liczba pojawiła się na
# liście 'dane'.
statystyki_wolno = {}

# Pętla 'for' przechodzi kolejno przez wszystkie 20 000 liczb na liście 'dane'. Aktualna liczba trafia do
# zmiennej 'liczba'.
# Pętla for wykonuje ten sam blok kodu dla kolejnych elementów kolekcji.
# Każdy element z dane zostanie po kolei zapisany do zmiennej liczba.
# Wcięte instrukcje wykonają się dla każdego elementu.
for liczba in dane:

    # UKRYTA PUŁAPKA: Po prawej stronie znaku '=' wywołujemy metodę 'dane.count(liczba)'.
    # Co robi '.count(liczba)'? Aby policzyć, ile razy dana 'liczba' występuje w liście 'dane', Python musi
    # pod maską uruchomić DRUGĄ pętlę
    # i przejrzeć wszystkie 20 000 elementów listy 'dane' od początku do końca!
    # Ponieważ wywołujemy '.count()' wewnątrz głównej pętli 20 000 razy, komputer wykonuje: 20 000 * 20 000
    # = 400 000 000 (400 milionów!) operacji!
    # Wyliczony wynik zapisujemy w słowniku pod kluczem 'statystyki_wolno[liczba]'.
    # Metoda count za każdym wywołaniem przegląda całą listę, np. sprawdza 20 000 elementów, aby policzyć
    # wystąpienia liczby 7.
    # Gdy wykonujemy count dla każdego z 20 000 elementów, powtarzamy wielokrotnie tę samą pracę.
    statystyki_wolno[liczba] = dane.count(liczba)

# Wypisujemy czas działania wolnego algorytmu.
# Litera f przed cudzysłowem tworzy f-string: tekst może zawierać aktualne wartości zmiennych.
# Elementy wpisane w nawiasy klamrowe {} są zastępowane wartościami lub wynikami wyrażeń.
# Jeśli wewnątrz klamer jest np. :.4f, liczba zostanie pokazana z czterema miejscami po kropce.
print(f"Zliczanie przez .count() O(n^2): {time.perf_counter() - start:.4f} s")

# Włączamy stoper na nowo.
# Uruchamiamy pomiar czasu: odczytujemy aktualną wartość zegara.
# Zapisujemy ją do zmiennej start, aby później odjąć odczyt końcowy.
# Nie jest to czas bieżącej godziny, lecz licznik służący do pomiaru odstępów.
start = time.perf_counter()

# Tworzymy pusty słownik '{}' o nazwie 'statystyki_szybko'.
# Tworzymy słownik i zapisujemy go w zmiennej statystyki_szybko.
# Słownik przechowuje pary klucz: wartość, np. "imie": "Anna".
# Po nazwie klucza możemy później odczytać odpowiadającą mu wartość.
statystyki_szybko = {}

# Pętla 'for' przechodzi przez listę 'dane' TYLKO JEDEN RAZ (wykona dokładnie 20 000 kroków).
# Pętla for wykonuje ten sam blok kodu dla kolejnych elementów kolekcji.
# Każdy element z dane zostanie po kolei zapisany do zmiennej liczba.
# Wcięte instrukcje wykonają się dla każdego elementu.
for liczba in dane:

    # Zamiast przeglądać całą listę od nowa, aktualizujemy licznik w słowniku na bieżąco:
    # 1. 'statystyki_szybko.get(liczba, 0)' – metoda '.get()' zagląda do słownika pod klucz 'liczba' (co w
    # słowniku dzieje się natychmiastowo w czasie O(1)!).
    # - Jeśli klucz 'liczba' już istnieje w słowniku, '.get()' zwraca jego dotychczasową wartość (np. 5).
    # - Jeśli klucza 'liczba' jeszcze NIE MA w słowniku, '.get()' zwraca domyślną wartość podaną po
    # przecinku, czyli '0'.
    # 2. '+ 1' – do pobranego stanu licznika dodajemy jeden.
    # 3. 'statystyki_szybko[liczba] = ...' – zapisujemy zaktualizowany wynik z powrotem pod kluczem
    # '[liczba]'.
    # Dla [2, 3, 2] pierwsza dwójka tworzy wpis 2:1, trójka tworzy 3:1, a druga dwójka aktualizuje wpis
    # 2:2.
    # get(liczba, 0) zwróci zero, jeśli danego klucza jeszcze nie ma; nie wystąpi więc KeyError.
    # Końcowy słownik w tym przykładzie wyglądałby tak: {2: 2, 3: 1}.
    statystyki_szybko[liczba] = statystyki_szybko.get(liczba, 0) + 1

# Wypisujemy czas działania szybkiego algorytmu – wykonuje się w ułamku milisekundy!
# Litera f przed cudzysłowem tworzy f-string: tekst może zawierać aktualne wartości zmiennych.
# Elementy wpisane w nawiasy klamrowe {} są zastępowane wartościami lub wynikami wyrażeń.
# Jeśli wewnątrz klamer jest np. :.4f, liczba zostanie pokazana z czterema miejscami po kropce.
print(f"Zliczanie słownikiem O(n):       {time.perf_counter() - start:.4f} s")
