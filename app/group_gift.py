"""Educational mock of the planned KakaoTalk group gift. Not Kakao code.

Business rules are the [ASSUMPTION] rules of Assignment 3.
"""
from dataclasses import dataclass, field

MIN_MEMBERS = 2
MAX_MEMBERS = 10


def split_shares(total: int, members: list[str]) -> dict[str, int]:
    """Whole-KRW shares. members[0] is the organiser and pays the remainder."""
    n = len(members)
    if not MIN_MEMBERS <= n <= MAX_MEMBERS:
        raise ValueError(f"Contributors must be {MIN_MEMBERS} to {MAX_MEMBERS}, got {n}")
    if len(set(members)) != n:
        raise ValueError("Contributors must be unique")
    if total <= 0:
        raise ValueError("Total must be positive")
    base, remainder = divmod(total, n)
    shares = {member: base for member in members}
    shares[members[0]] += remainder
    return shares


class FakeKakaoPay:
    """In-memory payment stub. No network, no real money."""

    def __init__(self, balances: dict[str, int]):
        self.balances = dict(balances)
        self.charges: list[tuple[str, int, str]] = []

    def charge(self, member: str, amount: int, request_key: str) -> str:
        if self.balances[member] < amount:
            return "DECLINED"
        self.balances[member] -= amount
        self.charges.append((member, amount, request_key))
        return "SUCCESS"


@dataclass
class GroupOrder:
    chat_id: str
    total: int
    members: list[str]
    gateway: FakeKakaoPay
    state: str = "OPEN"
    cards: list[str] = field(default_factory=list)  # chat ids that got a card

    def __post_init__(self):
        self.shares = split_shares(self.total, self.members)
        self.status = {member: "UNPAID" for member in self.members}
        self._results: dict[str, str] = {}

    def pay_share(self, member: str, request_key: str, amount: int) -> str:
        if self.state != "OPEN":
            return "REJECT_CLOSED"
        if request_key in self._results:
            return self._results[request_key]
        if self.status[member] in ("PAID", "PENDING"):
            return self.status[member]  # no new charge
        if amount != self.shares[member]:
            return "REJECT_AMOUNT"
        result = self.gateway.charge(member, amount, request_key)
        if result == "SUCCESS":
            self.status[member] = "PAID"
        elif result == "TIMEOUT":
            self.status[member] = "PENDING"
        else:
            self.status[member] = "UNPAID"
        self._results[request_key] = self.status[member]
        if all(s == "PAID" for s in self.status.values()):
            self.state = "FUNDED"
        return self.status[member]

    def deliver_gift(self) -> bool:
        """Delivery event. A repeated or early event posts no card."""
        if self.state != "FUNDED":
            return False
        self.cards.append(self.chat_id)
        self.state = "DELIVERED"
        return True
