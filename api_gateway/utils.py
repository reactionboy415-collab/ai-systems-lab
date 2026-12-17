import hmac, hashlib
from fastapi import Request, HTTPException
from typing import Any

def wrap_json(data: Any, status: str = 'success') -> dict:
    return {'status': status, 'data': data}

async def validate_hmac(request: Request, secret: str, header: str = 'X-Hub-Signature-256'):
    signature = request.headers.get(header, '')
    body = await request.body()
    expected = 'sha256=' + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, expected):
        raise HTTPException(status_code=401, detail='Invalid signature')
    return True
