"""Synthetic data only. Every test gets fresh objects (function scope)."""
import pytest

from app.group_gift import FakeKakaoPay, GroupOrder


@pytest.fixture
def members():
    """Factory: SYN_ORG plus SYN_M2..SYN_Mn."""
    def make(n: int) -> list[str]:
        return ["SYN_ORG"] + [f"SYN_M{i}" for i in range(2, n + 1)]
    return make


@pytest.fixture
def gateway(members):
    """Fake wallet: 100,000 KRW for each of 11 synthetic accounts."""
    return FakeKakaoPay({m: 100_000 for m in members(11)})


@pytest.fixture
def two_member_order(members, gateway):
    return GroupOrder("SYN_CHAT_A", 30_000, members(2), gateway)
