from ui import (
    menu_main, menu_csv, menu_pickle,
    ask_column, ask_threshold, ask_boolean_conditions,
    ask_two_columns, ask_vector
)

from lib.csv_weather_analyzer import CSVWeatherAnalyzer
from lib.pickle_weather_analyzer import PickleWeatherAnalyzer
from config import CONFIG
import pandas as pd
import os


def main():

    while True:
        choice = menu_main()

        if choice == "0":
            print("Goodbye!")
            break

        if choice == "1":
            analyzer = CSVWeatherAnalyzer("input/weather.csv")

            while True:
                option = menu_csv()

                if option == "0":
                    break

                elif option == "1":
                    col = ask_column(analyzer.df)
                    thresh = ask_threshold()
                    print(analyzer.simple_query(analyzer.df, col, thresh))

                elif option == "2":
                    conditions = ask_boolean_conditions(analyzer.df)
                    print(analyzer.query_boolean(conditions))

                elif option == "3":
                    analyzer.histogram_all(analyzer.df)
                    analyzer.lineplot_all(analyzer.df)
                    print("Plots generated.")

                elif option == "4":
                    analyzer.violin_plots()
                    analyzer.box_plots()
                    x, y = ask_two_columns(analyzer.df)
                    analyzer.scatter(x, y)
                    print("Advanced plots generated.")

                elif option == "5":
                    analyzer.df.to_csv(CONFIG["EXPORT_CSV"], index=False)
                    print("CSV exported.")


        elif choice == "2":
            analyzer = PickleWeatherAnalyzer("input/weather.pkl")

            while True:
                option = menu_pickle()

                if option == "0":
                    break

                elif option == "1":
                    col = ask_column(analyzer.df)
                    thresh = ask_threshold()
                    print(analyzer.simple_query(analyzer.df, col, thresh))

                elif option == "2":
                    a, b = ask_two_columns(analyzer.df)
                    print("Joint Probabilities:\n", analyzer.joint_probabilities(analyzer.df, a, b))

                elif option == "3":
                    col = ask_column(analyzer.df)
                    print(analyzer.stats(analyzer.df, col))

                elif option == "4":
                    print("\nEnter vector v1:")
                    v1 = ask_vector()
                    print("Enter vector v2:")
                    v2 = ask_vector()
                    print("Dot product =", analyzer.dot_product(v1, v2))
                    print("Angle =", analyzer.angle(v1, v2))

                elif option == "5":
                    col = ask_column(analyzer.df)
                    unique = analyzer.df[col].unique()
                    print("Unique values:", unique)

                    from itertools import permutations, combinations
                    print("Permutations (first 10):", list(permutations(unique))[:10])
                    print("Combinations:", list(combinations(unique, 2)))

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
