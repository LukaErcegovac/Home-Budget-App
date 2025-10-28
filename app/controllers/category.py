from flask import jsonify, request
from app.repozitories.categories_querys import *

# Get all categories in db
def get_all_categories():
    try:
        categories = db_get_all_categories()
        categories_list = [
            {
                "id": category["id"],
                "name": category["name"],
                "description": category["description"]
            } for category in categories
        ]
        return jsonify(categories_list), 200
    
    except Exception as e:
        return jsonify({"message": f'Failed to retrieve categories: {str(e)}'}), 500

# Get category by ID
def get_category_by_id(category_id):
    try:
        category = db_get_category_by_id(category_id)
        if category:
            category_data = {
                "id": category["id"],
                "name": category["name"],
                "description": category["description"]
            }
            return jsonify(category_data), 200
        else:
            return jsonify({"message": "Category not found"}), 404
        
    except Exception as e:
        return jsonify({"message": f'Failed to retrieve category: {str(e)}'}), 500

# Create new category    
def create_category():
    try:
        data = request.get_json()

        name = data.get('name')
        description = data.get('description')

        category_id = db_create_category(name, description)
        if category_id is None:
            return jsonify({"message": "Category already exists"}), 409
        
        return jsonify({"message": "Category created successfully", "category_id": category_id}), 201
    
    except Exception as e:
        return jsonify({"message": f'Failed to create category: {str(e)}'}), 500
    
# Update category by ID
def update_category(category_id):
    try:
        data = request.get_json()

        name = data.get('name')
        description = data.get('description')

        category = db_get_category_by_id(category_id)
        if not category:
            return jsonify({"message": "Category not found"}), 404

        updated_id = db_update_category(category_id, name, description)
        return jsonify({"message": "Category updated successfully", "category_id": updated_id}), 200
    
    except Exception as e:
        return jsonify({"message": f'Failed to update category: {str(e)}'}), 500

# Delete category by ID
def delete_category(category_id):
    try:
        category = db_get_category_by_id(category_id)
        if not category:
            return jsonify({"message": "Category not found"}), 404

        deleted_id = db_delete_category(category_id)
        return jsonify({"message": "Category deleted successfully", "category_id": deleted_id}), 200
    
    except Exception as e:
        return jsonify({"message": f'Failed to delete category: {str(e)}'}), 500

# Create default categories    
def create_default_categories():
    default_categories = [
        {"name": "Food", "description": "Expenses for food and groceries"},
        {"name": "Transportation", "description": "Expenses for transportation and travel"},
        {"name": "Utilities", "description": "Expenses for utilities like electricity, water, etc."},
        {"name": "Entertainment", "description": "Expenses for entertainment and leisure activities"},
        {"name": "Healthcare", "description": "Expenses for medical and healthcare services"},
    ]

    try:
        for category in default_categories:
            db_create_category(category["name"], category["description"])
        print("Default categories created successfully.")

    except Exception as e:
        print(f"Failed to create default categories: {str(e)}")
