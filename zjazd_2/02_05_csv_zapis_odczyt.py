# Słowo kluczowe 'import' wczytuje do naszego programu gotowy moduł (zestaw narzędzi) o nazwie 'csv'.
# Moduł 'csv' (Comma-Separated Values – wartości rozdzielane przecinkami) jest wbudowany w Pythona i służy
# do obsługi prostych plików tabelarycznych.
import csv

# Tworzymy zmienną o nazwie 'zamowienia'. Pojedynczy znak równości '=' przypisuje do niej dane znajdujące
# się po prawej stronie.
# Nawias kwadratowy otwierający '[' rozpoczyna tworzenie LISTY (uporządkowanego zbioru elementów).
# Każdy słownik opisuje jedno zamówienie: id to identyfikator, klient to nazwa, kwota to wartość.
# Lista zawiera dwa wiersze danych. Pierwszy ma id=101 i kwotę 250.50, a drugi id=102 i kwotę 99.00.
zamowienia = [

    # Nawias klamrowy '{' tworzy SŁOWNIK (zbiór par Klucz: Wartość, który idealnie reprezentuje jeden
    # wiersz w tabeli).
    # '"id": 101' – w cudzysłowie podajemy nazwę kolumny ("id"), po dwukropku ':' podajemy jej wartość
    # (liczbę całkowitą 101).
    # Przecinek ',' oddziela pierwszą kolumnę od drugiej.
    # '"klient": "Anna Nowak"' – druga kolumna to "klient", a jej wartością jest tekst w cudzysłowie ("Anna
    # Nowak").
    # '"kwota": 250.50' – trzecia kolumna to "kwota", a jej wartością jest liczba z ułamkiem 250.50 (w
    # Pythonie grosze oddzielamy KROPKĄ '.', nigdy przecinkiem!).
    # Nawias klamrowy zamykający '}' kończy pierwszy wiersz tabeli, a przecinek ',' po nim pozwala dodać
    # kolejny wiersz poniżej.
    {"id": 101, "klient": "Anna Nowak", "kwota": 250.50},

    # Drugi słownik '{}' reprezentuje drugi wiersz naszej tabeli z zamówieniem Piotra Kowalskiego.
    # Rozpoczynamy zapis listy lub słownika z danymi.
    # Po przecinkach następują kolejne elementy, a odpowiednie nawiasy zamykają strukturę.
    {"id": 102, "klient": "Piotr Kowalski", "kwota": 99.00},

# Nawias kwadratowy zamykający ']' kończy całą listę 'zamowienia'.
]

# Słowo kluczowe 'with' (z/wraz z) uruchamia tzw. menedżer kontekstu. Gwarantuje on, że plik na dysku
# zostanie automatycznie zapisany i zamknięty, nawet gdyby w kodzie wystąpił błąd!
# Funkcja 'open(...)' otwiera (lub tworzy) plik na dysku komputera. W jej nawiasie podajemy 4 argumenty
# oddzielone przecinkami:
# 1. '"zamowienia.csv"' – nazwa pliku w cudzysłowie, który pojawi się w naszym folderze.
# 2. 'mode="w"' – tryb pracy pliku; litera "w" (od angielskiego write – pisz) oznacza: "Stwórz nowy plik do
# zapisu, a jeśli już taki istnieje – wykasuj jego starą zawartość".
# 3. 'newline=""' – specjalny parametr wymagany przez moduł 'csv' na systemie Windows. Pusty cudzysłów ""
# zapobiega wstawianiu przez Windows dodatkowych, pustych linijek między wierszami tabeli.
# 4. 'encoding="utf-8"' – ustawia międzynarodowe kodowanie znaków UTF-8, dzięki czemu polskie litery (ą, ć,
# ę, ł, ń, ó, ś, ź, ż) zapiszą się poprawnie, zamiast zmienić się w "krzaczki".
# Słowo 'as plik:' przypisuje otwarty plik do zmiennej roboczej o nazwie 'plik', a dwukropek ':' otwiera
# wcięty blok kodu (4 spacje).
# Tryb w tworzy plik lub nadpisuje jego dotychczasową zawartość. Kodowanie utf-8 pozwala zapisać polskie
# litery.
# Argument newline="" jest zalecany dla modułu csv, aby biblioteka poprawnie zarządzała końcami wierszy.
# Instrukcja with zarządza otwartym plikiem i automatycznie go zamyka po opuszczeniu bloku, także wtedy,
# gdy pojawi się wyjątek.
with open("zamowienia.csv", mode="w", newline="", encoding="utf-8") as plik:

    # Wewnątrz wcięcia tworzymy zmienną 'pola'. Przypisujemy do niej ('=') listę '[]' zawierającą trzy
    # napisy w cudzysłowach rozdzielone przecinkami.
    # Są to dokładne nazwy kluczy z naszych słowników wyżej – posłużą jako tytuły kolumn w pierwszym
    # wierszu pliku CSV.
    pola = ["id", "klient", "kwota"]

    # Tworzymy zmienną 'writer' (pisarz). Odwołujemy się do modułu 'csv', stawiamy kropkę '.' (wejdź do
    # środka modułu) i wybieramy narzędzie 'DictWriter' (pisarz słowników).
    # W nawiasie przekazujemy mu otwarty 'plik' oraz po przecinku parametr 'fieldnames=pola', który mówi
    # pisarzowi, w jakiej kolejności ma układać kolumny.
    # DictWriter zapisuje słowniki jako wiersze; fieldnames=pola określa kolejność kolumn w pliku.
    # Wynikowa pierwsza linia po writeheader to id,klient,kwota.
    writer = csv.DictWriter(plik, fieldnames=pola)

    # Na obiekcie 'writer' po kropce wywołujemy metodę '.writeheader()' (zapisz nagłówek).
    # Nawiasy '()' są puste, bo metoda wie już z 'fieldnames', jak nazywają się kolumny. Wpisuje do pliku
    # pierwszą linijkę: id,klient,kwota.
    writer.writeheader()

    # Wywołujemy metodę '.writerows(zamowienia)' (zapisz wiersze).
    # Przekazujemy jej w nawiasie całą naszą listę słowników 'zamowienia', a Python automatycznie zamienia
    # każdy słownik na linijkę tekstu z przecinkami: 101,Anna Nowak,250.5.
    # Zapisujemy oba rekordy: każdy trafi do osobnego wiersza, a wartości będą oddzielone przecinkami.
    # Podczas zapisu liczby zostaną zapisane jako tekst; CSV nie przechowuje informacji, że kwota ma być
    # typem float.
    writer.writerows(zamowienia)

# Brak wcięcia oznacza, że poprzedni blok 'with' się zakończył i plik został bezpiecznie zamknięty.
# Ponownie używamy 'with open(...)', aby otworzyć ten sam plik "zamowienia.csv", ale tym razem z parametrem
# 'mode="r"' (od angielskiego read – czytaj).
# W trybie '"r"' nie możemy nic zmienić w pliku – możemy tylko czytać jego zawartość. Pamiętamy o
# 'encoding="utf-8"' dla polskich liter.
# Instrukcja with zarządza otwartym plikiem i automatycznie go zamyka po opuszczeniu bloku, także wtedy,
# gdy pojawi się wyjątek.
with open("zamowienia.csv", mode="r", encoding="utf-8") as plik:

    # Tworzymy zmienną 'reader' (czytnik) za pomocą narzędzia 'csv.DictReader(plik)'.
    # 'DictReader' automatycznie czyta pierwszą linijkę pliku ("id,klient,kwota") i zapamiętuje ją jako
    # nazwy kluczy, a każdy kolejny wiersz zamienia w słownik!
    # Pierwszy wiersz pliku jest nagłówkiem, więc kolejne rekordy będą słownikami z kluczami id, klient,
    # kwota.
    # W odczytanym wierszu wartość wiersz["kwota"] jest napisem, nawet jeśli wygląda jak liczba.
    reader = csv.DictReader(plik)

    # Pętla 'for' przechodzi kolejno przez każdy wiersz odczytany przez 'reader'.
    # W każdym obrocie pętli aktualny wiersz (jako słownik) trafia do zmiennej 'wiersz'. Dwukropek ':'
    # otwiera blok pętli (podwójne wcięcie – 8 spacji).
    for wiersz in reader:

        # BARDZO WAŻNA PUŁAPKA: Plik CSV to zwykły plik tekstowy – nie rozróżnia liczb od tekstu! Po
        # wczytaniu wszystkie wartości w słowniku 'wiersz' są napisami (str), np. "250.5".
        # Aby pomnożyć kwotę przez podatek VAT, musimy najpierw wyciągnąć napis ze słownika za pomocą
        # nawiasów kwadratowych: 'wiersz["kwota"]'.
        # Następnie wkładamy ten napis do nawiasu funkcji 'float(...)', która zamienia tekst "250.5" na
        # prawdziwą liczbę ułamkową 250.5, i zapisujemy ją w zmiennej 'kwota'.
        # Na przykład napis "250.5" zostanie zamieniony na liczbę 250.5, z którą można wykonać mnożenie.
        # Jeżeli w pliku znajdzie się np. "brak", float(...) zgłosi ValueError i trzeba świadomie obsłużyć
        # takie dane.
        kwota = float(wiersz["kwota"])

        # Funkcja 'print(...)' wyświetla wynik na ekranie. Litera 'f' przed cudzysłowem tworzy tzw.
        # f-string (formatowany napis), w którym nawiasy klamrowe '{}' pozwalają wstawiać kod Pythona w
        # środek zdania.
        # W pierwszej klamrze '{wiersz['klient']}' wyciągamy ze słownika imię i nazwisko (używamy
        # pojedynczych apostrofów 'klient', aby nie gryzły się z głównym podwójnym cudzysłowem ").
        # W drugiej klamrze '{kwota * 1.23:.2f}' mnożymy gwiazdką '*' liczbę 'kwota' przez 1.23 (dodajemy
        # 23% VAT).
        # Dwukropek i zapis ':.2f' na końcu klamry mówi Pythonowi: "wyświetl obliczoną liczbę z
        # dokładnością do 2 miejsc po kropce (np. 308.12)".
        print(f"Klient: {wiersz['klient']}, Kwota z VAT: {kwota * 1.23:.2f} zł")
