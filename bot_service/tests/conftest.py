import pytest
import fakeredis.aioredis
from app.infra import redis as redis_module


@pytest.fixture(autouse=True)
def fake_redis(monkeypatch):
    """Подменяет get_redis на fakeredis."""
    fake_conn = fakeredis.aioredis.FakeRedis(decode_responses=True)

    def mock_get_redis():
        return fake_conn

    monkeypatch.setattr("app.infra.redis.get_redis", mock_get_redis)
    monkeypatch.setattr("app.bot.handlers.get_redis", mock_get_redis)
    return fake_conn
