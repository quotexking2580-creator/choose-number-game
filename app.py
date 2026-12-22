import streamlit as st
import random

st.set_page_config(page_title="Choose Number Game", page_icon="🎮")
st.title("🎮 Choose Number Game")
st.write("Game Changer - Number Guess Karo!")

if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.tries = 0

st.write("Maine 1 se 100 ke beech ek number socha hai. Guess karo!")

guess = st.number_input("Apna Number Likho:", min_value=1, max_value=100, step=1)
if st.button("Check Karo"):
    st.session_state.tries += 1
    if guess < st.session_state.number:
        st.warning("Thora bara number try karo! 👆")
    elif guess > st.session_state.number:
        st.warning("Thora chota number try karo! 👇")
    else:
        st.success(f"Jeet Gaye! 🎉 Number {st.session_state.number} tha. Tries: {st.session_state.tries}")
        st.balloons()

if st.button("Naya Game"):
    st.session_state.number = random.randint(1, 100)
    st.session_state.tries = 0
    st.rerun()

st.write(f"Tries: {st.session_state.tries}")
