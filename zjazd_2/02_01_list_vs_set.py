# Wczytujemy moduł 'time' do pomiaru czasu wykonania za pomocą stopera.
# Sprawdzanie obecności: lista a zbiór
# Wczytujemy wbudowany moduł time, z którego skorzystamy przy mierzeniu czasu.
# time.perf_counter() daje odczyt dokładnego zegara do mierzenia odstępów czasu.
# Różnica dwóch odczytów pokaże czas trwania fragmentu programu w sekundach.
import time

# Tworzymy zmienną 'rozmiar' i przypisujemy jej ('=') liczbę 1_000_000 (jeden milion). Podkreślenia '_'
# ułatwiają czytanie zer.
# Przypisujemy wartość 1000000 do zmiennej rozmiar.
# Znak = zapisuje wartość; do sprawdzania równości służy operator ==.
rozmiar = 1_000_000

# Tworzymy klasyczną listę 'moja_lista' zawierającą milion liczb całkowitych (od 0 do 999 999) za pomocą
# funkcji 'list(...)' oraz 'range(...)'.
# Wartości trafiają do zmiennej moja_lista.
# Pamiętaj: ostatnia liczba podana do range() nie jest włączana do wyniku.
# Duża lista zajmuje miejsce w pamięci RAM.
# Lista zawiera milion kolejnych liczb. Gdy nie znamy pozycji elementu, operator in zwykle sprawdza je po
# kolei.
# Przy sprawdzaniu liczby -1, której nie ma, lista musi dojść do końca.
moja_lista = list(range(rozmiar))

# Tworzymy zbiór 'moj_zbior' wywołując funkcję 'set(moja_lista)'.
# W tym momencie Python bierze te same milion liczb z listy i układa je w strukturze tablicy mieszającej
# (Hash Table), nadając każdej liczbie natychmiastowy adres w pamięci.
# Tworzenie zbioru samo w sobie wymaga czasu i dodatkowej pamięci; nie uwzględniamy tego kosztu w
# późniejszym pomiarze wyszukiwania.
# Przewaga zbioru ma szczególny sens, gdy wykonujemy wiele zapytań o obecność elementów.
moj_zbior = set(moja_lista)

# Ustalamy zmienną 'szukana' na wartość '-1'.
# Liczby '-1' nie ma ani w liście, ani w zbiorze – dzięki temu wymuszamy na liście przejrzenie wszystkich
# miliona elementów do samego końca (przypadek pesymistyczny).
szukana = -1

# Zapisujemy czas początkowy w zmiennej 'start'.
# Uruchamiamy pomiar czasu: odczytujemy aktualną wartość zegara.
# Zapisujemy ją do zmiennej start, aby później odjąć odczyt końcowy.
# Nie jest to czas bieżącej godziny, lecz licznik służący do pomiaru odstępów.
start = time.perf_counter()

# Wyrażenie 'szukana in moja_lista' używa operatora 'in' (czy znajduje się wewnątrz?), aby sprawdzić
# obecność liczby '-1' w liście.
# Ponieważ lista nie ma żadnego skorowidza adresów, Python musi zaglądać po kolei do indeksu 0, 1, 2, 3...
# aż sprawdzi cały milion miejsc!
# Wynik tego pytania (False) zapisujemy do zmiennej o nazwie '_' (w Pythonie pojedynczy znak podkreślenia
# '_' to umowna nazwa dla zmiennej, której wartości nie potrzebujemy dalej używać).
# Operator in zwraca wartość logiczną. Ponieważ -1 nie występuje w danych, wynikiem jest False.
# Zmienna _ to umowna nazwa dla wyniku, którego nie potrzebujemy dalej wyświetlać.
_ = szukana in moja_lista

# Obliczamy czas szukania w liście odejmując 'start' od aktualnego wskazania stopera 'time.perf_counter()'.
# Odczytujemy stoper ponownie i odejmujemy zapamiętany start.
# Wynikiem jest liczba sekund, które upłynęły podczas wybranego fragmentu.
# Dokładny wynik będzie zależał od szybkości komputera i jego obciążenia.
czas_lista = time.perf_counter() - start

# Ponownie uruchamiamy stoper dla zbioru.
# Uruchamiamy pomiar czasu: odczytujemy aktualną wartość zegara.
# Zapisujemy ją do zmiennej start, aby później odjąć odczyt końcowy.
# Nie jest to czas bieżącej godziny, lecz licznik służący do pomiaru odstępów.
start = time.perf_counter()

# Wyrażenie 'szukana in moj_zbior' wygląda w kodzie niemal identycznie, ale pod maską działa zupełnie
# inaczej!
# Zbiór 'moj_zbior' wylicza matematyczny skrót (hash) dla liczby '-1', skacze bezpośrednio pod jeden
# konkretny adres w pamięci RAM,
# widzi, że to miejsce jest puste i natychmiast zwraca False! Zamiast miliona operacji wykonuje TYLKO JEDNĄ
# operację!
# Zbiór korzysta z haszowania; w typowych warunkach nie musi przeglądać wszystkich elementów.
# Złożoność O(1) jest tutaj oczekiwana/przeciętna, a nie gwarantowana w każdej patologicznej sytuacji.
_ = szukana in moj_zbior

# Obliczamy czas szukania w zbiorze.
# Odczytujemy stoper ponownie i odejmujemy zapamiętany start.
# Wynikiem jest liczba sekund, które upłynęły podczas wybranego fragmentu.
# Dokładny wynik będzie zależał od szybkości komputera i jego obciążenia.
czas_zbior = time.perf_counter() - start

# Wyświetlamy porównanie obu czasów z dokładnością do 6 miejsc po kropce (':.6f').
# Litera f przed cudzysłowem tworzy f-string: tekst może zawierać aktualne wartości zmiennych.
# Elementy wpisane w nawiasy klamrowe {} są zastępowane wartościami lub wynikami wyrażeń.
# Jeśli wewnątrz klamer jest np. :.4f, liczba zostanie pokazana z czterema miejscami po kropce.
print(f"Szukanie w LIŚCIE O(n):  {czas_lista:.6f} s")

# Litera f przed cudzysłowem tworzy f-string: tekst może zawierać aktualne wartości zmiennych.
# Elementy wpisane w nawiasy klamrowe {} są zastępowane wartościami lub wynikami wyrażeń.
# Jeśli wewnątrz klamer jest np. :.4f, liczba zostanie pokazana z czterema miejscami po kropce.
print(f"Szukanie w ZBIORZE O(1): {czas_zbior:.6f} s")
