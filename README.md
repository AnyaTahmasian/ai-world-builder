# 🤖 AI World-Builder Assistant

A professional "No-Code" MVP built with **Streamlit** and **OpenAI**. This tool is designed for writers, game designers, and world-builders to flesh out immersive environments with high sensory detail and consistent internal logic.

## 🚀 Features

- **Sensory-Focused Descriptions:** Driven by a specialized system prompt to avoid clichés and focus on sight, sound, smell, and touch.
- **Dynamic World Context:** Utilizes cached lore data (Magic Systems, Gravity, etc.) that the AI references automatically.
- **Persistent Memory:** Chat history is maintained during the session using Streamlit Session State.
- **Model Toggling:** Switch between `GPT-4o` for complex reasoning and `GPT-4o-mini` for speed and cost-efficiency.
- **Streaming UI:** Real-time text generation for a responsive, modern user experience.

## 🛠️ Tech Stack

- **Frontend/Backend:** [Streamlit](https://streamlit.io/)
- **AI Engine:** [OpenAI API](https://openai.com/api/) (GPT-4o)
- **Environment Management:** `python-dotenv`
- **Language:** Python 3.10+

## 📦 Installation & Local Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/ai-world-builder.git](https://github.com/YOUR_USERNAME/ai-world-builder.git)
   cd ai-world-builder