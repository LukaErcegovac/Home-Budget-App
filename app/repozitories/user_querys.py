from app.database.database import connection_context

# User-related database query functions
# Get user by ID
def db_get_user_by_id(user_id):
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT id, username, email, balance FROM users WHERE id = ?", (user_id,))
        user = cursor.fetchone()
        
        return user

# Get user by email
def db_get_user_by_email(email):
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT id, username, email, password, balance FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        
        return user

# Get all users
def db_get_all_users():
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT id, username, email, balance FROM users")
        users = cursor.fetchall()
        
        return users

# Create new user
def db_create_user(username, email, password):
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)", (username, email, password))
        conn.commit()
        user_id = cursor.lastrowid
        
        return user_id
    
# Update user
def db_update_user(user_id, username, email, balance):
    with connection_context() as conn:
        cursor = conn.cursor()
        
        cursor.execute("UPDATE users SET username = ?, email = ?, balance = ? WHERE id = ?", 
                       (username, email, balance, user_id))
        conn.commit()
        
        return user_id