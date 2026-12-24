def create_expense(category, date, amount):
    if amount <= 0:
        raise ValueError("Қате: сома оң сан болуы керек (0-ден үлкен болуы тиіс)")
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


if __name__ == "__main__":
    records = []
    add_expense(records, "Тамақ", "2026-12-01", 4500)
    add_expense(records, "Көлік", "2026-12-03", 1200)
    add_expense(records, "Тамақ", "2026-12-10", 6300)
    add_expense(records, "Байланыс", "2026-12-15", 3000)
    print("Барлық шығындар:", records)
    print("Тамақ санаты бойынша жиынтық:", category_total(records, "Тамақ"))