from fastapi import FastAPI, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List

EMAIL = "23f2003326@ds.study.iitm.ac.in"
API_KEY = "ak_stgu47sc02bqq30mthby5ape"

app = FastAPI()

# Open CORS for browser grader
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Event(BaseModel):
    user: str
    amount: float
    ts: int


class EventRequest(BaseModel):
    events: List[Event]


@app.post("/analytics")
def analytics(
    body: EventRequest,
    x_api_key: str = Header(None)
):
    if x_api_key != API_KEY:
        return JSONResponse(
            status_code=401,
            content={"detail": "Unauthorized"}
        )

    events = body.events

    total_events = len(events)

    unique_users = len(set(e.user for e in events))

    revenue = sum(e.amount for e in events if e.amount > 0)

    totals = {}

    for e in events:
        if e.amount > 0:
            totals[e.user] = totals.get(e.user, 0) + e.amount

    top_user = max(totals, key=totals.get) if totals else ""

    return {
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": revenue,
        "top_user": top_user,
    }