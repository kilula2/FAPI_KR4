from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

class CustomExceptionA(Exception):
    pass

class CustomExceptionB(Exception):
    pass

class ErrorResponse(BaseModel):
    detail: str
    status_code: int

@app.exception_handler(CustomExceptionA)
async def handler_a(request: Request, exc: CustomExceptionA):
    return JSONResponse(
        status_code=403,
        content={"detail": "Forbidden: CustomExceptionA occurred", "status_code": 403}
    )

@app.exception_handler(CustomExceptionB)
async def handler_b(request: Request, exc: CustomExceptionB):
    return JSONResponse(
        status_code=404,
        content={"detail": "Not Found: CustomExceptionB occurred", "status_code": 404}
    )

@app.get("/trigger-a")
def trigger_a(raise_error: bool = True):
    if raise_error:
        raise CustomExceptionA()
    return {"message": "OK"}

@app.get("/trigger-b/{item_id}")
def trigger_b(item_id: int):
    if item_id == 0:
        raise CustomExceptionB()
    return {"item_id": item_id, "message": "OK"}