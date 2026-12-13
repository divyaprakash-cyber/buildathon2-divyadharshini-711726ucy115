# 💰 PocketLedger - Student Expense & Budget Tracker

> A personal finance dashboard that helps students track daily expenses and stay within their monthly budget.

- **Tool:** Streamlit
- **Made by:** Divyadharshini (711726ucy115)
- **Event:** Buildathon 2

## Features
- Set and adjust a monthly budget from the sidebar
- Add daily expenses by item, category, and amount
- View real-time metrics (budget, total spent, remaining balance) and a category spending bar chart

## How to run
```powershell
# Install the library this project needs
pip install -r requirements.txt

# Start the app (opens in the browser)
streamlit run app.py
```


## What I learned
- Managing persistent data across reruns using `st.session_state`
- Building interactive forms, sidebar controls, and layout columns in Streamlit
- Visualizing grouped data cleanly with Pandas and `st.bar_chart`