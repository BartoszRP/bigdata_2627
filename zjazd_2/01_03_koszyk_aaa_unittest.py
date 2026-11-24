# Wczytujemy wbudowany moduł 'unittest' do tworzenia testów jednostkowych.
# Testy AAA: koszyk zakupowy
# Wczytujemy moduł unittest, dostępny w bibliotece standardowej Pythona.
# Pomaga on organizować testy i porównywać wyniki z wartościami oczekiwanymi.
import unittest

# Definiujemy funkcję 'oblicz_sume_koszyka' słowem kluczowym 'def'.
# Pierwszy parametr 'ceny: list[float]' informuje, że oczekujemy listy ('list'), wewnątrz której – w
# nawiasach kwadratowych '[float]' – znajdują się liczby ułamkowe (ceny produktów).
# Po przecinku ',' drugi parametr 'kod_rabatowy: str = ""' to tekst ('str'), który ma ustawioną wartość
# domyślną '=' jako pusty cudzysłów '""' (brak kodu rabatowego).
# Strzałka '-> float:' informuje, że funkcja zwróci ostateczną kwotę do zapłaty jako liczbę z ułamkiem.
# Lista ceny zawiera kwoty kolejnych produktów; na przykład [10.0, 20.0, 5.5] to trzy produkty za łączną
# kwotę 35.5.
# Pusty napis w kod_rabatowy oznacza, że nie wpisano żadnego kodu promocyjnego.
def oblicz_sume_koszyka(ceny: list[float], kod_rabatowy: str = "") -> float:

    # Wcięcie (4 spacje). Tworzymy zmienną 'suma' i przypisujemy do niej ('=') wynik działania wbudowanej
    # funkcji 'sum(ceny)'.
    # Funkcja 'sum(...)' bierze wszystkie liczby z listy 'ceny' i dodaje je do siebie (jeśli lista jest
    # pusta, zwraca 0).
    # Dla listy [10.0, 20.0, 5.5] funkcja sum obliczy 10.0 + 20.0 + 5.5 = 35.5.
    # Dla pustej listy [] wynik sum([]) to 0. Dzięki temu późniejszy test pustego koszyka ma jasne
    # oczekiwanie.
    suma = sum(ceny)

    # Instrukcja warunkowa 'if' sprawdza podwójnym znakiem równości '==', czy tekst przekazany w zmiennej
    # 'kod_rabatowy' jest identyczny z napisem '"LATO10"'.
    # Porównujemy przekazany kod z dokładnym napisem LATO10.
    # Operator == sprawdza równość, a nie przypisuje nowej wartości.
    # Gdy napis się zgadza, wykonamy obniżenie sumy o 10%.
    if kod_rabatowy == "LATO10":

        # Podwójne wcięcie (8 spacji). Jeśli kod jest poprawny, obniżamy cenę o 10% (czyli zostaje 90%
        # wartości, co zapisujemy jako ułamek 0.90).
        # Mnożymy gwiazdką '*' dotychczasową wartość zmiennej 'suma' przez 0.90 i zapisujemy nową, niższą
        # wartość z powrotem w zmiennej 'suma' (znak '=').
        # Jeżeli suma wynosi 150 zł, po rabacie zostaje 150 * 0.90 = 135 zł.
        # Nie odejmujemy 90%: mnożnik 0.90 oznacza, że klient płaci pozostałe 90% ceny.
        suma = suma * 0.90

    # Pojedyncze wcięcie (4 spacje). Słowem 'return' zwracamy zmienną 'suma' zaokrągloną funkcją
    # 'round(..., 2)' do dwóch miejsc po kropce.
    # return oddaje wynik na zewnątrz funkcji.
    # round(..., 2) zaokrągla liczbę do dwóch miejsc dziesiętnych.
    # Przykładowo round(12.345, 2) zwróci 12.35 (dla tej konkretnej liczby).
    return round(suma, 2)

# Tworzymy klasę testową 'TestKoszyk' dziedziczącą narzędzia z 'unittest.TestCase'.
# Słowo class tworzy klasę, która zbiera powiązane testy w jednym miejscu.
# Metody opisane poniżej będą wcięte względem definicji klasy.
class TestKoszyk(unittest.TestCase):

    # Pierwsza metoda testowa zbudowana według złotej zasady inżynierii oprogramowania: AAA (Arrange -> Act
    # -> Assert).
    # Tworzymy test o nazwie test_koszyk_bez_rabatu.
    # Ta nazwa opisuje sprawdzany przypadek: koszyk bez rabatu.
    # Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
    def test_koszyk_bez_rabatu(self):

        # ETAP 1: Arrange (Przygotuj dane wejściowe).
        # Tworzymy zmienną 'produkty' i przypisujemy do niej ('=') listę trzech liczb ułamkowych zamkniętą
        # w nawiasach kwadratowych '[' oraz ']' i rozdzieloną przecinkami ','.
        # To etap Arrange: przygotowujemy znane wejście i wiemy przed testem, jaki powinien być jego wynik.
        produkty = [10.0, 20.0, 5.5]

        # ETAP 2: Act (Wykonaj testowaną akcję).
        # Wywołujemy funkcję 'oblicz_sume_koszyka(produkty)' (nie podajemy drugiego parametru, więc kod
        # rabatowy jest domyślnie pusty "") i zapisujemy odpowiedź w zmiennej 'wynik'.
        # To etap Act: wykonujemy jedną sprawdzaną operację i zapamiętujemy odpowiedź w zmiennej wynik.
        wynik = oblicz_sume_koszyka(produkty)

        # ETAP 3: Assert (Sprawdź, czy wynik zgadza się z oczekiwaniami).
        # Metodą 'self.assertEqual(wynik, 35.5)' weryfikujemy, czy obliczona suma (10.0 + 20.0 + 5.5)
        # wynosi dokładnie 35.5.
        # To etap Assert: porównujemy wynik programu z wartością policzoną niezależnie, czyli 35.5.
        # Jeśli algorytm omyłkowo pominie ostatni produkt, test pokaże różnicę pomiędzy 30.0 a 35.5.
        self.assertEqual(wynik, 35.5)

    # Druga metoda testowa sprawdzająca działanie kodu rabatowego "LATO10".
    # Tworzymy test o nazwie test_koszyk_z_poprawnym_rabatem.
    # Ta nazwa opisuje sprawdzany przypadek: koszyk z poprawnym rabatem.
    # Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
    def test_koszyk_z_poprawnym_rabatem(self):

        # 1. Arrange: tworzymy listę 'produkty' z dwiema cenami (100.0 oraz 50.0, co daje razem 150.0 zł).
        # Tworzymy listę danych i przypisujemy ją do zmiennej produkty.
        # Lista zachowuje kolejność, a kolejne elementy oddzielamy przecinkami.
        # Do pierwszego elementu odwołujemy się przez indeks [0].
        produkty = [100.0, 50.0]

        # 2. Act: wywołujemy funkcję przekazując po przecinku listę 'produkty' ORAZ poprawny kod rabatowy
        # '"LATO10"'.
        wynik = oblicz_sume_koszyka(produkty, "LATO10")

        # 3. Assert: sprawdzamy metodą 'self.assertEqual', czy po odjęciu 10% ze 150.0 zł wynik wynosi
        # dokładnie 135.0 zł.
        # Metoda assertEqual() sprawdza, czy otrzymany wynik jest taki, jak oczekiwaliśmy.
        # Porównywane są wartości zapisane w: self.assertEqual(wynik, 135.0).
        # Gdy wartości będą różne, unittest pokaże błąd danego testu.
        self.assertEqual(wynik, 135.0)

    # Trzecia metoda testowa sprawdzająca przypadek brzegowy (Edge Case): całkowicie pusty koszyk.
    # Tworzymy test o nazwie test_pusty_koszyk.
    # Ta nazwa opisuje sprawdzany przypadek: pusty koszyk.
    # Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
    def test_pusty_koszyk(self):

        # Wywołujemy funkcję 'oblicz_sume_koszyka([])', przekazując jej w nawiasie pustą listę '[]' (dwa
        # nawiasy kwadratowe bez żadnych liczb w środku).
        # Metodą 'self.assertEqual' upewniamy się, że suma pustego koszyka wynosi dokładnie 0.0.
        self.assertEqual(oblicz_sume_koszyka([]), 0.0)

# Standardowy punkt startowy uruchamiający testy po włączeniu pliku.
# Sprawdzamy, czy uruchomiono ten plik bezpośrednio.
# Wtedy uruchamiamy testy; sam import pliku ich nie uruchomi.
# Ten warunek jest prawdziwy przy bezpośrednim uruchomieniu pliku, ale fałszywy, gdy kod zostaje
# zaimportowany jako moduł.
if __name__ == "__main__":

    # Wywołanie silnika wykonującego wszystkie testy z klasy TestKoszyk.
    # Uruchamiamy wszystkie znalezione testy unittest z tego pliku.
    # Na ekranie pojawi się liczba wykonanych testów oraz wynik OK lub opis błędu.
    unittest.main()
