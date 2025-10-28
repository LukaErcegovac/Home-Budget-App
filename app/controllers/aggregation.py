from flask import jsonify
from app.controllers.expenses import get_all_expenses
from datetime import datetime, timedelta

# Get aggregated expenses data
def get_aggregated_expenses(period):
    try:
        if period:
            period = period.lower()
            period = period.strip()

        expenses_response = get_all_expenses()
        if expenses_response[1] != 200:
            return jsonify({"message": "Failed to retrieve expenses for aggregation"}), 500

        expenses = expenses_response[0].get_json()

        months = [
            "january", "february", "march", "april",
            "may", "june", "july", "august",
            "september", "october", "november", "december"
        ]
        
        if period in months:
            month_index = months.index(period) + 1

            first_day = datetime(datetime.now().year, month_index, 1)
            last_day = datetime(datetime.now().year, month_index + 1, 1) - timedelta(days=1)
        
        elif period is not None and period.isdigit() and len(period) == 4:
            year = int(period)

            first_day = datetime(year, 1, 1)
            last_day = datetime(year, 12, 31, 23, 59, 59)

        else:
            match period:
                case 'daily':
                    first_day = datetime.now() - timedelta(days=1)
                    last_day = datetime.now()
                case 'weekly':
                    first_day = datetime.now() - timedelta(weeks=1)
                    last_day = datetime.now()
                case 'monthly':
                    first_day = datetime.now() - timedelta(days=30)
                    last_day = datetime.now()
                case 'yearly':
                    first_day = datetime.now() - timedelta(days=365)
                    last_day = datetime.now()
                case None:
                    first_day = datetime.min
                    last_day = datetime.now()
                case _:
                    return jsonify({"message": "Invalid period specified"}), 400

        expenses = [
                expense for expense in expenses
                if first_day <= datetime.strptime(expense['date'], "%Y-%m-%d %H:%M:%S") <= last_day
            ]
        
        total_expenses = sum(expense['amount'] for expense in expenses)
        
        category_totals = {}
        for expense in expenses:
            category_name = expense['category']['name']
            category_totals[category_name] = category_totals.get(category_name, 0) + expense['amount']

        user_totals = {}
        for expense in expenses:
            user_name = expense['user']['username']
            user_totals[user_name] = user_totals.get(user_name, 0) + expense['amount']

        aggregated_data = {
            "total_expenses": total_expenses,
            "category_totals": category_totals,
            "user_totals": user_totals
        }

        return jsonify(aggregated_data), 200

    except Exception as e:
        return jsonify({"message": f'Failed to aggregate expenses: {str(e)}'}), 500