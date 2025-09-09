
import pytest
from datetime import datetime
from app.app import User, Task, db


class TestUserModel:
    
    def test_user_creation(self, init_database):
        test_user, _, _, _, _ = init_database
        
        assert test_user.username == 'testuser'
        assert test_user.email == 'test@example.com'
        assert test_user.id is not None
    
    def test_password_hashing(self, init_database):
        test_user, _, _, _, _ = init_database
        
        test_user.set_password('newpassword')
        assert test_user.password_hash is not None
        assert test_user.password_hash != 'newpassword'
        
        assert test_user.check_password('newpassword') is True
        assert test_user.check_password('wrongpassword') is False
    
    def test_user_representation(self, init_database):
        test_user, _, _, _, _ = init_database
        assert str(test_user) == '<User testuser>'
    
    def test_user_relationships(self, init_database):
        test_user, _, task1, task2, _ = init_database
        
        assert len(test_user.tasks) == 2
        assert task1 in test_user.tasks
        assert task2 in test_user.tasks


class TestTaskModel:
    
    def test_task_creation(self, init_database):
        _, _, task1, task2, _ = init_database
        
        assert task1.title == 'Test Task 1'
        assert task1.description == 'This is a test task'
        assert task1.priority == 'high'
        assert task1.completed is False
        assert task1.user_id is not None
        assert task1.created_at is not None
        assert task1.updated_at is not None
        
        assert task2.completed is True
    
    def test_task_to_dict(self, init_database):
        _, _, task1, _, _ = init_database
        task_dict = task1.to_dict()
        
        assert isinstance(task_dict, dict)
        assert task_dict['title'] == task1.title
        assert task_dict['description'] == task1.description
        assert task_dict['priority'] == task1.priority
        assert task_dict['completed'] == task1.completed
        assert 'created_at' in task_dict
        assert 'updated_at' in task_dict
    
    def test_task_representation(self, init_database):
        _, _, task1, _, _ = init_database
        assert str(task1) == '<Task Test Task 1>'
    
    def test_task_user_relationship(self, init_database):
        test_user, _, task1, _, _ = init_database
        
        assert task1.user == test_user
        assert task1.user_id == test_user.id


class TestDatabaseOperations:
    
    def test_unique_username_constraint(self, init_database):
        with pytest.raises(Exception):
            duplicate_user = User(username='testuser', email='different@example.com')
            duplicate_user.set_password('password')
            db.session.add(duplicate_user)
            db.session.commit()
    
    def test_unique_email_constraint(self, init_database):
        with pytest.raises(Exception):
            duplicate_user = User(username='differentuser', email='test@example.com')
            duplicate_user.set_password('password')
            db.session.add(duplicate_user)
            db.session.commit()
    
    def test_task_cascade_delete(self, init_database):
        test_user, _, _, _, _ = init_database
        
        task_count_before = Task.query.count()
        user_task_count = len(test_user.tasks)
        
        db.session.delete(test_user)
        db.session.commit()
        
        task_count_after = Task.query.count()
        assert task_count_after == task_count_before - user_task_count
