import csv


def wczytaj_wydatki(path):
    wydatki = []
    with open(path, 'r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        print(reader.fieldnames)
        for row in reader:
            row = {key.strip(): value.strip() for key, value in row.items()}
            row["kwota"] = float(row["kwota"])
            wydatki.append(row)
    return wydatki  

def suma_wydatkow(wydatki):
    suma = 0
    for wydatek in wydatki:
        suma += wydatek["kwota"]
    return suma
    
def sredni_wydatek(wydatki): 
    liczba_wydatkow = len(wydatki)
    if liczba_wydatkow == 0:
        return 0
    return suma_wydatkow(wydatki) / liczba_wydatkow

def najdrozszy_wydatek(wydatki): 
    if len(wydatki) == 0: 
        return None
    return max(wydatki, key=lambda x: x["kwota"])

def unikalne_kategorie(wydatki): 
    kategorie = set()
    for wydatek in wydatki:
        kategorie.add(wydatek["kategoria"])
    return kategorie

def wydatki_wedlug_kategorii(wydatki):

    wyniki = {}

    for wydatek in wydatki:

        # Pobieramy kategorię i kwotę
        kategoria = wydatek["kategoria"]
        kwota = wydatek["kwota"]

        # Jeżeli kategoria nie istnieje, tworzymy ją
        if kategoria not in wyniki:
            wyniki[kategoria] = 0

        # Dodajemy kwotę do dotychczasowej sumy
        wyniki[kategoria] += kwota

    return wyniki

if __name__ == "__main__": 
    wydatki = wczytaj_wydatki("analizator_wydatkow/wydatki.csv")
    print(wydatki) 
    print(len(wydatki))
    print(f"Suma wydatków: {suma_wydatkow(wydatki)}")
    print(f"Średni wydatek: {sredni_wydatek(wydatki)}")
    print(f"Najdroższy wydatek: {najdrozszy_wydatek(wydatki)}")
    print(f"Unikalne kategorie: {unikalne_kategorie(wydatki)}")
    print(f"Wydatki wg kategorii: {wydatki_wedlug_kategorii(wydatki)}")
    