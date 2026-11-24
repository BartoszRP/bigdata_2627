# Słowo kluczowe 'def' (od angielskiego define – zdefiniuj) informuje Pythona: "W tym miejscu tworzę nową,
# własną funkcję (podprogram)".
# 'przyznaj_znizke' to wymyślona przez nas nazwa funkcji. Zamiast spacji używamy znaku podkreślenia '_'
# (tzw. snake_case), ponieważ spacje w nazwach zmiennych i funkcji są w Pythonie zabronione!
# Nawias okrągły otwierający '(' rozpoczyna listę składników (parametrów wejściowych), których funkcja
# potrzebuje do pracy:
# 1. 'wiek: int' – nazwa pierwszego parametru to 'wiek'. Dwukropek ':' oraz słowo 'int' (od angielskiego
# integer – liczba całkowita) to podpowiedź typu (type hint), która mówi: "oczekujemy tutaj pełnej liczby
# bez ułamka, np. 12".
# Przecinek ',' oddziela pierwszy parametr od drugiego.
# 2. 'czy_student: bool' – nazwa drugiego parametru to 'czy_student'. Po dwukropku słowo 'bool' (od boolean
# – wartość logiczna) mówi: "oczekujemy tutaj wyłącznie odpowiedzi Prawda (True) albo Fałsz (False)".
# Nawias okrągły zamykający ')' kończy listę parametrów wejściowych.
# Strzałka '->' (złożona z myślnika '-' oraz znaku większości '>') wraz ze słowem 'int' informuje, że gdy
# funkcja zakończy pracę, zwróci wynik będący liczbą całkowitą (procent zniżki, np. 50).
# Dwukropek ':' na samym końcu linijki jest OBOWIĄZKOWY – otwiera on wnętrze (ciało) funkcji. Wszystkie
# kolejne linijki należące do tej funkcji muszą być odsunięte od lewej krawędzi o 4 spacje (tzw. wcięcie).
# Funkcję można porównać do kasjera: otrzymuje dwie informacje o osobie i na ich podstawie wybiera jedną
# zniżkę.
# Przykład wywołania: przyznaj_znizke(22, True). Liczba 22 trafia do zmiennej wiek, a True do czy_student.
# Adnotacje int i bool opisują spodziewane typy, ale Python sam nie odrzuci tekstu w argumentach. To trzeba
# sprawdzić osobno.
def przyznaj_znizke(wiek: int, czy_student: bool) -> int:

    # Wcięcie (4 spacje od lewej krawędzi) informuje Pythona, że ta linijka znajduje się wewnątrz funkcji
    # 'przyznaj_znizke'.
    # Potrójny cudzysłów '"""' na początku i na końcu tworzy tzw. docstring (komentarz dokumentacyjny).
    # Opisuje on w jednym zdaniu, co robi funkcja. Nie jest wykonywany jak zwykła instrukcja, ale Python
    # przechowuje go jako dokumentację funkcji.
    """Zwraca procent zniżki na bilet."""

    # Słowo kluczowe 'if' (jeżeli) rozpoczyna instrukcję warunkową, która pozwala programowi podjąć
    # decyzję.
    # 'wiek < 0' – znak mniejszości '<' sprawdza, czy liczba przekazana w parametrze 'wiek' jest mniejsza
    # od zera (czyli czy ktoś podał liczbę ujemną, np. -5).
    # Dwukropek ':' na końcu linii otwiera nowy blok kodu, który wykona się TYLKO WTEDY, gdy warunek 'wiek
    # < 0' okaże się prawdą.
    # Sprawdzenie danych jest na początku, zanim zaczniemy liczyć zniżkę. Dzięki temu błąd nie zostanie
    # pomylony ze zwykłym brakiem rabatu.
    # Dla wiek=0 warunek jest fałszywy, ponieważ zero nie jest mniejsze od zera. Dla wiek=-1 jest
    # prawdziwy.
    if wiek < 0:

        # Podwójne wcięcie (8 spacji od lewej krawędzi) oznacza, że ten rozkaz znajduje się wewnątrz
        # funkcji ORAZ wewnątrz warunku 'if'.
        # Słowo kluczowe 'raise' (podnieś/wywołaj) celowo przerywa działanie funkcji i uruchamia alarm o
        # błędzie (rzuca wyjątek).
        # 'ValueError' to wbudowana w Pythona nazwa błędu oznaczająca "Błąd Wartości" (typ danych się
        # zgadza, bo to liczba, ale jej wartość jest bezsensowna).
        # W nawiasie okrągłym '(' i ')' w cudzysłowie '"..."' wpisujemy komunikat tekstowy dla programisty
        # wyjaśniający przyczynę zatrzymania programu.
        raise ValueError("Wiek nie może być ujemny!")

    # Pojedyncze wcięcie (4 spacje) oznacza, że wyszliśmy z poprzedniego 'if'. Ten kod wykona się, jeśli
    # wiek był poprawny (większy lub równy zero).
    # Kolejna instrukcja 'if': sprawdzamy znakiem mniejszości '<', czy liczba w zmiennej 'wiek' jest
    # mniejsza niż 6 (czyli 0, 1, 2, 3, 4 lub 5 lat).
    # Przykłady wartości brzegowych: dla wieku 5 zwrócimy 100, ale dla wieku 6 przejdziemy do następnych
    # warunków.
    # Ważna jest kolejność warunków: po return 100 kolejne instrukcje funkcji już się nie wykonują.
    if wiek < 6:

        # Podwójne wcięcie (8 spacji). Słowo kluczowe 'return' (zwróć) natychmiast kończy działanie całej
        # funkcji
        # i wysyła liczbę całkowitą 100 (oznaczającą 100% zniżki) z powrotem w miejsce, w którym funkcja
        # została wywołana.
        return 100

    # Kolejna instrukcja 'if' sprawdzająca zniżkę studencką.
    # Słowo kluczowe 'and' (ORAZ) łączy dwa warunki i wymaga, aby OBA naraz były prawdziwe:
    # Warunek 1 (po lewej): 'czy_student' musi mieć wartość logiczną True (Prawda).
    # Warunek 2 (po prawej): 'wiek <= 26' – znak '<=' (mniejsze lub równe) sprawdza, czy wiek wynosi
    # maksymalnie 26 lat (wliczając w to dokładnie 26 lat).
    # Przeanalizujmy dwa wejścia: (22, True) spełnia oba warunki; (22, False) nie spełnia pierwszego.
    # Wiek 26 wciąż kwalifikuje się do rabatu, ponieważ operator <= zawiera wartość graniczną.
    if czy_student and wiek <= 26:

        # Jeśli osoba jest studentem ORAZ ma nie więcej niż 26 lat, funkcja kończy działanie słowem
        # 'return' i oddaje liczbę 50 (50% zniżki).
        # Zwracamy liczbę 50, którą odbierze miejsce wywołania funkcji.
        return 50

    # Kolejna instrukcja 'if' sprawdzająca zniżkę dla seniorów.
    # Znak '>=' oznacza "większe lub równe". Sprawdzamy, czy wartość w zmiennej 'wiek' wynosi 65 lub więcej
    # (np. 65, 66, 80).
    # Osoba w wieku 64 lat nie spełnia tego warunku, a osoba w wieku 65 lat już tak.
    # To sprawdzamy dopiero po regule studenckiej, więc w tym miejscu wiemy, że wcześniejsze warunki nie
    # zakończyły funkcji.
    if wiek >= 65:

        # Jeśli warunek jest spełniony, zwracamy słowem 'return' liczbę 30 (30% zniżki).
        # Zwracamy liczbę 30, którą odbierze miejsce wywołania funkcji.
        return 30

    # Jeśli ŻADEN z powyższych warunków 'if' nie był prawdziwy (np. 35-letnia osoba, która nie jest
    # studentem),
    # program dociera do ostatniej linijki funkcji i słowem 'return' zwraca liczbę 0 (0% zniżki – bilet
    # normalny).
    # Ten wynik oznacza bilet normalny, a nie błąd. Na przykład (35, False) nie spełnia żadnego warunku
    # rabatowego.
    # Python dotrze do tej linii wyłącznie wtedy, gdy żaden wcześniejszy return nie został wykonany.
    return 0

# Brak wcięcia (tekst zaczyna się od samej lewej krawędzi) oznacza, że definicja funkcji 'przyznaj_znizke'
# dobiegła końca!
# Wbudowana funkcja 'print(...)' służy do wyświetlania informacji na ekranie (w oknie terminala).
# Pierwszy element w nawiasie to napis w cudzysłowie '"Dziecko 4 lata:"'.
# Po przecinku ',' wywołujemy naszą funkcję 'przyznaj_znizke(4, False)', wkładając do jej nawiasu:
# - liczbę 4 (trafi na pierwsze miejsce, czyli do parametru 'wiek'),
# - po przecinku słowo kluczowe 'False' pisane wielką literą bez cudzysłowu (trafi na drugie miejsce, czyli
# do parametru 'czy_student').
# Najpierw wykonywane jest przyznaj_znizke(4, False), które zwraca 100. Dopiero później print wypisuje:
# Dziecko 4 lata: 100.
# To wyświetlenie jest pomocą przy obserwowaniu programu, ale nie sprawdza automatycznie oczekiwanego
# wyniku.
print("Dziecko 4 lata:", przyznaj_znizke(4, False))

# Słowo kluczowe 'assert' (upewnij się / potwierdź) to wbudowana w Pythona instrukcja do tworzenia
# automatycznych testów.
# Jak działa 'assert'? Oblicza wyrażenie logiczne po swojej prawej stronie:
# - Jeśli wyrażenie jest prawdziwe (True), Python przechodzi cicho do następnej linijki kodu.
# - Jeśli wyrażenie jest fałszywe (False), Python natychmiast zatrzymuje program i wyświetla na czerwono
# błąd 'AssertionError'!
# Wywołujemy funkcję 'przyznaj_znizke(4, False)' i używamy PODWÓJNEGO znaku równości '==', aby porównać jej
# wynik z liczbą 100.
# BARDZO WAŻNE: Pojedynczy znak '=' służy do przypisywania wartości do zmiennej, natomiast podwójny znak
# '==' to pytanie: "Czy lewa strona jest identyczna z prawą stroną?".
# Po przecinku ',' w cudzysłowie podajemy tekst komunikatu błędu, który wyświetli się na ekranie TYLKO
# WTEDY, gdy test nie przejdzie.
# Po lewej stronie == jest rzeczywisty wynik funkcji (100), po prawej oczekiwany wynik (100).
# Gdybyśmy przez pomyłkę zmienili w funkcji return 100 na return 90, ten test zakończyłby się
# AssertionError.
# Przy uruchomieniu Pythona w trybie optymalizacji -O zwykłe instrukcje assert mogą zostać pominięte; nie
# służą więc do walidacji danych produkcyjnych.
assert przyznaj_znizke(4, False) == 100, "Błąd: Dziecko powinno mieć 100%"

# Drugi test automatyczny: sprawdzamy przypadek 22-letniego studenta (wiek = 22, czy_student = True).
# Podwójnym znakiem równości '==' upewniamy się, że funkcja zwróci dokładnie liczbę 50.
assert przyznaj_znizke(22, True) == 50, "Błąd: Student do 26 lat ma 50%"

# Trzeci test automatyczny: sprawdzamy przypadek 30-letniego studenta (wiek = 30 przekracza limit 26 lat,
# mimo że czy_student = True).
# Upewniamy się operatorem '==', że funkcja zwróci 0 (brak zniżki).
# Ten test pilnuje, aby sam status studenta nie wystarczał do zniżki: ograniczenie wieku nadal musi być
# spełnione.
assert przyznaj_znizke(30, True) == 0, "Błąd: Student powyżej 26 lat nie ma zniżki"

# Czwarty test automatyczny: sprawdzamy przypadek 70-letniego seniora niebędącego studentem (wiek = 70,
# czy_student = False).
# Upewniamy się operatorem '==', że funkcja zwróci dokładnie 30.
assert przyznaj_znizke(70, False) == 30, "Błąd: Senior powinien mieć 30%"

# Jeśli wszystkie cztery powyższe linijki 'assert' okazały się prawdziwe i program nie zatrzymał się po
# drodze,
# funkcja 'print(...)' wyświetli w terminalu potwierdzenie sukcesu.
# Ten napis pojawi się dopiero po wszystkich czterech udanych asercjach. Jeśli któraś przerwie działanie,
# program tutaj nie dotrze.
print("Wszystkie testy assert przeszły pomyślnie!")

