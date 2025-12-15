import streamlit as st
from datetime import datetime
import pandas as pd

# Function to read transactions from the text file
def get_transactions():
    transactions = []
    try:
        with open("database/transactions.txt", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 5:
                    transactions.append({
                        "date": datetime.strptime(parts[0], "%Y-%m-%d"),
                        "type": parts[1],
                        "category": parts[2],
                        "amount": int(parts[3]),
                        "description": parts[4]
                    })
    except FileNotFoundError:
        return []
    return transactions

# Function to read budgets from the text file
def get_budgets():
    budgets = {}
    try:
        with open("database/budgets.txt", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 2:
                    budgets[parts[0]] = int(parts[1])
    except FileNotFoundError:
        return {}
    return budgets

# Main dashboard
st.title("Finance Tracker Dashboard")

# --- Data Loading ---
transactions = get_transactions()
budgets = get_budgets()

# --- Balance Section ---
st.header("Balance")

total_income = sum(t["amount"] for t in transactions if t["type"] == "Income")
total_expense = sum(t["amount"] for t in transactions if t["type"] == "Expense")
balance = total_income - total_expense

col1, col2, col3 = st.columns(3)
col1.metric("Total Income", f"Rs {total_income / 100:.2f}")
col2.metric("Total Expense", f"Rs {total_expense / 100:.2f}")
col3.metric("Balance", f"Rs {balance / 100:.2f}")

# --- Budget Status Section ---
st.header("Budget Status (Current Month)")

current_month = datetime.now().month
current_year = datetime.now().year

if not budgets:
    st.info("No budgets set yet. You can set budgets in the main application.")
else:
    for category, budget_amount in budgets.items():
        spent_amount = sum(
            t["amount"]
            for t in transactions
            if t["type"] == "Expense"
            and t["category"] == category
            and t["date"].month == current_month
            and t["date"].year == current_year
        )

        remaining_amount = budget_amount - spent_amount
        utilization = (spent_amount / budget_amount) * 100 if budget_amount > 0 else 0

        st.subheader(f"{category}")

        # Determine status color
        if utilization < 70:
            status_color = "green"
            status_text = "Good"
        elif 70 <= utilization < 100:
            status_color = "orange"
            status_text = "Warning"
        else:
            status_color = "red"
            status_text = "Over Budget"

        st.markdown(f"**Status:** <span style='color:{status_color};'>{status_text}</span>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        col1.metric("Budget", f"Rs {budget_amount / 100:.2f}")
        col2.metric("Spent", f"Rs {spent_amount / 100:.2f}", f"Remaining: Rs {remaining_amount / 100:.2f}")

        st.progress(int(utilization))

# --- Recent Transactions Table ---
st.header("Recent Transactions")

if not transactions:
    st.info("No transactions yet. Add some in the main application.")
else:
    # Sort transactions by date (most recent first) and get the last 10
    recent_transactions = sorted(transactions, key=lambda t: t["date"], reverse=True)[:10]

    # Create a DataFrame
    df = pd.DataFrame(recent_transactions)
    # Format the amount to be in rupees
    df['amount'] = df['amount'].apply(lambda x: f"Rs {x / 100:.2f}")
    # Format the date to be more readable
    df['date'] = df['date'].dt.strftime('%Y-%m-%d')
    # Reorder columns
    df = df[['date', 'type', 'category', 'description', 'amount']]
    df.columns = ['Date', 'Type', 'Category', 'Description', 'Amount']

    # Function to color-code rows
    def style_rows(row):
        if row['Type'] == 'Income':
            return ['background-color: #e6ffec'] * len(row)
        elif row['Type'] == 'Expense':
            return ['background-color: #ffe6e6'] * len(row)
        else:
            return [''] * len(row)

    # Apply the styling
    styled_df = df.style.apply(style_rows, axis=1)

    # Display the styled DataFrame
    st.dataframe(styled_df, use_container_width=True)
