from wydatki import suma_wydatkow 
from wydatki import sredni_wydatek 
from wydatki import najdrozszy_wydatek 
from wydatki import unikalne_kategorie 
from wydatki import wydatki_wedlug_kategorii


wydatki_testowe = [ 
    { 
        "nazwa": "Chleb", 
        "kategoria": "Zywnosc", 
        "kwota": 10 
    }, 
    { 
        "nazwa": "Mleko", 
        "kategoria": "Zywnosc", 
        "kwota": 5 
    }, 
    { 
        "nazwa": "Bilet", 
        "kategoria": "Transport", 
        "kwota": 15 
    } 
]

def test_suma_wydatkow():
    # Arrange - przygotowanie danych 
    oczekiwany_wynik = 30 
 
    # Act - wykonanie funkcji 
    wynik = suma_wydatkow(wydatki_testowe) 
 
    # Assert - sprawdzenie wyniku 
    assert wynik == oczekiwany_wynik
    
def test_sredni_wydatek():
    # Arrange - przygotowanie danych 
    oczekiwany_wynik = 10 
 
    # Act - wykonanie funkcji 
    wynik = sredni_wydatek(wydatki_testowe) 
 
    # Assert - sprawdzenie wyniku 
    assert wynik == oczekiwany_wynik

def test_najdrozszy_wydatek():
    # Arrange - przygotowanie danych 
    oczekiwany_wynik = { 
        "nazwa": "Bilet", 
        "kategoria": "Transport", 
        "kwota": 15 
    } 
 
    # Act - wykonanie funkcji 
    wynik = najdrozszy_wydatek(wydatki_testowe) 
 
    # Assert - sprawdzenie wyniku 
    assert wynik == oczekiwany_wynik

def test_unikalne_kategorie():
    # Arrange - przygotowanie danych 
    oczekiwany_wynik = {"Zywnosc", "Transport"} 
 
    # Act - wykonanie funkcji 
    wynik = unikalne_kategorie(wydatki_testowe) 
 
    # Assert - sprawdzenie wyniku 
    assert wynik == oczekiwany_wynik    
    
def test_wydatki_wedlug_kategorii():
    # Arrange - przygotowanie danych 
    oczekiwany_wynik = {
    "Zywnosc": 15,
    "Transport": 15
}
 
    # Act - wykonanie funkcji 
    wynik = wydatki_wedlug_kategorii(wydatki_testowe) 
 
    # Assert - sprawdzenie wyniku 
    assert wynik == oczekiwany_wynik
    
def test_suma_pustej_listy_wydatkow():
    # Arrange - przygotowanie danych 
    pusta_lista = [] 
    oczekiwany_wynik = 0 
 
    # Act - wykonanie funkcji 
    wynik = suma_wydatkow(pusta_lista) 
 
    # Assert - sprawdzenie wyniku 
    assert wynik == oczekiwany_wynik
    
def test_srednia_pustej_listy_wydatkow():
    # Arrange - przygotowanie danych 
    pusta_lista = [] 
    oczekiwany_wynik = 0 
 
    # Act - wykonanie funkcji 
    wynik = sredni_wydatek(pusta_lista) 
 
    # Assert - sprawdzenie wyniku 
    assert wynik == oczekiwany_wynik
    

# analizator_wydatkow/test_wydatki.py::test_suma_wydatkow PASSED [ 14%]                                                                                                                              
# analizator_wydatkow/test_wydatki.py::test_sredni_wydatek PASSED [ 28%]                                                                                                                              
# analizator_wydatkow/test_wydatki.py::test_najdrozszy_wydatek PASSED [ 42%]                                                                                                                          
# analizator_wydatkow/test_wydatki.py::test_unikalne_kategorie PASSED [ 57%]                                                                                                                          
# analizator_wydatkow/test_wydatki.py::test_wydatki_wedlug_kategorii PASSED [ 71%]                                                                                                                    
# analizator_wydatkow/test_wydatki.py::test_suma_pustej_listy_wydatkow PASSED [ 85%]                                                                                                                  
# analizator_wydatkow/test_wydatki.py::test_srednia_pustej_listy_wydatkow PASSED [100%]                                                                                                               