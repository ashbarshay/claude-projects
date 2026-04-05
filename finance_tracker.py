# Personal Finance Tracker
# This program lets you add income/expenses and see a summary

# A list to store all transactions (each transaction is a dictionary)
transactions = []

def add_transaction(description, amount, category):
    """Add a new transaction to our list."""
    # We store each transaction as a dictionary (like a labeled box with info)
    transaction = {
        "description": description,
        "amount": amount,       # Positive = income, Negative = expense
        "category": category
    }
    transactions.append(transaction)  # Add it to our list
    print(f"Added: {description} (${amount:.2f})")

def show_summary():
    """Print a summary of all transactions and the balance."""
    if not transactions:
        print("No transactions yet!")
        return

    print("\n--- Transaction Summary ---")

    total = 0
    for t in transactions:
        # Decide if this is income or an expense based on the sign of the amount
        label = "Income  " if t["amount"] > 0 else "Expense"
        print(f"  {label} | {t['category']:<12} | {t['description']:<20} | ${t['amount']:>8.2f}")
        total += t["amount"]

    print("-" * 60)
    print(f"  Balance: ${total:.2f}")

    # Give a simple status message based on the balance
    if total > 0:
        print("  Status: You are in the green!")
    elif total < 0:
        print("  Status: Warning — you are spending more than you earn.")
    else:
        print("  Status: Perfectly balanced.")

def show_by_category():
    """Show totals grouped by category."""
    if not transactions:
        print("No transactions yet!")
        return

    # Build a dictionary that adds up amounts per category
    category_totals = {}
    for t in transactions:
        cat = t["category"]
        # If we haven't seen this category yet, start it at 0
        if cat not in category_totals:
            category_totals[cat] = 0
        category_totals[cat] += t["amount"]

    print("\n--- Spending by Category ---")
    for category, total in category_totals.items():
        print(f"  {category:<15}: ${total:.2f}")


# --- Add some sample transactions to demonstrate the tracker ---

add_transaction("Paycheck",        2500.00,  "Income")
add_transaction("Freelance work",   400.00,  "Income")
add_transaction("Rent",           -1200.00,  "Housing")
add_transaction("Groceries",       -150.00,  "Food")
add_transaction("Netflix",          -15.99,  "Entertainment")
add_transaction("Gym membership",   -40.00,  "Health")
add_transaction("Dinner out",       -65.00,  "Food")
add_transaction("Bus pass",         -90.00,  "Transport")

# --- Show the results ---
show_summary()
show_by_category()
