import questionary

def main():
    """
    Main function to run the Personal Finance Tracker CLI.
    """
    while True:
        choice = questionary.select(
            "What would you like to do?",
            choices=[
                "Transactions",
                "Budgets",
                "Analytics",
                "Exit"
            ]
        ).ask()

        if choice == "Transactions":
            # Placeholder for transaction-related functionality
            print("Transactions feature coming soon!")
        elif choice == "Budgets":
            # Placeholder for budget-related functionality
            print("Budgets feature coming soon!")
        elif choice == "Analytics":
            # Placeholder for analytics-related functionality
            print("Analytics feature coming soon!")
        elif choice == "Exit":
            print("Exiting...")
            break

if __name__ == "__main__":
    main()
