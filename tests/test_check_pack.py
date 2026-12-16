import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_pack import validate

class PackValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_missing_manifest_is_rejected(self):
        self.assertTrue(any("Falta pack.json" in e for e in validate(self.root)))

    def test_valid_minimal_pack_passes(self):
        (self.root / "pack.json").write_text(json.dumps({"id": "cube-optifine"}), encoding="utf-8")
        (self.root / "sample.vox").write_bytes(b"VOX ")
        self.assertEqual(validate(self.root), [])

    def test_invalid_json_is_rejected(self):
        (self.root / "pack.json").write_text("{broken", encoding="utf-8")
        self.assertTrue(any("JSON UTF-8 válido" in e for e in validate(self.root)))

    def test_executable_is_rejected(self):
        (self.root / "pack.json").write_text("{}", encoding="utf-8")
        (self.root / "payload.exe").write_bytes(b"not executable")
        self.assertTrue(any("Extensión no permitida" in e for e in validate(self.root)))

    def test_nested_zip_is_rejected(self):
        (self.root / "pack.json").write_text("{}", encoding="utf-8")
        (self.root / "inside.zip").write_bytes(b"PK")
        self.assertTrue(any("ZIP anidados" in e for e in validate(self.root)))

if __name__ == "__main__":
    unittest.main()
