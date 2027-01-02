import hmac, hashlib
from fastapi import Request, HTTPException, Response
from fastapi.responses import JSONResponse

def standard_json(data: dict, status: int = 200) -> JSONResponse:
    return JSONResponse({"success": True, "result": data}, status_code=status)

async def validate_hmac(request: Request, secret: str):
    signature = request.headers.get("X-Signature-SHA256")
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not signature or not hmac.compare_digest(signature, expected):
        raise HTTPException(status_code=401, detail="Invalid Auth")

async def inject_rate_limits(res: Response, limit: int, used: int):
    res.headers["X-RateLimit-Limit"] = str(limit)
    res.headers["X-RateLimit-Remaining"] = str(max(0, limit - used))
