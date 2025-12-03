import streamlit as st

st.title("🧩 Riddle Game")

# Riddle and answer
riddle = "I speak without a mouth and hear without ears. I have nobody, but I come alive with the wind. What am I?"
answer = "echo"

# Store game state
if "game_over" not in st.session_state:
    st.session_state.game_over = False

st.write("### Riddle:")
st.write(riddle)

# User guess
user_guess = st.text_input("Your answer:")

if st.button("Submit"):
    if st.session_state.game_over:
        st.warning("Click 'Restart Game' to play again.")
    else:
        if user_guess.strip().lower() == answer:
            st.success("🎉 Correct! The answer is 'echo'.")
            st.session_state.game_over = True
        else:
            st.error("❌ Incorrect! Try again.")

# Restart button
if st.button("Restart Game"):
    st.session_state.game_over = False
    st.experimental_rerun()
