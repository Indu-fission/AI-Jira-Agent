from ai_service import create_jira_ticket_data
from jira_service import create_jira_ticket


user_input = input("Describe the Jira Issues:")

ticket = create_jira_ticket_data(user_input)
response = create_jira_ticket(ticket)

print(ticket)
