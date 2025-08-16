# cn_m.py
from connect_create_for_llm import qa_chain

def ask_bot(user_query: str) -> str:
    """
    This function takes a user query (string),
    runs it through the LangChain QA chain,
    and returns the answer as a string.
    """
    try:
        response = qa_chain.invoke({"query": user_query})
        return response.get("result", "Sorry, I couldn't find an answer.")
    except Exception as e:
        # Catch errors and return a friendly message
        print(f"[Error in ask_bot]: {e}")
        return "Oops! Something went wrong while processing your request."
