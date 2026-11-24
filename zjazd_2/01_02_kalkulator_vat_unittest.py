# Słowo kluczowe 'import' ładuje do naszego skryptu wbudowany w Pythona moduł (bibliotekę) o nazwie
# 'unittest'.
# Moduł 'unittest' pozwala organizować testy w uporządkowane grupy i generuje czytelny raport z testów w
# terminalu.
# Moduł unittest jest częścią standardowej instalacji Pythona; nie trzeba go instalować osobno przez pip.
# Pozwala zebrać testy w klasie, uruchomić je razem i zobaczyć zestawienie: ile przeszło, a ile nie.
import unittest

# Słowo kluczowe 'def' definiuje funkcję o nazwie 'oblicz_brutto'.
# W nawiasie okrągłym podajemy dwa parametry wejściowe:
# 1. 'netto: float' – pierwszy parametr o nazwie 'netto'. Dwukropek ': float' (liczba zmiennoprzecinkowa)
# informuje, że może to być liczba z ułamkiem (np. 99.99).
# Przecinek ',' oddziela parametry.
# 2. 'stawka_vat: float = 0.23' – drugi parametr o nazwie 'stawka_vat' również typu 'float'.
# Pojedynczy znak równości '= 0.23' na końcu parametru ustawia tzw. WARTOŚĆ DOMYŚLNĄ.
# Co to daje? Jeśli podczas wywoływania funkcji podamy w nawiasie tylko jedną liczbę (samo netto, np.
# oblicz_brutto(100)),
# Python automatycznie wstawi pod 'stawka_vat' liczbę 0.23 (czyli 23% podatku VAT). Pamiętaj: ułamki w
# Pythonie zapisujemy KROPKĄ '.', nigdy przecinkiem!
# Strzałka '-> float:' informuje, że funkcja zwróci wynik będący liczbą z ułamkiem, a dwukropek ':' otwiera
# wnętrze funkcji.
# Parametr stawka_vat ma domyślnie wartość 0.23. Wywołanie oblicz_brutto(100) oznacza więc 100 zł netto i
# 23% VAT.
# Wywołanie oblicz_brutto(100, 0.08) zmienia jedynie stawkę na 8%; definicji funkcji nie trzeba
# przepisywać.
def oblicz_brutto(netto: float, stawka_vat: float = 0.23) -> float:

    # Wcięcie (4 spacje). Instrukcja warunkowa 'if' sprawdza znakiem mniejszości '<', czy kwota 'netto'
    # jest mniejsza od zera.
    # Przed liczeniem sprawdzamy, czy kwota netto nie jest ujemna.
    # Dla netto = -10 uruchomi się blok zgłaszający błąd.
    if netto < 0:

        # Podwójne wcięcie (8 spacji). Jeśli kwota jest ujemna, słowo 'raise' przerywa funkcję i rzuca
        # wyjątek 'ValueError' z opisem błędu w cudzysłowie.
        # Instrukcja raise przerywa zwykłe wykonywanie funkcji i zgłasza błąd.
        # ValueError oznacza, że wartość wejściowa nie spełnia ustalonych zasad.
        # Tekst wewnątrz nawiasu jest komunikatem wyjaśniającym przyczynę.
        raise ValueError("Kwota nie może być ujemna")

    # Pojedyncze wcięcie (4 spacje). Obliczamy kwotę brutto i zwracamy ją słowem 'return'.
    # Rozbijmy działanie matematyczne od środka:
    # 1. '(1 + stawka_vat)' – nawias okrągły wymusza, aby najpierw dodać 1 do stawki VAT (np. 1 + 0.23 daje
    # 1.23).
    # 2. 'netto * ...' – gwiazdka '*' oznacza w Pythonie mnożenie. Mnożymy kwotę netto przez wyliczone
    # 1.23.
    # 3. 'round(..., 2)' – otaczamy całe mnożenie wbudowaną funkcją zaokrąglającą 'round'.
    # Po przecinku ',' podajemy cyfrę '2', co oznacza: "zaokrąglij wynik do 2 miejsc po kropce dziesiętnej
    # (do groszy)".
    # Na przykład: 100 * (1 + 0.23) = 100 * 1.23 = 123.0. Zaokrąglenie do 2 miejsc daje 123.0.
    # Do rzeczywistych rozliczeń pieniężnych zwykle wybiera się Decimal zamiast float, ponieważ float może
    # przybliżać ułamki dziesiętne.
    # round() nie musi wyświetlać zawsze dwóch cyfr po kropce, np. wynik może być pokazany jako 123.0.
    return round(netto * (1 + stawka_vat), 2)

# Słowo kluczowe 'class' tworzy nową KLASĘ (szablon grupujący powiązane ze sobą funkcje) o nazwie
# 'TestObliczBrutto'.
# W nawiasie okrągłym wpisujemy '(unittest.TestCase)'. Co oznacza ten zapis z kropką?
# Mówimy Pythonowi: "Wejdź do modułu 'unittest', wyciągnij z niego po kropce '.' gotowy zestaw narzędzi
# testowych o nazwie 'TestCase' i przekaż (odziedzicz) jego możliwości naszej klasie".
# Dwukropek ':' na końcu otwiera wnętrze klasy (wszystkie funkcje wewnątrz klasy muszą być wcięte o 4
# spacje).
# Dziedziczenie po unittest.TestCase udostępnia metody asercji, takie jak assertEqual i assertRaises.
# Testy w tej klasie mogą być znajdowane automatycznie, ponieważ nazwy metod zaczynają się od test_.
class TestObliczBrutto(unittest.TestCase):

    # Wcięcie (4 spacje). Definiujemy pierwszą metodę (funkcję wewnątrz klasy) o nazwie
    # 'test_standardowy_vat'.
    # Nazwa MUSI zaczynać się od znaków 'test_', aby moduł unittest wiedział, że jest to test do
    # automatycznego uruchomienia.
    # W nawiasie wpisujemy obowiązkowe słowo kluczowe 'self' (ang. "sam/własny"), które daje naszej funkcji
    # dostęp do metod sprawdzających z klasy 'TestCase'.
    def test_standardowy_vat(self):

        # Podwójne wcięcie (8 spacji). Zamiast zwykłego słowa 'assert', wywołujemy na obiekcie 'self' po
        # kropce metodę '.assertEqual(A, B)' (upewnij się, że wartość A jest równe wartości B).
        # Jako pierwszy argument (przed przecinkiem) wywołujemy 'oblicz_brutto(100)' – podajemy tylko jedną
        # liczbę, więc stawka VAT przyjmie wartość domyślną 0.23.
        # Jako drugi argument (po przecinku) podajemy oczekiwany wynik: 123.0.
        # Python najpierw wywoła oblicz_brutto(100), otrzyma 123.0 i przekaże tę wartość jako pierwszy
        # argument assertEqual.
        # Drugi argument, 123.0, jest oczekiwanym wynikiem ustalonym przed uruchomieniem testu.
        self.assertEqual(oblicz_brutto(100), 123.0)

    # Druga funkcja testowa sprawdzająca ręczną zmianę stawki podatku VAT na 8% (0.08).
    # Tworzymy test o nazwie test_obnizony_vat.
    # Ta nazwa opisuje sprawdzany przypadek: obnizony vat.
    # Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
    def test_obnizony_vat(self):

        # W wywołaniu 'oblicz_brutto(100, 0.08)' podajemy DWA argumenty rozdzielone przecinkiem: kwotę 100
        # oraz stawkę 0.08 (która nadpisuje domyślne 0.23!).
        # Metodą 'self.assertEqual' sprawdzamy, czy wynik jest równy 108.0.
        self.assertEqual(oblicz_brutto(100, 0.08), 108.0)

    # Trzecia funkcja testowa sprawdzająca, czy funkcja poprawnie blokuje ujemne kwoty błędem ValueError.
    # Tworzymy test o nazwie test_ujemna_kwota_rzuca_blad.
    # Ta nazwa opisuje sprawdzany przypadek: ujemna kwota rzuca blad.
    # Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
    def test_ujemna_kwota_rzuca_blad(self):

        # Słowo kluczowe 'with' wraz z metodą 'self.assertRaises(ValueError):' otwiera blok oczekujący na
        # wystąpienie błędu.
        # Mówimy tu: "Jeśli linijka poniżej rzuci błąd ValueError, uznaj ten test za ZALICZONY!".
        # Blok with oznacza: zalicz test, jeśli znajdujący się w środku kod zgłosi dokładnie oczekiwany
        # rodzaj wyjątku.
        # Jeśli oblicz_brutto(-50) zamiast błędu zwróci zwykłą liczbę, test nie przejdzie. Jeśli zgłosi
        # inny wyjątek, również nie przejdzie.
        with self.assertRaises(ValueError):

            # Potrójne wcięcie (12 spacji – wewnątrz klasy, wewnątrz funkcji i wewnątrz bloku 'with').
            # Celowo wywołujemy funkcję z ujemną liczbą '-50', aby wywołać alarm ValueError.
            oblicz_brutto(-50)

# Brak wcięcia – wyszliśmy z klasy 'TestObliczBrutto'.
# Linijka 'if __name__ == "__main__":' to standardowy bezpiecznik startowy w Pythonie.
# Zmienna wbudowana '__name__' (otoczona z obu stron podwójnymi znakami podkreślenia '__') przechowuje
# nazwę trybu, w jakim uruchomiono plik.
# Gdy uruchamiasz ten plik bezpośrednio, Python wpisuje do '__name__' tekst '"__main__"' (główny program).
# Sprawdzamy to podwójnym znakiem równości '=='.
# Ten warunek jest prawdziwy przy bezpośrednim uruchomieniu pliku, ale fałszywy, gdy kod zostaje
# zaimportowany jako moduł.
if __name__ == "__main__":

    # Wcięcie (4 spacje). Wywołujemy funkcję 'unittest.main()' z pustymi nawiasami '()'.
    # Uruchamia ona automatycznego robota, który skanuje cały plik, znajduje klasę 'TestObliczBrutto',
    # wykonuje po kolei wszystkie 3 testy i wypisuje w terminalu napis "OK".
    # Po uruchomieniu pliku z terminala pytest nie jest potrzebny: unittest sam wykona metody test_ i
    # podsumuje wynik.
    unittest.main()
