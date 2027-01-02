import pytest

from finsight.main import main


def test_demo_runs(capsys: pytest.CaptureFixture[str]) -> None:
    main()
    assert "Total expenses" in capsys.readouterr().out
