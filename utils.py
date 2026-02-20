import pandas as pd
from pathlib import Path
from datetime import date

from config import CSV_PATH, COLUMNS
def load_or_create(path: str | Path = CSV_PATH) -> pd.DataFrame:
    path = Path(path)

    if path.exists():
        df = pd.read_csv(path, parse_dates=True)
    else:
        df = pd.DataFrame(columns=COLUMNS)
    df = df.reindex(columns=COLUMNS)
    return df

def add_exercise(
    df: pd.DataFrame,
    exercise: str,
    weight: float,
    set: int,
    reps: int,
    note: str,
    day: date | None = None,
    save: bool = True,
    path: str | Path = CSV_PATH,
) -> pd.DataFrame:
    print(df.columns.tolist())
    if day is None:
        day = date.today()
    new_row = pd.DataFrame([{
            "date": day,
            "exercise":exercise,
            "weight": weight,
            "set":set,
            "reps":reps,
            "note":note,
        }]
    )
    df = pd.concat([df,new_row], ignore_index=False)
    if save:
        df.to_csv(CSV_PATH, index = False)
    return df , new_row
