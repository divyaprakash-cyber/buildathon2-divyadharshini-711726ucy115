"""
🟢 EASY · Exercise S1: Greeter
Task: a name box + a language dropdown (English / Tamil / Hindi).
      The button shows a greeting in the chosen language.

1. TYPE the code from 03-PRACTICE.md, Exercise S1, below this box. Typing it (not pasting) is how you learn.
2. Run it (terminal in the practice/streamlit folder):
       streamlit run s1_greeter.py
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
# Type the code from the guide here (start with: import streamlit as st).
import streamlit as st

st.title("👋 Multilingual Greeter")

# User inputs
name = st.text_input("Enter your name:", placeholder="e.g., Divya")
language = st.selectbox("Choose a language:", ["English", "Tamil", "Hindi"])

# "Your turn": extra option for greeting style
enthusiastic = st.checkbox("Make it extra enthusiastic! 🎉")

if st.button("Greet Me"):
    user_name = name.strip() if name.strip() else "Friend"
    
    if language == "English":
        greeting = f"Hello, {user_name}! Welcome to Buildathon 2!"
    elif language == "Tamil":
        greeting = f"வணக்கம், {user_name}! (Vanakkam!)"
    elif language == "Hindi":
        greeting = f"नमस्ते, {user_name}! (Namaste!)"
        
    if enthusiastic:
        st.success(f"🌟 {greeting} 🌟")
        st.balloons()
    else:
        st.info(greeting)