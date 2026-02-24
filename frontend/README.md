# Todo App - Frontend

A modern, responsive frontend for the Todo application built with vanilla JavaScript, HTML5, and CSS3.

## Features

✨ **Modern UI/UX**
- Clean, gradient-based design
- Smooth animations and transitions
- Responsive layout for mobile and desktop
- Toast notifications for user feedback
- Loading states for async operations

📱 **Responsive Design**
- Mobile-first approach
- Adapts to all screen sizes
- Touch-friendly interface
- Optimized for tablets and phones

🎯 **Core Functionality**
- Add new todos with title and description
- Mark todos as complete/incomplete
- Delete todos with confirmation
- Filter todos (All, Active, Completed)
- Real-time statistics (Total, Active, Completed)
- Empty state when no todos exist

## File Structure

```
frontend/
├── index.html          # Main HTML structure
├── css/
│   └── styles.css      # Complete styling (577 lines)
├── js/
│   └── app.js          # JavaScript logic (308 lines)
└── README.md           # This file
```

## Getting Started

### Prerequisites

- A modern web browser (Chrome, Firefox, Safari, Edge)
- Flask backend running on `http://localhost:5000`

### Running the Frontend

#### Option 1: Open Directly
Simply open `index.html` in your web browser:
```bash
open index.html  # macOS
xdg-open index.html  # Linux
start index.html  # Windows
```

#### Option 2: Use a Local Server (Recommended)

Using Python:
```bash
cd todo-app/frontend
python3 -m http.server 8000
```
Then open: http://localhost:8000

Using Node.js (if installed):
```bash
cd todo-app/frontend
npx serve
```

Using VS Code Live Server:
1. Install "Live Server" extension
2. Right-click `index.html`
3. Select "Open with Live Server"

## Usage Guide

### Adding a Todo
1. Enter a title in the "What needs to be done?" field
2. Optionally add a description
3. Click "Add Todo" or press Enter
4. The todo appears at the top of the list

### Completing a Todo
- Click the "✓ Complete" button on any active todo
- The todo will be marked as completed with a strikethrough
- Click "↩️ Undo" to mark it as active again

### Deleting a Todo
- Click the "🗑️ Delete" button
- Confirm the deletion in the popup
- The todo is permanently removed

### Filtering Todos
Use the filter buttons to view:
- **All**: Shows all todos
- **Active**: Shows only incomplete todos
- **Completed**: Shows only completed todos

### Statistics
The stats section shows:
- **Total**: Total number of todos
- **Active**: Number of incomplete todos
- **Completed**: Number of completed todos

## API Integration

The frontend communicates with the Flask backend API:

```javascript
API_BASE_URL = 'http://localhost:5000/api'
```

### API Endpoints Used

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/todos` | Load all todos |
| POST | `/api/todos` | Create new todo |
| PUT | `/api/todos/<id>` | Update todo |
| DELETE | `/api/todos/<id>` | Delete todo |

### Error Handling

The app includes comprehensive error handling:
- Network errors show toast notifications
- Failed API calls are logged to console
- Loading states prevent duplicate requests
- User-friendly error messages

## Design System

### Color Palette

```css
Primary: #6366f1 (Indigo)
Success: #10b981 (Green)
Danger: #ef4444 (Red)
Warning: #f59e0b (Amber)
```

### Typography

- Font Family: System fonts (-apple-system, Segoe UI, etc.)
- Base Size: 16px
- Headings: 700 weight
- Body: 400 weight

### Spacing

- Container: max-width 800px
- Padding: 20-40px
- Gaps: 8-30px
- Border Radius: 8-12px

## Browser Support

✅ Chrome 90+
✅ Firefox 88+
✅ Safari 14+
✅ Edge 90+

## Accessibility

- Semantic HTML5 elements
- Proper form labels
- Keyboard navigation support
- Focus states on interactive elements
- ARIA attributes where needed

## Performance

- Minimal dependencies (vanilla JS)
- Optimized CSS with CSS variables
- Efficient DOM manipulation
- Debounced API calls
- Lazy loading of todos

## Customization

### Changing Colors

Edit CSS variables in `styles.css`:
```css
:root {
    --primary-color: #6366f1;
    --success-color: #10b981;
    /* ... more variables */
}
```

### Changing API URL

Edit `app.js`:
```javascript
const API_BASE_URL = 'http://your-api-url.com/api';
```

### Adding Features

The code is modular and easy to extend:
- Add new API functions in the "API Functions" section
- Add new event handlers in the "Event Handlers" section
- Add new UI components in the "Render Functions" section

## Troubleshooting

### Todos Not Loading

1. Check if backend is running:
   ```bash
   curl http://localhost:5000/api/health
   ```

2. Check browser console for errors (F12)

3. Verify CORS is enabled in Flask backend

### Styling Issues

1. Clear browser cache (Ctrl+Shift+R / Cmd+Shift+R)
2. Check if `styles.css` is loaded in Network tab
3. Verify file paths are correct

### JavaScript Errors

1. Open browser console (F12)
2. Check for error messages
3. Verify `app.js` is loaded
4. Check API_BASE_URL is correct

## Development

### Code Structure

**app.js** is organized into sections:
1. Configuration
2. State Management
3. DOM Elements
4. Initialization
5. Event Listeners
6. API Functions
7. Event Handlers
8. Render Functions
9. Utility Functions
10. Error Handling

### Best Practices

- Use async/await for API calls
- Escape HTML to prevent XSS
- Show loading states
- Provide user feedback
- Handle errors gracefully
- Keep functions small and focused

## Future Enhancements

Potential features to add:
- [ ] Edit todo inline
- [ ] Drag and drop reordering
- [ ] Due dates and reminders
- [ ] Categories/tags
- [ ] Search functionality
- [ ] Dark mode toggle
- [ ] Keyboard shortcuts
- [ ] Bulk actions
- [ ] Export/import todos
- [ ] Offline support with Service Worker

## Contributing

To contribute:
1. Follow the existing code style
2. Test on multiple browsers
3. Ensure responsive design works
4. Add comments for complex logic
5. Update this README if needed

## License

This project is part of the Todo App and follows the same license.

## Credits

Built with ❤️ using:
- Vanilla JavaScript (ES6+)
- CSS3 with Flexbox & Grid
- HTML5 Semantic Elements
- Fetch API for HTTP requests