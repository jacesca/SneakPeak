from pytest_message.listeners import SlackListener
from pytest_message import notify


slack_listener = SlackListener(
    token="",
    chat=''
)


@notify([slack_listener])
def test_sum():
    assert 1 + 1 == 2


@notify([slack_listener])
def test_sum2():
    assert 1 + 1 == 3


@notify([slack_listener])
def test_sum3():
    a = 0
    assert a / a == 1
