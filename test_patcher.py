"""Regression tests; no game image needed."""
import errno
import hashlib
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import FFT_Controller_Patcher as app


def sha(data):
    return hashlib.sha256(data).hexdigest()


def synthetic():
    base = bytes(range(64)) * 4
    edits = {
        "PlayStation": {},
        "Nintendo": {3: 90, 4: 91, 10: 92},
        "Xbox": {4: 99, 5: 100},
        "Steam Deck": {3: 90, 12: 93},
    }
    images, layouts = {}, {}
    for layout, changes in edits.items():
        buf = bytearray(base)
        records = []
        for offset, value in sorted(changes.items()):
            records.append([offset, bytes([base[offset]]).hex(), bytes([value]).hex()])
            buf[offset] = value
        images[layout] = bytes(buf)
        layouts[layout] = {"sha256": sha(buf), "records": records}
    return images, {"size": len(base), "layouts": layouts}


class PatcherTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.images, self.data = synthetic()

    def run_apply(self, source, target, out):
        return app.apply(source, target, out, log=lambda _: None, data=self.data)

    def source(self, layout="PlayStation"):
        path = self.root / "input.bin"
        path.write_bytes(self.images[layout])
        return path

    def test_all_layout_transitions(self):
        for a in app.LAYOUTS:
            for b in app.LAYOUTS:
                with self.subTest(source=a, target=b):
                    source = self.source(a)
                    out = self.root / (a + "-" + b)
                    result = self.run_apply(source, b, out)
                    self.assertEqual(source.read_bytes(), self.images[a])
                    if a == b:
                        self.assertIsNone(result)
                        self.assertFalse(out.exists())
                        continue
                    self.assertEqual(result.with_suffix(".bin").read_bytes(), self.images[b])
                    self.assertIn('FILE "' + result.with_suffix(".bin").name + '" BINARY',
                                  result.read_text(encoding="ascii"))
                    self.assertEqual(len(list(out.iterdir())), 2)

    def test_embedded_transition_records(self):
        # Model only touched bytes, leaving all other disc data absent.
        baseline = {}
        states = {}
        for name in app.LAYOUTS:
            state = {}
            for off, before, after in app.DATA["layouts"][name]["records"]:
                old, new = bytes.fromhex(before), bytes.fromhex(after)
                self.assertEqual(len(old), len(new))
                self.assertGreaterEqual(off, 0)
                self.assertLessEqual(off + len(old), app.DATA["size"])
                for i, (a, b) in enumerate(zip(old, new)):
                    key = off + i
                    self.assertEqual(baseline.setdefault(key, a), a)
                    state[key] = b
            states[name] = state
        for a in app.LAYOUTS:
            for b in app.LAYOUTS:
                with self.subTest(source=a, target=b):
                    current = baseline | states[a]
                    target = baseline | states[b]
                    for off, before, after in app.transition(a, b):
                        self.assertEqual(bytes(current[off+i] for i in range(len(before))), before)
                        current.update({off+i: v for i, v in enumerate(after)})
                    self.assertEqual(current, target)

    def test_duplicate_output_never_overwritten(self):
        source = self.source()
        out = self.root / "out"
        first = self.run_apply(source, "Nintendo", out)
        second = self.run_apply(source, "Nintendo", out)
        self.assertNotEqual(first, second)
        self.assertEqual(first.with_suffix(".bin").read_bytes(), self.images["Nintendo"])
        self.assertEqual(second.with_suffix(".bin").read_bytes(), self.images["Nintendo"])

    def test_invalid_size_and_hash(self):
        source = self.source()
        out = self.root / "out"
        source.write_bytes(b"wrong")
        with self.assertRaisesRegex(ValueError, "wrong size"):
            self.run_apply(source, "Xbox", out)
        source.write_bytes(b"!" * self.data["size"])
        with self.assertRaisesRegex(ValueError, "Unrecognized disc"):
            self.run_apply(source, "Xbox", out)
        self.assertFalse(out.exists())

    def test_failed_verification_removes_temporary_file(self):
        source = self.source()
        out = self.root / "out"
        self.data["layouts"]["Xbox"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            self.run_apply(source, "Xbox", out)
        self.assertEqual(list(out.iterdir()), [])
        self.assertEqual(source.read_bytes(), self.images["PlayStation"])

    @unittest.skipIf(os.name == "nt", "POSIX hard-link fallback")
    def test_unsupported_hardlink_uses_exclusive_copy(self):
        source = self.source()
        with patch.object(app.os, "link", side_effect=OSError(errno.EOPNOTSUPP, "unsupported")):
            result = self.run_apply(source, "Steam Deck", self.root / "out")
        self.assertEqual(result.with_suffix(".bin").read_bytes(), self.images["Steam Deck"])
        self.assertEqual(len(list(result.parent.iterdir())), 2)

    def test_destination_race_is_non_destructive(self):
        source = self.source()
        out = self.root / "out"
        marker = b"existing unrelated data"
        if os.name == "nt":
            original = Path.rename
            def collide(src, dest):
                Path(dest).write_bytes(marker)
                return original(src, dest)
            guard = patch.object(Path, "rename", collide)
        else:
            original = os.link
            def collide(src, dest):
                Path(dest).write_bytes(marker)
                return original(src, dest)
            guard = patch.object(app.os, "link", collide)
        with guard, self.assertRaises(FileExistsError):
            self.run_apply(source, "Xbox", out)
        self.assertEqual(len(list(out.iterdir())), 1)
        self.assertEqual(next(out.iterdir()).read_bytes(), marker)
        self.assertEqual(source.read_bytes(), self.images["PlayStation"])


if __name__ == "__main__":
    unittest.main()
