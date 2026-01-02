import streamlit as st

st.title("goat rater 3009")

ace = st.text_input("is ace a goat:")

if ace in ("lowkey", "yes", "perhaps", "ofc", "idk"):
    st.write("ding ding ding!")
else:
    st.write("something someone with 67 iq would say")

ace2 = st.text_input("how much of a goat is he:")
if ace2 in ("hes a pretty big goat", "lowkey a big goat", "goated enough"):
    st.write("yeah our awesome leader no cap")
else:
    st.write("your tweaking on fahads soul")


sami = st.text_input("is sami a good artist:")
if sami in ("yes yes my bro", "yeah", "i think so", "duh", "yes"):
    st.write("facts!")
else:
    st.write("boy what the hell boy.")

