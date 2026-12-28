import streamlit as st

from rag import LLM, ask, load

st.set_page_config(page_title="Offline Document Assistant")
st.title("Offline Document Assistant")
st.caption(f"Runs on this laptop with {LLM}. Your question is not sent to the internet.")

db = st.cache_resource(load)()

with st.form("ask"):
    question = st.text_input("Ask a question about the document")
    submitted = st.form_submit_button("Ask")

if submitted and question.strip():
    with st.spinner("Reading the document..."):
        result = ask(question, db)
    st.write(result["answer"])
    st.caption(f"Answered in {result['seconds']:.1f} seconds")
    st.subheader("Passages searched")
    for hit in result["hits"]:
        with st.expander(f"Page {hit['page']}"):
            st.write(hit["text"])
