import copy
from contextlib import closing
import json
import importlib.util
import types
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

# 화면을 실행하지 않고 ex1.py의 AI 함수 불러오기
spec = importlib.util.spec_from_file_location("f1_app", PROJECT_DIR / "ex1.py")
ai = importlib.util.module_from_spec(spec)
connection = sqlite3.connect(":memory:")
with patch("sqlite3.connect", return_value=connection):
    spec.loader.exec_module(ai)
connection.close()
from streamlit.testing.v1 import AppTest


def result(name, position, grid, status="Finished"):
    return {
        "position": str(position), "positionText": str(position),
        "grid": str(grid), "status": status, "points": "10", "laps": "2",
        "number": str(position),
        "Driver": {"givenName": name, "familyName": "Driver",
                   "nationality": "British", "dateOfBirth": "2000-01-01"},
        "Constructor": {"name": "Example Team"},
    }


def race():
    return {
        "season": "2026", "round": "1", "date": "2026-03-08",
        "raceName": "Example Grand Prix",
        "Circuit": {"circuitName": "Example Circuit", "Location": {"country": "Australia"}},
    }


def payload(races, total=0):
    return {"MRData": {"total": str(total), "RaceTable": {"Races": races}}}


class FactsTests(unittest.TestCase):
    def test_one_model_call_receives_race_results(self):
        model = Mock(return_value=[{"generated_text": [{"role": "assistant", "content": "경기 분석"}]}])
        drivers = [result("Solo", 1, 2)]
        with patch.object(ai, "getAiModel", return_value=model), patch.object(ai, "getRaceName", return_value="Example Grand Prix"), patch.object(ai, "raceResult", drivers):
            self.assertEqual(ai.getAiSummary(), "경기 분석")
            model.assert_called_once()
            messages = model.call_args.args[0]
            self.assertIn("Solo Driver", messages[1]["content"])
            self.assertIn("출발 2위", messages[1]["content"])
            self.assertIn("추측하지 마라", messages[0]["content"])
            self.assertEqual(model.call_args.kwargs["max_new_tokens"], 600)
            model.return_value[0]["generated_text"][-1]["content"] = " "
            with self.assertRaises(ValueError):
                ai.getAiSummary()


class AppTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.db_path = Path(self.temp.name) / "raceInfo.db"
        self.real_connect = sqlite3.connect

        def connect(path, *args, **kwargs):
            if Path(path) == PROJECT_DIR / "raceInfo.db":
                path = self.db_path
            return self.real_connect(path, *args, **kwargs)

        patcher = patch("sqlite3.connect", side_effect=connect)
        patcher.start()
        self.addCleanup(patcher.stop)
        import streamlit as st
        st.cache_resource.clear()
        self.model = Mock(return_value=[{"generated_text": [{"role": "assistant", "content": "First Driver가 우승했습니다."}]}])
        self.factory = Mock(return_value=self.model)
        fake = types.ModuleType("transformers")
        fake.pipeline = self.factory
        modules = patch.dict(sys.modules, {"transformers": fake})
        modules.start()
        self.addCleanup(modules.stop)
        self.app = AppTest.from_file(str(PROJECT_DIR / "ex1.py"), default_timeout=15)

    def seed(self, round_number=1, no_laps=False):
        self.app.run()
        metadata = race()
        metadata["round"] = str(round_number)
        metadata["raceName"] = f"Example Grand Prix {round_number}"
        metadata["Laps"] = [] if no_laps else [{"number": "1", "Timings": [
            {"driverId": "first", "position": "1", "time": "1:20.000"}]}]
        result_race = dict(metadata, Results=[result("First", 1, 1)])
        with closing(self.real_connect(self.db_path)) as conn:
            conn.execute("INSERT INTO RaceInfo VALUES (?, ?, ?, ?)",
                         (2026, round_number, json.dumps(payload([metadata])),
                          json.dumps(payload([result_race]))))
            conn.commit()
        return self.app

    def select_race(self, round_number=1):
        self.app.selectbox[0].select(2026)
        self.app.selectbox[1].select(round_number)
        self.app.button[0].click().run()
        self.assertFalse(self.app.exception)
        self.assertFalse(self.app.error)

    def test_summary_is_generated_only_when_requested(self):
        app = self.seed()
        self.select_race()
        self.assertEqual(len(app.tabs), 5)
        self.factory.assert_not_called()
        app.button[1].click().run()
        self.assertFalse(app.exception)
        self.assertFalse(app.error)
        self.model.assert_called_once()
        self.assertIn("First Driver가 우승했습니다.", "\n".join(item.value for item in app.markdown))

    def test_failed_generation_can_be_retried_without_losing_race(self):
        app = self.seed(no_laps=True)
        self.select_race()
        self.model.side_effect = OSError("offline")
        app.button[1].click().run()
        self.assertFalse(app.exception)
        self.assertTrue(app.error)
        self.assertEqual(len(app.tabs), 5)
        self.model.side_effect = None
        app.button[1].click().run()
        self.assertFalse(app.exception)
        self.assertFalse(app.error)
        self.assertIn("First Driver가 우승했습니다.", "\n".join(item.value for item in app.markdown))

    def test_api_pages_are_merged_and_next_lookup_uses_db(self):
        self.app.run()
        metadata = race()
        timings = [{"driverId": "first", "position": "1", "time": "1:20.000"}]
        first = dict(metadata, Laps=[{"number": "1", "Timings": copy.deepcopy(timings)}])
        second = dict(metadata, Laps=[
            {"number": "1", "Timings": [{"driverId": "second", "position": "2", "time": "1:21.000"}]},
            {"number": "2", "Timings": copy.deepcopy(timings)},
        ])

        def response(url, **kwargs):
            if "results" in url:
                body = payload([dict(metadata, Results=[result("First", 1, 1)])])
            elif kwargs["params"]["offset"] == 0:
                body = payload([first], 102)
            else:
                body = payload([second], 102)
            return Mock(json=Mock(return_value=copy.deepcopy(body)))

        with patch("requests.get", side_effect=response) as get:
            self.select_race()
            self.assertEqual(get.call_count, 3)
            with closing(self.real_connect(self.db_path)) as conn:
                cached = json.loads(conn.execute("SELECT dataJson FROM RaceInfo").fetchone()[0])
            laps = cached["MRData"]["RaceTable"]["Races"][0]["Laps"]
            self.assertEqual([len(lap["Timings"]) for lap in laps], [2, 1])
            self.app.run()
            self.assertEqual(get.call_count, 3)

    def test_no_race_results_produces_message_without_ai(self):
        self.app.run()
        with patch("requests.get", return_value=Mock(json=Mock(return_value=payload([])))):
            self.select_race()
            self.assertEqual(len(self.app.tabs), 0)
            self.assertTrue(any("결과가 아직 없습니다" in item.value for item in self.app.info))

    def test_api_without_lap_records_still_shows_summary_tab(self):
        self.app.run()

        def response(url, **kwargs):
            body = payload([dict(race(), Results=[result("First", 1, 1)])]) if "results" in url else payload([])
            return Mock(json=Mock(return_value=body))

        with patch("requests.get", side_effect=response):
            self.select_race()
            self.assertEqual(len(self.app.tabs), 5)
            self.assertTrue(any("랩 기록은 아직" in item.value for item in self.app.info))

    def test_network_failure_shows_retry_message_and_does_not_save(self):
        import requests
        self.app.run()
        with patch("requests.get", side_effect=requests.Timeout("timeout")):
            self.app.button[0].click().run()
            self.assertFalse(self.app.exception)
            self.assertTrue(self.app.error)
            with closing(self.real_connect(self.db_path)) as conn:
                self.assertEqual(conn.execute("SELECT COUNT(*) FROM RaceInfo").fetchone()[0], 0)


if __name__ == "__main__":
    unittest.main()
