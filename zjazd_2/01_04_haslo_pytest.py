# Wczytujemy zewnętrzną bibliotekę 'pytest' (najpopularniejsze narzędzie do testowania w Pythonie,
# instalowane komendą: pip install pytest).
# pytest: sprawdzanie prostych reguł hasła
# Wczytujemy bibliotekę pytest służącą do uruchamiania testów.
# Przed uruchomieniem tego pliku należy zainstalować pytest: python -m pip install pytest.
# Funkcje zaczynające się od test_ pytest rozpozna automatycznie.
import pytest

# Definiujemy funkcję 'czy_silne_haslo', która przyjmuje parametr tekstowy 'haslo: str' i zwraca wartość
# logiczną Prawda/Fałsz ('-> bool:').
# Funkcja przyjmuje napis z hasłem i zwraca odpowiedź True albo False.
# Sprawdzimy tutaj tylko dwie podstawowe reguły: długość i obecność cyfry.
# Nie jest to pełny system oceny bezpieczeństwa haseł.
# To celowo uproszczony walidator szkoleniowy: sprawdza długość i cyfrę, a nie wszystkie zasady
# bezpieczeństwa haseł.
# Zwraca True, jeśli spełniono reguły, i False, jeśli przynajmniej jedna nie jest spełniona.
def czy_silne_haslo(haslo: str) -> bool:

    # Docstring opisujący dwie reguły, które musi spełnić silne hasło.
    # Ten tekst to docstring: krótki opis przeznaczenia funkcji zapisany w potrójnym cudzysłowie.
    # Docstring można później wyświetlić np. za pomocą help().
    """Hasło musi mieć min. 8 znaków i zawierać chociaż jedną cyfrę."""

    # Wbudowana funkcja 'len(haslo)' (od angielskiego length – długość) liczy, z ilu znaków składa się
    # napis w zmiennej 'haslo'.
    # Sprawdzamy znakiem mniejszości '<', czy liczba znaków jest mniejsza niż 8 (czyli od 0 do 7 znaków).
    # Dla hasła "Tajne1" długość wynosi 6, więc warunek ma wartość True i funkcja zwróci False.
    # Dla ciągu składającego się dokładnie z 8 znaków warunek jest już fałszywy; przechodzimy do
    # sprawdzania cyfry.
    if len(haslo) < 8:

        # Podwójne wcięcie (8 spacji). Jeśli hasło jest za krótkie, funkcja natychmiast kończy działanie
        # słowem 'return' i zwraca 'False' (Fałsz – hasło odrzucone).
        # Słowo return kończy działanie funkcji i zwraca wynik.
        # Tutaj wynikiem jest False, czyli odpowiedź logiczna na sprawdzany warunek.
        return False

    # Pojedyncze wcięcie (4 spacje). Jeśli hasło miało przynajmniej 8 znaków, sprawdzamy drugi warunek:
    # obecność chociaż jednej cyfry.
    # Rozbijmy wyrażenie 'any(znak.isdigit() for znak in haslo)' na czynniki pierwsze:
    # 1. 'for znak in haslo' – pętla przechodzi kolejno przez każdą pojedynczą literkę/symbol w napisie
    # 'haslo', wkładając go do zmiennej 'znak'.
    # 2. 'znak.isdigit()' – na każdym znaku wywołujemy po kropce metodę '.isdigit()' (czy jest cyfrą?),
    # która daje True dla cyfr '0'-'9' oraz False dla liter i symboli. Uwaga: isdigit() akceptuje także
    # niektóre cyfry Unicode.
    # 3. 'any(...)' – wbudowana funkcja 'any' (jakikolwiek) sprawdza wyniki z całej pętli. Jeśli CHOCIAŻ
    # JEDEN znak dał wynik True, cała funkcja 'any(...)' zwraca True!
    # Jeśli w całym haśle nie było ani jednej cyfry, 'any(...)' zwraca False. Wynik zapisujemy znakiem '='
    # w zmiennej 'czy_ma_cyfre'.
    # Wyrażenie generatorowe sprawdza znaki pojedynczo, a any() wystarczy jedno True, aby wynik całego
    # wyrażenia był True.
    # Przykład: w "abc8defg" znaki a, b, c nie są cyframi, ale znak 8 daje True, więc any() zwraca True.
    # Metoda isdigit() obejmuje także niektóre znaki cyfr Unicode, nie tylko ASCII 0–9.
    czy_ma_cyfre = any(znak.isdigit() for znak in haslo)

    # Zwracamy słowem 'return' wyliczoną wartość logiczną ze zmiennej 'czy_ma_cyfre' (True lub False).
    # Instrukcja return kończy działanie funkcji i oddaje wynik wywołującemu.
    # W tym miejscu zwracamy wyrażenie: czy_ma_cyfre.
    # Kod zapisany po wykonanym return w tej samej funkcji nie będzie już wykonywany.
    return czy_ma_cyfre

# W bibliotece 'pytest' nie musimy tworzyć klas ani pisać słowa 'self'! Wystarczy zwykła funkcja
# zaczynająca się od przedrostka 'test_'.
# Tworzymy test o nazwie test_poprawne_haslo.
# Ta nazwa opisuje sprawdzany przypadek: poprawne haslo.
# Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
def test_poprawne_haslo():

    # Używamy wbudowanego słowa 'assert' i podwójnego znaku '=='.
    # Napis "TajneHaslo123" ma 13 znaków (więcej niż 8) oraz zawiera cyfry – oczekujemy wyniku True.
    # Test w pytest jest zwykłą funkcją z nazwą zaczynającą się od test_. Uruchamia się go np. komendą
    # python -m pytest -v.
    # Zapis == True jest poprawny, chociaż w zwykłym kodzie często spotyka się krótszą formę assert
    # czy_silne_haslo(...).
    assert czy_silne_haslo("TajneHaslo123") == True

# Drugi test: sprawdzamy hasło "Tajne1", które ma cyfrę '1', ale liczy tylko 6 znaków.
# Tworzymy test o nazwie test_za_krotkie_haslo.
# Ta nazwa opisuje sprawdzany przypadek: za krotkie haslo.
# Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
def test_za_krotkie_haslo():

    # Upewniamy się operatorem '==', że funkcja odrzuci za krótkie hasło zwracając False.
    # Instrukcja assert sprawdza, czy podany warunek jest prawdziwy.
    # Tutaj porównujemy: czy_silne_haslo("Tajne1") == False.
    # Jeżeli wynik będzie False, Python zgłosi AssertionError.
    # Jeśli warunek jest prawdziwy, skrypt wykonuje następne instrukcje bez dodatkowego komunikatu.
    assert czy_silne_haslo("Tajne1") == False

# Trzeci test: sprawdzamy hasło "BardzoDlugieHaslo", które ma aż 17 znaków, ale zero cyfr.
# Tworzymy test o nazwie test_haslo_bez_cyfry.
# Ta nazwa opisuje sprawdzany przypadek: haslo bez cyfry.
# Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
def test_haslo_bez_cyfry():

    # Upewniamy się operatorem '==', że funkcja odrzuci hasło bez cyfry zwracając False.
    # Instrukcja assert sprawdza, czy podany warunek jest prawdziwy.
    # Tutaj porównujemy: czy_silne_haslo("BardzoDlugieHaslo") == False.
    # Jeżeli wynik będzie False, Python zgłosi AssertionError.
    # Jeśli warunek jest prawdziwy, skrypt wykonuje następne instrukcje bez dodatkowego komunikatu.
    assert czy_silne_haslo("BardzoDlugieHaslo") == False

# Czwarty test: przypadek skrajny (Edge Case) – pusty napis "" (dwa cudzysłowy bez żadnego znaku w środku).
# Tworzymy test o nazwie test_puste_haslo.
# Ta nazwa opisuje sprawdzany przypadek: puste haslo.
# Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
def test_puste_haslo():

    # Pusty napis ma długość 0, więc funkcja musi zwrócić False.
    # Instrukcja assert sprawdza, czy podany warunek jest prawdziwy.
    # Tutaj porównujemy: czy_silne_haslo("") == False.
    # Jeżeli wynik będzie False, Python zgłosi AssertionError.
    # Jeśli warunek jest prawdziwy, skrypt wykonuje następne instrukcje bez dodatkowego komunikatu.
    assert czy_silne_haslo("") == False
