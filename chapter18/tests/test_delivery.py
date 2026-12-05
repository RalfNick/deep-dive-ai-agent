from pathlib import Path
import json
import shutil
import subprocess
import sys
import pytest

from book.tests.edition_contracts import assert_frozen_history

ROOT = Path(__file__).resolve().parents[2]
BASE = "c2cd958912a5a2c0f750ef31617927c694903979"


def test_current_deliverables_are_published_and_candidate_manifest_is_preserved():
    for relative in ("book/chapter18.md", "book/sources/chapter18-sources.md", "chapter18/README.md",
                     "chapter18/IMPLEMENTATION.md", "chapter18/reference-answers.md", "chapter18/preview.py",
                     "book/check_chapter18_preview.mjs", "infographic/chapter18/README.md"):
        assert (ROOT / relative).is_file(), relative
    assert len(list((ROOT / "chapter18/reports/reference-rc1").iterdir())) == 9
    assert len(list((ROOT / "book/images/chapter18").glob("*.svg"))) == 7
    manifest = json.loads((ROOT / "book/manifest.json").read_text(encoding="utf-8"))
    assert tuple(map(int, manifest["version"].split("."))) >= (0, 18, 0)
    chapters = [chapter for section in manifest["sections"] for chapter in section["chapters"]]
    chapter = next(c for c in chapters if c["order"] == 18)
    assert chapter["status"] == "published" and chapter["source"] == "chapter18.md"
    old = json.loads(subprocess.run(["git", "show", f"{BASE}:book/manifest.json"], cwd=ROOT,
                                   check=True, capture_output=True, text=True, encoding="utf-8").stdout)
    assert old["version"] == "0.14.0"
    assert not any(c["order"] == 18 and c["status"] == "published"
                   for section in old["sections"] for c in section["chapters"])


def test_old_chapter_content_code_images_and_reports_are_preserved():
    if not (ROOT / ".git").exists() or not shutil.which("git"):
        pytest.skip("source archive without git history; preservation checked in author checkout")
    protected = [f"book/chapter{i}.md" for i in range(1,18)] + [f"chapter{i}" for i in range(1,18)]
    protected += [f"book/images/chapter{i}" for i in range(1,18)]
    assert_frozen_history(ROOT, BASE, protected)


def test_fixture_tests_are_inputs_not_repository_pytest_collection():
    result = subprocess.run([sys.executable, "-B", "-m", "pytest", "--collect-only", "chapter18",
                             "-q", "-p", "no:cacheprovider"], cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "fixtures/link-checker/tests/test_existing.py" not in result.stdout.replace("\\", "/")


def test_rc1_snapshot_and_report_bytes_match_frozen_commit():
    from hashlib import sha1
    if not (ROOT / ".git").exists() or not shutil.which("git"):
        pytest.skip("snapshot proof requires preserved author Git history")
    archive = ROOT / "book/versions/chapter18-v1.0-rc1"
    result = subprocess.run(["git", "ls-tree", "-r", "c1c2586", "--", "book/chapter18.md",
                             "book/sources/chapter18-sources.md", "book/images/chapter18",
                             "chapter18", "infographic/chapter18"], cwd=ROOT, text=True,
                            capture_output=True, check=True)
    expected = {}
    for line in result.stdout.splitlines():
        metadata, relative = line.split("\t", 1)
        if relative.startswith(("chapter18/tests/", "chapter18/fixtures/")):
            continue
        archived_relative = relative + ".txt" if relative == "chapter18/conftest.py" else relative
        expected[archived_relative] = metadata.split()[2]
    assert len(expected) == 63
    assert not list(archive.rglob("conftest.py"))
    assert {p.relative_to(archive).as_posix() for p in archive.rglob("*") if p.is_file() and p != archive / "README.md"} == set(expected)
    for relative, blob in expected.items():
        content = (archive / relative).read_bytes()
        assert sha1(b"blob " + str(len(content)).encode() + b"\0" + content).hexdigest() == blob, relative
    for directory in ("reference-rc1", "reference-rc1-reviewed"):
        for original in (archive / "chapter18/reports" / directory).iterdir():
            assert original.read_bytes() == (ROOT / "chapter18/reports" / directory / original.name).read_bytes()
