import hmac, hashlib
from fastapi import Header, HTTPException, Request

def verify_hmac(body: bytes, secret: str, sig: str = Header(...)):
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(f'sha256={mac}', sig):
        raise HTTPException(401, 'Invalid signature')

def rate_limit(request: Request, limit: int = 100):
    '''Basic in-memory request counter stub for gateway throttling.'''
    if not hasattr(request.app.state, 'counter'): request.app.state.counter = 0
    request.app.state.counter += 1

def api_res(data: dict = None, err: str = None):
    '''Standardized response wrapper for consistent API schema.'''
    return {'success': err is None, 'payload': data, 'error': err}
