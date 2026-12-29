"""Integration (TC-06) and simulated end-to-end (TC-09) checks."""


def test_tc06_repeated_tap_charges_share_once(two_member_order, gateway):
    first = two_member_order.pay_share("SYN_M2", "key-001", 15_000)
    second = two_member_order.pay_share("SYN_M2", "key-001", 15_000)

    assert (first, second) == ("PAID", "PAID")
    assert gateway.charges == [("SYN_M2", 15_000, "key-001")]
    assert gateway.balances["SYN_M2"] == 85_000


def test_tc09_all_shares_paid_delivers_one_card(two_member_order):
    order = two_member_order

    order.pay_share("SYN_M2", "key-101", 15_000)
    assert order.state == "OPEN"
    assert order.deliver_gift() is False
    assert order.cards == []

    order.pay_share("SYN_ORG", "key-102", 15_000)
    assert order.state == "FUNDED"
    assert order.deliver_gift() is True

    assert order.cards == ["SYN_CHAT_A"]
    assert order.state == "DELIVERED"
