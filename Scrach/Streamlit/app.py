import streamlit as st
from Scrach.Streamlit.pipeline import run_omega
from Scrach.Phase5.OmegaHistory import messages,source_list

if "messages" not in st.session_state:
    st.session_state.messages = []

if "show_history" not in st.session_state:# Show or hide Omega's backend history
    st.session_state.show_history = False
if st.button("Show Omega History"):
    st.session_state.show_history = not st.session_state.show_history
if st.session_state.show_history: # Display backend history
    st.subheader("Omega Backend History")
    for message in messages:
        if message["role"] != "system":
            with st.chat_message(message["role"]):
                st.write(message["content"])
# Show or hide Omega's source history
if "show_sources" not in st.session_state:
    st.session_state.show_sources = False
if st.button("Show Omega Sources"):
    st.session_state.show_sources = not st.session_state.show_sources
# Display backend source history
if st.session_state.show_sources:
    st.subheader("Omega Source History")

    if source_list:
        for index, source in enumerate(source_list, start=1):
            with st.expander(f"Source Collection {index}"):
                st.text(source)
    else:
        st.info("No sources available yet.")

st.title("Omega - Research Assistant")

for message in st.session_state.messages: # Display previous messages
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Ask Omega something...")# Receive new prompt

if prompt:
    st.session_state.messages.append({"role": "user","content": prompt}) # Save user message
    with st.chat_message("user"): # Display user message
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Omega is thinking..."):
            result = run_omega(prompt)

    if result["error"]:
        st.error("Omega encountered an error. Please try again.")
    elif result["answer"]:
        response = result["answer"]
        st.session_state.messages.append({"role": "assistant","content": response})
        st.write(response)

    else:
        st.warning("Omega returned an empty response.")

