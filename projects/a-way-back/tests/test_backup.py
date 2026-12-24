"""Run on Windows: py -3 -m unittest discover -s tests -v"""
from pathlib import Path
import contextlib
import io
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import backup


def _stat_view(info, **changes):
    fields = {name: getattr(info, name) for name in
              ("st_dev", "st_ino", "st_mode", "st_size", "st_mtime_ns",
               "st_ctime_ns", "st_birthtime_ns") if hasattr(info, name)}
    fields.update(changes)
    return SimpleNamespace(**fields)


class BackupTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "selected"
        self.source.mkdir()
        (self.source / "notes").mkdir()
        (self.source / "notes" / "thread.md").write_text("A name: KESTREL.\nA choice: unknown.\n", encoding="utf-8")
        self.snapshot = self.root / "snapshot"
        self.restored = self.root / "restored"

    def make(self):
        return backup.create(self.source, self.snapshot)

    def edit_manifest(self, fn):
        path = self.snapshot / "manifest.json"
        value = json.loads(path.read_text(encoding="utf-8"))
        fn(value)
        path.write_text(json.dumps(value), encoding="utf-8")

    def test_different_stable_stat_clocks_and_mode_bits_are_accepted(self):
        original_fstat = os.fstat
        def different_api_view(fd):
            info = original_fstat(fd)
            return _stat_view(info, st_ctime_ns=info.st_ctime_ns + 1_000_000_000,
                              st_mode=info.st_mode ^ stat.S_IXUSR)
        with mock.patch.object(backup.os, "fstat", side_effect=different_api_view):
            manifest = self.make()
            self.assertEqual(backup.verify(self.snapshot), manifest)
            backup.restore(self.snapshot, self.restored)
        self.assertEqual((self.restored / "notes" / "thread.md").read_bytes(),
                         (self.source / "notes" / "thread.md").read_bytes())

    def test_handle_change_time_change_during_read_is_still_rejected(self):
        original_fstat, calls = os.fstat, 0
        def changing_handle(fd):
            nonlocal calls
            calls += 1
            info = original_fstat(fd)
            return _stat_view(info, st_ctime_ns=info.st_ctime_ns + calls)
        with mock.patch.object(backup.os, "fstat", side_effect=changing_handle):
            with self.assertRaisesRegex(backup.BackupError, "while being read"):
                backup._read_file(self.source / "notes" / "thread.md")

    def test_manifest_handle_change_time_change_is_still_rejected(self):
        self.make()
        original_fstat, calls = os.fstat, 0
        def changing_handle(fd):
            nonlocal calls
            calls += 1
            info = original_fstat(fd)
            return _stat_view(info, st_ctime_ns=info.st_ctime_ns + calls)
        with mock.patch.object(backup.os, "fstat", side_effect=changing_handle):
            with self.assertRaisesRegex(backup.BackupError, "Manifest changed while being read"):
                backup._load_manifest(self.snapshot)

    def test_changed_file_identity_between_path_and_handle_is_rejected(self):
        original_fstat = os.fstat
        def different_file(fd):
            info = original_fstat(fd)
            return _stat_view(info, st_ino=info.st_ino + 1)
        with mock.patch.object(backup.os, "fstat", side_effect=different_file):
            with self.assertRaisesRegex(backup.BackupError, "while being opened"):
                backup._read_file(self.source / "notes" / "thread.md")

    def test_same_size_source_edit_with_restored_mtime_is_rejected(self):
        original_copy = backup._copy_file
        def same_length_edit(source, destination, expected=None):
            info = source.stat()
            result = original_copy(source, destination, expected)
            source.write_bytes(b"X" * info.st_size)
            os.utime(source, ns=(info.st_atime_ns, info.st_mtime_ns))
            return result
        with mock.patch.object(backup, "_copy_file", side_effect=same_length_edit):
            with self.assertRaises(backup.BackupError):
                self.make()
        self.assertFalse((self.snapshot / "manifest.json").exists())

    def test_roundtrip_unicode_binary_and_empty_directories(self):
        (self.source / "empty").mkdir()
        (self.source / "notes" / "café.md").write_text("A shared thought 🦆\n", encoding="utf-8")
        (self.source / "bytes.bin").write_bytes(bytes(range(256)))
        (self.source / "zero.txt").write_bytes(b"")
        manifest = self.make()
        self.assertEqual(manifest["format"], backup.FORMAT)
        self.assertEqual(len(manifest["files"]), 4)
        self.assertEqual(backup.verify(self.snapshot), manifest)
        backup.restore(self.snapshot, self.restored)
        for item in self.source.rglob("*"):
            output = self.restored / item.relative_to(self.source)
            if item.is_dir():
                self.assertTrue(output.is_dir())
            else:
                self.assertEqual(output.read_bytes(), item.read_bytes())

    def test_empty_source_is_explicit_valid_snapshot(self):
        empty = self.root / "empty"
        empty.mkdir()
        manifest = backup.create(empty, self.snapshot)
        self.assertEqual(manifest["files"], [])
        self.assertEqual(manifest["directories"], [])
        backup.restore(self.snapshot, self.restored)
        self.assertEqual(list(self.restored.iterdir()), [])

    def test_no_overwrite_even_empty_destination(self):
        self.snapshot.mkdir()
        with self.assertRaises(backup.BackupError):
            self.make()
        self.assertEqual(list(self.snapshot.iterdir()), [])

    def test_restore_does_not_overwrite_existing_content(self):
        self.make()
        self.restored.mkdir()
        marker = self.restored / "precious.txt"
        marker.write_text("Keep this", encoding="utf-8")
        with self.assertRaises(backup.BackupError):
            backup.restore(self.snapshot, self.restored)
        self.assertEqual(marker.read_text(encoding="utf-8"), "Keep this")

    def test_create_rejects_source_destination_overlap(self):
        with self.assertRaises(backup.BackupError):
            backup.create(self.source, self.source / "nested-backup")
        self.assertFalse((self.source / "nested-backup").exists())

    def test_restore_rejects_nested_destination(self):
        self.make()
        with self.assertRaises(backup.BackupError):
            backup.restore(self.snapshot, self.snapshot / "restored")
        self.assertFalse((self.snapshot / "restored").exists())

    def test_destination_parent_must_exist(self):
        with self.assertRaises(OSError):
            backup.create(self.source, self.root / "missing-parent" / "new")
        self.assertFalse((self.root / "missing-parent").exists())

    def test_empty_path_is_not_implicit_current_directory(self):
        with self.assertRaises(backup.BackupError):
            backup.create("", self.snapshot)
        self.assertFalse(self.snapshot.exists())

    def test_source_must_be_directory(self):
        with self.assertRaises(backup.BackupError):
            backup.create(self.source / "notes" / "thread.md", self.snapshot)

    def test_changed_bytes_rejected(self):
        self.make()
        (self.snapshot / "data" / "notes" / "thread.md").write_text("Invented history", encoding="utf-8")
        with self.assertRaises(backup.BackupError):
            backup.verify(self.snapshot)
        with self.assertRaises(backup.BackupError):
            backup.restore(self.snapshot, self.restored)
        self.assertFalse(self.restored.exists())

    def test_missing_file_rejected(self):
        self.make()
        (self.snapshot / "data" / "notes" / "thread.md").unlink()
        with self.assertRaises(backup.BackupError):
            backup.verify(self.snapshot)

    def test_extra_file_rejected(self):
        self.make()
        (self.snapshot / "data" / "unexpected.md").write_text("Extra", encoding="utf-8")
        with self.assertRaises(backup.BackupError):
            backup.verify(self.snapshot)

    def test_extra_empty_directory_rejected(self):
        self.make()
        (self.snapshot / "data" / "unexpected").mkdir()
        with self.assertRaises(backup.BackupError):
            backup.verify(self.snapshot)

    def test_extra_snapshot_root_file_rejected(self):
        self.make()
        (self.snapshot / "extra.txt").write_text("Extra", encoding="utf-8")
        with self.assertRaises(backup.BackupError):
            backup.verify(self.snapshot)

    def test_manifest_path_traversal_never_written(self):
        self.make()
        self.edit_manifest(lambda m: m["files"][0].update(path="../../outside.txt"))
        with self.assertRaises(backup.BackupError):
            backup.restore(self.snapshot, self.restored)
        self.assertFalse(self.restored.exists())
        self.assertFalse((self.root / "outside.txt").exists())

    def test_unsafe_portable_names_rejected(self):
        self.make()
        for name in ("CON.txt", "notes/file.", "notes/file ", "C:/escape", "/escape",
                     "notes\\escape", "notes//empty", "notes/../escape", "COM¹.txt", "bad:stream"):
            with self.subTest(name=name):
                self.edit_manifest(lambda m: m["files"][0].update(path=name))
                with self.assertRaises(backup.BackupError):
                    backup.verify(self.snapshot)

    def test_case_colliding_manifest_paths_rejected(self):
        self.make()
        self.edit_manifest(lambda m: m["files"].append(dict(m["files"][0], path="NOTES/THREAD.MD")))
        with self.assertRaises(backup.BackupError):
            backup.verify(self.snapshot)

    def test_duplicate_json_fields_rejected(self):
        self.make()
        path = self.snapshot / "manifest.json"
        content = path.read_text(encoding="utf-8")
        path.write_text(content.replace('"format":', '"format": "other", "format":', 1), encoding="utf-8")
        with self.assertRaises(backup.BackupError):
            backup.verify(self.snapshot)

    def test_unknown_manifest_fields_rejected(self):
        self.make()
        self.edit_manifest(lambda m: m.update(unknown=True))
        with self.assertRaises(backup.BackupError):
            backup.verify(self.snapshot)

    def test_missing_manifest_parent_directory_rejected(self):
        self.make()
        self.edit_manifest(lambda m: m.update(directories=[]))
        with self.assertRaises(backup.BackupError):
            backup.verify(self.snapshot)

    def test_invalid_size_hash_and_timestamp_rejected(self):
        self.make()
        original = (self.snapshot / "manifest.json").read_bytes()
        variants = [
            lambda m: m["files"][0].update(bytes=True),
            lambda m: m["files"][0].update(bytes=-1),
            lambda m: m["files"][0].update(sha256="not-a-digest"),
            lambda m: m.update(created_utc="yesterday"),
        ]
        for index, fn in enumerate(variants):
            with self.subTest(index=index):
                (self.snapshot / "manifest.json").write_bytes(original)
                self.edit_manifest(fn)
                with self.assertRaises(backup.BackupError):
                    backup.verify(self.snapshot)

    def test_source_changes_during_copy_fail(self):
        original_copy = backup._copy_file
        def changed(source, destination, expected=None):
            result = original_copy(source, destination, expected)
            source.write_bytes(source.read_bytes() + b"late edit")
            return result
        with mock.patch.object(backup, "_copy_file", side_effect=changed):
            with self.assertRaises(backup.BackupError):
                self.make()
        self.assertFalse((self.snapshot / "manifest.json").exists())

    def test_limits_checked_before_destination_created(self):
        with mock.patch.object(backup, "MAX_FILE_BYTES", 1):
            with self.assertRaises(backup.BackupError):
                self.make()
        self.assertFalse(self.snapshot.exists())
        with mock.patch.object(backup, "MAX_ENTRIES", 1):
            with self.assertRaises(backup.BackupError):
                self.make()
        self.assertFalse(self.snapshot.exists())
        with mock.patch.object(backup, "MAX_TOTAL_BYTES", 1):
            with self.assertRaises(backup.BackupError):
                self.make()
        self.assertFalse(self.snapshot.exists())

    def test_failed_cli_returns_nonzero_without_verified_claim(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = backup.main(["verify", str(self.root / "absent")])
        self.assertEqual(code, 1)
        self.assertNotIn("VERIFIED", out.getvalue())
        self.assertIn("FAILED", err.getvalue())

    def test_successful_cli_reports_actual_counts(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = backup.main(["create", str(self.source), str(self.snapshot)])
        self.assertEqual(code, 0)
        self.assertIn("VERIFIED create: 1 files", out.getvalue())

    def test_symlink_source_rejected_when_available(self):
        link = self.source / "linked"
        try:
            link.symlink_to(self.source / "notes", target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("Creating symbolic links is not permitted on this runner.")
        with self.assertRaises(backup.BackupError):
            self.make()
        self.assertFalse(self.snapshot.exists())

    @unittest.skipUnless(os.name == "nt", "Windows junction test")
    def test_windows_junction_parent_rejected(self):
        target = self.root / "junction-target"
        target.mkdir()
        (target / "child").mkdir()
        junction = self.root / "junction"
        result = subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(junction), str(target)],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=False,
        )
        if result.returncode:
            self.skipTest("Runner does not permit creating a Windows junction.")
        try:
            with self.assertRaises(backup.BackupError):
                backup.create(junction / "child", self.snapshot)
            self.assertFalse(self.snapshot.exists())
        finally:
            if junction.exists():
                os.rmdir(junction)


if __name__ == "__main__":
    unittest.main()
