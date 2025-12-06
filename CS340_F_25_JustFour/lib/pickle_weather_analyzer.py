import pandas as pd
import pickle
from lib.parent_pickle import ParentPickle
from config import CONFIG

class PickleWeatherAnalyzer(ParentPickle):

    def __init__(self, filepath):
        super().__init__()
        self.filepath = filepath
        with open(filepath, "rb") as f:
            self.df = pickle.load(f)
        self.log(f"Pickle loaded: {filepath}")

    def visualize(self):
        self.visualize_numeric(self.df)
