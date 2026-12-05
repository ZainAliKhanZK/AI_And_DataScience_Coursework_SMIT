
from groq import Groq
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory


# Store conversation histories
store = {}


def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]


def get_models(api_key):
    """Groq se available chat models laata hai."""

    ids = [m.id for m in Groq(api_key=api_key).models.list().data]

    skip = (
        "whisper", "tts", "guard", "prompt-",
        "compound", "orpheus", "allam"
    )

    good = [
        i for i in ids
        if not any(s in i for s in skip)
    ]

    return sorted(good, key=lambda i: (not i.startswith("llama"), i))


def create_chain(api_key, model):
    """Model + Prompt + Chain + Memory."""

    # 1. MODEL
    llm = ChatGroq(
        groq_api_key=api_key,
        model=model,
        temperature=0.7
    )

    # 2. PROMPT
    prompt = PromptTemplate(
        input_variables=["history", "question"],
        template=(
            "Tum ek friendly AI assistant ho. Jawab short aur clear do.\n"
            "Hamesha sirf Roman Urdu ya English mein likho. "
            "Arabic ya Urdu script kabhi mat likho.\n\n"
            "Purani baatein:\n{history}\n\n"
            "User: {question}\n"
            "AI:"
        ),
    )

    # 3. CHAIN
    chain = prompt | llm | StrOutputParser()

    # 4. MEMORY
    conversation = RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key="question",
        history_messages_key="history"
    )

    return conversation


def ask(chain, question, session_id="default"):
    """Chain se jawab lo aur conversation remember karo."""

    response = chain.invoke(
        {"question": question},
        config={
            "configurable": {
                "session_id": session_id
            }
        }
    )

    return response
