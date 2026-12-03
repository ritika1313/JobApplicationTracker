from fastapi.responses import JSONResponse
from fastapi import Request

class ApplicationNotFoundError(Exception):
    def __init__(self,id: int):
        self.id = id

class InvalidApplicationError(Exception):
    def __init__(self,id: int, reason: str="Invalid Format"):
        self.id = id
        self.reason = reason


class DuplicateApplicationError(Exception):
    def __init__(self,id: int, reason: str="Contains Duplicate"):
        self.id = id
        self.reason = reason


# custom handler 
async def application_not_found_handler(request: Request, exc: ApplicationNotFoundError):
    return JSONResponse(
        status_code=404,
        content={
            "error": "application_not_found",
            "message": f"Application with ID {exc.id} not found",
            "id": exc.id
        }
    )

async def invalid_application_handler(request: Request, exc: InvalidApplicationError):
    return JSONResponse(
        status_code=400,
        content={
            "error": "invalid_application",
            "message": exc.reason,
            "id": exc.id
        }
    )

async def duplicate_application_handler(request: Request, exc: DuplicateApplicationError):
    return JSONResponse(
        status_code=409,
        contet={
            "error": "duplicate_application",
            "message": exc.reason,
            "id": exc.id
        }
    )