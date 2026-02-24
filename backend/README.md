# Todo App - Flask Backend

A RESTful API backend for a simple todo application built with Flask and SQLite.

## Features

- ✅ Create, Read, Update, Delete (CRUD) operations for todos
- ✅ SQLite database for data persistence
- ✅ CORS enabled for frontend integration
- ✅ RESTful API design
- ✅ JSON request/response format

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. Navigate to the backend directory:
```bash
cd todo-app/backend
```

2. Create a virtual environment:
```bash
python3 -m venv venv
```

3. Activate the virtual environment:
- On macOS/Linux:
```bash
source venv/bin/activate
```
- On Windows:
```bash
venv\Scripts\activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Make sure your virtual environment is activated

2. Run the Flask application:
```bash
python app.py
```

3. The API will be available at: `http://localhost:5000`

## API Endpoints

### Get All Todos
```
GET /api/todos
```
Returns a list of all todos.

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false,
    "created_at": "2026-02-24T10:11:47Z"
  }
]
```

### Get Single Todo
```
GET /api/todos/<id>
```
Returns a specific todo by ID.

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-02-24T10:11:47Z"
}
```

**Response (404 Not Found):**
```json
{
  "error": "Todo not found"
}
```

### Create Todo
```
POST /api/todos
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-02-24T10:11:47Z"
}
```

### Update Todo
```
PUT /api/todos/<id>
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Buy groceries - Updated",
  "description": "Milk, eggs, bread, butter",
  "completed": true
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Buy groceries - Updated",
  "description": "Milk, eggs, bread, butter",
  "completed": true,
  "created_at": "2026-02-24T10:11:47Z"
}
```

### Delete Todo
```
DELETE /api/todos/<id>
```

**Response (204 No Content):**
No response body.

### Health Check
```
GET /api/health
```

**Response (200 OK):**
```json
{
  "status": "healthy",
  "message": "Todo API is running"
}
```

## Database Schema

### Todo Table

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique identifier |
| title | VARCHAR(200) | NOT NULL | Todo title |
| description | TEXT | NULLABLE | Optional description |
| completed | BOOLEAN | DEFAULT FALSE | Completion status |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Creation timestamp |

## Project Structure

```
backend/
├── app.py              # Main Flask application with API routes
├── models.py           # SQLAlchemy Todo model
├── database.py         # Database initialization functions
├── requirements.txt    # Python dependencies
├── todos.db           # SQLite database (auto-generated)
└── README.md          # This file
```

## Error Handling

The API returns appropriate HTTP status codes:

- **200 OK** - Successful GET/PUT requests
- **201 Created** - Successful POST request
- **204 No Content** - Successful DELETE request
- **400 Bad Request** - Invalid input data
- **404 Not Found** - Todo not found
- **500 Internal Server Error** - Server-side errors

## Development

To reset the database (delete all data):
```python
from app import app
from database import reset_db

reset_db(app)
```

## Testing with curl

Create a todo:
```bash
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Todo","description":"Testing the API","completed":false}'
```

Get all todos:
```bash
curl http://localhost:5000/api/todos
```

Update a todo:
```bash
curl -X PUT http://localhost:5000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'
```

Delete a todo:
```bash
curl -X DELETE http://localhost:5000/api/todos/1
```

## Notes

- The SQLite database file (`todos.db`) will be created automatically when you first run the application
- CORS is enabled for all origins to allow frontend integration
- The API runs on port 5000 by default
- Debug mode is enabled for development (disable in production)