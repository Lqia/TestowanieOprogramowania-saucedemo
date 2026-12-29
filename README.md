# Testy automatyczne Sauce Demo - Selenium, pytest, POM

Projekt zaliczeniowy z przedmiotu Testowanie oprogramowania. Zestaw zawiera 24 zautomatyzowane przypadki testowe dla aplikacji demo **Sauce Demo** (`https://www.saucedemo.com`), napisane w Pythonie z uzyciem Selenium WebDriver, `pytest` i wzorca Page Object Model.

## 1. Opis aplikacji i zakresu testow

**Sauce Demo** to publiczna aplikacja sklepu internetowego przygotowana do cwiczen z automatyzacji testow. Udostepnia kilka kont testowych, m.in. `standard_user`, `locked_out_user` i `problem_user`, katalog z 6 produktami, koszyk oraz formularz zamowienia.

### Zakres testow
- **REQ-01 - Logowanie i wylogowanie:** logowanie poprawnym kontem, blokada zablokowanego konta, bledne lub puste dane oraz wylogowanie przez menu boczne.
- **REQ-02 - Katalog produktow i sortowanie:** domyslna lista 6 produktow A-Z i wszystkie 4 tryby sortowania: `az`, `za`, `lohi`, `hilo`.
- **REQ-03 - Koszyk:** dodawanie i usuwanie produktow, licznik na ikonie koszyka i wartosci brzegowe liczby pozycji: `0`, `1`, `6`.
- **REQ-04 - Zamowienie:** walidacja formularza danych dostawy, minimalna dlugosc pol, sprawdzenie kwoty netto, podatku 8% i sumy koncowej oraz finalizacja zakupu E2E.
- **REQ-05 - Bezpieczenstwo i zgadywanie bledow:** wejscie na `/inventory.html` bez sesji, proba zamowienia z pustym koszykiem (`DEF-01`) oraz sortowanie na koncie `problem_user` (`DEF-02`).

Poza zakresem: testy wydajnosciowe, widok mobilny i zewnetrzne linki social media w stopce.

## 2. Struktura projektu

Kod jest rozdzielony na warstwy zgodnie z Page Object Model: obiekty stron, dane testowe oraz same testy.

```text
saucedemo-tests/
├── pyproject.toml              # ustawienia pytest, pythonpath, markery, xfail_strict
├── requirements.txt            # wersje selenium, pytest i pytest-html
├── README.md                   # dokumentacja, plan testow, macierz i defekty
├── reports/
│   └── report.html             # wygenerowany raport HTML z testow
├── screenshots/                # zrzuty ekranu zapisywane przy bledzie testu
├── src/
│   ├── config.py               # BASE_URL, TIMEOUT, WINDOW_SIZE
│   ├── browser.py              # create_browser() dla firefox, chrome i edge
│   ├── pages/                  # obiekty stron bez asercji i time.sleep()
│   │   ├── __init__.py
│   │   ├── base_page.py        # otwieranie strony, czekanie na MARKER, find/click/fill
│   │   ├── components.py       # Header: menu boczne, wylogowanie, ikona koszyka
│   │   ├── login_page.py       # logowanie poprawne i bledne
│   │   ├── inventory_page.py   # katalog, sortowanie Select, dodawanie produktow
│   │   ├── cart_page.py        # lista w koszyku, usuwanie, przejscie do checkoutu
│   │   └── checkout_page.py    # 3 kroki zamowienia: Info, Overview, Complete
│   └── testdata/               # dane testowe poza logika testow
│       ├── __init__.py
│       ├── accounts.py         # konta demo, stale produktowe, load_csv()
│       ├── login_cases.csv     # przypadki negatywne dla logowania, separator ';'
│       └── checkout_cases.csv  # przypadki negatywne EP dla formularza dostawy, separator ';'
└── tests/                      # testy bez By, find_element, driver.get i WebDriverWait
    ├── conftest.py             # opcje CLI, fixture driver i stron, haki i screenshoty
    ├── test_login.py           # TC-01..TC-08, REQ-01
    ├── test_inventory.py       # TC-09..TC-12, REQ-02
    ├── test_cart.py            # TC-13..TC-16, REQ-03
    ├── test_checkout.py        # TC-17..TC-21, REQ-04
    └── test_error_guessing.py  # TC-22..TC-24, REQ-05
```

### Glowne zalozenia
- **Dziedziczenie i kompozycja:** strony dziedzicza podstawowe metody po `BasePage`, a wspolny gorny pasek `Header` jest wpinany przez `self.header`.
- **Osobne metody na sukces i blad:** `LoginPage.log_in()` zwraca `InventoryPage`, natomiast `LoginPage.log_in_expecting_failure()` zostaje na `LoginPage` i zwraca `self`.
- **Tylko jawne czekanie:** `implicitly_wait(0)` i `WebDriverWait` z `expected_conditions`, bez `time.sleep()`.
- **Stabilne lokalizatory:** atrybuty `id`, `data-test` oraz krotkie selektory CSS trzymane jako krotki w stalych klas stron.
- **Niezaleznosc testow:** kazdy test dostaje nowa przegladarke z fixture `driver` o zakresie `function`, zamykana przez `driver.quit()`.

## 3. Instalacja i uruchomienie

Wymagania: Python 3.12+ oraz zainstalowany Firefox, Chrome lub Edge. Domyslna przegladarka to Firefox, a sterownik pobiera automatycznie Selenium Manager.

### Srodowisko w Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Komendy uruchomienia
```powershell
# Pelny zestaw testow w Firefoksie z widocznym oknem
python -m pytest -v

# Pelny zestaw w trybie headless i zapis raportu HTML do jednego pliku
python -m pytest --headless -v --html=reports/report.html --self-contained-html

# Szybki zestaw smoke - 4 najwazniejsze testy, ok. 20-25 s
python -m pytest -m smoke -v

# Tylko testy zgadywania bledow
python -m pytest -m error_guessing --headless -v

# Uruchomienie na innej przegladarce: firefox, chrome lub edge
python -m pytest --browser chrome --headless

# Pokaz automatycznego zrzutu ekranu przy bledzie na DEF-01
python -m pytest --runxfail -k test_empty_cart_checkout_should_be_blocked --headless --html=reports/demo_fail.html --self-contained-html
```

## 4. Plan testow i techniki projektowania

W projekcie uzyto 4 technik projektowania testow:
1. **Podzial na klasy rownowaznosci / EP:** logowanie z blednymi danymi po jednym blednym polu na przypadek w `TC-02` - `TC-06`, 4 opcje sortowania katalogu oraz walidacja 3 pol formularza dostawy w `TC-19` - `TC-21`. Dodatkowo w `TC-07` sprawdzono priorytet walidacji przy pustym formularzu.
2. **Analiza wartosci brzegowych / AWB:** liczba produktow w koszyku `0`, `1` i `6` oraz minimalna dlugosc pol formularza dostawy: `0` znakow to blad, `1` znak przechodzi.
3. **Przejscia miedzy stanami:** cykl sesji `wylogowany -> zalogowany -> wylogowany` oraz zmiany koszyka `2 -> 1 -> 0` produktow.
4. **Zgadywanie bledow:** hipoteza obalona `TC-22` dziala jako zwykly test regresji, a potwierdzone defekty `TC-23` i `TC-24` sa oznaczone `@pytest.mark.xfail` przy `xfail_strict = true`.

## 5. Przypadki testowe: TC-01 - TC-24

| ID | REQ | Cel testu | Warunki wstepne | Kroki testowe | Dane testowe | Oczekiwany rezultat | Wynik |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | REQ-01 | Poprawne logowanie, `smoke` | Otwarta strona logowania | 1. Wpisz login i haslo. 2. Kliknij `Login`. | `standard_user` / `secret_sauce` | Przekierowanie na `/inventory.html`, widoczne 6 produktow. | PASSED |
| **TC-02** | REQ-01 | Logowanie zablokowanym kontem, EP | Otwarta strona logowania | 1. Wpisz dane zablokowanego konta. 2. Kliknij `Login`. | `locked_out_user` / `secret_sauce` | Pozostanie na stronie logowania, komunikat: `Epic sadface: Sorry, this user has been locked out.` | PASSED |
| **TC-03** | REQ-01 | Logowanie z blednym haslem, EP | Otwarta strona logowania | 1. Wpisz poprawny login i zle haslo. 2. Kliknij `Login`. | `standard_user` / `bledne_haslo` | Komunikat: `Epic sadface: Username and password do not match any user in this service` | PASSED |
| **TC-04** | REQ-01 | Logowanie nieznanym loginem, EP | Otwarta strona logowania | 1. Wpisz nieznany login i poprawne haslo. 2. Kliknij `Login`. | `nieistniejacy_user` / `secret_sauce` | Komunikat: `Epic sadface: Username and password do not match any user in this service` | PASSED |
| **TC-05** | REQ-01 | Logowanie bez loginu, EP | Otwarta strona logowania | 1. Zostaw pusty login, wpisz haslo. 2. Kliknij `Login`. | `""` / `secret_sauce` | Komunikat: `Epic sadface: Username is required` | PASSED |
| **TC-06** | REQ-01 | Logowanie bez hasla, EP | Otwarta strona logowania | 1. Wpisz login, zostaw puste haslo. 2. Kliknij `Login`. | `standard_user` / `""` | Komunikat: `Epic sadface: Password is required` | PASSED |
| **TC-07** | REQ-01 | Pusty formularz logowania, priorytet walidacji | Otwarta strona logowania | 1. Zostaw oba pola puste. 2. Kliknij `Login`. | `""` / `""` | Komunikat: `Epic sadface: Username is required` | PASSED |
| **TC-08** | REQ-01 | Wylogowanie, przejscie stanow | Uzytkownik zalogowany w katalogu | 1. Otworz menu boczne. 2. Kliknij `Logout`. | Konto `standard_user` | Powrot na strone logowania, widoczny przycisk `Login`. | PASSED |
| **TC-09** | REQ-02 | Domyslny katalog A-Z, `smoke`, EP | Uzytkownik zalogowany w katalogu | 1. Odczytaj liste nazw produktow. | Domyslny stan katalogu `az` | Lista ma 6 produktow posortowanych rosnaco A-Z. | PASSED |
| **TC-10** | REQ-02 | Sortowanie nazw Z-A, EP | Uzytkownik zalogowany w katalogu | 1. Wybierz `za` z listy sortowania. 2. Odczytaj nazwy. | Opcja `za` | Nazwy posortowane malejaco Z-A. | PASSED |
| **TC-11** | REQ-02 | Sortowanie cen rosnaco, EP | Uzytkownik zalogowany w katalogu | 1. Wybierz `lohi` z listy sortowania. 2. Odczytaj ceny. | Opcja `lohi` | Ceny rosnaco, pierwszy produkt kosztuje `$7.99`. | PASSED |
| **TC-12** | REQ-02 | Sortowanie cen malejaco, EP | Uzytkownik zalogowany w katalogu | 1. Wybierz `hilo` z listy sortowania. 2. Odczytaj ceny. | Opcja `hilo` | Ceny malejaco, pierwszy produkt kosztuje `$49.99`. | PASSED |
| **TC-13** | REQ-03 | Pusty koszyk - AWB `0` produktow | Uzytkownik zalogowany, nic nie dodano | 1. Sprawdz licznik koszyka. 2. Otworz koszyk. | 0 produktow | Licznik rowny `0` i brak plakietki, lista w koszyku pusta. | PASSED |
| **TC-14** | REQ-03 | Dodanie 1 produktu - AWB `1`, `smoke` | Uzytkownik zalogowany w katalogu | 1. Dodaj `Sauce Labs Backpack`. 2. Otworz koszyk. | `Sauce Labs Backpack` | Licznik koszyka rowny `1`, w koszyku jest dokladnie ten produkt. | PASSED |
| **TC-15** | REQ-03 | Dodanie wszystkich produktow - AWB `6` | Uzytkownik zalogowany w katalogu | 1. Dodaj wszystkie 6 produktow. 2. Otworz koszyk. | Wszystkie 6 produktow | Licznik koszyka rowny `6`, w koszyku 6 pozycji. | PASSED |
| **TC-16** | REQ-03 | Usuwanie produktow, `2 -> 1 -> 0` | Uzytkownik zalogowany w katalogu | 1. Dodaj 2 produkty. 2. Otworz koszyk. 3. Usun kolejno oba. | `Sauce Labs Backpack`, `Sauce Labs Bike Light` | Po 1. usunieciu licznik `1` i 1 produkt, po 2. usunieciu licznik `0` i pusty koszyk. | PASSED |
| **TC-17** | REQ-04 | Pelny zakup E2E, `smoke` | Uzytkownik zalogowany w katalogu | 1. Dodaj 2 produkty. 2. Przejdz przez koszyk i Checkout. 3. Wpisz dane dostawy. 4. Sprawdz kwoty i kliknij `Finish`. | `$29.99` + `$9.99`; `Jan`, `Kowalski`, `00-001` | `Item total = $39.98`, `Tax = $3.20`, `Total = $43.18`, naglowek `Thank you for your order!`. | PASSED |
| **TC-18** | REQ-04 | Minimalna dlugosc pol - AWB `1` znak | Produkt `Sauce Labs Backpack` w koszyku, krok 1 Checkout | 1. Wpisz po 1 znaku w kazde pole. 2. Kliknij `Continue`. | `Sauce Labs Backpack`, `A`, `B`, `1` | Formularz zaakceptowany, przejscie do podsumowania z `Item total = $29.99`. | PASSED |
| **TC-19** | REQ-04 | Walidacja Checkout - brak imienia, EP | Produkt w koszyku, krok 1 Checkout | 1. Zostaw puste imie, wypelnij reszte. 2. Kliknij `Continue`. | `""`, `Kowalski`, `00-001` | Pozostanie na formularzu, komunikat: `Error: First Name is required` | PASSED |
| **TC-20** | REQ-04 | Walidacja Checkout - brak nazwiska, EP | Produkt w koszyku, krok 1 Checkout | 1. Zostaw puste nazwisko, wypelnij reszte. 2. Kliknij `Continue`. | `Jan`, `""`, `00-001` | Pozostanie na formularzu, komunikat: `Error: Last Name is required` | PASSED |
| **TC-21** | REQ-04 | Walidacja Checkout - brak kodu, EP | Produkt w koszyku, krok 1 Checkout | 1. Zostaw pusty kod, wypelnij reszte. 2. Kliknij `Continue`. | `Jan`, `Kowalski`, `""` | Pozostanie na formularzu, komunikat: `Error: Postal Code is required` | PASSED |
| **TC-22** | REQ-05 | Wejscie na `/inventory.html` bez logowania | Nowa sesja przegladarki | 1. Wejdz bezposrednio na `/inventory.html`. | Brak aktywnej sesji | Przekierowanie do logowania i komunikat: `Epic sadface: You can only access '/inventory.html' when you are logged in.` | PASSED |
| **TC-23** | REQ-05 | Checkout przy pustym koszyku | Uzytkownik zalogowany, pusty koszyk | 1. Otworz pusty koszyk. 2. Kliknij `Checkout`. | 0 produktow w koszyku | Oczekiwane pozostanie na `/cart.html`. Rzeczywistosc: przejscie do kroku 1, `DEF-01`. | XFAIL |
| **TC-24** | REQ-05 | Sortowanie Z-A na koncie `problem_user` | Zalogowano jako `problem_user` | 1. Wybierz opcje `za`. 2. Odczytaj kolejnosc nazw. | `problem_user` / `secret_sauce`, opcja `za` | Oczekiwana kolejnosc Z-A. Rzeczywistosc: zostaje A-Z, `DEF-02`. | XFAIL |

## 6. Macierz pokrycia: REQ <-> TC

| ID wymagania | Opis funkcjonalnosci | Powiazane przypadki | Liczba TC | Zautomatyzowane | Pokrycie |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **REQ-01** | Logowanie i wylogowanie | TC-01, TC-02, TC-03, TC-04, TC-05, TC-06, TC-07, TC-08 | 8 | 8 | 100% |
| **REQ-02** | Katalog produktow i sortowanie | TC-09, TC-10, TC-11, TC-12 | 4 | 4 | 100% |
| **REQ-03** | Zarzadzanie koszykiem | TC-13, TC-14, TC-15, TC-16 | 4 | 4 | 100% |
| **REQ-04** | Proces zamowienia | TC-17, TC-18, TC-19, TC-20, TC-21 | 5 | 5 | 100% |
| **REQ-05** | Bezpieczenstwo i zgadywanie bledow | TC-22, TC-23, TC-24 | 3 | 3 | 100% |
| **Razem** | **5 obszarow funkcjonalnych** | **TC-01 - TC-24** | **24** | **24** | **100%** |

## 7. Wyniki wykonania testow

- **Srodowisko:** Windows 11, Python 3.12.8, Selenium 4.55.0, pytest 9.2.0, pytest-html 4.2.0, Firefox 162.0.2 w trybie `--headless`.
- **Wynik pelnego uruchomienia:** 24 testy - 22 PASSED, 2 XFAIL, 0 FAILED, 0 ERROR. Calosc trwa ok. 2 min 15 s przy nowej przegladarce na kazdy test, a zestaw `-m smoke` ok. 23 s.
- **Raport HTML:** zapisany w jednym pliku [reports/report.html](reports/report.html).
- **Kryteria wyjscia:** 100% zaplanowanych przypadkow wykonanych, 0 FAILED i 0 ERROR, wykryte defekty opisane i oznaczone `xfail`.
- **Zrzuty ekranu przy bledzie:** hak `pytest_runtest_makereport` w `tests/conftest.py` przy porazce testu zapisuje PNG w folderze `screenshots/` i dokleja obrazek w base64 do raportu HTML.

## 8. Raporty defektow

### DEF-01: Koszyk - mozliwosc zlozenia zamowienia przy pustym koszyku
- **Powiazane wymaganie i przypadek:** `REQ-05`, `TC-23`, `tests/test_error_guessing.py::test_empty_cart_checkout_should_be_blocked`
- **Waznosc / Severity:** Wysoka, blad logiki sklepu
- **Priorytet / Priority:** Wysoki
- **Powtarzalnosc:** 100%, zawsze
- **Srodowisko:** Firefox 162, `https://www.saucedemo.com`, konto `standard_user`
- **Warunki wstepne:** Uzytkownik zalogowany, pusty koszyk.
- **Kroki reprodukcji:**
  1. Kliknij ikone koszyka w prawym gornym rogu (`/cart.html`).
  2. Kliknij przycisk `Checkout`.
  3. Wpisz dane `Jan`, `Kowalski`, `00-001` i kliknij `Continue`.
  4. Na podsumowaniu kliknij `Finish`.
- **Rezultat oczekiwany:** Przycisk `Checkout` przy pustym koszyku powinien byc zablokowany albo wyswietlac komunikat o braku produktow i zostawiac uzytkownika na `/cart.html`.
- **Rezultat rzeczywisty:** Aplikacja przechodzi przez cale zamowienie, pokazuje `Total: $0.00` i wyswietla `Thank you for your order!`.
- **Status w testach:** `@pytest.mark.xfail` przy `xfail_strict = true` - po naprawie test zglosi `XPASS`.

### DEF-02: Katalog - brak reakcji listy sortowania na koncie `problem_user`
- **Powiazane wymaganie i przypadek:** `REQ-05`, `TC-24`, `tests/test_error_guessing.py::test_problem_user_sort_z_to_a`
- **Waznosc / Severity:** Srednia, niedzialajace sortowanie dla czesci kont
- **Priorytet / Priority:** Sredni
- **Powtarzalnosc:** 100%, zawsze
- **Srodowisko:** Firefox 162, `https://www.saucedemo.com`, konto `problem_user`
- **Warunki wstepne:** Otwarta strona logowania aplikacji.
- **Kroki reprodukcji:**
  1. Zaloguj sie na `problem_user` / `secret_sauce`.
  2. Wybierz z listy sortowania `Name (Z to A)` czyli `za`.
- **Rezultat oczekiwany:** Produkty sortuja sie malejaco po nazwie, pierwszy element to `Test.allTheThings() T-Shirt (Red)`.
- **Rezultat rzeczywisty:** Kolejnosc sie nie zmienia, pierwszym produktem zostaje `Sauce Labs Backpack`. Uwaga: konto `problem_user` w Sauce Demo ma celowo wprowadzone bledy UI do cwiczen z wykrywania i raportowania defektow.
- **Status w testach:** `@pytest.mark.xfail` przy `xfail_strict = true`.

## 9. Stabilnosc testow i rozwiazane problemy

- **Animacja menu bocznego przy wylogowaniu:** po kliknieciu `#react-burger-menu-btn` panel wysuwa sie z opoznieniem CSS. Zamiast `time.sleep()` uzyto `EC.element_to_be_clickable` na `#logout_sidebar_link` w komponencie `Header`.
- **Izolacja koszyka i sesji:** Sauce Demo trzyma stan koszyka w pamieci przegladarki. Fixture `driver` o zakresie `function` daje czysta przegladarke w kazdym tescie, dzieki czemu wyniki sa powtarzalne.
- **Brak mieszania oczekiwan:** w `src/browser.py` ustawiono `driver.implicitly_wait(0)`, zeby nie kolidowalo z `WebDriverWait`.
