import streamlit as st
from google import gen ai

# 1. Mee Gemini API key
client = genai.Client(
    api_key="AQ.Ab8RN6Ikw-TnTBgAeLag56_0ccEvGAKXKnGAXWHaegsaQODWzA"
)

# Page title & heading ni "Lavanya" ga marcham
st.set_page_config(page_title="Lavanya AI", page_icon="✨")
st.title("✨ Lavanya")
st.caption("Ask me anything in Telugu, Tinglish, Hindi, Tamil, or English!")

# 2. Sidebar lo Clear Chat button
if st.sidebar.button("Clear Chat"):
  st.session_state.messages = []
  st.rerun()

# 3. Chat history save chesukovadam
if "messages" not in st.session_state:
  st.session_state.messages = []

for msg in st.session_state.messages:
  with st.chat_message(msg["role"]):
    st.markdown(msg["content"])

# 4. Kotha question adige chat box
if query := st.chat_input("Lavanya ni edhaina adagandi..."):
  st.session_state.messages.append({"role": "user", "content": query})
  with st.chat_message("user"):
    st.markdown(query)

  with st.chat_message("assistant"):
    with st.spinner("Thinking..."):
      prompt = (
          "Your name is Lavanya. You are a helpful AI assistant. Understand"
          " Indian languages (including Telugu, Hindi, Tamil, Kannada,"
          " Malayalam, etc.) and Hinglish/Tinglish (Indian languages written"
          " in English letters). Always reply in the exact same language and"
          f" script the user used.\nQuestion: {query}"
      )
      response = client.models.generate_content(
          model="gemini-3.5-flash-lite", contents=prompt
      )
      st.markdown(response.text)

  st.session_state.messages.append(
      {"role": "assistant", "content": response.text}
  )
