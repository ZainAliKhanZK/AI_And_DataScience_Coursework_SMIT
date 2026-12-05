# ✦ Nova AI — Intelligent Chat Assistant


🔗 **Live Demo:** [View Project](https://novaaibot.streamlit.app/)

Nova AI is a modern, ChatGPT-inspired AI chatbot built using Python, Streamlit, LangChain, and Groq. It provides an interactive conversational experience with a beautiful dark-themed interface, animated UI elements, dynamic AI model selection, and chat history.

Ask questions, explore ideas, learn new concepts, and interact with AI through a simple yet elegant interface.

## ✨ Features

- 💬 AI-Powered Conversations — Chat with AI using Groq-powered language models.
- 🎨 Modern UI — Beautiful dark theme with glassmorphism-inspired styling.
- 🌈 Animated Interface — Gradient animations, smooth transitions, and interactive hover effects.
- 🤖 Dynamic Model Selection — Fetch and select available Groq models using your API key.
- 🔐 Secure API Key Input — Enter your Groq API key through a password-protected field.
- 🆕 New Conversations — Start fresh chats without losing your model configuration.
- 🕘 Chat History — Switch between conversations within your current session.
- ⚡ Fast AI Responses — Powered by Groq's fast inference infrastructure.
- 🧠 LangChain Integration — Uses LangChain to manage AI interactions.

## 🛠️ Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Core programming language |
| Streamlit | Frontend and UI |
| LangChain | AI application framework |
| Groq API | AI model inference |
| HTML & CSS | Custom UI styling and animations |

## 📂 Project Structure

text

```text
Nova-AI/
│
├── app.py                  # Main Streamlit application
├── langchain_helper.py     # LangChain and Groq integration
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
│
└── screenshots/            # Application screenshots
    ├── home.png
    ├── chat.png
    └── sidebar.png
```

## 🚀 Installation & Setup

Follow these steps to run Nova AI locally.

### 1. Clone the Repository

bash

```bash
git clone https://github.com/YOUR_USERNAME/Nova-AI.git
```

### 2. Navigate to the Project Directory

bash

```bash
cd Nova-AI
```

### 3. Create a Virtual Environment

bash

```bash
python -m venv venv
```

Activate it:

Windows:

bash

```bash
venv\Scripts\activate
```

macOS / Linux:

bash

```bash
source venv/bin/activate
```

### 4. Install Dependencies

bash

```bash
pip install -r requirements.txt
```

Alternatively:

bash

```bash
pip install streamlit langchain langchain-groq
```

### 5. Get Your Groq API Key

1. Visit [Groq Console](<https://console.groq.com/?utm_source=chatgpt.com>).
2. Sign in or create an account.
3. Generate an API key.
4. Copy your API key.

### 6. Run the Application

bash

```bash
streamlit run app.py
```

The application will open in your browser:

text

```text
http://localhost:8501
```

Enter your Groq API key in the sidebar, select an available model, and start chatting\!

## ⚙️ Configuration

Nova AI requires a valid Groq API key to communicate with available language models.

The application provides:

- API key input through the sidebar.
- Dynamic model retrieval.
- AI model selection.
- AI chain initialization.

Security Note: Never upload API keys, passwords, or sensitive credentials to GitHub. For production deployments, use environment variables or Streamlit Secrets.

## 🧠 How It Works

1. The user enters a Groq API key.
2. The application retrieves available models.
3. The user selects an AI model.
4. LangChain initializes the selected model.
5. The user submits a question through the chat interface.
6. The question is processed through the AI chain.
7. The generated response is displayed in the chat window.
8. Conversations are maintained using Streamlit session state.

## 🔮 Future Improvements

- [ ]Real-time AI response streaming.
- [ ]Persistent chat history using SQLite.
- [ ]Delete and rename conversations.
- [ ]Export conversations as PDF or TXT.
- [ ]Light and dark theme switching.
- [ ]Markdown code highlighting.
- [ ]Copy AI responses.
- [ ]File and document uploads.
- [ ]Multiple AI provider integrations.
- [ ]Voice input and text-to-speech.

## 🤝 Contributing

Contributions are welcome\!

If you have ideas for improvements or find a bug:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Submit a Pull Request.

## 📄 License

This project is available under the MIT License.

## 💜 Acknowledgements

Special thanks to the amazing technologies that make Nova AI possible:

- [Streamlit](<https://streamlit.io/?utm_source=chatgpt.com>)
- [LangChain](<https://www.langchain.com/?utm_source=chatgpt.com>)
- [Groq](<https://groq.com/?utm_source=chatgpt.com>)
- [Python](<https://www.python.org/?utm_source=chatgpt.com>)
