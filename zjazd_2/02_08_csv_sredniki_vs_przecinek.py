# Wczytujemy wbudowany moduł 'csv' do obsługi plików tabelarycznych.
# CSV: separator średnik i przecinek dziesiętny
# Wczytujemy wbudowany moduł csv do pracy z plikami tabelarycznymi.
# Parser csv rozumie separatory i cytowane pola, czego nie zapewnia zwykłe split(",").
import csv

# Tworzymy zmienną tekstową 'dane_z_excela', która dokładnie odwzorowuje to, jak polska wersja programu
# Microsoft Excel zapisuje pliki CSV.
# W języku angielskim ułamki pisze się z kropką (5500.50), więc kolumny można bezpiecznie rozdzielać
# przecinkiem (,).
# W Polsce ułamki piszemy z przecinkiem (5500,50), dlatego polski Excel do rozdzielania kolumn używa
# ŚREDNIKA (;)!
# Znaki '\n' (ukośnik wsteczny i litera n – od newline) wewnątrz napisu oznaczają skok do nowej linijki
# (tak jakby ktoś wcisnął klawisz Enter).
# Znaki \n oznaczają koniec wiersza w tekście. Pierwszy wiersz imie;pensja;dzial zawiera nazwy kolumn.
# Wartość 5500,50 używa polskiego przecinka dziesiętnego; Python oczekuje kropki przy float("5500.50").
dane_z_excela = "imie;pensja;dzial\nAnna;5500,50;IT\nMarek;4200,00;HR"

# Otwieramy plik "polski_excel.csv" w trybie zapisu ('"w"') z polskim kodowaniem ('encoding="utf-8"') i
# nazywamy go roboczo 'f' (od file – plik).
# Instrukcja with open() otwiera plik i nadaje nam dostęp do niego przez zmienną.
# Tryb w oznacza zapis: jeśli plik już istnieje, jego zawartość zostanie nadpisana.
# Po wyjściu z bloku with plik zostanie automatycznie zamknięty.
# Parametr encoding="utf-8" pozwala poprawnie zapisać polskie znaki w plikach tekstowych.
# Instrukcja with zarządza otwartym plikiem i automatycznie go zamyka po opuszczeniu bloku, także wtedy,
# gdy pojawi się wyjątek.
with open("polski_excel.csv", "w", encoding="utf-8") as f:

    # Metoda 'f.write(dane_z_excela)' zapisuje nasz surowy napis prosto na dysk twardy.
    # Metoda write() zapisuje podany tekst lub dane do otwartego pliku.
    # Jeżeli plik otwarto w trybie w, jego poprzednia zawartość została nadpisana.
    # Zapisany plik będzie można później odczytać w kolejnych krokach.
    f.write(dane_z_excela)

# Otwieramy plik "polski_excel.csv" w trybie do odczytu ('"r"').
# Instrukcja with open() otwiera plik i nadaje nam dostęp do niego przez zmienną.
# Domyślnie lub w trybie r otwieramy plik do odczytu.
# Po wyjściu z bloku with plik zostanie automatycznie zamknięty.
# Parametr encoding="utf-8" pozwala poprawnie zapisać polskie znaki w plikach tekstowych.
# Instrukcja with zarządza otwartym plikiem i automatycznie go zamyka po opuszczeniu bloku, także wtedy,
# gdy pojawi się wyjątek.
with open("polski_excel.csv", "r", encoding="utf-8") as f:

    # Tworzymy czytnik 'csv.DictReader(f)' BEZ żadnych dodatkowych parametrów.
    # Domyślnie 'DictReader' szuka amerykańskich przecinków ',' jako granic między kolumnami!
    # Bez delimiter=";" parser zakłada przecinek. Ponieważ nagłówek ma średniki, pola nie zostaną
    # prawidłowo rozdzielone.
    # W tym miejscu celowo pokazujemy błędną interpretację danych, a nie błąd samej biblioteki.
    reader = csv.DictReader(f)

    # Funkcja 'list(reader)' wyciąga wszystkie wiersze z czytnika do listy, a 'print(...)' wypisuje je na
    # ekranie.
    # Co zobaczymy w terminalu? Bałagan! Ponieważ w pierwszej linii ("imie;pensja;dzial") nie było żadnego
    # przecinka, Python uznał, że tabela ma tylko JEDNĄ kolumnę!
    # Z kolei w wierszu z danymi zobaczył przecinek w liczbie "5500,50" i pociął kwotę pensji na dwie
    # osobne kolumny w zupełnie złym miejscu!
    print("Błędny odczyt:", list(reader))

# Ponownie otwieramy ten sam plik "polski_excel.csv" w trybie odczytu ('"r"').
# Instrukcja with open() otwiera plik i nadaje nam dostęp do niego przez zmienną.
# Domyślnie lub w trybie r otwieramy plik do odczytu.
# Po wyjściu z bloku with plik zostanie automatycznie zamknięty.
# Parametr encoding="utf-8" pozwala poprawnie zapisać polskie znaki w plikach tekstowych.
# Instrukcja with zarządza otwartym plikiem i automatycznie go zamyka po opuszczeniu bloku, także wtedy,
# gdy pojawi się wyjątek.
with open("polski_excel.csv", "r", encoding="utf-8") as f:

    # NAPRAWA NR 1: Do 'csv.DictReader' przekazujemy po przecinku parametr 'delimiter=";"' (separator =
    # średnik).
    # Teraz czytnik wie, że kolumny oddziela znak średnika ';', więc poprawnie tworzy klucze "imie",
    # "pensja" oraz "dzial".
    # Informujemy parser, że pomiędzy imie, pensja i dzial stoi średnik. Teraz nazwy kolumn będą odczytane
    # oddzielnie.
    reader = csv.DictReader(f, delimiter=";")

    # Przechodzimy pętlą 'for' przez każdy poprawnie odczytany wiersz (słownik).
    # Pętla for wykonuje ten sam blok kodu dla kolejnych elementów kolekcji.
    # Każdy element z reader zostanie po kolei zapisany do zmiennej wiersz.
    # Wcięte instrukcje wykonają się dla każdego elementu.
    for wiersz in reader:

        # NAPRAWA NR 2: Wyciągamy tekst pensji ze słownika ('wiersz["pensja"]'), który wygląda tak:
        # "5500,50".
        # Python nie potrafi zamienić napisu z przecinkiem na liczbę – potrzebuje kropki!
        # Dlatego po kropce wywołujemy metodę '.replace(",", ".")', która zamienia przecinek "," na kropkę
        # ".", dając napis "5500.50".
        # Dopiero taki napis wkładamy do funkcji 'float(...)', która zamienia go na prawdziwą liczbę
        # ułamkową i zapisuje w zmiennej 'pensja_float'.
        # Dla Anny odczytamy napis "5500,50"; replace zamieni przecinek na kropkę i dopiero float utworzy
        # liczbę 5500.5.
        # Nie warto wykonywać takiej zamiany w ciemno dla formatów z separatorami tysięcy. Tutaj znamy
        # prosty format danych.
        pensja_float = float(wiersz["pensja"].replace(",", "."))

        # Wypisujemy w f-stringu imię pracownika ('wiersz['imie']') oraz jego oczyszczoną pensję
        # ('pensja_float').
        # Litera f przed cudzysłowem tworzy f-string: tekst może zawierać aktualne wartości zmiennych.
        # Elementy wpisane w nawiasy klamrowe {} są zastępowane wartościami lub wynikami wyrażeń.
        # Jeśli wewnątrz klamer jest np. :.4f, liczba zostanie pokazana z czterema miejscami po kropce.
        print(f"Poprawny odczyt -> {wiersz['imie']}: {pensja_float} zł")
