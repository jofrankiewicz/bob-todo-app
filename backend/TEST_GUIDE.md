# Testing Guide for Todo App Backend

This guide explains how to run the comprehensive test suite for the Flask backend API.

## Test Coverage

The test suite includes **408 lines** of test code covering:

### Test Classes and Coverage:

1. **TestHealthEndpoint** (1 test)
   - Health check endpoint validation

2. **TestGetTodos** (3 tests)
   - Empty database scenario
   - Single todo retrieval
   - Multiple todos retrieval

3. **TestGetSingleTodo** (2 tests)
   - Existing todo retrieval
   - Non-existent todo (404 error)

4. **TestCreateTodo** (6 tests)
   - Successful creation with all fields
   - Minimal creation (only title)
   - Missing required title (400 error)
   - Empty data (400 error)
   - Invalid JSON format
   - Creating completed todo

5. **TestUpdateTodo** (5 tests)
   - Update all fields
   - Partial update (single field)
   - Toggle completed status
   - Non-existent todo (404 error)
   - Empty update data

6. **TestDeleteTodo** (3 tests)
   - Delete existing todo
   - Delete non-existent todo (404 error)
   - Delete multiple todos

7. **TestIntegrationScenarios** (3 tests)
   - Complete CRUD workflow
   - Todo ordering (newest first)
   - Data persistence across operations

**Total: 23 comprehensive test cases**

## Prerequisites

Install test dependencies:
```bash
pip install -r requirements.txt
```

This includes:
- pytest 7.4.3
- pytest-cov 4.1.0

## Running Tests

### Run all tests:
```bash
pytest
```

### Run with verbose output:
```bash
pytest -v
```

### Run with coverage report:
```bash
pytest --cov=app --cov=models --cov=database --cov-report=term-missing
```

### Run specific test class:
```bash
pytest test_app.py::TestCreateTodo -v
```

### Run specific test:
```bash
pytest test_app.py::TestCreateTodo::test_create_todo_success -v
```

### Generate HTML coverage report:
```bash
pytest --cov=app --cov=models --cov=database --cov-report=html
```
Then open `htmlcov/index.html` in your browser.

## Expected Results

### Coverage Target: ≥90%

The test suite is designed to achieve at least 90% code coverage across:
- `app.py` - All API endpoints
- `models.py` - Todo model and methods
- `database.py` - Database initialization

### Sample Output:

```
========================= test session starts ==========================
collected 23 items

test_app.py::TestHealthEndpoint::test_health_check PASSED        [  4%]
test_app.py::TestGetTodos::test_get_empty_todos PASSED           [  8%]
test_app.py::TestGetTodos::test_get_todos_with_data PASSED       [ 13%]
test_app.py::TestGetTodos::test_get_multiple_todos PASSED        [ 17%]
test_app.py::TestGetSingleTodo::test_get_existing_todo PASSED    [ 21%]
test_app.py::TestGetSingleTodo::test_get_nonexistent_todo PASSED [ 26%]
test_app.py::TestCreateTodo::test_create_todo_success PASSED     [ 30%]
test_app.py::TestCreateTodo::test_create_todo_minimal PASSED     [ 34%]
test_app.py::TestCreateTodo::test_create_todo_missing_title PASSED [ 39%]
test_app.py::TestCreateTodo::test_create_todo_empty_data PASSED  [ 43%]
test_app.py::TestCreateTodo::test_create_todo_no_json PASSED     [ 47%]
test_app.py::TestCreateTodo::test_create_todo_with_completed_true PASSED [ 52%]
test_app.py::TestUpdateTodo::test_update_todo_all_fields PASSED  [ 56%]
test_app.py::TestUpdateTodo::test_update_todo_partial PASSED     [ 60%]
test_app.py::TestUpdateTodo::test_update_todo_toggle_completed PASSED [ 65%]
test_app.py::TestUpdateTodo::test_update_nonexistent_todo PASSED [ 69%]
test_app.py::TestUpdateTodo::test_update_todo_empty_data PASSED  [ 73%]
test_app.py::TestDeleteTodo::test_delete_existing_todo PASSED    [ 78%]
test_app.py::TestDeleteTodo::test_delete_nonexistent_todo PASSED [ 82%]
test_app.py::TestDeleteTodo::test_delete_multiple_todos PASSED   [ 86%]
test_app.py::TestIntegrationScenarios::test_complete_crud_workflow PASSED [ 91%]
test_app.py::TestIntegrationScenarios::test_todo_ordering PASSED [ 95%]
test_app.py::TestIntegrationScenarios::test_data_persistence PASSED [100%]

========================== 23 passed in 0.45s ==========================

---------- coverage: platform darwin, python 3.x.x -----------
Name          Stmts   Miss  Cover   Missing
-------------------------------------------
app.py           65      2    97%   113-114
database.py      10      3    70%   12-15
models.py        15      0   100%
-------------------------------------------
TOTAL            90      5    94%
```

## Test Features

### Fixtures
- **client**: Test client with in-memory SQLite database
- **sample_todo**: Reusable sample todo data

### Test Categories

1. **Unit Tests**: Test individual endpoints in isolation
2. **Integration Tests**: Test complete workflows
3. **Error Handling**: Test all error scenarios (400, 404, 500)
4. **Edge Cases**: Empty data, missing fields, invalid formats
5. **Data Validation**: Required fields, data types, constraints

### What's Tested

✅ **GET /api/todos**
- Empty database
- Single and multiple todos
- Correct ordering (newest first)

✅ **GET /api/todos/<id>**
- Existing todo retrieval
- 404 for non-existent todos

✅ **POST /api/todos**
- Successful creation
- Validation (required title)
- Default values
- Error handling

✅ **PUT /api/todos/<id>**
- Full updates
- Partial updates
- Toggle completed status
- 404 for non-existent todos

✅ **DELETE /api/todos/<id>**
- Successful deletion
- 404 for non-existent todos
- Verification of deletion

✅ **GET /api/health**
- Health check response

## Continuous Integration

Add to your CI/CD pipeline:

```yaml
# Example GitHub Actions
- name: Run tests
  run: |
    pip install -r requirements.txt
    pytest --cov=app --cov=models --cov=database --cov-fail-under=90
```

## Test Database

Tests use an in-memory SQLite database (`sqlite:///:memory:`):
- Fast execution
- No file system pollution
- Isolated test environment
- Automatic cleanup

## Troubleshooting

### Import Errors
Make sure you're in the backend directory:
```bash
cd todo-app/backend
```

### Coverage Too Low
Check which lines are missing coverage:
```bash
pytest --cov=app --cov-report=term-missing
```

### Test Failures
Run with verbose output to see details:
```bash
pytest -v -s
```

## Best Practices

1. **Run tests before committing**: Ensure all tests pass
2. **Maintain coverage**: Keep coverage above 90%
3. **Add tests for new features**: Update test suite when adding endpoints
4. **Test error cases**: Don't just test happy paths
5. **Use fixtures**: Reuse common test data and setup

## Next Steps

After running tests successfully:
1. Review coverage report
2. Add tests for any uncovered code
3. Integrate into CI/CD pipeline
4. Document any new test cases