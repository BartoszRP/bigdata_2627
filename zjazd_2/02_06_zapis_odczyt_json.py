# Słowo kluczowe 'import' wczytuje wbudowany w Pythona moduł 'json'.
# JSON (JavaScript Object Notation) to standardowy format wymiany danych w sieci, który wygląda niemal
# identycznie jak słowniki i listy w Pythonie.
import json

# Tworzymy zmienną 'profil_uzytkownika' i przypisujemy do niej ('=') słownik otwarty nawiasem klamrowym
# '{'.
# Rozpoczynamy słownik przechowujący profil użytkownika.
# Słownik Python ma zapis {klucz: wartość}; kluczem jest nazwa pola, np. login.
# Zapisane tutaj informacje wyślemy później do pliku JSON.
# To słownik Pythona: ma klucze id, login, aktywny i role. Różne pola przechowują różne typy wartości.
# W JSON obiekt będzie zapisany podobnie, ale prawdziwa wartość logiczna przyjmie zapis true małymi
# literami.
profil_uzytkownika = {

    # Klucz '"id"' (w cudzysłowie) przechowuje po dwukropku ':' liczbę całkowitą 1 (typ int). Przecinek ','
    # oddziela kolejne pole.
    # Wprowadzamy jedną wartość do bieżącego rekordu.
    # Napis przed dwukropkiem jest nazwą pola, a po dwukropku leży jego wartość.
    # Po odczytaniu danych z CSV wartości pól początkowo otrzymamy jako tekst.
    "id": 1,

    # Klucz '"login"' przechowuje po dwukropku tekst '"janek99"' (typ str).
    # Dodajemy kolejną informację do profilu użytkownika.
    # Napis jest typem str, True/False to bool, a elementy w [] tworzą listę.
    # JSON zachowa rozróżnienie tych rodzajów danych.
    "login": "janek99",

    # Klucz '"aktywny"' przechowuje wartość logiczną 'True' (Prawda – typ bool). Zwróć uwagę, że True
    # piszemy bez cudzysłowu i wielką literą!
    # Dodajemy kolejną informację do profilu użytkownika.
    # Napis jest typem str, True/False to bool, a elementy w [] tworzą listę.
    # JSON zachowa rozróżnienie tych rodzajów danych.
    "aktywny": True,

    # Klucz '"role"' przechowuje po dwukropku całą LISTĘ '["uczen", "admin"]' (nawiasy kwadratowe '[]'
    # wewnątrz słownika '{}').
    # Taka konstrukcja (lista wewnątrz rekordu) nazywa się danymi zagnieżdżonymi – w CSV jest niemal
    # niemożliwa do czystego zapisu, a w JSON jest zupełnie naturalna!
    "role": ["uczen", "admin"],

# Zamykamy słownik nawiasem klamrowym '}'.
}

# Otwieramy (tworzymy) plik o nazwie "profil.json" w bezpiecznym bloku 'with open(...)'.
# Parametr 'mode="w"' oznacza tryb zapisu (write), a 'encoding="utf-8"' zapewnia obsługę polskich znaków.
# Otwarty plik nazywamy 'plik'.
# Instrukcja with zarządza otwartym plikiem i automatycznie go zamyka po opuszczeniu bloku, także wtedy,
# gdy pojawi się wyjątek.
with open("profil.json", mode="w", encoding="utf-8") as plik:

    # Wywołujemy funkcję 'json.dump(...)' (z modułu 'json' weź po kropce funkcję 'dump', czyli "zrzuć do
    # pliku").
    # W nawiasie podajemy 4 argumenty oddzielone przecinkami:
    # 1. 'profil_uzytkownika' – nasz słownik z danymi, który chcemy zapisać.
    # 2. 'plik' – otwarty przed chwilą plik, do którego mają trafić dane.
    # 3. 'indent=4' – prosimy, aby Python sformatował plik JSON z ładnymi wcięciami (4 spacje dla każdego
    # poziomu zagnieżdżenia), dzięki czemu plik będzie czytelny dla człowieka.
    # 4. 'ensure_ascii=False' – domyślnie JSON zamienia polskie znaki na kody ASCII (np. \u0142).
    # Ustawienie False wyłącza to zachowanie i zapisuje polskie litery normalnie.
    # dump zamienia słownik na format JSON i zapisuje go bezpośrednio do otwartego pliku.
    # indent=4 tworzy czytelne wcięcia, a ensure_ascii=False pozwala zapisać polskie litery bez
    # zastępowania ich sekwencjami \uXXXX.
    # Plik będzie zawierał np. "aktywny": true oraz "role": ["uczen", "admin"].
    json.dump(profil_uzytkownika, plik, indent=4, ensure_ascii=False)

# Otwieramy plik "profil.json" ponownie, tym razem w trybie odczytu 'mode="r"' (read).
# Instrukcja with open() otwiera plik i nadaje nam dostęp do niego przez zmienną.
# Domyślnie lub w trybie r otwieramy plik do odczytu.
# Po wyjściu z bloku with plik zostanie automatycznie zamknięty.
# Parametr encoding="utf-8" pozwala poprawnie zapisać polskie znaki w plikach tekstowych.
# Instrukcja with zarządza otwartym plikiem i automatycznie go zamyka po opuszczeniu bloku, także wtedy,
# gdy pojawi się wyjątek.
with open("profil.json", mode="r", encoding="utf-8") as plik:

    # Wywołujemy funkcję 'json.load(plik)' (załadowanie z pliku).
    # W przeciwieństwie do CSV, 'json.load' automatycznie rozpoznaje typy danych: wie, że 1 to liczba, True
    # to wartość logiczna, a ["uczen", "admin"] to lista!
    # Cały odtworzony słownik zapisujemy znakiem '=' w zmiennej 'dane'.
    # Funkcja load odczytuje tekst JSON z pliku i odtwarza odpowiednie struktury Pythona, np. dict, list i
    # bool.
    # Po odczycie pole aktywny jest wartością True, a nie napisem "True".
    dane = json.load(plik)

    # Wypisujemy dane na ekran za pomocą 'print' oraz f-stringa (litera 'f' przed cudzysłowem).
    # '{dane['login']}' wyciąga wartość spod klucza 'login'.
    # '{dane['aktywny']}' wyciąga wartość spod klucza 'aktywny' (czyli True).
    # '{type(dane['aktywny'])}' – wbudowana funkcja 'type(...)' sprawdza i wypisuje, jakim typem danych w
    # Pythonie jest ta wartość (wypisze <class 'bool'>, co dowodzi, że to nie tekst!).
    print(f"Login: {dane['login']}, Czy aktywny? {dane['aktywny']} (typ: {type(dane['aktywny'])})")

    # Pokazujemy jak dobrać się do danych zagnieżdżonych:
    # Najpierw 'dane['role']' wyciąga ze słownika listę ["uczen", "admin"].
    # Zaraz po niej stawiamy drugi nawias kwadratowy '[0]', który wyciąga z tej listy element stojący na
    # pierwszym miejscu (indeks 0, czyli "uczen").
    # Lista ról ma indeksy od zera. Wpis role[0] zwróci "uczen"; role[1] zwróciłby "admin".
    # Dostęp do indeksu poza długością listy skończy się wyjątkiem IndexError.
    print(f"Pierwsza rola: {dane['role'][0]}")
