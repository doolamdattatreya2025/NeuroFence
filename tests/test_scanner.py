import scanner

def test_sha256_known_value(tmp_path):
    f = tmp_path / "a.txt"
    f.write_bytes(b"abc")
    assert scanner.sha256(str(f)) == (
        "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )

def test_pickle_format_is_flagged(tmp_path, capsys):
    f = tmp_path / "model.bin"
    f.write_bytes(b"x")
    scanner.scan(str(f))
    assert "WARNING" in capsys.readouterr().out

def test_safetensors_format_is_ok(tmp_path, capsys):
    f = tmp_path / "model.safetensors"
    f.write_bytes(b"x")
    scanner.scan(str(f))
    assert "OK" in capsys.readouterr().out

def test_other_file_is_info(tmp_path, capsys):
    f = tmp_path / "notes.txt"
    f.write_bytes(b"x")
    scanner.scan(str(f))
    assert "INFO" in capsys.readouterr().out
