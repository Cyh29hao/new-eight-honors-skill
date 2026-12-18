"""Real temporary-project behavior for the project-only installer."""

import importlib.util
import io
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import warnings
import zipfile


PACKAGE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("eight_honors_install", PACKAGE / "scripts" / "install.py")
installer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(installer)


def snapshot(root):
    """Include directories and exact bytes, not only output messages."""
    return {path.relative_to(root).as_posix(): None if path.is_dir() else path.read_bytes()
            for path in root.rglob("*")}


def archive(extra=(), omit=()):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as zipped:
        for name in installer.RUNTIME_FILES:
            if name not in omit:
                zipped.writestr("repo-main/" + name, (PACKAGE / name).read_bytes())
        for name, data in extra:
            if isinstance(name, str):
                entry = zipfile.ZipInfo("placeholder")
                entry.filename = entry.orig_filename = name
            else:
                entry = name
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)
                zipped.writestr(entry, data)
    return stream.getvalue()


class ProjectInstallTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.project = self.root / "project"
        self.project.mkdir()
        self.rules = self.project / "AGENTS.md"
        self.skill = self.project / ".agents" / "skills" / "eight-honors"

    def install(self, **kwargs):
        return installer.install(self.project, PACKAGE, **kwargs)

    def import_runtime(self, optimization=""):
        command = [sys.executable, "-I"]
        if optimization:
            command.append(optimization)
        command.extend(["-c", "import sys;sys.path.insert(0,sys.argv[1]);"
                        "import check_codex_quota,codex_quota_workflow", str(self.skill / "scripts")])
        result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr)
        cache = self.skill / "scripts" / "__pycache__"
        self.assertTrue(cache.is_dir(), "The subprocess must really generate bytecode")
        return cache

    def test_new_install_has_runtime_only_and_a_single_managed_block(self):
        result = self.install()
        self.assertTrue(result["changed"])
        self.assertIsNone(result["backup_path"])
        self.assertEqual({name for name, data in snapshot(self.skill).items() if data is not None},
                         set(installer.RUNTIME_FILES) | {installer.MANIFEST})
        for name in installer.RUNTIME_FILES:
            self.assertEqual((self.skill / name).read_bytes(), (PACKAGE / name).read_bytes())
        self.assertEqual(self.rules.read_bytes().count(installer.START), 1)
        self.assertFalse((self.project / ".eight-honors-install.lock").exists())
        self.assertFalse(list(self.project.glob(".eight-honors-stage-*")))

    def test_existing_rules_and_backup_keep_exact_original_bytes(self):
        original = "# 私有规则\nKeep existing OMX markers.\n<!-- OMX:TEAM:WORKER:START -->\n".encode("utf-8")
        self.rules.write_bytes(original)
        result = self.install()
        self.assertTrue(self.rules.read_bytes().startswith(original))
        backup = Path(result["backup_path"])
        self.assertEqual((backup / "AGENTS.md").read_bytes(), original)
        self.assertEqual((backup.parent / ".gitignore").read_bytes(), b"*\n")
        if os.name == "nt":
            self.assertTrue(backup.parent.stat().st_file_attributes & 2)
        else:
            self.assertEqual(stat.S_IMODE(backup.stat().st_mode), 0o700)

    def test_repeat_is_byte_identical_and_creates_no_new_backup(self):
        self.rules.write_text("Existing rules\n", encoding="utf-8")
        self.install()
        before = snapshot(self.project)
        self.assertFalse(self.install()["changed"])
        self.assertEqual(snapshot(self.project), before)

    def test_personal_choices_change_project_rules_without_customizing_runtime(self):
        result = self.install(quota_mode="api", report_mode="milestones", tone="neutral",
                              five_hour_closeout_percent=15)
        text = self.rules.read_text(encoding="utf-8")
        self.assertEqual(result["preferences"], {
            "quota_mode": "api", "report_mode": "milestones", "tone": "neutral",
            "five_hour_closeout_percent": 15,
        })
        self.assertIn("### Project choices", text)
        self.assertIn("take priority over skill defaults", text)
        self.assertIn("Do not use ChatGPT plan percentages", text)
        mode_line = next(line for line in text.splitlines() if line.startswith("- Reporting (`report_mode=milestones`)"))
        self.assertIn("Omit the appendix from acknowledgments and progress updates", mode_line)
        self.assertIn("only when there is a substantive result", mode_line)
        self.assertIn("--quota-mode api --five-hour-closeout-percent 15", text)
        self.assertEqual(text.count("EIGHT-HONORS:"), 2)
        for name in installer.RUNTIME_FILES:
            self.assertEqual((self.skill / name).read_bytes(), (PACKAGE / name).read_bytes())
        before = snapshot(self.project)
        self.assertFalse(self.install()["changed"])
        self.assertEqual(snapshot(self.project), before)

    def test_ordinary_upgrade_keeps_choices_and_explicit_change_overrides_only_one(self):
        self.rules.write_text("My project rules\n", encoding="utf-8")
        self.install(quota_mode="api", report_mode="concise", tone="neutral",
                     five_hour_closeout_percent=12)
        source = self.root / "updated-source"
        for name in installer.RUNTIME_FILES:
            path = source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((PACKAGE / name).read_bytes())
        with (source / "SKILL.md").open("ab") as stream:
            stream.write(b"\nUpdated working agreements.\n")
        upgraded = installer.install(self.project, source)
        self.assertTrue(upgraded["skill_changed"])
        self.assertFalse(upgraded["rules_changed"])
        self.assertEqual(upgraded["preferences"]["quota_mode"], "api")
        self.assertEqual(upgraded["preferences"]["report_mode"], "concise")
        changed = installer.install(self.project, source, tone="direct")
        self.assertTrue(changed["rules_changed"])
        self.assertFalse(changed["skill_changed"])
        self.assertEqual(changed["preferences"], {
            "quota_mode": "api", "report_mode": "concise", "tone": "direct",
            "five_hour_closeout_percent": 12,
        })
        self.assertTrue(self.rules.read_text(encoding="utf-8").startswith("My project rules\n"))
        self.assertIn("State the result and recommendation plainly", self.rules.read_text(encoding="utf-8"))

    def test_default_folded_and_existing_full_stays_full(self):
        fresh = self.install()
        self.assertEqual(fresh["preferences"]["report_mode"], "folded")
        self.install(report_mode="full")
        self.assertEqual(self.install()["preferences"]["report_mode"], "full")

    def test_folded_report_only_changes_report_and_survives_upgrade(self):
        self.rules.write_text("Keep this project rule.\n", encoding="utf-8")
        self.install(quota_mode="off", report_mode="milestones", tone="neutral")
        changed = self.install(report_mode="folded")
        self.assertEqual(changed["preferences"]["report_mode"], "folded")
        self.assertEqual(changed["preferences"]["quota_mode"], "off")
        self.assertEqual(changed["preferences"]["tone"], "neutral")
        text = self.rules.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("Keep this project rule.\n"))
        mode_line = next(line for line in text.splitlines() if line.startswith("- Reporting (`report_mode=folded`)"))
        self.assertIn("interface supports folding", mode_line)
        self.assertIn("Omit it from acknowledgments, progress updates, questions, and quick answers", mode_line)
        self.assertFalse(self.install()["changed"])

    def test_preferences_dry_run_reports_choices_and_keeps_every_byte(self):
        self.install(report_mode="full")
        before = snapshot(self.project)
        result = self.install(dry_run=True, report_mode="milestones", quota_mode="off")
        self.assertEqual(result["preferences"]["quota_mode"], "off")
        self.assertEqual(result["preferences"]["report_mode"], "milestones")
        self.assertTrue(result["rules_changed"])
        self.assertEqual(snapshot(self.project), before)

    def test_hand_editing_visible_setting_values_survives_update(self):
        self.install()
        text = self.rules.read_text(encoding="utf-8")
        text = text.replace("`quota_mode=auto`", "`quota_mode=api`")
        text = text.replace("`report_mode=folded`", "`report_mode=concise`")
        text = text.replace("`tone=direct`", "`tone=neutral`")
        text = text.replace("five_hour_closeout_percent=30", "five_hour_closeout_percent=11")
        self.rules.write_text(text, encoding="utf-8")
        result = self.install()
        self.assertEqual(result["preferences"], {
            "quota_mode": "api", "report_mode": "concise", "tone": "neutral",
            "five_hour_closeout_percent": 11,
        })
        self.assertIn("--quota-mode api --five-hour-closeout-percent 11",
                      self.rules.read_text(encoding="utf-8"))
        self.assertFalse(self.install()["changed"])

    def test_invalid_preferences_refuse_before_download_or_any_project_write(self):
        before = snapshot(self.project)
        cases = [dict(quota_mode="relay"), dict(report_mode="chatty"), dict(tone="rude"),
                 dict(five_hour_closeout_percent=-1), dict(five_hour_closeout_percent=101),
                 dict(five_hour_closeout_percent=True), dict(five_hour_closeout_percent=float("nan")),
                 dict(five_hour_closeout_percent=float("inf"))]
        for values in cases:
            with self.subTest(values=values), patch.object(installer, "_download") as download:
                with self.assertRaises(installer.InstallError):
                    installer.install(self.project, **values)
                download.assert_not_called()
                self.assertEqual(snapshot(self.project), before)

    def test_malformed_saved_preferences_are_preserved_for_review(self):
        self.install()
        original = self.rules.read_bytes()
        variants = [original.replace(b'"quota_mode": "auto"', b'"quota_mode": "invented"'),
                    original.replace(b'"tone": "direct"', b'"tone": null'),
                    original.replace(installer.PREFERENCE_PREFIX.encode("utf-8"),
                                     installer.PREFERENCE_PREFIX.encode("utf-8") * 2)]
        for raw in variants:
            with self.subTest(raw=raw):
                self.rules.write_bytes(raw)
                before = snapshot(self.project)
                with self.assertRaises(installer.InstallError):
                    self.install()
                self.assertEqual(snapshot(self.project), before)

    def test_configure_asks_three_choices_and_installs_selected_behavior(self):
        with patch("builtins.input", side_effect=["3", "2", "2"]) as prompt, \
                patch("sys.stdout", new_callable=io.StringIO) as output:
            code = installer.main(["--project", str(self.project), "--source", str(PACKAGE),
                                   "--configure", "--five-hour-closeout-percent", "18"])
        self.assertEqual(code, 0)
        self.assertEqual(prompt.call_count, 3)
        text = self.rules.read_text(encoding="utf-8")
        self.assertIn("quota_mode=api", text)
        self.assertIn("report_mode=milestones", text)
        self.assertIn("tone=neutral", text)
        self.assertIn("--five-hour-closeout-percent 18", text)
        self.assertIn('"report_mode": "milestones"', output.getvalue())

    def test_configure_enter_preserves_existing_choices_and_eof_keeps_files(self):
        self.install(quota_mode="api", report_mode="concise", tone="neutral",
                     five_hour_closeout_percent=9)
        before = snapshot(self.project)
        with patch("builtins.input", side_effect=["", "", ""]), \
                patch("sys.stdout", new_callable=io.StringIO):
            self.assertEqual(installer.main(["--project", str(self.project), "--source", str(PACKAGE),
                                             "--configure"]), 0)
        self.assertEqual(snapshot(self.project), before)
        with patch("builtins.input", side_effect=EOFError), \
                patch("sys.stdout", new_callable=io.StringIO), \
                patch("sys.stderr", new_callable=io.StringIO):
            self.assertEqual(installer.main(["--project", str(self.project), "--source", str(PACKAGE),
                                             "--configure"]), 1)
        self.assertEqual(snapshot(self.project), before)

    def test_replaces_same_block_without_touching_bytes_on_either_side(self):
        prefix = b"\xef\xbb\xbf# Existing\r\n\r\n"
        suffix = b"\r\n\r\n# Retained suffix\r\n"
        self.rules.write_bytes(prefix + installer.START + b"\r\nOld managed rule\r\n" + installer.END + suffix)
        original = self.rules.read_bytes()
        result = self.install()
        after = self.rules.read_bytes()
        self.assertTrue(after.startswith(prefix))
        self.assertTrue(after.endswith(suffix))
        self.assertEqual(after.count(installer.START), 1)
        self.assertNotIn(b"Old managed rule", after)
        self.assertNotIn(b"\n", after.replace(b"\r\n", b""))
        self.assertEqual((Path(result["backup_path"]) / "AGENTS.md").read_bytes(), original)
        self.assertFalse(self.install()["changed"])

    def test_appending_preserves_utf8_bom_and_crlf(self):
        original = b"\xef\xbb\xbf" + "原有约定\r\n最后一行".encode("utf-8")
        self.rules.write_bytes(original)
        self.install()
        result = self.rules.read_bytes()
        self.assertTrue(result.startswith(original + b"\r\n\r\n"))
        self.assertEqual(result.count(b"\xef\xbb\xbf"), 1)
        self.assertNotIn(b"\n", result.replace(b"\r\n", b""))

    def test_malformed_or_multiple_blocks_refuse_before_writing(self):
        candidates = [installer.START, installer.END + b"\n" + installer.START,
                      installer.START + b"\n" + installer.END + b"\n" + installer.START + b"\n" + installer.END,
                      b"prefix " + installer.START + b"\n" + installer.END,
                      b"<!-- EIGHT-HONORS:START-- >\n"]
        for raw in candidates:
            with self.subTest(raw=raw):
                self.rules.write_bytes(raw)
                before = snapshot(self.project)
                with self.assertRaises(installer.InstallError):
                    self.install()
                self.assertEqual(snapshot(self.project), before)

    def test_existing_custom_install_is_never_overwritten(self):
        self.skill.mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("My own skill", encoding="utf-8")
        before = snapshot(self.project)
        with self.assertRaises(installer.InstallError):
            self.install()
        self.assertEqual(snapshot(self.project), before)

    def test_owned_install_with_local_changes_or_extra_files_is_refused(self):
        self.install()
        target = self.skill / "SKILL.md"
        original = target.read_bytes()
        for change in ("modified", "extra"):
            with self.subTest(change=change):
                if change == "modified":
                    target.write_bytes(original + b"\nLocal customization\n")
                else:
                    target.write_bytes(original)
                    (self.skill / "private.txt").write_text("Keep me", encoding="utf-8")
                before = snapshot(self.project)
                with self.assertRaises(installer.InstallError):
                    self.install()
                self.assertEqual(snapshot(self.project), before)

    def test_real_import_caches_are_preserved_on_unchanged_reinstall(self):
        self.install()
        cache = self.import_runtime()
        self.import_runtime("-O")
        self.import_runtime("-OO")
        self.assertEqual(len(list(cache.glob("*.pyc"))), 6)
        before = snapshot(self.project)
        self.assertFalse(self.install()["changed"])
        self.assertEqual(snapshot(self.project), before)

    def test_real_import_caches_are_backed_up_and_replaced_on_upgrade(self):
        self.install()
        cache = self.import_runtime()
        caches = snapshot(cache)
        source = self.root / "updated-source"
        for name in installer.RUNTIME_FILES:
            path = source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((PACKAGE / name).read_bytes())
        (source / "SKILL.md").write_bytes((PACKAGE / "SKILL.md").read_bytes() + b"\nNew release.\n")
        result = installer.install(self.project, source)
        self.assertTrue(result["skill_changed"])
        self.assertFalse(cache.exists())
        backup_cache = Path(result["backup_path"]) / "skill" / "scripts" / "__pycache__"
        self.assertEqual(snapshot(backup_cache), caches)
        self.assertFalse(installer.install(self.project, source)["changed"])

    def test_real_import_caches_survive_rules_only_update(self):
        self.install()
        cache = self.import_runtime()
        caches = snapshot(cache)
        self.rules.write_bytes(self.rules.read_bytes().replace(installer.START, installer.START + b"\nOld rule."))
        result = self.install()
        self.assertFalse(result["skill_changed"])
        self.assertTrue(result["rules_changed"])
        self.assertEqual(snapshot(cache), caches)

    def test_unknown_files_in_cache_directory_are_still_refused(self):
        self.install()
        cache = self.import_runtime()
        unknown = ["notes.txt", "other.cpython-312.pyc", "check_codex_quota.pypy-312.pyc",
                   "check_codex_quota.cpython-312.pyc.old", "check_codex_quota.cpython-312.opt-x.pyc",
                   "check_codex_quota.cpython-312.opt-1.pyc.private"]
        for name in unknown:
            with self.subTest(name=name):
                path = cache / name
                path.write_bytes(b"User content must survive")
                before = snapshot(self.project)
                with self.assertRaises(installer.InstallError):
                    self.install()
                self.assertEqual(snapshot(self.project), before)
                path.unlink()

    def test_cache_directory_symlink_or_junction_is_refused(self):
        self.install()
        outside = self.root / "outside-cache"
        outside.mkdir()
        cache = self.skill / "scripts" / "__pycache__"
        try:
            cache.symlink_to(outside, target_is_directory=True)
            remove = cache.unlink
        except (OSError, NotImplementedError):
            if os.name != "nt":
                self.skipTest("OS does not permit creating a cache symlink")
            result = subprocess.run(["cmd", "/c", "mklink", "/J", str(cache), str(outside)],
                                    capture_output=True)
            if result.returncode != 0:
                self.skipTest("OS does not permit creating a cache junction")
            remove = cache.rmdir
        try:
            with self.assertRaisesRegex(installer.InstallError, "links/reparse"):
                self.install()
            self.assertEqual(list(outside.iterdir()), [])
        finally:
            remove()

    def test_dry_run_with_or_without_existing_rules_does_zero_writes(self):
        for existing in (False, True):
            with self.subTest(existing=existing):
                if existing:
                    self.rules.write_text("Keep me\n", encoding="utf-8")
                before = snapshot(self.project)
                self.assertTrue(self.install(dry_run=True)["changed"])
                self.assertEqual(snapshot(self.project), before)

    def test_override_file_causes_explicit_refusal_and_zero_writes(self):
        (self.project / "AGENTS.override.md").write_text("Higher priority", encoding="utf-8")
        before = snapshot(self.project)
        with self.assertRaisesRegex(installer.InstallError, "AGENTS.override.md"):
            self.install()
        self.assertEqual(snapshot(self.project), before)

    def test_invalid_utf8_rules_are_not_silently_reencoded(self):
        self.rules.write_bytes(b"\xff\xfeother encoding")
        before = snapshot(self.project)
        with self.assertRaisesRegex(installer.InstallError, "not UTF-8"):
            self.install()
        self.assertEqual(snapshot(self.project), before)

    def test_rule_replace_failure_rolls_back_new_skill_and_leaves_original_rules(self):
        self.rules.write_bytes(b"Original rules\r\n")
        original_replace = installer.os.replace

        def fail_rules(source, target):
            if Path(target) == self.rules:
                raise OSError("simulated rules replacement failure")
            return original_replace(source, target)

        with patch.object(installer.os, "replace", side_effect=fail_rules), \
                self.assertRaisesRegex(installer.InstallError, "previous rules and skill restored"):
            self.install()
        self.assertEqual(self.rules.read_bytes(), b"Original rules\r\n")
        self.assertFalse(self.skill.exists())
        self.assertFalse((self.project / ".agents").exists())
        self.assertFalse((self.project / ".eight-honors-install.lock").exists())
        self.assertFalse(list(self.project.glob(".eight-honors-stage-*")))

    def test_readback_failure_after_rules_replacement_restores_original(self):
        self.rules.write_bytes(b"Original rules\n")
        original_read = installer._read_file
        failed = False

        def fail_readback(path, *args, **kwargs):
            nonlocal failed
            data = original_read(path, *args, **kwargs)
            if path == self.rules and installer.START in data and not failed:
                failed = True
                raise OSError("simulated readback failure after rules were replaced")
            return data

        with patch.object(installer, "_read_file", side_effect=fail_readback), \
                self.assertRaisesRegex(installer.InstallError, "previous rules and skill restored"):
            self.install()
        self.assertTrue(failed)
        self.assertEqual(self.rules.read_bytes(), b"Original rules\n")
        self.assertFalse(self.skill.exists())

    def test_failing_first_install_with_no_rules_leaves_no_installed_files(self):
        before = snapshot(self.project)
        original_replace = installer.os.replace

        def fail_rules(source, target):
            if Path(target) == self.rules:
                raise OSError("simulated rules replacement failure")
            return original_replace(source, target)

        with patch.object(installer.os, "replace", side_effect=fail_rules), \
                self.assertRaises(installer.InstallError):
            self.install()
        self.assertEqual(snapshot(self.project), before)

    def test_upgrade_failure_restores_the_old_owned_skill(self):
        self.install()
        self.import_runtime()
        original_skill = snapshot(self.skill)
        original_rules = self.rules.read_bytes()
        source = self.root / "updated-source"
        for name in installer.RUNTIME_FILES:
            path = source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((PACKAGE / name).read_bytes())
        with (source / "SKILL.md").open("ab") as stream:
            stream.write(b"\nUpdated release.\n")
        fragment = source / "references" / "AGENTS.fragment.md"
        fragment.write_bytes(fragment.read_bytes().replace(installer.START, installer.START + b"\nNew rule."))
        original_replace = installer.os.replace

        def fail_rules(source_path, target):
            if Path(target) == self.rules:
                raise OSError("simulated rules replacement failure")
            return original_replace(source_path, target)

        with patch.object(installer.os, "replace", side_effect=fail_rules), \
                self.assertRaises(installer.InstallError):
            installer.install(self.project, source)
        self.assertEqual(snapshot(self.skill), original_skill)
        self.assertEqual(self.rules.read_bytes(), original_rules)
        backups = list((self.project / ".eight-honors-backups").glob("*/skill/SKILL.md"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_bytes(), original_skill["SKILL.md"])

    def test_successful_owned_upgrade_backs_up_old_runtime(self):
        self.install()
        source = self.root / "updated-source"
        for name in installer.RUNTIME_FILES:
            path = source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((PACKAGE / name).read_bytes())
        (source / "SKILL.md").write_bytes((PACKAGE / "SKILL.md").read_bytes() + b"\nUpdated release.\n")
        result = installer.install(self.project, source)
        self.assertTrue(result["skill_changed"])
        self.assertFalse(result["rules_changed"])
        self.assertEqual((Path(result["backup_path"]) / "skill" / "SKILL.md").read_bytes(),
                         (PACKAGE / "SKILL.md").read_bytes())
        self.assertTrue((self.skill / "SKILL.md").read_bytes().endswith(b"Updated release.\n"))

    def _legacy_layout(self, runtime=None):
        previous = {name: (PACKAGE / name).read_bytes() for name in (runtime or installer.LEGACY_RUNTIME_FILES)}
        for name, data in previous.items():
            target = self.skill / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        (self.skill / installer.MANIFEST).write_bytes(installer._manifest(previous))
        old_rules = b"# Existing rules\r\n\r\nKeep this line.\r\n"
        fragment = installer._personalized_fragment(
            previous["references/AGENTS.fragment.md"],
            dict(installer.DEFAULT_PREFERENCES, report_mode="full"),
        )
        self.rules.write_bytes(installer._merge_rules(old_rules, fragment))
        return old_rules

    def test_upgrade_from_legacy_manifest_installs_reference_and_keeps_report_mode(self):
        old_rules = self._legacy_layout()
        before = snapshot(self.project)
        self.assertTrue(self.install(dry_run=True)["skill_changed"])
        self.assertEqual(snapshot(self.project), before)
        result = self.install()
        self.assertTrue(result["skill_changed"])
        self.assertEqual(result["preferences"]["report_mode"], "full")
        self.assertTrue(self.rules.read_bytes().startswith(old_rules))
        self.assertEqual(self.rules.read_bytes().count(installer.START), 1)
        reference = "references/aligned-work.md"
        self.assertEqual((self.skill / reference).read_bytes(), (PACKAGE / reference).read_bytes())
        self.assertFalse((Path(result["backup_path"]) / "skill" / reference).exists())
        self.assertFalse(self.install()["changed"])

    def test_bilingual_upgrade_reads_previous_chinese_preference_block(self):
        self._legacy_layout(installer.PRE_BILINGUAL_RUNTIME_FILES)
        prefix = b"# Keep original project instructions.\r\n"
        old = ("<!-- EIGHT-HONORS:START -->\r\n"
               '<!-- eight-honors-preferences: {"five_hour_closeout_percent": 15, "quota_mode": "api", "report_mode": "folded", "tone": "neutral"} -->\r\n'
               "- \u8fde\u63a5\u4e0e\u989d\u5ea6\uff08`quota_mode=api`\uff09\uff1a\u539f\u6709\u9879\u76ee\u9009\u62e9\u3002\r\n"
               "- \u6c47\u62a5\u65b9\u5f0f\uff08`report_mode=concise`\uff09\uff1a\u7528\u6237\u6539\u8fc7\u7684\u53ef\u89c1\u9009\u9879\u3002\r\n"
               "- \u8868\u8fbe\u65b9\u5f0f\uff08`tone=neutral`\uff09\uff1a\u4e2d\u6027\u3002\r\n"
               "- \u8ba1\u5212\u9884\u7559\u7ebf\uff1a\u4e94\u5c0f\u65f6\u7b49\u6548\u4f59\u91cf 11%\uff08\u6cbf\u7528\u73b0\u6709\u8bbe\u7f6e\uff09\u3002\r\n"
               "<!-- EIGHT-HONORS:END -->\r\n").encode("utf-8")
        self.rules.write_bytes(prefix + old)
        before = snapshot(self.project)
        preview = self.install(dry_run=True)
        self.assertEqual(snapshot(self.project), before)
        self.assertTrue(preview["skill_changed"])
        result = self.install()
        self.assertEqual(result["preferences"], {
            "quota_mode": "api", "report_mode": "concise", "tone": "neutral",
            "five_hour_closeout_percent": 11,
        })
        self.assertTrue(self.rules.read_bytes().startswith(prefix))
        self.assertEqual(self.rules.read_bytes().count(installer.START), 1)
        for name in installer.TRANSLATION_FILES:
            self.assertEqual((self.skill / name).read_bytes(), (PACKAGE / name).read_bytes())
        self.assertFalse(self.install()["changed"])

    def test_legacy_install_still_refuses_a_modified_runtime_file(self):
        self._legacy_layout()
        (self.skill / "SKILL.md").write_bytes(b"Locally modified.")
        before = snapshot(self.project)
        with self.assertRaisesRegex(installer.InstallError, "locally modified"):
            self.install()
        self.assertEqual(snapshot(self.project), before)

    def test_existing_lock_is_preserved(self):
        lock = self.project / ".eight-honors-install.lock"
        lock.write_text("Existing writer", encoding="utf-8")
        before = snapshot(self.project)
        with self.assertRaisesRegex(installer.InstallError, "lock exists"):
            self.install()
        self.assertEqual(snapshot(self.project), before)

    def test_claude_uses_its_project_paths(self):
        result = self.install(agent="claude")
        self.assertTrue((self.project / "CLAUDE.md").is_file())
        self.assertTrue((self.project / ".claude" / "skills" / "eight-honors" / "SKILL.md").is_file())
        self.assertFalse(self.rules.exists())
        self.assertFalse((self.project / ".agents").exists())
        self.assertTrue(result["changed"])

    def test_runs_as_downloaded_code_without_file_using_current_project(self):
        command = [sys.executable, "-B", "-c",
                   "import sys;exec(compile(sys.stdin.buffer.read(),'<downloaded-installer>','exec'))",
                   "--source", str(PACKAGE), "--dry-run"]
        before = snapshot(self.project)
        result = subprocess.run(command, input=(PACKAGE / "scripts" / "install.py").read_text(encoding="utf-8"),
                                cwd=self.project, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Dry run", result.stdout)
        self.assertEqual(snapshot(self.project), before)

    def test_large_codex_rules_warn_on_preview_and_preserve_user_text(self):
        prefix = b"# Existing rules\r\n" + b"x" * installer.CODEX_DEFAULT_PROJECT_DOC_BYTES + b"\r\n"
        self.rules.write_bytes(prefix)
        before = snapshot(self.project)
        dry = self.install(dry_run=True)
        self.assertTrue(dry["may_exceed_codex_default"])
        self.assertEqual(snapshot(self.project), before)
        written = self.install()
        self.assertTrue(written["may_exceed_codex_default"])
        self.assertGreater(written["rules_bytes"], len(prefix))
        self.assertTrue(self.rules.read_bytes().startswith(prefix))
        self.assertIn(installer.START, self.rules.read_bytes())

    def test_cli_file_invocation_installs_into_explicit_project(self):
        result = subprocess.run([sys.executable, "-B", str(PACKAGE / "scripts" / "install.py"),
                                 "--project", str(self.project), "--source", str(PACKAGE)],
                                cwd=self.root, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(str(self.rules), result.stdout)
        self.assertTrue(self.rules.is_file())

    def test_local_symlink_source_and_destination_are_refused(self):
        outside = self.root / "outside"
        outside.mkdir()
        linked = self.project / ".agents"
        def link_directory(path, target):
            try:
                path.symlink_to(target, target_is_directory=True)
                return path.unlink
            except (OSError, NotImplementedError):
                if os.name == "nt":
                    result = subprocess.run(["cmd", "/c", "mklink", "/J", str(path), str(target)],
                                            capture_output=True)
                    if result.returncode == 0:
                        return path.rmdir
                self.skipTest("OS does not permit creating symlinks or junctions")

        remove = link_directory(linked, outside)
        with self.assertRaisesRegex(installer.InstallError, "links/reparse"):
            self.install()
        self.assertEqual(list(outside.iterdir()), [])
        remove()
        linked_source = self.root / "linked-source"
        remove_source = link_directory(linked_source, PACKAGE)
        try:
            with self.assertRaisesRegex(installer.InstallError, "links/reparse"):
                installer.install(self.project, linked_source)
        finally:
            remove_source()


class ArchiveTests(unittest.TestCase):
    def test_archive_runtime_is_read_without_extracting_files(self):
        files = installer._archive_files(archive())
        self.assertEqual(set(files), set(installer.RUNTIME_FILES))
        self.assertEqual(files["SKILL.md"], (PACKAGE / "SKILL.md").read_bytes())

    def test_traversal_absolute_windows_paths_and_duplicate_entries_are_refused(self):
        names = ["repo-main/../escape", "/absolute", "C:/escape", "repo-main\\escape",
                 "repo-main/./escape", "repo-main//escape", "repo-main/SKILL.md",
                 "repo-main/skill.md"]
        for name in names:
            with self.subTest(name=name), self.assertRaises(installer.InstallError):
                installer._archive_files(archive([(name, b"bad")]))

    def test_zip_symlinks_and_special_files_are_refused(self):
        for kind in (stat.S_IFLNK, stat.S_IFIFO):
            link = zipfile.ZipInfo("repo-main/link")
            link.create_system = 3
            link.external_attr = (kind | 0o777) << 16
            with self.subTest(kind=kind), self.assertRaisesRegex(installer.InstallError, "link or special"):
                installer._archive_files(archive([(link, b"../../outside")]))

    def test_missing_files_multiple_roots_and_oversized_data_are_refused(self):
        candidates = [archive(omit=("SKILL.md",)), archive([("second-root/file", b"x")]), b"not a zip"]
        for payload in candidates:
            with self.subTest(length=len(payload)), self.assertRaises(installer.InstallError):
                installer._archive_files(payload)
        with patch.object(installer, "MAX_DOWNLOAD", 1), self.assertRaises(installer.InstallError):
            installer._archive_files(archive())
        with patch.object(installer, "MAX_EXPANDED", 1), self.assertRaises(installer.InstallError):
            installer._archive_files(archive())

    def test_remote_dry_run_uses_same_archive_validation_and_zero_writes(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            before = snapshot(project)
            with patch.object(installer, "_download", return_value=archive()):
                self.assertTrue(installer.install(project, dry_run=True)["changed"])
            self.assertEqual(snapshot(project), before)

    def test_downloader_rejects_oversized_stream_or_untrusted_redirect(self):
        class Response(io.BytesIO):
            headers = {}

            def geturl(self):
                return "https://codeload.github.com/owner/repo/zip/main"

        with patch.object(installer, "MAX_DOWNLOAD", 16), \
                patch.object(installer.urllib.request, "urlopen", return_value=Response(b"x" * 17)), \
                self.assertRaisesRegex(installer.InstallError, "size limit"):
            installer._download()
        response = Response(b"archive")
        response.geturl = lambda: "https://untrusted.example/archive.zip"
        with patch.object(installer.urllib.request, "urlopen", return_value=response), \
                self.assertRaisesRegex(installer.InstallError, "outside GitHub"):
            installer._download()


if __name__ == "__main__":
    unittest.main()
