import hmac, hashlib
from fastapi import HTTPException
from fastapi.responses import JSONResponse

def verify_hmac_signature(secret: str, payload: bytes, signature: str):
    expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=401, detail="Invalid Signature")

def api_response(data: dict, status: int = 200):
    return JSONResponse(content={"status": "success", "result": data}, status_code=status)

_counters = {}
def apply_rate_limit(client_id: str, threshold: int = 100):
    _counters[client_id] = _counters.get(client_id, 0) + 1
    if _counters[client_id] > threshold:
        raise HTTPException(status_code=429, detail="Quota Exceeded")
