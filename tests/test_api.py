
import pytest
import json
from app.app import Task, db


class TestTasksAPI:
    
    def test_get_tasks_unauthorized(self, client):
        response = client.get('/api/tasks')
        assert response.status_code == 302
    
    def test_get_tasks_authorized(self, client, init_database, auth_headers):
        response = client.get('/api/tasks', headers=auth_headers)
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 2
        
        task = data[0]
        assert 'id' in task
        assert 'title' in task
        assert 'description' in task
        assert 'priority' in task
        assert 'completed' in task
        assert 'created_at' in task
        assert 'updated_at' in task
    
    def test_create_task_unauthorized(self, client, sample_task_data):
        response = client.post('/api/tasks', 
                             data=json.dumps(sample_task_data),
                             content_type='application/json')
        assert response.status_code == 302
    
    def test_create_task_authorized(self, client, init_database, auth_headers, sample_task_data):
        response = client.post('/api/tasks',
                             data=json.dumps(sample_task_data),
                             content_type='application/json',
                             headers=auth_headers)
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == sample_task_data['title']
        assert data['description'] == sample_task_data['description']
        assert data['priority'] == sample_task_data['priority']
        
        task = Task.query.filter_by(title=sample_task_data['title']).first()
        assert task is not None
        assert task.user_id is not None
    
    def test_create_task_validation(self, client, init_database, auth_headers):
        response = client.post('/api/tasks',
                             data=json.dumps({'title': '', 'description': 'Test'}),
                             content_type='application/json',
                             headers=auth_headers)
        assert response.status_code == 400
        assert b'Title cannot be empty' in response.data
    
    def test_update_task_unauthorized(self, client, init_database):
        _, _, task1, _, _ = init_database
        response = client.put(f'/api/tasks/{task1.id}',
                            data=json.dumps({'title': 'Updated Task'}),
                            content_type='application/json')
        assert response.status_code == 302
    
    def test_update_task_authorized(self, client, init_database, auth_headers):
        _, _, task1, _, _ = init_database
        update_data = {
            'title': 'Updated Task Title',
            'description': 'Updated description',
            'priority': 'low',
            'completed': True
        }
        
        response = client.put(f'/api/tasks/{task1.id}',
                            data=json.dumps(update_data),
                            content_type='application/json',
                            headers=auth_headers)
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == update_data['title']
        assert data['description'] == update_data['description']
        assert data['priority'] == update_data['priority']
        assert data['completed'] == update_data['completed']
        
        updated_task = db.session.get(Task, task1.id)
        assert updated_task.title == update_data['title']
        assert updated_task.completed == update_data['completed']
    
    def test_update_task_validation(self, client, init_database, auth_headers):
        _, _, task1, _, _ = init_database
        
        response = client.put(f'/api/tasks/{task1.id}',
                            data=json.dumps({'title': ''}),
                            content_type='application/json',
                            headers=auth_headers)
        assert response.status_code == 400
        assert b'Title cannot be empty' in response.data
    
    def test_update_nonexistent_task(self, client, init_database, auth_headers):
        response = client.put('/api/tasks/99999',
                            data=json.dumps({'title': 'Updated'}),
                            content_type='application/json',
                            headers=auth_headers)
        assert response.status_code == 404
    
    def test_delete_task_unauthorized(self, client, init_database):
        _, _, task1, _, _ = init_database
        response = client.delete(f'/api/tasks/{task1.id}')
        assert response.status_code == 302
    
    def test_delete_task_authorized(self, client, init_database, auth_headers):
        _, _, task1, _, _ = init_database
        task_id = task1.id
        
        response = client.delete(f'/api/tasks/{task_id}', headers=auth_headers)
        assert response.status_code == 204
        
        deleted_task = db.session.get(Task, task_id)
        assert deleted_task is None
    
    def test_delete_nonexistent_task(self, client, init_database, auth_headers):
        response = client.delete('/api/tasks/99999', headers=auth_headers)
        assert response.status_code == 404
    
    def test_toggle_task_unauthorized(self, client, init_database):
        _, _, task1, _, _ = init_database
        response = client.post(f'/api/tasks/{task1.id}/toggle')
        assert response.status_code == 302
    
    def test_toggle_task_authorized(self, client, init_database, auth_headers):
        _, _, task1, _, _ = init_database
        original_status = task1.completed
        
        response = client.post(f'/api/tasks/{task1.id}/toggle', headers=auth_headers)
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['completed'] == (not original_status)
        
        toggled_task = db.session.get(Task, task1.id)
        assert toggled_task.completed == (not original_status)
    
    def test_user_cannot_access_other_user_tasks(self, client, init_database, auth_headers):
        _, _, _, _, other_user_task = init_database
        
        response = client.get(f'/api/tasks/{other_user_task.id}', headers=auth_headers)
        assert response.status_code == 404
        
        response = client.put(f'/api/tasks/{other_user_task.id}',
                            data=json.dumps({'title': 'Hacked'}),
                            content_type='application/json',
                            headers=auth_headers)
        assert response.status_code == 404
        
        response = client.delete(f'/api/tasks/{other_user_task.id}', headers=auth_headers)
        assert response.status_code == 404
