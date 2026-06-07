import pandas as pd
import io
from typing import Optional

class DataService:
    def __init__(self):
        self._df: Optional[pd.DataFrame] = None

    def set_dataset(self, df: pd.DataFrame):
        self._df = df

    def get_stats(self) -> dict:
        if self._df is None:
            return {}
        return self._df.describe().to_dict()

    def clear(self):
        self._df = None

    @property
    def df(self) -> Optional[pd.DataFrame]:
        return self._df

data_service = DataService()