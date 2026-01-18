import unittest
import os
import pandas as pd
from src.data_loader import load_dataset
from src.data_cleaner import homogenize_datasets, group_by_branch, merge_datasets
from src.visualizer import plot_temporal_trends

class TestVisualizer(unittest.TestCase):
    def setUp(self):
        # Prepara un DF fusionat per al test
        df_rend = load_dataset('datasets/rendiment_estudiants.xlsx')
        df_aband = load_dataset('datasets/taxa_abandonament.xlsx')
        df_rend, df_aband = homogenize_datasets(df_rend, df_aband)
        df_rend_grouped = group_by_branch(df_rend, 'Taxa rendiment')
        df_aband_grouped = group_by_branch(df_aband, '% Abandonament a primer curs')
        self.df_merged = merge_datasets(df_rend_grouped, df_aband_grouped)

    def test_plot_temporal_trends(self):
        # Test que no falla i desa el fitxer
        try:
            plot_temporal_trends(self.df_merged)
            self.assertTrue(os.path.exists('img/evolucio_iker_marginet.png'))
        except Exception as e:
            self.fail(f"Error en generació de gràfic: {e}")

if __name__ == '__main__':
    unittest.main()