# Task Manager - Projekt zaliczeniowy

Aplikacja do zarządzania zadaniami napisana w Pythonie z Flask. Projekt na zaliczenie przedmiotu "Programowanie w Pythonie" na Uniwersytecie Łódzkim.

## Co robi aplikacja

- Rejestracja i logowanie użytkowników
- Dodawanie, edytowanie i usuwanie zadań
- Oznaczanie zadań jako ukończone/nieukończone
- Ustawianie priorytetów zadań (wysoki, średni, niski)
- Filtrowanie zadań po priorytecie i statusie
- Wyszukiwanie zadań po tytule

## Użyte technologie

- Python 3.11
- Flask (framework webowy)
- SQLite (baza danych)
- HTML, CSS, JavaScript
- Bootstrap (do stylowania)
- Docker (do uruchamiania)

## Jak uruchomić

### Opcja 1: Bezpośrednio w Pythonie

1. Zainstaluj wymagane pakiety:
   ```bash
   pip install -r requirements.txt
   ```

2. Uruchom aplikację:
   ```bash
   python app/app.py
   ```

3. Otwórz przeglądarkę i idź na `http://localhost:5000`

### Opcja 2: Z Docker (jeśli masz zainstalowany)

```bash
docker-compose up --build
```

Potem idź na `http://localhost:5000`

## Testy

Aplikacja ma kilka testów

Żeby uruchomić testy:
```bash
python -m pytest -v
```

Testy sprawdzają:
- Czy można tworzyć użytkowników i zadania
- Czy hasła są poprawnie hashowane
- Czy API działa

## Pliki w projekcie

```
├── app.py                 # główny plik z aplikacją
├── main.py               # jakiś inny plik (nie używany)
├── requirements.txt      # pakiety do zainstalowania
├── docker-compose.yml    # do uruchamiania z docker
├── templates/            # szablony HTML
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   └── profile.html
├── static/               # CSS i JavaScript
│   ├── css/style.css
│   └── js/app.js
└── tests/                # testy
    ├── test_models.py
    ├── test_auth.py
    ├── test_api.py
    └── test_views.py
```

## Uwagi

- Aplikacja używa SQLite jako bazy danych (pliki w folderze `instance/`)
- Hasła są hashowane przed zapisaniem
- Wszystkie strony wymagają logowania (oprócz logowania i rejestracji)

## Autor

Szymon Zakrzewski
Projekt zaliczeniowy - Programowanie w Pythonie
Uniwersytet Łódzki, 2024
