import streamlit as st
import google.generativeai as genai


st.set_page_config(
    page_title="Gemini AI Assistant",
    page_icon="🤖",
    layout="centered"
)


genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-2.5-flash")


st.markdown("""
<style>

/* Main Background */
.main{
    background-color:#f8fafc;
}

/* Page Width */
.block-container{
    max-width:900px;
    padding-top:2rem;
    padding-bottom:2rem;
}

/* Sidebar */
[data-testid="stSidebar"]{
    background:#1e293b;
}

[data-testid="stSidebar"] *{
    color:white;
}

/* Buttons */
.stButton > button{
    width:100%;
    border-radius:10px;
    font-weight:bold;
}

/* Title */
h1{
    color:#2563eb;
    text-align:center;
}

</style>
""", unsafe_allow_html=True)


if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat()

def add_message(role, content):
    st.session_state.messages.append({
        "role": role,
        "content": content
    })


def display_messages():
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])


def get_ai_response(user_input):
    response = st.session_state.chat.send_message(user_input)
    return response.text

with st.sidebar:

    st.title("🤖 Gemini AI Assistant")

    st.caption("Cloud Computing Internship Project")

    st.markdown("""
### Technologies

- 🐍 Python
- 🎨 Streamlit
- 🤖 Google Gemini API
""")

    st.divider()

    st.success("🟢 AI is Ready")

    st.info("💬 Ask any question!")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat = model.start_chat()
        st.rerun()

st.title("🤖 Gemini AI Assistant")

st.caption("Powered by Google Gemini")

st.info("👋 Welcome! How can I help you today?")

st.divider()

display_messages()

user_input = st.chat_input("💬 Ask me anything...")


if user_input and user_input.strip():

    add_message("user", user_input)

    with st.spinner("Thinking..."):
        ai_response = get_ai_response(user_input)

    add_message("assistant", ai_response)

    st.rerun()

elif user_input:
    st.error("Please enter a valid question.")