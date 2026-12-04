from datetime import datetime, UTC, timedelta
import uuid

import jwt

from src.config.security import (
    JWT_ACCESS_TOKEN_MINUTES,
    JWT_ALGORITHM,
    JWT_SECRET_KEY,
    JWT_ISSUER,
    JWT_AUDIENCE,
)
from src.config.settings import APP_NAME
from src.exceptions import InvalidTokenTypeError


class TokenService:
    def __init__(
        self,
        secret_key: str = JWT_SECRET_KEY,
        algorithm: str = JWT_ALGORITHM,
        issuer: str = JWT_ISSUER,
        audience: str = JWT_AUDIENCE,
        access_token_minutes: int = JWT_ACCESS_TOKEN_MINUTES,
    ):
        if secret_key is None:
            raise ValueError("secret_key is required")
        self.secret_key = secret_key
        self.algorithm = algorithm or "HS256"
        self.issuer = issuer or APP_NAME
        self.audience = audience or f"{APP_NAME}-api"
        self.access_token_minutes = access_token_minutes or 30

    def create_access_token(self, user_id: uuid.UUID):
        dt_now = datetime.now(UTC)
        payload = {
            "sub": str(user_id),
            "iat": dt_now,
            "exp": dt_now + timedelta(minutes=int(self.access_token_minutes)),
            "iss": self.issuer,
            "aud": self.audience,
            "jti": str(uuid.uuid4()),
            "token_type": "access",
        }
        return jwt.encode(payload, self.secret_key, algorithm=self.algorithm)

    def verify_access_token(self, access_token: str) -> uuid.UUID:
        payload = jwt.decode(
            access_token,
            self.secret_key,
            algorithms=[self.algorithm],
            issuer=self.issuer,
            audience=self.audience,
            options={
                "require": [
                    "exp",
                    "iat",
                    "iss",
                    "aud",
                    "token_type",
                    "sub",
                    "jti",
                ]
            },
        )

        if payload["token_type"] != "access":
            raise InvalidTokenTypeError("Invalid token type")
        return uuid.UUID(payload["sub"])
