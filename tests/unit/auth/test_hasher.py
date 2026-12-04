from src.auth.password_hasher import PasswordHasher
import faker

faker_ = faker.Faker()


def test_verify_success():
    passw = faker_.password()
    hasher = PasswordHasher()
    hashed = hasher.hash(passw)
    assert hasher.verify(passw, hashed)


def test_verify_failure():
    hasher = PasswordHasher()
    hashed = hasher.hash(faker_.password())
    assert not hasher.verify(faker_.password(), hashed)
