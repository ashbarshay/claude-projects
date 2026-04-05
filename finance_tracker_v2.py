# ============================================
# Personal Finance Tracker v2
# Asks the user to enter up to 5 transactions,
# then prints a summary with the total.
# ============================================

# This list will hold all the transactions the user enters
transactions = []

# MAX_TRANSACTIONS controls how many entries we allow
MAX_TRANSACTIONS = 5

print("Welcome to your Personal Finance Tracker!")
print(f"You can enter up to {MAX_TRANSACTIONS} transactions.\n")

# --- Step 1: Collect transactions from the user ---

# We use a "for loop" to ask for input up to 5 times
# range(MAX_TRANSACTIONS) counts from 0 to 4, giving us 5 rounds
for i in range(MAX_TRANSACTIONS):
    print(f"Transaction {i + 1} of {MAX_TRANSACTIONS}")  # i starts at 0, so we add 1 for display

    # Ask for a description (this is just text, so no error handling needed)
    description = input("  Enter description (e.g. Groceries): ")

    # Ask for the amount — this is where errors can happen if they type letters
    # We use a "while True" loop to keep asking until they give a valid number
    while True:
        amount_input = input("  Enter amount (e.g. 45.99): $")

        try:
            # "float()" converts the text they typed into a decimal number
            # If it fails (e.g. they typed "abc"), Python jumps to "except"
            amount = float(amount_input)

            # If conversion worked, exit the while loop and move on
            break

        except ValueError:
            # This runs only if float() failed — we tell the user what went wrong
            print("  Oops! That doesn't look like a number. Please try again.")

    # Store the transaction as a dictionary and add it to our list
    transactions.append({
        "description": description,
        "amount": amount
    })

    print(f"  Saved!\n")

    # If they've entered all 5, no need to say "you can enter another"
    if i < MAX_TRANSACTIONS - 1:
        print(f"  ({MAX_TRANSACTIONS - i - 1} remaining)\n")

# --- Step 2: Print the summary ---

print("\n" + "=" * 40)
print("         TRANSACTION SUMMARY")
print("=" * 40)

# Start a running total at zero — we'll add each amount to it
total = 0

# Loop through every transaction and print it
for t in transactions:
    print(f"  {t['description']:<20} ${t['amount']:.2f}")
    #         ^description padded to       ^amount rounded to 2 decimal places
    #          20 characters wide

    total += t["amount"]  # Add this transaction's amount to the running total

# Print the total at the bottom
print("-" * 40)
print(f"  {'TOTAL':<20} ${total:.2f}")
print("=" * 40)
