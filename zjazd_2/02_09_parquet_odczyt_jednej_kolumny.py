# Wczytujemy wbudowany moduł 'time' do mierzenia czasu wykonania operacji dyskowych za pomocą stopera.
# CSV a Parquet: odczyt jednej kolumny
# Biblioteki dodatkowe: python -m pip install pandas pyarrow fastavro
# Wczytujemy wbudowany moduł time, z którego skorzystamy przy mierzeniu czasu.
# time.perf_counter() daje odczyt dokładnego zegara do mierzenia odstępów czasu.
# Różnica dwóch odczytów pokaże czas trwania fragmentu programu w sekundach.
import time

# Wczytujemy bibliotekę 'pandas' (narzędzie do pracy z tabelami danych) pod krótkim pseudonimem 'pd'.
# Wczytujemy bibliotekę pandas i nadajemy jej krótką nazwę pd.
# Pandas tworzy obiekty DataFrame, czyli tabele z nazwanymi kolumnami.
# Wymaga instalacji: python -m pip install pandas.
import pandas as pd

# Tworzymy zmienną 'dane' będącą słownikiem '{}', który posłuży do zbudowania dużej tabeli mającej 20
# kolumn i 100 000 wierszy (łącznie 2 miliony komórek!).
# Rozbijmy zapis '{f"kolumna_{i}": range(100_000) for i in range(20)}':
# 1. 'for i in range(20)' – pętla wykonuje się 20 razy dla numerów 'i' od 0 do 19.
# 2. 'f"kolumna_{i}"' – tworzy nazwę klucza (kolumny): najpierw "kolumna_0", potem "kolumna_1", aż do
# "kolumna_19".
# 3. ': range(100_000)' – po dwukropku przypisuje do każdej z tych 20 kolumn ciąg 100 000 liczb (od 0 do 99
# 999).
# Tworzymy słownik 20 kolumn. Każda kolumna ma nazwę od kolumna_0 do kolumna_19 i zawiera 100 000 wartości.
# Pojedyncza wartość i opisuje numer kolumny, a nie numer wiersza.
dane = {f"kolumna_{i}": range(100_000) for i in range(20)}

# Funkcja 'pd.DataFrame(dane)' przekształca nasz słownik w pełnoprawną tabelę biblioteki Pandas i zapisuje
# ją w zmiennej 'df'.
# pd.DataFrame() tworzy tabelę z danych przygotowanych w słowniku lub liście.
# Każdy klucz słownika zwykle stanie się nazwą kolumny, a wartości jej zawartością.
# Nowa tabela zostanie zapisana w zmiennej df.
df = pd.DataFrame(dane)

# Zapisujemy naszą tabelę 2 milionów liczb do tradycyjnego pliku tekstowego "duza_tabela.csv" metodą
# '.to_csv(...)'.
# Parametr 'index=False' wyłącza zapisywanie dodatkowej kolumny z numerami wierszy.
# Zapis CSV tworzy czytelny tekst, w którym każdy wiersz ma wszystkie 20 wartości kolumn.
df.to_csv("duza_tabela.csv", index=False)

# Zapisujemy dokładnie tę samą tabelę 2 milionów liczb do binarnego pliku kolumnowego "duza_tabela.parquet"
# metodą '.to_parquet(...)'.
# Metoda to_parquet() zapisuje tabelę do kolumnowego formatu Parquet.
# Parametr index=False oznacza, że nie dodamy osobnej kolumny z numerami wierszy.
# Do zapisu pandas potrzebuje biblioteki obsługującej Parquet, np. pyarrow.
# Parquet zapisuje informacje o typach i fragmenty danych według kolumn, co ułatwia pomijanie zbędnych
# kolumn podczas odczytu.
df.to_parquet("duza_tabela.parquet", index=False)

# KROK 1: Pomiar dla pliku CSV.
# Włączamy stoper funkcją 'time.perf_counter()' i zapisujemy czas początkowy w zmiennej 'start'.
start = time.perf_counter()

# Wywołujemy funkcję 'pd.read_csv("duza_tabela.csv", usecols=["kolumna_0"])'.
# Parametr 'usecols=["kolumna_0"]' (od use columns – użyj kolumn) prosi bibliotekę Pandas o zwrócenie
# wyłącznie pierwszej kolumny.
# DLACZEGO CSV ROBI TO WOLNO? Ponieważ w pliku tekstowym CSV dane zapisane są WIERSZAMI: w jednej linijce
# leży 20 liczb z 20 różnych kolumn.
# Aby wyciągnąć pierwszą liczbę z każdego ze 100 000 wierszy, dysk twardy i procesor muszą fizycznie
# przeczytać CAŁY plik CSV od początku do samego końca!
# Parametr usecols oznacza, że chcemy zwrócić tylko jedną kolumnę. Parser CSV i tak analizuje tekstowy
# układ pliku.
df_csv = pd.read_csv("duza_tabela.csv", usecols=["kolumna_0"])

# Zatrzymujemy stoper: od aktualnego czasu 'time.perf_counter()' odejmujemy czas 'start' i zapisujemy wynik
# w zmiennej 'czas_csv'.
# Odczytujemy stoper ponownie i odejmujemy zapamiętany start.
# Wynikiem jest liczba sekund, które upłynęły podczas wybranego fragmentu.
# Dokładny wynik będzie zależał od szybkości komputera i jego obciążenia.
czas_csv = time.perf_counter() - start

# KROK 2: Pomiar dla pliku Parquet.
# Ponownie włączamy stoper i nadpisujemy zmienną 'start' nowym czasem początkowym.
start = time.perf_counter()

# Wywołujemy funkcję 'pd.read_parquet("duza_tabela.parquet", columns=["kolumna_0"])'.
# Parametr 'columns=["kolumna_0"]' wskazuje, że chcemy pobrać tylko pierwszą kolumnę.
# DLACZEGO PARQUET ROBI TO BŁYSKAWICZNIE? Ponieważ Parquet zapisuje dane na dysku KOLUMNAMI (pionowo)!
# Wszystkie 100 000 liczb z "kolumna_0" leży na dysku obok siebie w jednym małym bloku na początku pliku.
# Python skacze od razu do tego bloku, wczytuje tylko 5% pliku, a pozostałych 19 kolumn (95% pliku) w ogóle
# nie dotyka!
# Parametr columns wybiera jedną kolumnę z danych kolumnowych. W odpowiednich warunkach pozwala ograniczyć
# odczytywane bajty.
# O dokładnym czasie decydują również kompresja, pamięć podręczna i biblioteka. Jeden pomiar jest tylko
# ilustracją.
df_parquet = pd.read_parquet("duza_tabela.parquet", columns=["kolumna_0"])

# Obliczamy czas trwania odczytu z pliku Parquet i zapisujemy go w zmiennej 'czas_parquet'.
# Odczytujemy stoper ponownie i odejmujemy zapamiętany start.
# Wynikiem jest liczba sekund, które upłynęły podczas wybranego fragmentu.
# Dokładny wynik będzie zależał od szybkości komputera i jego obciążenia.
czas_parquet = time.perf_counter() - start

# Wyświetlamy oba czasy z dokładnością do 4 miejsc po kropce (':.4f'), aby zobaczyć ogromną przewagę
# formatu kolumnowego w analityce danych.
# Litera f przed cudzysłowem tworzy f-string: tekst może zawierać aktualne wartości zmiennych.
# Elementy wpisane w nawiasy klamrowe {} są zastępowane wartościami lub wynikami wyrażeń.
# Jeśli wewnątrz klamer jest np. :.4f, liczba zostanie pokazana z czterema miejscami po kropce.
print(f"Wczytanie 1 kolumny z CSV:     {czas_csv:.4f} s")

# Litera f przed cudzysłowem tworzy f-string: tekst może zawierać aktualne wartości zmiennych.
# Elementy wpisane w nawiasy klamrowe {} są zastępowane wartościami lub wynikami wyrażeń.
# Jeśli wewnątrz klamer jest np. :.4f, liczba zostanie pokazana z czterema miejscami po kropce.
print(f"Wczytanie 1 kolumny z Parquet: {czas_parquet:.4f} s")
