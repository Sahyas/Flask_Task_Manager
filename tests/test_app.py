from app.app import app, db, User, Task

def test_basic():
    print("Testowanie podstawowych funkcji...")
    
    user = User(username="test", email="test@test.com")
    user.set_password("haslo123")
    print(f"Utworzono użytkownika: {user}")
    
    task = Task(title="Test zadanie", description="To jest test", priority="high")
    print(f"Utworzono zadanie: {task}")
    
    print("Test zakończony!")

if __name__ == "__main__":
    test_basic()
