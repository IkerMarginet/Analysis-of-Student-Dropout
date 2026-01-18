import unittest
import pandas as pd
from src.data_loader import load_dataset, perform_eda

class TestDataLoader(unittest.TestCase):
    def test_load_dataset(self):
        df = load_dataset('datasets/rendiment_estudiants.xlsx')
        self.assertIsInstance(df, pd.DataFrame)
        self.assertGreater(len(df), 0)

    def test_perform_eda(self):
        df = load_dataset('datasets/rendiment_estudiants.xlsx')
        # Test que no falla i fa que EDA imprimeixi
        self.assertIsNone(perform_eda(df))

if __name__ == '__main__':
    unittest.main()