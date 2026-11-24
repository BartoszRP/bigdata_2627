# Wczytujemy bibliotekę 'pytest'.
# pytest: BMI i testowanie nieprawidłowych danych
# Przed uruchomieniem tego pliku należy zainstalować pytest: python -m pip install pytest.
# Funkcje zaczynające się od test_ pytest rozpozna automatycznie.
import pytest

# Definiujemy funkcję 'oblicz_bmi' przyjmującą dwa parametry liczbowe z ułamkiem: 'waga_kg: float' oraz
# 'wzrost_m: float', zwracającą wynik jako '-> float:'.
# Tworzymy funkcję przyjmującą wagę w kilogramach i wzrost w metrach.
# Wartości mogą zawierać część dziesiętną, np. 80.0 kg i 1.80 m.
# Wynikiem będzie liczba BMI, a nie ocena stanu zdrowia.
def oblicz_bmi(waga_kg: float, wzrost_m: float) -> float:

    # Instrukcja warunkowa 'if' zabezpiecza funkcję przed nieprawidłowymi danymi za pomocą dwóch warunków
    # połączonych słowem 'or' (LUB):
    # Warunek 1: 'waga_kg <= 0' – sprawdza znakiem '<=' (mniejsze lub równe), czy waga wynosi zero lub jest
    # liczbą ujemną.
    # Warunek 2: 'wzrost_m <= 0' – sprawdza znakiem '<=', czy wzrost wynosi zero lub jest liczbą ujemną
    # (chroni to program przed dzieleniem przez zero!).
    # Operator or daje True, gdy chociaż jeden warunek jest spełniony. Przykład: waga 80, wzrost 0
    # uruchamia ochronę.
    # Dzielnie przez zero wywołałoby błąd, dlatego nie dopuszczamy do wzoru nieprawidłowych wartości.
    if waga_kg <= 0 or wzrost_m <= 0:

        # Podwójne wcięcie (8 spacji). Jeśli którykolwiek z warunków jest spełniony, słowo 'raise' przerywa
        # funkcję i rzuca wyjątek 'ValueError'.
        # Instrukcja raise przerywa zwykłe wykonywanie funkcji i zgłasza błąd.
        # ValueError oznacza, że wartość wejściowa nie spełnia ustalonych zasad.
        # Tekst wewnątrz nawiasu jest komunikatem wyjaśniającym przyczynę.
        raise ValueError("Waga i wzrost muszą być większe od zera!")

    # Pojedyncze wcięcie (4 spacje). Obliczamy wskaźnik BMI według wzoru matematycznego: waga podzielona
    # przez wzrost do kwadratu.
    # 1. '(wzrost_m ** 2)' – podwójna gwiazdka '**' oznacza w Pythonie POTĘGOWANIE. Podnosimy 'wzrost_m' do
    # potęgi 2 (czyli mnożymy wzrost przez wzrost).
    # 2. 'waga_kg / ...' – pojedynczy ukośnik '/' dzieli wagę przez wyliczony kwadrat wzrostu.
    # 3. 'round(..., 2)' – zaokrągla otrzymany ułamek do 2 miejsc po kropce, a słowo 'return' zwraca gotowy
    # wynik.
    # Dla wagi 80 kg i wzrostu 1.80 m mianownik wyniesie 1.80 * 1.80 = 3.24.
    # Dzielimy 80 przez 3.24 i otrzymujemy około 24.691..., a round(..., 2) daje 24.69.
    # Przykład dotyczy obliczenia wskaźnika; nie służy do oceny zdrowia ani do diagnozy.
    return round(waga_kg / (wzrost_m ** 2), 2)

# Pierwszy test: sprawdzamy standardowe obliczenie dla wagi 80 kg i wzrostu 1.80 m.
# Tworzymy test o nazwie test_prawidlowe_bmi.
# Ta nazwa opisuje sprawdzany przypadek: prawidlowe bmi.
# Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
def test_prawidlowe_bmi():

    # 80 podzielone przez (1.80 ** 2), czyli 80 / 3.24 daje 24.691358... Po zaokrągleniu do 2 miejsc
    # oczekujemy dokładnie 24.69.
    # Instrukcja assert sprawdza, czy podany warunek jest prawdziwy.
    # Tutaj porównujemy: oblicz_bmi(80, 1.80) == 24.69.
    # Jeżeli wynik będzie False, Python zgłosi AssertionError.
    # Jeśli warunek jest prawdziwy, skrypt wykonuje następne instrukcje bez dodatkowego komunikatu.
    assert oblicz_bmi(80, 1.80) == 24.69

# Drugi test: sprawdzamy poprawność zaokrąglania w górę.
# Tworzymy test o nazwie test_zaokraglenie.
# Ta nazwa opisuje sprawdzany przypadek: zaokraglenie.
# Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
def test_zaokraglenie():

    # Dla 70 kg i 1.75 m dokładny wynik dzielenia to 22.85714... Ponieważ trzecia cyfra po kropce to 7,
    # funkcja 'round' musi zaokrąglić końcówkę '.85' w górę do '.86'.
    # Instrukcja assert sprawdza, czy podany warunek jest prawdziwy.
    # Tutaj porównujemy: oblicz_bmi(70, 1.75) == 22.86.
    # Jeżeli wynik będzie False, Python zgłosi AssertionError.
    # Jeśli warunek jest prawdziwy, skrypt wykonuje następne instrukcje bez dodatkowego komunikatu.
    assert oblicz_bmi(70, 1.75) == 22.86

# Trzeci test: sprawdzamy, jak w 'pytest' przetestować rzucanie błędu przy wzroście równym zero.
# Tworzymy test o nazwie test_wzrost_zero_rzuca_blad.
# Ta nazwa opisuje sprawdzany przypadek: wzrost zero rzuca blad.
# Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
def test_wzrost_zero_rzuca_blad():

    # Konstrukcja 'with pytest.raises(ValueError):' otwiera blok testujący awarie.
    # Informuje on pytest: "Wewnątrz tego wcięcia celowo wywołam błędne dane. Jeśli funkcja rzuci wyjątek
    # ValueError – zalicz test na zielono!".
    # To odwrotność zwykłego testu poprawnej liczby: tutaj prawidłowym zachowaniem jest zgłoszenie błędu.
    # Jeśli funkcja nie zgłosi ValueError, pytest oznaczy test jako nieudany.
    with pytest.raises(ValueError):

        # Podwójne wcięcie (8 spacji). Wywołujemy funkcję podając wagę 80 oraz zerowy wzrost 0.
        # Celowo wywołujemy funkcję z niepoprawną wartością, aby sprawdzić zachowanie przy błędzie.
        # Oczekujemy wyjątku ValueError; otaczający blok assertRaises lub pytest.raises przechwyci go w
        # teście.
        # Dzięki temu nie traktujemy spodziewanego odrzucenia danych jako awarii testu.
        oblicz_bmi(80, 0)

# Czwarty test: sprawdzamy, czy podanie ujemnej wagi również zostanie zablokowane wyjątkiem ValueError.
# Tworzymy test o nazwie test_ujemna_waga_rzuca_blad.
# Ta nazwa opisuje sprawdzany przypadek: ujemna waga rzuca blad.
# Podczas uruchomienia testów funkcja zostanie wykonana, a asercja oceni wynik.
def test_ujemna_waga_rzuca_blad():

    # Ponownie otwieramy pułapkę na wyjątek 'ValueError'.
    # W tym bloku oczekujemy wyjątku określonego typu.
    # Jeśli funkcja zgłosi ten wyjątek, pytest uzna test za poprawny.
    # Jeśli wyjątek nie wystąpi, test nie przejdzie.
    # To odwrotność zwykłego testu poprawnej liczby: tutaj prawidłowym zachowaniem jest zgłoszenie błędu.
    # Jeśli funkcja nie zgłosi ValueError, pytest oznaczy test jako nieudany.
    with pytest.raises(ValueError):

        # Wywołujemy funkcję z ujemną wagą -70 oraz poprawnym wzrostem 1.75.
        # Celowo wywołujemy funkcję z niepoprawną wartością, aby sprawdzić zachowanie przy błędzie.
        # Oczekujemy wyjątku ValueError; otaczający blok assertRaises lub pytest.raises przechwyci go w
        # teście.
        # Dzięki temu nie traktujemy spodziewanego odrzucenia danych jako awarii testu.
        oblicz_bmi(-70, 1.75)
