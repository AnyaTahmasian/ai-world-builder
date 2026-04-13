import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

# 1. Load Environment Variables
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 2. Page Config (MUST be the first Streamlit command)
st.set_page_config(
    page_title="AI World-Builder", 
    page_icon="✨", 
    layout="wide"
)

# 3. Cached Data
@st.cache_data
def load_world_rules():
    rules = {
        "Magic System": "Mana is drawn from the scent of old books.",
        "Gravity": "Low gravity, causing floating islands.",
        "Time": "Days last 40 hours."
    }
    return rules

lore_data = load_world_rules()

# --- UI START ---
st.title("🤖 My Custom AI Tool")
st.markdown("---")
st.info("Welcome, Creator. Use this space to describe landscapes, cultures, or ancient relics. I will help you flesh them out with vivid sensory details.")

with st.sidebar:
    st.header("Settings")
    model_choice = st.selectbox("Model", ["gpt-4o", "gpt-4o-mini"], index=0)
    
    if st.button("Clear Chat History"):
        # Reset to the default system message
        st.session_state.messages = [
            {"role": "system", "content": f"You are a world-building assistant. Focus on sensory details. Use **bolding** for emphasis and ### headers. Current world context: {lore_data}"}
        ]
        st.rerun()
        
    st.divider()
    st.markdown("### 📖 How to use")
    st.info("1. Select your Model.\n2. Type your request.\n3. Use **Clear Chat** to reset.")
    
    with st.expander("Example Prompts"):
        st.write("- 'Describe a market in a city built on the back of a giant turtle.'\n- 'What does the air smell like in a forest of glass trees?'")

# 4. Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": f"You are a world-building assistant. Focus on sensory details. Use **bolding** for emphasis and ### headers. Current world context: {lore_data}"}
    ]

# 5. Display Chat History
for message in st.session_state.messages:
    if message["role"] != "system": # Hide the system prompt from the user
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 6. Chat Logic
if prompt := st.chat_input("What would you like to do?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        with st.status("Consulting the archives...", expanded=True) as status:
            try:
                response = client.chat.completions.create(
                    model=model_choice,
                    messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
                    stream=True,
                )    
                for chunk in response:
                    if chunk.choices[0].delta.content:
                        full_response += chunk.choices[0].delta.content
                        message_placeholder.markdown(full_response + "▌")
                
                message_placeholder.markdown(full_response)
                status.update(label="Vision complete!", state="complete", expanded=False)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
                st.toast("Description generated!", icon="🖋️")
                
            except Exception as e:
                status.update(label="Error in the archives!", state="error")
                st.error(f"An error occurred: {e}")