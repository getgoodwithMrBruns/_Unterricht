from image_button import image_button
import streamlit as st

st.header("VLAD BLID")

if "status" not in st.session_state:
    st.session_state["status"] = 0

pic1 = "../_Res_img/vlad.png"
pic2 = "../_Res_img/happyvlad.png"

# pic verändert sich je nach session state status
pic = pic1 if st.session_state["status"] == 0 else pic2

# dynamisch wechselndes bild erfordet einen key
if image_button(pic, key="vlad"):
    st.session_state["status"] = 1 - st.session_state["status"]
    st.rerun()

if st.session_state["status"] == 1:
    st.write("Vlad wurde provoziert!")
else:
    st.write("Vlad wurde unprovoziert!")