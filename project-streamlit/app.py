import streamlit as st
import pandas as pd

# ---------- 1. Page setup ----------
st.set_page_config(page_title="PocketLedger - Expense Tracker", page_icon="💰", layout="centered")

# ---------- 2. Memory (session_state) ----------
if "entries" not in st.session_state:
    st.session_state.entries = []

# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("Budget Settings")
    budget = st.number_input("Monthly Budget (₹)", min_value=500, value=5000, step=500)
    if st.button("Clear All Entries"):
        st.session_state.entries = []
        st.rerun()

# ---------- 4. Header / Title ----------
st.title("💰 PocketLedger")
st.caption("Track your daily student expenses and stay within your monthly budget.")

# ---------- 5. User Input (Form / Widgets) ----------
with st.form("expense_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        item = st.text_input("What did you buy?", placeholder="e.g., Lunch, Bus ticket")
        category = st.selectbox("Category", ["Food", "Transport", "Study", "Fun", "Other"])
    with col2:
        amount = st.number_input("Amount (₹)", min_value=1, value=50, step=10)
    
    submitted = st.form_submit_button("Add Expense")
    if submitted and item.strip():
        st.session_state.entries.append({
            "Item": item.strip(),
            "Category": category,
            "Amount": amount
        })

# ---------- 6. Output / Display & Charts ----------
st.divider()
if st.session_state.entries:
    df = pd.DataFrame(st.session_state.entries)
    total_spent = df["Amount"].sum()
    remaining = budget - total_spent

    m1, m2, m3 = st.columns(3)
    m1.metric("Budget", f"₹{budget}")
    m2.metric("Spent", f"₹{total_spent}")
    m3.metric("Remaining", f"₹{remaining}", delta=f"{remaining}")

    st.subheader("Spending by Category")
    st.bar_chart(df.groupby("Category")["Amount"].sum())

    st.subheader("Recent Expenses")
    st.dataframe(df, use_container_width=True)
else:
    st.info("No expenses added yet. Use the form above to add your first entry!")

# ---------- 7. Footer ----------
st.divider()
st.caption("Built with Streamlit for Buildathon 2")