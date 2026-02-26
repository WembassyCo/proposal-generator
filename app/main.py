from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
app = FastAPI()
class LineItem(BaseModel):
    description: str
    quantity: int
    rate: float
class ProposalRequest(BaseModel):
    client_name: str
    project_type: str
    line_items: List[LineItem]
@app.post("/proposal/generate")
def generate_proposal(req: ProposalRequest):
    total = sum(item.quantity * item.rate for item in req.line_items)
    proposal = {
        "client": req.client_name,
        "type": req.project_type,
        "items": req.line_items,
        "total": total,
        "valid_for_days": 30
    }
    return proposal