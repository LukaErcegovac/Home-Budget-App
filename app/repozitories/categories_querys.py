from app.database.database import connection_context

# Category-related database query functions
# Get category by ID
def db_get_all_categories():
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT id, name, description FROM categories")
        categories = cursor.fetchall()
        
        return categories

# Create new category    
def db_create_category(name, description):
    with connection_context() as conn:
        cursor = conn.cursor()

        existing_category = cursor.execute("SELECT id FROM categories WHERE name = ?", (name,)).fetchone()
        if existing_category:
            return None 

        cursor.execute("INSERT INTO categories (name, description) VALUES (?, ?)", (name, description))
        conn.commit()
        
        return cursor.lastrowid
    
# Get category by ID    
def db_get_category_by_id(category_id):
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT id, name, description FROM categories WHERE id = ?", (category_id,))
        category = cursor.fetchone()
        
        return category

# Delete category by ID    
def db_delete_category(category_id):
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("DELETE FROM categories WHERE id = ?", (category_id,))
        conn.commit()
        
        return category_id
    
# Update category by ID
def db_update_category(category_id, name, description):
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("UPDATE categories SET name = ?, description = ? WHERE id = ?", (name, description, category_id))
        conn.commit()
        
        return category_id