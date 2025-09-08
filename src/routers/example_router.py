# src/routers/flow_router.py

from typing import Optional
from uuid import uuid4
from datetime import datetime
from zoneinfo import ZoneInfo
import json

from fastapi import (
    APIRouter,
    Request,
    Depends,
    BackgroundTasks,
)
from pydantic import BaseModel
from src.core.logger import logger

router = APIRouter()

class ExampleRequest(BaseModel):
    example: str

class ExampleResponse(BaseModel):
    success: bool

@router.post(
    "/example",
    status_code=201,
    operation_id="example",
    response_model=ExampleResponse,
)
async def flow_step_1(
    body: ExampleRequest,
    request: Request,
    background_tasks: BackgroundTasks,
):
    logger.info(f"Example: {body}")
    return {
        "success": True,
    }

