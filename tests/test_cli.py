from pathlib import Path

from open_capability_lab.cli import create_dossier, validate_dossier


def test_create_dossier_writes_security_and_crypto_sections(tmp_path: Path) -> None:
    target = tmp_path / "records" / "OCL-0001.md"
    assert create_dossier(target, "Example capability") == 0
    content = target.read_text(encoding="utf-8")
    assert "# Capability dossier: Example capability" in content
    assert "## 9. Threat model and security requirements" in content
    assert "## 10. Cryptographic design review" in content


def test_create_dossier_refuses_to_overwrite(tmp_path: Path) -> None:
    target = tmp_path / "existing.md"
    target.write_text("keep me", encoding="utf-8")
    assert create_dossier(target, "Do not replace") == 2
    assert target.read_text(encoding="utf-8") == "keep me"


def test_create_dossier_refuses_existing_symlink(tmp_path: Path) -> None:
    protected = tmp_path / "protected.md"
    protected.write_text("keep me", encoding="utf-8")
    target = tmp_path / "alias.md"
    target.symlink_to(protected)
    assert create_dossier(target, "Do not follow") == 2
    assert protected.read_text(encoding="utf-8") == "keep me"


def test_validate_dossier_accepts_template(tmp_path: Path) -> None:
    target = tmp_path / "dossier.md"
    create_dossier(target, "Validation target")
    assert validate_dossier(target) == 0


def test_validate_dossier_rejects_missing_sections(tmp_path: Path) -> None:
    target = tmp_path / "incomplete.md"
    target.write_text("# Incomplete", encoding="utf-8")
    assert validate_dossier(target) == 1


def test_validate_dossier_missing_file(tmp_path: Path) -> None:
    assert validate_dossier(tmp_path / "missing.md") == 2


def test_validate_dossier_rejects_invalid_utf8(tmp_path: Path) -> None:
    target = tmp_path / "invalid.md"
    target.write_bytes(b"\xff\xfe")
    assert validate_dossier(target) == 2
