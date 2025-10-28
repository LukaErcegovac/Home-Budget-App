from flask import request, jsonify
import json
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, create_access_token
from app.controllers.user import get_user_by_email, create_new_user

bcrypt = Bcrypt()
jwt = JWTManager()

# Register new user
def register():
    try:
        data = request.get_json()

        username = data.get('username')
        email = data.get('email')
        password = data.get('password')

        if not all([email, username, password]):
            return jsonify({"message": "Missing required fields"}), 400

        if get_user_by_email(email)[1] == 200:
            return jsonify({"message": "User already exists"}), 409
        
        create_new_user(username, email, password)

        return jsonify({"message": "User registered successfully"}), 201
    except Exception as e:
        return jsonify({"message": f'Faild to register user {str(e)}'}), 500
    
def login():
    try:
        data = request.get_json()

        email = data.get('email')
        password = data.get('password')

        if not all([email, password]):
            return jsonify({"message": "Missing required fields"}), 400
        
        user = get_user_by_email(email)

        if user[1] != 200:
            return jsonify({"message": "User does not exist"}), 401
        
        user_data = user[0].get_json()
        print(user_data)
        stored_password = user_data.get('password')

        if not bcrypt.check_password_hash(stored_password, password):
            return jsonify({"message": "Invalid password"}), 401
        
        access_token = create_access_token(identity=json.dumps({"id": user_data['id'], "username": user_data['username']}))
        
        return jsonify({"access_token": access_token}), 200
    except Exception as e:
        return jsonify({"message": f'Failed to login: {str(e)}'}), 500