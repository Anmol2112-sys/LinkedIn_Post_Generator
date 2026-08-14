import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv("key.env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is not set. Please check your key.env file."
    )
 
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=api_key,
    temperature=0
)


def get_unified_tags(tags):
    """
    Takes a list of tags and uses the LLM
    to combine similar tags into unified tags.
    """

    prompt = f"""
You are given a list of tags related to LinkedIn posts.

Your task is to:
1. Combine similar or duplicate tags.
2. Remove unnecessary tags.
3. Keep the tags short and relevant.
4. Return only the final unified tags as a Python list.

Input tags:
{tags}

Example:
Input:
["AI", "Artificial Intelligence", "Machine Learning", "ML", "Python"]

Output:
["AI", "Machine Learning", "Python"]
"""

    response = llm.invoke(prompt)

    return response.content