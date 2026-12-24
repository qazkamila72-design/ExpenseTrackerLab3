def create_expense(category, date, amount):
    if amount < 0 or amount == 0:
        raise ValueError("Қате: теріс немесе нөлдік шығын сомасы қабылданбайды")
    return {
        "category": category,
        "date": date,
        "amount": amount
    }


def add_expense(expenses, category, date, amount):
    item = create_expense(category, date, amount)
    expenses.append(item)
    return expenses


def category_total(expenses, category):
    return sum(e["amount"] for e in expenses if e["category"] == category)
