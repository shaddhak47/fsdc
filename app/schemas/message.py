from pydantic import BaseModel

class PingRequest(BaseModel):
    # THE BUG IS HERE on the server side.
    # The server is expecting a key named 'message', not 'data'.
    data: str

class PongResponse(BaseModel):
    response: str