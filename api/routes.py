from fastapi import APIRouter
from sdk.flow_sdk import submit_flow

router = APIRouter()

@router.post("/run")
def run_flow(flow: dict):
    submit_flow(flow)
    return {"status": "submitted"}
