import csv
import json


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

def zapisz_raport(wydatki):
    raport = {}
    raport["liczba_wydatkow"] = len(wydatki) 
    raport["suma_wydatkow"] = suma_wydatkow(wydatki)
    raport["sredni_wydatek"] = sredni_wydatek(wydatki)
    raport["unikalne_kategorie"] = list(unikalne_kategorie(wydatki))
    raport["wydatki_wg_kategorii"] = wydatki_wedlug_kategorii(wydatki)
    raport["najdrozszy_wydatek"] = najdrozszy_wydatek(wydatki)

    with open("analizator_wydatkow/raport.json", "w", encoding='utf-8') as f:
        json.dump(raport, f, indent=4, ensure_ascii=False)

if __name__ == "__main__": 
    wydatki = wczytaj_wydatki("analizator_wydatkow/wydatki.csv")
    # print(wydatki) 
    # print(len(wydatki))
    # print(f"Suma wydatków: {suma_wydatkow(wydatki)}")
    # print(f"Średni wydatek: {sredni_wydatek(wydatki)}")
    # print(f"Najdroższy wydatek: {najdrozszy_wydatek(wydatki)}")
    # print(f"Unikalne kategorie: {unikalne_kategorie(wydatki)}")
    # print(f"Wydatki wg kategorii: {wydatki_wedlug_kategorii(wydatki)}")
    while True: 
        print("\n===== ANALIZATOR WYDATKÓW =====") 
        print("1. Wyświetl wszystkie wydatki") 
        print("2. Wyświetl sumę wydatków") 
        print("3. Wyświetl średni wydatek") 
        print("4. Wyświetl najdroższy wydatek") 
        print("5. Wyświetl unikalne kategorie") 
        print("6. Wyświetl wydatki wg kategorii") 
        print("7. Zapisz raport JSON") 
        print("0. Zakończ program") 
 
        wybor = input("Wybierz opcję: ") 
 
        if wybor == "1": 
            for wydatek in wydatki: 
                print(wydatek) 
 
        elif wybor == "2": 
            print("Suma wydatków:", 
                  suma_wydatkow(wydatki), "zł") 
            
        elif wybor == "3": 
                    print(f"Średni wydatek: {sredni_wydatek(wydatki)}")    
                    
        elif wybor == "4": 
                    print(f"Najdroższy wydatek: {najdrozszy_wydatek(wydatki)}")        
                       
        elif wybor == "5": 
                    print(f"Unikalne kategorie: {unikalne_kategorie(wydatki)}")
        
        elif wybor == "6": 
                    print(f"Wydatki wg kategorii: {wydatki_wedlug_kategorii(wydatki)}")
                    
        elif wybor == "7": 
            zapisz_raport(wydatki)
            print("Raport zapisany do pliku raport.json")
            
        elif wybor == "0": 
            print("Koniec programu") 
            break 
 
        else: 
            print("Niepoprawna opcja")  