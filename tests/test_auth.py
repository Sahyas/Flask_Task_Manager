
import pytest
from flask import url_for
from app.app import User, db


class TestUserRegistration:
    
    def test_registration_page_loads(self, client):
        response = client.get('/register')
        assert response.status_code == 200
        assert b'Rejestracja' in response.data
        assert b'username' in response.data
        assert b'email' in response.data
        assert b'password' in response.data
    
    def test_successful_registration(self, client):
        response = client.post('/register', data={
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'password123'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert 'Rejestracja zakończona sukcesem' in response.get_data(as_text=True)
        
        user = User.query.filter_by(username='newuser').first()
        assert user is not None
        assert user.email == 'newuser@example.com'
        assert user.check_password('password123')
    
    def test_registration_validation(self, client):
        response = client.post('/register', data={
            'username': '',
            'email': 'test@example.com',
            'password': 'password123'
        })
        assert 'Nazwa użytkownika musi mieć co najmniej 3 znaki' in response.get_data(as_text=True)
        
        response = client.post('/register', data={
            'username': 'ab',
            'email': 'test@example.com',
            'password': 'password123'
        })
        assert 'Nazwa użytkownika musi mieć co najmniej 3 znaki' in response.get_data(as_text=True)
        
        response = client.post('/register', data={
            'username': 'testuser',
            'email': 'invalid-email',
            'password': 'password123'
        })
        assert 'Podaj prawidłowy adres email' in response.get_data(as_text=True)
        
        response = client.post('/register', data={
            'username': 'testuser',
            'email': 'test@example.com',
            'password': '123'
        })
        assert 'Hasło musi mieć co najmniej 6 znaków' in response.get_data(as_text=True)
    
    def test_duplicate_username_registration(self, client, init_database):
        response = client.post('/register', data={
            'username': 'testuser',
            'email': 'different@example.com',
            'password': 'password123'
        })
        assert 'Nazwa użytkownika już istnieje' in response.get_data(as_text=True)
    
    def test_duplicate_email_registration(self, client, init_database):
        response = client.post('/register', data={
            'username': 'differentuser',
            'email': 'test@example.com',
            'password': 'password123'
        })
        assert 'Email już jest zarejestrowany' in response.get_data(as_text=True)


class TestUserLogin:
    
    def test_login_page_loads(self, client):
        response = client.get('/login')
        assert response.status_code == 200
        assert b'Logowanie' in response.data
        assert b'username' in response.data
        assert b'password' in response.data
    
    def test_successful_login(self, client, init_database):
        response = client.post('/login', data={
            'username': 'testuser',
            'password': 'testpass123'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert b'Witaj z powrotem, testuser!' in response.data
        assert b'Dashboard' in response.data or b'Moje Zadania' in response.data
    
    def test_login_validation(self, client):
        response = client.post('/login', data={
            'username': '',
            'password': ''
        })
        assert 'Wprowadź nazwę użytkownika i hasło' in response.get_data(as_text=True)
        
        response = client.post('/login', data={
            'username': 'nonexistent',
            'password': 'wrongpassword'
        })
        assert 'Nieprawidłowa nazwa użytkownika lub hasło' in response.get_data(as_text=True)
    
    def test_login_with_wrong_password(self, client, init_database):
        response = client.post('/login', data={
            'username': 'testuser',
            'password': 'wrongpassword'
        })
        assert 'Nieprawidłowa nazwa użytkownika lub hasło' in response.get_data(as_text=True)


class TestUserLogout:
    
    def test_logout_redirects_to_login(self, client, init_database):
        client.post('/login', data={
            'username': 'testuser',
            'password': 'testpass123'
        })
        
        response = client.get('/logout', follow_redirects=True)
        assert response.status_code == 200
        assert b'Logowanie' in response.data
    
    def test_logout_requires_login(self, client):
        response = client.get('/logout')
        assert response.status_code == 302


class TestProtectedRoutes:
    
    def test_dashboard_requires_login(self, client):
        response = client.get('/dashboard')
        assert response.status_code == 302
    
    def test_profile_requires_login(self, client):
        response = client.get('/profile')
        assert response.status_code == 302
    
    def test_api_tasks_require_login(self, client):
        response = client.get('/api/tasks')
        assert response.status_code == 302
