
# Importujemy moduł webdriver z biblioteki Selenium.
# Moduł webdriver umożliwia automatyczne sterowanie przeglądarką internetową.
# Udostępnia narzędzia pozwalające m.in. otwierać strony, wyszukiwać
# elementy HTML, klikać przyciski oraz wprowadzać tekst do formularzy.
from selenium import webdriver


# Importujemy klasę Keys z modułu selenium.webdriver.common.keys.
# Klasa Keys zawiera stałe reprezentujące specjalne klawisze klawiatury,
# takie jak ENTER, TAB, ESCAPE czy BACKSPACE.
# Stałe te można przekazywać do metody send_keys(), aby symulować
# naciskanie odpowiednich klawiszy w przeglądarce.
from selenium.webdriver.common.keys import Keys


# Importujemy wbudowany moduł time języka Python.
# Moduł ten udostępnia funkcje związane z obsługą czasu.
# W programie wykorzystujemy funkcję sleep(), która wstrzymuje
# wykonywanie aktualnego wątku na określoną liczbę sekund.
import time


# Wywołujemy konstruktor webdriver.Chrome(), który tworzy nową
# sesję WebDriver i uruchamia przeglądarkę Google Chrome.
# Selenium komunikuje się z przeglądarką za pośrednictwem ChromeDriver.
# Utworzony obiekt zapisujemy w zmiennej driver.
# Obiekt ten udostępnia metody służące do sterowania przeglądarką,
# np. get(), find_element() oraz właściwości takie jak title.
driver = webdriver.Chrome()


# Wywołujemy funkcję sleep() z modułu time.
# Argument 1 określa czas wstrzymania wykonywania programu w sekundach.
# W tym przypadku program zostaje zatrzymany na 1 sekundę.
time.sleep(1)


# Wywołujemy metodę get() obiektu driver.
# Metoda get() nakazuje przeglądarce przejście pod wskazany adres URL.
# Argument "https://www.google.com/" jest łańcuchem znaków typu str,
# zawierającym pełny adres strony internetowej.
# Domyślnie metoda oczekuje na zakończenie ładowania dokumentu
# zgodnie ze strategią ładowania strony ustawioną w WebDriver.
driver.get("https://www.google.com/")


# Wywołujemy funkcję print(), która wypisuje dane w konsoli.
# Pierwszy argument 'Nazwa strony' jest tekstem wyświetlanym przed tytułem.
# Drugi argument driver.title odczytuje właściwość title obiektu driver.
# Właściwość ta zwraca tytuł aktualnie otwartej strony jako łańcuch znaków.
# Tytuł jest pobierany z elementu <title> znajdującego się w dokumencie HTML.
# Funkcja print() domyślnie oddziela przekazane argumenty spacją.
print('Nazwa strony', driver.title)


# Wywołujemy funkcję time.sleep() z argumentem 5.
# Wstrzymuje ona wykonywanie programu na 5 sekund.
# W tym czasie strona może wyświetlić komunikat dotyczący plików cookies.
# Samo sleep() nie sprawdza, czy komunikat rzeczywiście się pojawił.
time.sleep(5)


# Wywołujemy metodę find_element() na obiekcie driver.
# Metoda służy do wyszukania pojedynczego elementu HTML na stronie.
# Przyjmuje dwa argumenty określające sposób wyszukiwania elementu.
#
# Pierwszy argument 'id' określa strategię wyszukiwania.
# Oznacza, że Selenium ma odnaleźć element na podstawie atrybutu HTML id.
#
# Drugi argument 'L2AGLb' określa wartość szukanego identyfikatora.
# Selenium szuka więc elementu posiadającego atrybut id="L2AGLb".
# Na niektórych wersjach strony Google identyfikator ten jest
# przypisany do przycisku akceptowania plików cookies.
#
# Metoda zwraca obiekt WebElement reprezentujący znaleziony element HTML.
# Zwrócony obiekt przypisujemy do zmiennej button1_accept.
# Za pomocą tej zmiennej możemy wykonywać operacje na znalezionym elemencie.
# Jeśli element nie zostanie znaleziony, metoda zgłosi
# wyjątek NoSuchElementException.
button1_accept = driver.find_element('id', 'L2AGLb')


# Przekazujemy obiekt WebElement przechowywany w zmiennej
# button1_accept jako argument do funkcji print().
# Funkcja wypisuje w konsoli tekstową reprezentację tego obiektu.
# Reprezentacja zawiera informacje identyfikujące element
# w sesji WebDriver, a nie tekst widoczny na przycisku.
print(button1_accept)


# Wywołujemy metodę click() na obiekcie WebElement
# przechowywanym w zmiennej button1_accept.
# Metoda click() wykonuje symulowane kliknięcie wskazanego elementu HTML.
# Jeśli znaleziony element jest przyciskiem akceptacji cookies,
# kliknięcie uruchomi przypisane do niego działanie na stronie.
# Element musi być dostępny do interakcji, np. nie może być
# zasłonięty przez inny element.
button1_accept.click()


# Wywołujemy funkcję time.sleep() z argumentem 5.
# Wstrzymujemy wykonywanie programu na 5 sekund po kliknięciu przycisku.
# W tym czasie strona może przetworzyć akceptację plików cookies
# i zamknąć wyświetlane wcześniej okno.
time.sleep(5)


# Wywołujemy metodę find_element() w celu znalezienia pola wyszukiwania.
# Pierwszy argument 'name' określa sposób wyszukiwania elementu.
# Oznacza wyszukiwanie na podstawie atrybutu HTML name.
#
# Drugi argument 'q' określa wartość tego atrybutu.
# Selenium wyszukuje więc element posiadający atrybut name="q".
# Na stronie Google jest to zazwyczaj główne pole wpisywania zapytań.
#
# Metoda zwraca obiekt WebElement reprezentujący znalezione pole.
# Obiekt przypisujemy do zmiennej search_field.
# Dzięki temu możemy odwoływać się do pola wyszukiwania
# i wykonywać na nim operacje, np. wpisywanie tekstu.
search_field = driver.find_element('name', 'q')


# Wywołujemy metodę send_keys() na obiekcie WebElement
# przechowywanym w zmiennej search_field.
# Metoda send_keys() symuluje wprowadzanie znaków do wskazanego elementu.
# Argument "kot w butach" jest łańcuchem znaków typu str.
# Selenium przesyła podane znaki do znalezionego pola wyszukiwania.
# W efekcie tekst "kot w butach" zostaje wpisany do pola Google.
# Metoda nie zatwierdza automatycznie wyszukiwania klawiszem Enter.
search_field.send_keys("kot w butach")


# Wywołujemy funkcję time.sleep() z argumentem 10.
# Wstrzymuje ona wykonywanie programu na 10 sekund.
# W tym czasie wpisana fraza pozostaje w polu wyszukiwania,
# a strona może wyświetlać automatyczne podpowiedzi zapytań.
time.sleep(10)


# Wywołujemy metodę find_element() w celu znalezienia przycisku wyszukiwania.
# Pierwszy argument 'name' wskazuje, że element wyszukujemy
# na podstawie wartości atrybutu HTML name.
#
# Drugi argument 'btnK' określa wartość szukanego atrybutu.
# Selenium próbuje odnaleźć element posiadający name="btnK".
# W Google jest to zazwyczaj przycisk uruchamiający wyszukiwanie.
#
# Metoda zwraca obiekt WebElement reprezentujący znaleziony przycisk.
# Wynik przypisujemy do zmiennej search_field.
# Ponieważ zmienna search_field zawierała wcześniej obiekt pola tekstowego,
# nowe przypisanie zastępuje poprzednią referencję do tego elementu.
# Od tej chwili zmienna search_field wskazuje na przycisk wyszukiwania,
# a nie na pole, do którego wpisaliśmy tekst.
search_field = driver.find_element('name', 'btnK')


# Wywołujemy metodę send_keys() na obiekcie WebElement
# przechowywanym obecnie w zmiennej search_field.
# Argument Keys.ENTER jest stałą klasy Keys reprezentującą klawisz Enter.
# Selenium próbuje zasymulować naciśnięcie Enter na znalezionym elemencie.
#
# Ponieważ search_field wskazuje teraz na element name="btnK",
# klawisz Enter zostaje wysłany do przycisku wyszukiwania.
# Jeżeli element obsługuje tę akcję, może nastąpić zatwierdzenie
# formularza i rozpoczęcie wyszukiwania frazy "kot w butach".
# Działanie zależy od typu elementu HTML oraz obsługi klawiatury na stronie.
search_field.send_keys(Keys.ENTER)


# Wywołujemy funkcję sleep() z modułu time.
# Argument 10 oznacza wstrzymanie wykonywania programu na 10 sekund.
# W tym czasie przeglądarka może załadować i wyświetlić wyniki wyszukiwania.
time.sleep(10)
