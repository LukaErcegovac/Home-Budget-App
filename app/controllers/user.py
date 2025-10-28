from flask import jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from app.repozitories.user_querys import *

bcrypt = Bcrypt()
jwt = JWTManager()

# Get all users in db
def get_all_users():
    try:
        users = db_get_all_users()
        users_list = [
            {
                "id": user["id"],
                "username": user["username"],
                "email": user["email"],
                "balance": user["balance"]
            } for user in users
        ]
        return jsonify(users_list), 200
    except Exception as e:
        return jsonify({"message": f'Failed to retrieve users: {str(e)}'}), 500

# Create new user    
def create_new_user(username, email, password):
    try:
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        user_id = db_create_user(username, email, hashed_password)
        return jsonify({"message": "User created successfully", "user_id": user_id}), 201
    
    except Exception as e:
        return jsonify({"message": f'Failed to create user: {str(e)}'}), 500

# Get user by email 
def get_user_by_email(email):
    try:
        user = db_get_user_by_email(email)
        if user:
            user_data = {
                "id": user["id"],
                "username": user["username"],
                "email": user["email"],
                "password": user["password"],
                "balance": user["balance"]
            }
            return jsonify(user_data), 200
        else:
            return jsonify({"message": "User not found"}), 404
    except Exception as e:
        return jsonify({"message": f'Failed to retrieve user: {str(e)}'}), 500
    
# Get user by ID
def get_user_by_id(user_id):
    try:
        user = db_get_user_by_id(user_id)
        if user:
            user_data = {
                "id": user["id"],
                "username": user["username"],
                "email": user["email"],
                "balance": user["balance"]
            }
            return jsonify(user_data), 200
        else:
            return jsonify({"message": "User not found"}), 404
        
    except Exception as e:
        return jsonify({"message": f'Failed to retrieve user: {str(e)}'}), 500
    
# Update user by ID
def update_user(user):
    try:
        user_id = user.get('id')
        username = user.get('username')
        email = user.get('email')
        balance = user.get('balance')
        
        updated_id = db_update_user(user_id, username, email, balance)
        return jsonify({"message": "User updated successfully", "user_id": updated_id}), 200
    
    except Exception as e:
        return jsonify({"message": f'Failed to update user: {str(e)}'}), 500