✦ Nova AI — Intelligent Chat Assistant

Nova AI is a modern, ChatGPT-inspired AI chatbot built with Python, Streamlit, LangChain, and Groq. It provides an interactive conversational experience with a beautiful dark-themed interface, animated UI elements, dynamic AI model selection, and conversation history.

Ask questions, explore ideas, learn new concepts, and interact with AI through a simple yet elegant interface.

✨ Features
💬 AI-Powered Conversations — Chat with AI using Groq-powered language models.
🎨 Modern UI — Beautiful dark theme with glassmorphism-inspired styling.
🌈 Animated Interface — Gradient animations, smooth transitions, and interactive hover effects.
🤖 Dynamic Model Selection — Fetch and select available Groq models using your API key.
🔐 Secure API Key Input — Enter your Groq API key through a password-protected field.
🆕 New Conversations — Start fresh chats without losing your model configuration.
🕘 Chat History — Switch between conversations within your current session.
⚡ Fast AI Responses — Powered by Groq's fast inference infrastructure.
🧠 LangChain Integration — Uses LangChain to manage the AI interaction pipeline.
🛠️ Tech Stack
Technology	Purpose
Python	Core programming language
Streamlit	Frontend and UI
LangChain	AI application framework
Groq API	AI model inference
HTML & CSS	Custom UI styling and animations
📸 Interface Preview
Add screenshots of your application here.
text
screenshots/
├── home.png
├── chat.png
└── sidebar.png


You can add screenshots using Markdown:

markdown
![Nova AI Home](screenshots/home.png)

📂 Project Structure
text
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

🚀 Installation & Setup

Follow these steps to run Nova AI locally.

1. Clone the Repository
bash
git clone https://github.com/YOUR_USERNAME/Nova-AI.git

2. Navigate to the Project Directory
bash
cd Nova-AI

3. Create a Virtual Environment (Recommended)
bash
python -m venv venv


Activate it:

Windows:

bash
venv\Scripts\activate


macOS / Linux:

bash
source venv/bin/activate

4. Install Dependencies
bash
pip install -r requirements.txt


Alternatively:

bash
pip install streamlit langchain langchain-groq

5. Get Your Groq API Key
Visit Groq Console.
Sign in or create an account.
Generate an API key.
Copy your API key.
6. Run the Application
bash
streamlit run app.py


Your application will open in your browser, usually at:

text
http://localhost:8501


Enter your Groq API key in the sidebar, select an available model, and start chatting!

⚙️ Configuration

Nova AI requires a valid Groq API key to communicate with available language models.

The application provides:

API key input through the sidebar.
Dynamic model retrieval.
Model selection.
AI chain initialization.

Security Note: Never commit API keys, passwords, or other sensitive credentials to GitHub. For production deployments, use environment variables or Streamlit Secrets.

🧠 How It Works

Nova AI uses a simple AI interaction pipeline:

The user enters a Groq API key.
The application retrieves the available models.
The user selects an AI model.
LangChain initializes the selected model.
The user submits a question through the chat interface.
The question is processed through the AI chain.
The generated response is displayed in the chat window.
Conversations are maintained in Streamlit session state.
🔮 Future Improvements

Some features planned for future versions:

Real-time AI response streaming.
Persistent chat history using SQLite.
Delete and rename conversations.
Export conversations as PDF or TXT.
Light and dark theme switching.
Markdown code highlighting.
Copy AI responses.
File and document uploads.
Multiple AI provider integrations.
Voice input and text-to-speech.
🤝 Contributing

Contributions are welcome!

If you have ideas for improvements or find a bug:

Fork the repository.
Create a new branch.
Make your changes.
Submit a Pull Request.
📄 License

This project is open-source and available under the MIT License.

💜 Acknowledgements

Special thanks to the amazing technologies that make Nova AI possible:

Streamlit
LangChain
Groq
Python

<p align="center">
<strong>✦ Nova AI</strong>
<br>
<i>Intelligence Reimagined.</i>
<br><br>
Built with 💜 using Python, Streamlit, LangChain & Groq.
</p>
