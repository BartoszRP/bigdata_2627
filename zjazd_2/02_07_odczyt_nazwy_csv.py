# Importujemy wbudowany moduł csv.
# Moduł ten umożliwia odczytywanie i zapisywanie plików CSV.
# Pliki CSV przechowują dane w postaci wierszy i kolumn.
# Poszczególne wartości są zazwyczaj oddzielone przecinkami.
import csv


# Funkcja open() otwiera plik, z którego chcemy odczytać dane.
#
# "produkty.csv" — nazwa pliku, który chcemy otworzyć.
# Python będzie szukał go w aktualnym katalogu roboczym.
#
# "r" — oznacza tryb odczytu (read).
# Odczytujemy zawartość pliku, nie zmieniając zapisanych danych.
#
# encoding="utf-8" — określa kodowanie znaków.
# Dzięki temu możemy poprawnie odczytywać np. polskie litery.
#
# with — zapewnia automatyczne zamknięcie pliku
# po zakończeniu wykonywania instrukcji wewnątrz tego bloku.
#
# as plik — nadaje otwartemu plikowi nazwę "plik".
# Pod tą nazwą będziemy odwoływać się do niego w programie.
#
# WAŻNE — CO JEŚLI PLIK JEST W INNYM KATALOGU?
#
# Zamiast "produkty.csv" możemy podać inną ścieżkę.
#
# Jeśli plik znajduje się w podfolderze "dane"
# aktualnego katalogu roboczego, wpisujemy:
#
# open("dane/produkty.csv", "r", encoding="utf-8")
#
# Jeśli plik znajduje się o jeden katalog wyżej:
#
# open("../produkty.csv", "r", encoding="utf-8")
#
# Jeśli chcemy podać pełną ścieżkę w systemie Windows:
#
# open(r"C:\Users\Student\Documents\produkty.csv", "r", encoding="utf-8")
#
# Litera r przed ścieżką Windows sprawia, że znaki "\"
# są traktowane dosłownie, a nie jako znaki specjalne.
#
# W każdym z tych przypadków zmieniamy tylko ścieżkę
# w funkcji open(). Pozostały kod pozostaje bez zmian.

with open("produkty.csv", "r", encoding="utf-8") as plik:

    # csv.DictReader() służy do odczytywania plików CSV.
    #
    # Odczytuje kolejne wiersze w postaci słowników.
    #
    # Pierwszy wiersz pliku CSV powinien zawierać nazwy kolumn,
    # np. nazwa,cena,kategoria.
    #
    # Nazwy kolumn stają się kluczami słownika.
    #
    # Przykładowy wiersz pliku:
    # Myszka,49.99,Akcesoria
    #
    # Będzie reprezentowany w Pythonie jako słownik:
    #
    # {
    #     "nazwa": "Myszka",
    #     "cena": "49.99",
    #     "kategoria": "Akcesoria"
    # }
    #
    # Zmienna produkty przechowuje obiekt DictReader,
    # który pozwala przechodzić przez kolejne wiersze pliku.
    produkty = csv.DictReader(plik)

    # Pętla for przechodzi kolejno przez wszystkie wiersze CSV.
    #
    # Zmienna produkty zawiera obiekt umożliwiający
    # odczyt kolejnych wierszy.
    #
    # Zmienna produkt oznacza pojedynczy wiersz,
    # reprezentowany jako słownik.
    #
    # Przy każdym wykonaniu pętli zmienna produkt
    # będzie zawierała dane następnego produktu.
    #
    # Pętla zakończy się po odczytaniu ostatniego wiersza.
    for produkt in produkty:

        # produkt["nazwa"] pobiera ze słownika wartość,
        # która znajduje się pod kluczem "nazwa".
        #
        # Przykładowo:
        #
        # Jeśli produkt = {"nazwa": "Myszka", "cena": "49.99"},
        # to produkt["nazwa"] zwróci tekst "Myszka".
        #
        # Funkcja print() wyświetla pobraną nazwę na ekranie.
        #
        # Każde wywołanie print() domyślnie przechodzi
        # do nowej linii.
        #
        # Dzięki temu nazwy produktów pojawią się
        # jedna pod drugą.
        print(produkt["nazwa"])