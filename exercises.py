import pandas as pd
import argparse
from utils import add_exercise, load_or_create
def main():
    parser = argparse.ArgumentParser(description="Dodaj cwiczenie do logu treningow:")

    parser.add_argument("exercise", nargs="+", help="Nazwa ćwiczenia (może mieć spacje)")
    parser.add_argument("weight",type=float,help="Ciezar")
    parser.add_argument("set",type=int,help="Liczba serii")
    parser.add_argument("reps",type=int,help="Ilosc powtorzen")
    parser.add_argument("--note",metavar="TEKST",   type=str,help="Notatka np: superseria, czasowka itd.")

    args = parser.parse_args()

    exercise = " ".join(args.exercise)
    
    df = load_or_create()
    df, last = add_exercise(
        df,
        exercise,
        args.weight,
        args.set,
        args.reps,
        args.note
    )
    print("Dodano:")
    print(last)
if __name__ == "__main__":
    main()
