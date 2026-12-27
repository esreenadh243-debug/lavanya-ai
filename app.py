import streamlit as st
from google import gen ai

# 1. Your Gemini API key
client = genai.Client(api_key="YOUR_GEMINI_API_KEY")

# 2. Page title & heading
st.set_page_config(page_title="Swarupa AI", page_icon="✨")
st.title("Swarupa AI")
st.write("Ask me anything in Telugu, English, Hindi, Tamil, or Tenglish!")

# 3. Sidebar Clear Chat button
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# 4. Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 5. Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 6. Take user input
if prompt := st.chat_input("Type your message here..."):
    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate response using Gemini
    with st.chat_message("assistant"):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        st.markdown(response.text)
    st.session_state.messages.append({"role": "assistant", "content": response.text})
