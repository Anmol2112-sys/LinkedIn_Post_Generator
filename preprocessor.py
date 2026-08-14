import os
import json

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException


# Load environment variables from key.env
load_dotenv("key.env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is not set. Please check your key.env file."
    )


# Create LLM
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=api_key,
    temperature=0
)


def get_unified_tags(posts):
    template = """
You are given a list of social media posts.

Each post contains tags. Your task is to identify similar tags
and map them to one common, standardized tag.

For example:
"AI" and "Artificial Intelligence" should become "AI".
"ML" and "Machine Learning" should become "Machine Learning".

Return ONLY a JSON object where:
- Each key is an original tag.
- Each value is the unified tag.

Posts:
{posts}

Return the result in this format:

{{
    "AI": "AI",
    "Artificial Intelligence": "AI",
    "ML": "Machine Learning",
    "Machine Learning": "Machine Learning"
}}
"""

    pt = PromptTemplate.from_template(template)

    chain = pt | llm

    response = chain.invoke(
        input={"posts": json.dumps(posts, indent=2)}
    )

    try:
        parser = JsonOutputParser()
        result = parser.parse(response.content)

    except OutputParserException:
        raise OutputParserException(
            "Failed to parse unified tags from the LLM response."
        )

    return result