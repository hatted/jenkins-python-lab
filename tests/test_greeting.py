from app.greeting import greeting, morning_greeting


def test_greeting_uses_name():
    assert greeting("Ada") == "Hello, Ada!"


def test_greeting_empty_name():
    assert greeting("") == "Hello, !"


def test_morning_greeting():
    assert morning_greeting("Ada") == "Good morning, Ada!"


def test_morning_greeting_empty_name():
    assert morning_greeting("") == "Good morning, !"


def test_morning_greeting_full_name():
    assert morning_greeting("Ada Lovelace") == "Good morning, Ada Lovelace!"
