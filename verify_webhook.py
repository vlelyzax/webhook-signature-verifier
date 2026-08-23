import hmac, hashlib
def verify(payload: bytes, signature: str, secret: str) -> bool:
    mac = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(mac, signature)
