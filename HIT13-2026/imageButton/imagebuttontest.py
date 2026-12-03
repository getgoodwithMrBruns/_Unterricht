from image_button import image_button
import streamlit as st

st.header("VLAD BLID")
if "status" not in st.session_state:
    st.session_state["status"] = 0

if image_button("../_Res_img/vlad.png") and st.session_state["status"] == 0:
    st.write("Vlad wurde provoziert!")
    st.session_state["status"] = 1
elif image_button("../_Res_img/happyvlad.png") and st.session_state["status"] == 1:
    st.write("Vlad wurde unprovoziert")
    st.session_state["status"] = 0
