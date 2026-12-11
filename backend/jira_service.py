import os
import base64
import requests

from dotenv import load_dotenv
from formatter import build_jira_description

load_dotenv()

JIRA_BASE_URL = os.getenv("JIRA_BASE_URL")
JIRA_EMAIL = os.getenv("JIRA_EMAIL")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN")

credentials = f"{JIRA_EMAIL}:{JIRA_API_TOKEN}"
encoded_credentials = base64.b64encode(credentials.encode()).decode()
authorization = f"Basic {encoded_credentials}"

def create_jira_ticket(ticket):
    account_id = None

    if ticket["assignee"]:
        account_id = get_account_id(ticket["assignee"])
        print("Account ID:", account_id)

    description = build_jira_description(ticket)
    print("Project Key received from Groq:", ticket["project_key"])

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": authorization

    }

    payload = {
        "fields": {
            "project": {
                "key": ticket["project_key"]
            },
            "summary": ticket["summary"],
            "description": description,
            "issuetype": {
                "name": ticket["issue_type"]
            },
            "priority": {
                "name": ticket["priority"]
            }
            
        }
    }
    if account_id:
        payload["fields"]["assignee"] = {
        "id": account_id
    }
    create_issue_url = f"{JIRA_BASE_URL}/rest/api/3/issue"
    response = requests.post(
    create_issue_url,
    headers=headers,
    json=payload
    )

    if response.status_code != 201:
        print("Ticket Creation Failed")
        print("Jira Status Code:", response.status_code)
        print("Jira Response:", response.text)
        return None
    
    print("Ticket Created Successfully")
    return response    



    
def get_account_id(assignee_name):
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": authorization
    }
    user_search_url = f"{JIRA_BASE_URL}/rest/api/3/user/search"

    response = requests.get(
        user_search_url,
        headers=headers,
        params={
            "query": assignee_name
        }
    )
    users = response.json()
    for user in users:
        if user["displayName"].lower() == assignee_name.lower():
            return user["accountId"]
    return None    