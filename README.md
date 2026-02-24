# 📝 Bob Todo App

A full-stack todo application built with Flask (Python) backend and vanilla JavaScript frontend. Features a modern, responsive UI with complete CRUD operations and comprehensive test coverage.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow.svg)
![License](https://img.shields.io/badge/License-MIT-purple.svg)

## ✨ Features

### Backend (Flask + SQLite)
- ✅ RESTful API with 5 endpoints
- ✅ SQLAlchemy ORM with Todo model
- ✅ CORS enabled for frontend integration
- ✅ Comprehensive error handling
- ✅ 23 unit tests with 94%+ code coverage
- ✅ SQLite database for data persistence

### Frontend (HTML + CSS + JavaScript)
- ✅ Modern, gradient-based UI design
- ✅ Fully responsive (mobile, tablet, desktop)
- ✅ Add, edit, complete, and delete todos
- ✅ Filter todos (All, Active, Completed)
- ✅ Real-time statistics display
- ✅ Toast notifications
- ✅ Loading states and animations
- ✅ Empty state handling

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/bob-todo-app.git
cd bob-todo-app
```

2. **Set up the backend**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. **Run the backend server**
```bash
python app.py
```
The API will be available at `http://localhost:5000`

4. **Open the frontend**

In a new terminal:
```bash
cd frontend
python3 -m http.server 8000
```
Open your browser to `http://localhost:8000`

## 📁 Project Structure

```
bob-todo-app/
├── backend/                    # Flask API Backend
│   ├── app.py                 # Main Flask application (115 lines)
│   ├── models.py              # SQLAlchemy Todo model (26 lines)
│   ├── database.py            # Database initialization (16 lines)
│   ├── requirements.txt       # Python dependencies
│   ├── test_app.py            # Unit tests (408 lines, 23 tests)
│   ├── pytest.ini             # Pytest configuration
│   ├── .coveragerc            # Coverage settings
│   ├── README.md              # Backend documentation
│   └── TEST_GUIDE.md          # Testing guide
├── frontend/                   # JavaScript Frontend
│   ├── index.html             # Main HTML structure (97 lines)
│   ├── css/
│   │   └── styles.css         # Complete styling (577 lines)
│   ├── js/
│   │   └── app.js             # JavaScript logic (308 lines)
│   └── README.md              # Frontend documentation
├── .gitignore                 # Git ignore rules
└── README.md                  # This file
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/todos` | Get all todos |
| `GET` | `/api/todos/<id>` | Get a specific todo |
| `POST` | `/api/todos` | Create a new todo |
| `PUT` | `/api/todos/<id>` | Update a todo |
| `DELETE` | `/api/todos/<id>` | Delete a todo |
| `GET` | `/api/health` | Health check |

### Example API Usage

**Create a todo:**
```bash
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread","completed":false}'
```

**Get all todos:**
```bash
curl http://localhost:5000/api/todos
```

**Update a todo:**
```bash
curl -X PUT http://localhost:5000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'
```

**Delete a todo:**
```bash
curl -X DELETE http://localhost:5000/api/todos/1
```

## 🗄️ Database Schema

**Todo Table:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique identifier |
| `title` | VARCHAR(200) | NOT NULL | Todo title |
| `description` | TEXT | NULLABLE | Optional description |
| `completed` | BOOLEAN | DEFAULT FALSE | Completion status |
| `created_at` | DATETIME | DEFAULT CURRENT_TIMESTAMP | Creation timestamp |

## 🧪 Testing

The backend includes comprehensive unit tests with 94%+ code coverage.

**Run tests:**
```bash
cd backend
source venv/bin/activate
pytest
```

**Run tests with coverage:**
```bash
pytest --cov=app --cov=models --cov=database --cov-report=term-missing
```

**Test Coverage:**
- 23 test cases covering all API endpoints
- Success scenarios and error handling
- Edge cases and validation
- Integration tests

See [`backend/TEST_GUIDE.md`](backend/TEST_GUIDE.md) for detailed testing documentation.

## 🎨 Frontend Features

### User Interface
- **Modern Design**: Gradient backgrounds, smooth animations
- **Responsive**: Works on mobile, tablet, and desktop
- **Intuitive**: Easy-to-use interface with clear actions

### Functionality
- **Add Todos**: Create todos with title and optional description
- **Complete Todos**: Mark todos as done with visual feedback
- **Delete Todos**: Remove todos with confirmation
- **Filter Todos**: View all, active, or completed todos
- **Statistics**: Real-time count of total, active, and completed todos

### User Experience
- **Toast Notifications**: Success/error messages
- **Loading States**: Visual feedback during API calls
- **Empty States**: Helpful messages when no todos exist
- **Animations**: Smooth transitions and effects

## 🛠️ Technology Stack

### Backend
- **Flask 3.0.0** - Python web framework
- **Flask-SQLAlchemy 3.1.1** - ORM for database operations
- **Flask-CORS 4.0.0** - Cross-Origin Resource Sharing
- **SQLite** - Lightweight database
- **pytest 7.4.3** - Testing framework
- **pytest-cov 4.1.0** - Coverage reporting

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with Flexbox/Grid
- **JavaScript (ES6+)** - Vanilla JS, no frameworks
- **Fetch API** - HTTP client for API calls

## 📖 Documentation

- **[Backend README](backend/README.md)** - API documentation and setup
- **[Frontend README](frontend/README.md)** - UI documentation and customization
- **[Test Guide](backend/TEST_GUIDE.md)** - Testing instructions and coverage

## 🔧 Configuration

### Backend Configuration

Edit `backend/app.py` to change settings:
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todos.db'
app.run(debug=True, host='0.0.0.0', port=5000)
```

### Frontend Configuration

Edit `frontend/js/app.js` to change API URL:
```javascript
const API_BASE_URL = 'http://localhost:5000/api';
```

## 🚀 Deployment

### Backend Deployment

For production, consider:
- Use PostgreSQL instead of SQLite
- Set `debug=False` in Flask
- Use a production WSGI server (Gunicorn, uWSGI)
- Set up environment variables for configuration
- Enable HTTPS

### Frontend Deployment

The frontend is static and can be deployed to:
- GitHub Pages
- Netlify
- Vercel
- AWS S3 + CloudFront
- Any static hosting service

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

Built with ❤️ by IBM Bob

## 🙏 Acknowledgments

- Flask documentation and community
- Modern web design principles
- RESTful API best practices

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing documentation
- Review the test suite for examples

## 🗺️ Roadmap

Future enhancements:
- [ ] User authentication and authorization
- [ ] Todo categories and tags
- [ ] Due dates and reminders
- [ ] Priority levels
- [ ] Search and advanced filtering
- [ ] Dark mode toggle
- [ ] Drag-and-drop reordering
- [ ] Export/import functionality
- [ ] Real-time collaboration
- [ ] Mobile app (React Native)

---

**Happy Todo-ing! 📝✨**