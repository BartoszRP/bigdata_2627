# Importujemy klasę Path z modułu pathlib dostępnego w Pythonie.
# Path pozwala tworzyć ścieżki do plików bez ręcznego wpisywania separatorów.
# W tym teście będziemy musieli znaleźć źródłowy zakupy.csv.
# Plik leży obok tego pliku testowego, więc możemy odwołać się do jego folderu.
from pathlib import Path

# pytest to biblioteka służąca do automatycznego uruchamiania testów.
# Pozwala wykrywać funkcje o nazwach zaczynających się od test_.
# Po uruchomieniu python -m pytest -v otrzymamy informację,
# które testy zakończyły się sukcesem, a które wykryły problem.
# Biblioteka pozwala też sprawdzać wyjątki i przygotowywać foldery tymczasowe.
import pytest

# To najważniejsza linia pokazująca pracę z prawdziwym projektem.
# "from przetwarzanie" wskazuje moduł, czyli plik przetwarzanie.py.
# "import policz_wartosc, csv_na_parquet" wybiera dwie funkcje z tego pliku.
# Dzięki temu NIE KOPIUJEMY kodu programu do testu.
# Sprawdzamy dokładnie te funkcje, z których korzysta właściwa aplikacja.
# Gdy programista zmieni ich działanie w przetwarzanie.py,
# te same testy mogą wykryć niezamierzony błąd.
# Ponieważ przetwarzanie.py ma blok if __name__ == "__main__",
# samo importowanie nie uruchomi całego zapisu CSV → Parquet.
from przetwarzanie import policz_wartosc, csv_na_parquet


# Słowo def rozpoczyna definicję funkcji testowej.
# Początek nazwy "test_" jest ważny: pytest automatycznie rozpoznaje takie funkcje.
# Ten test sprawdza jedną rzecz: poprawność zwykłego mnożenia.
# Nie otwieramy tu plików CSV ani Parquet, bo to test jednostkowy.
def test_obliczanie_wartosci():
    # Wywołujemy prawdziwą funkcję policz_wartosc z dwoma argumentami.
    # Pierwszy argument 2 to liczba kupionych sztuk, np. dwóch chlebów.
    # Drugi argument 5 to cena jednej sztuki w złotych.
    # Funkcja powinna policzyć 2 * 5 i zwrócić liczbę 10.
    # Operator == porównuje wynik funkcji z oczekiwaną liczbą 10.
    # Instrukcja assert pyta: "Czy to porównanie jest prawdziwe?".
    # Jeśli tak, test jest zaliczony i niczego nie trzeba wypisywać.
    # Jeśli nie, pytest pokaże błąd AssertionError wraz ze szczegółami.
    # Ten test NIE sprawdza tekstu na ekranie — sprawdza zwróconą wartość.
    assert policz_wartosc(2, 5) == 10


# Drugi test pokazuje, że poprawny program powinien także odrzucać złe dane.
# Chcemy sprawdzić, czy ujemna liczba sztuk wywoła ValueError.
# Jest to test przypadku niepoprawnego, a nie zwykłego zakupu.
def test_ujemna_ilosc():
    # pytest.raises(ValueError) tworzy warunek oczekiwania na konkretny błąd.
    # Konstrukcja with sprawia, że oczekiwanie dotyczy kodu wewnątrz wcięcia.
    # Tutaj sukcesem NIE będzie otrzymanie liczby, tylko zgłoszenie wyjątku.
    # Jeśli funkcja zgłosi ValueError, pytest zaliczy ten test.
    # Jeśli funkcja nie zgłosi żadnego błędu, test się nie powiedzie.
    # Inny wyjątek, np. TypeError, również nie spełni tego oczekiwania.
    with pytest.raises(ValueError):
        # Celowo podajemy -1, czyli ujemną liczbę sztuk.
        # Cena 5 jest prawidłowa; chcemy przetestować wyłącznie błąd ilości.
        # W kodzie programu sprawdzenie ilosc < 0 powinno dać True.
        # Następnie program powinien wykonać raise ValueError(...).
        policz_wartosc(-1, 5)


# Trzeci test jest testem integracyjnym: sprawdza kilka etapów naraz.
# W odróżnieniu od dwóch powyższych nie testuje tylko samego mnożenia.
# Sprawdzi, czy program odczyta CSV, obliczy wartości, zapisze Parquet,
# a potem pozwoli odczytać z niego poprawne rekordy.
# Parametr tmp_path jest specjalną funkcjonalnością pytest, zwaną fixture.
# Pytest sam dostarczy tu świeży folder tymczasowy dla tego testu.
# Dzięki temu nie nadpisujemy pliku wynik.parquet z głównego programu.
def test_calosci_csv_parquet(tmp_path):
    # Do testu zapisu i odczytu Parquet potrzebujemy biblioteki pyarrow.
    # pytest.importorskip(...) próbuje zaimportować wskazany moduł.
    # Jeśli się uda, zapisuje go pod krótką nazwą pq i wykonuje test dalej.
    # Jeśli modułu nie ma, oznacza test jako SKIPPED (pominięty).
    # Uwaga: SKIPPED nie znaczy PASSED — taki test nie potwierdza działania.
    # "pyarrow.parquet" oznacza część pyarrow obsługującą format Parquet.
    pq = pytest.importorskip("pyarrow.parquet")

    # __file__ to ścieżka do aktualnego pliku test_przetwarzanie.py.
    # Path(__file__) tworzy obiekt ścieżki do tego pliku.
    # Metoda with_name("zakupy.csv") zamienia samą nazwę pliku w ścieżce,
    # zachowując folder: w ten sposób wskazujemy zakupy.csv obok testu.
    # Nie tworzymy nowego CSV, tylko korzystamy z dwóch istniejących rekordów.
    plik_csv = Path(__file__).with_name("zakupy.csv")

    # tmp_path to obiekt wskazujący osobny, tymczasowy katalog.
    # Operator / dołącza do katalogu nazwę nowego pliku wynik.parquet.
    # Ten plik powstanie dopiero po wywołaniu funkcji zapisującej dane.
    # Dzięki tej ścieżce test nie zaśmieca folderu z materiałami.
    plik_parquet = tmp_path / "wynik.parquet"

    # Tutaj naprawdę uruchamiamy funkcję z przetwarzanie.py.
    # Pierwszy argument wskazuje źródłowy CSV, a drugi — miejsce na Parquet.
    # Funkcja odczyta dwa wiersze: chleb (2 szt. po 5 zł) i mleko (3 po 4 zł).
    # Powinna obliczyć odpowiednio 10 zł i 12 zł.
    # Następnie zapisze te rekordy w nowym pliku wynik.parquet.
    # Nie sprawdzamy jeszcze rezultatu; dopiero następne linie go odczytają.
    csv_na_parquet(plik_csv, plik_parquet)

    # pq.read_table(plik_parquet) odczytuje binarny plik Parquet jako tabelę.
    # Metoda .to_pylist() zamienia tabelę na prostą listę słowników Pythona.
    # Taka lista jest łatwa do porównania z oczekiwanymi wartościami.
    # Wynik ma wyglądać mniej więcej tak:
    # [{"produkt": "chleb", "wartosc_zl": 10},
    #  {"produkt": "mleko", "wartosc_zl": 12}].
    dane = pq.read_table(plik_parquet).to_pylist()

    # Teraz sprawdzamy, czy zapisane i ponownie odczytane dane są poprawne.
    # Po lewej stronie operatora == znajduje się rzeczywisty wynik z Parquet.
    # Po prawej stronie podajemy ręcznie ustalony, oczekiwany wynik.
    # Lista w nawiasach kwadratowych zawiera dwa słowniki (dwa zakupy).
    # Pierwszy słownik dotyczy chleba: 2 razy 5 zł to 10 zł.
    # Drugi słownik dotyczy mleka: 3 razy 4 zł to 12 zł.
    # Sprawdzamy więc jednocześnie nazwy produktów, liczby, typy wartości
    # i kolejność rekordów otrzymanych w tym konkretnym przykładzie.
    # Jeśli choć jedna wartość się różni, asercja nie zostanie spełniona.
    assert dane == [
        {"produkt": "chleb", "wartosc_zl": 10},
        {"produkt": "mleko", "wartosc_zl": 12},
    ]

