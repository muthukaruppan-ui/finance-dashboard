import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(page_title="Finance Dashboard", layout="wide")

st.title("💰 Personal Finance Dashboard")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("data/finance_data.csv")
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.month
    df['Year'] = df['Date'].dt.year
    return df

df = load_data()

# Sidebar Filters
st.sidebar.header("📅 Filter Data")
year_filter = st.sidebar.selectbox("Select Year", df['Year'].unique())

df = df[df['Year'] == year_filter]

# KPIs
total_income = df[df['Type'] == 'Income']['Amount'].sum()
total_expense = df[df['Type'] == 'Expense']['Amount'].sum()
profit = total_income - total_expense

col1, col2, col3 = st.columns(3)

col1.metric("Total Income", f"₹{total_income}")
col2.metric("Total Expense", f"₹{total_expense}")
col3.metric("Net Profit", f"₹{profit}")

# Savings Rate
if total_income > 0:
    savings_rate = (profit / total_income) * 100
    st.metric("💵 Savings Rate", f"{savings_rate:.2f}%")

st.markdown("---")

# Monthly Trend
st.subheader("📊 Monthly Financial Trend")

monthly = df.groupby(['Month', 'Type'])['Amount'].sum().reset_index()

fig = px.bar(
    monthly,
    x='Month',
    y='Amount',
    color='Type',
    barmode='group',
    title="Income vs Expense by Month"
)

st.plotly_chart(fig, use_container_width=True)

# Category-wise Expense
st.subheader("🥧 Category-wise Expenses")

expense_data = df[df['Type'] == 'Expense']
category = expense_data.groupby('Category')['Amount'].sum().reset_index()

fig2 = px.pie(
    category,
    names='Category',
    values='Amount',
    title="Expense Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")
st.caption("Finance Dashboard Project | Built using Streamlit & Plotly 🚀")