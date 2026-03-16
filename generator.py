import groq
from config import GROQ_API_KEY

def generate_answer(query: str, context_chunks: list[dict]):
    """
    Generates an answer using Groq LLM based on retrieved context.
    """
    if not GROQ_API_KEY:
        return "Error: GROQ_API_KEY not set. Please check your .env file."

    client = groq.Groq(api_key=GROQ_API_KEY)
    
    # Construct the context block
    context_text = ""
    for i, chunk in enumerate(context_chunks):
        context_text += f"Document Chunk {i+1} (Source: {chunk['source']}):\n{chunk['text']}\n\n"
    
    system_prompt = (
        "You are an expert Q&A assistant. Use the provided context to answer the user's question. "
        "If the answer is not contained within the context, state that you don't have enough information. "
        "Always cite the sources used in your answer."
    )
    
    user_prompt = f"""Use the following pieces of retrieved context to answer the question at the end.

CONTEXT:
{context_text}

QUESTION:
{query}

ANSWER:"""
    
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            model="llama-3.1-8b-instant",
            temperature=0.2,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error generating answer: {str(e)}"
