import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel,HttpUrl
from typing import Set,List
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
app = FastAPI(
    title="Agent URL Registry Service",
    description="A lightweight service to register and discover agent URLs.",
    version="1.0.0"
)
class AgentRegistration(BaseModel):
    url: HttpUrl
REGISTERED_AGENT_URLS: Set[str] = set()
@app.post("/register",status_code=201)
async def register_agent_url(registration:AgentRegistration):
    agent_url=str(registration.url)
    print(f"Received registration request for agent URL: {agent_url}")
    if agent_url in REGISTERED_AGENT_URLS:
        logger.warning(f"URL {agent_url} is already registered. No action needed.")
    else:
        REGISTERED_AGENT_URLS.add(agent_url)
        logger.info(f"New agent URL registered successfully: {agent_url}")
    print("registered_url",register_agent_url)
    return {
        "message": "Agent URL registered successfully.",
        "registered_url": agent_url
    }
@app.get("/agents", response_model=List[str])
async def get_all_agent_urls():
    logger.info(f"Serving request for all registered agent URLs. Found {len(REGISTERED_AGENT_URLS)} URLs.")
    return sorted(list(REGISTERED_AGENT_URLS)) 

if __name__ == "__main__":
    host = "localhost"
    port = 8000
    print(f"Starting Agent URL Registry Server at http://{host}:{port}")
    uvicorn.run("registry_server:app", host=host, port=port, reload=True)
    
