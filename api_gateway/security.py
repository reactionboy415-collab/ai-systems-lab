import hmac, hashlib
from fastapi import Request, HTTPException, status

async def validate_hmac(request: Request, secret: str, header: str = "X-Signature"):
    signature = request.headers.get(header)
    if not signature:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    
    body = await request.body()
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, expected):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)

def api_response(data: any, code: int = 200) -> dict:
    return {"status": "ok" if code < 400 else "error", "payload": data, "code": code}
