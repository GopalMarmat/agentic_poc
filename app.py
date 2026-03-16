import streamlit as st
from supervisor_agent import supervisor


st.set_page_config(
    page_title="Multi-Agent AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.big-title {
    font-size:40px !important;
    font-weight:bold;
    text-align:center;
    color:#4CAF50;
}

.agent-box {
    background-color:#f1f3f6;
    padding:10px;
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-title">🤖 Multi-Agent AI Assistant</p>', unsafe_allow_html=True)

# Sidebar
st.sidebar.title("⚙️ Controls")
st.sidebar.info("Agents Available")

st.sidebar.markdown("""
🎬 **YouTube Agent**  
📧 **Mailbox Agent**  
💬 **General Chat Agent**
""")

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input()

if user_input:

    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Supervisor analyzing request..."):
            response = supervisor(user_input)

        st.markdown(response)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )