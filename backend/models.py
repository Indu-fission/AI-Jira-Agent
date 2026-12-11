from pydantic import BaseModel

class TicketRequest(BaseModel):
   prompt: str




class JiraTicket(BaseModel):
   project_key: str
   summary: str
   problem: str
   steps_to_reproduce: list[str]
   expected_result: str
   actual_result: str
   business_impact: str
   issue_type: str
   priority: str
   assignee: str