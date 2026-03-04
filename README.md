# Groq QnA Bot (`01_qna_Groq_bot.py`)

A simple Streamlit chat app that uses **LangChain + Groq** to answer user questions.

## Features
- Chat interface built with Streamlit (`st.chat_input`, `st.chat_message`)
- Groq LLM integration through `langchain_groq.ChatGroq`
- Session-based chat history with `st.session_state`
- Loads environment variables from a `.env` file using `python-dotenv`

## Prerequisites
- Python 3.9+
- A Groq API key

## Installation
```bash
pip install streamlit langchain-groq python-dotenv
```

## Environment Setup
Create a `.env` file in the same folder as the script:

```env
GROQ_API_KEY=your_groq_api_key_here
```

## Run the App
```bash
streamlit run 01_qna_Groq_bot.py
```

Then open the local Streamlit URL shown in your terminal (usually `http://localhost:8501`).

## Model Used
The script currently uses:

- `qwen/qwen3-32b`

You can change it in code:

```python
llm = ChatGroq(model="your-model-name")
```

## How It Works
1. Loads environment variables from `.env`
2. Initializes the Groq chat model
3. Displays previous chat history from Streamlit session state
4. Sends each new user prompt to the model with `llm.invoke(query)`
5. Renders and stores the assistant response

## Notes
- Chat history is stored only for the current Streamlit session.
- If `GROQ_API_KEY` is missing or invalid, model calls will fail.
