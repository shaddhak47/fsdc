from fastapi import FastAPI
from .routers import ping

app = FastAPI(title="Mini Quber")

# Include the ping router
app.include_router(ping.router)

@app.get("/")
async def root():
    """A simple root endpoint to confirm the server is running."""
    return {"status": "Server is running"}