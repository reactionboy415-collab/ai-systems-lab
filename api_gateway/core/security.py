import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

def api_response(data: any, code: int = 200) -> JSONResponse:
    return JSONResponse(status_code=code, content={"status": "success", "result": data})

async def verify_hmac(request: Request, secret: str):
    signature = request.headers.get("X-Hub-Signature-256", "")
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(f"sha256={expected}", signature):
        raise HTTPException(status_code=401, detail="Invalid HMAC signature")

# Note: Rate limiting is handled via the 'slowapi' extension in dependencies.py
