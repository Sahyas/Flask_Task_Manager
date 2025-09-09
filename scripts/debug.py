import os
from app import app, db, User, Task

def debug_database():
    print("=== DEBUG BAZY DANYCH ===")
    
    users = User.query.all()
    print(f"Liczba użytkowników: {len(users)}")
    for user in users:
        print(f"  - {user.username} ({user.email})")
    
    tasks = Task.query.all()
    print(f"Liczba zadań: {len(tasks)}")
    for task in tasks:
        print(f"  - {task.title} (priorytet: {task.priority}, ukończone: {task.completed})")
    
    print("=== KONIEC DEBUG ===")

def debug_config():
    print("=== DEBUG KONFIGURACJI ===")
    print(f"SECRET_KEY: {app.config.get('SECRET_KEY', 'BRAK')}")
    print(f"DATABASE_URI: {app.config.get('SQLALCHEMY_DATABASE_URI', 'BRAK')}")
    print(f"DEBUG: {app.debug}")
    print("=== KONIEC DEBUG ===")

if __name__ == "__main__":
    with app.app_context():
        debug_config()
        debug_database()
