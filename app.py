import streamlit as st
from agent import generate_proposal
from memory import save_task, get_tasks

st.title("🤖 Freelancing AI Agent")

user_input = st.text_area("Enter project description")

if st.button("Generate Proposal"):
    if user_input.strip() == "":
        st.warning("Please enter a project description")
    else:
        proposal = generate_proposal(user_input)
        save_task(user_input)

        st.subheader("📄 Proposal")
        st.write(proposal)

st.subheader("🧠 Previous Tasks")
for task in get_tasks():
    st.write("- ", task)