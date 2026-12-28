import hmac, hashlib
from fastapi import Request, HTTPException, status
from pydantic import BaseModel

class ApiResponse(BaseModel):
    success: bool
    data: dict | list | None = None
    error: str | None = None

async def validate_hmac(request: Request, secret: str, signature: str):
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return True
