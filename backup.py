import sqlite3
import os

def backup_database():
    if os.path.exists('instance/task_manager.db'):
        import shutil
        shutil.copy('instance/task_manager.db', 'backup.db')
        print("Backup utworzony!")
    else:
        print("Baza danych nie istnieje")

if __name__ == "__main__":
    backup_database()
