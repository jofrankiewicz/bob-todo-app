import pytest
import json
from app import app, db
from models import Todo

@pytest.fixture
def client():
    """Create a test client for the Flask application."""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()

@pytest.fixture
def sample_todo():
    """Sample todo data for testing."""
    return {
        'title': 'Test Todo',
        'description': 'This is a test todo',
        'completed': False
    }

class TestHealthEndpoint:
    """Test cases for health check endpoint."""
    
    def test_health_check(self, client):
        """Test health check endpoint returns correct status."""
        response = client.get('/api/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert 'message' in data

class TestGetTodos:
    """Test cases for GET /api/todos endpoint."""
    
    def test_get_empty_todos(self, client):
        """Test getting todos when database is empty."""
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 0
    
    def test_get_todos_with_data(self, client, sample_todo):
        """Test getting todos when database has data."""
        # Create a todo first
        client.post('/api/todos', 
                   data=json.dumps(sample_todo),
                   content_type='application/json')
        
        # Get all todos
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]['title'] == sample_todo['title']
        assert data[0]['description'] == sample_todo['description']
        assert data[0]['completed'] == sample_todo['completed']
        assert 'id' in data[0]
        assert 'created_at' in data[0]
    
    def test_get_multiple_todos(self, client):
        """Test getting multiple todos."""
        # Create multiple todos
        todos = [
            {'title': 'Todo 1', 'description': 'First todo'},
            {'title': 'Todo 2', 'description': 'Second todo'},
            {'title': 'Todo 3', 'description': 'Third todo'}
        ]
        
        for todo in todos:
            client.post('/api/todos',
                       data=json.dumps(todo),
                       content_type='application/json')
        
        # Get all todos
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data) == 3

class TestGetSingleTodo:
    """Test cases for GET /api/todos/<id> endpoint."""
    
    def test_get_existing_todo(self, client, sample_todo):
        """Test getting a specific todo that exists."""
        # Create a todo
        create_response = client.post('/api/todos',
                                     data=json.dumps(sample_todo),
                                     content_type='application/json')
        created_todo = json.loads(create_response.data)
        todo_id = created_todo['id']
        
        # Get the specific todo
        response = client.get(f'/api/todos/{todo_id}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == todo_id
        assert data['title'] == sample_todo['title']
    
    def test_get_nonexistent_todo(self, client):
        """Test getting a todo that doesn't exist."""
        response = client.get('/api/todos/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'

class TestCreateTodo:
    """Test cases for POST /api/todos endpoint."""
    
    def test_create_todo_success(self, client, sample_todo):
        """Test successfully creating a new todo."""
        response = client.post('/api/todos',
                              data=json.dumps(sample_todo),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert 'id' in data
        assert data['title'] == sample_todo['title']
        assert data['description'] == sample_todo['description']
        assert data['completed'] == sample_todo['completed']
        assert 'created_at' in data
    
    def test_create_todo_minimal(self, client):
        """Test creating a todo with only required fields."""
        minimal_todo = {'title': 'Minimal Todo'}
        response = client.post('/api/todos',
                              data=json.dumps(minimal_todo),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == minimal_todo['title']
        assert data['description'] == ''
        assert data['completed'] == False
    
    def test_create_todo_missing_title(self, client):
        """Test creating a todo without required title field."""
        invalid_todo = {'description': 'No title'}
        response = client.post('/api/todos',
                              data=json.dumps(invalid_todo),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert 'Title is required' in data['error']
    
    def test_create_todo_empty_data(self, client):
        """Test creating a todo with empty data."""
        response = client.post('/api/todos',
                              data=json.dumps({}),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_todo_no_json(self, client):
        """Test creating a todo without JSON content type."""
        response = client.post('/api/todos',
                              data='not json')
        assert response.status_code == 400
    
    def test_create_todo_with_completed_true(self, client):
        """Test creating a todo that is already completed."""
        completed_todo = {
            'title': 'Already Done',
            'description': 'This was done before creation',
            'completed': True
        }
        response = client.post('/api/todos',
                              data=json.dumps(completed_todo),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['completed'] == True

class TestUpdateTodo:
    """Test cases for PUT /api/todos/<id> endpoint."""
    
    def test_update_todo_all_fields(self, client, sample_todo):
        """Test updating all fields of a todo."""
        # Create a todo
        create_response = client.post('/api/todos',
                                     data=json.dumps(sample_todo),
                                     content_type='application/json')
        created_todo = json.loads(create_response.data)
        todo_id = created_todo['id']
        
        # Update the todo
        updated_data = {
            'title': 'Updated Title',
            'description': 'Updated description',
            'completed': True
        }
        response = client.put(f'/api/todos/{todo_id}',
                             data=json.dumps(updated_data),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == todo_id
        assert data['title'] == updated_data['title']
        assert data['description'] == updated_data['description']
        assert data['completed'] == updated_data['completed']
    
    def test_update_todo_partial(self, client, sample_todo):
        """Test partially updating a todo (only some fields)."""
        # Create a todo
        create_response = client.post('/api/todos',
                                     data=json.dumps(sample_todo),
                                     content_type='application/json')
        created_todo = json.loads(create_response.data)
        todo_id = created_todo['id']
        
        # Update only completed status
        update_data = {'completed': True}
        response = client.put(f'/api/todos/{todo_id}',
                             data=json.dumps(update_data),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['completed'] == True
        assert data['title'] == sample_todo['title']  # Unchanged
        assert data['description'] == sample_todo['description']  # Unchanged
    
    def test_update_todo_toggle_completed(self, client, sample_todo):
        """Test toggling the completed status of a todo."""
        # Create a todo
        create_response = client.post('/api/todos',
                                     data=json.dumps(sample_todo),
                                     content_type='application/json')
        created_todo = json.loads(create_response.data)
        todo_id = created_todo['id']
        
        # Toggle to completed
        response = client.put(f'/api/todos/{todo_id}',
                             data=json.dumps({'completed': True}),
                             content_type='application/json')
        assert response.status_code == 200
        assert json.loads(response.data)['completed'] == True
        
        # Toggle back to incomplete
        response = client.put(f'/api/todos/{todo_id}',
                             data=json.dumps({'completed': False}),
                             content_type='application/json')
        assert response.status_code == 200
        assert json.loads(response.data)['completed'] == False
    
    def test_update_nonexistent_todo(self, client):
        """Test updating a todo that doesn't exist."""
        update_data = {'title': 'Updated'}
        response = client.put('/api/todos/999',
                             data=json.dumps(update_data),
                             content_type='application/json')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'
    
    def test_update_todo_empty_data(self, client, sample_todo):
        """Test updating a todo with empty data (should succeed, no changes)."""
        # Create a todo
        create_response = client.post('/api/todos',
                                     data=json.dumps(sample_todo),
                                     content_type='application/json')
        created_todo = json.loads(create_response.data)
        todo_id = created_todo['id']
        
        # Update with empty data
        response = client.put(f'/api/todos/{todo_id}',
                             data=json.dumps({}),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        # Data should remain unchanged
        assert data['title'] == sample_todo['title']
        assert data['description'] == sample_todo['description']

class TestDeleteTodo:
    """Test cases for DELETE /api/todos/<id> endpoint."""
    
    def test_delete_existing_todo(self, client, sample_todo):
        """Test deleting a todo that exists."""
        # Create a todo
        create_response = client.post('/api/todos',
                                     data=json.dumps(sample_todo),
                                     content_type='application/json')
        created_todo = json.loads(create_response.data)
        todo_id = created_todo['id']
        
        # Delete the todo
        response = client.delete(f'/api/todos/{todo_id}')
        assert response.status_code == 204
        assert response.data == b''
        
        # Verify it's deleted
        get_response = client.get(f'/api/todos/{todo_id}')
        assert get_response.status_code == 404
    
    def test_delete_nonexistent_todo(self, client):
        """Test deleting a todo that doesn't exist."""
        response = client.delete('/api/todos/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'
    
    def test_delete_multiple_todos(self, client):
        """Test deleting multiple todos."""
        # Create multiple todos
        todo_ids = []
        for i in range(3):
            todo = {'title': f'Todo {i}'}
            response = client.post('/api/todos',
                                  data=json.dumps(todo),
                                  content_type='application/json')
            todo_ids.append(json.loads(response.data)['id'])
        
        # Delete all todos
        for todo_id in todo_ids:
            response = client.delete(f'/api/todos/{todo_id}')
            assert response.status_code == 204
        
        # Verify all are deleted
        response = client.get('/api/todos')
        data = json.loads(response.data)
        assert len(data) == 0

class TestIntegrationScenarios:
    """Integration test scenarios covering complete workflows."""
    
    def test_complete_crud_workflow(self, client):
        """Test a complete CRUD workflow."""
        # Create
        todo = {'title': 'Integration Test', 'description': 'Testing CRUD'}
        create_response = client.post('/api/todos',
                                     data=json.dumps(todo),
                                     content_type='application/json')
        assert create_response.status_code == 201
        todo_id = json.loads(create_response.data)['id']
        
        # Read
        read_response = client.get(f'/api/todos/{todo_id}')
        assert read_response.status_code == 200
        
        # Update
        update_response = client.put(f'/api/todos/{todo_id}',
                                     data=json.dumps({'completed': True}),
                                     content_type='application/json')
        assert update_response.status_code == 200
        assert json.loads(update_response.data)['completed'] == True
        
        # Delete
        delete_response = client.delete(f'/api/todos/{todo_id}')
        assert delete_response.status_code == 204
    
    def test_todo_ordering(self, client):
        """Test that todos are returned in correct order (newest first)."""
        # Create todos with slight delay
        todos = []
        for i in range(3):
            todo = {'title': f'Todo {i}'}
            response = client.post('/api/todos',
                                  data=json.dumps(todo),
                                  content_type='application/json')
            todos.append(json.loads(response.data))
        
        # Get all todos
        response = client.get('/api/todos')
        data = json.loads(response.data)
        
        # Verify newest is first
        assert data[0]['title'] == 'Todo 2'
        assert data[1]['title'] == 'Todo 1'
        assert data[2]['title'] == 'Todo 0'
    
    def test_data_persistence(self, client, sample_todo):
        """Test that data persists across operations."""
        # Create a todo
        create_response = client.post('/api/todos',
                                     data=json.dumps(sample_todo),
                                     content_type='application/json')
        todo_id = json.loads(create_response.data)['id']
        
        # Perform multiple reads
        for _ in range(3):
            response = client.get(f'/api/todos/{todo_id}')
            assert response.status_code == 200
            data = json.loads(response.data)
            assert data['title'] == sample_todo['title']

# Made with Bob
