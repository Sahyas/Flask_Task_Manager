
import pytest
import tempfile
import os
from app.app import app, db, User, Task


@pytest.fixture
def client():
    db_fd, app.config['DATABASE'] = tempfile.mkstemp()
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{app.config["DATABASE"]}'
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    
    with app.app_context():
        db.create_all()
        with app.test_client() as client:
            yield client
    
    os.close(db_fd)
    os.unlink(app.config['DATABASE'])


@pytest.fixture
def init_database():
    with app.app_context():
        db.drop_all()
        db.create_all()
        
        test_user = User(username='testuser', email='test@example.com')
        test_user.set_password('testpass123')
        db.session.add(test_user)
        
        test_user2 = User(username='testuser2', email='test2@example.com')
        test_user2.set_password('testpass123')
        db.session.add(test_user2)
        
        db.session.commit()
        
        task1 = Task(
            title='Test Task 1',
            description='This is a test task',
            priority='high',
            user_id=test_user.id
        )
        task2 = Task(
            title='Test Task 2',
            description='Another test task',
            priority='medium',
            completed=True,
            user_id=test_user.id
        )
        task3 = Task(
            title='Other User Task',
            description='Task by another user',
            priority='low',
            user_id=test_user2.id
        )
        
        db.session.add(task1)
        db.session.add(task2)
        db.session.add(task3)
        db.session.commit()
        
        yield test_user, test_user2, task1, task2, task3


@pytest.fixture
def auth_headers(client, init_database):
    test_user, _, _, _, _ = init_database
    
    response = client.post('/login', data={
        'username': 'testuser',
        'password': 'testpass123'
    }, follow_redirects=True)
    
    return {'Cookie': response.headers.get('Set-Cookie', '')}


@pytest.fixture
def sample_task_data():
    return {
        'title': 'Sample Task',
        'description': 'This is a sample task for testing',
        'priority': 'medium',
        'due_date': '2024-12-31T23:59'
    }
