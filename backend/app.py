from fastapi import FastAPI , HTTPException ,Request ,Body
from models import TicketRequest, JiraTicket
from ai_service import create_jira_ticket_data
from jira_service import create_jira_ticket

app =  FastAPI()

@app.get("/")

def home():
    return {"message": "Welcome to AI Jira Agent!"}

@app.post("/create_ticket")
def create_ticket(request: TicketRequest):
    ticket = create_jira_ticket_data(request.prompt)
    if "error" in ticket:
        raise HTTPException(
            status_code=500,
            detail=ticket["error"]
        )
    
    validated_ticket = JiraTicket(**ticket)

    response = create_jira_ticket(validated_ticket.model_dump())

    if response is None:
        raise HTTPException(
            status_code=500,
            detail= "unable to create Jira ticket."
        )

    jira_data = response.json()

    return{
        "message": "Ticket created successfully",
        "ticket_key": jira_data['key']
    }


@app.post("/google-chat")
async def google_chat(event: dict = Body(...)):
    # 1. Check the event type sent by Google Chat
    if event.get("type") != "MESSAGE":
        return {}

    # 2. Extract the message text
    message = event.get("message", {})
    message_text = message.get("text", "").strip()

    if not message_text:
        return {"text": "Please provide a message for the Jira ticket."}

    # 3. Ask Groq AI to generate Jira ticket details
    ticket = create_jira_ticket_data(message_text)

    if "error" in ticket:
        return {"text": ticket["error"]}

    # 4. Validate the ticket fields
    try:
        validated_ticket = JiraTicket(**ticket)
    except Exception as error:
        print("Ticket validation error:", error)
        return {"text": "Unable to prepare the Jira ticket. Please try again."}

    # 5. Create the ticket in Jira
    response = create_jira_ticket(validated_ticket.model_dump())

    if response is None:
        return {"text": "Unable to create the Jira ticket. Please try again."}

    # 6. Get the created Jira ticket key
    jira_data = response.json()
    ticket_key = jira_data["key"]

    # 7. Reply to Google Chat
    return {
        "text": f"Jira ticket created successfully: {ticket_key}"
    }

    
#to run fast api server use the command below
#uvicorn FILE_NAME : FASTAPI_VARIABLE --reload
#uvicorn app : app --reload
#       ↑     ↑
#    app.py   app = FastAPI()
# uvicorn app:app --reload
#here first app is the name of the file and second appwill is the name of the fastapi variable
#reload is used to automatically reload the server when code changes are made
#after decorator we have to use the fastapi assigned variable only for every end point