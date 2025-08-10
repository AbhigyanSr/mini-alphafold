# app/streamlit_app.py
import streamlit as st
import sys
import os

# This line adds the project's root directory to Python's path
# so we can import modules from the 'src' folder.
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.inference.predictor import Predictor

# --- Page Configuration ---
st.set_page_config(page_title="Mini AlphaFold", page_icon="🧬")

# --- Model Loading ---
@st.cache_resource
def load_predictor():
    """This function loads our model and is cached by Streamlit."""
    return Predictor()

# --- Main App UI ---
st.title("Mini AlphaFold 🧬")
st.write("A lightweight AI to classify protein families from an amino acid sequence.")

# Load the model (this will be cached)
predictor = load_predictor()

sequence_input = st.text_area("Enter an amino acid sequence:", height=150)

if st.button("Classify Protein"):
    if sequence_input:
        with st.spinner("Analyzing..."):
            result = predictor.predict(sequence_input)
        
        st.success("Classification Complete!")
        st.metric("Predicted Family", result["predicted_family"].replace("_", " ").title())
        st.metric("Confidence", f"{result['confidence_score']:.2%}")
        st.json(result) # Show the full raw output
    else:
        st.warning("Please enter a sequence.")