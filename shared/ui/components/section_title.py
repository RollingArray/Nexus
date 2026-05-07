import streamlit as st

def section_title(title, tooltip):
    st.markdown(f"""
    <span style="font-size:20px; color:#00AFF0; font-weight:bold;">{title} </br></span> 
    <span style="font-size:15px; color:gray;">ⓘ {tooltip}</span>
    """, unsafe_allow_html=True)
