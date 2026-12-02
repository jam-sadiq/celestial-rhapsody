from pathlib import Path

from celestial_rhapsody.cli import main

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def test_check_json(capsys):
    assert main(["check", str(EXAMPLES / "three_body.json")]) == 0
    assert "OK: 3 bodies" in capsys.readouterr().out


def test_check_txt(capsys):
    assert main(["check", str(EXAMPLES / "three_body.txt")]) == 0


def test_run_writes_gif(tmp_path):
    out = tmp_path / "movie.gif"
    assert main(["run", str(EXAMPLES / "three_body.json"), "-o", str(out), "--final-time", "0.5", "--every", "5"]) == 0
    assert out.stat().st_size > 0


def test_missing_file(tmp_path):
    assert main(["check", str(tmp_path / "nope.json")]) == 1


def test_bad_output_extension(tmp_path):
    assert main(["run", str(EXAMPLES / "three_body.json"), "-o", str(tmp_path / "x.avi"), "--final-time", "0.1"]) == 1
