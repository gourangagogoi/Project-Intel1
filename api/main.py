from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="AgentFlowX")
app.include_router(router)
