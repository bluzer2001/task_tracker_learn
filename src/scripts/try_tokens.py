import uuid

from src.security.tokens import TokenService


tokenService = TokenService()

uuid_ = uuid.uuid4()

access = tokenService.create_access_token(uuid_)
print(uuid_)
print(access)

verify_access = tokenService.verify_access_token(access)

print(verify_access)
