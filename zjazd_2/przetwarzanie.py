# Moduł csv znajduje się w standardowej bibliotece Pythona.
# Nie trzeba go osobno instalować: jest dostępny razem z Pythonem.
# Pozwala czytać pliki CSV, czyli proste tabele zapisane jako tekst.
# Nasz plik zawiera trzy kolumny: produkt, ilosc oraz cena_zl.
# Można go sobie wyobrazić jako arkusz z listą zakupów.
# Dzięki temu importowi nie musimy samodzielnie dzielić tekstu po przecinkach.
import csv

# Moduł pathlib również jest częścią standardowej biblioteki Pythona.
# Importujemy z niego klasę Path, która reprezentuje ścieżkę do pliku lub folderu.
# Przykładowo Path("zakupy.csv") oznacza plik o nazwie zakupy.csv.
# Operator / dla obiektów Path służy do łączenia elementów ścieżki,
# a nie do wykonywania dzielenia matematycznego.
# Dzięki Path program może działać zarówno na Windows, jak i na innych systemach.
from pathlib import Path


# Słowo def rozpoczyna definicję naszej własnej funkcji.
# Jej nazwa policz_wartosc mówi, jaki problem ma ona rozwiązać:
# obliczyć, ile trzeba zapłacić za kilka sztuk tego samego produktu.
# W nawiasie są dwa parametry, czyli dane, które dostarczamy funkcji:
# - ilosc: ile sztuk produktu kupiono,
# - cena_zl: ile złotych kosztuje JEDNA sztuka.
# Zapis : int informuje, że spodziewamy się liczb całkowitych.
# Zapis -> int informuje, że funkcja ma zwracać liczbę całkowitą.
# To wskazówki dotyczące typów, a nie automatyczne sprawdzanie danych.
# Dwukropek na końcu otwiera blok funkcji; jej wnętrze jest wcięte o 4 spacje.
def policz_wartosc(ilosc: int, cena_zl: int) -> int:
    # Najpierw sprawdzamy, czy przekazane liczby nie są ujemne.
    # ilosc < 0 oznacza pytanie: "Czy kupiono mniej niż zero sztuk?".
    # cena_zl < 0 oznacza pytanie: "Czy pojedynczy produkt ma ujemną cenę?".
    # Operator or oznacza "LUB": wystarczy JEDEN prawdziwy warunek.
    # Przykład poprawnych danych: ilosc=2, cena_zl=5 — oba warunki są fałszywe.
    # Przykład błędnych danych: ilosc=-1, cena_zl=5 — pierwszy warunek jest prawdziwy.
    # Gdy warunek if jest fałszywy, Python pomija wcięty pod nim kod.
    if ilosc < 0 or cena_zl < 0:
        # Ten fragment zostanie wykonany tylko dla niepoprawnych danych.
        # raise oznacza "zgłoś wyjątek", czyli poinformuj o błędzie.
        # ValueError informuje, że podana wartość jest niedopuszczalna.
        # Tekst w nawiasie opisuje przyczynę problemu.
        # Po raise funkcja NIE przechodzi dalej do mnożenia.
        # W osobnym pliku testów sprawdzimy, czy taki wyjątek rzeczywiście powstaje.
        raise ValueError("Ilość i cena nie mogą być ujemne")

    # Jeżeli dane są poprawne, obliczamy wartość całego zakupu.
    # Znak * to operator mnożenia.
    # Przykład: ilosc=2 i cena_zl=5 daje 2 * 5 = 10 zł.
    # Przykład: ilosc=3 i cena_zl=4 daje 3 * 4 = 12 zł.
    # return przekazuje wynik do miejsca wywołania funkcji i kończy jej działanie.
    # To ważna różnica względem print(): return ZWRACA wartość,
    # a print() jedynie WYŚWIETLA napis lub liczbę na ekranie.
    return ilosc * cena_zl


# Definiujemy drugą funkcję: odczyta CSV i zapisze wyliczone dane do Parquet.
# Parametr plik_csv określa, skąd pobrać dane wejściowe.
# Parametr plik_parquet określa, gdzie zapisać dane wynikowe.
# Dzięki parametrom test może użyć innej lokalizacji pliku wyjściowego
# niż osoba uruchamiająca zwykły program — bez przerabiania funkcji.
# Funkcja nie ma instrukcji return: jej głównym efektem jest utworzenie pliku.
def csv_na_parquet(plik_csv, plik_parquet):
    # pyarrow jest biblioteką zewnętrzną, więc trzeba ją wcześniej zainstalować.
    # "as pa" nadaje jej krótki pseudonim: dalej używamy pa zamiast pyarrow.
    # To trochę jak zapisanie długiej nazwy firmy pod krótszym skrótem.
    # Import jest tutaj wewnątrz funkcji; do testowania samego mnożenia
    # biblioteka pyarrow nie jest potrzebna.
    import pyarrow as pa

    # pyarrow.parquet to część biblioteki odpowiedzialna za format Parquet.
    # "as pq" pozwala dalej pisać pq.read_table() i pq.write_table().
    # Parquet jest formatem binarnym, przystosowanym do przechowywania
    # i odczytywania danych tabelarycznych w układzie kolumnowym.
    import pyarrow.parquet as pq

    # Tworzymy pustą listę o nazwie wyniki.
    # Lista jest jak pusty koszyk: będziemy dokładać do niej kolejne rekordy.
    # Po przetworzeniu dwóch wierszy CSV będą w niej dwa słowniki.
    wyniki = []

    # Funkcja open() otwiera plik określony w plik_csv do odczytu.
    # Nie wpisujemy trybu "w", więc nie nadpisujemy oryginalnego pliku.
    # encoding="utf-8" określa sposób odczytu znaków (m.in. polskich liter).
    # newline="" pozwala modułowi csv poprawnie obsługiwać końce wierszy.
    # "as plik" nadaje otwartemu plikowi krótką nazwę, którą wykorzystamy niżej.
    # Konstrukcja with zamknie plik automatycznie także w razie błędu.
    # Dwukropek oznacza początek wciętego bloku, w którym plik jest otwarty.
    with open(plik_csv, encoding="utf-8", newline="") as plik:
        # csv.DictReader(plik) odczytuje nagłówek CSV jako nazwy kolumn.
        # Każdy kolejny wiersz przedstawia jako słownik: nazwa kolumny -> tekst.
        # Pierwszy wiersz stanie się np.:
        # {"produkt": "chleb", "ilosc": "2", "cena_zl": "5"}.
        # Słowo for oznacza: "dla każdego wiersza, wykonaj wcięty kod".
        # Najpierw zmienna wiersz oznacza chleb, potem mleko.
        # Nie musimy wiedzieć wcześniej, ile rekordów znajduje się w pliku.
        for wiersz in csv.DictReader(plik):
            # Zapis wiersz["ilosc"] pobiera tekst spod klucza "ilosc".
            # Dla chleba jest to napis "2", a nie jeszcze liczba 2.
            # Funkcja int() zamienia taki napis na liczbę całkowitą.
            # Po przypisaniu ilość można już pomnożyć przez cenę.
            # Jeżeli w CSV pojawi się np. "dwie", int() zgłosi ValueError.
            ilosc = int(wiersz["ilosc"])

            # Odczytujemy tekst z kolumny "cena_zl" i również zamieniamy go na int.
            # Dla chleba otrzymamy liczbę 5, a dla mleka liczbę 4.
            # Wynik przypisujemy do zmiennej cena, dostępnej w tej iteracji pętli.
            # Przykład: przy pierwszym wierszu mamy już ilosc=2 oraz cena=5.
            cena = int(wiersz["cena_zl"])

            # Tworzymy słownik z wynikiem dla bieżącego produktu.
            # Nawiasy klamrowe { } oznaczają słownik w Pythonie.
            # "produkt" i "wartosc_zl" będą nazwami kolumn w końcowym Parquet.
            # Wartość wiersz["produkt"] to nazwa, np. "chleb".
            # Funkcja policz_wartosc(ilosc, cena) sprawdzi, czy liczby są poprawne,
            # a potem obliczy np. 2 * 5 = 10.
            # Metoda append() dopisuje gotowy słownik NA KONIEC listy wyniki.
            # Po pierwszej iteracji lista zawiera rekord chleba o wartości 10.
            # Po drugiej iteracji zawiera także mleko o wartości 12.
            wyniki.append({
                "produkt": wiersz["produkt"],
                "wartosc_zl": policz_wartosc(ilosc, cena),
            })

    # Jesteśmy już poza blokiem with, dlatego plik CSV został zamknięty.
    # pa.Table.from_pylist() przyjmuje listę słowników i tworzy tabelę Arrow.
    # Biblioteka rozpoznaje klucze słowników jako nazwy kolumn.
    # Dla naszego przykładu tabela ma dwie kolumny: produkt i wartosc_zl.
    # W kolumnie produkt znajdziemy "chleb" i "mleko".
    # W kolumnie wartosc_zl znajdziemy liczby 10 i 12.
    # To jeszcze nie jest zapis na dysku — tabela powstaje w pamięci programu.
    tabela = pa.Table.from_pylist(wyniki)

    # pq.write_table() zapisuje tabelę do pliku Parquet.
    # Pierwszy argument tabela to dane, które chcemy zapisać.
    # Drugi argument plik_parquet to ścieżka docelowego pliku.
    # Po wykonaniu tej instrukcji plik powinien istnieć na dysku.
    # Parquet nie jest zwykłym tekstem; do sprawdzenia jego zawartości
    # trzeba użyć odpowiedniego czytnika, np. pq.read_table() w teście.
    pq.write_table(tabela, plik_parquet)


# Python nadaje specjalnej zmiennej __name__ wartość "__main__",
# gdy uruchamiamy plik bezpośrednio: python przetwarzanie.py.
# Natomiast kiedy test robi import z tego pliku, __name__ ma inną wartość.
# Dlatego poniższy kod wykona się przy samodzielnym starcie programu,
# ale NIE uruchomi zapisu Parquet podczas samego importowania funkcji do testów.
# Operator == sprawdza równość; nie należy go mylić z przypisaniem =.
if __name__ == "__main__":
    # __file__ oznacza ścieżkę do bieżącego pliku przetwarzanie.py.
    # Path(__file__) zamienia ją na obiekt reprezentujący ścieżkę.
    # Właściwość .parent wskazuje folder, w którym leży ten plik.
    # Dzięki temu nie musimy uruchamiać programu z konkretnego katalogu.
    folder = Path(__file__).parent

    # Wywołujemy naszą funkcję, przekazując dwie ścieżki.
    # folder / "zakupy.csv" oznacza źródłowy plik z zakupami.
    # folder / "wynik.parquet" oznacza nowy plik, który chcemy otrzymać.
    # Obie ścieżki wskazują pliki w tym samym folderze co skrypt.
    # Python najpierw oblicza argumenty, a potem wykonuje funkcję.
    csv_na_parquet(folder / "zakupy.csv", folder / "wynik.parquet")

    # print() wyświetla wiadomość w terminalu, ale niczego nie zapisuje do Parquet.
    # Ten napis pojawi się dopiero po zakończeniu csv_na_parquet() bez wyjątku.
    # Jeśli zapis się nie powiedzie, Python przerwie wykonanie wcześniej.
    print("Zapisano plik wynik.parquet")

