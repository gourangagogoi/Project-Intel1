from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="AI-AGENT")
app.include_router(router)
