import hmac, hashlib
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

class SecurityUtils:
    @staticmethod
    def wrap_response(data: dict, status: int = 200) -> JSONResponse:
        return JSONResponse(content={"status": "success", "data": data}, status_code=status)

    @staticmethod
    async def verify_hmac(request: Request, secret: str, header: str = "X-Hub-Signature-256"):
        signature = request.headers.get(header)
        body = await request.body()
        mac = hmac.new(secret.encode(), body, hashlib.sha256)
        expected = f"sha256={mac.hexdigest()}"
        if not signature or not hmac.compare_digest(expected, signature):
            raise HTTPException(status_code=401, detail="Invalid HMAC signature")
