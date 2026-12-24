def create_expense(category, date, amount):
    return {
        "category": category,
        "date": date,
        "amount": amount
    }


def add_expense(expenses, category, date, amount):
    item = create_expense(category, date, amount)
    expenses.append(item)
    return expenses
