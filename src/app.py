import streamlit as st

st.set_page_config(
    page_title="California Vista",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed"
)
home_page = st.Page(
    "pages/introduction.py",
    title="Home",
    icon=":material/home:",
    default=True
)

prediction_page = st.Page(
    "pages/prediction.py",
    title="Predict Property",
    icon=":material/analytics:"
)

navigation = st.navigation(
    [home_page, prediction_page],
    position="top"
)
    
navigation.run()