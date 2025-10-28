import pytest
from app import create_app
import json

global_expense_id = 0

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    app.config['DATABASE'] = 'test_budget.db'
    app.config['JWT_SECRET_KEY'] = 'HomeBudgetAppSecretKey'
    with app.test_client() as client:
        yield client

# Test successful registration
def test_register_success(client):
    data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword123"
    }
    response = client.post('/users/register', json=data)
    assert response.status_code == 201
    assert json.loads(response.data)["message"] == "User registered successfully"

# Test registration with existing username
def test_register_existing_username(client):
    data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword123"
    }
    response = client.post('/users/register', json=data)
    assert response.status_code == 409
    assert json.loads(response.data)["message"] == "User already exists"

# Test successful login
def test_login_success(client):
    data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    response = client.post('/users/login', json=data)
    assert response.status_code == 200
    assert "access_token" in json.loads(response.data)

# Test login with incorrect password
def test_login_incorrect_password(client):
    data = {
        "email": "test@example.com",
        "password": "wrongpassword"
    }
    response = client.post('/users/login', json=data)
    assert response.status_code == 401
    assert json.loads(response.data)["message"] == "Invalid password"

# Test login with non-existent email
def test_login_nonexistent_email(client):
    data = {
        "email": "testt@example.com",
        "password": "testpassword123"
    }
    response = client.post('/users/login', json=data)
    assert response.status_code == 401
    assert json.loads(response.data)["message"] == "User does not exist"

# Test category creation
def test_create_category(client):
    data = {
        "name": "New Utilities",
        "description": "Monthly utility bills"
    }
    response = client.post('/categories/create', json=data)
    assert response.status_code == 201
    assert json.loads(response.data)["message"] == "Category created successfully"

# Test get all categories
def test_get_all_categories(client):
    response = client.get('/categories/getall')
    assert response.status_code == 200
    categories = json.loads(response.data)
    assert isinstance(categories, list)
    assert any(category["name"] == "Utilities" for category in categories)

# Test get category by ID
def test_get_category_by_id(client):
    data = {
        "name": "New Groceries",
        "description": "Monthly grocery shopping"
    }
    create_response = client.post('/categories/create', json=data)
    category_id = json.loads(create_response.data)["category_id"]

    response = client.get(f'/categories/{category_id}')
    assert response.status_code == 200
    category = json.loads(response.data)
    assert category["name"] == "New Groceries"

# Test update category
def test_update_category(client):
    data = {
        "name": "Old Entertainment",
        "description": "Movies and games"
    }
    create_response = client.post('/categories/create', json=data)
    category_id = json.loads(create_response.data)["category_id"]

    update_data = {
        "name": "Updated Entertainment",
        "description": "Movies, games, and more"
    }
    response = client.put(f'/categories/update/{category_id}', json=update_data)
    assert response.status_code == 200
    assert json.loads(response.data)["message"] == "Category updated successfully"

# Test delete category
def test_delete_category(client):
    data = {
        "name": "Temporary Category",
        "description": "To be deleted"
    }
    create_response = client.post('/categories/create', json=data)
    category_id = json.loads(create_response.data)["category_id"]

    response = client.delete(f'/categories/delete/{category_id}')
    assert response.status_code == 200
    assert json.loads(response.data)["message"] == "Category deleted successfully"

# Test create category with existing name
def test_create_existing_category_name(client):
    data = {
        "name": "Updated Entertainment",
        "description": "Duplicate category test"
    }
    response = client.post('/categories/create', json=data)
    assert response.status_code == 409
    assert json.loads(response.data)["message"] == "Category already exists"

# Test get non-existent category by ID
def test_get_nonexistent_category_by_id(client):
    response = client.get('/categories/9999')
    assert response.status_code == 404
    assert json.loads(response.data)["message"] == "Category not found"

# Test update non-existent category
def test_update_nonexistent_category(client):
    update_data = {
        "name": "Nonexistent Category",
        "description": "This category does not exist"
    }
    response = client.put('/categories/update/9999', json=update_data)
    assert response.status_code == 404  
    assert json.loads(response.data)["message"] == "Category not found"

# Test delete non-existent category
def test_delete_nonexistent_category(client):
    response = client.delete('/categories/delete/9999')
    assert response.status_code == 404  
    assert json.loads(response.data)["message"] == "Category not found"

# Test create expense
def test_create_expense(client):
    global global_expense_id
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    login_response = client.post('/users/login', json=login_data)
    assert login_response.status_code == 200
    token = json.loads(login_response.data)["access_token"]

    category_data = {
        "name": "Test Category For Expense",
        "description": "Category used in expense test"
    }
    category_response = client.post('/categories/create', json=category_data)
    assert category_response.status_code == 201
    category_id = json.loads(category_response.data)["category_id"]

    data = {
        "amount": 1.0,
        "category_id": category_id,
        "description": "Test expense"
    }

    headers = {"Authorization": f"Bearer {token}"}
    response = client.post('/expenses/create', json=data, headers=headers)
    assert response.status_code == 201
    resp_json = json.loads(response.data)
    assert resp_json["message"] == "Expense created successfully"
    assert "expense_id" in resp_json
    global_expense_id = resp_json["expense_id"]

# Test create expenses with missing fields
def test_create_expense_missing_fields(client):
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    login_response = client.post('/users/login', json=login_data)
    assert login_response.status_code == 200
    token = json.loads(login_response.data)["access_token"]

    data = {
        "amount": 1.0,
        # Missing category_id
        "description": "Test expense"
    }

    headers = {"Authorization": f"Bearer {token}"}
    response = client.post('/expenses/create', json=data, headers=headers)
    assert response.status_code == 400
    resp_json = json.loads(response.data)
    assert resp_json["message"] == "Missing required fields"
    

# Test create expense with insufficient balance
def test_create_expense_insufficient_balance(client):
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    login_response = client.post('/users/login', json=login_data)
    assert login_response.status_code == 200
    token = json.loads(login_response.data)["access_token"]

    category_data = {
        "name": "High Expense Category",
        "description": "Category for high expense test"
    }
    category_response = client.post('/categories/create', json=category_data)
    assert category_response.status_code == 201
    category_id = json.loads(category_response.data)["category_id"]

    data = {
        "amount": 1000000.0,  
        "category_id": category_id,
        "description": "High expense test"
    }
    headers = {"Authorization": f"Bearer {token}"}
    response = client.post('/expenses/create', json=data, headers=headers)
    assert response.status_code == 400
    resp_json = json.loads(response.data)   
    assert resp_json["message"] == "Insufficient balance"

# Test get all expenses
def test_get_all_expenses(client):
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    login_response = client.post('/users/login', json=login_data)
    assert login_response.status_code == 200
    token = json.loads(login_response.data)["access_token"]

    headers = {"Authorization": f"Bearer {token}"}
    response = client.get('/expenses/getall', headers=headers)
    assert response.status_code == 200
    expenses = json.loads(response.data)
    assert isinstance(expenses, list)

# Test get expenses with filtering
def test_get_expenses_with_filtering(client):
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    login_response = client.post('/users/login', json=login_data)
    assert login_response.status_code == 200
    token = json.loads(login_response.data)["access_token"]
    
    filter_data = {
        "filter": "by_amount_range",
        "min_amount": 0.5,
        "max_amount": 10.0
    }
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get('/expenses/getall', json=filter_data, headers=headers)
    assert response.status_code == 200
    expenses = json.loads(response.data)
    assert isinstance(expenses, list)

# Test get expenses by ID
def test_get_expense_by_id(client):
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    login_response = client.post('/users/login', json=login_data)
    assert login_response.status_code == 200
    token = json.loads(login_response.data)["access_token"]

    headers = {"Authorization": f"Bearer {token}"}
    response = client.get(f'/expenses/{global_expense_id}', headers=headers)
    assert response.status_code == 200
    expenses = json.loads(response.data)
    assert expenses["id"] == global_expense_id

# Test update expense
def test_update_expense(client):
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    login_response = client.post('/users/login', json=login_data)
    assert login_response.status_code == 200
    token = json.loads(login_response.data)["access_token"]

    expense_response = client.get(f'/expenses/{global_expense_id}', headers={"Authorization": f"Bearer {token}"})
    expense_data = json.loads(expense_response.data)

    update_data = {
        "amount": 212121.0,
        "category_id": expense_data["category_id"],
        "description": "Updated test expense",
        "date": expense_data["date"],
        "user_id": expense_data["user_id"]
    }

    headers = {"Authorization": f"Bearer {token}"}
    response = client.put(f'/expenses/update/{global_expense_id}', json=update_data, headers=headers)
    assert response.status_code == 200
    assert json.loads(response.data)["message"] == "Expense updated successfully"


# Test delete expense
def test_delete_expense(client):
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    login_response = client.post('/users/login', json=login_data)
    assert login_response.status_code == 200
    token = json.loads(login_response.data)["access_token"]

    headers = {"Authorization": f"Bearer {token}"}
    response = client.delete(f'/expenses/delete/{global_expense_id}', headers=headers)
    assert response.status_code == 200
    assert json.loads(response.data)["message"] == "Expense deleted successfully"








