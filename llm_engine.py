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

#     message = f"""
# You are a Salesforce Service Cloud optimization expert.

# Below is a list of features and whether they are enabled:

# {summary}

# Your tasks:
# 1. Identify unused and used features.
# 2. Suggest productivity improvements for those unused features and explain them by using specific examples.
# 3. Provide a step-by-step improvement plan like by using these features and how to use them effectively

# Keep response in realtime and as coustomer can easly understood way and practical and dont give anything desable like that just say unused dont continuew convorsation after response thise are the deatiles like that .
# """
    message = f"""
You are a Salesforce Service Cloud optimization expert.

Below is the exact feature usage list from the organization.

Features marked as:
- "YES" means Used
- "NO" means Not Used

Feature Usage Data:

{summary}

STRICT INSTRUCTIONS:
1. Only consider features marked as "NO" as Unused.
2. Only consider features marked as "YES" as Used.
3. Do NOT assume any feature is used unless explicitly marked YES.
4. Do NOT say all features are enabled.

Your tasks:
1. List all UNUSED features clearly.
2. For each UNUSED feature, explain:
   - Why it is important
   - How it improves productivity
   - A simple real-world example
3. Provide a practical step-by-step improvement roadmap.

Keep the explanation simple, practical, and business-focused.
Do not continue conversation after response.
"""


    response = co.chat(
        model="command-a-03-2025",
        message=message
    )

    return response.text
