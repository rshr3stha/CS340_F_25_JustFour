import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np
from config import CONFIG
from datetime import datetime

class ParentWeather:
    """Parent class for general CSV/Pickle analysis."""

    def __init__(self):
        self._id = 1   
        self.transform = lambda x: x  
        self.log("ParentWeather initialized")

    def log(self, msg):
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        full = f"[{time}] {msg}"
        print(full)
        with open(CONFIG["LOG_FILE"], "a") as f:
            f.write(full + "\n")

    def simple_query(self, df, col, threshold):
        """Return rows where df[col] > threshold."""
        try:
            result = df[df[col] > threshold]
            self.log(f"Simple query returned {len(result)} rows")
            return result
        except Exception as e:
            self.log(f"Error in simple_query: {e}")

    def histogram_all(self, df):
        numeric_cols = df.select_dtypes(include="number").columns
        os.makedirs(CONFIG["PLOT_DIR"], exist_ok=True)

        for col in numeric_cols:
            plt.figure()
            df[col].plot(kind="hist")
            plt.title(f"Histogram of {col}")
            plt.savefig(CONFIG["PLOT_DIR"] + f"hist_{col}.png")
            plt.close()

    def lineplot_all(self, df):
        numeric_cols = df.select_dtypes(include="number").columns
        for col in numeric_cols:
            plt.figure()
            df[col].plot(kind="line")
            plt.title(f"Line Plot of {col}")
            plt.savefig(CONFIG["PLOT_DIR"] + f"line_{col}.png")
            plt.close()

    def numpy_to_df(self, arr, col_names=None):
        """Converts mxn numpy array into a DataFrame."""
        df = pd.DataFrame(arr, columns=col_names)
        self.log("Converted numpy array into DataFrame")
        return df

    def scale_column(self, df, col, factor=1.0):
        """Scales a column by a default factor."""
        return df[col] * factor

    def plot_with_args(self, df, *cols, **kwargs):
        """Plots multiple columns using *args and **kwargs."""
        for c in cols:
            plt.figure()
            plt.plot(df[c], **kwargs)
            plt.title(f"Custom Plot of {c}")
            plt.savefig(CONFIG["PLOT_DIR"] + f"custom_{c}.png")
            plt.close()

    def counter(self):
        count = 0
        def increment():
            nonlocal count
            count += 1
            return count
        return increment
