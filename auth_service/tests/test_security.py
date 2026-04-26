from app.core.security import hash_password, verify_password, create_access_token, decode_token


def test_hash_password():
    h = hash_password("mypassword")
    assert h != "mypassword"
    assert verify_password("mypassword", h) is True
    assert verify_password("wrongpassword", h) is False


def test_jwt_create_and_decode():
    token = create_access_token({"sub": "42", "role": "admin"})
    payload = decode_token(token)
    assert payload["sub"] == "42"
    assert payload["role"] == "admin"
    assert "iat" in payload
    assert "exp" in payload
