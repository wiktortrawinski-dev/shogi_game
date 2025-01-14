sour# Projekt na zaliczenie z przedmiotu PIPR w semestrze zimowym 2024 - Shogi - Wiktor Trawiński

## Cel:
Zaimplementowanie aplikacji pozwalającej na turowe rozegranie między dwoma graczami rozgrywki w japońskie szachy Shogi.

## Opis:
Aplikacja powinna blokować niedozwolone ruchy, pozwalać na zbijanie, promocję pionów oraz wykładanie na planszę pionów już zbitych. Ponad to aplikacja pomiedzy rozgrywkami powinna prowadzić statystykę top 10 najdłuższych rozgrywek wraz z ich datą ich rozegrania.

## Struktura programu:
### Plik piece.py
Zawiera klasy związane z odpowiednimi figurami występującymi w grze shogi.

**Klasa Piece** -> jest to klasa abstrakcyjna, której nie wykorzystuję bezpośrednio do tworzenia elementów, lecz jest ona klasą, po której dziedziczą wszystkie klasy związane z figurami.

**Pozostałe klasy** -> wszystkie mają podobną strukturę i służą do tworzenia różnych rodzajów pionów. Dzięki temu każdy pion wie dokładnie gdzie może się poruszyć zgodnie ze swoim rodzajem.

### Plik player.py
Zawiera klasy związane z graczem.

**Klasa Player** -> klasa typu DTO (data transfer object), która służy do przechowywania imienia gracza oraz kierunku, w którym poruszają sie jego figury.

**Klasa Direction** -> dziedziczy po klasie enum i dzięki niej łatwiej i przejrzyściej mogę wprowadzać dane liczbowe związane z kierunkiem poruszania się figur na planszy.

### Plik bag.py
Zawiera klasę związaną z "torbami" na zbite piony.

**Klasa GameBag** -> służy do przetrzymywania ilości zbitych przez właściciela (objekt klasy Player) figur oraz pomaga z wyrzuceniem ich na plaszę przy pomocy reprezentacyjnych figur, które potem kopiuję.

### Plik board.py
Zawiera klasę planszy do gry.

**Klasa GameBoard** -> odpowiada za przetrzymywanie informacji, gdzie znajdują się figury na planszy, sprawdzanie czy dany ruch jest możliwy do wykonania oraz za samo poruszanie się poprzez zmianę pozycji piona w macierzy. Pozwala też na wykonanie promocji oraz na jej cofnięcie, sprawdza czy jest ona możliwa lub obowiązkowa.
    
### Plik game.py
Zawiera klasę gry.

**Klasa Game** -> odpowiada za wizualne przedstawienie planszy, toreb, imion graczy oraz wiadomości. Służy też do kontaktu z użytkownikiem przy pomocy kliknięć myszy, które przekłada na pozycję kliknięcia na planszy, a potem przekazuje tę informację do objektów klasy GameBoard lub GameBag, które wykonują odpowiednie ruchy. To ona inicjuje grę i odpowiada za jej zakończenie i zapis danych do pliku.
    
## Instrukcja użytkowania:
1. Sklonuj repozytorium Shogi przy pomocy komendy:

    `git clone` 

2. Stwórz wirtualne środowisko:

    `pip install virtual env` - instalacja wymaganej paczki

    `python<wersja> -m venv <nazwa środowiska>` - stworzenie środowiska

3. Aktywuj wirtualne środowisko:

    `source <nazwa środowiska>/bin/activate` - aktywacja środowiska

4. Zainstaluj wymagane biblioteki z pliku requirements.txt:

    `pip install -r requirements.txt`

5. Odpal program wpisując do termianala polecenie wraz z dwoma imionami graczy:

    `python main.py <imię pierwszego gracza> <imię drugiego gracza>`

6. Grę rozgrywa się turowo, o aktualnej turze informuje kolor imienia gracza (czerwony to gracz aktywny). Piony wybiera się przy pomocy myszy, wszystkie komunikaty wyświetlają się na górze okna, a aktualnie wybrany pion jest wizualnie pokazany poprzez zmianę koloru pola, na którym się znajduje.
7. Rozgrywki są zapisywane automatycznie w pliku results.txt. Aby zobaczyć top 10 najdłuższych rozgrywek należy otworzyć plik top_10.txt

## Refleksje
Temat projektu był bardzo ciekawy, wyzwaniem był brak znajomości zasad gry, którą miałem zaprogramować.
Pracę zacząłem od zastanowienia się czego tak naprawdę potrzebuję, aby taka gra mogła się odbyć.
Oczywistymi klasami, które wymyśliłem na początku były klasa Player, Piece i GameBoard.
W czasie zapoznawania się zarówno z mechaniką gry jak i sposobem działania modułu pygame zdecydowałem się na dodanie klasy Bag dla ułatwienia przechowywania zbitych figur.
Klasa Game została stworzona, aby skumulować rysowanie, odpalanie oraz rozgrywanie partii do jednej klasy.
Niestety z powodu zmiany konwencji część wcześniej napisanego kodu musiała zostać w dużym stopniu przerobiona tak, aby zgrywała się z nowo stworzonymi klasami.
Mylące były też zasady, których znalazłem kilka wersji, lecz postanowiłem się trzymać polskiej wikipedii podlinkowanej wraz z tematem.
Niestety nie udało mi się zaimplementować wszystkich funkcjonalności m.in.: gra może zakończyc się tylko przez zbicie króla, nie przez powtórzenie ruchów, lecz jest to na tyle rzadki przypadek, że nie powinien wpłynąć on na rozgrywkę.
Z powodu ilości zmian potrzebnych do wprowadzenia, nie zaimplementowałem również ograniczenia przy wyrzucaniu piona na planszę tj. zasada, że pion nie może matować króla.
