"""
UI module for Weather Analyzer
Provides clean user interactions for both CSV and Pickle analyzers.
"""

import pandas as pd

def menu_main():
    print("\n==========================")
    print("   WEATHER ANALYZER")
    print("==========================")
    print("1) CSV Weather Analyzer")
    print("2) Pickle Weather Analyzer")
    print("0) Exit")
    return input("Choose an option: ").strip()


def menu_csv():
    print("\n------ CSV Analyzer Menu ------")
    print("1) Simple Query (> threshold)")
    print("2) Boolean Query (multiple conditions)")
    print("3) Histogram + Line Plots")
    print("4) Violin + Box + Scatter")
    print("5) Export CSV")
    print("0) Back")
    return input("Choose an option: ").strip()


def menu_pickle():
    print("\n------ Pickle Analyzer Menu ------")
    print("1) Simple Query (> threshold)")
    print("2) Probability Tables")
    print("3) Statistics")
    print("4) Vector Operations")
    print("5) Categorical: unique, permutations, combinations")
    print("0) Back")
    return input("Choose an option: ").strip()



def ask_column(df: pd.DataFrame):
    """Ask user to choose a numeric column."""
    print("\nAvailable Columns:")
    for c in df.columns:
        print(f" - {c}")

    col = input("Enter column name: ").strip()
    if col not in df.columns:
        print("Invalid column. Try again.")
        return ask_column(df)
    return col


def ask_threshold():
    """Ask for a numeric threshold."""
    try:
        t = float(input("Enter threshold (numeric): "))
        return t
    except:
        print("Invalid threshold. Try again.")
        return ask_threshold()


def ask_boolean_conditions(df):
    """
    Returns a dictionary like:
    {"Temperature": ">30", "City": "=='Dallas'"}
    """
    conditions = {}
    print("\nEnter conditions for Boolean query.")
    print("Example formats:")
    print("  >30")
    print("  <10")
    print("  == 'Dallas'")
    print("Type 'done' to finish.\n")

    while True:
        col = input("Column name (or 'done'): ").strip()
        if col.lower() == "done":
            break
        if col not in df.columns:
            print("Column does not exist.")
            continue

        cond = input(f"Condition for {col}: ").strip()
        conditions[col] = cond

    return conditions


def ask_two_columns(df):
    """Pick 2 columns for scatter plot or probability tables."""
    print("\nAvailable Columns:")
    for c in df.columns:
        print(f" - {c}")
    col1 = input("Enter first column: ").strip()
    col2 = input("Enter second column: ").strip()

    if col1 not in df.columns or col2 not in df.columns:
        print("Invalid columns. Try again.")
        return ask_two_columns(df)

    return col1, col2


def ask_vector():
    """Ask user to enter a vector like: 1,2,3"""
    raw = input("Enter vector (comma separated): ").strip()
    try:
        return [float(x) for x in raw.split(",")]
    except:
        print("Invalid vector. Example: 1,2,3")
        return ask_vector()
