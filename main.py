from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
import asyncio
from browser_controller import BrowserController

app = FastAPI(title="AI Browser Platform API")

controller: Optional[BrowserController] = None

class ActionRequest(BaseModel):
    action: str
    params: Optional[Dict[str, Any]] = None

@app.on_event("startup")
async def startup_event():
    global controller
    controller = BrowserController(headless=True, user_data_dir="./user_profile")
    await controller.initialize()

@app.on_event("shutdown")
async def shutdown_event():
    global controller
    if controller:
        await controller.close()

@app.post("/action")
async def perform_action(request: ActionRequest):
    if not controller:
        raise HTTPException(status_code=503, detail="Controller no inicializado")
    result = await controller.perform_action({"action": request.action, "params": request.params or {}})
    return result

@app.get("/status")
async def status():
    if controller and controller.page:
        return {"status": "running", "current_url": controller.page.url}
    return {"status": "not_initialized"}