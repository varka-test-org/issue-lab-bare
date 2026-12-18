from notes.store import search


def test_search():
    assert search([{"id": "1", "text": "milk"}], "milk")
