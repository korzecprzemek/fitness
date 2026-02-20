from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "practice.csv"
COLUMNS = ["date","exercise","weight","set","reps","note"]
DATE_COL = "date"