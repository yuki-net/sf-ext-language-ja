import json
import tempfile
import unittest
import zipfile
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from package import ASSET_NAME, build  # noqa: E402
from validate import ValidationError, validate, validate_contributions, validate_manifest  # noqa: E402


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


class RepositoryTests(unittest.TestCase):
    def test_committed_pack_is_valid(self):
        version, count = validate(ROOT)
        self.assertEqual(version, "1.0.0")
        self.assertGreater(count, 0)

    def test_package_archive_has_manifest_and_listed_files_only(self):
        with tempfile.TemporaryDirectory() as temporary:
            archive_path = build(Path(temporary))
            with zipfile.ZipFile(archive_path) as archive:
                self.assertEqual(sorted(archive.namelist()), ["contributions.json", "extension.json"])
            self.assertTrue((Path(temporary) / "SHA256SUMS").read_text().endswith(f"  {ASSET_NAME}\n"))


class ManifestTests(unittest.TestCase):
    def manifest(self, **changes):
        data = load("extension.json")
        data.update(changes)
        return data

    def test_rejects_wrong_id(self):
        with self.assertRaises(ValidationError):
            validate_manifest(self.manifest(id="snowfairy.language.ko"))

    def test_rejects_bad_version(self):
        with self.assertRaises(ValidationError):
            validate_manifest(self.manifest(version="1.0"))

    def test_rejects_missing_contract(self):
        data = self.manifest()
        data["requires"] = data["requires"][:1]
        with self.assertRaises(ValidationError):
            validate_manifest(data)

    def test_rejects_path_traversal_in_files(self):
        with self.assertRaises(ValidationError):
            validate_manifest(self.manifest(files=["../contributions.json"]))

    def test_rejects_missing_listed_file(self):
        with self.assertRaises(ValidationError):
            validate_manifest(self.manifest(files=["missing.json"]))


class ContributionTests(unittest.TestCase):
    def document(self, **changes):
        data = load("contributions.json")
        translation = dict(data["translations"][0], **changes)
        return {"schema": 1, "translations": [translation]}

    def test_counts_messages(self):
        self.assertGreater(validate_contributions(load("contributions.json")), 0)

    def test_rejects_other_locale(self):
        with self.assertRaises(ValidationError):
            validate_contributions(self.document(locale="en-US"))

    def test_rejects_empty_message(self):
        with self.assertRaises(ValidationError):
            validate_contributions(self.document(messages={"view.files": "  "}))

    def test_rejects_unknown_schema(self):
        with self.assertRaises(ValidationError):
            validate_contributions({"schema": 2, "translations": []})


if __name__ == "__main__":
    unittest.main()
