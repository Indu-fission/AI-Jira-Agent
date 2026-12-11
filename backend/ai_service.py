import json
import os


from dotenv import load_dotenv
from groq import Groq

from prompts import SYSTEM_PROMPT

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def create_jira_ticket_data(user_input):

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content":SYSTEM_PROMPT  
                },  
                {
                    "role": "user",
                    "content": user_input
                }
                ]
        )  
    except Exception as error:
        print("Groq API error:", error)
        return {"error": "Unable to process the request with Groq API."}
    try:
        answer = response.choices[0].message.content
    except(IndexError, AttributeError) as error:
        print("Error accessing Groq response:", error)
        return {"error": "Groq returned an unexpected response format."}  

    try:
        ticket = json.loads(answer)
    except  json.JSONDecodeError as error:
        print("JSON parsing error:", error)
        return {"error": "Groq returned an invalid JSON response."}

    return ticket
