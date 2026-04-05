# ============================================================
# Personal Finance Tracker v3
# Combines the best of v1 and v2:
#   - Functions keep the code organized (from v1)
#   - Categories and income vs. expense tracking (from v1)
#   - User types in their own transactions (from v2)
#   - Error handling so bad input won't crash the program (from v2)
# ============================================================

# --- SETUP ---
# This list will hold every transaction the user enters
transactions = []

# The most transactions we'll allow in one session
MAX_TRANSACTIONS = 5

# A list of valid categories the user can pick from
CATEGORIES = ["Food", "Housing", "Transport", "Health", "Entertainment", "Income", "Other"]


# ============================================================
# FUNCTION 1: get_valid_amount()
# Asks the user to type an amount and keeps asking until
# they enter a real number. Returns the number when valid.
# ============================================================
def get_valid_amount():
    while True:  # Keep looping until we get a valid number
        raw = input("  Amount (use a minus sign for expenses, e.g. -45.99): $")

        try:
            # float() converts text like "45.99" into an actual number
            # If the user typed letters, this line will fail and jump to "except"
            amount = float(raw)
            return amount  # Success — send the number back to whoever called this function

        except ValueError:
            # This only runs if float() failed (e.g. user typed "hello")
            print("  That doesn't look like a number. Please try again.\n")


# ============================================================
# FUNCTION 2: get_valid_category()
# Shows the user a numbered list of categories and asks them
# to pick one. Keeps asking until they pick a valid option.
# ============================================================
def get_valid_category():
    # Print the category menu
    print("  Choose a category:")
    for i, category in enumerate(CATEGORIES):
        # enumerate() gives us both the index (i) and the value (category)
        print(f"    {i + 1}. {category}")  # e.g. "1. Food", "2. Housing"

    while True:
        raw = input(f"  Enter a number (1–{len(CATEGORIES)}): ")

        try:
            choice = int(raw)  # int() converts text to a whole number

            # Check if the number is within the valid range
            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]  # Return the matching category name
            else:
                print(f"  Please enter a number between 1 and {len(CATEGORIES)}.\n")

        except ValueError:
            print("  That's not a valid number. Please try again.\n")


# ============================================================
# FUNCTION 3: add_transaction()
# Asks the user for a description, amount, and category,
# then saves everything as one transaction in our list.
# ============================================================
def add_transaction(transaction_number):
    print(f"\n--- Transaction {transaction_number} of {MAX_TRANSACTIONS} ---")

    # Ask for a plain text description — no error handling needed here
    description = input("  Description (e.g. Groceries, Paycheck): ")

    # Call our helper function to get a valid number
    amount = get_valid_amount()

    # Call our helper function to get a valid category
    category = get_valid_category()

    # Save all three pieces of info as a dictionary (like a labeled box)
    transaction = {
        "description": description,
        "amount": amount,
        "category": category
    }

    # Add this transaction dictionary to our main list
    transactions.append(transaction)

    # Confirm to the user that it was saved
    label = "Income" if amount >= 0 else "Expense"
    print(f"\n  Saved as {label}: {description} (${amount:.2f}) under {category}")


# ============================================================
# FUNCTION 4: show_summary()
# Loops through all transactions and prints them in a table,
# then shows the total balance with a status message.
# ============================================================
def show_summary():
    print("\n" + "=" * 58)
    print("                  TRANSACTION SUMMARY")
    print("=" * 58)
    print(f"  {'TYPE':<8} {'CATEGORY':<15} {'DESCRIPTION':<20} {'AMOUNT':>8}")
    print("-" * 58)

    total = 0  # FIX: must be outside the loop so it doesn't reset on each pass

    for t in transactions:
        # Decide the label based on whether the amount is positive or negative
        label = "Income" if t["amount"] >= 0 else "Expense"

        # Print one row of the table, each column padded to a fixed width
        # :<8 means left-align in 8 characters, :>8 means right-align in 8
        print(f"  {label:<8} {t['category']:<15} {t['description']:<20} ${t['amount']:>7.2f}")

        total += t["amount"]  # Add to the running total

    print("=" * 58)
    print(f"  {'BALANCE':<44} ${total:>7.2f}")
    print("=" * 58)

    # Print a status message depending on the final balance
    if total > 0:
        print("\n  Status: You are in the green! Keep it up.")
    elif total < 0:
        print("\n  Status: Warning — you are spending more than you earn.")
    else:
        print("\n  Status: Perfectly balanced.")


# ============================================================
# FUNCTION 5: show_by_category()
# Groups all transactions by category and prints the total
# for each one — useful for spotting where money is going.
# ============================================================
def show_by_category():
    print("\n" + "=" * 35)
    print("       SPENDING BY CATEGORY")
    print("=" * 35)

    # A dictionary to accumulate totals per category
    # e.g. { "Food": -215.00, "Income": 2900.00 }
    category_totals = {}

    for t in transactions:
        cat = t["category"]

        # If this category hasn't appeared before, start it at zero
        if cat not in category_totals:
            category_totals[cat] = 0

        category_totals[cat] += t["amount"]

    # Print each category and its total
    for category, total in category_totals.items():
        print(f"  {category:<15} ${total:>8.2f}")

    print("=" * 35)


# ============================================================
# MAIN PROGRAM — this is where the program actually starts
# Everything above was just defining functions (the blueprints)
# This section calls those functions to make things happen
# ============================================================

print("=" * 40)
print("  Welcome to Finance Tracker v3!")
print("=" * 40)
print(f"  You can enter up to {MAX_TRANSACTIONS} transactions.")
print("  Use positive numbers for income (e.g. 500)")
print("  Use negative numbers for expenses (e.g. -45.99)\n")

# Ask the user how many transactions they want to enter
while True:
    raw = input(f"How many transactions would you like to enter? (1–{MAX_TRANSACTIONS}): ")
    try:
        num_transactions = int(raw)
        if 1 <= num_transactions <= MAX_TRANSACTIONS:
            break  # Valid number — exit the loop
        else:
            print(f"Please enter a number between 1 and {MAX_TRANSACTIONS}.\n")
    except ValueError:
        print("That's not a valid number. Please try again.\n")

# Call add_transaction() once for each transaction the user wants to enter
for i in range(num_transactions):
    add_transaction(i + 1)  # Pass the transaction number so it can display "1 of 5" etc.

# Once all transactions are entered, show the results
show_summary()
show_by_category()
