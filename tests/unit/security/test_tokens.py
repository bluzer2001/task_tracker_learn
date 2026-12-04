import uuid

import pytest

from src.security.tokens import TokenService
import jwt
import faker

fake = faker.Faker()


def _decode_jwt(access_token, token_service):
    return jwt.decode(
        access_token,
        token_service.secret_key,
        algorithms=[token_service.algorithm],
        issuer=token_service.issuer,
        audience=token_service.audience,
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


def test_verify_uuid():
    token_service = TokenService()
    uuid_ = uuid.uuid4()
    access = token_service.create_access_token(uuid_)

    verify_uuid = token_service.verify_access_token(access)
    assert verify_uuid == uuid_


def test_verify_failed_uuid():
    token_service = TokenService()
    uuid_ = uuid.uuid4()
    access = token_service.create_access_token(uuid_)

    payload = _decode_jwt(access, token_service)
    payload["sub"] = str(uuid.uuid4())
    fake_token = jwt.encode(
        payload, token_service.secret_key, algorithm=token_service.algorithm
    )
    assert token_service.verify_access_token(fake_token) != uuid_


def test_verify_invalid_token():
    token_service = TokenService()
    uuid_ = uuid.uuid4()
    access = token_service.create_access_token(uuid_)
    symbol_index = fake.random_int(1, len(access))
    fake_token = (
        access[: symbol_index - 1]
        + fake.random_letter()
        + access[symbol_index:]
    )
    with pytest.raises(jwt.exceptions.InvalidTokenError):
        assert token_service.verify_access_token(fake_token)


def test_verify_expired_token():
    token_service = TokenService()
    uuid_ = uuid.uuid4()
    access = token_service.create_access_token(uuid_)
    payload = _decode_jwt(access, token_service)
    payload["exp"] = fake.past_datetime()

    expired_token = jwt.encode(
        payload, token_service.secret_key, algorithm=token_service.algorithm
    )

    with pytest.raises(jwt.exceptions.ExpiredSignatureError):
        assert token_service.verify_access_token(expired_token)
