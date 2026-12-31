from fastapi import Request, HTTPException, status
import hmac, hashlib, time

class GatewaySecurity:
    @staticmethod
    async def validate_hmac(request: Request, secret: str):
        sig = request.headers.get("X-Signature-256", "")
        body = await request.body()
        expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, sig):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    @staticmethod
    def wrap(data: any, limit: int = 60):
        return {"status": "success", "data": data, "limit": limit, "ts": time.time()}

    async def check_rate(self, client_id: str):
        return True # Placeholder for Redis-based rate limiting logic
