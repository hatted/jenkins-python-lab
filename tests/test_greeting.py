from app.greeting import greeting, morning_greeting


def test_greeting_uses_name():
    assert greeting("Ada") == "Hello, Ada!"


def test_greeting_empty_name():
    assert greeting("") == "Hello, !"
