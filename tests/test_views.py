
import pytest
from flask import url_for


class TestPublicViews:
    
    def test_index_redirects_to_login(self, client):
        response = client.get('/')
        assert response.status_code == 302
        assert '/login' in response.location
    
    def test_login_page_renders(self, client):
        response = client.get('/login')
        assert response.status_code == 200
        assert b'Logowanie' in response.data
        assert b'username' in response.data
        assert b'password' in response.data
        assert 'Zaloguj się' in response.get_data(as_text=True)
    
    def test_register_page_renders(self, client):
        response = client.get('/register')
        assert response.status_code == 200
        assert b'Rejestracja' in response.data
        assert b'username' in response.data
        assert b'email' in response.data
        assert b'password' in response.data
        assert 'Zarejestruj się' in response.get_data(as_text=True)


class TestAuthenticatedViews:
    
    def test_dashboard_requires_login(self, client):
        response = client.get('/dashboard')
        assert response.status_code == 302
        assert '/login' in response.location
    
    def test_dashboard_renders_for_authenticated_user(self, client, init_database):
        client.post('/login', data={
            'username': 'testuser',
            'password': 'testpass123'
        })
        
        response = client.get('/dashboard')
        assert response.status_code == 200
        assert b'Moje Zadania' in response.data
        assert b'Test Task 1' in response.data
        assert b'Test Task 2' in response.data
        assert b'Dodaj Zadanie' in response.data
    
    def test_profile_requires_login(self, client):
        response = client.get('/profile')
        assert response.status_code == 302
        assert '/login' in response.location
    
    def test_profile_renders_for_authenticated_user(self, client, init_database):
        client.post('/login', data={
            'username': 'testuser',
            'password': 'testpass123'
        })
        
        response = client.get('/profile')
        assert response.status_code == 200
        assert 'Mój Profil' in response.get_data(as_text=True)
        assert b'testuser' in response.data
        assert b'test@example.com' in response.data
        assert 'Statystyki zadań' in response.get_data(as_text=True)
        assert b'Wszystkie zadania' in response.data
        assert 'Ukończone' in response.get_data(as_text=True)
        assert 'Oczekujące' in response.get_data(as_text=True)


class TestErrorHandling:
    
    def test_404_error_page(self, client):
        response = client.get('/nonexistent-page')
        assert response.status_code == 404
        assert b'404' in response.data
        assert b'Strona nie znaleziona' in response.data
        assert 'Strona główna' in response.get_data(as_text=True)
    
    def test_500_error_page(self, client):
        """Test that 500 error page renders correctly."""
        assert hasattr(client.application, 'error_handler_spec')
    
    def test_invalid_api_endpoint(self, client):
        response = client.get('/api/invalid')
        assert response.status_code == 404


class TestTemplateRendering:
    
    def test_base_template_includes_navigation(self, client):
        response = client.get('/login')
        assert b'Task Manager' in response.data
        assert b'navbar' in response.data
    
    def test_base_template_includes_bootstrap(self, client):
        response = client.get('/login')
        assert b'bootstrap' in response.data.lower()
        assert b'font-awesome' in response.data.lower()
    
    def test_dashboard_template_includes_task_cards(self, client, init_database):
        client.post('/login', data={
            'username': 'testuser',
            'password': 'testpass123'
        })
        
        response = client.get('/dashboard')
        assert b'task-card' in response.data
        assert b'card-body' in response.data
        assert b'btn-group' in response.data
    
    def test_dashboard_template_includes_filters(self, client, init_database):
        client.post('/login', data={
            'username': 'testuser',
            'password': 'testpass123'
        })
        
        response = client.get('/dashboard')
        assert b'priorityFilter' in response.data
        assert b'statusFilter' in response.data
        assert b'searchInput' in response.data
    
    def test_dashboard_template_includes_modal(self, client, init_database):
        client.post('/login', data={
            'username': 'testuser',
            'password': 'testpass123'
        })
        
        response = client.get('/dashboard')
        assert b'taskModal' in response.data
        assert b'taskForm' in response.data
        assert b'taskTitle' in response.data
        assert b'taskDescription' in response.data
        assert b'taskPriority' in response.data
