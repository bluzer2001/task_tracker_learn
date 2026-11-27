from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse

from src.exceptions.base import EntityNotFound


def entity_not_found_handler(request: Request, exc: EntityNotFound):
    # raise HTTPException(status_code=404, detail="Task not found")
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "detail": str(exc),
        },
    )
