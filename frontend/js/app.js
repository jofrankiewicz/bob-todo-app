// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// State Management
let todos = [];
let currentFilter = 'all';

// DOM Elements
const todoForm = document.getElementById('todoForm');
const todoTitle = document.getElementById('todoTitle');
const todoDescription = document.getElementById('todoDescription');
const todoList = document.getElementById('todoList');
const emptyState = document.getElementById('emptyState');
const loadingOverlay = document.getElementById('loadingOverlay');
const toast = document.getElementById('toast');
const toastMessage = document.getElementById('toastMessage');
const filterButtons = document.querySelectorAll('.filter-btn');

// Stats Elements
const totalTodosEl = document.getElementById('totalTodos');
const activeTodosEl = document.getElementById('activeTodos');
const completedTodosEl = document.getElementById('completedTodos');

// Initialize App
document.addEventListener('DOMContentLoaded', () => {
    loadTodos();
    setupEventListeners();
});

// Event Listeners
function setupEventListeners() {
    todoForm.addEventListener('submit', handleAddTodo);
    
    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            currentFilter = btn.dataset.filter;
            filterButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            renderTodos();
        });
    });
}

// API Functions
async function apiRequest(endpoint, options = {}) {
    showLoading();
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Something went wrong');
        }

        // Handle 204 No Content
        if (response.status === 204) {
            return null;
        }

        return await response.json();
    } catch (error) {
        showToast(`Error: ${error.message}`, 'error');
        throw error;
    } finally {
        hideLoading();
    }
}

async function loadTodos() {
    try {
        todos = await apiRequest('/todos');
        renderTodos();
        updateStats();
    } catch (error) {
        console.error('Failed to load todos:', error);
    }
}

async function createTodo(title, description) {
    try {
        const newTodo = await apiRequest('/todos', {
            method: 'POST',
            body: JSON.stringify({
                title,
                description,
                completed: false
            })
        });
        todos.unshift(newTodo);
        renderTodos();
        updateStats();
        showToast('Todo added successfully!', 'success');
        return newTodo;
    } catch (error) {
        console.error('Failed to create todo:', error);
    }
}

async function updateTodo(id, updates) {
    try {
        const updatedTodo = await apiRequest(`/todos/${id}`, {
            method: 'PUT',
            body: JSON.stringify(updates)
        });
        
        const index = todos.findIndex(t => t.id === id);
        if (index !== -1) {
            todos[index] = updatedTodo;
        }
        
        renderTodos();
        updateStats();
        showToast('Todo updated successfully!', 'success');
        return updatedTodo;
    } catch (error) {
        console.error('Failed to update todo:', error);
    }
}

async function deleteTodo(id) {
    try {
        await apiRequest(`/todos/${id}`, {
            method: 'DELETE'
        });
        
        todos = todos.filter(t => t.id !== id);
        renderTodos();
        updateStats();
        showToast('Todo deleted successfully!', 'success');
    } catch (error) {
        console.error('Failed to delete todo:', error);
    }
}

// Event Handlers
async function handleAddTodo(e) {
    e.preventDefault();
    
    const title = todoTitle.value.trim();
    const description = todoDescription.value.trim();
    
    if (!title) {
        showToast('Please enter a todo title', 'error');
        return;
    }
    
    await createTodo(title, description);
    
    // Clear form
    todoTitle.value = '';
    todoDescription.value = '';
    todoTitle.focus();
}

async function handleToggleComplete(id, currentStatus) {
    await updateTodo(id, { completed: !currentStatus });
}

async function handleDeleteTodo(id) {
    if (confirm('Are you sure you want to delete this todo?')) {
        await deleteTodo(id);
    }
}

// Render Functions
function renderTodos() {
    const filteredTodos = getFilteredTodos();
    
    if (filteredTodos.length === 0) {
        todoList.innerHTML = '';
        emptyState.classList.remove('hidden');
        return;
    }
    
    emptyState.classList.add('hidden');
    
    todoList.innerHTML = filteredTodos.map(todo => createTodoElement(todo)).join('');
    
    // Attach event listeners to action buttons
    filteredTodos.forEach(todo => {
        const completeBtn = document.querySelector(`[data-complete-id="${todo.id}"]`);
        const deleteBtn = document.querySelector(`[data-delete-id="${todo.id}"]`);
        
        if (completeBtn) {
            completeBtn.addEventListener('click', () => handleToggleComplete(todo.id, todo.completed));
        }
        
        if (deleteBtn) {
            deleteBtn.addEventListener('click', () => handleDeleteTodo(todo.id));
        }
    });
}

function createTodoElement(todo) {
    const date = new Date(todo.created_at);
    const formattedDate = date.toLocaleDateString('en-US', {
        month: 'short',
        day: 'numeric',
        year: 'numeric'
    });
    
    const statusBadge = todo.completed 
        ? '<span class="status-badge completed">Completed</span>'
        : '<span class="status-badge active">Active</span>';
    
    const completeButtonText = todo.completed ? '↩️ Undo' : '✓ Complete';
    const completeButtonClass = todo.completed ? 'btn-uncomplete' : 'btn-complete';
    
    return `
        <div class="todo-item ${todo.completed ? 'completed' : ''}" data-todo-id="${todo.id}">
            <div class="todo-header">
                <div class="todo-content">
                    <h3 class="todo-title">${escapeHtml(todo.title)}</h3>
                    ${todo.description ? `<p class="todo-description">${escapeHtml(todo.description)}</p>` : ''}
                    <div class="todo-meta">
                        <span class="todo-date">📅 ${formattedDate}</span>
                        ${statusBadge}
                    </div>
                </div>
                <div class="todo-actions">
                    <button class="action-btn ${completeButtonClass}" data-complete-id="${todo.id}">
                        ${completeButtonText}
                    </button>
                    <button class="action-btn btn-delete" data-delete-id="${todo.id}">
                        🗑️ Delete
                    </button>
                </div>
            </div>
        </div>
    `;
}

function getFilteredTodos() {
    switch (currentFilter) {
        case 'active':
            return todos.filter(todo => !todo.completed);
        case 'completed':
            return todos.filter(todo => todo.completed);
        default:
            return todos;
    }
}

function updateStats() {
    const total = todos.length;
    const active = todos.filter(t => !t.completed).length;
    const completed = todos.filter(t => t.completed).length;
    
    totalTodosEl.textContent = total;
    activeTodosEl.textContent = active;
    completedTodosEl.textContent = completed;
}

// Utility Functions
function showLoading() {
    loadingOverlay.classList.remove('hidden');
}

function hideLoading() {
    loadingOverlay.classList.add('hidden');
}

function showToast(message, type = 'info') {
    toastMessage.textContent = message;
    toast.classList.remove('hidden');
    
    // Auto-hide after 3 seconds
    setTimeout(() => {
        toast.classList.add('hidden');
    }, 3000);
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Error Handling
window.addEventListener('unhandledrejection', (event) => {
    console.error('Unhandled promise rejection:', event.reason);
    showToast('An unexpected error occurred', 'error');
});

// Export for testing (if needed)
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        loadTodos,
        createTodo,
        updateTodo,
        deleteTodo,
        getFilteredTodos
    };
}

// Made with Bob
