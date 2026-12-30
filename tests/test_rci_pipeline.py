#!/usr/bin/env python3
"""Unit and FFmpeg integration tests for Roblox Cinematic Intelligence (RCI)."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "validation"))
sys.path.insert(0, str(REPO_ROOT / "scripts" / "utilities"))
sys.path.insert(0, str(REPO_ROOT / "scripts" / "audio"))
sys.path.insert(0, str(REPO_ROOT / "scripts" / "video"))
sys.path.insert(0, str(REPO_ROOT / "scripts" / "ffmpeg"))

import cue_sheet  # noqa: E402
import ffmpeg_pipeline  # noqa: E402
import project_state  # noqa: E402
import subtitles  # noqa: E402
import validate_project  # noqa: E402
import validate_skill  # noqa: E402


class TestRCISkillAndPipeline(unittest.TestCase):
    def test_skill_repo_is_valid(self) -> None:
        errors = validate_skill.validate_repo(REPO_ROOT)
        self.assertEqual(errors, [], f"Skill validation failed: {errors}")

    def test_example_the_glass_vow_passes_full_validation(self) -> None:
        example_dir = REPO_ROOT / "examples" / "the-glass-vow"
        errors = validate_project.validate_project(example_dir)
        self.assertEqual(errors, [], f"the-glass-vow validation failed: {errors}")

    def test_example_manifests_parse_cleanly(self) -> None:
        trio = json.loads(
            (REPO_ROOT / "examples" / "gothic-character-trio" / "character-bible.json").read_text(encoding="utf-8")
        )
        self.assertEqual(len(trio["characters"]), 3)
        voices = [c["voice_profile_id"] for c in trio["characters"]]
        self.assertEqual(len(voices), len(set(voices)), "Example characters must have unique voice IDs")

        romance = json.loads(
            (REPO_ROOT / "examples" / "medieval-romance" / "production-manifest.json").read_text(encoding="utf-8")
        )
        errors = cue_sheet.validate_cue_sheet(romance["audio_cue_sheet"])
        self.assertEqual(errors, [], f"Example audio cue sheet errors: {errors}")

    def test_project_init_checkpoint_and_resume(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pdir = Path(tmp) / "film"
            project_state.init_project(pdir, "Test Film", ["9:16", "16:9"], 60.0, 60)

            self.assertEqual(validate_project.validate_project(pdir), [])
            self.assertTrue((pdir / ".project" / "continuity-ledger.json").exists())

            state_path, state = project_state.load_state(pdir)
            state["stages"]["brief"]["status"] = "completed"
            state["stages"]["story"]["status"] = "completed"
            state["stages"]["characters"]["status"] = "failed"
            project_state.save_state(state_path, state)

            _, reloaded = project_state.load_state(pdir)
            self.assertEqual(project_state.next_resume_stage(reloaded), "characters")

    def test_project_init_rejects_invalid_args(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                project_state.init_project(Path(tmp) / "bad1", "", ["9:16"], 60.0, 60)
            with self.assertRaises(ValueError):
                project_state.init_project(Path(tmp) / "bad2", "Valid", ["9:16"], -5.0, 60)
            with self.assertRaises(ValueError):
                project_state.init_project(Path(tmp) / "bad3", "Valid", ["9:16"], 60.0, 0)

    def test_project_validator_catches_errors_and_continuity_refs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pdir = Path(tmp) / "bad_film"
            project_state.init_project(pdir, "Bad Film", ["9:16"], 30.0, 60)
            (pdir / ".project" / "character-bible.json").write_text(
                json.dumps(
                    {
                        "characters": [
                            {"character_id": "Male_01", "voice_profile_id": "dup_voice"},
                            {"character_id": "Male_02", "voice_profile_id": "dup_voice"},
                        ]
                    }
                ),
                encoding="utf-8",
            )
            (pdir / ".project" / "scene-manifest.json").write_text(
                json.dumps({"scenes": [{"scene_id": "Scene_01", "cast": ["Ghost_99"]}]}),
                encoding="utf-8",
            )
            (pdir / ".project" / "continuity-ledger.json").write_text(
                json.dumps(
                    {
                        "entries": [
                            {
                                "id": "CL_BAD",
                                "category": "invalid_cat",
                                "introduced_in_scene": "Scene_99",
                                "characters": ["Ghost_99"],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            errors = validate_project.validate_project(pdir)
            self.assertTrue(any("Duplicate voice_profile_id" in e for e in errors))
            self.assertTrue(any("unknown character_id" in e for e in errors))
            self.assertTrue(any("invalid category" in e for e in errors))
            self.assertTrue(any("unknown scene 'Scene_99'" in e for e in errors))

    def test_cue_sheet_validation_and_ducking(self) -> None:
        bad_sheet = {
            "duration": 10.0,
            "cues": [
                {"id": "d1", "layer": "dialogue", "start": 1.0, "end": 4.0, "character_id": "Male_02", "voice_profile_id": "v1"},
                {"id": "d2", "layer": "dialogue", "start": 3.0, "end": 6.0, "character_id": "Female_02", "voice_profile_id": "v1"},
                {"id": "s1", "layer": "sfx", "start": 9.0, "end": 12.0},
            ],
        }
        errors = cue_sheet.validate_cue_sheet(bad_sheet)
        self.assertTrue(any("shared by" in e for e in errors))
        self.assertTrue(any("Overlapping dialogue" in e for e in errors))
        self.assertTrue(any("exceeding scene duration" in e for e in errors))

        good_sheet = {
            "duration": 15.0,
            "cues": [
                {"id": "d1", "layer": "dialogue", "start": 2.0, "end": 5.0, "character_id": "Male_02", "voice_profile_id": "v_m2", "text": "Wait here."},
            ],
        }
        self.assertEqual(cue_sheet.validate_cue_sheet(good_sheet), [])
        expr = cue_sheet.build_ducking_filtergraph(good_sheet, duck_db=-10.0)
        self.assertIn("between(t,2.00,5.00)", expr)

    def test_subtitle_generation_and_ass_escaping(self) -> None:
        sheet = {
            "cues": [
                {"id": "d1", "layer": "dialogue", "start": 1.5, "end": 4.25, "character_id": "Male_02", "text": "You {came} back."},
            ]
        }
        srt = subtitles.render_srt(sheet)
        self.assertIn("00:00:01,500 --> 00:00:04,250", srt)
        self.assertIn("You {came} back.", srt)

        ass_v = subtitles.render_ass(sheet, fmt="9x16")
        self.assertIn("PlayResX: 1080", ass_v)
        self.assertIn("PlayResY: 1920", ass_v)
        self.assertIn("You (came) back.", ass_v)
        self.assertNotIn("{came}", ass_v)

    def test_ffmpeg_refuses_overwrite_and_missing_input(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            missing = tdir / "nope.mp4"
            with self.assertRaises(FileNotFoundError):
                ffmpeg_pipeline.render_video(missing, tdir / "out.mp4", 1080, 1920, 60)

            existing = tdir / "src.mp4"
            existing.write_bytes(b"dummy")
            with self.assertRaises(ValueError):
                ffmpeg_pipeline.render_video(existing, existing, 1080, 1920, 60)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg/FFprobe not available")
    def test_ffmpeg_dual_format_export_and_blackdetect(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            raw_vid = tdir / "raw_test.mp4"
            out_9x16 = tdir / "export_9x16.mp4"
            out_16x9 = tdir / "export_16x9.mp4"

            subprocess.run(
                [
                    "ffmpeg", "-y",
                    "-f", "lavfi", "-i", "testsrc=duration=1:size=640x360:rate=30",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=1",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    str(raw_vid),
                ],
                check=True,
                capture_output=True,
            )

            ffmpeg_pipeline.render_video(raw_vid, out_9x16, width=1080, height=1920, fps=60)
            res_v = ffmpeg_pipeline.verify_export(
                out_9x16, expected_width=1080, expected_height=1920, expected_fps=60, check_black_frames=True
            )
            self.assertTrue(res_v["ok"], f"9:16 export verification failed: {res_v}")
            self.assertEqual(res_v["black_intervals"], [])

            ffmpeg_pipeline.render_video(raw_vid, out_16x9, width=1920, height=1080, fps=60)
            res_h = ffmpeg_pipeline.verify_export(
                out_16x9, expected_width=1920, expected_height=1080, expected_fps=60, check_black_frames=True
            )
            self.assertTrue(res_h["ok"], f"16:9 export verification failed: {res_h}")

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg/FFprobe not available")
    def test_cue_sheet_build_mix_real_ffmpeg(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            music_wav = tdir / "music.wav"
            dlg_wav = tdir / "dlg.wav"
            mix_wav = tdir / "mix.wav"

            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", "sine=frequency=220:duration=2", str(music_wav)],
                check=True, capture_output=True,
            )
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", "sine=frequency=660:duration=0.8", str(dlg_wav)],
                check=True, capture_output=True,
            )

            sheet = {
                "duration": 2.5,
                "cues": [
                    {"id": "mus_1", "layer": "music", "start": 0.0, "end": 2.0, "file": "music.wav"},
                    {"id": "dlg_1", "layer": "dialogue", "start": 0.5, "end": 1.3, "character_id": "Male_02", "voice_profile_id": "v_m2", "file": "dlg.wav"},
                ],
            }
            cmd = cue_sheet.build_mix_command(sheet, base_dir=tdir, output_path=mix_wav)
            subprocess.run(cmd, check=True, capture_output=True)
            self.assertTrue(mix_wav.exists() and mix_wav.stat().st_size > 1000)


if __name__ == "__main__":
    unittest.main()
