from fastapi import APIRouter, HTTPException

# Note the relative imports for a modular structure
from ..schemas.message import PingRequest, PongResponse

router = APIRouter()

@router.post("/ping", response_model=PongResponse)
async def get_pong(request: PingRequest):
    """
    Receives a JSON body and expects a specific value to return a pong.
    """
    if request.data == "ping":
        return {"response": "pong"}
    else:
        # If the value is not 'ping', raise an error.
        raise HTTPException(status_code=400, detail="Invalid ping request") 