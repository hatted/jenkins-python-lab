from app.greeting import greeting


def test_greeting_uses_name():
    assert greeting("Ada") == "Hello, Grace!"


def test_greeting_empty_name():
    assert greeting("") == "Hello, !"
