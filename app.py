import streamlit as st
import time
import random
import string
from database import init_db, update_balance

# Initialize DB
conn = init_db()

st.set_page_config(page_title="Viraj Rewards", page_icon="💰")
st.title("💸 Earn & Redeem Hub")

# Sidebar for Login/User Info
user = st.sidebar.text_input("Enter Username to Start:", "Guest")

# --- NAVIGATION ---
menu = ["🏠 Home", "📝 Surveys", "🧩 Captcha", "🎁 Redeem"]
choice = st.sidebar.selectbox("Go to", menu)

# --- 14/10 PROFIT LOGIC ---
# When the system gets 24 Rs, the user sees 10 Rs.
def calculate_user_reward(full_amount):
    return (full_amount * 10) / 24

if choice == "🏠 Home":
    st.write(f"### Welcome, {user}!")
    st.info("Complete tasks to earn real money via UPI or Gift Codes.")

elif choice == "📝 Surveys":
    st.subheader("Quick Daily Survey")
    with st.form("survey_form"):
        st.write("What is your favorite programming language?")
        st.radio("Choose one:", ["Python", "JavaScript", "C++"])
        if st.form_submit_button("Submit Survey"):
            reward = calculate_user_reward(24) # User gets 10 from your 24
            update_balance(user, reward, conn)
            st.success(f"Survey Done! You earned ₹{reward}")

elif choice == "🧩 Captcha":
    st.subheader("Solve Captcha to Earn")
    target_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
    st.code(target_code, language="markdown") # Fake captcha for now
    user_code = st.text_input("Type the code above:")
    
    if st.button("Verify"):
        if user_code == target_code:
            reward = calculate_user_reward(1.2) # Smaller reward for captcha
            update_balance(user, reward, conn)
            st.success(f"Correct! Added ₹{reward}")
        else:
            st.error("Wrong code, try again!")

elif choice == "🎁 Redeem":
    st.subheader("Redeem Your Earnings")
    # Fetch current balance
    c = conn.cursor()
    c.execute("SELECT balance FROM users WHERE username = ?", (user,))
    row = c.fetchone()
    current_bal = row[0] if row else 0
    
    st.metric("Your Balance", f"₹{current_bal:.2f}")
    
    option = st.radio("Redeem Via:", ["UPI (Min ₹5)", "Redeem Code (Min ₹10)"])
    
    if option == "UPI (Min ₹5)":
        upi_id = st.text_input("Enter UPI ID:")
        amount = st.number_input("Amount", 5, 250)
        if st.button("Request Withdrawal"):
            if current_bal >= amount:
                st.warning("Request Sent! Admin (Viraj) will pay in 24 hours.")
            else:
                st.error("Insufficient Balance!")