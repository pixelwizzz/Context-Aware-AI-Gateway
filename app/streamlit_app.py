import streamlit as st
import requests

# Set page config
st.set_page_config(page_title="AI Gateway", page_icon="🚦", layout="centered")

st.title("🚦 Context-Aware AI Gateway")
st.markdown("Test the middleware prompt routing system.")

# UI Components
intent = st.selectbox("Select Intent Context", ["general", "coding", "summary"])
user_input = st.text_area("Raw User Input", placeholder="Type a messy question here...")

if st.button("Send through Gateway"):
    if not user_input:
        st.warning("Please enter some text!")
    else:
        with st.spinner("Processing through API..."):
            # Make the HTTP request to your FastAPI backend
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/v1/chat",
                    json={"user_input": user_input, "intent_context": intent}
                )

                if response.status_code == 200:
                    data = response.json()

                    st.success("Successfully routed through Gateway!")

                    st.subheader("🛠️ Optimized Prompt (Sent to AI)")
                    st.code(data["optimized_prompt"], language="text")

                    st.subheader("🤖 AI Response")
                    st.info(data["mock_ai_response"])
                else:
                    st.error(f"API Error: {response.text}")

            except requests.exceptions.ConnectionError:
                st.error("Could not connect to FastAPI. Is it running on port 8000?")