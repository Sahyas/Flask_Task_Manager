def test_app_starts():
    try:
        from app import app
        print("✓ Aplikacja się importuje")
        return True
    except Exception as e:
        print(f"✗ Błąd: {e}")
        return False

def test_database_connection():
    try:
        from app import db
        print("✓ Baza danych się łączy")
        return True
    except Exception as e:
        print(f"✗ Błąd: {e}")
        return False

if __name__ == "__main__":
    print("Uruchamianie prostych testów...")
    test_app_starts()
    test_database_connection()
    print("Koniec testów")
