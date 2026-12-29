"""Unit checks for REQ-02 / R2."""
import pytest

from app.group_gift import GroupOrder, split_shares


def test_tc02_ten_members_organiser_pays_remainder(members):
    ten = members(10)

    shares = split_shares(50_009, ten)

    assert shares["SYN_ORG"] == 5_010
    assert [shares[m] for m in ten[1:]] == [5_000] * 9
    assert sum(shares.values()) == 50_009


def test_tc04_eleven_contributors_are_rejected(members, gateway):
    with pytest.raises(ValueError, match="2 to 10"):
        GroupOrder("SYN_CHAT_A", 55_000, members(11), gateway)

    assert gateway.charges == []
