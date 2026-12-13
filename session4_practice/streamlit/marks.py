import streamlit as st

st.title("📊 Marks Table")

# Three number inputs
col1, col2, col3 = st.columns(3)

with col1:
    maths = st.number_input("Maths", min_value=0, max_value=100, value=85)

with col2:
    physics = st.number_input("Physics", min_value=0, max_value=100, value=90)

with col3:
    chemistry = st.number_input("Chemistry", min_value=0, max_value=100, value=95)

# Calculate average
average = (maths + physics + chemistry) / 3

# Display average
st.metric("Average", f"{average:.2f}")

# Bar chart
marks = {
    "Maths": maths,
    "Physics": physics,
    "Chemistry": chemistry
}

st.bar_chart(marks)