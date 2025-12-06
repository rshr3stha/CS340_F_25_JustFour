import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from config import CONFIG
import os
from .parent_weather import ParentWeather

class CSVWeatherAnalyzer(ParentWeather):

    def __init__(self, filepath):
        super().__init__()
        self.filepath = filepath
        self.df = pd.read_csv(filepath)
        self.log(f"CSV loaded: {filepath}")

    def query_boolean(self, conditions: dict):
        """
        conditions = {"Temperature": ">30", "City": "=='Dallas'"}
        """
        expr = " & ".join([f"(df['{k}']{v})" for k, v in conditions.items()])
        result = self.df[eval(expr)]
        self.log(f"Boolean query returned {len(result)} rows")
        return result

    def violin_plots(self):
        os.makedirs(CONFIG["PLOT_DIR"], exist_ok=True)
        for col in self.df.select_dtypes(include="number").columns:
            plt.figure()
            sns.violinplot(y=self.df[col])
            plt.title(f"Violin Plot of {col}")
            plt.savefig(CONFIG["PLOT_DIR"] + f"violin_{col}.png")
            plt.close()

    def box_plots(self):
        for col in self.df.select_dtypes(include="number").columns:
            plt.figure()
            sns.boxplot(y=self.df[col])
            plt.title(f"Boxplot of {col}")
            plt.savefig(CONFIG["PLOT_DIR"] + f"box_{col}.png")
            plt.close()

    def scatter(self, x, y):
        plt.figure()
        sns.scatterplot(x=self.df[x], y=self.df[y])
        plt.title(f"Scatter: {x} vs {y}")
        plt.savefig(CONFIG["PLOT_DIR"] + f"scatter_{x}_{y}.png")
        plt.close()
