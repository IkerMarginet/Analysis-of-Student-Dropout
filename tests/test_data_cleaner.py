import unittest
import pandas as pd
from src.data_loader import load_dataset
from src.data_cleaner import homogenize_datasets, group_by_branch, merge_datasets

class TestDataCleaner(unittest.TestCase):
    def setUp(self):
        self.df_rend = load_dataset('datasets/rendiment_estudiants.xlsx')
        self.df_aband = load_dataset('datasets/taxa_abandonament.xlsx')

    def test_homogenize_datasets(self):
        # Completa la crida (era truncada)
        df_rend, df_aband = homogenize_datasets(self.df_rend, self.df_aband)
        
        # Verifica reanomenaments i eliminacions
        self.assertNotIn('Naturalesa universitat responsable', df_aband.columns)  # Reanomenada
        self.assertIn('Tipus universitat', df_aband.columns)  # Nova nom
        self.assertIn('Sexe', df_aband.columns)  # Reanomenat de 'Sexe Alumne'
        self.assertNotIn('Universitat', df_rend.columns)  # Eliminada
        self.assertNotIn('Crèdits ordinaris superats', df_rend.columns)  # Eliminada específica de rend

    def test_group_by_branch(self):
        df_rend, _ = homogenize_datasets(self.df_rend, self.df_aband)
        grouped = group_by_branch(df_rend, 'Taxa rendiment')
        self.assertLess(len(grouped), len(self.df_rend))  # Agrupat per fer menys files
        self.assertIn('Branca', grouped.columns)
        self.assertGreater(grouped['Taxa rendiment'].mean(), 0)  # Mitjana raonable

    def test_merge_datasets(self):
        df_rend, df_aband = homogenize_datasets(self.df_rend, self.df_aband)
        rend_grouped = group_by_branch(df_rend, 'Taxa rendiment')
        aband_grouped = group_by_branch(df_aband, '% Abandonament a primer curs')
        merged = merge_datasets(rend_grouped, aband_grouped)
        self.assertIn('Taxa rendiment', merged.columns)
        self.assertIn('% Abandonament a primer curs', merged.columns)
        self.assertGreater(len(merged), 0)  # Merge no buit

if __name__ == '__main__':
    unittest.main()