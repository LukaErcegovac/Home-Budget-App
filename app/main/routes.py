from flask import jsonify
from . import routes_bp
from app.controllers.user import *
from app.controllers.auth import *
from app.controllers.category import *
from app.controllers.expenses import *
from flask_jwt_extended import jwt_required
from app.controllers.aggregation import get_aggregated_expenses

# Home route test route
@routes_bp.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Welcome to the Home Budget App API"}), 200

# User registration route
@routes_bp.route('/users/register', methods=['POST'])
def register_user():
    return register()

# User login route
@routes_bp.route('/users/login', methods=['POST'])
def login_user():
    return login()

# Get all users route
@routes_bp.route('/users/getall', methods=['GET'])
def get_users():
    return get_all_users()
    
# Get user by ID     
@routes_bp.route('/users/<user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    return get_user_by_id(user_id)

# Category routes
# Get all categories route
@routes_bp.route('/categories/getall', methods=['GET'])
def get_categories():
    return get_all_categories()

# Get category by ID
@routes_bp.route('/categories/<category_id>', methods=['GET'])
def get_category(category_id):
    return get_category_by_id(category_id)

# Create new category
@routes_bp.route('/categories/create', methods=['POST'])
def create_new_category():
    return create_category()

# Update category by ID
@routes_bp.route('/categories/update/<category_id>', methods=['PUT'])
def update_existing_category(category_id):
    return update_category(category_id)

# Delete category by ID
@routes_bp.route('/categories/delete/<category_id>', methods=['DELETE'])
def delete_existing_category(category_id):
    return delete_category(category_id)

# Get all expenses 
@routes_bp.route('/expenses/getall', methods=['GET'])
@jwt_required()
def get_expenses():
    return get_all_expenses()

# Get expense by ID
@routes_bp.route('/expenses/<expense_id>', methods=['GET'])
@jwt_required()
def get_expense(expense_id):
    return get_expense_by_id(expense_id)

# Create new expense
@routes_bp.route('/expenses/create', methods=['POST'])
@jwt_required()
def create_new_expense():
    return create_expense()

# Update expense by ID
@routes_bp.route('/expenses/update/<expense_id>', methods=['PUT'])
@jwt_required()
def update_existing_expense(expense_id):
    return update_expense(expense_id)

# Delete expense by ID
@routes_bp.route('/expenses/delete/<expense_id>', methods=['DELETE'])
@jwt_required()
def delete_existing_expense(expense_id):
    return delete_expense(expense_id)

# Get aggregated expenses data
@routes_bp.route('/expenses/aggregation', defaults = {'period': None}, methods=['GET'])
@routes_bp.route('/expenses/aggregation/<period>', methods=['GET'])
@jwt_required()
def get_aggregated_expenses_route(period):
    return get_aggregated_expenses(period)