from cli import main

GOC = "def f(a):\n    s = 0\n    for x in a:\n        s += x\n    return s\n"
DOI_TEN = "def g(b):\n    t = 0\n    for y in b:\n        t += y\n    return t\n"


def test_hai_file(tmp_path, capsys):
    a = tmp_path / "a.py"
    b = tmp_path / "b.py"
    a.write_text(GOC)
    b.write_text(DOI_TEN)
    assert main([str(a), str(b), "--k", "3", "--w", "2"]) == 0
    assert "100.00%" in capsys.readouterr().out


def test_thu_muc_bo_qua_loi_cu_phap(tmp_path, capsys):
    (tmp_path / "a.py").write_text(GOC)
    (tmp_path / "b.py").write_text(DOI_TEN)
    (tmp_path / "loi.py").write_text("def f(:\n")
    out_csv = tmp_path / "kq.csv"
    assert main(["--dir", str(tmp_path), "--k", "3", "--w", "2", "--csv", str(out_csv)]) == 0
    captured = capsys.readouterr()
    assert "loi cu phap" in captured.err
    assert "100.00%" in captured.out
    assert len(out_csv.read_text(encoding="utf-8").strip().splitlines()) == 2
