import os
import cohere
from dotenv import load_dotenv

load_dotenv()

co = cohere.Client(os.getenv("COHERE_API_KEY"))


def generate_ai_recommendations(capability_results):
    """
    Sends only YES/NO results to LLM
    """

    summary = "\n".join(
        [f"{k}: {v}" for k, v in capability_results.items()]
    )

    message = f"""
You are a Salesforce Service Cloud optimization expert.

Below is a list of features and whether they are enabled:

{summary}

Your tasks:
1. Identify unused and used features.
2. Suggest productivity improvements for those unused features and explain them by using specific examples.
3. Provide a step-by-step improvement plan like by using these features and how to use them effectively

Keep response in realtime and as coustomer can easly understood way and practical.
"""

    response = co.chat(
        model="command-a-03-2025",
        message=message
    )

    return response.text
