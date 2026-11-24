# Wczytujemy bibliotekę 'pytest'.
# pytest: wiele przypadków testowych jednej funkcji
# Przed uruchomieniem tego pliku należy zainstalować pytest: python -m pip install pytest.
# Funkcje zaczynające się od test_ pytest rozpozna automatycznie.
import pytest

# Definiujemy funkcję 'czy_palindrom', która przyjmuje parametr tekstowy 'tekst: str' i zwraca wartość
# logiczną True lub False ('-> bool:').
# Słowo def tworzy funkcję o nazwie czy_palindrom.
# Funkcja sprawdza, czy napis można przeczytać jednakowo od lewej i prawej strony.
# Na przykład kajak jest palindromem, a python nie.
# Wszystkie linie należące do funkcji mają wcięcie względem def.
def czy_palindrom(tekst: str) -> bool:

    # Docstring wyjaśniający pojęcie palindromu.
    # Ten tekst to docstring: krótki opis przeznaczenia funkcji zapisany w potrójnym cudzysłowie.
    # Docstring można później wyświetlić np. za pomocą help().
    """Sprawdza, czy tekst czytany od tyłu jest taki sam (np. kajak)."""

    # Tworzymy zmienną 'czysty' i przypisujemy do niej ('=') oczyszczony napis wejściowy. Rozbijmy prawą
    # stronę kropka po kropce:
    # 1. 'tekst.lower()' – metoda '.lower()' z pustymi nawiasami zamienia wszystkie wielkie litery w
    # napisie na małe (np. "Kajak" zamienia na "kajak").
    # Robimy to, ponieważ dla komputera wielkie 'K' i małe 'k' to dwa zupełnie różne znaki i porównanie
    # "Kajak" z "kajaK" dałoby błędny wynik False!
    # 2. '.replace(" ", "")' – zaraz po '.lower()' wywołujemy po kropce metodę '.replace(stary, nowy)',
    # która znajduje w tekście wszystkie spacje '" "'
    # i zamienia je na pusty napis '""' (czyli skleja całe zdanie w jeden ciąg liter bez odstępów, np.
    # "kobyłamamałybok").
    # Dla "Kajak" metoda lower() daje "kajak". replace(" ", "") usuwa zwykłe spacje, ale nie wszystkie
    # znaki interpunkcyjne.
    # Dla "Kobyła ma mały bok" po usunięciu spacji otrzymamy ciąg, który można porównać ze swoją odwróconą
    # wersją.
    czysty = tekst.lower().replace(" ", "")

    # Zwracamy słowem 'return' wynik porównania ('==') dwóch napisów:
    # Po lewej stronie mamy nasz oczyszczony napis 'czysty' czytany normalnie od lewej do prawej.
    # Po prawej stronie mamy zapis 'czysty[::-1]'. Nawiasy kwadratowe z dwoma dwukropkami i minus jedynką
    # '[::-1]' to w Pythonie instrukcja wycinania (slicing):
    # - brak liczby przed pierwszym ':' oznacza "zacznij od początku napisu",
    # - brak liczby po pierwszym ':' oznacza "idź aż do końca napisu",
    # - liczba '-1' po drugim ':' oznacza "czytaj znaki krokiem o 1 wstecz (od końca do początku)".
    # Jeśli napis czytany od przodu jest identyczny ('==') z napisem czytanym wspak, funkcja zwraca True.
    # Notacja [::-1] tworzy napis w odwrotnej kolejności; "kot"[::-1] daje "tok".
    # Porównanie == zwraca True dla "kajak", ale False dla "python".
    # To rozwiązanie zachowuje polskie znaki i upraszcza tylko wielkość liter oraz zwykłe spacje.
    return czysty == czysty[::-1]

# Znak małpy '@' na początku linii uruchamia tzw. DEKORATOR – specjalną instrukcję rozszerzającą możliwości
# funkcji testowej znajdującej się pod spodem.
# '@pytest.mark.parametrize(' pozwala uruchomić jedną funkcję testową wielokrotnie dla całej listy różnych
# przykładów.
# Dekorator przekazuje kolejne pary danych do jednej funkcji testowej. Nie musimy pisać osobnej funkcji dla
# "kajak", "radar" i każdego następnego słowa.
# Pierwsza wartość z każdej pary trafi do parametru slowo; druga do oczekiwany_wynik.
@pytest.mark.parametrize(

    # Pierwszy argument dekoratora to napis w cudzysłowie '"slowo, oczekiwany_wynik"'.
    # Wewnątrz tego napisu po przecinku deklarujemy nazwy dwóch zmiennych, do których pytest będzie kolejno
    # podstawiał nasze dane testowe.
    "slowo, oczekiwany_wynik",

    # Po przecinku ',' otwieramy nawiasem kwadratowym '[' listę zestawów danych do przetestowania:
    [

        # Każdy element listy to nawias okrągły '(...)' (krotka / para wartości) zakończony przecinkiem
        # ',':
        # Pierwsza wartość w nawiasie trafi do zmiennej 'slowo', a druga (po przecinku) trafi do zmiennej
        # 'oczekiwany_wynik'.
        # Zestaw 1: proste słowo małymi literami -> oczekujemy True.
        ("kajak", True),

        # Zestaw 2: drugie proste słowo -> oczekujemy True.
        # Przygotowujemy przypadek testowy dla napisu 'radar'.
        # Oczekiwanym wynikiem jest True, czyli prawda.
        # pytest użyje tej pary w pojedynczym wywołaniu funkcji testowej.
        ("radar", True),

        # Zestaw 3: słowo z wielką literą -> sprawdza, czy działa metoda .lower().
        # Przygotowujemy przypadek testowy dla napisu 'Kajak'.
        # Oczekiwanym wynikiem jest True, czyli prawda.
        # pytest użyje tej pary w pojedynczym wywołaniu funkcji testowej.
        ("Kajak", True),

        # Zestaw 4: całe zdanie ze spacjami -> sprawdza, czy działa metoda .replace(" ", "").
        # Przygotowujemy przypadek testowy dla napisu 'Kobyła ma mały bok'.
        # Oczekiwanym wynikiem jest True, czyli prawda.
        # pytest użyje tej pary w pojedynczym wywołaniu funkcji testowej.
        ("Kobyła ma mały bok", True),

        # Zestaw 5: zwykłe słowo ("python" wspak to "nohtyp") -> oczekujemy False.
        # Przygotowujemy przypadek testowy dla napisu 'python'.
        # Oczekiwanym wynikiem jest False, czyli fałsz.
        # pytest użyje tej pary w pojedynczym wywołaniu funkcji testowej.
        ("python", False),

        # Zestaw 6: pusty napis "" czytany wspak nadal jest pustym napisem "" -> oczekujemy True.
        # Przygotowujemy przypadek testowy dla napisu ''.
        # Oczekiwanym wynikiem jest True, czyli prawda.
        # pytest użyje tej pary w pojedynczym wywołaniu funkcji testowej.
        # Pusty tekst jest tutaj umownym przypadkiem brzegowym: po odwróceniu nadal jest pusty, dlatego
        # porównanie daje True.
        ("", True),

    # Nawias kwadratowy zamykający ']' kończy listę zestawów danych.
    ],

# Nawias okrągły zamykający ')' kończy dekorator parametrize.
)

# Definiujemy funkcję testową 'test_palindromy'.
# W jej nawiasie okrągłym MUSIMY wpisać dokładnie te same nazwy parametrów ('slowo, oczekiwany_wynik'),
# które podaliśmy wyżej w pierwszym napisie dekoratora!
def test_palindromy(slowo, oczekiwany_wynik):

    # Wcięcie (4 spacje). Pytest wykona tę linijkę 6 razy (po jednym razie dla każdej pary z listy
    # powyżej).
    # Za każdym razem 'assert' sprawdza podwójnym znakiem '==', czy wynik wywołania 'czy_palindrom(slowo)'
    # jest równy wartości 'oczekiwany_wynik'.
    # Przy każdym uruchomieniu pytest pokaże osobny wynik dla kolejnego zestawu wejściowego; łatwiej
    # zobaczyć, który przypadek zawiódł.
    assert czy_palindrom(slowo) == oczekiwany_wynik
