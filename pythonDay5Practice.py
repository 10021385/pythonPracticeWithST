import streamlit as st

import random
import streamlit as st

st.title("Awesome Number Generator")
st.header("hi guys my name is radhika and my best friend is rida")

if st.button("Generate (1-10)"):
    num = random.randint(1, 10)
    st.header(f"Your awesome number is: {num}")