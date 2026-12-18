from src.legacy_module import process


def test_none():
    # Проверка результата pytest.
    assert process(None) == []  # noqa: S101
