import streamlit as st

def section_title(title, tooltip):
    st.markdown(f"""
    #### {title}  
    <span style="font-size:18px; color:gray;">ⓘ {tooltip}</span>
    """, unsafe_allow_html=True)