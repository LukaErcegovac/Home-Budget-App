from app.database.database import connection_context

# Expense-related database query functions
# Get all expenses
def db_get_all_expenses():
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute('''
                       SELECT 
                        expenses.id, 
                        expenses.amount, 
                        expenses.category_id, 
                        expenses.date,
                        categories.name AS category_name,
                        expenses.description,
                        expenses.user_id,
                        users.username AS user_name
                       FROM expenses
                       LEFT JOIN categories ON expenses.category_id = categories.id
                       LEFT JOIN users ON expenses.user_id = users.id
                       ''')
        expenses = cursor.fetchall()
        
        return expenses
    
# Create new expense
def db_create_expense(amount, category_id, date, description, user_id):
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("INSERT INTO expenses (amount, category_id, date, description, user_id) VALUES (?, ?, ?, ?, ?)", 
                       (amount, category_id, date, description, user_id))
        conn.commit()
        
        return cursor.lastrowid
    
# Get expense by ID
def db_get_expense_by_id(expense_id):
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT id, amount, category_id, date, description, user_id FROM expenses WHERE id = ?", (expense_id,))
        expense = cursor.fetchone()
        
        return expense
    
# Delete expense by ID
def db_delete_expense(expense_id):
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        conn.commit()
        
        return expense_id
    
# Update expense by ID
def db_update_expense(expense_id, amount, category_id, date, description, user_id):
    with connection_context() as conn:
        cursor = conn.cursor()

        cursor.execute("UPDATE expenses SET amount = ?, category_id = ?, date = ?, description = ?, user_id = ? WHERE id = ?", 
                       (amount, category_id, date, description, user_id, expense_id))
        conn.commit()
        
        return expense_id