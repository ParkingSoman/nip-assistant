from src.load_google_json import load_google_json
import json
load_google_json()

import os 

import streamlit as st
st.write(os.path.exists("gen-lang-client.json"))        # should be True)

with open("gen-lang-client.json") as f:
    data = json.load(f)

    st.write(json.dumps(data, indent=2))
'''
from src.rag import ContextLLM


@st.cache_resource
def load_llm():
    return ContextLLM()

st.title("NIP Research Assistant")
st.write("Ask questions about U.S. Federal and Intelligence policy documents.")

query = st.text_area("Enter your question:")

if st.button("Run Analysis"):
    if query.strip():
        llm = load_llm()
        with st.spinner("Analyzing..."):
            response, docs = llm.respond(query)
        st.subheader("Answer")
        st.write(response)
        st.subheader("Sources")
        for i, doc in enumerate(docs, start=1):
            st.markdown(f"**Source {i}:** {doc.metadata.get('source', 'Unknown')}")
            st.write(doc.page_content[:400] + "...")
    else:
        st.warning("Please enter a question.")'''
