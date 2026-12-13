import tempfile
import unittest
import zipfile
from pathlib import Path

from tools.apk_integrity import inspect


class ApkIntegrityTests(unittest.TestCase):
    def test_valid_zip_with_manifest_and_dex(self):
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "sample.apk"
            with zipfile.ZipFile(apk, "w") as archive:
                archive.writestr("AndroidManifest.xml", b"manifest")
                archive.writestr("classes.dex", b"dex")
            report = inspect(apk)
            self.assertEqual(report["zip_entries"], 2)
            self.assertEqual(report["valid_local_headers"], 2)
            self.assertEqual(report["invalid_local_headers"], 0)
            self.assertTrue(report["manifest_local_header_valid"])
            self.assertIn("classes.dex", report["dex_entries"])
            self.assertEqual(report["archive_test"], "passed")

    def test_detects_invalid_local_header(self):
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "broken.apk"
            with zipfile.ZipFile(apk, "w") as archive:
                archive.writestr("AndroidManifest.xml", b"manifest")
            with zipfile.ZipFile(apk) as archive:
                offset = archive.infolist()[0].header_offset
            data = bytearray(apk.read_bytes())
            data[offset:offset + 4] = b"NOPE"
            apk.write_bytes(data)
            report = inspect(apk)
            self.assertEqual(report["invalid_local_headers"], 1)
            self.assertFalse(report["manifest_local_header_valid"])
            self.assertEqual(report["archive_test"], "failed")


if __name__ == "__main__":
    unittest.main()
