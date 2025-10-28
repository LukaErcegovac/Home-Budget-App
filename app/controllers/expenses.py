import json
from flask import jsonify, request
from flask_jwt_extended import get_jwt_identity
from app.repozitories.expenses_querys import *
from app.controllers.user import get_user_by_id, update_user
import datetime

# Get all expenses in db
def get_all_expenses():
    try:
        filter_request = request.get_json() if request.data else None
        filter = filter_request.get('filter') if filter_request else None
        filter_request.pop('filter', None) if filter_request else None

        expenses = db_get_all_expenses()
        expenses_list = [
            {
                "id": expense["id"],
                "amount": expense["amount"],
                "date": expense["date"],
                "description": expense["description"],
                "category": {"id": expense["category_id"], "name": expense["category_name"]},
                "user": {"id": expense["user_id"], "username": expense["user_name"]}
            } for expense in expenses
        ]

        if filter:
            return filter_expenses(filter, expenses_list, **filter_request)
        
        return jsonify(expenses_list), 200
    
    except Exception as e:
        return jsonify({"message": f'Failed to retrieve expenses: {str(e)}'}), 500
    
# Create new expense
def create_expense():
    try:
        token_identity = json.loads(get_jwt_identity())
        user_id = str(token_identity['id'])

        current_user = get_user_by_id(user_id)
        if current_user[1] != 200:
            return jsonify({"message": "User not found"}), 404

        current_user = current_user[0].get_json()
        data = request.get_json()

        amount = float(data.get('amount'))
        category_id = data.get('category_id')
        date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        description = data.get('description')

        if not all([amount, category_id, date, user_id, description]):
            return jsonify({"message": "Missing required fields"}), 400

        if current_user["balance"] - amount < 0:
            return jsonify({"message": "Insufficient balance"}), 400

        current_user["balance"] -= amount
        updated_user = update_user(current_user)

        if updated_user[1] != 200:
            return jsonify({"message": "Failed to update user balance"}), 500
        
        expense_id = db_create_expense(amount, category_id, date, description, user_id)
        return jsonify({"message": "Expense created successfully", "expense_id": expense_id}), 201
    
    except Exception as e:
        return jsonify({"message": f'Failed to create expense: {str(e)}'}), 500
    
# Get expense by ID
def get_expense_by_id(expense_id):
    try:
        expense = db_get_expense_by_id(expense_id)
        if expense:
            expense_data = {
                "id": expense["id"],
                "amount": expense["amount"],
                "category_id": expense["category_id"],
                "date": expense["date"],
                "description": expense["description"],
                "user_id": expense["user_id"]
            }
            return jsonify(expense_data), 200
        else:
            return jsonify({"message": "Expense not found"}), 404
        
    except Exception as e:
        return jsonify({"message": f'Failed to retrieve expense: {str(e)}'}), 500
    
# Update expense by ID
def update_expense(expense_id):
    try:
        data = request.get_json()

        amount = data.get('amount')
        category_id = data.get('category_id')
        date = data.get('date')
        description = data.get('description')
        user_id = data.get('user_id')

        updated_id = db_update_expense(expense_id, amount, category_id, date, description, user_id)
        return jsonify({"message": "Expense updated successfully", "expense_id": updated_id}), 200
    
    except Exception as e:
        return jsonify({"message": f'Failed to update expense: {str(e)}'}), 500
    
# Delete expense by ID
def delete_expense(expense_id):
    try:
        deleted_id = db_delete_expense(expense_id)
        return jsonify({"message": "Expense deleted successfully", "expense_id": deleted_id}), 200
    
    except Exception as e:
        return jsonify({"message": f'Failed to delete expense: {str(e)}'}), 500
    

# Filter expenses function (helper function)
def filter_expenses(filter, expenses, **kwargs):
    try:
        match filter:
            case "by_user":
                user_name = kwargs.get('user_name')
                filtered_expenses = [expense for expense in expenses if expense['user']['username'] == user_name]
                return jsonify(filtered_expenses), 200
            
            case "by_category":
                category_name = kwargs.get('category_name')
                filtered_expenses = [expense for expense in expenses if expense['category']['name'] == category_name]
                return jsonify(filtered_expenses), 200
            
            case "by_date_range":
                start_date = kwargs.get('start_date')
                end_date = kwargs.get('end_date')
                filtered_expenses = [ expense for expense in expenses if start_date <= expense['date'] <= end_date]
                return jsonify(filtered_expenses), 200
            
            case "by_amount_range":
                min_amount = float(kwargs.get('min_amount'))
                max_amount = float(kwargs.get('max_amount'))
                filtered_expenses = [ expense for expense in expenses if min_amount <= expense['amount'] <= max_amount]
                return jsonify(filtered_expenses), 200
            
            case _:
                return jsonify({"message": "Invalid filter type"}), 400

    except Exception as e:
        return jsonify({"message": f'Failed to filter expenses: {str(e)}'}), 500
        