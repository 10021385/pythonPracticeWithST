import streamlit as st

import random
import streamlit as st

st.title("Random Number Generator")

if st.button("Generate (1-10)"):
    num = random.randint(1, 10)
    st.header(f"Your number: {num}")