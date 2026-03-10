from pathlib import Path

from calendar_workflow.config import _parse_env_file


def test_parse_env_file_ignores_comments(tmp_path: Path) -> None:
    env_file = tmp_path / "calendar.env"
    env_file.write_text("# comment\nA=1\n\nB=2\n", encoding="utf-8")
    assert _parse_env_file(env_file) == {"A": "1", "B": "2"}
