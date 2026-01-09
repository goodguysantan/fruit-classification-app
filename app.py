import os
import pickle
import streamlit as st
from streamlit_option_menu import option_menu

# Set page configuration
st.set_page_config(page_title="Fruits",
                   layout="wide",
                   page_icon="🧑‍⚕️")

    
# getting the working directory of the main.py
working_dir = os.path.dirname(os.path.abspath(__file__))

fruits_model = pickle.load(open(f'{working_dir}/saved_models/treemodel.pkl', 'rb'))

st.title('Fruits')

col1 = st.columns(1)

fruit_name = st.text_input('Fruit Name')
   
