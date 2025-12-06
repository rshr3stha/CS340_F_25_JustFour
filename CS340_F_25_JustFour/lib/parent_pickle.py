import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from config import CONFIG
from datetime import datetime
from lib.parent_weather import ParentWeather

class ParentPickle(ParentWeather):
    """Parent class for probability, vector math, categorical operations."""

    def __init__(self):
        self._key = "private"  
        self.log("ParentPickle initialized")

    def log(self, msg):
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        full = f"[{time}] {msg}"
        print(full)
        with open(CONFIG["LOG_FILE"], "a") as f:
            f.write(full + "\n")

    def visualize_numeric(self, df):
        numeric_cols = df.select_dtypes(include="number").columns
        for col in numeric_cols:
            plt.figure()
            df[col].plot(kind="hist")
            plt.title(f"Pickle Histogram: {col}")
            plt.savefig(CONFIG["PLOT_DIR"] + f"pickle_hist_{col}.png")
            plt.close()

    def numpy_to_df(self, arr, col_names=None):
        df = pd.DataFrame(arr, columns=col_names)
        self.log("Converted numpy array into DataFrame (pickle)")
        return df

    def joint_counts(self, df, col1, col2):
        return pd.crosstab(df[col1], df[col2])

    def joint_probabilities(self, df, col1, col2):
        return pd.crosstab(df[col1], df[col2], normalize=True)

    def conditional_prob(self, df, col1, col2):
        return pd.crosstab(df[col1], df[col2], normalize='index')

    def stats(self, df, col):
        return {
            "mean": df[col].mean(),
            "median": df[col].median(),
            "std": df[col].std()
        }

    def position_vector(self, p1, p2):
        return np.array(p2) - np.array(p1)

    def unit_vector(self, v):
        return v / np.linalg.norm(v)

    def projection(self, v, u):
        u_unit = self.unit_vector(u)
        return np.dot(v, u_unit) * u_unit

    def dot_product(self, v1, v2):
        return np.dot(v1, v2)

    def angle(self, v1, v2):
        cosθ = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
        return np.degrees(np.arccos(cosθ))

    def orthogonal(self, v1, v2):
        return np.isclose(np.dot(v1, v2), 0)
