from fastapi import FastAPI
from fastapi.requests import Request
import time
import logging

from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware


logger = logging.getLogger("uvicorn.access")
logger.disabled = False


def register_middleware(app: FastAPI):

    @app.middleware("http")
    async def custom_login(request: Request, call_next):
        start_time = time.time()

        response = await call_next(request)

        process_time = time.time() - start_time

        message = (
            f"{request.method} - "
            f"{request.url.path} "
            f"{response.status_code} - "
            f"completed after {process_time:.4f}s"
        )

        print(message)

        return response

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
        allow_credentials=False,
    )

    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=["*"],
    )