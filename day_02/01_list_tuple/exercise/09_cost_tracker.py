def spend(expenses):
    """TODO: Add a new cost in expenses"""
    current_expenses = int(input("New expenses: "))
    expenses.append(current_expenses)

def refund(expenses):
    """TODO: Remove the last cost added (if any)"""
    refund_expenses = expenses.pop(-1)
    print("Amount refunded:",refund_expenses)

def show(expenses):
    """TODO: Print the current list of expenses and total"""
    current_expenses = sum(expenses)
    print(current_expenses)

def main():
    running = True
    current_expenses = []

    while running:
        command = input("Command: ").lower()
        if command == "spend":
            spend(current_expenses)
        if command == "refund":
            refund(current_expenses)
        if command == "show":
           show(current_expenses)

main()
