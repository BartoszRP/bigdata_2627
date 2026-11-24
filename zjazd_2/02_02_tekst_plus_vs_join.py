# Wczytujemy moduł 'time' do obsługi stopera.
# Sklejanie napisów: pętla a join()
# Wczytujemy wbudowany moduł time, z którego skorzystamy przy mierzeniu czasu.
# time.perf_counter() daje odczyt dokładnego zegara do mierzenia odstępów czasu.
# Różnica dwóch odczytów pokaże czas trwania fragmentu programu w sekundach.
import time

# Tworzymy zmienną 'liczba_slow' równą 200_000 (dwieście tysięcy).
# Przypisujemy wartość 200000 do zmiennej liczba_slow.
# Znak = zapisuje wartość; do sprawdzania równości służy operator ==.
liczba_slow = 200_000

# Tworzymy listę 'slowa': jednoelementową listę zawierającą napis '["python"]' mnożymy gwiazdką '*' przez
# 'liczba_slow' (200 000).
# W Pythonie pomnożenie listy przez liczbę powiela jej zawartość, dając listę z 200 tysiącami słów
# "python".
# Mnożenie listy przez liczbę powtarza jej elementy. Dostajemy 200 000 odniesień do tego samego napisu
# "python".
# To prosty sposób na stworzenie dużych danych testowych bez przepisywania słowa wiele razy.
slowa = ["python"] * liczba_slow

# Włączamy stoper i zapisujemy czas startu w zmiennej 'start'.
# Uruchamiamy pomiar czasu: odczytujemy aktualną wartość zegara.
# Zapisujemy ją do zmiennej start, aby później odjąć odczyt końcowy.
# Nie jest to czas bieżącej godziny, lecz licznik służący do pomiaru odstępów.
start = time.perf_counter()

# Tworzymy zmienną 'wynik_wolny' i przypisujemy do niej pusty napis '""' (dwa cudzysłowy obok siebie bez
# żadnego znaku w środku).
# Tworzymy pusty napis, od którego rozpoczniemy sklejanie.
# W każdej iteracji będzie do niego dopisywany kolejny fragment tekstu.
wynik_wolny = ""

# Pętla 'for' przechodzi kolejno przez każde słowo z listy 'slowa' (wykona dokładnie 200 000 obrotów).
# W każdym obrocie aktualne słowo trafia do zmiennej 's'. Dwukropek ':' otwiera wnętrze pętli.
for s in slowa:

    # Wcięcie (4 spacje). Operator '+=' dokleja do zmiennej 'wynik_wolny' słowo 's' połączone plusem '+' ze
    # spacją '" "'.
    # DLACZEGO TO JEST BŁĄD WYDAJNOŚCIOWY? W Pythonie napisy (typ str) są NIEMUTOWALNE (niezmienne – raz
    # utworzonego napisu w pamięci RAM nie da się edytować ani wydłużyć!).
    # Dlatego przy KAŻDYM z 200 000 obrotów pętli Python musi:
    # 1. Zniszczyć stary napis.
    # 2. Zarezerwować nowy, odrobinę większy kawałek pamięci.
    # 3. Przekopiować literka po literce wszystkie dotychczas sklejone słowa w nowe miejsce i dopisać na
    # końcu nowe słowo!
    # W każdej iteracji dołączamy słowo i spację. Wynik zaczyna się od "python ", potem "python python ",
    # itd.
    # Częste sklejanie bardzo długich napisów może wymagać tworzenia nowych obiektów i kopiowania danych.
    wynik_wolny += s + " "

# Po zakończeniu pętli (brak wcięcia) obliczamy czas trwania ('time.perf_counter() - start') i wypisujemy
# go z dokładnością do 4 miejsc po kropce (':.4f').
# Litera f przed cudzysłowem tworzy f-string: tekst może zawierać aktualne wartości zmiennych.
# Elementy wpisane w nawiasy klamrowe {} są zastępowane wartościami lub wynikami wyrażeń.
# Jeśli wewnątrz klamer jest np. :.4f, liczba zostanie pokazana z czterema miejscami po kropce.
print(f"Sklejanie przez '+=' : {time.perf_counter() - start:.4f} s")

# Włączamy stoper na nowo.
# Uruchamiamy pomiar czasu: odczytujemy aktualną wartość zegara.
# Zapisujemy ją do zmiennej start, aby później odjąć odczyt końcowy.
# Nie jest to czas bieżącej godziny, lecz licznik służący do pomiaru odstępów.
start = time.perf_counter()

# Wywołujemy wyrażenie '" ".join(slowa)' i zapisujemy wynik w zmiennej 'wynik_szybki'. Jak czytać ten zapis
# znak po znaku?
# 1. '" "' – napis w cudzysłowie przed kropką to nasz "klej" (tutaj pojedyncza spacja), który zostanie
# wstawiony pomiędzy każde dwa sklejane słowa.
# 2. '.join(slowa)' – po kropce wywołujemy metodę 'join' (połącz) i w nawiasie okrągłym przekazujemy jej
# całą listę 'slowa'.
# DLACZEGO TO JEST BŁYSKAWICZNE? Metoda '.join()' najpierw w jednym przebiegu liczy sumaryczną długość
# wszystkich 200 000 słów,
# rezerwuje docelowy blok pamięci RAM TYLKO JEDEN RAZ i od razu wpisuje tam wszystkie słowa bez żadnego
# kopiowania!
# Metoda join łączy wszystkie elementy jednym separatorem, tutaj pojedynczą spacją.
# Uwaga: wynik join nie ma końcowej spacji, a wynik pętli += ma ją. Porównując wydajność, trzeba też
# uwzględniać tę różnicę w wyniku.
wynik_szybki = " ".join(slowa)

# Wypisujemy czas działania metody '.join()' – różnica prędkości jest ogromna!
# Litera f przed cudzysłowem tworzy f-string: tekst może zawierać aktualne wartości zmiennych.
# Elementy wpisane w nawiasy klamrowe {} są zastępowane wartościami lub wynikami wyrażeń.
# Jeśli wewnątrz klamer jest np. :.4f, liczba zostanie pokazana z czterema miejscami po kropce.
print(f"Sklejanie przez join : {time.perf_counter() - start:.4f} s")
