# src/core/security.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List


def get_allowed_origins() -> List[str]:
    origins = [
        "http://localhost:3000",
    ]
    return origins


def setup_cors(app: FastAPI) -> None:
    allowed_origins = get_allowed_origins()
    print("CORS allowed origins:", allowed_origins)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["*"],
    )
